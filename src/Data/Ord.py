# pypurs: raw
def _unsafe_compare_impl(lt):
    def _g1(eq):
        def _g2(gt):
            def _g3(x):
                def _g4(y):
                    if x < y:
                        return lt
                    if x == y:
                        return eq
                    return gt

                return _g4

            return _g3

        return _g2

    return _g1


ordBooleanImpl = _unsafe_compare_impl
ordIntImpl = _unsafe_compare_impl
ordNumberImpl = _unsafe_compare_impl
ordStringImpl = _unsafe_compare_impl
ordCharImpl = _unsafe_compare_impl


def ordArrayImpl(f):
    def _g1(xs):
        def _g2(ys):
            xlen = len(xs)
            ylen = len(ys)
            n = xlen if xlen < ylen else ylen
            for i in range(n):
                o = f(xs[i])(ys[i])
                if o != 0:
                    return o
            if xlen == ylen:
                return 0
            if xlen > ylen:
                return -1
            return 1

        return _g2

    return _g1
