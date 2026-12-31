# Probe experiment

With the liveness probe on /readyz, turning PostgreSQL off made Kubernetes restart all three API pods, twice each within 130 seconds. With the liveness probe on /healthz, the same outage caused 0 restarts in 90 seconds: the pods stayed alive but not ready, and the Service had no endpoints. The second behaviour is correct because restarting the API cannot repair a database, while failing readiness stops the traffic until the database returns. When it returned, all three pods became ready again by themselves, still with 0 restarts.

## If the database recovered after five minutes of restart storm

Kubernetes waits longer and longer between restarts of the same container (10 s, 20 s, 40 s, up to 5 minutes). After five minutes of restarts, the pods could be in CrashLoopBackOff, still waiting for their next start when the database is already back. The outage of the API would therefore last longer than the outage of the database. The first pods to return would also receive all the traffic alone.
