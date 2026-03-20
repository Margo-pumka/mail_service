import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from settings import Settings


class MailClient:

    def __init__(self, settings: Settings):
        self.settings = settings

    def send_email_task(self, subject: str, text: str, to: str) -> None:
        msg = self.__build_message(subject, text, to)
        self._send_email(msg)

    def __build_message(self, subject: str, text: str, to: str) -> MIMEMultipart:
        msg = MIMEMultipart()
        msg["Subject"] = subject
        msg["From"] = self.settings.FROM_EMAIL
        msg["To"] = to
        msg.attach(MIMEText(text, "plain"))
        return msg

    def _send_email(self, msg: MIMEMultipart) -> None:
        server = smtplib.SMTP_SSL(self.settings.SMTP_HOST, self.settings.SMTP_PORT)
        server.login(self.settings.FROM_EMAIL, self.settings.SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()