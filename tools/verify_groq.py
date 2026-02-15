import os
import requests
from dotenv import load_dotenv

load_dotenv()

def verify_groq():
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "llama3-70b-8192")
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": model,
        "messages": [{"role": "user", "content": "Hello, verify connection."}],
        "max_tokens": 10
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            print("✅ Groq Connection: SUCCESS")
            return True
        else:
            print(f"❌ Groq Connection: FAILED ({response.status_code})")
            print(response.text)
            return False
    except Exception as e:
        print(f"❌ Groq Connection: ERROR - {str(e)}")
        return False

if __name__ == "__main__":
    verify_groq()
