# pypurs: raw
def intercalate(separator):
    def _go(xs):
        return separator.join(xs)

    return _go
