from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorResponse

router = APIRouter()

db_injection = Annotated[Session, Depends(get_db)]


@router.get("/", response_model=list[AuthorResponse])
def obtener_autores(db: db_injection):
    stmt = select(Author).options(selectinload(Author.books))
    authors = db.scalars(stmt).all()
    return authors


@router.get("/{author_id}", response_model=AuthorResponse)
def author_by_id(author_id: int, db: db_injection):
    stmt = (
        select(Author).where(Author.id == author_id).options(selectinload(Author.books))
    )
    author = db.scalar(stmt)

    if not author:
        raise HTTPException(status_code=404, detail="No author found with given id")

    return author
