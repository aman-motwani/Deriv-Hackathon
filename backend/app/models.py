"""SQLAlchemy models for the application."""

from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    """User model for authentication."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    account_balance = Column(Float, default=10000.0)
    total_pnl = Column(Float, default=0.0)
    
    sessions = relationship("Session", back_populates="user")
    trades = relationship("Trade", back_populates="user")
    watched_symbols = relationship("WatchedSymbol", back_populates="user")


class Session(Base):
    """User session model."""
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    session_date = Column(DateTime, default=datetime.utcnow)
    notes = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="sessions")
    analyses = relationship("MarketAnalysis", back_populates="session")
    trades = relationship("Trade", back_populates="session")


class MarketAnalysis(Base):
    """Market analysis results."""
    __tablename__ = "market_analyses"

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    instrument = Column(String)
    timeframe = Column(String)
    analysis_data = Column(Text)  # JSON stored as text
    created_at = Column(DateTime, default=datetime.utcnow)
    
    session = relationship("Session", back_populates="analyses")


class Trade(Base):
    """Trade record model."""
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    session_id = Column(Integer, ForeignKey("sessions.id"), nullable=True)
    instrument = Column(String)
    entry_price = Column(Float)
    exit_price = Column(Float, nullable=True)
    pnl = Column(Float, nullable=True)
    status = Column(String, default="open")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    session = relationship("Session", back_populates="trades")
    user = relationship("User", back_populates="trades")


class WatchedSymbol(Base):
    """Watched symbols model."""
    __tablename__ = "watched_symbols"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symbol = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="watched_symbols")


class Document(Base):
    """Document model for RAG system."""
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)
    source = Column(String)  # File path or source
    embedding_id = Column(String)  # Reference to ChromaDB
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
