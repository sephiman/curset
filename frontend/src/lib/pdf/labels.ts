import { COURSE_AUTHOR, type PdfLabels } from "@/lib/pdf/document";

/**
 * Every word the PDF prints that is not course content, resolved from the app's catalogs in ONE place.
 *
 * `lib/pdf/` knows nothing about i18next, so the chrome is handed in — which is what makes the document
 * buildable for either locale in a test, and lets the font's glyph coverage be checked against this set.
 */

/** i18next's `t`, narrowed to what the PDF needs (interpolation, `count` plurals, `defaultValue`). */
export type Translate = (key: string, vars?: Record<string, unknown>) => string;

export function pdfLabels(t: Translate, generated: string): PdfLabels {
  return {
    contents: t("course.pdfContents"),
    author: t("course.pdfAuthor", { name: COURSE_AUTHOR }),
    generated,
    page: (current, total) => t("course.pdfPage", { current, total }),
    pageOf: (current, total) => t("course.pdfPageOf", { current, total }),
    coverConsolidated: (date) => t("course.pdfCoverConsolidated", { date }),
    questionnaire: t("course.pdfQuestionnaire"),
    questionnaireKey: t("course.pdfQuestionnaireKey"),
    questionnaireKeyIntro: t("course.pdfQuestionnaireKeyIntro"),
    seed: (seed) => t("course.pdfSeed", { seed }),
    exercises: t("course.pdfExerciseHeading"),
    exercise: (number) => t("course.pdfExerciseNumber", { number }),
    excluded: (count) => t("course.pdfExerciseExcluded", { count }),
    answerKey: t("course.pdfAnswerKey"),
    answerKeyIntro: t("course.pdfAnswerKeyIntro"),
    glossary: t("glossary.title"),
    glossaryIntro: t("glossary.pdfIntro"),
    alias: (canonical) => t("glossary.alias", { term: canonical }),
    origin: (lesson) => t("glossary.origin", { lesson }),
    sense: (index) => t("glossary.sense", { index }),
    working: t("course.pdfWorking"),
    why: t("course.pdfWhy"),
    trueLabel: t("exercise.true"),
    falseLabel: t("exercise.false"),
    trueFalseHint: t("course.pdfTrueFalse"),
    selectAllHint: t("exercise.selectAllThatApply"),
    // Print gets its own two: the app's hints tell you to tap things and to use arrow buttons.
    orderingHint: t("course.pdfOrderingHint"),
    matchingHint: t("course.pdfMatchingHint"),
    // The app's own label chains, so a printed answer names a pattern exactly as the screen does.
    chartChoice: (label, isDivergence) => t(`${isDivergence ? "divergence" : "chartLabel"}.${label}`),
    marker: (raw) => t(`chartMarker.${raw}`, { defaultValue: raw }),
    zone: (label, kind) =>
      t(`band.${label}`, { defaultValue: t(`band.${kind}`, { defaultValue: label }) }),
    caseQuestion: (number) => t("course.pdfCaseQuestion", { number }),
    esquemaColumns: {
      plazos: [t("esquema.step"), t("esquema.plazo"), t("esquema.citation")],
      pasos: [t("esquema.step"), t("esquema.document"), t("esquema.organ"), t("esquema.citation")],
      arbol: [t("esquema.node"), t("esquema.detail"), t("esquema.citation")],
    },
    consolidated: (date) => t("course.pdfConsolidated", { date }),
    judgement: (source) => t("markdown.judgementFrom", { source }),
    norma: t("markdown.normaHeading"),
  };
}
