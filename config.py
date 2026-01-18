
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not set. Check .env file")

class Config:
    gemini_api_key = API_KEY

config_obj = Config()