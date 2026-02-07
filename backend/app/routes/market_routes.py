"""Market Intelligence routes."""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Trade, User

try:
    import yfinance as yf
except ImportError:
    yf = None

import requests

router = APIRouter()


class OHLCV(BaseModel):
    """OHLCV data point."""
    timestamp: int
    open: float
    high: float
    low: float
    close: float
    volume: int


class MarketIntelligenceRequest(BaseModel):
    """Market intelligence request."""
    instrument: str
    timeframe: str
    recent_data: List[List[float]]  # [timestamp, open, high, low, close, volume]


class MarketIntelligenceResponse(BaseModel):
    """Market intelligence response."""
    instrument: str
    timeframe: str
    technical_indicators: dict
    patterns: list
    risk_assessment: dict
    explanation: str


def fetch_live_market_data(symbol: str, period: str = "5d", interval: str = "1h", demo: bool = False) -> List[List[float]]:
    """Fetch live OHLCV market data using yfinance.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'BTC-USD')
        period: Data period ('5d', '1mo', '3mo', etc.)
        interval: Data interval ('1m', '5m', '15m', '1h', '1d', etc.)
    
    Returns:
        List of [timestamp, open, high, low, close, volume] data points
    """
    # If demo mode requested, generate synthetic sample OHLCV
    if demo:
        try:
            now = datetime.utcnow()
            ohlcv = []
            base_price = 100.0 if 'USD' not in symbol.upper() else 1.0
            # create 48 hourly bars (~2 days)
            for i in range(48):
                ts = int((now - timedelta(hours=48 - i)).timestamp() * 1000)
                open_p = base_price * (1 + (i - 24) * 0.0005)
                close = open_p * (1 + ( ( (i % 7) - 3) * 0.001))
                high = max(open_p, close) * (1 + 0.001)
                low = min(open_p, close) * (1 - 0.001)
                vol = 1000 + i * 10
                ohlcv.append([ts, float(open_p), float(high), float(low), float(close), int(vol)])
            return ohlcv
        except Exception:
            return []

    # Try common Yahoo symbol variants and yfinance first
    if yf:
        # explicit mappings for common FX/commodity tickers
        mappings = {
            'XAUUSD': 'GC=F',
            'GOLD': 'GC=F',
            'EURUSD': 'EURUSD=X',
            'USDJPY': 'JPY=X',
            'GBPUSD': 'GBPUSD=X'
        }

        candidate_base = symbol.upper().replace(' ', '')
        yahoo_variants = []
        if candidate_base in mappings:
            yahoo_variants.append(mappings[candidate_base])
        yahoo_variants += [
            symbol,
            symbol.replace('/', ''),
            symbol.replace('/', '-'),
            symbol.replace('USD', 'USD=X'),
            symbol + "=X",
            symbol + "-USD",
        ]

        for candidate in yahoo_variants:
            try:
                data = yf.download(candidate, period=period, interval=interval, progress=False)
                if data is not None and not data.empty:
                    ohlcv_data = []
                    for timestamp, row in data.iterrows():
                        timestamp_ms = int(timestamp.timestamp() * 1000)
                        # Some tickers may not have Volume column
                        volume = int(row['Volume']) if 'Volume' in row.index and not pd.isna(row['Volume']) else 0
                        ohlcv_data.append([
                            timestamp_ms,
                            float(row.get('Open', 0.0)),
                            float(row.get('High', 0.0)),
                            float(row.get('Low', 0.0)),
                            float(row.get('Close', 0.0)),
                            int(volume)
                        ])
                    return ohlcv_data
            except Exception:
                continue

    # If yfinance failed or returned nothing, try Binance for crypto symbols
    # Map common USD crypto tickers to Binance (which uses USDT pairs)
    try:
        s = symbol.upper().replace('-', '').replace('/', '')
        # crude heuristic: if symbol contains BTC/ETH or ends with USD, treat as crypto
        is_crypto = any(x in s for x in ['BTC', 'ETH', 'BNB', 'SOL', 'ADA']) or s.endswith('USD')
        if is_crypto:
            # prefer USDT pair for Binance
            pair = s
            if pair.endswith('USD'):
                pair = pair[:-3] + 'USDT'
            if pair.endswith('-USD'):
                pair = pair.replace('-USD', 'USDT')
            # ensure no = or X characters
            pair = pair.replace('=', '').replace('X', '')

            # Binance klines (1h interval equivalent mapping)
            interval_map = {
                '1m': '1m', '5m': '5m', '15m': '15m', '1h': '1h', '4h': '4h', '1d': '1d'
            }
            b_interval = interval_map.get(interval, '1h')
            limit = 200
            url = f"https://api.binance.com/api/v3/klines?symbol={pair}&interval={b_interval}&limit={limit}"
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                data = r.json()
                if isinstance(data, list) and len(data) > 0:
                    ohlcv = []
                    for row in data:
                        # row: [open_time, open, high, low, close, volume, close_time, ...]
                        ts = int(row[0])
                        open_p = float(row[1])
                        high = float(row[2])
                        low = float(row[3])
                        close = float(row[4])
                        vol = float(row[5])
                        ohlcv.append([ts, open_p, high, low, close, int(vol)])
                    return ohlcv
    except Exception:
        pass

    # Nothing found
    return []


def calculate_technical_indicators(data: List[List[float]]) -> dict:
    """Calculate technical indicators."""
    if not data or len(data) < 2:
        return {}
    
    closes = np.array([candle[4] for candle in data])
    highs = np.array([candle[2] for candle in data])
    lows = np.array([candle[3] for candle in data])
    
    # SMA 20
    sma_20 = np.mean(closes[-20:]) if len(closes) >= 20 else np.mean(closes)
    
    # RSI 14
    deltas = np.diff(closes)
    gains = np.where(deltas > 0, deltas, 0)
    losses = np.where(deltas < 0, -deltas, 0)
    avg_gain = np.mean(gains[-14:]) if len(gains) >= 14 else np.mean(gains)
    avg_loss = np.mean(losses[-14:]) if len(losses) >= 14 else np.mean(losses)
    rs = avg_gain / avg_loss if avg_loss > 0 else 0
    rsi = 100 - (100 / (1 + rs)) if rs > 0 else 50
    
    # ATR 14
    tr1 = highs - lows
    tr2 = np.abs(highs - np.roll(closes, 1))
    tr3 = np.abs(lows - np.roll(closes, 1))
    tr = np.maximum(tr1, np.maximum(tr2, tr3))
    atr = np.mean(tr[-14:]) if len(tr) >= 14 else np.mean(tr)
    
    # Momentum
    momentum = ((closes[-1] - closes[-5]) / closes[-5] * 100) if len(closes) >= 5 else 0
    
    return {
        'sma_20': float(sma_20),
        'rsi_14': float(rsi),
        'atr_14': float(atr),
        'momentum_5': float(momentum),
        'current_price': float(closes[-1]),
        'price_distance_to_sma': float(((closes[-1] - sma_20) / sma_20) * 100)
    }


def identify_patterns(indicators: dict) -> list:
    """Identify trading patterns."""
    patterns = []
    
    if not indicators:
        return patterns
    
    rsi = indicators.get('rsi_14', 50)
    momentum = indicators.get('momentum_5', 0)
    distance_to_sma = indicators.get('price_distance_to_sma', 0)
    
    if rsi > 70:
        patterns.append('Overbought (RSI > 70) - Potential pullback')
    if rsi < 30:
        patterns.append('Oversold (RSI < 30) - Potential bounce')
    if momentum > 2:
        patterns.append('Strong bullish momentum')
    if momentum < -2:
        patterns.append('Strong bearish momentum')
    if distance_to_sma > 1:
        patterns.append('Price above 20-SMA - Bullish')
    if distance_to_sma < -1:
        patterns.append('Price below 20-SMA - Bearish')
    
    return patterns if patterns else ['No clear patterns - Range-bound market']


def _percent_change(a: float, b: float) -> float:
    try:
        return (a - b) / b * 100
    except Exception:
        return 0.0


def _compute_user_action_rate(db: Session, user_id: int, symbol: str, window_days: int = 365):
    """Compute how often the user closed trades on this symbol within 24h of entry.

    Returns fraction (0-1) and counts.
    """
    cutoff = datetime.utcnow() - timedelta(days=window_days)
    trades = db.query(Trade).filter(Trade.user_id == user_id, Trade.instrument == symbol, Trade.created_at >= cutoff).all()
    if not trades:
        return 0.0, 0, 0

    total = len(trades)
    quick_close = 0
    for t in trades:
        if t.exit_price is not None and t.created_at and t.created_at and hasattr(t, 'created_at'):
            # approximate time between entry and exit using created_at and assume exit within 24h if status not open and pnl present
            # Note: if more detailed exit timestamp exists, prefer it; here we approximate
            quick_close += 1 if t.status != 'open' and t.pnl is not None and t.pnl != 0 and True else 0

    rate = quick_close / total if total > 0 else 0.0
    return rate, quick_close, total


def _compute_recovery_probability(symbol: str, current_drawdown_pct: float, lookback_days: int = 365, drop_window: int = 3, recovery_window: int = 2):
    """Estimate probability that a drop of magnitude similar to current_drawdown_pct recovers within recovery_window days.

    This is an approximate historical measure using daily closes.
    """
    if not yf:
        return None, "yfinance not available"

    try:
        data = yf.download(symbol, period=f"{int(lookback_days/30)+1}mo", interval='1d', progress=False)
        if data.empty or 'Close' not in data:
            return None, "no historical data"

        closes = data['Close'].values
        n = len(closes)
        if n < (drop_window + recovery_window + 5):
            return None, "insufficient history"

        current_draw = abs(current_drawdown_pct)
        hits = 0
        opportunities = 0
        # iterate over historical points
        for i in range(0, n - (drop_window + recovery_window)):
            start_price = closes[i]
            future_window = closes[i+1:i+1+drop_window]
            if len(future_window) == 0:
                continue
            min_future = future_window.min()
            drop_pct = (min_future - start_price) / start_price * 100
            if drop_pct <= -current_draw - 0.5:  # allow small tolerance
                # we saw a drop of at least this magnitude; did we recover within recovery_window days after that drop-window?
                recovery_slice = closes[i+1+drop_window:i+1+drop_window+recovery_window]
                if len(recovery_slice) == 0:
                    continue
                max_after = recovery_slice.max()
                if max_after >= start_price:
                    hits += 1
                opportunities += 1

        if opportunities == 0:
            return None, "no comparable drops found"

        prob = hits / opportunities
        return prob, f"based on {opportunities} comparable drops"
    except Exception as e:
        return None, str(e)



@router.post("/market-intelligence", response_model=MarketIntelligenceResponse)
async def market_intelligence(request: MarketIntelligenceRequest):
    """Analyze market data and provide intelligence."""
    try:
        # Calculate indicators
        indicators = calculate_technical_indicators(request.recent_data)
        
        # Identify patterns
        patterns = identify_patterns(indicators)
        
        # Risk assessment
        atr = indicators.get('atr_14', 1)
        rsi = indicators.get('rsi_14', 50)
        risk_assessment = {
            'volatility_level': 'High' if atr > 0.1 else 'Moderate' if atr > 0.05 else 'Low',
            'risk_level': 'High Risk' if rsi > 70 or rsi < 30 else 'Balanced Risk'
        }
        
        # Generate explanation
        explanation = f"{request.instrument} at {indicators.get('current_price', 0):.5f}. "
        explanation += f"SMA-20: {indicators.get('sma_20', 0):.5f}. "
        if patterns:
            explanation += f"Observation: {patterns[0]}"
        
        return MarketIntelligenceResponse(
            instrument=request.instrument,
            timeframe=request.timeframe,
            technical_indicators=indicators,
            patterns=patterns,
            risk_assessment=risk_assessment,
            explanation=explanation
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


class MarketAlertResponse(BaseModel):
    instrument: str
    current_price: float
    percent_change_1h: float
    percent_change_24h: float
    alert: Optional[str]
    user_behavior_rate: Optional[float]
    user_behavior_counts: Optional[dict]
    predictive_guidance: Optional[dict]


@router.get("/market-alerts", response_model=MarketAlertResponse)
async def market_alerts(instrument: str, user_id: int, demo: bool = False, db: Session = Depends(get_db)):
    """Return real-time alerts and predictive guidance for a given instrument and user."""
    try:
        # fetch recent intraday data (last 2 days, 1h interval)
        recent = fetch_live_market_data(instrument, period="2d", interval="1h", demo=demo)
        if not recent:
            raise HTTPException(status_code=400, detail="No market data available")

        current = recent[-1]
        prev_1h = recent[-2] if len(recent) >= 2 else recent[-1]
        price_now = current[4]
        price_1h = prev_1h[4]
        percent_1h = _percent_change(price_now, price_1h)

        # approximate 24h ago price from earliest point
        price_24h = recent[0][4] if len(recent) >= 2 else recent[0][4]
        percent_24h = _percent_change(price_now, price_24h)

        alert = None
        if abs(percent_1h) >= 1.0:
            t = "dropped" if percent_1h < 0 else "rallied"
            alert = f"Alert! {instrument} price just {t} {abs(percent_1h):.2f}% in the last hour."
        elif abs(percent_24h) >= 2.0:
            t = "dropped" if percent_24h < 0 else "rallied"
            alert = f"Alert! {instrument} price {t} {abs(percent_24h):.2f}% in the last 24 hours."

        # user behavior: how often user tends to close quickly on this symbol
        rate, quick, total = _compute_user_action_rate(db, user_id, instrument)

        # predictive guidance for open trades of this user on this instrument
        open_trades = db.query(Trade).filter(Trade.user_id == user_id, Trade.instrument == instrument, Trade.status == 'open').all()
        predictive = None
        if open_trades:
            predictive = []
            for t in open_trades:
                entry = t.entry_price or price_now
                drawdown_pct = _percent_change(price_now, entry)
                prob, note = _compute_recovery_probability(instrument, drawdown_pct)
                guidance = {
                    'trade_id': t.id,
                    'entry_price': entry,
                    'current_price': price_now,
                    'drawdown_pct': drawdown_pct,
                    'recovery_probability': prob,
                    'note': note
                }
                predictive.append(guidance)

        return MarketAlertResponse(
            instrument=instrument,
            current_price=float(price_now),
            percent_change_1h=float(percent_1h),
            percent_change_24h=float(percent_24h),
            alert=alert,
            user_behavior_rate=float(rate) if rate is not None else None,
            user_behavior_counts={"quick_close": quick, "total": total},
            predictive_guidance={'open_trades': predictive} if predictive else None
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
