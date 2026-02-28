## 🐛 Bugs Found and Fixes

### 1. Dependency Conflicts
Problem:
- CrewAI required newer versions of packages (pydantic, onnxruntime, etc.)
- Fixed by updating requirements.txt to match CrewAI dependencies.

Fix:
- Updated conflicting package versions.
- Removed incompatible versions.

## 📡 API Documentation

### Base URL
http://127.0.0.1:8000

### Endpoints

#### 1. GET /
Health check

Response:
{
  "message": "Financial Document Analyzer API is running"
}

#### 2. POST /analyze

Description:
Upload a financial PDF and get analysis.

Request:
- file (PDF)
- query (string)

Response:
- status
- analysis
- file_processed

## ⚙️ Setup Instructions

1. Clone repository
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Create .env file and add API key
5. Run server:
   uvicorn main:app --reload

   ## ⚙️ Setup Instructions

1. Clone repository
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Create .env file and add API key
5. Run server:
   uvicorn main:app --reload