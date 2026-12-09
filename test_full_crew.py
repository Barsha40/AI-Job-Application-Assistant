
from agents.job_application_crew import (
    run_job_application_crew
)

# Sample candidate resume
resume_text = """
Education: B.Tech in Computer Science

Skills:
Python, SQL, FastAPI, Git

Projects:
1. Weather Application using Python
2. Student Management System using FastAPI

Certifications:
Python Programming Certificate
"""

# Sample job description
job_description = """
Company: ABC Technologies

Job Title: Python Developer

Required Skills:
Python, SQL, FastAPI, Django, Git

Responsibilities:
- Develop backend applications.
- Build REST APIs.
- Work with databases.

Experience: Fresher or Internship
"""

# Execute complete workflow
result = run_job_application_crew(
    candidate_name="Alex",
    resume_text=resume_text,
    job_description=job_description
)

print("\n========== FINAL JOB APPLICATION RESULT ==========")
print(result)
