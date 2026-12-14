import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import type { ExamHistoryExam, ExamHistoryTheme, ExamHistoryUnlinked } from "@/api/course";
import { Card, Spinner } from "@/components/ui/primitives";
import { useCourse } from "@/features/courses/CourseContext";
import { useExamHistory } from "@/features/course/queries";

/** The lesson titles are the programme's long paragraphs; the table shows the part before the first colon or full stop. */
function shortTitle(title: string): string {
  return title.split(/[:.]/)[0]?.trim() || title;
}

/** Share of the busiest cell, as the strength of the highlight; a zero stays unmarked. */
function heat(count: number, max: number): React.CSSProperties | undefined {
  if (count === 0 || max === 0) return undefined;
  const strength = Math.round(12 + (count / max) * 63);
  return { backgroundColor: `color-mix(in srgb, var(--color-primary) ${strength}%, transparent)` };
}

function Count({ count, max, label, to }: { count: number; max: number; label: string; to: string }) {
  return (
    <td className="px-0.5 py-0.5 text-center">
      {count === 0 ? (
        <div className="py-0.5 tabular-nums text-gray-400">{count}</div>
      ) : (
        <Link
          to={to}
          className="block rounded py-0.5 tabular-nums hover:ring-2 hover:ring-primary focus-visible:ring-2 focus-visible:ring-primary"
          style={heat(count, max)}
          aria-label={label}
        >
          {count}
        </Link>
      )}
    </td>
  );
}

function ThemeRow({ theme, exams, max }: { theme: ExamHistoryTheme; exams: ExamHistoryExam[]; max: number }) {
  const { t } = useTranslation();
  const { path } = useCourse();
  return (
    <tr>
      <th scope="row" className="max-w-0 py-0.5 pr-2 text-left font-normal">
        <Link
          to={path(`/lessons/${theme.lessonId}`)}
          title={theme.title}
          className="block truncate text-primary hover:underline"
        >
          <span className="tabular-nums">{theme.tema}</span>
          <span className="ml-2 text-gray-600 dark:text-gray-300">{shortTitle(theme.title)}</span>
        </Link>
      </th>
      {exams.map((exam) => (
        <Count
          key={exam.id}
          count={theme.counts[exam.id] ?? 0}
          max={max}
          to={path(`/exam-history/${exam.id}/${theme.lessonId}`)}
          label={t("examHistory.cellLabel", { count: theme.counts[exam.id] ?? 0, exam: exam.label })}
        />
      ))}
      <td className="py-0.5 pl-2 text-center font-medium tabular-nums">{theme.countedTotal}</td>
    </tr>
  );
}

function UnlinkedRow({ row, exams, max }: { row: ExamHistoryUnlinked; exams: ExamHistoryExam[]; max: number }) {
  return (
    <tr>
      <th scope="row" className="max-w-0 truncate py-0.5 pr-2 text-left font-normal text-gray-600 dark:text-gray-300">
        {row.label}
      </th>
      {exams.map((exam) => (
        <td key={exam.id} className="px-0.5 py-0.5 text-center">
          <div className="rounded py-0.5 tabular-nums" style={heat(row.counts[exam.id] ?? 0, max)}>
            {row.counts[exam.id] ?? 0}
          </div>
        </td>
      ))}
      <td className="py-0.5 pl-2 text-center font-medium tabular-nums">{row.countedTotal}</td>
    </tr>
  );
}

/** Columns of the older exams, outside the total, are dropped on a phone so the rest stays legible. */
function examColumnClass(exam: ExamHistoryExam): string {
  return exam.counted ? "" : "hidden sm:table-cell";
}

type SortKey = "tema" | "total" | string;
interface Sort {
  key: SortKey;
  direction: "asc" | "desc";
}

/** The served order is the programme's; a count sorts with ties kept in that order. */
function sortThemes(themes: ExamHistoryTheme[], { key, direction }: Sort): ExamHistoryTheme[] {
  const value = (theme: ExamHistoryTheme): number =>
    key === "total" ? theme.countedTotal : (theme.counts[key] ?? 0);
  const ordered = key === "tema" ? [...themes] : [...themes].sort((a, b) => value(a) - value(b));
  return direction === "asc" ? ordered : ordered.reverse();
}

function SortHeader({
  column,
  sort,
  onSort,
  className,
  title,
  children,
}: {
  column: SortKey;
  sort: Sort;
  onSort: (column: SortKey) => void;
  className: string;
  title?: string;
  children: React.ReactNode;
}) {
  const { t } = useTranslation();
  const active = sort.key === column;
  return (
    <th
      scope="col"
      className={className}
      title={title}
      aria-sort={active ? (sort.direction === "asc" ? "ascending" : "descending") : "none"}
    >
      <button
        type="button"
        onClick={() => onSort(column)}
        className="inline-flex w-full items-center justify-center gap-0.5 rounded hover:text-primary focus-visible:ring-2 focus-visible:ring-primary"
        aria-label={t("examHistory.sortBy", { column: title ?? String(children) })}
      >
        {children}
        <span aria-hidden className={active ? "" : "invisible"}>
          {sort.direction === "asc" ? "▲" : "▼"}
        </span>
      </button>
    </th>
  );
}

export function ExamHistoryPage() {
  const { t } = useTranslation();
  const { data, isPending, isError } = useExamHistory();
  const [sort, setSort] = useState<Sort>({ key: "tema", direction: "asc" });
  const themes = useMemo(() => (data ? sortThemes(data.themes, sort) : []), [data, sort]);

  // The programme's order is the natural one for the tema column; a count starts from its largest.
  const onSort = (key: SortKey) =>
    setSort((current) =>
      current.key === key
        ? { key, direction: current.direction === "asc" ? "desc" : "asc" }
        : { key, direction: key === "tema" ? "asc" : "desc" },
    );

  if (isPending) {
    return (
      <div className="flex justify-center py-16">
        <Spinner />
      </div>
    );
  }
  if (isError) return <p className="py-16 text-center text-gray-500">{t("examHistory.loadFailed")}</p>;

  const max = Math.max(
    ...[...data.themes, ...data.unlinked].flatMap((row) => Object.values(row.counts)),
  );
  const outside = data.exams.reduce((sum, exam) => sum + (data.outOfProgramme[exam.id] ?? 0), 0);

  return (
    <div className="mx-auto max-w-4xl">
      <h1 className="text-2xl font-bold">{t("examHistory.title")}</h1>
      <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
        {data.subtitle} {t("examHistory.hint")}
      </p>
      <Card className="mt-4 p-4">
        <table className="w-full table-fixed text-sm">
          <colgroup>
            <col />
            {data.exams.map((exam) => (
              <col key={exam.id} className={`w-12 sm:w-14 ${examColumnClass(exam)}`} />
            ))}
            <col className="w-14" />
          </colgroup>
          <thead>
            <tr className="text-xs text-gray-500 dark:text-gray-400">
              <SortHeader column="tema" sort={sort} onSort={onSort} className="pb-2 text-left font-normal">
                {t("examHistory.tema")}
              </SortHeader>
              {data.exams.map((exam) => (
                <SortHeader
                  key={exam.id}
                  column={exam.id}
                  sort={sort}
                  onSort={onSort}
                  className={`pb-2 font-normal ${examColumnClass(exam)}`}
                  title={exam.label}
                >
                  {exam.short}
                </SortHeader>
              ))}
              <SortHeader column="total" sort={sort} onSort={onSort} className="pb-2 pl-2 font-medium">
                {t("examHistory.total", { years: data.countedLabel })}
              </SortHeader>
            </tr>
          </thead>
          <tbody>
            {themes.map((theme) => (
              <ThemeRow key={theme.lessonId} theme={theme} exams={data.exams} max={max} />
            ))}
            {data.unlinked.map((row) => (
              <UnlinkedRow key={row.label} row={row} exams={data.exams} max={max} />
            ))}
          </tbody>
        </table>
      </Card>
      <p className="mt-3 text-xs text-gray-500 dark:text-gray-400">{data.note}</p>
      <p className="mt-1 text-xs text-gray-500 dark:text-gray-400">{t("examHistory.outside", { count: outside })}</p>
    </div>
  );
}
