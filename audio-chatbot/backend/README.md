# Backend (FastAPI + Ollama)

## What this contains
- Minimal text chat API to validate Python -> Ollama flow.
- Endpoints:
  - `GET /health`
  - `POST /chat`
  - `POST /stt/transcribe` (scaffold placeholder)
  - `POST /tts/speak` (scaffold placeholder)
  - `POST /voice/chat` (scaffold placeholder pipeline)

## Setup
1. Create or activate the virtual environment:
   - PowerShell: `.\.venv\Scripts\Activate.ps1`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Copy env file:
   - `Copy-Item .env.example .env`
4. Start Ollama and pull a model (example):
   - `ollama pull llama3.2:3b`
5. Run API:
   - `uvicorn app.main:app --reload`

## Quick test
- Health:
  - `Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method GET`
- Chat:
  - `Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat" -Method POST -ContentType "application/json" -Body '{"message":"Hello from local backend"}'`
