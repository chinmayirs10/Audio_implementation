from fastapi import APIRouter, File, HTTPException, UploadFile
from requests import RequestException

from app.core.config import settings
from app.schemas.voice import VoiceChatResponse
from app.services.audio.file_store import AudioFileStore
from app.services.llm.ollama_client import OllamaClient
from app.services.stt.whisper_service import WhisperService
from app.services.tts.tts_service import TTSService


router = APIRouter(prefix="/voice", tags=["voice"])
file_store = AudioFileStore()
stt_service = WhisperService()
tts_service = TTSService()
ollama_client = OllamaClient()


@router.post("/chat", response_model=VoiceChatResponse)
async def voice_chat(file: UploadFile = File(...)) -> VoiceChatResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename in upload.")

    upload_path = file_store.get_upload_path(file.filename)
    content = await file.read()
    upload_path.write_bytes(content)

    transcript, _ = stt_service.transcribe(upload_path)

    try:
        llm_response = ollama_client.generate(transcript)
    except RequestException as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to reach Ollama at {settings.ollama_base_url}: {exc}",
        ) from exc

    output_path = file_store.get_tts_output_path(".txt")
    generated_audio = tts_service.synthesize_to_file(llm_response, output_path)

    return VoiceChatResponse(
        transcript=transcript,
        llm_response=llm_response,
        audio_path=str(generated_audio),
        tts_engine=tts_service.engine,
    )
