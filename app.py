
import streamlit as st
from pypdf import PdfReader
import io

from agents.job_analyzer import analyze_job_description
from agents.resume_analyzer import analyze_resume
from agents.resume_customizer import compare_resume_with_job
from agents.cover_letter_agent import generate_cover_letter
from agents.job_application_crew import run_job_application_crew
from utils.pdf_generator import generate_pdf
from database.ai_report_db import (
    save_ai_report,
    get_all_ai_reports,
    get_ai_report_by_id,
    delete_ai_report
)

from database.application_db import (
    add_application,
    get_all_applications,
    update_application_status,
    delete_application
)
from datetime import date

# Page configuration
st.set_page_config(
    page_title="AI Job Application Assistant",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Application title
st.title("💼 AI Job Application Assistant")

st.write(
    "Your personal assistant for job searching, "
    "resume analysis and application preparation."
)

st.divider()

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "Job Analyzer",
        "Resume Analyzer",
        "Resume Customizer",
        "Cover Letter Generator",
        "Application Tracker",
        "AI Multi-Agent Assistant",
        "Previous AI Reports"
    ]
)


# Dashboard
if page == "Dashboard":

    st.header("Welcome to Your Dashboard")

     # Add new AI report metrics here
    ai_reports = get_all_ai_reports()

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.metric(
                "Total AI Reports",
                len(ai_reports)
                )

    with col2:
        latest_report_id = ai_reports[0][0] if ai_reports else 0

        with st.container(border=True):
            st.metric(
                "Latest Report ID",
                latest_report_id
            )

    # Get applications from SQLite
    applications = get_all_applications()

    total_applications = len(applications)

    applied_count = sum(
        1 for app in applications if app[4] == "Applied"
    )

    interview_count = sum(
        1 for app in applications if app[4] == "Interview"
    )

    selected_count = sum(
        1 for app in applications if app[4] == "Selected"
    )

    rejected_count = sum(
        1 for app in applications if app[4] == "Rejected"
    )

    # Dashboard metrics
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        with st.container(border=True):
            st.metric("Total Applications", total_applications)

    with col2:
        with st.container(border=True):
            st.metric("Applied", applied_count)

    with col3:
        with st.container(border=True):
            st.metric("Interviews", interview_count)

    with col4:
        with st.container(border=True):
            st.metric("Selected", selected_count)

    with col5:
        with st.container(border=True):
            st.metric("Rejected", rejected_count)

    st.divider()

    # Application Analytics
    st.subheader("Application Analytics")

    status_data = {
        "Applied": applied_count,
        "Interview": interview_count,
        "Selected": selected_count,
        "Rejected": rejected_count
    }
    if total_applications > 0:

        chart_col, summary_col = st.columns([2, 1])

        with chart_col:
            st.bar_chart(
                status_data,
                x_label="Application Status",
                y_label="Number of Applications"
            )

        with summary_col:
            st.subheader("Status Summary")

            for status, count in status_data.items():

                st.write(f"**{status}**")

                st.progress(
                    count / total_applications
                )

                st.caption(
                    f"{count} application(s)"
                )

    else:
        st.info("Add your first job application to see analytics.")

    st.divider()

    # Recent AI Reports
    st.subheader("Recent AI Reports")

    recent_reports = get_all_ai_reports()

    if recent_reports:

        for report in recent_reports[:3]:

            report_id = report[0]
            created_at = report[1]

            with st.container(border=True):

                st.write(f"**AI Report #{report_id}**")
                st.caption(f"Created: {created_at}")

    else:
        st.info("No AI reports generated yet.")

    # Recent Applications
    st.subheader("Recent Applications")

    if applications:

        for app in applications[:5]:

            app_id, company, role, app_date, app_status = app

            with st.container(border=True):

                st.subheader(company)

                st.write(f"**Job Role:** {role}")

                col1, col2 = st.columns(2)

                with col1:
                    st.caption(f"Date: {app_date}")

                with col2:
                    st.caption(f"Status: {app_status}")

    else:
        st.info("No applications available yet.")

    st.divider()

    st.info(
        "Start by entering your job preferences "
        "and uploading a sample resume."
    )

    # Job Preferences
    st.subheader("Your Job Preferences")

    with st.form("job_preferences_form"):

        name = st.text_input("Name (optional)")

        job_role = st.text_input(
            "Preferred Job Role",
            placeholder="Example: Python Developer"
        )

        location = st.text_input(
            "Preferred Location",
            placeholder="Example: Kolkata"
        )

        experience = st.selectbox(
            "Experience Level",
            ["Fresher", "Internship", "1-2 Years", "3+ Years"]
        )

        salary = st.text_input(
            "Expected Salary",
            placeholder="Example: 3 LPA"
        )

        resume = st.file_uploader(
            "Upload Resume",
            type=["pdf", "txt"]
        )

        submitted = st.form_submit_button(
            "Save Preferences"
        )

        if submitted:

            if not job_role.strip():
                st.warning("Please enter your preferred job role.")

            else:
                st.session_state["preferences"] = {
                    "name": name,
                    "job_role": job_role,
                    "location": location,
                    "experience": experience,
                    "salary": salary
                }

                st.session_state["resume"] = resume

                st.success("Your preferences have been saved!")

    # Display saved preferences
    if "preferences" in st.session_state:

        st.subheader("Saved Preferences")

        st.json(st.session_state["preferences"])

    # Resume preview
    if "resume" in st.session_state:

        uploaded_resume = st.session_state["resume"]

        if uploaded_resume is not None:

            st.subheader("Uploaded Resume")

            try:
                if uploaded_resume.name.lower().endswith(".pdf"):

                    reader = PdfReader(
                        io.BytesIO(uploaded_resume.getvalue())
                    )

                    resume_text = "\n".join(
                        page.extract_text() or ""
                        for page in reader.pages
                    )

                else:
                    resume_text = uploaded_resume.getvalue().decode(
                        "utf-8"
                    )

                if resume_text.strip():
                    st.text_area(
                        "Resume Text Preview",
                        resume_text,
                        height=250
                    )
                else:
                    st.warning(
                        "No readable text found in this resume."
                    )

            except Exception as error:
                st.error(f"Could not read resume: {error}")


# Job Analyzer

elif page == "Job Analyzer":

    st.header("🔍 AI Job Description Analyzer")

    st.write(
        "Paste a job description below. Gemini AI will "
        "extract the important job requirements."
    )

    # Job description input
    job_description = st.text_area(
        "Enter Job Description",
        height=250,
        placeholder="Paste your job description here..."
    )

    # Analyze button
    if st.button("Analyze Job", type="primary"):

        if not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner("Gemini is analyzing the job..."):

                    result = analyze_job_description(
                        job_description
                    )

                st.success("Job analysis completed!")

                st.subheader("📋 Job Analysis Results")

                st.write("**Job Title:**", result["job_title"])

                st.write(
                    "**Company Name:**",
                    result["company_name"]
                )

                st.write(
                    "**Experience Level:**",
                    result["experience_level"]
                )

                st.subheader("Technical Skills")

                for skill in result["technical_skills"]:
                    st.write("•", skill)

                st.subheader("Soft Skills")

                for skill in result["soft_skills"]:
                    st.write("•", skill)

                st.subheader("Main Responsibilities")

                for responsibility in result["responsibilities"]:
                    st.write("•", responsibility)

                # Display complete JSON result
                with st.expander("View Complete JSON"):
                    st.json(result)

                # Save result in session
                st.session_state["job_analysis"] = result

            except Exception as error:

                st.error(f"Analysis failed: {error}")


# Resume Analyzer

elif page == "Resume Analyzer":

    st.header("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume and let Gemini extract "
        "your skills, education and projects."
    )

    resume_file = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "txt"],
        key="resume_analyzer_upload"
    )

    if st.button("Analyze Resume", type="primary"):

        if resume_file is None:

            st.warning("Please upload a resume first.")

        else:

            try:

                with st.spinner("Extracting resume information..."):

                    if resume_file.name.lower().endswith(".pdf"):

                        reader = PdfReader(
                            io.BytesIO(resume_file.getvalue())
                        )

                        resume_text = "\n".join(
                            page.extract_text() or ""
                            for page in reader.pages
                        )

                    else:

                        resume_text = resume_file.getvalue().decode(
                            "utf-8"
                        )

                    if not resume_text.strip():
                        st.error(
                            "No readable text found in the resume."
                        )

                        st.stop()

                    result = analyze_resume(resume_text)

                st.success("Resume analysis completed!")

                st.subheader("📋 Resume Analysis Results")

                sections = {
                    "Technical Skills": "technical_skills",
                    "Soft Skills": "soft_skills",
                    "Education": "education",
                    "Projects": "projects",
                    "Work Experience": "work_experience",
                    "Certifications": "certifications"
                }

                for heading, key in sections.items():

                    st.subheader(heading)

                    items = result.get(key, [])

                    if isinstance(items, list):

                        for item in items:
                            st.write("•", item)

                    else:
                        st.write(items)

                with st.expander("View Complete JSON"):
                    st.json(result)

                st.session_state["resume_analysis"] = result

            except Exception as error:

                st.error(f"Resume analysis failed: {error}")

# Resume Customizer

elif page == "Resume Customizer":

    st.header("🎯 AI Resume Customizer")

    st.write(
        "Compare your resume with job requirements."
    )

    resume_analysis = st.session_state.get("resume_analysis")
    job_analysis = st.session_state.get("job_analysis")

    if resume_analysis is None:
        st.warning(
            "Please analyze your resume first."
        )

    elif job_analysis is None:
        st.warning(
            "Please analyze a job description first."
        )

    else:

        st.success("Resume and job analysis are available.")

        if st.button("Compare Resume with Job", type="primary"):

            try:
                with st.spinner("Comparing your resume..."):

                    result = compare_resume_with_job(
                        resume_analysis,
                        job_analysis
                    )

                st.success("Comparison completed!")

                st.subheader("Estimated Skill Match")

                percentage = result["match_percentage"]

                st.metric(
                    "Job Match",
                    f"{percentage}%"
                )

                st.progress(int(percentage))

                st.write(result["match_summary"])

                st.subheader("Matching Skills")

                for skill in result["matching_skills"]:
                    st.write("✅", skill)

                st.subheader("Skills to Develop")

                for skill in result["missing_skills"]:
                    st.write("📚", skill)

                st.subheader("Relevant Projects")

                for project in result["relevant_projects"]:
                    st.write("📁", project)

                st.subheader("Improvement Suggestions")

                for suggestion in result["improvement_suggestions"]:
                    st.write("💡", suggestion)

                st.session_state["resume_customization"] = result

            except Exception as error:
                st.error(f"Comparison failed: {error}")


# Cover Letter Generator


elif page == "Cover Letter Generator":

    st.header("✉️ AI Cover Letter Generator")

    st.write(
        "Generate a professional cover letter using "
        "your resume and job information."
    )

    resume_analysis = st.session_state.get("resume_analysis")
    job_analysis = st.session_state.get("job_analysis")

    preferences = st.session_state.get("preferences", {})

    candidate_name = st.text_input(
        "Candidate Name",
        value=preferences.get("name", "")
    )

    if not resume_analysis:

        st.warning(
            "Please analyze your resume first."
        )

    elif not job_analysis:

        st.warning(
            "Please analyze a job description first."
        )

    else:

        st.success("Resume and job analysis are available.")

        if st.button(
            "Generate Cover Letter",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Gemini is writing your cover letter..."
                ):

                    cover_letter = generate_cover_letter(
                        resume_analysis,
                        job_analysis,
                        candidate_name or "Candidate"
                    )

                st.success("Cover letter generated successfully!")

                st.subheader("Your Cover Letter")

                st.text_area(
                    "Generated Cover Letter",
                    value=cover_letter,
                    height=400
                )

                st.download_button(
                    label="Download Cover Letter",
                    data=cover_letter,
                    file_name="cover_letter.txt",
                    mime="text/plain"
                )
                # Generate PDF files
                complete_report_pdf = generate_pdf(
                st.session_state.ai_full_report,
                title="AI Job Application Report"
                )

                cover_letter_pdf = generate_pdf(
                    st.session_state.ai_cover_letter,
                    title="Generated Cover Letter"
                )  

                st.download_button(
                    label="Download Complete AI Report (PDF)",
                    data=complete_report_pdf,
                    file_name="AI_Job_Application_Report.pdf",
                    mime="application/pdf",
                    key="download_complete_report_pdf"
                )

                st.download_button(
                    label="Download Cover Letter (PDF)",
                    data=cover_letter_pdf,
                    file_name="Cover_Letter.pdf",
                    mime="application/pdf",
                    key="download_cover_letter_pdf"
                )

                st.session_state["cover_letter"] = cover_letter

            except Exception as error:

                st.error(
                    f"Cover letter generation failed: {error}"
                )




# Application Tracker

elif page == "Application Tracker":

    st.title("📋 Application Tracker")
    st.write("Manage and track your job applications.")

    # Add new application
    st.subheader("Add New Application")

    with st.form("application_form"):

        company_name = st.text_input("Company Name")
        job_title = st.text_input("Job Title")

        application_date = st.date_input(
            "Application Date",
            value=date.today()
        )

        status = st.selectbox(
            "Application Status",
            ["Applied", "Interview", "Selected", "Rejected"]
        )

        submitted = st.form_submit_button("Add Application")

        if submitted:

            if company_name.strip() and job_title.strip():

                add_application(
                    company_name.strip(),
                    job_title.strip(),
                    application_date.isoformat(),
                    status
                )

                st.success("Application added successfully!")
                st.rerun()

            else:
                st.warning("Please enter company name and job title.")

    st.divider()

    # Display saved applications
    st.subheader("Your Applications")

    applications = get_all_applications()

    if applications:

        for application in applications:

            app_id, company, role, app_date, app_status = application

            with st.expander(f"{company} - {role}"):

                st.write("**Application Date:**", app_date)

                new_status = st.selectbox(
                    "Update Status",
                    ["Applied", "Interview", "Selected", "Rejected"],
                    index=[
                        "Applied",
                        "Interview",
                        "Selected",
                        "Rejected"
                    ].index(app_status),
                    key=f"status_{app_id}"
                )

                if st.button(
                    "Update Status",
                    key=f"update_{app_id}"
                ):

                    update_application_status(
                        app_id,
                        new_status
                    )

                    st.success("Status updated!")
                    st.rerun()

                if st.button(
                    "Delete Application",
                    key=f"delete_{app_id}"
                ):

                    delete_application(app_id)

                    st.success("Application deleted!")
                    st.rerun()

    else:
        st.info("No applications added yet.")



# AI Multi-Agent Assistant
elif page == "AI Multi-Agent Assistant":

    # Initialize AI report storage
    if "ai_task_outputs" not in st.session_state:
        st.session_state.ai_task_outputs = []

    if "ai_full_report" not in st.session_state:
        st.session_state.ai_full_report = ""

    if "ai_cover_letter" not in st.session_state:
        st.session_state.ai_cover_letter = ""

    st.header("AI Multi-Agent Job Application Assistant")

    st.write(
        "Our AI agents will analyze your resume, "
        "understand the job description, customize your resume, "
        "and generate a cover letter."
    )

    candidate_name = st.text_input("Enter Candidate Name")

    uploaded_resume = st.file_uploader(
        "Upload Your Resume (PDF or TXT)",
        type=["pdf", "txt"]
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=250
    )

    # Run AI Multi-Agent Assistant
    if st.button("Run AI Assistant"):

        if not candidate_name.strip():
            st.error("Please enter your name.")

        elif not job_description.strip():
            st.error("Please enter the job description.")

        elif uploaded_resume is None:
            st.error("Please upload your resume.")

        else:
            try:
                # Extract resume text

                if uploaded_resume.name.lower().endswith(".pdf"):

                    pdf_reader = PdfReader(io.BytesIO(uploaded_resume.getvalue()))

                    resume_text = ""

                    for page in pdf_reader.pages:
                        resume_text += page.extract_text() or ""

                elif uploaded_resume.name.lower().endswith(".txt"):

                    resume_text = uploaded_resume.getvalue().decode(
                    "utf-8",
                    errors="ignore"
                    )

                else:
                    st.error("Unsupported resume format.")
                    st.stop()


                # Check extracted resume content

                if not resume_text.strip():
                    st.error("Your uploaded resume contains no readable text.")
                    st.stop()

                else:
                    with st.spinner("AI agents are working... Please wait."):

                        result = run_job_application_crew(
                            candidate_name=candidate_name,
                            resume_text=resume_text,
                            job_description=job_description
                        )

                    # Store AI results
                    st.session_state.ai_task_outputs = result.tasks_output
                    st.session_state.ai_cover_letter = result.tasks_output[3].raw

                    agent_names = [
                        "1. Job Analysis Report",
                        "2. Resume Analysis Report",
                        "3. Resume Customization Report",
                        "4. Generated Cover Letter"
                    ]

                    # Prepare complete report
                    full_report = ""

                    for name, task_output in zip(
                        agent_names, result.tasks_output
                    ):
                        full_report += f"\n\n{'=' * 50}\n"
                        full_report += f"{name}\n"
                        full_report += f"{'=' * 50}\n\n"
                        full_report += task_output.raw

                    st.session_state.ai_full_report = full_report

                    # Save report in SQLite
                    report_id = save_ai_report(
                        job_analysis=result.tasks_output[0].raw,
                        resume_analysis=result.tasks_output[1].raw,
                        resume_customization=result.tasks_output[2].raw,
                        cover_letter=result.tasks_output[3].raw,
                        full_report=full_report
                    )


                    st.success("AI analysis completed!")
                    st.success(f"AI report saved! Report ID: {report_id}")

            except Exception as e:
                st.error(
                    "AI analysis failed. Please check your internet connection "
                    "or try again later."
                )

                with st.expander("Technical error details"):
                    st.code(str(e))

    # Display AI results
    if st.session_state.ai_task_outputs:

        st.subheader("AI Multi-Agent Results")

        agent_names = [
            "1. Job Analysis Report",
            "2. Resume Analysis Report",
            "3. Resume Customization Report",
            "4. Generated Cover Letter"
        ]

        for name, task_output in zip(
            agent_names, st.session_state.ai_task_outputs
        ):
            with st.expander(name, expanded=True):
                st.markdown(task_output.raw)

        
        # Download buttons
        st.divider()
        st.subheader("Download Your Reports")

        # TXT downloads
        st.download_button(
            label="Download Complete AI Report (TXT)",
            data=st.session_state.ai_full_report,
            file_name="AI_Job_Application_Report.txt",
            mime="text/plain",
            key="download_complete_report"
        )

        st.download_button(
            label="Download Cover Letter (TXT)",
            data=st.session_state.ai_cover_letter,
            file_name="Cover_Letter.txt",
            mime="text/plain",
            key="download_cover_letter"
        )

        # Generate PDF files
        complete_report_pdf = generate_pdf(
            st.session_state.ai_full_report,
            title="AI Job Application Report"
        )

        cover_letter_pdf = generate_pdf(
            st.session_state.ai_cover_letter,
            title="Generated Cover Letter"
        )

        # PDF downloads
        st.download_button(
            label="Download Complete AI Report (PDF)",
            data=complete_report_pdf,
            file_name="AI_Job_Application_Report.pdf",
            mime="application/pdf",
            key="download_complete_report_pdf"
        )

        st.download_button(
            label="Download Cover Letter (PDF)",
            data=cover_letter_pdf,
            file_name="Cover_Letter.pdf",
            mime="application/pdf",
            key="download_cover_letter_pdf"
        )

elif page == "Previous AI Reports":

    st.header("Previous AI Reports")

    # Fetch all saved reports
    reports = get_all_ai_reports()

    if not reports:
        st.info("No saved AI reports found.")

    else:
        st.write(f"Total saved reports: {len(reports)}")

        # Create report selection options
        report_options = {
            f"Report #{report[0]} - {report[1]}": report[0]
            for report in reports
        }

        selected_report_label = st.selectbox(
            "Select a saved report",
            list(report_options.keys())
        )

        selected_report_id = report_options[selected_report_label]

        # Fetch selected report
        report = get_ai_report_by_id(selected_report_id)

        if report:

            st.success(f"Viewing Report #{report[0]}")

            st.subheader("Job Analysis")
            st.markdown(report[2] or "No data available.")

            st.subheader("Resume Analysis")
            st.markdown(report[3] or "No data available.")

            st.subheader("Resume Customization")
            st.markdown(report[4] or "No data available.")

            st.subheader("Generated Cover Letter")
            st.markdown(report[5] or "No data available.")

            st.divider()

            st.subheader("Download Previous Report")

            st.download_button(
                "Download Complete Report (TXT)",
                data=report[6] or "",
                file_name=f"AI_Report_{report[0]}.txt",
                mime="text/plain"
            )

            # Generate PDF
            previous_pdf = generate_pdf(
                report[6] or "",
                title=f"AI Job Application Report #{report[0]}"
            )

            st.download_button(
                "Download Complete Report (PDF)",
                data=previous_pdf,
                file_name=f"AI_Report_{report[0]}.pdf",
                mime="application/pdf"
            )

            st.divider()

            st.subheader("Delete Report")

            if st.button(
                "Delete This Report",
                key=f"delete_report_{report[0]}"
            ):
                st.session_state.pending_delete_report_id = report[0]
                st.rerun()

            # Ask for confirmation
            if st.session_state.get("pending_delete_report_id") == report[0]:

                st.warning(
                    "Are you sure you want to delete this report?"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Yes, Delete", key="confirm_delete"):
                        deleted = delete_ai_report(report[0])

                        if deleted:
                            st.success("Report deleted successfully!")

                        del st.session_state.pending_delete_report_id
                        st.rerun()

                with col2:
                    if st.button("Cancel", key="cancel_delete"):
                        del st.session_state.pending_delete_report_id
                        st.rerun()