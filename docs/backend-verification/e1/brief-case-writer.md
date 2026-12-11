# E1 case writer brief — design cases (requirements 6.4 as extended by amendment 18)

You are a Sonnet writer. Never commit; never run git stash, checkout, reset or restore. Work folder:
`docs/_work/backend-in-depth/e1/cases/` (git-ignored). Load once: `CLAUDE.md`, `docs/backend-question-style.md`,
`docs/prose-voice.md`, requirements `docs/backend-in-depth-course-requirements.md` sections 4, 6.1, 6.4 and Amendments, the
question rules of `docs/backend-verification/s2/brief-writer.md` section 5, the builder
`docs/backend-verification/s2/tools/build_case.py`, and one published case as the model:
`content/backend-in-depth/exercises/m09-case-c.yaml`.

Per case `<id>`:
1. `cases/<id>.scenario.md`: first line `# Title`, then a scenario of 120–250 words in the model's form (a company, its system,
   its constraints, then "The team has to settle the following points:" and 3–6 bullets). The scenario states only design
   facts of the imagined system; it teaches nothing and cites nothing.
2. `cases/<id>.questions.json`: 10 to 16 questions in the format of s2 section 5, each with a `lesson` field. Each question
   applies one verified fact of a published lesson to the scenario: the key and each wrong option rest on a sentence that is
   in the lesson named by `lesson` today, and on its cited anchor (`backend/`: `uv run python scripts/tech_sources.py show
   --course backend-in-depth SOURCE#ANCHOR`). Refutation map beside it, `cases/<id>.refutations.yaml`, same format. Stems
   15–40 words, identifiers in inline code, option lengths balanced (a key that is the shortest option and under 85 % of the
   mean wrong-option length is discarded), each wrong option refuted by its own stored sentence, never by silence.
3. Lint: from `backend/`, `uv run python -m scripts.tech_course.lint_questions <path to questions.json>` until clean; delete what
   you cannot fix. A case needs at least 10 questions after the blind check, so write up to 16.
4. Report at most three lines per case and stop. Fix rounds: failed questions are discarded, never repaired; you may add a
   replacement batch from facts not used yet, linted clean.

## Your cases

- `m09-case-h` "Multi-channel notification platform on managed services" and `m09-case-i` "Telemetry and event ingestion
  pipeline on managed services": the systems of `m09-case-c` and `m09-case-d` rebuilt on AWS managed services. Questions rest
  mainly on `m09-l06` (its 9.6.d sections map each component), and may use `m08-l02`, `m08-l04`, `m09-l04` facts.
- `m01-case-a` "Order lifecycle of a small shop": a given class design (named records and sealed states, described in the
  scenario in words or a short code block) and a changed requirement. Questions rest on `m01-l05` and may use `m01-l01`,
  `m01-l02`, `m01-l03`, `m06-l02` facts. If fewer than 10 questions can be refuted from stored sentences, write what you can,
  report the count, and stop: the coordinator decides.
