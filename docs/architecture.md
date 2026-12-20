# Architecture de TaskFlow

- `taskflow/__init__.py` : fabrique d'application `create_app()`.
- `taskflow/db.py` : connexion SQLite par requête, schéma créé au premier accès.
- `taskflow/models.py` : statuts, priorités et validation des données.
- `taskflow/routes.py` : API JSON `/api/tasks` et page d'accueil.
- `tests/` : tests pytest (validation et API) avec une base temporaire.
- `.github/workflows/` : CI (lint, format, tests, build) et release.
