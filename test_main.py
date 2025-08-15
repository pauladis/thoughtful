# test_main.py
import pytest
from main import sort

@pytest.mark.parametrize(
    "width,height,length,mass,expected",
    [
        # Neither heavy nor bulky
        (100, 100, 99, 19, "STANDARD"),
        (149, 1, 1, 10, "STANDARD"),
        (100, 100, 99, 0, "STANDARD"),

        # Heavy only (mass >= 20), not bulky
        (100, 100, 90, 20, "SPECIAL"),
        (120, 80, 80, 25, "SPECIAL"),

        # Bulky only by max dimension (>=150)
        (150, 10, 10, 10, "SPECIAL"),
        (200, 1, 1, 19, "SPECIAL"),

        # Bulky only by volume (>= 1000000)
        (100, 100, 100, 10, "SPECIAL"),
        (125, 80, 100, 19, "SPECIAL"),

        # Both heavy and bulky -> REJECTED
        (160, 10, 10, 20, "REJECTED"),
        (100, 100, 100, 30, "REJECTED"),

        # Boundary just-below checks
        (149, 149, 1, 19, "STANDARD"),
        (100, 100, 99, 19, "STANDARD"),
    ],
)
def test_sort_cases(width, height, length, mass, expected):
    assert sort(width, height, length, mass) == expected
