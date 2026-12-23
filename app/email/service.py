import smtplib
import os
import logging
from email.message import EmailMessage
from dotenv import load_dotenv


load_dotenv()

logger = logging.getLogger("uvicorn.error")

def send_email(recipient,subject,body):

    message = EmailMessage()
    sender_email = os.getenv("SENDER_EMAIL")
    message["Subject"]=subject
    message["To"]=recipient
    message["From"] = sender_email

    message.set_content(body)

    try:
        with smtplib.SMTP(
            os.getenv("SMTP_HOST"),
            int(os.getenv("SMTP_PORT"))
        ) as server:
            server.starttls()

            server.login(
                os.getenv("SMTP_USERNAME"),
                os.getenv("SMTP_PASSWORD")
            )

            server.send_message(message)

        return True
    except Exception as e:
        logger.exception("Email error %r",e)
        print("Email error : ",e)
        return False



def send_html_email(recipient,subject,html_content):

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = os.getenv("SENDER_EMAIL")
    message["To"] = recipient

    message.set_content("Please view this email in an HTML-Compatiable email client.")

    message.add_alternative(html_content,subtype="html")

    try:
        with smtplib.SMTP(
            os.getenv("SMTP_HOST"),
            os.getenv("SMTP_PORT")
        ) as server:
            server.starttls()

            server.login(
                os.getenv("SMTP_USERNAME"),
                os.getenv('SMTP_PASSWORD')
            )

            server.send_message(message)
        return True
    except Exception as e:
        print("Email error : ",e)
        return False