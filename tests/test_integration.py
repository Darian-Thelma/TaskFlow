import importlib

import pytest
from fastapi.testclient import TestClient
from testcontainers.postgres import PostgresContainer
from testcontainers.redis import RedisContainer


@pytest.fixture(scope="session")
def stack():
    with (
        PostgresContainer("postgres:16-alpine") as pg,
        RedisContainer("redis:7-alpine") as rd,
    ):
        dsn = pg.get_connection_url().replace("postgresql+psycopg2", "postgresql")
        host, port = rd.get_container_host_ip(), rd.get_exposed_port(6379)
        yield dsn, f"redis://{host}:{port}/0"


@pytest.fixture
def client(stack, monkeypatch):
    dsn, redis_url = stack
    monkeypatch.setenv("DATABASE_URL", dsn)
    monkeypatch.setenv("REDIS_URL", redis_url)
    import src.main as m

    importlib.reload(m)
    with TestClient(m.app) as c:
        yield c


def test_create_and_list_round_trip(client):
    created = client.post("/tasks", json={"title": "integration"}).json()
    listed = client.get("/tasks").json()
    assert any(t["id"] == created["id"] for t in listed)


def test_completion_is_enqueued(client):
    created = client.post("/tasks", json={"title": "queue me"}).json()
    assert client.post(f"/tasks/{created['id']}/complete").status_code == 202


def test_poison_message_is_retried_three_times_then_dead_lettered(stack, monkeypatch):
    dsn, redis_url = stack
    monkeypatch.setenv("DATABASE_URL", dsn)
    monkeypatch.setenv("REDIS_URL", redis_url)
    import src.worker as w

    importlib.reload(w)
    w.r.flushdb()
    w.r.rpush("tasks:complete", "not json")
    attempts = 0
    while item := w.r.lpop("tasks:complete"):
        w.handle(item)
        attempts += 1
    assert attempts == 4  # the first try and three retries
    assert w.r.lrange("tasks:dead", 0, -1) == [b"not json"]
