# Surviving a node upgrade

Both worker nodes were drained and uncordoned in turn while 10 clients sent requests for 3 minutes. Result: 16,915 requests, 0 non-200 responses. The transcript is in docs/evidence/drain.txt.

| Setting | Why it is needed |
|---|---|
| PodDisruptionBudget minAvailable: 2 | The drain may remove only one of three pods at a time. The messages "Cannot evict pod" show it waiting. |
| preStop sleep 5 | A pod keeps answering until the nodes stop sending it traffic. Without it, an update lost 178 requests in Session 5. |
| readinessProbe on /readyz | A new pod gets traffic only when it can really answer. |
| topologySpreadConstraints | The pods sit on both nodes, so one drain never takes all three. |
| maxSurge: 1, maxUnavailable: 0 | They do the same for version updates: start the new pod first, then remove the old one. A drain does not use them. |

Zero failures were reached on the first try, because most of these settings were already in place from Session 5.

## Limit

PostgreSQL was left in place. It has one copy and its data is on the disk of one node, so draining that node would stop the database and the API with it. A real upgrade needs a replicated or managed database.
