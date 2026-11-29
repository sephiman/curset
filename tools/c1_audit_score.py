"""Score a blind-reader JSON against the official keys of a tema (anulada excluded)."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "docs/_work/c1-audit" / os.environ.get("C1_AUDIT_ROUND", "a3")


def voided(tema: str) -> set[str]:
    text = (ROOT / f"docs/age-verification/bank/official/{tema}.md").read_text(encoding="utf-8")
    out = set()
    for head in re.findall(r"(?m)^## (conv.*)$", text):
        if re.search(r" · anulada\b", head):
            m = re.match(r"(conv\d{4}(?:_[ABX])?) · ([^·]+?) · (\d+) —", head)
            out.add(f"{m[1]}|{m[2]}|{m[3]}")
    return out


def score(tema: str, reader: str) -> dict[str, object]:
    keys = json.loads((WORK / tema / "keys.json").read_text())
    answers = {a["qid"]: a["answer"] for a in json.loads((WORK / tema / reader).read_text())}
    skip = voided(tema)
    scored = [q for q in keys if q not in skip]
    hits = [q for q in scored if answers.get(q) == keys[q]]
    unsure = [q for q in scored if answers.get(q, "?") == "?"]
    return {"scored": len(scored), "hits": len(hits), "unsure": len(unsure), "wrong": [q for q in scored if q not in hits and q not in unsure]}


if __name__ == "__main__":
    print(json.dumps(score(sys.argv[1], sys.argv[2]), ensure_ascii=False))
