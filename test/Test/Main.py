# pypurs: raw
import math


def testNumberShow(showNumber):
    def _run(_u=None):
        cases = [
            (0.0, "0.0"),
            (1.0, "1.0"),
            (-1.0, "-1.0"),
            (500.0, "500.0"),
            (1e10, "10000000000.0"),
            (1e10 + 0.5, "10000000000.5"),
            (-1e10, "-10000000000.0"),
            (-1e10 - 0.5, "-10000000000.5"),
            (1e21, "1e+21"),
            (1e-21, "1e-21"),
            (1.5e21, "1.5e+21"),
            (1.5e-10, "1.5e-10"),
            (math.nan, "NaN"),
            (math.inf, "Infinity"),
            (-math.inf, "-Infinity"),
        ]
        for val, expected in cases:
            actual = showNumber(val)
            if actual != expected:
                raise RuntimeError(f"For {val}, expected {expected}, got: {actual}.")

    return _run


def makeArray(length):
    return list(range(length))
