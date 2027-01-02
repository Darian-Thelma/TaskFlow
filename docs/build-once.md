# Build once, promote by digest (TC 7.3)

I let staging build its own image instead of using the image from dev.
Both builds used the same `requirements.txt`, but on different dates (2024-07-01 and 2026-12-31).

| | Image for dev | Image for staging |
|---|---|---|
| httpx | 0.27.0 | 0.29.0 |
| `httpx.Client(proxies=None)` | works | `TypeError` |
| `helm test` on `/healthz` | passes with the shared image | also passed with this broken image |

29 package lines differ, see `docs/evidence/build-twice.txt`.
Our direct packages are pinned, but the packages that they need are not. `httpx` comes in through `fastapi`.

## The class of bug
This is environment drift: the code that was tested is not the code that runs.
It "works in dev" and fails later, and nothing in Git shows a change.

## Why promoting a digest prevents it
The image is built one time. Its digest is a fingerprint of the content, so dev, staging and prod run the same bytes.
If one package changes, the digest changes too, and the pull request shows it.
