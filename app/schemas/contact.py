from pydantic import BaseModel, EmailStr, Field
from pydantic import ConfigDict

from app.core.enums import Category, Sentiment


class ContactRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=6, max_length=20)
    comment: str = Field(..., min_length=5, max_length=1000)


class ContactResponse(BaseModel):
    success: bool
    message: str
    category: Category
    sentiment: Sentiment

    model_config = ConfigDict(from_attributes=True)