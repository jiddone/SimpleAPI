"""Logica di business autori."""

from sqlalchemy import select, update, delete, asc, desc
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.models import Author, Book
from app.schemas.authors import AuthorCreate, AuthorUpdate

# CREA AUTORE
async def create_author(session: AsyncSession, data: AuthorCreate) -> Author:
    if not (2 <= len(data.name) <= 120):
        raise ValueError("Il nome deve essere tra 2 e 120 caratteri.")
    author = Author(name=data.name, bio=data.bio)
    session.add(author)
    await session.flush()  # Ottieni l'id generato
    return author

# OTTIENI AUTORE PER ID
async def get_author(session: AsyncSession, author_id: int) -> Optional[Author]:
    result = await session.execute(select(Author).where(Author.id == author_id))
    return result.scalar_one_or_none()

# LISTA AUTORI CON FILTRI/PAGINAZIONE/ORDINAMENTO
async def list_authors(
    session: AsyncSession,
    q: Optional[str] = None,
    offset: int = 0,
    limit: int = 50,
    sort: str = "name"
) -> List[Author]:
    stmt = select(Author)
    if q:
        stmt = stmt.where(Author.name.ilike(f"%{q}%"))
    if sort == "name":
        stmt = stmt.order_by(asc(Author.name))
    elif sort == "-name":
        stmt = stmt.order_by(desc(Author.name))
    stmt = stmt.offset(offset).limit(limit)
    result = await session.execute(stmt)
    return result.scalars().all()

# AGGIORNA AUTORE
async def update_author(session: AsyncSession, author_id: int, data: AuthorUpdate) -> Optional[Author]:
    author = await get_author(session, author_id)
    if not author:
        return None
    if data.name is not None:
        if not (2 <= len(data.name) <= 120):
            raise ValueError("Il nome deve essere tra 2 e 120 caratteri.")
        author.name = data.name
    if data.bio is not None:
        author.bio = data.bio
    session.add(author)
    await session.flush()
    return author

# ELIMINA AUTORE
async def delete_author(session: AsyncSession, author_id: int) -> bool:
    author = await get_author(session, author_id)
    if not author:
        return False
    # Blocca cancellazione se autore ha libri associati
    result = await session.execute(select(Book).where(Book.author_id == author_id))
    if result.scalars().first():
        raise IntegrityError(None, None, "Impossibile eliminare autore con libri associati.")
    await session.delete(author)
    await session.flush()
    return True
