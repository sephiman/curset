import { act } from "react";
import { createRoot } from "react-dom/client";
import { getByRole, getByText, queryByRole } from "@testing-library/dom";
import { describe, expect, it, vi } from "vitest";
import es from "@/i18n/es.json";
import type { LessonCitation } from "@/api/course";
import { lessonOutline } from "@/lib/outline";

/** A `:::norma` block: a norm in detail, closed under the summary that uses it. */

function translate(key: string, params?: Record<string, unknown>): string {
  const template = key.split(".").reduce<unknown>((node, part) => (node as Record<string, unknown>)?.[part], es);
  if (typeof template !== "string") return key;
  return template.replace(/\{\{(\w+)\}\}/g, (_, name: string) => String(params?.[name]));
}
vi.mock("react-i18next", () => ({
  useTranslation: () => ({ t: translate, i18n: { resolvedLanguage: "es", language: "es" } }),
  initReactI18next: { type: "3rdParty", init: () => {} },
}));

const { LessonMarkdown } = await import("@/lib/markdown");

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const LESSON = `# Permisos

## Los permisos

Por traslado de domicilio hay un día (art. 48 TREBEP).

:::norma{title="Art. 48 TREBEP"}
Los funcionarios públicos tendrán los siguientes permisos (art. 48 TREBEP):

- Por traslado de domicilio sin cambio de residencia, un día.

| Permiso | Duración |
|---|---|
| Matrimonio | Quince días |
:::

## Normativa
`;

function render(markdown: string, citations: LessonCitation[] = []): HTMLElement {
  const host = document.createElement("div");
  document.body.appendChild(host);
  act(() => {
    createRoot(host).render(
      <LessonMarkdown markdown={markdown} renderExercise={() => null} renderFigure={() => null} citations={citations} />,
    );
  });
  return host;
}

describe("a norma block", () => {
  it("is a details element, closed by default, whose summary names the norm", () => {
    const host = render(LESSON);
    const details = host.querySelector("details");
    expect(details).not.toBeNull();
    expect(details?.open).toBe(false);
    expect(getByText(host, "Detalle de la norma · Art. 48 TREBEP").tagName).toBe("SUMMARY");
  });

  it("holds the norm's paragraphs, lists and tables, rendered like the rest of the lesson", () => {
    const host = render(LESSON);
    const details = host.querySelector("details") as HTMLElement;
    expect(getByText(details, "Por traslado de domicilio sin cambio de residencia, un día.").tagName).toBe("LI");
    expect(getByRole(details, "table")).toHaveTextContent("Quince días");
    expect(details).toHaveTextContent("Los funcionarios públicos tendrán los siguientes permisos");
  });

  it("marks a citation inside the norm's text as a link to its source", () => {
    const cite = (ids: string[]): LessonCitation => ({
      text: "art. 48 TREBEP",
      section: "prose",
      ids,
      href: "/sources/trebep.pdf#page=30",
      title: null,
    });
    const host = render(LESSON, [cite(["trebep-art-48"]), cite([])]);
    const details = host.querySelector("details") as HTMLElement;
    expect(getByRole(details, "link", { name: "art. 48 TREBEP" })).toHaveAttribute("href", "/sources/trebep.pdf#page=30");
  });

  it("adds no entry to the lesson's outline", () => {
    expect(lessonOutline(LESSON).map((entry) => entry.text)).toEqual(["Los permisos", "Normativa"]);
    expect(queryByRole(render(LESSON), "heading", { name: "Art. 48 TREBEP" })).toBeNull();
    const headed = ':::norma{title="Art. 49 TREBEP"}\n### Artículo 49\n\nTexto.\n:::\n';
    expect(lessonOutline(headed)).toEqual([]);
  });
});
