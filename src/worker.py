import os
import json
import logging
import redis
import psycopg2

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper(), format="%(message)s")
log = logging.getLogger("worker")

r = redis.Redis.from_url(os.environ.get("REDIS_URL", "redis://localhost:6379/0"))
DSN = os.environ.get(
    "DATABASE_URL", "postgresql://taskflow:taskflow@localhost:5432/taskflow"
)
MAX_RETRIES = 3


def process(payload: dict) -> None:
    with psycopg2.connect(DSN) as conn, conn.cursor() as cur:
        cur.execute("UPDATE tasks SET done = true WHERE id = %s", (payload["id"],))
    log.info(json.dumps({"event": "task_completed", "id": payload["id"]}))


def handle(raw: bytes) -> None:
    try:
        process(json.loads(raw))
        r.hdel("tasks:retries", raw)
    except Exception as exc:
        failures = r.hincrby("tasks:retries", raw, 1)  # shared by all workers
        event = {"event": "task_failed", "failures": failures, "error": str(exc)[:200]}
        log.error(json.dumps(event))
        if failures <= MAX_RETRIES:
            r.rpush("tasks:complete", raw)  # back of the queue, others go first
        else:
            r.rpush("tasks:dead", raw)  # dead-letter, never silently drop
            r.hdel("tasks:retries", raw)


if __name__ == "__main__":
    log.info(json.dumps({"event": "worker_started"}))
    while True:
        item = r.blpop("tasks:complete", timeout=5)  # bounded wait, not a busy loop
        if item:
            handle(item[1])
