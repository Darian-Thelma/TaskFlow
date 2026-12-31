# Spreading the API over both nodes

| Situation | taskflow-worker | taskflow-worker2 |
|---|---|---|
| Both nodes open | 1 pod | 2 pods |
| taskflow-worker2 cordoned, pods deleted | 3 pods | 0 pods |
| taskflow-worker2 open again, deployment restarted | 1 pod | 2 pods |

Kubernetes does not move running pods when a node opens again, so a restart was needed to spread them.

## If all three replicas are on one node and it fails

The API is completely down, although three replicas were running. Kubernetes first needs about 40 to 50 seconds to notice that the node is gone, and by default it waits 5 more minutes before it replaces the pods on another node. With the pods spread over two nodes, at least one replica keeps answering during that time.
