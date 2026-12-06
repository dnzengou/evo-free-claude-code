# SPDX-FileCopyrightText: 2026 Desired Solutions (E. D. Nzengou)
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-DS-Commercial
"""Licensing guard: keeps the open-core split and the upstream-sync policy honest.

Run from the repo root: ``python scripts/check_licensing.py``. Exit 0 = OK.
See LICENSING.md and UPSTREAM-SYNC.md.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

_TAG = "SPDX-License-" + "Identifier: "
DS_HEADER = _TAG + "AGPL-3.0-only OR LicenseRef-DS-Commercial"
AGPL_MARKER = _TAG + "AGPL-3.0"
REQUIRED_FILES = (
    "LICENSE",
    "NOTICE",
    "LICENSING.md",
    "UPSTREAM-SYNC.md",
    "CLA.md",
    "CONTRIBUTING.md",
    "REUSE.toml",
    "LICENSES/MIT.txt",
    "LICENSES/AGPL-3.0-only.txt",
    "LICENSES/LicenseRef-DS-Commercial.txt",
    "licensing/ds-modules.txt",
    "licensing/commercial-license-template.md",
)
UPSTREAM_AGPL_DIR = "third_party/upstream-agpl/"
HEADER_SCAN_LINES = 15
TEXT_SUFFIXES = {".py", ".js", ".css", ".html", ".sh", ".toml", ".yml", ".yaml"}
SELF = "scripts/check_licensing.py"


def read_ds_modules(root: Path) -> list[str]:
    lines = (root / "licensing/ds-modules.txt").read_text(encoding="utf-8").splitlines()
    return [
        ln.strip() for ln in lines if ln.strip() and not ln.lstrip().startswith("#")
    ]


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "ls-files"], cwd=root, capture_output=True, text=True, check=True
    ).stdout
    return [ln for ln in out.splitlines() if ln]


def header_of(path: Path) -> str:
    try:
        with path.open(encoding="utf-8", errors="replace") as fh:
            return "".join(next(fh, "") for _ in range(HEADER_SCAN_LINES))
    except OSError:
        return ""


def check(root: Path, files: list[str] | None = None) -> list[str]:
    problems: list[str] = [
        f"missing required licensing file: {rel}"
        for rel in REQUIRED_FILES
        if not (root / rel).is_file()
    ]
    if problems:
        return problems

    licence_text = (root / "LICENSE").read_text(encoding="utf-8")
    if not licence_text.startswith("MIT License") or "Ali Khokhar" not in licence_text:
        problems.append(
            "LICENSE must stay the upstream MIT text with the upstream copyright line"
        )

    ds_modules = set(read_ds_modules(root))
    for rel in sorted(ds_modules):
        path = root / rel
        if not path.is_file():
            problems.append(f"listed DS module does not exist: {rel}")
        elif rel.endswith(".py") and DS_HEADER not in header_of(path):
            problems.append(f"DS module lacks the DS SPDX header: {rel}")

    for rel in files if files is not None else tracked_files(root):
        if rel in ds_modules or rel == SELF or rel.startswith("LICENSES/"):
            continue
        if Path(rel).suffix not in TEXT_SUFFIXES:
            continue
        head = header_of(root / rel)
        if DS_HEADER in head:
            problems.append(
                f"file has the DS header but is not listed in ds-modules.txt: {rel}"
            )
        elif AGPL_MARKER in head and not rel.startswith(UPSTREAM_AGPL_DIR):
            problems.append(
                f"AGPL-only file outside {UPSTREAM_AGPL_DIR} and not a DS module (upstream-sync policy): {rel}"
            )
        elif rel.startswith(UPSTREAM_AGPL_DIR) and DS_HEADER in head:
            problems.append(
                f"upstream AGPL code must never carry the DS dual header: {rel}"
            )
    return problems


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    problems = check(root)
    for p in problems:
        print(f"licensing: {p}", file=sys.stderr)
    if not problems:
        print("licensing: OK")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
