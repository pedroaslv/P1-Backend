from typing import Optional

from pydantic import BaseModel, Field


class Filme(BaseModel):
    titulo: str
    diretor: str
    genero: str
    ano: int


class FilmeUpdate(BaseModel):
    titulo: Optional[str] = Field(None, example=None)
    diretor: Optional[str] = Field(None, example=None)
    genero: Optional[str] = Field(None, example=None)
    ano: Optional[int] = Field(None, example=None)
