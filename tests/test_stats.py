def test_stats_counts_tasks_by_status(client):
    client.post("/api/tasks", json={"title": "A"})
    client.post("/api/tasks", json={"title": "B", "status": "done"})
    data = client.get("/api/stats").get_json()
    assert data == {"total": 2, "by_status": {"todo": 1, "in_progress": 0, "done": 1}}
