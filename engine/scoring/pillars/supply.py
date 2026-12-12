"""Supply-chain pillars S1-S8 (v1.0): pure functions, no I/O. Every decision is exact (Fractions via compare.py).

Backlog values are in dollars. Every function returns a model.py record and never raises on missing or bad
data (missing -> NA with a code). It raises only on programmer error (a bool where a number belongs, a string where an S6 count belongs, an
unknown S5 state). A nonsense S7 range or S6 count is NA, not an exception. Decision precedence (brief): relationship gate (S5-S8),
point-in-time gate (S5-S7), missing or implausible inputs, then the threshold. The chain id is recorded in
extra["chain"] when given. Research output, not investment advice."""
import functools
from decimal import Decimal
from fractions import Fraction
from . import compare as C, config as K, model as M

_MAX = 10 ** 60          # no dollar, share or ratio input is plausibly larger; also keeps float display finite
_MAX_EXP = 400           # a decimal string with a bigger exponent is rejected before it is expanded (exponent bomb)


class UnknownState(ValueError):
    """Programmer error (an S5 state outside S5_STATES): raised, never turned into NA."""


class _Bad(Exception):
    """A value that is not a usable number (NaN, infinity, unparsable text)."""


def _num(v):
    if v is None:
        return None
    try:
        if isinstance(v, (str, Decimal)):
            d = v if isinstance(v, Decimal) else Decimal(v.strip().replace(",", "").replace("_", ""))
            if d.is_finite() and d != 0 and abs(d.adjusted()) > _MAX_EXP:
                raise ValueError("exponent out of range")
        f = C.exact(v)
        if abs(f) > _MAX or (f != 0 and abs(f) < 1 / _MAX):
            raise ValueError("magnitude out of range")
        return f
    except (ValueError, ArithmeticError):
        raise _Bad(repr(v)[:40]) from None


_OVERFLOW_CODE = {"S6": "COMPETITOR_LIST_INCOMPLETE", "S7": "QUALIFICATION_UNKNOWN", "S5": "NO_CAPACITY_INFO"}


def _safe(fn):
    """A value too large or small to display is NA, never an OverflowError."""
    @functools.wraps(fn)
    def wrapper(*a, **k):
        try:
            return fn(*a, **k)
        except UnknownState:
            raise
        except (ValueError, ArithmeticError):   # out of range, unparsable or non-finite numbers from compare
            pid = fn.__name__.upper()
            code = "IMPLAUSIBLE_INPUT" if "IMPLAUSIBLE_INPUT" in K.pillar(pid)["na_codes"] else _OVERFLOW_CODE[pid]
            ex = {"chain": k["chain"]} if k.get("chain") is not None else {}
            return M.na(pid, code, f"{pid}: a value is too large or too small to represent", as_of=k.get("as_of"),
                        inputs=k.get("inputs"), history=k.get("history"), extra=ex)
    return wrapper


def _usd(x):
    x = C.exact(x)
    a = abs(x)
    if a >= 10 ** 9:
        s = f"{float(a) / 1e9:.2f}B"
    elif a >= 10 ** 6:
        s = f"{float(a) / 1e6:.1f}M"
    else:
        s = f"{float(a):,.0f}"
    return ("-$" if x < 0 else "$") + s


def _dp(x, refs=(), places=1, scale=1, maxp=8):
    """x * scale rounded to `places` decimals, with more places added until the rounded text does not land on a
    reference value (a threshold or band edge) that x itself is not equal to."""
    v = C.exact(x) * scale
    rs = [C.exact(r) * scale for r in refs]
    q = round(v, places)
    d = places
    while d < maxp and not all(v == r or q != r for r in rs):
        d += 1
        q = round(v, d)
    return f"{float(q):.{d}f}"


def _pct(x, refs=()):
    return _dp(x, refs, 1, 100) + "%"


def _x(x, refs=()):
    return _dp(x, refs, 2) + "x"


def _mk(pid, as_of, inputs, history, chain, extra=None):
    ex = dict(extra or {})
    if chain is not None:
        ex["chain"] = chain
    return dict(as_of=as_of, inputs=inputs, history=history, extra=ex)


def _na(pid, code, why, kw, **more):
    ex = dict(kw["extra"]); ex.update(more.pop("extra", {}))
    return M.na(pid, code, why, **{**kw, "extra": ex}, **more)


def _gates(pid, kw, relationship_verified, known_from, evidence_class=None, known=True):
    """Relationship gate, then the point-in-time gate (S5-S7). Returns an NA record or None."""
    if not relationship_verified:
        return _na(pid, "RELATIONSHIP_UNVERIFIED", f"{pid}: the supplier relationship is not verified, so the "
                   "supply-chain test is not assessed", kw, known_from=known_from)
    if known and M.not_known_yet(kw["as_of"], known_from):
        return _na(pid, "NOT_KNOWN_YET", f"{pid}: the evidence was first known on {known_from}, after the "
                   f"evaluation date {kw['as_of']}", kw, known_from=known_from)
    return None


def _implausible(pid, kw, why):
    return _na(pid, "IMPLAUSIBLE_INPUT", why, kw)


# ---------------------------------------------------------------------------------------------- S1
@_safe
def s1(backlog, prior_backlog, *, days_apart, disclosed=True, scope_match=True, organic_growth=None,
       acquisition=False, currency_mismatch=False, as_of=None, inputs=None, history=None, chain=None):
    kw = _mk("S1", as_of, inputs, history, chain)
    if not disclosed or backlog is None:
        return _na("S1", "NO_BACKLOG_DISCLOSURE", "S1: no backlog is disclosed", kw)
    if prior_backlog is None or days_apart is None or not (
            K.cfg()["periods"]["backlog_pair_days_min"] <= days_apart <= K.cfg()["periods"]["backlog_pair_days_max"]):
        return _na("S1", "NO_PRIOR_BACKLOG", "S1: no backlog a year earlier (the pair must be "
                   f"{K.cfg()['periods']['backlog_pair_days_min']}-{K.cfg()['periods']['backlog_pair_days_max']} "
                   f"days apart; got {days_apart})", kw)
    if not scope_match:
        return _na("S1", "BACKLOG_SCOPE_MISMATCH", "S1: the backlog definition differs between the two dates", kw)
    if currency_mismatch:
        return _na("S1", "CURRENCY_MISMATCH", "S1: the two backlogs are in different currencies", kw)
    try:
        b, p, org = _num(backlog), _num(prior_backlog), _num(organic_growth)
    except _Bad:
        return _implausible("S1", kw, "S1: a backlog value is not a usable number")
    if b < 0 or p <= 0:
        return _implausible("S1", kw, f"S1: backlog {_usd(b)} vs prior {_usd(p)} cannot give a growth rate")
    reported = b / p - 1
    flags = []
    extra = {"reported_growth": C.display(reported), "days_apart": days_apart}
    if org is not None:
        g, basis = org, "organic growth as stated"
        extra["basis"] = "organic"
    else:
        g, basis = reported, "reported growth"
        extra["basis"] = "reported"
        if acquisition:
            flags.append("inorganic")
            basis += " (flagged inorganic: an acquisition is known)"
    kw["extra"].update(extra)
    return M.decide("S1", g, f"Backlog {_usd(b)} vs {_usd(p)} a year earlier ({days_apart} days): {basis} "
                    f"{_pct(g, [K.threshold('S1')])} vs > 20%", flags=flags, **kw)


# ---------------------------------------------------------------------------------------------- S2
@_safe
def s2(backlog, ttm_revenue, *, disclosed=True, company_total=True, as_of=None, inputs=None, history=None,
       chain=None):
    kw = _mk("S2", as_of, inputs, history, chain)
    if not disclosed or backlog is None:
        return _na("S2", "NO_BACKLOG_DISCLOSURE", "S2: no backlog is disclosed", kw)
    if not company_total:
        return _na("S2", "BACKLOG_SCOPE_MISMATCH", "S2: only segment backlog is available; S2 needs the "
                   "company-total backlog", kw)
    if ttm_revenue is None:
        return _na("S2", "TAG_MISSING", "S2: trailing-twelve-month revenue is missing", kw)
    try:
        b, r = _num(backlog), _num(ttm_revenue)
    except _Bad:
        return _implausible("S2", kw, "S2: backlog or revenue is not a usable number")
    if b < 0 or r <= 0:
        return _implausible("S2", kw, f"S2: backlog {_usd(b)} and TTM revenue {_usd(r)} cannot give a coverage ratio")
    v = b / r
    return M.decide("S2", v, f"Backlog {_usd(b)} / TTM revenue {_usd(r)} = {_x(v, [K.threshold('S2')])} vs > 0.75x", **kw)


# ---------------------------------------------------------------------------------------------- S3
@_safe
def s3(*, stated=None, ttm_revenue=None, backlog=None, backlog_year_ago=None, acquisition_effect=0,
       scope_changed=False, disclosed=True, as_of=None, inputs=None, history=None, chain=None):
    kw = _mk("S3", as_of, inputs, history, chain)
    try:
        if stated is not None:
            s = _num(stated)
            if s < 0:
                return _implausible("S3", kw, f"S3: a stated book-to-bill of {str(stated)[:20]} is not plausible")
            kw["extra"]["derived"] = False
            return M.decide("S3", s, f"Book-to-bill stated by the company: {_x(s, [K.threshold('S3')])} vs > 1.10x",
                            evidence_class="verified", **kw)
        if not disclosed:
            return _na("S3", "NO_BACKLOG_DISCLOSURE", "S3: no backlog is disclosed and no book-to-bill is stated", kw)
        if scope_changed:
            return _na("S3", "BACKLOG_SCOPE_MISMATCH", "S3: the backlog scope changed, so orders cannot be derived", kw)
        acq = _num(acquisition_effect)
        if acq is not None and acq != 0:
            return _na("S3", "BACKLOG_ACQUISITION_EFFECT", f"S3: an acquisition effect of {_usd(acq)} sits in the "
                       "backlog change, so orders cannot be derived", kw)
        if backlog is None:
            return _na("S3", "NO_BACKLOG_DISCLOSURE", "S3: no backlog is disclosed", kw)
        if backlog_year_ago is None:
            return _na("S3", "NO_PRIOR_BACKLOG", "S3: no backlog a year earlier", kw)
        if ttm_revenue is None:
            return _na("S3", "TAG_MISSING", "S3: trailing-twelve-month revenue is missing", kw)
        b, p, r = _num(backlog), _num(backlog_year_ago), _num(ttm_revenue)
    except _Bad:
        return _implausible("S3", kw, "S3: an input is not a usable number")
    if r <= 0 or b < 0 or p < 0:
        return _implausible("S3", kw, f"S3: revenue {_usd(r)}, backlog {_usd(b)}, prior backlog {_usd(p)} are not plausible")
    orders = r + (b - p)
    v = orders / r
    kw["extra"].update(derived=True, derived_orders=C.text(orders))
    return M.decide("S3", v, f"Derived (estimate): orders {_usd(orders)} = TTM revenue {_usd(r)} + backlog change "
                    f"{_usd(b - p)}; book-to-bill {_x(v, [K.threshold('S3')])} vs > 1.10x", evidence_class="calculated",
                    estimate_flag=True, **kw)


# ---------------------------------------------------------------------------------------------- S4
@_safe
def s4(backlog, shares, prior_backlog, prior_shares, *, disclosed=True, scope_match=True, split_resolved=True,
       as_of=None, inputs=None, history=None, chain=None):
    kw = _mk("S4", as_of, inputs, history, chain)
    if not disclosed or backlog is None:
        return _na("S4", "NO_BACKLOG_DISCLOSURE", "S4: no backlog is disclosed", kw)
    if prior_backlog is None:
        return _na("S4", "NO_PRIOR_BACKLOG", "S4: no backlog a year earlier", kw)
    if not scope_match:
        return _na("S4", "BACKLOG_SCOPE_MISMATCH", "S4: the backlog definition differs between the two dates", kw)
    if shares is None or prior_shares is None:
        return _na("S4", "TAG_MISSING", "S4: a share count is missing", kw)
    if not split_resolved:
        return _na("S4", "SPLIT_UNRESOLVED", "S4: a share-count jump is unexplained, so backlog per share cannot "
                   "be put on one basis", kw)
    try:
        b, s, pb, ps = _num(backlog), _num(shares), _num(prior_backlog), _num(prior_shares)
    except _Bad:
        return _implausible("S4", kw, "S4: an input is not a usable number")
    if b < 0 or pb < 0 or s <= 0 or ps <= 0:
        return _implausible("S4", kw, "S4: backlog must be non-negative and share counts positive")
    now, then = b / s, pb / ps
    v = now - then
    pct = (now / then - 1) if then != 0 else None
    kw["extra"].update(pct_change=C.display(pct), backlog_per_share_now=C.display(now),
                       backlog_per_share_then=C.display(then))
    return M.decide("S4", v, f"Backlog per share ${float(now):.4f} now ({_usd(b)} / {float(s) / 1e6:.1f}M shares) vs "
                    f"${float(then):.4f} a year earlier ({_usd(pb)} / {float(ps) / 1e6:.1f}M); change "
                    + (f"{float(pct) * 100:+.1f}%" if pct is not None else "n/a") + ", must be > 0", **kw)


# ---------------------------------------------------------------------------------------------- S5
S5_STATES = ("commissioned_within_12m", "funded_within_24m", "under_construction_within_24m",
             "flat_or_declining", "considering")
_S5_WORDS = {"commissioned_within_12m": "new capacity commissioned within 12 months",
             "funded_within_24m": "funded expansion scheduled within 24 months",
             "under_construction_within_24m": "facility under construction within 24 months",
             "flat_or_declining": "capacity confirmed flat or declining with no qualifying expansion"}


@_safe
def s5(state, *, relationship_verified, known_from=None, evidence_class=None, as_of=None, inputs=None,
       history=None, chain=None):
    if state is not None and state not in S5_STATES:
        raise UnknownState(f"S5: unknown capacity state {state!r}")
    kw = _mk("S5", as_of, inputs, history, chain)
    g = _gates("S5", kw, relationship_verified, known_from)
    if g:
        return g
    if state is None:
        return _na("S5", "NO_CAPACITY_INFO", "S5: no reliable capacity information", kw, known_from=known_from)
    if state == "considering":
        return _na("S5", "CAPACITY_ONLY_CONSIDERED", "S5: expansion is only being considered", kw, known_from=known_from)
    kw["extra"]["state"] = state
    if state in ("funded_within_24m", "under_construction_within_24m"):
        # a plan is a management projection; a reviewer may downgrade it to hypothesis but never upgrade it
        ec = "hypothesis" if evidence_class == "hypothesis" else "management_projection"
    else:
        ec = evidence_class
    status = M.FAIL if state == "flat_or_declining" else M.PASS
    why = f"S5 {status.upper()}: {_S5_WORDS[state]}"
    if ec == "management_projection":
        why += " (a stated plan: management projection, not yet delivered)"
    elif ec == "hypothesis":
        why += " (reviewer judgement: hypothesis)"
    return M.result("S5", status, explanation=why, evidence_class=ec, known_from=known_from, **kw)


# ---------------------------------------------------------------------------------------------- S6
@_safe
def s6(verified_alternatives, *, list_complete, relationship_verified, known_from=None, as_of=None, inputs=None,
       history=None, chain=None):
    kw = _mk("S6", as_of, inputs, history, chain)
    g = _gates("S6", kw, relationship_verified, known_from)
    if g:
        return g
    if verified_alternatives is None:
        return _na("S6", "COMPETITOR_LIST_INCOMPLETE", "S6: no list of qualified alternatives", kw, known_from=known_from)
    if isinstance(verified_alternatives, bool) or isinstance(verified_alternatives, dict):
        raise TypeError("S6: a list of names or an integer count is required")
    if isinstance(verified_alternatives, (str, bytes)):
        return _implausible("S6", kw, "S6: free text such as '3-5' is not a count of alternatives")
    if isinstance(verified_alternatives, (int, float, Decimal, Fraction)):
        try:
            f = _num(verified_alternatives)
        except _Bad:
            return _implausible("S6", kw, "S6: the count of alternatives is not a usable number")
        if f < 0 or f.denominator != 1:
            return _implausible("S6", kw, f"S6: a count of {float(f):g} alternatives is not a non-negative whole number")
        n = int(f)
    else:
        names = list(verified_alternatives)
        # the same maker listed twice (any case or spacing) is one alternative, so six verified means six distinct
        n = len({x.strip().casefold() if isinstance(x, str) else repr(x) for x in names})
        kw["extra"]["alternatives"] = sorted(names, key=str) if isinstance(verified_alternatives, (set, frozenset)) else names
    kw["extra"]["list_complete"] = bool(list_complete)
    thr = K.threshold("S6")
    if n > thr:      # six or more verified fail even when the list is incomplete
        return M.decide("S6", n, f"{n} verified alternative manufacturers (more than 5)"
                        + ("" if list_complete else "; the list may be incomplete, which cannot lower the count"),
                        known_from=known_from, **kw)
    if not list_complete:
        return _na("S6", "COMPETITOR_LIST_INCOMPLETE", f"S6: {n} verified alternatives, but the competitor list is not "
                   "complete, so a low count proves nothing", kw, known_from=known_from)
    return M.decide("S6", n, f"{n} verified alternative manufacturers in a complete list (5 or fewer)",
                    known_from=known_from, **kw)


# ---------------------------------------------------------------------------------------------- S7
@_safe
def s7(months_low, months_high, *, relationship_verified, known_from=None, as_of=None, inputs=None, history=None,
       chain=None):
    kw = _mk("S7", as_of, inputs, history, chain)
    g = _gates("S7", kw, relationship_verified, known_from)
    if g:
        return g
    try:
        lo, hi = _num(months_low), _num(months_high)
    except _Bad:
        return _na("S7", "IMPLAUSIBLE_INPUT", "S7: the replacement-time months are not usable numbers", kw,
                   known_from=known_from)
    if lo is not None and lo < 0 or hi is not None and hi < 0 or (lo is not None and hi is not None and lo > hi):
        return _na("S7", "IMPLAUSIBLE_INPUT", f"S7: the range [{float(lo) if lo is not None else '?'}, "
                   f"{float(hi) if hi is not None else '?'}] months is impossible (negative or low above high)",
                   kw, known_from=known_from)
    kw["extra"].update(months_low=C.display(lo), months_high=C.display(hi))
    thr = K.threshold("S7")
    if lo is not None and lo > thr:
        return M.decide("S7", lo, f"Replacement takes at least {float(lo):g} months (range {float(lo):g}-"
                        f"{'?' if hi is None else format(float(hi), 'g')}), above 12", known_from=known_from, **kw)
    if hi is not None and hi <= thr:
        return M.decide("S7", hi, f"Replacement takes at most {float(hi):g} months, 12 or under", known_from=known_from, **kw)
    if lo is None and hi is None:
        return _na("S7", "QUALIFICATION_UNKNOWN", "S7: replacement time is unknown", kw, known_from=known_from)
    return _na("S7", "QUALIFICATION_STRADDLES_THRESHOLD", "S7: the range "
               f"[{'?' if lo is None else format(float(lo), 'g')}, {'?' if hi is None else format(float(hi), 'g')}] "
               "months straddles 12", kw, known_from=known_from)


# ---------------------------------------------------------------------------------------------- S8
@_safe
def s8(relevant_backlog=None, total_backlog=None, *, share=None, proxy=False, chain=None, relationship_verified,
       as_of=None, inputs=None, history=None):
    kw = _mk("S8", as_of, inputs, history, chain, {"proxy": bool(proxy)})
    g = _gates("S8", kw, relationship_verified, None, known=False)
    if g:
        return g
    try:
        sh, rel, tot = _num(share), _num(relevant_backlog), _num(total_backlog)
    except _Bad:
        return _implausible("S8", kw, "S8: an input is not a usable number")
    if sh is None:
        if rel is None or tot is None:
            return _na("S8", "SEGMENT_BACKLOG_UNDISCLOSED", "S8: backlog in this chain's parts is not disclosed", kw)
        if tot <= 0 or rel < 0:
            return _implausible("S8", kw, f"S8: relevant backlog {_usd(rel)} over total {_usd(tot)} is not plausible")
        sh = rel / tot
        src = f"relevant backlog {_usd(rel)} / total backlog {_usd(tot)}"
    else:
        src = "exposure share as given"
    if not (0 <= sh <= 1):
        return _implausible("S8", kw, f"S8: exposure share {_pct(sh)} is outside 0-100%")
    band = None
    for b in K.pillar("S8")["bands"]:
        if ("ge" not in b or sh >= C.exact(b["ge"])) and ("lt" not in b or sh < C.exact(b["lt"])):
            band = b
            break
    kw["extra"]["exposure_band"] = band["label"]
    ec, flag = (("hypothesis", True) if proxy else (None, False))
    edges = [C.exact(b[k]) for b in K.pillar("S8")["bands"] for k in ("ge", "lt") if k in b]
    why = f"Bottleneck exposure {_pct(sh, edges)} ({src}): {band['label']} band"
    if proxy:
        why += "; revenue-mix proxy used because product-level backlog is undisclosed (estimate, hypothesis)"
    return M.result("S8", band["status"], value=sh, explanation=why, evidence_class=ec, estimate_flag=flag,
                    flags=["proxy"] if proxy else [], **kw)


EVALUATORS = {"S1": s1, "S2": s2, "S3": s3, "S4": s4, "S5": s5, "S6": s6, "S7": s7, "S8": s8}
