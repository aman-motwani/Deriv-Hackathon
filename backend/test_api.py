#!/usr/bin/env python3
"""Test script to verify backend API endpoints."""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint."""
    print("\n1️⃣  Testing Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_login_demo():
    """Test login with demo credentials."""
    print("\n2️⃣  Testing Login with Demo Credentials...")
    try:
        payload = {
            "username": "trader",
            "password": "demo123"
        }
        response = requests.post(f"{BASE_URL}/auth/login", json=payload)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_signup():
    """Test signup with new user."""
    print("\n3️⃣  Testing Signup with New User...")
    try:
        payload = {
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "testpass123"
        }
        response = requests.post(f"{BASE_URL}/auth/signup", json=payload)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_get_user():
    """Test get user endpoint."""
    print("\n4️⃣  Testing Get User by ID...")
    try:
        response = requests.get(f"{BASE_URL}/auth/user/1")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🔧 Backend API Test Suite")
    print("=" * 60)
    
    print(f"\n📍 Backend URL: {BASE_URL}")
    print("\nMake sure your backend is running:")
    print("  cd backend")
    print("  uvicorn app.main:app --reload")
    
    results = []
    results.append(("Health Check", test_health()))
    results.append(("Login Demo", test_login_demo()))
    results.append(("Signup", test_signup()))
    results.append(("Get User", test_get_user()))
    
    print("\n" + "=" * 60)
    print("📊 Test Summary:")
    print("=" * 60)
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status} - {name}")
    
    all_passed = all(passed for _, passed in results)
    print("\n" + ("=" * 60))
    if all_passed:
        print("✅ All tests passed! Backend is working correctly.")
    else:
        print("❌ Some tests failed. Check the errors above.")
    print("=" * 60)
