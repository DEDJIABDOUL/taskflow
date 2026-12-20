# TaskFlow — Collaborative Task Manager

Application web minimale de gestion des tâches, support du bootcamp
**« Maîtriser Git & GitHub : de novice à expert »** proposé par
[OMICAA LAB](https://omicaalab.com).

## Fonctionnalités

- Créer, afficher, modifier et supprimer des tâches
- Statut : `todo`, `in_progress`, `done`
- Priorité : `low`, `medium`, `high`
- Filtrer les tâches par statut

## Démarrage rapide

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
flask --app taskflow run --debug
```

## Qualité

```bash
ruff check .
ruff format --check .
pytest
```

## API

| Méthode | Route | Rôle |
|---|---|---|
| GET | `/api/tasks?status=done` | Lister et filtrer les tâches |
| POST | `/api/tasks` | Créer une tâche |
| PUT | `/api/tasks/<id>` | Modifier une tâche |
| DELETE | `/api/tasks/<id>` | Supprimer une tâche |
| GET | `/api/stats` | Statistiques par statut |
| GET | `/api/tasks?sort=priority` | Trier par priorité |

## Contribuer

Voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT, voir [LICENSE](LICENSE).
