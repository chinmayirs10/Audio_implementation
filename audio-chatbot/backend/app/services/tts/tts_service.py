from pathlib import Path

from app.core.config import settings


class TTSService:
    def __init__(self) -> None:
        self.engine = settings.tts_engine

    def synthesize_to_file(self, text: str, output_path: Path) -> Path:
        # Placeholder implementation for now; replace with pyttsx3/Coqui.
        # Writing plain text as a marker file keeps endpoint flow testable.
        output_path.write_text(
            f"TTS placeholder output.\nEngine: {self.engine}\nText: {text}\n",
            encoding="utf-8",
        )
        return output_path
