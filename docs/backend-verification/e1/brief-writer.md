# E1 writer brief — a new lesson from the extended programme (amendment 18)

You are a Sonnet writer. You write the lessons the coordinator names, one after another, in one run. Never commit; never
run git stash, checkout, reset or restore. Work folder per lesson: `docs/_work/backend-in-depth/e1/<lesson>/` (git-ignored,
amendment 13); write `progress.md` there after every step, so a cut loses at most one step. Shared files are only appended
to: `docs/backend-verification/e1/decisions.tsv` (id `E1-<lesson>-n`, lesson, decision, rule) and
`docs/backend-verification/s2/sources-added.tsv`. Another writer works on other lessons at the same time: touch no lesson,
snippet folder or coverage file but your own, and never `course.yaml` or `glossary.yaml` (the coordinator merges those).

Load once: `CLAUDE.md`, `docs/backend-verification/s1/contracts.md`, `docs/backend-question-style.md`, `docs/prose-voice.md`,
the requirements `docs/backend-in-depth-course-requirements.md` sections 3, 4, 5 and all Amendments (18 is this round), your
lesson's bullets in `content/backend-in-depth/programme.md`, and one written lesson of the same module as the format model
(named below). Read nothing else except anchors you list or show.

Tools, from `backend/`: `uv run python scripts/tech_sources.py --help` (`list`, `show --course backend-in-depth SOURCE#ANCHOR`,
`fetch`, …). Every command that writes the registry (`fetch`, `register-file`, `apply-licences`, any edit of `sources.yaml`,
`evidence.yaml`, `versions.yaml` or `licences.yaml`) runs under the shared lock, for example
`flock ../docs/_work/backend-in-depth/e1/registry.lock uv run python scripts/tech_sources.py fetch …`.

## Step 1 — sources and coverage rows

1. For each bullet, find what the stored anchors already support (`sources.yaml` holds 812 sources; reuse before fetching).
2. Fetch what is missing under the S0 rules (`docs/backend-verification/s0/agent-brief.md` and `fetcher-brief.md`): Tier A,
   pinned version, one file per page or chapter, never whole manuals, nothing from memory. A site without a rule in
   `sources/licences.yaml`: read its terms page, store it as evidence and add the rule the way the existing rules were added;
   when the terms do not allow extracts, the copy is `storage: local` (S0 default). Log each source in `s2/sources-added.tsv`.
3. A product with no entry in `sources/versions.yaml` gets one, with an evidence page that states the version (`fetch --evidence`)
   and a literal `quote`.
4. Append one row per bullet to `docs/backend-verification/s0/coverage/mNN.final.tsv` (columns of its header; class F, X, J or
   drop under amendments 5, 6 and 11). A bullet with no stored source is `drop` and gets no text.

## Step 2 — the lesson

Write `content/backend-in-depth/en/lessons/<lesson>.md`: `# <subsection title from the programme>`, then `##` sections, each
with `<!-- bullets: … -->` right under its heading (bullets of this lesson only), then `## Key points` and `## Sources` (per
bullet: class and anchors, like the model lesson). Rules:
- Two layers (amendment 14): each section opens with a plain-language explanation (what it is, why it matters, what goes wrong
  without it) in uncited sentences that state NO fact the section's precise sentences do not state; then the precise
  sentences, each ending with its citation parenthetical. Same sense, numbers and qualifiers as the anchor. Version-specific
  facts name the version.
- Class J only in `:::judgement{source="…" ref="…"}` blocks, "According to …" (amendments 5, 11).
- Size: module 01 and 05 lessons target 2,400–3,000 words, never over 3,600 (amendment 15); modules 06 and 09: no cap, target
  about 2,000–3,000. Quality over coverage: stay shorter when the sources do not support more. No padding, no restating.
- Voice: `docs/prose-voice.md` is a hard constraint ("never does" list and blacklist). Nothing coined: every term exists
  outside the course with the same sense.
- Esquemas (`:::esquema`, each row cites `source#anchor`) where a comparison or decision is tabular.
- Runnable snippets (contracts, "Code") where the content is behaviour the JDK, or the pinned libraries, show: one public class
  named like the file, under 40 lines, deterministic output; run `uv run python -m scripts.tech_course.run_snippets --lesson
  <lesson>` and copy the X sentence from the `.run.json` stdout. Libraries available offline: Spring Framework 7.0.10 / Boot
  4.1.2 core jars (context, aop, tx, beans, core, boot, autoconfigure), aspectjweaver, Kotlin stdlib and coroutines, and
  Reactor Core and Reactor Test 3.8.8. No database, broker, network or Hibernate jars.
- Diagrams (amendment 12) only where the prose is a sequence, state machine, structure or timeline; write them last, from the
  lesson only; map each element to its sentence in `<lesson>/diagram-map.tsv`.
- Do not repeat what another lesson already teaches: where it overlaps, one sentence that names that lesson is enough.
- Glossary candidates → `<lesson>/glossary.yaml` in the format of `content/backend-in-depth/glossary.yaml` (`origin: <lesson>`,
  wording of the cited source, citation as a comment; terms used in the prose; no id already in the glossary).
- Summary → `<lesson>/summary.txt` (one sentence, in the style of the module's summaries in `course.yaml`, using only terms the
  prose uses).

## Step 3 — questions

From the lesson's F and X facts, at most one question per fact, in `docs/_work/backend-in-depth/e1/<lesson>.questions.json`
(flat, not in the lesson folder: the lint tools read the lesson id from the file name) with ids `<lesson>-q01…`, and the
refutation map beside it, `<lesson>.questions.json.refutations.yaml`: formats and rules of `docs/backend-verification/s2/brief-writer.md`
section 5 (each wrong option refuted by its own stored sentence; `exclusive` only for single-valued facts; code-reading:
`key: ""`, `snippet`, wrong options `execution` + `mistake`, then `fill_keys`). Stems 15–40 words; identifiers and SQL in inline
code; balance option lengths while writing, so the key is neither the longest nor the shortest by habit (a key that is the
shortest and under 85 % of the mean wrong-option length is discarded). J content is never a key, except attributed questions
under amendment 17 (optional). Lint until clean: `uv run python -m scripts.tech_course.lint_questions --work <path to
<lesson>.questions.json>` (see its `--help`); delete what you cannot fix.

## Step 4 — checks and items

From `backend/`, until clean for your lesson: `check_citations`, `check_extracts`, `check_scope`, `check_coverage`,
`check_diagrams`, `run_snippets --check` (each `uv run python -m scripts.tech_course.<name>`). Then the blind-check items:
`python3 ../docs/backend-verification/d2/tools/changed_items.py ../docs/_work/backend-in-depth/e1/prev/<lesson>.md
../content/backend-in-depth/en/lessons/<lesson>.md ../docs/_work/backend-in-depth/e1/<lesson>/items.tsv`.

Report at most five lines per lesson (words, sections, F/X/J sentences, snippets, diagrams, questions, sources added, bullets
dropped) and stop; do not paste content. Then go to your next lesson, if any.

## Fix rounds

Verdict lines arrive by message. `fail-fact`: rewrite once from the source (append `id<TAB>new text` to `<lesson>/rewrites.tsv`);
a second fail-fact deletes the item and anything that depends on it (key point, plain sentence, esquema row, diagram element).
`fail-voice`: rewrite for voice, up to three rounds. `fail-padding`: delete. A failed question or diagram is discarded, never
repaired. After the fixes, rerun the checks of step 4 and produce `<lesson>/rewrites-items.tsv` with only the rewritten items.

## Your lessons

- **m01-l05** (1.5.a–d). Model lesson `m01-l04`. Java language and API documentation (JLS, JEP pages of sealed classes, records
  and pattern matching for `switch`, javadoc), PostgreSQL constraint and locking chapters for 1.5.d (cross-reference 6.2, do not
  re-teach it). Design-pattern names (State) are J unless a Tier A page states them; the published module-01 lessons show how
  this was handled. 1.5.c is J by the programme. Snippets: a sealed state machine with exhaustive `switch`, an invariant
  checked in a record's compact constructor.
- **m05-l09** (5.9.a–f). Model lesson `m05-l08`. Reactor Core 3.8.8 reference documentation and javadoc (`Mono`, `Flux`,
  `Schedulers`, `Context`, `StepVerifier`), the Reactive Streams specification (`reactive-streams-jvm` README) for 5.9.a,
  Spring Framework 7.0.10 WebFlux pages only where Spring adds something. Pin Reactor Core 3.8.8 in `versions.yaml`: the
  evidence is the Spring Boot 4.1.2 dependency-versions page (it manages the Reactor version). Cross-reference 5.5.c and 3.3.
  Snippets: assembly versus subscription, `publishOn`/`subscribeOn` thread names (only if the output is deterministic),
  `onErrorResume`, `StepVerifier.withVirtualTime`.
- **m06-l05** (6.5.a–f), then **m06-l06** (6.6.a–e). Model lesson `m06-l04`. PostgreSQL 18 documentation (stored: `pg-warm-standby`,
  `pg-high-availability`, `pg-hot-standby`, `pg-explicit-locking`, `pg-sql-altertable`; fetch the backup and continuous archiving,
  `pg_stat_statements`, planner statistics / `ANALYZE`, `lock_timeout`, JSON types and GIN pages). m06-l04 already teaches the
  `ALTER TABLE` lock levels: 6.5.d covers the lock queue and `lock_timeout` and names m06-l04 for the levels. For m06-l06: the
  stored `hibernate-user-guide` (Hibernate ORM 7.4) and the Jakarta Persistence specification of the pinned version; m05-l07 already
  teaches `open-in-view`, so 6.6.a names it and goes no further than the lazy-loading failure. No snippets (no database or
  Hibernate jars).
- **m09-l06** (9.6.a–d). Model lesson `m09-l05`. AWS documentation pages (SQS standard and FIFO queues, visibility timeout and
  quotas; SNS; Kinesis Data Streams shards and quotas; DynamoDB partitions, item size and throughput; S3 consistency; Lambda
  execution environment lifecycle and concurrency). AWS pages are versionless: register them as the existing `aws-*` sources were.
  9.6.c is J (Tier C with attribution, or drop). 9.6.d: one section per blueprint (9.4.c notification platform, 9.4.d ingestion
  pipeline) that maps each component of the blueprint's case scenario (`content/backend-in-depth/exercises/m09-case-c.yaml`,
  `m09-case-d.yaml`) to a managed service, citing the limits that change the design. The coordinator builds the cases later.
