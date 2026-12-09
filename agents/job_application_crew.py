
from crewai import Crew, Task, Process

from agents.crewai_job_agent import create_job_analyzer_agent
from agents.crewai_resume_agent import create_resume_analyzer_agent
from agents.crewai_resume_customizer import (
    create_resume_customizer_agent
)
from agents.crewai_cover_letter_agent import (
    create_cover_letter_agent
)


def run_job_application_crew(
    candidate_name,
    resume_text,
    job_description
):

    # Create four agents
    job_agent = create_job_analyzer_agent()
    resume_agent = create_resume_analyzer_agent()
    customizer_agent = create_resume_customizer_agent()
    cover_agent = create_cover_letter_agent()

    # Task 1: Analyze job description
    job_task = Task(
        description="""
        Analyze this job description:

        {job_description}

        Extract job title, company name, technical skills,
        soft skills, experience level and responsibilities.

        Do not invent missing information.
        """,

        expected_output=(
            "Structured job analysis with all requested fields."
        ),

        agent=job_agent
    )

    # Task 2: Analyze resume
    resume_task = Task(
        description="""
        Analyze this candidate's resume:

        {resume_text}

        Extract technical skills, soft skills, education,
        projects, work experience and certifications.

        Do not invent missing information.
        """,

        expected_output=(
            "Structured resume analysis with all requested fields."
        ),

        agent=resume_agent
    )

    # Task 3: Customize resume
    customizer_task = Task(
        description="""
        Compare the candidate's resume analysis with
        the job analysis from the previous tasks.

        Identify:
        1. Matching skills
        2. Missing skills
        3. Relevant projects
        4. Improvement suggestions
        5. Estimated match percentage

        Do not invent qualifications or experience.
        Explain that the match percentage is an estimate.
        """,

        expected_output=(
            "Resume-job comparison with matching skills, "
            "missing skills, projects, suggestions "
            "and estimated match percentage."
        ),

        agent=customizer_agent,

        context=[job_task, resume_task]
    )

    # Task 4: Generate cover letter
    cover_task = Task(
        description="""
        Generate a professional cover letter for {candidate_name}.

        Use the resume analysis, job analysis and
        resume customization results from previous tasks.

        Highlight relevant skills and projects.

        Do not invent qualifications, skills or experience.
        Use simple professional English.
        """,

        expected_output=(
            "A complete professional cover letter "
            "tailored to the candidate and job."
        ),

        agent=cover_agent,

        context=[job_task, resume_task, customizer_task]
    )

    # Create the complete Crew
    job_application_crew = Crew(
        agents=[
            job_agent,
            resume_agent,
            customizer_agent,
            cover_agent
        ],

        tasks=[
            job_task,
            resume_task,
            customizer_task,
            cover_task
        ],

        process=Process.sequential,
        verbose=True
    )

    # Execute all tasks
    result = job_application_crew.kickoff(
        inputs={
            "candidate_name": candidate_name,
            "resume_text": resume_text,
            "job_description": job_description
        }
    )

    return result
