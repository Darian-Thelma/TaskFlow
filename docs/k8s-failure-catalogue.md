# Kubernetes failure catalogue

| State | Command that shows it | What it said | Root cause |
|---|---|---|---|
| ImagePullBackOff | kubectl describe pod bad-image | Failed to pull image taskflow:9.9.9: repository does not exist | The image tag was never built or pushed. |
| CrashLoopBackOff | kubectl logs crash | DATABASE_URL is not set | The program exits at once because a setting is missing. |
| OOMKilled | kubectl describe pod oom | Reason: OOMKilled, Exit Code: 137 | The program needs 200 MB but its limit is 64Mi. |
| Pending | kubectl describe pod too-big | 0/3 nodes are available: 2 Insufficient cpu | The pod asks for 100 CPUs and no node has that many. |
| No endpoints | kubectl get endpoints wrong-label | ENDPOINTS: none | The Service selects app=taskflwo, a misspelt label. |

Pod list:

```
NAME        READY   STATUS             RESTARTS       AGE
bad-image   0/1     ImagePullBackOff   0              6m52s
crash       0/1     Error              6 (4m ago)     6m52s
oom         0/1     OOMKilled          6 (4m3s ago)   6m52s
too-big     0/1     Pending            0              6m52s
```
