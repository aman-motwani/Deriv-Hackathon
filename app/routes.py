from flask import Blueprint, request, jsonify
from app.services import (
    analyze_market_data,
    analyze_behavioral_patterns,
    generate_social_content
)

routes = Blueprint('routes', __name__)


@routes.route('/market-intelligence', methods=['POST'])
def market_intelligence():
    """Analyze market data and provide intelligent explanations.
    
    Request JSON:
    {
        "instrument": "EURUSD",
        "timeframe": "1h",
        "recent_data": [[timestamp, open, high, low, close, volume], ...]
    }
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        instrument = data.get('instrument', 'UNKNOWN')
        timeframe = data.get('timeframe', '1h')
        recent_data = data.get('recent_data', [])
        
        # Analyze market data
        insights = analyze_market_data(instrument, timeframe, recent_data)
        
        return jsonify({
            'success': True,
            'instrument': instrument,
            'timeframe': timeframe,
            'insights': insights,
            'pillar': 'Market Intelligence'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e), 'status': 400}), 400


@routes.route('/behavioral-insights', methods=['POST'])
def behavioral_insights():
    """Analyze trading behavior and provide psychological insights.
    
    Request JSON:
    {
        "trader_behavior": {
            "win_rate": 0.55,
            "avg_win": 150,
            "avg_loss": 120,
            "trades_per_week": 20,
            "holding_time_avg_hours": 4
        },
        "recent_trades": [
            {"result": "win", "reason": "technical_support"},
            {"result": "loss", "reason": "impulse"}
        ]
    }
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        trader_behavior = data.get('trader_behavior', {})
        recent_trades = data.get('recent_trades', [])
        
        # Analyze behavioral patterns
        analysis = analyze_behavioral_patterns(trader_behavior, recent_trades)
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'pillar': 'Behavioral Insights'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e), 'status': 400}), 400


@routes.route('/generate-content', methods=['POST'])
def generate_content():
    """Generate social media content based on market insights.
    
    Request JSON:
    {
        "market_context": "EURUSD breaks above 1.1050 after strong NFP",
        "sentiment": "bullish",
        "tone": "educational",
        "platform": "twitter"
    }
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        market_context = data.get('market_context', '')
        sentiment = data.get('sentiment', 'neutral')
        tone = data.get('tone', 'educational')
        platform = data.get('platform', 'twitter')
        
        # Generate content
        content = generate_social_content(market_context, sentiment, tone, platform)
        
        return jsonify({
            'success': True,
            'content': content,
            'platform': platform,
            'pillar': 'Social Content Generation'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e), 'status': 400}), 400