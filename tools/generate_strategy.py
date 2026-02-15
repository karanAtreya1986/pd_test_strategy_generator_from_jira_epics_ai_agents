import os
import requests
import json
import base64
import io
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

def extract_text_from_pdf(base64_str):
    """
    Extracts text from a Base64 encoded PDF.
    """
    try:
        pdf_bytes = base64.b64decode(base64_str)
        pdf_file = io.BytesIO(pdf_bytes)
        reader = PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

def extract_text_from_adf(adf):
    """
    Very basic extractor for text from Atlassian Document Format (ADF).
    """
    if not adf or not isinstance(adf, dict):
        return str(adf)
    
    text_parts = []
    
    def walk(node):
        if node.get("type") == "text":
            text_parts.append(node.get("text", ""))
        elif "content" in node:
            for child in node["content"]:
                walk(child)
                
    walk(adf)
    return " ".join(text_parts)

def generate_strategy(epic_data, template_name, custom_template_base64=None):
    """
    Generates a test strategy using Groq LLM based on Epic data and selected template.
    """
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    # 1. Get Template Content
    template_content = ""
    if template_name == "custom" and custom_template_base64:
        template_content = extract_text_from_pdf(custom_template_base64)
    else:
        # Fallback to defaults
        template_file = "test_strategy_template.md" 
        if template_name == "vwo":
            template_file = "vwo_test_plan_template.md"
        
        try:
            with open(template_file, "r") as f:
                template_content = f.read()
        except FileNotFoundError:
            return {"error": f"Template file {template_file} not found."}

    # 2. Prepare Context
    epic_desc = extract_text_from_adf(epic_data.get("description"))
    stories_summary = "\n".join([f"- {s['key']}: {s['summary']} ({s['type']})" for s in epic_data.get("stories", [])])
    
    prompt = f"""
You are an expert QA Automation Lead. Your task is to generate a comprehensive Test Strategy based on a Jira Epic.

### JIRA EPIC DATA:
- **Epic Key:** {epic_data.get('key')}
- **Summary:** {epic_data.get('summary')}
- **Description:** {epic_desc}

### CHILD STORIES/TASKS:
{stories_summary}

### TEMPLATE TO FOLLOW:
{template_content}

### INSTRUCTIONS:
1. Use the data from the Epic and Stories to fill in the placeholders [bracketed text] in the template.
2. Be specific. If stories mention "Login", detail the Login testing approach.
3. Maintain the professional markdown structure of the template.
4. Output ONLY the completed markdown content.
"""

    # 3. Call Groq
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a professional QA Strategist."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            return {"strategy": result["choices"][0]["message"]["content"]}
        else:
            return {"error": f"Groq API Error: {response.status_code} - {response.text}"}
    except Exception as e:
        return {"error": f"Exception during generation: {str(e)}"}

if __name__ == "__main__":
    # Mock data for testing
    mock_epic = {
        "key": "SCRUM-1",
        "summary": "Implement User Authentication",
        "description": "User should be able to login and logout securely.",
        "stories": [{"key": "SCRUM-2", "summary": "Login page UI", "type": "Story"}]
    }
    print(generate_strategy(mock_epic, "default")["strategy"])
