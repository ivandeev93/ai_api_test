import pytest

from app.services.email_service import email_service
from app.services.ai_service import ai_service

from app.schemas.ai import AIAnalysis
from app.core.enums import Category, Sentiment


async def fake_ai(comment):

    return AIAnalysis(
        category=Category.OTHER,
        sentiment=Sentiment.NEUTRAL,
    )


async def fake_email(*args, **kwargs):

    return None


@pytest.mark.asyncio
async def test_create_contact(
    client,
    monkeypatch,
):

    monkeypatch.setattr(
        ai_service,
        "analyze_comment",
        fake_ai,
    )

    monkeypatch.setattr(
        email_service,
        "send_owner_notification",
        fake_email,
    )

    monkeypatch.setattr(
        email_service,
        "send_user_confirmation",
        fake_email,
    )


    response = await client.post(
        "/api/contact",
        json={
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+123456789",
            "comment": "Hello, I need information",
        },
    )


    assert response.status_code == 201


    data = response.json()

    assert data["success"] is True


@pytest.mark.asyncio
async def test_contact_validation_error(
    client,
):

    response = await client.post(
        "/api/contact",
        json={
            "name": "",
            "email": "wrong-email",
            "phone": "1",
            "comment": "",
        },
    )


    assert response.status_code == 422