"""Behavioral Insights routes."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from app.llm import generate_behavioral_recommendation

router = APIRouter()


class TraderBehavior(BaseModel):
    """Trader behavior metrics."""
    win_rate: float
    avg_win: float
    avg_loss: float
    trades_per_week: int
    holding_time_avg_hours: float


class BehavioralInsightsRequest(BaseModel):
    """Behavioral insights request."""
    trader_behavior: TraderBehavior
    recent_trades: Optional[List[dict]] = None


class BehavioralInsightsResponse(BaseModel):
    """Behavioral insights response."""
    summary_metrics: dict
    insights: list
    recommendation: str


def analyze_behavior(behavior: TraderBehavior) -> dict:
    """Analyze trading behavior and generate insights."""
    insights = []
    
    # Win rate analysis
    if behavior.win_rate > 0.55:
        insights.append("✓ Win rate above 55% is excellent")
    elif behavior.win_rate > 0.50:
        insights.append("✓ Win rate slightly above 50%")
    elif behavior.win_rate > 0.45:
        insights.append("⚠ Win rate just below 50%")
    else:
        insights.append("⚠ Win rate below 45% - Review strategy")
    
    # Risk-reward analysis
    if behavior.avg_win > 0 and behavior.avg_loss > 0:
        rr_ratio = behavior.avg_win / behavior.avg_loss
        if rr_ratio > 2:
            insights.append(f"✓ Excellent risk-reward ratio ({rr_ratio:.2f}:1)")
        elif rr_ratio > 1:
            insights.append(f"✓ Good risk-reward ratio ({rr_ratio:.2f}:1)")
        else:
            insights.append(f"⚠ Poor risk-reward ratio ({rr_ratio:.2f}:1)")
    
    # Trading frequency
    if behavior.trades_per_week > 20:
        insights.append("⚠ High trading frequency - Watch for overtrading")
    elif behavior.trades_per_week > 5:
        insights.append("✓ Moderate trading frequency")
    else:
        insights.append("⚠ Low trading frequency")
    
    # Holding time
    if behavior.holding_time_avg_hours > 24:
        insights.append("Position holding time is long-term")
    elif behavior.holding_time_avg_hours > 4:
        insights.append("Position holding time is medium-term")
    else:
        insights.append("Position holding time is short-term")
    
    return {
        'insights': insights,
        'expectancy': float((behavior.win_rate * behavior.avg_win) - ((1 - behavior.win_rate) * behavior.avg_loss)) if behavior.avg_loss > 0 else 0,
        'profit_factor': float((behavior.win_rate * behavior.avg_win) / ((1 - behavior.win_rate) * behavior.avg_loss)) if behavior.avg_loss > 0 else 0
    }


@router.post("/behavioral-insights", response_model=BehavioralInsightsResponse)
async def behavioral_insights(request: BehavioralInsightsRequest):
    """Analyze trading behavior and provide insights."""
    try:
        analysis = analyze_behavior(request.trader_behavior)
        
        summary_metrics = {
            'win_rate_percentage': float(request.trader_behavior.win_rate * 100),
            'average_win': float(request.trader_behavior.avg_win),
            'average_loss': float(request.trader_behavior.avg_loss),
            'expectancy': analysis['expectancy'],
            'profit_factor': analysis['profit_factor'],
            'trades_analyzed': len(request.recent_trades) if request.recent_trades else 0
        }
        
        recommendation = generate_behavioral_recommendation(
            win_rate=request.trader_behavior.win_rate,
            avg_win=request.trader_behavior.avg_win,
            avg_loss=request.trader_behavior.avg_loss,
            trades_per_week=request.trader_behavior.trades_per_week,
            holding_time_avg_hours=request.trader_behavior.holding_time_avg_hours
        )
        
        return BehavioralInsightsResponse(
            summary_metrics=summary_metrics,
            insights=analysis['insights'],
            recommendation=recommendation
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
