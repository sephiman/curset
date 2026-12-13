import { useEffect, useMemo } from "react";
import { Link, useLocation, useParams } from "react-router-dom";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useTranslation } from "react-i18next";
import { completeLesson, getLesson, uncompleteLesson, type ExerciseType } from "@/api/course";
import { listAttempts } from "@/api/exercises";
import { Badge, Button, Spinner } from "@/components/ui/primitives";
import { CaseExercise } from "@/features/exercises/CaseExercise";
import { ExercisePlayer } from "@/features/exercises/ExercisePlayer";
import { PracticeEntry } from "@/features/practice/PracticeEntry";
import { LessonFigure } from "@/features/course/LessonFigure";
import { GlossaryTerm, TermPopoverHost } from "@/features/glossary/TermPopover";
import { ReferenceLink } from "@/features/references/ReferenceLink";
import { ReferenceProvider } from "@/features/references/ReferenceProvider";
import { buildTermIndex } from "@/lib/glossary/terms";
import { buildRefRegistry, refModulesFromCourse } from "@/lib/refs/registry";
import { currentAndNext, flattenLessons, stepLabel } from "@/features/course/courseNav";
import { formatReadingTime } from "@/features/course/readingTime";
import { LessonMarkdown } from "@/lib/markdown";
import { scopeKey, useCourse } from "@/features/courses/CourseContext";
import { useCourseGlossary, useCourseTree } from "@/features/course/queries";
import { ExportPdfAction } from "@/features/pdfExport/ExportPdfAction";
import { useHeaderBack } from "@/components/layout/headerChrome";
import { cn } from "@/lib/cn";
import { useLessonWidth, type LessonWidth } from "@/lib/lessonWidth";
import { lessonOutline } from "@/lib/outline";
import { useCompactLayout, usePhoneLayout } from "@/lib/viewport";
import { DiagramFigure } from "@/lib/DiagramFigure";
import { LessonIndex } from "@/features/course/LessonIndex";

/** Puts the page's «← parent» (and, from 1024 px, the reading time) in the header bar instead of the page (J2, K2). */
function HeaderBack({ to, label, note = null }: { to: string; label: string; note?: string | null }) {
  useHeaderBack(to, label, note);
  return null;
}

// The reading column's width at 1024 px and up, per the reader's width setting: 60ch of the body face
// measures 68–72 characters a line; the third track mirrors the index's so the column sits centred (K2).
const READING_TRACKS: Record<LessonWidth, string> = {
  normal: "grid-cols-[minmax(11rem,1fr)_minmax(0,60ch)_minmax(0,1fr)]",
  wide: "grid-cols-[minmax(11rem,1fr)_minmax(0,56rem)_minmax(0,1fr)]",
  full: "grid-cols-[15rem_minmax(0,1fr)]",
};

export function LessonPage() {
  const { t } = useTranslation();
  const { lessonId = "" } = useParams();
  const { hash } = useLocation();
  const queryClient = useQueryClient();
  const { scope, path } = useCourse();
  const { lessonWidth, lessonWidthClass } = useLessonWidth();
  const phone = usePhoneLayout();
  const compact = useCompactLayout();
  const lang = scope.lang;

  const { data: lesson, isLoading } = useQuery({
    queryKey: ["lesson", ...scopeKey(scope), lessonId],
    queryFn: () => getLesson(scope, lessonId),
  });
  const { data: course } = useCourseTree();
  // One fetch for the whole session, cached across lessons: the definitions the tooltips show, and
  // the term list the annotator matches on. A lesson still renders while it is in flight — the prose
  // simply has no marks yet.
  const { data: glossary } = useCourseGlossary();
  const terms = useMemo(() => (glossary ? buildTermIndex(glossary.terms, lang) : []), [glossary, lang]);
  const entriesById = useMemo(
    () => new Map((glossary?.terms ?? []).map((entry) => [entry.id, entry])),
    [glossary],
  );

  // Canonical order across module boundaries, so the lesson knows where "back" and "next" lead.
  const nav = useMemo(
    () => (course ? currentAndNext(flattenLessons(course), lessonId) : null),
    [course, lessonId],
  );

  // What an `m22` in the prose points at, from the same course payload the nav reads. While the
  // course query is in flight the prose simply has no reference links yet, like the term marks.
  const refRegistry = useMemo(
    () => (course ? buildRefRegistry(refModulesFromCourse(course)) : null),
    [course],
  );

  const complete = useMutation({
    mutationFn: () => completeLesson(scope, lessonId),
    meta: { successMessage: "course.markedComplete" },
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["lesson", scope.slug] });
      void queryClient.invalidateQueries({ queryKey: ["course", scope.slug] });
    },
  });

  const uncomplete = useMutation({
    mutationFn: () => uncompleteLesson(scope, lessonId),
    meta: { successMessage: "course.markedIncomplete" },
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["lesson", scope.slug] });
      void queryClient.invalidateQueries({ queryKey: ["course", scope.slug] });
    },
  });

  // A "review" link from Progress arrives as /lessons/:id#ex-:exerciseId. The browser cannot honour
  // the fragment on first paint — the markdown, and the exercise players inside it, mount only once
  // the lesson query resolves — so the scroll is done here instead, and repeated after the figures
  // and charts above the anchor have finished laying out and pushing it down the page.
  const highlightedExerciseId = hash.startsWith("#ex-") ? hash.slice("#ex-".length) : null;
  useEffect(() => {
    if (!lesson || !hash) return;
    const scroll = () => {
      const target = document.getElementById(hash.slice(1));
      const closed = target?.closest("details");
      if (closed) closed.open = true; // an anchor inside a norm's text opens it
      target?.scrollIntoView({ block: "start" });
    };
    scroll();
    const settle = window.setTimeout(scroll, 700);
    return () => window.clearTimeout(settle);
  }, [lesson, hash]);

  const outline = useMemo(() => (lesson ? lessonOutline(lesson.markdown) : []), [lesson]);

  const typeById = useMemo(() => {
    const map = new Map<string, ExerciseType>();
    lesson?.exercises.forEach((e) => map.set(e.id, e.type));
    return map;
  }, [lesson]);

  // Reading completion is an explicit user action and never gated on exercises. As a soft nudge,
  // if any embedded exercise is still untried we ask for confirmation — but never block.
  async function onMarkComplete() {
    const ids = lesson?.exercises.map((e) => e.id) ?? [];
    if (ids.length > 0) {
      const lists = await Promise.all(ids.map((id) => listAttempts(scope, id)));
      const anyUntried = lists.some((l) => l.length === 0);
      if (anyUntried && !window.confirm(t("course.markCompleteConfirm"))) return;
    }
    complete.mutate();
  }

  if (isLoading || !lesson) {
    return (
      <div className="flex justify-center py-16 text-gray-500">
        <Spinner />
      </div>
    );
  }

  // Single-lesson modules skip their page, so "back" returns to the course, not the skipped module.
  const singleLesson = !nav?.current || nav.current.lessonsTotal <= 1;
  const backTo = singleLesson ? path() : path(`/modules/${lesson.moduleId}`);
  const backLabel = singleLesson ? t("nav.course") : lesson.moduleTitle;
  // The next step is the next lesson in canonical order (across modules); on the last, the Progress page.
  const nextStep = !nav
    ? null
    : nav.next
      ? { to: path(`/lessons/${nav.next.lessonId}`), label: stepLabel(nav.next, lesson.moduleId) }
      : { to: path("/stats"), label: t("nav.progress") };

  // A lesson is atomic, so it shows its OWN full estimate — "remaining" is meaningless inside one, and
  // a lesson already marked read still tells you what re-reading it costs.
  const readingTime = formatReadingTime(lesson.readingSeconds, t);

  const body = (
    <>
      {/* On phones the export sits in the header menu; the action still mounts to offer it there. */}
      <div className="mt-2 flex justify-end max-md:hidden">
        <ExportPdfAction
          course={course}
          target={{ kind: "lesson", id: lesson.id, title: lesson.title }}
          label={t("course.pdfAction")}
        />
      </div>
      <div className="mt-4">
        <TermPopoverHost entries={entriesById}>
          <ReferenceProvider registry={refRegistry}>
          <LessonMarkdown
            markdown={lesson.markdown}
            renderExercise={(id) => {
              const type = typeById.get(id);
              if (type === "case") return <CaseExercise exerciseId={id} highlighted={id === highlightedExerciseId} />;
              return type ? (
                <ExercisePlayer
                  exerciseId={id}
                  type={type}
                  lessonId={lessonId}
                  highlighted={id === highlightedExerciseId}
                />
              ) : null;
            }}
            renderFigure={(id) => <LessonFigure id={id} />}
            renderDiagram={(id) => <DiagramFigure diagram={lesson.diagrams?.find((d) => d.id === id)} />}
            citations={lesson.citations}
            glossary={{ lessonId, terms }}
            renderTerm={(termId, children) => <GlossaryTerm termId={termId}>{children}</GlossaryTerm>}
            refs={refRegistry ? { lessonId, registry: refRegistry } : undefined}
            renderLessonRef={(_kind, refId, children) => {
              // The same resolve that decided to mark it; a race with a stale registry falls back to text.
              const target = refRegistry?.resolve(refId);
              return target ? <ReferenceLink target={target}>{children}</ReferenceLink> : children;
            }}
          />
          </ReferenceProvider>
        </TermPopoverHost>
      </div>
      <PracticeEntry to={`/lessons/${lessonId}/practice`} questions={lesson.practiceQuestions} families={lesson.generatedFamilies} />
      {/* End-of-lesson panel. The button is the *only* thing that marks a lesson read — nothing is
          inferred from scrolling or dwell time — so it says so rather than sitting unexplained. */}
      <div className="mt-8 rounded-lg border border-border p-4 dark:border-gray-800 oled:border-oled-line">
        <div className="flex flex-wrap items-center gap-3">
          {lesson.completed ? (
            <>
              <Badge tone="green">{t("course.completed")}</Badge>
              {/* The undo is quiet on purpose: unmarking is rare, and the badge stays the headline. */}
              <button
                type="button"
                onClick={() => uncomplete.mutate()}
                disabled={uncomplete.isPending}
                className="text-xs text-gray-500 underline-offset-2 hover:underline dark:text-gray-400"
              >
                {t("course.markIncomplete")}
              </button>
            </>
          ) : (
            <Button onClick={() => void onMarkComplete()} disabled={complete.isPending}>
              {t("course.markComplete")}
            </Button>
          )}
          {nextStep && (
            <Link to={nextStep.to} className="ml-auto text-sm font-medium text-primary hover:underline">
              {t("course.next", { step: nextStep.label })} →
            </Link>
          )}
        </div>
        {!lesson.completed && (
          <p className="mt-2 text-xs text-gray-500 dark:text-gray-400">{t("course.markCompleteHint")}</p>
        )}
      </div>
    </>
  );

  if (!compact) {
    return (
      <div className={cn("grid items-start gap-x-10", READING_TRACKS[lessonWidth])}>
        <HeaderBack to={backTo} label={backLabel} note={readingTime} />
        {/* Stretched to the row, so the index inside has the whole lesson to stay stuck within. */}
        <aside className="w-full max-w-64 min-w-0 self-stretch justify-self-end">
          <LessonIndex entries={outline} />
        </aside>
        <article className="min-w-0">{body}</article>
      </div>
    );
  }

  return (
    <article className={cn("mx-auto", lessonWidthClass, "max-md:max-w-[65ch] max-md:text-[17px] max-md:leading-[1.6]")}>
      <div className="flex items-baseline justify-between gap-3">
        {phone ? (
          <>
            <HeaderBack to={backTo} label={backLabel} />
            <span />
          </>
        ) : (
          <Link to={backTo} className="text-sm text-primary hover:underline">
            ← {backLabel}
          </Link>
        )}
        {readingTime !== null && <span className="text-xs text-gray-500 dark:text-gray-400">{readingTime}</span>}
      </div>
      {body}
    </article>
  );
}
