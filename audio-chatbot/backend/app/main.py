from fastapi import FastAPI

from app.api import chat_router, stt_router, tts_router, voice_router


app = FastAPI(title="Audio Chatbot Backend", version="0.1.0")
app.include_router(chat_router)
app.include_router(stt_router)
app.include_router(tts_router)
app.include_router(voice_router)
