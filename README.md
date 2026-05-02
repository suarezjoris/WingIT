# Wing It

App mobile sociale d'envoi de messages anonymes ("Wings") à des utilisateurs aléatoires dans le monde.

## Concept

**Send** — envoie un Wing à un inconnu au hasard, immédiatement.  
**Boomerang** — programme une capsule temporelle qui te revient après un délai défini.

L'anonymat est total. Le destinataire est choisi aléatoirement (filtre pays optionnel).

## Stack

| Couche | Techno |
|---|---|
| Backend | FastAPI (Python) |
| Base de données | PostgreSQL self-hosted |
| Auth | JWT + bcrypt custom |
| Mobile | React Native bare (Android) |
| Push notifications | APNs (iOS) + FCM (Android) |

## Lancer le backend

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

API disponible sur `http://localhost:8000`  
Docs interactives : `http://localhost:8000/docs`

## Structure

```
Wingit/
├── backend/
│   ├── .env              # variables d'environnement (non versionné)
│   ├── requirements.txt
│   └── app/
│       ├── main.py       # entrée FastAPI
│       ├── api/          # endpoints HTTP
│       ├── core/         # config, JWT, bcrypt
│       ├── db/           # connexion SQLAlchemy
│       ├── models/       # tables DB
│       ├── schemas/      # validation Pydantic
│       └── services/     # logique métier
├── mobile/               # React Native (à venir)
└── docs/
```

## Statut

Phase 1 en cours — backend Send mode.
