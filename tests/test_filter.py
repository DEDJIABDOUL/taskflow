def test_unknown_status_is_rejected(client):
    response = client.get("/api/tasks?status=archived")
    assert response.status_code == 400
    assert "status inconnu" in response.get_json()["errors"][0]


def test_known_status_filters(client):
    client.post("/api/tasks", json={"title": "A", "status": "done"})
    client.post("/api/tasks", json={"title": "B"})
    titles = [t["title"] for t in client.get("/api/tasks?status=done").get_json()]
    assert titles == ["A"]
