from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime


class ArticleBase(BaseModel):
    titre: str = Field(..., min_length=1, max_length=200)
    contenu: str = Field(..., min_length=1)
    auteur: str = Field(..., min_length=1, max_length=100)
    categorie: str = Field(..., min_length=1, max_length=50)
    tags: List[str] = Field(default=[])

    @validator('titre')
    def titre_non_vide(cls, v):
        if not v or v.strip() == "":
            raise ValueError('Le titre ne peut pas etre vide')
        return v.strip()

    @validator('auteur')
    def auteur_obligatoire(cls, v):
        if not v or v.strip() == "":
            raise ValueError("L'auteur est obligatoire")
        return v.strip()

    @validator('categorie')
    def categorie_valide(cls, v):
        if not v or v.strip() == "":
            raise ValueError('La categorie est obligatoire')
        return v.strip().lower()


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    titre: Optional[str] = Field(None, min_length=1, max_length=200)
    contenu: Optional[str] = Field(None, min_length=1)
    categorie: Optional[str] = Field(None, min_length=1, max_length=50)
    tags: Optional[List[str]] = None


class ArticleResponse(ArticleBase):
    id: str
    cree_a: datetime
    modifie_a: datetime

    class Config:
        from_attributes = True
