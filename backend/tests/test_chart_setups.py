# SPDX-License-Identifier: AGPL-3.0-only
"""m36's lettered lines: the right stop/target is where the lesson says, and the letter leaks nothing.

`plan` lines are exempt from the level suite's corroboration rule (a stop the candles reached is a stop
that got hit), so this file is their contract, over hundreds of seeds of the exercise payload itself.
"""

from __future__ import annotations

from collections import Counter

import numpy as np
import pytest

from tradeschool.exercises.charts.patterns.setup_scene import CANDIDATES, build_scene
from tradeschool.exercises.pattern_chart import PatternChartConfig, PatternChartGenerator, _instantiate

_SEEDS = 300
_N = 130
#: the smallest gap between any two drawn lines, as a fraction of price — below it two lines merge on
#: a phone-sized chart and the question stops being about reading the setup.
_MIN_GAP = 0.010


def _config(injector: str, targets: list[str]) -> PatternChartConfig:
    return PatternChartGenerator().parse_config(
        {
            "type": "pattern_chart",
            "prompt": {"en": "x", "es": "x"},
            "injector": injector,
            "n": _N,
            "targets": targets,
            "choices": list(CANDIDATES),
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


@pytest.mark.parametrize("injector", ["stop_choice", "target_choice"])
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


@pytest.mark.parametrize("injector", ["stop_choice", "target_choice"])
def test_the_letter_changes_nothing_but_the_letters(injector: str) -> None:
    """Same seed, different right letter: identical candles and the same set of prices."""
    for seed in range(60):
        payloads = [_instantiate(_config(injector, [letter]), seed)[2] for letter in CANDIDATES]
        first = payloads[0]
        for other in payloads[1:]:
            assert other["series"] == first["series"], f"seed {seed}: the candles depend on the letter"
            assert sorted(_lines(other).values()) == sorted(_lines(first).values())


@pytest.mark.parametrize("injector", ["stop_choice", "target_choice"])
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


def test_the_right_stop_is_beyond_the_trigger_and_untouched() -> None:
    """Beyond the trigger's wick and never reached since the setup began; nearer lines sit in the trigger."""
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(_config("stop_choice", list(CANDIDATES)), seed)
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


def test_the_right_target_is_the_level_price_already_turned_at() -> None:
    """The right target was reached before; distractors lie short of it or past it, never across the entry."""
    for seed in range(_SEEDS):
        label, _ann, payload = _instantiate(_config("target_choice", list(CANDIDATES)), seed)
        high, low, _close = _series(payload)
        lines = _lines(payload)
        target, entry = lines[label], lines["entry"]
        long = target > entry
        reached = (high >= target * 0.999) if long else (low <= target * 1.001)
        assert reached[:-1].any(), f"seed {seed}: no candle ever reached the target"
        for k, v in lines.items():
            if k in CANDIDATES and k != label:
                assert (v - entry) * (target - entry) > 0, f"seed {seed}: a target on the stop side"


@pytest.mark.parametrize("kind", ["retest", "edge", "sweep"])
@pytest.mark.parametrize("sign", [1.0, -1.0])
def test_every_scene_is_a_setup_in_the_trade_direction(kind: str, sign: float) -> None:
    """Entry between the stop side and the target, with at least 1.5R to the next opposing level."""
    for seed in range(_SEEDS):
        scene = build_scene(np.random.default_rng(seed), _N, kind=kind, sign=sign)
        risk = (scene.entry - scene.tip) * sign
        reward = (scene.target - scene.entry) * sign
        assert risk > 0 and reward > 0, f"seed {seed}"
        assert reward / risk >= 1.5, f"seed {seed}: {reward / risk:.2f}R is not a setup worth drawing"
