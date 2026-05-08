from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.stt import TranscriptionResponse
from app.services.audio.file_store import AudioFileStore
from app.services.stt.whisper_service import WhisperService


router = APIRouter(prefix="/stt", tags=["stt"])
file_store = AudioFileStore()
stt_service = WhisperService()


@router.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(file: UploadFile = File(...)) -> TranscriptionResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename in upload.")

    upload_path = file_store.get_upload_path(file.filename)
    content = await file.read()
    upload_path.write_bytes(content)

    transcript, language = stt_service.transcribe(upload_path)
    return TranscriptionResponse(
        transcript=transcript,
        language=language,
        engine=stt_service.engine,
    )
