import json
import sys


def task_id(message: str) -> int:
    """Read one queue message and return the id of the task to complete."""
    return int(json.loads(message)["task_id"])


if __name__ == "__main__":
    for line in sys.stdin:
        print(f"completing task {task_id(line)}")
