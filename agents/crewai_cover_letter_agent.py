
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
    temperature=0.4
)


def create_cover_letter_agent():

    cover_letter_agent = Agent(
        role="Professional Cover Letter Writer",

        goal=(
            "Generate professional and personalized "
            "cover letters based on candidate information "
            "and job requirements."
        ),

        backstory=(
            "You are an experienced career consultant "
            "and professional cover letter writer. "
            "You create clear, impressive and honest "
            "cover letters that connect candidate skills "
            "with job requirements."
        ),

        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )

    return cover_letter_agent
