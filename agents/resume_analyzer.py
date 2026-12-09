
import os
import json
from pathlib import Path
import time

from dotenv import load_dotenv
from google import genai


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_FILE)

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini
client = None

if API_KEY:
    client = genai.Client(api_key=API_KEY)


def analyze_resume(resume_text):

    """
    Analyze resume text using Gemini AI.
    Returns structured resume information.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if client is None:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    prompt = f"""
    You are a professional resume analyzer.

    Analyze the following resume and extract:

    1. Candidate skills
    2. Soft skills
    3. Education details
    4. Projects
    5. Work experience
    6. Certifications

    Rules:
    - Only use information present in the resume.
    - Never invent qualifications or experience.
    - If information is missing, return "Not specified".
    - Return valid JSON only.

    Required JSON structure:

    {{
        "technical_skills": ["string"],
        "soft_skills": ["string"],
        "education": ["string"],
        "projects": ["string"],
        "work_experience": ["string"],
        "certifications": ["string"]
    }}

    Resume:
    {resume_text}
    """

    
    try:

        for attempt in range(3):

            try:

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )

                if not response.text:
                    raise ValueError(
                        "Gemini returned an empty response."
                    )

                result = json.loads(response.text)

                return result

            except Exception as error:

                error_message = str(error)

                # Retry temporary server availability errors
                if (
                    ("503" in error_message or
                     "UNAVAILABLE" in error_message)
                    and attempt < 2
                ):

                    wait_time = 5 * (2 ** attempt)

                    print(
                        f"Gemini is busy. Retrying in "
                        f"{wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise

    except json.JSONDecodeError as error:

        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error

    except Exception as error:

        raise RuntimeError(
            f"Resume analysis failed: {error}"
        ) from error

