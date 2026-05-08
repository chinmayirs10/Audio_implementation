from pydantic import BaseModel


class TranscriptionResponse(BaseModel):
    transcript: str
    language: str | None = None
    engine: str
