# pypurs: raw
import math


def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def intDegree(x):
    return min(abs(x), 2147483647)


def intDiv(x):
    def _go(y):
        if y == 0:
            return 0
        if y > 0:
            return _i32(x // y)
        return _i32(-(x // -y))

    return _go


def intMod(x):
    def _go(y):
        if y == 0:
            return 0
        yy = -y if y < 0 else y
        return _i32(((x % yy) + yy) % yy)

    return _go


def numDiv(n1):
    def _go(n2):
        if n2 == 0.0:
            if n1 == 0.0 or math.isnan(n1) or math.isnan(n2):
                return math.nan
            sign = math.copysign(1.0, n1) * math.copysign(1.0, n2)
            return math.inf if sign > 0 else -math.inf
        return n1 / n2

    return _go
