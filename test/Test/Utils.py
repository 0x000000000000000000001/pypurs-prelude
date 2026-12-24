# pypurs: raw
def throwErr(msg):
    def _run(_u=None):
        raise RuntimeError(msg)

    return _run
