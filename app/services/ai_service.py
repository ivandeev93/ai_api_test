import json

import httpx

from app.core.config import settings
from app.core.logger import logger
from app.schemas.ai import AIAnalysis
from app.services.metrics_service import metrics_service
from app.core.enums import Category, Sentiment


class AIService:

    URL = "https://api.openai.com/v1/chat/completions"

    async def analyze_comment(self, comment: str) -> AIAnalysis:

        if not settings.OPENAI_API_KEY:
            return self._fallback()

        headers = {
            "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }

        prompt = f"""
Analyze the following customer message.

Return ONLY a valid JSON object.

Do not use markdown.
Do not explain anything.

Example:

{{
    "category": "Sales",
    "sentiment": "Positive"
}}

Categories:
- Sales
- Support
- Question
- Partnership
- Other

Sentiment:
- Positive
- Neutral
- Negative

Message:
{comment}
"""

        payload = {
            "model": "gpt-4.1-mini",
            "messages": [
                {
                    "role": "system",
                    "content": "You are an API that always returns valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0
        }

        try:
            async with httpx.AsyncClient(timeout=20) as client:
                response = await client.post(
                    self.URL,
                    headers=headers,
                    json=payload,
                )

            response.raise_for_status()

            content = response.json()["choices"][0]["message"]["content"]

            result = json.loads(content)

            return AIAnalysis(**result)

        except Exception as exc:
            logger.exception(exc)

            metrics_service.increment("ai_failures")

            return self._fallback()

    @staticmethod
    def _fallback() -> AIAnalysis:
        return AIAnalysis(
            category=Category.UNKNOWN,
            sentiment=Sentiment.UNKNOWN,
        )


ai_service = AIService()