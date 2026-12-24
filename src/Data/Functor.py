# pypurs: raw
def arrayMap(f):
    def _go(arr):
        return [f(x) for x in arr]

    return _go
