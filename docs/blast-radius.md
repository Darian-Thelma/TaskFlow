# What could an attacker reach from the worker pod?

| Target | No policies at all | Policies from step 6.4 | With worker-egress too |
|---|---|---|---|
| Redis 6379 | yes | yes | yes, the worker needs it |
| PostgreSQL 5432 | yes | yes | yes, the worker needs it |
| TaskFlow API | yes | yes | no |
| Kubernetes API 443 | yes | yes | no |
| metrics-server 443 | yes | yes | no |
| Internet 1.1.1.1:443 | yes | yes | no |

The last two columns were measured from inside the worker pod. The first column was not measured: without policies, Kubernetes lets every pod reach every other pod.

The policies from step 6.4 protect the database against other pods, but they hardly limit the worker itself, because it is on the allowed list and nothing controlled its outgoing traffic. worker-egress allows only Redis, PostgreSQL and DNS. An attacker can no longer send stolen data straight to the internet, download tools or attack the Kubernetes API. A test job was still completed, so the worker keeps working.

What remains: the attacker can still read and change tasks in the database and the queue, because the worker has the database password. A database user with fewer rights would be the next step.
