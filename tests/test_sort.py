def test_sort_by_priority(client):
    for title, priority in [("a", "low"), ("b", "high"), ("c", "medium")]:
        client.post("/api/tasks", json={"title": title, "priority": priority})
    tasks = client.get("/api/tasks?sort=priority").get_json()
    assert [t["priority"] for t in tasks] == ["high", "medium", "low"]
