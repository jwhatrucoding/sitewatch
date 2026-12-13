"""Send notifications about failed checks."""

import os
import smtplib
from email.message import EmailMessage

SMTP_HOST = "smtp.ionos.de"
SMTP_PORT = 465


def send_email(subject: str, body: str) -> None:
    """Send a plain text email to the configured alert recipient."""
    user = os.environ["SITEWATCH_SMTP_USER"]
    password = os.environ["SITEWATCH_SMTP_PASSWORD"]
    recipient = os.environ["SITEWATCH_ALERT_RECIPIENT"]

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = user
    message["To"] = recipient
    message.set_content(body)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
        smtp.login(user, password)
        smtp.send_message(message)
