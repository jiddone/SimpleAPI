from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

# Modelli di ingresso
class AuthorCreate(BaseModel):
    name: str = Field(..., max_length=120, description="Nome dell'autore")
    bio: Optional[str] = None

class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=120, description="Nome dell'autore")
    bio: Optional[str] = None

# Modelli di uscita
class AuthorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    bio: Optional[str] = None