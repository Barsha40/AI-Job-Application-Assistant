
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
else:
    client = genai.Client(api_key=api_key)

    print("\nAvailable Gemini models:\n")

    for model in client.models.list():
        methods = getattr(model, "supported_actions", [])
        if "generateContent" in methods:
            print(model.name)
