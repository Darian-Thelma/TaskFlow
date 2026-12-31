# Image size: before and after

| | naive | 1.0.0 (slim) | alpine |
|---|---|---|---|
| Size on disk | 1.9 GB | 273 MB | 97.2 MB |
| Download size | 491 MB | 64.8 MB | 23.8 MB |
| Rebuild after a code change | 2 min 13 s | 8 s | not measured |
| HIGH and CRITICAL findings | 453 | 60 | 9 |

## What I removed
- Debian, replaced by Alpine, which is a much smaller Linux.
- The optional extras of FastAPI and Uvicorn (uvloop, httptools, rich, jinja2,
  httpx and others). The app never imports them.

## What broke while I tried
I first put the packages from the slim image on top of Alpine. The app stopped with
`ModuleNotFoundError: No module named 'pydantic_core._pydantic_core'`.
Those packages contain code compiled for Debian's C library (glibc), and Alpine
uses a different one (musl). The fix was to install the packages inside Alpine.

## What I kept, and why
- The health check, because it shows whether the app is really answering.
- The non-root user 10001, because a smaller image is no reason to be less safe.
- Alpine's basic shell (sh), so somebody can still look inside the container.

## What I traded for size
- There is no bash and there are fewer tools. A distroless image would have no shell
  at all, which would make a failure at 03:00 much harder to investigate.
- Without uvloop, Uvicorn uses Python's standard event loop, which can be slower
  under heavy load.

The slim image stays the default. Alpine is the small alternative.
