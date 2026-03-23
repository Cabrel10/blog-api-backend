from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional, List
from app.models.article import ArticleDB
from app.schemas.article import ArticleCreate, ArticleUpdate
import uuid
from datetime import datetime


class ArticleController:

    @staticmethod
    def create_article(db: Session, article: ArticleCreate):
        db_article = ArticleDB(
            id=str(uuid.uuid4()),
            titre=article.titre,
            contenu=article.contenu,
            auteur=article.auteur,
            categorie=article.categorie,
            tags=article.tags,
            cree_a=datetime.now()
        )
        db.add(db_article)
        db.commit()
        db.refresh(db_article)
        return db_article

    @staticmethod
    def get_articles(
        db: Session,
        categorie: Optional[str] = None,
        auteur: Optional[str] = None,
        date: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ):
        query = db.query(ArticleDB)

        if categorie:
            query = query.filter(ArticleDB.categorie == categorie.lower())
        if auteur:
            query = query.filter(ArticleDB.auteur.ilike(f"%{auteur}%"))
        if date:
            query = query.filter(ArticleDB.cree_a >= date)

        return query.order_by(ArticleDB.cree_a.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def get_article(db: Session, article_id: str):
        return db.query(ArticleDB).filter(ArticleDB.id == article_id).first()

    @staticmethod
    def search_articles(db: Session, query_text: str):
        return db.query(ArticleDB).filter(
            or_(
                ArticleDB.titre.ilike(f"%{query_text}%"),
                ArticleDB.contenu.ilike(f"%{query_text}%")
            )
        ).order_by(ArticleDB.cree_a.desc()).all()

    @staticmethod
    def update_article(db: Session, article_id: str, article_update: ArticleUpdate):
        db_article = ArticleController.get_article(db, article_id)
        if not db_article:
            return None

        update_data = article_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_article, field, value)

        db_article.modifie_a = datetime.now()
        db.commit()
        db.refresh(db_article)
        return db_article

    @staticmethod
    def delete_article(db: Session, article_id: str):
        db_article = ArticleController.get_article(db, article_id)
        if not db_article:
            return False
        db.delete(db_article)
        db.commit()
        return True
