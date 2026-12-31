# Does the same commit give the same image?

| Build | Digest |
|---|---|
| Normal build 1 | sha256:94e4bb1e5426aca3112158783f6bc4c6edc8df09965349d39d791f04f9488903 |
| Normal build 2 | sha256:67963111d5a989b7154a923a73dfb51045c376cf3e1f664898b5c7f6a6fa5e10 |
| Build 1 with the changes below | sha256:3927b9f221b2be42a3ffe6062c16f6baee471a14dd95896ee497fd65484eee82 |
| Build 2 with the changes below | the same |

I also compared my build with the one GitHub made from the same commit. In both
comparisons layers 1 to 4, from the Python base image, were the same, and layers 5 to 8,
made by my Dockerfile, were different.

## Why they differ
Each build stores the current time: in the dates of the files, in the image's creation
date, in the build record, and inside the .pyc files that pip creates.

## What made them identical
- SOURCE_DATE_EPOCH with rewrite-timestamp=true: use the commit date, not the clock.
- pip install --no-compile: do not create .pyc files.
- --provenance=false: leave out the build record, which contains the build time.

## What would still have to change
I only proved this on one machine and on one day. To get the same result anywhere, later:
- pin the base image by digest, because python:3.12-slim changes over time;
- pin every package, including indirect ones, because requirements.txt lists only four;
- use the same builder version, and the same dates for the source files.

## Why it matters for the supply chain
An attestation is a signed statement that an image was built from a certain commit.
Normally you have to trust the build server that signed it. If the build is reproducible,
anyone can rebuild the commit and compare digests, so a tampered build would show.
The build record can be stored next to the image instead of inside the compared digest.
