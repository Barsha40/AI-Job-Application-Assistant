
import os
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, LLM

# Load API key from the project root .env file
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# Configure Gemini for CrewAI
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=API_KEY,
    temperature=0.2
)


def create_job_analyzer_agent():

    job_analyzer = Agent(
        role="Professional Job Description Analyst",

        goal=(
            "Analyze job descriptions and identify "
            "important job requirements accurately."
        ),

        backstory=(
            "You are an experienced recruitment analyst. "
            "You understand technical skills, soft skills, "
            "job responsibilities and experience requirements."
        ),

        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )

    return job_analyzer
