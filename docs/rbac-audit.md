# RBAC audit

`scripts/rbac_audit.py` lists every ServiceAccount that has cluster-admin or wildcard verbs.

- Result: 54 ServiceAccounts checked, 0 findings, so no program account needs a justification.
- Proof that the script works: after I gave a test account `careless` cluster-admin, the script reported it. I deleted the account afterwards.
- cluster-admin is held only by the groups system:masters and kubeadm:cluster-admins. This is justified, because they are for human administrators who manage the cluster, and no program uses them.

If a ServiceAccount appeared here, I would ask which objects and verbs it really needs, and replace the wildcard with a Role that lists only those.
