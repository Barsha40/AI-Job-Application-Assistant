
from crewai import Crew, Task, Process

from agents.crewai_cover_letter_agent import (
    create_cover_letter_agent
)

# Create agent
cover_agent = create_cover_letter_agent()

# Sample candidate information
candidate_name = "Alex"

resume = """
Education: B.Tech in Computer Science

Skills:
Python, SQL, FastAPI, Git

Projects:
1. Weather Application using Python
2. Student Management System using FastAPI
"""

job = """
Company: ABC Technologies

Position: Python Developer

Required Skills:
Python, SQL, FastAPI, Django, Git

Responsibilities:
Develop backend applications,
build REST APIs and work with databases.
"""

# Create task
cover_task = Task(
    description=f"""
    Generate a professional cover letter.

    Candidate Name:
    {candidate_name}

    Resume:
    {resume}

    Job Description:
    {job}

    Instructions:
    - Address the company professionally.
    - Highlight relevant candidate skills.
    - Mention relevant projects.
    - Explain interest in the position.
    - Use simple professional English.
    - Do not invent qualifications or experience.
    - Do not claim the candidate has skills
      that are not present in the resume.
    """,

    expected_output=(
        "A complete professional cover letter "
        "tailored to the candidate and job description."
    ),

    agent=cover_agent
)

# Create Crew
cover_crew = Crew(
    agents=[cover_agent],
    tasks=[cover_task],
    process=Process.sequential,
    verbose=True
)

# Execute
result = cover_crew.kickoff()

print("\n========== GENERATED COVER LETTER ==========")
print(result)
