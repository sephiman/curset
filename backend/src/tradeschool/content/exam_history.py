# SPDX-License-Identifier: AGPL-3.0-only
"""`exam-history.yaml`: how many questions of each official exam fell on each tema."""

from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict, model_validator

from tradeschool.content.yaml_file import read_yaml

FILE_NAME = "exam-history.yaml"
#: The ledger states whose questions sit in the official exercise; the others are withheld from it.
SHOWN_STATUSES = ("vigente", "vigente-con-nota")


class HistoryExam(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    id: str
    label: str
    date: date
    questions: int
    counted: bool
    #: The «Exámenes oficiales» exercise whose `Q<n>` tags number this exam's questions.
    exercise: str


class HistoryQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    n: int
    status: str

    @property
    def shown(self) -> bool:
        return self.status in SHOWN_STATUSES


class HistoryTheme(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    lesson: str
    tema: str
    counts: dict[str, int]
    questions: dict[str, list[HistoryQuestion]] = {}


class ExamHistory(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    exams: list[HistoryExam]
    themes: list[HistoryTheme]
    outOfProgramme: dict[str, int]

    @model_validator(mode="after")
    def _counts_add_up(self) -> Self:
        exam_ids = {exam.id for exam in self.exams}
        for row in [*self.themes, None]:
            counts = self.outOfProgramme if row is None else row.counts
            where = "outOfProgramme" if row is None else row.tema
            if set(counts) != exam_ids:
                raise ValueError(f"{FILE_NAME}: {where} must count exactly the exams {sorted(exam_ids)}")
        for theme in self.themes:
            for exam_id, count in theme.counts.items():
                if len(theme.questions.get(exam_id, [])) != count:
                    raise ValueError(
                        f"{FILE_NAME}: {theme.tema} lists the wrong number of {exam_id} questions"
                    )
        for exam in self.exams:
            total = self.outOfProgramme[exam.id] + sum(t.counts[exam.id] for t in self.themes)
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
