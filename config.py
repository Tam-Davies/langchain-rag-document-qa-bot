import os
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")

# API configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Validate configuration
if not GOOGLE_API_KEY:
    raise EnvironmentError(
        "GOOGLE_API_KEY is missing. Check your .env file."
    )
