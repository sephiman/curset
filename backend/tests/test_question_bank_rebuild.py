# SPDX-License-Identifier: AGPL-3.0-only
"""Rebuilding each course's question bank must reproduce the published exercise yaml and course.yaml."""

from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
VERIFICATION = ROOT / "docs" / "age-verification"
GENERATED = re.compile(r"^m\d\d-l\d\d-ex-\d+\.yaml$")

#: course, bank folder under docs/age-verification, whether the builder takes (bloque, module) pairs.
COURSES = [
    ("age-administrativo-c1", "bank", True),
    ("age-auxiliar-c2", "c2/bank", True),
    ("aeat-agentes-hacienda", "aeat/bank", False),
]


def _load_builder(bank: Path) -> ModuleType:
    path = bank / "tools" / "build_exercises.py"
    spec = importlib.util.spec_from_file_location(f"bank_builder_{bank.parent.name}_{bank.name}", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(path.parent))
    return module


def _scratch_course(source: Path, scratch: Path) -> Path:
    """The course folder with every entry linked, except the two the builder writes."""
    scratch.mkdir(parents=True)
    for entry in source.iterdir():
        if entry.name == "course.yaml":
            shutil.copy(entry, scratch / entry.name)
        elif entry.name != "exercises":
            (scratch / entry.name).symlink_to(entry)
    return scratch


def _redirect(builder: ModuleType, **paths: Path) -> None:
    for name, path in paths.items():
        setattr(builder, name, path)


def _bloque_modules(bank: Path) -> list[tuple[str, str]]:
    return [
        (bloque.name, module)
        for bloque in sorted(bank.glob("bloque-*"))
        for module in sorted({p.name[:3] for p in bloque.glob("m[0-9][0-9]-l*.json")})
    ]


def _build(
    kind_pairs: bool, builder: ModuleType, bank: Path, scratch_bank: Path, scratch_root: Path, course: Path
) -> None:
    if kind_pairs:
        _redirect(builder, COURSE=course, BANK=scratch_bank, ROOT=scratch_root)
        for bloque, module in _bloque_modules(bank):
            builder.main(bloque, module)
    else:
        _redirect(builder, BANK=scratch_bank, ROOT=scratch_root)
        builder.main(course)


@pytest.mark.parametrize(("course_name", "bank_relative", "pairs"), COURSES)
def test_rebuild_reproduces_published_exercises(
    course_name: str, bank_relative: str, pairs: bool, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    bank = VERIFICATION / bank_relative
    if not (bank / "tools" / "build_exercises.py").exists() or not list(bank.glob("**/*draft.json")):
        pytest.skip(f"{bank_relative}: drafts are git-ignored and absent here; nothing to rebuild")
    scratch_root = tmp_path / "root"
    scratch_bank = scratch_root / "docs" / "age-verification" / bank_relative
    shutil.copytree(bank, scratch_bank, ignore=shutil.ignore_patterns("__pycache__"))
    published = ROOT / "content" / course_name
    course = _scratch_course(published, tmp_path / course_name)
    _build(pairs, _load_builder(bank), bank, scratch_bank, scratch_root, course)
    capsys.readouterr()

    expected = {
        p.name: p.read_bytes() for p in (published / "exercises").iterdir() if GENERATED.match(p.name)
    }
    rebuilt = {p.name: p.read_bytes() for p in (course / "exercises").iterdir() if GENERATED.match(p.name)}
    assert sorted(rebuilt) == sorted(expected), "rebuild adds or drops exercise files"
    changed = sorted(name for name in expected if rebuilt[name] != expected[name])
    assert not changed, (
        f"a rebuild would change {len(changed)} published files, e.g. {changed[:5]}: sync the drafts"
    )
    assert (course / "course.yaml").read_bytes() == (published / "course.yaml").read_bytes(), (
        "course.yaml would change"
    )
