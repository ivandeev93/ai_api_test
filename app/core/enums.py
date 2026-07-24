from enum import Enum


class Category(str, Enum):
    SALES = "Sales"
    SUPPORT = "Support"
    QUESTION = "Question"
    PARTNERSHIP = "Partnership"
    OTHER = "Other"
    UNKNOWN = "Unknown"


class Sentiment(str, Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"
    UNKNOWN = "Unknown"