# pypurs: raw
import math
import re


def showIntImpl(n):
    return str(n)


def _js_number_to_string(n):
    if math.isnan(n):
        return "NaN"
    if math.isinf(n):
        return "-Infinity" if n < 0 else "Infinity"
    if n == 0.0:
        return "0"
    a = abs(n)
    if 1e-6 <= a < 1e21:
        # Format shortest repr without scientific notation for JS [1e-6, 1e21) range
        s = repr(float(n))
        if "e" in s or "E" in s:
            sign = "-" if n < 0 else ""
            mant, exp_s = s.lstrip("-").lower().split("e")
            exp = int(exp_s)
            if "." in mant:
                whole, frac = mant.split(".")
            else:
                whole, frac = mant, ""
            digits = whole + frac
            dot_pos = len(whole) + exp
            if dot_pos <= 0:
                res = "0." + ("0" * (-dot_pos)) + digits
            elif dot_pos >= len(digits):
                res = digits + ("0" * (dot_pos - len(digits)))
            else:
                res = digits[:dot_pos] + "." + digits[dot_pos:]
            return sign + res
        if s.endswith(".0"):
            return s[:-2]
        return s
    s = repr(float(n))
    if "e" not in s and "E" not in s:
        s = f"{float(n):.16e}"
    # Strip leading zeros in exponent (e.g. 1e-07 -> 1e-7)
    s = re.sub(r"e([+-])0+(\d)", r"e\1\2", s.lower())
    s = re.sub(r"\.0+e", "e", s)
    return s


def showNumberImpl(n):
    s = _js_number_to_string(n)
    if s in ("NaN", "Infinity", "-Infinity") or "." in s or "e" in s:
        return s
    return s + ".0"


_CHAR_ESCAPES = {
    "\x07": "\\a",
    "\b": "\\b",
    "\f": "\\f",
    "\n": "\\n",
    "\r": "\\r",
    "\t": "\\t",
    "\v": "\\v",
}


def showCharImpl(c):
    code = ord(c[0])
    if code < 0x20 or code == 0x7F:
        esc = _CHAR_ESCAPES.get(c)
        if esc is not None:
            return f"'{esc}'"
        return f"'\\{code}'"
    if c in ("'", "\\"):
        return f"'\\{c}'"
    return f"'{c}'"


def showStringImpl(s):
    out = ['"']
    n = len(s)
    for i, c in enumerate(s):
        code = ord(c)
        if c in ('"', "\\"):
            out.append("\\" + c)
        elif code < 0x20 or code == 0x7F:
            esc = _CHAR_ESCAPES.get(c)
            if esc is not None:
                out.append(esc)
            else:
                empty = "\\&" if (i + 1 < n and "0" <= s[i + 1] <= "9") else ""
                out.append(f"\\{code}{empty}")
        else:
            out.append(c)
    out.append('"')
    return "".join(out)


def showArrayImpl(f):
    def _go(xs):
        return "[" + ",".join(f(x) for x in xs) + "]"

    return _go
