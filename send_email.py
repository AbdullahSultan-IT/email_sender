import os
import smtplib
import ssl


def send_email(message):
    username = os.environ["SMTP_USERNAME"]
    password = os.environ["SMTP_APP_PASSWORD"]
    receiver = os.environ["NEWS_RECIPIENT"]
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context()) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
