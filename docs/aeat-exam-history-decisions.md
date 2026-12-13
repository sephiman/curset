# Agentes: «Qué cae más» exam-history page — decisions

Added 2026-12-13. Mechanism and endpoints are in the README («Exam history»); this file keeps the
decisions behind it.

## Why

Feedback: the course holds all the information instead of what is most likely to come up. The answer
is the official past exams, which the course already holds as `ofi-conv*` exercises, plus the stable
programme. The page is a study guide on top of the lessons, which were summarised afterwards (see «Summary syllabus» below). This follows
`aeat-agentes-course-requirements.md`: exam history decides depth and order, never presence.

## Decisions

- **Form.** A page of its own, linked from the course landing: a heat map of 32 temas × 7
  first-exercise questionnaires. Each non-zero cell opens the questions that exam asked on that tema.
- **Scope of years.** OEP 2020 and 2021 are shown and not added; the total column is OEP 2022, 2022
  extraordinario, 2023, 2024 and 2025 (`counted: true`). Years before 2020 are out.
- **Second exercise out.** The supuestos papers exist, but the course deliberately has no practice or
  key for them (R6.3), so they are not marked per tema.
- **Data source.** `content/aeat-agentes-hacienda/exam-history.yaml`, generated from
  `docs/aeat-official-exams-ledger.md` by `backend/scripts/build_aeat_exam_history.py`. `docs/age-verification/`
  is git-ignored, so the runtime never reads it; a test fails when the file and the ledger disagree.
- **Withheld questions.** `anulada` and `norma modificada` questions are not in the exercises. Cells
  say how many are missing and why, so shown + withheld always equals the cell count. Questions
  outside the 2025 programme (28 in total) are reported apart.
- **Tema → lesson.** By convention (I.n = `m01-lNN`, II.n = `m02-lNN`, III.n = `m03-lNN`); the loader
  validates against the manifest.

## Known limits

- The answers travel in the API payload and only the UI hides them until «Ver respuesta». Fix if it
  matters: fetch the key with a second request on click.
- «Cuestionario» names the official exams here and the course's own quizzes elsewhere in the ES
  bundle. Rename one if it confuses.
- Not checked in a browser, mobile especially.
- The ES/EN strings reworded after the second blind check have not had a third.
- The ledger's tema per question is a ledger decision, arguable in places: good for comparing temas,
  not for measuring to the decimal.
- The 2026 convocatoria is not published as of 2026-12-09 (BOE-A-2026-24530 is a laboral
  promoción-interna call, not Agentes). If the programme changes, the counts per tema must be redone.

## Summary syllabus (2026-12-13)

The same feedback, applied to the lessons: the 32 temas of bloques I–III were rewritten to explain
what the exam asks and fold the rest. Requirements v1.6 (R4.10, R4.11) record the shape.

- **Size.** Visible text is about 185,000 words, against 447,000 before; about 174,000 more are folded.
  The target was 130,000–160,000. Lists the exam asks stay whole on view and no sentence drops a
  condition, so several lessons run over their estimate (III.4, III.19 and III.3 most).
- **Folded blocks.** `:::norma{title="…"}`, closed on the web, printed after the lesson body in the PDF,
  outside reading time and the lesson index. Citations inside them anchor like prose.
- **Label.** «Detalle de la norma», not «Texto de la norma». An audit against the BOE copies found
  about 400 long paragraphs in the blocks that are earlier verified course wording, not literal norm
  text. Making them literal is a separate round; the list is in
  `docs/_work/aeat-summary/scratch/norma-literal.tsv` (git-ignored).
- **Visible layer answers the exam.** Every vigente official question is answerable without opening a
  block. No fact is taken from an official exam key.
- **Lesson shape.** A short overview, the body, «Lo que más cae» (at most eight facts, each a sentence
  copied from the visible text that stands on its own) and «Normativa», which lists exactly what the
  lesson cites.
- **Dropped.** The «Anexo: listas completas» (its lists now fold), the «Preguntas que responde» lines,
  tables that repeated the prose, and cases and «No confundir» that restated a rule.
- **«Preguntado» marks.** Only in visible text, never in folded blocks or «Lo que más cae». There are
  351 now, against 573 before, because part of what was asked is now folded or reworded.
- **Checks.** Every new or changed sentence passed a blind check by a verifier that did not write it.
  The one exception is a citation, «(art. 40.3 LIS)» in III.6, which was added exactly as the verifier
  asked and was not re-checked.
- **Archive.** The previous lessons are in git history and in
  `docs/age-verification/aeat/reserve/summary-2026-12/` (git-ignored).
- **Open gaps.** No course norm states the rule behind conv2021-13 (Ley 37/2007 is outside the
  normativa), conv2021-68, conv2021-71, conv2022-56 and conv2023-92. The stale «convalidación
  pendiente» on RDL 31/2026 still needs a course-wide fix.

## Related, not done

A read-only look at C1 and C2 (from their ledgers) found the same kind of data: C1 is concentrated
(III.3 + III.4 = 18 % of questions) and C2 has psicotécnicos at 27 %. Cutting text there is harder
than here; the cheap step is the same heat map. Nothing was started.
