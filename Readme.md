Chat + Projects API (FastAPI) — Gemini (Vertex AI) Integration

A simple FastAPI application that lets users register/login, create projects, chat with a project (LLM replies saved to DB), and upload files. The app uses Google Vertex AI (Gemini) for LLM responses (configurable via .env).

⚠️ Do not commit your .env or the service account JSON file to source control. Use .env.example in repo and add .env + JSON to .gitignore.

Table of Contents

Features

Requirements

Project structure

Quick start (local)

Environment variables (.env.example)

Service account JSON (Gemini)

Run the app

Swagger UI (testing)

Curl examples (register/login/create project/chat)

Troubleshooting & common fixes

Production notes & security

License & Credits

Features

Register / Login (JWT authentication)

Per-user Projects (create/list)

Chat with project — LLM response (Gemini) and store messages in DB

File uploads (store path and DB record)

Swagger UI for testing endpoints

Requirements

Python 3.10+ (you have 3.13 — OK)

pip, virtualenv (recommended)

Google Cloud Project with Vertex AI enabled (if using Gemini)

Service account JSON with Vertex AI roles (see below)

Recommended pip packages (example requirements.txt):

fastapi
uvicorn[standard]
sqlalchemy
pydantic
python-dotenv
passlib[bcrypt]
python-jose[cryptography]
python-multipart
vertexai
google-auth

Project structure (example)
.
├── main.py
├── auth.py
├── models.py
├── schemas.py
├── database.py
├── routers/
│   ├── chat.py
│   └── files.py
├── requirements.txt
├── .env.example
└── README.md

Quick start (local)

Clone repo, create & activate venv:

python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# mac / Linux:
source .venv/bin/activate


Install requirements:

pip install -r requirements.txt


Create .env (see next section) and place your Gemini service account JSON in the project root or point to its path.

Run app:

uvicorn main:app --reload


Open http://127.0.0.1:8000/docs
 for Swagger UI.

Environment variables (.env.example)

Create .env in project root (do not commit). Example:

# SECURITY
SECRET_KEY=super_long_random_secret_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# GOOGLE / GEMINI (Vertex AI)
GCP_PROJECT_ID=your-gcp-project-id
GCP_LOCATION=us-central1
GEMINI_MODEL=gemini-1.5-flash
GOOGLE_APPLICATION_CREDENTIALS=ppt-format-agent-da4b7206540a.json

# DATABASE (local)
DATABASE_URL=sqlite:///./chatbot.db


GOOGLE_APPLICATION_CREDENTIALS should be the filename or absolute path to the service account JSON (see next section).

GEMINI_MODEL may differ based on your access (gemini-1.5-flash, gemini-1.5-pro, etc.). If you get 404 or 403, that usually means the model is not accessible for your project/SA.

Service account JSON (Gemini / Vertex AI)

Create or use a Google Cloud service account in the same GCP project (GCP_PROJECT_ID).

Grant it these recommended roles:

Vertex AI > Vertex AI User (roles/aiplatform.user) or at least privileges to call generative models.

Service Account User (roles/iam.serviceAccountUser) if needed.

If model calls need storage access, add Storage Object Viewer.

Generate a JSON key and download it.

Put the JSON file in the project root (e.g. ppt-format-agent-da4b7206540a.json) and set the same path in .env for GOOGLE_APPLICATION_CREDENTIALS.

The app loads .env via python-dotenv, so you don't have to set a system env var manually.

Alternatively set the system env var:

Linux/mac: export GOOGLE_APPLICATION_CREDENTIALS="/path/to/key.json"

Windows (PowerShell): setx GOOGLE_APPLICATION_CREDENTIALS "C:\path\to\key.json"

Important: The service account must belong to the same GCP project in GCP_PROJECT_ID, and billing/Vertex API must be enabled.

Run the app
# from project root
uvicorn main:app --reload


If Swagger (http://127.0.0.1:8000/docs
) hangs: check terminal logs for import or runtime errors.

If DB schema mismatch errors occur (see troubleshooting), follow the fix below.

Swagger UI (testing)

Open: http://127.0.0.1:8000/docs

Use /register to create an account:

Body: { "username": "alice", "password": "pass123" }

Use /login to receive JWT:

Response: { "access_token": "eyJ...", "token_type": "bearer" }

Authorize Swagger:

Click Authorize (top-right in Swagger UI).

In the token input try only the token string (eyJ...) first. If that doesn't work, try Bearer eyJ.... (Different swagger setups expect token-without-Bearer or with Bearer — try one or the other.)

Click Authorize to set the header for subsequent requests.

Create a project (POST /projects) — requires auth now.

Chat with your project (POST /chat/{project_id}) — requires auth; body { "text": "hello" }.

Curl examples

Replace <TOKEN> and <PROJECT_ID>.

Register:

curl -X POST "http://127.0.0.1:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"yaga","password":"1414"}'


Login:

curl -X POST "http://127.0.0.1:8000/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"yaga","password":"1414"}'
# -> returns { "access_token": "...", "token_type": "bearer" }


Create project (use token from login):

curl -X POST "http://127.0.0.1:8000/projects" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name":"my project","description":"test"}'


Chat (LLM reply):

curl -X POST "http://127.0.0.1:8000/chat/1" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello, how are you?"}'


Upload file:

curl -X POST "http://127.0.0.1:8000/files/1/upload" \
  -H "Authorization: Bearer <TOKEN>" \
  -F "uploaded_file=@/path/to/file.pdf"

Troubleshooting & common fixes
1. sqlite3.OperationalError: table chat_messages has no column named role

Cause: DB schema changed (your models now include a role column but the existing DB table doesn't).
Fix options:

Easiest (dev): delete local DB file and restart to recreate:

rm ./chatbot.db
# then restart uvicorn


Alternative: run an ALTER TABLE SQL (SQLite supports adding columns):

ALTER TABLE chat_messages ADD COLUMN role VARCHAR(20) DEFAULT 'user';


Proper: Use Alembic for migrations in production.

2. LLM call failed: 403 Permission denied or 404 model not found

Ensure GCP_PROJECT_ID in .env matches the project that owns the service account / has Vertex AI access.

Confirm GOOGLE_APPLICATION_CREDENTIALS points to the correct JSON and the service account has Vertex AI permissions.

Enable Vertex AI API in Google Cloud Console.

Billing must be enabled on the project.

Some Gemini models are gated; confirm your project has access to that model version. Try a different model name if needed.

3. Swagger Authorize not working

Try pasting only the token (eyJ...) or Bearer <token> depending on the UI config.

If you see Not authenticated, check that you clicked Authorize and that subsequent requests show the Authorization header in the browser network inspector.

4. passlib / bcrypt issues`

If you see AttributeError: module 'bcrypt' has no attribute '__about__' or similar:

pip install --upgrade bcrypt passlib
# or try a known compatible bcrypt version
pip install bcrypt==4.0.1


Use passlib[bcrypt] in install.

5. Swagger keeps loading / reloader issues on Windows

Stop the server and start uvicorn main:app --reload again.

If the Python spawn/reload gets stuck (Windows), try uvicorn main:app --reload --reload-dir . or run without --reload temporarily.

Production notes & security

Use HTTPS and a proper domain in production.

Move from SQLite to Postgres or another managed DB for multi-instance deployments.

Secure SECRET_KEY (store in secrets manager).

Do not commit .env or JSON credentials. Add them to .gitignore.

Add rate limiting around LLM calls (e.g., slowapi/Redis) to prevent abuse.

Consider storing LLM costs and limiting prompt length or number of calls.

.gitignore (recommended)
.env
*.pyc
__pycache__/
uploads/
*.db
*.sqlite3
*.json  # be careful: excludes service account if accidentally added
.venv/

Example .env.example (commit this, not the real file)
SECRET_KEY=replace_with_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

GCP_PROJECT_ID=your-gcp-project-id
GCP_LOCATION=us-central1
GEMINI_MODEL=gemini-1.5-flash
GOOGLE_APPLICATION_CREDENTIALS=your_service_account.json

DATABASE_URL=sqlite:///./chatbot.db

If Vertex / Gemini isn't available (fallback idea)

If you cannot get Gemini access (billing or permissions), you can:

Use the OpenAI API instead (replace the Gemini call in chat route with OpenAI client).

Mock the LLM response during development (return a canned response) to finish UI and testing.

License & Credits

This project is provided as-is for the assignment/demo. Adapt for your needs.
Created for: your assignment.