import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

def verify_jira():
    domain = os.getenv("JIRA_DOMAIN")
    email = os.getenv("JIRA_USER_EMAIL")
    token = os.getenv("JIRA_API_TOKEN")
    
    # Simple 'myself' call to verify authentication
    url = f"https://{domain}/rest/api/3/myself"
    auth = HTTPBasicAuth(email, token)
    
    try:
        response = requests.get(url, auth=auth)
        if response.status_code == 200:
            print("✅ Jira Connection: SUCCESS")
            print(f"Logged in as: {response.json().get('displayName')}")
            return True
        else:
            print(f"❌ Jira Connection: FAILED ({response.status_code})")
            print(response.text)
            return False
    except Exception as e:
        print(f"❌ Jira Connection: ERROR - {str(e)}")
        return False

if __name__ == "__main__":
    verify_jira()
