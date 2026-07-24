from app.schemas.contact import ContactRequest, ContactResponse

from app.services.ai_service import ai_service
from app.services.email_service import email_service
from app.services.metrics_service import metrics_service


class ContactService:

    async def process_contact(self, data: ContactRequest) -> ContactResponse:

        # считаем успешное обращение
        metrics_service.increment("total_requests")

        # AI анализ комментария
        ai_result = await ai_service.analyze_comment(data.comment)

        # письмо владельцу сайта
        await email_service.send_owner_notification(
            name=data.name,
            email=data.email,
            phone=data.phone,
            comment=data.comment,
            category=ai_result.category.value,
            sentiment=ai_result.sentiment.value,
        )

        # письмо пользователю
        await email_service.send_user_confirmation(
            recipient=data.email,
            name=data.name,
        )

        return ContactResponse(
            success=True,
            message="Your request has been successfully received.",
            category=ai_result.category,
            sentiment=ai_result.sentiment,
        )


contact_service = ContactService()