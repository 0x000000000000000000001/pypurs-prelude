# pypurs: raw
def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def intAdd(x):
    def _go(y):
        return _i32(x + y)

    return _go


def intMul(x):
    def _go(y):
        return _i32(int(float(x) * float(y)))

    return _go


def numAdd(n1):
    def _go(n2):
        return n1 + n2

    return _go


def numMul(n1):
    def _go(n2):
        return n1 * n2

    return _go
