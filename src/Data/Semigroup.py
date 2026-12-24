# pypurs: raw
def concatString(s1):
    def _go(s2):
        return s1 + s2

    return _go


def concatArray(xs):
    def _go(ys):
        if not xs:
            return ys
        if not ys:
            return xs
        return xs + ys

    return _go
