"""Financial-health pillars F1-F8 (spec: "The 24-pillar evaluation, version 1.0").

Pure functions on already-gathered annual rows (oldest -> newest); no I/O, no network. Every pass/fail decision
is exact (compare.py on Fractions); floats appear only in display values. Each function returns a model.py
record and never raises on missing or implausible data (it returns NA with a reason code). Wrong types (a bool
where a number belongs) are programmer errors and raise.

Decision precedence (v1.0, brief): missing or implausible inputs other than price, then a FAIL that the
definition makes certain without the price, then price problems, then the threshold."""
from decimal import Decimal
from . import compare as C, config as K, model as M

_MAX = 10 ** 60          # no dollar, share or ratio input is plausibly larger; also keeps float display finite
_MAX_EXP = 400           # a decimal string with a bigger exponent is rejected before it is expanded (exponent bomb)


class _Na(Exception):
    def __init__(self, code, msg=""):
        super().__init__(msg)
        self.code, self.msg = code, msg


def _ex(v):
    """Exact value, None stays None; unparsable, non-finite or absurdly large/small input is IMPLAUSIBLE_INPUT,
    a bool raises."""
    try:
        if isinstance(v, (str, Decimal)):
            d = v if isinstance(v, Decimal) else Decimal(v.strip().replace(",", "").replace("_", ""))
            if d.is_finite() and d != 0 and abs(d.adjusted()) > _MAX_EXP:
                raise ValueError("exponent out of range")
        f = C.exact(v)
        if f is not None and (abs(f) > _MAX or (f != 0 and abs(f) < 1 / _MAX)):
            raise ValueError("magnitude out of range")
        return f
    except (ValueError, ArithmeticError):
        raise _Na("IMPLAUSIBLE_INPUT", f"{str(v)[:40]!r} is not a usable number") from None


def _overflow(pid, c):
    return M.na(pid, "IMPLAUSIBLE_INPUT", "a value is out of range, unparsable or not finite, or a computed value is too large or too small to represent", **c)


def _rows(rows, n):
    if rows is None or not isinstance(rows, (list, tuple)) or len(rows) < n:
        have = len(rows) if isinstance(rows, (list, tuple)) else 0
        raise _Na("FY_HISTORY_SHORT", f"needs {n} annual rows, have {have}")
    return list(rows[-n:])


def _get(row, key):
    if not isinstance(row, dict):
        raise _Na("TAG_MISSING", f"annual row is not a mapping (needs {key})")
    return row.get(key)


def _m(x):
    f = float(C.exact(x))
    a = abs(f)
    s = "-" if f < 0 else ""
    if a >= 1e9:
        return f"{s}${a / 1e9:.2f}B"
    if a >= 1e6:
        return f"{s}${a / 1e6:.1f}M"
    return f"{s}${a:,.0f}"


def _dp(x, refs=(), places=1, scale=1, maxp=8):
    """x * scale rounded to `places` decimals, with more places added until the rounded text does not land on a
    reference value (a threshold) that x itself is not equal to: an explanation never says "22.5x < 22.5x"."""
    v = C.exact(x) * scale
    rs = [C.exact(r) * scale for r in refs]
    q = round(v, places)
    d = places
    while d < maxp and not all(v == r or q != r for r in rs):
        d += 1
        q = round(v, d)
    return f"{float(q):.{d}f}"


def _ps(x, refs=()):
    t = _dp(x, refs, 2)
    return f"${t}"


def _pct(x, refs=()):
    return _dp(x, refs, 1, 100) + "%"


def _cagr_txt(shown, pid):
    """The CAGR for an explanation; None (too large or small to display as a float) is said plainly."""
    return "not displayable (see growth_factor)" if shown is None else _pct(shown, [K.threshold(pid)])


def _fcf_rows(rows):
    """Annual FCF = OCF - capex for each row (capex a positive outflow)."""
    out = []
    for r in rows:
        ocf, capex = _get(r, "ocf"), _get(r, "capex")
        if ocf is None:
            raise _Na("TAG_MISSING", "operating cash flow missing in a year")
        if capex is None:
            raise _Na("CAPEX_UNKNOWN", "capex not reported for a year (never treated as zero)")
        o, c = _ex(ocf), _ex(capex)
        if c < 0:
            raise _Na("IMPLAUSIBLE_INPUT", "negative capex (capex is a positive outflow)")
        out.append(o - c)
    return out


def _swing(wc_swing, ocf0, flags):
    """Add the wc_swing flag; return the explanation clause."""
    wc_swing = _ex(wc_swing)
    if M.wc_swing_flag(wc_swing, ocf0):
        flags.append("wc_swing")
        return (f" Working-capital swing {_m(wc_swing)} is over "
                f"{_pct(K.limit('wc_swing_flag_pct_of_ocf'))} of FY0 operating cash flow {_m(ocf0)}: "
                f"wc_swing flag (score stays on plain values).")
    return ""


def _price_gate(pid, market_cap, price_age_days, price_conflict, c, expl=""):
    code = M.price_problem(market_cap is not None, price_age_days, price_conflict)
    if code:
        why = {"NO_PRICE": "no market cap", "PRICE_CONFLICT": "price sources conflict",
               "STALE_PRICE": f"price age {price_age_days} days"}[code]
        return M.na(pid, code, f"{why}; {expl}".strip("; "), **c)
    return None


def _common(as_of, inputs, history):
    return dict(as_of=as_of, inputs=inputs, history=history)


def f1(market_cap, net_income, *, price_age_days=None, price_conflict=False, as_of=None, inputs=None, history=None):
    """Five-year normalized P/E = market cap / average annual net income (FY-4..FY0); pass < 22.5x."""
    c = _common(as_of, inputs, history)
    try:
        rows = _rows(net_income, 5)
        if any(v is None for v in rows):
            raise _Na("TAG_MISSING", "net income missing in a year")
        ni = [_ex(v) for v in rows]
        mc = _ex(market_cap)
        if mc is not None and mc <= 0:
            raise _Na("IMPLAUSIBLE_INPUT", "market cap is not positive")
        avg = C.mean(ni)
        if avg <= 0:
            return M.result("F1", M.FAIL, explanation=f"5-yr average net income {_m(avg)} is not positive, so no "
                            f"meaningful P/E: fails whatever the price.", **c)
        g = _price_gate("F1", mc, price_age_days, price_conflict, c, f"5-yr average net income {_m(avg)}")
        if g:
            return g
        pe = mc / avg
        return M.decide("F1", pe, f"5-yr average net income {_m(avg)}; market cap {_m(mc)}; P/E {_dp(pe, [K.threshold('F1')])}x "
                        f"{'<' if C.check(pe, 'lt', K.threshold('F1')) else '>='} {float(K.threshold('F1')):g}x", **c)
    except _Na as e:
        return M.na("F1", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F1", c)


def f2(rows, *, as_of=None, inputs=None, history=None):
    """Five-year ROIC = mean NOPAT / mean invested capital; pass > 12%."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(rows, 5)
        oi, eq, debt, cash, pre, tax = [], [], [], [], [], []
        for r in rs:
            for key in ("operating_income", "equity", "cash_and_investments"):
                if _get(r, key) is None:
                    raise _Na("TAG_MISSING", f"{key} missing in a year")
        for r in rs:
            if _get(r, "debt") is None:
                raise _Na("DEBT_UNKNOWN", "interest-bearing debt missing in a year")
        for r in rs:
            oi.append(_ex(r["operating_income"])); eq.append(_ex(r["equity"]))
            debt.append(_ex(r["debt"])); cash.append(_ex(r["cash_and_investments"]))
            pre.append(_ex(r.get("pretax_income"))); tax.append(_ex(r.get("income_tax")))
        if any(d < 0 for d in debt) or any(x < 0 for x in cash):
            raise _Na("IMPLAUSIBLE_INPUT", "negative debt or cash")
        flags = []
        if all(v is not None for v in pre + tax) and sum(pre) > 0 and sum(tax) > 0:
            t = min(max(sum(tax) / sum(pre), K.tax("min")), K.tax("max"))
            tax_txt = f"normalized tax rate {_pct(t)} (5-yr tax / pre-tax, clamped)"
        else:
            t = K.tax("default")
            flags.append("tax_default")
            tax_txt = f"default tax rate {_pct(t)} (tax data missing or not positive)"
        nopat = [x * (1 - t) for x in oi]
        ic = [e + d - k for e, d, k in zip(eq, debt, cash)]
        mic, mn = C.mean(ic), C.mean(nopat)
        ex = dict(tax_rate=C.display(t), nopat=[C.display(x) for x in nopat], invested_capital=[C.display(x) for x in ic],
                  mean_invested_capital=C.display(mic))
        gross = C.mean([e + d for e, d in zip(eq, debt)])
        ex["roic_cash_in"] = C.display(mn / gross) if gross > 0 else None
        if mic <= 0:
            return M.na("F2", "IC_NONPOSITIVE", f"5-yr mean invested capital {_m(mic)} is not positive (cash-rich); "
                        f"ROIC not meaningful. Latest-year IC {_m(ic[-1])}.", flags=flags, extra=ex, **c)
        roic = mn / mic
        return M.decide("F2", roic, f"5-yr mean NOPAT {_m(mn)}; 5-yr mean invested capital {_m(mic)}; {tax_txt}; "
                        f"ROIC {_pct(roic, [K.threshold('F2')])} {'>' if C.check(roic, 'gt', K.threshold('F2')) else '<='} "
                        f"{_pct(K.threshold('F2'))}", flags=flags, extra=ex, **c)
    except _Na as e:
        return M.na("F2", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F2", c)


def f3(shares, *, split_resolved=True, shares_stale=False, as_of=None, inputs=None, history=None):
    """Share dilution = FY-5 -> FY0 share-count CAGR; pass < 2% a year (negative passes)."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(shares, 6)
        if not split_resolved:
            raise _Na("SPLIT_UNRESOLVED", "a share-count jump is not explained by a split")
        if shares_stale:
            raise _Na("SHARES_STALE", "latest share count is stale")
        b, e = rs[0], rs[-1]
        if b is None or e is None:
            raise _Na("TAG_MISSING", "share count missing at FY-5 or FY0")
        b, e = _ex(b), _ex(e)
        if b <= 0 or e <= 0:
            raise _Na("IMPLAUSIBLE_INPUT", "share count is not positive")
        ok = C.cagr_check(b, e, 5, K.op("F3"), K.threshold("F3"))
        cg = C.cagr_display(b, e, 5)
        shown = K.threshold("F3") if e / b == C.growth_factor(K.threshold("F3"), 5) else cg
        return M.result("F3", M.PASS if ok else M.FAIL, value=cg, display_only=True, extra=dict(growth_factor=C.text(e / b)),
                        explanation=f"shares {float(b):,.0f} -> {float(e):,.0f} over 5 years; CAGR {_cagr_txt(shown, 'F3')} "
                        f"{'<' if ok else '>='} {_pct(K.threshold('F3'))} a year", **c)
    except _Na as e:
        return M.na("F3", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F3", c)


def f4(rows, *, split_resolved=True, wc_swing=None, as_of=None, inputs=None, history=None):
    """FCF per share growth = FCF/share FY0 - FCF/share FY-5; pass if > 0 and FY0 value > 0."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(rows, 6)
        if not split_resolved:
            raise _Na("SPLIT_UNRESOLVED", "share counts are not on one split basis")
        ends = [rs[0], rs[-1]]
        fcf = _fcf_rows(ends)
        sh = []
        for r in ends:
            s = _get(r, "diluted_shares")
            if s is None:
                raise _Na("TAG_MISSING", "diluted shares missing at FY-5 or FY0")
            s = _ex(s)
            if s <= 0:
                raise _Na("IMPLAUSIBLE_INPUT", "diluted share count is not positive")
            sh.append(s)
        then, now = fcf[0] / sh[0], fcf[1] / sh[1]
        diff = now - then
        flags = []
        sw = _swing(wc_swing, _ex(_get(rs[-1], "ocf")), flags)
        ok = C.check(diff, K.op("F4"), K.threshold("F4")) and now > 0
        return M.result("F4", M.PASS if ok else M.FAIL, value=diff, flags=flags,
                        extra=dict(fcf_per_share_now=C.display(now), fcf_per_share_then=C.display(then)),
                        explanation=f"FCF/share {_ps(then)} (FY-5) -> {_ps(now)} (FY0), change {_ps(diff, [0])}"
                        + ("" if now > 0 else "; FY0 FCF/share is not positive") + "." + sw, **c)
    except _Na as e:
        return M.na("F4", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F4", c)


def f5(rows, *, split_resolved=True, as_of=None, inputs=None, history=None):
    """EPS growth = diluted EPS FY0 - FY-5; pass if > 0 and FY0 EPS > 0; EPS must match NI / shares within 5%."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(rows, 6)
        if not split_resolved:
            raise _Na("SPLIT_UNRESOLVED", "share counts are not on one split basis")
        eps = []
        tol = K.limit("eps_consistency_tolerance")
        picked = []
        for label, r in (("FY-5", rs[0]), ("FY0", rs[-1])):     # missing data is reported before any inconsistency
            e, ni, sh = _get(r, "eps_diluted"), _get(r, "net_income"), _get(r, "diluted_shares")
            if e is None or ni is None or sh is None:
                raise _Na("TAG_MISSING", f"EPS, net income or diluted shares missing at {label}")
            picked.append((label, _ex(e), _ex(ni), _ex(sh)))
        for label, e, ni, sh in picked:
            if sh <= 0:
                raise _Na("IMPLAUSIBLE_INPUT", "diluted share count is not positive")
            implied = ni / sh
            if abs(e - implied) > tol * abs(implied):
                raise _Na("EPS_INCONSISTENT", f"{label} reported EPS {_ps(e)} vs net income / diluted shares "
                          f"{_ps(implied)} differ by more than {_pct(tol)}")
            eps.append(e)
        diff = eps[1] - eps[0]
        ok = C.check(diff, K.op("F5"), K.threshold("F5")) and eps[1] > 0
        return M.result("F5", M.PASS if ok else M.FAIL, value=diff,
                        extra=dict(eps_now=C.display(eps[1]), eps_then=C.display(eps[0])),
                        explanation=f"diluted EPS {_ps(eps[0])} (FY-5) -> {_ps(eps[1])} (FY0), change {_ps(diff, [0])}"
                        + ("" if eps[1] > 0 else "; FY0 EPS is not positive") + ".", **c)
    except _Na as e:
        return M.na("F5", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F5", c)


def f6(revenue, *, recast=False, acquisition_driven=False, currency_mismatch=False,
       as_of=None, inputs=None, history=None):
    """Revenue CAGR FY-5 -> FY0; pass > 5% a year."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(revenue, 6)
        if recast:
            raise _Na("REVENUE_RECAST", "endpoints are on different bases (recast revenue)")
        if currency_mismatch:
            raise _Na("CURRENCY_MISMATCH", "revenue endpoints are in different currencies")
        b, e = rs[0], rs[-1]
        if b is None or e is None:
            raise _Na("TAG_MISSING", "revenue missing at FY-5 or FY0")
        b, e = _ex(b), _ex(e)
        if b <= 0 or e < 0:
            raise _Na("IMPLAUSIBLE_INPUT", "revenue start is not positive or end is negative")
        ok = C.cagr_check(b, e, 5, K.op("F6"), K.threshold("F6"))
        cg = C.cagr_display(b, e, 5)
        shown = K.threshold("F6") if e / b == C.growth_factor(K.threshold("F6"), 5) else cg
        flags = ["acquisition_driven"] if acquisition_driven else []
        return M.result("F6", M.PASS if ok else M.FAIL, value=cg, display_only=True, flags=flags,
                        extra=dict(growth_factor=C.text(e / b)),
                        explanation=f"revenue {_m(b)} -> {_m(e)} over 5 years; CAGR {_cagr_txt(shown, 'F6')} "
                        f"{'>' if ok else '<='} {_pct(K.threshold('F6'))} a year"
                        + ("; growth may come from acquisitions (flagged, not corrected)" if acquisition_driven else ""),
                        **c)
    except _Na as e:
        return M.na("F6", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F6", c)


def f7(long_term_debt, rows, *, total_debt=None, wc_swing=None, as_of=None, inputs=None, history=None):
    """Debt coverage = long-term debt / five-year average FCF; pass < 4x. Average FCF <= 0 fails."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(rows, 5)
        fcf = _fcf_rows(rs)
        debt = _ex(long_term_debt)
        td = _ex(total_debt)
        if (debt is not None and debt < 0) or (td is not None and td < 0):
            raise _Na("IMPLAUSIBLE_INPUT", "negative debt")
        avg = C.mean(fcf)
        flags = []
        sw = _swing(wc_swing, _ex(_get(rs[-1], "ocf")), flags)
        ex = dict(avg_fcf=C.display(avg))
        if td is not None and avg > 0:
            ex["total_debt_coverage"] = C.display(td / avg)
        if avg <= 0:
            return M.result("F7", M.FAIL, flags=flags, extra=ex, explanation=f"5-yr average FCF {_m(avg)} is not "
                            f"positive, so debt cannot be covered from cash flow." + sw, **c)
        if debt is None:
            raise _Na("DEBT_UNKNOWN", f"long-term debt not known (5-yr average FCF {_m(avg)})")
        cov = debt / avg
        return M.decide("F7", cov, f"long-term debt {_m(debt)}; 5-yr average FCF {_m(avg)}; coverage {_dp(cov, [K.threshold('F7')], 2)}x "
                        f"{'<' if C.check(cov, 'lt', K.threshold('F7')) else '>='} {float(K.threshold('F7')):g}x." + sw,
                        flags=flags, extra=ex, **c)
    except _Na as e:
        return M.na("F7", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F7", c)


def f8(market_cap, rows, *, price_age_days=None, price_conflict=False, wc_swing=None,
       as_of=None, inputs=None, history=None):
    """Normalized price/FCF = market cap / five-year average FCF; pass < 20x. Average FCF <= 0 fails."""
    c = _common(as_of, inputs, history)
    try:
        rs = _rows(rows, 5)
        fcf = _fcf_rows(rs)
        mc = _ex(market_cap)
        if mc is not None and mc <= 0:
            raise _Na("IMPLAUSIBLE_INPUT", "market cap is not positive")
        avg = C.mean(fcf)
        flags = []
        sw = _swing(wc_swing, _ex(_get(rs[-1], "ocf")), flags)
        if avg <= 0:
            return M.result("F8", M.FAIL, flags=flags, explanation=f"5-yr average FCF {_m(avg)} is not positive: "
                            f"fails whatever the price." + sw, **c)
        g = _price_gate("F8", mc, price_age_days, price_conflict, c, f"5-yr average FCF {_m(avg)}")
        if g:
            g["flags"] = sorted(set(g["flags"]) | set(flags))
            return g
        r = mc / avg
        return M.decide("F8", r, f"market cap {_m(mc)}; 5-yr average FCF {_m(avg)}; P/FCF {_dp(r, [K.threshold('F8')])}x "
                        f"{'<' if C.check(r, 'lt', K.threshold('F8')) else '>='} {float(K.threshold('F8')):g}x." + sw,
                        flags=flags, **c)
    except _Na as e:
        return M.na("F8", e.code, e.msg, **c)
    except (ValueError, ArithmeticError):
        return _overflow("F8", c)


EVALUATORS = {"F1": f1, "F2": f2, "F3": f3, "F4": f4, "F5": f5, "F6": f6, "F7": f7, "F8": f8}
