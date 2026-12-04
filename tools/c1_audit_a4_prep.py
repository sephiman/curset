"""Split a C1 lesson into sections for the A4 conditions sheet: lesson-free inputs and full-text sections."""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "content/age-administrativo-c1/es/lessons"
BASELINE = ROOT / "docs/age-verification/c1-audit-baseline.csv"
PACKS = ROOT / "docs/_work/c1-audit/step0/packs"
OUT = ROOT / "docs/_work/c1-audit/a4"
TAIL = {"Lo que más cae", "Normativa", "Listas completas", "Fuentes"}
CITATION = re.compile(r"\(((?:arts?\.|disposici|DA |DT |DF |DD |apartado|punto|p\.|§)[^()]*(?:\([^()]*\)[^()]*)*)\)")
NORM_LINE = re.compile(r"^- (docs/_work/c1-audit/step0/norm/\S+)", re.M)


def sections(lines: list[str]) -> list[dict[str, object]]:
    found: list[dict[str, object]] = []
    h2 = h3 = ""
    body: list[str] = []
    tail = False

    def flush() -> None:
        text = "\n".join(body).strip()
        if text and not tail:
            found.append({"heading": " > ".join(x for x in (h2, h3) if x), "text": text})
        elif text and tail:
            found.append({"heading": h2, "text": text, "tail": True})

    for raw in lines[1:]:
        if raw.startswith("## "):
            flush()
            h2, h3, body = raw[3:].strip(), "", []
            tail = h2 in TAIL
        elif raw.startswith("### ") and not tail:
            flush()
            h3, body = raw[4:].strip(), []
        else:
            body.append(raw)
    flush()
    return found


def newest_text(step0_txt: str) -> str:
    """Plain text of the newest dated stored copy of the same norm (pdftotext once, into a4/norm/)."""
    stem = Path(step0_txt).name.split("_")[0]
    pool = sorted(
        (ROOT / "content/age-administrativo-c1/sources/normativa").glob(f"{stem}_*.pdf"),
        key=lambda f: re.search(r"(\d{4}-\d{2}-\d{2})\.pdf$", f.name).group(1) if re.search(r"(\d{4}-\d{2}-\d{2})\.pdf$", f.name) else "",
    )
    if not pool:
        return step0_txt
    target = OUT / "norm" / (pool[-1].stem + ".txt")
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftotext", "-layout", str(pool[-1]), str(target)], check=True)
    return str(target.relative_to(ROOT))


def prepare(tema: str) -> None:
    lesson = next(r["lesson"] for r in csv.DictReader(BASELINE.open()) if r["tema"] == tema)
    lines = (LESSONS / f"{lesson}.md").read_text(encoding="utf-8").splitlines()
    pack = (PACKS / f"{tema}.md").read_text(encoding="utf-8")
    norms = sorted({newest_text(n) for n in NORM_LINE.findall(pack)})
    epigraph = lines[0].lstrip("# ").strip()
    out = OUT / "work" / tema
    (out / "sections").mkdir(parents=True, exist_ok=True)
    index = []
    for n, sec in enumerate(sections(lines), 1):
        text = str(sec["text"])
        cites = sorted({c.strip() for c in CITATION.findall(text)})
        (out / "sections" / f"{n:02d}.md").write_text(f"# {sec['heading']}\n\n{text}\n", encoding="utf-8")
        index.append({"n": n, "heading": sec["heading"], "tail": bool(sec.get("tail")), "citations": cites})
    (out / "index.json").write_text(json.dumps({"tema": tema, "lesson": lesson, "epigraph": epigraph, "norms": norms, "sections": index}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(tema, lesson, len(index), "sections", len(norms), "norms")




def prepare_vi(tema: str, lesson: str) -> None:
    """Block VI: sections plus plain-text conversions of the stored official pages the lesson lists."""
    import html
    import yaml  # type: ignore[import-untyped]

    entries = yaml.safe_load((ROOT / "content/age-administrativo-c1/sources/otros/fuentes.yaml").read_text(encoding="utf-8"))
    entries = entries["fuentes"]
    files = [e["file"] for e in entries if isinstance(e, dict) and lesson in (e.get("lessons") or [])]
    pages_dir = OUT / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    texts = []
    for name in files:
        src = ROOT / "content/age-administrativo-c1/sources/otros" / name
        if not src.exists():
            src = ROOT / "content/age-administrativo-c1/sources/normativa" / name
        if not src.exists():
            continue
        target = pages_dir / (name + ".txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        if name.endswith(".pdf"):
            subprocess.run(["pdftotext", "-layout", str(src), str(target)], check=True)
        else:
            raw = src.read_text(encoding="utf-8", errors="replace")
            raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
            raw = re.sub(r"(?s)<[^>]+>", "\n", raw)
            lines = [re.sub(r"\s+", " ", html.unescape(x)).strip() for x in raw.split("\n")]
            target.write_text("\n".join(x for x in lines if x), encoding="utf-8")
        texts.append(str(target.relative_to(ROOT)))
    lines = (LESSONS / f"{lesson}.md").read_text(encoding="utf-8").splitlines()
    out = OUT / "work" / tema
    (out / "sections").mkdir(parents=True, exist_ok=True)
    index = []
    for n, sec in enumerate(sections(lines), 1):
        (out / "sections" / f"{n:02d}.md").write_text(f"# {sec['heading']}\n\n{sec['text']}\n", encoding="utf-8")
        index.append({"n": n, "heading": sec["heading"], "tail": bool(sec.get("tail")), "citations": []})
    (out / "index.json").write_text(json.dumps({"tema": tema, "lesson": lesson, "epigraph": lines[0].lstrip("# ").strip(), "norms": texts, "sections": index}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(tema, lesson, len(index), "sections", len(texts), "pages")


if __name__ == "__main__":
    for t in sys.argv[1:]:
        if t.startswith("VI."):
            prepare_vi(t, f"m06-l0{t.split('.')[1]}")
        else:
            prepare(t)
