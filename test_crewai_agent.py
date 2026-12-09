
from crewai import Crew, Task, Process

from agents.crewai_job_agent import create_job_analyzer_agent


# Create agent
job_agent = create_job_analyzer_agent()

# Create task
job_task = Task(
    description="""
    Analyze this sample job description:

    Company: ABC Technologies
    Job Title: Python Developer

    Required skills: Python, SQL, FastAPI and Git.

    Responsibilities:
    - Develop backend applications.
    - Build REST APIs.
    - Work with databases.

    Experience: Fresher or Internship.

    Identify:
    1. Job title
    2. Company name
    3. Technical skills
    4. Soft skills (only if specified)
    5. Experience level
    6. Responsibilities

    Do not invent missing information.
    """,

    expected_output=(
        "A clear job analysis containing the job title, "
        "company, technical skills, soft skills, "
        "experience level and responsibilities."
    ),

    agent=job_agent
)

# Create Crew
job_crew = Crew(
    agents=[job_agent],
    tasks=[job_task],
    process=Process.sequential,
    verbose=True
)

# Execute
result = job_crew.kickoff()

print("\n========== JOB ANALYSIS RESULT ==========")
print(result)
