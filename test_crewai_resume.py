
from crewai import Crew, Task, Process

from agents.crewai_resume_agent import (
    create_resume_analyzer_agent
)

# Create Resume Analyzer Agent
resume_agent = create_resume_analyzer_agent()

# Create task
resume_task = Task(
    description="""
    Analyze this sample resume:

    Name: Alex
    Education: B.Tech in Computer Science
    Skills: Python, SQL, FastAPI, Git
    Projects:
    - Weather Application using Python
    - Student Management System using FastAPI

    Certifications:
    - Python Programming Certificate

    Extract:
    1. Technical skills
    2. Soft skills
    3. Education
    4. Projects
    5. Work experience
    6. Certifications

    Do not invent missing information.
    Mark missing information as Not specified.
    """,

    expected_output=(
        "A structured resume analysis with technical skills, "
        "soft skills, education, projects, work experience "
        "and certifications."
    ),

    agent=resume_agent
)

# Create Crew
resume_crew = Crew(
    agents=[resume_agent],
    tasks=[resume_task],
    process=Process.sequential,
    verbose=True
)

# Execute
result = resume_crew.kickoff()

print("\n========== RESUME ANALYSIS RESULT ==========")
print(result)
