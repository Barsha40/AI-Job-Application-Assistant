
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_FILE)

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = None

if API_KEY:
    client = genai.Client(api_key=API_KEY)


def generate_cover_letter(
    resume_analysis,
    job_analysis,
    candidate_name="Candidate"
):

    """
    Generate a customized cover letter using Gemini.
    """

    if not resume_analysis or not job_analysis:
        raise ValueError(
            "Resume analysis and job analysis are required."
        )

    if client is None:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    prompt = f"""
    You are a professional career writing assistant.

    Write a professional cover letter for the candidate.

    CANDIDATE NAME:
    {candidate_name}

    RESUME INFORMATION:
    {resume_analysis}

    JOB INFORMATION:
    {job_analysis}

    Instructions:

    1. Write a professional cover letter.
    2. Connect the candidate's real skills to the job.
    3. Mention relevant projects when appropriate.
    4. Show interest in the position.
    5. Use simple, professional English.
    6. Keep the letter around 200-300 words.
    7. Do not invent experience, skills or qualifications.
    8. Do not invent contact details.
    9. Use placeholders for missing company or recipient details.
    10. Return only the cover letter text.

    The cover letter should include:

    - Professional greeting
    - Introduction
    - Relevant skills and projects
    - Why the candidate is interested
    - Professional closing
    """

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response."
            )

        return response.text.strip()

    except Exception as error:

        raise RuntimeError(
            f"Cover letter generation failed: {error}"
        ) from error
