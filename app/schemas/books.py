"""Pydantic schema per libri."""

from typing import Optional
from datetime import date
from pydantic import BaseModel, Field, ConfigDict

# Modello di ingresso per la creazione di un libro
class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    isbn: Optional[str] = Field(None, max_length=20)
    published_date: Optional[date] = None
    author_id: Optional[int] = None
    category: Optional[str] = None
    language: Optional[str] = Field(None, max_length=10)
    pages: Optional[int] = Field(None, ge=1)
    summary: Optional[str] = None

# Modello di ingresso per l'aggiornamento parziale di un libro
class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    isbn: Optional[str] = Field(None, max_length=20)
    published_date: Optional[date] = None
    author_id: Optional[int] = None
    category: Optional[str] = None
    language: Optional[str] = Field(None, max_length=10)
    pages: Optional[int] = Field(None, ge=1)
    summary: Optional[str] = None

# Modello di uscita per la lettura di un libro
class BookRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    isbn: Optional[str] = None
    published_date: Optional[date] = None
    author_id: Optional[int] = None
    category: Optional[str] = None
    language: Optional[str] = None
    pages: Optional[int] = None
    summary: Optional[str] = None
