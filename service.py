import json
from dataclasses import dataclass

import aio_pika

from client import MailClient
from schemas import UserMessageBody
from utils import get_amqp_connection


@dataclass
class MailService:

    def __init__(self, mail_client: MailClient):
        self.mail_client = mail_client

    async def consume_mail(self, message: aio_pika.IncomingMessage):
        async with message.process():
            email_body = UserMessageBody(**json.loads(message.body.decode()))
            correlation_id = message.correlation_id
            try:
                self.send_email(subject=email_body.subject, text=email_body.message, to=email_body.user_email)
            except Exception as e:
                await self.send_email_fail_callback(email=email_body.user_email, correlation_id=correlation_id, exception=e)

    @staticmethod
    async def send_email_fail_callback(email: str, correlation_id: str, exception: Exception) -> None:
        connection = await get_amqp_connection()
        channel = await connection.channel()
        async with connection:
            message = aio_pika.Message(
                body=f"Usermail {email} failed with exception {exception}".encode(),
                correlation_id=correlation_id
            )
            await channel.default_exchange.publish(
                message=message,
                routing_key="callback_mail_queue"
            )

    def send_email(self, subject: str, text: str, to: str) -> None:
        self.mail_client.send_email_task(subject, text, to)
