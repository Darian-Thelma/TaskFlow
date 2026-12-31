# Graceful shutdown

Ten clients sent requests for 45 seconds while a new version was rolled out.

| Setting | 200 responses | Failed requests |
|---|---|---|
| terminationGracePeriodSeconds: 30 and preStop sleep 5 | 13,934 | 0 |
| Both removed | 10,628 | 178 (165 refused, 12 timed out, 1 reset) |

## Why

When a pod is deleted, two things start at the same time: Kubernetes removes the pod from the Service endpoints, and it tells the pod to stop. The nodes need a moment to learn about the first change. Without preStop, the app receives SIGTERM at once and closes its port while some nodes still send it requests, so those requests are refused. With preStop, the app keeps working for 5 more seconds, and by then no new requests arrive. SIGTERM comes after that, and the app has the rest of the grace period to finish the requests it already accepted (in-flight requests) before Kubernetes forces it to stop with SIGKILL.

## Note

Removing terminationGracePeriodSeconds only returns it to its default, which is also 30 seconds. The failures therefore come from the missing preStop hook.
