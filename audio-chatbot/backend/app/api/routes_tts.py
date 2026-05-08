from fastapi import APIRouter

from app.schemas.tts import TTSRequest, TTSResponse
from app.services.audio.file_store import AudioFileStore
from app.services.tts.tts_service import TTSService


router = APIRouter(prefix="/tts", tags=["tts"])
file_store = AudioFileStore()
tts_service = TTSService()


@router.post("/speak", response_model=TTSResponse)
def speak(payload: TTSRequest) -> TTSResponse:
    output_path = file_store.get_tts_output_path(".txt")
    generated = tts_service.synthesize_to_file(payload.text, output_path)
    return TTSResponse(
        audio_path=str(generated),
        mime_type="text/plain",
        engine=tts_service.engine,
    )
