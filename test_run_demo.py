#!/usr/bin/env python3
import requests, json
BASE='http://127.0.0.1:8000'
for s in ['XAUUSD','EURUSD']:
    try:
        r = requests.get(f"{BASE}/api/v1/market-alerts", params={'instrument': s, 'user_id': 1, 'demo': True}, timeout=20)
        print('\n---')
        print('Symbol:', s, 'Status:', r.status_code)
        try:
            print(json.dumps(r.json(), indent=2))
        except Exception:
            print(r.text)
    except Exception as e:
        print('Error', e)
