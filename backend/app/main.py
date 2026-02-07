"""FastAPI application for AI Trading Analyst."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Import routers
from .routes import market_routes, behavioral_routes, content_routes, rag_routes, auth_routes

# Initialize database
from .database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app lifecycle - startup and shutdown."""
    # Startup
    init_db()
    yield
    # Shutdown
    pass


app = FastAPI(
    title="AI Trading Analyst",
    description="Market Intelligence, Behavioral Insights, and Social Content Generation",
    version="2.0.0",
    lifespan=lifespan
)

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_routes.router, tags=["Authentication"])
app.include_router(market_routes.router, prefix="/api/v1", tags=["Market Intelligence"])
app.include_router(behavioral_routes.router, prefix="/api/v1", tags=["Behavioral Insights"])
app.include_router(content_routes.router, prefix="/api/v1", tags=["Content Generation"])
app.include_router(rag_routes.router, prefix="/api/v1", tags=["RAG & LLM"])


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "2.0.0",
        "message": "AI Trading Analyst API is running"
    }


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "AI Trading Analyst",
        "version": "2.0.0",
        "endpoints": {
            "market_intelligence": "/api/v1/market-intelligence",
            "behavioral_insights": "/api/v1/behavioral-insights",
            "content_generation": "/api/v1/generate-content",
            "rag_query": "/api/v1/rag-query",
            "upload_docs": "/api/v1/upload-docs",
            "health": "/health"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
