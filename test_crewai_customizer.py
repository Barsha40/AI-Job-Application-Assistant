
from crewai import Crew, Task, Process

from agents.crewai_resume_customizer import (
    create_resume_customizer_agent
)

# Create agent
customizer_agent = create_resume_customizer_agent()

# Sample resume
resume = """
Skills: Python, SQL, Git
Education: B.Tech Computer Science
Projects:
1. Weather Application using Python
2. Student Management System
"""

# Sample job requirements
job = """
Job Title: Python Developer

Required Skills:
Python, SQL, FastAPI, Django, Git

Responsibilities:
Develop backend applications and REST APIs.
"""

# Create task
customizer_task = Task(
    description=f"""
    Compare the following resume with the job description.

    RESUME:
    {resume}

    JOB DESCRIPTION:
    {job}

    Identify:
    1. Matching skills
    2. Missing skills
    3. Relevant projects
    4. Improvement suggestions
    5. Approximate match percentage

    Do not invent skills or qualifications.
    Explain that the match percentage is an estimate.
    """,

    expected_output=(
        "A structured comparison containing matching skills, "
        "missing skills, relevant projects, improvement "
        "suggestions and estimated match percentage."
    ),

    agent=customizer_agent
)

# Create Crew
customizer_crew = Crew(
    agents=[customizer_agent],
    tasks=[customizer_task],
    process=Process.sequential,
    verbose=True
)

# Execute
result = customizer_crew.kickoff()

print("\n========== RESUME CUSTOMIZATION RESULT ==========")
print(result)
