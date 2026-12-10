from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorResponse

router = APIRouter()

db_injection = Annotated[Session, Depends(get_db)]


@router.get("/")
def obtener_autores():
    return {"authors": []}


@router.get("/with-books", response_model=list[AuthorResponse])
def authors_with_books(db: db_injection):
    stmt = select(Author).options(selectinload(Author.books))

    authors = db.scalars(stmt).all()

    return authors


@router.get("/authors-books", response_model=list[AuthorResponse])
def authors_and_books(db: db_injection):
    stmt = select(Author).options(selectinload(Author.books))
    authors = db.scalars(stmt).all()

    return authors
