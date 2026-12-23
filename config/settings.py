import os
from pathlib import Path
from dotenv import load_dotenv

# Find the root project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the root .env file
load_dotenv(BASE_DIR / ".env")

# Weather
OPEN_METEO_BASE_URL = os.getenv("OPEN_METEO_BASE_URL")

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Agmarknet
AGMARKNET_BASE_URL = os.getenv("AGMARKNET_BASE_URL")
AGMARKNET_API_KEY = os.getenv("AGMARKNET_API_KEY")

# Translation
TRANSLATION_API = os.getenv("TRANSLATION_API")

# Whisper
WHISPER_MODEL = os.getenv("WHISPER_MODEL")

# YOLO
YOLO_MODEL_PATH = os.getenv("YOLO_MODEL_PATH")

# RAG
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")