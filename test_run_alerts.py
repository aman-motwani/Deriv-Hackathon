#!/usr/bin/env python3
import requests, json
BASE = 'http://127.0.0.1:8000'
SYMBOLS = ['BTC-USD','XAUUSD','EURUSD=X']
USER_ID = 1

print('Running market-alerts checks')
for s in SYMBOLS:
    try:
        print('\n---')
        print('Symbol:', s)
        r = requests.get(f"{BASE}/api/v1/market-alerts", params={'instrument': s, 'user_id': USER_ID}, timeout=30)
        print('Status:', r.status_code)
        try:
            print(json.dumps(r.json(), indent=2))
        except Exception:
            print(r.text)
    except Exception as e:
        print('Error calling endpoint for', s, e)
