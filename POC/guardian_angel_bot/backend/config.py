# backend/config.py
import os
from pydantic_settings import BaseSettings  # ✅ Correct import for Pydantic v2

class Settings(BaseSettings):
    # Mongo
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    MONGO_DB: str = os.getenv("MONGO_DB", "guardian")

    # Milvus
    MILVUS_HOST: str = os.getenv("MILVUS_HOST", "127.0.0.1")
    MILVUS_PORT: str = os.getenv("MILVUS_PORT", "19530")

    # Gemini
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    # Whisper
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "small")

    # Notifications mock config
    NOTIFIER_MODE: str = os.getenv("NOTIFIER_MODE", "mock")  # "mock" or "whatsapp"/"twilio"

    class Config:
        env_file = ".env"

settings = Settings()
