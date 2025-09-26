# 🤖 Yellow.ai Chatbot Assignment

A simple chatbot platform built with **FastAPI**, **JWT authentication**, and integrated with **Google Gemini (Vertex AI)**.  
Supports user authentication, project/agent creation, prompt management, file uploads, and chatting with LLM.

---

## 1. ⚙️ Setup & Installation

### 1.1 Clone repo
```bash
git clone https://github.com/samjethro/Yellow.ai-Chatbot.git
cd Yellow.ai-Chatbot

1.2 Create virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate # Linux/mac

1.3 Install dependencies
pip install -r requirements.txt

1.4 Configure environment

Copy .env.example → .env and fill values:

SECRET_KEY=replace_with_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

GCP_PROJECT_ID=your-gcp-project-id
GCP_LOCATION=us-central1
GEMINI_MODEL=gemini-1.5-flash
GOOGLE_APPLICATION_CREDENTIALS=your_service_account.json

DATABASE_URL=sqlite:///./chatbot.db

1.5 Run server
uvicorn main:app --reload


2. 🚀 Features

✅ JWT Authentication (register/login with email & password)

✅ Create Projects/Agents

✅ Associate prompts with projects

✅ Upload files into projects (stored & linked)

✅ Chat with LLM (Gemini API)

✅ SQLite database (default, can switch to Postgres/MySQL)

3. 📂 Project Structure
.
├── main.py             # FastAPI entry point
├── auth.py             # JWT authentication
├── database.py         # DB connection
├── models.py           # SQLAlchemy models
├── schemas.py          # Pydantic schemas
├── routers/
│   ├── chat.py         # Chat endpoints (Gemini integration)
│   └── files.py        # File upload endpoints
├── requirements.txt    # Dependencies
├── .env.example        # Example environment variables
└── Readme.md           # Documentation

4. 🛠️ Tech Stack

FastAPI – backend framework

SQLite – database (switchable)

JWT – authentication

Google Vertex AI (Gemini) – LLM integration

Uvicorn – ASGI server

5. 🧪 API Usage (Swagger)

Start the server → http://127.0.0.1:8000/docs

Register → /register

{
  "username": "alice",
  "password": "pass123"
}


Login → /login → get JWT token.

Click Authorize in Swagger UI → paste token.

Create Project → /projects

Chat with LLM → /chat/{project_id}

Upload File → /files/{project_id}/upload


6. 📜 License

This project is for educational/demo purposes only.