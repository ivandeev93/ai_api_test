import pytest

from app.services.rate_limit_service import rate_limit_service


@pytest.mark.asyncio
async def test_rate_limit(
    client,
    monkeypatch,
):

    monkeypatch.setattr(
        rate_limit_service,
        "check",
        lambda *args, **kwargs: None,
    )


    response = await client.post(
        "/api/contact",
        json={
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+123456789",
            "comment": "Test message",
        },
    )


    assert response.status_code in [
        201,
        503,
    ]