
import os
import json

from dotenv import load_dotenv
from pathlib import Path
from google import genai
import time


# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from the main project folder
ENV_FILE = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_FILE)

API_KEY = os.getenv("GEMINI_API_KEY")

# TEMPORARY CHECK
print("ENV file exists:", ENV_FILE.exists())
print("API key loaded:", bool(API_KEY))

# Initialize Gemini client
client = None

if API_KEY:
    client = genai.Client(api_key=API_KEY)



def analyze_job_description(job_description):

    """
    Analyze a job description using Gemini AI.
    Returns structured job analysis.
    """

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    if client is None:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    prompt = f"""
    You are a professional job description analyst.

    Analyze the following job description.

    Extract:
    1. Job title
    2. Company name
    3. Technical skills
    4. Soft skills
    5. Experience level
    6. Main responsibilities

    Rules:
    - Only use information from the given description.
    - Do not invent missing information.
    - Use "Not specified" when information is missing.
    - Return valid JSON only.

    Required JSON structure:

    {{
        "job_title": "string",
        "company_name": "string",
        "technical_skills": ["string"],
        "soft_skills": ["string"],
        "experience_level": "string",
        "responsibilities": ["string"]
    }}

    Job Description:
    {job_description}
    """

    # Retry temporary Gemini 503 errors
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

                if (
                    ("503" in error_message or
                     "UNAVAILABLE" in error_message)
                    and attempt < 2
                ):

                    wait_time = 5 * (2 ** attempt)

                    print(
                        f"Gemini busy. Retrying in "
                        f"{wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise

    except Exception as error:

        raise RuntimeError(
            f"Job analysis failed: {error}"
        ) from error
