# Agentic-AI-Code-Generation
Autonomous AI coding &amp; testing platform built with Python, Model Context Protocol (MCP), ChromaDB Vector RAG, Google Gemini API, and Streamlit—featuring live PDF ingestion and a self-healing debug loop.


# 🤖 Agentic AI Code Generation & Automated Testing Platform

An autonomous, full-stack AI Software Engineer built with **Python**, **Model Context Protocol (MCP)**, **ChromaDB Vector RAG**, **Google Gemini API**, and **Streamlit**. 

Unlike standard chatbots that only output raw text snippets, this agent retrieves custom coding rules and formulas from local PDF knowledge bases, writes interactive Python scripts, executes automated self-healing tests to fix runtime errors, and delivers verified code through a clean web interface.

---

## ✨ Key Features

- **🔌 Decoupled MCP Backend (`mcp_server.py`):** Uses the official MCP Python SDK (`MCPServer`) to expose modular tools (`search_notes`, `save_code_file`, `test_python_file`) over JSON-RPC.
- **📚 True Vector RAG (`ChromaDB` + `pypdf`):** Chunks, embeds, and indexes uploaded `.pdf` and `.txt` files into a persistent local vector database (`./vector_db`) for sub-second semantic rule retrieval.
- **🔄 3-Stage Self-Healing Debug Loop:** Automatically runs generated Python scripts in a subprocess sandbox, captures tracebacks on failure, and iteratively prompts the LLM to fix bugs until tests pass.
- **⚡ Resilient Multi-Model Routing:** Dynamically discovers available Gemini Flash models and automatically falls back across models during API rate spikes or `503` unavailability.
- **💬 Interactive Web UI (`Streamlit`):** Supports drag-and-drop PDF uploads, custom output filenames, session chat memory, live test output inspection, and one-click `.py` downloads.

---

## 🏗️ System Architecture

```text
User Prompt + PDFs (Streamlit Web UI - app.py)
       │
       ▼
MCP Client & Agent Orchestrator (AsyncIO + Gemini API)
       │
       ├──► [MCP Tool 1] search_notes()     ──► ChromaDB Vector Search (./docs/*.pdf)
       ├──► [LLM Step]   Gemini Code Gen    ──► Generates rule-compliant Python code
       ├──► [MCP Tool 2] save_code_file()   ──► Writes verified script to local disk
       └──► [MCP Tool 3] test_python_file() ──► Runs automated test (Self-heals up to 3x)
```

---

## 📂 Project Structure

```text
my-ai-agent/
├── docs/                 # Knowledge base folder for PDFs and coding standards
├── vector_db/            # Auto-generated persistent ChromaDB embeddings store
├── app.py                # Streamlit Web UI & Agent orchestration loop
├── agent.py              # CLI-based interactive AI Agent runner
├── mcp_server.py         # Custom MCP Server exposing RAG, File, and Test tools
├── .env                  # Environment variables (GEMINI_API_KEY)
└── README.md             # Project documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python **3.10+** (Tested on Python 3.12)
- A free **Google Gemini API Key** from [Google AI Studio](https://google.com)

### 2. Installation
Clone the repository and install the required dependencies:

```bash
git clone https://github.com
cd agentic-ai-code-platform
pip install mcp google-genai python-dotenv chromadb pypdf streamlit
```

### 3. Environment Setup
Create a `.env` file in the root directory and add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Run the Application

**Option A: Launch the Web UI (Recommended)**
```bash
streamlit run app.py
```

**Option B: Run via Terminal CLI**
```bash
python agent.py
```

---

## 🛠️ Tech Stack

- **Language:** Python 3.12, AsyncIO
- **AI & Orchestration:** Google Gemini API (`google-genai`), Model Context Protocol (`mcp`)
- **Vector Database & RAG:** ChromaDB, `pypdf`
- **Frontend UI:** Streamlit


