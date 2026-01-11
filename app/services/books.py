"""Logica di business libri."""

from sqlalchemy import select, update, delete, asc, desc
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import date

from app.db.models import Book, Author
from app.schemas.books import BookCreate, BookUpdate

# CREA LIBRO
async def create_book(session: AsyncSession, data: BookCreate) -> Book:
    if not (1 <= len(data.title) <= 200):
        raise ValueError("Il titolo deve essere tra 1 e 200 caratteri.")
    if data.isbn:
        result = await session.execute(select(Book).where(Book.isbn == data.isbn))
        if result.scalar_one_or_none():
            raise IntegrityError(None, None, "ISBN duplicato.")
    if data.author_id:
        author = await session.execute(select(Author).where(Author.id == data.author_id))
        if not author.scalar_one_or_none():
            raise ValueError("author_id non esistente.")
    if data.pages is not None and data.pages < 1:
        raise ValueError("pages deve essere >= 1.")
    book = Book(**data.model_dump())
    session.add(book)
    await session.flush()
    return book

# OTTIENI LIBRO PER ID
async def get_book(session: AsyncSession, book_id: int) -> Optional[Book]:
    result = await session.execute(select(Book).where(Book.id == book_id))
    return result.scalar_one_or_none()

# LISTA LIBRI CON FILTRI/PAGINAZIONE/ORDINAMENTO
async def list_books(
    session: AsyncSession,
    q: Optional[str] = None,
    author_id: Optional[int] = None,
    isbn: Optional[str] = None,
    category: Optional[str] = None,
    language: Optional[str] = None,
    offset: int = 0,
    limit: int = 50,
    sort: str = "title"
) -> List[Book]:
    stmt = select(Book)
    if q:
        stmt = stmt.where(Book.title.ilike(f"%{q}%"))
    if author_id:
        stmt = stmt.where(Book.author_id == author_id)
    if isbn:
        stmt = stmt.where(Book.isbn == isbn)
    if category:
        stmt = stmt.where(Book.category == category)
    if language:
        stmt = stmt.where(Book.language == language)
    if sort == "title":
        stmt = stmt.order_by(asc(Book.title))
    elif sort == "-title":
        stmt = stmt.order_by(desc(Book.title))
    elif sort == "published_date":
        stmt = stmt.order_by(asc(Book.published_date))
    elif sort == "-published_date":
        stmt = stmt.order_by(desc(Book.published_date))
    stmt = stmt.offset(offset).limit(limit)
    result = await session.execute(stmt)
    return result.scalars().all()

# AGGIORNA LIBRO
async def update_book(session: AsyncSession, book_id: int, data: BookUpdate) -> Optional[Book]:
    book = await get_book(session, book_id)
    if not book:
        return None
    if data.title is not None:
        if not (1 <= len(data.title) <= 200):
            raise ValueError("Il titolo deve essere tra 1 e 200 caratteri.")
        book.title = data.title
    if data.isbn is not None:
        if data.isbn != book.isbn:
            result = await session.execute(select(Book).where(Book.isbn == data.isbn))
            if result.scalar_one_or_none():
                raise IntegrityError(None, None, "ISBN duplicato.")
        book.isbn = data.isbn
    if data.author_id is not None:
        if data.author_id != book.author_id:
            author = await session.execute(select(Author).where(Author.id == data.author_id))
            if not author.scalar_one_or_none():
                raise ValueError("author_id non esistente.")
        book.author_id = data.author_id
    if data.published_date is not None:
        book.published_date = data.published_date
    if data.category is not None:
        book.category = data.category
    if data.language is not None:
        book.language = data.language
    if data.pages is not None:
        if data.pages < 1:
            raise ValueError("pages deve essere >= 1.")
        book.pages = data.pages
    if data.summary is not None:
        book.summary = data.summary
    session.add(book)
    await session.flush()
    return book

# ELIMINA LIBRO
async def delete_book(session: AsyncSession, book_id: int) -> bool:
    book = await get_book(session, book_id)
    if not book:
        return False
    await session.delete(book)
    await session.flush()
    return True
