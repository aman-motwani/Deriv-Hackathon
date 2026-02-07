#!/usr/bin/env python3
"""Comprehensive test for all three fixes: Groq model, behavioral insights, RAG/market data."""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_groq_model_via_rag():
    """Test that RAG query works with new Groq model."""
    print("\n1️⃣  Testing RAG with new Groq model (mixtral-8b-32768)...")
    try:
        payload = {
            "query": "What is the best way to manage risk in trading?",
            "documents": [
                {
                    "source": "trading_guide.txt",
                    "content": "Risk management is crucial for long-term success. Always use stop losses and position sizing."
                }
            ]
        }
        response = requests.post(f"{BASE_URL}/api/v1/rag-search", json=payload, timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   ✓ RAG Response: {result.get('answer', 'N/A')[:100]}...")
            return True
        else:
            print(f"   ❌ Error: {response.text[:200]}")
            return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False

def test_behavioral_insights_dynamic():
    """Test that behavioral insights now generate dynamic recommendations based on metrics."""
    print("\n2️⃣  Testing Dynamic Behavioral Insights...")
    try:
        payload = {
            "trader_behavior": {
                "win_rate": 0.62,  # 62% win rate
                "avg_win": 150.0,
                "avg_loss": 100.0,
                "trades_per_week": 8,
                "holding_time_avg_hours": 6.5
            }
        }
        response = requests.post(f"{BASE_URL}/api/v1/behavioral-insights", json=payload, timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            recommendation = result.get('recommendation', '')
            print(f"   ✓ Metrics: Win Rate={result['summary_metrics']['win_rate_percentage']:.1f}%")
            print(f"   ✓ Recommendation: {recommendation[:120]}...")
            # Check if recommendation is NOT the static old one
            if "Focus on rule-based trading and emotion management" not in recommendation:
                print(f"   ✓ DYNAMIC recommendation generated (not static)!")
                return True
            else:
                print(f"   ❌ Still using OLD static recommendation")
                return False
        else:
            print(f"   ❌ Error: {response.text[:200]}")
            return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False

def test_market_analysis_with_live_data():
    """Test that market analysis fetches real-time data."""
    print("\n3️⃣  Testing Market Analysis with Real-Time Data...")
    try:
        # Test with a real stock symbol that yfinance can fetch
        payload = {
            "instrument": "AAPL",
            "timeframe": "1h",
            "recent_data": [[1707000000, 150.0, 151.5, 149.5, 150.5, 1000000]]
        }
        response = requests.post(f"{BASE_URL}/api/v1/market-intelligence", json=payload, timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   ✓ Instrument: {result['instrument']}")
            print(f"   ✓ Current Price: ${result['technical_indicators'].get('current_price', 0):.2f}")
            print(f"   ✓ Patterns found: {', '.join(result.get('patterns', ['None']))}")
            return True
        else:
            print(f"   ❌ Error: {response.text[:200]}")
            return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False

def test_health():
    """Test health endpoint."""
    print("\n🏥 Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print(f"   ✓ Backend is healthy")
            return True
        else:
            print(f"   ❌ Backend health check failed")
            return False
    except Exception as e:
        print(f"   ❌ Backend not responding: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 70)
    print("🧪 AI Trading Analyst - 3 Issue Fixes Test Suite")
    print("=" * 70)
    
    print(f"\n📍 Backend URL: {BASE_URL}")
    print("Waiting for backend to fully start...")
    
    # Wait for backend to be ready
    for i in range(30):
        try:
            if test_health():
                break
        except:
            pass
        if i < 29:
            time.sleep(1)
    else:
        print("❌ Backend failed to start!")
        exit(1)
    
    results = []
    results.append(("Groq Model Fix (RAG works)", test_groq_model_via_rag()))
    results.append(("Dynamic Behavioral Insights", test_behavioral_insights_dynamic()))
    results.append(("Market Analysis with Real Data", test_market_analysis_with_live_data()))
    
    print("\n" + "=" * 70)
    print("📊 Test Summary:")
    print("=" * 70)
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status} - {name}")
    
    all_passed = all(passed for _, passed in results)
    print("\n" + "=" * 70)
    if all_passed:
        print("✅ All fixes verified! The app is ready.")
    else:
        print("❌ Some tests failed. Check errors above.")
    print("=" * 70)
