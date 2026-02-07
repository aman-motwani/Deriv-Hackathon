#!/usr/bin/env python3
"""Check available Groq models."""

import os
from groq import Groq

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("ERROR: GROQ_API_KEY not set")
    exit(1)

client = Groq(api_key=api_key)

# Try different models
models_to_test = [
    "mixtral-8x7b-32768",  # Original (deprecated)
    "mixtral-8x7b",        # Without version
    "mixtral-7b-32768",    # 7b instead of 8b
    "groq-40-8k",          # Newer
    "llama-40b",           # Alternative
    "llama2-70b-4096",     # Meta Llama 2
    "gemma-7b-it",         # Google Gemma
]

print("Testing Groq models...")
print("=" * 60)

for model in models_to_test:
    try:
        print(f"\nTesting model: {model}")
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Say ok"}],
            max_tokens=10,
            timeout=5
        )
        print(f"✓ SUCCESS - Model works!")
        print(f"  Response: {response.choices[0].message.content}")
        break  # Found a working model
    except Exception as e:
        error_msg = str(e)
        if "does not exist" in error_msg or "model_not_found" in error_msg:
            print(f"✗ Model not found")
        elif "decommissioned" in error_msg:
            print(f"✗ Model decommissioned")
        elif "timeout" in error_msg.lower():
            print(f"✗ Request timed out")
        else:
            print(f"✗ Error: {error_msg[:100]}")

print("\n" + "=" * 60)
