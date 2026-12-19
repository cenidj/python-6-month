from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.db.database import get_db
from app.models.author import Author
from app.models.book import Book
from app.schemas.book import BookCreate, BookResponse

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

    if book is None:
        raise HTTPException(status_code=404, detail="Book does not exist")

    return book


@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book_data: BookCreate, db: db_depends):
    if book_data.author_id is not None:
        stmt = select(Author).where(Author.id == book_data.author_id)
        author = db.scalar(stmt)

        if author is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Author does not exist in the database",
            )

    book = Book(**book_data.model_dump())

    try:
        db.add(book)
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A database constraint prevented the book from being saved",
        ) from exc

    db.refresh(book)
    return book
