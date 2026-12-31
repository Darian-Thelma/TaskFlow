# Running only the checks a change needs

The `monorepo` branch splits the repository into `api/` and `worker/`. The
pipeline there lists the changed files and runs only the matching jobs.

| Change | api job | worker job | Evidence |
|---|---|---|---|
| Only `api/` | ran, 39 s | skipped | Pull request 15 |
| A shared file (`requirements-dev.txt`) | ran, 38 s | ran, 16 s | Pull request 16 |

## The risk

A skipped test can hide a broken component. The two parts depend on each other
even when they share no files. For example, the api could rename the `task_id`
field in the messages it sends. Only `api/` changed, so the worker's tests are
skipped and everything is green, but the worker can no longer read the messages.

## How to reduce it

1. Files that both parts use, and the pipeline itself, always run every job. This
   is already in place.
2. Put the message format in a shared folder that counts as a shared file, so
   changing it tests both sides.
3. Run every job on `main` once a night without the filter, to catch anything it
   missed.
4. If it is not clear what a file belongs to, treat it as shared. An extra test
   run costs seconds. A missed one can break production.
