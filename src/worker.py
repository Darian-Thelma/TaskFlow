import os
import json
import logging
import redis
import psycopg2

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper(), format="%(message)s")
log = logging.getLogger("worker")

r = redis.Redis.from_url(os.environ.get("REDIS_URL", "redis://localhost:6379/0"))
DSN = os.environ["DATABASE_URL"]


def process(payload: dict) -> None:
    with psycopg2.connect(DSN) as conn, conn.cursor() as cur:
        cur.execute("UPDATE tasks SET done = true WHERE id = %s", (payload["id"],))
    log.info(json.dumps({"event": "task_completed", "id": payload["id"]}))


if __name__ == "__main__":
    log.info(json.dumps({"event": "worker_started"}))
    while True:
        item = r.blpop("tasks:complete", timeout=5)  # bounded wait, not a busy loop
        if not item:
            continue
        try:
            process(json.loads(item[1]))
        except Exception as exc:
            log.error(json.dumps({"event": "task_failed", "error": str(exc)[:200]}))
            r.rpush("tasks:dead", item[1])  # dead-letter, never silently drop
