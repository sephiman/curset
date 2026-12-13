import { unified } from "unified";
import remarkParse from "remark-parse";
import remarkGfm from "remark-gfm";
import type { Content, ContentStack, ContentText, TableCell } from "pdfmake/interfaces";
import type { Paragraph, Parent, PhrasingContent, Root, RootContent, TableContent } from "mdast";
// Type-only import: this is what teaches mdast about `containerDirective` / `leafDirective` nodes.
import type {} from "mdast-util-directive";
import type { CourseExportNorm } from "@/api/course";
import { remarkBlockDirectives } from "@/lib/directives";
import { ROW_FIELDS, transformEsquemas, type EsquemaKind, type EsquemaRowNode } from "@/lib/esquema";
import { GLOSSARY_TERM, LESSON_REF } from "@/lib/glossary/annotate";
import { codeRuns } from "@/lib/pdf/codeText";
import { CALLOUT_ID, DEST, FIGURE_ID, printedId, withId } from "@/lib/pdf/pagination";
import { CROSS_REF, PRINT, contentWidth } from "@/lib/pdf/page";

/**
 * Lesson markdown -> pdfmake content: the print half of `lib/markdown.tsx`, over the same dialect.
 *
 * A directive with no print rule renders as nothing, which is how `::exercise` stays out — an absence
 * of a rule, not a second copy of the server-side stripping.
 */

const processor = unified().use(remarkParse).use(remarkGfm).use(remarkBlockDirectives);

export type ListEsquemaKind = Exclude<EsquemaKind, "tabla">;

export interface MarkdownRenderers {
  /** MUST throw for an unknown figure: one that cannot be rendered has to fail the export. */
  figure: (figureId: string) => Content;
  /** A lesson's `::diagram{id}`; absent, a diagram prints nothing. MUST throw for an id the export lacks. */
  diagram?: (diagramId: string) => Content;
  /** The header row a list esquema prints as a table under; absent, it prints with none. */
  esquemaColumns?: Record<ListEsquemaKind, string[]>;
  /** The bold line that opens a judgement box; absent, the box prints without one. */
  judgement?: (source: string) => string;
  /** The heading over a lesson's trailing norm texts («Detalle de la norma»); absent, they print without one. */
  norma?: string;
}

interface Marks {
  bold?: boolean;
  italics?: boolean;
  color?: string;
  background?: string;
  decoration?: "underline" | "lineThrough";
  decorationStyle?: "dashed" | "dotted" | "double" | "wavy";
  decorationColor?: string;
  link?: string;
  /** An internal jump, to an `id` on a text node somewhere else in the document. */
  linkToDestination?: string;
}

/** A soft break is a space in markdown but a HARD break in pdfmake, so wrapped prose must be unwrapped. */
function unwrap(value: string): string {
  return value.replace(/[ \t]*\n[ \t]*/g, " ");
}

function runs(nodes: PhrasingContent[], marks: Marks = {}): ContentText[] {
  const out: ContentText[] = [];
  for (const node of nodes) {
    switch (node.type) {
      case "text":
        out.push({ text: unwrap(node.value), ...marks });
        break;
      case "strong":
        out.push(...runs(node.children, { ...marks, bold: true }));
        break;
      case "emphasis":
        out.push(...runs(node.children, { ...marks, italics: true }));
        break;
      case "delete":
        out.push(...runs(node.children, { ...marks, decoration: "lineThrough" }));
        break;
      case "inlineCode":
        // The app's tinted chip: it keeps a formula distinct from prose without a second embedded font.
        out.push({
          text: node.value,
          ...marks,
          color: PRINT.codeText,
          background: PRINT.codeFill,
        });
        break;
      case "link":
        if (node.url.startsWith("#")) {
          out.push(...runs(node.children, marks)); // a same-page jump has no print target: keep its text
          break;
        }
        out.push(
          ...runs(node.children, {
            ...marks,
            link: node.url,
            color: PRINT.link,
            decoration: "underline",
          }),
        );
        break;
      case "break":
        out.push({ text: "\n", ...marks });
        break;
      case "textDirective":
        out.push(...runs(node.children, marks)); // no print rule for one: drop it, keep its text
        break;
      case GLOSSARY_TERM:
        // Planted by the one annotator, so the book links exactly what the web marks.
        out.push(
          ...runs(node.children, {
            ...marks,
            ...CROSS_REF,
            linkToDestination: DEST.term(node.termId),
          }),
        );
        break;
      case LESSON_REF:
        // The same annotator's second mark: an internal jump to the heading the outline already
        // anchors, module or lesson, with the print text exactly as authored.
        out.push(
          ...runs(node.children, {
            ...marks,
            ...CROSS_REF,
            linkToDestination: DEST.outline(node.refId),
          }),
        );
        break;
      default:
        if ("children" in node) out.push(...runs(node.children as PhrasingContent[], marks));
        break;
    }
  }
  return out;
}

const HEADING_STYLE = ["lessonTitle", "h2", "h3", "h4", "h4", "h4"] as const;

/** A fenced block in the code face on a tinted panel; a one-cell table, so the fill spans the column. */
function codeBlock(value: string): Content {
  return {
    table: {
      widths: ["*"],
      body: [[{ text: codeRuns(value), style: "codeBlock", fillColor: PRINT.codeFill, margin: [6, 5, 6, 5] }]],
    },
    layout: "noBorders",
    margin: [0, 4, 0, 8],
  };
}

const DASHED = { dash: { length: 3, space: 2 } };

/**
 * Class J, set apart from a note the way the app does it: a dashed border on every side instead of a
 * left rule, under a line naming the source and, when given, its `ref` in the code face.
 */
function judgementBox(
  node: Extract<RootContent, { type: "containerDirective" }>,
  r: MarkdownRenderers,
  ids: Ids,
): Content {
  const tones = PRINT.notes.judgement ?? PRINT.notes.info;
  const ref = node.attributes?.ref;
  const attribution: Content[] = r.judgement
    ? [
        {
          text: [
            { text: r.judgement(node.attributes?.source ?? ""), bold: true },
            ...(ref ? [{ text: "  " }, ...codeRuns(ref, { color: PRINT.muted, fontSize: 8.5 })] : []),
          ],
          style: "p",
        },
      ]
    : [];
  const box: Content = {
    table: {
      widths: ["*"],
      body: [[{ stack: [...attribution, ...blocks(node.children, r, ids)], fillColor: tones.fill, margin: [8, 7, 8, 7] }]],
    },
    layout: {
      hLineWidth: () => 1,
      vLineWidth: () => 1,
      hLineColor: () => tones.border,
      vLineColor: () => tones.border,
      hLineStyle: () => DASHED,
      vLineStyle: () => DASHED,
      paddingLeft: () => 0,
      paddingRight: () => 0,
      paddingTop: () => 0,
      paddingBottom: () => 0,
    },
    style: "note",
    margin: [0, 6, 0, 8],
  };
  return withId(box, ids.for(CALLOUT_ID));
}

/** The app's callout: a one-cell table is how pdfmake draws a filled box with a coloured left rule.
 *
 *  The `id` lets the pagination rule keep the box whole; it must be unique or pdfmake throws. */
function callout(tone: string, body: Content[], id: string): Content {
  const tones = PRINT.notes[tone] ?? PRINT.notes.info;
  // Annotated, so the tuple margins keep their contextual type through `withId`.
  const box: Content = {
    table: { widths: ["*"], body: [[{ stack: body, fillColor: tones.fill, margin: [8, 7, 8, 7] }]] },
    layout: {
      hLineWidth: () => 0,
      vLineWidth: (i: number) => (i === 0 ? 3 : 0),
      vLineColor: () => tones.border,
      paddingLeft: () => 0,
      paddingRight: () => 0,
      paddingTop: () => 0,
      paddingBottom: () => 0,
    },
    style: "note",
    margin: [0, 6, 0, 8],
  };
  return withId(box, id);
}

/** Hands out `<kind>-<source>-<n>` ids within one lesson, so the pagination rules can name blocks. */
class Ids {
  private next = 0;
  constructor(private readonly source: string) {}
  for(kind: string): string {
    return printedId(kind, this.source, this.next++);
  }
}

function listItems(node: Extract<RootContent, { type: "list" }>, r: MarkdownRenderers, ids: Ids): Content[] {
  return node.children.map((item) => {
    const [first, ...rest] = item.children;
    // One paragraph is the common shape: emit it as the item's text so the marker hugs the line.
    if (first?.type === "paragraph" && rest.length === 0) return { text: runs(first.children) };
    return { stack: blocks(item.children, r, ids) };
  });
}

function tableRow(row: TableContent, header: boolean): TableCell[] {
  return row.children.map((cell) => ({ text: runs(cell.children), bold: header }));
}

const TABLE_LAYOUT = {
  hLineWidth: (i: number, t: { table: { body: unknown[] } }) =>
    i === 0 || i === 1 || i === t.table.body.length ? 0.5 : 0.25,
  vLineWidth: () => 0,
  hLineColor: () => PRINT.rule,
};

/** Every esquema prints as a table: a `tabla` as written, a list kind one row per step or node. */
function esquema(node: Extract<RootContent, { type: "containerDirective" }>, r: MarkdownRenderers, ids: Ids): Content {
  const title: Content = { text: node.attributes?.title ?? "", style: "h4", headlineLevel: 4 };
  const kind = node.attributes?.kind as EsquemaKind;
  if (kind === "tabla" || !(kind in ROW_FIELDS)) return { stack: [title, ...blocks(node.children, r, ids)] };
  const roles = [...ROW_FIELDS[kind as ListEsquemaKind], "citation"];
  const rows = (node.children as RootContent[]).filter((child): child is EsquemaRowNode => child.type === "esquemaRow");
  const body: TableCell[][] = rows.map((row) =>
    roles.map((role, column) => {
      const found = row.children.find((cell) => cell.role === role);
      // An arbol prints its tree as indentation in the first column.
      const indent = column === 0 ? row.depth * 12 : 0;
      return { text: found ? runs(found.children) : "", margin: [indent, 0, 0, 0] };
    }),
  );
  const header = r.esquemaColumns?.[kind as ListEsquemaKind];
  if (header) body.unshift(header.map((text) => ({ text, bold: true })));
  return {
    stack: [
      title,
      {
        table: { headerRows: header ? 1 : 0, widths: roles.map(() => "*"), body },
        layout: TABLE_LAYOUT,
        style: "p",
        margin: [0, 4, 0, 10],
      },
    ],
  };
}

function blocks(nodes: RootContent[], r: MarkdownRenderers, ids: Ids): Content[] {
  const out: Content[] = [];
  for (const node of nodes) {
    switch (node.type) {
      case "heading":
        // `headlineLevel` is pdfmake's own marker for "this is a heading", and the one custom-ish
        // property that survives into the pagination callback. It is what keeps a heading with its body.
        out.push({
          text: runs(node.children),
          style: HEADING_STYLE[node.depth - 1],
          headlineLevel: node.depth,
        });
        break;
      case "paragraph":
        out.push({ text: runs(node.children), style: "p" });
        break;
      case "list": {
        const items = listItems(node, r, ids);
        const shared = { style: "list", markerColor: PRINT.marker } as const;
        out.push(node.ordered ? { ol: items, ...shared } : { ul: items, ...shared });
        break;
      }
      case "code":
        out.push(codeBlock(node.value));
        break;
      case "blockquote":
        out.push({ stack: blocks(node.children, r, ids), style: "quote", margin: [14, 4, 0, 8] });
        break;
      case "thematicBreak":
        out.push({
          canvas: [
            { type: "line", x1: 0, y1: 0, x2: contentWidth(), y2: 0, lineWidth: 0.5, lineColor: PRINT.rule },
          ],
          margin: [0, 8, 0, 12],
        });
        break;
      case "table":
        out.push({
          table: {
            headerRows: 1,
            widths: node.children[0]?.children.map(() => "*") ?? ["*"],
            body: node.children.map((row, i) => tableRow(row, i === 0)),
          },
          layout: TABLE_LAYOUT,
          style: "p",
          margin: [0, 4, 0, 10],
        });
        break;
      case "containerDirective":
        if (node.name === "note") {
          out.push(
            callout(node.attributes?.type ?? "info", blocks(node.children, r, ids), ids.for(CALLOUT_ID)),
          );
        } else if (node.name === "judgement") {
          out.push(judgementBox(node, r, ids));
        } else if (node.name === "esquema") {
          out.push(esquema(node, r, ids));
        }
        break;
      case "leafDirective":
        if (node.name === "figure") {
          const id = node.attributes?.id;
          if (!id) throw new Error("a ::figure directive has no id");
          // The block is `unbreakable`, which already holds a figure to its caption; the id makes
          // that checkable, and would catch its removal.
          out.push(withId(r.figure(id) as ContentStack, ids.for(FIGURE_ID)));
        } else if (node.name === "diagram" && r.diagram) {
          const id = node.attributes?.id;
          if (!id) throw new Error("a ::diagram directive has no id");
          out.push(r.diagram(id));
        }
        break;
      default:
        break;
    }
  }
  return out;
}

type ContainerNode = Extract<RootContent, { type: "containerDirective" }>;

/** Takes every `:::norma` out of the tree, in reading order: the book prints a norm's text after its lesson. */
function liftNormas(parent: Parent): ContainerNode[] {
  const lifted: ContainerNode[] = [];
  parent.children = parent.children.filter((child) => {
    if (child.type === "containerDirective" && child.name === "norma") {
      lifted.push(child);
      return false;
    }
    if ("children" in child) lifted.push(...liftNormas(child as Parent));
    return true;
  });
  return lifted;
}

/** «Detalle de la norma», then each norm's title in small bold over its text, ids drawn from the lesson's. */
function normaPart(normas: ContainerNode[], r: MarkdownRenderers, ids: Ids): Content[] {
  if (normas.length === 0) return [];
  const heading: Content[] = r.norma ? [{ text: r.norma, style: "h2", headlineLevel: 2 }] : [];
  return [
    ...heading,
    ...normas.flatMap((node): Content[] => [
      { text: node.attributes?.title ?? "", style: "normaTitle", headlineLevel: 4 },
      { stack: blocks(node.children, r, ids), style: "norma" },
    ]),
  ];
}

function isNormativaHeading(node: RootContent): boolean {
  return node.type === "heading" && node.depth === 2 && plainText(node).trim() === "Normativa";
}

function parseLesson(markdown: string): Root {
  const tree = processor.parse(markdown);
  transformEsquemas(tree);
  return tree;
}

function plainText(node: { children?: unknown[]; value?: unknown }): string {
  if (typeof node.value === "string") return node.value;
  return (node.children ?? []).map((child) => plainText(child as { children?: unknown[] })).join("");
}

/**
 * The «Normativa» block, as the book prints it: each norm it lists followed by its title and the date
 * of the consolidated text the course used. The book links to no local file, so this is the citation.
 */
export function appendNormativa(tree: Root, norms: CourseExportNorm[], consolidated: (date: string) => string): void {
  if (norms.length === 0) return;
  const at = tree.children.findIndex(isNormativaHeading);
  const list = tree.children.slice(at + 1).find((node) => node.type === "list");
  if (at < 0 || !list || list.type !== "list") return;
  for (const item of list.children) {
    const paragraph = item.children.find((child): child is Paragraph => child.type === "paragraph");
    const norm = paragraph && norms.find((n) => plainText(paragraph).startsWith(`${n.name}:`));
    if (!paragraph || !norm?.title) continue;
    const date = norm.consolidatedAsOf ? ` (${consolidated(norm.consolidatedAsOf)})` : "";
    paragraph.children.push({ type: "break" }, { type: "text", value: `${norm.title}${date}.` });
  }
}

/** A lesson's `::figure` ids in reading order; duplicates kept, since a figure may recur. */
export function figureIds(markdown: string): string[] {
  const ids: string[] = [];
  const visit = (nodes: RootContent[]): void => {
    for (const node of nodes) {
      if (node.type === "leafDirective" && node.name === "figure" && node.attributes?.id) {
        ids.push(node.attributes.id);
      } else if ("children" in node) {
        visit(node.children as RootContent[]);
      }
    }
  };
  visit(parseLesson(markdown).children);
  return ids;
}

/**
 * `source` (a lesson or exercise id) only feeds the block ids, which must be document-unique.
 *
 * A `:::norma` block prints after the body, before «Normativa» when the lesson has one.
 *
 * `annotate` gets the parsed tree before it is rendered — that is where glossary term links are
 * planted, by the same function the app calls. An exercise prompt passes none: the book links terms
 * where the course teaches, not inside its questions.
 */
export function lessonToContent(
  markdown: string,
  r: MarkdownRenderers,
  source: string,
  annotate?: (tree: Root) => void,
): Content[] {
  const tree = parseLesson(markdown);
  annotate?.(tree);
  const normas = liftNormas(tree);
  const ids = new Ids(source);
  const normativa = tree.children.findIndex(isNormativaHeading);
  const at = normativa < 0 ? tree.children.length : normativa;
  return [
    ...blocks(tree.children.slice(0, at), r, ids),
    ...normaPart(normas, r, ids),
    ...blocks(tree.children.slice(at), r, ids),
  ];
}
