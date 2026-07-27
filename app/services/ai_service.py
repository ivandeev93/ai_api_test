import json

import httpx
from pydantic import ValidationError

from app.core.config import settings
from app.core.enums import Category, Sentiment
from app.core.logger import logger
from app.schemas.ai import AIAnalysis
from app.services.metrics_service import metrics_service


class AIService:

    URL = "https://api.openai.com/v1/chat/completions"

    async def analyze_comment(
        self,
        comment: str,
    ) -> AIAnalysis:

        if not settings.OPENAI_API_KEY:
            logger.warning(
                "OPENAI_API_KEY is not configured. Using fallback."
            )
            return self._fallback()

        headers = {
            "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }

        prompt = f"""
Analyze the following customer message.

Return ONLY a valid JSON object.

Never use markdown.
Never explain anything.
Never wrap the JSON in code fences.

If you are unsure about the category,
use "Other".

Example:

{{
    "category": "Sales",
    "sentiment": "Positive"
}}

Allowed categories:

- Sales
- Support
- Question
- Partnership
- Other

Allowed sentiment:

- Positive
- Neutral
- Negative

Message:

{comment}
"""

        payload = {
            "model": settings.OPENAI_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an API that always returns "
                        "valid JSON."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            "temperature": 0,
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

            analysis = AIAnalysis(**result)

            logger.info(
                "AI analysis completed successfully."
            )

            return analysis

        except httpx.HTTPError as exc:

            logger.exception(
                f"OpenAI HTTP error: {exc}"
            )

        except json.JSONDecodeError as exc:

            logger.exception(
                f"Invalid JSON from OpenAI: {exc}"
            )

        except ValidationError as exc:

            logger.exception(
                f"OpenAI returned invalid schema: {exc}"
            )

        except Exception as exc:

            logger.exception(
                f"Unexpected AI error: {exc}"
            )

        metrics_service.increment("ai_failures")

        return self._fallback()

    @staticmethod
    def _fallback() -> AIAnalysis:

        logger.info(
            "Fallback AI analysis used."
        )

        return AIAnalysis(
            category=Category.UNKNOWN,
            sentiment=Sentiment.UNKNOWN,
        )


ai_service = AIService()