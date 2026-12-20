"""Règles métier des tâches."""

STATUSES = ("todo", "in_progress", "done")
PRIORITIES = ("low", "medium", "high")


def validate_task(data: dict) -> list[str]:
    """Renvoie la liste des erreurs de validation (vide si la tâche est valide)."""
    errors = []
    title = str(data.get("title", "")).strip()
    if not title:
        errors.append("title is required")
    elif len(title) > 120:
        errors.append("title must be at most 120 characters")
    if data.get("status", "todo") not in STATUSES:
        errors.append(f"status must be one of {', '.join(STATUSES)}")
    if data.get("priority", "medium") not in PRIORITIES:
        errors.append(f"priority must be one of {', '.join(PRIORITIES)}")
    return errors
