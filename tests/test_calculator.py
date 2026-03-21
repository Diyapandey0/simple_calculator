"""Unit tests for all calculator functions using pytest parametrization.
Each function has 3 parametrized cases, yielding 7 functions * 3 cases = 21 tests.
"""

import math
import pytest
from calculator.calculator import (
    squareNums,
    triNums,
    lazyCaterer,
    magicSquares,
    hypotenuse,
    celsius_to_fahrenheit,
    circle_area,
)


# ── squareNums ────────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "n, expected",
    [
        (3, 9),
        (5, 25),
        (10, 100),
    ],
)
def test_squareNums(n, expected):
    assert squareNums(n) == expected


# ── triNums ───────────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 1.0),
        (4, 10.0),
        (10, 55.0),
    ],
)
def test_triNums(n, expected):
    assert triNums(n) == expected


# ── lazyCaterer ───────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 1.0),
        (3, 7.0),
        (5, 16.0),
    ],
)
def test_lazyCaterer(n, expected):
    assert lazyCaterer(n) == expected


# ── magicSquares ──────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 1.0),
        (3, 15.0),
        (5, 65.0),
    ],
)
def test_magicSquares(n, expected):
    assert magicSquares(n) == expected


# ── hypotenuse ────────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 4, 5.0),
        (5, 12, 13.0),
        (8, 15, 17.0),
    ],
)
def test_hypotenuse(a, b, expected):
    assert hypotenuse(a, b) == pytest.approx(expected)


# ── celsius_to_fahrenheit ─────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "celsius, expected",
    [
        (0, 32.0),
        (100, 212.0),
        (-40, -40.0),
    ],
)
def test_celsius_to_fahrenheit(celsius, expected):
    assert celsius_to_fahrenheit(celsius) == pytest.approx(expected)


# ── circle_area ───────────────────────────────────────────────────────────────
@pytest.mark.parametrize(
    "radius, expected",
    [
        (1, math.pi),
        (2, 4 * math.pi),
        (5, 25 * math.pi),
    ],
)
def test_circle_area(radius, expected):
    assert circle_area(radius) == pytest.approx(expected)