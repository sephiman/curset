"""Measure a C1 lesson against the audit baseline: prose, aids, budget (AQ4)."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "content/age-administrativo-c1/es/lessons"
BASELINE = ROOT / "docs/age-verification/c1-audit-baseline.csv"
WORD = re.compile(r"[\wÀ-ÿ]+(?:[./,'’-][\wÀ-ÿ]+)*")
TAIL_SECTIONS = {"Lo que más cae", "Normativa", "Listas completas"}
MARK = re.compile(r"\(Preguntado: [^)]*\)")
AID_LEAD = re.compile(r"^\*\*(Caso\.|No confundir\.?|Término[:.]|Preguntas que responde:)")


def count(text: str) -> int:
    return len(WORD.findall(MARK.sub("", text)))


def snapshot_text(lesson_id: str) -> str:
    for round_name in ("a3", "a2"):
        for path in (ROOT / "docs/_work/c1-audit" / round_name).glob(f"*/before/{lesson_id}.md"):
            return path.read_text(encoding="utf-8")
    return ""


def measure(lesson_id: str) -> dict[str, int]:
    prose = aids = 0
    before = snapshot_text(lesson_id)
    preamble: list[str] = []
    section = ""
    in_esquema = in_note = False
    first_para = True
    for raw in (LESSONS / f"{lesson_id}.md").read_text(encoding="utf-8").splitlines()[1:]:
        line = raw.strip()
        if raw.startswith("## "):
            if first_para:
                for para in "\n".join(preamble).split("\n\n"):
                    target = "aids" if para.strip() and re.sub(r" ?\(Preguntado: [^)]*\)", "", para).strip() not in before else "prose"
                    amount = count(para)
                    aids, prose = (aids + amount, prose) if target == "aids" else (aids, prose + amount)
            section = raw[3:].strip()
            first_para = False
            continue
        if first_para:
            preamble.append(raw)
            continue
        if line.startswith(":::esquema"):
            in_esquema = True
            continue
        if line.startswith(":::note"):
            in_note = True
            continue
        if line == ":::":
            in_esquema = in_note = False
            continue
        if not line or in_esquema or section in TAIL_SECTIONS or raw.startswith("#"):
            continue
        if line.startswith("**Preguntas que responde:**"):
            continue
        if in_note or AID_LEAD.match(line) or line.startswith("**Panorama"):
            aids += count(line)
        else:
            prose += count(line)
    return {"prose": prose, "aids": aids}


def baseline_row(lesson_id: str) -> dict[str, str]:
    with BASELINE.open(encoding="utf-8") as handle:
        return next(r for r in csv.DictReader(handle) if r["lesson"] == lesson_id)


def report(lesson_id: str) -> str:
    start = int(baseline_row(lesson_id)["prose_words"])
    now = measure(lesson_id)
    return (
        f"{lesson_id}: start {start}, prose {now['prose']} (x{now['prose'] / start:.2f}, ceiling {int(start * 1.4)}), "
        f"aids {now['aids']} ({now['aids'] / start:.1%} of start, cap {int(start * 0.15)})"
    )


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(report(arg))
