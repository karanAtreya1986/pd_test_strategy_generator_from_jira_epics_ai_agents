import os
import requests
import json
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

def fetch_epic_data(epic_key):
    """
    Fetches the details of an Epic and all its child issues from Jira.
    """
    domain = os.getenv("JIRA_DOMAIN")
    email = os.getenv("JIRA_USER_EMAIL")
    token = os.getenv("JIRA_API_TOKEN")
    auth = HTTPBasicAuth(email, token)

    # 1. Fetch Epic Details
    issue_url = f"https://{domain}/rest/api/3/issue/{epic_key}"
    response = requests.get(issue_url, auth=auth)
    
    if response.status_code != 200:
        return {"error": f"Failed to fetch epic {epic_key}. Status: {response.status_code}"}
    
    epic_json = response.json()
    fields = epic_json.get("fields", {})
    
    epic_data = {
        "key": epic_key,
        "summary": fields.get("summary"),
        "description": fields.get("description"), # Note: This is usually Atlassian Document Format (ADF)
        "stories": []
    }

    # 2. Fetch Child Issues (Stories, Tasks, etc. belonging to this Epic)
    # Using JQL to find all issues where 'parent' is the epic_key
    search_url = f"https://{domain}/rest/api/3/search"
    jql = f'parent = "{epic_key}"'
    params = {
        "jql": jql,
        "fields": "summary,description,status,issuetype"
    }
    
    search_response = requests.get(search_url, auth=auth, params=params)
    
    if search_response.status_code == 200:
        search_results = search_response.json()
        issues = search_results.get("issues", [])
        
        for issue in issues:
            issue_fields = issue.get("fields", {})
            epic_data["stories"].append({
                "key": issue.get("key"),
                "summary": issue_fields.get("summary"),
                "type": issue_fields.get("issuetype", {}).get("name"),
                "status": issue_fields.get("status", {}).get("name")
                # Description omitted for brevity in prompt payload unless specifically needed
            })
    
    return epic_data

if __name__ == "__main__":
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "SCRUM-1"
    print(json.dumps(fetch_epic_data(key), indent=2))
