<!-- SPDX-License-Identifier: AGPL-3.0-only -->
# Curset

A self-hosted, multi-user, multi-course web platform. Third app in the **SephimanDev** ecosystem, and
its **Python reference app**. It serves several unrelated courses side by side; each user activates the
ones that interest them and switches between them. The first course is **crypto-futures**, an
interactive crypto-futures trading academy from absolute zero to trading with proper risk management.
That course keeps the name **TradeSchool**, which is also the name of the Android app built from it.
The code, the packages and the database keep the original `tradeschool` identifiers.

A course is written in one language or in two (ES + EN); progress is honest information, never a
reward — no streaks, points or badges. Exercises are **generated and graded on the server**, so a solution never reaches the client
before you answer: statistics are trustworthy by construction. (The one deliberate exception is the
printed book's answer key — see [the print endpoint](#the-printed-exercises-and-the-one-endpoint-that-reveals-solutions);
grading stays server-side, so what the statistics measure is unchanged.)

- **License:** AGPL-3.0-only
- **Backend:** Python 3.14 · FastAPI · SQLAlchemy 2 (async) · Alembic · Pydantic v2 · fastapi-users
  (email identity, cookie + database strategy, Argon2, no JWT) · stdlib `smtplib` (optional email
  verification + password reset) · slowapi · NumPy · `decimal.Decimal`
  for every financial formula · pytest + testcontainers (real Postgres)
- **Frontend:** React 19 · TypeScript (strict) · Vite · react-router · TanStack Query · axios · Tailwind ·
  react-i18next · lightweight-charts · react-markdown (+ remark-gfm and a block-only directive
  dialect) · pdfmake
  (whole-course PDF, lazy-loaded on demand)
- **Infrastructure:** Docker Compose, external Postgres 17 on a shared Docker network, multi-stage builds,
  frontend published on `127.0.0.1` only, behind external nginx + Cloudflare.

## Repository layout

```
backend/    FastAPI service (see backend/README.md)
frontend/   React SPA served by nginx, /api proxied to the backend
            (course PDF export lives in frontend/src/lib/pdf/ — see "Printing the course")
content/    one directory per course, content/<slug>/: its course.yaml manifest (course → blocks →
            modules → lessons → exercises) + one content tree per language it declares + figures +
            figure-coupling.yaml (the lesson numbers that are rounded values of a figure's generated
            output) + glossary.yaml (the term list, which refers into the lessons and never coins) +
            its frozen goldens; see content/README.md for the stable-ID convention, the
            worked-numbers-follow-the-figure rule and the doc-comment rule
docs/       the bundle format changelog and its app-side consumption spec, plus what a check
            turned out not to be able to say and what was added instead
docker-compose.yml  .env.example  LICENSE
```

## Local development

Backend (needs a reachable Postgres; tests bring their own via testcontainers):

```bash
cd backend
uv sync
uv run pytest -n auto  # integration tests against a real Postgres, one container per worker
uv run ruff check . && uv run mypy src
uv run uvicorn tradeschool.main:app --reload   # http://localhost:8000
```

Frontend (proxies `/api` → `http://localhost:8000`):

```bash
cd frontend
npm install
npm run dev            # http://localhost:5173
npm run build && npm test
npm run test:e2e       # real-browser layout checks; needs the backend running (starts Vite if needed)
./e2e/ci-local.sh      # the CI e2e job on this machine: fresh backend image + Postgres, then the suite
```

`npm run test:e2e` drives Chromium (Playwright) against `http://localhost:5173` (override with
`E2E_BASE_URL`), starting `npm run dev` unless a dev server already answers there. It signs in once as
`e2e-mobile`, registering that account on the first run. It checks the phone layout at 360, 390 and
430 px (the tab bar, esquema cards, the first question of a 70-question sitting visible without
scrolling) and the desktop layout (header tabs, the lesson index beside a centred column, the sitting's
grid panel, the results' two lists side by side, «Por tema» cards at 360 px), and that no element is
wider than the screen on the five J8 screens and the course page at every phone width and at 768, 1024,
1280 and 1440 px. That check names an element whose box crosses the edge and also text that runs out of a
box which fits (a long formula in a stem). Point it at a local stack only, never at a deploy host.

CI runs the same suite in the `e2e` job, with this commit's backend image and a throwaway Postgres as
job services, inside the Playwright image `mcr.microsoft.com/playwright:v1.64.1-noble`: the layout checks
measure text, and a host's fallback fonts differ (Noto here, DejaVu on a bare runner), so the browser and
its fonts come from the image, and `e2e/fonts.conf` (through `FONTCONFIG_FILE`) sets the text face to
Liberation Sans, with Arial's metrics, since the image's default sans is a CJK face. The image tag follows
`@playwright/test` in the lockfile; a job step fails when they differ. Vite reaches the backend through `API_PROXY_TARGET` (default `http://localhost:8000`).
`e2e/ci-local.sh` builds the backend image from the working tree, starts the same two containers with the
same settings, runs the suite in the same Playwright image (extra arguments go to Playwright) and removes
them; it needs ports 8000 and 5173 free. A plain `npm run test:e2e` uses the host's fonts, so a layout
result can differ from CI's. The backend must run
in dev mode (`DEV_MODE=true`): the phone sitting test pins its draw with a `seed` on the exam start,
which only a dev-mode server accepts.

## Reviewing locally

A throwaway Postgres on `localhost` (no shared network needed), then the two dev servers:

```bash
# 1) a throwaway Postgres on localhost (credentials match the backend defaults)
docker run --rm -d --name tradeschool-dev-db -p 5432:5432 \
  -e POSTGRES_DB=tradeschool -e POSTGRES_USER=tradeschool -e POSTGRES_PASSWORD=change-me postgres:17

# 2) backend on :8000 — DEV_MODE exposes /api/docs and the chart gallery endpoint
cd backend && uv sync
DEV_MODE=true COOKIE_SECURE=false uv run uvicorn tradeschool.main:app --reload --port 8000

# 3) frontend on :5173 (proxies /api → :8000)
cd frontend && npm install && npm run dev
```

Open <http://localhost:5173>, register an account, and review the full course:

- **36 modules across 7 blocks, 49 lessons** (nine modules carry a second lesson, one a third, m36 five), through a
  capstone (m27) that assembles everything into a **complete trading plan** — one worked trade end to
  end (top-down protocol, sizing from the stop, live management, and the **daily stop** that closes a
  losing day), then the journal, the risk tiers that only a journal can earn, validation and the step
  to real money — then the **setups** module that drills it (m36, below), and on into **order flow**
  (block F) and a closing **epilogue** (block G, m35).
  Each lesson is bilingual (ES + EN) with server-generated, server-graded exercises, end to end:
  lesson → attempt → answer → grading with the instantiated solution → progress & statistics.
- **The arc closes: read → size → verify → execute.** Three late modules finish it, each placed where
  its material belongs — and since the one-time 2026-08-10 renumbering (see `content/README.md`) the
  ids read in that same order, while permanent identity lives on each entity's `key`.
  **m23-l2** is multi-timeframe analysis: *a chart has no
  opinion, it has its frame's opinion* — one 4h candle **is** sixteen 15m candles, so a timeframe change
  is aggregation and never new information, levels do not move between frames (only the noise around
  them does), and the hierarchy is a mechanism rather than a rank (a daily level outweighs a 15m one
  because more participants watched it for longer, so more orders rest there). Its figure and both of
  its chart exercises draw **two linked panels of one generated series**, the upper one aggregated out
  of the lower to the cent. **m28** (after m25) is validation: m25's expectancy is a *claim*, and the
  lesson is the trading version of red-first — rules written before you look, bar-by-bar with no
  scrolling back, the arithmetic of why twenty trades cannot tell a system from a coin (a fair coin
  shows 60%+ one time in four), overfitting as the cardinal sin, and an abandonment criterion fixed
  **before** the drawdown that would make you want one. **m21** (after m19) is the market around the
  chart: the **cash-and-carry**, sold as free money and actually a thin-margin business whose short leg
  can be liquidated in a rally its own spot leg is winning — *delta-neutral is not margin-neutral*, m06
  unchanged — and the **calendar** of unlocks, listings, expiries and venue outages, which is m19's
  "conditions, never direction" mould for the third and last time.
- **Setups: entering, placing the stop and exiting** (m36, displayed between m27 and m28 — the one
  module out of numeric order, with the reason in `course.yaml`, because appending it would put it after
  the epilogue and ids are permanent). m27 has one trade; m36 turns it into the setups a trader repeats —
  **break and retest, range edge, sweep and return, continuation after a compression**, long and short,
  each with its entry, stop, target and what kills it — then **how to enter** (market at the trigger's
  close, a limit in the zone, a stop order beyond the break: the same setup paying 3R, 5R or 2R), the
  **R filter** tied to m25's break-even win rate and the cases where there is no trade, and the **stop
  craft**: just beyond the invalidation plus an ATR margin, why a tick under the obvious low is the
  sweep's fill, what does *not* place a stop (money, a percentage, leverage, the liquidation price), and
  trailing by structure plus a time stop. Its two chart exercises are the first whose answer is a
  **line**: the chart ends on the trigger bar, and the learner picks among three lettered lines the stop
  (`stop_choice`) or the target at the next opposing level (`target_choice`); the distractors are drawn
  so the right line is nearest, middle or furthest equally often, and `tests/test_chart_setups.py` holds
  that and the geometry over 300 seeds. A `reward_to_risk` calculation measures R to the target.
  Two more lessons follow: **exits** (m36-l4: the chart and calendar reasons to close before the target,
  what is not a reason and its cost in expectancy, partials as a written rule) and **confluence**
  (m36-l5: independent reasons versus one reason counted twice, an A/B checklist, half risk on a B,
  sized by a `position_size_from_risk` calculation). The module ends on **`trade_plan`**: one chart
  where the learner picks the stop (A/B/C), then the target (D/E/F), sees the R of those lines and
  decides to take or skip the trade with a 2R minimum; the answer is one label
  `plan_<stop>_<target>_<go|skip>`, graded all-or-nothing, so it needs no new exercise type. The
  pattern lessons before it drill the same craft without the m36 words: `spring_stop` and
  `spring_target` in m09, `fib_stop` in m13 and `squeeze_stop` in m16.
- **Order flow and microstructure** (block F, m29–m34): what a candle hides — maker/taker, the
  aggressor, and delta as the number OHLCV throws away; **CVD** (cumulative volume delta) with
  **CVD divergence as absorption made visible** rather than inferred, which is the confirmation m09's
  Wyckoff spring was missing; the **order book** (depth, walls, spoofing vs icebergs, and the
  mechanism behind m17's book thinning before a scheduled release); **premium between venues**
  (regional demand vs transfer friction, and why arbitrage caps a premium rather than erasing it); and
  **footprint charts and volume profile**. Where a credible generated exercise isn't possible — a
  depth ladder and a footprint are an instant snapshot and a distribution-inside-a-bar, not the time
  series this engine builds — the lesson **says so and names the real tools** instead of faking a
  chart, the same honest-frontier stance as m08's candle-pattern dictionary. The block closes with
  **SMC terminology** (m34, below) — the lexicon that renames everything the block just taught.
- **The rest of the classic canon, with its weak spots named** (block C, m15–m16): the two modules that
  close the technical-analysis block. **m15** is diagonal geometry — trendlines, channels, wedges and
  triangles — and it is taught with the honest problem stated in the prose rather than in a footnote:
  no order can rest at a price that moves, so a diagonal is *the weakest instrument in the course*, and
  two competent traders will draw two different ones on the same chart. That does not exclude it; it
  obliges the drawing discipline (two touches propose, the third validates; declare wicks or bodies and
  keep it), and it obliges reading a break with m08-l1's body-close and m14's participation, which
  matter **more** here than at a horizontal level. On the wedge's textbook directional bias, the lesson
  splits the sentence: the exhaustion half has a mechanism, the "therefore it breaks down" half is
  statistics without one. **m16** takes m08-l2's compression candle up to a market regime — volatility
  clustering, Bollinger (how far the closes scatter) against Keltner (how far a bar travels), and the
  squeeze between them, with the squeeze-momentum oscillator presented as *a repackaging of the two
  envelopes above it* rather than as a signal. It also carries a **mandatory disambiguation**: the
  volatility squeeze here and m19-l2's liquidity squeeze are unrelated mechanisms sharing a word, and
  the glossary entry for `squeeze` is a homonym with numbered senses because of it.
- **SMC terminology, mapped onto mechanics** (m34, block F's closing module — a block of its own until
  the 2026-08-10 merge, which is where the block-g letter now free for the epilogue came from; its
  whole thesis is mapping SMC vocabulary onto the mechanics block F just taught, so it reads as F's
  coda): learners arrive from fintwit knowing *order block*, *FVG*, *BOS*, *liquidity grab*,
  *premium/discount* — vocabulary the course never named though
  it already taught most of the substance. This closing module does for that lexicon what m08-l2's candle
  dictionary does for named candle patterns: each term is mapped onto a mechanic plus a location, never
  as a standalone signal. An **order block** is the last opposing candles an impulse set off from — m08-l1's zone of
  resting orders and m09's absorbing buyer, renamed — and it only exists once a close has broken structure, which
  is the step that makes the difference between a zone and an ordinary pullback. An **FVG** is a span
  crossed inside one candle, which is m08-l2's *liquidity void* taught as a zone rather than only as a
  warning. **BOS** is the twin m08-l1 never named (the break that *continues* the sequence of highs and
  lows, against the CHoCH that ends it), and m08-l1 now names it too. **Premium/discount** is a range
  midline and is deflated to exactly that. The **honest boundary is load-bearing**: no engineered-intent
  narratives, because "smart money did this" is contradicted by no observation and so predicts nothing;
  no zones fitted in hindsight; no retracement numerology past what m13 already allows. The stance is
  that the terminology is worth reading because the crowd speaks it, not because it predicts — the same
  focal-point logic m13 and m10-l1 use, with the same expiry date.
- **The coda: an epilogue that hands back the pen** (m35, *After this book* — block G, the one block
  in the course that holds a single module on purpose, because an epilogue is an island by nature).
  Four movements. An **honest inventory** of what the reader now has, up to the most valuable
  possession of the lot — telling a claim with a mechanism from one without — beside the equally
  honest limit that **no page gave them experience**, only the criteria to accumulate it without
  ruining themselves. **The default path, which is to deepen here**: screen time, m27's journal
  growing the sample m28 demands, re-reading (which is what un-completing a lesson is for), and the
  structural warning that protects everything before it — the temptation after a course is *more
  tactics*, and more tactics over the same sample is m28's overfitting in human form. **The two
  ladders that exist and are not this one**: the quantitative one (modelled transaction costs,
  fractional sizing, measured microstructure, statistical arbitrage, walk-forward validation, regime
  classification — each one line, each glossed, each the industrialized form of something this book
  taught by eye) closed with the honesty that it is *another profession, not level two of this one*,
  and the other-instruments one (options, the natural neighbour m21-l2 already named, with the same
  frontier sentence still standing). And **what the reader will be swimming against**: signals, VIP
  channels, the course that *does* promise — read with the tool the book gave them, *ask for the
  mechanism*, plus the one mechanism always readable even when the strategy's is hidden, namely the
  incentive of whoever is selling it. It carries **no exercises and no figures**, declared in its own
  prose and in the manifest rather than left to be noticed (everything else is examined because
  everything else can be checked), and its cross-references act as a farewell index. The last
  sentence quotes m26 back at the reader: *may the only closing bell you get remain the one you build
  yourself*.
- **The conditions, not only the chart:** open interest read with price, funding as positioning, and
  the **basis** (perp vs spot) as a leverage-mania thermometer whose violent dislocations mark
  squeeze exhaustion; liquidity maps; the **session map inside the 24/7 clock** (where liquidity
  actually is, the weekend range and the Monday sweep that takes it); and a head-on demonstration
  that **leverage is not risk** — the same trade at 5× and 20× carries identical size and identical
  monetary risk, differing only in collateral posted and in where liquidation sits relative to the
  stop, which is the one criterion for choosing it.
- **Conventions are named as conventions:** the periods everyone quotes — 9/21 intraday, 20/50 for
  swing, 50/200 on the daily, which is where the golden and death crosses got their names — are
  taught in m10-l1 as exactly that, with the mechanism m13 gives Fibonacci levels: enough people
  watch the same line that resting orders pile up around it, so it works while it is crowded rather
  than because the number is right. What the parameters change is the **horizon a signal talks
  about**, never how it is read — the three EMA reads (order, slope, price relative to the pair)
  are self-similar across timeframes, which is why m23's style ↔ timeframe choice picks the periods
  as a side effect.
- **Exercise variety:** quizzes in five sub-kinds (single-choice, true/false, multi-select, ordering,
  matching), mixed inside every bank rather than bolted on — **867 hand-written variants across 99
  quiz banks** (3–11 per bank, ~46% of them non-single-choice), so repeating a concept keeps asking a
  different question about it rather than the same one mirrored;
  multiple-choice **calculations** whose distractors are instantiated common mistakes
  (`Decimal` end to end); and **chart-reading** exercises — divergences plus fakeouts, Wyckoff,
  moving averages, oscillator readings, **MACD crossovers** (signal-line vs zero-line vs whipsaw in a
  range), Fibonacci, volume, open interest, **CVD divergence** (price makes a new extreme; does the
  aggression underneath refuse to follow it, or make its own with it?), **candle reactions**
  (rejection/engulfing/indecision, where location is 90% of the signal), and the two **zone** reads of the
  SMC terminology — did the return hold the order block, fail it, or was there no zone because
  nothing broke structure; and is an imbalance still open, already filled, or absent because the
  candles overlap. Every detection chart is
  guarded by a statistical anti-leak
  test (the last candles cannot predict the answer); every classification chart is guarded by the
  credibility test (the final candles are ambient noise, never a synthetic spike) plus a
  structure-matches-label test asserting the on-screen geometry really encodes the answer.
- **Generated numbers are printed for the reader, and rates are printed as rates:** authored text has
  always been written per locale, but numbers a generator *substitutes* — a calculation prompt's
  parameters, its option labels, its worked solution — used to emit raw Python into both books, so an
  ES page could carry `70000 USDT` and `0.0005` inside Spanish prose. One formatter
  (`content/numbers.py`) now serves the app, the PDF and the answer key alike; nothing formats a number
  in TypeScript, and the frontend's only counterpart is a *parser*, so the inline calculator can tell
  which option `70.000` is. Rates go one step further: they are **held as a fraction** (what the
  arithmetic multiplies by) and **stated as a percentage** (what an exchange actually shows you), with
  the worked solution converting `0.05% = 0.0005` back exactly once — which is itself the skill.
  Declared on the formula rather than in the content, so a prompt cannot drift from its own units.
  The prose hung off those numbers is localized too — the unit on a result, the verdict in
  parentheses, the closing sentence about what the figure does *not* tell you — so an ES worked
  solution no longer ends on `= 0,6 units`; only the formula skeleton's identifiers stay English.
  `tests/test_exercise_numbers.py` holds all of it: no generated string carries the other locale's
  number form, no worked-solution prose reaches an ES reader in English, and the key always quotes a
  label the option list shows.
- **The answer's *shape* never reveals it:** a longer, more carefully-hedged option is the oldest tell in
  multiple choice, and writing distractors as throwaways is what creates it. So each distractor names a
  concrete but *wrong* mechanism — ideally a misconception the course explicitly warns about — and the
  nuance that used to pad the correct option lives in the explanation, where it teaches instead of
  leaking. `tests/test_quiz_answer_bias.py` holds the whole suite to that, per locale and in aggregate
  rather than per question: for each variant it enumerates every way the same number of options could
  have been the answer, giving the exact mean and variance of "the answer is the longest option" and of
  "the answer's length advantage", then combines them into a z-score that must land inside ±3σ. Because
  the null conditions on each variant's own length multiset, it measures *which* option was made long
  and can never be satisfied by writing shorter answers. The same aggregate treatment guards the two
  position tells — the slot the answer is authored into, and the slot the generator deals it to — plus
  the true/false balance, matching pairs and ordering steps.
- **Drawn levels are corroborated, not decorative:** on a chart whose question is "did this level
  break?", a horizontal line is the thing being measured, so it may not sit where price never went. An
  injector plants a level together with a `LevelGuard` — the bars that must *test* the line and the
  spans where it may not be breached — and one shared step applies it to exercises and lesson figures
  alike, so the two can never disagree about what a level means. Statistical tests over hundreds of
  seeds lock the invariants: the drawn price is the planted level exactly, every level is touched
  before the decision, the decision engages it, a level is breached only where its own guard allows
  (wicks included), and no unlabeled or duplicate line renders alongside. A **`plan`** line — an entry,
  a stop, a target, a stop-limit's trigger and limit — is the one kind those rules do *not* apply to,
  because a stop the price action reached is a stop that got hit; each is pinned instead to a specific
  feature of the planted geometry (the entry *is* the entry bar's close, the target *is* the prior high,
  the stop sits under a rejection wick nothing else trades below).
- **Markers are held to the same standard:** a label reading "HH" on a bar that is not the higher high
  teaches the wrong reading off a chart that looks fine, so every annotation is checked against the
  geometry it names — the marked bar is the extreme of its own swing, a CHoCH is *the first* lower low,
  the sweep marker is the only bar that traded below the level, an "order unfilled" marker sits on a bar
  the limit never reached.
- **Zones are drawn as zones, and withheld from the question:** an order block and an imbalance are
  bands, not lines, so they render as a shaded **`Band`** — a filled region between two planted prices,
  in the same high-contrast neutral the `plan` lines use, because an order block can be demand or supply
  and a coloured band would assert a direction the lesson refuses. A band is **ground truth**: the
  exercise asks the learner to *find* the zone, so shading it on the question would be the answer, and it
  reaches the client only through grading (revealed on the same chart, once answered) and through lesson
  figures. That inversion is asserted structurally over every registered injector, not remembered. And
  unlike a level, a band's contract is **asserted, never enforced** — widening a wick to make an
  imbalance "tested" would destroy the untraded span the band exists to point at — so each kind's claim
  is pinned over 300 seeds per label: the zone precedes the break it is the origin of, the return really
  trades into it, which *side* price ends on carries the label while the *distance* does not, and every
  chart carries at most one imbalance, matching the three-candle detector exactly.
- **Two frames of one series, aggregated to the cent:** m23-l2's chart exercises and its figure carry a
  second candle panel — the same generated stretch at a coarser resolution — because "is this run a
  pullback on the frame above it?" cannot be asked of one chart. The coarser panel is never generated
  separately: it is `aggregate`d out of the published lower one (first open, last close, extreme high,
  extreme low, summed volume), which is the lesson's own claim that a timeframe change is aggregation
  and not new information. `tests/test_chart_timeframes.py` re-derives every upper bar from its four
  lower ones **to the cent**, and then, red-first, corrupts each field in turn and requires the checker
  to catch it. The panel rides the ordinary `pattern_chart` pipeline as one more conditional payload
  key (the `oi`/`cvd`/`diagonals` precedent) and the PDF stacks the pair into a single captured image,
  so the printed exercise ↔ answer-key bijection is untouched. Two anti-leak details are load-bearing:
  both panels render at the *same height* (a smaller "context" panel would answer "which contains the
  other?" by layout), and the aggregation ratio never reaches the client (it would answer it in JSON).
- **Lesson figures:** lessons embed didactic charts via a `::figure{id}` directive — server-generated
  from a frozen seed (so each illustration is stable), reusing the exact chart renderer students see,
  with the pattern annotated and its resolution shown. Multi-panel and mobile-responsive; served by
  `GET /api/figures/{id}` (auth + locale-aware, cached). 34 figures across the course, including the
  labelled HH/HL sequence and the swing that breaks it (m08), a liquidity sweep read as a stop cluster being
  taken (m19) and as a liquidation wick (m06), a stop-limit that gaps past its own limit and never fills
  (m24), and one complete trade with its level, entry, stop and target drawn (m27). Every reference is
  checked to resolve in both languages, and no spec may sit unembedded.
- **Lesson diagrams:** a lesson may hold `:::diagram{kind="…" caption="…"}` blocks (sequence, state, flow,
  structure, timeline), written as text in the lesson file (contract in
  `docs/backend-verification/s1/contracts.md`). The backend validates and draws each one as SVG when the course
  loads (no client library); the lesson page shows it in its own horizontally scrolling box, themed from CSS
  variables, and the PDF embeds it as vector graphics. An invalid block stops the load naming lesson and block;
  `tech_course.check_diagrams` runs in `close_round.sh`.
- **Exams** (`/exams`): each course declares its own exams as **presets** in `course.yaml` (see
  `content/README.md`): parts, question count, source (or several sources with a count each, shuffled
  into one part or, with `order: by-source`, kept in declared order and shuffled within each, or single official exercises), draw mode, time limit, penalty, blank rule, score range and pass minimum, reserve
  questions, and "choose one case of N" (or random case pairs from R4 cases). The Exams tab lists them with title,
  description, parts, question count, time, and a **«Descargar PDF»** export. age-administrativo-c1 provides **«Simulacro oficial»** (70 questions drawn 40 from m01–m05 + 30 from m06 plus 5 reserve; Part 2 choosing 1 of 2 cases from an offered R4 pair, 20 questions + 5 reserve; 100 minutes shared clock; `pause: never`; tema labels hidden during the sitting; option letters A–D; CPS transformation formula; auto-submit at 100 minutes), standalone **«Parte 1»** and **«Parte 2»** (50 min each), and the **«Exámenes oficiales»** practice set (10 presets covering 2020–2025 convocatorias, with 1,187 questions, keys from definitive sheets, `shuffle: false`, official notes, and excluded questions accounted for). crypto-futures keeps the two it always had — **global** (one question
  per module with a bank, so the epilogue is skipped) and **per-block** (offered only for blocks that have
  one) — byte for byte (`backend/tests/goldens/crypto-exam-results.json`). One attempt per question, free
  navigation, **no feedback until submission**; a timed preset runs on the server's clock and hands the
  sitting in when it runs out. A scored preset shows the raw score (right − penalty × wrong) and the
  transformed score (the CPS formula) per part and in total, and nothing about cut-offs; an unscored one
  shows the share right per block and module (no pass/fail). The results page adds **«Por tema»**: every
  lesson with questions in the sitting, grouped by module, blanks apart, sortable, with the two short lists
  of where you shine and what to prepare — ranked only on lessons with three questions or more, by module
  when fewer than three lessons qualify, and omitted when nothing does. Each question links back to its
  lesson, at the paragraph that cites its article. Sessions store the preset id, version and rules they
  were taken under, and their seeds, so old reviews reproduce exactly. **Exam attempts are a separate
  lane** — they never touch practice statistics or course mastery. Sampling, seeds and grading are
  server-side; no solution reaches the client mid-session.
- **Progress** (`/stats`) informs and routes; it never rewards. Three rules keep it honest when there
  is barely any data yet. **Below ten observations a rate is a fraction, not a percentage** — "2/3 at
  first attempt", never "67%" — because one data point below ten moves a percentage by more than ten
  points, so the digits would claim a resolution the sample cannot support; counts over a known total
  (lessons marked, exercises passed) are censuses and stay as they are. And **"your costliest
  sections" refuses to rank a module until you have answered at least three of its distinct
  exercises** (or all of them, in the three modules that carry only two): fourteen attempts at one
  exercise are still one exercise. Below that the panel is empty and says why — an empty panel that
  admits it beats a confident ranking built on one data point. The third rule applies the same
  standard to the cohort: **"where everyone struggles" publishes a row only once three distinct
  learners have attempted it**, because below that the panel is not aggregate at all — at two
  learners you subtract yourself and are reading one identifiable classmate's results — and the
  headcount it prints counts *people*, kept apart from the first-attempt observations the rate is
  computed over (one learner answering four exercises is four observations and one person).
  The same **«Por tema»** table as an exam's results sits at the bottom, cumulative over every practice
  attempt and every submitted exam of the course, with the same three-question rule for its lists; it
  replaces nothing above it. A case's questions count as exercises of the lesson each one names.
  Every rate carries its own denominator, because two of them are counted over different populations:
  **accuracy is over answered attempts, first-attempt accuracy is over distinct exercises**, which is
  how "1 wrong · 100% first attempt" used to be printed as one self-contradicting line.
  Each failure links straight to the exercise that produced it — `/lessons/{lesson}#ex-{exercise}`,
  the exercise inside its lesson, outlined on arrival. It is the ordinary practice player, so a
  re-attempt started there is an ordinary practice attempt; **exam failures can never appear**, since
  the whole page is computed from practice attempts only. Modules with nothing in them collapse into
  one expandable "N modules not started" row, and each fraction carries a small neutral bar (no
  colour semantics — a half-finished module is a fact, not a grade).
  The reading counter measures the **"mark lesson as read" button and nothing else** — it is named
  that way ("lessons marked as read"), and the lesson footer says so. There is no implicit
  read-tracking: no scroll heuristics, no dwell time.
- **Reading-time estimates** appear on the course header, every block header, every module card, the
  module page — its own remaining total, plus **each lesson's own estimate on its row**, which is the
  number you need when choosing which of a two-lesson module to open — and the lesson page, appended to
  the existing meta line (`0/2 lecciones · 0/6 ejercicios ·
  ~25 min`). Every one of them is **time remaining** — total minus the lessons you have marked read — so
  a finished module, block or course shows **no figure at all** rather than "~0 min"; a lesson page is
  atomic and always shows its own full estimate. The estimate is computed **per lesson, per language**,
  at registry load: prose words at `READING_WPM` (200) plus `FIGURE_SECONDS` (30) per embedded
  `::figure`, counting callout text as prose and ignoring directives, markup and fenced code. Exercises
  and exams contribute nothing. Both constants are a **starting calibration** meant to be tuned against
  real reading, which is why they are named constants in one module
  (`backend/src/tradeschool/content/reading.py`) and why the estimate is a derived metric that is
  **absent from the course export**. ES and EN differ for the same lesson because the prose differs.
  The API serves **seconds per lesson** and nothing else — every module/block/course figure is a sum of
  those seconds, rounded once at display time (`frontend/src/features/course/readingTime.ts`), so no
  aggregate is ever built from already-rounded minutes and the levels nest exactly. Past an hour the
  same figure is said as **hours and minutes** (`~5 h 20 min`), with an exact hour dropping the minutes
  part (`~1 h`, never `~1 h 0 min`) — one format in both languages, and still only that one rounding:
  the hours are a *split* of the rounded total (`floor` + `%`), not a rounding of their own.
- Toggle **ES ↔ EN** (progress is unchanged) and **light/dark**; check mobile widths.
- The header **wordmark is the way back to `/course`** from any depth — an ordinary client-side link
  (keyboard-focusable, Enter-activated, focus ring in both themes), with no `replace` of its own so
  that Back still returns to the lesson you left, while a click on the course page itself replaces
  rather than stacking a second entry. `HOME_PATH` in `frontend/src/components/layout/nav.ts` is the
  one definition of where home is — the wordmark, the first nav item and `App.tsx`'s redirects all
  read it. The wordmark above the **login/register** card is deliberately *not* a link: there is
  nowhere for it to go that `RequireAuth` would not bounce straight back to `/login`.
- The **chart-credibility gallery** at <http://localhost:5173/dev/charts> renders grids of the
  generated charts with their ground-truth labels — the exact renderer students see. The exercise-id
  box accepts any chart exercise, e.g. `m12-ex-1` (divergences), `m08-ex-1` (fakeouts),
  `m09-ex-1` (Wyckoff), `m10-ex-1` (moving averages), `m11-ex-1` (RSI), `m11-ex-5` (MACD crossovers),
  `m13-ex-1` (Fibonacci), `m14-ex-1` (volume), `m19-ex-1` (open interest), `m30-ex-1` (CVD
  divergence), `m34-ex-1` (order blocks) and `m34-ex-2` (imbalances) — the last two draw their
  ground-truth **zone**, which the exercise itself withholds; CSV export per seed on each
  card.

## API URLs are course-scoped

Everything whose data belongs to a course hangs off the course:

```
/api/courses/{course}                      the course tree
/api/courses/{course}/export               whole-course theory (see below)
/api/courses/{course}/print/exercises      the printed exercises + answer key
/api/courses/{course}/glossary             the glossary
/api/courses/{course}/exam-history         official-exam questions per tema (courses with an exam-history.yaml; 404 elsewhere)
/api/courses/{course}/lessons/{id}         …/complete (POST marks, DELETE unmarks), /modules/{id}, /figures/{id}
/api/courses/{course}/exams                …/open, /{exam_id}, /{exam_id}/submit, …
/api/courses/{course}/attempts             …/{attempt_id}, /exercises/{id}/attempts
/api/courses/{course}/attempts/{id}/report "Report this question" (see Courses, languages and reports)
/api/courses/{course}/lessons/{id}/practice A lesson's practice round (courses with `lesson_practice`)
/api/courses/{course}/practice/psicotecnicos A «Psicotécnicos» round: generated exercise ids, one type or all in the course's weights
/api/courses/{course}/modules/{id}/practice A module's practice round (courses whose `practice_presets` list `module`)
/api/courses/{course}/practice/review      The mixed review: the `spaced` scheduler's pick across the course
/api/courses/{course}/practice/code-reading Code-reading questions only (a `snippet`, `code_reading: true`, or a family where one is; preset `code-reading`)
/api/courses/{course}/stats/me             …/stats/global (anonymous aggregate, within the course)
```

`{course}` is a permanent slug — `crypto-futures` for the crypto course. It is the course's
directory under `content/`, chosen once and never renamed. An unknown slug, or a `draft` course,
is a clean `404 COURSE_NOT_FOUND`. The slug is resolved *before* the resource is looked up, so a
wrong course plus a wrong lesson reports the course miss.

Every content endpoint takes `?lang=` as the course's **reading language**. Without it, the server
uses the user's choice for that course, then the account language if the course has it, then the
course's first language. A language the course does not declare is
`404 LANGUAGE_NOT_AVAILABLE` with `"available": ["es"]` in the body: never the other language's
content, never an empty response.

Global endpoints:

```
/api/auth/*                 the account
/api/courses                the catalogue of published courses (public: sign-up lists it)
/api/me/courses             GET/PUT: active courses, the selected course, reading language per course
/api/health, /api/version
```

The unscoped aliases (`/api/course`, `/api/glossary`, `/api/lessons/{id}`, …) were removed when the
second course arrived, because an unscoped URL no longer has an unambiguous answer.
`frontend/src/api/urls.test.ts` checks that every course-owned call is built by `courseUrl()`.

### Page URLs carry the course too

The SPA mirrors the API, so the address bar always says which course you are in:

```
/courses/{course}                    the course page
/courses/{course}/lessons/{id}       …/modules/{id}, /glossary, /exam-history[/{examId}/{lessonId}], /stats
/courses/{course}/exams              …/{examId}, /{examId}/review
```

`/courses/:course/*` is one route (`features/courses/CourseRoute.tsx`). It checks the slug against
the catalogue and the user's active courses, selects the course, and gives every page below it the
course and its reading language through `useCourse()`. An unknown or inactive slug shows the "no
course" page with a notice; an inactive one also gets a button to activate it.

The course-less addresses `/`, `/course`, `/glossary`, `/stats`, `/exams/…` and pre-scoping bookmarks
(`/lessons/{id}`, `/modules/{id}`) go to the same page under the **selected** course, query string
and fragment kept. With no active course they show that tab's "no course" page.
`App.routes.test.tsx` covers both cases. nginx needs no change: `try_files $uri /index.html` already
serves any depth.

A bookmark from before the one-time 2026-08-10 renumbering (see `content/README.md`) does *not*
redirect: the permutation reused sixteen ids outright, and append-only growth has since re-issued the
four it vacated (`m31`–`m34` now hold the order book, the venue premium, footprint and SMC
terminology), so every old id names a live page and the URL cannot say which era it was bookmarked in. A
display id always resolves to its current holder. Per-id redirects were removed for that reason and
must not come back: the route is a static segment, so it would shadow the live module.

## Which build am I running?

A local `--build` builds from the **working tree**, not from a commit, and a pulled image comes from
whatever CI last published, so "is this container running my changes?" is a real question. One unauthenticated curl answers it:

```
curl -s localhost:8092/api/version
{"commit":"9a72932-dirty","builtAt":"2026-08-08T19:47:32Z","routes":31}
```

`commit` and `builtAt` are baked in as build args; `routes` is the registered API path count, a cheap
tell that the image carries the endpoints you expect. Stamp them by exporting the two variables:

```fish
env GIT_COMMIT=(git rev-parse --short HEAD)(git diff --quiet; or echo -dirty) \
    BUILD_TIME=(date -u +%Y-%m-%dT%H:%M:%SZ) \
    docker compose up -d --build
```

Both default to `unknown` in a bare `docker compose up --build`, which is itself the answer: an image
that cannot say what it was built from was not built by the command above. CI images stamp the full
commit SHA and the build time.

A 404 on an endpoint you just added is usually one of two things — a stale image, which `/api/version`
now settles, or the path itself. Course-owned endpoints live under `/api/courses/{course}/…`; see
"API URLs are course-scoped" above.

## Exporting the course theory

A logged-in user can pull the entire course as one JSON document — every block → module → lesson
with its prose (exercise directives stripped, theory only), **in both languages by default**. The course
is authored in ES + EN and every content change touches both, so an archive of one of them is half an
archive; `lang` is how you ask for less.

```
GET /api/courses/{course}/export                  # both languages (the default) — see the shape below
GET /api/courses/{course}/export?lang=all         # the same document, asked for explicitly
GET /api/courses/{course}/export?lang=es          # one language (en|es), as plain strings
GET /api/courses/{course}/export?download=true    # attachment (curset-<course>-all.json, or -es/-en)
```

The two shapes are discriminated by their top-level key, so a consumer never has to guess:

```jsonc
// no lang / lang=all  ->  every localized field is paired
{"locales": ["en", "es"],
 "blocks": [{"id": "block-f", "title": {"en": "Order flow and microstructure", "es": "Flujo de órdenes y microestructura"},
   "modules": [{"id": "m34", "title": {…}, "summary": {…},
     "lessons": [{"id": "m34-l1", "title": {…}, "summary": {…}, "markdown": {"en": "# SMC terminology…", "es": "# La terminología…"}}]}]}]}

// lang=es  ->  plain strings, one language
{"locale": "es", "blocks": [{"id": "block-f", "title": "Flujo de órdenes y microestructura", "modules": [{…}]}]}
```

Both shapes come from one walk of the manifest, so they can never carry different modules. Note that
`::figure{id=…}` markers are **kept** in the exported prose (only `::exercise` directives are stripped),
so you can see where each generated chart belongs.

Both shapes also carry a `glossary` — a flat list under `lang=…`, and `{"en": […], "es": […]}` in the
bilingual document, matching how the localized fields pair.

A lesson's `summary` is two or three sentences of what it teaches, authored per locale against that
locale's own prose rather than translated from the other. It is bound by the same **never-coins** rule
as the glossary, one level down: a summary may not use a glossary term its own lesson's prose never
uses, and content load fails naming the lesson if one does.

### Exam history («Qué cae más»)

```
GET /api/courses/{course}/exam-history
GET /api/courses/{course}/exam-history/{exam_id}/{lesson_id}   # the questions behind one cell
```

A course that ships `content/<slug>/exam-history.yaml` gets a page with the questions of each official
exam per tema, reached from the course page (`examHistory: true` in the course meta). aeat-agentes-hacienda,
age-administrativo-c1 and age-auxiliar-c2 have one; each is generated from the course's official-exams
ledger by `backend/scripts/build_exam_history.py` (one entry per course in `COURSES`) — re-run it when a
ledger changes; a test fails when a file and its ledger disagree. The loader refuses counts that do not
add up to each exam's size. The total column adds the exams marked `counted` (the older, «programa
anterior» ones are shown and not added); the questions outside the programme are reported apart, and
C2's psicotécnicos are one row without a lesson. The file carries its own subtitle and note.

Each non-zero cell opens the questions that exam asked on that tema, read from the course's official
exercise (each listed question names its variant); the key stays hidden until the reader asks. Questions the ledger marks
`anulada` or `norma modificada` are not in the exercise, so the cell says how many are missing and
why. Loading the course fails if a question the file lists as shown has no counterpart in the exercise.

Decisions and known limits: `docs/aeat-exam-history-decisions.md`.

### The glossary

```
GET /api/courses/{course}/glossary            # alphabetical in your account's locale
GET /api/courses/{course}/glossary?lang=es    # …or the locale you name (en|es)
```

The glossary **refers, it does not teach**: every entry is one or two sentences distilled from the
lesson that teaches the term, plus the pointer back to it. It is authored in `content/glossary.yaml`
and validated at startup — origins must be real lesson **keys** (served as display ids), glossary ids
share the one permanent id namespace,
and **no term may enter the glossary that does not appear in that locale's prose** (the glossary never
coins). Three entry shapes:

```jsonc
{"id": "g-funding", "term": "funding", "origin": "m04-l1", "originTitle": "Futuros perpetuos",
 "definition": "Un pago periódico entre largos y cortos…"}

// a homonym: one entry, numbered senses, each with its own origin
{"id": "g-premium", "term": "prima",
 "senses": [{"origin": "m19-l1", "definition": "…"}, {"origin": "m32-l1", "definition": "…"}]}

// an alias: a second name the course uses, deferring to the canonical entry
{"id": "g-choch", "term": "CHoCH", "origin": "m34-l1",
 "aliasOf": {"id": "g-change-of-character", "term": "cambio de carácter"}}
```

Ordering is alphabetical **per locale**, accent-insensitive, and the two locales deliberately sort
differently — an entry is looked up by the word the reader actually met, and roughly a third of the ES
terms are English pass-throughs (`funding`, `spot`, `spring`, `order block`).

#### The prose points into the glossary

Term occurrences in lesson prose become links: a hover tooltip (tap-and-dismiss popover on touch) in
the app, an internal jump to the glossary entry in the PDF. **One annotator decides both** —
`frontend/src/lib/glossary/annotate.ts`, run over the mdast each renderer already parses, so what the
book links and what the screen marks cannot drift. Neither surface detects terms on its own, and
`surfaces.test.tsx` renders real lessons down both pipelines and compares them term for term.

Detection is word-boundary anchored (the EMA-inside-`sistema` trap), tolerant of the ~100-column hard
wrap — a multi-word term split across two lines still matches, the same trap the never-coins guard
has — and blind to headings, code, link text and figure directives. It never stems: an entry lists
its own `match` variants where the derived plural is wrong. *Which* occurrences get marked is one
rule with two lifetimes:

| | which occurrence | what the reader gets |
|---|---|---|
| **App** | first per **lesson** | the term is a tooltip once per lesson, wherever it appears |
| **PDF** | first in the **book** | the term is linked at most once in ~200 pages |

A term is never linked in the lesson it points back at — a link to an entry that points back at the
page you are reading is a loop. That occurrence still **spends** the term's one slot in the book, so
a term the course first uses inside its own lesson gets no PDF link at all while remaining a tooltip
everywhere else in the app. Today that is 111 of 178 terms in EN and 119 in ES: the book carries 67
term links (EN) / 57 (ES) against 661 / 579 tooltips.

Every decision is recorded in `content/glossary-links.<locale>.txt`, a **frozen golden** that a
content change diffs loudly instead of moving links in silence — that diff is where a false positive
gets caught before a reader meets it, and there were plenty ("base de datos", "a lo largo de", "Wall
Street", "the summed footprints"). See `content/README.md` for the per-entry keys and how to
regenerate it.

#### The prose points across the course

Lesson prose also names other lessons by id — "una costura limpia con m22, la gestión del riesgo" —
and every `mXX` / `mXX-lN` mention becomes a link too: in the app a discreet dotted link that
navigates, titled on mouse hover / keyboard focus through the same one-panel popover the glossary
uses ("M22 · Gestión del riesgo"; on touch the tap simply navigates, and the title is the first thing
on the page that opens); in the PDF an internal jump to the module or lesson heading, in the same
quiet dotted cross-reference dress as a term link, with the printed text exactly as authored. The
first mention of another module in a lesson carries its short topic in the prose itself — that
apposition is what backs the reference on paper, where there is nothing to hover.

It is the same **one annotator** grown a second mark type — same walk, same word-boundary rules
(`fig-m11-…` and `m08-ex-6` are not mentions of m11 or m08), same structural blindness to headings
and code — and `lib/refs/registry.ts` is the ONE place a mention resolves to a target: a lesson
mention to that lesson, a module mention to the module page, or straight to its only lesson when the
module has just one (the same rule the lesson page's back link already follows). Every mention links
on every surface — a reference is navigation, not vocabulary, so there is no first-occurrence policy —
except a mention of the very page it sits on, which stays plain text. The registry is built from
whatever course structure each surface already holds, all of it rendered from the id↔key registry at
the API boundary, so a future display renumbering reaches every link by rebuilding, never by editing
a resolver.

The record is `content/lesson-refs.<locale>.txt`, a frozen golden under the same discipline, with
both axes in permanent **key** space; its suite also asserts **zero dangling references** — every
id-shaped mention in every lesson must name a module or lesson that exists, in both locales,
mention for mention — which is a prose-integrity guard the course never had before.

Beside it, `src/lib/refs/listShape.test.ts` guards list structure. ES and EN must have the same number
of list items, nested items and numbered items in every lesson, and no `2.`, `-` or `*` may sit in the
middle of a sentence. A re-wrap that pulls a marker off the start of its line turns the item into
literal text in the previous paragraph, and the bundle's text checks cannot see it, because the bundle
and the rendered page carry the same damage.

Auth (session cookie) is required, like the rest of the content API. The registry is built **once at
startup**, so newly authored content needs a backend restart before it appears in an export.

### The printed exercises, and the one endpoint that reveals solutions

```
GET /api/courses/{course}/print/exercises?lang=es   # one frozen instance per exercise, WITH its answer
```

This is what the PDF's exercises and its answer key are made of, and it is the **only** endpoint that
hands a solution to a client without a learner having answered first. That is what an answer key *is* —
the solutions, in the reader's hands, printed at the back of the book — so the trade-off is stated here
rather than hidden: **grading is untouched and still server-side**, an attempt still reveals nothing
before it is answered, and the statistics are computed from graded attempts exactly as before. A reader
who wants the answers can read them here, as they can turn to the back of any textbook.

Three properties make it a *book* rather than a dump:

* **A fixed seed per exercise.** Each instance is generated at `print_seed(exercise key)` — blake2b of
  the exercise's permanent `key` (its id at creation; for anything renumbered on 2026-08-10, its OLD
  id), deliberately not `hash()`, which is salted per process and would print a different book after
  every restart. Two exports of the same content version are identical, and a display renumbering
  cannot silently reprint the book.
* **One instance, one pass.** `generate()` is called once; the answer is read from `grade()` on the same
  `(config, seed)` and then **re-graded as a submitted answer, which must come back correct** before it
  is published. Every number the answer quotes is read out of the payload being published — a chart
  answer's prices are indexed out of the very series the reader sees — so a key cannot drift from its
  question. `tests/test_print_exercises.py` re-grades all 147.
* **Nothing dropped quietly.** An exercise that cannot be printed is listed in `excluded` with a reason
  and logged; the export console names it, and the lesson in the PDF prints *"N interactive exercises
  not included"*. Today the whole course prints: 147 of 147, nothing excluded.

## Printing the course (PDF)

**Export PDF**, next to the course-page header, produces the whole course as one print-ready document
in the course's reading language — cover, table of contents with page numbers, block and module headings
with their summaries, every lesson's prose, callouts and figures, **the lesson's exercises after its
prose, and an answer key at the back**, and it is **navigable**: bookmarks, a clickable contents, term
links into the glossary and exercise ↔ answer cross-links (see below). ~261 pages (EN) / ~274 (ES):
44 lessons, 34 figures, 147 exercises, 30 of which print a chart. Every lesson starts on a new page,
and the answer key is a table-of-contents entry with a resolved page number. The running footer carries the course **subtitle** (`course.subtitle`, the book's short name — the full title would wrap), the
**top-level section the page belongs to** (the block, or the answer key) and the page number, so a page
found loose still says where it came from; the cover and the contents precede the first block and name
no section. The footer starts with the platform name: `Curset · <subtitle> · <section>`. The file is named `curset-<course>-<locale>-<YYYY-MM-DD>.pdf`. The book is
printed in the course's reading language, labels included. A course without figures or charts skips
the capture phases entirely instead of reporting "0 of 0".

### A tema or a bloque on its own, and the exercises switch

The same book can be printed for one part of the course (delta N). **Exportar PDF** on a lesson page
prints that tema, **Exportar PDF del bloque** on a module page (and in the «⋯» menu of each module card
on the course page) prints that module; the whole-course button stays where it was. On phones the
page's own export (lesson, module or course) sits in the avatar menu; the module cards keep theirs. Every export opens a dialog naming what it prints,
with one line — «Con ejercicios» or «Solo teoría» — and a link to the setting; the progress line names
the scope.

* **Request.** `GET /courses/<slug>/export?lang=es&scope=m03` (or `scope=m03-l04`) serves only that
  module or lesson inside its block; an id the course lacks is `404 EXPORT_SCOPE_NOT_FOUND`, a language
  it lacks is the usual `404 LANGUAGE_NOT_AVAILABLE`. No `scope`: the whole course, unchanged.
* **Document.** Cover with the platform mark, the course glyph and title, the bloque or tema title, the
  language and date, and — for a course that keeps its norms — «Normativa consolidada a <fecha>» (the
  latest date among the part's norms). Contents only when the part has more than one lesson. Lessons
  exactly as in the book. A glossary of the terms the part's prose uses or teaches (plus their alias
  targets). Footer: the monochrome wordmark, `<subtitle> · <section>` and «N de M». A reference to
  another lesson prints, in every export, as that lesson's label — «tema IV.1 · <title>» for a course
  with a lesson noun (`lessonReferenceLabel` in `lib/tema.ts`, the tema formatter's numbering), the
  lesson's title otherwise — never as the id the prose was written with; inside the part it links to
  its page, outside it is plain text. The content is not edited: the export page hands the builder the
  course tree (`outline`) so lessons outside the part can be labelled. Glossary origins outside the
  part print without a link. An id inside an inline code span (AEAT writes «el tema III.9 (`m03-l09`)»)
  is code, not a reference, and prints as written.
  Figures are captured only for the part's lessons.
* **File name.** `curset-<course>-<m03 | m03-l04>-<locale>-<YYYY-MM-DD>.pdf`; the whole course keeps
  `curset-<course>-<locale>-<YYYY-MM-DD>.pdf`.
* **Exercises.** Cuenta › «Incluir ejercicios al exportar PDF» (`user.pdf_exercises`, default **off**
  for new and existing accounts) applies to every course and scope. `course.yaml`'s `pdf_exercises`
  only says whether a course *can* print exercises; crypto-futures, C1, C2 and AEAT declare `true`, and
  the flag never turns exercises on by itself. With the switch on, crypto-futures prints the part's
  exercises and answer key as the book always did; a course with a question bank (`lesson_practice`)
  prints, after each tema, up to 20 of its questions drawn from a seed by
  `GET /courses/<slug>/print/questionnaire?scope=…&seed=…` (stored single-choice questions only:
  official and calibration items, cases and C2's generated psicotécnicos are never drawn), lettered A–D in
  printed order, with a «Plantilla de respuestas» at the back citing each answer's article and the seed
  in the footer. A tema draws the same questions on its own and inside its bloque. With the switch off,
  every export is theory only.
* **Tests.** The document definition is unit-tested (`scopedDocument.test.ts`, `generate.test.ts`,
  `oposicionesExport.test.ts` for one tema of C1, C2 and AEAT with the switch off and on, printing the
  questionnaire the backend pins in `frontend/src/test/fixtures/questionnaires/`; regenerate with
  `REGEN_QUESTIONNAIRES=1 uv run pytest tests/test_pdf_export_scope.py`). No CI test renders a PDF:
  `PDF_SMOKE=1 npx vitest run src/lib/pdf/scopeSmoke.test.ts src/lib/pdf/render.test.ts` typesets a tema,
  a bloque and the whole fixture course, and the whole crypto-futures book with its pagination checks,
  on request only; in CI `render.test.ts` asserts the same book on its definition. The e2e spec
  (`e2e/pdf-export.spec.ts`) checks the buttons, the dialog line and the scope of the request, and
  aborts that request.

### Navigating the book

The PDF is navigable, not just printable, and every one of these is a pdfmake feature rather than a
post-processing step:

* **A document outline** (bookmarks) that mirrors `course.yaml` exactly — block › module › lesson,
  with the glossary and the answer key beside the blocks. The 178 glossary entries stay out of it: a
  bookmark pane listing every term is a second glossary, not a way around the book.
* **A clickable table of contents.** This one already worked — pdfmake gives every `tocItem` row a
  `linkToDestination` — so what changed is that every heading now carries a **content id** instead of
  pdfmake's invented `toc-_default_-7`, and a test says so.
* **Term links into the glossary**, one per term across the whole book (see the glossary section
  above), styled as a dotted rule in the muted grey rather than web-blue: a printed cross-reference
  should be findable and otherwise invisible.
* **Exercise ↔ answer key, both directions.** The printed number jumps to its answer and the answer's
  number jumps back, which is what makes the stable numbering navigable.
* **The glossary's own pointers.** "Taught in M19-L1 · The basis" reaches that lesson, and an alias's
  `CHoCH → change of character` reaches that entry — a reference whose pointers you cannot follow is
  half a reference.

Two things constrain how those are built. A destination only exists where the id sits on a **text**
node — pdfmake writes one out of `line.id` as it renders a line, so the same id on a wrapping stack
anchors nothing. And a destination name is written into the file's name tree, so the exercise pair is
keyed by the **printed number**, never the exercise id: `render.test.ts` requires that no exercise id
reaches the bytes, and that rule is the reason it does not. `navigation.test.ts` walks the built
document and fails on any link whose target is not an anchor in the same document.

**That footer is why the document is rendered twice.** pdfmake gives the footer callback a page number
and nothing else, and which page a block starts on is not known until the document has been laid out.
So the first render resolves the section-to-page mapping (through the same `pageBreakBefore` hook the
pagination rules use, which is pdfmake's only view of a laid-out node) and the second one — cheap,
because every page break is decided by then, ~2s against ~50s — writes the file. Footers are drawn into
the bottom margin after the content, so none of this moves a line: the page count is identical with the
section in the footer and without it.

### Where the pages break

Two rules, in `lib/pdf/pagination.ts`, both about not stranding something from the thing that explains
it: **a heading keeps at least two lines of its own body on its page**, or it moves to the next one;
and **a callout, and an answer-key entry, print whole** — one that would straddle a page moves entire.
Figures already hold to their captions, and a test now says so.

**They are `pageBreakBefore` rules and deliberately not `unbreakable`.** pdfmake does not overflow an
unbreakable block taller than a page, it **truncates** it — `commitUnbreakableBlock` keeps `pages[0]`
and drops the rest — so a long note would lose a paragraph and the page would look fine. A break rule
cannot lose content: a box genuinely taller than a page breaks, and is **named in the generation
report** instead. (The course has none today.)

Three things about pdfmake's node model shape those rules, each found by a wrong page in the real book:
the **running footer** follows every page's content, so "is anything after this heading?" is always yes
until it is excluded; a **container** records its position where layout *enters* it, so a stack whose
unbreakable child moved to the next page still claims the one before; and a **callout's ink lives in
its inner paragraphs**, which leave with the box when it moves. `pagination.test.ts` pins all three.

The cost is real: pdfmake inserts one break per layout pass, so each one re-lays out the whole book and
typesetting goes from ~3s to ~35s per locale. That phase has no progress hook to report through — it
is the one part of the export that spins rather than counts.

**Exercises print as paper, and the key points back at the page.** A question carries a number derived
from its id — `m11-ex-5` prints as **Exercise 11.5**, stable for the life of the course because ids are
append-only — and the key answers *11.5*, so exercise → answer and answer → exercise both work. Options
are lettered where they were dealt, and the key cites that letter (`b) …`), never the option's internal
id: the correct option is rarely printed first. Chart exercises print the generated chart exactly as the
app draws it *before* you answer — no swing markers, no shaded zones, already cut before the resolution
because the instance is — and their answers name the resolution with the prices and dates of that very
chart (`Origin — 106.94 · 13/02/2024`). A calculation prints its worked solution; any exercise whose
content provides an explanation prints it as *Why*.

**It is generated in the browser, and that is the load-bearing decision.** Figures are drawn by
lightweight-charts on a canvas, so the browser is the only place a rendered figure actually exists.
Rather than teach the backend to draw charts a second time — a second renderer to keep in step with the
injectors and the level/band invariants — the export mounts each figure off-screen with the app's *own*
components (`CandleChart`, `CandleAnatomy`), pins the palette to **light** whatever theme the reader
uses (light, dark or OLED — print is paper), and screenshots it at 2× for print (~230 dpi). A figure that will not draw **fails the export,
naming the figure and reporting what it threw**; it never quietly leaves a hole where a chart should be,
because the prose around it quotes the numbers that chart draws.

That capture root mounts **only i18n** — no `ThemeProvider`, no router, no query client — which is why
`CandleChart` takes its palette through `useResolvedTheme(theme)`: an explicit theme also means "no
provider required". A figure component that insists on one of the app's providers cannot be captured, and
the symptom is silent — the chart simply never appears. `figures-providers.test.tsx` mounts the *real*
component in that harness (mocking only lightweight-charts, as the other chart tests do) to keep this
honest; `figures.test.tsx` covers the capture mechanics around it.

The document is assembled from **two** server documents, joined by id: the lesson tree from
`GET /api/courses/{course}/export?lang=…` (prose only — `registry._theory_only` strips the
`::exercise` directives server-side) and the exercises from
`GET /api/courses/{course}/print/exercises?lang=…`. Both are one
walk of the manifest, which is why the printed book cannot carry a different set of lessons — or a
different set of questions — from the app.

Exercise charts are captured the same way figures are, on the same off-screen stage, and are the reason
generation now takes noticeably longer: 34 figures plus 30 exercise charts. The button counts **both**
capture phases (`Drawing figures 12/29…`, then `Drawing exercise charts 8/23…`) rather than spinning.

```
frontend/src/lib/pdf/
  document.ts        the course -> a pdfmake document (pure: no DOM, no network, no i18next)
  markdown.ts        lesson markdown -> print content; the print twin of lib/markdown.tsx
                     (an exercise prompt is markdown too, and goes through the same renderer)
  exercises.ts       one printed exercise per kind, and the answer key — pure, like document.ts
  pagination.ts      where pages may break: headings keep their body, boxes print whole
  figures.tsx        off-screen light-theme capture of every ::figure, at print resolution
  exerciseCharts.tsx the same stage for the charts that ARE the question, markers and zones withheld
  labels.ts          every word the PDF prints that is not course content, resolved in one place
  page.ts            A4 geometry, print palette, type scale
  generate.ts        orchestration (export -> exercises -> figures -> charts -> typeset), with progress
  runtime.ts         loads the ~1 MB PDF engine on first use, never in the app's initial chunk
```

**The directive dialect is block-only, and that is not cosmetic either.** The course writes only
block directives (`:::note`, `:::norma`, `::figure`, `::exercise` and the rest), so `lib/directives.ts`
installs the micromark extension with its **inline** `:name` construct deleted and every parser in the
codebase (app, print, and both golden reports) shares that one plugin. With the inline dialect on,
`03:00` parses as a childless `:00` directive: the prose said "a las 03:00 de un domingo" and both
surfaces printed "a las 03", `3:1` printed as `3`, and the line broke where the directive had cut the
text node. It was silent because a swallowed directive is not an error. `lib/directives.test.ts` pins
both halves — no inline directive is parsed whatever follows the colon, the three block ones still are —
and walks every lesson and exercise prompt in `content/` asserting the parser swallows nothing, which is
a prose-integrity guard in the same family as the reference report's zero-dangling assertion.

**The embedded font is not cosmetic.** A PDF carries its own type, and pdfmake's bundled Roboto has no
`U+2192` — `→` appears in the lesson prose over a hundred times and printed as an empty box.
`frontend/src/assets/fonts/liberation-sans/` therefore ships **Liberation Sans** (SIL OFL 1.1,
unmodified, `LICENSE` alongside it), which is metric-compatible with the app's Helvetica/Arial stack.
`fonts.test.ts` asserts it covers **every character in `content/`**, so a new symbol in a lesson fails a
test instead of printing a box. Code prints in **Liberation Mono** (`liberation-mono/`, same release and
licence), and the code characters above U+FFFF it lacks (the emoji of an m11-l05 snippet) in **DejaVu Sans**
(`dejavu-sans/`); pdfkit embeds a face only when a page uses it, so a course without code prints as before.

The frontend test suite builds the real course — read straight off `content/course.yaml`, the lesson
files and the exercise configs, in both languages — and typesets it with pdfmake: lesson count and order
against the manifest, one page group per lesson, one figure block per `::figure`, no heading left at
the foot of a page and no callout or answer entry split across one (read back from the laid-out
document, in a second pass that observes the final pagination without changing it), every declared
exercise printed once inside its own lesson in course order, **a bijection between the printed exercises
and the answer key** (one entry each, both directions, no shared numbers), the key resolving to a page
number in the contents, an excluded exercise named in its lesson and absent from both halves, and a real
`%PDF` for each locale. Exercise *ids* still appear nowhere: the book speaks in numbers. Same lesson as
`test_export_is_complete_against_the_manifest`, applied to the document a reader prints.

The instances those tests print are stand-ins built from the real configs — running the generators means
running Python, and a second implementation of a seeded RNG in TypeScript is exactly the drift this
codebase refuses elsewhere. What the *instances* must satisfy lives where they are made:
`backend/tests/test_print_exercises.py` re-grades every published answer against its own seed, checks
each chart answer's prices against the published series, and asserts two builds are byte-identical.

## Themes

**Logo.** The header shows the horizontal Curset lockup, the phone header the mark, and the auth card
the stacked lockup: a scale with a pointer, and «curset» in DM Mono standing on it. Each piece has a
light, a dark and a mono (`currentColor`) SVG under `frontend/src/assets/identity/`; OLED uses the dark
one. The browser tab uses `favicon.svg` and its 16/32/180/512 PNGs. `identity.json` holds the name,
typeface and ink/paper tokens; `npm run identity` regenerates every SVG, the `tokens.css` behind the
`brand-fg`/`brand-bg` colours, the course glyphs and the PNGs from it. Never edit those outputs by hand.
Each published course declares a `glyph` and a two-shade accent `color` in its `course.yaml` (a draft gets
them in its own identity round, and the identity tests skip it until then); the glyph shows
beside the course title in the selector, the course sheet, settings, sign-up and the PDF cover.
Decisions: `docs/identity.md`; review page: `/dev/identity` (DEV_MODE).

Four choices — **Light**, **Dark**, **OLED**, **System** — in the avatar menu and in the auth-card
footer (which collapses to an icon that cycles the same four on phone widths). The preference is
stored in `localStorage`, not on the server, so it applies before the first request and is re-applied
by a small inline script in `index.html` before React mounts (otherwise the first paint is the wrong
theme).

**System resolves to Light or Dark, and never to OLED.** `prefers-color-scheme` has no pure-black
value to report, so reading system-dark as OLED would move every dark-mode reader onto a theme they
never chose; pure black is a deliberate choice or it is nothing. `theme.test.tsx` pins the rule from
both directions.

**OLED is the dark theme plus a delta, not a third palette.** The document carries *both* `.dark` and
`.oled`, so every existing `dark:` utility still applies and an `oled:` one overrides only what pure
black actually breaks — which is also what makes the dark theme untouchable by construction: with no
`.oled` ancestor, none of those rules can match. What the delta covers, and the rule for where an
`oled:` utility belongs, is documented at the top of `src/index.css`. In short: on `#000` a shadow
falls on nothing and a surface one step lighter than the page is no longer lighter than the page, so
cards, panels, inputs and the floating menu trade elevation for a visible border, while badges,
callouts, accents and text inherit dark unchanged — ink *gains* contrast against black.

For **figures**, the same rule holds: `palette()` in `CandleChart.tsx` returns the dark palette with a
delta, so every signal colour is shared across themes — candle up/down, the indicator/signal pair, OI,
CVD, the overlay cycle, and the neutral that markers, shaded bands and `plan` lines share (m24/m27's
entry/stop/target, which are deliberately *not* red or green). Only the chrome moves: background to
pure black, a neutral grid and axis border in place of the blue-tinted grays, and an explicit
crosshair — light and dark keep the library's default there, so neither can shift. `palette.test.ts`
freezes the light and dark tables and asserts the OLED delta touches those four keys and no others.

The dev-only chart gallery at `/dev/charts` renders every figure and a sweep of generated exercise
charts with the production renderer, which is where a theme pass over the figures is done.

## Phone layout

Below 768 px the app switches to a phone layout, the same for every course:

- **Tab bar.** The four sections (Curso, Glosario, Exámenes, Progreso) sit in a fixed bottom bar. The
  avatar menu keeps only account, language, theme and sign-out. The bar is hidden while an exam is being
  sat, where Anterior/Siguiente take the bottom, and comes back on the results.
- **Header.** One line: the mark and «Curset» (or a lesson's back arrow), the course name as a compact
  selector that opens the course sheet with each course's languages, and the avatar.
- **Exam sitting.** A sticky clock bar (time used, time left, answered, pause when allowed) over a
  scrolling strip of question chips with «Ir a…» for the full grid. Toasts are small pills at the top.
- **Reading.** Lesson text is 17 px at 1.6 line height. Module and lesson cards show one line of their
  summary with «más». Below 640 px a `tabla` esquema is one card per row («header: value»).
- **Touch.** Options, chips, tabs and buttons are at least 44 × 44 px. In the solution panel the two
  links are a row of two buttons.

Screens at 360/390/430 px in the three themes are in `docs/screens/mobile/`. Also below 640 px, «Por
tema» is one card per lesson (title, aciertos/errores/en blanco, percentage, average time) with a sort
selector; from 640 px it is the table.

## Desktop layout

From 768 px:

- **Header.** The mark, the course name as the selector that opens the course sheet (a centred dialog
  here), then the four sections as tabs with the current one underlined, and the avatar. The header has
  one width on every page, so the mark never moves.

From 1024 px:

- **Lesson.** The text is a centred column of about 70 characters a line, with a sticky index on the
  left: every `##` section and esquema title (italic, under its section), the current section's `###`
  unfolded, and «Lo que más cae» and «Normativa» in their own list at the end. The back link and the
  reading time move into the header bar.
- **Exam sitting.** A sticky clock bar on top, the question in the centre with Anterior/Siguiente under
  it, and the full question grid in a sticky panel on the right. Below 1024 px the phone sitting (chip
  strip, buttons fixed at the bottom, toasts as pills) applies.
- **Results.** The scores in a full-width band, «Donde más brillas» and «Donde más tienes que preparar»
  side by side, and «Por tema» full width with sortable columns; the per-question review stays a
  readable column.
- **Course and module pages.** Module cards in two columns; each lesson row shows its title, a one-line
  summary with «más», its reading time and «Practicar».

Screens at 1280 px in the three themes are in `docs/screens/desktop/`.

## Courses, languages and reports

**Courses.** Each directory `content/<slug>/` is one course, loaded at startup. A course that does not
validate stops startup, and the error names it. `course.yaml` declares the course's `languages` (`[es]`
or `[en, es]`, first = fallback), its `status` (`draft` courses are loaded and checked but never served)
and its `exercise_types`. Five courses exist: `crypto-futures` (published), `age-auxiliar-c2` (published, below),
`aeat-agentes-hacienda` (published, theory and first-exercise bank, below), `backend-in-depth` (draft, below) and
`age-administrativo-c1`,
the Spanish-only preparation for the Administrativo del Estado (C1) exam, published since AGE 1.0
(deployment steps in `docs/deploy-age-1.0.md`): the theory of
all six bloques is written, bloque VI as short list-shaped lessons citing saved official pages
(requirements in `docs/age-administrativo-course-requirements.md`, per-tema record in `docs/age-theory-ledger.md`,
scope, coverage and currency audit in `docs/age-scope-audit.md`). Its question bank covers all six bloques with
5,190 blind-verified fixed multiple-choice questions (I 675, II 264, III 775, IV 993, V 645, VI 1,838; plan in
`docs/age-bank-plan.md`, counts and verification record in `docs/age-bank-ledger.md`), and 20 supuestos
prácticos (`case` exercises `sp-01` … `sp-20`, listed under «Cómo es el examen»), each a one-page scenario and
20 blind-verified questions on bloques II–V that count under their own temas (record, per-case table and the ten
pairs for the simulation in `docs/age-cases-ledger.md`). Its questions are practised per tema and in exams. **Lesson practice** (`lesson_practice: true` in `course.yaml`): the lessons
embed no quizzes; instead every tema ends with «Practicar» (also beside each tema on its module page), a round
of that tema's questions one at a time — «20 al azar» by default or «Todas», no clock, no penalty, no score —
with «Ver solución» open after each answer and the report link inside it. A question answered correctly twice
in practice is four times less likely to come up (`practice/order.py`). Each answer is an ordinary practice
attempt on the question's own id (`POST …/exercises/{id}/attempts {"variantId"}`), so Progress counts it as it
counts crypto-futures' embedded quizzes; crypto-futures does not declare the flag and is unchanged. Exam
presets: «Tema» (20 questions from one tema, no penalty, 25 minutes) and «Bloque» (40 from one bloque, a wrong
answer costs 1/3, 45 minutes); the «Simulacro oficial» and its two parts come with round R5, and pausing
between questions waits for delta G.

`age-auxiliar-c2` is the preparation for the Auxiliar Administrativo del Estado (C2) exam, Spanish
only, with no figures (requirements in `docs/age-auxiliar-course-requirements.md`, a delta to C1's). Round
`aeat-agentes-hacienda` is the preparation for Agentes de la Hacienda Pública (C1, AEAT), acceso libre,
Spanish only, no figures, published since 2026-11-12 with theory only (deployment steps in `docs/deploy-aeat.md`; requirements in `docs/aeat-agentes-course-requirements.md`, a delta to
C1's and C2's). Stage 1 is the theory; stage 2 is the first-exercise bank, and the second exercise (written
supuestos) gets no practice. Round R0a gathered its sources and ledger (`docs/aeat-round-0a-handoff.md`);
round R1 built its skeleton (`docs/aeat-round-1-handoff.md`): «Proceso selectivo» holds «Cómo es el proceso
selectivo» (`m00-l01`, written), and «Programa» holds the three parts of the BOE programme (`m01` 7 temas,
`m02` 5, `m03` 20). Round R2 wrote the common part (`m01`, `m02`; `docs/aeat-theory-ledger.md`): sections copied
from C1/C2 lessons by script (`docs/age-verification/aeat/r2/derivation.yaml`), inheriting their verification under
R2.3 (`backend/scripts/provenance.py --course aeat-agentes-hacienda`), the rest blind-verified; the 20 tax temas
(`m03`) were written new, then audited for scope, coverage and currency (`docs/aeat-scope-audit.md`) and given esquemas.
Glyph: a calculator; accent ochre `#88521d` / `#d48f4a`. Stage 2 (round R3, `docs/aeat-bank-plan.md`, ledger `docs/aeat-bank-ledger.md`) built the first-exercise bank: 4,088 verified questions (`exercise_types: [quiz]`, `lesson_practice: true`, 228 exercises under `exercises/`), 777 derived from C1/C2 by script with provenance and the rest authored and blind-verified (`docs/age-verification/aeat/bank/`: tools, specs, drops, reserve, per-question provenance). The gap to 5,000 is recorded per tema in the ledger and is closed by variant rounds, tax temas first. Excerpts: 3,944 of 4,088 questions have one; 115 are withheld (`excerpt-exclusions.yaml`, blind-checked misses) and 29 more have none for platform limits listed in the ledger (the Orden de 1994's ordinal headings, sub-números the extractor does not reach). The second exercise stays without practice. Edition step 1 (`docs/aeat-edition-plan.md`, report `docs/age-verification/aeat/edition/report.md`) rebuilt every theory lesson from its verified R2d sentences, byte-identical, within 1.1 × the pre-R2d prose (194k → about 221k words, ×1.14; the overrun over 1.1× is sentences that official questions, bank anchors and concept readers force; esquema rows apart); what did not fit is kept per lesson in `docs/age-verification/aeat/reserve/` and the full R2d lessons in `docs/age-verification/aeat/pool/`, neither loaded by the course.

`backend-in-depth` is a self-paced, English-only course for senior backend engineers (requirements in
`docs/backend-in-depth-course-requirements.md`, a delta to the oposiciones requirements), `draft` until session S3.
Session S0 (2026-11-13) locked the programme (`content/backend-in-depth/programme.md`: 68 subsections, 249 bullets, extended on 2026-12-11 to 73 and 274
with stable ids such as `6.2.b` and their (J) marks), pinned a version per product (`sources/versions.yaml`, Java 25
LTS, with the page that states each version registered in `sources/evidence.yaml` and kept outside git with the other sources) and stored the Tier A and Tier C
sources (`sources/sources.yaml`: tier, product, version, URL, date, sha256, licence, `extract_allowed`, `storage`).
`backend/scripts/tech_sources.py` fetches a page (curl, then headless Chromium from `frontend/node_modules` when the
site refuses), strips it as saved pages are stripped, applies the site's rule from `sources/licences.yaml` and
splits it into anchors (`sources/anchors/<id>.json`: heading, sha256); `show ID#ANCHOR` prints one anchor, which is
how writers and verifiers read sources. Every stored source copy is kept outside git
(`storage: local`, in `~/PycharmProjects/curset-saved-originals/backend-in-depth/local/`), with its sha256 and
anchors in the repo; the licence rule decides whether extracts are allowed. The content checks of `check_citations`,
`check_extracts` and `anchor_text` therefore run only where that folder exists (`close_round.sh` on the maintainer
machine) and skip with a warning elsewhere (CI). Coverage per bullet: `docs/backend-verification/s0/source-coverage.md`; question style:
`docs/backend-question-style.md`; ledgers `docs/backend-theory-ledger.md` and `docs/backend-bank-ledger.md`. The
skeleton holds «How this course works» (`m00-l01`, written) and 68 stubs listing their bullets' source anchors.

Session S1 added the build scripts of requirements 8.3 as `backend/scripts/tech_course/` (run from `backend/` as
`uv run python -m scripts.tech_course.<name>`, `--course` defaults to `backend-in-depth`, non-zero exit on a real
failure). A course with `sources/sources.yaml` cites `source_id#anchor` in esquema rows (checked at load) instead of
norm and article. `check_citations` resolves every citation of lessons and questions and recomputes each cited
anchor's sha256 (the version audit; `storage: local` sources are skipped with one warning when
`$CURSET_SOURCES_LOCAL` is absent); `check_extracts`, `check_scope` (bullet metadata `<!-- bullets: 6.2.a -->` under
each `##`) and `check_coverage` (pending lessons are counted, not failed); `lesson_quota` prints F, X and the quota
per lesson; `run_snippets` runs `snippets/<lesson>/<File>.java|.kt` offline (`unshare -rn`) on the pinned JDK and
the Kotlin compiler provisioned by `toolchain provision`, and records `<File>.run.json` (`--check` in CI);
`build_variants` turns a family `variants/<family>.yaml` (parameters, optional `cases:` with a per-case `why` and
`citation`, mistakes with a `why`) into a generated quiz: the key is the output of three identical runs, wrong options are
the outputs of scripted mistakes, and every variant carries its `family` and `code_reading: true`. Round D3 added 17 such
families (622 variants, lessons m02, m04, m11) and 18 runtime generators (31 in all); practice serves at most two questions
of one family per set. Round D4 added 9 more families (320 variants, lessons m01, m02, m04, m11) and 6 runtime
generators (37 in all). Its Part D (amendment 17) added attributed questions: a stem "According to AUTHOR in WORK, …"
keyed to a stored sentence of a source that backs a lesson's `:::judgement` block, each wrong option contradicted by another
sentence of the same source; 103 in 34 files `exercises/<lesson>-ex-attributed.yaml` (modules 01–03 and 06–12).
Round E1 (amendment 18) wrote the five lessons of the extended programme (`m01-l05`, `m05-l09`, `m06-l05`, `m06-l06`,
`m09-l06`), 35 quiz questions in their `-ex-1` files and three design cases (`m01-case-a` under `m01-l05`, `m09-case-h` and
`m09-case-i` under `m09-l06`, declared by `wire_exercises.py`); snippets may import Reactor Core and Reactor Test 3.8.8.
`tech_sources.py register-file` registers a file already in the repo (tier `course`; Markdown anchors from `#`
headings), as `course-requirements` is. `docs/backend-verification/tools/close_round.sh` runs the closing checks.

Round R5 added the first-exercise presets and the official sets to `aeat-agentes-hacienda` (`exams:` in its `course.yaml`; ledger `docs/aeat-bank-ledger.md` «R5»).
«Primer ejercicio» is the base 6.2 paper: 80 questions drawn 8 from I, 10 from II and 62 from III (the part counts of the 2025 paper;
the printed paper mixes the parts, so the draw is shuffled), 90 minutes, `pause: never`, wrong = −1/4, blank = 0, tema labels hidden during the sitting.
The BOE marks the exercise 0–10 with 5 to pass and lets the Tribunal fix the raw score that equals 5 after each exam (2025: 41,00; the criteria
ask for 50 % of the maximum in the general system, a floor the Tribunal may lower, as it did to 40 % for the disability quota). The preset therefore maps 40 raw points to 5 and 80 to 10 with the Tribunal's own two-piece formula
(exact fractions) and states 41,00 as the 2025 figure, not as a prediction. «Bloque» (40 questions, 45 min) and «Tema» (10 questions, 11 min)
say their time is a course estimate at the paper's pace of 90 minutes per 80 questions. The 13 official sets (OEP 2020–2025, each tipo, and the
2022 extraordinario) are built by `backend/scripts/build_aeat_official_exams.py` from the parsed questionnaires, the answer sheets and the ledger:
printed order and letters, no shuffle, `official: true` under `m00-l01`, excluded statuses (anulada, norma modificada, the 28 questions on topics
the 2025 programme dropped) counted in each description, notes on the `vigente-con-nota` ones, raw score only. Platform: a sitting hides the tema
label when its preset never pauses (it was a list of preset-id prefixes). Tests: `test_aeat_first_exercise_presets.py`,
`test_aeat_official_exams.py` (stems, options and keys against the PDFs and the answer sheets), `e2e/aeat-agentes.spec.ts`.

**Published course without exercises (delta v2.1 M).** `exercise_types: []` is valid. A course with no exercises,
no `exams:` and no generators is `theoryOnly` in its course payload: Exámenes shows a default page, Progreso shows
only lessons marked read, and no «Practicar» entry appears; the states vanish once it declares exercises or exams.
`backend/tests/fixtures/content/fixture-teoria` is the published fixture; the e2e stack serves it through
`EXTRA_CONTENT_DIR=/app/e2e-content` (baked into the image, set only in CI and `ci-local.sh`).

**Technical courses (platform deltas N1-N3 of backend-in-depth).** Fenced blocks (`java`, `kotlin`, `sql`, `yaml`, `json`, `http`,
`bash`, `text`) are highlighted by highlight.js with only those grammars registered (`lib/highlight.ts`, colours in `index.css`), in
lessons, stems, options (when they hold backticks) and explanations; a block scrolls sideways inside its own box and the info string's
meta (`java snippet=m06-l02/LostUpdate.java`) never shows. `<!-- bullets: … -->` comments are dropped on the page. `:::judgement{source="…"
ref="…"}` renders as a labelled callout (web and PDF; the PDF draws it dashed on every side, the `ref` in the code face);
`content/judgement.py` validates it at load. In the PDF, fenced blocks and the backtick spans of printed questions set in Liberation Mono. A course with `sources/sources.yaml`
takes `extract:` and `snippet:` on its quiz questions (excluded from payloads): the solution panel quotes the extract only when the first
citation's source has `extract_allowed: true`, else it says «no extract» with the licence and links the source; the loader rejects an
extract on a source that forbids it. Fixture: `backend/tests/fixtures/content/fixture-tecnico`; tests `test_tech_platform.py`,
`markdown.code.test.tsx`, `e2e/technical.spec.ts`.

**Practice presets (requirements 6.6 of backend-in-depth).** `practice_presets` in `course.yaml` lists what the course page's
«Practice» card offers, in order: `lesson` and `module` (a picker, then a round of that scope's questions), `review` (the mixed review,
needs `practice_scheduler: spaced`), `code-reading` (only questions with a `snippet` or `code_reading: true`, and the rest of their family) and `generators` (the existing generated-items
page). A module page also offers its own round. Only the generators page keeps a clock, and it stays optional; there is no mock
exam, no penalty and no streak or points.
**Question families.** A quiz variant may carry `family: <slug>` (and `code_reading: true`); a generated item's family is its
generator id. Every practice set (lesson, module, review, code reading, and the generators page when it draws all types) serves at most
two questions of one family, so «All (N)» can draw fewer than N. A family is seen per variant: unseen variants of a family still come
before seen ones, up to the cap. A course that lists the `generators` preset mixes generated items into its lesson, module, review and
code-reading sets (two never-seen slots per family; a generator joins a lesson's or module's set through `lesson:` on its
`practice_generators` entry, else the lesson its catalogue citation names; `code_reading: true` on the entry puts it in code reading), and the
lesson page names the generated families that practise it (`generatedFamilies`). Choosing one type on the generators page is not capped.
Tests: `backend/tests/test_practice_presets.py`, `backend/tests/test_practice_families.py` (over `fixture-familias`),
`frontend/src/features/practice/PracticePresets.test.tsx`, `PracticeFamilies.test.tsx`, `frontend/e2e/families.spec.ts`.

**Generated psicotécnicos (platform delta L, 2026-11-07).** A course lists `practice_generators` in
`course.yaml` (a generator id, its Spanish `title`, its `weight` in the exam mix and its `difficulty` level
weights) and declares the `psicotecnico` exercise type. Each generator (`backend/src/tradeschool/psicotecnico/`)
builds a four-option item from a seed and its solver recomputes the key from the item as printed; one that
fails its property tests (`contract.verify`) stops the course from loading. The «Psicotécnicos» card on the
course page opens a practice round by type or all, timed or not, with the rule shown after each answer;
attempt ids are `gen:<generator>:<seed>`. An exam part can mix stored questions and generated items
(`source: generators`, split by the weights); Progress and results list each type as a row. The printed
exam carries the seed in its footer and a key sheet computed by the solver. `scripts/export_psicotecnico_goldens.py`
writes the 50 goldens per generator to `docs/age-verification/c2/psicotecnicos/`. age-auxiliar-c2 declares the
first batch (13 types).

R1 built its skeleton (`docs/age-c2-round-1-handoff.md`): «Proceso de selección» holds «Cómo es el examen»
(`m00-l01`) and «Cómo son los psicotécnicos» (`ps-l01`, the 16 psicotécnico types with one official
question each), both written; «Programa» holds bloque I (`m01`, 16 temas) and bloque II (`m02`, 12
temas, the ofimática ones list-shaped), all written in round R2 (`docs/age-c2-theory-ledger.md`). It
declares `lesson_practice`, letter options and «tema» like C1, and shares no file
with C1: its `sources/` are its own copies. Round R3 built its question bank (`docs/age-c2-bank-plan.md`,
`docs/age-c2-bank-ledger.md`): bloque II 2,384 questions, bloque I 2,312 (short of its 2,582 quota where a
lesson ran out of facts; variant rounds close it). A question copied from C1 carries «verificado en C1»; an
authored one a blind verifier's PASS (`docs/age-verification/c2/bank/<bloque>/provenance/`). Excerpts a blind
check found short of the fact are built as «sin extracto» from `excerpt-exclusions.yaml`, each with its reason.
The citation grammar accepts `art. único` (a protocol's or a law's single article: «art. único Protocolo n.º 6»),
a segment naming two norms («art. 1 LO 1/1995 y art. 1 LO 2/1995», one anchor per norm in document order),
a letter after an ordinal («18.º m)»), primed letters («3.ª b) a´)»), LIVA apartados spelled up to «Treinta», «89.Uno y Tres»
and compound disposición ordinals («cuadragésima cuarta», keyed «cuadragesimocuarta»). The source indexer reads
EUR-Lex XHTML (articles by their div, annexes by their heading id).

**Presets and publication (round R5, `docs/age-c2-bank-ledger.md`).** The course is published (Spanish only; blue accent,
a sheet-with-folded-corner glyph). `exams:` in its `course.yaml`: «Simulacro oficial» (part 1 = 30 questions of bloque I,
then 30 generated psicotécnicos in the generator weights (`order: by-source`) + 5 reserve; part 2 = 50 of bloque II + 5 reserve; 110 minutes
for both (90 until the OEP 2026 convocatoria, BOE-A-2026-24839), no pause, a wrong answer costs 1/3, each part 0–50 with the CPS transformation and the 2025 cut-offs as
exact fractions, 29 and 64/3; part 2 is graded only if part 1 reaches its minimum, Anexo I 2.3.1 a)), «Parte 1» (60
min) and «Parte 2» (50 min) alone, «Psicotécnicos» (30 generated, 30 min), «Bloque» (50 min) and «Tema» (20 min). The official sets keep the 90 minutes of the convocatoria they were held in, and say so in their description. The eight official
questionnaires are presets `conv2025-a` … `conv2020-x` over stored exercises `ofi-*` (build:
`backend/scripts/build_c2_official_exams.py`; excluded statuses out, notes in the solution, tables as printed). A
stored quiz question may carry an optional `table:` (title, header, rows), shown above its options in the sitting, the
review and the printed paper. 34 psicotécnico calibration items (`ps-calibracion`, one frozen generated item per
generator level, `official: true` so no draw picks them; `backend/scripts/build_calibration_items.py`) serve the
tests. Tests: `test_age_c2_simulation_presets.py`, `test_age_c2_official_exams.py`, `test_age_c2_calibration_items.py`;
real-browser checks in `frontend/e2e/age-c2.spec.ts`. Deployment: `docs/deploy-age-c2.md`.

**Provenance (R2.3).** A C2 sentence identical to a C1 one, with the same governing citations, inherits C1's verification; every other sentence needs its own blind PASS. The records and reports live outside the repo (`docs/age-verification/` is git-ignored); nothing in the test suite audits them.

**Question identity.** A quiz question is named by its own id (`m06-l02-q351`), never by the exercise the
bank build grouped it into: every attempt stores it (`attempts.variant_id`), and grading, review, reports,
excerpts and statistics follow the question to whichever exercise holds it today, so a rebuild that
rebalances a tema's exercises moves nothing a learner did. A case question is named under its case
(`m02-ex-3/q01`), since its id is only unique inside the case. `content/<slug>/question-keys.tsv` freezes
every key with a digest of what the learner sees; `test_question_identity.py` fails if a rebuild gives an
unchanged question a new key (`UPDATE_QUESTION_KEYS=1` regenerates it after adding or rewording questions).
Attempts written before the ids were stored are named at startup by `tradeschool backfill-question-ids`.
Module, lesson, exercise and glossary ids are unique **inside** a course only: the database keys every
skeleton row by `(course_id, id)`, and every attempt and lesson
completion carries its course. An attempt, an exam or a statistic therefore never shows up in another
course.

**Cases, citations, sources and esquemas.** A course may carry **case** exercises (supuestos
prácticos): one scenario and 10–25 questions on it, answered in practice with the scenario kept in view
(sticky beside the questions, collapsible on a phone), each question graded, reported and counted on
its own. A course with `sources/normativa.yaml` gets **citation links**: every «(art. 67 CE)» in a lesson
opens the consolidated text at the article (HTML) or page (PDF), served from the course's own
`sources/normativa/` and `sources/otros/` at `/api/courses/{course}/sources/…` (saved HTML pages under
a sandbox policy). An answered question links to its lesson at the paragraph that cites its article, and
a question citing what its lesson never cites stops the course from loading. **Esquemas**
(`:::esquema`) lay out a rule as a table, a timeline, a tree or a stepper on screen and as a table in the
PDF, every row with its citation. **Norm detail** (`:::norma{title="…"}`) holds the full rule
under the section that summarises it: a closed `<details>` on the web («Detalle de la norma · …»), collected
after the lesson body in the PDF (before «Normativa»), and left out of reading time and the lesson index.
Authoring rules for all of them: `content/README.md`.

**Active and selected courses.** At sign-up, after email and password, the learner ticks the
courses that interest them. None is ticked by default, and continuing with none is fine. Account →
**Courses** lists every published course with a switch. Turning a course off hides it everywhere and
deletes nothing: its progress, attempts and open exams come back when it is turned on again. One
course is *selected* at a time, server-side. Its dropdown sits on the Course and Exams tabs (only with
two or more active courses; otherwise the title shows), and Glossary and Progress follow it.
Turning off the viewed course moves to the next active one alphabetically. With none active, the four
tabs each show a one-line page with a button to the Courses section.

**Two languages.** The interface language is the account's. A course is *read* in one of its own
languages: the account's if the course has it, otherwise its first. The header's ES ↔ EN switch carries
the viewed course along when it has the language and leaves it alone when it does not ("Spanish only"
shows beside the course in the course sheet). A two-language course also has its own reading-language selector,
remembered per user and per course.

**Report this question.** Every answered multiple-choice question (practice — just answered or
reopened from the attempt history — or the review of a submitted exam; never an exam in progress,
never the PDF) has a red **Report this question** button beside **Try again** that opens one text box
(5–1,000 characters). The server fills in the course, module, lesson, exercise, variant, seed,
reading language, the answer as shown, the correct answer as shown, the user, the time and a link back
to the exercise. It stores the report in `question_reports` and then mails it to `REPORT_EMAIL_TO`. A mail the
server does not accept stays pending and is retried every 15 minutes. Limits: one report per attempt,
ten per user per day (`429 REPORT_LIMIT_REACHED`). Reports never touch attempts, progress or
statistics.

## Accounts

Accounts are **email + password**; you always sign in with the email address. The display name is optional
(defaults to the email's username).

Email is used for identity and resetting a forgotten password. (Question reports are mailed
to the team's address, not the learner's.) The flow follows
crypto-ambush's:

- Registering or changing the address leaves it **unverified** and mails a 48-hour link to it
  (`/verify-email?token=…`). A link for an address the user has since replaced stops working.
- **Forgot your password?** on the login card mails a 60-minute single-use link
  (`/reset-password?token=…`) — to a *verified* address, and the request answers `202` whether or
  not the address matched. Using it signs the account out everywhere.
- Tokens are 256-bit, stored only as SHA-256 hashes (`email_token`), and only the newest link per
  purpose works. Mail endpoints are rate limited per IP (`MAIL_RATE_LIMIT`) and send at most one link
  per account per minute.

Mail is **all-or-none**: set `SMTP_HOST`, `SMTP_USERNAME`, `SMTP_PASSWORD` and `MAIL_FROM` (Gmail with
an app password; see `.env.example`) plus `APP_PUBLIC_URL`, the origin the mailed links point at.
Without them `GET /api/auth/features` reports `{"mail": false}`, the UI hides the reset link, the mail
endpoints answer 404, and the admin reset stays the way back in:

```bash
cd backend
uv run tradeschool reset-password <email>   # prompts twice for the new password (Argon2-hashed)
```

## Cross-machine numeric stability

The chart generators are float maths, and the Android port's Kotlin generators will be verified against
cross-language goldens — so "the same seed gives the same chart" has to hold across *machines*, not just
across runs. Two things in the stack could break that without anything in this repository changing:
NumPy links `scipy-openblas` built with `DYNAMIC_ARCH` (the BLAS/LAPACK kernel is chosen from the CPU's
feature bits at load time), and NumPy's own `exp`/`log` kernels dispatch on SIMD width. Neither is
visible from the source, so the only honest way to know is to run the same sweep on two different
microarchitectures and compare.

```bash
cd backend
uv run python scripts/verify_golden_stability.py                 # one digest, ~40 s
uv run python scripts/verify_golden_stability.py --dump digest.local.json   # + every fingerprint
uv run python scripts/verify_golden_stability.py --seeds 4       # a fast smoke run
```

It prints **one digest** over every fingerprint of the whole generation workload — exercise mode and
figure mode, every injector, every label, 50 probe seeds, plus the 34 generated content figures — next
to the CPU model, the OpenBLAS build string, the SIMD level NumPy chose, glibc and NumPy versions. It
also re-checks all **122 committed fingerprints** (the 116 in `tests/test_golden_exercise_mode.py` plus
the 6 pins in `tests/test_generation_numerics.py`) and reports them separately from the digest, because
"the digest differs but the committed fingerprints hold" and "both differ" are very different
diagnoses: the first says this machine computes different numbers, the second says the numbers moved
here too. **Exit code is 0 only if all 122 hold.**

**Identical digests plus a zero exit code, on two machines of different microarchitectures, is the
pass** — that pair certifies the whole surface a cross-language golden would rest on. If the digests
differ, run both with `--dump` and diff the two files: the keys are `mode:injector:label:seed`, so the
diff names the injector to look at. A difference is not necessarily a bug in this repo — it is more
likely one of the two dispatch points above — but it does mean a cross-language golden cannot be
defined until it is understood.

One subtlety worth knowing before trusting the digest: it hashes each whole generated document, while a
committed fingerprint hashes a named sub-structure of one, so the digest does not *contain* the
committed values. What it contains is the same generated **documents** — all 116 golden ones verified
byte-identical inside the sweep, which is why the workload sweeps the goldens' own 3-target divergence
config alongside the 5-target one. Change that list and four golden documents drop out of the sweep.

The workload is defined once, in `backend/scripts/generation_workload.py`, and shared with
`scripts/measure_libm_parity.py` (which records what reaches `np.exp`/`np.log`) so the two scripts
cannot drift into measuring different things. The reasoning behind all of it, including why there is no
hand-written `exp`/`log` and why `np.polyfit` and the one `@` are gone, is in
`phase-w1-numeric-sanitization.md`.

## The Android bundle and the port's contracts

The native Android app (`tradeschool-android`) reads the course from a **bundle** instead of calling
this backend, and its Kotlin generators are verified against **contract artifacts** exported from
here. Four commands build all of it; the reasoning is in `phase-w2-bundle-and-contracts.md`.

The bundle is the **crypto-futures course** and nothing else: `export_bundle.py` refuses any other
course. `dist/contracts/` (generation goldens, PRNG vectors, libm parity and their fingerprints) stays
where it is. Those files describe the **generators** — the seeded chart and calculation engines the Kotlin
port has to reproduce — not a course. They read crypto-futures' figures and exercise configs because
that is the only course with generators. A test-only course (multiple choice, no figures) adds nothing
to them, so a change in another course can never move a contract. The per-course goldens
(`glossary-links.*.txt`, `lesson-refs.*.txt`) live inside each course's directory, one per language it
declares. The content suites run over every course under `content/`, drafts included (a draft is
checked before it is published), plus the published test fixtures, and each figure step names a course
with none: `pytest` ends with a `figure steps per course` section (`age-administrativo-c1: no figures`,
`age-auxiliar-c2: no figures`, `aeat-agentes-hacienda: no figures`, `fixture-oposiciones: no figures`), and the PDF export logs `<course>: no figures` / `no exercise
charts` instead of a capture phase. `render.test.ts` prints every draft course end to end.

```bash
cd backend
uv run python scripts/export_bundle.py                    # -> dist/bundle/ + dist/i18n/  (~4 s)
uv run python scripts/export_prng_vectors.py              # -> dist/contracts/prng-vectors/
uv run python scripts/export_generation_goldens.py        # -> dist/contracts/generation-goldens/  (~32 s)
uv run python scripts/export_contracts_to_android.py --target /path/to/tradeschool-android
```

The same export writes `dist/i18n/{exercise,chart}-labels.{en,es}.json`: the web's answer-label
(`chartLabel.*`, `divergence.*`) and chart-label (`band`, `candle`, `chartMarker`, `diagonal`, `level`,
`overlay`) i18n entries, flat and sorted, so the app imports them instead of keeping hand copies. A key
present in only one locale fails the export. They sit outside the bundle and its fingerprint.

`dist/` is git-ignored: these are build outputs, and the copy that gets committed is the one in the
Android repository, next to an `EXPORT_MANIFEST.json` saying which commit of this repo produced it.

**The bundle is at format version 2**, and the app gates on that number, so shipping it is a
coordinated release. `docs/bundle-format-changelog.md` says what moved and why;
`docs/bundle-v2-app-spec.md` is the checklist the Android side works from. In short: every lesson now
carries a `summary` in both locales, `exercises/references.json` carries the module references found
in exercise prose already resolved, and a calculation's `params` became an ordered **list** — the one
breaking change, because their order is the question the exercise asks and a sorted map lost it.

**The bundle is half TypeScript, and that is deliberate.** The lesson ASTs can only come from the
frontend — the directive dialect, the ONE glossary/reference annotator and the tap point between it and
the hast hints all live in `frontend/src/lib/`, and re-deriving any of them in Python would be the same
drift this repo refuses when it captures figures in a browser rather than drawing charts twice. So
`export_bundle.py` owns `content/` (through the registry the app already builds at startup), writes an
input file, and drives `frontend/scripts/export-ast.mjs` with it — one command, two halves that cannot
disagree about which content version they are on. That script loads the module graph through Vite's own
SSR pipeline, so the `@/` alias and the TypeScript settings are the project's rather than a second
configuration; no dependency was added to either half.

The ASTs are the mdast **after** the annotator and **before** `remarkDirectiveToHast`: glossary and
lesson-reference marks are pre-planted (the web's first-occurrence-per-lesson policy, which is the one
that means anything on a phone), `::figure`/`::exercise` are still directive nodes, and source
positions are stripped. `src/lib/bundle/ast.test.ts` fails if either end of that tap point moves, and
ties the planted marks to `content/glossary-links.<locale>.txt` and `content/lesson-refs.<locale>.txt`
lesson for lesson — so the app can never tooltip a word no reviewer has seen.

Three guards decide whether a bundle gets written at all:

* **The block inventory.** `BLOCK_INVENTORY` is the closed set of node kinds the app can render, and an
  unknown one renders as *nothing* — so a lesson that acquired a fenced code block, an image, a hard
  line break or an `####` heading would ship as a hole in the page with nothing to notice it. Every
  node of all 88 lesson ASTs is checked and the export fails naming the lesson and the node.
* **The text checks, both of them.** The export re-reads what it wrote and holds it against the web
  twice. A multiset diff compares its words with the words `/export` serves from the same content, per
  locale, prose and glossary; a block diff compares each lesson with the page `LessonMarkdown`
  actually paints, block for block and in order, whitespace included. Zero on both, or no bundle.
  Reading back from disk is the point: that is what catches a lost node, a mangled `→` or a stale file.

  Two and not one because the multiset alone cannot be asked about whitespace (it splits on it), about
  order (it is a bag), or about a change to the parser (its reference came off that same parser). The
  block diff's reference is the rendered DOM, which shares no code with the bundle's path. Both blind
  spots, and the quantization one below, are written up in `docs/verification-blind-spots.md`.
* **No leaked tokens.** No visible string — manifest, configs, figure captions, glossary, lesson
  text, error phrases, label catalogs — may carry an internal value: a parenthesised sentinel
  (`(none)`, `(null)`, `(n/a)`), a bare `null`/`undefined`/`NaN`, an unfilled `{placeholder}` or a
  snake_case identifier. A parenthesised term such as "(isolated)" is prose and passes; so do a
  calculation prompt's own `{param}` slots, the error sentence's `{value}`/`{mistake}`, and
  snake_case inside a code span, which is authored notation (m10-l1's EMA formula). The port of the
  Android store-shots rule, in `backend/scripts/leaked_tokens.py`; `--verify-only` runs it too.

```
uv run python scripts/export_bundle.py --verify-only   # re-check a bundle without rewriting it
uv run python scripts/export_generation_goldens.py --dump-id fakeout:multi:0   # the bytes that were hashed
```

The goldens export also refuses to write anything carrying a float at a scale the payload does not
declare: `PAYLOAD_SCALES` names the scale of every field (2dp for anything with magnitude, 4dp for MACD
and momentum), and an undeclared path fails too. It holds with **no exceptions** — `KNOWN_UNQUANTIZED`
is empty. The one debt it ever carried was m15's interpolated diagonal anchors, paid on 2026-09-04 by
rounding in `diagonals.extended()`; that recapture moved four lines of `figures.tsv` and nothing else.
A raw double is not wrong arithmetic; it is float noise the port has to reproduce bit for bit and cannot.

**The goldens reuse the committed fingerprints' own recipe**, so the first 16 hex digits of a line
*are* the fingerprint `tests/test_golden_exercise_mode.py` has committed, where it has one. Two files,
two promises: `exercise-mode.tsv` never moves, `figures.tsv` moves only with content and only with a
note. `backend/tests/test_generation_goldens.py` asserts the overlap for all 116 goldens and the 4
checkable pins, which is what stops the artifact and the suite becoming two opinions.

## Deployment

Copy `.env.example` to `.env` and fill it in (create the dedicated Postgres DB + user first, on the shared
network).

CI (`.github/workflows/ci.yml`, job `images`) builds both images on every run and, on pushes to `main`
once the `backend` and `frontend` test jobs are green, publishes them to GitHub Container Registry as
`ghcr.io/sephiman/curset-backend` and `ghcr.io/sephiman/curset-frontend`, tagged `latest` and
`sha-<short commit>`. Pull requests build the images without pushing. `docker-compose.yml` names those
images and keeps its `build:` blocks, so the same file serves two modes.

**Deploy host — pull the published images.** GHCR packages start private, so log in once with a personal
access token that has `read:packages`:

```bash
docker login ghcr.io -u <github-user>   # paste the token as the password; one time per host
docker compose pull --policy always && docker compose up -d
```

`--policy always` makes a failed pull an error; without it, compose only warns for a service that has
`build:` and `up` then builds from source instead. To roll back, point `image:` at a `sha-…` tag.

**Local — build from the working tree:**

```bash
docker compose up -d --build
```

A local `--build` tags its result with the same `ghcr.io/…:latest` name, so it replaces any pulled image
until the next pull, and the next pull replaces it.

The backend applies migrations and reconciles the course manifest on startup. The frontend is published on
`127.0.0.1:${FRONTEND_PORT}`; put your external nginx / Cloudflare in front.

**A new image is not optional after a content change.** `content/` is *baked into the image*
(`backend/Dockerfile`: `COPY content /app/content`, with `CONTENT_DIR=/app/content`) — there is no bind
mount — and the registry is read **once at process startup**. So `docker compose up -d` without a pull
(deploy host) or `--build` (local) reuses the existing `ghcr.io/sephiman/curset-backend:latest` and keeps
serving the previous content, and `restart`
alone re-reads the same baked copy. Every content consumer shares that one snapshot — lessons, figures,
exercises, exams and the export — so a stale image is stale everywhere at once, never in one endpoint
only. `test_export_is_complete_against_the_manifest` asserts the export matches `content/crypto-futures/course.yaml`
exactly, which is what turns "did my export miss a block?" into a question with an answer.
