"""Endpoint CRUD libri."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.core.security import get_current_user
from app.schemas.books import BookCreate, BookUpdate, BookRead
from app.services.books import (
    create_book, get_book, list_books, update_book, delete_book
)

router = APIRouter(prefix="/api/v1/books", tags=["books"])

@router.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
async def create_book_endpoint(
    data: BookCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    try:
        book = await create_book(db, data)
        return book
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except IntegrityError:
        raise HTTPException(status_code=409, detail="ISBN duplicato")

@router.get("/{book_id}", response_model=BookRead)
async def get_book_endpoint(
    book_id: int,
    db: AsyncSession = Depends(get_db)
):
    book = await get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Libro non trovato")
    return book

@router.get("", response_model=List[BookRead])
async def list_books_endpoint(
    q: Optional[str] = Query(None),
    author_id: Optional[int] = Query(None),
    isbn: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    language: Optional[str] = Query(None),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    sort: str = Query("title", pattern="^(title|published_date|-title|-published_date)$"),
    db: AsyncSession = Depends(get_db)
):
    books = await list_books(
        db,
        q=q,
        author_id=author_id,
        isbn=isbn,
        category=category,
        language=language,
        offset=offset,
        limit=limit,
        sort=sort
    )
    return books

@router.patch("/{book_id}", response_model=BookRead)
async def update_book_endpoint(
    book_id: int,
    data: BookUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    try:
        book = await update_book(db, book_id, data)
        if not book:
            raise HTTPException(status_code=404, detail="Libro non trovato")
        return book
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except IntegrityError:
        raise HTTPException(status_code=409, detail="ISBN duplicato")

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book_endpoint(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    result = await delete_book(db, book_id)
    if not result:
        raise HTTPException(status_code=404, detail="Libro non trovato")
