<!-- REUSE-IgnoreStart -->
# Contributing (licensing rules)

Engineering conventions (tests, lint, type-check) are in `AGENTS.md` and the README's Contributing section. This file covers only licensing.

## Two kinds of files
- **MIT files** (no SPDX header, or `SPDX-License-Identifier: MIT`): your contribution is MIT. Sign off your commits (DCO below).
- **DS modules** (header `AGPL-3.0-only OR LicenseRef-DS-Commercial`, listed in `licensing/ds-modules.txt`): sign off your commits **and** accept the [CLA](CLA.md) once. This lets DS keep dual licensing.

## DCO sign-off
Add `Signed-off-by: Your Name <you@example.com>` to every commit (`git commit -s`). That certifies the Developer Certificate of Origin 1.1:

```text
Developer Certificate of Origin, Version 1.1
Copyright (C) 2004, 2006 The Linux Foundation and its contributors.
Verbatim copying permitted. Source: https://developercertificate.org/

Developer's Certificate of Origin 1.1

By making a contribution to this project, I certify that:

(a) The contribution was created in whole or in part by me and I
    have the right to submit it under the open source license
    indicated in the file; or

(b) The contribution is based upon previous work that, to the best
    of my knowledge, is covered under an appropriate open source
    license and I have the right under that license to submit that
    work with modifications, whether created in whole or in part
    by me, under the same open source license (unless I am
    permitted to submit under a different license), as indicated
    in the file; or

(c) The contribution was provided directly to me by some other
    person who certified (a), (b) or (c) and I have not modified
    it.

(d) I understand and agree that this project and the contribution
    are public and that a record of the contribution (including all
    personal information I submit with it, including my sign-off) is
    maintained indefinitely and may be redistributed consistent with
    this project or the open source license(s) involved.
```

## Upstream code
Do **not** copy code from upstream Free Claude Code commits made at or after 2026-09-24 (it is AGPL-only upstream). See [UPSTREAM-SYNC.md](UPSTREAM-SYNC.md). If you are unsure where code came from, say so in the PR.

## Before opening a PR
`python scripts/check_licensing.py` must pass.
<!-- REUSE-IgnoreEnd -->
