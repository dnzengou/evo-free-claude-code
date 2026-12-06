# Upstream sync policy

Not legal advice; a lawyer should confirm. Machine-readable baseline: [`licensing/upstream-baseline.json`](licensing/upstream-baseline.json).

## Facts (verified 2026-12-06)
- Upstream: `Alishahryar1/free-claude-code`. MIT until commit `2113abc6c044280b84fc498ccbe5ad026572e5fa` (2026-09-24 22:50 UTC); AGPL-3.0-only from `81cc4e0d22cce4147f97700c732a2a8f5bd5712f` (2026-09-24 23:09 UTC).
- This repo contains upstream history only up to `8ae7795` (2026-05-24), all under MIT.
- The MIT grant for code already received is not withdrawn by upstream's later relicence. Later upstream code is AGPL-only.

## Rules
1. **Do not** merge, rebase, cherry-pick or copy files from upstream commits at or after `81cc4e0d`. No `git merge upstream/main`.
2. **Allowed:** upstream commits **up to and including** `2113abc6` (MIT), after checking that `LICENSE` at that commit is MIT. Keep the MIT notice. Record the new baseline in `licensing/upstream-baseline.json` and `NOTICE`.
3. **Later upstream fixes** (security or otherwise): read the public advisory or issue, then **re-implement independently**. Whoever writes the patch should not copy upstream diff text. Note in the commit message that it is an independent implementation. Reporting bugs upstream is always fine.
4. **If AGPL upstream code is ever adopted on purpose:** put it in its own files or directory (for example `third_party/upstream-agpl/`), keep its AGPL-3.0-only header, **never** list it in `licensing/ds-modules.txt`, never offer it under the commercial licence, and make sure DS's commercial offering does not depend on it. Decide this only with legal advice.
5. **CI/local check:** `python scripts/check_licensing.py` fails if a file claims AGPL without being a listed DS module (or under `third_party/upstream-agpl/`), if a listed DS file lacks the DS header, or if required licence files go missing.
6. **Dependencies:** new dependencies must be permissively licensed or LGPL. Do not add GPL/AGPL libraries to the commercial tier without review.
