# SPDX-License-Identifier: AGPL-3.0-only
"""Write content/aeat-agentes-hacienda/exam-history.yaml from the ledger's per-tema counts."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
LEDGER_PATH = REPO_ROOT / "docs" / "aeat-official-exams-ledger.md"
OUT_PATH = REPO_ROOT / "content" / "aeat-agentes-hacienda" / "exam-history.yaml"

# Oldest first, the order the page reads left to right; `counted` marks the coverage set of requirement R4.6.
EXAMS = [
    ("conv2020", "OEP 2020", "2021-09-25", False),
    ("conv2021", "OEP 2021", "2022-05-28", False),
    ("conv2022", "OEP 2022", "2023-04-22", True),
    ("conv2022x", "OEP 2022 extraordinario", "2023-07-18", True),
    ("conv2023", "OEP 2023", "2024-04-20", True),
    ("conv2024", "OEP 2024", "2025-04-05", True),
    ("conv2025", "OEP 2025", "2026-03-21", True),
]
# The «Exámenes oficiales» exercise holding each exam's tipo A questions, numbered by `Q<n>` tags.
EXERCISES = {
    "conv2022x": "ofi-conv2022-x",
    **{i: f"ofi-{i}-a" for i, *_ in EXAMS if i != "conv2022x"},
}
# The ledger's columns, newest first, as they are printed.
LEDGER_COLUMNS = ["conv2025", "conv2024", "conv2023", "conv2022", "conv2022x", "conv2021", "conv2020"]
TEMAS = (
    [f"I.{i}" for i in range(1, 8)] + [f"II.{i}" for i in range(1, 6)] + [f"III.{i}" for i in range(1, 21)]
)
OUT_OF_PROGRAMME = "(fuera de temario)"


def lesson_id(tema: str) -> str:
    block, _, number = tema.partition(".")
    return f"m{len(block):02d}-l{int(number):02d}"


def ledger_counts(text: str) -> dict[str, dict[str, int]]:
    section = text.split("## Questions per tema per exam", 1)[1].split("\n## ", 1)[0]
    rows: dict[str, dict[str, int]] = {}
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 9 or not (cells[0] in TEMAS or cells[0] == OUT_OF_PROGRAMME):
            continue
        rows[cells[0]] = dict(zip(LEDGER_COLUMNS, map(int, cells[1:8]), strict=True))
    missing = [t for t in [*TEMAS, OUT_OF_PROGRAMME] if t not in rows]
    if missing:
        raise SystemExit(f"ledger rows missing: {missing}")
    return rows


def ledger_questions(text: str) -> dict[str, dict[str, list[dict[str, object]]]]:
    """Per tema and exam, the questions the ledger files there: number and status, in questionnaire order."""
    labels = {label: i for i, label, *_ in EXAMS}
    found: dict[str, dict[str, list[dict[str, object]]]] = {t: {} for t in [*TEMAS, OUT_OF_PROGRAMME]}
    for heading, body in re.findall(
        r"^## (OEP [^\n]+?), \d\d-\d\d-\d{4}\n(.*?)(?=^## |\Z)", text, re.M | re.S
    ):
        exam_id = next((i for label, i in labels.items() if label == heading), None)
        if exam_id is None:
            continue
        for line in body.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4 or not cells[0].isdigit():
                continue
            status = cells[3].split(":")[0].strip()
            tema = OUT_OF_PROGRAMME if status == "fuera de temario" else cells[2].split("[")[0].strip()
            found[tema].setdefault(exam_id, []).append({"n": int(cells[0]), "status": status})
    return found


def questions_per_exam(text: str) -> dict[str, int]:
    summary = text.split("## Summary", 1)[1].split("\n## ", 1)[0]
    sizes = [int(m.group(1)) for m in re.finditer(r"^\| OEP [^|]+\| (\d+) \|", summary, re.MULTILINE)]
    if len(sizes) != len(LEDGER_COLUMNS):
        raise SystemExit(f"expected {len(LEDGER_COLUMNS)} questionnaires in the summary, found {len(sizes)}")
    return dict(zip(LEDGER_COLUMNS, sizes, strict=True))


def build(text: str) -> dict[str, object]:
    counts = ledger_counts(text)
    questions = ledger_questions(text)
    for tema, per_exam in questions.items():
        for exam_id in LEDGER_COLUMNS:
            if len(per_exam.get(exam_id, [])) != counts[tema][exam_id]:
                raise SystemExit(f"{exam_id} {tema}: the question rows and the count table disagree")
    sizes = questions_per_exam(text)
    for exam_id in LEDGER_COLUMNS:
        total = sum(row[exam_id] for row in counts.values())
        if total != sizes[exam_id]:
            raise SystemExit(f"{exam_id}: counts add up to {total}, the questionnaire has {sizes[exam_id]}")
    return {
        "exams": [
            {
                "id": i,
                "label": label,
                "date": date,
                "questions": sizes[i],
                "counted": counted,
                "exercise": EXERCISES[i],
            }
            for i, label, date, counted in EXAMS
        ],
        "themes": [
            {
                "lesson": lesson_id(t),
                "tema": t,
                "counts": {i: counts[t][i] for i, *_ in EXAMS},
                "questions": {i: questions[t].get(i, []) for i, *_ in EXAMS if questions[t].get(i)},
            }
            for t in TEMAS
        ],
        "outOfProgramme": {i: counts[OUT_OF_PROGRAMME][i] for i, *_ in EXAMS},
    }


def main() -> None:
    document = build(LEDGER_PATH.read_text(encoding="utf-8"))
    header = (
        "# SPDX-License-Identifier: AGPL-3.0-only\n"
        "# Generated by backend/scripts/build_aeat_exam_history.py from docs/aeat-official-exams-ledger.md.\n"
        "# First-exercise questions per tema of the 2025 programme; `counted` marks OEP 2022 to 2025.\n"
    )
    OUT_PATH.write_text(
        header + yaml.safe_dump(document, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )
    print(f"wrote {OUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
