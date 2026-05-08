from pathlib import Path
from uuid import uuid4

from app.core.config import settings


class AudioFileStore:
    def __init__(self) -> None:
        self.upload_dir = Path(settings.audio_upload_dir)
        self.output_dir = Path(settings.audio_output_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def get_upload_path(self, original_filename: str) -> Path:
        suffix = Path(original_filename).suffix or ".wav"
        return self.upload_dir / f"{uuid4().hex}{suffix}"

    def get_tts_output_path(self, suffix: str = ".wav") -> Path:
        return self.output_dir / f"{uuid4().hex}{suffix}"
