# pypurs: raw
def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def intSub(x):
    def _go(y):
        return _i32(x - y)

    return _go


def numSub(n1):
    def _go(n2):
        return n1 - n2

    return _go
