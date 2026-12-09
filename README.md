# AI Job Application Assistant

An AI-powered job application management system built using Python, Streamlit, CrewAI, and Google Gemini.

## Project Overview

The AI Job Application Assistant helps candidates analyze job descriptions, evaluate resumes, customize resumes, generate cover letters, and manage job applications through an interactive dashboard.

## Features

- **Dashboard:** View application statistics and AI report history.
- **Job Analyzer:** Analyze job descriptions.
- **Resume Analyzer:** Evaluate resumes and identify skill gaps.
- **Resume Customizer:** Customize resume content for job requirements.
- **Cover Letter Generator:** Generate personalized cover letters.
- **Application Tracker:** Track application statuses.
- **AI Multi-Agent Assistant:** Uses four CrewAI agents to perform job and resume analysis and generate a cover letter.
- **Report Management:** Save, view, download, and delete AI reports.
- **PDF and TXT Export:** Download generated reports.

## Technologies Used

- Python
- Streamlit
- CrewAI
- Google Gemini API
- SQLite
- ReportLab
- PyPDF2

## Project Structure

```text
AI_Job_Application_Assistant/
├── agents/
├── database/
├── data/
├── utils/
├── app.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and configure your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Start the application:

```bash
streamlit run app.py
```

## Database

SQLite is used to store job applications and AI-generated reports.

## Future Improvements

- Job search API integration.
- More advanced resume scoring.
- User authentication.
- Additional report formats.
- Improved AI recommendations.
- Integration with Indian job platforms and job-search APIs.
- Search job opportunities by job title, location, skills, experience, and salary.
- AI-powered job matching based on candidate resumes.
- Automated job recommendations for Indian job seekers.

## Author

Developed as a Python and AI/ML learning project.