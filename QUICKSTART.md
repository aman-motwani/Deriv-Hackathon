# Quick Start Guide

## 5-Minute Setup

### Step 1: Backend Setup
```bash
# Navigate to backend
cd backend

# Create virtual environment (optional)
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy .env template and add your OpenAI key
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=sk-your-key-here
```

### Step 2: Frontend Setup
```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install
```

### Step 3: Start Servers

**Terminal 1 - Backend:**
```bash
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
INFO:     Loading RAG documents from data/docs/...
INFO:     RAG system ready with 2 documents
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

You should see:
```
VITE v5.0.0  ready in 234 ms
Local:   http://localhost:5173/
```

### Step 4: Open in Browser
Navigate to: **http://localhost:5173**

## What You'll See

### Dashboard with 4 Tabs:

1. **📊 Market Intelligence**
   - Input: Instrument, timeframe
   - Button: "Generate Sample Data" (creates 20 candles)
   - Output: Technical indicators, patterns, risk assessment

2. **🧠 Behavioral Insights**
   - Input: Trading metrics (win rate, avg win/loss, etc.)
   - Output: Performance metrics, insights, recommendations

3. **📱 Content Generation**
   - Input: Market context, sentiment, tone, platform
   - Output: Generated social media post with hashtags

4. **🔍 RAG Search**
   - Input: Question about trading
   - Output: AI answer + sources from loaded documents

## Testing the API Directly

```bash
# Test backend health
curl http://localhost:8000/health

# Test RAG status
curl http://localhost:8000/api/v1/rag-status

# Test market intelligence
curl -X POST http://localhost:8000/api/v1/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{
    "instrument": "EURUSD",
    "timeframe": "1h",
    "recent_data": [[0, 1.0950, 1.0955, 1.0945, 1.0952, 100000]]
  }'
```

## Troubleshooting

### "OPENAI_API_KEY not set"
Add your key to `backend/.env`:
```
OPENAI_API_KEY=sk-your-api-key-here
```

### "Cannot find module 'axios'"
Run: `cd frontend && npm install`

### "Connection refused: localhost:8000"
Make sure backend is running: `cd backend && python -m uvicorn app.main:app --reload`

### "Port 5173/8000 already in use"
Change port in command:
```bash
# Frontend on different port
npm run dev -- --port 5174

# Backend on different port
python -m uvicorn app.main:app --port 8001
```

## Architecture

```
React Frontend (Vite)
    ↓ (Axios)
FastAPI Backend
    ├→ ChromaDB (RAG)
    ├→ SQLite (Data)
    └→ OpenAI (LLM)
```

## Files Structure

- `frontend/src/` - React components
- `backend/app/` - FastAPI app
- `backend/app/routes/` - API endpoints
- `data/docs/` - Markdown docs (for RAG)
- `data/db/` - SQLite database (auto-created)
- `data/chroma/` - ChromaDB vector store (auto-created)

## Next Steps

1. ✅ Set up and run both servers
2. 📝 Test all 4 dashboard views
3. 🧠 Query the RAG system with trading questions
4. 📊 Analyze your own trading data
5. 🔧 Customize strategies and prompts
6. 📚 Add more documentation files to `data/docs/`

## Performance Tips

- Backend response time: ~500ms-2s (depends on OpenAI API)
- Frontend rendering: instant (React)
- RAG search: ~100ms (ChromaDB + embeddings)
- Content generation: ~1-2 seconds (OpenAI API)

## Production Deployment

For production, you'll need to:

1. **Backend**: Use gunicorn or Kubernetes
2. **Frontend**: Build with `npm run build`, serve static files
3. **Database**: Migrate to PostgreSQL for multi-user
4. **RAG**: Use managed ChromaDB or Pinecone
5. **Secrets**: Use environment variables or secret manager
6. **Monitoring**: Add logging and error tracking

---

**Ready to trade? Start the servers and begin analyzing!** 🚀
