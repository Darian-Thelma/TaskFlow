# Chart quality gate (TC 7.4)

The CI job `chart quality` runs `helm lint`, `kubeconform` and `kube-score` for all three environments.
At the start, kube-score reported 6 critical findings for prod. Now it reports 0.

| Finding | What I did |
|---|---|
| Low group ID | Fixed: `runAsGroup: 10001` |
| No limit for temporary disk space | Fixed: limit 256Mi |
| No request for temporary disk space | Fixed: request 64Mi |
| No NetworkPolicy | Fixed: only the app port is open |
| No CPU limit | Exception: a limit slows the app even when the node is idle. The CPU request and the HPA control the load. |
| Pull policy is not `Always` | Exception: the image is chosen by digest, so its content cannot change |

Warnings that stay:
- **No podAntiAffinity:** `topologySpreadConstraints` already spreads the pods over the nodes.
- **Few replicas in dev:** one copy is enough for development.
- **No egress policy:** the app still has open outgoing traffic. This is a real gap to close later.

The test pod is skipped, because it runs for a few seconds only when someone types `helm test`.
