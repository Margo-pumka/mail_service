import aio_pika

from client import MailClient
from service import MailService
from settings import Settings

async def get_mail_service() -> MailService:
    return MailService(mail_client=MailClient(settings=Settings()))

async def make_amqp_consumer():
    connection = await get_amqp_connection()
    channel = await connection.channel()
    queue = await channel.declare_queue('mail_queue', durable=True)
    mail_service = await get_mail_service()
    await queue.consume(mail_service.consume_mail)


async def get_amqp_connection() -> aio_pika.abc.AbstractConnection:
    settings = Settings()
    return await aio_pika.connect_robust(settings.AMQP_URL)
