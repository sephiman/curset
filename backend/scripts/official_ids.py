"""Stable ids of the official-exam questions: one row per ledger question, never renumbered."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
C1_IDS_PATH = REPO_ROOT / "docs" / "age-official-exams-ids.tsv"
C2_IDS_PATH = REPO_ROOT / "docs" / "age-c2-official-exams-ids.tsv"

QuestionKey = tuple[str, str, int]


def load_ids(path: Path) -> dict[QuestionKey, str]:
    ids: dict[QuestionKey, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("exam\t"):
            continue
        exam, section, number, question_id = line.split("\t")
        ids[(exam, section, int(number))] = question_id
    return ids


def stable_id(ids: dict[QuestionKey, str], exam: str, section: str, number: int) -> str:
    try:
        return ids[(exam, section, number)]
    except KeyError:
        raise KeyError(
            f"no stable id for {exam} {section}-{number}: add a row to the ids file, "
            "with an id no question of that exam has used"
        ) from None
