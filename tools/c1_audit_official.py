"""Official-exam helpers for the C1 audit: keyless question files and idempotent «(Preguntado: …)» marks."""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = ROOT / "docs/age-verification/bank/official"
LESSONS = ROOT / "content/age-administrativo-c1/es/lessons"
HEADING = re.compile(
    r"^## (?P<exam>conv\d{4}(?:_[ABX])?) · (?P<part>[^·]+?) · (?P<n>\d+) — tema (?P<tema>[^·]+?) · (?P<estado>[^·]+?)(?: · clave (?P<key>\w+))?(?: · .*)?\s*$"
)
MARK = re.compile(r" ?\(Preguntado: [^)]*\)")
VOID = {"anulada"}
SENTENCE_END = re.compile(r"\.(?=\s+[A-ZÁÉÍÓÚÑ¿«*(\-]|\s*$)", re.M)


@dataclass(frozen=True)
class Question:
    qid: str
    exam: str
    part: str
    number: str
    tema: str
    estado: str
    key: str
    body: str

    @property
    def label(self) -> str:
        year = self.exam[4:8]
        model = "extraordinario" if self.exam.endswith("_X") else self.exam[9:]
        return f"OEP {year}{' ' + model if model else ''}, {self.part.lower()} n.º {self.number}"


def parse(tema: str) -> list[Question]:
    text = (OFFICIAL / f"{tema}.md").read_text(encoding="utf-8")
    out = []
    for block in re.split(r"(?m)^(?=## conv)", text):
        head, _, rest = block.partition("\n")
        match = HEADING.match(head)
        if not match:
            continue
        body = re.search(r"```\n(.*?)\n```", rest, re.S)
        out.append(
            Question(
                qid=f"{match['exam']}|{match['part']}|{match['n']}",
                exam=match["exam"],
                part=match["part"].strip(),
                number=match["n"],
                tema=match["tema"],
                estado=match["estado"],
                key=match["key"] or "",
                body=body.group(1) if body else "",
            )
        )
    return out


def keyless(tema: str, primary_only: bool = False) -> str:
    chunks = []
    for q in parse(tema):
        if primary_only and "(o " in q.tema:
            continue
        chunks.append(f"### {q.qid}\n{q.body}\n")
    return "\n".join(chunks)


def insert_marks(lesson_id: str, marks_file: Path) -> int:
    """marks_file: JSON list of {"anchor": "text of the sentence start (unique)", "labels": ["OEP …", …]}."""
    path = LESSONS / f"{lesson_id}.md"
    text = MARK.sub("", path.read_text(encoding="utf-8"))
    placed = 0
    for entry in json.loads(marks_file.read_text(encoding="utf-8")):
        anchor = entry["anchor"]
        if text.count(anchor) != 1:
            raise SystemExit(f"anchor not unique or missing ({text.count(anchor)}): {anchor[:70]}")
        start = text.index(anchor)
        end = SENTENCE_END.search(text, start + len(anchor))
        if end is None:
            raise SystemExit(f"no sentence end after anchor: {anchor[:70]}")
        cut = end.end()
        text = text[:cut] + f" (Preguntado: {'; '.join(entry['labels'])})" + text[cut:]
        placed += 1
    text = re.sub(r"\(Preguntado: ([^)]*)\) \(Preguntado: ([^)]*)\)", r"(Preguntado: \1; \2)", text)
    path.write_text(text, encoding="utf-8")
    return placed


if __name__ == "__main__":
    command, *args = sys.argv[1:]
    if command == "keyless":
        print(keyless(args[0], "--primary" in args))
    elif command == "keys":
        print(json.dumps({q.qid: q.key for q in parse(args[0])}, ensure_ascii=False))
    elif command == "marks":
        print(insert_marks(args[0], Path(args[1])))
