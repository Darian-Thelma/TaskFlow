"""List every ServiceAccount with cluster-admin or wildcard verbs."""

import json
import subprocess


def get(kind):
    out = subprocess.run(
        ["kubectl", "get", kind, "-A", "-o", "json"],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(out.stdout)["items"]


def risky(role):
    name = role["metadata"]["name"]
    if role["kind"] == "ClusterRole" and name == "cluster-admin":
        return "cluster-admin"
    for rule in role.get("rules") or []:
        if "*" in rule.get("verbs", []):
            what = rule.get("resources") or rule.get("nonResourceURLs")
            groups = [group or "core" for group in rule.get("apiGroups", [])]
            return f"verbs * on {','.join(what)} ({','.join(groups)})"
    return None


reasons = {}
for role in get("clusterroles") + get("roles"):
    reason = risky(role)
    if reason:
        meta = role["metadata"]
        reasons[(role["kind"], meta.get("namespace"), meta["name"])] = reason

accounts = [
    (item["metadata"]["namespace"], item["metadata"]["name"])
    for item in get("serviceaccounts")
]
found = set()
for binding in get("clusterrolebindings") + get("rolebindings"):
    ref, space = binding["roleRef"], binding["metadata"].get("namespace")
    key = (ref["kind"], space if ref["kind"] == "Role" else None, ref["name"])
    if key not in reasons:
        continue
    scope = f"namespace {space}" if space else "whole cluster"
    for subject in binding.get("subjects") or []:
        for account_space, name in accounts:
            groups = {
                "system:authenticated",
                "system:serviceaccounts",
                f"system:serviceaccounts:{account_space}",
            }
            direct = subject["kind"] == "ServiceAccount" and (
                subject.get("namespace", space),
                subject["name"],
            ) == (account_space, name)
            by_group = subject["kind"] == "Group" and subject["name"] in groups
            if direct or by_group:
                found.add((f"{account_space}/{name}", ref["name"], scope, reasons[key]))

print(f"{len(accounts)} ServiceAccounts checked, {len(found)} findings")
for account, role, scope, reason in sorted(found):
    print(f"- {account}: {role} in {scope}: {reason}")
