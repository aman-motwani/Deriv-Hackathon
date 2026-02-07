#!/usr/bin/env python3
"""Quick test of groq/compound model."""

import os
from groq import Groq

print("Testing groq/compound model directly...")
print("=" * 60)

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("ERROR: GROQ_API_KEY environment variable not set")
    exit(1)

try:
    client = Groq(api_key=api_key)
    
    response = client.chat.completions.create(
        model="groq/compound",
        messages=[{"role": "user", "content": "What are trading strategies?"}],
        max_tokens=100,
        timeout=10
    )
    
    print(f"✓ Model works!")
    print(f"\nResponse: {response.choices[0].message.content}")
    
except Exception as e:
    error_str = str(e)
    print(f"✗ Error: {error_str[:200]}")
    
print("\n" + "=" * 60)
