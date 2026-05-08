import os
from dotenv import load_dotenv


load_dotenv()


class Settings:
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    request_timeout_seconds: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "120"))
    audio_upload_dir: str = os.getenv("AUDIO_UPLOAD_DIR", "backend/storage/uploads")
    audio_output_dir: str = os.getenv("AUDIO_OUTPUT_DIR", "backend/storage/outputs")
    stt_engine: str = os.getenv("STT_ENGINE", "faster-whisper")
    stt_model_size: str = os.getenv("STT_MODEL_SIZE", "base")
    tts_engine: str = os.getenv("TTS_ENGINE", "pyttsx3")


settings = Settings()
