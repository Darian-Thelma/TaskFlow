# Runbook: a live credential was pushed

Situation: a working cloud key was pushed to a public repository 20 minutes
ago. Do the steps in this order.

1. **Cancel (revoke) the key at the cloud provider.**
   Why first: bots scan public repositories all the time, so after 20 minutes
   we must assume the key was copied. Only cancelling it stops an attacker.
   Our own service may break for a while, but that is less harmful.

2. **Tell the team lead and the security contact, and write down the times.**
   Why: others can help straight away, and we need a record of events. We do
   not blame the person, because people who fear blame hide mistakes.

3. **Check the cloud audit log from the time of the push until now.**
   Why: we must know if the key was used. An attacker may have created new
   users, keys or servers that still work after our key is cancelled.

4. **Remove anything the attacker created.**
   Why: otherwise the attacker keeps access and we keep paying for it.

5. **Create a new key with only the permissions it needs, and store it in a
   secret manager, not in Git.**
   Why: the service needs a key to work again. Fewer permissions mean less
   damage if it ever leaks.

6. **Remove the key from the code, and clean the history if it is worth it.**
   Why this late: the old key no longer works, so this is tidying up.

7. **Prevent a repeat: block secrets before they are pushed, and write a short
   review of what happened.**
   Why: the same mistake will happen again if only the key is changed.

## Why rewriting history is not the first step, and not enough

Rewriting history is not the first step because the key keeps working while we
do it, and every minute helps an attacker.

It is not sufficient by itself because we cannot reach every copy. Clones,
forks, caches and bots may already have the key. Rewriting also needs a force
push, which disrupts everyone else's work. Only cancelling the key makes all
the copies useless.
