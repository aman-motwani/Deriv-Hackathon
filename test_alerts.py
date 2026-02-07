#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

print("Testing market-alerts endpoint")

try:
    resp = requests.get(f"{BASE_URL}/api/v1/market-alerts", params={"instrument": "BTC-USD", "user_id": 1}, timeout=20)
    print(f"Status: {resp.status_code}")
    try:
        print(json.dumps(resp.json(), indent=2))
    except Exception:
        print(resp.text)
except Exception as e:
    print("Error:", e)
