"""Opportunity pillars O1-O8 (spec: "The 24-pillar evaluation, version 1.0").

Pure functions, no I/O. Every pass/fail decision is exact (compare.py on Fractions); floats appear only in
display values. Each function returns a model.py record and never raises on missing or implausible data (it
returns NA with a reason code). Wrong types (a bool where a number belongs) are programmer errors and raise.

Precedence (brief): forecast gate (O6-O8), missing or implausible inputs other than price, a FAIL the definition
makes certain without the price, price problems, then the threshold.

O2 takes the quarterly history as its positional `history`; the record's history field lists the observations
actually used, so O2 has no separate provenance-history keyword."""
import datetime
from fractions import Fraction
from . import compare as C, config as K, model as M


class _Na(Exception):
    def __init__(self, code, msg=""):
        super().__init__(msg)
        self.code, self.msg = code, msg


_BIG, _TINY = Fraction(10) ** 100, Fraction(1, 10 ** 100)


def _ex(v):
    """A number as a Fraction (None stays None). Unparsable, non-finite or absurdly large or small values (compare
    refuses beyond 10^+-60; Fractions beyond 1e100 or below 1e-100 are refused here) raise _Na(IMPLAUSIBLE_INPUT)."""
    try:
        f = C.exact(v)
    except (ValueError, ArithmeticError):
        raise _Na("IMPLAUSIBLE_INPUT", f"{v!r} is not a usable number") from None
    if f is not None and f != 0 and not _TINY <= abs(f) <= _BIG:
        raise _Na("IMPLAUSIBLE_INPUT", f"{v!r} is outside the plausible range") from None
    return f


def _swing(v):
    """A working-capital swing as an exact number, or None when missing or unusable (it only sets a flag)."""
    try:
        return _ex(v)
    except _Na:
        return None


def _m(x):
    f = float(C.exact(x))
    a, s = abs(f), ("-" if f < 0 else "")
    if a >= 1e9:
        return f"{s}${a / 1e9:.2f}B"
    if a >= 1e6:
        return f"{s}${a / 1e6:.1f}M"
    if a >= 1000:
        return f"{s}${a:,.0f}"
    return f"{s}${a:,.2f}" if a == 0 or a >= 0.1 else f"{s}${a:.3g}"


def _pct(x):
    return f"{float(C.exact(x)) * 100:.1f}%"


def _na(pid, e, **kw):
    return M.na(pid, e.code, e.msg, **kw)


def _implausible(pid, kw, why="a value is out of range, not finite or too large or small to represent"):
    """IMPLAUSIBLE_INPUT for a ValueError/ArithmeticError escaping from compare (never-raise contract)."""
    return M.na(pid, "IMPLAUSIBLE_INPUT", why,
                **{k: v for k, v in kw.items() if k in ("as_of", "inputs", "history")})


def _price(pid, price, age, conflict):
    """Price problem as an _Na-style code or None."""
    return M.price_problem(price is not None, age, conflict)


def _price_msg(code, age):
    return {"NO_PRICE": "no price available",
            "PRICE_CONFLICT": "price sources conflict",
            "STALE_PRICE": f"price is {age} days old (limit {K.limit('price_max_age_days')})"
            if age is not None else "price age unknown"}[code]


def _date(d):
    """A date (datetimes are cut to the day); None stays None; an unparsable value raises ValueError."""
    if d is None:
        return None
    if isinstance(d, datetime.datetime):
        return d.date()
    if isinstance(d, datetime.date):
        return d
    return datetime.date.fromisoformat(str(d).strip()[:10])


def _date_or_none(d):
    try:
        return _date(d)
    except (ValueError, TypeError):
        return None


# ---------------------------------------------------------------- O1
def o1(price, ntm_eps, *, n_analysts=None, price_age_days=None, price_conflict=False,
       as_of=None, inputs=None, history=None):
    """Forward P/E = price / NTM consensus EPS < 18x. NTM EPS <= 0 fails without needing the price."""
    kw = dict(as_of=as_of, inputs=inputs, history=history, extra={"n_analysts": n_analysts})
    try:
        eps = _ex(ntm_eps)
        p = _ex(price)
        n = None if n_analysts is None else _ex(n_analysts)
        if eps is None or (n is not None and n < K.limit("o1_min_analysts")):
            return M.na("O1", "NO_CONSENSUS", "no next-twelve-month consensus EPS", **kw)
        if p is not None and p <= 0:
            return M.na("O1", "IMPLAUSIBLE_INPUT", f"price {p} is not positive", **kw)
        if eps <= 0:
            return M.result("O1", M.FAIL, explanation=f"NTM consensus EPS {_m(eps)} is not positive, so no "
                            "forward P/E can be below the limit", **kw)
        code = _price("O1", p, price_age_days, price_conflict)
        if code:
            return M.na("O1", code, _price_msg(code, price_age_days), **kw)
        pe = p / eps
        return M.decide("O1", pe, f"price {_m(p)} / NTM EPS {_m(eps)} = {float(pe):.1f}x vs limit "
                        f"{float(K.threshold('O1')):g}x", **kw)
    except _Na as e:
        return _na("O1", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O1", kw)


# ---------------------------------------------------------------- O2
def o2(current_ev, current_ebitda, history, *, structural_break_unsized=False, comparable_since=None,
       price_age_days=None, price_conflict=False, as_of=None, inputs=None):
    """Current EV/EBITDA below the median of the previous completed quarters (at most 20, at least 12 valid)."""
    kw = dict(as_of=as_of, inputs=inputs)
    nq, nmin = K.limit("o2_quarters"), K.limit("o2_min_valid_observations")
    try:
        if structural_break_unsized:
            return M.na("O2", "STRUCTURAL_BREAK_UNSIZED", "a major structural change is not sized, so older "
                        "quarters are not comparable", **kw)
        ebitda = _ex(current_ebitda)
        ev = _ex(current_ev)
        if ebitda is None:
            return M.na("O2", "TAG_MISSING", "current EBITDA is missing", **kw)
        items = list(history[-nq:]) if isinstance(history, (list, tuple)) else []
        try:
            since = _date(comparable_since)
        except (ValueError, TypeError):
            return M.na("O2", "STRUCTURAL_BREAK_UNSIZED", f"comparable_since {comparable_since!r} is not a "
                        "date, so the comparable window is not dated", **kw)
        if since is not None:
            # an item with no (readable) date cannot be shown to be after the break, so it is dropped
            items = [h for h in items if isinstance(h, dict) and (_date_or_none(h.get("date")) or datetime.date.min) >= since]
        obs, mults = [], []
        for h in items:
            if not isinstance(h, dict):
                continue
            try:
                hev, heb = _ex(h.get("ev")), _ex(h.get("ebitda"))
            except _Na:
                continue
            if hev is None or heb is None or heb <= 0:
                continue
            obs.append(dict(h))
            mults.append(hev / heb)
        kw["history"] = obs
        if len(obs) < nmin:
            return M.na("O2", "EBITDA_HISTORY_THIN", f"{len(obs)} valid comparable quarters, need {nmin}", **kw)
        med = C.median(mults)
        if med <= 0:
            return M.na("O2", "IMPLAUSIBLE_INPUT", f"median historical EV/EBITDA {float(med):.2f}x is not "
                        "positive", **kw)
        extra = {"n_valid": len(obs), "median_multiple": C.display(med)}
        if ebitda <= 0:
            return M.result("O2", M.FAIL, explanation=f"current EBITDA {_m(ebitda)} is not positive; EV/EBITDA "
                            "is not below history", extra=extra, **kw)
        if ev is not None and ev <= 0:
            return M.na("O2", "IMPLAUSIBLE_INPUT", f"enterprise value {_m(ev)} is not positive",
                        extra=extra, **kw)
        code = _price("O2", ev, price_age_days, price_conflict)
        if code:
            return M.na("O2", code, _price_msg(code, price_age_days), extra=extra, **kw)
        cur = ev / ebitda
        rel = cur / med
        extra["current_multiple"] = C.display(cur)
        return M.decide("O2", rel, f"current EV/EBITDA {float(cur):.1f}x vs median {float(med):.1f}x of "
                        f"{len(obs)} quarters = {float(rel):.2f}x of history (below 1.0 passes)",
                        extra=extra, **kw)
    except _Na as e:
        return _na("O2", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O2", kw)


# ---------------------------------------------------------------- O3
def o3(ttm_ocf, ttm_capex, market_cap, *, wc_swing=None, price_age_days=None, price_conflict=False,
       as_of=None, inputs=None, history=None):
    """TTM FCF yield = (OCF - capex) / market cap > 5%. Negative FCF fails without needing the price."""
    kw = dict(as_of=as_of, inputs=inputs, history=history)
    try:
        ocf, capex, mc = _ex(ttm_ocf), _ex(ttm_capex), _ex(market_cap)
        if ocf is None:
            return M.na("O3", "TAG_MISSING", "TTM operating cash flow is missing", **kw)
        if capex is None:
            return M.na("O3", "CAPEX_UNKNOWN", "TTM capital expenditure is unknown", **kw)
        if capex < 0:
            return M.na("O3", "IMPLAUSIBLE_INPUT", f"capex {_m(capex)} is negative (expected a positive "
                        "outflow)", **kw)
        if mc is not None and mc <= 0:
            return M.na("O3", "IMPLAUSIBLE_INPUT", f"market cap {_m(mc)} is not positive", **kw)
        fcf = ocf - capex
        flags = ["wc_swing"] if M.wc_swing_flag(_swing(wc_swing), ocf) else []
        note = "; working-capital swing is large against operating cash flow, so TTM FCF may be distorted" \
            if flags else ""
        kw["flags"] = flags
        kw["extra"] = {"ttm_fcf": C.display(fcf)}
        if fcf < 0:
            return M.result("O3", M.FAIL, explanation=f"TTM FCF {_m(fcf)} is negative{note}", **kw)
        code = _price("O3", mc, price_age_days, price_conflict)
        if code:
            return M.na("O3", code, _price_msg(code, price_age_days) + note, **kw)
        y = fcf / mc
        return M.decide("O3", y, f"TTM FCF {_m(fcf)} / market cap {_m(mc)} = {_pct(y)} vs limit "
                        f"{_pct(K.threshold('O3'))}{note}", **kw)
    except _Na as e:
        return _na("O3", e, **{k: v for k, v in kw.items() if k in ("as_of", "inputs", "history")})
    except (ValueError, ArithmeticError):
        return _implausible("O3", kw)


# ---------------------------------------------------------------- O4
def o4(n_firms, *, provider=True, as_of=None, inputs=None, history=None):
    """Analyst coverage <= 5 firms; a confirmed zero passes; no provider is NA."""
    kw = dict(as_of=as_of, inputs=inputs, history=history)
    if not provider or n_firms is None:
        return M.na("O4", "NO_ANALYST_PROVIDER", "no analyst-coverage provider, so coverage is unknown", **kw)
    try:
        n = _ex(n_firms)
    except (_Na, ValueError, ArithmeticError):
        n = None
    if n is None or n < 0 or n.denominator != 1:
        return M.na("O4", "IMPLAUSIBLE_INPUT", f"coverage count {str(n_firms)[:40]!r} is not a non-negative whole number", **kw)
    return M.decide("O4", n, f"{int(n)} active analyst firms vs limit {int(K.threshold('O4'))}"
                    + (" (confirmed zero)" if n == 0 else ""), **kw)


# ---------------------------------------------------------------- O5
def o5(float_usd, float_date, *, as_of, currency="USD", affiliate_data_complete=True, inputs=None, history=None):
    """Public float from the 10-K cover within [$20M, $500M] (inclusive); older than 456 days is NA."""
    as_of = _date_or_none(as_of)
    kw = dict(as_of=as_of, inputs=inputs, history=history)
    try:
        fl = _ex(float_usd)
        if fl is None:
            return M.na("O5", "NO_FLOAT_TAG", "no public float on the 10-K cover", **kw)
        if currency is not None and str(currency).upper() != "USD":
            return M.na("O5", "CURRENCY_MISMATCH", f"float is reported in {currency}, not USD", **kw)
        if not affiliate_data_complete:
            return M.na("O5", "AFFILIATE_DATA_INCOMPLETE", "affiliate holdings are incomplete, so the float "
                        "is unreliable", **kw)
        if fl < 0:
            return M.na("O5", "IMPLAUSIBLE_INPUT", f"float {_m(fl)} is negative", **kw)
        fd, ao = _date_or_none(float_date), as_of
        if fd is None or ao is None:
            return M.na("O5", "FLOAT_STALE", "float date or evaluation date unknown or unreadable, so its age "
                        "cannot be checked", **kw)
        age = (ao - fd).days
        if age < 0:
            return M.na("O5", "IMPLAUSIBLE_INPUT", f"float date {fd} is after the evaluation date {ao}", **kw)
        if age > K.limit("float_stale_days"):
            return M.na("O5", "FLOAT_STALE", f"float is {age} days old (limit {K.limit('float_stale_days')})",
                        **kw)
        rng = K.pillar("O5")["range"]
        ok = C.within(fl, ge=rng["ge"], le=rng["le"])
        return M.result("O5", M.PASS if ok else M.FAIL, value=fl, extra={"age_days": age},
                        explanation=f"public float {_m(fl)} ({age} days old) vs range {_m(rng['ge'])} to "
                        f"{_m(rng['le'])}", **kw)
    except _Na as e:
        return _na("O5", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O5", kw)


# ---------------------------------------------------------------- O6
def o6(internal_eps, consensus_eps, *, n_analysts, forecast_reviewed, periods_match=True, basis_match=True,
       forecast_drivers=None, as_of=None, inputs=None, history=None):
    """Internal EPS / consensus EPS - 1 >= 15%. forecast_drivers must cover the required list; None means not shown."""
    kw = dict(as_of=as_of, inputs=inputs, history=history)
    try:
        if internal_eps is None:
            return M.na("O6", "NO_FORECAST", "no internal forecast EPS", **kw)
        if forecast_drivers is None:      # the drivers were not shown: the forecast cannot be checked for completeness
            return M.na("O6", "NO_FORECAST", "the forecast drivers were not shown", **kw)
        if isinstance(forecast_drivers, dict):
            have = {k for k, v in forecast_drivers.items() if v is not None and v is not False}
        else:
            have = set(forecast_drivers)
        missing = [d for d in K.pillar("O6")["required_forecast_drivers"] if d not in have]
        if missing:
            return M.na("O6", "NO_FORECAST", "forecast does not model: " + ", ".join(missing), **kw)
        if not forecast_reviewed:
            return M.na("O6", "FORECAST_UNREVIEWED", "internal forecast has not been reviewed", **kw)
        ie = _ex(internal_eps)
        ce = _ex(consensus_eps)
        if ce is None:
            return M.na("O6", "NO_CONSENSUS", "no consensus EPS", **kw)
        if n_analysts is None or _ex(n_analysts) < K.limit("o6_min_analysts"):
            return M.na("O6", "CONSENSUS_THIN", f"{'unknown number of' if n_analysts is None else n_analysts} "
                        f"analysts, need {K.limit('o6_min_analysts')}", **kw)
        if not periods_match or not basis_match:
            return M.na("O6", "CONSENSUS_MISMATCH", "consensus fiscal period or accounting basis differs from "
                        "the internal forecast", **kw)
        if ce <= 0:
            return M.na("O6", "CONSENSUS_NONPOSITIVE", f"consensus EPS {_m(ce)} is not positive", **kw)
        gap = ie / ce - 1
        return M.decide("O6", gap, f"internal EPS {_m(ie)} vs consensus {_m(ce)} ({n_analysts} analysts) = "
                        f"{'+' if gap >= 0 else ''}{_pct(gap)} vs limit +{_pct(K.threshold('O6'))}",
                        review_status="reviewed", extra={"n_analysts": n_analysts}, **kw)
    except _Na as e:
        return _na("O6", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O6", kw)


# ---------------------------------------------------------------- O7
def o7(price, intrinsic_value, *, forecast_reviewed, price_age_days=None, price_conflict=False, bear=None,
       bull=None, dcf_ok=True, as_of=None, inputs=None, history=None):
    """Margin of safety = 1 - price / base-case intrinsic value >= 25%. IV <= 0 fails without the price."""
    kw = dict(as_of=as_of, inputs=inputs, history=history, extra={"bear": bear, "bull": bull})
    try:
        if intrinsic_value is None:
            return M.na("O7", "NO_FORECAST", "no intrinsic value (no forecast)", **kw)
        if not forecast_reviewed:
            return M.na("O7", "FORECAST_UNREVIEWED", "forecast behind the intrinsic value is not reviewed", **kw)
        if not dcf_ok:
            return M.na("O7", "DCF_INPUT_MISSING", "a DCF input is missing", **kw)
        kw["review_status"] = "reviewed"
        iv = _ex(intrinsic_value)
        if iv <= 0:
            return M.result("O7", M.FAIL, explanation=f"intrinsic value {_m(iv)} is not positive", **kw)
        p = _ex(price)
        if p is not None and p <= 0:
            return M.na("O7", "IMPLAUSIBLE_INPUT", f"price {_m(p)} is not positive", **kw)
        code = _price("O7", p, price_age_days, price_conflict)
        if code:
            return M.na("O7", code, _price_msg(code, price_age_days), **kw)
        mos = 1 - p / iv
        return M.decide("O7", mos, f"price {_m(p)} vs intrinsic value {_m(iv)} = margin of safety "
                        f"{_pct(mos)} vs limit {_pct(K.threshold('O7'))}", **kw)
    except _Na as e:
        return _na("O7", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O7", kw)


# ---------------------------------------------------------------- O8
def expected_return(price0, price5, dividends=0):
    """Annualised five-year expected return as a float, for display only."""
    return C.cagr_display(price0, C.exact(price5) + C.exact(dividends), K.valuation("horizon_years"))


def _div_total(dividends):
    if dividends is None:
        raise _Na("DCF_INPUT_MISSING", "dividend forecast is missing (use 0 for a confirmed non-payer)")
    if isinstance(dividends, (list, tuple)):
        if len(dividends) > K.valuation("horizon_years"):
            raise _Na("IMPLAUSIBLE_INPUT", f"{len(dividends)} yearly dividends given, at most "
                      f"{K.valuation('horizon_years')} allowed")
        vals = [_ex(d) for d in dividends]
        if any(v is None for v in vals):
            raise _Na("DCF_INPUT_MISSING", "a yearly dividend is missing")
        total = sum(vals, C.exact(0))
    else:
        total = _ex(dividends)
    if total < 0:
        raise _Na("IMPLAUSIBLE_INPUT", f"dividends {_m(total)} are negative")
    return total


def _o8_core(price0, price5_fn, dividends, *, forecast_reviewed, price_age_days, price_conflict, as_of, inputs,
             history):
    kw = dict(as_of=as_of, inputs=inputs, history=history)
    try:
        if not forecast_reviewed:
            return M.na("O8", "FORECAST_UNREVIEWED", "forecast behind the year-five price is not reviewed", **kw)
        p5, exit_pe, extra = price5_fn()
        total = _div_total(dividends)
        p0 = _ex(price0)
        if p0 is not None and p0 <= 0:
            return M.na("O8", "IMPLAUSIBLE_INPUT", f"price {_m(p0)} is not positive", **kw)
        kw["review_status"] = "reviewed"
        extra.update(price_5=C.display(p5), dividends_total=C.display(total))
        years = K.valuation("horizon_years")
        end = p5 + total
        basis = (f"year-five price {_m(p5)}" + (f" ({float(exit_pe):.1f}x exit P/E)" if exit_pe is not None else "")
                 + f" + dividends {_m(total)}")
        if end == 0:
            kw["extra"] = extra
            return M.result("O8", M.FAIL, value=-1, explanation=f"{basis} is zero, so the return is -100%", **kw)
        code = _price("O8", p0, price_age_days, price_conflict)
        if code:
            kw["extra"] = extra
            return M.na("O8", code, _price_msg(code, price_age_days), **kw)
        factor = end / p0
        thr = K.threshold("O8")
        ok = C.cagr_check(p0, end, years, K.op("O8"), thr)
        extra["growth_factor"] = C.text(factor)
        kw["extra"] = extra
        cagr = C.cagr_display(p0, end, years)
        shown = "not displayable" if cagr is None else f"{cagr * 100:.1f}%"
        return M.result("O8", M.PASS if ok else M.FAIL, value=cagr, display_only=True, explanation=
                        f"{basis} vs price today {_m(p0)}: {float(factor):.2f}x in {int(years)} years = "
                        f"{shown} a year vs limit {_pct(thr)}", **kw)
    except _Na as e:
        return _na("O8", e, **kw)
    except (ValueError, ArithmeticError):
        return _implausible("O8", kw)


def o8(price0, eps5, median_exit_pe, dividends, *, forecast_reviewed, price_age_days=None,
       price_conflict=False, as_of=None, inputs=None, history=None):
    """Five-year expected return > 15% a year; year-five price = max(0, EPS5 x min(median exit P/E, 18))."""
    def p5():
        if median_exit_pe is None:
            raise _Na("NO_PE_HISTORY", "no historical P/E to set an exit multiple")
        med = _ex(median_exit_pe)
        if med <= 0:
            raise _Na("IMPLAUSIBLE_INPUT", f"median exit P/E {float(med):.1f} is not positive")
        e5 = _ex(eps5)
        if e5 is None:
            raise _Na("DCF_INPUT_MISSING", "year-five EPS is missing")
        pe = min(med, K.valuation("exit_pe_cap"))
        return max(C.exact(0), e5 * pe), pe, {"exit_pe": C.display(pe)}
    return _o8_core(price0, p5, dividends, forecast_reviewed=forecast_reviewed, price_age_days=price_age_days,
                    price_conflict=price_conflict, as_of=as_of, inputs=inputs, history=history)


def o8_from_prices(price0, price5, dividends=0, *, forecast_reviewed=True, price_age_days=None,
                   price_conflict=False, as_of=None, inputs=None, history=None):
    """O8 from an explicit year-five price (used by the worked examples)."""
    def p5():
        v = _ex(price5)
        if v is None:
            raise _Na("DCF_INPUT_MISSING", "year-five price is missing")
        return max(C.exact(0), v), None, {}
    return _o8_core(price0, p5, dividends, forecast_reviewed=forecast_reviewed, price_age_days=price_age_days,
                    price_conflict=price_conflict, as_of=as_of, inputs=inputs, history=history)


EVALUATORS = {"O1": o1, "O2": o2, "O3": o3, "O4": o4, "O5": o5, "O6": o6, "O7": o7, "O8": o8}
