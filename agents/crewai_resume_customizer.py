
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


def create_resume_customizer_agent():

    customizer_agent = Agent(
        role="Professional Resume Customization Specialist",

        goal=(
            "Compare candidate resumes with job requirements "
            "and suggest relevant improvements."
        ),

        backstory=(
            "You are an experienced career and resume specialist. "
            "You identify matching skills, missing skills and "
            "relevant projects. You provide honest suggestions "
            "without inventing qualifications or experience."
        ),

        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )

    return customizer_agent
