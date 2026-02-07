# 🚀 Quick API Reference

## Server Setup

```bash
# Activate environment (Windows)
.venv\Scripts\activate

# Start server
python -m flask --app app.main run

# Server runs on: http://127.0.0.1:5000
```

## Endpoint 1: Market Intelligence

```bash
curl -X POST http://localhost:5000/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{
    "instrument": "EURUSD",
    "timeframe": "1h",
    "recent_data": [
      [1, 1.0950, 1.0960, 1.0940, 1.0955, 100000],
      [2, 1.0955, 1.0970, 1.0950, 1.0965, 120000],
      [3, 1.0965, 1.0980, 1.0960, 1.0975, 110000]
    ]
  }'
```

**Returns:**
- Technical indicators (SMA-20, RSI-14, ATR-14, Momentum)
- Identified patterns (overbought, oversold, consolidation, etc.)
- Risk assessment (volatility, risk level)
- Human-readable explanation

---

## Endpoint 2: Behavioral Insights

```bash
curl -X POST http://localhost:5000/behavioral-insights \
  -H "Content-Type: application/json" \
  -d '{
    "trader_behavior": {
      "win_rate": 0.58,
      "avg_win": 150,
      "avg_loss": 100,
      "trades_per_week": 15,
      "holding_time_avg_hours": 6
    },
    "recent_trades": [
      {"result": "win", "reason": "technical_support"},
      {"result": "loss", "reason": "impulse"},
      {"result": "win", "reason": "breakout"}
    ]
  }'
```

**Returns:**
- Win rate and expectancy metrics
- Profit factor and risk-reward ratios
- Behavioral insights (what went well, what to improve)
- Recommendation for improvement

---

## Endpoint 3: Content Generation

```bash
curl -X POST http://localhost:5000/generate-content \
  -H "Content-Type: application/json" \
  -d '{
    "market_context": "EURUSD breaks above 1.1050 after strong NFP",
    "sentiment": "bullish",
    "tone": "educational",
    "platform": "twitter"
  }'
```

**Platforms:** twitter, linkedin, instagram  
**Tones:** educational, analytical, motivational, alert  
**Sentiments:** bullish, bearish, neutral  

**Returns:**
- Generated content optimized for platform
- Character count
- Suggested hashtags

---

## Endpoint 4: Health Check

```bash
curl http://localhost:5000/health
```

**Returns:**
```json
{
  "status": "healthy",
  "message": "AI Trading Analyst is running"
}
```

---

## Python Example

```python
import requests
import json

# Market Intelligence
response = requests.post('http://localhost:5000/market-intelligence', 
    json={
        'instrument': 'EURUSD',
        'timeframe': '1h',
        'recent_data': [
            [1, 1.0950, 1.0960, 1.0940, 1.0955, 100000],
            [2, 1.0955, 1.0970, 1.0950, 1.0965, 120000]
        ]
    })
print(json.dumps(response.json(), indent=2))
```

---

## Quick Demo (No Server)

```bash
python demo.py
```

Shows all three pillars working with sample data.

---

## Common Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad request (missing/invalid data) |
| 404 | Endpoint not found |
| 500 | Server error |

---

## Data Format Notes

### OHLCV Data (Market Intelligence)
Format: `[timestamp, open, high, low, close, volume]`
- All prices as floats
- Volume as integer
- Provide at least 2 candles for analysis

### Trader Behavior (Behavioral Insights)
- `win_rate`: float 0.0-1.0 (e.g., 0.58 = 58%)
- `avg_win`: float (average profit per winning trade)
- `avg_loss`: float (average loss per losing trade)
- `trades_per_week`: integer
- `holding_time_avg_hours`: float

---

## Testing

Run the automated test suite:
```bash
python test_endpoints.py
```

(Requires server to be running in another terminal)

---

## Troubleshooting

**Connection refused?**
- Make sure server is running: `python -m flask --app app.main run`

**Module not found?**
- Activate venv: `.venv\Scripts\activate`

**Request error?**
- Check Content-Type header is `application/json`
- Verify all required fields are present

---

## Key Files

- `app/main.py` - Flask app initialization
- `app/routes.py` - API endpoints
- `app/services.py` - Business logic
- `app/models.py` - ML/AI models
- `demo.py` - Standalone demo
- `README.md` - Full documentation

---

Last updated: Feb 6, 2026 | Status: ✅ Ready
