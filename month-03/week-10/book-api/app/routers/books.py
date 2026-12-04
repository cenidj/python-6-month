from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.book import BookCreate
from app.services.book_service import create_book

router = APIRouter()

db_depends = Annotated[Session, Depends(get_db)]


@router.get("/")
def obtener_libros(db: db_depends):
    return {"message": "Sesion recibida correctamente"}


@router.get("/{book_id}")
def obtener_libro(book_id: int):
    return {"book_id": book_id}


@router.post("/")
def create_book_route(book: BookCreate):
    return create_book(book)
