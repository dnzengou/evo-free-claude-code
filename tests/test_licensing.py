# SPDX-FileCopyrightText: 2026 Desired Solutions (E. D. Nzengou)
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-DS-Commercial
"""Tests for scripts/check_licensing.py (open-core split + upstream-sync policy)."""

from __future__ import annotations

import importlib.util
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_TAG = "SPDX-License-" + "Identifier: "
DS = _TAG + "AGPL-3.0-only OR LicenseRef-DS-Commercial\n"
AGPL = _TAG + "AGPL-3.0-only\n"


def _load():
    spec = importlib.util.spec_from_file_location(
        "check_licensing", ROOT / "scripts" / "check_licensing.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["check_licensing"] = mod
    spec.loader.exec_module(mod)
    return mod


def _tree(tmp_path: Path) -> Path:
    for rel in (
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
    ):
        dest = tmp_path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, dest)
    ds = tmp_path / "mod.py"
    ds.write_text("# " + DS)
    (tmp_path / "licensing/ds-modules.txt").write_text("mod.py\n")
    return tmp_path


def test_repository_passes_its_own_check():
    mod = _load()
    assert mod.check(ROOT) == []


def test_missing_licence_file_is_reported(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    (root / "NOTICE").unlink()
    assert any("NOTICE" in p for p in mod.check(root, files=[]))


def test_upstream_attribution_must_stay(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    (root / "LICENSE").write_text("MIT License\n\nCopyright (c) 2026 Someone Else\n")
    assert any("upstream MIT" in p for p in mod.check(root, files=[]))


def test_ds_module_without_header_is_reported(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    (root / "mod.py").write_text("print('no header')\n")
    assert any(
        "lacks the DS SPDX header" in p for p in mod.check(root, files=["mod.py"])
    )


def test_unlisted_upstream_agpl_file_is_blocked(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    (root / "x.py").write_text("# " + AGPL)
    problems = mod.check(root, files=["mod.py", "x.py"])
    assert any("upstream-sync policy" in p for p in problems)


def test_upstream_agpl_dir_is_allowed_but_never_dual(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    d = root / "third_party/upstream-agpl"
    d.mkdir(parents=True)
    (d / "a.py").write_text("# " + AGPL)
    assert mod.check(root, files=["third_party/upstream-agpl/a.py"]) == []
    (d / "b.py").write_text("# " + DS)
    assert any(
        "not listed" in p
        for p in mod.check(root, files=["third_party/upstream-agpl/b.py"])
    )


def test_unlisted_file_with_ds_header_is_reported(tmp_path):
    mod = _load()
    root = _tree(tmp_path)
    (root / "other.py").write_text("# " + DS)
    assert any("not listed" in p for p in mod.check(root, files=["mod.py", "other.py"]))
