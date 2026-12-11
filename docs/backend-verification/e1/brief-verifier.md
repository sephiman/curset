# E1 verifier brief — blind check of a new lesson (Opus; you did not write the text)

Inputs: the lesson `content/backend-in-depth/en/lessons/<lesson>.md`, its items `docs/_work/backend-in-depth/e1/<lesson>/items.tsv`
(or `rewrites-items.tsv` on a recheck), its question candidates `docs/_work/backend-in-depth/e1/<lesson>.questions.json` with the
refutation map beside it, the diagram map `e1/<lesson>/diagram-map.tsv` if any, and the glossary candidates
`e1/<lesson>/glossary.yaml`. Load the cited anchors one at a time from `backend/` with
`uv run python scripts/tech_sources.py show --course backend-in-depth SOURCE#ANCHOR`; a snippet's record is
`content/backend-in-depth/snippets/<lesson>/<File>.run.json`. Do NOT read the writer's progress, notes or decisions. Never edit
anything outside your verdict file `docs/_work/backend-in-depth/e1/<lesson>.verdicts.tsv` (append on a recheck).

One line per item, question and glossary term: `<id><TAB>pass` or `<id><TAB>fail-fact|fail-voice|fail-padding<TAB>reason`
(reason ≤ 15 words). Questions use `<qid><TAB>pass` / `<qid><TAB>fail<TAB>reason`; glossary terms `<g-id><TAB>pass|fail…`.
End with a line `checked/passed/failed`.

The kinds and tests are those of `docs/backend-verification/d2/brief-verifier.md` (precise, X sentence, plain, row, keypoint,
judgement, diagram; voice; padding; questions). In addition:
- The whole lesson is new: also judge each section as a whole. A plain sentence that generalises beyond its anchor ("always",
  "every", "never") is `fail-fact`. A sentence that repeats another lesson's content beyond one cross-reference is `fail-padding`.
- Version-specific facts must name the pinned version (requirements amendment 9 for questions).
- Questions: `docs/backend-question-style.md` sections 1–3 and 6; the key states what its cited anchor states; each wrong option
  is contradicted by its own refutation sentence (check the sentence is in the anchor); no option a reasonable engineer could
  defend; a key that is the shortest option and under 85 % of the mean wrong-option length fails (length cue).
- Glossary: the definition uses the wording of the cited source and the term appears in the lesson prose with the same sense.
- Voice (`fail-voice`): `docs/prose-voice.md` "never does" list and blacklist.
Return at most five lines: counts and any systemic problem.
