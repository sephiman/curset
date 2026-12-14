# SPDX-License-Identifier: AGPL-3.0-only
"""`exam-history.yaml`: how many questions of each official exam fell on each tema."""

from __future__ import annotations

import datetime
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict, model_validator

from tradeschool.content.text import LocalizedText
from tradeschool.content.yaml_file import read_yaml

FILE_NAME = "exam-history.yaml"
#: The ledger states whose questions sit in the official exercise; the others are withheld from it.
SHOWN_STATUSES = ("vigente", "vigente-con-nota")


class HistoryExam(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    id: str
    label: str
    #: The column header.
    short: str
    #: Absent when the questionnaire does not print its date.
    date: datetime.date | None = None
    questions: int
    counted: bool
    #: The «Exámenes oficiales» exercise holding this exam's questions.
    exercise: str


class HistoryQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    n: int
    status: str
    #: The variant of the exam's exercise; None for a question the course withholds.
    variant: str | None = None
    #: The questionnaire's part («Supuesto I»), for a number that restarts in each part.
    part: str | None = None

    @model_validator(mode="after")
    def _shown_has_a_variant(self) -> Self:
        if self.shown and self.variant is None:
            raise ValueError(f"{FILE_NAME}: question {self.n} is shown and names no variant")
        return self

    @property
    def shown(self) -> bool:
        return self.status in SHOWN_STATUSES


class HistoryTheme(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    lesson: str
    tema: str
    counts: dict[str, int]
    questions: dict[str, list[HistoryQuestion]] = {}


class HistoryUnlinked(BaseModel):
    """A row of questions that belong to no lesson (psicotécnicos): counted, never opened."""

    model_config = ConfigDict(extra="forbid", frozen=True)
    label: str
    counts: dict[str, int]


class ExamHistory(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    subtitle: LocalizedText
    note: LocalizedText
    #: The years the total column adds, as the header prints them.
    countedLabel: str
    exams: list[HistoryExam]
    themes: list[HistoryTheme]
    outOfProgramme: dict[str, int]
    unlinked: list[HistoryUnlinked] = []

    @model_validator(mode="after")
    def _counts_add_up(self) -> Self:
        exam_ids = {exam.id for exam in self.exams}
        counted_rows: list[tuple[str, dict[str, int]]] = [
            ("outOfProgramme", self.outOfProgramme),
            *((theme.tema, theme.counts) for theme in self.themes),
            *((row.label, row.counts) for row in self.unlinked),
        ]
        for where, counts in counted_rows:
            if set(counts) != exam_ids:
                raise ValueError(f"{FILE_NAME}: {where} must count exactly the exams {sorted(exam_ids)}")
        for theme in self.themes:
            for exam_id, count in theme.counts.items():
                if len(theme.questions.get(exam_id, [])) != count:
                    raise ValueError(
                        f"{FILE_NAME}: {theme.tema} lists the wrong number of {exam_id} questions"
                    )
        for exam in self.exams:
            total = (
                self.outOfProgramme[exam.id]
                + sum(t.counts[exam.id] for t in self.themes)
                + sum(u.counts[exam.id] for u in self.unlinked)
            )
            if total != exam.questions:
                raise ValueError(
                    f"{FILE_NAME}: {exam.id} counts {total} questions, the exam has {exam.questions}"
                )
        return self


def load_exam_history(content_dir: Path, lesson_ids: set[str]) -> ExamHistory | None:
    path = content_dir / FILE_NAME
    if not path.exists():
        return None
    history = ExamHistory.model_validate(read_yaml(path))
    unknown = sorted({t.lesson for t in history.themes} - lesson_ids)
    if unknown:
        raise ValueError(f"{FILE_NAME}: lessons the course does not have: {unknown}")
    return history
