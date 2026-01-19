"""
Test the /blogs endpoint like Postman would
"""
import httpx

# Simulate Postman POST request
url = "http://127.0.0.1:8000/blogs"
data = {"topic": "Agentic AI"}

print(f"Testing POST {url}")
print(f"Request body: {data}")
print("\nNote: Make sure the server is running with 'python app.py' first!")
print("\nTo test with Postman:")
print("  Method: POST")
print(f"  URL: {url}")
print("  Headers: Content-Type: application/json")
print(f"  Body (raw JSON): {data}")
