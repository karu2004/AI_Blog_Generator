import os
import httpx
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

print("Testing with SSL disabled...")
try:
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
except:
    pass

client = httpx.Client(verify=False, timeout=30.0)
response = client.post(
    "https://api.groq.com/openai/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    },
    json={
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": "Say 'Test successful!' in 3 words."}],
        "max_tokens": 20
    }
)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("✓ SUCCESS! SSL disabled works.")
    print(f"Response: {response.json()['choices'][0]['message']['content']}")
else:
    print(f"Response: {response.text}")
