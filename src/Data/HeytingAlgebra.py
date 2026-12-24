# pypurs: raw
def boolConj(b1):
    def _go(b2):
        return b1 and b2

    return _go


def boolDisj(b1):
    def _go(b2):
        return b1 or b2

    return _go


def boolNot(b):
    return not b
