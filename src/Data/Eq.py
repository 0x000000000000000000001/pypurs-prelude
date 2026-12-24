# pypurs: raw
def _ref_eq(r1):
    def _go(r2):
        return r1 == r2

    return _go


eqBooleanImpl = _ref_eq
eqIntImpl = _ref_eq
eqNumberImpl = _ref_eq
eqCharImpl = _ref_eq
eqStringImpl = _ref_eq


def eqArrayImpl(f):
    def _go1(xs):
        def _go2(ys):
            if len(xs) != len(ys):
                return False
            for x, y in zip(xs, ys, strict=False):
                if not f(x)(y):
                    return False
            return True

        return _go2

    return _go1
