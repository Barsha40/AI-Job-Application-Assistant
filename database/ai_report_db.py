
from database.db import get_connection


def save_ai_report(
    job_analysis,
    resume_analysis,
    resume_customization,
    cover_letter,
    full_report
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO ai_reports (
            job_analysis,
            resume_analysis,
            resume_customization,
            cover_letter,
            full_report
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        job_analysis,
        resume_analysis,
        resume_customization,
        cover_letter,
        full_report
    ))

    conn.commit()
    report_id = cursor.lastrowid
    conn.close()

    return report_id


def get_all_ai_reports():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM ai_reports
        ORDER BY created_at DESC
    """)

    reports = cursor.fetchall()
    conn.close()

    return reports


def get_ai_report_by_id(report_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM ai_reports
        WHERE id = ?
    """, (report_id,))

    report = cursor.fetchone()
    conn.close()

    return report

def delete_ai_report(report_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM ai_reports
        WHERE id = ?
    """, (report_id,))

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    return deleted