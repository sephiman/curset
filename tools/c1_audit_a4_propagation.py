"""Inventory for the C2 audit: C1 sentences changed in rounds A1–A4 and the C2 lessons that hold the same or the old text."""

from __future__ import annotations

import json
import re
import subprocess
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

from c1_audit_a4_agentes import SPLIT, norm

ROOT = Path(__file__).resolve().parents[1]
C1 = "content/age-administrativo-c1/es/lessons"
C2 = ROOT / "content/age-auxiliar-c2/es/lessons"
BASE = "9a188d24"
OUT = ROOT / "docs/_work/c1-audit/a4/propagation.json"


def sents(text: str) -> list[str]:
    out: list[str] = []
    for para in re.split(r"\n\s*\n", text):
        flat = " ".join(x.strip().lstrip("-•| ").strip() for x in para.splitlines() if not x.startswith((":::", "#")))
        out += [s for s in SPLIT.split(flat) if len(norm(s)) >= 40]
    return out


def main() -> None:
    c2_index: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for path in sorted(C2.glob("*.md")):
        for s in sents(path.read_text(encoding="utf-8")):
            n = norm(s)
            words = n.split()
            for g in {" ".join(words[i : i + 4]) for i in range(max(1, len(words) - 3))}:
                c2_index[g].append((path.stem, s, n))
    result = []
    for path in sorted((ROOT / C1).glob("*.md")):
        old = subprocess.run(["git", "show", f"{BASE}:{C1}/{path.name}"], capture_output=True, text=True, cwd=ROOT).stdout
        new = path.read_text(encoding="utf-8")
        old_set = {norm(s) for s in sents(old)}
        new_set = {norm(s) for s in sents(new)}
        for kind, pool, own in (("added-or-changed", sents(new), old_set), ("removed-or-replaced", sents(old), new_set)):
            for s in pool:
                n = norm(s)
                if n in own:
                    continue
                words = n.split()
                cands: dict[tuple[str, str], str] = {}
                for g in {" ".join(words[i : i + 4]) for i in range(max(1, len(words) - 3))}:
                    for stem, s2, n2 in c2_index.get(g, ()):
                        cands[(stem, s2)] = n2
                best = max(((SequenceMatcher(None, n, n2).ratio(), stem, s2) for (stem, s2), n2 in cands.items()), default=(0.0, "", ""))
                if best[0] >= 0.85:
                    result.append({"c1": path.stem, "kind": kind, "c1_text": s, "c2": best[1], "c2_text": best[2], "ratio": round(best[0], 3), "identical": norm(best[2]) == n})
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print(len(result), "pairs;", sum(1 for r in result if r["kind"] == "added-or-changed" and r["identical"]), "added sentences identical in C2;", sum(1 for r in result if r["kind"] == "added-or-changed" and not r["identical"]), "added with near C2 sentence;", sum(1 for r in result if r["kind"] == "removed-or-replaced" and r["identical"]), "removed C1 sentences still identical in C2")


if __name__ == "__main__":
    main()
