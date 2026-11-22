
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Project root directory
BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-later")

    UPLOAD_FOLDER = BASE_DIR / "data" / "uploads"

    VECTOR_STORE_FOLDER = BASE_DIR / "data" / "vector_store"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB

    ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
