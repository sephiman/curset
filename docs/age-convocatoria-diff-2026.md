# Convocatoria 2026 against 2025: diff for `age-administrativo-c1` and `age-auxiliar-c2`

Read-only study, 2026-12-08. Nothing in `content/` was changed except the saved PDF (below). Nothing is committed.

## Source

| | |
|---|---|
| Disposición | Resolución de 24 de noviembre de 2026, de la Secretaría de Estado de Función Pública, por la que se convocan procesos selectivos para el ingreso y el acceso en Cuerpos de la Administración General del Estado, y se encarga su realización a la Comisión Permanente de Selección |
| BOE | núm. 294, jueves 26 de noviembre de 2026, Sec. II.B, págs. 160976–161064 |
| Identifier | BOE-A-2026-24839 |
| URL | https://www.boe.es/boe/dias/2026/11/26/pdfs/BOE-A-2026-24839.pdf (page: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839) |
| Downloaded | 2026-12-08, 978 594 bytes, 89 pages |
| sha256 | `62aee4903c08daebac465de8542758a920567076db602a83f2708a3cd2b23989` |
| Saved as | `content/age-administrativo-c1/sources/convocatorias/2026-11-26_BOE-A-2026-24839_convocatoria.pdf` and `content/age-auxiliar-c2/sources/convocatorias/2026-11-26_BOE-A-2026-24839_convocatoria.pdf` (same bytes, same sha256) |
| Oferta | Real Decreto 387/2026, de 6 de mayo (OEP 2026) |
| C1 text | Anexo III, BOE págs. 161007–161011 (Anexo IV starts on 161011), code 1135 |
| C2 text | Anexo I, BOE págs. 160999–161002 (Anexo II starts on 161002), code 1146 |

The previous convocatoria is BOE-A-2025-26262 (BOE núm. 306, 22-12-2025), sha256 `c3063f0665554d67fcb9f45a8a4f59dba9bb883e197ad3c3269539927c35bb47`, which both `sources/programa.md` follow.

**Method.** The «old» text is the one in each `programa.md`, which was copied verbatim from the 2025 PDF. The «new» text comes from `pdftotext -layout` of the 2026 PDF, header/footer lines removed and broken lines joined, the same treatment `programa.md` states for itself. Every quotation below was cut by script from those two texts, not retyped. The word-level differences were computed with `difflib`, so they are exhaustive for the Anexo. I also diffed the 51 and 30 programme entries one by one: **9 of 51 (C1) and 7 of 30 (C2) differ**, the rest are byte-identical.

## Summary

| | C1 Administrativo (Anexo III) | C2 Auxiliar (Anexo I) |
|---|---|---|
| Plazas, ingreso libre | 2.512 → **2.300** (cupo 230 → **223**) | 1.700 → **1.450** (cupo 156 → **141**) |
| Exam structure, questions, reserve | unchanged | unchanged |
| Time | unchanged, 100 min | **90 → 110 min** |
| Penalty, scoring, minimums, condition to grade part 2, tie-breaks | unchanged | unchanged |
| Windows 11 / Microsoft 365 desktop | unchanged | unchanged |
| Programme | 51 entries (6 blocks, 45 temas): **9 temas reworded**; none added, removed or renumbered | 30 entries (2 blocks, 28 temas): **7 temas reworded**; none added, removed or renumbered |
| Substance that moves | VI.2 loses «Copilot»; VI.6 loses «Importación, vinculación y exportación de datos»; VI.7 gains «Microsoft Teams y OneDrive»; VI.8 swaps «La Red Internet: origen, evolución y estado actual…» for «Asistentes de inteligencia artificial en el puesto de trabajo» | the same four, in II.6, II.10, II.11, II.12 |
| Pure wording | I.9, II.4, III.3 capitals; IV.8 «Convenio colectivo único»; VI.1 «seguridad de la información» | I.3 «y del Senado»; I.9 capital; II.5 «seguridad de la información» |
| Exam date | not fixed | not fixed |
| Solicitudes | 20 días hábiles from 27-11-2026 | same |

Numbering, ids and the Spanish module structure do not move: no temas were added or removed, so `mNN-lMM` ids and `question-keys.tsv` are unaffected. This is a title-and-content change, not an identity change.

---

# A. C1: Cuerpo General Administrativo, ingreso libre (Anexo III)

## A.1 Exam rules, old against new, verbatim

Each block is one paragraph (or clause) of the Anexo. «Antes» is 2025 (`programa.md`), «Ahora» is 2026. Where the two are the same the text is quoted once. Typographic variants are noted but do not count as changes: «sólo» → «solo», «éstas» → «estas», «cómo» → «como», «por ciento» → «%».

#### Plazas — CAMBIA

Antes (2025): «1. El número de plazas convocadas en el Cuerpo General Administrativo de la Administración del Estado por el sistema de ingreso libre, código 1135, será de 2.512 plazas, de las que 230 se reservarán para ser cubiertas por personas con discapacidad con un grado igual o superior al 33 por ciento. El total de las plazas convocadas se establece de acuerdo con lo siguiente: – al Real Decreto 656/2024, de 2 de julio, corresponden 12 plazas, de las cuales 1 se reservará para ser cubierta por personas con discapacidad. – al Real Decreto 651/2025, de 15 de julio, al que corresponden 2.500 plazas, de las cuales 229 se reservarán para ser cubiertas por personas con discapacidad.»

Ahora (2026): «1. El número de plazas convocadas en el Cuerpo General Administrativo de la Administración del Estado por el sistema de ingreso libre, código 1135, será de 2.300 plazas, de las que 223 se reservarán para ser cubiertas por personas con discapacidad con un grado igual o superior al 33 %.»

Diferencias palabra a palabra: «2.512» → «2.300»; «230» → «223»; «por ciento. El total de las plazas convocadas se establece de acuerdo con lo siguiente: – al Real Decreto 656/2024, de 2 de julio, corresponden 12 plazas, de las cuales 1 se reservará para ser cubierta por personas con discapacidad. – al Real Decreto 651/2025, de 15 de julio, al que corresponden 2.500 plazas, de las cuales 229 se reservarán para ser cubiertas por personas con discapacidad.» → «%.».

#### Estructura del proceso — sin cambio

> 2. Proceso de selección. El proceso de selección estará formado por un ejercicio único que constará de las dos partes que a continuación se indican, ambas obligatorias y eliminatorias y que se realizarán conjuntamente.

#### Primera parte: preguntas y reserva — sin cambio (solo ortografía o puntuación)

Antes (2025): «2.1 Primera parte: consistirá en contestar por escrito un cuestionario de un máximo de 70 preguntas. De éstas, 40 versarán sobre las materias previstas en los bloques I, II, III, IV y V del programa recogido en el punto 6 del presente anexo, y 30 serán del bloque VI; podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 70 anteriores.»

Ahora (2026): «2.1 Primera parte: consistirá en contestar por escrito un cuestionario de un máximo de 70 preguntas. De estas, 40 versarán sobre las materias previstas en los bloques I, II, III, IV y V del programa recogido en el punto 6 del presente anexo, y 30 serán del bloque VI; podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 70 anteriores.»

Diferencias (solo forma): «éstas,» → «estas,».

#### Versiones de software — sin cambio

> Las preguntas sobre temas de ofimática del bloque VI relacionados con Windows y Office estarán referidas, en concreto, a las siguientes versiones: Windows 11 y Microsoft 365 versión de escritorio.

#### Segunda parte: supuestos, preguntas y reserva — sin cambio

> 2.2 Segunda parte: consistirá en contestar por escrito un supuesto de carácter práctico a elegir entre dos propuestos, relacionados con materias de los bloques II, III, IV y V del programa. Cada supuesto práctico se desglosará en 20 preguntas, y podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 20 anteriores.

#### Tiempo — sin cambio

> El tiempo máximo de realización de este ejercicio será de cien minutos.

#### Respuestas y penalización — sin cambio (solo ortografía o puntuación)

Antes (2025): «El cuestionario de ambas partes estará compuesto por preguntas con respuestas alternativas, de las cuales sólo una de ellas es correcta. Para su realización, las personas aspirantes deberán señalar en la hoja de examen las opciones de respuesta que estimen válidas de acuerdo con las instrucciones que se faciliten. Todas las preguntas tendrán el mismo valor y cada contestación errónea se penalizará descontando un tercio del valor de una respuesta correcta. Las respuestas en blanco no penalizan.»

Ahora (2026): «El cuestionario de ambas partes estará compuesto por preguntas con respuestas alternativas, de las cuales solo una de ellas es correcta. Para su realización, las personas aspirantes deberán señalar en la hoja de examen las opciones de respuesta que estimen válidas de acuerdo con las instrucciones que se faciliten. Todas las preguntas tendrán el mismo valor y cada contestación errónea se penalizará descontando un tercio del valor de una respuesta correcta. Las respuestas en blanco no penalizan.»

Diferencias (solo forma): «sólo» → «solo».

#### Supuesto no marcado — sin cambio

> No será corregida la segunda parte del ejercicio en el caso de que no tenga señalado el supuesto elegido, que se señalen ambos supuestos o que la marca no sea válida.

#### Marcas válidas — sin cambio (solo ortografía o puntuación)

Antes (2025): «No se corregirán aquellas respuestas cuyas marcas no hayan sido cumplimentadas según las instrucciones que figurarán al dorso de la hoja de respuestas de examen, y que se incluyen como anexo XI en esta convocatoria, considerándose cualquier otra marca como no válida y quedando en ese caso la pregunta cómo no contestada.»

Ahora (2026): «No se corregirán aquellas respuestas cuyas marcas no hayan sido cumplimentadas según las instrucciones que figurarán al dorso de la hoja de respuestas de examen, y que se incluyen como anexo XI en esta convocatoria, considerándose cualquier otra marca como no válida y quedando en ese caso la pregunta como no contestada.»

Diferencias (solo forma): «cómo» → «como».

#### Calificación: primera parte (2.3.1 a) — sin cambio

> a) Primera parte: se calificará de 0 a 50 puntos, y será necesario obtener una calificación mínima de 25 puntos para superarla. La Comisión Permanente de Selección fijará la puntuación directa mínima necesaria que se debe alcanzar en esta primera parte para que pueda evaluarse la segunda.

#### Calificación: segunda parte y condición para calificarla (2.3.1 b) — sin cambio

> b) Segunda parte: se calificará de 0 a 50 puntos, y será necesario obtener una calificación mínima de 25 puntos para superarla. La Comisión Permanente de Selección fijará la puntuación directa mínima necesaria que se debe alcanzar en esta segunda parte para superar el ejercicio.

#### Transformación y mínimos (2.3.2) — sin cambio (solo ortografía o puntuación)

Antes (2025): «2.3.2 En cada una de las partes del ejercicio, la calificación resultará de la transformación de las puntuaciones directas que se deriven de los baremos establecidos por la Comisión Permanente de Selección, teniendo en cuenta lo siguiente: Las puntuaciones directas mínimas que la Comisión Permanente de Selección fije para superar cada parte del ejercicio equivaldrán a las calificaciones mínimas necesarias para superarlas. Las puntuaciones directas mínimas no podrán ser inferiores al 30 por ciento de la puntuación directa máxima obtenible. Las puntuaciones directas máximas obtenibles equivaldrán a las calificaciones máximas del ejercicio. Con el fin de respetar los principios de publicidad, transparencia, objetividad y seguridad jurídica que deben regir el acceso al empleo público, el órgano de selección deberá publicar, con anterioridad a la realización de la prueba, los criterios de corrección, valoración y superación de aquella, que no estén expresamente establecidos en las bases de esta convocatoria.»

Ahora (2026): «2.3.2 En cada una de las partes del ejercicio, la calificación resultará de la transformación de las puntuaciones directas que se deriven de los baremos establecidos por la Comisión Permanente de Selección, teniendo en cuenta lo siguiente: Las puntuaciones directas mínimas que la Comisión Permanente de Selección fije para superar cada parte del ejercicio equivaldrán a las calificaciones mínimas necesarias para superarlas. Las puntuaciones directas mínimas no podrán ser inferiores al 30 % de la puntuación directa máxima obtenible. Las puntuaciones directas máximas obtenibles equivaldrán a las calificaciones máximas del ejercicio. Con el fin de respetar los principios de publicidad, transparencia, objetividad y seguridad jurídica que deben regir el acceso al empleo público, el órgano de selección deberá publicar, con anterioridad a la realización de la prueba, los criterios de corrección, valoración y superación de aquella que no estén expresamente establecidos en las bases de esta convocatoria.»

Diferencias (solo forma): «por ciento» → «%»; «aquella,» → «aquella».

#### Calificación final y desempates (2.3.3) — redacción, sin efecto en las reglas

Antes (2025): «2.3.3 La calificación final de las personas aspirantes vendrá determinada por la calificación obtenida en el ejercicio único. En el supuesto de que dos o más aspirantes obtuvieran la misma calificación total, el orden se establecerá atendiendo a los siguientes criterios referidos al ejercicio único: Primero: la mayor calificación obtenida en la primera parte; segundo: el mayor número de respuestas correctas obtenidas en la primera parte; tercero: el mayor número de respuestas correctas obtenidas en la segunda parte; cuarto: el menor número de contestaciones erróneas realizadas en la primera parte; quinto: el menor número de contestaciones erróneas realizadas en la segunda parte. Por último, se aplicará el orden de actuación de las personas aspirantes indicado en los puntos 8.1 y 8.2 de las normas comunes.»

Ahora (2026): «2.3.3 La calificación final de las personas aspirantes vendrá determinada por la calificación obtenida en el ejercicio único. En el supuesto de que dos o más personas aspirantes obtuvieran la misma calificación total, el orden se establecerá atendiendo a los siguientes criterios referidos al ejercicio único: Primero: la mayor calificación obtenida en la primera parte; segundo: el mayor número de respuestas correctas obtenidas en la primera parte; tercero: el mayor número de respuestas correctas obtenidas en la segunda parte; cuarto: el menor número de contestaciones erróneas realizadas en la primera parte; quinto: el menor número de contestaciones erróneas realizadas en la segunda parte. Por último, se aplicará el orden de actuación de las personas aspirantes indicado en los puntos 8.1 y 8.2 de las normas comunes.»

Diferencias palabra a palabra: «» → «personas».


**Reading of A.1.** The only substantive changes in the exam rules are the plaza numbers. The «punto 6» slip in 2.1 and 2.2 is still there (the programme is point 3 and there is no point 6); `programa.md` already copies it as printed. The BOE no longer breaks the plazas down by Real Decreto: the 2025 text listed RD 656/2024 (12 plazas, 1 cupo) and RD 651/2025 (2.500, 229); the 2026 text gives only the total, and the common-norm table 2.1 gives 2.077 acceso general + 223 discapacidad = 2.300, all from the 2026 RD.

## A.2 Programme: what changed and what it touches

Programme point 3 of Anexo III. Blocks and their titles are unchanged (I «Organización del Estado y de la Administración pública», II «Organización de oficinas públicas», III «Derecho administrativo general», IV «Gestión de personal», V «Gestión financiera», VI «Informática básica y ofimática»). Block counts are the same: I 11, II 4, III 7, IV 9, V 6, VI 8 = 45 temas. Temas not listed below are byte-identical.

**Esquemas.** None of the affected lessons has an `::::esquema` block, so no esquema rows are touched. **Cases.** The 20 supuestos `sp-01`–`sp-20` rest on bloques II–V and carry a `lesson:` per question. The only changed temas in that range are title-level (II.4, III.3, IV.8), so no case question needs rewriting. **Presets.** None in C1 depends on the changed temas (see A.4).

**I.9**

- Antes: «La Organización territorial del Estado: las Comunidades Autónomas. Constitución y distribución de competencias entre el Estado y las Comunidades Autónomas. Estatutos de Autonomía.»
- Ahora: «La organización territorial del Estado: las Comunidades Autónomas. Constitución y distribución de competencias entre el Estado y las Comunidades Autónomas. Estatutos de Autonomía.»
- Toca: solo la mayúscula («Organización» → «organización»). `m01-l09`: título en `course.yaml` y H1 de la lección. Nada más: 0 esquemas, sin pregunta ni preset afectados.

**II.4**

- Antes: «La protección de datos personales y su régimen Jurídico: principios, derechos, responsable y encargado del tratamiento, delegado y autoridades de protección de datos. Derechos digitales.»
- Ahora: «La protección de datos personales y su régimen jurídico: principios, derechos, responsable y encargado del tratamiento, delegado y autoridades de protección de datos. Derechos digitales.»
- Toca: solo la mayúscula («Jurídico» → «jurídico»). `m02-l04`: título en `course.yaml` y H1.

**III.3**

- Antes: «Las Leyes del Procedimiento Administrativo Común de las Administraciones Públicas y del Régimen Jurídico del Sector Público. Procedimiento administrativo común y su alcance: iniciación, ordenación, instrucción y terminación. La revisión de los actos en vía administrativa: revisión de oficio y recursos administrativos. El recurso contencioso-administrativo. Actividad administrativa impugnable. Las partes: capacidad, legitimación, representación y defensa.»
- Ahora: «Las leyes del Procedimiento Administrativo Común de las Administraciones Públicas y del Régimen Jurídico del Sector Público. Procedimiento administrativo común y su alcance: iniciación, ordenación, instrucción y terminación. La revisión de los actos en vía administrativa: revisión de oficio y recursos administrativos. El recurso contencioso-administrativo. Actividad administrativa impugnable. Las partes: capacidad, legitimación, representación y defensa.»
- Toca: solo la mayúscula («Leyes» → «leyes»). `m03-l03`: título en `course.yaml` y H1.

**IV.8**

- Antes: «El personal laboral al servicio de las Administraciones públicas. Selección. Derechos, deberes e incompatibilidades. El IV Convenio único para el personal laboral de la Administración General del Estado: ámbito de aplicación y sistema de clasificación.»
- Ahora: «El personal laboral al servicio de las Administraciones públicas. Selección. Derechos, deberes e incompatibilidades. El IV Convenio colectivo único para el personal laboral de la Administración General del Estado: ámbito de aplicación y sistema de clasificación.»
- Toca: inserta «colectivo» en «IV Convenio colectivo único». `m04-l08`: título en `course.yaml`, H1 (línea 1) y el encabezado `## El IV Convenio único: ámbito de aplicación y sistema de clasificación` (línea 228). El nombre de la norma no cambia, solo la redacción del programa: el cuerpo de la lección (111 menciones de «Convenio único»), las 55 preguntas de `m04-l08` que lo nombran, `m04-l09`, `m05-l04`, los 17 supuestos `sp` y las citas se quedan como están. Solo el título y el encabezado se alinean con el programa.

**VI.1**

- Antes: «Informática básica: conceptos fundamentales sobre el hardware y el software. Sistemas de almacenamiento de datos. Sistemas operativos. Nociones básicas de seguridad informática.»
- Ahora: «Informática básica: conceptos fundamentales sobre el hardware y el software. Sistemas de almacenamiento de datos. Sistemas operativos. Nociones básicas de seguridad de la información.»
- Toca: «seguridad informática» → «seguridad de la información». `m06-l01`: título, H1 y el encabezado `## Nociones básicas de seguridad informática` (línea 92); 3 usos de «seguridad informática» en la lección y 1 en el título. 242 preguntas en la lección y ninguna usa la expresión: no hay que reescribir preguntas. 0 esquemas.

**VI.2**

- Antes: «Introducción al sistema operativo: el entorno Windows. Fundamentos. Trabajo en el entorno gráfico de Windows: ventanas, iconos, menús contextuales, cuadros de diálogo. El escritorio y sus elementos. El menú inicio. Copilot.»
- Ahora: «Introducción al sistema operativo: el entorno Windows. Fundamentos. Trabajo en el entorno gráfico de Windows: ventanas, iconos, menús contextuales, cuadros de diálogo. El escritorio y sus elementos. El menú inicio.»
- Toca: se suprime «Copilot». `m06-l02`: título, H1 y la sección `## Copilot` (líneas 112–137, 26 líneas); 224 preguntas, de ellas 32 sobre Copilot (q036, q325–q328, q330–q349, q351–q356, q359), una de ellas (q344) también sobre Teams. Copilot sale también en `m06-l03` (q167, q263, q264), `m06-l04` (q110, q111) y `m06-l07` (q070, q071, q074, q345), en el glosario (`g-microsoft-copilot`, 8 menciones en `glossary.yaml`, 1 en `glossary-links.es.txt`), en 23 líneas de `citations.es.txt` y en 1 pregunta oficial de la OEP 2025 (`ofi-conv2025-a` q045; está también en -b y -x). Copilot sigue siendo un asistente de IA en el puesto de trabajo: la decisión es retirar la sección de Windows o moverla a `m06-l08` (VI.8).

**VI.6**

- Antes: «Bases de datos: Access 365. Principales funciones y utilidades. Tablas. Consultas. Formularios. Informes. Relaciones. Importación, vinculación y exportación de datos.»
- Ahora: «Bases de datos: Access 365. Principales funciones y utilidades. Tablas. Consultas. Formularios. Informes. Relaciones.»
- Toca: se suprime «Importación, vinculación y exportación de datos». `m06-l06`: título, H1 y la sección `## Importación, vinculación y exportación de datos` (líneas 118–127); 270 preguntas, de ellas hasta 24 mencionan importación, vinculación o exportación (q009, q319, q349 y 21 entre q410 y q456). 0 esquemas. El resto de `m06-l06` no cambia.

**VI.7**

- Antes: «Correo electrónico: Outlook 365. Conceptos elementales y funcionamiento. El entorno de trabajo. Enviar, recibir, responder y reenviar mensajes. Creación de mensajes. Reglas de mensaje. Libreta de direcciones.»
- Ahora: «Correo electrónico: Outlook 365. Conceptos elementales y funcionamiento. Crear, enviar, recibir, responder y reenviar mensajes. Reglas de mensaje. Libreta de direcciones. Entorno colaborativo: Microsoft Teams y OneDrive.»
- Toca: «El entorno de trabajo» y «Creación de mensajes» desaparecen como puntos propios; «Crear, enviar, recibir, responder y reenviar mensajes» los funde; se añade «Entorno colaborativo: Microsoft Teams y OneDrive». `m06-l07`: título, H1, secciones `## El entorno de trabajo` (líneas 44–77), `## Enviar, recibir, responder y reenviar mensajes` y `## Creación de mensajes` (líneas 102–120) a fundir en una sola, y una sección nueva de Teams y OneDrive que hoy no existe (Teams: q036 en `m06-l07` y q344 en `m06-l02`; OneDrive en `m06-l07`: solo q036). Las 241 preguntas actuales son de Outlook y siguen valiendo; hay que escribir preguntas nuevas de Teams y OneDrive, con fuente de Microsoft Learn. OneDrive ya está tratado en `m06-l01` (q063, q232, q235, q236), `m06-l02` (6 preguntas) y `m06-l03`/`m06-l04`: puede reutilizarse sin duplicar.

**VI.8**

- Antes: «La Red Internet: origen, evolución y estado actual. Conceptos elementales sobre protocolos y servicios en Internet. Funcionalidades básicas de los navegadores web.»
- Ahora: «Internet. Funcionalidades básicas de los navegadores web. Asistentes de inteligencia artificial en el puesto de trabajo. Uso responsable y riesgos.»
- Toca: es la reescritura grande. Se van «La Red Internet: origen, evolución y estado actual» y «Conceptos elementales sobre protocolos y servicios en Internet»; se queda «Funcionalidades básicas de los navegadores web» y entra «Asistentes de inteligencia artificial en el puesto de trabajo. Uso responsable y riesgos.». `m06-l08`: título, H1 y las secciones `## Origen, evolución y estado actual` (líneas 8–23), `## Conceptos elementales sobre protocolos y servicios en Internet` (líneas 24–82) y `## Funcionalidades básicas de los navegadores web` (líneas 83–111). De las 182 preguntas, por fuente de la que salen: 42 sobre origen e historia (ISOC 36, Web 4.0 5, dominios.es 1); 39 sobre navegadores (Edge 38, extensiones de Windows 1); el resto, 101, sobre protocolos y servicios (glosario INCIBE 35, ping 24, RFC 1122/1918, WHATWG, cookies, diseño adaptable, menú Inicio). Ninguna pregunta trata de asistentes de IA en el puesto de trabajo: las tres que nombran IA (q038, q039, q042) son de la Comunicación de la Comisión sobre la web 4.0. Hay que escribir una sección de lección y un banco nuevo de IA (uso responsable, riesgos: datos, alucinaciones, sesgos, derechos de autor), con fuentes oficiales (p. ej. INCIBE, AESIA, Reglamento (UE) 2024/1689). Las preguntas de historia y protocolos dejan de estar en el programa: decidir si se retiran o se conservan: la sección «Lo que más cae» de la lección cita 10 puntos que salieron en examen (OEP 2020–2025), casi todos de protocolos, servicios y web.


## A.3 Dates and deadlines the convocatoria gives

| Item | What the BOE says | Where |
|---|---|---|
| Publication | Thursday 26-11-2026, BOE núm. 294 | header |
| Solicitudes | «veinte días hábiles contados a partir del día siguiente al de la fecha de publicación de esta convocatoria en el «Boletín Oficial del Estado»» | norma común 4.6 |
| Last day to apply, computed | counting from Friday 27-11-2026 and skipping Saturdays, Sundays, Tuesday 8-12 (Inmaculada) and Friday 25-12 (Navidad): **Monday 28-12-2026**. It would be 29-12 if Monday 7-12 were also non-working. **Computed, not printed**: the IPS service shows the exact closing day, and the intro lesson should say «veinte días hábiles desde el 27 de noviembre de 2026» and link there. Note that 7.1 declares August inhábil only for the process, **not** for inscripción and subsanación, so it does not affect this count | 4.6, 7.1 |
| Where | electronic only, modelo 790, Punto de Acceso General (IPS), instructions in Anexo XII | 4.1, 4.2 |
| Tasa C1 | 15,57 € libre; 7,79 € promoción interna; familia numerosa general 7,79 € and 3,90 € respectively. Exentas: grado de discapacidad ≥ 33 %; demandantes de empleo ≥ 1 mes sin rechazar oferta y sin rentas superiores al SMI | 4.11, 4.13 |
| Lista provisional | resolution within one month of the end of the plazo (extendable by one month, art. 23 Ley 39/2015), published in the BOE; it also gives «lugar, fecha y hora de comienzo de los ejercicios» | 5.1 |
| Subsanación | 10 días hábiles from the day after that resolution | 5.2 |
| Exam date | **not given.** The convocatoria says only that all first exercises or ejercicios únicos «se celebrarán el mismo día y a la misma hora» (every process of this call, on the same day) | 8.6 |
| Calendar | the organ «deberá publicar un cronograma orientativo con las fechas» | 7.2 |
| Order of actuación | surnames starting with **B** (Resolución de 29-06-2026, BOE 3-07); the 2025 call started with **U** (Resolución de 28-07-2025). If nobody has B, then C, and so on | 8.1, 8.2 |
| Notice of later exercises | 12 h (same exercise) / 24 h (new one) | 8.3 |
| Max. time between exercises | 45 días naturales | 8.4 |
| Duration | whole convocatoria two years from publication, the oposición phase one year, «salvo causa justificada»; August inhábil for the process | 7.1 |
| Legislation | «la que esté vigente a la fecha de celebración de cada ejercicio del proceso selectivo» (identical to 2025) | 11.1 |
| Conservación de la nota | C1 and C2: whoever passes the ejercicio único with a direct score ≥ 50 % of the maximum, but is not selected, keeps the grade for the next convocatoria if the exercises are analogous | 16.1 |

**What can be inferred about the exam date (not stated in the BOE).** It cannot precede the lista provisional (which cannot precede the end of the plazo, about 28-12-2026) plus the 10 días hábiles of subsanación, because the lista announces «lugar, fecha y hora». At the one-month limit that is mid-February 2027 at the earliest. As an analogy only: the 2025 call was published on 22-12-2025 and its exam was held on 23-05-2026 (the C2 2025 paper is dated 23-05-2026 in `docs/age-c2-official-exams-ledger.md`; I did not check the C1 date), five months later. Nothing in this convocatoria commits to a date.

## A.4 What must change in the course

| Where | Change |
|---|---|
| `sources/programa.md` | Rebuild from the 2026 PDF: new header (Resolución de 24-11-2026, BOE núm. 294, págs. 161007–161011, BOE-A-2026-24839, file `convocatorias/2026-11-26_BOE-A-2026-24839_convocatoria.pdf`); Anexo III text and programme as in A.1/A.2; plazas 2.300/223 without the RD breakdown; recount 6 blocks, 45 temas (unchanged). Keep the CPS 2025 notes, labelled as 2025. Replace the closing note «No se incluye la sección «Cambios entre convocatorias»» by a pointer to this file, now that both PDFs exist in `sources/convocatorias/` (the 2024 and 2022 ones still do not). The punto 6 slip stays as the BOE prints it |
| `course.yaml` header | lines 3–4 name BOE-A-2025-26262 and `sources/programa.md`: point to BOE-A-2026-24839 |
| `course.yaml` subtitle | «Ingreso libre · convocatoria OEP 2026» **stays**: the convocatoria is the one of the OEP 2026 (RD 387/2026), so the subtitle was already right |
| `course.yaml` presets (`exams:`) | **No change.** Simulacro, `parte-1`, `parte-2` and the `parte-*` presets keep 70 + 5, 20 + 5, 100 min, 1/3, `minimum_raw` 95/3 and 38/3. Those two minimums are the 2025 CPS cut-offs and stay labelled as 2025 until the CPS publishes the 2026 ones |
| «Cómo es el examen» (`m00-l01`) | lines 3–5 say «La convocatoria de la Oferta de Empleo Público de 2026 traerá las suyas. Cuando se publique, esta lección se revisa contra ella»: rewrite to say it is published, with the date and the resolution. Source list (lines 131–132): BOE-A-2026-24839, anexo III, punto 2, and norma común 11.1. Add the plazas (2.300, 223 for the cupo), the solicitud rule (A.3) and the letter B. The exam rules, time (100 min), penalty and scoring text stay. The CPS 2025 criteria and cut-offs stay as a 2025 record. `course.yaml` summary of `m00-l01` (line ~51) stays («cien minutos») |
| Lesson titles (`course.yaml` and H1 of each lesson) | `m01-l09`, `m02-l04`, `m03-l03` (capitals); `m04-l08` («colectivo»); `m06-l01` («de la información»); `m06-l02` (no «Copilot»); `m06-l06` (no «Importación…»); `m06-l07` (new text); `m06-l08` (new text). Nine titles. Titles are the BOE paragraphs verbatim (see the `course.yaml` header), so they are replaced as the BOE prints them |
| Lessons to rewrite | `m06-l01`: heading only. `m06-l02`: remove or move `## Copilot`. `m06-l06`: remove `## Importación, vinculación y exportación de datos`. `m06-l07`: merge three sections, add Teams and OneDrive. `m06-l08`: restructure around browsers and AI assistants |
| Lessons to write | the **Asistentes de inteligencia artificial en el puesto de trabajo. Uso responsable y riesgos** section (new in both courses) and the **Microsoft Teams y OneDrive** section (new in both) |
| Lessons or sections to retire | `m06-l02` Copilot (26 lines), `m06-l06` import/link/export (10 lines), `m06-l08` origen y evolución (16 lines) and protocols/services (59 lines), if the owner decides to cut rather than keep as complementary |
| Questions | ~32 Copilot questions in `m06-l02` + 9 in `m06-l03/04/07`; up to 24 in `m06-l06`; 42 history + 101 protocols/services in `m06-l08`. Decide retire / keep. New questions to write: Teams, OneDrive, AI assistants (zero today). Official questions that stay in the `ofi-*` sets are untouched (they reproduce past papers) |
| Glossary | `g-microsoft-copilot` and its links stay if Copilot moves to VI.8; new entries for the AI topic as needed |
| Exam-version date («versión vigente el día del examen») | **No date can be fixed from this convocatoria**: it gives none. Keep the R3.5 rule (`docs/age-administrativo-course-requirements.md`): the exam falls in 2027; changes already published with an effect date in 2027 are applied from that date; items whose date is uncertain stay `cambio-pendiente`. The new bound is that the exam is not before about mid-February 2027 (A.3); changes dated before that are certain, changes dated after stay pending until the CPS publishes the date |
| `sources/normativa.yaml` header | line 2: «Fuente del programa: Resolución de 18-12-2025 (BOE-A-2025-26262), Anexo III, punto 3 (45 temas)» → BOE-A-2026-24839 (45 temas, unchanged). The `temas:` lists in each entry need no re-numbering |
| Provenance | per the memory note `c2-provenance-audit`, `test_provenance.py` breaks on any lesson, C1 or source edit until the record is redone: plan that round when the lessons are edited (not re-verified here) |
| Tests / README | no preset test changes for C1. README: update the sentence on the programme source (keep README in sync, user rule) when `programa.md` is rebuilt |

---

# B. C2: Cuerpo General Auxiliar, ingreso libre (Anexo I)

## B.1 Exam rules, old against new, verbatim

#### Plazas — CAMBIA

Antes (2025): «1. El número de plazas convocadas en el Cuerpo General Auxiliar de la Administración del Estado por el sistema de ingreso libre, código 1146, será de 1.700 plazas, de las que 156 se reservarán para ser cubiertas por personas con discapacidad con un grado igual o superior al 33 por ciento. El total de las plazas convocadas se establece de acuerdo con el Real Decreto 651/2025, de 15 de julio, al que corresponden 1.700 plazas, de las cuales 156 se reservarán para ser cubiertas por personas con discapacidad.»

Ahora (2026): «1. El número de plazas convocadas en el Cuerpo General Auxiliar de la Administración del Estado por el sistema de ingreso libre, código 1146, será de 1.450 plazas, de las que 141 se reservarán para ser cubiertas por personas con discapacidad con un grado igual o superior al 33 %.»

Diferencias palabra a palabra: «1.700» → «1.450»; «156» → «141»; «por ciento. El total de las plazas convocadas se establece de acuerdo con el Real Decreto 651/2025, de 15 de julio, al que corresponden 1.700 plazas, de las cuales 156 se reservarán para ser cubiertas por personas con discapacidad.» → «%.».

#### Estructura del proceso — sin cambio

> 2. Proceso de selección. El proceso de selección estará formado por un ejercicio único, que constará de las dos partes que a continuación se indican, ambas obligatorias y eliminatorias, y que se realizarán conjuntamente.

#### Primera parte: preguntas y reserva — sin cambio (solo ortografía o puntuación)

Antes (2025): «2.1 Primera parte: consistirá en contestar por escrito un cuestionario de un máximo de 60 preguntas. De éstas, 30 versarán sobre las materias previstas en el bloque I del programa recogido en el punto 5 del presente anexo, y 30 serán de carácter psicotécnico dirigidas a evaluar aptitudes administrativas, numéricas o verbales propias de las tareas desempeñadas por el Cuerpo General Auxiliar de la Administración del Estado; podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 60 anteriores.»

Ahora (2026): «2.1 Primera parte: consistirá en contestar por escrito un cuestionario de un máximo de 60 preguntas. De estas, 30 versarán sobre las materias previstas en el bloque I del programa recogido en el punto 5 del presente anexo, y 30 serán de carácter psicotécnico, dirigidas a evaluar aptitudes administrativas, numéricas o verbales propias de las tareas desempeñadas por el Cuerpo General Auxiliar de la Administración del Estado; podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 60 anteriores.»

Diferencias (solo forma): «éstas,» → «estas,»; «psicotécnico» → «psicotécnico,».

#### Segunda parte: preguntas y reserva — sin cambio

> 2.2 Segunda parte: consistirá en contestar por escrito un cuestionario de un máximo de 50 preguntas sobre las materias previstas en el bloque II del programa recogido en el punto 5 del presente anexo; podrán preverse 5 preguntas adicionales de reserva que serán valoradas, por su orden, en el caso de que se anule alguna de las 50 anteriores.

#### Versiones de software — sin cambio

> Las preguntas sobre el bloque II relacionadas con Windows y Office estarán referidas, en concreto, a las siguientes versiones: Windows 11 y Microsoft 365 versión de escritorio.

#### Tiempo — CAMBIA

Antes (2025): «El tiempo máximo para la realización de este ejercicio será de noventa minutos.»

Ahora (2026): «El tiempo máximo para la realización de este ejercicio será de ciento diez minutos.»

Diferencias palabra a palabra: «noventa» → «ciento diez».

#### Respuestas y penalización — sin cambio (solo ortografía o puntuación)

Antes (2025): «El cuestionario de ambas partes estará compuesto por preguntas con respuestas alternativas, de las cuales sólo una de ellas será correcta. Para su realización, las personas aspirantes deberán señalar en la hoja de examen las opciones de respuesta que estimen válidas de acuerdo con las instrucciones que se faciliten. Todas las preguntas tendrán el mismo valor y cada contestación errónea se penalizará descontando un tercio del valor de una respuesta correcta. Las respuestas en blanco no penalizan.»

Ahora (2026): «El cuestionario de ambas partes estará compuesto por preguntas con respuestas alternativas, de las cuales solo una de ellas será correcta. Para su realización, las personas aspirantes deberán señalar en la hoja de examen las opciones de respuesta que estimen válidas de acuerdo con las instrucciones que se faciliten. Todas las preguntas tendrán el mismo valor y cada contestación errónea se penalizará descontando un tercio del valor de una respuesta correcta. Las respuestas en blanco no penalizan.»

Diferencias (solo forma): «sólo» → «solo».

#### Marcas válidas — redacción, sin efecto en las reglas

Antes (2025): «No se corregirán aquellas respuestas cuyas marcas no hayan sido cumplimentadas según las instrucciones que figurarán al dorso de la hoja de respuestas de examen, y que se incluyen como anexo XI en esta convocatoria, considerándose cualquier otra marca como no válida y quedando en ese caso la pregunta cómo no contestada.»

Ahora (2026): «No se corregirán aquellas respuestas cuyas marcas no hayan sido cumplimentadas según las instrucciones que figurarán al dorso de la hoja de respuestas de examen, y que se incluyen como anexo XI en esta convocatoria, considerándose cualquier otra marca como no válida, quedando en ese caso la pregunta como no contestada.»

Diferencias palabra a palabra: «válida y» → «válida,»; «cómo» → «como».

#### Calificación: primera parte (2.3.1 a) — sin cambio

> a) Primera parte: se calificará de 0 a 50 puntos, y será necesario obtener una calificación mínima de 25 puntos para superarla. La Comisión Permanente de Selección fijará la puntuación directa mínima necesaria que se debe alcanzar en esta primera parte para que pueda evaluarse la segunda.

#### Calificación: segunda parte y condición para calificarla (2.3.1 b) — sin cambio

> b) Segunda parte: se calificará de 0 a 50 puntos, y será necesario obtener una calificación mínima de 25 puntos para superarla. La Comisión Permanente de Selección fijará la puntuación directa mínima necesaria que se debe alcanzar en esta segunda parte para superar el ejercicio.

#### Transformación y mínimos (2.3.2) — sin cambio (solo ortografía o puntuación)

Antes (2025): «2.3.2 En cada una de las partes del ejercicio, la calificación resultará de la transformación de las puntuaciones directas que se deriven de los baremos establecidos por la Comisión Permanente de Selección, teniendo en cuenta lo siguiente: Las puntuaciones directas mínimas que la Comisión Permanente de Selección fije para superar cada parte del ejercicio equivaldrán a las calificaciones mínimas necesarias para superarlas. Las puntuaciones directas mínimas no podrán ser inferiores al 30 por ciento de la puntuación directa máxima obtenible. Las puntuaciones directas máximas obtenibles equivaldrán a las calificaciones máximas del ejercicio. Con el fin de respetar los principios de publicidad, transparencia, objetividad y seguridad jurídica que deben regir el acceso al empleo público, el órgano de selección deberá publicar, con anterioridad a la realización de la prueba, los criterios de corrección, valoración y superación de aquella, que no estén expresamente establecidos en las bases de esta convocatoria.»

Ahora (2026): «2.3.2 En cada una de las partes del ejercicio, la calificación resultará de la transformación de las puntuaciones directas que se deriven de los baremos establecidos por la Comisión Permanente de Selección, teniendo en cuenta lo siguiente: Las puntuaciones directas mínimas que la Comisión Permanente de Selección fije para superar cada parte del ejercicio equivaldrán a las calificaciones mínimas necesarias para superarlas. Las puntuaciones directas mínimas no podrán ser inferiores al 30 % de la puntuación directa máxima obtenible. Las puntuaciones directas máximas obtenibles equivaldrán a las calificaciones máximas del ejercicio. Con el fin de respetar los principios de publicidad, transparencia, objetividad y seguridad jurídica que deben regir el acceso al empleo público, el órgano de selección deberá publicar, con anterioridad a la realización de la prueba, los criterios de corrección, valoración y superación de aquella que no estén expresamente establecidos en las bases de esta convocatoria.»

Diferencias (solo forma): «por ciento» → «%»; «aquella,» → «aquella».

#### Calificación final y desempates (2.3.3) — redacción, sin efecto en las reglas

Antes (2025): «2.3.3 La calificación final de las personas aspirantes vendrá determinada por la calificación obtenida en el ejercicio único. En el supuesto de que dos o más personas aspirantes obtuvieran la misma calificación total, el orden se establecerá atendiendo a los siguientes criterios referidos al ejercicio único: Primero: la mayor calificación obtenida en la segunda parte; segundo: el mayor número de respuestas correctas obtenidas en la segunda parte; tercero: el mayor número de respuestas correctas obtenidas en la primera parte; cuarto: el menor número de contestaciones erróneas realizadas en la segunda parte; quinto: el menor número de contestaciones erróneas realizadas en la primera parte. Por último, se aplicará el orden de actuación de las personas aspirantes indicado en los puntos 8.1 y 8.2 de las normas comunes.»

Ahora (2026): «2.3.3 La calificación final de las personas aspirantes vendrá determinada por la calificación obtenida en el ejercicio único. En el supuesto de que dos o más personas aspirantes obtuvieran la misma calificación total, el orden se establecerá atendiendo a los siguientes criterios referidos al ejercicio único: Primero: la mayor calificación obtenida en la segunda parte; segundo: el mayor número de respuestas correctas obtenidas en la segunda parte; tercero: el mayor número de respuestas correctas obtenidas en la primera parte; cuarto: el menor número de contestaciones erróneas realizadas en la segunda parte; quinto: el menor número de contestaciones erróneas realizadas en la primera parte. Por último, se aplicará el orden de actuación de las personas aspirantes indicado en las normas comunes 8.1 y 8.2.»

Diferencias palabra a palabra: «los puntos» → «las normas comunes»; «8.2 de las normas comunes.» → «8.2.».


**Reading of B.1.** Two substantive changes: the **time, 90 → 110 minutes**, and the plazas. The first part is still 60 + 5, the second 50 + 5, 1/3 penalty, 0–50 per part, minimum 25, and the CPS fixes the minimum of part 1 «para que pueda evaluarse la segunda» (unchanged, so `requires_previous_pass` stays). The 30 % floor and the tie-break order (second part first) are the same. The «punto 5» slip stays (the programme is point 3). `programa.md` of C2 also stays right in its note that the Anexo does not fix the minimums.

## B.2 Programme: what changed and what it touches

Blocks: I «Organización pública» (16 temas) and II «Actividad administrativa y ofimática» (12 temas), 28 temas, unchanged in count and titles. **Esquemas:** none of the affected lessons has one. **Cases:** C2 has none (its second part is a bloque II questionnaire). **Psicotécnicos:** untouched (the 30 generated types and the first-part split do not change).

**I.3**

- Antes: «Las Cortes Generales: composición, atribuciones y funcionamiento del Congreso de los Diputados y Senado. El Defensor del Pueblo.»
- Ahora: «Las Cortes Generales: composición, atribuciones y funcionamiento del Congreso de los Diputados y del Senado. El Defensor del Pueblo.»
- Toca: solo «y Senado» → «y del Senado». `m01-l03`: título en `course.yaml` y H1.

**I.9**

- Antes: «La Organización territorial del Estado. Las Comunidades Autónomas: Constitución y distribución de competencias entre el Estado y las Comunidades Autónomas. La Administración local: entidades que la integran. La provincia, el municipio y la isla.»
- Ahora: «La organización territorial del Estado. Las Comunidades Autónomas: Constitución y distribución de competencias entre el Estado y las Comunidades Autónomas. La Administración local: entidades que la integran. La provincia, el municipio y la isla.»
- Toca: solo la mayúscula («Organización» → «organización»). `m01-l09`: título en `course.yaml` y H1.

**II.5**

- Antes: «Informática básica: conceptos fundamentales sobre el hardware y el software. Sistemas de almacenamiento de datos. Sistemas operativos. Nociones básicas de seguridad informática.»
- Ahora: «Informática básica: conceptos fundamentales sobre el hardware y el software. Sistemas de almacenamiento de datos. Sistemas operativos. Nociones básicas de seguridad de la información.»
- Toca: «seguridad informática» → «seguridad de la información». `m02-l05`: título, H1 y el encabezado `## Nociones básicas de seguridad informática` (línea 125); 256 preguntas, ninguna con la expresión en el enunciado.

**II.6**

- Antes: «Introducción al sistema operativo: el entorno Windows. Fundamentos. Trabajo en el entorno gráfico de Windows: ventanas, iconos, menús contextuales, cuadros de diálogo. El escritorio y sus elementos. El menú inicio. Copilot.»
- Ahora: «Introducción al sistema operativo: el entorno Windows. Fundamentos. Trabajo en el entorno gráfico de Windows: ventanas, iconos, menús contextuales, cuadros de diálogo. El escritorio y sus elementos. El menú inicio.»
- Toca: se suprime «Copilot». `m02-l06`: título, H1 y la sección `## Copilot` (líneas 110–126); 156 preguntas, 7 de Copilot (q151–q155, q176, q177). Copilot también en `m02-l07` (q127, q164, q165) y `m02-l11` (q053, q074, q075, q076, q078, q253), en `g-microsoft-copilot` y en 11 líneas de `citations.es.txt`. Misma decisión que en C1.

**II.10**

- Antes: «Bases de datos: Access 365. Principales funciones y utilidades. Tablas. Consultas. Formularios. Informes. Relaciones. Importación, vinculación y exportación de datos.»
- Ahora: «Bases de datos: Access 365. Principales funciones y utilidades. Tablas. Consultas. Formularios. Informes. Relaciones.»
- Toca: se suprime «Importación, vinculación y exportación de datos». `m02-l10`: título, H1 y la sección `## Importación, vinculación y exportación de datos` (líneas 164–181); 223 preguntas, hasta 21 mencionan importación, vinculación o exportación.

**II.11**

- Antes: «Correo electrónico: Outlook 365. Conceptos elementales y funcionamiento. El entorno de trabajo. Enviar, recibir, responder y reenviar mensajes. Creación de mensajes. Reglas de mensaje. Libreta de direcciones.»
- Ahora: «Correo electrónico: Outlook 365. Conceptos elementales y funcionamiento. Crear, enviar, recibir, responder y reenviar mensajes. Reglas de mensaje. Libreta de direcciones. Entorno colaborativo: Microsoft Teams y OneDrive.»
- Toca: igual que C1 VI.7. `m02-l11`: título, H1, secciones `## El entorno de trabajo` (líneas 31–89), `## Enviar, recibir…` y `## Creación de mensajes` (líneas 117–137) a fundir, y sección nueva de Teams y OneDrive (hoy 0 preguntas de Teams). OneDrive ya sale en `m02-l11` (q240), `m02-l05` (q065, q175) y `m02-l06` (4 preguntas).

**II.12**

- Antes: «La Red Internet: origen, evolución y estado actual. Conceptos elementales sobre protocolos y servicios en Internet. Funcionalidades básicas de los navegadores web.»
- Ahora: «Internet. Funcionalidades básicas de los navegadores web. Asistentes de inteligencia artificial en el puesto de trabajo. Uso responsable y riesgos.»
- Toca: igual que C1 VI.8. `m02-l12`: título, H1 y las secciones `## Origen, evolución y estado actual` (líneas 8–25), `## Conceptos elementales sobre protocolos y servicios en Internet` (líneas 26–117) y `## Funcionalidades básicas de los navegadores web` (líneas 118–148). De las 278 preguntas, por fuente: 46 de historia y Web 4.0 (ISOC 39, Web 4.0 7); 65 de navegadores (Edge atajos 28, extensiones 13, consola 13, ciclo de vida 4, privacidad 3, InPrivate 2, navegador predeterminado 2); 167 de protocolos, servicios y ciberseguridad (INCIBE 43, ping 22, WHATWG 15, RFC 1591 y 791, IMAP/POP, DHCP…). Preguntas de asistentes de IA en el puesto de trabajo: 0 (q037, q038, q041 y q314 son de la web 4.0).


## B.3 Dates and deadlines the convocatoria gives

The common norms are the same as in A.3. For C2:

- Tasa: **11,66 €** libre; 5,83 € promoción interna; familia numerosa general 5,83 € and 2,92 € (the 2025 text prints the same amounts).
- Solicitudes: 20 días hábiles from 27-11-2026, **computed** last day Monday 28-12-2026 (29-12 if 7-12 is also non-working); electronic modelo 790.
- Titulación C2: Graduado en Educación Secundaria (or equivalent, Orden EDU/1603/2009), with the list of higher titles to declare (3.7.1).
- Exam date: none. Same day and hour as every other first exercise (8.6). Order of actuación: letter **B**.
- Plazas: 1.450 (1.309 acceso general + 141 cupo), all from the 2026 RD. The promoción interna call (Anexo II) is out of scope.

For the intro lesson: «veinte días hábiles desde el 27 de noviembre de 2026», the tasa, the letter B and «110 minutos». The inference about the exam date is the same as in A.3 and the same caveat holds.

## B.4 What must change in the course

| Where | Change |
|---|---|
| `sources/programa.md` | Rebuild as in A.4, with Anexo I, págs. 160999–161002, plazas 1.450/141 without the RD 651/2025 sentence, time «ciento diez minutos». The «Notas de la Comisión Permanente de Selección (convocatoria 2025)» section (criterios, mínimos, fórmula) stays, labelled 2025 |
| `course.yaml` header | lines 3–4: BOE-A-2025-26262 → BOE-A-2026-24839 |
| `course.yaml` subtitle | «Ingreso libre · convocatoria OEP 2026» **stays** (already the OEP 2026) |
| `course.yaml` m00 summary | line 121: «dura noventa minutos» → «dura ciento diez minutos» |
| `course.yaml` presets (`exams:`) | **Time changes everywhere.** Keep the same rule as today (the whole time pro rata to counted questions): 110 min over 110 counted questions is exactly 1 min per question. `simulacro` `time_limit_minutes` 90 → **110** (description line 980: «Noventa minutos» → «Ciento diez minutos»); `parte-1` 49 → **60** (and «Los 49 minutos… la convocatoria da 90 minutos», line ~1027); `parte-2` 41 → **50** (lines 1057–1058); `psicotecnicos` 25 → **30**, half of the part-1 time (lines 1083–1085); `bloque` 41 → **50** and `tema` 16 → **20** (lines 1101–1102 and 1120, «al ritmo de los 90 minutos»). Version fields of the touched presets go up by one. The comment at line 943 («Time: 90 minutes for both parts together… 110 counted questions (49 seconds each)») → 110 minutes, 60 seconds each. The 2025 cut-offs (`minimum_raw` 29 and 64/3) are unchanged and stay labelled as 2025 |
| The 13 official sets (`conv2025-*` etc.) | They reproduce past papers, whose 2025 time was 90 min (`test_age_c2_official_exams.py:245`): **keep 90 there**, or decide to rescale. This is a decision for the owner, not something the convocatoria forces |
| Tests | `backend/tests/test_age_c2_simulation_presets.py`: lines 128 and 433 and 442 (90 → 110), 179 (25 → 30), 186 (49 → 60), 187 (41 → 50), and `bloque`/`tema` if asserted there. `test_age_c2_official_exams.py:245` stays at 90 unless the sets are rescaled. Golden or dist files that embed the minutes need regeneration |
| README | the C2 paragraph in `README.md` (around line 1143): «90 minutes for both» → 110, «Parte 1 (49 min)» → 60, «Parte 2 (41 min)» → 50, «Psicotécnicos (30 generated, 25 min)» → 30 min |
| «Cómo es el examen» (`m00-l01`) | line 12: «El tiempo máximo es de noventa minutos» → «ciento diez minutos»; lines 136–137 source list → BOE-A-2026-24839, anexo I, punto 2; line 5 («La convocatoria de la Oferta de Empleo Público de 2026 traerá las suyas.») is now false: rewrite; add plazas 1.450/141, solicitudes, tasa and letter B. The 2025 criteria and cut-off lines (4.632, 468, 1.544, 156) stay as a 2025 record; the 156 is **no longer** the plaza count, so label it «cupo de 2025». The psicotécnicos lesson `ps-l01` (lines 351–352) cites the 2025 resolution: update to the 2026 BOE |
| Lesson titles | `m01-l03` (adds «del»), `m01-l09`, `m02-l05`, `m02-l06`, `m02-l10`, `m02-l11`, `m02-l12`. Seven titles |
| Lessons to rewrite / write / retire | as A.4: `m02-l06` Copilot; `m02-l10` import/link/export; `m02-l11` merge + Teams and OneDrive; `m02-l12` restructure around browsers and AI. Retire: `m02-l06` Copilot (17 lines), `m02-l10` import (18 lines), `m02-l12` origen (18 lines) and protocols (92 lines) if cut |
| Questions | `m02-l06` 7 Copilot + `m02-l07` 3 + `m02-l11` 6; `m02-l10` up to 21 import/link/export; `m02-l12` 46 history/Web 4.0 + 167 protocols, services and security. New: Teams, OneDrive, AI assistants (zero today). Note that `m02-l12` carries 278 questions, 65 of them about browsers |
| Exam-version date | same decision and same reasoning as A.4 |
| `sources/normativa.yaml` header | source line → BOE-A-2026-24839 |
| Provenance, README | as A.4 |

---

# C. Real Decreto-ley 31/2026: convalidation confirmed

**Confirmed on boe.es today (2026-12-08).** BOE-A-2026-24292: *Resolución de 18 de noviembre de 2026, del Congreso de los Diputados, por la que se ordena la publicación del Acuerdo de convalidación del Real Decreto-ley 31/2026, de 20 de octubre, para la mejora de la acción protectora de la Seguridad Social y de otras normas sociales.* BOE núm. 289, 20-11-2026, pág. 157085. URL https://www.boe.es/boe/dias/2026/11/20/pdfs/BOE-A-2026-24292.pdf. The text says that «la Diputación Permanente del Congreso de los Diputados, en su sesión del día de hoy, acordó convalidar el Real Decreto-ley 31/2026, de 20 de octubre» (published in BOE núm. 261, 21-10-2026, BOE-A-2026-21872), with date 18 de noviembre de 2026. The same BOE of 20-11 convalidates RDL 30, 32, 33, 34, 35 and 36/2026. It was not derogated.

The earlier repo notes already recorded this on 2026-11-28 (`docs/age-theory-ledger.md` and the other two ledgers: «C1 audit A1 — RDL 31/2026 closed»). What is left are the **old «pending» marks**, which are stale: the text of the course content does not carry «convalidación pendiente» any more, so the live marks are in `normativa.yaml` (two entries) and in the working docs.

### Marks to remove

**In the courses (content):**

| File | Line | Mark | Action |
|---|---|---|---|
| `content/age-administrativo-c1/sources/normativa.yaml` | 1371 | TRLCPE (RDL 670/1987) note: «RDL 31/2026 (BOE-A-2026-21872) en vigor el 21-10-2026; sin convalidación del Congreso (art. 86.2 CE) en boe.es el 2026-11-05: si se deroga, estos preceptos vuelven a la redacción anterior.» | replace the sentence by «convalidado por Resolución de 18-11-2026 (comprobado en boe.es el 2026-12-08)», the wording already used at lines 1303, 1395 and 1463 |
| `content/age-auxiliar-c2/sources/normativa.yaml` | 1072–1073 | same note for the same norm, same text | same replacement as lines 995 and 1102 of that file |

These are the only two places in `content/` of either course that still say RDL 31/2026 is not convalidated. The lesson `m04-l07` cites RDL 31/2026 (lines 164 and 298) as a rule in force and says nothing about convalidation; `citations.es.txt` and `glossary-links.es.txt` entries are citations, not marks; the C2 lessons do not cite it. The two «Cambio pendiente» notes in `m04-l09` and `m04-l07` that the ledger mentions are **no longer in the lessons** (grep finds none).

**Not marks of convalidation but now stale, found on the way (flag, do not change here):**

- Both `normativa.yaml` still list RDL 31/2026 effect dates of 01-12-2026 as pending: C2 `cambios_pendientes` at lines 1003–1010 (RDL 4/2000 art. 19.1) and 1111–1121 (LGSS arts. 144.4, 169.1.a), 171, 172, 173.1), and C1 `cambios_pendientes` only for LGSS 309.1 (01-01-2027, which is still correct). 01-12-2026 has passed: the C2 two entries are due to move to `cambios_aplicados`. C1 already moved them.
- `m04-l07.md` line 164 words the situaciones especiales as «Hasta el 30 de noviembre de 2026… desde el 1 de diciembre de 2026…»: now past; the sentence can state the current rule only.
- Other RDLs still say «sin convalidación» and are different norms, so they stay: RDL 38/2026, 39/2026, 40/2026 and 42/2026 (C1 lines 837, 1078, 1232, 1303 part, 1395 part, 1463 part, 1537; C2 lines 684, 995 part, 1102 part, 1226). They were checked on 2026-11-28 and **not re-checked today**; they need a new boe.es check (their 30-días-hábiles plazo, from publication on 18–26 November, has not run out).

**In the working documents (history, not content):**

| File | Lines | Mark |
|---|---|---|
| `docs/age-bank-ledger.md` | 39 | «Open item — RDL 31/2026 convalidación pendiente, plazo ~2026-12-04» with its revert list (m04-l09, q077, q025…) |
| `docs/age-theory-ledger.md` | 4195 | same Open item and revert list |
| `docs/age-scope-audit.md` | 2698 | «RDL 31/2026 convalidación pendiente, plazo ~2026-12-04» under «Open after this run» |
| `docs/age-c2-round-1-handoff.md` | 37, 39, 143 | «convalidación pending… check before 04-12-2026» |
| `docs/age-c2-round-0a-handoff.md` | 83 | «RDL 31/2026 needs convalidación» |
| `docs/age-c2-scope-audit.md` | 21, 136 | «still unconvalidated (its pending marks stay)» |
| `docs/age-c2-theory-ledger.md` | 205, 489 | «still unconvalidated on 2026-11-05/06» |
| `docs/age-c2-round-2b-2c-handoff.md` | 10 | «RDL 31/2026 not convalidated» |

The three C1 docs already carry a later «C1 audit A1 — RDL 31/2026 closed (2026-11-28)» section (bank ledger line 1944, scope audit 2895, theory ledger 4262) that voids the revert list; the older «Open item» text can stay as a dated record or get a one-line pointer to it. The C2 docs have **no** closing note yet: C2's `normativa.yaml` was already updated on 2026-11-28 (lines 995 and 1102) but the C2 ledgers and handoffs were not. They are historical records and are listed here, not edited.

---

# D. What this study did not do

- It did not edit `content/` beyond saving the PDF twice, did not rebuild `programa.md`, did not commit, did not run `sh .husky/pre-push` (no code or test was touched).
- The solicitud deadline is computed, not printed in the BOE; confirm on IPS. The exam date is not in the convocatoria and nothing here fixes it.
- Counts of questions mentioning Copilot, import/export or Teams are text matches on the question files, to size the work; they are not a review of which questions become wrong. Questions on the dropped topics are not wrong, only outside the programme.
- The impact counts by source anchor for `m06-l08` and `m02-l12` use the `# anchor:` comments of the generated question files.
- The 2026 common norms (1–18) were not diffed clause by clause against 2025: the numbering shifts, so a clause diff is noisy. The differences I checked that matter to the exam: plazas (2.1), the plazo (4.6, same), the tasas (4.11, same), the letter of actuación (8.1, U → B), norma común 11.1 (same) and 13 (same numbering, cupo), and 16.1 (same 50 % rule).
- No new CPS criteria or cut-offs exist for 2026 yet; when they are published, `m00-l01` and the preset minimums need a second pass.
