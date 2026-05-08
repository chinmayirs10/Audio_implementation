from pydantic import BaseModel


class VoiceChatResponse(BaseModel):
    transcript: str
    llm_response: str
    audio_path: str
    tts_engine: str
