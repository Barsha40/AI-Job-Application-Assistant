
import os
import json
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


def compare_resume_with_job(resume_analysis, job_analysis):

    """
    Compare resume information with job requirements.
    Return honest resume improvement suggestions.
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
    You are a professional resume improvement assistant.

    Compare the candidate's resume with the job requirements.

    RESUME INFORMATION:
    {json.dumps(resume_analysis, indent=2)}

    JOB INFORMATION:
    {json.dumps(job_analysis, indent=2)}

    Your tasks:

    1. Identify matching technical skills.
    2. Identify missing required technical skills.
    3. Identify relevant projects.
    4. Suggest honest resume improvements.
    5. Calculate an approximate skill match percentage.

    Important rules:

    - Never invent candidate skills.
    - Never invent projects or experience.
    - Do not claim the candidate knows a missing skill.
    - Missing skills should be presented as learning areas.
    - Base suggestions only on the supplied information.
    - The match percentage must be between 0 and 100.
    - Explain that the percentage is an approximate
      comparison, not a hiring prediction.

    Return valid JSON only.

    Required JSON structure:

    {{
        "matching_skills": ["string"],
        "missing_skills": ["string"],
        "relevant_projects": ["string"],
        "improvement_suggestions": ["string"],
        "match_percentage": 0,
        "match_summary": "string"
    }}
    """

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

        percentage = result.get("match_percentage")

        if (
            not isinstance(percentage, (int, float))
            or isinstance(percentage, bool)
            or not 0 <= percentage <= 100
        ):
            raise ValueError(
                "Gemini returned an invalid match percentage."
            )

        return result

    except json.JSONDecodeError as error:

        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error

    except Exception as error:

        raise RuntimeError(
            f"Resume comparison failed: {error}"
        ) from error
