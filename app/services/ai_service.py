import json

from google import genai
from pydantic import ValidationError

from app.core.config import settings
from app.core.enums import Category, Sentiment
from app.core.logger import logger
from app.schemas.ai import AIAnalysis
from app.services.metrics_service import metrics_service


class AIService:

    def __init__(self):

        self.client = None

        if settings.GEMINI_API_KEY:

            self.client = genai.Client(
                api_key=settings.GEMINI_API_KEY
            )

            logger.info(
                "Gemini client initialized."
            )

        else:

            logger.warning(
                "GEMINI_API_KEY is not configured. "
                "Using fallback."
            )

    async def analyze_comment(
            self,
            comment: str,
    ) -> AIAnalysis:

        if not self.client:
            return self._fallback()

        prompt = f"""
    Analyze customer message.

    Return ONLY JSON.

    Required format:

    {{
      "category": "Partnership",
      "sentiment": "Neutral"
    }}

    Allowed category values:

    Sales
    Support
    Question
    Partnership
    Other

    Allowed sentiment values:

    Positive
    Neutral
    Negative

    Customer message:

    {comment}
    """

        try:

            response = await self.client.aio.models.generate_content(
                model=settings.GEMINI_MODEL,
                contents=prompt,
                config={
                    "temperature": 0,
                    "response_mime_type": "application/json",
                },
            )

            content = response.text.strip()

            # убираем markdown если Gemini его добавил
            if content.startswith("```"):
                content = (
                    content
                    .replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

            logger.info(
                f"Gemini raw response: {content}"
            )

            result = json.loads(content)

            analysis = AIAnalysis(
                **result
            )

            logger.info(
                "Gemini analysis completed successfully."
            )

            return analysis


        except Exception as exc:

            logger.exception(
                f"Gemini analysis failed: {exc}"
            )

            metrics_service.increment(
                "ai_failures"
            )

            return self._fallback()



    @staticmethod
    def _fallback():

        logger.info(
            "Fallback AI analysis used."
        )


        return AIAnalysis(
            category=Category.UNKNOWN,
            sentiment=Sentiment.UNKNOWN,
        )


ai_service = AIService()