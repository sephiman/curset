# SPDX-License-Identifier: AGPL-3.0-only
"""Course navigation, lesson view and lesson completion. All content is served in the course's
reading language (query `lang`, else the user's choice for the course); progress is language-independent.
"""

from __future__ import annotations

import logging
import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from tradeschool.attempts.models import Attempt, AttemptState
from tradeschool.auth.backend import current_active_user
from tradeschool.auth.models import User
from tradeschool.citations.sources import SERVED_FOLDERS
from tradeschool.content.models import LessonCompletion
from tradeschool.content.print_export import build_print_exercises
from tradeschool.content.registry import CourseRegistry, ExportScope
from tradeschool.db import get_async_session
from tradeschool.deps import ReadingLocale, get_registry, language_not_available
from tradeschool.errors import AppError
from tradeschool.exams.questionnaire import SEED_LIMIT, build_questionnaire
from tradeschool.exercises.figures import build_figure

logger = logging.getLogger("tradeschool.content")

router = APIRouter(tags=["content"])
# The course itself and its whole-document exports, whose paths hang off the course root
# (/courses/{course}, /courses/{course}/export) rather than off a sub-resource.
course_router = APIRouter(tags=["content"])

# The export alone also takes `all`, and treats an absent `lang` as `all`: it is the one endpoint whose
# job is to hand over the whole course rather than to render it for the reader in front of it.
# Everywhere else an absent `lang` means "the user's reading language for this course".
ExportLangQuery = Annotated[str | None, Query(pattern="^(en|es|all)$")]
# A module (`m03`) or lesson (`m03-l04`) id of the course; absent: the whole course.
ScopeQuery = Annotated[str | None, Query(max_length=64)]


def _export_scope(registry: CourseRegistry, scope: str | None) -> ExportScope | None:
    if scope is None:
        return None
    found = registry.export_scope(scope)
    if found is None:
        raise AppError(
            "EXPORT_SCOPE_NOT_FOUND",
            f"{registry.slug!r} has no module or lesson {scope!r} to export.",
            status_code=404,
        )
    return found


async def _completed_lesson_ids(
    session: AsyncSession, registry: CourseRegistry, user_id: uuid.UUID
) -> set[str]:
    """Completed lessons of THIS course as DISPLAY ids — the rows store permanent keys."""
    rows = await session.scalars(
        select(LessonCompletion.lesson_id).where(
            LessonCompletion.user_id == user_id, LessonCompletion.course_id == registry.slug
        )
    )
    return {display for key in rows.all() if (display := registry.lesson_id_for_key(key))}


async def _has_any_attempt(session: AsyncSession, course_id: str, user_id: uuid.UUID) -> bool:
    """Whether the user has begun the course — a *practice* attempt (exams are a separate lane)."""
    row = await session.scalar(
        select(Attempt.exercise_id)
        .where(
            Attempt.user_id == user_id,
            Attempt.course_id == course_id,
            Attempt.exam_session_id.is_(None),
        )
        .limit(1)
    )
    return row is not None


async def _passed_exercise_ids(
    session: AsyncSession, registry: CourseRegistry, user_id: uuid.UUID
) -> set[str]:
    """Exercises passed in *practice*, as DISPLAY ids (rows store keys). Exam passes never count."""
    rows = await session.scalars(
        select(Attempt.exercise_id)
        .where(
            Attempt.user_id == user_id,
            Attempt.course_id == registry.slug,
            Attempt.state == AttemptState.ANSWERED,
            Attempt.is_correct.is_(True),
            Attempt.exam_session_id.is_(None),
        )
        .distinct()
    )
    return {display for key in rows.all() if (display := registry.exercise_id_for_key(key))}


class CompleteResponse(BaseModel):
    lessonId: str
    completed: bool


@course_router.get("")
async def get_course(
    user: Annotated[User, Depends(current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    completed = await _completed_lesson_ids(session, registry, user.id)
    passed = await _passed_exercise_ids(session, registry, user.id)
    # `started` drives the course page's Continue CTA (hidden for a fresh account).
    started = bool(completed) or await _has_any_attempt(session, registry.slug, user.id)
    return {
        "locale": locale,
        "languages": registry.languages,
        "started": started,
        "course": registry.course_meta(locale),
        "blocks": registry.course_tree(locale, completed, passed),
    }


@router.get("/glossary")
async def get_glossary(
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    """Every glossary entry of the course, alphabetical in the reading language.

    The two locales sort differently on purpose — an entry is looked up by the word the reader met.
    """
    return {"locale": locale, "terms": registry.glossary_entries(locale)}


@router.get("/exam-history")
async def get_exam_history(
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    """Official-exam questions per tema, for a course that keeps that history."""
    payload = registry.exam_history_payload(locale)
    if payload is None:
        raise AppError("EXAM_HISTORY_NOT_FOUND", f"{registry.slug!r} keeps no exam history.", status_code=404)
    return payload


@router.get("/exam-history/{exam_id}/{lesson_id}")
async def get_exam_history_questions(
    exam_id: str,
    lesson_id: str,
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    """The questions one official exam asked on one tema; the options carry their keys."""
    payload = registry.exam_history_questions(exam_id, lesson_id, locale)
    if payload is None:
        raise AppError(
            "EXAM_HISTORY_NOT_FOUND",
            f"{registry.slug!r} has no exam history for {exam_id!r} and {lesson_id!r}.",
            status_code=404,
        )
    return payload


@course_router.get("/export")
async def export_course(
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    lang: ExportLangQuery = None,
    download: Annotated[bool, Query()] = False,
    scope: ScopeQuery = None,
) -> JSONResponse:
    """The whole course (or one module or lesson of it, `scope`) as one JSON document — prose only.

    Every language the course declares by default, under a `locales` key; name a `lang` for one,
    under `locale`.
    """
    every = lang in (None, "all")
    if not every and lang not in registry.languages:
        raise language_not_available(registry, str(lang))
    part = _export_scope(registry, scope)
    data = registry.course_export_all(part) if every else registry.course_export(str(lang), part)
    suffix = "-".join(filter(None, [scope, "all" if every else str(lang)]))
    headers = (
        {"Content-Disposition": f'attachment; filename="curset-{registry.slug}-{suffix}.json"'}
        if download
        else {}
    )
    return JSONResponse(content=data, headers=headers)


@course_router.get("/print/exercises")
async def export_print_exercises(
    request: Request,
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    """Every exercise as it is PRINTED — one frozen instance each, **with its answer**.

    This endpoint reveals solutions, deliberately: an answer key is the solutions in the reader's
    hands by definition. Grading stays server-side, so attempt scoring is unaffected. Single-locale,
    deterministic per ``print_seed(exercise key)``, cached per (course, locale).
    """
    if not hasattr(request.app.state, "print_cache"):
        request.app.state.print_cache = {}
    cache: dict[tuple[str, str], dict[str, object]] = request.app.state.print_cache
    key = (registry.slug, locale)
    if key not in cache:
        cache[key] = build_print_exercises(registry, locale)
    return cache[key]


@course_router.get("/print/questionnaire")
async def export_print_questionnaire(
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
    scope: ScopeQuery = None,
    seed: Annotated[int | None, Query(ge=0, lt=SEED_LIMIT)] = None,
) -> dict[str, object]:
    """Up to 20 questions per tema of the scope, lettered A-D, with a key citing each answer.

    Reveals solutions like `/print/exercises`. Without a `seed` one is drawn and returned, so the printed
    paper regenerates from the seed in its footer.
    """
    return build_questionnaire(registry, _export_scope(registry, scope), locale, seed)


@router.get("/figures/{figure_id}")
async def get_figure(
    figure_id: str,
    request: Request,
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    """A lesson figure's chart data + caption. Frozen seed, so it is cached per (course, figure, locale)."""
    spec = registry.figures.get(figure_id)
    if spec is None:
        raise AppError("FIGURE_NOT_FOUND", f"No figure {figure_id!r}.", status_code=404)
    if not hasattr(request.app.state, "figure_cache"):
        request.app.state.figure_cache = {}
    cache: dict[tuple[str, str, str], dict[str, object]] = request.app.state.figure_cache
    key = (registry.slug, figure_id, locale)
    if key not in cache:
        cache[key] = build_figure(spec, locale)
    return cache[key]


@router.get("/sources/{folder}/{name}")
async def get_source(
    folder: str,
    name: str,
    user: Annotated[User, Depends(current_active_user)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
) -> FileResponse:
    """A source the course cites (public official texts and saved pages), as a static file.

    Saved HTML pages are third-party documents, so they are served sandboxed: nothing in them runs as
    this site.
    """
    missing = AppError("SOURCE_NOT_FOUND", f"No source {folder}/{name}.", status_code=404)
    if registry.source_root is None or folder not in SERVED_FOLDERS:
        raise missing
    base = (registry.source_root / folder).resolve()
    path = (base / name).resolve()
    if path.parent != base or not path.is_file():
        raise missing
    return FileResponse(
        path,
        headers={"Content-Security-Policy": "sandbox", "X-Content-Type-Options": "nosniff"},
    )


@router.get("/lessons/{lesson_id}")
async def get_lesson(
    lesson_id: str,
    user: Annotated[User, Depends(current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    completed = await _completed_lesson_ids(session, registry, user.id)
    detail = registry.lesson_detail(lesson_id, locale, completed)
    if detail is None:
        raise AppError("LESSON_NOT_FOUND", f"No lesson {lesson_id!r}.", status_code=404)
    return detail


@router.post("/lessons/{lesson_id}/complete", response_model=CompleteResponse)
async def complete_lesson(
    lesson_id: str,
    user: Annotated[User, Depends(current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
) -> CompleteResponse:
    if registry.lesson_detail(lesson_id, registry.languages[0], set()) is None:
        raise AppError("LESSON_NOT_FOUND", f"No lesson {lesson_id!r}.", status_code=404)
    await session.execute(
        pg_insert(LessonCompletion)
        # The row stores the permanent key, so a display renumbering never orphans a completion.
        .values(user_id=user.id, course_id=registry.slug, lesson_id=registry.lesson_key(lesson_id))
        .on_conflict_do_nothing(index_elements=["user_id", "course_id", "lesson_id"])
    )
    await session.commit()
    logger.info("lesson_completed lesson=%s", registry.lesson_key(lesson_id))
    return CompleteResponse(lessonId=lesson_id, completed=True)


@router.delete("/lessons/{lesson_id}/complete", response_model=CompleteResponse)
async def uncomplete_lesson(
    lesson_id: str,
    user: Annotated[User, Depends(current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
) -> CompleteResponse:
    """Undo a completion mark. Idempotent, like its POST twin — unmarking twice is not an error."""
    if registry.lesson_detail(lesson_id, registry.languages[0], set()) is None:
        raise AppError("LESSON_NOT_FOUND", f"No lesson {lesson_id!r}.", status_code=404)
    await session.execute(
        delete(LessonCompletion).where(
            LessonCompletion.user_id == user.id,
            LessonCompletion.course_id == registry.slug,
            LessonCompletion.lesson_id == registry.lesson_key(lesson_id),
        )
    )
    await session.commit()
    logger.info("lesson_uncompleted lesson=%s", registry.lesson_key(lesson_id))
    return CompleteResponse(lessonId=lesson_id, completed=False)


@router.get("/modules/{module_id}")
async def get_module(
    module_id: str,
    user: Annotated[User, Depends(current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    registry: Annotated[CourseRegistry, Depends(get_registry)],
    locale: ReadingLocale,
) -> dict[str, object]:
    completed = await _completed_lesson_ids(session, registry, user.id)
    detail = registry.module_detail(module_id, locale, completed)
    if detail is None:
        raise AppError("MODULE_NOT_FOUND", f"No module {module_id!r}.", status_code=404)
    return detail
