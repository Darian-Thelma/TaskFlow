# Securing the pipeline itself

## The attack

The pipeline runs code written by other people, such as `actions/checkout`. A
tag like `v4` is only a label. Someone who breaks into that project can move the
label to malicious code. The next run then uses it, although nothing changed in
this repository. That code can read the job's token and secrets, or publish an
infected image.

This happened in March 2025 to `tj-actions/changed-files` (CVE-2025-30066).
Attackers moved its version tags to a malicious commit that printed secrets into
the build logs.

## What I changed

1. **Every action is pinned to a full commit SHA.** A SHA is calculated from the
   code itself, so it cannot be moved to different code. The version is kept in
   a comment so that people can read it.
2. **Each job gets only the permissions it needs.** The default is now none.

| Job | Permissions | Why |
|---|---|---|
| lint and format, test | read the code | They only check it |
| build and publish | read the code, write packages | It uploads the image |
| release | write to the repository | It creates version tags |

I also removed `id-token: write` from the build job, because nothing uses it yet.

The two changes work together. Pinning keeps bad code out. Small permissions
limit the damage if it gets in anyway: a hijacked lint job could not publish an
image or change the code.

## What this does not solve

- Pinned actions do not update themselves, so security fixes must be brought in
  on purpose, after reading what changed.
- A SHA only helps if the pinned version was safe in the first place.
