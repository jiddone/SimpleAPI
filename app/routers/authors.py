"""Endpoint CRUD autori."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.core.security import get_current_user
from app.schemas.authors import AuthorCreate, AuthorUpdate, AuthorRead
from app.services.authors import (
    create_author, get_author, list_authors, update_author, delete_author
)

router = APIRouter(prefix="/api/v1/authors", tags=["authors"])

@router.post("", response_model=AuthorRead, status_code=status.HTTP_201_CREATED)
async def create_author_endpoint(
    data: AuthorCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    try:
        author = await create_author(db, data)
        return author
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@router.get("/{author_id}", response_model=AuthorRead)
async def get_author_endpoint(
    author_id: int,
    db: AsyncSession = Depends(get_db)
):
    author = await get_author(db, author_id)
    if not author:
        raise HTTPException(status_code=404, detail="Autore non trovato")
    return author

@router.get("", response_model=List[AuthorRead])
async def list_authors_endpoint(
    q: Optional[str] = Query(None),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    sort: str = Query("name", pattern="^-?name$") ,
    db: AsyncSession = Depends(get_db)
):
    authors = await list_authors(db, q=q, offset=offset, limit=limit, sort=sort)
    return authors

@router.patch("/{author_id}", response_model=AuthorRead)
async def update_author_endpoint(
    author_id: int,
    data: AuthorUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    try:
        author = await update_author(db, author_id, data)
        if not author:
            raise HTTPException(status_code=404, detail="Autore non trovato")
        return author
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@router.delete("/{author_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_author_endpoint(
    author_id: int,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    try:
        result = await delete_author(db, author_id)
        if not result:
            raise HTTPException(status_code=404, detail="Autore non trovato")
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Impossibile eliminare autore con libri associati")
