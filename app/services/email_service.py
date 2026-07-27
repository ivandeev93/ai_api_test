from email.message import EmailMessage

import aiosmtplib

from app.core.config import settings
from app.core.exceptions import EmailServiceException
from app.core.logger import logger


class EmailService:

    async def _send_email(
        self,
        recipient: str,
        subject: str,
        body: str,
    ) -> None:

        message = EmailMessage()

        message["From"] = settings.FROM_EMAIL
        message["To"] = recipient
        message["Subject"] = subject

        message.set_content(body)

        try:
            logger.info(
                f"SMTP connection: "
                f"host={settings.SMTP_HOST}, "
                f"port={settings.SMTP_PORT}, "
                f"user={settings.SMTP_USER}"
            )

            if not settings.SMTP_HOST:
                raise ValueError("SMTP_HOST is empty")

            if not settings.SMTP_USER:
                raise ValueError("SMTP_USER is empty")

            if not settings.SMTP_PASSWORD:
                raise ValueError("SMTP_PASSWORD is empty")

            await aiosmtplib.send(
                message,
                hostname=settings.SMTP_HOST,
                port=settings.SMTP_PORT,
                username=settings.SMTP_USER,
                password=settings.SMTP_PASSWORD,
                use_tls=True,
                timeout=10,
            )

            logger.info(f"Email successfully sent to {recipient}")

        except Exception as exc:
            logger.exception(exc)
            raise EmailServiceException()

    async def send_owner_notification(
        self,
        name: str,
        email: str,
        phone: str,
        comment: str,
        category: str,
        sentiment: str,
    ):

        body = f"""
New contact request

Name: {name}
Email: {email}
Phone: {phone}

Comment:

{comment}

AI analysis

Category: {category}
Sentiment: {sentiment}
"""

        await self._send_email(
            recipient=settings.OWNER_EMAIL,
            subject="New contact request",
            body=body,
        )

    async def send_user_confirmation(
        self,
        recipient: str,
        name: str,
    ):

        body = f"""
Hello, {name}!

Thank you for contacting us.

Your request has been received successfully.

We will contact you as soon as possible.
"""

        await self._send_email(
            recipient=recipient,
            subject="We received your request",
            body=body,
        )


email_service = EmailService()