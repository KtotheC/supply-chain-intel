"""Exact arithmetic for the 24 pillars: every decision is made on Fractions, never on floats.

A float input is read through its shortest decimal repr (1.1 is 11/10, not 1.100000000000000088...), so
boundaries such as 1.10x, 22.5x or 0.75x never flip on binary rounding. Floats appear only in display values.
Growth rates are compared without roots: (end / begin) ^ (1/n) - 1 > r  is decided as  end / begin > (1 + r) ^ n."""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import math

OPS = ("gt", "ge", "lt", "le")
MAX_EXPONENT = 60   # |decimal exponent| allowed on input: 1e60 dwarfs any company figure, and Fraction(Decimal("1e999999999")) would hang


def _bounded(d):
    """Decimal d, refused when its exponent is outside +-MAX_EXPONENT (zero is always fine)."""
    if d and abs(d.adjusted()) > MAX_EXPONENT:
        raise ValueError(f"number out of range: {d!r}")
    return d


def exact(x):
    """int, str, Decimal, Fraction or float -> Fraction; None -> None. Bools, NaN, infinities, unparsable text and
    magnitudes beyond 10^+-MAX_EXPONENT raise ValueError or TypeError (callers turn that into IMPLAUSIBLE_INPUT)."""
    if x is None:
        return None
    if isinstance(x, bool):
        raise TypeError("a bool is not a number")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        if x and len(str(abs(x))) - 1 > MAX_EXPONENT:
            raise ValueError("number out of range")
        return Fraction(x)
    if isinstance(x, float):
        if not math.isfinite(x):
            raise ValueError(f"not a finite number: {x!r}")
        return Fraction(_bounded(Decimal(repr(x))))
    if isinstance(x, Decimal):
        if not x.is_finite():
            raise ValueError(f"not a finite number: {x!r}")
        return Fraction(_bounded(x))
    if isinstance(x, str):
        s = x.strip().replace(",", "").replace("_", "")
        try:
            d = Decimal(s)
        except ArithmeticError:
            raise ValueError(f"not a number: {x!r}") from None
        if not d.is_finite():
            raise ValueError(f"not a finite number: {x!r}")
        return Fraction(_bounded(d))
    raise TypeError(f"not a number: {type(x).__name__}")


def check(value, op, threshold):
    """value <op> threshold, exactly."""
    v, t = exact(value), exact(threshold)
    if v is None or t is None:
        raise ValueError("check needs a value and a threshold")
    if op == "gt": return v > t
    if op == "ge": return v >= t
    if op == "lt": return v < t
    if op == "le": return v <= t
    raise ValueError(f"unknown operator {op!r}")


def within(value, ge=None, le=None, gt=None, lt=None):
    """True when value satisfies every bound given (inclusive ge/le, exclusive gt/lt)."""
    v = exact(value)
    return all([ge is None or v >= exact(ge), le is None or v <= exact(le),
                gt is None or v > exact(gt), lt is None or v < exact(lt)])


def ratio(a, b):
    """a / b exactly; b must not be zero."""
    a, b = exact(a), exact(b)
    if b == 0:
        raise ZeroDivisionError("ratio with a zero denominator")
    return a / b


def mean(xs):
    xs = [exact(x) for x in xs]
    if not xs:
        raise ValueError("mean of nothing")
    return sum(xs, Fraction(0)) / len(xs)


def median(xs):
    xs = sorted(exact(x) for x in xs)
    if not xs:
        raise ValueError("median of nothing")
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def growth_factor(rate, years):
    """(1 + rate) ^ years exactly (years a whole number)."""
    if int(years) != years or years < 1:
        raise ValueError("years must be a positive whole number")
    return (1 + exact(rate)) ** int(years)


def cagr_check(begin, end, years, op, rate):
    """Is the compound annual growth from begin to end over `years` <op> rate? Exact, no roots.
    begin must be positive. For a non-negative end the comparison of (end/begin) with (1+rate)^years is
    equivalent to comparing the CAGR with rate because x -> x^(1/n) is increasing on [0, inf)."""
    b, e = exact(begin), exact(end)
    if b <= 0:
        raise ValueError("CAGR needs a positive starting value")
    if e < 0:
        raise ValueError("CAGR needs a non-negative ending value")
    return check(e / b, op, growth_factor(rate, years))


def cagr_display(begin, end, years):
    """The CAGR as a float, for display only (never for a decision)."""
    try:
        b, e = exact(begin), exact(end)
        v = float(e / b) ** (1.0 / years) - 1.0
    except (ArithmeticError, ValueError):
        return None
    return v if math.isfinite(v) else None


def round_half_up(x, places=2):
    """Decimal rounded half-up (scores are rounded this way before banding)."""
    if x is None:
        return None
    f = exact(x)
    sign = -1 if f < 0 else 1                       # ties go away from zero, as Decimal's ROUND_HALF_UP does
    n = math.floor(abs(f) * 10 ** places + Fraction(1, 2))
    return Decimal(sign * n).scaleb(-places).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def display(x, places=6):
    """A float for JSON display, rounded; None stays None, and so does a value too large for a float."""
    if x is None:
        return None
    try:
        v = float(exact(x))
    except OverflowError:
        return None
    return round(v, places) if math.isfinite(v) else None


def text(x):
    """An exact value as a string ("7/8", "22.5" when it terminates), for audit."""
    if x is None:
        return None
    f = exact(x)
    if f.denominator == 1:
        return str(f.numerator)
    d = f.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    if d == 1:   # a terminating decimal: write it out exactly
        return format(Decimal(f.numerator) / Decimal(f.denominator), "f")
    return f"{f.numerator}/{f.denominator}"
