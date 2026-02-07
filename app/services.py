"""Services for data processing and business logic."""

from app.models import calculate_technical_indicators, identify_patterns, assess_risk_reward
import random


def analyze_market_data(instrument, timeframe, recent_data):
    """Analyze market data and provide intelligent explanations.
    
    Args:
        instrument: Trading pair (e.g., 'EURUSD')
        timeframe: Chart timeframe (e.g., '1h')
        recent_data: List of [timestamp, open, high, low, close, volume]
    
    Returns:
        dict with market analysis and explanations
    """
    # Calculate technical indicators
    indicators = calculate_technical_indicators(recent_data)
    
    # Identify patterns
    patterns = identify_patterns(indicators)
    
    # Assess risk-reward
    risk_reward = assess_risk_reward(indicators)
    
    # Generate explanation
    explanation = generate_market_explanation(instrument, indicators, patterns)
    
    return {
        'instrument': instrument,
        'timeframe': timeframe,
        'technical_indicators': indicators,
        'identified_patterns': patterns,
        'risk_assessment': risk_reward,
        'explanation': explanation,
        'data_points_analyzed': len(recent_data)
    }


def generate_market_explanation(instrument, indicators, patterns):
    """Generate a human-readable market explanation.
    
    Args:
        instrument: Trading pair
        indicators: Technical indicators dict
        patterns: List of identified patterns
    
    Returns:
        str with market explanation
    """
    if not indicators:
        return f"Insufficient data for {instrument}. Please provide more price data."
    
    current_price = indicators.get('current_price', 0)
    rsi = indicators.get('rsi_14', 50)
    momentum = indicators.get('momentum_5', 0)
    sma = indicators.get('sma_20', current_price)
    
    explanation_parts = []
    explanation_parts.append(f"Current Price: {current_price:.5f}")
    explanation_parts.append(f"20-Period SMA: {sma:.5f}")
    
    # Market structure explanation
    if current_price > sma:
        explanation_parts.append(f"\n📈 {instrument} is trading ABOVE its 20-period moving average, indicating a bullish structure.")
    else:
        explanation_parts.append(f"\n📉 {instrument} is trading BELOW its 20-period moving average, indicating a bearish structure.")
    
    # Momentum explanation
    if abs(momentum) > 3:
        if momentum > 0:
            explanation_parts.append(f"Strong upward momentum ({momentum:.2f}%) suggests buyers are in control.")
        else:
            explanation_parts.append(f"Strong downward momentum ({momentum:.2f}%) suggests sellers are in control.")
    else:
        explanation_parts.append(f"Momentum is modest ({momentum:.2f}%), indicating consolidation or equilibrium.")
    
    # RSI explanation
    if rsi > 70:
        explanation_parts.append(f"RSI is at {rsi:.1f}, indicating overbought conditions. Be cautious of pullbacks.")
    elif rsi < 30:
        explanation_parts.append(f"RSI is at {rsi:.1f}, indicating oversold conditions. Watch for bounces.")
    else:
        explanation_parts.append(f"RSI is at {rsi:.1f}, suggesting balanced conditions.")
    
    # Key level explanation
    if patterns:
        explanation_parts.append(f"\nKey Observations:")
        for pattern in patterns[:3]:  # Top 3 patterns
            explanation_parts.append(f"  • {pattern}")
    
    explanation_parts.append(f"\nDisclaimer: This analysis is for educational purposes. Always apply risk management.")
    
    return "\n".join(explanation_parts)


def analyze_behavioral_patterns(trader_behavior, recent_trades):
    """Analyze trading behavior and provide psychological insights.
    
    Args:
        trader_behavior: dict with win_rate, avg_win, avg_loss, etc.
        recent_trades: list of trade results
    
    Returns:
        dict with behavioral analysis
    """
    win_rate = trader_behavior.get('win_rate', 0.5)
    avg_win = trader_behavior.get('avg_win', 0)
    avg_loss = trader_behavior.get('avg_loss', 0)
    trades_per_week = trader_behavior.get('trades_per_week', 0)
    holding_time = trader_behavior.get('holding_time_avg_hours', 4)
    
    # Calculate expectancy
    expectancy = (win_rate * avg_win) - ((1 - win_rate) * avg_loss) if avg_loss > 0 else 0
    
    # Identify behavioral patterns
    insights = []
    
    if win_rate > 0.55:
        insights.append("✓ Win rate above 55% is excellent. Focus on consistency.")
    elif win_rate > 0.50:
        insights.append("✓ Win rate slightly above 50%. Build on this foundation with proper risk management.")
    elif win_rate > 0.45:
        insights.append("⚠ Win rate just below 50%. Tighten your entry criteria or stop losses.")
    else:
        insights.append("⚠ Win rate below 45%. Review your strategy and consider a reset period.")
    
    # Risk-reward analysis
    if avg_win > 0 and avg_loss > 0:
        risk_reward_ratio = avg_win / avg_loss
        if risk_reward_ratio > 2:
            insights.append(f"✓ Excellent risk-reward ratio ({risk_reward_ratio:.2f}:1). Maintain discipline.")
        elif risk_reward_ratio > 1:
            insights.append(f"✓ Good risk-reward ratio ({risk_reward_ratio:.2f}:1). Continue with this approach.")
        else:
            insights.append(f"⚠ Poor risk-reward ratio ({risk_reward_ratio:.2f}:1). Adjust exit strategies.")
    
    # Trading frequency analysis
    if trades_per_week > 20:
        insights.append("⚠ High trading frequency. Watch for overtrading and emotional decisions.")
    elif trades_per_week > 5:
        insights.append("✓ Moderate trading frequency. Good balance between opportunity and patience.")
    else:
        insights.append("⚠ Low trading frequency. Consider reviewing market opportunities.")
    
    # Holding time analysis
    if holding_time > 24:
        insights.append("Position holding time is long-term. Great for reducing noise and following trends.")
    elif holding_time > 4:
        insights.append("Position holding time is medium-term. Balanced approach.")
    else:
        insights.append("Position holding time is very short. May indicate scalping strategy.")
    
    return {
        'summary_metrics': {
            'win_rate_percentage': float(win_rate * 100),
            'average_win': float(avg_win),
            'average_loss': float(avg_loss),
            'expectancy': float(expectancy),
            'profit_factor': float((win_rate * avg_win) / ((1 - win_rate) * avg_loss)) if avg_loss > 0 else 0,
            'trades_analyzed': len(recent_trades)
        },
        'behavioral_insights': insights,
        'recommendation': 'Focus on rule-based trading and emotion management' if len(insights) > 0 else 'Maintain current approach'
    }


def generate_social_content(market_context, sentiment, tone, platform):
    """Generate social media content based on market insights.
    
    Args:
        market_context: Market situation description
        sentiment: bullish, bearish, or neutral
        tone: educational, alert, motivational, or analytical
        platform: twitter, linkedin, or instagram
    
    Returns:
        dict with generated content
    """
    # Content templates by platform and tone
    templates = {
        'twitter': {
            'educational': [
                f"🎯 {market_context}\n\nKey takeaway: Always manage risk. Position sizing matters more than being right. #Trading #Forex",
                f"📊 {market_context}\n\nRemember: The best traders have a plan BEFORE they enter. No improvisation. #TradingPsychology",
            ],
            'alert': [
                f"🚨 ALERT: {market_context}\n\nVolatility increasing. Review your stops and manage exposure. #Risk #Trading",
                f"⚠️ Watch: {market_context}\n\nThis is developing. Let the market confirm before entering. #Patience #TradingRules",
            ],
            'analytical': [
                f"📈 Analysis: {market_context}\n\nTechnicals suggest continuation. Monitor key levels closely. #TA #Trading",
                f"💡 Chart Study: {market_context}\n\nPattern forming. Waiting for confirmation before action. #TechnicalAnalysis",
            ]
        },
        'linkedin': {
            'educational': [
                f"Trading Insight: {market_context}\n\nSuccessful traders understand that risk management is the cornerstone of profitability. Every trade should have a clear exit plan. The market rewards discipline, not luck.\n\n#TradingPsychology #RiskManagement",
                f"Market Observation: {market_context}\n\nIn volatile markets, the best traders often do nothing. They wait for high-probability setups rather than forcing trades. Patience is a competitive advantage in trading.\n\n#Trading #MarketAnalysis",
            ],
            'analytical': [
                f"Technical Analysis - {market_context}\n\nCurrent market structure suggests potential opportunities. Key support and resistance levels should guide your trading decisions.\n\n#TechnicalAnalysis #MarketAnalysis",
            ]
        },
        'instagram': {
            'motivational': [
                f"💪 {market_context}\n\n✨ Trade with PURPOSE, not emotion\n✨ Follow your PLAN, not your feelings\n✨ Manage RISK, build wealth\n\n#TradingLife #TradingCommunity #ForexTrading",
                f"🎯 {market_context}\n\n🔑 Success = Strategy + Discipline + Patience\n\nStop chasing trades. Start chasing consistency.\n\n#Trading #MondayMotivation #TradingJourney",
            ]
        }
    }
    
    # Select appropriate content
    platform_content = templates.get(platform, templates['twitter'])
    tone_content = platform_content.get(tone, platform_content.get('educational', ["Generated content"]))
    selected_content = tone_content[random.randint(0, len(tone_content) - 1)] if tone_content else market_context
    
    return {
        'content': selected_content,
        'platform': platform,
        'tone': tone,
        'sentiment': sentiment,
        'character_count': len(selected_content),
        'hashtag_suggestions': get_hashtags_for_sentiment(sentiment, platform)
    }


def get_hashtags_for_sentiment(sentiment, platform):
    """Get relevant hashtags based on sentiment and platform."""
    base_tags = ['#Trading', '#Forex', '#MarketAnalysis', '#TradingPsychology']
    
    sentiment_tags = {
        'bullish': ['#Bullish', '#UpTrend', '#BuyingPressure'],
        'bearish': ['#Bearish', '#DownTrend', '#SellingPressure'],
        'neutral': ['#Consolidation', '#RangeTrading', '#Patience']
    }
    
    platform_tags = {
        'twitter': ['#TradingCommunity', '#FX'],
        'linkedin': ['#Investing', '#FinancialMarkets'],
        'instagram': ['#TradingLife', '#TradingCommunity']
    }
    
    tags = base_tags + sentiment_tags.get(sentiment, []) + platform_tags.get(platform, [])
    return tags[:8]  # Return top 8 hashtags
