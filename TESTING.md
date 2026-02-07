# AI Trading Analyst - Testing Guide

## System Testing Checklist

### Prerequisites
- Backend running on http://localhost:8000
- Frontend running on http://localhost:5173
- OpenAI API key configured in `backend/.env`

---

## 1. Backend Health Checks

### 1.1 Basic Health Endpoint
```bash
curl http://localhost:8000/health
```

**Expected Response (200):**
```json
{
  "status": "ok",
  "database": "connected",
  "rag_system": "ready"
}
```

### 1.2 Root Endpoint
```bash
curl http://localhost:8000/
```

**Expected Response (200):**
```json
{
  "message": "AI Trading Analyst API v1.0",
  "docs": "http://localhost:8000/docs"
}
```

### 1.3 API Docs (Interactive)
Visit: http://localhost:8000/docs
- Should see all endpoints listed with try-it-out buttons

---

## 2. RAG System Tests

### 2.1 Check RAG Status
```bash
curl http://localhost:8000/api/v1/rag-status
```

**Expected Response (200):**
```json
{
  "document_count": 2,
  "documents": [
    "trading_fundamentals.md",
    "technical_strategies.md"
  ],
  "ready": true
}
```

### 2.2 Basic RAG Query
```bash
curl -X POST http://localhost:8000/api/v1/rag-query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is RSI?",
    "n_results": 2
  }'
```

**Expected Response (200):**
```json
{
  "answer": "RSI (Relative Strength Index) is a momentum oscillator...",
  "sources": [
    "From trading_fundamentals.md: ...",
    "From technical_strategies.md: ..."
  ]
}
```

### 2.3 Complex RAG Query
```bash
curl -X POST http://localhost:8000/api/v1/rag-query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the best strategies for breakout trading?",
    "n_results": 3
  }'
```

---

## 3. Market Intelligence Tests

### 3.1 Basic Analysis (Minimal Data)
```bash
curl -X POST http://localhost:8000/api/v1/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{
    "instrument": "EURUSD",
    "timeframe": "1h",
    "recent_data": [
      [0, 1.0950, 1.0955, 1.0945, 1.0952, 100000],
      [1, 1.0952, 1.0960, 1.0948, 1.0958, 110000],
      [2, 1.0958, 1.0965, 1.0952, 1.0962, 120000]
    ]
  }'
```

**Expected Response (200):**
```json
{
  "technical_indicators": {
    "sma_10": 1.0957,
    "rsi": 65.5,
    "atr": 0.00068,
    "momentum": 0.00012
  },
  "patterns": ["Higher High and Higher Low"],
  "risk_assessment": {
    "volatility": "Medium",
    "trend_strength": "Strong"
  },
  "explanation": "The market is showing a strong uptrend..."
}
```

### 3.2 Analysis with Full Dataset
```bash
# Generate 20 candles of realistic data
curl -X POST http://localhost:8000/api/v1/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{
    "instrument": "GBPUSD",
    "timeframe": "4h",
    "recent_data": [
      [0, 1.2650, 1.2655, 1.2645, 1.2652, 150000],
      [1, 1.2652, 1.2665, 1.2648, 1.2660, 160000],
      [2, 1.2660, 1.2670, 1.2655, 1.2668, 170000],
      [3, 1.2668, 1.2675, 1.2660, 1.2670, 180000],
      [4, 1.2670, 1.2680, 1.2665, 1.2678, 190000],
      [5, 1.2678, 1.2682, 1.2672, 1.2680, 200000],
      [6, 1.2680, 1.2690, 1.2675, 1.2685, 210000],
      [7, 1.2685, 1.2695, 1.2680, 1.2692, 220000],
      [8, 1.2692, 1.2700, 1.2685, 1.2698, 230000],
      [9, 1.2698, 1.2705, 1.2690, 1.2702, 240000],
      [10, 1.2702, 1.2710, 1.2695, 1.2708, 250000],
      [11, 1.2708, 1.2715, 1.2700, 1.2712, 260000],
      [12, 1.2712, 1.2720, 1.2705, 1.2718, 270000],
      [13, 1.2718, 1.2722, 1.2710, 1.2720, 280000],
      [14, 1.2720, 1.2725, 1.2715, 1.2722, 290000],
      [15, 1.2722, 1.2720, 1.2710, 1.2715, 300000],
      [16, 1.2715, 1.2718, 1.2708, 1.2710, 310000],
      [17, 1.2710, 1.2712, 1.2700, 1.2705, 320000],
      [18, 1.2705, 1.2708, 1.2695, 1.2700, 330000],
      [19, 1.2700, 1.2705, 1.2690, 1.2702, 340000]
    ]
  }'
```

---

## 4. Behavioral Insights Tests

### 4.1 Profitable Trader Analysis
```bash
curl -X POST http://localhost:8000/api/v1/behavioral-insights \
  -H "Content-Type: application/json" \
  -d '{
    "trader_behavior": {
      "win_rate": 0.65,
      "avg_win": 250,
      "avg_loss": 100,
      "trades_per_week": 8,
      "holding_time_avg_hours": 12
    },
    "recent_trades": []
  }'
```

**Expected Response (200):**
```json
{
  "summary_metrics": {
    "expectancy": 92.5,
    "profit_factor": 2.6,
    "trading_frequency": "Moderate"
  },
  "insights": [
    "Your win rate is excellent (65%)...",
    "Your risk/reward ratio is favorable...",
    "Trading frequency is healthy..."
  ],
  "recommendation": "Your trading metrics are strong. Focus on..."
}
```

### 4.2 Struggling Trader Analysis
```bash
curl -X POST http://localhost:8000/api/v1/behavioral-insights \
  -H "Content-Type: application/json" \
  -d '{
    "trader_behavior": {
      "win_rate": 0.35,
      "avg_win": 80,
      "avg_loss": 150,
      "trades_per_week": 25,
      "holding_time_avg_hours": 2
    },
    "recent_trades": []
  }'
```

**Expected Response (200):**
```json
{
  "summary_metrics": {
    "expectancy": -57.5,
    "profit_factor": 0.47,
    "trading_frequency": "Very High"
  },
  "insights": [
    "Your win rate needs improvement (35%)...",
    "Your losses are larger than wins...",
    "Trading frequency is too high..."
  ],
  "recommendation": "Consider: 1) Taking fewer trades 2) Improving entries..."
}
```

---

## 5. Content Generation Tests

### 5.1 Bullish Twitter Post
```bash
curl -X POST http://localhost:8000/api/v1/generate-content \
  -H "Content-Type: application/json" \
  -d '{
    "market_context": "EURUSD breaks above major resistance at 1.1050 on strong NFP data",
    "sentiment": "bullish",
    "tone": "educational",
    "platform": "twitter"
  }'
```

**Expected Response (200):**
```json
{
  "content": "🚀 EURUSD just broke through 1.1050! This key level...",
  "platform": "twitter",
  "tone": "educational",
  "sentiment": "bullish",
  "hashtags": ["#Forex", "#EUR", "#EURUSD", "#TechnicalAnalysis"],
  "character_count": 278
}
```

### 5.2 Bearish LinkedIn Post
```bash
curl -X POST http://localhost:8000/api/v1/generate-content \
  -H "Content-Type: application/json" \
  -d '{
    "market_context": "Fed interest rate decision signals potential tightening. USD strengthens against majors.",
    "sentiment": "bearish",
    "tone": "analytical",
    "platform": "linkedin"
  }'
```

### 5.3 Instagram Story
```bash
curl -X POST http://localhost:8000/api/v1/generate-content \
  -H "Content-Type: application/json" \
  -d '{
    "market_context": "Quick scalp trade on GBPUSD, 2:1 risk reward",
    "sentiment": "neutral",
    "tone": "motivational",
    "platform": "instagram"
  }'
```

---

## 6. Frontend UI Tests

### 6.1 Market Intelligence Tab
1. Open http://localhost:5173
2. Click "📊 Market Intelligence" tab
3. Form should show:
   - Instrument input (default: EURUSD)
   - Timeframe dropdown
   - "📈 Generate Sample Data" button
   - "🔍 Analyze Market" button (disabled until data generated)
4. Click "Generate Sample Data"
5. Should show: "✓ 20 candles loaded"
6. Click "Analyze Market"
7. Should show loading spinner, then results with:
   - Technical Indicators section
   - Patterns Detected section
   - Risk Assessment section
   - Analysis explanation

### 6.2 Behavioral Insights Tab
1. Click "🧠 Behavioral Insights" tab
2. Form shows 5 input fields:
   - Win Rate (0-1)
   - Average Win ($)
   - Average Loss ($)
   - Trades Per Week
   - Avg Holding Time (hours)
3. Modify values (e.g., win_rate: 0.58)
4. Click "Analyze Behavior"
5. Results show:
   - Performance Metrics
   - Insights (bullet points)
   - Recommendation

### 6.3 Content Generation Tab
1. Click "📱 Content Generation" tab
2. Form shows:
   - Market Context textarea
   - Sentiment dropdown (bullish/bearish/neutral)
   - Tone dropdown (educational/analytical/motivational/alert)
   - Platform dropdown (twitter/linkedin/instagram)
3. Fill form with sample data
4. Click "Generate Content"
5. Results show:
   - Generated Content (full text)
   - Platform, Tone, Sentiment info
   - Hashtags (with badge styling)
   - Character count

### 6.4 RAG Search Tab
1. Click "🔍 RAG Search" tab
2. Form shows:
   - Question textarea
   - Number of Sources input
3. Enter: "What is a moving average?"
4. Click "Search Documentation"
5. Results show:
   - AI Answer
   - Sources Used (bulleted list)
   - Tip message

---

## 7. Error Handling Tests

### 7.1 Missing OpenAI Key
1. Remove `OPENAI_API_KEY` from `backend/.env`
2. Restart backend
3. Try any endpoint that uses LLM
4. Expected: Error message about missing API key

### 7.2 Invalid Request Data
```bash
curl -X POST http://localhost:8000/api/v1/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{"instrument":"EURUSD"}'
```
Expected: 422 Unprocessable Entity (missing required fields)

### 7.3 Backend Down
1. Stop backend
2. Try any API call from frontend
3. Expected: Network error displayed in UI
4. Restart backend
5. Should work again

### 7.4 Database Error
1. Delete `data/db/trading_analyst.db`
2. Restart backend
3. Expected: Database auto-created on startup
4. Make any API call
5. Should work normally

---

## 8. Performance Tests

### 8.1 Response Times (from fresh start)

| Endpoint | Expected Time | Notes |
|----------|---------------|-------|
| /health | <50ms | Local check |
| /api/v1/rag-status | <100ms | File read |
| /api/v1/rag-query | 1-3s | Embedding + LLM |
| /api/v1/market-intelligence | 500ms-2s | LLM only |
| /api/v1/behavioral-insights | 500ms-2s | LLM only |
| /api/v1/generate-content | 1-3s | LLM only |

### 8.2 Load Test (10 concurrent requests)
```bash
# Install Apache Bench (ab)
# macOS: brew install httpd
# Ubuntu: sudo apt-get install apache2-utils

ab -n 100 -c 10 http://localhost:8000/health
```

Expected: <1s avg response, no errors

---

## 9. Integration Tests (Full Workflow)

### 9.1 Complete User Flow
1. Open http://localhost:5173
2. Market tab: Generate data, analyze (see results)
3. Behavioral tab: Fill form, analyze (see metrics)
4. Content tab: Create Twitter post
5. RAG tab: Search for trading info
6. All tabs should work without errors

### 9.2 Multiple Rapid Requests
```bash
for i in {1..5}; do
  curl http://localhost:8000/health
done
```
Expected: All succeed

### 9.3 Long-Running Request
1. Content Generation with complex prompt
2. Should not timeout (default: 30s)
3. Response should be complete

---

## 10. Database Tests

### 10.1 Check Database Creation
```bash
# Check if file exists
ls -la data/db/
```
Expected: `trading_analyst.db` file present

### 10.2 Verify Tables
```bash
# SQLite CLI (if installed)
sqlite3 data/db/trading_analyst.db ".tables"
```
Expected: `sessions`, `market_analysis`, `trades`, `documents` tables

---

## 11. Vector Database Tests

### 11.1 Check ChromaDB Creation
```bash
# Check if directory exists
ls -la data/chroma/
```
Expected: ChromaDB files present

### 11.2 Verify Document Loading
```bash
curl http://localhost:8000/api/v1/rag-status
```
Expected: 2 documents listed

### 11.3 Semantic Search Quality
1. Query: "moving averages"
   - Should find trading_fundamentals.md
2. Query: "volatility breakout"
   - Should find technical_strategies.md
3. Query: "machine learning"
   - Should return no results or low similarity

---

## Troubleshooting During Testing

| Issue | Cause | Solution |
|-------|-------|----------|
| 502 Bad Gateway | Backend down | `python -m uvicorn app.main:app --reload` |
| 401 CORS errors | API proxy issue | Check vite.config.js proxy setting |
| Empty RAG results | No documents loaded | Check `data/docs/` folder |
| Slow responses | LLM rate limit | Reduce concurrent requests |
| Database locked | Concurrency issue | Restart backend |

---

## Success Criteria

✅ **All tests pass** if:
- All health endpoints return 200
- All 7 API endpoints respond correctly
- All 4 frontend tabs load and work
- Forms submit without errors
- Results display correctly
- RAG system finds relevant documents
- No console errors or warnings

---

## Sign-Off

- [ ] Backend health checks pass
- [ ] RAG system functional
- [ ] All 4 API endpoints working
- [ ] Frontend UI responsive
- [ ] Error handling graceful
- [ ] Performance acceptable
- [ ] Database initialized
- [ ] Ready for production

**Testing Date**: ___________  
**Tester**: ___________  
**Status**: ✅ PASSED / ❌ FAILED
