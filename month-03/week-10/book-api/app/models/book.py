from decimal import Decimal

from sqlalchemy import ForeignKey, Index, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base
from app.models.author import Author


class Book(Base):
    __tablename__ = "books"

    __table_args__ = (
        Index("idx_books_title", "title"),
        Index("idx_books_price", "price"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    published_year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    author_id: Mapped[int | None] = mapped_column(
        ForeignKey("authors.id"), nullable=True
    )
    author: Mapped[Author | None] = relationship(back_populates="books")
