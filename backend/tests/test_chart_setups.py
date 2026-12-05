# SPDX-License-Identifier: AGPL-3.0-only
"""m36's lettered lines: the right stop/target is where the lesson says, and the letter leaks nothing.

`plan` lines are exempt from the level suite's corroboration rule (a stop the candles reached is a stop
that got hit), so this file is their contract, over hundreds of seeds of the exercise payload itself.
"""

from __future__ import annotations

from collections import Counter

import numpy as np
import pytest

from tradeschool.exercises.charts.patterns.setup_scene import (
    _PLAN_ROOMS,
    CANDIDATES,
    PLAN_LABELS,
    TARGET_LETTERS,
    build_scene,
)
from tradeschool.exercises.pattern_chart import PatternChartConfig, PatternChartGenerator, _instantiate

_SEEDS = 300
_N = 130
#: the smallest gap between any two drawn lines, as a fraction of price — below it two lines merge on
#: a phone-sized chart and the question stops being about reading the setup.
_MIN_GAP = 0.010


_STOPS = ["stop_choice", "spring_stop", "fib_stop", "squeeze_stop"]
_TARGETS = ["target_choice", "spring_target"]
_LETTERED = _STOPS + _TARGETS


def _config(injector: str, targets: list[str]) -> PatternChartConfig:
    choices = list(PLAN_LABELS) if injector == "trade_plan" else list(CANDIDATES)
    return PatternChartGenerator().parse_config(
        {
            "type": "pattern_chart",
            "prompt": {"en": "x", "es": "x"},
            "injector": injector,
            "n": _N,
            "targets": targets,
            "choices": choices,
        }
    )


def _lines(payload: dict[str, object]) -> dict[str, float]:
    levels = payload["levels"]
    assert isinstance(levels, list)
    return {str(lv["label"]): float(lv["price"]) for lv in levels}


def _series(payload: dict[str, object]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    s = payload["series"]
    assert isinstance(s, dict)
    return np.asarray(s["high"], float), np.asarray(s["low"], float), np.asarray(s["close"], float)


@pytest.mark.parametrize("injector", _LETTERED)
def test_every_line_is_on_the_chart_and_apart(injector: str) -> None:
    """Every line sits inside the candles' range (renderers clip the rest) and no two lines merge."""
    config = _config(injector, list(CANDIDATES))
    for seed in range(_SEEDS):
        _label, _ann, payload = _instantiate(config, seed)
        high, low, _close = _series(payload)
        prices = sorted(_lines(payload).values())
        assert low.min() <= prices[0] and prices[-1] <= high.max(), f"seed {seed}: a line is off the chart"
        gaps = np.diff(prices) / np.asarray(prices[1:])
        assert gaps.min() >= _MIN_GAP, f"seed {seed}: two lines {gaps.min():.4f} apart"


@pytest.mark.parametrize("injector", _LETTERED)
def test_the_letter_changes_nothing_but_the_letters(injector: str) -> None:
    """Same seed, different right letter: identical candles and the same set of prices."""
    for seed in range(60):
        payloads = [_instantiate(_config(injector, [letter]), seed)[2] for letter in CANDIDATES]
        first = payloads[0]
        for other in payloads[1:]:
            assert other["series"] == first["series"], f"seed {seed}: the candles depend on the letter"
            assert sorted(_lines(other).values()) == sorted(_lines(first).values())


@pytest.mark.parametrize("injector", _LETTERED)
def test_letters_and_positions_are_balanced(injector: str) -> None:
    """Each letter is the answer about a third of the time, and so is each position of the right line.

    Position = nearest, middle or furthest from the entry among the three lettered lines. With a fixed
    distractor pair the right line was always the middle one, which answered every question.
    """
    config = _config(injector, list(CANDIDATES))
    answers: Counter[str] = Counter()
    positions: Counter[int] = Counter()
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(config, seed)
        answers[label] += 1
        lines = _lines(payload)
        entry = lines["entry"]
        lettered = sorted((k for k in lines if k in CANDIDATES), key=lambda k: abs(lines[k] - entry))
        positions[lettered.index(label)] += 1
    assert all(80 <= answers[c] <= 120 for c in CANDIDATES), answers
    # An edge rejection has one nearer stop only, so "furthest" is rarer there; no position may dominate.
    assert all(0.18 <= positions[i] / _SEEDS <= 0.45 for i in range(3)), positions


@pytest.mark.parametrize("injector", ["stop_choice", "spring_stop", "fib_stop"])
def test_the_right_stop_is_beyond_the_trigger_and_untouched(injector: str) -> None:
    """Beyond the trigger's wick and never reached since the setup began; nearer lines sit in the trigger."""
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(_config(injector, list(CANDIDATES)), seed)
        high, low, close = _series(payload)
        lines = _lines(payload)
        stop, entry = lines[label], lines["entry"]
        others = [v for k, v in lines.items() if k in CANDIDATES and k != label]
        assert close[-1] == entry, f"seed {seed}: the entry is not the trigger's close"
        if stop < entry:
            assert stop < low[-1], f"seed {seed}: the long stop is not under the trigger's wick"
            assert (low[-40:] > stop).all(), f"seed {seed}: a recent candle traded through the stop"
        else:
            assert stop > high[-1], f"seed {seed}: the short stop is not over the trigger's wick"
            assert (high[-40:] < stop).all(), f"seed {seed}: a recent candle traded through the stop"
        for v in others:
            nearer = abs(v - entry) < abs(stop - entry)
            if nearer:  # inside what the trigger bar itself already traded
                assert low[-1] <= v <= high[-1], f"seed {seed}: a nearer stop at {v} is outside the trigger"
            else:  # past the right stop, on the same side of the entry
                assert (v - stop) * (stop - entry) > 0, f"seed {seed}: a further stop at {v} is misplaced"


@pytest.mark.parametrize("injector", _TARGETS)
def test_the_right_target_is_the_level_price_already_turned_at(injector: str) -> None:
    """The right target was reached before; distractors lie short of it or past it, never across the entry."""
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(_config(injector, list(CANDIDATES)), seed)
        high, low, _close = _series(payload)
        lines = _lines(payload)
        target, entry = lines[label], lines["entry"]
        long = target > entry
        reached = (high >= target * 0.999) if long else (low <= target * 1.001)
        assert reached[:-1].any(), f"seed {seed}: no candle ever reached the target"
        for k, v in lines.items():
            if k in CANDIDATES and k != label:
                assert (v - entry) * (target - entry) > 0, f"seed {seed}: a target on the stop side"


@pytest.mark.parametrize("kind", ["retest", "edge", "sweep", "fib", "squeeze"])
@pytest.mark.parametrize("sign", [1.0, -1.0])
def test_every_scene_is_a_setup_in_the_trade_direction(kind: str, sign: float) -> None:
    """Entry between the stop side and the target, with at least 1.5R to the next opposing level."""
    for seed in range(_SEEDS):
        scene = build_scene(np.random.default_rng(seed), _N, kind=kind, sign=sign)
        risk = (scene.entry - scene.tip) * sign
        reward = (scene.target - scene.entry) * sign
        assert risk > 0 and reward > 0, f"seed {seed}"
        assert reward / risk >= 1.5, f"seed {seed}: {reward / risk:.2f}R is not a setup worth drawing"


def test_the_squeeze_stop_is_beyond_the_band_and_its_distractors_inside_or_far() -> None:
    """m16: beyond the band's far edge; nearer lines are inside the band or on its broken edge."""
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(_config("squeeze_stop", list(CANDIDATES)), seed)
        high, low, _close = _series(payload)
        lines = _lines(payload)
        stop, entry = lines[label], lines["entry"]
        long = stop < entry
        band = slice(-int(0.5 * _N), -1)  # the band, the breakout bar excluded
        band_far = low[band].min() if long else high[band].max()
        assert (stop < band_far) if long else (stop > band_far), f"seed {seed}: the stop is inside the band"
        band_near = high[band].max() if long else low[band].min()
        for k, v in lines.items():
            if k not in CANDIDATES or k == label:
                continue
            if abs(v - entry) < abs(stop - entry):
                lo, hi = sorted((band_far, band_near))
                assert lo <= v <= hi * 1.001, f"seed {seed}: a nearer stop at {v} is outside the band"


def _plan(seed: int) -> tuple[str, dict[str, float]]:
    label, _ann, payload = _instantiate(_config("trade_plan", list(PLAN_LABELS)), seed)
    return label, _lines(payload)


def test_the_plan_label_names_one_stop_one_target_and_the_decision() -> None:
    """Six lettered lines and the entry; the label's letters exist, stop below and target above (long)."""
    for seed in range(_SEEDS):
        label, lines = _plan(seed)
        _, s, t, decision = label.split("_")
        assert set(lines) == {"entry", *CANDIDATES, *TARGET_LETTERS}, f"seed {seed}: {sorted(lines)}"
        entry, stop, target = lines["entry"], lines[f"line_{s}"], lines[f"line_{t}"]
        assert (stop - entry) * (target - entry) < 0, f"seed {seed}: stop and target on the same side"
        for group in (CANDIDATES, TARGET_LETTERS):
            same_side = {(lines[k] - entry) > 0 for k in group}
            assert len(same_side) == 1, f"seed {seed}: a group straddles the entry"
            prices = sorted([entry, *(lines[k] for k in group)])
            gaps = np.diff(prices) / np.asarray(prices[1:])
            assert gaps.min() >= _MIN_GAP, f"seed {seed}: two lines {gaps.min():.4f} apart"
        assert decision in ("go", "skip")


def test_the_decision_is_never_borderline() -> None:
    """Measured on the right lines: a trade pays 2.4R or more, a skip 1.4R or less — never near the 2R rule."""
    for seed in range(_SEEDS):
        label, lines = _plan(seed)
        _, s, t, decision = label.split("_")
        entry = lines["entry"]
        r = (lines[f"line_{t}"] - entry) / (entry - lines[f"line_{s}"])
        if decision == "go":
            assert r >= 2.4, f"seed {seed}: {r:.2f}R is too close to 2R for a trade"
        else:
            assert 0 < r <= 1.4, f"seed {seed}: {r:.2f}R is too close to 2R for a skip"


def test_the_plan_is_balanced() -> None:
    """Each decision about half the time; each right stop and target letter and position about a third."""
    decisions: Counter[str] = Counter()
    stop_pos: Counter[int] = Counter()
    target_pos: Counter[int] = Counter()
    for seed in range(_SEEDS):
        label, lines = _plan(seed)
        _, s, t, decision = label.split("_")
        decisions[decision] += 1
        entry = lines["entry"]
        for group, letter, counter in ((CANDIDATES, s, stop_pos), (TARGET_LETTERS, t, target_pos)):
            ranked = sorted(group, key=lambda k: abs(lines[k] - entry))
            counter[ranked.index(f"line_{letter}")] += 1
    assert all(0.4 <= decisions[d] / _SEEDS <= 0.6 for d in ("go", "skip")), decisions
    for counter in (stop_pos, target_pos):
        assert all(0.18 <= counter[i] / _SEEDS <= 0.45 for i in range(3)), counter


def test_the_rooms_separate_trades_from_skips() -> None:
    """Every kind and direction, both rooms: the scene-level R, not only the sampled exercises."""
    from tradeschool.exercises.charts.patterns.setup_scene import stop_price

    for decision, rooms in _PLAN_ROOMS.items():
        for kind in rooms:
            for sign in (1.0, -1.0):
                for seed in range(100):
                    scene = build_scene(np.random.default_rng(seed), _N, kind=kind, sign=sign, rooms=rooms)
                    r = (scene.target - scene.entry) / (scene.entry - stop_price(scene))
                    assert (r >= 2.4) if decision == "go" else (r <= 1.4), f"{decision} {kind} {sign} {seed}"
