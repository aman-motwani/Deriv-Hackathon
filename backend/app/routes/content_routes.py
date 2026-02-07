"""Content Generation routes."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import random

router = APIRouter()


class ContentGenerationRequest(BaseModel):
    """Content generation request."""
    market_context: str
    sentiment: str = "neutral"  # bullish, bearish, neutral
    tone: str = "educational"  # educational, analytical, motivational, alert
    platform: str = "twitter"  # twitter, linkedin, instagram
    use_llm: bool = False  # Use LLM for generation


class ContentGenerationResponse(BaseModel):
    """Content generation response."""
    content: str
    platform: str
    tone: str
    sentiment: str
    character_count: int
    hashtags: list


# Content templates
TEMPLATES = {
    'twitter': {
        'educational': [
            "🎯 {context}\n\nKey takeaway: Manage risk. Position sizing matters. #Trading #Forex",
            "📊 {context}\n\nThe best traders have a plan BEFORE they enter. #TradingPsychology",
        ],
        'alert': [
            "🚨 ALERT: {context}\n\nVolatility increasing. Review stops. #Risk",
            "⚠️ Watch: {context}\n\nLet the market confirm before entering. #Patience",
        ]
    },
    'linkedin': {
        'educational': [
            "Trading Insight: {context}\n\nRisk management is the cornerstone of profitability. Every trade needs a clear exit plan. The market rewards discipline, not luck.\n\n#TradingPsychology",
            "Market Observation: {context}\n\nIn volatile markets, the best traders often do nothing. They wait for high-probability setups. Patience is a competitive advantage.\n\n#Trading",
        ]
    },
    'instagram': {
        'motivational': [
            "💪 {context}\n\n✨ Trade with PURPOSE\n✨ Follow your PLAN\n✨ Manage RISK\n\n#TradingLife #TradingCommunity",
            "🎯 {context}\n\n🔑 Success = Strategy + Discipline + Patience\n\nStop chasing trades. Start chasing consistency.\n\n#Trading #TradingJourney",
        ]
    }
}


def get_hashtags(sentiment: str, platform: str) -> list:
    """Get relevant hashtags."""
    base_tags = ['#Trading', '#Forex', '#MarketAnalysis']
    
    sentiment_tags = {
        'bullish': ['#Bullish', '#UpTrend'],
        'bearish': ['#Bearish', '#DownTrend'],
        'neutral': ['#Consolidation', '#Patience']
    }
    
    platform_tags = {
        'twitter': ['#FX'],
        'linkedin': ['#FinancialMarkets'],
        'instagram': ['#TradingCommunity']
    }
    
    tags = base_tags + sentiment_tags.get(sentiment, []) + platform_tags.get(platform, [])
    return list(dict.fromkeys(tags))[:8]  # Remove duplicates and limit


@router.post("/generate-content", response_model=ContentGenerationResponse)
async def generate_content(request: ContentGenerationRequest):
    """Generate social media content."""
    try:
        # Get template
        platform_content = TEMPLATES.get(request.platform, TEMPLATES['twitter'])
        tone_content = platform_content.get(request.tone, platform_content.get('educational', []))
        
        # Select content
        selected = tone_content[random.randint(0, len(tone_content) - 1)] if tone_content else request.market_context
        content = selected.format(context=request.market_context)
        
        # If LLM is requested, optionally enhance (would use app.llm here)
        
        hashtags = get_hashtags(request.sentiment, request.platform)
        
        return ContentGenerationResponse(
            content=content,
            platform=request.platform,
            tone=request.tone,
            sentiment=request.sentiment,
            character_count=len(content),
            hashtags=hashtags
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
