# CLAUDE.md - Wing It

Contexte de référence pour Claude Code sur le projet Wing It.

## Concept

App mobile sociale d'envoi de "Wings" (messages/capsules) anonymes à des utilisateurs aléatoires dans le monde.

**Deux modes :**
- **Send** : envoi immédiat à un destinataire random
- **Boomerang** : capsule temporelle qui revient à l'expéditeur après un délai défini

## Stack technique

Choix faits en privilégiant la **gouvernance totale** (autonomie, pas de dépendance à des services tiers qui peuvent flag/bloquer).

- **Backend** : FastAPI (Python), self-hosted
- **DB** : PostgreSQL self-hosted (à venir)
- **Auth** : custom JWT + bcrypt (pas d'OAuth tiers)
- **Mobile** : React Native bare (CLI, sans Expo) — gouvernance totale, builds APK directs
- **Push notifs** : APNs (iOS) + FCM (Android) appelés directement depuis FastAPI
- **Versioning** : git local, remote sur Codeberg/GitLab (compte GitHub flag, ticket en cours)

## Décisions produit (Send mode)

| Sujet | Décision |
|---|---|
| Filtrage matching | Random mondial par défaut, filtre pays optionnel côté user |
| Modération | Double : pré-envoi (regex + listes mots interdits) + post-envoi (signalement) |
| Frequency cap | Pas de cap dur, rate limiting (à calibrer : ~1 envoi/30s, ~20/h) |
| Anti-abus | Combinaison : signalements + score réputation + auto-block au-dessus d'un seuil |

**Note importante** : pour le MVP, le pré-envoi se limite à regex + mots interdits. L'IA de modération est branchée plus tard (coût ou self-host lourd).

## Structure du projet

```
wing-it/
├── backend/
│   ├── .venv/              # virtualenv Python
│   ├── requirements.txt
│   └── app/
│       ├── main.py         # entrée FastAPI
│       ├── api/            # endpoints HTTP (routes)
│       ├── core/           # config + sécurité (auth, JWT, hashing)
│       │   ├── config.py
│       │   └── security.py
│       ├── db/             # connexion DB, sessions SQLAlchemy
│       │   ├── base.py
│       │   └── session.py
│       ├── models/         # tables DB (User, Wing, Report...)
│       ├── schemas/        # validation Pydantic (entrée/sortie)
│       └── services/       # logique métier (send, boomerang, matching, modération)
├── mobile/                 # vide pour l'instant
└── docs/
```

## Roadmap MVP

**Phase 1 — Send mode** (en cours)
1. Setup FastAPI + endpoints racine ✓
2. Modèle User + auth (signup, login, JWT)
   - `models/user.py` ✓
   - `schemas/user.py` (UserCreate, UserLogin, UserResponse) ✓
   - `services/auth.py` (create_user, authenticate_user) ← en cours
   - `api/auth.py` (POST /auth/signup, POST /auth/login)
   - Alembic migrations DB
3. Modèle Wing (envoi/réception)
4. Endpoint `POST /wings/send` avec matching aléatoire
5. Modération pré-envoi (regex + mots interdits)
6. Endpoint `GET /wings/received` (inbox)
7. Endpoint `POST /wings/{id}/report` (signalement)
8. Rate limiting

**Phase 2 — Boomerang mode**
- Logique de scheduling (Wing avec `delivery_at` futur, self_)
- Worker/cron pour la livraison

**Phase 3 — Mobile**
- Choix stack final
- Connexion API
- Écrans (déjà designés en Claude design : Home, Send, Send Boomerang, Wing fullscreen, Messages, Profile)

## Design claude (référence)

- Couleurs : navy `#1A1F2E`, teal `#5BC8C8`
- Typographie : bold script
- 6 écrans définis

## Commandes utiles

```bash
# Activer venv
cd backend && source .venv/bin/activate

# Lancer le serveur dev
uvicorn app.main:app --reload

# Mettre à jour requirements
pip freeze > requirements.txt
```

## Conventions de code

- **Nommage** : snake_case partout (Python standard)
- **Imports** : absolus depuis `app.` (ex : `from app.models.user import User`)
- **Validation** : tous les inputs/outputs API passent par des schemas Pydantic
- **Erreurs** : `HTTPException` avec status codes standards (400, 401, 403, 404, 409, 422, 429, 500)
- **Async** : tous les endpoints en `async def` même s'ils n'utilisent pas d'I/O async (cohérence)

## Contraintes environnement

- Dev sur Arch Linux + Hyprland
- SDK Android installé sur HDD externe (`/mnt/linux2to/android/sdk`)
- SSD limité (~5 Go libres), tout ce qui pèse va sur HDD
- Pas d'accès GitHub temporairement (compte flag)
- Compte claude pro mais pas illimité attention à la ressource de token.

## Style de communication souhaité

- Direct et factuel, pas de validation gratuite
- Pas d'extension de scope sans demande
- Une étape à la fois, vérification à chaque étape
- Quand un choix a plusieurs options, expliquer brièvement les trade-offs avant de recommander
- Professionnel et ultra competent.
- **Mode copilote** : Joris écrit le code, Claude guide. Ne jamais écrire le code à sa place sauf si explicitement demandé.

## Notes session (2026-05-02)

- `passlib` incompatible Python 3.14 — remplacé par `bcrypt` direct
- `.env` créé dans `backend/` avec DATABASE_URL, SECRET_KEY, DEBUG
- SQLAlchemy synchrone pour le MVP (async envisageable plus tard)
- Alembic pas encore initialisé — à faire avant la première migration