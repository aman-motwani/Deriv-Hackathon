# 🤖 AI Trading Analyst for Deriv - MVP

A minimal but realistic MVP that demonstrates an AI-powered trading analyst with three core pillars: **Market Intelligence**, **Behavioral Insights**, and **Social Content Generation**.

## 📋 Overview

This application provides traders and analysts with:

1. **Market Intelligence** 📊 - Technical analysis and market explanations
   - Calculates technical indicators (SMA, RSI, ATR, Momentum)
   - Identifies trading patterns
   - Assesses risk-reward dynamics
   - Provides human-readable market explanations

2. **Behavioral Insights** 🧠 - Trading psychology and pattern analysis
   - Analyzes win rates and risk-reward ratios
   - Evaluates trading frequency and holding time
   - Provides psychological insights and recommendations
   - Calculates expectancy and profit factor

3. **Social Content Generation** 📱 - Platform-specific content creation
   - Generates trading-focused social media content
   - Supports multiple platforms (Twitter, LinkedIn, Instagram)
   - Adapts tone (educational, analytical, motivational, alert)
   - Suggests relevant hashtags

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- Virtual Environment (venv)

### Installation

```bash
# Clone the repository
cd Deriv-Hackathon

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Run the Demo (No Server Required)

```bash
python demo.py
```

This runs a live demonstration of all three pillars working locally.

### Start the Flask API Server

```bash
python -m flask --app app.main run
```

Server runs on `http://127.0.0.1:5000`

## 📡 API Endpoints

### 1. Market Intelligence
**POST** `/market-intelligence`

Analyze market data and receive technical analysis with explanations.

**Request:**
```json
{
  "instrument": "EURUSD",
  "timeframe": "1h",
  "recent_data": [
    [timestamp, open, high, low, close, volume],
    ...
  ]
}
```

**Response:**
```json
{
  "success": true,
  "instrument": "EURUSD",
  "timeframe": "1h",
  "insights": {
    "technical_indicators": {...},
    "identified_patterns": [...],
    "risk_assessment": {...},
    "explanation": "..."
  },
  "pillar": "Market Intelligence"
}
```

### 2. Behavioral Insights
**POST** `/behavioral-insights`

Analyze trading behavior and receive psychological insights.

**Request:**
```json
{
  "trader_behavior": {
    "win_rate": 0.58,
    "avg_win": 150,
    "avg_loss": 100,
    "trades_per_week": 15,
    "holding_time_avg_hours": 6
  },
  "recent_trades": [
    {"result": "win", "reason": "technical_support"},
    {"result": "loss", "reason": "impulse"}
  ]
}
```

**Response:**
```json
{
  "success": true,
  "analysis": {
    "summary_metrics": {...},
    "behavioral_insights": [...],
    "recommendation": "..."
  },
  "pillar": "Behavioral Insights"
}
```

### 3. Content Generation
**POST** `/generate-content`

Generate platform-specific social media content.

**Request:**
```json
{
  "market_context": "EURUSD breaks above 1.1050 after strong NFP",
  "sentiment": "bullish",
  "tone": "educational",
  "platform": "twitter"
}
```

**Response:**
```json
{
  "success": true,
  "content": {
    "content": "Generated content here...",
    "platform": "twitter",
    "tone": "educational",
    "character_count": 146,
    "hashtag_suggestions": [...]
  },
  "pillar": "Social Content Generation"
}
```

### 4. Health Check
**GET** `/health`

Verify the API is running.

**Response:**
```json
{
  "status": "healthy",
  "message": "AI Trading Analyst is running"
}
```

## 📁 Project Structure

```
Deriv-Hackathon/
├── app/
│   ├── __init__.py           # Package initialization
│   ├── main.py               # Flask app factory and entry point
│   ├── routes.py             # API endpoint definitions
│   ├── models.py             # AI/ML models (technical indicators, patterns)
│   ├── services.py           # Business logic and data processing
│   └── utils.py              # Utility functions
├── demo.py                   # Standalone demo (no server needed)
├── test_endpoints.py         # API endpoint tests
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## 🛠️ Technologies Used

- **Framework:** Flask 3.1.2
- **Data Processing:** pandas 3.0.0, NumPy 2.4.2
- **ML:** scikit-learn 1.8.0, SciPy 1.17.0
- **HTTP:** requests 2.32.5
- **Python:** 3.13.11

## 📊 Example Usage

### Using Python Requests

```python
import requests
import json

# Market Intelligence
response = requests.post('http://localhost:5000/market-intelligence', json={
    'instrument': 'EURUSD',
    'timeframe': '1h',
    'recent_data': [[1, 1.0950, 1.0960, 1.0940, 1.0955, 100000], ...]
})
print(json.dumps(response.json(), indent=2))

# Behavioral Insights
response = requests.post('http://localhost:5000/behavioral-insights', json={
    'trader_behavior': {
        'win_rate': 0.58,
        'avg_win': 150,
        'avg_loss': 100,
        'trades_per_week': 15,
        'holding_time_avg_hours': 6
    },
    'recent_trades': [...]
})
print(json.dumps(response.json(), indent=2))

# Content Generation
response = requests.post('http://localhost:5000/generate-content', json={
    'market_context': 'EURUSD breaks above 1.1050',
    'sentiment': 'bullish',
    'tone': 'educational',
    'platform': 'twitter'
})
print(json.dumps(response.json(), indent=2))
```

### Using cURL

```bash
# Market Intelligence
curl -X POST http://localhost:5000/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{"instrument":"EURUSD","timeframe":"1h","recent_data":[[1,1.0950,1.0960,1.0940,1.0955,100000]]}'

# Behavioral Insights
curl -X POST http://localhost:5000/behavioral-insights \
  -H "Content-Type: application/json" \
  -d '{"trader_behavior":{"win_rate":0.58,"avg_win":150,"avg_loss":100,"trades_per_week":15,"holding_time_avg_hours":6},"recent_trades":[]}'

# Content Generation
curl -X POST http://localhost:5000/generate-content \
  -H "Content-Type: application/json" \
  -d '{"market_context":"EURUSD breaks above 1.1050","sentiment":"bullish","tone":"educational","platform":"twitter"}'

# Health Check
curl http://localhost:5000/health
```

## 🎯 Key Features

✓ **Technical Analysis:** SMA, RSI, ATR, Momentum calculations  
✓ **Pattern Recognition:** Automatic identification of trading patterns  
✓ **Risk Assessment:** Volatility analysis and risk-reward evaluation  
✓ **Behavioral Analysis:** Win rate, profit factor, and psychology insights  
✓ **Content Generation:** Multi-platform, tone-aware social media content  
✓ **RESTful API:** Easy integration with other systems  
✓ **Error Handling:** Comprehensive error responses  
✓ **Demo Mode:** Run without server for quick testing  

## 📝 Notes

- This MVP focuses on **understanding and support** rather than predictions
- All technical analysis is for **educational purposes**
- Users should always apply **proper risk management**
- The application uses **dummy data** for demonstration
- Future versions can integrate real market data APIs and advanced ML models

## 🔄 Future Enhancements

- Real market data integration (Alpha Vantage, Yahoo Finance)
- WebSocket support for live updates
- Advanced ML models (LSTM, Transformers)
- Database persistence
- User authentication and trading history tracking
- Mobile app integration
- Backtesting framework
- Advanced risk analytics

## 📄 License

This project is created for the Deriv Hackathon.

## 🤝 Support

For questions or issues, please refer to the project documentation or contact the development team.
Repo made for the project coded for Deriv AI Talent Sprint x LabLab AI Hackathon by Aman Motwani, Team : Table For One.
