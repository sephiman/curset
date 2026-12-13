import { Children, createContext, isValidElement, useContext, type ReactNode } from "react";
import { useTranslation } from "react-i18next";
import Markdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import type { Root } from "mdast";
import type { LessonCitation } from "@/api/course";
import { annotateCitations } from "@/lib/citations/annotate";
import { remarkHideComments } from "@/lib/comments";
import { remarkBlockDirectives } from "@/lib/directives";
import { remarkEsquema, type EsquemaCellRole, type EsquemaKind } from "@/lib/esquema";
import { CodeBlock } from "@/lib/CodeBlock";
import { EsquemaBlock, EsquemaCell, EsquemaRow } from "@/lib/EsquemaBlock";
import { remarkOutline } from "@/lib/outline";
import {
  MarkdownTable,
  MarkdownTableBody,
  MarkdownTableCell,
  MarkdownTableHead,
  MarkdownTableHeaderCell,
  MarkdownTableRow,
} from "@/lib/MarkdownTable";
import { annotateLesson, annotateLessonRefs } from "@/lib/glossary/annotate";
import type { TermMatcher } from "@/lib/glossary/terms";
import type { RefKind, RefRegistry, RefTarget } from "@/lib/refs/registry";
import { cn } from "@/lib/cn";

/** Turn remark-directive nodes into plain elements carrying data-* hints for the `components` map. */
interface DirectiveNode {
  type: string;
  name?: string;
  attributes?: Record<string, string | null | undefined>;
  data?: { hName?: string; hProperties?: Record<string, unknown> };
  children?: unknown[];
}

function transform(node: DirectiveNode): void {
  // An esquema already carries its own hast hints (`lib/esquema.ts`).
  if (node.type === "containerDirective" && node.name === "esquema") {
    for (const child of node.children ?? []) transform(child as DirectiveNode);
    return;
  }
  if (node.type === "containerDirective" || node.type === "leafDirective" || node.type === "textDirective") {
    const attrs = node.attributes ?? {};
    const data = (node.data ??= {});
    if (node.name === "note") {
      data.hName = "div";
      data.hProperties = { "data-note-type": attrs.type ?? "info" };
    } else if (node.name === "judgement") {
      data.hName = "div";
      data.hProperties = { "data-judgement-source": attrs.source ?? "", "data-judgement-ref": attrs.ref ?? "" };
    } else if (node.name === "norma") {
      data.hName = "div";
      data.hProperties = { "data-norma-title": attrs.title ?? "" };
    } else if (node.name === "exercise") {
      data.hName = "div";
      data.hProperties = { "data-exercise-id": attrs.id ?? "" };
    } else if (node.name === "figure") {
      data.hName = "div";
      data.hProperties = { "data-figure-id": attrs.id ?? "" };
    } else if (node.name === "diagram") {
      data.hName = "div";
      data.hProperties = { "data-diagram-id": attrs.id ?? "" };
    } else {
      data.hName = "div";
      data.hProperties = {};
    }
  }
  if (Array.isArray(node.children)) {
    for (const child of node.children) transform(child as DirectiveNode);
  }
}

function remarkDirectiveToHast() {
  return (tree: unknown) => transform(tree as DirectiveNode);
}

const NOTE_TONES: Record<string, string> = {
  info: "border-indigo-300 bg-indigo-50 text-indigo-900 dark:border-indigo-800 dark:bg-indigo-950/50 dark:text-indigo-100",
  warning: "border-amber-300 bg-amber-50 text-amber-900 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-100",
  tip: "border-emerald-300 bg-emerald-50 text-emerald-900 dark:border-emerald-800 dark:bg-emerald-950/50 dark:text-emerald-100",
};

function Callout({ tone, children }: { tone: string; children: ReactNode }) {
  return (
    <div className={cn("my-4 rounded-md border-l-4 px-4 py-3 text-sm [&>p]:my-1", NOTE_TONES[tone] ?? NOTE_TONES.info)}>
      {children}
    </div>
  );
}

/** Class J: what the text attributes to a named source, set apart from the facts around it. */
function Judgement({ source, reference, children }: { source: string; reference: string; children: ReactNode }) {
  const { t } = useTranslation();
  return (
    <aside
      data-judgement=""
      aria-label={t("markdown.judgementFrom", { source })}
      className="my-4 rounded-md border-2 border-dashed border-violet-300 bg-violet-50 px-4 py-3 text-sm text-violet-950 dark:border-violet-700 dark:bg-violet-950/40 dark:text-violet-100 [&>p]:my-1"
    >
      <p className="!mt-0 !mb-2 flex flex-wrap items-baseline gap-x-2 text-xs font-semibold tracking-wide text-violet-800 uppercase dark:text-violet-300">
        <span>{t("markdown.judgement")}</span>
        <cite className="font-medium tracking-normal normal-case not-italic">{source}</cite>
        {reference && <code className="font-mono font-normal tracking-normal normal-case">{reference}</code>}
      </p>
      {children}
    </aside>
  );
}

/** The literal text of a norm, closed under the summary that uses it: read on demand, not studied. */
function Norma({ title, children }: { title: string; children: ReactNode }) {
  const { t } = useTranslation();
  return (
    <details
      data-norma=""
      className="group my-4 rounded-md border border-border text-sm dark:border-gray-800 oled:border-oled-line"
    >
      <summary className="cursor-pointer px-3 py-2 text-xs font-medium text-gray-600 select-none hover:text-gray-900 group-open:border-b group-open:border-border dark:text-gray-400 dark:hover:text-gray-100 dark:group-open:border-gray-800 oled:group-open:border-oled-line">
        {t("markdown.normaText", { title })}
      </summary>
      <div className="px-3 py-1">{children}</div>
    </details>
  );
}

/** A citation as the reader taps it: the source, opened beside the lesson; extra anchors ride along. */
function Citation({ citation, children }: { citation: string; children: ReactNode }) {
  const [href, ids, title] = JSON.parse(citation) as [string | null, string[], string | null];
  const [id, ...more] = ids;
  const anchors = more.map((extra) => <span key={extra} id={extra} className="scroll-mt-16" />);
  if (!href) {
    return (
      <span id={id} className="scroll-mt-16">
        {anchors}
        {children}
      </span>
    );
  }
  return (
    <a
      id={id}
      href={href}
      title={title ?? undefined}
      target="_blank"
      rel="noreferrer"
      data-citation-link=""
      className="scroll-mt-16 text-primary underline decoration-dotted underline-offset-2 hover:decoration-solid"
    >
      {anchors}
      {children}
    </a>
  );
}

function buildComponents(
  renderExercise: (exerciseId: string) => ReactNode,
  renderFigure: (figureId: string) => ReactNode,
  renderTerm: (termId: string, children: ReactNode) => ReactNode,
  renderLessonRef: (kind: RefKind, refId: string, children: ReactNode) => ReactNode,
  renderDiagram: (diagramId: string) => ReactNode,
): Components {
  return {
    span: (props) => {
      const attrs = props as Record<string, unknown> & { children?: ReactNode };
      const citation = attrs["data-citation"];
      if (typeof citation === "string") return <Citation citation={citation}>{attrs.children}</Citation>;
      const cell = attrs["data-esquema-cell"];
      if (typeof cell === "string") return <EsquemaCell role={cell as EsquemaCellRole}>{attrs.children}</EsquemaCell>;
      const termId = attrs["data-term-id"];
      // Planted by the glossary annotator; anything else is a span the markdown itself asked for.
      if (typeof termId === "string") return <>{renderTerm(termId, attrs.children)}</>;
      const refId = attrs["data-ref-id"];
      const refKind = attrs["data-ref-kind"];
      if (typeof refId === "string" && (refKind === "module" || refKind === "lesson")) {
        return <>{renderLessonRef(refKind, refId, attrs.children)}</>;
      }
      return <span>{attrs.children}</span>;
    },
    h1: ({ children }) => <h1 className="mt-2 mb-4 text-2xl font-bold max-md:text-[1.625rem] max-md:leading-tight">{children}</h1>,
    h2: ({ id, children }) => <h2 id={id} className="mt-6 mb-3 scroll-mt-6 text-xl font-semibold max-md:text-[1.3125rem] max-md:leading-snug">{children}</h2>,
    h3: ({ id, children }) => <h3 id={id} className="mt-4 mb-2 scroll-mt-6 text-lg font-semibold max-md:text-[1.125rem] max-md:leading-snug">{children}</h3>,
    p: ({ children }) => <p className="my-3 leading-relaxed break-words text-gray-700 max-md:leading-[1.6] dark:text-gray-300">{children}</p>,
    ul: ({ children }) => <ul className="my-3 list-disc space-y-1 pl-6 text-gray-700 max-md:pl-5 dark:text-gray-300">{children}</ul>,
    ol: ({ children }) => <ol className="my-3 list-decimal space-y-1 pl-6 text-gray-700 max-md:pl-5 dark:text-gray-300">{children}</ol>,
    li: ({ children }) => <li className="leading-relaxed break-words max-md:leading-normal">{children}</li>,
    strong: ({ children }) => <strong className="font-semibold text-gray-900 dark:text-gray-100">{children}</strong>,
    code: ({ children }) => (
      <code className="rounded bg-gray-100 px-1 py-0.5 font-mono text-[0.85em] text-gray-800 dark:bg-gray-800 dark:text-gray-200">
        {children}
      </code>
    ),
    pre: ({ children }) => {
      const fence = Children.toArray(children)[0];
      if (!isValidElement<{ className?: string; children?: ReactNode }>(fence)) return <pre>{children}</pre>;
      const info = /language-(\S+)/.exec(fence.props.className ?? "")?.[1];
      return <CodeBlock code={String(fence.props.children ?? "")} info={info} />;
    },
    a: ({ href, children }) => {
      const samePage = href?.startsWith("#") === true;
      return (
        <a
          href={href}
          className="font-medium text-primary hover:underline"
          {...(samePage ? {} : { target: "_blank", rel: "noreferrer" })}
        >
          {children}
        </a>
      );
    },
    table: ({ children }) => <MarkdownTable>{children}</MarkdownTable>,
    thead: ({ children }) => <MarkdownTableHead>{children}</MarkdownTableHead>,
    tbody: ({ children }) => <MarkdownTableBody>{children}</MarkdownTableBody>,
    tr: ({ children }) => <MarkdownTableRow>{children}</MarkdownTableRow>,
    th: ({ align, children }) => <MarkdownTableHeaderCell align={align}>{children}</MarkdownTableHeaderCell>,
    td: (props) => {
      const header = (props as Record<string, unknown>)["data-header"];
      return (
        <MarkdownTableCell align={props.align} header={typeof header === "string" ? header : undefined}>
          {props.children}
        </MarkdownTableCell>
      );
    },
    div: (props) => {
      const attrs = props as Record<string, unknown> & { children?: ReactNode };
      const exerciseId = attrs["data-exercise-id"];
      if (typeof exerciseId === "string") return <>{renderExercise(exerciseId)}</>;
      const figureId = attrs["data-figure-id"];
      if (typeof figureId === "string") return <>{renderFigure(figureId)}</>;
      const diagramId = attrs["data-diagram-id"];
      if (typeof diagramId === "string") return <>{renderDiagram(diagramId)}</>;
      const judgementSource = attrs["data-judgement-source"];
      if (typeof judgementSource === "string") {
        return (
          <Judgement source={judgementSource} reference={String(attrs["data-judgement-ref"] ?? "")}>
            {attrs.children}
          </Judgement>
        );
      }
      const normaTitle = attrs["data-norma-title"];
      if (typeof normaTitle === "string") return <Norma title={normaTitle}>{attrs.children}</Norma>;
      const noteType = attrs["data-note-type"];
      if (typeof noteType === "string") return <Callout tone={noteType}>{attrs.children}</Callout>;
      const esquemaKind = attrs["data-esquema-kind"];
      if (typeof esquemaKind === "string") {
        return (
          <EsquemaBlock
            id={typeof attrs.id === "string" ? attrs.id : undefined}
            kind={esquemaKind as EsquemaKind}
            title={String(attrs["data-esquema-title"] ?? "")}
          >
            {attrs.children}
          </EsquemaBlock>
        );
      }
      const row = attrs["data-esquema-row"];
      if (typeof row === "string") return <EsquemaRow depth={Number(row)}>{attrs.children}</EsquemaRow>;
      return <div>{attrs.children}</div>;
    },
  };
}

/**
 * A lesson's prose.
 *
 * `glossary` and `refs` are the ONE annotator's two mark types, run as a remark plugin over the same
 * mdast the print renderer annotates: the app never detects a term or a lesson reference on its own.
 * The glossary's `marked` set is created per run, which is exactly the web's policy — first
 * occurrence of each term in THIS lesson; references carry no policy and mark every mention.
 */
export function LessonMarkdown({
  markdown,
  renderExercise,
  renderFigure,
  renderTerm = (_id, children) => children,
  renderLessonRef = (_kind, _refId, children) => children,
  renderDiagram = () => null,
  glossary,
  refs,
  citations = [],
}: {
  markdown: string;
  renderExercise: (exerciseId: string) => ReactNode;
  renderFigure: (figureId: string) => ReactNode;
  renderTerm?: (termId: string, children: ReactNode) => ReactNode;
  renderLessonRef?: (kind: RefKind, refId: string, children: ReactNode) => ReactNode;
  /** A lesson's `::diagram{id}` leaf; absent, a diagram prints nothing (the Android bundle's static render). */
  renderDiagram?: (diagramId: string) => ReactNode;
  glossary?: { lessonId: string; terms: TermMatcher[] };
  refs?: { lessonId: string; registry: RefRegistry };
  /** The lesson's citations as the backend found them; marked last, in place, never detected here. */
  citations?: LessonCitation[];
}) {
  const annotate = () => (tree: Root) => {
    if (glossary) annotateLesson(tree, { ...glossary, marked: new Set<string>() });
    if (refs) annotateLessonRefs(tree, refs);
    if (citations.length > 0) annotateCitations(tree, citations);
  };
  return (
    <Markdown
      remarkPlugins={[remarkGfm, remarkHideComments, remarkBlockDirectives, remarkEsquema, remarkOutline, annotate, remarkDirectiveToHast]}
      components={buildComponents(renderExercise, renderFigure, renderTerm, renderLessonRef, renderDiagram)}
    >
      {markdown}
    </Markdown>
  );
}

/**
 * How a resolved reference is drawn, handed down so `Prose` can mark mentions without this module
 * importing a component out of `features/`.
 */
export interface ReferenceRendering {
  registry: RefRegistry;
  render: (target: RefTarget, children: ReactNode) => ReactNode;
}

const ReferenceRenderingContext = createContext<ReferenceRendering | null>(null);

/** Wrap the surfaces whose prose should carry reference marks; absent, prose renders as plain text. */
export const ReferenceRenderingProvider = ReferenceRenderingContext.Provider;

/**
 * Inline prose (an exercise prompt, an option, an explanation) with the same styling but no directives.
 *
 * Reference marks come from the SAME annotator a lesson's body uses, so `m19-l2` in a question is the
 * same affordance as `m19-l2` in the prose above it. Nothing is self-skipped here, unlike a lesson: an
 * exercise is read inside an exam as readily as inside its own lesson, and in an exam there is no page
 * for a mention to be self-referential to — which is also what the bundle ships to the Android app.
 */
export function Prose({ markdown }: { markdown: string }) {
  const references = useContext(ReferenceRenderingContext);
  const annotate = () => (tree: Root) => {
    if (references) annotateLessonRefs(tree, { lessonId: "", registry: references.registry });
  };
  const renderRef = (_kind: RefKind, refId: string, children: ReactNode): ReactNode => {
    const target = references?.registry.resolve(refId);
    return target && references ? references.render(target, children) : children;
  };
  return (
    <Markdown
      remarkPlugins={references ? [remarkGfm, remarkHideComments, annotate] : [remarkGfm, remarkHideComments]}
      components={buildComponents(() => null, () => null, (_id, children) => children, renderRef, () => null)}
    >
      {markdown}
    </Markdown>
  );
}
