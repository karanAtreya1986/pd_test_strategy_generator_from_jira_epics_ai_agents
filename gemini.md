# ♊ Gemini: Project Constitution

## 📜 Metadata
- **Project Name:** Jira Epic Test Strategy Agent
- **Protocol:** B.L.A.S.T.
- **Status:** Phase 0 - Initialization

## 🏗️ Architectural Invariants
1. **Source:** Jira Epics (API/Scraping).
2. **Output:** Comprehensive Test Strategy documents.
3. **Reliability:** Prioritize deterministic logic over probabilistic LLM guesses.
4. **Tooling:** All execution logic must reside in `tools/` as deterministic scripts.

## 📊 Data Schemas
### Jira Fetch Input
```json
{
  "epic_id": "Scrum-<number>"
}
```

### Jira Fetch Output (Raw Data)
```json
{
  "summary": "string",
  "description": "string",
  "stories": [
    {
      "key": "string",
      "summary": "string",
      "description": "string"
    }
  ]
}
```

### Strategy Generation Output (Payload)
```json
{
  "test_strategy": "markdown_formatted_content"
}
```

## 🛡️ Behavioral Rules
1. **Model Selection:** Use `openai/gpt-oss-120b` via Groq (Primary).
2. **Template Protocol:** Use user-selected template or fallback to Default Template.
3. **UI Fidelity:** Premium design with interactive Fetch/Submit flow.
4. **Error Handling:** All errors must be displayed in the UI (e.g., "Epic not found", "API Key Invalid").
5. **Deterministic Logic:** Jira data fetching must be handled in `tools/` using atomic scripts.

## 📝 Maintenance Log
- **2026-02-15:** Initialized project memory and constitution.
- **2026-02-15:** Renamed project to Jira Epic Test Strategy Agent.
- **2026-02-15:** Completed B.L.A.S.T. development cycle.
    - Integrated Jira Cloud API.
    - Implemented Groq LLM (Llama 3.3) for strategy generation.
    - Built premium glassmorphism UI with Markdown support.
    - Added support for custom PDF template uploads.
