# Ledger de exámenes oficiales — Administrativo del Estado (C1), ingreso libre

Round R0a, 2026-10-16. Input for the "Exámenes oficiales" practice set (requirements R5.5). The set is not built here.

Columns: **Nº** as numbered by position in the questionnaire. **Tema**: the 2025 programme (`sources/programa.md`), as `bloque.tema`; a second tema in brackets when the choice is debatable. **Estado**: see below. **Clave**: as printed on the definitive answer sheet. **Nota de clave**: «Clave oficial discutida» and the reason, or the «c Modificada» caveat. **Nota**: why a question is excluded or doubtful, the current name or label the practice set shows, errata in the official text, and the modelo A question a modelo B question repeats.

Estado (requirements v1.3, R5.5):

- `vigente`: enters the practice set with the official key, no note.
- `vigente-con-nota`: enters the set with the official key and a visible note. The note is one of three kinds. «Clave oficial discutida» means the key is not supported by the norm text or is not unique. «Denominación actual» gives the current name of an organ the key names; the answer is right within the dated case. «Etiqueta actual» gives the current Windows 11 / Microsoft 365 label of a feature that still exists. The three conv2022 «c Modificada» keys are also here.
- `norma modificada: art. X`, `función retirada`, `fuera de temario`: excluded from the set, with the reason. «(cambio-pendiente, desde DD-MM-YYYY)» marks a change already published that takes effect before the next exam, with its effective date (R3.5). A note «Revisado R1 frente a …: la clave se mantiene.» records a question checked in round R1 against a pending change whose key holds.
- `dudosa`: could not be settled; excluded from the set.
- `anulada`: voided on the definitive answer sheet; not in the set.

Status was checked against the consolidated texts on boe.es as of 2026-10-16, and ofimática against Windows 11 and Microsoft 365 desktop (Anexo III 2.1). Official keys are never a source of facts for authored questions (R5.5): authored questions cite the norm text only.

**Naming.** The files `conv2020_*` are the OEP 2020 exams (convocatoria 2020, cuestionario "19 ADVO-LI", sat in 2022): the answer sheets print "Oferta de Empleo Público de 2020". The set is «programa anterior» (R3.4): it goes into the practice set, filtered as above, but never into tema counts.

**Exam dates.** No questionnaire prints the date of the exam. The 2025 dates come from the file names and requirement R3.4; the others give the PDF creation date only as a hint.

## Summary

| Questionnaire | Questions | vigente | vigente-con-nota | anulada | norma modificada | función retirada | dudosa | fuera de temario |
|---|---|---|---|---|---|---|---|---|
| conv2025_A | 125 | 117 | 1 | 6 | 0 | 0 | 0 | 1 |
| conv2025_B | 125 | 117 | 1 | 6 | 0 | 0 | 0 | 1 |
| conv2025_X | 125 | 119 | 3 | 1 | 0 | 0 | 0 | 2 |
| conv2024_A | 125 | 116 | 1 | 5 | 1 | 1 | 0 | 1 |
| conv2024_B | 125 | 116 | 1 | 5 | 1 | 1 | 0 | 1 |
| conv2024_X | 125 | 109 | 11 | 1 | 1 | 2 | 0 | 1 |
| conv2022 | 125 | 105 | 9 | 5 | 2 | 2 | 0 | 2 |
| conv2022_X | 125 | 109 | 8 | 4 | 0 | 0 | 1 | 3 |
| conv2020 | 125 | 105 | 5 | 7 | 3 | 3 | 0 | 2 |
| conv2020_X | 125 | 114 | 6 | 0 | 2 | 3 | 0 | 0 |
| **Total** | 1250 | 1117 | 46 | 40 | 10 | 12 | 1 | 24 |

Modelo B repeats modelo A in a different order (supuestos I and II swapped, two stems with minor wording changes in 2024), so its counts duplicate modelo A's.

Round R1 (2026-10-16) re-checked every question resting on a precept of the 12 `cambio-pendiente` norms of `sources/normativa.yaml`. One question is excluded for that reason (conv2020_X P1 17, already `norma modificada` in R0a, now dated). Five rows (three distinct questions) keep their key and carry a «Revisado R1» note. The counts above are unchanged.

Round R2, bloque VI (2026-10-17), checked four ofimática rows against the Microsoft pages saved under `content/age-administrativo-c1/sources/otros/`. conv2025_X P1 66 becomes «Clave oficial discutida» (`ms-outlook-buscar.html`: number strings under five digits are ignored). conv2024_X P1 65 keeps «Clave oficial discutida» and now cites the same page (prefix matching gives option a). conv2025_X P1 reserva 2 drops its note and becomes `vigente` with a «Revisado» note (`ms-access-graficos.html` lists word clouds). conv2020 P1 44 becomes `vigente`: the label is still «Acerca de» (`ms-win-version.html`), not «Información». The counts above include these changes.

Round R2b (2026-10-17) classified conv2024_X P1 48 as «Clave oficial discutida»: `ms-win-idioma.html` makes the speech language follow the display language, while the key d says the display, speech and keyboard languages can differ. It was listed before as «Sin fuente oficial» in the theory ledger; the page is the reason, so it is a disputed key. The same round classified conv2024_X sup. I 4 as «Clave oficial discutida» (arts. 43.2.b), 62 and 63.1.a) LGP give the transfer 220 → 202 to Hacienda, not to the ministry's own minister; candidate since bloque V), and dropped the note on conv2025_A/B sup. I 16, which art. 114.12 RDL 6/2023 supports (fifteen días naturales). The counts above include these changes.

Currency audit 2026-11 (2026-11-05): RDL 31/2026 (BOE-A-2026-21872) changes LGSS, RDL 4/2000, TRLCPE and ET. Every official question of IV.5, IV.7, IV.8, IV.9 and of the other temas naming those norms was re-read blind against the new texts (`docs/age-verification/audit-2026-11/questions.md`): none has its key or a distractor on a changed precept, so no status changes; the counts above stand. The Ley 4/2026 «Revisado R1» notes stay as written: the law has been in force since 23-10-2026 and those keys hold.

Round OEP 2026 (2026-12-08): 24 questions on topics that left the programme with BOE-A-2026-24839 (VI.2, VI.6 and VI.8: Copilot, Access import/export, the origin of Internet and its protocols and services) got the status `fuera de temario (programa 2026)` and left the official sets; the Summary counts above include them. Classified by an opus judge per question (verdicts in `docs/_work/oep2026/official-*.verdict.json`).

## conv2025_A — Convocatoria 2025 — ejercicio único, modelo A

- Fecha del examen: 23-05-2026 (del nombre del fichero y del requisito R3.4; el cuestionario no imprime fecha).
- Cuestionario: `sources/examenes-oficiales/2026-05-23_conv2025_modeloA_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/2026-05-23_conv2025_modeloA_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | d |  |  |
| 2 | I.2 | vigente | d |  |  |
| 3 | I.3 | vigente | a |  |  |
| 4 | I.4 | vigente | d |  | Errata: la opción clave omite «General» en «Consejo General del Poder Judicial». |
| 5 | I.5 | vigente | a |  |  |
| 6 | I.6 | vigente | a |  |  |
| 7 | I.7 | vigente | a |  |  |
| 8 | I.8 | vigente | b |  |  |
| 9 | I.9 (o I.8) | vigente | c |  |  |
| 10 | I.10 | vigente | c |  |  |
| 11 | I.11 | vigente | c |  |  |
| 12 | II.1 | vigente | c |  |  |
| 13 | II.2 | vigente | d |  |  |
| 14 | II.3 | vigente | d |  |  |
| 15 | II.4 | vigente | d |  |  |
| 16 | III.1 | vigente | b |  |  |
| 17 | III.2 | vigente | c |  |  |
| 18 | III.3 | vigente | d |  |  |
| 19 | III.3 | vigente | d |  |  |
| 20 | III.4 | vigente | d |  |  |
| 21 | III.5 (o V.6) | vigente | c |  | Revisado R1 frente a la Ley 4/2026 (en vigor 23-10-2026): la clave se mantiene. La ley añade al art. 2.4 la letra j) (ayudas económicas de emergencia o urgencia social); ninguna opción la recoge y la letra g) sigue igual. |
| 22 | III.6 | vigente | b |  |  |
| 23 | III.7 | vigente | a |  |  |
| 24 | IV.1 | anulada | ANULADA |  |  |
| 25 | IV.3 (o IV.2) | vigente | c |  |  |
| 26 | IV.4 | vigente | d |  |  |
| 27 | IV.3 | vigente | d |  |  |
| 28 | IV.4 | vigente | b |  |  |
| 29 | IV.5 | vigente | a |  |  |
| 30 | IV.6 | vigente | a |  |  |
| 31 | IV.7 | vigente | c |  |  |
| 32 | IV.8 | vigente | d |  |  |
| 33 | IV.9 | vigente | c |  |  |
| 34 | V.1 | vigente | c |  |  |
| 35 | V.2 | vigente | a |  |  |
| 36 | V.3 | vigente | b |  |  |
| 37 | V.4 | vigente | a |  |  |
| 38 | V.5 | vigente | a |  |  |
| 39 | V.3 (o V.6) | vigente | c |  |  |
| 40 | V.6 (o III.5) | vigente | c |  |  |
| 41 | VI.1 | vigente | a |  |  |
| 42 | VI.1 | vigente | c |  |  |
| 43 | VI.1 | vigente | d |  |  |
| 44 | VI.1 | vigente | d |  |  |
| 45 | VI.2 | vigente-con-nota | b |  | Etiqueta actual: en Windows 11, «Centro de notificaciones» (se abre desde la fecha y hora de la barra de tareas); «Centro de actividades» es el nombre de Windows 10. |
| 46 | VI.2 | vigente | a |  |  |
| 47 | VI.2 (o VI.3) | vigente | c |  |  |
| 48 | VI.3 | vigente | b |  |  |
| 49 | VI.3 | vigente | b |  |  |
| 50 | VI.3 | vigente | c |  |  |
| 51 | VI.4 | vigente | a |  |  |
| 52 | VI.4 | vigente | b |  |  |
| 53 | VI.4 | vigente | c |  |  |
| 54 | VI.4 | vigente | d |  |  |
| 55 | VI.5 | vigente | d |  |  |
| 56 | VI.5 | vigente | d |  |  |
| 57 | VI.5 | vigente | d |  |  |
| 58 | VI.5 | vigente | a |  |  |
| 59 | VI.6 | vigente | c |  |  |
| 60 | VI.6 | vigente | c |  |  |
| 61 | VI.6 | vigente | b |  |  |
| 62 | VI.6 | vigente | a |  |  |
| 63 | VI.7 (o VI.8) | anulada | ANULADA |  |  |
| 64 | VI.7 | anulada | ANULADA |  |  |
| 65 | VI.7 | vigente | d |  |  |
| 66 | VI.7 | vigente | d |  |  |
| 67 | VI.8 (o VI.2) | vigente | d |  |  |
| 68 | VI.8 | fuera de temario (programa 2026) | c |  |  |
| 69 | VI.8 (o VI.1) | vigente | b |  |  |
| 70 | VI.1 | vigente | b |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | V.3 (o V.6) | vigente | a |  |  |
| 2 | VI.6 | vigente | a |  |  |
| 3 | I.11 | vigente | d |  |  |
| 4 | III.2 | vigente | a |  |  |
| 5 | I.5 | vigente | c |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | b |  |  |
| 2 | III.3 | vigente | b |  | Errata: el enunciado da a la Ley 39/2015 el título de la Ley 40/2015. |
| 3 | III.3 | vigente | d |  |  |
| 4 | III.3 | vigente | b |  |  |
| 5 | III.3 | vigente | a |  |  |
| 6 | II.1 | vigente | d |  |  |
| 7 | III.4 | vigente | a |  |  |
| 8 | V.2 (o V.5) | vigente | d |  | Revisado A4b frente al art. 63 de la Resolución de 20 de enero de 2014 (inversión que pone el bien en un estado de uso que aumente su eficacia; concepto 630): la clave se mantiene. Es la única opción del capítulo 6; la Resolución no nombra las obras de accesibilidad. |
| 9 | III.4 | vigente | d |  |  |
| 10 | III.4 (o V.6) | vigente | c |  |  |
| 11 | V.2 | vigente | b |  |  |
| 12 | V.2 | vigente | b |  |  |
| 13 | V.3 | vigente | a |  |  |
| 14 | IV.5 | vigente | a |  |  |
| 15 | IV.4 | vigente | c |  |  |
| 16 | IV.4 (o IV.3) | vigente | b |  | Revisado R2b frente al art. 114.12 RDL 6/2023 (toma de posesión del personal funcionario de carrera dentro de quince días naturales): la clave se mantiene. |
| 17 | IV.5 | vigente | c |  | Revisado R1 frente a la Ley 4/2026 (en vigor 23-10-2026): la clave se mantiene. La ley solo cambia la letra e) del art. 49 del TREBEP; el preaviso de quince días no cambia. |
| 18 | IV.5 | vigente | c |  |  |
| 19 | IV.4 | vigente | d |  |  |
| 20 | IV.5 | vigente | c |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | c |  |  |
| 2 | V.4 | anulada | ANULADA |  |  |
| 3 | IV.3 (o IV.1) | vigente | b |  |  |
| 4 | V.3 | vigente | a |  |  |
| 5 | II.1 | vigente | c |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | vigente | c |  |  |
| 2 | III.4 | vigente | d |  |  |
| 3 | V.2 (o V.5) | anulada | ANULADA |  |  |
| 4 | III.4 | vigente | a |  |  |
| 5 | III.4 | vigente | b |  |  |
| 6 | III.4 | vigente | a |  |  |
| 7 | III.4 | vigente | d |  |  |
| 8 | V.3 | vigente | a |  |  |
| 9 | III.4 | vigente | b |  |  |
| 10 | V.2 | vigente | c |  |  |
| 11 | V.2 | vigente | c |  |  |
| 12 | V.2 | vigente | c |  |  |
| 13 | III.3 (o III.5) | vigente | c |  |  |
| 14 | III.3 (o III.5) | vigente | b |  |  |
| 15 | IV.8 | vigente | a |  |  |
| 16 | IV.5 | vigente | c |  |  |
| 17 | IV.5 (o III.7) | vigente | b |  |  |
| 18 | IV.5 | vigente | d |  |  |
| 19 | III.3 (o IV.5) | vigente | a |  |  |
| 20 | IV.5 | vigente | c |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | anulada | ANULADA |  |  |
| 2 | IV.5 | vigente | b |  |  |
| 3 | V.2 (o V.5) | vigente | a |  |  |
| 4 | V.3 (o III.4) | vigente | c |  |  |
| 5 | III.4 | vigente | b |  |  |

## conv2025_B — Convocatoria 2025 — ejercicio único, modelo B

- Fecha del examen: 23-05-2026 (ídem).
- Cuestionario: `sources/examenes-oficiales/2026-05-23_conv2025_modeloB_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/2026-05-23_conv2025_modeloB_plantilla-definitiva.pdf`.
- Misprint: part 1 numbers question 65 as "66" (two questions numbered 66). Numbered by position here; the answer sheet confirms it.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.3 | vigente | a |  | = modelo A P1 3 |
| 2 | I.1 | vigente | d |  | = modelo A P1 1 |
| 3 | I.4 | vigente | d |  | Errata: la opción clave omite «General» en «Consejo General del Poder Judicial». = modelo A P1 4 |
| 4 | I.2 | vigente | d |  | = modelo A P1 2 |
| 5 | I.7 | vigente | a |  | = modelo A P1 7 |
| 6 | I.5 | vigente | a |  | = modelo A P1 5 |
| 7 | I.8 | vigente | b |  | = modelo A P1 8 |
| 8 | I.6 | vigente | a |  | = modelo A P1 6 |
| 9 | I.10 | vigente | c |  | = modelo A P1 10 |
| 10 | I.9 (o I.8) | vigente | c |  | = modelo A P1 9 |
| 11 | I.11 | vigente | c |  | = modelo A P1 11 |
| 12 | II.3 | vigente | d |  | = modelo A P1 14 |
| 13 | II.1 | vigente | c |  | = modelo A P1 12 |
| 14 | II.4 | vigente | d |  | = modelo A P1 15 |
| 15 | II.2 | vigente | d |  | = modelo A P1 13 |
| 16 | III.1 | vigente | b |  | = modelo A P1 16 |
| 17 | III.3 | vigente | d |  | = modelo A P1 18 |
| 18 | III.3 | vigente | d |  | = modelo A P1 19 |
| 19 | III.2 | vigente | c |  | = modelo A P1 17 |
| 20 | III.7 | vigente | a |  | = modelo A P1 23 |
| 21 | III.5 (o V.6) | vigente | c |  | = modelo A P1 21. Revisado R1 frente a la Ley 4/2026 (en vigor 23-10-2026): la clave se mantiene. La ley añade al art. 2.4 la letra j) (ayudas económicas de emergencia o urgencia social); ninguna opción la recoge y la letra g) sigue igual. |
| 22 | III.4 | vigente | d |  | = modelo A P1 20 |
| 23 | III.6 | vigente | b |  | = modelo A P1 22 |
| 24 | IV.4 | vigente | d |  | = modelo A P1 26 |
| 25 | IV.3 | vigente | d |  | = modelo A P1 27 |
| 26 | IV.1 | anulada | ANULADA |  | = modelo A P1 24 |
| 27 | IV.3 (o IV.2) | vigente | c |  | = modelo A P1 25 |
| 28 | IV.6 | vigente | a |  | = modelo A P1 30 |
| 29 | IV.5 | vigente | a |  | = modelo A P1 29 |
| 30 | IV.4 | vigente | b |  | = modelo A P1 28 |
| 31 | IV.9 | vigente | c |  | = modelo A P1 33 |
| 32 | IV.8 | vigente | d |  | = modelo A P1 32 |
| 33 | IV.7 | vigente | c |  | = modelo A P1 31 |
| 34 | V.3 | vigente | b |  | = modelo A P1 36 |
| 35 | V.2 | vigente | a |  | = modelo A P1 35 |
| 36 | V.1 | vigente | c |  | = modelo A P1 34 |
| 37 | V.3 (o V.6) | vigente | c |  | = modelo A P1 39 |
| 38 | V.4 | vigente | a |  | = modelo A P1 37 |
| 39 | V.5 | vigente | a |  | = modelo A P1 38 |
| 40 | V.6 (o III.5) | vigente | c |  | = modelo A P1 40 |
| 41 | VI.1 | vigente | d |  | = modelo A P1 44 |
| 42 | VI.1 | vigente | d |  | = modelo A P1 43 |
| 43 | VI.1 | vigente | c |  | = modelo A P1 42 |
| 44 | VI.1 | vigente | a |  | = modelo A P1 41 |
| 45 | VI.2 | vigente-con-nota | b |  | Etiqueta actual: en Windows 11, «Centro de notificaciones» (se abre desde la fecha y hora de la barra de tareas); «Centro de actividades» es el nombre de Windows 10. = modelo A P1 45 |
| 46 | VI.2 | vigente | a |  | = modelo A P1 46 |
| 47 | VI.2 (o VI.3) | vigente | c |  | = modelo A P1 47 |
| 48 | VI.3 | vigente | c |  | = modelo A P1 50 |
| 49 | VI.3 | vigente | b |  | = modelo A P1 49 |
| 50 | VI.3 | vigente | b |  | = modelo A P1 48 |
| 51 | VI.4 | vigente | a |  | = modelo A P1 51 |
| 52 | VI.4 | vigente | b |  | = modelo A P1 52 |
| 53 | VI.4 | vigente | c |  | = modelo A P1 53 |
| 54 | VI.4 | vigente | d |  | = modelo A P1 54 |
| 55 | VI.5 | vigente | a |  | = modelo A P1 58 |
| 56 | VI.5 | vigente | d |  | = modelo A P1 57 |
| 57 | VI.5 | vigente | d |  | = modelo A P1 56 |
| 58 | VI.5 | vigente | d |  | = modelo A P1 55 |
| 59 | VI.6 | vigente | c |  | = modelo A P1 59 |
| 60 | VI.6 | vigente | c |  | = modelo A P1 60 |
| 61 | VI.6 | vigente | b |  | = modelo A P1 61 |
| 62 | VI.6 | vigente | a |  | = modelo A P1 62 |
| 63 | VI.7 | vigente | d |  | = modelo A P1 66 |
| 64 | VI.7 | vigente | d |  | = modelo A P1 65 |
| 65 | VI.7 | anulada | ANULADA |  | Errata del cuestionario: impresa como «66» (hay dos preguntas 66); la plantilla la da como «65. ANULADA (en el cuestionario aparece como pregunta 66)». Se numera por posición. = modelo A P1 64 |
| 66 | VI.7 (o VI.8) | anulada | ANULADA |  | = modelo A P1 63 |
| 67 | VI.8 (o VI.2) | vigente | d |  | = modelo A P1 67 |
| 68 | VI.8 | fuera de temario (programa 2026) | c |  | = modelo A P1 68 |
| 69 | VI.1 | vigente | b |  | = modelo A P1 70 |
| 70 | VI.8 (o VI.1) | vigente | b |  | = modelo A P1 69 |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | V.3 (o V.6) | vigente | a |  | = modelo A P1R 1 |
| 2 | VI.6 | vigente | a |  | = modelo A P1R 2 |
| 3 | I.11 | vigente | d |  | = modelo A P1R 3 |
| 4 | III.2 | vigente | a |  | = modelo A P1R 4 |
| 5 | I.5 | vigente | c |  | = modelo A P1R 5 |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | vigente | c |  | = modelo A S2 1 |
| 2 | III.4 | vigente | d |  | = modelo A S2 2 |
| 3 | V.2 (o V.5) | anulada | ANULADA |  | = modelo A S2 3 |
| 4 | III.4 | vigente | a |  | = modelo A S2 4 |
| 5 | III.4 | vigente | b |  | = modelo A S2 5 |
| 6 | III.4 | vigente | a |  | = modelo A S2 6 |
| 7 | III.4 | vigente | d |  | = modelo A S2 7 |
| 8 | V.3 | vigente | a |  | = modelo A S2 8 |
| 9 | III.4 | vigente | b |  | = modelo A S2 9 |
| 10 | V.2 | vigente | c |  | = modelo A S2 10 |
| 11 | V.2 | vigente | c |  | = modelo A S2 11 |
| 12 | V.2 | vigente | c |  | = modelo A S2 12 |
| 13 | III.3 (o III.5) | vigente | c |  | = modelo A S2 13 |
| 14 | III.3 (o III.5) | vigente | b |  | = modelo A S2 14 |
| 15 | IV.8 | vigente | a |  | = modelo A S2 15 |
| 16 | IV.5 | vigente | c |  | = modelo A S2 16 |
| 17 | IV.5 (o III.7) | vigente | b |  | = modelo A S2 17 |
| 18 | IV.5 | vigente | d |  | = modelo A S2 18 |
| 19 | III.3 (o IV.5) | vigente | a |  | = modelo A S2 19 |
| 20 | IV.5 | vigente | c |  | = modelo A S2 20 |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | anulada | ANULADA |  | = modelo A S2R 1 |
| 2 | IV.5 | vigente | b |  | = modelo A S2R 2 |
| 3 | V.2 (o V.5) | vigente | a |  | = modelo A S2R 3 |
| 4 | V.3 (o III.4) | vigente | c |  | = modelo A S2R 4 |
| 5 | III.4 | vigente | b |  | = modelo A S2R 5 |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | b |  | = modelo A S1 1 |
| 2 | III.3 | vigente | b |  | Errata: el enunciado da a la Ley 39/2015 el título de la Ley 40/2015. = modelo A S1 2 |
| 3 | III.3 | vigente | d |  | = modelo A S1 3 |
| 4 | III.3 | vigente | b |  | = modelo A S1 4 |
| 5 | III.3 | vigente | a |  | = modelo A S1 5 |
| 6 | II.1 | vigente | d |  | = modelo A S1 6 |
| 7 | III.4 | vigente | a |  | = modelo A S1 7 |
| 8 | V.2 (o V.5) | vigente | d |  | = modelo A S1 8. Revisado A4b frente al art. 63 de la Resolución de 20 de enero de 2014 (inversión que pone el bien en un estado de uso que aumente su eficacia; concepto 630): la clave se mantiene. Es la única opción del capítulo 6; la Resolución no nombra las obras de accesibilidad. |
| 9 | III.4 | vigente | d |  | = modelo A S1 9 |
| 10 | III.4 (o V.6) | vigente | c |  | = modelo A S1 10 |
| 11 | V.2 | vigente | b |  | = modelo A S1 11 |
| 12 | V.2 | vigente | b |  | = modelo A S1 12 |
| 13 | V.3 | vigente | a |  | = modelo A S1 13 |
| 14 | IV.5 | vigente | a |  | = modelo A S1 14 |
| 15 | IV.4 | vigente | c |  | = modelo A S1 15 |
| 16 | IV.4 (o IV.3) | vigente | b |  | Revisado R2b frente al art. 114.12 RDL 6/2023 (toma de posesión del personal funcionario de carrera dentro de quince días naturales): la clave se mantiene. = modelo A S1 16 |
| 17 | IV.5 | vigente | c |  | = modelo A S1 17. Revisado R1 frente a la Ley 4/2026 (en vigor 23-10-2026): la clave se mantiene. La ley solo cambia la letra e) del art. 49 del TREBEP; el preaviso de quince días no cambia. |
| 18 | IV.5 | vigente | c |  | = modelo A S1 18 |
| 19 | IV.4 | vigente | d |  | = modelo A S1 19 |
| 20 | IV.5 | vigente | c |  | = modelo A S1 20 |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | c |  | = modelo A S1R 1 |
| 2 | V.4 | anulada | ANULADA |  | = modelo A S1R 2 |
| 3 | IV.3 (o IV.1) | vigente | b |  | = modelo A S1R 3 |
| 4 | V.3 | vigente | a |  | = modelo A S1R 4 |
| 5 | II.1 | vigente | c |  | = modelo A S1R 5 |

## conv2025_X — Convocatoria 2025 — llamamiento extraordinario

- Fecha del examen: 24-07-2026 (del nombre del fichero; el cuestionario no imprime fecha).
- Cuestionario: `sources/examenes-oficiales/2026-07-24_conv2025_extraordinario_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/2026-07-24_conv2025_extraordinario_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | b |  |  |
| 2 | I.2 | vigente | a |  |  |
| 3 | I.3 | vigente | a |  |  |
| 4 | I.4 | vigente | b |  |  |
| 5 | I.5 | vigente | d |  |  |
| 6 | I.6 | vigente | a |  |  |
| 7 | I.7 | vigente | b |  |  |
| 8 | I.8 | vigente | a |  |  |
| 9 | I.9 | vigente | c |  |  |
| 10 | I.9 | vigente | a |  |  |
| 11 | I.10 | vigente | b |  |  |
| 12 | I.11 | vigente | a |  |  |
| 13 | II.1 | vigente | d |  |  |
| 14 | II.2 | vigente | b |  |  |
| 15 | II.2 | vigente | a |  |  |
| 16 | II.3 | vigente | b |  |  |
| 17 | II.4 | vigente | a |  |  |
| 18 | II.4 | vigente | a |  |  |
| 19 | I.1 (o I.3) | vigente | d |  |  |
| 20 | III.2 | vigente | b |  |  |
| 21 | III.4 | vigente | a |  |  |
| 22 | III.4 | vigente | b |  |  |
| 23 | III.3 | vigente | b |  |  |
| 24 | III.6 | vigente | a |  |  |
| 25 | III.7 | vigente | d |  |  |
| 26 | IV.3 | vigente | b |  |  |
| 27 | IV.1 | vigente | c |  |  |
| 28 | IV.2 | vigente | c |  |  |
| 29 | I.1 | vigente | c |  |  |
| 30 | IV.4 | vigente | b |  |  |
| 31 | IV.5 | vigente | b |  |  |
| 32 | IV.6 | vigente | c |  |  |
| 33 | IV.7 | vigente | c |  |  |
| 34 | IV.8 | vigente | c |  |  |
| 35 | IV.9 | vigente | c |  |  |
| 36 | V.3 | vigente | a |  |  |
| 37 | V.3 | vigente | b |  |  |
| 38 | V.4 | vigente | d |  |  |
| 39 | V.5 | vigente | d |  |  |
| 40 | V.3 (o V.5) | vigente | d |  |  |
| 41 | VI.1 | vigente | c |  |  |
| 42 | VI.1 | vigente | b |  |  |
| 43 | VI.1 | vigente | a |  |  |
| 44 | VI.2 | vigente | a |  |  |
| 45 | VI.2 | vigente | a |  |  |
| 46 | VI.3 | vigente | c |  |  |
| 47 | VI.2 (o VI.3) | vigente | b |  |  |
| 48 | VI.3 | vigente | c |  |  |
| 49 | VI.3 | vigente | c |  |  |
| 50 | VI.3 | vigente | a |  |  |
| 51 | VI.4 | vigente | b |  |  |
| 52 | VI.4 | vigente | b |  |  |
| 53 | VI.4 | vigente-con-nota | b | Clave oficial discutida: la coautoría de Word no «fusiona a nivel de párrafo» en sentido estricto; la clave es la opción menos inexacta, y la pregunta es de Word para la web, no de la versión de escritorio que fija la convocatoria. |  |
| 54 | VI.4 | vigente | a |  |  |
| 55 | VI.4 | vigente-con-nota | b | Clave oficial discutida: .dotm se distingue por admitir macros; las personalizaciones de la interfaz también pueden guardarse en una plantilla .dotx. |  |
| 56 | VI.5 | vigente | a |  |  |
| 57 | VI.5 | vigente | b |  |  |
| 58 | VI.5 | vigente | c |  |  |
| 59 | VI.6 | vigente | b |  |  |
| 60 | VI.6 | vigente | b |  |  |
| 61 | VI.6 | vigente | c |  |  |
| 62 | VI.6 | vigente | b |  |  |
| 63 | VI.7 | vigente | b |  |  |
| 64 | VI.7 | vigente | b |  |  |
| 65 | VI.7 | vigente | b |  |  |
| 66 | VI.7 | vigente-con-nota | a | Clave oficial discutida: la ayuda de Microsoft («Buscar en Outlook», `content/age-administrativo-c1/sources/otros/ms-outlook-buscar.html`, 17-10-2026) dice que las cadenas de números de menos de cinco dígitos se omiten y que una búsqueda así no obtiene resultados; «9876» no devuelve lo que dice la clave a. |  |
| 67 | VI.8 | fuera de temario (programa 2026) | a |  |  |
| 68 | VI.8 | vigente | b |  |  |
| 69 | VI.8 (o VI.1) | vigente | b |  |  |
| 70 | VI.8 | fuera de temario (programa 2026) | a |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | II.4 | vigente | b |  |  |
| 2 | VI.6 | vigente | c |  | Revisado R2 bloque VI: la ayuda de Microsoft («Crear un gráfico en un formulario o informe», `content/age-administrativo-c1/sources/otros/ms-access-graficos.html`, 17-10-2026) incluye las nubes de palabras entre los gráficos de Access; la clave se mantiene. |
| 3 | IV.6 | anulada | ANULADA |  |  |
| 4 | III.1 (o I.5) | vigente | d |  |  |
| 5 | I.2 | vigente | b |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.6 | vigente | c |  |  |
| 2 | III.4 | vigente | d |  |  |
| 3 | III.4 | vigente | b |  |  |
| 4 | V.3 | vigente | c |  |  |
| 5 | III.4 | vigente | b |  |  |
| 6 | V.2 (o V.5) | vigente | c |  |  |
| 7 | V.5 | vigente | d |  |  |
| 8 | III.4 | vigente | a |  |  |
| 9 | III.4 | vigente | a |  |  |
| 10 | III.4 | vigente | d |  |  |
| 11 | V.2 | vigente | b |  |  |
| 12 | V.2 | vigente | a |  |  |
| 13 | V.2 | vigente | a |  |  |
| 14 | IV.5 | vigente | b |  |  |
| 15 | IV.5 | vigente | b |  |  |
| 16 | IV.4 | vigente | b |  |  |
| 17 | III.3 (o IV.5) | vigente | c |  |  |
| 18 | IV.5 | vigente | c |  |  |
| 19 | IV.8 | vigente | d |  |  |
| 20 | IV.8 | vigente | d | Clave oficial discutida: las opciones b y d tienen el mismo texto en el cuestionario impreso y ambas recogen el art. 72.2 del IV Convenio colectivo único (compensación preferente con descanso, dos horas por cada una, en los cuatro meses siguientes); la clave d no es única. |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | a |  |  |
| 2 | III.2 | vigente | d |  |  |
| 3 | III.3 | vigente | d |  |  |
| 4 | II.4 | vigente | b |  |  |
| 5 | III.3 (o II.3) | vigente | c |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.8 (o IV.2) | vigente | a |  |  |
| 2 | IV.4 | vigente | b |  |  |
| 3 | V.4 (o IV.8) | vigente | a |  |  |
| 4 | III.3 (o I.8) | vigente | b |  |  |
| 5 | III.3 | vigente | a |  |  |
| 6 | III.3 | vigente | c |  |  |
| 7 | III.3 (o I.8) | vigente | a |  |  |
| 8 | IV.5 | vigente | b |  |  |
| 9 | IV.5 | vigente | b |  |  |
| 10 | V.2 (o V.5) | vigente | c |  |  |
| 11 | V.3 | vigente | b |  |  |
| 12 | V.5 (o V.3) | vigente | d |  |  |
| 13 | III.4 | vigente | c |  |  |
| 14 | III.4 | vigente | a |  |  |
| 15 | III.4 (o V.6) | vigente | d |  |  |
| 16 | III.4 (o V.6) | vigente | a |  |  |
| 17 | III.4 | vigente | d |  |  |
| 18 | V.2 (o V.3) | vigente | c |  |  |
| 19 | III.3 (o V.3) | vigente | a |  |  |
| 20 | III.4 | vigente | d |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.6 | vigente | c |  |  |
| 2 | III.6 (o III.3) | vigente | c |  |  |
| 3 | III.6 | vigente | a |  |  |
| 4 | III.3 | vigente | d |  |  |
| 5 | III.3 (o III.5) | vigente | d |  |  |

## conv2024_A — Convocatoria 2024 — ejercicio único, modelo A

- Fecha del examen: no impresa (PDF creado el 15-12-2024).
- Cuestionario: `sources/examenes-oficiales/conv2024_modeloA_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2024_modeloA_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | a |  |  |
| 2 | I.1 | vigente | a |  |  |
| 3 | I.2 | vigente | c |  |  |
| 4 | I.3 (o I.4) | vigente | c |  |  |
| 5 | I.5 | vigente | d |  |  |
| 6 | I.4 | vigente | d |  |  |
| 7 | I.5 | vigente | a |  |  |
| 8 | I.6 | vigente | a |  |  |
| 9 | I.8 | vigente | a |  |  |
| 10 | I.7 | vigente | d |  |  |
| 11 | I.9 | vigente | b |  |  |
| 12 | I.10 | vigente | a |  |  |
| 13 | I.11 | vigente | a |  |  |
| 14 | II.4 | vigente | d |  |  |
| 15 | II.1 | vigente | a |  |  |
| 16 | II.2 | vigente | b |  |  |
| 17 | III.2 | vigente | c |  |  |
| 18 | I.3 | vigente | c |  |  |
| 19 | III.3 | vigente | d |  |  |
| 20 | III.3 | vigente | d |  |  |
| 21 | III.4 | vigente | d |  |  |
| 22 | III.4 | vigente | b |  |  |
| 23 | III.5 | anulada | ANULADA |  |  |
| 24 | III.3 (o III.5) | vigente | d |  |  |
| 25 | III.7 | vigente | c |  |  |
| 26 | IV.1 | vigente | a |  |  |
| 27 | IV.3 | vigente | c |  |  |
| 28 | IV.4 | vigente | b |  |  |
| 29 | IV.8 (o IV.2) | vigente | d |  |  |
| 30 | IV.5 | vigente | b |  |  |
| 31 | IV.6 | vigente | a |  |  |
| 32 | IV.7 | vigente | d |  |  |
| 33 | IV.8 | vigente | b |  |  |
| 34 | IV.9 | vigente | a |  |  |
| 35 | V.1 | vigente | d |  |  |
| 36 | V.2 | vigente | b |  |  |
| 37 | V.6 (o III.4) | vigente | a |  |  |
| 38 | V.3 | vigente | b |  |  |
| 39 | V.4 | vigente | d |  |  |
| 40 | V.5 | vigente | d |  |  |
| 41 | VI.1 | vigente | a |  |  |
| 42 | VI.1 | vigente | c |  |  |
| 43 | VI.1 | vigente | b |  |  |
| 44 | VI.1 (o II.3) | vigente | a |  |  |
| 45 | VI.3 | anulada | ANULADA |  |  |
| 46 | VI.2 | vigente | c |  |  |
| 47 | VI.3 | vigente | a |  |  |
| 48 | VI.3 | función retirada | b |  | WordPad se eliminó de Windows 11 a partir de la versión 24H2 (2024) y no se reinstala; su sustituto es el Bloc de notas o Word. |
| 49 | VI.3 | vigente | c |  |  |
| 50 | VI.2 | vigente | c |  |  |
| 51 | VI.3 | vigente | d |  |  |
| 52 | VI.4 | vigente | b |  |  |
| 53 | VI.4 | vigente | c |  |  |
| 54 | VI.4 | vigente | d |  |  |
| 55 | VI.4 | vigente | a |  |  |
| 56 | VI.6 | anulada | ANULADA |  |  |
| 57 | VI.6 | vigente | d |  |  |
| 58 | VI.5 | vigente | d |  |  |
| 59 | VI.5 | vigente | c |  |  |
| 60 | VI.5 | vigente | a |  |  |
| 61 | VI.7 | vigente | c |  |  |
| 62 | VI.7 | vigente | b |  |  |
| 63 | VI.7 | vigente | b |  |  |
| 64 | VI.7 | vigente | c |  |  |
| 65 | VI.1 (o VI.8) | vigente | b |  |  |
| 66 | VI.2 | vigente | b |  |  |
| 67 | VI.5 | vigente | c |  |  |
| 68 | VI.7 | vigente | b |  |  |
| 69 | VI.8 | fuera de temario (programa 2026) | b |  |  |
| 70 | VI.8 | anulada | ANULADA |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.7 | vigente | d |  |  |
| 2 | III.2 | vigente | b |  |  |
| 3 | II.3 | vigente | c |  |  |
| 4 | IV.1 | vigente | c |  |  |
| 5 | III.3 | vigente | b |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | d |  |  |
| 2 | III.3 | vigente | a |  |  |
| 3 | III.3 | vigente | b |  |  |
| 4 | II.4 | vigente | a |  |  |
| 5 | II.4 | vigente | a |  |  |
| 6 | II.4 | vigente | d |  |  |
| 7 | IV.6 | vigente | c |  |  |
| 8 | IV.6 | vigente | a |  |  |
| 9 | IV.6 | vigente | c |  |  |
| 10 | IV.4 | vigente | b |  |  |
| 11 | IV.6 | vigente | a |  |  |
| 12 | IV.5 | vigente | b |  |  |
| 13 | IV.5 | vigente | c |  |  |
| 14 | IV.3 | vigente | b |  |  |
| 15 | IV.9 | vigente | d |  |  |
| 16 | V.6 | vigente | d |  |  |
| 17 | V.6 | vigente | b |  |  |
| 18 | V.3 (o V.6) | vigente | b |  |  |
| 19 | V.3 | vigente | c |  |  |
| 20 | V.2 | vigente | a |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | b |  |  |
| 2 | V.4 | vigente | a |  |  |
| 3 | IV.8 | vigente | b |  |  |
| 4 | III.3 | vigente | c |  |  |
| 5 | I.8 | vigente | d |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | d |  |  |
| 2 | IV.5 | vigente | b |  |  |
| 3 | IV.5 | anulada | ANULADA |  |  |
| 4 | IV.5 | vigente | a |  |  |
| 5 | V.4 (o IV.8) | vigente | b |  |  |
| 6 | III.2 | vigente | d |  |  |
| 7 | III.3 (o III.5) | vigente | d |  |  |
| 8 | III.3 (o III.5) | vigente | d |  |  |
| 9 | III.4 | vigente | a |  |  |
| 10 | III.4 | vigente | a |  |  |
| 11 | III.4 | vigente | c |  |  |
| 12 | V.3 | vigente | b |  |  |
| 13 | III.4 | vigente | a |  |  |
| 14 | III.4 | norma modificada: LCSP art. 22.1.a | d |  | La Orden HAC/1517/2025, de 18 de diciembre, bajó el umbral del art. 22.1.a LCSP de 143.000 a 140.000 euros desde el 1/1/2026, y el art. 159.1.a remite a él; ninguna opción da ya la cifra correcta. |
| 15 | III.4 | vigente | a |  |  |
| 16 | III.4 (o V.6) | vigente | c |  |  |
| 17 | III.4 | vigente | b |  |  |
| 18 | V.2 | vigente | b |  |  |
| 19 | III.4 (o V.6) | vigente | b |  |  |
| 20 | V.5 | vigente | d |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente-con-nota | d | Clave oficial discutida: el enunciado nombra un «Ministerio de Turismo y Comercio» que no existe (el supuesto dice Industria y Turismo) y el destino está en una comunidad autónoma, fuera del art. 54.1 RD 364/1995 en que se apoya la clave. |  |
| 2 | III.3 | vigente | c |  |  |
| 3 | III.3 | vigente | c |  |  |
| 4 | V.4 | vigente | a |  |  |
| 5 | IV.8 | vigente | d |  |  |

## conv2024_B — Convocatoria 2024 — ejercicio único, modelo B

- Fecha del examen: no impresa (PDF creado el 15-12-2024).
- Cuestionario: `sources/examenes-oficiales/conv2024_modeloB_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2024_modeloB_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | a |  | = modelo A P1 2 |
| 2 | I.3 (o I.4) | vigente | c |  | = modelo A P1 4 |
| 3 | I.1 | vigente | a |  | = modelo A P1 1 |
| 4 | I.2 | vigente | c |  | = modelo A P1 3 |
| 5 | I.4 | vigente | d |  | = modelo A P1 6 |
| 6 | I.6 | vigente | a |  | = modelo A P1 8 |
| 7 | I.5 | vigente | d |  | = modelo A P1 5 |
| 8 | I.5 | vigente | a |  | = modelo A P1 7 |
| 9 | I.7 | vigente | d |  | = modelo A P1 10 |
| 10 | I.10 | vigente | a |  | = modelo A P1 12 |
| 11 | I.8 | vigente | a |  | = modelo A P1 9 |
| 12 | I.9 | vigente | b |  | = modelo A P1 11 |
| 13 | I.11 | vigente | a |  | = modelo A P1 13 |
| 14 | II.1 | vigente | a |  | = modelo A P1 15 |
| 15 | II.2 | vigente | b |  | = modelo A P1 16 |
| 16 | II.4 | vigente | d |  | = modelo A P1 14 |
| 17 | I.3 | vigente | c |  | = modelo A P1 18 |
| 18 | III.3 | vigente | d |  | = modelo A P1 20 |
| 19 | III.2 | vigente | c |  | = modelo A P1 17 |
| 20 | III.3 | vigente | d |  | = modelo A P1 19 |
| 21 | III.4 | vigente | b |  | = modelo A P1 22 |
| 22 | III.3 (o III.5) | vigente | d |  | = modelo A P1 24 |
| 23 | III.4 | vigente | d |  | = modelo A P1 21 |
| 24 | III.5 | anulada | ANULADA |  | = modelo A P1 23 |
| 25 | III.7 | vigente | c |  | = modelo A P1 25 |
| 26 | IV.1 | vigente | a |  | = modelo A P1 26 |
| 27 | IV.4 | vigente | b |  | = modelo A P1 28 |
| 28 | IV.3 | vigente | c |  | = modelo A P1 27 |
| 29 | IV.8 (o IV.2) | vigente | d |  | = modelo A P1 29 |
| 30 | IV.5 | vigente | b |  | = modelo A P1 30 |
| 31 | IV.7 | vigente | d |  | = modelo A P1 32 |
| 32 | IV.6 | vigente | a |  | = modelo A P1 31 |
| 33 | IV.8 | vigente | b |  | = modelo A P1 33 |
| 34 | V.1 | vigente | d |  | = modelo A P1 35 |
| 35 | IV.9 | vigente | a |  | = modelo A P1 34 |
| 36 | V.2 | vigente | b |  | = modelo A P1 36 |
| 37 | V.6 (o III.4) | vigente | a |  | = modelo A P1 37 |
| 38 | V.4 | vigente | d |  | = modelo A P1 39 |
| 39 | V.3 | vigente | b |  | = modelo A P1 38 |
| 40 | V.5 | vigente | d |  | = modelo A P1 40 |
| 41 | VI.3 | anulada | ANULADA |  | = modelo A P1 45 |
| 42 | VI.1 (o II.3) | vigente | a |  | = modelo A P1 44 |
| 43 | VI.1 | vigente | b |  | = modelo A P1 43 |
| 44 | VI.1 | vigente | c |  | = modelo A P1 42 |
| 45 | VI.1 | vigente | a |  | = modelo A P1 41 |
| 46 | VI.2 | vigente | c |  | = modelo A P1 46 |
| 47 | VI.3 | vigente | a |  | = modelo A P1 47 |
| 48 | VI.3 | función retirada | b |  | WordPad se eliminó de Windows 11 a partir de la versión 24H2 (2024) y no se reinstala; su sustituto es el Bloc de notas o Word. = modelo A P1 48 |
| 49 | VI.3 | vigente | c |  | = modelo A P1 49 |
| 50 | VI.2 | vigente | c |  | = modelo A P1 50 |
| 51 | VI.4 | vigente | a |  | = modelo A P1 55 |
| 52 | VI.4 | vigente | d |  | = modelo A P1 54 |
| 53 | VI.4 | vigente | c |  | = modelo A P1 53 |
| 54 | VI.4 | vigente | b |  | = modelo A P1 52 |
| 55 | VI.3 | vigente | d |  | = modelo A P1 51 |
| 56 | VI.6 | anulada | ANULADA |  | = modelo A P1 56 |
| 57 | VI.6 | vigente | d |  | = modelo A P1 57 |
| 58 | VI.5 | vigente | d |  | = modelo A P1 58 |
| 59 | VI.5 | vigente | c |  | = modelo A P1 59 |
| 60 | VI.5 | vigente | a |  | = modelo A P1 60 |
| 61 | VI.1 (o VI.8) | vigente | b |  | = modelo A P1 65 |
| 62 | VI.7 | vigente | c |  | = modelo A P1 64 |
| 63 | VI.7 | vigente | b |  | = modelo A P1 63 |
| 64 | VI.7 | vigente | b |  | = modelo A P1 62 |
| 65 | VI.7 | vigente | c |  | = modelo A P1 61 |
| 66 | VI.2 | vigente | b |  | = modelo A P1 66 |
| 67 | VI.5 | vigente | c |  | = modelo A P1 67 |
| 68 | VI.7 | vigente | b |  | = modelo A P1 68 |
| 69 | VI.8 | fuera de temario (programa 2026) | b |  | = modelo A P1 69 |
| 70 | VI.8 | anulada | ANULADA |  | = modelo A P1 70 |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.7 | vigente | d |  | = modelo A P1R 1 |
| 2 | III.2 | vigente | b |  | = modelo A P1R 2 |
| 3 | II.3 | vigente | c |  | = modelo A P1R 3 |
| 4 | IV.1 | vigente | c |  | = modelo A P1R 4 |
| 5 | III.3 | vigente | b |  | = modelo A P1R 5 |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | d |  | = modelo A S2 1 |
| 2 | IV.5 | vigente | b |  | = modelo A S2 2 |
| 3 | IV.5 | anulada | ANULADA |  | = modelo A S2 3 |
| 4 | IV.5 | vigente | a |  | = modelo A S2 4 |
| 5 | V.4 (o IV.8) | vigente | b |  | = modelo A S2 5 |
| 6 | III.2 | vigente | d |  | = modelo A S2 6 |
| 7 | III.3 (o III.5) | vigente | d |  | = modelo A S2 7 |
| 8 | III.3 (o III.5) | vigente | d |  | = modelo A S2 8 |
| 9 | III.4 | vigente | a |  | = modelo A S2 9 |
| 10 | III.4 | vigente | a |  | = modelo A S2 10 |
| 11 | III.4 | vigente | c |  | = modelo A S2 11 |
| 12 | V.3 | vigente | b |  | = modelo A S2 12 |
| 13 | III.4 | vigente | a |  | = modelo A S2 13 |
| 14 | III.4 | norma modificada: LCSP art. 22.1.a | d |  | La Orden HAC/1517/2025, de 18 de diciembre, bajó el umbral del art. 22.1.a LCSP de 143.000 a 140.000 euros desde el 1/1/2026, y el art. 159.1.a remite a él; ninguna opción da ya la cifra correcta. = modelo A S2 14 |
| 15 | III.4 | vigente | a |  | = modelo A S2 15 |
| 16 | III.4 (o V.6) | vigente | c |  | = modelo A S2 16 |
| 17 | III.4 | vigente | b |  | = modelo A S2 17 |
| 18 | V.2 | vigente | b |  | = modelo A S2 18 |
| 19 | III.4 (o V.6) | vigente | b |  | = modelo A S2 19 |
| 20 | V.5 | vigente | d |  | = modelo A S2 20 |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente-con-nota | d | Clave oficial discutida: el enunciado nombra un «Ministerio de Turismo y Comercio» que no existe (el supuesto dice Industria y Turismo) y el destino está en una comunidad autónoma, fuera del art. 54.1 RD 364/1995 en que se apoya la clave. | = modelo A S2R 1 |
| 2 | III.3 | vigente | c |  | = modelo A S2R 2 |
| 3 | III.3 | vigente | c |  | = modelo A S2R 3 |
| 4 | V.4 | vigente | a |  | = modelo A S2R 4 |
| 5 | IV.8 | vigente | d |  | = modelo A S2R 5 |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | d |  | = modelo A S1 1 |
| 2 | III.3 | vigente | a |  | = modelo A S1 2 |
| 3 | III.3 | vigente | b |  | = modelo A S1 3 |
| 4 | II.4 | vigente | a |  | = modelo A S1 4 |
| 5 | II.4 | vigente | a |  | = modelo A S1 5 |
| 6 | II.4 | vigente | d |  | = modelo A S1 6 |
| 7 | IV.6 | vigente | c |  | = modelo A S1 7 |
| 8 | IV.6 | vigente | a |  | = modelo A S1 8 |
| 9 | IV.6 | vigente | c |  | = modelo A S1 9 |
| 10 | IV.4 | vigente | b |  | = modelo A S1 10 |
| 11 | IV.6 | vigente | a |  | = modelo A S1 11 |
| 12 | IV.5 | vigente | b |  | = modelo A S1 12 |
| 13 | IV.5 | vigente | c |  | = modelo A S1 13 |
| 14 | IV.3 | vigente | b |  | = modelo A S1 14 |
| 15 | IV.9 | vigente | d |  | = modelo A S1 15 |
| 16 | V.6 | vigente | d |  | = modelo A S1 16 |
| 17 | V.6 | vigente | b |  | = modelo A S1 17 |
| 18 | V.3 (o V.6) | vigente | b |  | = modelo A S1 18 |
| 19 | V.3 | vigente | c |  | = modelo A S1 19 |
| 20 | V.2 | vigente | a |  | = modelo A S1 20 |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | b |  | = modelo A S1R 1 |
| 2 | V.4 | vigente | a |  | = modelo A S1R 2 |
| 3 | IV.8 | vigente | b |  | = modelo A S1R 3 |
| 4 | III.3 | vigente | c |  | = modelo A S1R 4 |
| 5 | I.8 | vigente | d |  | = modelo A S1R 5 |

## conv2024_X — Convocatoria 2024 — llamamiento extraordinario

- Fecha del examen: no impresa (PDF creado el 06-02-2025).
- Cuestionario: `sources/examenes-oficiales/conv2024_extraordinario_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2024_extraordinario_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | c |  |  |
| 2 | I.2 | vigente | a |  |  |
| 3 | I.3 | vigente | a |  |  |
| 4 | I.3 | vigente | b |  |  |
| 5 | I.4 | vigente | a |  |  |
| 6 | I.5 | vigente | b |  |  |
| 7 | I.6 | vigente | d |  |  |
| 8 | I.7 | vigente | d |  |  |
| 9 | I.8 | vigente | d |  |  |
| 10 | I.9 | vigente | c |  |  |
| 11 | I.10 (o I.9) | vigente | b |  |  |
| 12 | I.11 | vigente | b |  |  |
| 13 | II.1 | vigente | a |  |  |
| 14 | II.2 | vigente | c |  |  |
| 15 | II.3 | vigente | d |  |  |
| 16 | II.4 | vigente | d |  |  |
| 17 | III.1 (o I.3) | vigente | d |  |  |
| 18 | III.3 | vigente | d |  |  |
| 19 | III.4 | vigente | b |  |  |
| 20 | I.5 (o I.8) | vigente | c |  |  |
| 21 | III.6 | vigente | a |  |  |
| 22 | III.7 | vigente | a |  |  |
| 23 | IV.1 | vigente | a |  |  |
| 24 | IV.2 | vigente | a |  |  |
| 25 | IV.2 | vigente | b |  |  |
| 26 | IV.2 | vigente | a |  |  |
| 27 | IV.3 | vigente | a |  |  |
| 28 | IV.4 | vigente | b |  |  |
| 29 | IV.5 | vigente | a |  |  |
| 30 | IV.6 | vigente | b |  |  |
| 31 | IV.8 | vigente | d |  |  |
| 32 | IV.8 | vigente | b |  |  |
| 33 | IV.9 | vigente | c |  |  |
| 34 | V.1 | vigente | c |  |  |
| 35 | V.1 | vigente | c |  |  |
| 36 | V.2 | vigente | a |  |  |
| 37 | V.3 | vigente | a |  |  |
| 38 | V.4 | vigente | b |  |  |
| 39 | V.5 | vigente | c |  |  |
| 40 | V.6 | vigente | c |  |  |
| 41 | VI.1 | vigente | b |  |  |
| 42 | VI.1 | vigente | b |  |  |
| 43 | VI.1 | vigente | c |  |  |
| 44 | VI.1 | vigente | a |  |  |
| 45 | VI.1 (o VI.6) | vigente | b |  |  |
| 46 | VI.6 | vigente | d |  |  |
| 47 | VI.8 | fuera de temario (programa 2026) | b |  |  |
| 48 | VI.2 | vigente-con-nota | d | Clave oficial discutida: la ayuda de Microsoft («Administrar la configuración de idioma y distribución del teclado/entrada en Windows», `content/age-administrativo-c1/sources/otros/ms-win-idioma.html`, 17-10-2026) dice, para instalar la voz de un idioma: «Asegúrese de que el idioma en el que se va a usar la voz está establecido como idioma para mostrar». La voz sigue al idioma para mostrar; la clave d dice que pueden ser diferentes. |  |
| 49 | VI.2 | función retirada | d |  | Las apps Correo y Contactos que cita la respuesta se retiraron el 31-12-2024 y las sustituye el nuevo Outlook para Windows. |
| 50 | VI.1 | vigente | c |  |  |
| 51 | VI.2 | vigente | a |  |  |
| 52 | VI.3 | vigente-con-nota | c |  | Etiqueta actual: «Herramientas de Windows» (antes «Herramientas administrativas»). Sin confirmar en la interfaz española. |
| 53 | VI.3 | función retirada | c |  | El Explorador de Windows 11 sustituyó la cinta de opciones (pestaña Inicio > Modificar) por la barra de comandos. |
| 54 | VI.3 | vigente | d |  |  |
| 55 | VI.3 | vigente-con-nota | a |  | Etiqueta actual: botón «Ordenar» de la barra de comandos del Explorador («Más» para otros campos). Sin confirmar en la interfaz española. |
| 56 | VI.3 | vigente-con-nota | b |  | Etiqueta actual: «Enviar a» está en «Mostrar más opciones» del menú contextual. Sin confirmar en la interfaz española. |
| 57 | VI.3 (o VI.2) | vigente-con-nota | b |  | Etiqueta actual: Configuración > Privacidad y seguridad > Buscar en Windows. Sin confirmar en la interfaz española. |
| 58 | VI.3 | vigente-con-nota | d |  | Etiqueta actual: Historial de archivos solo en el Panel de control; en Configuración lo complementa la app Copia de seguridad de Windows. Sin confirmar. |
| 59 | VI.4 | vigente | b |  |  |
| 60 | VI.4 | vigente | d |  |  |
| 61 | VI.4 | vigente | a |  |  |
| 62 | VI.5 | vigente | d |  |  |
| 63 | VI.5 | vigente | b |  |  |
| 64 | VI.6 | vigente | b |  |  |
| 65 | VI.7 | vigente-con-nota | c | Clave oficial discutida: la ayuda de Microsoft («Buscar en Outlook», `content/age-administrativo-c1/sources/otros/ms-outlook-buscar.html`, 17-10-2026) dice que Outlook busca por concordancia de prefijos y que «proyect», con o sin comillas, devuelve proyecto, proyectos y proyector en remitente, asunto, cuerpo o datos adjuntos: es la opción a. La misma página dice en otra tabla que una palabra entre comillas solo encuentra esa palabra; se contradice. |  |
| 66 | VI.7 | vigente | c |  |  |
| 67 | VI.7 | anulada | ANULADA |  |  |
| 68 | VI.6 | vigente | c |  |  |
| 69 | VI.7 | vigente | d |  |  |
| 70 | VI.2 | vigente-con-nota | c |  | Etiqueta actual: sección «Anclados» del menú Inicio; Windows 11 no tiene mosaicos. Sin confirmar en la interfaz española. |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.6 | vigente | b |  |  |
| 2 | III.7 | vigente | b |  | Revisado R1 frente a la Ley 4/2026 (en vigor 23-10-2026): la clave se mantiene. La letra i) del art. 2 (normalización) no cambia; las opciones a) y c) reproducen las redacciones anteriores de las letras h) y j), que la ley reescribe, y siguen siendo incorrectas. |
| 3 | III.3 (o II.2) | vigente | c |  |  |
| 4 | I.10 (o I.9) | vigente | d |  |  |
| 5 | V.3 | vigente | d |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | V.2 | vigente | c |  |  |
| 2 | V.2 | vigente | d |  |  |
| 3 | V.3 | vigente | a |  |  |
| 4 | V.2 | vigente-con-nota | b | Clave oficial discutida: el concepto 202 son arrendamientos de edificios y otras construcciones, créditos que el art. 43.2.b) Ley 47/2003 (LGP) especifica; el art. 63.1.a) LGP no deja a los titulares de los ministerios autorizar transferencias que incrementen los créditos del art. 43.2, de modo que la autoriza el Ministerio de Hacienda (art. 62 LGP): opción c, no la clave b. |  |
| 5 | II.1 (o III.7) | vigente | b |  |  |
| 6 | II.3 (o II.2) | vigente | b |  |  |
| 7 | III.3 (o III.6) | vigente | c |  |  |
| 8 | III.4 (o III.6) | vigente | d |  |  |
| 9 | III.6 | vigente | d |  |  |
| 10 | III.6 | vigente | c |  |  |
| 11 | III.3 (o III.6) | vigente | a |  |  |
| 12 | III.3 (o III.6) | vigente | b |  |  |
| 13 | III.4 | vigente | b |  |  |
| 14 | IV.6 | vigente | c |  |  |
| 15 | IV.5 (o IV.2) | vigente | d |  |  |
| 16 | IV.4 | vigente | c |  |  |
| 17 | IV.6 | vigente | a |  |  |
| 18 | IV.4 | vigente | d |  |  |
| 19 | V.5 | vigente | a |  |  |
| 20 | V.5 | vigente | a |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.4 | vigente | b |  |  |
| 2 | III.3 | vigente | b |  |  |
| 3 | III.3 | vigente | b |  |  |
| 4 | IV.7 | vigente | a |  |  |
| 5 | IV.6 | vigente | d |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | vigente | a |  |  |
| 2 | III.4 | vigente | c |  |  |
| 3 | III.4 | norma modificada: LCSP art. 20 | d |  | Desde el 1-1-2026 (Orden HAC/1517/2025) el umbral de obras es 5.404.000 euros y el de 143.000 pasa a 140.000; la clave sigue siendo «no», pero la cifra de la opción correcta ya no es la vigente. |
| 4 | III.4 | vigente | b |  |  |
| 5 | III.4 | vigente | c |  |  |
| 6 | III.4 | vigente | a |  |  |
| 7 | III.4 | vigente | d |  |  |
| 8 | V.2 (o V.5) | vigente | a |  |  |
| 9 | III.3 | vigente | d |  |  |
| 10 | I.8 | vigente | a |  |  |
| 11 | IV.4 | vigente | c |  |  |
| 12 | III.3 | vigente | a |  |  |
| 13 | IV.8 | vigente | c |  |  |
| 14 | III.3 | vigente | b |  |  |
| 15 | III.3 | vigente | b |  |  |
| 16 | III.3 (o I.8) | vigente | b |  |  |
| 17 | IV.5 | vigente | a |  |  |
| 18 | IV.4 | vigente | c |  |  |
| 19 | IV.8 | vigente-con-nota | b | Clave oficial discutida: «no supera los 200» no permite elegir entre las 15 horas (hasta 100 trabajadores) y las 20 horas (de 101 a 250) del art. 68.e ET. |  |
| 20 | III.3 (o IV.8) | vigente | a |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 (o IV.8) | vigente-con-nota | a | Clave oficial discutida: el art. 46.1.a TREBEP también legitima a las organizaciones sindicales para convocar (opción c). |  |
| 2 | V.4 | vigente | c |  |  |
| 3 | V.4 (o V.2) | vigente | b |  |  |
| 4 | V.2 | vigente | a |  |  |
| 5 | V.3 (o V.6) | vigente | a |  |  |

## conv2022 — Convocatoria 2022 — ejercicio único

- Fecha del examen: no impresa (PDF creado el 24-07-2023).
- Cuestionario: `sources/examenes-oficiales/conv2022_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2022_plantilla-definitiva.pdf`.
- The answer sheet prints "c Modificada" for P1 7, S2 8 and S2 9; recorded here as "c (Modificada)", with the note that the graded text may differ from the printed questionnaire.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.10 | vigente | b |  |  |
| 2 | I.11 | vigente | c |  |  |
| 3 | II.1 (o III.7) | vigente | a |  |  |
| 4 | III.2 | vigente | b |  |  |
| 5 | III.7 | vigente | c |  |  |
| 6 | IV.8 | vigente | c |  |  |
| 7 | III.4 (o V.6) | vigente-con-nota | c (Modificada) | Clave impresa «c Modificada»: el texto calificado puede diferir del cuestionario impreso. | Revisado A4b frente al art. 108.1 LCSP (efectivo o valores de Deuda Pública, aval, seguro de caución; no bienes inmuebles): la clave c se mantiene. |
| 8 | I.3 | vigente | c |  |  |
| 9 | III.3 | vigente | b |  |  |
| 10 | I.5 (o I.8) | vigente | a |  |  |
| 11 | I.8 | vigente | a |  |  |
| 12 | IV.1 | vigente | a |  |  |
| 13 | IV.2 (o IV.3) | vigente | d |  |  |
| 14 | IV.5 (o IV.2) | vigente | c |  |  |
| 15 | I.3 (o V.1) | vigente | c |  |  |
| 16 | V.2 | vigente | d |  |  |
| 17 | III.4 (o V.6) | vigente | a |  |  |
| 18 | II.4 | vigente | d |  |  |
| 19 | III.1 (o I.5) | vigente | a |  |  |
| 20 | III.2 | vigente | c |  |  |
| 21 | IV.1 | vigente | b |  |  |
| 22 | IV.4 | vigente | d |  |  |
| 23 | IV.9 | vigente | d |  |  |
| 24 | V.3 | vigente | c |  |  |
| 25 | V.4 | vigente | b |  |  |
| 26 | I.1 | norma modificada: CE art. 49 | c |  | La reforma del art. 49 CE (BOE 17-2-2024), por el art. 167, eleva a tres las reformas; la del art. 69.3 (19-5-2026) hace cuatro y ninguna opción es hoy correcta. |
| 27 | I.4 | vigente | a |  |  |
| 28 | I.5 | vigente | c |  |  |
| 29 | I.6 | norma modificada: IV Plan de Gobierno Abierto | d |  | El IV Plan (2020-2024) terminó; el V Plan de Gobierno Abierto 2025-2029 se aprobó el 6-10-2025. |
| 30 | IV.3 | vigente | a |  |  |
| 31 | IV.6 | vigente | a |  |  |
| 32 | IV.7 | vigente | b |  |  |
| 33 | I.1 (o I.5) | vigente | c |  |  |
| 34 | I.2 | vigente | b |  |  |
| 35 | I.8 | vigente | b |  |  |
| 36 | I.9 (o I.10) | vigente | c |  |  |
| 37 | III.1 | vigente | c |  |  |
| 38 | III.6 | vigente | d |  |  |
| 39 | II.3 (o II.1) | vigente | a |  |  |
| 40 | II.3 | vigente | b |  |  |
| 41 | II.3 | anulada | ANULADA |  |  |
| 42 | VI.6 | vigente | d |  |  |
| 43 | VI.1 (o VI.8) | vigente | b |  |  |
| 44 | VI.1 | vigente | a |  |  |
| 45 | VI.2 | vigente | a |  |  |
| 46 | VI.2 (o VI.3) | vigente | b |  |  |
| 47 | VI.2 | vigente | b |  |  |
| 48 | VI.3 | función retirada | c |  | La carpeta «Herramientas administrativas de Windows» de Windows 10 pasó a llamarse «Herramientas de Windows» en Windows 11. |
| 49 | VI.3 | vigente | a |  |  |
| 50 | VI.2 (o VI.3) | vigente | a |  |  |
| 51 | VI.4 | vigente | d |  |  |
| 52 | VI.4 | vigente | c |  |  |
| 53 | VI.5 | vigente | d |  |  |
| 54 | VI.5 | vigente-con-nota | b | Clave oficial discutida: con la fórmula tal como está impresa (comillas rectas) el resultado sería «Error en el cálculo» (d); la clave b solo se explica si el original usaba comillas tipográficas. |  |
| 55 | VI.5 | anulada | ANULADA |  |  |
| 56 | VI.6 | función retirada | d |  | Pregunta de novedades de Access 2019; el cuadro «Información» (Tell Me) ha sido sustituido por el cuadro Buscar de Microsoft 365. |
| 57 | VI.6 | anulada | ANULADA |  |  |
| 58 | VI.6 | vigente | c |  |  |
| 59 | VI.6 | vigente | b |  |  |
| 60 | VI.6 | vigente | c |  |  |
| 61 | VI.6 | vigente | d |  |  |
| 62 | VI.7 | vigente | a |  |  |
| 63 | VI.7 | anulada | ANULADA |  |  |
| 64 | VI.7 | vigente | c |  |  |
| 65 | VI.7 | vigente | c |  |  |
| 66 | VI.8 | fuera de temario (programa 2026) | b |  |  |
| 67 | VI.6 | vigente | a |  |  |
| 68 | VI.7 | vigente | a |  |  |
| 69 | VI.8 | fuera de temario (programa 2026) | b |  |  |
| 70 | VI.1 | vigente | c |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.11 | vigente | c |  |  |
| 2 | I.7 | vigente | c |  |  |
| 3 | V.5 | vigente | b |  |  |
| 4 | V.4 | vigente | d |  |  |
| 5 | II.2 | vigente | a |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | c |  |  |
| 2 | III.2 | vigente | b |  |  |
| 3 | III.3 | vigente | b |  |  |
| 4 | III.3 | vigente | b |  |  |
| 5 | IV.5 | vigente | c |  |  |
| 6 | IV.5 | vigente | d |  |  |
| 7 | IV.5 | vigente | a |  |  |
| 8 | IV.4 | vigente | d |  |  |
| 9 | V.2 | vigente-con-nota | d |  | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). |
| 10 | V.2 | vigente | d |  |  |
| 11 | IV.5 | vigente | b |  |  |
| 12 | IV.3 (o IV.1) | vigente | c |  |  |
| 13 | III.4 (o V.6) | vigente | d |  |  |
| 14 | III.4 | vigente | c |  |  |
| 15 | III.3 | vigente | a |  |  |
| 16 | IV.6 | vigente | a |  |  |
| 17 | IV.5 | vigente | c |  |  |
| 18 | V.5 | vigente | a |  |  |
| 19 | IV.6 | vigente | d |  |  |
| 20 | V.2 | vigente | a |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | V.2 | vigente-con-nota | c | Clave oficial discutida: el enunciado se refiere al Ministerio de Asuntos Económicos y Transformación Digital, pero la opción clave nombra a la Ministra de Transportes, Movilidad y Agenda Urbana. | Denominación actual: «Ministra de Transportes, Movilidad y Agenda Urbana» → hoy, Ministerio de Transportes y Movilidad Sostenible (RD 829/2023). «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). |
| 2 | V.4 (o V.2) | vigente | b |  |  |
| 3 | V.4 | vigente | b |  |  |
| 4 | III.4 | vigente | c |  |  |
| 5 | V.1 | vigente-con-nota | c |  | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | anulada | ANULADA |  |  |
| 2 | III.3 | vigente | a |  |  |
| 3 | III.3 | vigente | d |  |  |
| 4 | IV.4 | vigente | d |  |  |
| 5 | IV.5 (o IV.1) | vigente | c |  | Errata: la opción a menciona a «Juan Antonio», personaje del supuesto I. |
| 6 | IV.4 | vigente | d |  |  |
| 7 | V.6 (o V.3) | vigente | a |  |  |
| 8 | V.4 | vigente-con-nota | c (Modificada) | Clave impresa «c Modificada»: el texto calificado puede diferir del cuestionario impreso. | Revisado A4b frente al art. 34 de la Ley 33/1987 (mensualidad completa según la situación del primer día hábil del mes; el cambio de puesto dentro de la Administración General del Estado no se liquida por días): la clave c, puesto de nivel 24 en el Organismo Autónomo, se mantiene. |
| 9 | V.5 | vigente-con-nota | c (Modificada) | Clave impresa «c Modificada»: el texto calificado puede diferir del cuestionario impreso. Clave oficial discutida: el art. 2.1 RD 725/1989 da la competencia al titular del Organismo autónomo (b o c), pero el art. 2.2 limita la cuantía global al 7 % de los créditos del capítulo de gastos corrientes en bienes y servicios del Organismo y el supuesto no da esa cifra, de modo que el «sí es posible» de la clave c no puede comprobarse. |  |
| 10 | IV.5 | vigente | c |  |  |
| 11 | V.2 (o V.3) | vigente | a |  |  |
| 12 | III.6 | vigente | c |  |  |
| 13 | III.3 (o III.6) | vigente | b |  |  |
| 14 | III.3 | vigente | d |  |  |
| 15 | IV.4 | vigente | a |  |  |
| 16 | III.3 | vigente | c |  |  |
| 17 | V.2 (o V.3) | vigente | c |  |  |
| 18 | III.3 | vigente-con-nota | c | Clave oficial discutida: la opción clave c está truncada en el cuestionario impreso («…Luciano Martínez en su caso, los medios de prueba.») y omite el trámite de alegaciones del art. 88.1 Ley 39/2015. |  |
| 19 | V.3 | vigente | c |  |  |
| 20 | IV.4 | vigente | c |  | Errata: las opciones c y d llaman «María» a Juana Medina. |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | d |  |  |
| 2 | IV.7 | vigente | b |  |  |
| 3 | V.2 | vigente-con-nota | a | Clave oficial discutida: el enunciado se refiere al Ministerio de Sanidad, pero la opción clave nombra a la Ministra de Transportes, Movilidad y Agenda Urbana. | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). «Ministra de Transportes, Movilidad y Agenda Urbana» → hoy, Ministerio de Transportes y Movilidad Sostenible (RD 829/2023). |
| 4 | V.5 | vigente | b |  |  |
| 5 | IV.5 | vigente | d |  | Errata: la opción d llama «María» a Juana Medina. |

## conv2022_X — Convocatoria 2022 — llamamiento extraordinario

- Fecha del examen: no impresa (PDF creado el 02-11-2023).
- Cuestionario: `sources/examenes-oficiales/conv2022_extraordinario_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2022_extraordinario_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | d |  |  |
| 2 | I.9 | vigente | b |  |  |
| 3 | IV.2 (o IV.1) | vigente | b |  |  |
| 4 | I.11 | vigente | b |  |  |
| 5 | III.2 | vigente | a |  |  |
| 6 | IV.4 (o IV.3) | vigente | b |  |  |
| 7 | I.11 | vigente | a |  |  |
| 8 | III.1 (o I.3) | vigente | d |  |  |
| 9 | IV.9 (o IV.7) | vigente | d |  |  |
| 10 | I.2 | vigente | a |  |  |
| 11 | III.3 | vigente | a |  |  |
| 12 | V.1 | vigente | c |  |  |
| 13 | I.2 | vigente | c |  |  |
| 14 | III.2 | vigente | a |  |  |
| 15 | IV.8 (o V.4) | vigente | c |  |  |
| 16 | I.3 | vigente | d |  |  |
| 17 | V.1 | vigente | a |  |  |
| 18 | V.3 | vigente | b |  |  |
| 19 | I.3 | vigente | b |  |  |
| 20 | III.4 | vigente | d |  |  |
| 21 | V.5 | vigente | c |  |  |
| 22 | I.6 | dudosa | c |  | España entró en el Comité Directivo de la OGP el 1-10-2023 para un mandato de tres años que venció el 30-9-2026; no consta la renovación. Excluida del set. |
| 23 | III.4 | vigente | b |  |  |
| 24 | V.5 | vigente | c |  |  |
| 25 | I.4 | vigente | b |  |  |
| 26 | V.1 | vigente | d |  |  |
| 27 | V.3 (o V.6) | vigente | c |  |  |
| 28 | I.8 | vigente | c |  |  |
| 29 | III.3 | vigente | b |  |  |
| 30 | III.4 | vigente | c |  |  |
| 31 | I.8 | vigente | a |  |  |
| 32 | III.4 | vigente | d |  |  |
| 33 | IV.8 (o IV.9) | vigente | c |  |  |
| 34 | I.8 | vigente | b |  |  |
| 35 | IV.1 (o IV.8) | vigente | a |  |  |
| 36 | IV.8 | vigente | b |  |  |
| 37 | I.8 | vigente | a |  |  |
| 38 | IV.1 | vigente | d |  |  |
| 39 | I.10 | vigente | b |  |  |
| 40 | II.1 | vigente | a |  |  |
| 41 | VI.1 | vigente | a |  |  |
| 42 | VI.1 | vigente | b |  |  |
| 43 | VI.1 | vigente | d |  |  |
| 44 | II.3 (o VI.1) | vigente | c |  |  |
| 45 | VI.2 | vigente-con-nota | b |  | Etiqueta actual: Configuración > Sistema > Multitarea > «Escritorios». Sin confirmar en la interfaz española. |
| 46 | VI.1 | vigente | d |  |  |
| 47 | VI.2 | vigente | d |  |  |
| 48 | VI.2 | vigente | c |  |  |
| 49 | VI.3 | vigente | d |  |  |
| 50 | VI.2 (o VI.3) | vigente | c |  |  |
| 51 | VI.1 | vigente | c |  |  |
| 52 | VI.4 | anulada | ANULADA |  |  |
| 53 | VI.4 | vigente | d |  |  |
| 54 | VI.4 | vigente | b |  |  |
| 55 | VI.4 | vigente | a |  |  |
| 56 | VI.4 | vigente | c |  |  |
| 57 | VI.5 | vigente | c |  |  |
| 58 | VI.5 | vigente | c |  |  |
| 59 | VI.5 | vigente | a |  |  |
| 60 | VI.5 | vigente | b |  |  |
| 61 | VI.6 | vigente | d |  |  |
| 62 | VI.6 | vigente-con-nota | a | Clave oficial discutida: «Compactar y reparar base de datos» también está en Archivo > Información, de modo que la opción c también puede ser correcta. |  |
| 63 | VI.6 | vigente | b |  |  |
| 64 | VI.8 | fuera de temario (programa 2026) | a |  |  |
| 65 | VI.7 | vigente | a |  |  |
| 66 | II.3 | vigente | a |  |  |
| 67 | VI.7 (o VI.8) | vigente | c |  |  |
| 68 | VI.7 | vigente | d |  |  |
| 69 | VI.8 | fuera de temario (programa 2026) | a |  |  |
| 70 | VI.8 | fuera de temario (programa 2026) | d |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | II.2 | vigente | c |  |  |
| 2 | II.4 | vigente | c |  |  |
| 3 | III.3 | vigente | b |  |  |
| 4 | III.6 | vigente-con-nota | a | Clave oficial discutida: la opción clave a está truncada en el cuestionario impreso; no puede comprobarse qué la hace falsa. |  |
| 5 | III.4 | vigente | a |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | b |  |  |
| 2 | III.3 | vigente | a |  |  |
| 3 | III.3 | vigente | a |  |  |
| 4 | III.3 | vigente | c |  |  |
| 5 | V.2 (o V.5) | vigente | a |  |  |
| 6 | V.3 | vigente | b |  |  |
| 7 | V.3 | vigente | a |  |  |
| 8 | IV.5 (o IV.1) | vigente | b |  |  |
| 9 | IV.5 (o IV.1) | vigente | d |  |  |
| 10 | IV.5 (o IV.1) | vigente | a |  |  |
| 11 | III.6 | anulada | ANULADA |  |  |
| 12 | III.6 | vigente | a |  |  |
| 13 | III.6 (o III.3) | vigente | b |  |  |
| 14 | IV.4 | vigente | c |  |  |
| 15 | IV.6 | vigente | c |  |  |
| 16 | IV.6 | vigente | c |  |  |
| 17 | IV.6 | vigente | a |  |  |
| 18 | IV.4 | vigente | a |  |  |
| 19 | V.3 (o V.6) | vigente | a |  |  |
| 20 | V.3 (o V.6) | vigente | c |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | V.2 (o V.5) | vigente | c |  |  |
| 2 | V.2 | vigente-con-nota | b | Clave oficial discutida: el supuesto es del Ministerio para la Transición Ecológica y el Reto Demográfico, pero la opción clave nombra a la Ministra de Transportes, Movilidad y Agenda Urbana; el art. 63.1.a LGP respalda la clave solo en abstracto. | Denominación actual: «Ministra de Transportes, Movilidad y Agenda Urbana» → hoy, Ministerio de Transportes y Movilidad Sostenible (RD 829/2023). |
| 3 | III.3 | vigente | a |  |  |
| 4 | III.4 | vigente | c |  |  |
| 5 | III.4 | vigente | b |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.6 | vigente | a |  |  |
| 2 | IV.6 | vigente-con-nota | b | Clave oficial discutida: la separación del servicio solo sanciona faltas muy graves (art. 96.1.a TREBEP) y la pregunta anterior califica el abuso de autoridad de falta grave; la clave esperable sería a. |  |
| 3 | IV.6 | vigente | b |  |  |
| 4 | III.3 (o III.5) | vigente | b |  |  |
| 5 | III.3 (o III.5) | vigente | c |  |  |
| 6 | III.4 | vigente | a |  |  |
| 7 | IV.4 | vigente | c |  |  |
| 8 | III.3 | anulada | ANULADA |  |  |
| 9 | IV.4 | vigente | b |  |  |
| 10 | V.3 | vigente | d |  |  |
| 11 | V.5 | anulada | ANULADA |  |  |
| 12 | V.5 | vigente | a |  |  |
| 13 | V.2 (o V.3) | vigente | d |  |  |
| 14 | V.2 (o V.5) | vigente | b |  |  |
| 15 | V.2 | vigente-con-nota | c |  | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). |
| 16 | III.4 | vigente | c |  |  |
| 17 | III.4 | vigente-con-nota | d | Clave oficial discutida: con la LCSP en vigor también parecen correctas b (art. 159.1.a) y c (art. 159.6.f), no solo la clave d. |  |
| 18 | V.3 | vigente | c |  |  |
| 19 | I.8 (o IV.5) | vigente | b |  |  |
| 20 | IV.4 | vigente | d |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.4 | vigente | a |  |  |
| 2 | III.4 | vigente | b |  |  |
| 3 | III.4 | vigente | c |  |  |
| 4 | V.1 | vigente-con-nota | a |  | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). Errata: la opción clave lleva pegado «Art 36.5». |
| 5 | IV.3 | vigente | b |  |  |

## conv2020 — OEP 2020 (convocatoria 2020, cuestionario 19 ADVO-LI), examen 2022 — ejercicio único

- Fecha del examen: no impresa (PDF creado el 24-01-2022).
- Cuestionario: `sources/examenes-oficiales/conv2020_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2020_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | norma modificada: CE art. 49 | b |  | La reforma del art. 49 CE de 15 de febrero de 2024, también ordinaria, fue la tercera; con la del art. 69.3 (19-5-2026) son cuatro y «en dos ocasiones» ya no es correcto. |
| 2 | I.1 | vigente | a |  |  |
| 3 | I.4 | vigente | c |  |  |
| 4 | I.5 (o I.2) | vigente | d |  |  |
| 5 | I.7 (o IV.6) | vigente | d |  |  |
| 6 | I.9 | vigente | a |  |  |
| 7 | I.11 | vigente | b |  |  |
| 8 | II.1 | vigente-con-nota | a |  | Denominación actual: «(ahora de Hacienda y Función Pública)» → hoy, Ministerio para la Transformación Digital y de la Función Pública (RD 829/2023). El art. 6.2.e RD 208/1996 sigue diciendo «Ministerio para las Administraciones Públicas». |
| 9 | II.1 | vigente | c |  |  |
| 10 | II.1 (o III.7) | vigente | a |  |  |
| 11 | II.2 | vigente | b |  |  |
| 12 | II.2 | vigente | a |  |  |
| 13 | II.3 (o II.2) | vigente | d |  |  |
| 14 | II.4 | vigente | d |  |  |
| 15 | I.3 | vigente | d |  |  |
| 16 | III.2 | vigente | d |  |  |
| 17 | III.3 | vigente | b |  |  |
| 18 | III.4 | vigente | c |  |  |
| 19 | III.4 | vigente | c |  |  |
| 20 | III.4 | vigente | a |  |  |
| 21 | III.6 (o III.3) | vigente | c |  |  |
| 22 | III.7 | vigente | c |  |  |
| 23 | III.7 | vigente | d |  |  |
| 24 | IV.3 (o IV.2) | vigente | a |  |  |
| 25 | IV.4 | vigente | a |  |  |
| 26 | IV.4 | vigente | a |  |  |
| 27 | V.4 | vigente | c |  |  |
| 28 | V.4 | vigente | c |  |  |
| 29 | IV.6 | vigente | d |  |  |
| 30 | IV.8 | vigente | c |  |  |
| 31 | V.1 | vigente | d |  |  |
| 32 | V.2 | vigente | a |  |  |
| 33 | V.1 | vigente | a |  |  |
| 34 | V.2 | vigente | d |  |  |
| 35 | V.2 | anulada | ANULADA |  |  |
| 36 | V.3 | vigente | b |  |  |
| 37 | V.4 | vigente | c |  |  |
| 38 | V.5 | vigente | a |  |  |
| 39 | V.3 | vigente | b |  |  |
| 40 | II.2 (o II.3) | vigente | a |  |  |
| 41 | VI.1 | vigente | c |  |  |
| 42 | VI.1 | vigente | d |  |  |
| 43 | VI.1 | vigente | c |  |  |
| 44 | VI.2 | vigente | d |  | Revisado R2 bloque VI: las páginas de Microsoft en español siguen diciendo «Configuración › Sistema › Acerca de» (`content/age-administrativo-c1/sources/otros/ms-win-version.html`); la etiqueta no ha cambiado. |
| 45 | VI.2 | vigente | c |  |  |
| 46 | VI.3 | vigente-con-nota | d |  | Etiqueta actual: los diseños están en el menú «Ver» de la barra de comandos del Explorador; Windows 11 no tiene la pestaña «Vista» de la cinta. |
| 47 | VI.2 | vigente | b |  |  |
| 48 | VI.2 | función retirada | a |  | Cortana se retiró en Windows 11 (app sin soporte desde 2023) y la sustituye Copilot. |
| 49 | VI.3 | vigente-con-nota | a |  | Etiqueta actual: el nodo «Acceso rápido» del Explorador pasa a «Inicio», que mantiene una sección «Acceso rápido». Sin confirmar en la interfaz española. |
| 50 | VI.2 | función retirada | b |  | El Reconocimiento de voz de Windows quedó en desuso en 2023 y se retiró a partir de Windows 11 24H2 (lo sustituye Acceso por voz), así que la opción d tampoco es hoy una herramienta de Windows. |
| 51 | VI.2 | función retirada | c |  | El Centro de actividades de Windows 10 no existe en Windows 11 (Configuración rápida y Centro de notificaciones); «Acerca de» sigue vigente en Windows 11 (revisado R2 bloque VI). |
| 52 | VI.4 | vigente | c |  |  |
| 53 | VI.4 | anulada | ANULADA |  |  |
| 54 | VI.4 | vigente | a |  |  |
| 55 | VI.5 | vigente | b |  |  |
| 56 | VI.5 | vigente | b |  |  |
| 57 | VI.5 | vigente | b |  |  |
| 58 | VI.5 | anulada | ANULADA |  |  |
| 59 | VI.5 | vigente | d |  |  |
| 60 | VI.5 | vigente | d |  |  |
| 61 | VI.6 | vigente | d |  |  |
| 62 | VI.6 | vigente | c |  |  |
| 63 | VI.6 | vigente | c |  |  |
| 64 | VI.6 | vigente | b |  |  |
| 65 | VI.8 | vigente | c |  |  |
| 66 | VI.8 | vigente | d |  |  |
| 67 | VI.8 | vigente | c |  |  |
| 68 | VI.8 | fuera de temario (programa 2026) | c |  |  |
| 69 | VI.8 (o VI.7) | vigente | d |  |  |
| 70 | VI.8 | fuera de temario (programa 2026) | d |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.6 | anulada | ANULADA |  |  |
| 2 | V.4 (o IV.5) | vigente | d |  |  |
| 3 | VI.6 | vigente | c |  |  |
| 4 | III.3 | vigente | b |  |  |
| 5 | VI.1 | vigente | b |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | II.2 | vigente | a |  |  |
| 2 | II.1 | vigente | b |  |  |
| 3 | II.1 | vigente | c |  |  |
| 4 | III.6 | vigente | d |  |  |
| 5 | III.3 (o III.6) | vigente | c |  |  |
| 6 | III.3 (o III.6) | vigente | c |  |  |
| 7 | V.3 (o V.6) | vigente | a |  |  |
| 8 | III.4 | vigente | c |  |  |
| 9 | III.4 | vigente | b |  |  |
| 10 | V.6 (o V.3) | vigente-con-nota | c | Clave oficial discutida: parte de la doctrina sitúa el documento D en la adjudicación (opción b), no en la formalización. |  |
| 11 | III.4 (o V.6) | vigente | c |  |  |
| 12 | III.4 | vigente | a |  |  |
| 13 | V.2 | vigente | b |  |  |
| 14 | IV.7 | vigente | d |  |  |
| 15 | IV.1 | vigente | c |  |  |
| 16 | IV.5 | vigente | d |  |  |
| 17 | IV.5 | norma modificada: TREBEP art. 49.c | a |  | La clave oficial (a, 16 semanas) respondía a la norma vigente cuando se celebró el examen (2022). El RDL 9/2025, de 29 de julio, amplió a 19 semanas el permiso del progenitor diferente de la madre biológica, y el RDL 42/2026, de 24 de noviembre, lo fija en 20 para los hechos causantes producidos desde el 26-11-2026, aunque la semana adicional solo puede solicitarse desde el 1-3-2027 (art. 49.1.a) TREBEP y disposición transitoria única RDL 42/2026, m04-l05); la opción a ya no es correcta. |
| 18 | IV.4 | vigente | b |  |  |
| 19 | IV.6 | vigente | c |  |  |
| 20 | IV.4 (o III.7) | vigente | b |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 | vigente | b |  |  |
| 2 | IV.5 | vigente | b |  |  |
| 3 | III.6 | vigente | d |  |  |
| 4 | III.4 | vigente | b |  |  |
| 5 | IV.4 (o III.7) | vigente | b |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 (o III.5) | vigente | c |  |  |
| 2 | III.3 | vigente | d |  |  |
| 3 | III.3 | vigente | a |  |  |
| 4 | III.3 (o III.5) | vigente-con-nota | a | Clave oficial discutida: la opción clave toma la salvedad del art. 95.4 Ley 39/2015, pensada para la caducidad por inactividad del interesado; la opción c también es defendible por el art. 25.1.b. |  |
| 5 | III.3 (o III.5) | vigente | c |  |  |
| 6 | III.2 (o III.3) | vigente | b |  |  |
| 7 | II.2 | vigente | a |  |  |
| 8 | II.2 | vigente | d |  |  |
| 9 | III.4 | anulada | ANULADA |  |  |
| 10 | III.4 | anulada | ANULADA |  |  |
| 11 | V.6 (o V.3) | vigente | a |  |  |
| 12 | V.2 | vigente | a |  |  |
| 13 | V.2 | vigente | b |  |  |
| 14 | V.2 | anulada | ANULADA |  |  |
| 15 | IV.4 | vigente | c |  |  |
| 16 | IV.5 | vigente | d |  |  |
| 17 | IV.4 | vigente | b |  |  |
| 18 | IV.8 (o V.4) | vigente | b |  |  |
| 19 | IV.3 | vigente | c |  |  |
| 20 | IV.3 | vigente | a |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | b |  |  |
| 2 | IV.5 | norma modificada: TREBEP art. 48.a | a |  | Desde el RDL 5/2023, de 28 de junio, el accidente grave de un pariente de segundo grado da cuatro días hábiles sin distinguir localidad; la clave (dos días) ya no es correcta. |
| 3 | V.2 | vigente | d |  |  |
| 4 | V.4 | vigente | d |  |  |
| 5 | V.2 | vigente | c |  |  |

## conv2020_X — OEP 2020 (convocatoria 2020, cuestionario 19 ADVO-LI), examen 2022 — llamamiento extraordinario

- Fecha del examen: no impresa (PDF creado el 28-03-2022; el supuesto I cita hechos de enero de 2022).
- Cuestionario: `sources/examenes-oficiales/conv2020_extraordinario_cuestionario.pdf`. Plantilla definitiva: `sources/examenes-oficiales/conv2020_extraordinario_plantilla-definitiva.pdf`.

### Primera parte

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | I.1 | vigente | a |  |  |
| 2 | I.2 | vigente | c |  |  |
| 3 | I.4 | vigente | d |  |  |
| 4 | I.4 | vigente | d |  |  |
| 5 | I.7 | vigente | a |  |  |
| 6 | I.7 | vigente | c |  |  |
| 7 | I.7 | vigente | d |  |  |
| 8 | I.7 | vigente | b |  |  |
| 9 | I.8 | vigente | b |  |  |
| 10 | I.5 | vigente | a |  |  |
| 11 | I.9 | vigente | c | Clave oficial discutida: el art. 152.1 CE exige Asamblea Legislativa solo en los Estatutos aprobados por el procedimiento del art. 151, lo que hace incorrecta la c; pero el referéndum del art. 152.2 CE se refiere a esos mismos Estatutos, y la reforma de los demás sigue el art. 147.3 CE (procedimiento del Estatuto y ley orgánica), sin referéndum, de modo que b también es incorrecta leída para todos. |  |
| 12 | I.11 | vigente | b |  |  |
| 13 | I.11 | vigente | b |  |  |
| 14 | I.11 | vigente-con-nota | c | Clave oficial discutida: la opción clave es imprecisa: cada Gobierno propone a sus comisarios, pero los nombra el Consejo Europeo. |  |
| 15 | II.1 | vigente | d |  |  |
| 16 | II.1 | vigente | a |  |  |
| 17 | II.1 (o III.7) | norma modificada: RD 366/2007 art. 13 (cambio-pendiente, desde 02-01-2027) | b |  | El RD 707/2026 (disposición final 1.ª) reescribe el art. 13 del RD 366/2007 con efectos de 2-1-2027 y la nueva redacción ya no menciona las versiones simplificadas; la clave vale hasta esa fecha. Excluida del set por R3.5. Confirmado en R1: el nuevo art. 13.1 remite al art. 10 del Reglamento aprobado por el RD 707/2026 (lectura fácil), que tampoco recoge esa fórmula. |
| 18 | II.1 | vigente | d |  |  |
| 19 | II.1 | vigente | b |  |  |
| 20 | II.1 | vigente | b |  |  |
| 21 | II.2 | vigente | c |  |  |
| 22 | II.3 | vigente | a |  |  |
| 23 | II.4 | vigente | d |  |  |
| 24 | II.4 | vigente | c |  |  |
| 25 | III.6 | vigente | b |  |  |
| 26 | III.3 | vigente | d |  | Errata: el plazo supletorio de tres meses está en el art. 21.3 Ley 39/2015, no en el 21.2 que cita el enunciado. |
| 27 | III.4 | vigente | a |  |  |
| 28 | III.4 | vigente | b |  |  |
| 29 | III.4 | vigente | c |  |  |
| 30 | IV.1 | vigente | b |  |  |
| 31 | IV.2 | norma modificada: RD 829/2023 art. 1 | a |  | Desde el RD 829/2023, de 20 de noviembre, la función pública pertenece al Ministerio para la Transformación Digital y de la Función Pública, y la OEP se aprueba a propuesta de su titular; ninguna opción es ya correcta. |
| 32 | IV.4 | vigente | b |  |  |
| 33 | V.4 (o IV.3) | vigente | a |  |  |
| 34 | IV.1 (o IV.8) | vigente | a |  |  |
| 35 | IV.8 | vigente | d | Clave oficial discutida: a, b y c figuran en el anexo II del IV Convenio colectivo único (letras j, a y h: funciones que corresponden al personal funcionario o cuyo desempeño no es requerido en el ámbito del Convenio) y d no; el enunciado copia el título del anexo, de modo que la clave d solo vale si se lee como la función que no figura en él. |  |
| 36 | V.2 | vigente | b |  |  |
| 37 | V.1 | vigente | a |  |  |
| 38 | V.4 | vigente | a |  |  |
| 39 | V.6 | vigente | c |  |  |
| 40 | I.11 | vigente | b |  |  |
| 41 | VI.1 | vigente | d |  |  |
| 42 | VI.1 | vigente | a |  |  |
| 43 | VI.1 | vigente | c |  |  |
| 44 | VI.2 (o VI.3) | vigente | b |  |  |
| 45 | VI.3 | función retirada | a |  | WordPad se eliminó de Windows 11 a partir de la versión 24H2 (2024); la comparación con el Bloc de notas ya no es posible. |
| 46 | VI.2 | función retirada | a |  | En Windows 11 22H2 el Asistente de concentración se sustituyó por «No molestar» (notificaciones) y «Concentración» (sesiones); la pregunta solo se responde para Windows 10. |
| 47 | VI.3 | vigente | b |  |  |
| 48 | VI.3 | vigente | b |  |  |
| 49 | VI.3 | vigente | d |  |  |
| 50 | VI.3 | vigente | b |  |  |
| 51 | VI.3 | vigente | b |  |  |
| 52 | VI.4 | vigente | b |  |  |
| 53 | VI.4 | vigente | c |  |  |
| 54 | VI.4 | función retirada | b |  | Microsoft indica que «Presentar en línea» (Office Presentation Service) ya no está disponible en la mayoría de versiones de Word para Windows; no figura en Word de Microsoft 365. |
| 55 | VI.4 | vigente | a |  |  |
| 56 | VI.5 | vigente | d |  |  |
| 57 | VI.5 | vigente | a |  |  |
| 58 | VI.6 | vigente | d |  |  |
| 59 | VI.6 | vigente | a |  |  |
| 60 | VI.6 | vigente | c |  |  |
| 61 | VI.7 | vigente | b |  |  |
| 62 | VI.7 | vigente | d |  |  |
| 63 | VI.7 | vigente | c |  |  |
| 64 | VI.7 | vigente | b |  |  |
| 65 | VI.7 | vigente | a |  |  |
| 66 | VI.7 | vigente | d |  |  |
| 67 | VI.7 | vigente | a |  |  |
| 68 | VI.7 | vigente | c |  |  |
| 69 | VI.8 | vigente | b |  |  |
| 70 | VI.8 (o VI.1) | vigente | c |  |  |

### Primera parte — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | VI.7 | vigente | b |  |  |
| 2 | III.3 (o I.8) | vigente | b |  |  |
| 3 | IV.5 (o IV.1) | vigente | b |  |  |
| 4 | V.3 | vigente | c |  |  |
| 5 | III.4 | vigente | c |  |  |

### Supuesto I

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.4 (o V.6) | vigente | a |  |  |
| 2 | III.4 | vigente | b |  |  |
| 3 | III.6 | vigente | b |  |  |
| 4 | III.2 | vigente | b |  |  |
| 5 | III.3 (o III.6) | vigente-con-nota | d |  | Denominación actual: «Ministra de Hacienda y Función Pública» → hoy, titular del Ministerio de Hacienda (RD 829/2023). |
| 6 | III.3 | vigente | d |  |  |
| 7 | II.1 | vigente | c |  |  |
| 8 | V.2 | vigente | a |  |  |
| 9 | V.2 | vigente | b |  |  |
| 10 | V.3 (o III.4) | vigente | a |  |  |
| 11 | V.2 | vigente-con-nota | c | Clave oficial discutida: la opción a también puede ser correcta según el nivel de vinculación del concepto 206 que fije la ley de presupuestos. |  |
| 12 | V.6 (o V.3) | vigente-con-nota | c | Clave oficial discutida: el art. 56.1.b RLGS (RD 887/2006) permite convocar en el ejercicio anterior si el crédito figura en el proyecto de PGE remitido a las Cortes. |  |
| 13 | V.3 (o V.6) | vigente | b |  |  |
| 14 | V.6 (o V.3) | vigente | b |  |  |
| 15 | IV.3 (o IV.2) | vigente | a |  |  |
| 16 | V.4 | vigente | c |  |  |
| 17 | IV.4 | vigente | c |  |  |
| 18 | IV.7 (o IV.9) | vigente | a |  |  |
| 19 | IV.5 | vigente | d |  |  |
| 20 | IV.4 | vigente | a |  |  |

### Supuesto I — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.5 | vigente | c |  |  |
| 2 | II.1 | vigente | a |  |  |
| 3 | III.6 | vigente | b |  |  |
| 4 | III.3 | vigente | c |  |  |
| 5 | IV.5 | vigente | d |  |  |

### Supuesto II

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | III.3 | vigente | c |  |  |
| 2 | III.3 | vigente | a |  |  |
| 3 | III.3 (o III.5) | vigente | a |  |  |
| 4 | III.3 | vigente | d |  | Errata: la opción d nombra a «D. Raúl» en lugar de D. Ángel. |
| 5 | III.3 (o III.2) | vigente-con-nota | c | Clave oficial discutida: el art. 90.3 se refiere al recurso ordinario y la reposición es potestativa, de modo que la clave es discutible. |  |
| 6 | III.3 (o III.5) | vigente | d |  |  |
| 7 | III.3 | vigente | d |  |  |
| 8 | III.3 | vigente | a |  |  |
| 9 | II.1 (o III.7) | vigente | b |  |  |
| 10 | V.5 | vigente | c |  |  |
| 11 | V.5 | vigente | c |  |  |
| 12 | V.5 | vigente | b |  |  |
| 13 | V.6 (o III.4) | vigente | a |  |  |
| 14 | III.4 | vigente | b |  |  |
| 15 | IV.2 (o IV.3) | vigente | d |  |  |
| 16 | IV.4 | vigente | b |  |  |
| 17 | IV.5 | vigente | c |  |  |
| 18 | IV.1 | vigente | a |  |  |
| 19 | IV.6 | vigente | b |  |  |
| 20 | IV.8 | vigente | b |  |  |

### Supuesto II — preguntas de reserva

| Nº | Tema | Estado | Clave | Nota de clave | Nota |
|---|---|---|---|---|---|
| 1 | IV.4 (o IV.7) | vigente | c |  |  |
| 2 | III.3 | vigente | a |  |  |
| 3 | IV.3 | vigente-con-nota | d | Clave oficial discutida: la opción clave nombra una «Secretaria de Estado de Hacienda y Función Pública»; el órgano era la Secretaría de Estado de Función Pública. | Denominación actual: Secretaría de Estado de Función Pública, del Ministerio para la Transformación Digital y de la Función Pública (RD 829/2023). |
| 4 | III.2 | vigente | c |  |  |
| 5 | III.4 | vigente | a |  |  |
