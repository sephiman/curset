import { apiClient, courseUrl, inReadingLanguage, type CourseScope } from "@/api/client";
// Type-only, so the pair `exercises.ts` -> `course.ts` -> `exercises.ts` never becomes a runtime cycle:
// a printed exercise carries exactly the payload an attempt would, and describing it twice would let
// the page and the screen drift apart.
import type { AttemptPayload, QuizKind } from "@/api/exercises";

export type ExerciseType =
  | "quiz"
  | "calculation"
  | "synthetic_chart"
  | "fixture_chart"
  | "pattern_chart"
  | "case"
  | "psicotecnico";

export interface ExerciseRef {
  id: string;
  type: ExerciseType;
}

export interface CourseLesson {
  id: string;
  order: number;
  title: string;
  /** Two or three sentences of what it teaches — what a reference card to this lesson shows. */
  summary: string;
  completed: boolean;
  /** This lesson's reading time in seconds; every aggregate is a sum of these (see readingTime.ts). */
  readingSeconds: number;
  exercises: ExerciseRef[];
  /** How many questions its practice draws from; only in a course with lesson practice. */
  practiceQuestions?: number;
}

export interface CourseModule {
  id: string;
  order: number;
  title: string;
  summary: string;
  assumes: string[];
  unmetPrereqs: string[];
  hasContent: boolean;
  lessonsTotal: number;
  lessonsCompleted: number;
  exercisesTotal: number;
  exercisesPassed: number;
  lessons: CourseLesson[];
}

export interface CourseBlock {
  id: string;
  order: number;
  title: string;
  modules: CourseModule[];
}

export interface CourseMeta {
  id: string;
  title: string;
  /** The book's short name — what the PDF's running footer prints in place of the full title. */
  subtitle: string;
  description: string;
  /** What the course calls a lesson where results are listed per lesson («tema»); null: the default. */
  lessonNoun?: string | null;
  /** Each lesson's questions are practised from its «Practicar» page; absent: quizzes sit in the lessons. */
  lessonPractice?: boolean;
  /** How multiple-choice options are labelled (`letters` for A-D; absent for no labels). */
  optionLabels?: "letters" | null;
  /** False: the course cannot print exercises in its PDF, whatever the account switch says. */
  pdfExercises?: boolean;
  /** Published with no exercises and no exams yet: the Exámenes and Progreso pages show their default states. */
  theoryOnly?: boolean;
  /** The psicotécnico types the course generates; absent: the course has no «Psicotécnicos» practice. */
  psicotecnicos?: PsicotecnicoType[];
  /** `spaced`: rounds serve unseen questions first and failed ones as they fall due; absent: weighted random. */
  practiceScheduler?: "spaced";
  /** The practice presets the course page offers, in order; absent: it offers none. */
  practicePresets?: PracticePresetId[];
  /** The course keeps a questions-per-tema table of its official exams; absent: no such page. */
  examHistory?: boolean;
}

export type PracticePresetId = "lesson" | "module" | "review" | "code-reading" | "generators";

/** One generator the course uses: its exercise id opens attempts, its title names its row in the tables. */
export interface PsicotecnicoType {
  generator: string;
  exerciseId: string;
  title: string;
}

export interface Course {
  locale: string;
  /** Whether the learner has begun (any lesson completed or any exercise attempted). */
  started: boolean;
  /** Root course identity (localized) — drives the course-page header. */
  course: CourseMeta;
  blocks: CourseBlock[];
}

/**
 * One citation of a lesson, as the backend's grammar found it: the web marks exactly `text`, in order,
 * and never detects a citation itself (see lib/citations/annotate.ts).
 */
export interface LessonCitation {
  /** As the reader sees it: whitespace collapsed, no backticks. */
  text: string;
  section: "prose" | "esquema" | "normativa";
  /** The anchors this citation is the first in the lesson to carry — the element ids it gets. */
  ids: string[];
  /** Where it opens: the source at its article or page; null when the course keeps no text for it. */
  href: string | null;
  /** The norm's title and consolidation date, for the link's tooltip. */
  title: string | null;
}

/** A diagram of the lesson, drawn by the backend: `svg` themed by CSS variables, `svgPrint` in fixed light colours. */
export interface LessonDiagram {
  id: string;
  kind: "sequence" | "state" | "flow" | "structure" | "timeline";
  caption: string;
  /** Plain text listing the steps or elements in order; the drawing's alt text. */
  description: string;
  svg: string;
  svgPrint: string;
}

export interface LessonDetail {
  id: string;
  title: string;
  moduleId: string;
  moduleTitle: string;
  blockId: string;
  markdown: string;
  /** Only a lesson with `:::diagram` blocks; the markdown holds a `::diagram{id}` leaf for each. */
  diagrams?: LessonDiagram[];
  /** Empty in a course without sources/normativa.yaml: it links no citations. */
  citations: LessonCitation[];
  completed: boolean;
  readingSeconds: number;
  exercises: ExerciseRef[];
  /** How many questions its practice draws from; only in a course with lesson practice. */
  practiceQuestions?: number;
  /** The generated question families that practise this lesson; only in a course with the generators preset. */
  generatedFamilies?: GeneratedFamily[];
}

export interface GeneratedFamily {
  id: string;
  title: string;
}

export interface PrereqRef {
  id: string;
  title: string | null;
}

export interface ModuleDetail {
  id: string;
  title: string;
  summary: string;
  assumes: PrereqRef[];
  unmetPrereqs: PrereqRef[];
  lessons: {
    id: string;
    order: number;
    title: string;
    completed: boolean;
    readingSeconds: number;
    practiceQuestions?: number;
  }[];
}

export async function getCourse(scope: CourseScope): Promise<Course> {
  const { data } = await apiClient.get<Course>(courseUrl(scope), inReadingLanguage(scope));
  return data;
}

export async function getLesson(scope: CourseScope, lessonId: string): Promise<LessonDetail> {
  const { data } = await apiClient.get<LessonDetail>(courseUrl(scope, `/lessons/${lessonId}`), inReadingLanguage(scope));
  return data;
}

export async function completeLesson(scope: CourseScope, lessonId: string): Promise<void> {
  await apiClient.post(courseUrl(scope, `/lessons/${lessonId}/complete`));
}

/** The exact inverse: unmark a lesson, e.g. to re-read it with the "continue" flow intact. */
export async function uncompleteLesson(scope: CourseScope, lessonId: string): Promise<void> {
  await apiClient.delete(courseUrl(scope, `/lessons/${lessonId}/complete`));
}

export async function getModule(scope: CourseScope, moduleId: string): Promise<ModuleDetail> {
  const { data } = await apiClient.get<ModuleDetail>(courseUrl(scope, `/modules/${moduleId}`), inReadingLanguage(scope));
  return data;
}

/** The shape `…/{course}/export?lang=…` serves: theory only, `::exercise` stripped server-side. */
/** A norm the lesson's «Normativa» block lists, with what the PDF prints after its name. */
export interface CourseExportNorm {
  name: string;
  title: string | null;
  consolidatedAsOf: string | null;
}

export interface CourseExportLesson {
  id: string;
  title: string;
  markdown: string;
  /** Present only in a course that keeps its norms. */
  normativa?: CourseExportNorm[];
  diagrams?: LessonDiagram[];
}

export interface CourseExportModule {
  id: string;
  title: string;
  summary: string;
  lessons: CourseExportLesson[];
}

export interface CourseExportBlock {
  id: string;
  title: string;
  modules: CourseExportModule[];
}

/** One meaning of a term the course genuinely uses in more than one sense (`premium` has three). */
export interface GlossarySense {
  origin: string;
  originTitle: string | null;
  definition: string;
}

export interface GlossaryEntry {
  id: string;
  term: string;
  /** The lesson that teaches it. Absent only on a pure homonym, where each sense carries its own. */
  origin: string | null;
  originTitle: string | null;
  definition?: string;
  senses?: GlossarySense[];
  /** A second name the course uses: renders as a pointer, never as a repeated definition. */
  aliasOf?: { id: string; term: string };
  // --- what the annotator may link. Absent means the default; see lib/glossary/terms.ts.
  /** `false` opts the term out of prose annotation entirely (a word too common to link). */
  link?: boolean;
  /** The surface forms to look for, where the derived default is wrong for this locale. */
  match?: string[];
  /** Lessons where this term is never marked, on top of its own origin. */
  linkExcept?: string[];
}

export interface Glossary {
  locale: string;
  terms: GlossaryEntry[];
}

export async function getGlossary(scope: CourseScope): Promise<Glossary> {
  const { data } = await apiClient.get<Glossary>(courseUrl(scope, "/glossary"), inReadingLanguage(scope));
  return data;
}

export interface ExamHistoryExam {
  id: string;
  label: string;
  /** The column header. */
  short: string;
  questions: number;
  /** Whether its questions add into the total column. */
  counted: boolean;
}

export interface ExamHistoryTheme {
  lessonId: string;
  /** The programme's code for the tema, «III.4». */
  tema: string;
  title: string;
  /** Questions per exam id. */
  counts: Record<string, number>;
  countedTotal: number;
}

/** Questions that belong to no lesson (psicotécnicos): counted, not opened. */
export interface ExamHistoryUnlinked {
  label: string;
  counts: Record<string, number>;
  countedTotal: number;
}

export interface ExamHistory {
  subtitle: string;
  note: string;
  /** The years the total column adds, as printed in its header. */
  countedLabel: string;
  exams: ExamHistoryExam[];
  themes: ExamHistoryTheme[];
  unlinked: ExamHistoryUnlinked[];
  /** Questions on matters the 2025 programme no longer has, per exam id. */
  outOfProgramme: Record<string, number>;
}

export interface OfficialQuestion {
  /** The number the questionnaire printed. */
  n: number;
  /** The part it belongs to («Supuesto I») when the numbers restart in each part. */
  part: string | null;
  prompt: string;
  options: { id: string; text: string; correct: boolean }[];
  /** The note on a disputed key; absent on the rest. */
  note: string | null;
}

export interface ExamHistoryCell {
  exam: { id: string; label: string };
  lessonId: string;
  tema: string;
  title: string;
  questions: OfficialQuestion[];
  /** Questions the exam asked on the tema that the course does not show, with the ledger's status. */
  withheld: { n: number; status: string }[];
}

export async function getExamHistoryCell(scope: CourseScope, examId: string, lessonId: string): Promise<ExamHistoryCell> {
  const { data } = await apiClient.get<ExamHistoryCell>(
    courseUrl(scope, `/exam-history/${examId}/${lessonId}`),
    inReadingLanguage(scope),
  );
  return data;
}

export async function getExamHistory(scope: CourseScope): Promise<ExamHistory> {
  const { data } = await apiClient.get<ExamHistory>(courseUrl(scope, "/exam-history"), inReadingLanguage(scope));
  return data;
}

export interface CourseExport {
  locale: string;
  blocks: CourseExportBlock[];
  /** Carried in the export so the PDF builds from one document, with no second request. */
  glossary: GlossaryEntry[];
}

/** The single-locale export document. `lang` must be explicit — omitting it returns the bilingual one. */
/** `part` names a module or lesson id for a bloque or tema export; absent: the whole course. */
export async function getCourseExport(scope: CourseScope, part?: string): Promise<CourseExport> {
  const { data } = await apiClient.get<CourseExport>(
    courseUrl(scope, "/export"),
    inReadingLanguage(scope, part ? { scope: part } : {}),
  );
  return data;
}

/**
 * The shape `…/{course}/print/exercises?lang=…` serves: one frozen instance per exercise plus its answer.
 *
 * The one endpoint that hands over solutions — see its server-side docstring.
 */
/** One question of a printed case: its own number (`2.4.3`) and the options it shows. */
export interface PrintCaseQuestion {
  id: string;
  number: string;
  prompt: string;
  payload: AttemptPayload;
}

export interface PrintAnswer {
  kind: QuizKind | "calculation" | "chart" | "case";
  /** case: one key entry per printed question, under the same number. */
  questions?: (PrintAnswer & { id: string; number: string })[];
  /** Which printed options are correct (single_choice, multi_select, calculation). */
  optionIds?: string[];
  /** ordering: the printed item ids in their correct sequence. */
  order?: string[];
  /** matching: printed left id -> printed right id. */
  pairs?: Record<string, string>;
  /** true_false. */
  value?: boolean;
  /** calculation: the correct option's value, its unit, and the worked steps. */
  numericValue?: string;
  unit?: string | null;
  steps?: string[];
  /** chart: the raw label (localized here, never by the server) and the bars it is read at. */
  label?: string;
  anchors?: PrintAnchor[];
  zones?: PrintZone[];
  explanation?: string | null;
}

/** A ground-truth bar, priced out of the printed series — the key's link to the printed chart. */
export interface PrintAnchor {
  index: number;
  time: number;
  kind: string;
  label: string;
  price: number;
}

export interface PrintZone {
  low: number;
  high: number;
  kind: string;
  label: string;
}

export interface PrintExercise {
  id: string;
  /** The reader-facing label, derived from the id: `m11-ex-5` prints as `11.5`. */
  number: string;
  type: ExerciseType;
  isChart: boolean;
  seed: number;
  prompt: string;
  /** Exactly what an attempt would show — no markers, no zones, cut before the resolution. */
  payload: AttemptPayload;
  answer: PrintAnswer;
}

export interface PrintLesson {
  lessonId: string;
  moduleId: string;
  exercises: PrintExercise[];
}

export interface PrintExclusion {
  id: string;
  number: string;
  lessonId: string;
  type: string;
  reason: string;
}

export interface PrintExercises {
  locale: string;
  lessons: PrintLesson[];
  excluded: PrintExclusion[];
}

export async function getPrintExercises(scope: CourseScope): Promise<PrintExercises> {
  const { data } = await apiClient.get<PrintExercises>(courseUrl(scope, "/print/exercises"), inReadingLanguage(scope));
  return data;
}

export interface FigurePanel {
  series: { time: number[]; open: number[]; high: number[]; low: number[]; close: number[]; volume: number[] };
  rsi?: number[];
  macd?: { line: number[]; signal: number[]; hist: number[] };
  oi?: number[];
  cvd?: number[];
  /** The zero-centred pane (m16): a signed series and its optional per-bar state row. */
  momentum?: number[];
  momentum_state?: number[];
  overlays?: Record<string, number[]>;
  levels?: { price: number; label: string; kind: string }[];
  /** Sloped lines (m15), projected to the figure's own right edge so the break is judged against them. */
  diagonals?: { start: number; end: number; start_price: number; end_price: number; label: string; kind: string }[];
  /** Shaded zones. A figure draws them; an exercise payload never carries them (m34). */
  bands?: { low: number; high: number; label: string; kind: string }[];
  indicator: "rsi" | "macd" | "oi" | "cvd" | "momentum" | "none";
  annotations: { index: number; kind: string; label: string }[];
  /** A second panel of the SAME price at a coarser frame (m23-l2), aggregated from the one above. */
  context?: {
    series: { time: number[]; open: number[]; high: number[]; low: number[]; close: number[]; volume: number[] };
    position: "above" | "below";
  };
}

export interface FigureData {
  id: string;
  kind: "chart" | "svg";
  caption: string;
  svg?: string;
  panels?: FigurePanel[];
}

export async function getFigure(scope: CourseScope, figureId: string): Promise<FigureData> {
  const { data } = await apiClient.get<FigureData>(courseUrl(scope, `/figures/${figureId}`), inReadingLanguage(scope));
  return data;
}
