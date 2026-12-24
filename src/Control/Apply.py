# pypurs: raw
def arrayApply(fs):
    def _go(xs):
        return [f(x) for f in fs for x in xs]

    return _go
