"""Score both A4 blind-reader runs per tema and list the questions missed in both runs."""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path

os.environ.setdefault("C1_AUDIT_ROUND", "a4")
from c1_audit_score import WORK, score, voided  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    summary: dict[str, object] = {}
    for row in csv.DictReader((ROOT / "docs/age-verification/c1-audit-baseline.csv").open()):
        tema = row["tema"]
        keys = json.loads((WORK / tema / "keys.json").read_text())
        skip = voided(tema)
        ans = [{a["qid"]: a["answer"] for a in json.loads((WORK / tema / f"reader-{n}.json").read_text())} for n in (1, 2)]
        scored = [q for q in keys if q not in skip]
        hits = [sum(a.get(q) == keys[q] for q in scored) for a in ans]
        both_missed = [q for q in scored if all(a.get(q) != keys[q] for a in ans)]
        summary[tema] = {"scored": len(scored), "hits": hits, "both_missed": both_missed, "wrong_both": [q for q in both_missed if all(a.get(q, "?") != "?" for a in ans)]}
        print(f"{tema:5} scored {len(scored):3} hits {hits[0]:3}|{hits[1]:3} both-missed {len(both_missed)}")
    (WORK / "reader-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
