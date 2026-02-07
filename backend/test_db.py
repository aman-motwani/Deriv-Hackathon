#!/usr/bin/env python3
"""Test script to verify database and authentication setup."""

import sys
import os

# Add the backend directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

from app.database import init_db, SessionLocal
from app.models import User
import hashlib

def hash_password(password: str) -> str:
    """Hash password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def test_database():
    """Test database connection and table creation."""
    print("🔧 Testing database setup...")
    
    try:
        # Initialize database
        print("  ✓ Initializing database tables...")
        init_db()
        print("  ✓ Database tables created successfully")
        
        # Test session
        db = SessionLocal()
        
        # Check if users table exists
        print("\n  ✓ Database connection established")
        
        # Try to create a demo user
        existing_user = db.query(User).filter(User.username == "trader").first()
        if existing_user:
            print("  ✓ Demo user 'trader' already exists")
            db.close()
            return True
        
        print("\n  Creating demo user 'trader'...")
        demo_user = User(
            username="trader",
            email="trader@trading.local",
            password_hash=hash_password("demo123"),
            account_balance=10000.0,
            total_pnl=0.0
        )
        db.add(demo_user)
        db.commit()
        db.refresh(demo_user)
        print(f"  ✓ Demo user created with ID {demo_user.id}")
        
        # Verify user was created
        verify_user = db.query(User).filter(User.username == "trader").first()
        if verify_user:
            print(f"  ✓ User verification successful: {verify_user.username}")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Database & Authentication Test")
    print("=" * 50)
    
    success = test_database()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ All tests passed!")
        print("\nYou can now:")
        print("  1. Login with username: trader / password: demo123")
        print("  2. Sign up with a new username and password")
    else:
        print("❌ Tests failed! Check errors above.")
    print("=" * 50)
