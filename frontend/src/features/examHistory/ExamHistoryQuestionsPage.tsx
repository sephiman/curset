import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useTranslation } from "react-i18next";
import type { TFunction } from "i18next";
import type { OfficialQuestion } from "@/api/course";
import { Button, Card, Spinner } from "@/components/ui/primitives";
import { useCourse } from "@/features/courses/CourseContext";
import { useExamHistoryCell } from "@/features/course/queries";

const LETTERS = "ABCDEFGH";

function QuestionCard({ question }: { question: OfficialQuestion }) {
  const { t } = useTranslation();
  const [revealed, setRevealed] = useState(false);
  return (
    <Card className="p-4">
      <h2 className="text-sm font-semibold text-gray-500 dark:text-gray-400">
        {t("examHistory.questionNumber", { n: question.n })}
        {question.part ? ` · ${question.part}` : ""}
      </h2>
      <p className="mt-1">{question.prompt}</p>
      <ul className="mt-3 grid gap-2">
        {question.options.map((option, index) => {
          const right = revealed && option.correct;
          return (
            <li
              key={option.id}
              className={`flex gap-2 rounded-md border px-3 py-2 text-sm ${
                right ? "border-green-600 bg-green-50 dark:bg-green-950" : "border-border dark:border-gray-800"
              }`}
            >
              <span className="font-medium">{LETTERS[index]}.</span>
              <span>{option.text}</span>
              {right && <span className="sr-only">{t("examHistory.correctOption")}</span>}
            </li>
          );
        })}
      </ul>
      {revealed ? (
        question.note && <p className="mt-3 text-sm text-gray-600 dark:text-gray-300">{question.note}</p>
      ) : (
        <Button variant="secondary" className="mt-3" onClick={() => setRevealed(true)}>
          {t("examHistory.showAnswer")}
        </Button>
      )}
    </Card>
  );
}

type ReasonKey = "Annulled" | "NormChanged" | "Retired" | "Other";

function reasonKey(status: string): ReasonKey {
  if (status === "anulada") return "Annulled";
  if (status.startsWith("norma modificada")) return "NormChanged";
  return status === "función retirada" ? "Retired" : "Other";
}

/** Why the questions the exam asked on this tema are not listed: the ledger's statuses, counted per reason. */
function withheldReasons(withheld: { status: string }[], t: TFunction, language: string): string {
  const counts = new Map<ReasonKey, number>();
  for (const { status } of withheld) counts.set(reasonKey(status), (counts.get(reasonKey(status)) ?? 0) + 1);
  if (withheld.length === 1) return t(`examHistory.reason${reasonKey(withheld[0]!.status)}Single`);
  const parts = [...counts].map(([key, count]) => t(`examHistory.reason${key}`, { count }));
  return new Intl.ListFormat(language, { style: "long", type: "conjunction" }).format(parts);
}

export function ExamHistoryQuestionsPage() {
  const { t, i18n } = useTranslation();
  const { path } = useCourse();
  const { examId = "", lessonId = "" } = useParams();
  const { data, isPending, isError } = useExamHistoryCell(examId, lessonId);

  if (isPending) {
    return (
      <div className="flex justify-center py-16">
        <Spinner />
      </div>
    );
  }
  if (isError) return <p className="py-16 text-center text-gray-500">{t("examHistory.loadFailed")}</p>;

  return (
    <div className="mx-auto max-w-3xl">
      <Link to={path("/exam-history")} className="text-sm text-primary hover:underline">
        {t("examHistory.back")}
      </Link>
      <h1 className="mt-2 text-2xl font-bold">
        {data.exam.label} · {data.tema}
      </h1>
      <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
        <Link to={path(`/lessons/${data.lessonId}`)} className="text-primary hover:underline">
          {t("examHistory.openLesson")}
        </Link>
      </p>
      <div className="mt-4 grid gap-3">
        {data.questions.map((question) => (
          <QuestionCard key={question.n} question={question} />
        ))}
      </div>
      {data.withheld.length > 0 && (
        <p className="mt-3 text-xs text-gray-500 dark:text-gray-400">
          {t("examHistory.withheld", { count: data.withheld.length, reasons: withheldReasons(data.withheld, t, i18n.resolvedLanguage ?? "es") })}
        </p>
      )}
    </div>
  );
}
