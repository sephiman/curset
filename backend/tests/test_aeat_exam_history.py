# SPDX-License-Identifier: AGPL-3.0-only
"""The «Qué cae más» table of aeat-agentes-hacienda: per-tema counts of the official exams."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml
from httpx import AsyncClient

from tradeschool.content.registry import load_registry

ROOT = Path(__file__).resolve().parent.parent.parent
CONTENT_DIR = ROOT / "content" / "aeat-agentes-hacienda"
API = "/api/courses/aeat-agentes-hacienda"
PASSWORD = "correcthorse"


async def _sign_up(client: AsyncClient, name: str) -> None:
    email = f"{name}@example.com"
    body = {
        "email": email,
        "name": name,
        "password": PASSWORD,
        "locale": "es",
        "courses": ["aeat-agentes-hacienda"],
    }
    await client.post("/api/auth/register", json=body)
    await client.post("/api/auth/login", json={"email": email, "password": PASSWORD})


async def test_the_table_has_one_row_per_tema_in_programme_order(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_rows")
    payload = (await aeat_client.get(f"{API}/exam-history")).json()

    themes = payload["themes"]
    assert len(themes) == 32
    assert [t["lessonId"] for t in themes][:3] == ["m01-l01", "m01-l02", "m01-l03"]
    assert themes[-1]["lessonId"] == "m03-l20" and themes[-1]["tema"] == "III.20"
    assert all(t["title"] for t in themes)


async def test_the_counted_total_adds_up_only_the_last_four_convocatorias(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_totals")
    payload = (await aeat_client.get(f"{API}/exam-history")).json()

    assert [e["id"] for e in payload["exams"] if e["counted"]] == [
        "conv2022",
        "conv2022x",
        "conv2023",
        "conv2024",
        "conv2025",
    ]
    by_tema = {t["tema"]: t for t in payload["themes"]}
    assert by_tema["III.4"]["countedTotal"] == 32
    assert by_tema["III.4"]["counts"]["conv2021"] == 14


async def test_questions_outside_the_programme_are_reported_apart(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_outside")
    payload = (await aeat_client.get(f"{API}/exam-history")).json()

    assert sum(payload["outOfProgramme"].values()) == 28
    assert payload["outOfProgramme"]["conv2025"] == 0


async def test_the_course_page_announces_the_history(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_meta")
    course = (await aeat_client.get(API)).json()
    assert course["course"]["examHistory"] is True


async def test_a_cell_opens_the_questions_of_that_exam_on_that_tema(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_cell")
    cell = (await aeat_client.get(f"{API}/exam-history/conv2025/m03-l04")).json()

    assert cell["exam"]["label"] == "OEP 2025" and cell["tema"] == "III.4"
    assert [q["n"] for q in cell["questions"]] == [2, 30, 36, 63]
    first = cell["questions"][0]
    assert first["prompt"] and sum(o["correct"] for o in first["options"]) == 1
    assert cell["withheld"] == []


async def test_a_question_the_course_withholds_is_listed_with_its_reason(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_withheld")
    payload = (await aeat_client.get(f"{API}/exam-history")).json()
    withheld: list[tuple[str, str, int]] = []
    for theme in payload["themes"]:
        for exam in payload["exams"]:
            cell = (await aeat_client.get(f"{API}/exam-history/{exam['id']}/{theme['lessonId']}")).json()
            shown = len(cell["questions"])
            assert shown + len(cell["withheld"]) == theme["counts"][exam["id"]]
            withheld += [(exam["id"], q["status"], q["n"]) for q in cell["withheld"]]
    assert withheld and all(status != "vigente" for _, status, _ in withheld)


async def test_an_unknown_exam_or_tema_is_a_404(aeat_client: AsyncClient) -> None:
    await _sign_up(aeat_client, "aeat_history_404")
    for path in ("conv1999/m03-l04", "conv2025/m09-l99"):
        response = await aeat_client.get(f"{API}/exam-history/{path}")
        assert response.status_code == 404 and response.json()["code"] == "EXAM_HISTORY_NOT_FOUND"


def test_a_course_without_the_file_serves_no_history() -> None:
    registry = load_registry(ROOT / "content" / "crypto-futures", check_excerpts=False)
    assert registry.exam_history_payload("es") is None


def test_the_file_is_what_the_ledger_generates() -> None:
    script = ROOT / "backend" / "scripts" / "build_aeat_exam_history.py"
    spec = importlib.util.spec_from_file_location("build_aeat_exam_history", script)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected = module.build((ROOT / "docs" / "aeat-official-exams-ledger.md").read_text(encoding="utf-8"))
    committed = yaml.safe_load((CONTENT_DIR / "exam-history.yaml").read_text(encoding="utf-8"))
    assert yaml.safe_load(yaml.safe_dump(expected)) == committed, (
        "re-run backend/scripts/build_aeat_exam_history.py"
    )


def test_a_count_that_does_not_add_up_is_refused(tmp_path: Path) -> None:
    from tradeschool.content.exam_history import ExamHistory

    document = yaml.safe_load((CONTENT_DIR / "exam-history.yaml").read_text(encoding="utf-8"))
    document["outOfProgramme"]["conv2025"] += 1
    with pytest.raises(ValueError, match="conv2025 counts"):
        ExamHistory.model_validate(document)


def test_a_tema_that_lists_fewer_questions_than_it_counts_is_refused() -> None:
    from tradeschool.content.exam_history import ExamHistory

    document = yaml.safe_load((CONTENT_DIR / "exam-history.yaml").read_text(encoding="utf-8"))
    document["themes"][0]["questions"]["conv2025"].pop()
    with pytest.raises(ValueError, match="wrong number"):
        ExamHistory.model_validate(document)
