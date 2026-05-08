from fastapi import FastAPI

from app.api import chat_router


app = FastAPI(title="Audio Chatbot Backend", version="0.1.0")
app.include_router(chat_router)
