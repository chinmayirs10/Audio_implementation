from pathlib import Path

from app.core.config import settings


class WhisperService:
    def __init__(self) -> None:
        self.engine = settings.stt_engine
        self.model_size = settings.stt_model_size

    def transcribe(self, audio_path: Path) -> tuple[str, str | None]:
        # Placeholder implementation for now; replace with faster-whisper integration.
        _ = audio_path
        return "STT not implemented yet. Wire faster-whisper here.", None
