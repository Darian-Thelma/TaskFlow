from fastapi.testclient import TestClient
import src.main as main


def test_create_and_list_tasks_with_a_real_database():
    with TestClient(main.app) as client:
        assert client.get("/readyz").status_code == 200
        created = client.post("/tasks", json={"title": "ci check"})
        assert created.status_code == 201
        open_ids = [t["id"] for t in client.get("/tasks?done=false").json()]
        assert created.json()["id"] in open_ids
        assert client.post("/tasks", json={"title": ""}).status_code == 422
