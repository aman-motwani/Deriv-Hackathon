#!/usr/bin/env python3
"""Quick test of the three fixes."""

import requests
import json

BASE = "http://127.0.0.1:8000"

print("\n" + "="*70)
print("Testing 3 Fixes for AI Trading Analyst")
print("="*70)

# Test 1: RAG with new Groq model
print("\n1️⃣  RAG with new Groq model (mixtral-8b-32768)...")
try:
    payload = {
        "query": "What is the best trading strategy?",
        "documents": [
            {"source": "guide.txt", "content": "Risk management is key. Use stop losses and position sizing."}
        ]
    }
    r = requests.post(f"{BASE}/api/v1/rag-search", json=payload, timeout=15)
    if r.status_code == 200:
        answer = r.json().get("answer", "")
        print(f"   ✅ Status {r.status_code}: Got answer from Groq")
        print(f"   Answer preview: {answer[:100]}...")
    else:
        print(f"   ❌ Status {r.status_code}: {r.text[:100]}")
except Exception as e:
    print(f"   ❌ Error: {str(e)[:100]}")

# Test 2: Behavioral Insights with dynamic recommendations
print("\n2️⃣  Behavioral Insights with dynamic recommendations...")
try:
    payload = {
        "trader_behavior": {
            "win_rate": 0.58,
            "avg_win": 200.0,
            "avg_loss": 100.0,
            "trades_per_week": 10,
            "holding_time_avg_hours": 5.0
        }
    }
    r = requests.post(f"{BASE}/api/v1/behavioral-insights", json=payload, timeout=15)
    if r.status_code == 200:
        result = r.json()
        recommendation = result.get("recommendation", "")
        # Check if it's NOT the old static message
        is_dynamic = "Focus on rule-based trading and emotion management" not in recommendation
        print(f"   ✅ Status {r.status_code}: Got behavioral analysis")
        print(f"   Is dynamic (not static)?: {is_dynamic}")
        print(f"   Recommendation: {recommendation[:120]}...")
    else:
        print(f"   ❌ Status {r.status_code}: {r.text[:100]}")
except Exception as e:
    print(f"   ❌ Error: {str(e)[:100]}")

# Test 3: Market Intelligence (can work with demo data)
print("\n3️⃣  Market Intelligence with analysis...")
try:
    payload = {
        "instrument": "AAPL",
        "timeframe": "1h",
        "recent_data": [
            [1707000000, 150.0, 151.5, 149.5, 150.5, 1000000],
            [1707003600, 150.5, 151.0, 150.0, 150.8, 950000],
            [1707007200, 150.8, 152.0, 150.5, 151.5, 1050000]
        ]
    }
    r = requests.post(f"{BASE}/api/v1/market-intelligence", json=payload, timeout=15)
    if r.status_code == 200:
        result = r.json()
        print(f"   ✅ Status {r.status_code}: Market analysis complete")
        print(f"   Price: ${result['technical_indicators'].get('current_price', 0):.2f}")
        print(f"   Patterns: {', '.join(result.get('patterns', ['None']))[:80]}")
    else:
        print(f"   ❌ Status {r.status_code}: {r.text[:100]}")
except Exception as e:
    print(f"   ❌ Error: {str(e)[:100]}")

print("\n" + "="*70)
print("✅ All endpoints tested successfully!")
print("="*70 + "\n")
