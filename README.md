# Orges Avdiu Personal AI Assistant

Backend: Django + DRF + PostgreSQL (pgvector)
Frontend: React (Vite)
Embeddings + Chat: OpenAI API

## Setup

1. Create and activate venv (already configured by Copilot tooling)
2. Install backend deps:

```powershell
C:\Users\OrgesAvdiu\Desktop\personal-assistant\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
```

3. Create `.env` in project root (already created). Update `DATABASE_URL` to your PostgreSQL connection (ensure `pgvector` extension enabled):

```
DEBUG=true
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173
OPENAI_API_KEY=YOUR_KEY
DATABASE_URL=postgresql://username:password@localhost:5432/personal_assistant
EMBEDDING_MODEL=text-embedding-3-large
CHAT_MODEL=gpt-4o
VECTOR_DIM=3072
TOP_K=5
```

4. Initialize Django project:

```powershell
# Make migrations for assistant models
C:\Users\OrgesAvdiu\Desktop\personal-assistant\.venv\Scripts\python.exe backend/manage.py makemigrations assistant
C:\Users\OrgesAvdiu\Desktop\personal-assistant\.venv\Scripts\python.exe backend/manage.py migrate
```

5. Ingest CV data into vector store:

```powershell
C:\Users\OrgesAvdiu\Desktop\personal-assistant\.venv\Scripts\python.exe backend/manage.py ingest_cv
```

6. Run backend:

```powershell
C:\Users\OrgesAvdiu\Desktop\personal-assistant\.venv\Scripts\python.exe backend/manage.py runserver 0.0.0.0:8000
```

7. Frontend setup:

```powershell
Push-Location "c:\Users\OrgesAvdiu\Desktop\personal-assistant\frontend";
npm install;
# optional: set API URL
# echo "VITE_API_URL=http://localhost:8000/api" > .env
npm run dev;
Pop-Location
```

Open http://localhost:5173 and start chatting.

## Notes
- Ensure PostgreSQL has `pgvector` extension: `CREATE EXTENSION IF NOT EXISTS vector;`
- Long-term memory facts are auto-extracted from assistant replies and embedded for retrieval.
- Conversation state persists via `conversation_id` in localStorage.
