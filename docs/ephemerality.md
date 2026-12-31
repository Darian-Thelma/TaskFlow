# What survives when a container is replaced?

| What I created | Where it was stored | After `up --force-recreate api` |
|---|---|---|
| A note in /tmp/note | Inside the api container | Gone |
| Two tasks | In the database, on the named volume `dbdata` | Still there |

The note was lost because it was in the container's own writable layer, which is deleted
together with the container. The tasks survived because PostgreSQL stores its files on
the named volume `dbdata`, which exists outside the containers.

`docker compose down -v` would delete the tasks too, because `-v` removes the volumes.
