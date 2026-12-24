# pypurs: raw
def arrayBind(arr):
    def _go(f):
        out = []
        for x in arr:
            out.extend(f(x))
        return out

    return _go
