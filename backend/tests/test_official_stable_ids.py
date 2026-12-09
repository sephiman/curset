"""The official sets keep each question's id across rebuilds: ids come from the ids files, not position."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from scripts.build_c2_official_exams import EXAMS as C2_EXAMS
from scripts.build_c2_official_exams import parse_ledger as parse_c2_ledger
from scripts.official_ids import C1_IDS_PATH, C2_IDS_PATH, load_ids, stable_id

CONTENT = Path(__file__).resolve().parents[2] / "content"
INCLUDED = ("vigente", "vigente-con-nota")


def _yaml_ids(course: str, slug: str) -> list[str]:
    data = yaml.safe_load((CONTENT / course / "exercises" / f"{slug}.yaml").read_text(encoding="utf-8"))
    return [variant["id"] for variant in data["variants"]]


def test_a_missing_row_does_not_shift_the_ids_of_the_rest() -> None:
    ids = {("e", "P1", n): f"q{n:03d}" for n in range(1, 6)}
    kept = [stable_id(ids, "e", "P1", n) for n in (1, 2, 4, 5)]
    assert kept == ["q001", "q002", "q004", "q005"]


def test_a_question_without_a_stable_id_is_refused() -> None:
    with pytest.raises(KeyError, match="no stable id"):
        stable_id({}, "e", "P1", 1)


def test_every_c2_set_carries_the_stable_id_of_each_included_ledger_row() -> None:
    ids = load_ids(C2_IDS_PATH)
    ledger = parse_c2_ledger()
    for exam in C2_EXAMS:
        expected = [
            stable_id(ids, exam.code, r.section, r.number) for r in ledger.exams[exam.code] if r.included
        ]
        assert _yaml_ids("age-auxiliar-c2", exam.slug) == expected, exam.code


def test_every_c1_set_carries_the_stable_id_of_each_included_ledger_row() -> None:
    from scripts.build_official_exams import EXAMS, SECTIONS, parse_ledger

    ids = load_ids(C1_IDS_PATH)
    ledger = parse_ledger()
    sections = [name for name, size in SECTIONS for _ in range(size)]
    for exam in EXAMS:
        code, slug = str(exam["code"]), str(exam["slug"])
        rows = ledger[code]
        expected = [
            stable_id(ids, code, section, int(row["num"]))
            for section, row in zip(sections, rows, strict=True)
            if row["estado"] in INCLUDED
        ]
        assert _yaml_ids("age-administrativo-c1", slug) == expected, code


def test_ids_are_unique_within_each_exam() -> None:
    for path in (C1_IDS_PATH, C2_IDS_PATH):
        seen: set[tuple[str, str]] = set()
        for (exam, _section, _number), question_id in load_ids(path).items():
            assert (exam, question_id) not in seen, (exam, question_id)
            seen.add((exam, question_id))
