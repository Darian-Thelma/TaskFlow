# One image for two processors

`ghcr.io/darian-thelma/taskflow:multi` contains a linux/amd64 and a linux/arm64 version
under one digest (sha256:920c913b64cf...). I built it with docker buildx and ran both:
they reported x86_64 and aarch64. My laptop is amd64, so the arm64 version was built
and tested through an emulator (QEMU).

## Why it matters
- New Apple laptops use arm64, while most servers use amd64. An image built only on such
  a laptop fails on the server with "exec format error".
- With one manifest, everybody uses the same name, and Docker picks the right version.
- Developers can run the image at full speed instead of through an emulator.

## The cost
- Builds take longer, because everything is built twice and one half is emulated.
- The two versions contain different compiled files, so both must be tested.
