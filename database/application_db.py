
from database.db import get_connection


def add_application(company_name, job_title, application_date, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications
        (company_name, job_title, application_date, status)
        VALUES (?, ?, ?, ?)
    """, (company_name, job_title, application_date, status))

    conn.commit()
    conn.close()


def get_all_applications():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, company_name, job_title, application_date, status
        FROM applications
        ORDER BY id DESC
    """)

    applications = cursor.fetchall()
    conn.close()

    return applications


def update_application_status(application_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET status = ?
        WHERE id = ?
    """, (status, application_id))

    conn.commit()
    conn.close()


def delete_application(application_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (application_id,)
    )

    conn.commit()
    conn.close()
