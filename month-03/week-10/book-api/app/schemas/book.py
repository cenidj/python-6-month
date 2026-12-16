from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    price: Decimal = Field(ge=0)
    published_year: int | None = None
    author_id: int | None = None


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    price: Decimal
    published_year: int | None
    author_id: int | None
