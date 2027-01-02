#!/usr/bin/env bash
# Checks the chart for every environment. Exceptions are explained in docs/chart-quality.md.
set -euo pipefail
for place in dev staging prod; do
  echo "== $place"
  values=charts/taskflow/values-$place.yaml
  helm lint charts/taskflow -f "$values" | tail -1
  helm template "taskflow-$place" charts/taskflow -n "$place" --skip-tests -f "$values" > "/tmp/$place.yaml"
  kubeconform -strict -summary "/tmp/$place.yaml"
  kube-score score --output-format ci --ignore-container-cpu-limit --ignore-test container-image-pull-policy "/tmp/$place.yaml" | { grep -E '^\[(CRITICAL|WARNING)\]' || true; }
done
