from pydantic import BaseModel

from app.core.enums import Category, Sentiment


class AIAnalysis(BaseModel):
    category: Category
    sentiment: Sentiment