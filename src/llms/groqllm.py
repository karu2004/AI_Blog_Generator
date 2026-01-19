from langchain_groq import ChatGroq
import os 
from dotenv import load_dotenv
import httpx

class GroqLLM:
    def __init__(self):
        load_dotenv()


    def get_llm(self):
        try:
            print(os.getenv("GROQ_API_KEY"))
            os.environ["GROQ_API_KEY"]=self.groq_api_key=os.getenv("GROQ_API_KEY")
            
            # Disable SSL warnings for cleaner output
            try:
                import urllib3
                urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            except:
                pass
            
            # Create httpx client with SSL verification disabled
            # Note: This is necessary for some corporate networks/firewalls
            http_client = httpx.Client(verify=False, timeout=30.0)
            
            llm=ChatGroq(
                api_key=self.groq_api_key,
                model="llama-3.1-8b-instant",
                http_client=http_client
            )
            return llm
        except Exception as e:
            raise ValueError(f"Error occurred with exception : {e}")