"""
Direct test of Groq API with different SSL configurations
"""
import os
from dotenv import load_dotenv
import httpx

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print(f"API Key loaded: {api_key[:20]}...")

# Test 1: Try with SSL verification disabled
print("\n=== Test 1: Disable SSL Verification ===")
try:
    client = httpx.Client(verify=False)
    response = client.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [{"role": "user", "content": "Say hello"}],
            "max_tokens": 10
        },
        timeout=30.0
    )
    print(f"✓ Success! Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"✗ Failed: {e}")

# Test 2: Try with certifi
print("\n=== Test 2: With Certifi ===")
try:
    import certifi
    client = httpx.Client(verify=certifi.where())
    response = client.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [{"role": "user", "content": "Say hello"}],
            "max_tokens": 10
        },
        timeout=30.0
    )
    print(f"✓ Success! Status: {response.status_code}")
except Exception as e:
    print(f"✗ Failed: {e}")
