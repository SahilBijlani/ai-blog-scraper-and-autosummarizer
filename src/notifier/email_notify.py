# src/notifier/email_notify.py
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', 587))
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
FROM_NAME = os.getenv('EMAIL_FROM_NAME', 'BlogFire')
FROM_EMAIL = EMAIL_USERNAME

def send_email(to_email: str, subject: str, body: str):
    if not EMAIL_USERNAME or not EMAIL_PASSWORD:
        raise RuntimeError("EMAIL_USERNAME and EMAIL_PASSWORD must be set in env")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"{FROM_NAME} <{FROM_EMAIL}>"
    msg["To"] = to_email

    part1 = MIMEText(body, "plain")
    msg.attach(part1)

    with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
        server.ehlo()
        server.starttls()
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        server.sendmail(FROM_EMAIL, to_email, msg.as_string())
    return True
