from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.db.database import get_db
from app.models.book import Book
from app.schemas.book import BookResponse

router = APIRouter()

db_depends = Annotated[Session, Depends(get_db)]


@router.get("/", response_model=list[BookResponse])
def obtener_libros(db: db_depends):
    stmt = select(Book).options(joinedload(Book.author))
    books = db.scalars(stmt).all()
    return books


@router.get("/{book_id}", response_model=BookResponse)
def obtener_libro(book_id: int, db: db_depends):
    stmt = select(Book).filter(Book.id == book_id)
    book = db.scalars(stmt).first()
    return book
