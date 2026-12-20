def test_create_and_list_tasks(client):
    resp = client.post("/api/tasks", json={"title": "Configurer Git", "priority": "high"})
    assert resp.status_code == 201
    assert resp.get_json()["status"] == "todo"
    tasks = client.get("/api/tasks").get_json()
    assert [t["title"] for t in tasks] == ["Configurer Git"]


def test_filter_by_status(client):
    client.post("/api/tasks", json={"title": "A"})
    client.post("/api/tasks", json={"title": "B", "status": "done"})
    done = client.get("/api/tasks?status=done").get_json()
    assert [t["title"] for t in done] == ["B"]


def test_update_and_delete(client):
    task_id = client.post("/api/tasks", json={"title": "C"}).get_json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"status": "in_progress"})
    assert resp.get_json()["status"] == "in_progress"
    assert client.delete(f"/api/tasks/{task_id}").status_code == 204
    assert client.delete(f"/api/tasks/{task_id}").status_code == 404


def test_invalid_task_returns_400(client):
    resp = client.post("/api/tasks", json={"title": ""})
    assert resp.status_code == 400
