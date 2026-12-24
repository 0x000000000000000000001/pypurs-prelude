# pypurs: raw
def unsafeHas(label):
    def _go(rec):
        return label in rec

    return _go


def unsafeGet(label):
    def _go(rec):
        return rec[label]

    return _go


def unsafeSet(label):
    def _g1(value):
        def _g2(rec):
            copy = dict(rec)
            copy[label] = value
            return copy

        return _g2

    return _g1


def unsafeDelete(label):
    def _go(rec):
        copy = dict(rec)
        copy.pop(label, None)
        return copy

    return _go
