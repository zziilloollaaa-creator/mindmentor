import smtplib
import asyncio
from email.message import EmailMessage
from config import (
    ADMIN_CHAT_ID, SMTP_HOST, SMTP_PORT,
    SMTP_USER, SMTP_PASSWORD, ADMIN_EMAIL,
)


def _send_email_sync(subject, body):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = ADMIN_EMAIL
    msg.set_content(body)
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)


async def notify_admin(bot, text):
    # 1. Уведомление в Телеграм администратору
    try:
        await bot.send_message(ADMIN_CHAT_ID, text)
    except Exception as e:
        print("Telegram notify error:", e)
    # 2. Уведомление на почту
    try:
        await asyncio.to_thread(_send_email_sync, "Mind Mentor: новая оплата", text)
    except Exception as e:
        print("Email notify error:", e)
