#!/usr/bin/env python
"""
Quick Demo: AI Trading Analyst MVP - Testing the three pillars locally
without running a server.
"""

import json
from app.services import (
    analyze_market_data,
    analyze_behavioral_patterns,
    generate_social_content
)

def demo_market_intelligence():
    """Demo: Market Intelligence Analysis"""
    print("\n" + "="*70)
    print("PILLAR 1: MARKET INTELLIGENCE")
    print("="*70)
    
    # Sample OHLCV data
    recent_data = [
        [1, 1.0950, 1.0960, 1.0940, 1.0955, 100000],
        [2, 1.0955, 1.0970, 1.0950, 1.0965, 120000],
        [3, 1.0965, 1.0980, 1.0960, 1.0975, 110000],
        [4, 1.0975, 1.0985, 1.0970, 1.0982, 115000],
        [5, 1.0982, 1.0990, 1.0975, 1.0988, 125000],
        [6, 1.0988, 1.1000, 1.0985, 1.0995, 130000],
        [7, 1.0995, 1.1005, 1.0990, 1.1002, 118000],
        [8, 1.1002, 1.1010, 1.0998, 1.1008, 122000],
        [9, 1.1008, 1.1015, 1.1005, 1.1012, 125000],
        [10, 1.1012, 1.1020, 1.1008, 1.1018, 130000],
    ]
    
    result = analyze_market_data("EURUSD", "1h", recent_data)
    
    print(f"\nInstrument: {result['instrument']}")
    print(f"Timeframe: {result['timeframe']}")
    print(f"Data Points: {result['data_points_analyzed']}")
    
    print("\n📊 Technical Indicators:")
    indicators = result['technical_indicators']
    for key, value in indicators.items():
        print(f"  {key}: {value:.4f}" if isinstance(value, float) else f"  {key}: {value}")
    
    print("\n🎯 Identified Patterns:")
    for pattern in result['identified_patterns']:
        print(f"  • {pattern}")
    
    print("\n⚠️ Risk Assessment:")
    risk = result['risk_assessment']
    for key, value in risk.items():
        print(f"  {key}: {value}")
    
    print("\n💡 Explanation:")
    explanation = result['explanation']
    print(explanation)


def demo_behavioral_insights():
    """Demo: Behavioral Insights Analysis"""
    print("\n" + "="*70)
    print("PILLAR 2: BEHAVIORAL INSIGHTS")
    print("="*70)
    
    trader_behavior = {
        "win_rate": 0.58,
        "avg_win": 150,
        "avg_loss": 100,
        "trades_per_week": 15,
        "holding_time_avg_hours": 6
    }
    
    recent_trades = [
        {"result": "win", "reason": "technical_support"},
        {"result": "win", "reason": "breakout"},
        {"result": "loss", "reason": "early_exit"},
        {"result": "win", "reason": "trend_following"},
        {"result": "win", "reason": "risk_reward"},
        {"result": "loss", "reason": "overtrading"},
    ]
    
    result = analyze_behavioral_patterns(trader_behavior, recent_trades)
    
    print(f"\n📈 Summary Metrics:")
    metrics = result['summary_metrics']
    for key, value in metrics.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")
    
    print(f"\n🧠 Behavioral Insights:")
    for insight in result['behavioral_insights']:
        print(f"  {insight}")
    
    print(f"\n💬 Recommendation:")
    print(f"  {result['recommendation']}")


def demo_content_generation():
    """Demo: Social Content Generation"""
    print("\n" + "="*70)
    print("PILLAR 3: SOCIAL CONTENT GENERATION")
    print("="*70)
    
    platforms_and_tones = [
        ("twitter", "educational"),
        ("linkedin", "analytical"),
        ("instagram", "motivational"),
    ]
    
    market_context = "EURUSD breaks above 1.1050 after strong NFP data"
    
    for platform, tone in platforms_and_tones:
        print(f"\n📱 Platform: {platform.upper()} | Tone: {tone}")
        print("-" * 70)
        
        result = generate_social_content(
            market_context=market_context,
            sentiment="bullish",
            tone=tone,
            platform=platform
        )
        
        print(f"\nGenerated Content:")
        print(f"{result['content']}")
        print(f"\nCharacter Count: {result['character_count']}")
        print(f"Suggested Hashtags: {', '.join(result['hashtag_suggestions'][:5])}")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("🤖 AI TRADING ANALYST - MVP LIVE DEMO")
    print("="*70)
    
    try:
        demo_market_intelligence()
        demo_behavioral_insights()
        demo_content_generation()
        
        print("\n" + "="*70)
        print("✓ ALL PILLARS WORKING SUCCESSFULLY")
        print("="*70)
        print("\nTo start the Flask API server, run:")
        print("  python -m flask --app app.main run")
        print("\nAPI Endpoints:")
        print("  POST /market-intelligence       - Analyze market data")
        print("  POST /behavioral-insights       - Analyze trading behavior")
        print("  POST /generate-content          - Generate social content")
        print("  GET  /health                    - Health check")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
