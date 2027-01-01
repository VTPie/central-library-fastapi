from datetime import date, datetime

from sqlalchemy import ForeignKey, String, func
from sqlalchemy.dialects.mysql import BIGINT, TIMESTAMP, YEAR
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class TimestampMixin:
    created_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP, default=func.now(), sort_order=100
    )
    updated_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP, default=func.now(), onupdate=func.now(), sort_order=101
    )


class Author(TimestampMixin, Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    birth_date: Mapped[date | None]


class Category(TimestampMixin, Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))


class Book(TimestampMixin, Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    cover_url: Mapped[str] = mapped_column(String(255))
    author_id: Mapped[int] = mapped_column(
        ForeignKey("authors.id", name="books_author_id_foreign")
    )
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", name="books_category_id_foreign")
    )
    published_year: Mapped[int | None] = mapped_column(YEAR)

    author: Mapped[Author] = relationship()
    category: Mapped[Category] = relationship()


class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    email_verified_at: Mapped[datetime | None] = mapped_column(TIMESTAMP)
    password: Mapped[str] = mapped_column(String(255))
