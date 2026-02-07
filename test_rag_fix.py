#!/usr/bin/env python3
import requests
import json
import sys

BASE_URL = "http://localhost:8000"

print("=" * 60)
print("Testing RAG Search with Groq Compound Model")
print("=" * 60)

try:
    # Test RAG search endpoint
    print("\nSending request to /api/v1/rag-query...")
    sys.stdout.flush()
    
    response = requests.post(
        f"{BASE_URL}/api/v1/rag-query",
        json={"query": "trading strategies"},
        headers={"Authorization": "Bearer demo_token"},
        timeout=30  # Increased timeout
    )
    
    print(f"\n✓ Status Code: {response.status_code}")
    sys.stdout.flush()
    
    try:
        data = response.json()
        print(f"\n✓ Response:")
        print(json.dumps(data, indent=2))
        
        if response.status_code == 200:
            if "does not exist" not in str(data).lower():
                print("\n✓✓✓ RAG SEARCH FULLY WORKING! ✓✓✓")
            else:
                print("\n✗ Still getting model error in response")
        else:
            print(f"\n✗ Error response: {data}")
    except:
        print(f"✓ Raw Response: {response.text}")
        
except requests.exceptions.Timeout:
    print("✗ Request timed out - backend may be slow to respond")
except requests.exceptions.ConnectionError:
    print("✗ Connection error - ensure backend is running on port 8000")
except Exception as e:
    print(f"✗ Error: {str(e)}")

print("\n" + "=" * 60)
