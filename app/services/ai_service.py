from google import genai

from app.core.config import settings
from app.core.enums import Category, Sentiment
from app.core.logger import logger
from app.schemas.ai import AIAnalysis
from app.services.metrics_service import metrics_service


AI_PROMPT = """
You are a backend API.

Analyze the customer's message.

Return ONLY the requested structured response.

Category must be one of:
- Sales
- Support
- Question
- Partnership
- Other

Sentiment must be one of:
- Positive
- Neutral
- Negative

Customer message:

{comment}
"""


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

        try:
            analysis = await self._call_gemini(comment)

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

    async def _call_gemini(
        self,
        comment: str,
    ) -> AIAnalysis:

        response = await self.client.aio.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=AI_PROMPT.format(
                comment=comment
            ),
            config={
                "temperature": 0,
                "response_mime_type": "application/json",
                "response_schema": AIAnalysis,
            },
        )

        logger.info(
            f"Gemini parsed response: {response.parsed}"
        )

        return response.parsed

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