# Curset · Administrativo del Estado (C1) · Auditoría de calidad

Delta de `age-administrativo-course-requirements.md` (pasa a v1.9, sección nueva 4c). Borrador en español para revisión; después se traduce al inglés y se copia a `docs/`. Modelo: secciones R4.10–R4.13 de `aeat-agentes-course-requirements.md` (v1.5). La numeración AQ es provisional.

Alcance de este documento: el curso `age-administrativo-c1`. El curso `age-auxiliar-c2` tendrá su propio delta, más corto, cuando C1 esté cerrado y C2 tenga su diagnóstico; aquí solo se fija cómo se propaga a C2 y a Agentes lo que se corrija en C1 (AQ8).

## AQ1 · Objetivo

Que una persona pueda preparar el examen solo con Curset y le vaya mejor que con el temario de una academia.

- Es un temario, no la ley.
- Cero errores contra la norma vigente el día del examen.
- Se entiende sin ayuda externa.
- Todo lo anterior se mide con números, antes y después.

## AQ2 · Punto de partida (diagnóstico del 28-11-2026)

| Medida | Valor |
|---|---|
| Prosa | 120.167 palabras en 45 temas |
| Esquemas | 103 (20.052 palabras); 50 repiten un párrafo de la prosa |
| Conceptos del programa | 419: 9 sin tratar, 150 tratados a medias |
| Preguntas oficiales respondibles desde su tema | 943 de 1.217 |
| Preguntas con el hecho en otra lección | 171 |
| Listas legales cerradas cortadas | 84 |
| Remisiones a contenido que el destino no tiene | 15 |
| Defectos de montaje | 20 |
| Posibles errores contra la norma | 36 |
| Normas guardadas por detrás de boe.es | 10 |
| Hechos de ofimática rotos por cambios de página | 5 |

Los datos por tema de `docs/_work/c1-audit/step0/topics.csv` se copian a `docs/age-verification/c1-audit-baseline.csv` en la primera ronda. Ese fichero es la línea de partida y no se modifica después.

## AQ3 · Alcance por tema

Entra en cada tema:

1. Todo concepto que nombra su epígrafe del programa oficial, con su regla y las condiciones y excepciones que la norma le pone.
2. Todo hecho que un examen oficial haya preguntado.

Queda fuera lo que no cumple ninguna de las dos cosas, aunque esté en el mismo rango de artículos.

Consecuencias sobre el diagnóstico:

- Los 9 conceptos sin tratar se escriben.
- Los 150 tratados a medias se completan hasta que la lección enuncie la regla, no solo la mencione.
- Las 171 preguntas cuyo hecho está en otra lección se resuelven de una de dos formas, decidida por Opus caso a caso:
  - si el ledger asigna mal el tema, se corrige el ledger;
  - si el tema es el correcto, se añade una remisión de una línea a la lección que tiene el hecho.
- Las demás preguntas no respondibles se cierran con texto nuevo, salvo las que ninguna norma publicada permite afirmar, que quedan como excepción documentada.
- Toda remisión, nueva o existente, se comprueba contra su destino: el destino debe contener lo que la remisión promete. Las 15 rotas se arreglan completando el destino o quitando la remisión.

## AQ4 · Presupuesto de tamaño

- La prosa final de cada tema queda entre 1,0 y 1,4 veces la prosa de partida de `c1-audit-baseline.csv`.
- No cuentan como prosa: el anexo «Listas completas», los esquemas, las marcas «(Preguntado: …)» ni las líneas «Preguntas que responde:».
- Las 84 listas cortadas se completan. Una lista de más de seis elementos va entera al anexo del tema, con una línea de remisión en su sitio; una de seis o menos se completa en el propio párrafo.
- Si un tema no cabe bajo 1,4 después de mandar sus listas al anexo, el orden de prioridad es: hechos preguntados en examen, conceptos sin tratar, conceptos a medias. Un hecho preguntado en examen nunca se queda fuera por espacio; lo demás que no quepa va a la reserva y el handoff lo lista.
- Temas en los que se espera este caso: III.3, III.4, III.5, III.7, IV.1 y IV.7.

## AQ5 · Cómo se escribe

- Se parte de la lección existente y se añaden frases enteras. No se recorta ni se reescribe una frase ya verificada, salvo que sea un error contra la norma o esté desfasada.
- Lo que sobra no se borra: va a `docs/age-verification/c1-reserva/`.
- Ningún script recorta, funde ni reordena frases. Los scripts solo miden, insertan marcas o mueven bloques enteros.
- Toda frase escrita o modificada pasa el control ciego en la misma ronda (regla de `CLAUDE.md`). Mover o restaurar texto idéntico no lo necesita.
- Las anclas existentes no cambian de nombre. Si un bloque se mueve al anexo, su ancla se mueve con él.

## AQ6 · Ayudas de estudio

Se añaden a todos los temas:

| Ayuda | Regla |
|---|---|
| Panorama | 120–200 palabras al inicio del tema: qué contiene y en qué orden. No enuncia reglas. |
| «Preguntas que responde:» | Una línea por apartado, solo preguntas. |
| «Caso.» | Personas y fechas ficticias, apoyado en un solo artículo, resuelto entero. Verificado dos veces: control ciego y recálculo independiente. |
| «No confundir» | Las dos reglas literales, una junto a otra, con su cita. |
| «Término.» | La definición del glosario del curso, sin variarla. |
| «(Preguntado: OEP 2024, n.º 31)» | Insertada por script desde el ledger de exámenes, nunca a mano. |
| Anexo «Listas completas» | Al final del tema, con línea de remisión desde el apartado. |

No se escriben párrafos de explicación en llano («En pocas palabras», «De qué trata»). Fallaron repetidamente en Agentes porque al resumir pierden condiciones.

Esquemas:

- Un esquema que repite un párrafo se rehace como tabla, lista de plazos o pasos literales de la norma si el contenido tiene esa estructura. Si no la tiene, va a la reserva.
- Esquema y prosa nunca se contradicen; se comprueba en cada tema tocado.

Bloque VI (ofimática):

- Se aplican panorama, preguntas guía, «No confundir», «Término.» y marcas.
- «Caso.» solo cuando la secuencia completa de pasos consta en una página oficial guardada.
- No hay anexo de listas legales; las listas de atajos y opciones siguen como están.

## AQ7 · Exactitud y vigencia

- Fuente de un hecho: el texto consolidado guardado en `content/age-administrativo-c1/sources/` con URL, fecha y sha256. Nunca la memoria ni las claves oficiales.
- Versión aplicable: la vigente el día del examen.
- Cada cifra lleva su año y su norma.
- Antes de tocar un tema, sus fuentes están al día con boe.es. Las normas sin texto consolidado se comprueban en su página de análisis del BOE; los textos de la UE, en EUR-Lex.
- Un real decreto-ley sin convalidar se incorpora, y el ledger guarda la lista de frases a revertir si no se convalida.
- Bloque VI: cada hecho se apoya en una página oficial guardada. Si la página desaparece y no hay otra oficial que lo sostenga, el hecho se retira a la reserva y sus preguntas se desactivan.

## AQ8 · Dependencias y propagación

Preguntas:

- Toda pregunta del banco o de un supuesto que cite un ancla o un artículo cuya frase cambia se vuelve a verificar en la misma ronda.
- La que falla se corrige con control ciego o se retira a la reserva. El handoff da el recuento; el banco puede bajar.

Copias en otros cursos:

- Frase idéntica en `age-auxiliar-c2` o en `aeat-agentes-hacienda`: recibe la misma corrección, copiada tal cual, en la misma ronda.
- Frase casi idéntica con el mismo error contra la norma: se corrige en la misma ronda con su propio control ciego.
- Frase casi idéntica sin error: se anota para la auditoría de C2 y no se toca.
- Cuando la copia de Agentes ya fue corregida en su auditoría y difiere de la de C1, la de Agentes es candidata a sustituirla, previa comprobación de Opus contra la norma.
- Las preguntas de esos cursos que citan una frase corregida se vuelven a verificar igual que las de C1.

Las ayudas de estudio y el cierre de lagunas de C1 no se propagan; C2 las recibe en su propia auditoría.

## AQ9 · Medición sin temario de academia

No hay otro temario con el que comparar. Lo sustituyen tres controles, aplicados a todos los temas:

1. **Ficha de condiciones.** Para cada apartado, un verificador Opus que no ha leído la lección recibe solo los artículos guardados y escribe la lista de reglas con sus condiciones, excepciones, plazos y órganos. Otro Opus compara esa ficha con la lección. Toda regla de la lección a la que le falte una condición o excepción de la ficha, o que discrepe en una cifra, es un candidato a error y se resuelve contra la norma. Va dirigido al tipo de error que dominó en Agentes: la regla sin su excepción.
2. **Contraste con Agentes.** En los temas que Agentes heredó, cada diferencia entre la frase de C1 y la de Agentes es un candidato, resuelto por Opus.
3. **Lector a ciegas.** Un lector Sonnet, sin norma y sin claves, contesta las preguntas oficiales de cada tema usando solo el texto del tema. Se mide el porcentaje de aciertos antes y después de la auditoría. Las preguntas que falla teniendo el hecho en el texto señalan frases que no se entienden.

Si más adelante hay un temario de academia, la comparación de Agentes se puede ejecutar como ronda añadida sin cambiar nada de lo anterior.

## AQ10 · Rondas

| Ronda | Qué | Coste orientativo |
|---|---|---|
| A1 | Exactitud y vigencia: fuentes al día, artículos cambiados, 36 posibles errores, 5 hechos de ofimática, pendientes conocidos, preguntas afectadas, propagación. Sin lagunas ni ayudas. | 0,5 ventana |
| A2 | Método completo (AQ3–AQ8) en III.3, IV.5 y VI.4, puerta de arranque, y a continuación el resto de los bloques III y IV. | 1–1,5 |
| A3 | Método completo en los bloques I, II, V y VI. | 1–1,5 |
| A4 | Ficha de condiciones, contraste con Agentes y lector a ciegas en los 45 temas; correcciones; preguntas afectadas; informe final. | 1–1,5 |
| A5 | C2: diagnóstico, propagación pendiente y auditoría de lo propio (delta aparte). | 1–1,5 |

Una sesión por ronda. Cada ronda empieza leyendo el handoff de la anterior. No hay tema piloto con revisión de Juanjo: se hacen todos los temas.

## AQ11 · Puertas

Ninguna puerta espera a una persona. La sesión las evalúa sola y solo se para si una falla.

Puerta de arranque (A2). Los tres primeros temas son III.3, IV.5 y VI.4. Al terminarlos, la sesión mide y escribe en el ledger, por tema:

- prosa final dividida por prosa de partida;
- preguntas oficiales respondibles, antes y después;
- aciertos del lector a ciegas, antes y después;
- frases sin control ciego;
- preguntas re-verificadas y retiradas;
- ventana de uso consumida.

Sigue con el resto sin parar si se cumple todo esto:

- los tres temas entre 1,0 y 1,4, o con el exceso justificado por hechos de examen;
- cero frases sin control ciego;
- ninguna pregunta oficial que antes fuera respondible deja de serlo;
- el lector a ciegas acierta igual o más que antes en los tres;
- el consumo de los tres temas, multiplicado por quince, no pasa de 3 ventanas.

Si falla alguna, la sesión se para y lo explica en el handoff. No reintenta con otro método por su cuenta.

Puerta de bloque (A2 y A3). Las mismas cuatro primeras condiciones, medidas al final de cada bloque, más `close_round.sh` y `e2e/ci-local.sh` en verde. Si falla, parada y handoff.

## AQ12 · Criterios de terminado

1. Todas las preguntas oficiales son respondibles con el curso, con las excepciones documentadas una a una.
2. Los 419 conceptos del programa están tratados.
3. Cero candidatos abiertos tras pasar la ficha de condiciones y el contraste con Agentes por los 45 temas.
4. El lector a ciegas acierta igual o más que antes en todos los temas.
5. Prosa de cada tema entre 1,0 y 1,4 veces la de partida, con las excepciones de AQ4 listadas.
6. Ninguna lista legal cerrada cortada; ninguna remisión rota; ningún esquema que repita un párrafo o contradiga la prosa.
7. Fuentes al día con boe.es en la fecha del informe final.
8. Toda pregunta que cita una frase cambiada, re-verificada.
9. Informe final en `docs/age-verification/c1-audit-final.md`.

## AQ13 · Fuera de alcance

- Crecimiento del banco y rondas de variantes.
- Supuestos nuevos.
- Arreglos del extractor de la plataforma (restos de página, artículos sin texto): ronda de plataforma aparte.
- Tema I.8 y notas «(hoy: …)»: se actualizan cuando se publique el real decreto de estructura ministerial posterior a las elecciones.
- Festivos locales de Madrid en los supuestos: cuando el BOCM los publique.
- El sistema de registros de procedencia por frase: retirado, no se repone.
- Cambios en el bundle de Android o en el curso de cripto.

## AQ14 · Reglas de trabajo

Las de `CLAUDE.md`, sin cambios:

- Sesión y redactores en Sonnet; verificadores y toda decisión contra la norma en Opus; nunca Haiku.
- Como máximo 4 subagentes a la vez; lotes de verificación de 60; ledger tras cada parte.
- Material de trabajo en `docs/_work/`; en `docs/age-verification/` solo informes finales, línea de partida y reservas.
- Ningún test de CI renderiza un PDF real.
- Claude Code no commitea.
- Sin preguntas; decisiones al handoff de treinta líneas; compactar y seguir; `/loop` para reanudar. Excepción: las puertas de AQ11 cuando fallan.
