# Curset · Administrativo del Estado (C1) · Quality audit requirements

Delta of `age-administrativo-course-requirements.md` (v1.9, new section 4c). Model: sections R4.10–R4.13 of `aeat-agentes-course-requirements.md` (v1.5). Scope: the course `age-administrativo-c1`. The course `age-auxiliar-c2` gets its own delta after C1 is closed; this document only fixes how C1 corrections propagate to C2 and to `aeat-agentes-hacienda` (AQ8).

## AQ1 · Goal

A person can prepare the exam with Curset alone and do better than with an academy syllabus.

- It is a syllabus, not the law.
- Zero errors against the norm in force on exam day.
- It can be understood without outside help.
- All of this is measured with numbers, before and after.

## AQ2 · Starting point (diagnosis of 2026-11-28)

| Measure | Value |
|---|---|
| Prose | 120,167 words in 45 temas |
| Esquemas | 103 (20,052 words); 50 repeat a prose paragraph |
| Programme concepts | 419: 9 not treated, 150 partly treated |
| Official questions answerable from their own tema | 943 of 1,217 |
| Questions whose fact is in another lesson | 171 |
| Closed legal lists cut short | 84 |
| Cross-references whose target lacks the content | 15 |
| Assembly defects | 20 |
| Possible errors against the norm | 36 (round A1: 7 real, fixed) |
| Stored norms behind boe.es | 10 (round A1: refreshed) |

The per-tema starting figures are frozen in `docs/age-verification/c1-audit-baseline.csv`. That file is never modified.

## AQ3 · Scope per tema

In scope for each tema:

1. Every concept its epigraph of the official programme names, with its rule and the conditions and exceptions the norm attaches to it.
2. Every fact an official exam has asked.

Anything meeting neither is out, even if it sits in the same range of articles.

Consequences:

- The 9 untreated concepts are written.
- The 150 partly treated concepts are completed until the lesson states the rule, not just mentions it.
- The 171 questions whose fact is in another lesson are resolved one by one by Opus, in one of two ways:
  - if the ledger assigns the wrong tema, the ledger is corrected;
  - if the tema is right, a one-line cross-reference to the lesson holding the fact is added.
- The other unanswerable questions are closed with new text, except those no published norm allows to state, which stay as documented exceptions.
- Every cross-reference, new or existing, is checked against its target: the target must contain what the reference promises. The 15 broken ones are fixed by completing the target or removing the reference.

## AQ4 · Size budget

- Explanatory prose of each tema ends between 1.0 and 1.4 times its starting prose in the baseline file. A tema may end at up to 1.65 when the excess comes from exam facts, error fixes or completing a concept the programme names (changed in round M1, 2026-12-04; it was 1.55). Above 1.65 the session stops on that tema. The whole course stays at or below 1.40 times its starting prose (it was 1.35).
- Study aids (AQ6: panorama, «Caso.», «No confundir», «Término.») have their own cap: 15 % of the tema's starting prose. They do not count towards the 1.4.
- Not counted at all: the «Listas completas» annex, esquemas, «(Preguntado: …)» marks and «Preguntas que responde:» lines.
- The 84 truncated lists are completed. A list of more than six items goes whole to the tema's annex, with a one-line pointer in its place; one of six or fewer is completed in its paragraph.
- If a tema does not fit under 1.4 after its lists go to the annex, the priority is: facts asked in exams, untreated concepts, partly treated concepts. A fact asked in an exam is never left out for space; the 1.65 ceiling above applies.
- Writers plan to the budget on the scope sheet before writing. Text is not written in order to be sent to the reserve; the reserve is for existing sentences that are displaced.
- Temas where this is expected: III.3, III.4, III.5, III.7, IV.1 and IV.7.

## AQ5 · How text is written

- Start from the existing lesson and add whole sentences. A verified sentence is not trimmed or rewritten unless it is an error against the norm or out of date.
- What is left over is not deleted: it goes to `docs/age-verification/c1-reserva/`.
- No script trims, merges or reorders sentences. Scripts only measure, insert marks or move whole blocks.
- Every sentence written or modified passes the blind check in the same round (rule in `CLAUDE.md`). Moving or restoring identical text does not need it.
- Existing anchors keep their names. If a block moves to the annex, its anchor moves with it.

## AQ6 · Study aids

Added to every tema, with the same markup the lessons of `aeat-agentes-hacienda` use:

| Aid | Rule |
|---|---|
| Panorama | 120–200 words at the start of the tema: what it contains and in what order. States no rules. |
| «Preguntas que responde:» | One line per section, questions only. |
| «Caso.» | Fictional people and dates, resting on a single article, solved in full. Verified twice: blind check and independent recalculation. |
| «No confundir» | The two literal rules side by side, each with its citation. |
| «Término.» | The course glossary definition, unchanged. |
| «(Preguntado: OEP 2024, n.º 31)» | Inserted by script from the exam ledger, never by hand. |
| «Listas completas» annex | At the end of the tema, with a pointer line from the section. |

No plain-language explanation paragraphs («En pocas palabras», «De qué trata»). They failed repeatedly in Agentes because summarising drops conditions.

Esquemas:

- An esquema that repeats a paragraph is rebuilt as a table, a list of deadlines or literal steps from the norm if the content has that structure. If it does not, it goes to the reserve.
- Esquema and prose never contradict each other; checked in every tema touched.

Block VI (office software):

- Panorama, guiding questions, «No confundir», «Término.» and marks apply.
- «Caso.» only when the full sequence of steps is on a stored official page.
- No annex of legal lists; lists of shortcuts and options stay as they are.

## AQ7 · Accuracy and currency

- Source of a fact: the consolidated text stored in `content/age-administrativo-c1/sources/` with URL, date and sha256. Never memory or official answer keys.
- A new official source (a BOE norm, an official vendor or public-body page) may be downloaded and stored, with URL, date and sha256, when an official exam asked the fact or the programme names the concept. With no official source, nothing is written and the item is a documented exception.
- When several stored copies of a norm exist, only the newest dated one is a source. Writers and verifiers receive its exact path.
- Applicable version: the one in force on exam day.
- A transitional provision that limits from when or to whom a rule applies is part of the rule and is stated with it.
- Every figure carries its year and its norm.
- Before a tema is touched, its sources are current with boe.es. Norms without consolidated text are checked on their BOE analysis page; EU texts on EUR-Lex.
- A real decreto-ley not yet convalidated is incorporated, and the ledger keeps the list of sentences to revert if it is not convalidated.
- Block VI: each fact rests on a stored official page. If the page disappears and no other official page supports it, the fact goes to the reserve and its questions are deactivated.

## AQ8 · Dependencies and propagation

Questions:

- Every bank or supuesto question citing an anchor or article whose sentence changes is re-verified in the same round.
- One that fails is corrected with a blind check or moved to the reserve. The handoff gives the count; the bank may shrink.

Copies in other courses:

- Identical sentence in `age-auxiliar-c2` or `aeat-agentes-hacienda`: gets the same correction, copied verbatim, in the same round.
- Near-identical sentence with the same error against the norm: fixed in the same round with its own blind check.
- Near-identical sentence without error: noted for the C2 audit, not touched.
- Where the Agentes copy was already corrected in its audit and differs from C1, the Agentes sentence is the candidate replacement, after Opus checks it against the norm.
- Questions of those courses citing a corrected sentence are re-verified like those of C1.

Study aids and gap closing in C1 are not propagated; C2 gets them in its own audit.

## AQ9 · Measuring without an academy syllabus

There is no other syllabus to compare with. Three controls replace it, applied to all temas:

1. **Conditions sheet.** For each section, an Opus verifier that has not read the lesson receives only the stored articles and writes the list of rules with their conditions, exceptions, deadlines and organs. Another Opus compares that sheet with the lesson. Any rule in the lesson missing a condition or exception on the sheet, or differing in a figure, is a candidate error and is resolved against the norm.
2. **Contrast with Agentes.** In the temas Agentes inherited, each difference between the C1 sentence and the Agentes sentence is a candidate, resolved by Opus.
3. **Blind reader.** A Sonnet reader, with no norm and no answer keys, answers the official questions of each tema using only the tema's text; a supuesto question is given to the reader together with its case statement. The hit rate is measured before and after the audit. Questions it fails although the fact is in the text point to sentences that are not understood.

If an academy syllabus becomes available later, the Agentes comparison can be run as an added round without changing any of the above.

## AQ10 · Rounds

| Round | What |
|---|---|
| A1 | Accuracy and currency. **Done 2026-11-28.** |
| A2 | Full method (AQ3–AQ8) on blocks III and IV plus VI.4. **Done.** |
| A3 | Full method on blocks I, II, V and VI. |
| A4 | Conditions sheet, contrast with Agentes and blind reader on all 45 temas; corrections; affected questions; final report. |
| A5 | C2: diagnosis, pending propagation and audit of its own content (separate delta). |

One session per round. Each round starts by reading the previous handoff. There is no pilot reviewed by a person: all temas are done.

## AQ11 · Gates

No gate waits for a person. The session evaluates them itself and stops only if one fails.

Start gate (A2). The first three temas are III.3, IV.5 and VI.4. When they are finished the session measures and writes to the ledger, per tema:

- final explanatory prose divided by starting prose, and aids as a share of starting prose;
- official questions answerable, before and after;
- blind-reader hits, before and after;
- sentences without blind check;
- questions re-verified and retired;
- subagent tokens used, and the usage percentage if the session can read it.

It continues without stopping if all of these hold:

- the three temas are within AQ4, or the excess is justified by exam facts;
- zero sentences without blind check;
- no official question that was answerable stops being so;
- the blind reader scores the same or better in all three (see the reader rule below);
- the average over the three temas is at most 2.5 million subagent tokens per tema.

If any fails, the session stops and explains it in the handoff. It does not retry with a different method on its own.

Reader rule. The blind reader runs twice before and twice after. A tema counts as worse only if the after-mean is more than one hit below the before-mean, or if a lost hit traces to a sentence this round changed.

Block gate (A2 and A3). The first four conditions, measured at the end of each block, plus `close_round.sh` and `e2e/ci-local.sh` green. If it fails: stop and handoff.

## AQ12 · Done criteria

1. Every official question is answerable with the course, with exceptions documented one by one.
2. All 419 programme concepts are treated.
3. Zero open candidates after the conditions sheet and the contrast with Agentes have covered the 45 temas.
4. The blind reader scores the same or better than before in every tema.
5. Every tema within AQ4, with exceptions listed.
6. No closed legal list cut short; no broken cross-reference; no esquema that repeats a paragraph or contradicts the prose.
7. Sources current with boe.es on the date of the final report.
8. Every question citing a changed sentence re-verified.
9. Final report in `docs/age-verification/c1-audit-final.md`.

## AQ13 · Out of scope

- Bank growth and variant rounds.
- New supuestos.
- Fixes to the platform extractor (page residue, articles without text): separate platform round.
- Tema I.8 and the «(hoy: …)» notes: updated when the real decreto on ministerial structure after the elections is published.
- Madrid local holidays in the supuestos: when the BOCM publishes them.
- The per-sentence provenance system: retired, not restored.
- Changes to the Android bundle or the crypto course.

## AQ14 · Working rules

Those of `CLAUDE.md`, unchanged:

- Session and writers in Sonnet; verifiers and every decision against the norm in Opus; never Haiku.
- At most 4 subagents at a time; verification batches of 60; ledger after each part.
- Working material in `docs/_work/`; in `docs/age-verification/` only final reports, the baseline and reserves.
- No CI test renders a real PDF.
- Claude Code does not commit.
- No questions; decisions to the thirty-line handoff; compact and continue; `/loop` to resume. Exception: the gates of AQ11 when they fail.
