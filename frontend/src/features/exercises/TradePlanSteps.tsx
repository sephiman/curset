import { useState } from "react";
import { useTranslation } from "react-i18next";
import type { PriceLevelPayload } from "@/api/exercises";
import { cn } from "@/lib/cn";

/** The labels of a `trade_plan` exercise: `plan_<stop letter>_<target letter>_<go|skip>`. */
export function isTradePlan(choices: string[]): boolean {
  return choices.length > 0 && choices.every((choice) => choice.startsWith("plan_"));
}

const STOPS = ["a", "b", "c"] as const;
const TARGETS = ["d", "e", "f"] as const;

/** The parts of a plan label, or null for anything else. */
export function parsePlan(label: string): { stop: string; target: string; decision: string } | null {
  const [head, stop, target, decision] = label.split("_");
  return head === "plan" && stop && target && decision ? { stop, target, decision } : null;
}

/** The lines to draw for the step reached: the stop candidates first, then the chosen stop and the targets. */
export function planLevels(
  levels: PriceLevelPayload[],
  stop: string | null,
  target: string | null,
): PriceLevelPayload[] {
  const keep = (lvl: PriceLevelPayload): boolean => {
    if (lvl.label === "entry") return true;
    const letter = lvl.label.replace("line_", "");
    if (STOPS.includes(letter as (typeof STOPS)[number])) return stop === null || stop === letter;
    if (TARGETS.includes(letter as (typeof TARGETS)[number])) {
      return stop !== null && (target === null || target === letter);
    }
    return true;
  };
  return levels.filter(keep);
}

/** R from the entry to the reader's own stop and target lines. */
export function planR(levels: PriceLevelPayload[], stop: string, target: string): number | null {
  const price = (label: string) => levels.find((lvl) => lvl.label === label)?.price;
  const entry = price("entry");
  const s = price(`line_${stop}`);
  const t = price(`line_${target}`);
  if (entry == null || s == null || t == null || entry === s) return null;
  return (t - entry) / (entry - s);
}

/** Three steps on one chart — stop, target, take it or not — answered as one plan label. */
export function TradePlanSteps({
  levels,
  initial,
  onChange,
}: {
  levels: PriceLevelPayload[];
  initial: string | null;
  onChange: (label: string | null, shown: PriceLevelPayload[]) => void;
}) {
  const { t, i18n } = useTranslation();
  const start = initial ? parsePlan(initial) : null;
  const [stop, setStop] = useState<string | null>(start?.stop ?? null);
  const [target, setTarget] = useState<string | null>(start?.target ?? null);
  const [decision, setDecision] = useState<string | null>(start?.decision ?? null);

  const update = (s: string | null, tg: string | null, d: string | null) => {
    setStop(s);
    setTarget(tg);
    setDecision(d);
    onChange(s && tg && d ? `plan_${s}_${tg}_${d}` : null, planLevels(levels, s, tg));
  };

  const r = stop && target ? planR(levels, stop, target) : null;
  const rText =
    r == null ? null : new Intl.NumberFormat(i18n.language, { maximumFractionDigits: 1 }).format(r);

  const pill = (active: boolean) =>
    cn(
      "rounded-md border px-3 py-1.5 text-sm transition-colors",
      active
        ? "border-primary bg-indigo-50 dark:bg-indigo-950/40"
        : "border-border hover:border-primary/60 dark:border-gray-700",
    );

  return (
    <div className="space-y-3 text-sm">
      <div>
        <p className="mb-1.5 font-medium">{t("tradePlan.stepStop")}</p>
        <div className="flex flex-wrap gap-2">
          {STOPS.map((letter) => (
            <button
              key={letter}
              type="button"
              className={pill(stop === letter)}
              onClick={() => update(letter, null, null)}
            >
              {t(`chartLabel.line_${letter}`)}
            </button>
          ))}
        </div>
      </div>
      {stop && (
        <div>
          <p className="mb-1.5 font-medium">{t("tradePlan.stepTarget")}</p>
          <div className="flex flex-wrap gap-2">
            {TARGETS.map((letter) => (
              <button
                key={letter}
                type="button"
                className={pill(target === letter)}
                onClick={() => update(stop, letter, null)}
              >
                {t(`chartLabel.line_${letter}`)}
              </button>
            ))}
          </div>
        </div>
      )}
      {stop && target && (
        <div>
          <p className="mb-1.5 font-medium">{t("tradePlan.stepDecide")}</p>
          {rText && <p className="mb-1.5 text-gray-600 dark:text-gray-300">{t("tradePlan.yourR", { r: rText })}</p>}
          <div className="flex flex-wrap gap-2">
            {(["go", "skip"] as const).map((choice) => (
              <button
                key={choice}
                type="button"
                className={pill(decision === choice)}
                onClick={() => update(stop, target, choice)}
              >
                {t(`tradePlan.${choice}`)}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
