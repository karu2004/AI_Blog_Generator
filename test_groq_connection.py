"""
Quick test script to verify Groq API connection works with SSL fix
"""
from src.llms.groqllm import GroqLLM

def test_connection():
    print("Testing Groq API connection with SSL fix...")
    try:
        groq_llm = GroqLLM()
        llm = groq_llm.get_llm()
        print("✓ LLM client created successfully")
        
        # Test a simple invocation
        response = llm.invoke("Say 'Hello, SSL fix works!' in one sentence.")
        print(f"✓ API call successful!")
        print(f"Response: {response.content}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    success = test_connection()
    if success:
        print("\n🎉 SSL fix is working! Your application should now run without errors.")
    else:
        print("\n❌ There's still an issue. Please check the error above.")
