"""Pair C1 sentences with their near-identical Agentes sentence where the two differ today (AQ9.2)."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
C1 = ROOT / "content/age-administrativo-c1/es/lessons"
AG = ROOT / "content/aeat-agentes-hacienda/es/lessons"
OUT = ROOT / "docs/_work/c1-audit/a4/agentes-pairs.json"
MARK = re.compile(r"\(Preguntado: [^)]*\)|\*\*|`")
SPLIT = re.compile(r"(?<=[.;:])\s+(?=[A-ZÁÉÍÓÚÑ¿¡«(\-])")
WORD = re.compile(r"\w+")


def norm(text: str) -> str:
    return " ".join(WORD.findall(MARK.sub("", text).lower()))


def sentences(path: Path) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    para: list[str] = []
    start = 0
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip() and not line.startswith(("#", ":::")):
            start = start or n
            para.append(line.strip().lstrip("-• ").strip())
            continue
        found += [(start, s) for s in SPLIT.split(" ".join(para)) if len(norm(s)) >= 40]
        para, start = [], 0
    found += [(start, s) for s in SPLIT.split(" ".join(para)) if len(norm(s)) >= 40]
    return found


def main() -> None:
    index: dict[str, list[tuple[str, int, str, str]]] = defaultdict(list)
    for path in sorted(AG.glob("*.md")):
        for line, sent in sentences(path):
            n = norm(sent)
            for gram in {" ".join(n.split()[i : i + 4]) for i in range(0, max(1, len(n.split()) - 3))}:
                index[gram].append((path.stem, line, sent, n))
    pairs = []
    for path in sorted(C1.glob("*.md")):
        for line, sent in sentences(path):
            n = norm(sent)
            grams = {" ".join(n.split()[i : i + 4]) for i in range(0, max(1, len(n.split()) - 3))}
            cands: dict[tuple[str, int], tuple[str, str]] = {}
            for g in grams:
                for stem, ln, s2, n2 in index.get(g, ()):
                    cands[(stem, ln)] = (s2, n2)
            best = max(((SequenceMatcher(None, n, n2).ratio(), key, s2) for key, (s2, n2) in cands.items()), default=(0, None, ""), key=lambda x: x[0])
            if best[0] >= 0.85 and norm(best[2]) != n:
                pairs.append({"c1": f"{path.stem}:{line}", "c1_text": sent, "ag": f"{best[1][0]}:{best[1][1]}", "ag_text": best[2], "ratio": round(best[0], 3)})
    OUT.write_text(json.dumps(pairs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(pairs), "pairs")


if __name__ == "__main__":
    main()
