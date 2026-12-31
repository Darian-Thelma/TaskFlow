# TC 4.3: how many workers do we need?

I put 10,000 jobs in the queue and measured how long it took to empty.

| Workers | Time | Jobs per second | Per worker |
|---|---|---|---|
| 1 | 132 s | 75 | 75 |
| 2 | 88 s | 113 | 57 |
| 4 | 53 s | 187 | 47 |

The queue got shorter at a steady speed: about 240 jobs every 3 seconds with one worker.

## 100,000 jobs within fifteen minutes
- Needed speed: 100,000 / 900 s = 111 jobs per second.
- Simple estimate: 111 / 75 = 1.5, rounded up to 2 workers.
- Check with the measurement: 2 workers do 113 per second, so 100,000 / 113 = 885 s,
  which is 14 min 45 s. That meets the target, but leaves almost no margin.
- Decision: 3 workers, so that a slow database or a failed worker does not break the target.

## What limits it
Each extra worker adds less, because all workers share one database and one laptop. Each
job also opens a new database connection. Reusing connections would probably help more
than adding many workers. No new jobs arrived during the test; in real life they would,
and the workers must be faster than the arrival rate.
