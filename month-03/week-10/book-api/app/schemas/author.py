from pydantic import BaseModel, ConfigDict

from app.schemas.book import BookResponse


class AuthorCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    books: list[BookResponse]


class AuthorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    books: list[BookResponse]
