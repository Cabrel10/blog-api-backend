# Blog API

API RESTful pour la gestion d'articles de blog avec FastAPI et SQLite.

## Liens

- **Repository GitHub**: https://github.com/Cabrel10/blog-api-backend
- **API Deployee**: https://blog-api-backend-ylqq.onrender.com
- **Documentation Swagger**: https://blog-api-backend-ylqq.onrender.com/docs
- **Documentation ReDoc**: https://blog-api-backend-ylqq.onrender.com/redoc

## Fonctionnalites

- CRUD complet pour les articles
- Recherche par titre/contenu
- Filtres par categorie, auteur, date
- Validation des donnees
- Documentation Swagger automatique
- Codes HTTP appropries

## Installation

### Prerequis
- Python 3.8+
- pip

### Etapes

1. **Cloner le depot**
```bash
git clone https://github.com/votre-nom/blog-api.git
cd blog-api
```

2. **Creer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dependances**
```bash
pip install -r requirements.txt
```

4. **Démarrer le serveur**
```bash
uvicorn app.main:app --reload
```

5. **Acceder a l'API**
- API: http://localhost:8000
- Documentation Swagger: http://localhost:8000/docs
- Documentation ReDoc: http://localhost:8000/redoc

## Endpoints

| Methode | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/articles/` | Creer un article |
| GET | `/api/articles/` | Lister tous les articles (avec filtres) |
| GET | `/api/articles/search?query=texte` | Rechercher des articles |
| GET | `/api/articles/{id}` | Obtenir un article par ID |
| PUT | `/api/articles/{id}` | Modifier un article |
| DELETE | `/api/articles/{id}` | Supprimer un article |

### Filtres disponibles (GET /api/articles/)
- `?categorie=tech` - Filtrer par categorie
- `?auteur=nom` - Filtrer par auteur
- `?date=2026-03-23` - Filtrer par date
- `?skip=0&limit=10` - Pagination

### Exemple de creation d'article

```bash
curl -X POST "http://localhost:8000/api/articles/" \
  -H "Content-Type: application/json" \
  -d '{
    "titre": "Mon premier article",
    "contenu": "Contenu de l'article...",
    "auteur": "Morningstar",
    "categorie": "tech",
    "tags": ["python", "fastapi", "blog"]
  }'
```

### Exemple de reponse

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "titre": "Mon premier article",
  "contenu": "Contenu de l'article...",
  "auteur": "Morningstar",
  "categorie": "tech",
  "tags": ["python", "fastapi", "blog"],
  "cree_a": "2026-03-23T18:30:00",
  "modifie_a": "2026-03-23T18:30:00"
}
```

## Codes HTTP utilises

- `200 OK` - Requete reussie
- `201 Created` - Article cree avec succes
- `204 No Content` - Suppression reussie
- `400 Bad Request` - Donnees invalides
- `404 Not Found` - Article non trouve
- `422 Validation Error` - Erreur de validation

## Structure du projet

```
blog-api/
├── app/
│   ├── controllers/    # Logique metier
│   ├── models/         # Modeles SQLAlchemy
│   ├── routers/        # Routes API
│   ├── schemas/        # Modeles Pydantic
│   ├── database.py     # Configuration DB
│   └── main.py         # Point d'entree
├── requirements.txt
└── README.md
```

## Deploiement (Render)

Le service est deployee automatiquement sur Render via Docker.

**Configuration du service:**
- **Runtime**: Docker
- **Plan**: Free
- **Region**: Oregon
- **Build**: Automatique depuis GitHub

**Variables d'environnement:**
- `DATABASE_URL`: sqlite:///./blog.db

Le fichier `Dockerfile` est utilise pour le deploiement.

## Tests

Utilisez Swagger UI (`/docs`) ou Postman pour tester les endpoints.

## Licence

MIT
