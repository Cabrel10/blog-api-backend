from sqlalchemy import Column, String, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class ArticleDB(Base):
    __tablename__ = "articles"
    
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    titre = Column(String, nullable=False)
    contenu = Column(String, nullable=False)
    auteur = Column(String, nullable=False)
    categorie = Column(String, nullable=False)
    tags = Column(JSON, default=[])
    cree_a = Column(DateTime, default=datetime.now)
    modifie_a = Column(DateTime, default=datetime.now, onupdate=datetime.now)
