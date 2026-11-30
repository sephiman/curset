"""AQ12.4: blind-reader hits before the audit (A2/A3 before-runs) vs the final A4 runs, on the questions scored in both."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "docs/_work/c1-audit"


def load(path: Path) -> dict[str, str]:
    return {a["qid"]: a["answer"] for a in json.loads(path.read_text())}


def main() -> None:
    rows = []
    for row in csv.DictReader((ROOT / "docs/age-verification/c1-audit-baseline.csv").open()):
        t = row["tema"]
        before_dir = next((W / r / t for r in ("a3", "a2") if (W / r / t / "keys.json").exists()), None)
        if before_dir is None:
            continue
        bkeys = json.loads((before_dir / "keys.json").read_text())
        bruns = [load(p) for p in sorted(before_dir.glob("reader-before*.json"))]
        akeys = {**json.loads((W / "a4" / t / "keys.json").read_text()), **json.loads((W / "a4" / t / "keys-extra.json").read_text())}
        aruns = [load(W / "a4" / t / f"reader-{n}.json") | (load(W / "a4" / t / f"reader-extra-{n}.json") if (W / "a4" / t / f"reader-extra-{n}.json").exists() else {}) for n in (1, 2)]
        common = [q for q in bkeys if q in akeys and bkeys[q] != "ANULADA" and akeys[q] != "ANULADA" and all(q in r for r in bruns)]
        bm = sum(sum(r.get(q) == bkeys[q] for q in common) for r in bruns) / max(1, len(bruns))
        am = sum(sum(r.get(q) == akeys[q] for q in common) for r in aruns) / 2
        rows.append((t, len(common), bm, am, am - bm))
        print(f"{t:5} common {len(common):3} before {bm:5.1f} after {am:5.1f} delta {am - bm:+5.1f}{'  WORSE>1' if am - bm < -1 else ''}")
    (W / "a4/before-after.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    main()
