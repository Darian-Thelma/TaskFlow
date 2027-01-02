# ADR 0002: Package TaskFlow with Helm

Status: accepted, 2027-01-02

## Context
TaskFlow runs in dev, staging and prod. Only a few things differ: the number of copies, scaling, log level and address.
I built the same three environments with Helm (`charts/taskflow`) and with Kustomize (`deploy/kustomize`).

| Question | Helm | Kustomize |
|---|---|---|
| Diff for a one-line change | One line in a values file, but the effect is only visible after rendering | One line of plain YAML, or a patch with a long path |
| Giving it to another team | One versioned chart with documented values | They copy or reference the folder and write their own overlay |
| Finding a mistake | Error names the file, line and column: `ingress.yaml:9:16` | Error names the path `/spec/replicaz`, but not the file |
| Optional part such as the HPA | `if .Values.autoscaling.enabled` | Add the file in the overlay and patch `replicas` away |
| Undo and history | `helm rollback` and `helm history` | Not included; go back in Git and apply again |

## Decision
Use Helm, because we need releases, rollback, tests and one package for three environments.

## Negative consequences
- Templates mix YAML with code and are harder to read than plain files.
- A wrong value name can be ignored without any error.
- Reviewers need a rendered diff, because the source does not show the result.
- Helm keeps its own release records in the cluster, so changes made with `kubectl` can drift from the chart.
- The Kustomize copy is only for comparison and may become outdated.
