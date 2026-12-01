from flask_mail import Message
from app.extensions.mail import mail


class EmailService:

    @staticmethod
    def send_email(to, subject, body):
        message = Message(
            subject=subject,
            recipients=[to],
            body=body
        )

        mail.send(message)

    @staticmethod
    def send_html_email(to, subject, html):
        message = Message(
            subject=subject,
            recipients=[to],
            html=html
        )

        mail.send(message)
