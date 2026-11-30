"""Carry the last answerability verdicts to the final text; list the questions Opus must re-judge (AQ12.1)."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "docs/_work/c1-audit"
LESSONS = ROOT / "content/age-administrativo-c1/es/lessons"


def flat(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def last_verdicts(tema: str) -> tuple[str, list[dict[str, str]]] | None:
    for round_name in ("a3", "a2"):
        path = WORK / round_name / tema / "answerable.json"
        if path.exists():
            return round_name, json.loads(path.read_text())
    return None


def main() -> None:
    carried = rejudge = 0
    out: dict[str, list[dict[str, str]]] = {}
    for row in csv.DictReader((ROOT / "docs/age-verification/c1-audit-baseline.csv").open()):
        tema, lesson = row["tema"], row["lesson"]
        found = last_verdicts(tema)
        if not found:
            print("no verdicts for", tema)
            continue
        _, items = found
        text = flat((LESSONS / f"{lesson}.md").read_text(encoding="utf-8"))
        for item in items:
            anchor = flat(item.get("anchor", "")).strip()
            if item["verdict"] == "yes" and anchor and anchor in text:
                carried += 1
                continue
            reason = "not answerable at last measure" if item["verdict"] != "yes" else "anchor text no longer in the lesson"
            out.setdefault(tema, []).append({**item, "reason": reason})
            rejudge += 1
    (WORK / "a4/rejudge.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("carried", carried, "to re-judge", rejudge, {t: len(v) for t, v in out.items()})


if __name__ == "__main__":
    main()
