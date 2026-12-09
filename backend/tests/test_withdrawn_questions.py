# SPDX-License-Identifier: AGPL-3.0-only
"""A withdrawn question leaves its old attempts readable: history, review and Progress still load."""

from __future__ import annotations

import shutil
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from pathlib import Path

import pytest
import yaml
from asgi_lifespan import LifespanManager
from httpx import ASGITransport, AsyncClient
from sqlalchemy import select

from conftest import FIXTURE_CONTENT, _truncate_all, real_course
from tradeschool.attempts.models import Attempt
from tradeschool.config import Settings
from tradeschool.content.sync import reconcile_catalog
from tradeschool.db import get_sessionmaker
from tradeschool.main import create_app

pytestmark = pytest.mark.integration

COURSE = "fixture-oposiciones"
API = f"/api/courses/{COURSE}"
CREDS = {"email": "withdrawn@example.com", "password": "correcthorse"}
NOTE = "Pregunta retirada: fuera del programa 2026"


@asynccontextmanager
async def _client(settings: Settings, *, fresh: bool) -> AsyncGenerator[AsyncClient]:
    app = create_app(settings)
    async with LifespanManager(app):
        if fresh:
            await _truncate_all()
        async with get_sessionmaker()() as db:
            await reconcile_catalog(app.state.catalog, db)
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as http:
            yield http


def _withdraw(content: Path, variant_ids: set[str]) -> set[str]:
    """Removes the variants from the bank, sparing a single-question exercise; returns the ones removed."""
    removed: set[str] = set()
    for path in (content / COURSE / "exercises").glob("*.yaml"):
        data = yaml.safe_load(path.read_text())
        if "variants" not in data:
            continue
        kept = [v for v in data["variants"] if v["id"] not in variant_ids]
        if kept and len(kept) != len(data["variants"]):
            removed |= {v["id"] for v in data["variants"]} - {v["id"] for v in kept}
            path.write_text(yaml.safe_dump({**data, "variants": kept}, allow_unicode=True, sort_keys=False))
    return removed


async def test_old_attempts_on_withdrawn_questions_still_load(
    settings: Settings, _migrated: bool, tmp_path: Path
) -> None:
    content = tmp_path / "content"
    shutil.copytree(FIXTURE_CONTENT / COURSE, content / COURSE)
    settings = settings.model_copy(update={"content_dir": content})

    async with _client(settings, fresh=True) as http:
        await http.post("/api/auth/register", json={**CREDS, "locale": "es"})
        await http.post("/api/auth/login", json=CREDS)
        practice = (await http.post(f"{API}/exercises/m02-ex-1/attempts")).json()
        await http.post(f"{API}/attempts/{practice['attemptId']}/answer", json={"answer": {"optionId": "a"}})
        exam = (await http.post(f"{API}/exams", json={"presetId": "simulacro"})).json()
        for q in exam["questions"]:
            await http.post(
                f"{API}/exams/{exam['id']}/questions/{q['attemptId']}/answer",
                json={"answer": {"optionId": "a"}},
            )
        await http.post(f"{API}/exams/{exam['id']}/submit", json={})
        scored = (await http.get(f"{API}/exams/{exam['id']}/review")).json()
        async with get_sessionmaker()() as db:
            rows = (await db.execute(select(Attempt))).scalars().all()
        practice_variant = next(a.variant_id for a in rows if str(a.id) == practice["attemptId"])
        history_before = (await http.get(f"{API}/exams")).json()
        every_exam_variant = {a.variant_id for a in rows if str(a.exam_session_id) == exam["id"]}
        exam_variants = [
            a.variant_id
            for a in rows
            if str(a.exam_session_id) == exam["id"] and a.exercise_id.startswith("m02") and a.variant_id
        ][:6]

    # A second content folder: the test conftest parses each content dir once per session.
    later = tmp_path / "content-later"
    shutil.copytree(content, later)
    manifest = later / COURSE / "course.yaml"
    manifest.write_text(
        manifest.read_text().replace(
            "  lesson_practice: true\n", f'  lesson_practice: true\n  withdrawn_note:\n    es: "{NOTE}"\n'
        )
    )
    gone = _withdraw(later, {practice_variant, *exam_variants})
    assert practice_variant in gone and len(gone) > 2
    settings = settings.model_copy(update={"content_dir": later})

    async with _client(settings, fresh=False) as http:
        await http.post("/api/auth/login", json=CREDS)
        for path in (
            "/stats/me",
            "/stats/me/by-lesson",
            "/attempts?exercise_id=m02-ex-1",
            f"/attempts/{practice['attemptId']}",
            "/exams",
        ):
            response = await http.get(f"{API}{path}")
            assert response.status_code == 200, (path, response.text)
        assert (await http.get(f"{API}/exams")).json() == history_before
        review = await http.get(f"{API}/exams/{exam['id']}/review")
        assert review.status_code == 200, review.text
        body = review.json()
        assert len(body["questions"]) == len(scored["questions"])
        withdrawn = [q for q in body["questions"] if q.get("withdrawn")]
        assert {q["questionId"] for q in withdrawn} == gone & every_exam_variant
        assert {q["withdrawnNote"] for q in withdrawn} == {NOTE}
        assert body["result"] == scored["result"]
        old = (await http.get(f"{API}/attempts/{practice['attemptId']}")).json()
        assert old["withdrawn"] is True and old["withdrawnNote"] == NOTE


@pytest.mark.parametrize(
    ("course", "exercise_id", "withdrawn_variant"),
    [
        ("age-administrativo-c1", "ofi-conv2025-a", "q065"),
        ("age-administrativo-c1", "ofi-conv2020", "q061"),
        ("age-auxiliar-c2", "ofi-conv2025-a", "q101"),
        ("age-auxiliar-c2", "ofi-conv2022", "q083"),
    ],
)
def test_a_withdrawn_official_question_does_not_point_at_another_sets_question(
    course: str, exercise_id: str, withdrawn_variant: str
) -> None:
    registry = real_course(course)
    ref = registry.locate(registry.exercise_key(exercise_id), None, withdrawn_variant)
    assert ref.exercise_id == exercise_id
    assert registry.is_withdrawn(ref)
