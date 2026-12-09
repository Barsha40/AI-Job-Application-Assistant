
import os
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, LLM

# Load API key
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found.")

# Gemini configuration
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=API_KEY,
    temperature=0.2
)


def create_resume_analyzer_agent():

    resume_agent = Agent(
        role="Professional Resume Analyst",

        goal=(
            "Analyze resumes and accurately extract "
            "candidate skills, education, projects "
            "and experience."
        ),

        backstory=(
            "You are an experienced resume analyst. "
            "You understand technical skills, soft skills, "
            "education, projects and certifications. "
            "You never invent candidate information."
        ),

        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )

    return resume_agent
