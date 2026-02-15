# 🚀 EpicStrat AI: Jira Test Strategy Agent

**EpicStrat AI** is a premium, intelligence-driven automation tool designed to transform Jira Epics into professional, formatted Test Strategy documents. By leveraging the **Groq LLM (OpenAI GPT-OSS-120B)** and deterministic Jira Cloud integration, it ensures your QA planning is both fast and architecturally sound.

---

## 🏗️ System Architecture

The project follows the **A.N.T. (Architecture, Navigation, Tools)** 3-layer methodology for maximum reliability.

```mermaid
graph TD
    A[User Interface - index.html] -->|Epic ID| B(FastAPI Backend - main.py)
    B --> C{Layer 3: Tools}
    C --> D[fetch_epic.py]
    C --> E[generate_strategy.py]
    D -->|Jira API| F[(Jira Cloud)]
    E -->|Grounding + Template| G[Groq LLM]
    G -->|Llama 3.3 / GPT-OSS| H[Markdown Strategy]
    H -->|Rendered via marked.js| A
```

---

## ✨ Key Features

- **🎯 Jira Cloud Integration:** Automatically fetches Epic summaries, descriptions, and all linked child stories/tasks.
- **🧠 AI-Powered Strategy:** Generators professional strategies grounded in real project data using Groq's high-speed inference.
- **📄 Custom PDF Support:** Upload your own company-specific Test Strategy PDF and the agent will extract the structure for AI grounding.
- **💎 Premium Dashboard:** A glassmorphic dark-mode UI with real-time markdown rendering and one-click copy.
- **⚡ B.L.A.S.T. Protocol:** Built using self-healing, deterministic automation principles.

---

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **Frontend:** Vanilla JS, CSS3 (Glassmorphism), HTML5
- **Intelligence:** Groq LLM (LLama 3.3 / GPT-OSS-120B)
- **Integrations:** Jira Cloud REST API
- **Formatting:** Marked.js (Markdown), PyPDF (PDF Processing)

---

## 🚀 Installation & Setup

Please refer to the detailed [how_to_run.md](./how_to_run.md) for step-by-step instructions on:
1. Configuring your `.env` credentials.
2. Installing Python dependencies.
3. Launching the one-click local server via `start_agent.bat`.

---

## 📋 Project Status (B.L.A.S.T.)
- [x] **Blueprint:** Vision & Data Schema defined.
- [x] **Link:** Jira & Groq API connections verified.
- [x] **Architect:** 3-layer deterministic engines built.
- [x] **Stylize:** Premium UI & Markdown rendering implemented.
- [x] **Trigger:** Local deployment active via FastAPI.

---
*Developed using Antigravity AI by Karan*
