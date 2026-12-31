# TC 4.1: a message the worker cannot process

I pushed "not json" onto tasks:complete.

| Worker | What happened |
|---|---|
| First version | One failure, then moved to tasks:dead. The worker kept running. |
| With retries | Four failures (first try and three retries), then moved to tasks:dead. |

Retrying helps with short problems, such as a database restart. The count is kept in
Redis, so all workers share it and it survives a worker restart.

## Why endless retries are worse than dropping the message
A poison message fails every time. With endless retries it never leaves the queue: it
uses worker time, fills the logs, and a few of them can keep every worker busy, so
healthy jobs wait too. Dropping it loses one job. Retrying it forever can stop them all.
The dead-letter list avoids both problems, as long as somebody watches its length.
