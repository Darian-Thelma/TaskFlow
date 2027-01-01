# Which signal should the app scale on?

Both runs used the same load: 60 users for 2 minutes, starting with 3 copies. The transcript is in docs/evidence/hpa-comparison.txt.

| | CPU 70% | 50 requests per second per pod |
|---|---|---|
| Copies started to grow | by 60 s | by 50 s |
| Copies at the end | 12 | 8 |
| Requests answered per second | 396 | 414 |
| Failed requests | 250 (0.52%) | 170 (0.34%) |
| p95 latency | 573 ms | 481 ms |

Requests per second tracked user experience better in this test: fewer failures and faster answers with 8 copies instead of 12. CPU jumped to more than 1000% of the request and pushed the app to the maximum, although four of those copies brought no benefit. The app mostly waits for the database, so CPU does not show well how many users are waiting.

This was one run of each rule on one laptop, so small differences can be chance. Scaling on requests also costs more: it needs Prometheus and the Prometheus Adapter. deploy/base/hpa.yaml therefore keeps the CPU rule as the default, and deploy/monitoring/ holds the other one.
