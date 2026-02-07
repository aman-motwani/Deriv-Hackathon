# AI Trading Analyst - Full Stack Web Application

A complete live-demoable AI-powered trading analyst system combining market intelligence, behavioral analysis, and content generation with a modern web interface.

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                 Frontend (React + Vite)                 │
│              localhost:5173 (Dev Server)                │
├─────────────────────────────────────────────────────────┤
│  • Market Intelligence Dashboard                        │
│  • Behavioral Insights Analysis                         │
│  • Social Content Generator                             │
│  • RAG Search Interface                                 │
└────────────────┬──────────────────────────────────────┘
                 │ HTTP/REST (Axios)
                 ▼
┌─────────────────────────────────────────────────────────┐
│             Backend API (FastAPI + Uvicorn)             │
│              localhost:8000                             │
├─────────────────────────────────────────────────────────┤
│  Routes:                                               │
│  • POST /api/v1/market-intelligence                     │
│  • POST /api/v1/behavioral-insights                     │
│  • POST /api/v1/generate-content                        │
│  • POST /api/v1/rag-query                               │
│  • POST /api/v1/upload-docs                             │
│  • GET /api/v1/rag-status                               │
│  • GET /health                                          │
└────────┬────────────────────────┬──────────────────────┘
         │                        │
         ▼                        ▼
   ┌──────────────┐        ┌───────────────┐
   │  SQLite DB   │        │  ChromaDB     │
   │ (Sessions,   │        │ (Vector Docs) │
   │  Trades)     │        │               │
   └──────────────┘        └───────────────┘
         │                        │
         ▼                        ▼
  ./data/db/               ./data/chroma/
```

## Technology Stack

### Frontend
- **React 18.2.0** - UI library
- **Vite 5.0.0** - Build tool & dev server
- **Axios 1.6.0** - HTTP client
- **Recharts 2.10.0** - Chart visualizations
- **Lucide React 0.294.0** - Icon library

### Backend
- **FastAPI 0.104.0+** - Modern async web framework
- **Uvicorn 0.24.0+** - ASGI server
- **SQLAlchemy 2.0.0+** - ORM for database
- **Pydantic 2.5.0+** - Data validation

### AI & ML
- **ChromaDB 0.4.0+** - Vector embedding database
- **sentence-transformers 2.2.0+** - Semantic embeddings
- **OpenAI API 1.3.0+** - GPT-3.5-turbo LLM
- **NumPy 1.26.0+** - Numerical operations

### Storage
- **SQLite** - Persistent relational database
- **ChromaDB** - Vector similarity search

## Project Structure

```
Deriv-Hackathon/
├── frontend/                    # React + Vite web app
│   ├── package.json            # Dependencies
│   ├── vite.config.js          # Vite configuration + API proxy
│   └── src/
│       ├── App.jsx             # Main component (tab navigation)
│       ├── App.css             # Dashboard styling
│       └── components/
│           ├── MarketIntelligence.jsx
│           ├── BehavioralInsights.jsx
│           ├── ContentGeneration.jsx
│           └── RAGQuery.jsx
│
├── backend/                     # FastAPI + ChromaDB + SQLAlchemy
│   ├── requirements.txt         # Python dependencies
│   ├── main.py                 # FastAPI app initialization
│   ├── .env.example            # Configuration template
│   └── app/
│       ├── database.py         # SQLAlchemy setup
│       ├── models.py           # SQLAlchemy models (Session, MarketAnalysis, Trade, Document)
│       ├── rag.py              # ChromaDB integration
│       ├── llm.py              # OpenAI API integration
│       └── routes/
│           ├── market_routes.py
│           ├── behavioral_routes.py
│           ├── content_routes.py
│           └── rag_routes.py
│
├── data/
│   ├── docs/                   # Markdown documentation for RAG
│   │   ├── trading_fundamentals.md
│   │   └── technical_strategies.md
│   ├── db/                     # SQLite database location
│   └── chroma/                 # ChromaDB vector store
│
└── README.md
```

## Installation & Setup

### Prerequisites
- **Python 3.9+** (for backend)
- **Node.js 16+** (for frontend)
- **OpenAI API Key** (for LLM features)

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your OpenAI API key
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Optional: Start dev server (see Running the App below)
npm run dev
```

## Running the Application

### Terminal 1: Start Backend API Server
```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
INFO:     Loading RAG documents from data/docs/...
```

### Terminal 2: Start Frontend Dev Server
```bash
cd frontend
npm run dev
```

Expected output:
```
VITE v5.0.0  ready in 234 ms

➜  Local:   http://localhost:5173/
```

### Access the Application
Open browser and navigate to: **http://localhost:5173**

## API Endpoints

### 1. Market Intelligence
```bash
POST /api/v1/market-intelligence
Content-Type: application/json

{
  "instrument": "EURUSD",
  "timeframe": "1h",
  "recent_data": [
    [0, 1.0950, 1.0955, 1.0945, 1.0952, 100000],
    [1, 1.0952, 1.0957, 1.0948, 1.0955, 110000]
    ...
  ]
}

Response:
{
  "technical_indicators": {
    "sma_10": 1.0952,
    "rsi": 65.3,
    "atr": 0.00045,
    "momentum": 120
  },
  "patterns": ["Higher High and Higher Low", "RSI Overbought"],
  "risk_assessment": {...},
  "explanation": "The market is showing bullish momentum..."
}
```

### 2. Behavioral Insights
```bash
POST /api/v1/behavioral-insights
Content-Type: application/json

{
  "trader_behavior": {
    "win_rate": 0.58,
    "avg_win": 150,
    "avg_loss": 100,
    "trades_per_week": 15,
    "holding_time_avg_hours": 6
  },
  "recent_trades": []
}

Response:
{
  "summary_metrics": {
    "expectancy": 45.5,
    "profit_factor": 1.87,
    "trading_frequency": "Active"
  },
  "insights": [...],
  "recommendation": "Your win rate is solid..."
}
```

### 3. Content Generation
```bash
POST /api/v1/generate-content
Content-Type: application/json

{
  "market_context": "EURUSD breaks above 1.1050",
  "sentiment": "bullish",
  "tone": "educational",
  "platform": "twitter"
}

Response:
{
  "content": "🚀 EURUSD just broke above 1.1050!...",
  "platform": "twitter",
  "tone": "educational",
  "sentiment": "bullish",
  "hashtags": ["#Forex", "#Trading", "#EURUSD"],
  "character_count": 280
}
```

### 4. RAG Query
```bash
POST /api/v1/rag-query
Content-Type: application/json

{
  "query": "What are the key technical indicators?",
  "n_results": 3
}

Response:
{
  "answer": "The key technical indicators include...",
  "sources": [
    "From trading_fundamentals.md: Moving averages help identify trends...",
    "From technical_strategies.md: RSI is useful for identifying oversold/overbought..."
  ]
}
```

### 5. Upload Documents
```bash
POST /api/v1/upload-docs
Content-Type: application/json

{
  "filename": "my_strategy.md",
  "content": "# My Trading Strategy..."
}

Response:
{
  "success": true,
  "message": "Document added to RAG system",
  "document_count": 3
}
```

### 6. RAG Status
```bash
GET /api/v1/rag-status

Response:
{
  "document_count": 2,
  "documents": [
    "trading_fundamentals.md",
    "technical_strategies.md"
  ],
  "ready": true
}
```

### 7. Health Check
```bash
GET /health

Response:
{
  "status": "ok",
  "database": "connected",
  "rag_system": "ready"
}
```

## Features

### 📊 Market Intelligence
- **Technical Analysis**: SMA, RSI, ATR, Momentum calculations
- **Pattern Recognition**: Identify trending patterns and support/resistance
- **Risk Assessment**: Volatility and drawdown analysis
- **AI Explanation**: GPT-3.5-turbo generated market insights

### 🧠 Behavioral Insights
- **Performance Metrics**: Win rate, profit factor, expectancy calculation
- **Trading Frequency**: Assess overtrading and optimal trade pace
- **Risk Profile**: Analyze risk/reward ratios
- **Personalized Recommendations**: LLM-generated trading advice

### 📱 Content Generation
- **Multi-Platform**: Twitter, LinkedIn, Instagram
- **Tone Customization**: Educational, analytical, motivational, alert
- **Smart Hashtags**: Platform-appropriate hashtag generation
- **Character Optimization**: Fits platform constraints

### 🔍 RAG (Retrieval-Augmented Generation)
- **Semantic Search**: Find relevant trading content using embeddings
- **LLM-Enhanced Answers**: Combine retrieved documents with GPT-3.5-turbo
- **Vector Embeddings**: all-MiniLM-L6-v2 transformer model
- **Document Management**: Upload and index custom markdown files

## Configuration

### Environment Variables (.env)
```
# OpenAI API Configuration
OPENAI_API_KEY=sk-...

# Database (auto-created if not exists)
DATABASE_URL=sqlite:///./data/db/trading_analyst.db

# Server
HOST=0.0.0.0
PORT=8000
DEBUG=true
```

## Development Workflow

### Adding a New Feature

1. **Backend**: Add endpoint in `backend/app/routes/your_routes.py`
2. **Frontend**: Create component in `frontend/src/components/YourComponent.jsx`
3. **Database**: Update `backend/app/models.py` if needed
4. **API**: Test new endpoint with curl or Postman
5. **Integration**: Connect component to API and test

### Testing the Backend

```bash
# Start backend server
cd backend
python -m uvicorn app.main:app --reload

# In another terminal, test endpoints
curl -X POST http://localhost:8000/api/v1/market-intelligence \
  -H "Content-Type: application/json" \
  -d '{"instrument":"EURUSD","timeframe":"1h","recent_data":[]}'
```

## Database Schema

### Sessions Table
```sql
CREATE TABLE sessions (
  id INTEGER PRIMARY KEY,
  user_id TEXT,
  session_date TIMESTAMP,
  notes TEXT,
  created_at TIMESTAMP
);
```

### Market Analysis Table
```sql
CREATE TABLE market_analysis (
  id INTEGER PRIMARY KEY,
  session_id INTEGER,
  instrument TEXT,
  timeframe TEXT,
  indicators JSON,
  patterns JSON,
  created_at TIMESTAMP
);
```

### Trades Table
```sql
CREATE TABLE trades (
  id INTEGER PRIMARY KEY,
  session_id INTEGER,
  symbol TEXT,
  entry_price FLOAT,
  exit_price FLOAT,
  win_loss FLOAT,
  created_at TIMESTAMP
);
```

### Documents Table
```sql
CREATE TABLE documents (
  id INTEGER PRIMARY KEY,
  filename TEXT,
  content TEXT,
  embedding_id TEXT,
  created_at TIMESTAMP
);
```

## RAG System Details

### Embedding Model
- **Model**: `all-MiniLM-L6-v2` from sentence-transformers
- **Dimensions**: 384
- **Speed**: ~1000 sequences/second

### ChromaDB Configuration
- **Type**: Persistent client
- **Path**: `./data/chroma/`
- **Collection**: `trading_docs`
- **Similarity Metric**: Cosine distance

### Document Loading
Documents are automatically loaded from `data/docs/` on backend startup. To add custom documents:

1. Add `.md` file to `data/docs/`
2. Use `/api/v1/upload-docs` endpoint
3. Or restart backend (auto-loads all files)

## Performance Considerations

### Frontend Optimization
- Vite provides fast HMR (Hot Module Replacement)
- Component lazy-loading for large apps
- CSS modules for scoped styling

### Backend Optimization
- FastAPI async endpoints for I/O operations
- SQLAlchemy connection pooling
- ChromaDB in-memory caching

### LLM Optimization
- gpt-3.5-turbo for speed (vs gpt-4)
- Streaming responses for long content (can be added)
- Token count limits to reduce costs

## Common Issues & Solutions

### Issue: "OPENAI_API_KEY not found"
**Solution**: Create `.env` file with your API key:
```bash
cp backend/.env.example backend/.env
# Edit and add your OPENAI_API_KEY
```

### Issue: "Cannot find module 'axios'"
**Solution**: Install frontend dependencies:
```bash
cd frontend
npm install
```

### Issue: "Connection refused: localhost:8000"
**Solution**: Ensure backend is running:
```bash
cd backend
python -m uvicorn app.main:app --reload
```

### Issue: "ChromaDB collection not found"
**Solution**: Backend auto-creates on startup. Check `data/docs/` for markdown files.

## Future Enhancements

- [ ] User authentication with JWT
- [ ] Trade journal with tagging
- [ ] Backtesting engine integration
- [ ] Real-time data from Deriv API
- [ ] WebSocket for live updates
- [ ] Advanced charting (TradingView API)
- [ ] Multi-user collaboration
- [ ] Mobile app (React Native)
- [ ] Performance analytics dashboard
- [ ] Custom strategy backtester

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
1. Check the [Common Issues](#common-issues--solutions) section
2. Review API endpoint documentation
3. Check backend logs for error messages
4. Verify all dependencies installed: `pip list` and `npm list`

## Contributing

Pull requests welcome! Please ensure:
- Code follows existing style
- All features have tests
- Documentation is updated
- No API keys in commits

---

**Last Updated**: 2024  
**Version**: 2.0  
**Status**: Production Ready
