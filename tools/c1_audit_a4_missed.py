"""Questions missed by both blind-reader runs in every tema that holds them (primary + «(o X)» extras)."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "docs/_work/c1-audit/a4"


def answers(tema: str, stem: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = defaultdict(list)
    for item in json.loads((WORK / tema / stem).read_text()):
        out[item["qid"]].append(item["answer"])
    return out


def main() -> None:
    hit_anywhere: dict[str, bool] = defaultdict(bool)
    seen: dict[str, list[str]] = defaultdict(list)
    per_tema: dict[str, dict[str, bool]] = {}
    for row in csv.DictReader((ROOT / "docs/age-verification/c1-audit-baseline.csv").open()):
        tema = row["tema"]
        for keyfile, stems in (("keys.json", ("reader-1.json", "reader-2.json")), ("keys-extra.json", ("reader-extra-1.json", "reader-extra-2.json"))):
            path = WORK / tema / keyfile
            if not path.exists():
                continue
            keys = json.loads(path.read_text())
            if not keys:
                continue
            runs = [answers(tema, s) for s in stems]
            for qid, key in keys.items():
                if key == "ANULADA":
                    continue
                ok = any(key in run.get(qid, []) for run in runs)
                hit_anywhere[qid] |= ok
                seen[qid].append(tema)
                per_tema.setdefault(tema, {})[qid] = ok
    missed = {q: t for q, t in seen.items() if not hit_anywhere[q]}
    by_tema: dict[str, list[str]] = defaultdict(list)
    for qid, temas in missed.items():
        for tema in temas:
            by_tema[tema].append(qid)
    (WORK / "missed-both.json").write_text(json.dumps(by_tema, ensure_ascii=False, indent=1))
    total = len(seen)
    print(f"questions {total}, answerable-by-reader {total - len(missed)}, missed in both runs everywhere {len(missed)}")
    print({t: len(v) for t, v in sorted(by_tema.items())})


if __name__ == "__main__":
    main()
