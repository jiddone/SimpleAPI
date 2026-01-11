"""Modelli ORM (Book, Author)."""
from datetime import date
from sqlalchemy import String, Integer, Date, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional

from app.db.base import Base


class Author(Base):
    """Modello per gli autori."""
    
    __tablename__ = "authors"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relazione con libri
    books: Mapped[list["Book"]] = relationship("Book", back_populates="author")


class Book(Base):
    """Modello per i libri."""
    
    __tablename__ = "books"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    isbn: Mapped[Optional[str]] = mapped_column(String(20), unique=True, nullable=True, index=True)
    published_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    author_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("authors.id"), nullable=True)
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    language: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    pages: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relazione con autore
    author: Mapped[Optional["Author"]] = relationship("Author", back_populates="books")
