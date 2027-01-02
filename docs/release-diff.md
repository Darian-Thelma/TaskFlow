# Seeing a release before it happens (TC 7.2)

- `helm test` starts a small pod that opens `/healthz`. It passed in dev, staging and prod.
- After an install, Helm prints the exact `helm test` command to run.
- The CI job `chart diff` runs `helm diff upgrade` on every pull request.

## Why a rendered diff is better than a source diff
A source diff shows what I typed. A rendered diff shows what the cluster will receive.
One changed value can change many objects, and a typing mistake in a value name can change nothing at all.
Both look like one harmless line in the source, but the rendered diff shows the real result for each environment.
The CI job compares against the chart on `main`, because GitHub cannot reach the cluster on my laptop.
