from taskflow.models import validate_task


def test_valid_task_has_no_errors():
    assert validate_task({"title": "Écrire le README"}) == []


def test_title_is_required():
    assert "title is required" in validate_task({"title": "  "})


def test_unknown_status_is_rejected():
    errors = validate_task({"title": "x", "status": "blocked"})
    assert errors == ["status must be one of todo, in_progress, done"]
