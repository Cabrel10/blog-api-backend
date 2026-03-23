from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import articles
from app.database import engine
from app.models.article import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Blog API",
    description="API de gestion d'articles de blog avec recherche et filtres",
    version="1.0.0",
    contact={
        "name": "Morningstar",
        "email": "morningstar@example.com",
    }
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(articles.router)


@app.get("/")
def root():
    return {
        "message": "Bienvenue sur l'API Blog",
        "documentation": "/docs",
        "endpoints": [
            "POST /api/articles - Creer un article",
            "GET /api/articles - Lister les articles",
            "GET /api/articles/search?query=texte - Rechercher",
            "GET /api/articles/{id} - Voir un article",
            "PUT /api/articles/{id} - Modifier un article",
            "DELETE /api/articles/{id} - Supprimer un article"
        ]
    }
