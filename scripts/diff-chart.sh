#!/usr/bin/env bash
# Installs the chart from main in an empty cluster, then shows what this pull request changes.
set -euo pipefail
if git cat-file -e origin/main:charts/taskflow/Chart.yaml 2>/dev/null; then
  git worktree add --quiet /tmp/main origin/main
fi
for place in dev staging prod; do
  values=charts/taskflow/values-$place.yaml
  kubectl create namespace "$place"
  if [ -d /tmp/main ]; then
    helm install "taskflow-$place" /tmp/main/charts/taskflow -n "$place" -f "/tmp/main/$values" > /dev/null
  fi
  {
    echo "### What changes in $place"
    echo '```diff'
    helm diff upgrade "taskflow-$place" charts/taskflow -n "$place" -f "$values" --allow-unreleased --context 3 --no-color
    echo '```'
  } | tee -a "$GITHUB_STEP_SUMMARY"
done
