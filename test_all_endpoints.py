#!/usr/bin/env python3
import requests, json
BASE = 'http://127.0.0.1:8000'

tests = [
    ('Alerts (real)', 'GET', '/api/v1/market-alerts', {'instrument': 'BTC-USD', 'user_id': 1}),
    ('Alerts (demo)', 'GET', '/api/v1/market-alerts', {'instrument': 'EURUSD', 'user_id': 1, 'demo': True}),
    ('RAG', 'POST', '/api/v1/rag-query', {'query': 'What is trading?'}),
    ('Behavioral', 'POST', '/api/v1/behavioral-insights', {'win_rate': 0.55, 'avg_win': 50, 'avg_loss': 30, 'trades_per_week': 10, 'holding_time_avg_hours': 24}),
]

for name, method, path, data in tests:
    try:
        print(f'\n{"="*60}')
        print(f'Testing: {name}')
        print('='*60)
        if method == 'GET':
            r = requests.get(BASE + path, params=data, timeout=30)
        else:
            r = requests.post(BASE + path, json=data, timeout=30)
        print(f'Status: {r.status_code}')
        try:
            result = r.json()
            if r.status_code == 200:
                print('✓ SUCCESS')
                print(json.dumps(result, indent=2)[:500])
            else:
                print('✗ ERROR')
                print(json.dumps(result, indent=2))
        except Exception as e:
            print(f'Parse error: {e}')
            print('Raw:', r.text[:500])
    except Exception as e:
        print(f'✗ Exception: {e}')
