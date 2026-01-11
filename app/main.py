"""FastAPI entrypoint."""

from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.routers.authors import router as authors_router
from app.routers.books import router as books_router
from app.routers.auth import router as auth_router
from app.db.session import engine
from app.db.base import Base
import asyncio


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Crea le tabelle nel database all'avvio (solo per sviluppo)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Qui puoi aggiungere eventuale cleanup


app = FastAPI(title="Book Management API", version="1.0.0", lifespan=lifespan)


app.include_router(auth_router)
app.include_router(authors_router)
app.include_router(books_router)


@app.get("/")
async def root():
    return {"message": "API attiva! Consulta /docs per la documentazione."}
