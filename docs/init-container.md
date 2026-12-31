# Init container or retry loop?

With PostgreSQL off, the three API pods stayed at Init:0/1 and logged "waiting for postgres". When it returned, all three became ready with 0 restarts.

For a first start in Kubernetes, the init container is better: it waits as long as needed, and the state Init:0/1 shows at once what the pod is waiting for. The retry loop in startup() gives up after 10 attempts, and because the app does not answer while it retries, the startup probe would restart it after about 60 seconds. However, the init container runs only once, before the app starts, so it cannot help if the database fails later. It also works only in Kubernetes. The retry loop is part of the app, so it works everywhere, including Docker Compose and a laptop.

I would use an init container for conditions that must be true before the first start, and keep the retry loop in the app for short interruptions and for running outside Kubernetes. Using both is reasonable.
