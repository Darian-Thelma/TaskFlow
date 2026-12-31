# TC 4.4: the API with only 96 MB of memory

I set mem_limit: 96m on the API and sent 200 requests for the full task list, 20 at a
time, with about 30,000 tasks in the database.

| | Result |
|---|---|
| Memory before the load | 46.5 MB of 96 MB |
| Requests without any answer | 199 of 200 (the other one got error 500) |
| Container afterwards | Exited (137), OOMKilled=true |

## How I diagnosed it
1. The clients got no answer, so I looked at the container: `docker compose ps -a` showed
   Exited (137). That is 128 + 9, and signal 9 means the process was killed from outside.
2. The API's log showed no reason. A killed process has no time to write one.
3. `docker inspect` showed OOMKilled=true, which confirms that memory was the cause.

## Cause and fix
The app was fine when idle. GET /tasks loads every task into memory for every request, so
many large answers at the same time went over the limit. More memory only moves the
problem. The better fix is to return the tasks in pages, and to choose the limit from
memory measured under load.

## The same thing in Kubernetes
A container that goes over its memory limit is killed there too. The pod shows the reason
OOMKilled with exit code 137. Kubernetes normally restarts it, so if the load stays, it
is killed again and again and ends in CrashLoopBackOff. In my Compose file nothing
restarts the API, so it stayed down until I started it again.
