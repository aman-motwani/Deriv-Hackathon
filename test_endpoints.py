"""Test script for AI Trading Analyst endpoints."""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_health():
    """Test the health endpoint."""
    print("=" * 60)
    print("TEST 1: Health Endpoint")
    print("=" * 60)
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_market_intelligence():
    """Test the market intelligence endpoint."""
    print("=" * 60)
    print("TEST 2: Market Intelligence Endpoint")
    print("=" * 60)
    
    # Sample market data (OHLCV format)
    recent_data = [
        [1, 1.0950, 1.0960, 1.0940, 1.0955, 100000],
        [2, 1.0955, 1.0970, 1.0950, 1.0965, 120000],
        [3, 1.0965, 1.0980, 1.0960, 1.0975, 110000],
        [4, 1.0975, 1.0985, 1.0970, 1.0982, 115000],
        [5, 1.0982, 1.0990, 1.0975, 1.0988, 125000],
        [6, 1.0988, 1.1000, 1.0985, 1.0995, 130000],
        [7, 1.0995, 1.1005, 1.0990, 1.1002, 118000],
        [8, 1.1002, 1.1010, 1.0998, 1.1008, 122000],
    ]
    
    payload = {
        "instrument": "EURUSD",
        "timeframe": "1h",
        "recent_data": recent_data
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/market-intelligence",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_behavioral_insights():
    """Test the behavioral insights endpoint."""
    print("=" * 60)
    print("TEST 3: Behavioral Insights Endpoint")
    print("=" * 60)
    
    payload = {
        "trader_behavior": {
            "win_rate": 0.58,
            "avg_win": 150,
            "avg_loss": 100,
            "trades_per_week": 15,
            "holding_time_avg_hours": 6
        },
        "recent_trades": [
            {"result": "win", "reason": "technical_support"},
            {"result": "win", "reason": "breakout"},
            {"result": "loss", "reason": "early_exit"},
            {"result": "win", "reason": "trend_following"}
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/behavioral-insights",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_generate_content():
    """Test the content generation endpoint."""
    print("=" * 60)
    print("TEST 4: Content Generation Endpoint")
    print("=" * 60)
    
    payload = {
        "market_context": "EURUSD breaks above 1.1050 after strong NFP data",
        "sentiment": "bullish",
        "tone": "educational",
        "platform": "twitter"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-content",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


if __name__ == "__main__":
    # Wait a moment for Flask to fully start
    time.sleep(2)
    
    print("\n" + "=" * 60)
    print("AI TRADING ANALYST - MVP ENDPOINT TESTS")
    print("=" * 60 + "\n")
    
    results = {
        'health': test_health(),
        'market_intelligence': test_market_intelligence(),
        'behavioral_insights': test_behavioral_insights(),
        'generate_content': test_generate_content(),
    }
    
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    for test_name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(results.values())
    print("=" * 60)
    print(f"Overall: {'✓ ALL TESTS PASSED' if all_passed else '✗ SOME TESTS FAILED'}")
    print("=" * 60)
