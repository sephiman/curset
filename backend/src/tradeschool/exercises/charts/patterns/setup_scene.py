# SPDX-License-Identifier: AGPL-3.0-only
"""Setup scenes (m36): one setup up to its trigger, and the lines a trader draws on it.

Three scenes, each long or short (`sign` mirrors the log shape): a break and RETEST of a level, a
rejection at the EDGE of a range, and a SWEEP of a range edge that closes back inside. Every scene ends
ON its trigger bar — the last candle is the one you would enter on — so nothing after the decision can
show which line was right.

Three injectors share the scene:

* `setup_scene` (figure only, m36-l1) draws the market level(s) plus the plan: entry, stop, target.
* `stop_choice` (m36-l3) draws the entry and three lettered candidate stops. The right one sits beyond
  the trigger's extreme by 0.4 of the recent average bar range; the distractors come from the noise the
  trigger itself printed (or the level line) and from further out (an older extreme beyond the whole
  setup, or a line half way to it that marks nothing).
* `target_choice` (m36-l2) draws the entry, the stop and three lettered candidate targets. The right one
  is the next opposing level; the distractors are lines short of it, where price never paused, or past
  it (an older extreme, or half way to it).

Which two distractors appear is drawn so the right line is the nearest, middle or furthest of the
three about equally often (see `_lettered`).

The scene is built from the rng BEFORE the label is read, so the candles have the same distribution for
every letter; the label only decides which letter names which line. Every candidate is inside the
candles' own price range, because a price line outside it is clipped off the chart by the renderers.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

import numpy as np

from tradeschool.exercises.charts.engine import build_series
from tradeschool.exercises.charts.patterns.base import (
    Annotation,
    Level,
    LevelGuard,
    PatternInjector,
    PatternResult,
)
from tradeschool.exercises.charts.patterns.common import (
    LEVEL_GRAZE,
    WARMUP,
    apply_level_guards,
    bounded_noise,
    clamp_close_inside,
    resolve_swing,
    shape_from_points,
    with_warmup,
)
from tradeschool.exercises.charts.types import Series

# A tier no other figure injector draws from, so a figure's level prices never coincide with another's.
_BASE_PRICES = (160.0, 640.0, 2450.0, 12400.0, 35500.0)
_KINDS = ("retest", "edge", "sweep")

_NOISE = 0.004
_PLATEAU = 0.020  # half-width of the flat at each test, so the smoothing keeps price against the line
_TEST_D = 0.008  # how far inside a level each test's body stops; the planted wick makes the contact
_ATR_BARS = 14
_MARGIN_ATR = 0.4  # the stop's margin beyond the invalidating extreme, in average bar ranges

# --- retest: offsets from the broken level (long frame) ---
_R_OLD_HIGH = 0.165  # where the chart starts: an older high above the whole setup
_R_BASE = -0.070  # the base the move started from: an older low under the whole setup
_R_COIL = (0.30, 0.42)  # the level tested as resistance
_R_BREAK = 0.52
_R_TOP = 0.125  # the prior high the impulse prints: the next opposing level
_R_TOP_F = 0.65
_R_ENTRY = 0.012  # the trigger's close, just back above the level
_R_PIERCE = 0.035  # how far the trigger's wick reaches through the level

# --- range (edge / sweep): offsets from the near edge (long frame: the support) ---
_G_HEIGHT = 0.100  # the far edge: the next opposing level
_G_OLD_HIGH = _G_HEIGHT + 0.045
_G_OLD_LOW = -0.050
_G_START = 0.21  # the range starts here; everything before is the drop and rally that built it
_G_FAR_TESTS = (0.28, 0.52, 0.76)
_G_NEAR_TESTS = (0.40, 0.64)
_G_ENTRY = {"edge": 0.025, "sweep": 0.015}
_G_PIERCE = 0.022  # the sweep's wick through the edge

CANDIDATES = ("line_a", "line_b", "line_c")


@dataclass
class Scene:
    """A built setup. Prices are rendered (guards applied); indices are FULL-series coords."""

    kind: str
    sign: float  # +1 long, -1 short
    series: Series
    close_full: np.ndarray
    trigger: int
    level: float  # the broken level (retest) or the near range edge
    far_edge: float | None  # the range's other edge (range scenes only)
    tip: float  # the trigger's extreme through or at the level
    entry: float
    target: float  # the next opposing level
    old_beyond_stop: float  # an older extreme on the stop side, beyond the whole setup
    old_beyond_target: float  # an older extreme on the target side, beyond the next opposing level
    atr: float
    guards: list[LevelGuard]

    def beyond(self, price: float, distance: float) -> float:
        """`distance` further from the trade's direction: lower for a long, higher for a short."""
        return price - self.sign * distance


def _coil(f: float, d: float) -> list[tuple[float, float]]:
    return [(f - _PLATEAU, d), (f + _PLATEAU, d)]


def _side(sign: float, against: bool) -> str:
    """The barrier kind of a line the trade leans on (`against=False`) or runs into (`against=True`)."""
    long_side = "resistance" if against else "support"
    short_side = "support" if against else "resistance"
    return long_side if sign > 0 else short_side


def _extreme(values: list[float], lo: int, hi: int, high: bool) -> float:
    window = values[lo:hi]
    return max(window) if high else min(window)


def build_scene(
    rng: np.random.Generator, n: int, kind: str | None = None, sign: float | None = None
) -> Scene:
    """Draw (or take) the scene kind and direction, then build it. Consumes the rng identically per kind."""
    picked_kind = _KINDS[int(rng.integers(0, len(_KINDS)))]
    picked_sign = 1.0 if bool(rng.integers(0, 2)) else -1.0
    kind = kind or picked_kind
    sign = sign if sign is not None else picked_sign
    base = float(rng.choice(_BASE_PRICES)) * float(rng.uniform(0.9, 1.1))
    trigger_v = n - 1
    if kind == "retest":
        pts: list[tuple[float, float]] = [
            (0.00, _R_OLD_HIGH),
            (0.03, _R_OLD_HIGH - 0.010),
            (0.13, _R_BASE),
            (0.16, _R_BASE),
            (0.23, -0.045),
            *_coil(_R_COIL[0], -_TEST_D),
            (0.36, -0.030),
            *_coil(_R_COIL[1], -_TEST_D),
            (0.47, -0.016),
            (_R_BREAK, 0.020),
            (0.57, 0.070),
            (_R_TOP_F - 0.015, _R_TOP),
            (_R_TOP_F + 0.015, _R_TOP),
            (0.74, 0.070),
            (0.84, 0.030),
            (0.93, 0.010),
            (1.00, 0.010),
        ]
        entry_d, tip_d = _R_ENTRY, -_R_PIERCE
    else:
        h = _G_HEIGHT
        pts = [
            (0.00, _G_OLD_HIGH),
            (0.03, _G_OLD_HIGH - 0.008),
            (0.12, _G_OLD_LOW),
            (0.14, _G_OLD_LOW),
            (_G_START, 0.030),
            *_coil(_G_FAR_TESTS[0], h - _TEST_D),
            (0.34, h / 2),
            *_coil(_G_NEAR_TESTS[0], _TEST_D),
            (0.46, h / 2),
            *_coil(_G_FAR_TESTS[1], h - _TEST_D),
            (0.58, h / 2),
            *_coil(_G_NEAR_TESTS[1], _TEST_D),
            (0.70, h / 2),
            *_coil(_G_FAR_TESTS[2], h - _TEST_D),
            (0.86, h * 0.5),
            (0.95, 0.012),
            (1.00, 0.012),
        ]
        entry_d = _G_ENTRY[kind]
        tip_d = -_G_PIERCE if kind == "sweep" else -LEVEL_GRAZE

    shape = shape_from_points([(f, sign * y) for f, y in pts], n)
    close_visible = base * np.exp(shape + bounded_noise(rng, n, amp=_NOISE))
    close_visible[trigger_v] = base * float(np.exp(sign * entry_d))
    level_price = round(base, 2)
    lean = _side(sign, against=False)  # the near level: support for a long
    if kind == "retest":
        clamp_close_inside(close_visible, level_price, lean, start=int((_R_BREAK + 0.05) * n))
    else:
        clamp_close_inside(close_visible, level_price, lean, start=int(_G_START * n))
    close_full = with_warmup(rng, close_visible, sigma=0.003)
    series = build_series(rng, close_full)

    t = trigger_v + WARMUP
    tip = round(base * float(np.exp(sign * tip_d)), 2)
    if sign > 0:
        series.low[t] = min(series.low[t], tip)
    else:
        series.high[t] = max(series.high[t], tip)

    guards: list[LevelGuard] = []
    against = _side(sign, against=True)
    if kind == "retest":
        pre_break = WARMUP + int((_R_BREAK - 0.07) * n)
        after_break = WARMUP + int((_R_BREAK + 0.05) * n)
        coil = tuple(
            WARMUP
            + resolve_swing(close_visible, int(f * n), "high" if sign > 0 else "low", w=int(_PLATEAU * n))
            + off
            for f in _R_COIL
            for off in (0, 1)
        )
        pull = (WARMUP + resolve_swing(close_visible, int(0.93 * n), "low" if sign > 0 else "high"),)
        guards += [
            # The level is resisted, broken, then defended: the same price guarded once per role.
            LevelGuard(level_price, against, tests=coil, no_breach=((WARMUP + int(0.20 * n), pre_break),)),
            LevelGuard(level_price, lean, tests=pull, no_breach=((after_break, t),)),
            # The trigger's wick is the extreme of everything since the break.
            LevelGuard(tip, lean, no_breach=((after_break, t),)),
        ]
        far_edge = None
    else:
        start = WARMUP + int(_G_START * n)
        far_price = round(base * float(np.exp(sign * _G_HEIGHT)), 2)
        near_tests = tuple(
            WARMUP
            + resolve_swing(close_visible, int(f * n), "low" if sign > 0 else "high", w=int(_PLATEAU * n))
            + off
            for f in _G_NEAR_TESTS
            for off in (0, 1)
        )
        far_tests = tuple(
            WARMUP
            + resolve_swing(close_visible, int(f * n), "high" if sign > 0 else "low", w=int(_PLATEAU * n))
            + off
            for f in _G_FAR_TESTS
            for off in (0, 1)
        )
        guards += [
            LevelGuard(level_price, lean, tests=near_tests, no_breach=((start, t),)),
            LevelGuard(far_price, against, tests=far_tests, no_breach=((start, len(close_full)),)),
        ]
        far_edge = far_price
    apply_level_guards(series, guards)

    w = WARMUP
    highs, lows = series.high, series.low
    atr = float(np.mean(np.asarray(highs[t - _ATR_BARS : t]) - np.asarray(lows[t - _ATR_BARS : t])))
    entry = series.close[t]
    if kind == "retest":
        top_lo = w + int(_R_BREAK * n)
        target = _extreme(highs if sign > 0 else lows, top_lo, t, sign > 0)
        base_hi = w + int(0.30 * n)
        old_stop = _extreme(lows if sign > 0 else highs, w, base_hi, sign < 0)
        old_target = _extreme(highs if sign > 0 else lows, w, w + int(0.08 * n), sign > 0)
    else:
        assert far_edge is not None
        target = far_edge
        old_stop = _extreme(lows if sign > 0 else highs, w, w + int(_G_START * n), sign < 0)
        old_target = _extreme(highs if sign > 0 else lows, w, w + int(0.08 * n), sign > 0)
    return Scene(
        kind=kind,
        sign=sign,
        series=series,
        close_full=close_full,
        trigger=t,
        level=level_price,
        far_edge=far_edge,
        tip=series.low[t] if sign > 0 else series.high[t],
        entry=entry,
        target=round(target, 2),
        old_beyond_stop=round(old_stop, 2),
        old_beyond_target=round(old_target, 2),
        atr=atr,
        guards=guards,
    )


def stop_price(scene: Scene) -> float:
    """Beyond the trigger's extreme by a fraction of the recent average bar range."""
    return round(scene.beyond(scene.tip, _MARGIN_ATR * scene.atr), 2)


def stop_candidates(scene: Scene) -> tuple[float, list[float], list[float]]:
    """The right stop, the distractors NEARER the entry, and the distractors FURTHER from it.

    Nearer: inside what the trigger already traded (half way through its wick), and on the level line
    itself; an edge rejection has no wick to speak of, so only the point half way back to the entry.
    Further: the older extreme beyond the whole setup (AT it, not past it: a line beyond every candle is
    clipped off the chart), and a line half way out to it that marks nothing — a fixed-distance stop.
    """
    right = stop_price(scene)
    if scene.kind == "edge":
        near = [(scene.entry + scene.level) / 2.0]
    else:
        near = [(scene.level + scene.tip) / 2.0, scene.level]
    far = [(right + scene.old_beyond_stop) / 2.0, scene.old_beyond_stop]
    return right, [round(v, 2) for v in near], [round(v, 2) for v in far]


def target_candidates(scene: Scene) -> tuple[float, list[float], list[float]]:
    """The next opposing level, two lines short of it where price never paused, and two past it."""
    right, entry = scene.target, scene.entry
    near = [entry + 0.25 * (right - entry), entry + 0.55 * (right - entry)]
    far = [(right + scene.old_beyond_target) / 2.0, scene.old_beyond_target]
    return right, [round(v, 2) for v in near], [round(v, 2) for v in far]


def _lettered(
    rng: np.random.Generator, target: str, candidates: tuple[float, list[float], list[float]]
) -> list[Level]:
    """Pick two distractors so the right line is nearest, middle or furthest equally often, then letter.

    With one fixed pair of distractors the right line was always the middle one, and "pick the middle"
    answered every question. A position the scene cannot offer (an edge has one nearer stop) is skipped.
    """
    right, near, far = candidates
    positions = []
    if len(far) >= 2:
        positions.append("nearest")
    if near and far:
        positions.append("middle")
    if len(near) >= 2:
        positions.append("furthest")
    position = positions[int(rng.integers(0, len(positions)))]
    if position == "nearest":
        distractors = far[:2]
    elif position == "furthest":
        distractors = near[:2]
    else:
        distractors = [near[int(rng.integers(0, len(near)))], far[int(rng.integers(0, len(far)))]]
    others = [c for c in CANDIDATES if c != target]
    order = rng.permutation(len(others))
    lines = [Level(price=right, label=target, kind="plan")]
    lines += [
        Level(price=p, label=others[int(i)], kind="plan") for p, i in zip(distractors, order, strict=True)
    ]
    # Published top to bottom, so the order of the payload says nothing about which letter is right.
    return sorted(lines, key=lambda lv: -lv.price)


def _result(scene: Scene, label: str, levels: list[Level]) -> PatternResult:
    return PatternResult(
        close_full=scene.close_full,
        warmup=WARMUP,
        label=label,
        annotations=[
            Annotation(index=scene.trigger, kind="low" if scene.sign > 0 else "high", label="trigger")
        ],
        levels=levels,
        level_guards=scene.guards,
        candles_full=scene.series,
    )


class StopChoiceInjector(PatternInjector):
    name: ClassVar[str] = "stop_choice"
    labels: ClassVar[tuple[str, ...]] = CANDIDATES
    hides_resolution: ClassVar[bool] = False  # the letters are on screen; the chart ends on the trigger
    indicator: ClassVar[str] = "none"

    def build(self, rng: np.random.Generator, n: int, target: str) -> PatternResult:
        if target not in CANDIDATES:  # pragma: no cover - guarded by the config validator
            raise ValueError(f"unknown stop_choice label {target!r}")
        scene = build_scene(rng, n)
        entry = Level(price=scene.entry, label="entry", kind="plan")
        return _result(scene, target, [entry, *_lettered(rng, target, stop_candidates(scene))])


class TargetChoiceInjector(PatternInjector):
    name: ClassVar[str] = "target_choice"
    labels: ClassVar[tuple[str, ...]] = CANDIDATES
    hides_resolution: ClassVar[bool] = False
    indicator: ClassVar[str] = "none"

    def build(self, rng: np.random.Generator, n: int, target: str) -> PatternResult:
        if target not in CANDIDATES:  # pragma: no cover - guarded by the config validator
            raise ValueError(f"unknown target_choice label {target!r}")
        scene = build_scene(rng, n)
        entry = Level(price=scene.entry, label="entry", kind="plan")
        stop = Level(price=stop_price(scene), label="stop", kind="plan")
        return _result(scene, target, [entry, stop, *_lettered(rng, target, target_candidates(scene))])


_FIGURE_SCENES = {"retest_long": ("retest", 1.0), "range_short": ("edge", -1.0), "sweep_long": ("sweep", 1.0)}


class SetupSceneInjector(PatternInjector):
    """Figure-only (m36-l1): one setup with its market level(s) and its plan lines."""

    name: ClassVar[str] = "setup_scene"
    labels: ClassVar[tuple[str, ...]] = tuple(_FIGURE_SCENES)
    hides_resolution: ClassVar[bool] = False
    indicator: ClassVar[str] = "none"

    def build(self, rng: np.random.Generator, n: int, target: str) -> PatternResult:
        kind, sign = _FIGURE_SCENES[target]
        scene = build_scene(rng, n, kind=kind, sign=sign)
        lean, against = _side(sign, against=False), _side(sign, against=True)
        if scene.far_edge is None:
            market = [Level(price=scene.level, label=lean, kind=lean)]
        elif scene.kind == "edge":
            # The near edge is not drawn: the stop sits a fraction of a bar beyond it, and two lines that
            # close collapse into one on the chart. The edge is still the candles' own, tested every swing.
            market = [Level(price=scene.far_edge, label=against, kind=against)]
        else:
            market = [
                Level(price=scene.level, label=lean, kind=lean),
                Level(price=scene.far_edge, label=against, kind=against),
            ]
        plan = [
            Level(price=scene.entry, label="entry", kind="plan"),
            Level(price=stop_price(scene), label="stop", kind="plan"),
        ]
        if scene.far_edge is None:  # in a range the target IS the far edge, already drawn as a level
            plan.append(Level(price=scene.target, label="target", kind="plan"))
        result = _result(scene, target, [*market, *plan])
        result.resolution_hint = sign
        return result
