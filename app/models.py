"""AI/ML Models for market analysis and pattern recognition."""

import numpy as np
from sklearn.preprocessing import StandardScaler


def calculate_technical_indicators(data):
    """Calculate key technical indicators from OHLCV data.
    
    Args:
        data: List of [timestamp, open, high, low, close, volume]
    
    Returns:
        dict with indicators
    """
    if not data or len(data) < 2:
        return {}
    
    closes = np.array([candle[4] for candle in data])
    highs = np.array([candle[2] for candle in data])
    lows = np.array([candle[3] for candle in data])
    volumes = np.array([candle[5] for candle in data])
    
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


def identify_patterns(indicators):
    """Identify trading patterns based on technical indicators.
    
    Args:
        indicators: dict with technical indicators
    
    Returns:
        list of identified patterns
    """
    patterns = []
    
    if not indicators:
        return patterns
    
    rsi = indicators.get('rsi_14', 50)
    momentum = indicators.get('momentum_5', 0)
    distance_to_sma = indicators.get('price_distance_to_sma', 0)
    
    # Overbought condition
    if rsi > 70:
        patterns.append('Overbought (RSI > 70) - Potential pullback expected')
    
    # Oversold condition
    if rsi < 30:
        patterns.append('Oversold (RSI < 30) - Potential bounce expected')
    
    # Bullish momentum
    if momentum > 2:
        patterns.append('Strong bullish momentum - Uptrend continuation likely')
    
    # Bearish momentum
    if momentum < -2:
        patterns.append('Strong bearish momentum - Downtrend continuation likely')
    
    # Price above SMA (bullish alignment)
    if distance_to_sma > 1:
        patterns.append('Price above 20-SMA - Bullish alignment')
    
    # Price below SMA (bearish alignment)
    if distance_to_sma < -1:
        patterns.append('Price below 20-SMA - Bearish alignment')
    
    # Consolidation
    if abs(momentum) < 0.5 and 40 < rsi < 60:
        patterns.append('Consolidation phase - Awaiting breakout')
    
    return patterns if patterns else ['No clear patterns detected - Range-bound market']


def assess_risk_reward(indicators):
    """Assess risk-reward characteristics.
    
    Args:
        indicators: dict with technical indicators
    
    Returns:
        dict with risk-reward assessment
    """
    atr = indicators.get('atr_14', 1)
    rsi = indicators.get('rsi_14', 50)
    
    volatility_level = 'High' if atr > 0.1 else 'Moderate' if atr > 0.05 else 'Low'
    
    risk_assessment = 'High Risk' if rsi > 70 or rsi < 30 else 'Moderate Risk' if abs(50 - rsi) > 15 else 'Balanced Risk'
    
    return {
        'volatility_level': volatility_level,
        'atr_value': float(atr),
        'risk_level': risk_assessment,
        'recommendation': 'Consider adjusting position size based on volatility' if volatility_level == 'High' else 'Normal trading conditions'
    }
