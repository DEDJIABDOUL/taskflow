"""Routes HTTP de TaskFlow (API JSON + page d'accueil)."""

from flask import Blueprint, abort, jsonify, render_template, request

from .db import get_db
from .models import STATUSES, validate_task

bp = Blueprint("tasks", __name__)


def _row_to_dict(row) -> dict:
    return {k: row[k] for k in row.keys()}


@bp.get("/")
def index():
    rows = get_db().execute("SELECT * FROM task ORDER BY id").fetchall()
    return render_template("index.html", tasks=rows)


@bp.get("/api/tasks")
def list_tasks():
    query, params = "SELECT * FROM task", []
    status = request.args.get("status")
    if status:
        if status not in STATUSES:
            return jsonify({"errors": [f"status inconnu : {status}"]}), 400
        query += " WHERE status = ?"
        params.append(status)
    order = " ORDER BY id"
    # tri par priorité
    if request.args.get("sort") == "priority":
        order = " ORDER BY CASE priority WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END, id"
    rows = get_db().execute(query + order, params).fetchall()
    return jsonify([_row_to_dict(r) for r in rows])


@bp.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    errors = validate_task(data)
    if errors:
        return jsonify({"errors": errors}), 400
    db = get_db()
    cur = db.execute(
        "INSERT INTO task (title, status, priority) VALUES (?, ?, ?)",
        (data["title"].strip(), data.get("status", "todo"), data.get("priority", "medium")),
    )
    db.commit()
    row = db.execute("SELECT * FROM task WHERE id = ?", (cur.lastrowid,)).fetchone()
    return jsonify(_row_to_dict(row)), 201


@bp.put("/api/tasks/<int:task_id>")
def update_task(task_id: int):
    db = get_db()
    row = db.execute("SELECT * FROM task WHERE id = ?", (task_id,)).fetchone()
    if row is None:
        abort(404)
    data = {**_row_to_dict(row), **(request.get_json(silent=True) or {})}
    errors = validate_task(data)
    if errors:
        return jsonify({"errors": errors}), 400
    db.execute(
        "UPDATE task SET title = ?, status = ?, priority = ? WHERE id = ?",
        (data["title"].strip(), data["status"], data["priority"], task_id),
    )
    db.commit()
    return jsonify({**data, "id": task_id})


@bp.delete("/api/tasks/<int:task_id>")
def delete_task(task_id: int):
    db = get_db()
    cur = db.execute("DELETE FROM task WHERE id = ?", (task_id,))
    db.commit()
    if cur.rowcount == 0:
        abort(404)
    return "", 204


@bp.get("/api/stats")
def stats():
    rows = get_db().execute("SELECT status, COUNT(*) AS n FROM task GROUP BY status").fetchall()
    counts = dict.fromkeys(STATUSES, 0)
    counts.update({r["status"]: r["n"] for r in rows})
    return jsonify({"total": sum(counts.values()), "by_status": counts})
