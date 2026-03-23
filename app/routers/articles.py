from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import get_db
from app.schemas.article import ArticleCreate, ArticleUpdate, ArticleResponse
from app.controllers.article import ArticleController

router = APIRouter(prefix="/api/articles", tags=["Articles"])


@router.post("/", response_model=ArticleResponse, status_code=status.HTTP_201_CREATED)
def create_article(article: ArticleCreate, db: Session = Depends(get_db)):
    """Creer un nouvel article"""
    try:
        return ArticleController.create_article(db, article)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[ArticleResponse])
def get_articles(
    categorie: Optional[str] = Query(None, description="Filtrer par categorie"),
    auteur: Optional[str] = Query(None, description="Filtrer par auteur"),
    date: Optional[str] = Query(None, description="Filtrer par date (YYYY-MM-DD)"),
    skip: int = Query(0, ge=0, description="Nombre d'elements a sauter"),
    limit: int = Query(100, ge=1, le=100, description="Nombre maximum d'elements"),
    db: Session = Depends(get_db)
):
    """Recuperer la liste des articles avec filtres optionnels"""
    return ArticleController.get_articles(db, categorie, auteur, date, skip, limit)


@router.get("/search", response_model=List[ArticleResponse])
def search_articles(
    query: str = Query(..., min_length=1, description="Texte a rechercher"),
    db: Session = Depends(get_db)
):
    """Rechercher des articles par titre ou contenu"""
    return ArticleController.search_articles(db, query)


@router.get("/{article_id}", response_model=ArticleResponse)
def get_article(article_id: str, db: Session = Depends(get_db)):
    """Recuperer un article specifique par son ID"""
    article = ArticleController.get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouve")
    return article


@router.put("/{article_id}", response_model=ArticleResponse)
def update_article(
    article_id: str,
    article_update: ArticleUpdate,
    db: Session = Depends(get_db)
):
    """Modifier un article existant"""
    article = ArticleController.update_article(db, article_id, article_update)
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouve")
    return article


@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(article_id: str, db: Session = Depends(get_db)):
    """Supprimer un article"""
    deleted = ArticleController.delete_article(db, article_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Article non trouve")
    return None
