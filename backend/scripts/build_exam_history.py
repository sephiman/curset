# SPDX-License-Identifier: AGPL-3.0-only
"""Write content/<course>/exam-history.yaml from a course's official-exams ledger.

Usage: build_exam_history.py [course ...]   (no argument: every course below)
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = REPO_ROOT / "docs"
SHOWN_STATUSES = ("vigente", "vigente-con-nota")
OUT_OF_PROGRAMME = "fuera de temario"
PSICOTECNICO_ROW = "Psicotécnicos"
BLOCKS = ("I", "II", "III", "IV", "V", "VI")


@dataclass(frozen=True)
class ExamSpec:
    id: str
    ledger_code: str  # what the ledger's `## …` heading starts with, before « — » or «,»
    label: str
    short: str
    date: str | None
    exercise: str
    counted: bool


@dataclass(frozen=True)
class CourseSpec:
    slug: str
    ledger: Path
    tema_column: int
    status_column: int
    subtitle: str
    note: str
    exams: list[ExamSpec]
    #: ledger `###` heading -> section code in the ids file; None: questions are numbered by `Q<n>` tag.
    sections: dict[str, str] | None = None
    ids_file: Path | None = None
    counted_label: str = "2022\u20132025"


def _aeat_exams() -> list[ExamSpec]:
    rows = [
        ("conv2020", "OEP 2020", "2020", "2021-09-25", "ofi-conv2020-a", False),
        ("conv2021", "OEP 2021", "2021", "2022-05-28", "ofi-conv2021-a", False),
        ("conv2022", "OEP 2022", "2022", "2023-04-22", "ofi-conv2022-a", True),
        ("conv2022x", "OEP 2022 extraordinario", "2022 ext.", "2023-07-18", "ofi-conv2022-x", True),
        ("conv2023", "OEP 2023", "2023", "2024-04-20", "ofi-conv2023-a", True),
        ("conv2024", "OEP 2024", "2024", "2025-04-05", "ofi-conv2024-a", True),
        ("conv2025", "OEP 2025", "2025", "2026-03-21", "ofi-conv2025-a", True),
    ]
    return [ExamSpec(i, label, label, short, date, ex, c) for i, label, short, date, ex, c in rows]


def _age_exams(rows: list[tuple[str, str, str, str | None, bool]]) -> list[ExamSpec]:
    """(ledger code, label, short, date, counted); the exercise is named after the code."""
    return [
        ExamSpec(code, code, label, short, date, "ofi-" + code.replace("_", "-").lower(), counted)
        for code, label, short, date, counted in rows
    ]


C1_SECTIONS = {
    "Primera parte": "P1",
    "Primera parte — preguntas de reserva": "P1_R",
    "Supuesto I": "S1",
    "Supuesto I — preguntas de reserva": "S1_R",
    "Supuesto II": "S2",
    "Supuesto II — preguntas de reserva": "S2_R",
}
C2_SECTIONS = {
    "Primera parte": "P1",
    "Primera parte — preguntas de reserva": "R1",
    "Segunda parte": "P2",
    "Segunda parte — preguntas de reserva": "R2",
}

COURSES = {
    "aeat-agentes-hacienda": CourseSpec(
        slug="aeat-agentes-hacienda",
        ledger=DOCS / "aeat-official-exams-ledger.md",
        tema_column=2,
        status_column=3,
        subtitle=(
            "Preguntas de los cuestionarios oficiales del primer ejercicio, por tema del programa de 2025."
        ),
        note=(
            "Cada número es la cantidad de preguntas sobre el tema en el cuestionario de esa convocatoria. "
            "El total suma las convocatorias de 2022 a 2025, incluido el extraordinario de 2022. "
            "Las de 2020 y 2021 se muestran, pero no suman."
        ),
        exams=_aeat_exams(),
    ),
    "age-administrativo-c1": CourseSpec(
        slug="age-administrativo-c1",
        ledger=DOCS / "age-official-exams-ledger.md",
        tema_column=1,
        status_column=2,
        subtitle="Preguntas de los cuestionarios oficiales del ejercicio único, por tema del programa.",
        note=(
            "Cada número es la cantidad de preguntas sobre el tema en el cuestionario de esa convocatoria, "
            "con las de reserva. El total suma las convocatorias de 2022, 2024 y 2025, con sus llamamientos "
            "extraordinarios. Las de 2020 se muestran, pero no suman, porque son de un programa anterior. "
            "El modelo B repite el A y no se cuenta."
        ),
        exams=_age_exams(
            [
                ("conv2020", "Convocatoria 2020", "2020", "2022-01-24", False),
                ("conv2020_X", "Convocatoria 2020 · extraordinario", "2020 ext.", "2022-03-28", False),
                ("conv2022", "Convocatoria 2022", "2022", "2023-07-24", True),
                ("conv2022_X", "Convocatoria 2022 · extraordinario", "2022 ext.", "2023-11-02", True),
                ("conv2024_A", "Convocatoria 2024", "2024", "2024-12-15", True),
                ("conv2024_X", "Convocatoria 2024 · extraordinario", "2024 ext.", "2025-02-06", True),
                ("conv2025_A", "Convocatoria 2025", "2025", "2026-05-23", True),
                ("conv2025_X", "Convocatoria 2025 · extraordinario", "2025 ext.", "2026-07-24", True),
            ]
        ),
        sections=C1_SECTIONS,
        ids_file=DOCS / "age-official-exams-ids.tsv",
    ),
    "age-auxiliar-c2": CourseSpec(
        slug="age-auxiliar-c2",
        ledger=DOCS / "age-c2-official-exams-ledger.md",
        tema_column=1,
        status_column=2,
        subtitle="Preguntas de los cuestionarios oficiales del ejercicio único, por tema del programa.",
        note=(
            "Cada número es la cantidad de preguntas sobre el tema en el cuestionario de esa convocatoria, "
            "con las de reserva. El total suma las convocatorias de 2022, 2024 y 2025, con el llamamiento "
            "extraordinario de 2024. Las de 2020 se muestran, pero no suman, porque son de un programa "
            "anterior. El modelo B repite el A y no se cuenta. Las filas de psicotécnicos no se abren, "
            "porque no tienen lección."
        ),
        exams=_age_exams(
            [
                ("conv2020", "Convocatoria 2020", "2020", None, False),
                ("conv2020_X", "Convocatoria 2020 · extraordinario", "2020 ext.", None, False),
                ("conv2022", "Convocatoria 2022", "2022", None, True),
                ("conv2024_A", "Convocatoria 2024", "2024", None, True),
                ("conv2024_X", "Convocatoria 2024 · extraordinario", "2024 ext.", None, True),
                ("conv2025_A", "Convocatoria 2025", "2025", "2026-05-23", True),
            ]
        ),
        sections=C2_SECTIONS,
        ids_file=DOCS / "age-c2-official-exams-ids.tsv",
    ),
}


def lesson_id(tema: str) -> str:
    block, _, number = tema.partition(".")
    return f"m{BLOCKS.index(block) + 1:02d}-l{int(number):02d}"


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _ledger_sections(text: str, spec: CourseSpec) -> dict[str, str]:
    """Ledger exam code -> its body, for the exams the course lists."""
    wanted = {e.ledger_code for e in spec.exams}
    bodies: dict[str, str] = {}
    for heading, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        code = re.split(r" — |, \d\d-\d\d-\d{4}", heading)[0].strip()
        if code in wanted:
            bodies[code] = body
    missing = wanted - set(bodies)
    if missing:
        raise SystemExit(f"{spec.slug}: ledger sections missing: {sorted(missing)}")
    return bodies


def _stable_ids(path: Path) -> dict[tuple[str, str, int], str]:
    ids: dict[tuple[str, str, int], str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#") and not line.startswith("exam\t"):
            exam, section, number, question_id = line.split("\t")
            ids[(exam, section, int(number))] = question_id
    return ids


def _tagged_variants(exercise: str, slug: str) -> dict[int, str]:
    """`Q<n>` tag -> variant id, for a course whose official exercise numbers its questions by tag."""
    document = yaml.safe_load(
        (REPO_ROOT / "content" / slug / "exercises" / f"{exercise}.yaml").read_text("utf-8")
    )
    return {
        int(tag[1:]): variant["id"]
        for variant in document["variants"]
        for tag in variant.get("tags", [])
        if re.fullmatch(r"Q\d+", tag)
    }


def _question_rows(spec: CourseSpec, exam: ExamSpec, body: str) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    part = ""
    for line in body.splitlines():
        if line.startswith("### "):
            part = line[4:].strip()
            continue
        cells = _cells(line)
        if len(cells) < 4 or not cells[0].isdigit():
            continue
        rows.append(
            {
                "n": int(cells[0]),
                "part": part,
                "tema": cells[spec.tema_column],
                "status": re.sub(r"\s*[:(].*", "", cells[spec.status_column]).strip(),
            }
        )
    if not rows:
        raise SystemExit(f"{spec.slug} {exam.id}: no question rows in the ledger")
    return rows


def _variant_for(
    spec: CourseSpec,
    exam: ExamSpec,
    row: dict[str, object],
    tagged: dict[int, str],
    ids: dict[tuple[str, str, int], str],
) -> str | None:
    if spec.sections is None:
        return tagged.get(int(row["n"]))  # type: ignore[call-overload]
    return ids.get((exam.ledger_code, spec.sections[str(row["part"])], int(row["n"])))  # type: ignore[call-overload]


def build(spec: CourseSpec, ledger_text: str) -> dict[str, object]:
    bodies = _ledger_sections(ledger_text, spec)
    ids = _stable_ids(spec.ids_file) if spec.ids_file else {}
    questions: dict[str, dict[str, list[dict[str, object]]]] = defaultdict(lambda: defaultdict(list))
    outside: dict[str, int] = {}
    sizes: dict[str, int] = {}
    for exam in spec.exams:
        tagged = _tagged_variants(exam.exercise, spec.slug) if spec.sections is None else {}
        rows = _question_rows(spec, exam, bodies[exam.ledger_code])
        sizes[exam.id] = len(rows)
        outside[exam.id] = 0
        for row in rows:
            status = str(row["status"])
            if status == OUT_OF_PROGRAMME:
                outside[exam.id] += 1
                continue
            tema = str(row["tema"])
            key = PSICOTECNICO_ROW if tema.startswith("psico:") else re.split(r"[\[ ]", tema)[0]
            shown = status in SHOWN_STATUSES
            variant = _variant_for(spec, exam, row, tagged, ids) if shown else None
            if shown and variant is None:
                raise SystemExit(
                    f"{spec.slug} {exam.id} {row['part']} {row['n']}: no question id for a shown row"
                )
            entry: dict[str, object] = {"n": row["n"], "status": status, "variant": variant}
            if row["part"]:
                entry["part"] = row["part"]
            questions[key][exam.id].append(entry)

    temas = sorted((k for k in questions if k != PSICOTECNICO_ROW), key=_tema_order)
    exam_ids = [e.id for e in spec.exams]

    def counts(key: str) -> dict[str, int]:
        return {i: len(questions[key].get(i, [])) for i in exam_ids}

    document: dict[str, object] = {
        "subtitle": {"es": spec.subtitle},
        "note": {"es": spec.note},
        "countedLabel": spec.counted_label,
        "exams": [
            {
                "id": e.id,
                "label": e.label,
                "short": e.short,
                **({"date": e.date} if e.date else {}),
                "questions": sizes[e.id],
                "counted": e.counted,
                "exercise": e.exercise,
            }
            for e in spec.exams
        ],
        "themes": [
            {
                "lesson": lesson_id(t),
                "tema": t,
                "counts": counts(t),
                "questions": {i: questions[t][i] for i in exam_ids if questions[t].get(i)},
            }
            for t in temas
        ],
        "outOfProgramme": outside,
    }
    if PSICOTECNICO_ROW in questions:
        document["unlinked"] = [{"label": PSICOTECNICO_ROW, "counts": counts(PSICOTECNICO_ROW)}]
    return document


def _tema_order(tema: str) -> tuple[int, int]:
    block, _, number = tema.partition(".")
    return BLOCKS.index(block), int(number)


def write(spec: CourseSpec) -> Path:
    out = REPO_ROOT / "content" / spec.slug / "exam-history.yaml"
    header = (
        "# SPDX-License-Identifier: AGPL-3.0-only\n"
        f"# Generated by backend/scripts/build_exam_history.py from {spec.ledger.relative_to(REPO_ROOT)}.\n"
        "# Official-exam questions per tema; `counted` marks the exams the total column adds.\n"
    )
    document = build(spec, spec.ledger.read_text(encoding="utf-8"))
    out.write_text(
        header + yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
    )
    return out


def main(slugs: list[str]) -> None:
    for slug in slugs or list(COURSES):
        print(f"wrote {write(COURSES[slug]).relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
