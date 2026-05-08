from pydantic import BaseModel, Field


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text to synthesize")


class TTSResponse(BaseModel):
    audio_path: str
    mime_type: str
    engine: str
