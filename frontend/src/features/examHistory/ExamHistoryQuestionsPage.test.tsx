import { act, type ReactElement } from "react";
import { createRoot } from "react-dom/client";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import es from "@/i18n/es.json";
import type { ExamHistoryCell } from "@/api/course";
import { InCourse } from "@/test/course";

/** What a cell of the table opens: the questions, the key only on request, and why some are missing. */

const CELL: ExamHistoryCell = {
  exam: { id: "conv2025", label: "OEP 2025" },
  lessonId: "m03-l04",
  tema: "III.4",
  title: "El procedimiento de gestión tributaria",
  questions: [
    {
      n: 2,
      part: null,
      prompt: "¿Qué ley regula el procedimiento?",
      options: [
        { id: "a", text: "La Ley 58/2003", correct: true },
        { id: "b", text: "La Ley 39/2015", correct: false },
      ],
      note: null,
    },
    {
      n: 20,
      part: "Supuesto I",
      prompt: "¿Cuánto dura el plazo?",
      options: [
        { id: "a", text: "Seis meses", correct: false },
        { id: "b", text: "Doce meses", correct: true },
      ],
      note: "Clave oficial discutida: el plazo es de doce meses.",
    },
  ],
  withheld: [{ n: 41, status: "anulada" }],
};

function lookup(key: string): unknown {
  return key.split(".").reduce<unknown>((node, part) => (node as Record<string, unknown>)?.[part], es);
}

function translate(key: string, params?: Record<string, unknown>): string {
  let template = lookup(key);
  if (typeof template !== "string" && typeof params?.count === "number") {
    template = lookup(`${key}_${params.count === 1 ? "one" : "other"}`);
  }
  if (typeof template !== "string") throw new Error(`missing catalog key ${key}`);
  return template.replace(/\{\{(\w+)\}\}/g, (_, name: string) => String(params?.[name]));
}

vi.mock("react-i18next", () => ({
  useTranslation: () => ({ t: translate, i18n: { resolvedLanguage: "es" } }),
  initReactI18next: { type: "3rdParty", init: () => {} },
}));

vi.mock("@tanstack/react-query", () => ({
  useQuery: () => ({ data: CELL, isPending: false, isError: false }),
}));

const { ExamHistoryQuestionsPage } = await import("./ExamHistoryQuestionsPage");

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

function mount(node: ReactElement): HTMLDivElement {
  const host = document.createElement("div");
  document.body.appendChild(host);
  act(() => {
    createRoot(host).render(
      <MemoryRouter initialEntries={["/exam-history/conv2025/m03-l04"]}>
        <InCourse>
          <Routes>
            <Route path="/exam-history/:examId/:lessonId" element={node} />
          </Routes>
        </InCourse>
      </MemoryRouter>,
    );
  });
  return host;
}

function showAnswer(host: HTMLElement, index: number): void {
  const button = [...host.querySelectorAll("button")][index] as HTMLButtonElement;
  act(() => button.click());
}

describe("ExamHistoryQuestionsPage", () => {
  it("lists the questions with their letters and keeps the key hidden at first", () => {
    const host = mount(<ExamHistoryQuestionsPage />);
    expect(host.querySelector("h1")?.textContent).toBe("OEP 2025 · III.4");
    expect(host.textContent).toContain("A.La Ley 58/2003");
    expect(host.textContent).not.toContain("Respuesta correcta");
  });

  it("names the part when the numbers restart in each part", () => {
    const host = mount(<ExamHistoryQuestionsPage />);
    expect([...host.querySelectorAll("h2")].map((h) => h.textContent)).toEqual([
      "Pregunta 2",
      "Pregunta 20 · Supuesto I",
    ]);
  });

  it("marks the right option, and shows the note on a disputed key, only after asking", () => {
    const host = mount(<ExamHistoryQuestionsPage />);
    expect(host.textContent).not.toContain("Clave oficial discutida");
    showAnswer(host, 1);
    expect(host.textContent).toContain("Clave oficial discutida: el plazo es de doce meses.");
    const marked = host.querySelectorAll("li.border-green-600");
    expect(marked).toHaveLength(1);
    expect(marked[0]?.textContent).toContain("Doce meses");
  });

  it("says why a question the exam asked on the tema is not shown", () => {
    const host = mount(<ExamHistoryQuestionsPage />);
    expect(host.textContent).toContain("Una pregunta de este tema en el cuestionario no se muestra: anulada por el Tribunal.");
  });

  it("counts each reason when several questions are withheld", () => {
    CELL.withheld = [
      { n: 41, status: "anulada" },
      { n: 42, status: "anulada" },
      { n: 53, status: "norma modificada: LGT art. 1 (cambio-pendiente, desde 01-01-2027)" },
    ];
    const host = mount(<ExamHistoryQuestionsPage />);
    expect(host.textContent).toContain(
      "3 preguntas de este tema en el cuestionario no se muestran: 2 anuladas por el Tribunal y una con la respuesta afectada por una reforma de la norma.",
    );
  });

  it("links back to the table and to the lesson", () => {
    const host = mount(<ExamHistoryQuestionsPage />);
    const hrefs = [...host.querySelectorAll("a")].map((a) => a.getAttribute("href"));
    expect(hrefs).toEqual(["/courses/crypto-futures/exam-history", "/courses/crypto-futures/lessons/m03-l04"]);
  });
});
