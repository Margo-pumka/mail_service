import os

from pydantic_settings import BaseSettings

from dotenv import load_dotenv
load_dotenv(".local.env")


class Settings(BaseSettings):
    FROM_EMAIL: str = ""
    SMTP_PORT: int = 465
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PASSWORD: str = ""
    AMQP_URL: str = "amqp://guest:guest@localhost:5672/"
