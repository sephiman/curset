import { act, type ReactElement } from "react";
import { createRoot } from "react-dom/client";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import es from "@/i18n/es.json";
import type { ExamHistory } from "@/api/course";
import { InCourse } from "@/test/course";

/** What the exam-history table owes the reader, asserted on the rendered DOM. */

const HISTORY: ExamHistory = {
  exams: [
    { id: "conv2021", label: "OEP 2021", date: "2022-05-28", questions: 10, counted: false },
    { id: "conv2022", label: "OEP 2022", date: "2023-04-22", questions: 10, counted: true },
    { id: "conv2022x", label: "OEP 2022 extraordinario", date: "2023-07-18", questions: 10, counted: true },
  ],
  themes: [
    {
      lessonId: "m03-l04",
      tema: "III.4",
      title: "El procedimiento de gestión tributaria: concepto, clases y fases.",
      counts: { conv2021: 5, conv2022: 6, conv2022x: 1 },
      countedTotal: 7,
    },
    {
      lessonId: "m01-l01",
      tema: "I.1",
      title: "La Constitución Española de 1978.",
      counts: { conv2021: 0, conv2022: 1, conv2022x: 0 },
      countedTotal: 1,
    },
  ],
  outOfProgramme: { conv2021: 5, conv2022: 3, conv2022x: 9 },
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
  useQuery: () => ({ data: HISTORY, isPending: false, isError: false }),
}));

const { ExamHistoryPage } = await import("./ExamHistoryPage");

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

function mount(node: ReactElement): HTMLDivElement {
  const host = document.createElement("div");
  document.body.appendChild(host);
  act(() => {
    createRoot(host).render(<MemoryRouter><InCourse>{node}</InCourse></MemoryRouter>);
  });
  return host;
}

describe("ExamHistoryPage", () => {
  it("lists a row per tema, in the order served, each linking to its lesson", () => {
    const host = mount(<ExamHistoryPage />);
    const rows = [...host.querySelectorAll("tbody tr")];
    expect(rows.map((row) => row.querySelector("a")?.textContent)).toEqual([
      "III.4El procedimiento de gestión tributaria",
      "I.1La Constitución Española de 1978",
    ]);
    expect(rows[0]?.querySelector("a")?.getAttribute("href")).toBe("/courses/crypto-futures/lessons/m03-l04");
  });

  it("prints the counted total and gives every count a spoken label", () => {
    const host = mount(<ExamHistoryPage />);
    const row = host.querySelector("tbody tr");
    expect(row?.lastElementChild?.textContent).toBe("7");
    expect(row?.querySelector('[aria-label="6 preguntas en OEP 2022"]')).not.toBeNull();
    expect(row?.querySelector('[aria-label="1 pregunta en OEP 2022 extraordinario"]')).not.toBeNull();
  });

  it("hides the columns that do not count on a phone and keeps the counted ones", () => {
    const host = mount(<ExamHistoryPage />);
    const headers = [...host.querySelectorAll("thead th")].map((th) => ({
      text: th.textContent,
      hidden: th.className.includes("hidden"),
    }));
    expect(headers.find((h) => h.text === "2021")?.hidden).toBe(true);
    expect(headers.find((h) => h.text === "2022")?.hidden).toBe(false);
  });

  it("makes every non-zero count a link to the questions of that exam and tema, and leaves zeros plain", () => {
    const host = mount(<ExamHistoryPage />);
    const first = host.querySelector("tbody tr");
    const links = [...(first?.querySelectorAll("td a") ?? [])].map((a) => a.getAttribute("href"));
    expect(links).toEqual([
      "/courses/crypto-futures/exam-history/conv2021/m03-l04",
      "/courses/crypto-futures/exam-history/conv2022/m03-l04",
      "/courses/crypto-futures/exam-history/conv2022x/m03-l04",
    ]);
    const second = host.querySelectorAll("tbody tr")[1];
    expect(second?.querySelectorAll("td a")).toHaveLength(1);
  });

  it("says how many questions fell outside the programme", () => {
    const host = mount(<ExamHistoryPage />);
    expect(host.textContent).toContain("Además, 17 preguntas de estos cuestionarios");
  });
});
