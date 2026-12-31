# TC 4.2: starting without health conditions

I removed the depends_on health conditions and started the stack five times,
each time with an empty database.

| Run | Attempts before the database was ready | Ready after |
|---|---|---|
| 1 | 1 | 4 s |
| 2 | 3 | 7 s |
| 3 | 2 | 4 s |
| 4 | 2 | 3 s |
| 5 | 2 | 4 s |

The API started too early in 5 of 5 runs. During that time a user gets no answer at
all: the connection is cut off (curl error 56).

## Startup ordering, retry in the app, or both?
Both, but the retry matters more. Startup ordering only helps at the first start on one
machine. If the database restarts an hour later, ordering does nothing, and the app must
be able to try again. Ordering is still useful because it avoids needless errors and
makes a local start predictable. The app recovered in every run only because it retries
the database connection at startup, waiting longer after each attempt.
