from database.application_db import (
    add_application,
    get_all_applications
)

add_application(
    "Google",
    "Python Developer",
    "2026-12-08",
    "Applied"
)

applications = get_all_applications()

for application in applications:
    print(application)