# SPDX-License-Identifier: AGPL-3.0-only
"""In-memory course registries: per course, the manifest plus loaded lesson markdown, with localized
query helpers used by the content endpoints. Built once at startup from `content/<slug>/`.
"""

from __future__ import annotations

import logging
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ValidationError

from tradeschool.citations.course import CitedQuestion, CourseCitations, QuestionLink
from tradeschool.citations.excerpt_store import (
    EXCERPTS_FILE,
    ExcerptStore,
    SolutionText,
    question_key,
    solved_questions,
)
from tradeschool.citations.sources import SourceIndex
from tradeschool.citations.tech import TechSourceIndex
from tradeschool.citations.tech_solution import question_problems, tech_solution
from tradeschool.content import diagram
from tradeschool.content.exam_history import ExamHistory, load_exam_history
from tradeschool.content.glossary import Glossary, GlossaryTerm, load_glossary
from tradeschool.content.judgement import judgement_problems
from tradeschool.content.reading import estimate_seconds
from tradeschool.content.schema import (
    CourseStatus,
    GeneratorUse,
    Manifest,
    ManifestBlock,
    ManifestExercise,
    ManifestLesson,
    ManifestModule,
    generated_exercise_id,
    missing_languages,
    parse_manifest,
)
from tradeschool.content.text import LOCALES, LocalizedText
from tradeschool.content.yaml_file import read_yaml
from tradeschool.exams.draw import check_presets
from tradeschool.exercises.case import CaseConfig
from tradeschool.exercises.figures import FigureSpec, load_figures
from tradeschool.exercises.psicotecnico import PsicotecnicoConfig
from tradeschool.exercises.quiz import QuizConfig, QuizGenerator, QuizVariant
from tradeschool.exercises.registry import get_generator, has_generator
from tradeschool.exercises.types import ExerciseType
from tradeschool.psicotecnico.contract import GeneratorLoadError
from tradeschool.psicotecnico.registry import cited_lesson

logger = logging.getLogger("tradeschool.content")


class ContentError(RuntimeError):
    """Raised when the manifest and content trees are inconsistent."""


_EXERCISE_DIRECTIVE = re.compile(r"^::exercise\{[^}]*\}[ \t]*$", re.MULTILINE)


def _theory_only(markdown: str) -> str:
    """Strip the ``::exercise{...}`` directives, leaving only prose, and collapse the blank lines."""
    stripped = _EXERCISE_DIRECTIVE.sub("", markdown)
    return re.sub(r"\n{3,}", "\n\n", stripped).strip()


@dataclass(frozen=True)
class LessonLocation:
    block: ManifestBlock
    module: ManifestModule
    lesson: ManifestLesson


@dataclass(frozen=True)
class ExportScope:
    """A part of the course the PDF prints on its own: one module (bloque) or one lesson (tema)."""

    kind: Literal["module", "lesson"]
    id: str
    module_id: str

    def includes(self, module_id: str, lesson_id: str) -> bool:
        return module_id == self.module_id and (self.kind == "module" or lesson_id == self.id)


@dataclass(frozen=True)
class StatUnit:
    """One question as progress counts it: an exercise, or one question of a case."""

    exercise_id: str
    question_id: str | None
    #: Where it counts: the exercise's lesson, or the lesson a case question names.
    lesson_id: str
    module_id: str


WITHDRAWN_NOTE_DEFAULT = {"es": "Pregunta retirada", "en": "Question withdrawn"}


@dataclass(frozen=True)
class QuestionRef:
    """The question one attempt showed, by its own id, in the exercise that holds it today."""

    exercise_id: str
    #: A case question; the exercise is the case.
    question_id: str | None = None
    #: A quiz question; None only for a generated exercise, where the seed is the question.
    variant_id: str | None = None
    #: The question's family (a generated exercise's is its generator); practice caps a set per family.
    family: str | None = field(default=None, compare=False)


@dataclass
class CourseRegistry:
    manifest: Manifest
    # markdown[locale][lesson_id] -> body
    markdown: dict[str, dict[str, str]]
    # exercise_id -> (type, parsed generator config). Absent = declared but not yet playable.
    exercise_configs: dict[str, tuple[ExerciseType, BaseModel]] = field(default_factory=dict)
    # figure_id -> spec (lesson figures embedded via ::figure{id=...}).
    figures: dict[str, FigureSpec] = field(default_factory=dict)
    # The glossary, loaded once; sorted per locale on the way out.
    glossary: Glossary = field(default_factory=lambda: Glossary(terms=[]))
    # Questions per tema in the official exams (`exam-history.yaml`); None: the course has no such page.
    exam_history: ExamHistory | None = None
    # The folder holding the served `normativa/` and `otros/`; None: the course serves no sources.
    source_root: Path | None = None
    # Citations, anchors and source links (empty for a course without sources/normativa.yaml).
    citations: CourseCitations = field(default_factory=lambda: CourseCitations("", None, SourceIndex()))
    # The norm's text per question for the solution panel; None for a course without sources/normativa.yaml.
    excerpts: ExcerptStore | None = None
    # The registered technical sources (`sources/sources.yaml`); None for any other course.
    tech: TechSourceIndex | None = None
    # reading_seconds[locale][lesson_id] -> estimated reading time. Derived from the markdown once
    # here, so every surface that shows time is summing the same per-lesson numbers.
    reading_seconds: dict[str, dict[str, int]] = field(default_factory=dict)
    # The course glyph's SVG source, or None when the course declares no glyph.
    glyph_svg: str | None = None
    # diagrams[locale][lesson_id] -> the lesson's drawn diagrams; only lessons that have any appear.
    diagrams: dict[str, dict[str, list[dict[str, str]]]] = field(default_factory=dict)
    _modules: dict[str, tuple[ManifestBlock, ManifestModule]] = field(default_factory=dict)
    _lessons: dict[str, LessonLocation] = field(default_factory=dict)
    _exercises: dict[str, tuple[ManifestBlock, ManifestModule]] = field(default_factory=dict)
    # exercise_id -> lesson_id. Separate from _exercises because a module may hold two lessons,
    # so the module is not enough to route back to the page an exercise actually lives on.
    _exercise_lessons: dict[str, str] = field(default_factory=dict)
    # display id <-> permanent key, both directions, per entity level. The DB, seeds and glossary
    # origins live in key space; every API surface speaks display ids — these maps are the boundary.
    _module_keys: dict[str, str] = field(default_factory=dict)
    _module_ids: dict[str, str] = field(default_factory=dict)
    _lesson_keys: dict[str, str] = field(default_factory=dict)
    _lesson_ids: dict[str, str] = field(default_factory=dict)
    _exercise_keys: dict[str, str] = field(default_factory=dict)
    _exercise_ids: dict[str, str] = field(default_factory=dict)
    # quiz question id -> the exercises holding it. One home for a bank's ids; crypto-futures reuses a
    # few ids across exercises, and those only ever resolve inside the attempt's own exercise.
    _variant_homes: dict[str, list[str]] = field(default_factory=dict)
    _official_exercises: dict[str, bool] = field(default_factory=dict)
    # `gen:<generator>` -> the course's declaration of it.
    _generator_uses: dict[str, GeneratorUse] = field(default_factory=dict)

    @property
    def slug(self) -> str:
        return self.manifest.course.id

    @property
    def languages(self) -> list[str]:
        """The course's reading languages, in its declared preference order."""
        return list(self.manifest.course.languages)

    @property
    def published(self) -> bool:
        return self.manifest.course.status is CourseStatus.PUBLISHED

    @property
    def has_figures(self) -> bool:
        """False for a test-only course: every figure step skips it and says "no figures"."""
        return bool(self.figures)

    def get_exercise_config(self, exercise_id: str) -> tuple[ExerciseType, BaseModel] | None:
        return self.exercise_configs.get(exercise_id)

    def attempt_config(self, ref: QuestionRef) -> tuple[ExerciseType, BaseModel] | None:
        """What generates and grades ONE attempt: the quiz question it showed, a case question's own quiz,
        or the exercise's config for a generated exercise."""
        config = self.exercise_configs.get(ref.exercise_id)
        if config is None:
            return None
        if ref.question_id is not None:
            if not isinstance(config[1], CaseConfig):
                return None
            try:
                return ExerciseType.QUIZ, config[1].question(ref.question_id).as_quiz()
            except KeyError:
                return None
        if ref.variant_id is not None:
            only = config[1].only(ref.variant_id) if isinstance(config[1], QuizConfig) else None
            return None if only is None else (ExerciseType.QUIZ, only)
        return config

    def is_withdrawn(self, ref: QuestionRef) -> bool:
        """True when the question a stored attempt showed is no longer in the course."""
        return self.attempt_config(ref) is None

    def withdrawn_note(self, locale: str) -> str:
        note = self.manifest.course.withdrawn_note
        if note is not None and locale in note.languages():
            return note.get(locale)
        return WITHDRAWN_NOTE_DEFAULT.get(locale, WITHDRAWN_NOTE_DEFAULT["es"])

    def locate(self, exercise_key: str, question_id: str | None, variant_id: str | None) -> QuestionRef:
        """Where a stored attempt's question is today. A quiz question follows its own id to whichever
        exercise a rebuild put it in; a case question and a generated exercise stay with their exercise."""
        exercise_id = self.exercise_id_for_key(exercise_key) or exercise_key
        if variant_id is None:
            return QuestionRef(exercise_id, question_id)
        homes = self._variant_homes.get(variant_id, [])
        if exercise_id not in homes and len(homes) == 1:
            exercise_id = homes[0]
        return QuestionRef(exercise_id, question_id, variant_id)

    def drawn_variant_id(self, exercise_id: str, seed: int) -> str | None:
        """The quiz question a seed draws, which the attempt then stores; None for any other kind."""
        config = self.exercise_configs.get(exercise_id)
        if config is None or not isinstance(config[1], QuizConfig):
            return None
        return QuizGenerator().variant(config[1], seed).id

    def generator_use(self, exercise_id: str) -> GeneratorUse | None:
        """The declaration of a generated exercise (`gen:<generator>`); None for any other."""
        return self._generator_uses.get(exercise_id)

    def generator_uses(self) -> list[GeneratorUse]:
        return list(self.manifest.course.practice_generators)

    def case_config(self, exercise_id: str) -> CaseConfig | None:
        config = self.exercise_configs.get(exercise_id)
        return config[1] if config is not None and isinstance(config[1], CaseConfig) else None

    def question_lesson_id(self, exercise_id: str, question_id: str | None) -> str | None:
        """The lesson a question counts under: a case question names its own, any other its exercise's."""
        case = self.case_config(exercise_id)
        if question_id is None or case is None:
            return self.exercise_lesson_id(exercise_id)
        try:
            return self.lesson_id_for_key(case.question(question_id).lesson)
        except KeyError:
            return None

    def table_row_id(self, exercise_id: str, question_id: str | None) -> str | None:
        """The row a question counts under in the «Por tema» tables: its lesson, or its generator's type."""
        if exercise_id in self._generator_uses:
            return exercise_id
        return self.question_lesson_id(exercise_id, question_id)

    def lesson_location(self, lesson_id: str) -> LessonLocation | None:
        return self._lessons.get(lesson_id)

    def _shown_question(self, ref: QuestionRef) -> QuizVariant | None:
        config = self.attempt_config(ref)
        if config is None or not isinstance(config[1], QuizConfig) or len(config[1].variants) != 1:
            return None
        return config[1].variants[0]

    def question_excerpt(self, ref: QuestionRef) -> SolutionText | None:
        """The cited text of the norm for the question an attempt showed, as `excerpts.json` holds it."""
        variant = self._shown_question(ref)
        if self.tech is not None and variant is not None:
            return tech_solution(self.tech, variant, self.manifest.course.languages[0])
        if self.excerpts is None or variant is None:
            return None
        case_key = self.exercise_key(ref.exercise_id) if ref.question_id is not None else None
        return self.excerpts.excerpt(question_key(variant.id, case_key))

    def question_link(self, ref: QuestionRef, locale: str) -> QuestionLink | None:
        """«Ver en la lección»: the question's lesson, at the anchor of what it cites when it cites."""
        lesson_id = self.question_lesson_id(ref.exercise_id, ref.question_id)
        if lesson_id is None or ref.exercise_id in self._generator_uses:
            return None
        variant = self._shown_question(ref)
        return self.citations.question_link(lesson_id, variant.citation if variant else None, locale)

    def lesson_questions(self, lesson_id: str) -> list[QuestionRef]:
        """Every quiz question of a lesson's exercises, in course order: what its practice draws from."""
        location = self._lessons.get(lesson_id)
        if location is None:
            return []
        return [
            QuestionRef(exercise.id, variant_id=variant.id, family=variant.family)
            for exercise in location.lesson.exercises
            if isinstance(config := self.exercise_configs.get(exercise.id, (None, None))[1], QuizConfig)
            for variant in config.variants
        ]

    def module_questions(self, module_id: str) -> list[QuestionRef]:
        """Every quiz question of a module's lessons, in course order: the «by module» practice."""
        found = self._modules.get(module_id)
        if found is None:
            return []
        return [question for lesson in found[1].lessons for question in self.lesson_questions(lesson.id)]

    def _quiz_variants(self) -> list[tuple[str, QuizVariant]]:
        return [
            (exercise.id, variant)
            for _, _, exercise in self.manifest.iter_exercises()
            if isinstance(config := self.exercise_configs.get(exercise.id, (None, None))[1], QuizConfig)
            for variant in config.variants
        ]

    def code_reading_questions(self) -> list[QuestionRef]:
        """Every quiz question that rests on a lesson snippet or is flagged `code_reading`, plus every
        question of a family where one is: «code reading» practice."""
        variants = self._quiz_variants()
        flagged = {v.family for _, v in variants if v.family and (v.snippet or v.code_reading)}
        return [
            QuestionRef(exercise_id, variant_id=variant.id, family=variant.family)
            for exercise_id, variant in variants
            if variant.snippet or variant.code_reading or variant.family in flagged
        ]

    def generated_family_lesson(self, use: GeneratorUse) -> str | None:
        """The lesson a generated family practises: its declaration, else its generator's citation."""
        named = use.lesson or cited_lesson(use.generator)
        if named is None:
            return None
        return named if named in self._lessons else self._lesson_ids.get(named)

    def generated_questions(
        self, lesson_ids: set[str] | None = None, code_reading_only: bool = False
    ) -> list[QuestionRef]:
        """One ref per generated family that practises one of `lesson_ids` (all when None); empty unless
        the course offers the `generators` preset."""
        course = self.manifest.course
        if "generators" not in course.practice_presets:
            return []
        return [
            QuestionRef(use.exercise_id, family=use.generator)
            for use in course.practice_generators
            if (not code_reading_only or use.code_reading)
            and (lesson_ids is None or self.generated_family_lesson(use) in lesson_ids)
        ]

    def generated_families(self, lesson_id: str, locale: str) -> list[dict[str, str]]:
        """The generated families that practise a lesson, for its page."""
        return [
            {"id": use.generator, "title": use.title.get(locale)}
            for use in self.manifest.course.practice_generators
            if "generators" in self.manifest.course.practice_presets
            and self.generated_family_lesson(use) == lesson_id
        ]

    def _practice_count(self, lesson_id: str) -> dict[str, int]:
        if not self.manifest.course.lesson_practice:
            return {}
        return {"practiceQuestions": len(self.lesson_questions(lesson_id))}

    def stat_units(self) -> list[StatUnit]:
        """Every unit progress counts, in course order. A case is not one: each of its questions is."""
        units: list[StatUnit] = []
        for module, lesson, exercise in self.manifest.iter_exercises():
            case = self.case_config(exercise.id)
            if case is None:
                units.append(StatUnit(exercise.id, None, lesson.id, module.id))
                continue
            for question in case.questions:
                lesson_id = self.lesson_id_for_key(question.lesson) or lesson.id
                location = self._lessons[lesson_id]
                units.append(StatUnit(exercise.id, question.id, lesson_id, location.module.id))
        return units

    def is_official(self, exercise_id: str) -> bool:
        return self._official_exercises.get(exercise_id, False)

    def scope_exercise_ids(self, level: str | None, target: str | None) -> list[str]:
        """Exercise ids in course order under a block, module or lesson (`level` None: the whole course)."""
        if level == "exercise":
            return [target] if target else []
        out: list[str] = []
        for block, module in self.manifest.iter_modules():
            for lesson in module.lessons:
                inside = {
                    None: True,
                    "block": block.id == target,
                    "module": module.id == target,
                    "lesson": lesson.id == target,
                }[level]
                if inside:
                    out.extend(exercise.id for exercise in lesson.exercises)
        return out

    def __post_init__(self) -> None:
        # Reading time is computed here — at load, once per (locale, lesson) — and never per request:
        # it is a pure function of the markdown, and the markdown only changes on restart.
        for locale, lessons in self.markdown.items():
            self.reading_seconds[locale] = {
                lesson_id: estimate_seconds(diagram.without_blocks(body))
                for lesson_id, body in lessons.items()
            }
        for locale, lessons in self.markdown.items():
            drawn = {
                lid: [diagram.rendered(d) for d in diagram.diagrams_in(lid, body)]
                for lid, body in lessons.items()
            }
            self.diagrams[locale] = {lid: found for lid, found in drawn.items() if found}
        for use in self.manifest.course.practice_generators:
            # A generated exercise is its own key and id: no manifest lesson holds it.
            self._exercise_keys[use.exercise_id] = use.exercise_id
            self._exercise_ids[use.exercise_id] = use.exercise_id
            self._generator_uses[use.exercise_id] = use
        for block, module in self.manifest.iter_modules():
            self._modules[module.id] = (block, module)
            self._module_keys[module.id] = module.key
            self._module_ids[module.key] = module.id
            for lesson in module.lessons:
                self._lessons[lesson.id] = LessonLocation(block, module, lesson)
                self._lesson_keys[lesson.id] = lesson.key
                self._lesson_ids[lesson.key] = lesson.id
                for exercise in lesson.exercises:
                    self._exercises[exercise.id] = (block, module)
                    self._exercise_lessons[exercise.id] = lesson.id
                    self._exercise_keys[exercise.id] = exercise.key
                    self._exercise_ids[exercise.key] = exercise.id
                    if exercise.official:
                        self._official_exercises[exercise.id] = True
                    config = self.exercise_configs.get(exercise.id)
                    # An official set numbers its questions by position, so its ids are not identities.
                    if config is not None and isinstance(config[1], QuizConfig) and not exercise.official:
                        for variant in config[1].variants:
                            self._variant_homes.setdefault(variant.id, []).append(exercise.id)

    def served_markdown(self, locale: str, lesson_id: str) -> str:
        """The lesson text as served: each diagram block becomes a `::diagram{id}` leaf."""
        body = self.markdown[locale][lesson_id]
        return diagram.with_placeholders(lesson_id, body) if lesson_id in self.diagrams[locale] else body

    # --- id <-> key boundary ---
    def module_key(self, module_id: str) -> str:
        return self._module_keys[module_id]

    def lesson_key(self, lesson_id: str) -> str:
        return self._lesson_keys[lesson_id]

    def exercise_key(self, exercise_id: str) -> str:
        return self._exercise_keys[exercise_id]

    def module_id_for_key(self, key: str) -> str | None:
        """None for a key the manifest no longer carries (deactivated content, historical rows)."""
        return self._module_ids.get(key)

    def lesson_id_for_key(self, key: str) -> str | None:
        return self._lesson_ids.get(key)

    def exercise_id_for_key(self, key: str) -> str | None:
        return self._exercise_ids.get(key)

    # --- lookups ---
    def module_lesson_ids(self, module_id: str) -> list[str]:
        _, module = self._modules[module_id]
        return [lesson.id for lesson in module.lessons]

    def exercise_location(self, exercise_id: str) -> tuple[str, str] | None:
        """(block_id, module_id) for an exercise, or None if unknown."""
        found = self._exercises.get(exercise_id)
        return (found[0].id, found[1].id) if found else None

    def exercise_lesson_id(self, exercise_id: str) -> str | None:
        """The lesson an exercise is embedded in — what a link back to it has to address."""
        return self._exercise_lessons.get(exercise_id)

    def module_block(self, module_id: str) -> str | None:
        found = self._modules.get(module_id)
        return found[0].id if found else None

    def block_title(self, block_id: str, locale: str) -> str | None:
        for block in self.manifest.blocks:
            if block.id == block_id:
                return block.title.get(locale)
        return None

    def unmet_prereqs(self, module_id: str, completed_lesson_ids: set[str]) -> list[str]:
        """Assumed modules the learner has not touched (no completed lesson). Advisory only."""
        _, module = self._modules[module_id]
        unmet: list[str] = []
        for dep in module.assumes:
            dep_lessons = set(self.module_lesson_ids(dep))
            if not (dep_lessons & completed_lesson_ids):
                unmet.append(dep)
        return unmet

    def lesson_reading_seconds(self, lesson_id: str, locale: str) -> int:
        """Reading time for one lesson. The ONE number every surface sums; never re-estimated."""
        return self.reading_seconds.get(locale, {}).get(lesson_id, 0)

    def module_title(self, module_id: str, locale: str) -> str | None:
        found = self._modules.get(module_id)
        return found[1].title.get(locale) if found else None

    # --- serialization for the API ---
    def _exercise_dict(self, ex: ManifestExercise) -> dict[str, str]:
        return {"id": ex.id, "type": ex.type.value}

    def module_exercise_ids(self, module_id: str) -> list[str]:
        _, module = self._modules[module_id]
        return [ex.id for lesson in module.lessons for ex in lesson.exercises]

    def playable_module_exercises(self, module_id: str) -> list[str]:
        """Exercise ids in this module with a loaded, playable generator config — the exam-samplable set."""
        return [eid for eid in self.module_exercise_ids(module_id) if eid in self.exercise_configs]

    @property
    def theory_only(self) -> bool:
        return not (
            self.manifest.iter_exercises() or self.manifest.exams or self.manifest.course.practice_generators
        )

    def course_meta(self, locale: str) -> dict[str, object]:
        """Root course identity for the course-page header (localized)."""
        course = self.manifest.course
        return {
            "id": course.id,
            "title": course.title.get(locale),
            "subtitle": course.subtitle.get(locale),
            "description": course.description.get(locale),
            "lessonNoun": course.lesson_noun.get(locale) if course.lesson_noun else None,
            # Sent only when set, so a course without it serves exactly what it did before.
            **({"lessonPractice": True} if course.lesson_practice else {}),
            **({"optionLabels": course.option_labels} if course.option_labels else {}),
            **({"pdfExercises": False} if not course.pdf_exercises else {}),
            **({"practiceScheduler": course.practice_scheduler} if course.practice_scheduler else {}),
            **({"practicePresets": course.practice_presets} if course.practice_presets else {}),
            **({"examHistory": True} if self.exam_history else {}),
            # A course with nothing to practise drops these defaults once it declares exercises or exams.
            **({"theoryOnly": True} if self.theory_only else {}),
            **(
                {
                    "psicotecnicos": [
                        {
                            "generator": use.generator,
                            "exerciseId": use.exercise_id,
                            "title": use.title.get(locale),
                        }
                        for use in course.practice_generators
                    ]
                }
                if course.practice_generators
                else {}
            ),
        }

    def course_tree(
        self,
        locale: str,
        completed_lesson_ids: set[str],
        passed_exercise_ids: set[str] | None = None,
    ) -> list[dict[str, object]]:
        passed = passed_exercise_ids or set()
        blocks: list[dict[str, object]] = []
        for b_index, block in enumerate(self.manifest.blocks, start=1):
            modules: list[dict[str, object]] = []
            for m_index, module in enumerate(block.modules, start=1):
                lessons = [
                    {
                        "id": lesson.id,
                        "order": l_index,
                        "title": lesson.title.get(locale),
                        # Carried in the tree, not fetched per reference: the reader hovers a `m19-l2`
                        # in prose and the card has to be there in the same frame. 44 summaries is a
                        # few kilobytes on a payload that already lists every lesson and exercise.
                        "summary": lesson.summary.get(locale),
                        "completed": lesson.id in completed_lesson_ids,
                        "readingSeconds": self.lesson_reading_seconds(lesson.id, locale),
                        "exercises": [self._exercise_dict(ex) for ex in lesson.exercises],
                        **self._practice_count(lesson.id),
                    }
                    for l_index, lesson in enumerate(module.lessons, start=1)
                ]
                total = len(lessons)
                done = sum(1 for lesson in lessons if lesson["completed"])
                exercise_ids = self.module_exercise_ids(module.id)
                modules.append(
                    {
                        "id": module.id,
                        "order": m_index,
                        "title": module.title.get(locale),
                        "summary": module.summary.get(locale),
                        "assumes": module.assumes,
                        "unmetPrereqs": self.unmet_prereqs(module.id, completed_lesson_ids),
                        "hasContent": total > 0,
                        "lessonsTotal": total,
                        "lessonsCompleted": done,
                        # Reading (completion) and mastery (exercises passed) are separate signals.
                        "exercisesTotal": len(exercise_ids),
                        "exercisesPassed": sum(1 for eid in exercise_ids if eid in passed),
                        "lessons": lessons,
                    }
                )
            blocks.append(
                {"id": block.id, "order": b_index, "title": block.title.get(locale), "modules": modules}
            )
        return blocks

    def _export_blocks(
        self,
        localized: Callable[[LocalizedText], object],
        prose: Callable[[str], object],
        extra: Callable[[str], dict[str, object]] = lambda _lesson_id: {},
        scope: ExportScope | None = None,
    ) -> list[dict[str, object]]:
        """The export tree, with how to render a localized field left to the caller.

        One walk serves both the single-locale and bilingual exports, so they cannot carry different
        modules. A scope keeps only its module (or its one lesson) and the block around it.
        """
        blocks: list[dict[str, object]] = []
        for block in self.manifest.blocks:
            modules = [
                {
                    "id": module.id,
                    "title": localized(module.title),
                    "summary": localized(module.summary),
                    "lessons": [
                        {
                            "id": lesson.id,
                            "title": localized(lesson.title),
                            "summary": localized(lesson.summary),
                            "markdown": prose(lesson.id),
                            **extra(lesson.id),
                        }
                        for lesson in module.lessons
                        if scope is None or scope.includes(module.id, lesson.id)
                    ],
                }
                for module in block.modules
                if scope is None or module.id == scope.module_id
            ]
            if modules or scope is None:
                blocks.append({"id": block.id, "title": localized(block.title), "modules": modules})
        return blocks

    def _diagram_payload(self, locale: str, lesson_id: str) -> dict[str, object]:
        found = self.diagrams[locale].get(lesson_id)
        return {"diagrams": found} if found else {}

    def _all_locales_diagram_payload(self, languages: list[str], lesson_id: str) -> dict[str, object]:
        found = {loc: self.diagrams[loc][lesson_id] for loc in languages if lesson_id in self.diagrams[loc]}
        return {"diagrams": found} if found else {}

    def export_scope(self, scope_id: str) -> ExportScope | None:
        """The module or lesson a scoped export names, or None when the course has neither."""
        if scope_id in self._modules:
            return ExportScope("module", scope_id, scope_id)
        location = self._lessons.get(scope_id)
        return ExportScope("lesson", scope_id, location.module.id) if location else None

    def course_export(self, locale: str, scope: ExportScope | None = None) -> dict[str, object]:
        """The course (or one scope of it) as structured theory in ONE language, prose only."""
        return {
            "locale": locale,
            "blocks": self._export_blocks(
                lambda text: text.get(locale),
                lambda lesson_id: _theory_only(self.served_markdown(locale, lesson_id)),
                # A course that keeps its norms prints each «Normativa» norm with its title and date.
                lambda lesson_id: {
                    **(
                        {"normativa": self.citations.normativa_payload(lesson_id, locale)}
                        if self.citations.links
                        else {}
                    ),
                    **self._diagram_payload(locale, lesson_id),
                },
                scope,
            ),
            "glossary": self.glossary_entries(locale),
        }

    def course_export_all(self, scope: ExportScope | None = None) -> dict[str, object]:
        """The same document in EVERY language the course declares, each field as `{locale: …}`.

        Discriminated by the key: this carries `locales`, the single-locale document carries `locale`.
        """
        languages = self.languages
        return {
            "locales": languages,
            "blocks": self._export_blocks(
                lambda text: {loc: text.get(loc) for loc in languages},
                lambda lesson_id: {
                    loc: _theory_only(self.served_markdown(loc, lesson_id)) for loc in languages
                },
                lambda lesson_id: self._all_locales_diagram_payload(languages, lesson_id),
                scope,
            ),
            "glossary": {loc: self.glossary_entries(loc) for loc in languages},
        }

    def exam_history_payload(self, locale: str) -> dict[str, object] | None:
        """The exam-history table: one row per tema, its lesson's title, the questions per exam."""
        history = self.exam_history
        if history is None:
            return None
        titles = {lesson.id: lesson.title.get(locale) for _, lesson in self.manifest.iter_lessons()}
        counted = [exam.id for exam in history.exams if exam.counted]

        def counted_total(counts: dict[str, int]) -> int:
            return sum(counts[exam_id] for exam_id in counted)

        return {
            "subtitle": history.subtitle.get(locale),
            "note": history.note.get(locale),
            "countedLabel": history.countedLabel,
            "exams": [
                {
                    "id": e.id,
                    "label": e.label,
                    "short": e.short,
                    "questions": e.questions,
                    "counted": e.counted,
                }
                for e in history.exams
            ],
            "themes": [
                {
                    "lessonId": theme.lesson,
                    "tema": theme.tema,
                    "title": titles[theme.lesson],
                    "counts": theme.counts,
                    "countedTotal": counted_total(theme.counts),
                }
                for theme in history.themes
            ],
            "unlinked": [
                {"label": row.label, "counts": row.counts, "countedTotal": counted_total(row.counts)}
                for row in history.unlinked
            ],
            "outOfProgramme": history.outOfProgramme,
        }

    def _official_variants(self, exercise_id: str) -> dict[str, QuizVariant]:
        config = self.exercise_configs.get(exercise_id, (None, None))[1]
        if not isinstance(config, QuizConfig):
            return {}
        return {variant.id: variant for variant in config.variants}

    def exam_history_questions(self, exam_id: str, lesson_id: str, locale: str) -> dict[str, object] | None:
        """The questions one exam asked on one tema, with their keys, and the ones the course withholds."""
        history = self.exam_history
        exam = next((e for e in history.exams if e.id == exam_id), None) if history else None
        theme = next((t for t in history.themes if t.lesson == lesson_id), None) if history else None
        if exam is None or theme is None:
            return None
        variants = self._official_variants(exam.exercise)
        listed = theme.questions.get(exam.id, [])
        titles = {lesson.id: lesson.title.get(locale) for _, lesson in self.manifest.iter_lessons()}
        return {
            "exam": {"id": exam.id, "label": exam.label},
            "lessonId": theme.lesson,
            "tema": theme.tema,
            "title": titles[theme.lesson],
            "questions": [
                _official_question(q.n, q.part, variants[q.variant], locale)
                for q in listed
                if q.shown and q.variant
            ],
            "withheld": [{"n": q.n, "status": q.status} for q in listed if not q.shown],
        }

    # --- glossary ---
    def _lesson_title(self, lesson_id: str | None, locale: str) -> str | None:
        loc = self._lessons.get(lesson_id) if lesson_id else None
        return loc.lesson.title.get(locale) if loc else None

    def _glossary_entry(self, term: GlossaryTerm, locale: str) -> dict[str, object]:
        # glossary.yaml stores lesson KEYS (permanent); every surface gets the display id.
        origin_id = self.lesson_id_for_key(term.origin) if term.origin else None
        entry: dict[str, object] = {
            "id": term.id,
            "term": term.term(locale),
            "origin": origin_id,
            "originTitle": self._lesson_title(origin_id, locale),
        }
        # The annotator's inputs, carried on the entry so both surfaces read one description of what
        # may be linked. Absent keys mean "the default", which the annotator derives.
        if not term.links(locale):
            entry["link"] = False
        if term.match is not None and term.match.get(locale) is not None:
            entry["match"] = term.match.get(locale)
        if term.excluded_lessons(locale):
            entry["linkExcept"] = [self.lesson_id_for_key(key) for key in term.excluded_lessons(locale)]
        if term.alias_of is not None:
            target = next(t for t in self.glossary.terms if t.id == term.alias_of)
            entry["aliasOf"] = {"id": target.id, "term": target.term(locale)}
        if term.definition is not None:
            entry["definition"] = term.definition.get(locale)
        if term.senses:
            entry["senses"] = [
                {
                    "origin": self.lesson_id_for_key(sense.origin),
                    "originTitle": self._lesson_title(self.lesson_id_for_key(sense.origin), locale),
                    "definition": sense.definition.get(locale),
                }
                for sense in term.senses
            ]
        return entry

    def glossary_entries(self, locale: str) -> list[dict[str, object]]:
        """Every entry, alphabetical in `locale`. Aliases render in place, pointing at the canonical."""
        return [self._glossary_entry(t, locale) for t in self.glossary.sorted_terms(locale)]

    def lesson_detail(
        self, lesson_id: str, locale: str, completed_lesson_ids: set[str]
    ) -> dict[str, object] | None:
        loc = self._lessons.get(lesson_id)
        if loc is None:
            return None
        return {
            "id": loc.lesson.id,
            "title": loc.lesson.title.get(locale),
            "moduleId": loc.module.id,
            "moduleTitle": loc.module.title.get(locale),
            "blockId": loc.block.id,
            "markdown": self.served_markdown(locale, lesson_id),
            **self._diagram_payload(locale, lesson_id),
            # The citations the web links, by their exact text; empty in a course without normativa.yaml.
            "citations": self.citations.lesson_payload(lesson_id, locale),
            "completed": lesson_id in completed_lesson_ids,
            "readingSeconds": self.lesson_reading_seconds(lesson_id, locale),
            "exercises": [self._exercise_dict(ex) for ex in loc.lesson.exercises],
            **self._practice_count(lesson_id),
            **(
                {"generatedFamilies": families}
                if (families := self.generated_families(lesson_id, locale))
                else {}
            ),
        }

    def module_detail(
        self, module_id: str, locale: str, completed_lesson_ids: set[str]
    ) -> dict[str, object] | None:
        found = self._modules.get(module_id)
        if found is None:
            return None
        _, module = found
        return {
            "id": module.id,
            "title": module.title.get(locale),
            "summary": module.summary.get(locale),
            "assumes": [{"id": dep, "title": self.module_title(dep, locale)} for dep in module.assumes],
            "unmetPrereqs": [
                {"id": dep, "title": self.module_title(dep, locale)}
                for dep in self.unmet_prereqs(module_id, completed_lesson_ids)
            ],
            "lessons": [
                {
                    "id": lesson.id,
                    "order": index,
                    "title": lesson.title.get(locale),
                    "completed": lesson.id in completed_lesson_ids,
                    "readingSeconds": self.lesson_reading_seconds(lesson.id, locale),
                    **self._practice_count(lesson.id),
                }
                for index, lesson in enumerate(module.lessons, start=1)
            ],
        }


def _lesson_path(content_dir: Path, locale: str, lesson_id: str) -> Path:
    return content_dir / locale / "lessons" / f"{lesson_id}.md"


def _load_exercise_configs(
    content_dir: Path, manifest: Manifest
) -> dict[str, tuple[ExerciseType, BaseModel]]:
    configs: dict[str, tuple[ExerciseType, BaseModel]] = {}
    for _, _, exercise in manifest.iter_exercises():
        path = content_dir / "exercises" / f"{exercise.id}.yaml"
        if not path.exists():
            # Declared but not yet authored — the exercise simply isn't playable yet.
            logger.info("no config for exercise %s; not playable yet", exercise.id)
            continue
        if not has_generator(exercise.type):
            logger.info("no generator for %s (%s); skipping", exercise.id, exercise.type.value)
            continue
        raw = read_yaml(path)
        if not isinstance(raw, dict):
            raise ContentError(f"exercise config {path} is not a mapping")
        declared = raw.get("type")
        if declared != exercise.type.value:
            raise ContentError(
                f"exercise {exercise.id!r}: manifest type {exercise.type.value!r} != config {declared!r}"
            )
        try:
            parsed = get_generator(exercise.type).parse_config(raw)
        except ValidationError as exc:
            raise ContentError(f"invalid config for exercise {exercise.id!r}: {exc}") from exc
        configs[exercise.id] = (exercise.type, parsed)
    return configs


def _load_generated_exercises(manifest: Manifest) -> dict[str, tuple[ExerciseType, BaseModel]]:
    """One generated exercise per declared generator; a generator that fails its property tests stops the "
    "load."""
    configs: dict[str, tuple[ExerciseType, BaseModel]] = {}
    for use in manifest.course.practice_generators:
        try:
            config = PsicotecnicoConfig(
                type="psicotecnico", generator=use.generator, difficulty=use.difficulty
            )
        except (ValidationError, GeneratorLoadError) as exc:
            raise ContentError(f"generator {use.generator!r} does not load: {exc}") from exc
        configs[generated_exercise_id(use.generator)] = (ExerciseType.PSICOTECNICO, config)
    return configs


def _load_glyph(content_dir: Path, glyph: str | None) -> str | None:
    if glyph is None:
        return None
    path = content_dir / "identity" / f"{glyph}.svg"
    if not path.exists():
        raise ContentError(f"course glyph {glyph!r} not found: {path}")
    return path.read_text(encoding="utf-8")


def load_registry(content_dir: Path, *, check_excerpts: bool = True) -> CourseRegistry:
    """One course, from its own directory `content/<slug>/`; `check_excerpts` off only for the build
    step that writes `excerpts.json`."""
    manifest_path = content_dir / "course.yaml"
    if not manifest_path.exists():
        raise ContentError(f"manifest not found: {manifest_path}")
    manifest = parse_manifest(manifest_path)
    if manifest.course.id != content_dir.name:
        raise ContentError(f"course id {manifest.course.id!r} must match its directory {content_dir.name!r}")
    languages = list(manifest.course.languages)
    for locale in set(LOCALES) - set(languages):
        if (content_dir / locale).exists():
            raise ContentError(f"{content_dir / locale} exists but the course does not declare {locale!r}")

    markdown: dict[str, dict[str, str]] = {locale: {} for locale in languages}
    for _, lesson in manifest.iter_lessons():
        for locale in languages:
            path = _lesson_path(content_dir, locale, lesson.id)
            if not path.exists():
                raise ContentError(f"missing {locale} lesson file for {lesson.id!r}: {path}")
            body = path.read_text(encoding="utf-8").strip()
            if not body:
                raise ContentError(f"empty {locale} lesson file for {lesson.id!r}: {path}")
            markdown[locale][lesson.id] = body

    glyph_svg = _load_glyph(content_dir, manifest.course.glyph)
    exercise_configs = _load_exercise_configs(content_dir, manifest)
    exercise_configs.update(_load_generated_exercises(manifest))
    tech = TechSourceIndex.load(content_dir)
    _check_tech_content(manifest, markdown, exercise_configs, tech)
    _check_case_lessons(manifest, exercise_configs)
    figures = load_figures(content_dir)
    _check_figure_files(content_dir, figures)

    # Glossary origins/exclusions are lesson KEYS; glossary ids must be free of ids AND keys.
    lesson_keys = {lesson.key for _, lesson in manifest.iter_lessons()}
    taken_ids = (
        {manifest.course.id}
        | {b.id for b in manifest.blocks}
        | manifest.module_ids()
        | {m.key for _, m in manifest.iter_modules()}
        | {lesson.id for _, lesson in manifest.iter_lessons()}
        | lesson_keys
        | {ex.id for _, _, ex in manifest.iter_exercises()}
        | {ex.key for _, _, ex in manifest.iter_exercises()}
        | set(figures)
        | {spec.key for spec in figures.values()}
    )
    glossary = load_glossary(content_dir, lesson_keys, taken_ids)
    try:
        exam_history = load_exam_history(content_dir, {lesson.id for _, lesson in manifest.iter_lessons()})
    except ValueError as exc:
        raise ContentError(str(exc)) from exc
    _check_languages(manifest, exercise_configs, figures, glossary)
    _check_glossary_never_coins(glossary, markdown)
    _check_summaries_never_coin(manifest, glossary, markdown)

    try:
        citations = CourseCitations.build(content_dir, manifest.course.id, markdown)
    except ValueError as exc:
        raise ContentError(str(exc)) from exc
    citation_problems = citations.problems(_cited_questions(manifest, exercise_configs), languages[0])
    if citation_problems:
        raise ContentError("citation cross-references that do not hold: " + "; ".join(citation_problems))

    excerpts = (
        _load_excerpts(content_dir, manifest, exercise_configs)
        if citations.links and check_excerpts
        else None
    )

    registry = CourseRegistry(
        manifest=manifest,
        markdown=markdown,
        exercise_configs=exercise_configs,
        figures=figures,
        glossary=glossary,
        exam_history=exam_history,
        citations=citations,
        excerpts=excerpts,
        tech=tech,
        source_root=content_dir / "sources" if citations.links else None,
        glyph_svg=glyph_svg,
    )
    history_problems = _exam_history_problems(registry)
    if history_problems:
        raise ContentError("exam history the exercises cannot back: " + "; ".join(history_problems))
    exam_problems = check_presets(registry)
    if exam_problems:
        raise ContentError("exam presets the course cannot supply: " + "; ".join(exam_problems))
    return registry


def _official_question(number: int, part: str | None, variant: QuizVariant, locale: str) -> dict[str, object]:
    return {
        "n": number,
        "part": part,
        "prompt": variant.prompt.get(locale),
        "options": [{"id": o.id, "text": o.text.get(locale), "correct": o.correct} for o in variant.options],
        "note": variant.explanation.get(locale) if variant.explanation else None,
    }


def _exam_history_problems(registry: CourseRegistry) -> list[str]:
    history = registry.exam_history
    if history is None:
        return []
    problems: list[str] = []
    for exam in history.exams:
        variants = registry._official_variants(exam.exercise)
        for theme in history.themes:
            problems += [
                f"{exam.id} question {q.n} ({theme.tema}) has no variant {q.variant} in {exam.exercise}"
                for q in theme.questions.get(exam.id, [])
                if q.shown and q.variant not in variants
            ]
    return problems


def _check_tech_content(
    manifest: Manifest,
    markdown: dict[str, dict[str, str]],
    exercise_configs: dict[str, tuple[ExerciseType, BaseModel]],
    tech: TechSourceIndex | None,
) -> None:
    """Judgement callouts that are malformed, and extracts or snippets a technical course may not carry."""
    problems = [
        problem
        for lessons in markdown.values()
        for lesson_id, body in lessons.items()
        for problem in [*judgement_problems(lesson_id, body, tech), *diagram.problems_in(lesson_id, body)]
    ]
    problems += diagram.locale_problems(markdown)
    if tech is not None:
        problems += question_problems(tech, exercise_configs)
    if problems:
        raise ContentError("; ".join(problems))


def _load_excerpts(
    content_dir: Path, manifest: Manifest, exercise_configs: dict[str, tuple[ExerciseType, BaseModel]]
) -> ExcerptStore:
    """F3: every question of a course with norms has an excerpt or a «no excerpt» reason, built for its
    current citation."""
    store = ExcerptStore.load(content_dir)
    if store is None:
        raise ContentError(f"{content_dir / EXCERPTS_FILE} is missing: run scripts/extract_excerpts.py")
    problems = store.problems(solved_questions(manifest, exercise_configs, manifest.course.languages[0]))
    if problems:
        raise ContentError(
            f"{content_dir / EXCERPTS_FILE} is stale (run scripts/extract_excerpts.py): "
            + "; ".join(problems[:20])
        )
    return store


def _cited_questions(
    manifest: Manifest, exercise_configs: dict[str, tuple[ExerciseType, BaseModel]]
) -> list[CitedQuestion]:
    """Every question that carries a citation, with the lesson (display id) that must cite it too."""
    lesson_ids = {lesson.key: lesson.id for _, lesson in manifest.iter_lessons()}
    found: list[CitedQuestion] = []
    for _module, lesson, exercise in manifest.iter_exercises():
        if exercise.official:
            continue
        config = exercise_configs.get(exercise.id)
        if config is None:
            continue
        if isinstance(config[1], QuizConfig):
            found += [
                CitedQuestion(f"{exercise.id}/{v.id}", lesson.id, v.citation)
                for v in config[1].variants
                if v.citation
            ]
        elif isinstance(config[1], CaseConfig):
            found += [
                CitedQuestion(f"{exercise.id}/{q.id}", lesson_ids.get(q.lesson, q.lesson), q.citation)
                for q in config[1].questions
                if q.citation
            ]
    return found


def _check_case_lessons(
    manifest: Manifest, exercise_configs: dict[str, tuple[ExerciseType, BaseModel]]
) -> None:
    """Every case question names a lesson of this course (by key): that is where it counts and links."""
    lesson_keys = {lesson.key for _, lesson in manifest.iter_lessons()}
    unknown = [
        f"{exercise_id}/{question.id} -> {question.lesson!r}"
        for exercise_id, (_, config) in exercise_configs.items()
        if isinstance(config, CaseConfig)
        for question in config.questions
        if question.lesson not in lesson_keys
    ]
    if unknown:
        raise ContentError("case questions naming a lesson the course does not have: " + ", ".join(unknown))


def _check_figure_files(content_dir: Path, figures: dict[str, FigureSpec]) -> None:
    """A course without figures carries none of the files that only make sense with them."""
    if figures:
        return
    stray = [name for name in ("figure-coupling.yaml", "figures.tsv") if (content_dir / name).exists()]
    if stray:
        raise ContentError(f"{content_dir.name} has no figures but carries {', '.join(stray)}")


def _check_languages(
    manifest: Manifest,
    exercise_configs: dict[str, tuple[ExerciseType, BaseModel]],
    figures: dict[str, FigureSpec],
    glossary: Glossary,
) -> None:
    """Every localized text carries exactly the course's languages: no gap, no stray translation."""
    languages: set[str] = set(manifest.course.languages)
    offences = [f"manifest: {where}" for where in missing_languages(manifest, languages)]
    for exercise_id, (_, config) in exercise_configs.items():
        offences += [f"exercise {exercise_id}: {where}" for where in missing_languages(config, languages)]
    for figure_id, spec in figures.items():
        offences += [f"figure {figure_id}: {where}" for where in missing_languages(spec, languages)]
    for term in glossary.terms:
        if term.languages() != languages:
            offences.append(f"glossary {term.id}: term has {sorted(term.languages())}")
        offences += [f"glossary {term.id}: {where}" for where in missing_languages(term, languages)]
    if offences:
        raise ContentError(
            f"course {manifest.course.id!r} declares {sorted(languages)}, but: " + "; ".join(offences)
        )


def _check_summaries_never_coin(
    manifest: Manifest, glossary: Glossary, markdown: dict[str, dict[str, str]]
) -> None:
    """A lesson's summary may not use a glossary term its own lesson never uses.

    The glossary's rule keeps the course from coining vocabulary across the whole book; this is the
    same promise per lesson. A summary is the first thing a reader sees about a lesson — in the app it
    is what a tapped reference shows — so a term that appears there and nowhere in the prose below
    promises a definition the lesson never delivers.

    The two sides are matched asymmetrically, on purpose. Detection in the SUMMARY is on word
    boundaries, because a substring hit there ("range" inside "arrange") would fail a summary that is
    perfectly fine. Presence in the PROSE is a plain substring, so an inflection answers for its stem
    ("liquidations" for "liquidation") — the same laxness `_check_glossary_never_coins` already has,
    and in the direction where a false hit costs nothing.
    """
    offences: list[str] = []
    for locale in markdown:
        terms = [(term.id, " ".join(term.term(locale).split()).split(" (")[0]) for term in glossary.terms]
        for _module, lesson in manifest.iter_lessons():
            summary = " ".join(lesson.summary.get(locale).split())
            prose = " ".join(markdown[locale][lesson.id].split()).casefold()
            for term_id, needle in terms:
                if not re.search(rf"(?<!\w){re.escape(needle)}(?!\w)", summary, re.IGNORECASE):
                    continue
                if needle.casefold() not in prose:
                    offences.append(f"{lesson.id} ({locale}) uses {needle!r} ({term_id})")
    if offences:
        raise ContentError(
            "lesson summaries that use a glossary term their own lesson never uses "
            "(a summary never coins either): " + ", ".join(offences)
        )


def _check_glossary_never_coins(glossary: Glossary, markdown: dict[str, dict[str, str]]) -> None:
    """Every term must actually appear in the prose of its own locale — the glossary never coins.

    Prose is hard-wrapped, so a multi-word term is routinely split across lines; match against
    whitespace-flattened text or every such term reads as absent.
    """
    flattened = {
        locale: " ".join(" ".join(body.split()) for body in lessons.values()).casefold()
        for locale, lessons in markdown.items()
    }
    missing: list[str] = []
    for term in glossary.terms:
        for locale in markdown:
            needle = " ".join(term.term(locale).split()).casefold()
            # Parenthetical glosses in the term itself ("open interest (OI)") are display sugar;
            # match on the head, which is what the prose actually writes.
            needle = needle.split(" (")[0]
            if needle not in flattened[locale]:
                missing.append(f"{term.id} ({locale}: {needle!r})")
    if missing:
        raise ContentError(
            "glossary terms that never appear in that locale's prose (the glossary never coins): "
            + ", ".join(missing)
        )


@dataclass(frozen=True)
class Catalog:
    """Every course under `content/`, by slug. Drafts are loaded (so they are verified) but never served."""

    courses: dict[str, CourseRegistry]

    def get(self, slug: str) -> CourseRegistry | None:
        return self.courses.get(slug)

    def published(self) -> list[CourseRegistry]:
        return [course for course in self.courses.values() if course.published]

    def published_slugs(self) -> set[str]:
        return {course.slug for course in self.published()}


def course_dirs(content_root: Path) -> list[Path]:
    return sorted(path.parent for path in content_root.glob("*/course.yaml"))


def load_catalog(content_root: Path) -> Catalog:
    """Load and validate every course; a course that does not validate fails startup, named."""
    courses: dict[str, CourseRegistry] = {}
    for course_dir in course_dirs(content_root):
        try:
            registry = load_registry(course_dir)
        except (ContentError, ValidationError, ValueError) as exc:
            raise ContentError(f"course {course_dir.name!r} does not validate: {exc}") from exc
        courses[registry.slug] = registry
    if not courses:
        raise ContentError(f"no course found under {content_root}")
    return Catalog(courses=courses)
