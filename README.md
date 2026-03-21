# 💰 Financial Document Analyzer

An AI-powered multi-agent system that analyzes financial PDF documents and provides investment insights, risk assessment, and recommendations — all via a REST API.

Built with **CrewAI**, **Llama 3.1**, **FastAPI**, and **LangChain**.

---

## 🚀 What It Does

Upload any financial PDF (annual report, balance sheet, income statement) and ask a question like:

- *"Is this company a good investment?"*
- *"What are the key financial risks?"*
- *"Summarize the revenue trends."*

The system automatically reads the document, analyzes it using an LLM agent, and returns a detailed financial analysis — no manual reading required.

---

## 🏗️ Architecture

```
User uploads PDF + query
        ↓
   FastAPI Server (main.py)
        ↓
   CrewAI Agent (agents.py)
        ↓
   PDF Reader Tool → LangChain PyPDFLoader
        ↓
   Llama 3.1 via Groq API
        ↓
   Analysis returned as JSON
```

### Multi-Agent Team

| Agent | Role | Responsibility |
|-------|------|----------------|
| Financial Analyst | Senior Analyst | Reads and interprets the financial document |
| Document Verifier | Compliance Expert | Verifies the document is a valid financial report |
| Investment Advisor | Investment Strategist | Provides Buy / Hold / Sell recommendation |
| Risk Assessor | Risk Expert | Identifies financial, market, and operational risks |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [CrewAI](https://crewai.com) | Multi-agent orchestration framework |
| [Llama 3.1 8B](https://ai.meta.com/llama/) | Open-source LLM (brain of the agents) |
| [Groq API](https://console.groq.com) | Fast LLM inference (free tier available) |
| [FastAPI](https://fastapi.tiangolo.com) | REST API server |
| [LangChain](https://langchain.com) | PDF document loading (PyPDFLoader) |
| [SerperDev](https://serper.dev) | Web search tool for agents |
| Python 3.10+ | Core language |

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/sonamyadav11/Financial-Document-Analyzer.git
cd Financial-Document-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API keys

Create a `.env` file in the root folder:

```
GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

**Getting your free API keys:**
- **Groq API key** (free): Go to [console.groq.com](https://console.groq.com) → Sign up → Create API Key
- **Serper API key** (free tier): Go to [serper.dev](https://serper.dev) → Sign up → Get API Key

> ⚠️ Never commit your `.env` file to GitHub. It is already listed in `.gitignore`.

### 5. Run the server

```bash
uvicorn main:app --reload
```

Server starts at: `http://127.0.0.1:8000`

---

## 📡 API Usage

### Health Check

```
GET /
```

Response:
```json
{
  "message": "Financial Document Analyzer API is running"
}
```

### Analyze a Financial Document

```
POST /analyze
```

**Request (multipart/form-data):**

| Field | Type | Description |
|-------|------|-------------|
| file | PDF file | The financial document to analyze |
| query | string | Your question about the document |


---

## 📁 Project Structure

```
Financial-Document-Analyzer/
│
├── main.py          # FastAPI server — entry point, handles file upload and API
├── agents.py        # CrewAI agent definitions — roles, goals, tools, LLM config
├── task.py          # Task definitions — what each agent needs to accomplish
├── tools.py         # Custom tools — PDF reader, investment analyzer, risk assessor
├── requirements.txt # Python dependencies
├── .gitignore       # Excludes .env and venv from Git
├── .env             # ← YOU CREATE THIS (not in repo — contains your API keys)
└── data/            # Temporary folder for uploaded PDFs (auto-created, auto-cleaned)
```

---

## 🔑 Key Design Decisions

**Why Llama 3.1 via Groq?**
Llama 3.1 is Meta's open-source LLM — free to use with no licensing restrictions. Groq provides extremely fast inference speeds with a generous free tier, making it ideal for a portfolio project.

**Why CrewAI?**
CrewAI makes it easy to define multiple specialized agents that each handle a specific part of the analysis. This mirrors how a real financial analysis team works — analyst, verifier, advisor, and risk expert each play a distinct role.

**Why FastAPI?**
FastAPI is the industry standard for serving ML models as APIs in Python. It is fast, easy to use, and automatically generates interactive API documentation at `/docs`.

**Temperature setting (0.7)**
The LLM is configured with `temperature=0.7` — balanced between creative analysis and consistent, coherent output. Lower values (0.0–0.3) would make responses too rigid; higher values (0.9+) would make them unpredictable for financial analysis.

**Security — API key handling**
API keys are stored in a `.env` file and loaded at runtime using `python-dotenv`. The `.env` file is in `.gitignore` so it is never pushed to GitHub. This is the industry standard approach for handling sensitive credentials.

---

## 🔮 Future Improvements

- [ ] Add RAG (Retrieval Augmented Generation) with ChromaDB for handling large documents beyond the LLM context window
- [ ] Add Streamlit frontend for a browser-based UI
- [ ] Support multiple document upload for comparative analysis
- [ ] Add document type detection (annual report vs balance sheet vs news article)
- [ ] Add response caching to avoid redundant API calls

---

## 🐛 Known Issues & Fixes Applied

| Issue | Fix Applied |
|-------|------------|
| CrewAI dependency conflicts with pydantic | Updated requirements.txt to match CrewAI dependencies |
| Incompatible onnxruntime versions | Removed incompatible versions from requirements.txt |

---


*Built as a portfolio project to demonstrate multi-agent AI systems, LLM integration, and REST API development.*
