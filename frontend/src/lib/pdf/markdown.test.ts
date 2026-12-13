// @vitest-environment node
import { describe, expect, it } from "vitest";
import type { Content } from "pdfmake/interfaces";
import { readFileSync } from "node:fs";
import { figureIds, lessonToContent } from "@/lib/pdf/markdown";
import { CODE_FONT, DEFAULT_STYLE, PRINT_STYLES, SYMBOL_FONT } from "@/lib/pdf/page";
import { CONTENT_ROOT } from "@/test/courseContent";

/** The print half of the dialect, over the same mdast the app renders. */

const renderers = { figure: (id: string) => ({ stack: [{ text: `FIGURE:${id}` }] }) };

/** Everything the typesetter would set, flattened — the book's text, in order. */
function printedText(content: Content[]): string {
  const out: string[] = [];
  const walk = (node: unknown): void => {
    if (typeof node === "string") out.push(node);
    else if (Array.isArray(node)) node.forEach(walk);
    else if (node && typeof node === "object") {
      const block = node as Record<string, unknown>;
      walk(block.text);
      walk(block.stack);
      walk(block.ul);
      walk(block.ol);
      walk((block.table as { body?: unknown } | undefined)?.body); // a callout is a one-cell table
    }
  };
  walk(content);
  return out.join("");
}

describe("lessonToContent", () => {
  it("prints a clock time and a ratio whole — no inline directive eats the colon", () => {
    const printed = printedText(
      lessonToContent("Tu stop está vivo a las 03:00, y el desequilibrio es 3:1.", renderers, "m01-l1"),
    );
    expect(printed).toBe("Tu stop está vivo a las 03:00, y el desequilibrio es 3:1.");
  });

  it("prints a wrapped clock-time line as one line, colons intact", () => {
    // The real shape in the prose: a source line wrapped at 100 columns mid-sentence.
    const printed = printedText(
      lessonToContent("- **Londres, de 07:00 a 16:00 UTC**, y **Nueva York, de 13:00\n  a 21:00 UTC.**", renderers, "m23-l1"),
    );
    expect(printed).toBe("Londres, de 07:00 a 16:00 UTC, y Nueva York, de 13:00 a 21:00 UTC.");
  });

  it("still renders the block directives: a note's prose, and a figure through the renderer", () => {
    const printed = printedText(
      lessonToContent(":::note{type=warning}\nCuidado.\n:::\n\n::figure{id=fig-demo}\n", renderers, "m01-l1"),
    );
    expect(printed).toContain("Cuidado.");
    expect(printed).toContain("FIGURE:fig-demo");
  });

  it("finds the figure ids a lesson embeds, in reading order", () => {
    expect(figureIds("::figure{id=fig-b}\n\ntexto\n\n::figure{id=fig-a}\n")).toEqual(["fig-b", "fig-a"]);
  });
});

describe("lessonToContent: technical content", () => {
  const judgementRenderers = { ...renderers, judgement: (source: string) => `Judgement from ${source}` };

  it("prints a code block whole, whatever its info string carries", () => {
    const printed = printedText(
      lessonToContent("```java snippet=m06-l02/LostUpdate.java\nint n = 1;\n```\n", renderers, "m06-l02"),
    );
    expect(printed).toBe("int n = 1;");
  });

  it("never prints a bullets comment", () => {
    const printed = printedText(lessonToContent("## Locks\n\n<!-- bullets: 6.2.a -->\n\nA lock.", renderers, "m06-l02"));
    expect(printed).toBe("LocksA lock.");
  });

  it("prints a judgement as a callout under a line naming its source", () => {
    const printed = printedText(
      lessonToContent(':::judgement{source="Fowler" ref="x#y"}\nPrefer composition.\n:::\n', judgementRenderers, "m01-l1"),
    );
    expect(printed).toBe("Judgement from Fowler  x#yPrefer composition.");
  });

  it("sets a code block in the code face, indentation kept, on a filled panel", () => {
    const [panel] = lessonToContent("```kotlin\nfun f() {\n    g()\n}\n```\n", renderers, "m01-l1");
    const cell = (panel as { table: { body: Record<string, unknown>[][] } }).table.body[0]?.[0];
    expect(cell).toMatchObject({ style: "codeBlock", fillColor: expect.any(String) });
    expect(cell?.text).toEqual([{ text: "fun f() {\n    g()\n}", font: CODE_FONT }]);
    expect(PRINT_STYLES.codeBlock).toMatchObject({ font: CODE_FONT, preserveLeadingSpaces: true });
  });

  it("hands the characters the code face cannot draw to the symbol face", () => {
    const lesson = readFileSync(`${CONTENT_ROOT}/backend-in-depth/en/lessons/m11-l05.md`, "utf8");
    const runs = valuesOf(lessonToContent(lesson, renderers, "m11-l05"), "font") as string[];
    expect(runs).toContain(SYMBOL_FONT);
    const printed = printedText(lessonToContent('```java\nfirstUnique("😀😁");\n```\n', renderers, "m11-l05"));
    expect(printed).toBe('firstUnique("😀😁");');
    const [panel] = lessonToContent('```java\nf("😀😁");\n```\n', renderers, "m11-l05");
    const cell = (panel as { table: { body: { text: unknown }[][] } }).table.body[0]?.[0];
    expect(cell?.text).toEqual([
      { text: 'f("', font: CODE_FONT },
      { text: "😀😁", font: SYMBOL_FONT },
      { text: '");', font: CODE_FONT },
    ]);
  });

  it("draws a judgement apart from a note: dashed on every side, its ref in the code face", () => {
    const [judgement] = lessonToContent(
      ':::judgement{source="Fowler" ref="fowler-bliki#x"}\nPrefer composition.\n:::\n',
      judgementRenderers,
      "m01-l1",
    ) as unknown as { layout: Record<string, (i: number) => unknown>; id: string }[];
    const [note] = lessonToContent(":::note{type=info}\nA note.\n:::\n", renderers, "m01-l1") as unknown as {
      layout: Record<string, (i: number) => unknown>;
    }[];
    expect(judgement?.layout.hLineStyle?.(0)).toEqual({ dash: { length: 3, space: 2 } });
    expect(judgement?.layout.hLineWidth?.(0)).toBeGreaterThan(0);
    expect(note?.layout.hLineWidth?.(0)).toBe(0);
    expect(note?.layout.hLineStyle).toBeUndefined();
    expect(judgement?.id).toMatch(/^note-/); // kept whole across a page break, like a note
    const ref = (valuesOf(judgement, "text") as unknown[]).flat().find(
      (run): run is { text: string; font: string } => typeof run === "object" && run !== null && "font" in run,
    );
    expect(ref).toMatchObject({ text: "fowler-bliki#x", font: CODE_FONT });
  });

  it("prints no ref line when a judgement has none", () => {
    const printed = printedText(
      lessonToContent(':::judgement{source="Fowler"}\nPrefer composition.\n:::\n', judgementRenderers, "m01-l1"),
    );
    expect(printed).toBe("Judgement from FowlerPrefer composition.");
  });
});

describe("lessonToContent: norma blocks", () => {
  const normaRenderers = { ...renderers, norma: "Detalle de la norma" };
  const LESSON = [
    "# Permisos",
    "",
    "## Los permisos",
    "",
    "Un día por traslado (art. 48 TREBEP).",
    "",
    ':::norma{title="Art. 48 TREBEP"}',
    "Los funcionarios tendrán permisos (art. 48 TREBEP):",
    "",
    "- Por traslado de domicilio, un día.",
    ":::",
    "",
    "## Las vacaciones",
    "",
    "Veintidós días hábiles.",
    "",
    ':::norma{title="Art. 50 TREBEP"}',
    "| Vacaciones | Días |",
    "|---|---|",
    "| Anuales | Veintidós |",
    ":::",
    "",
    "## Normativa",
    "",
    "- TREBEP: arts. 48 y 50.",
    "",
  ].join("\n");

  it("prints no norm's text in place, and all of them after the body, before «Normativa»", () => {
    const printed = printedText(lessonToContent(LESSON, normaRenderers, "m03-l02"));
    expect(printed).toBe(
      "PermisosLos permisosUn día por traslado (art. 48 TREBEP).Las vacacionesVeintidós días hábiles." +
        "Detalle de la normaArt. 48 TREBEPLos funcionarios tendrán permisos (art. 48 TREBEP):Por traslado de domicilio, un día." +
        "Art. 50 TREBEPVacacionesDíasAnualesVeintidós" +
        "NormativaTREBEP: arts. 48 y 50.",
    );
  });

  it("sets each norm's title in bold, smaller than the prose, and keeps it with its text", () => {
    const content = lessonToContent(LESSON, normaRenderers, "m03-l02");
    const titles = collectWhere(content, (node) => node.text === "Art. 48 TREBEP" || node.text === "Art. 50 TREBEP");
    expect(titles).toHaveLength(2);
    for (const title of titles) {
      expect(title).toMatchObject({ style: "normaTitle", headlineLevel: 4 });
      expect(PRINT_STYLES.normaTitle).toMatchObject({ bold: true });
      expect((PRINT_STYLES.normaTitle as { fontSize: number }).fontSize).toBeLessThan(DEFAULT_STYLE.fontSize as number);
    }
  });

  it("puts the part at the very end of a lesson that has no «Normativa»", () => {
    const lesson = ':::norma{title="Art. 1 CE"}\nEspaña se constituye en un Estado social.\n:::\n\nResumen.\n';
    const printed = printedText(lessonToContent(lesson, normaRenderers, "m01-l01"));
    expect(printed).toBe("Resumen.Detalle de la normaArt. 1 CEEspaña se constituye en un Estado social.");
  });

  it("keeps every block id unique when a norm's text and the body both hold callouts", () => {
    const lesson = ':::note{type=info}\nUna nota.\n:::\n\n:::norma{title="Art. 2"}\nTexto.\n:::\n\n:::note{type=tip}\nOtra.\n:::\n';
    const ids = valuesOf(lessonToContent(lesson, normaRenderers, "m01-l01"), "id");
    expect(new Set(ids).size).toBe(ids.length);
  });

  it("prints nothing extra for a lesson without norma blocks", () => {
    const printed = printedText(lessonToContent("## Normativa\n\n- CE: art. 1.\n", normaRenderers, "m01-l01"));
    expect(printed).toBe("NormativaCE: art. 1.");
  });
});

function collectWhere(node: unknown, match: (node: Record<string, unknown>) => boolean, found: Record<string, unknown>[] = []) {
  if (Array.isArray(node)) node.forEach((child) => collectWhere(child, match, found));
  else if (typeof node === "object" && node !== null) {
    const record = node as Record<string, unknown>;
    if (match(record)) found.push(record);
    Object.values(record).forEach((child) => collectWhere(child, match, found));
  }
  return found;
}

function valuesOf(node: unknown, key: string, found: unknown[] = []): unknown[] {
  if (Array.isArray(node)) node.forEach((child) => valuesOf(child, key, found));
  else if (typeof node === "object" && node !== null) {
    if (key in node) found.push((node as Record<string, unknown>)[key]);
    Object.values(node).forEach((child) => valuesOf(child, key, found));
  }
  return found;
}
