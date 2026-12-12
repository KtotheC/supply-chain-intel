"""One pillar result record, built and checked in one place.

Record fields (spec, "Proposed JSON config format"): id, category, status (pass|fail|na|withheld), value,
value_exact, threshold, op, unit, reason_code, explanation, inputs[], history[], evidence_class, source_kind,
review_status, estimate_flag, flags[], known_from, as_of, licensed, config_version, config_sha256, extra{}.

Rules enforced here: an NA always carries a reason code from the config; pass and fail never carry one;
withheld carries LICENCE_WITHHELD; evidence classes and source kinds come from the fixed lists."""
import copy, datetime
from . import compare as C, config as K

PASS, FAIL, NA, WITHHELD = "pass", "fail", "na", "withheld"
STATUSES = (PASS, FAIL, NA, WITHHELD)


def _date(d):
    if d is None or isinstance(d, datetime.date):
        return d
    return datetime.date.fromisoformat(str(d)[:10])


def result(pid, status, *, value=None, reason_code=None, explanation="", inputs=None, history=None,
           evidence_class=None, source_kind=None, review_status=None, estimate_flag=False, flags=None,
           known_from=None, as_of=None, extra=None, display_only=False):
    """A checked pillar record. `value` is the measured quantity (a ratio, multiple, difference or count) in
    exact form; it is stored both as a display float and as an exact string. display_only=True marks a value
    that is itself a rounded display figure (a CAGR, which is irrational in general): value_exact is then None
    and the exact quantity the decision used belongs in extra (for example extra["growth_factor"])."""
    p = K.pillar(pid)
    if status not in STATUSES:
        raise ValueError(f"{pid}: unknown status {status!r}")
    if status == NA:
        if not reason_code or not K.is_reason_code(reason_code) or reason_code == "LICENCE_WITHHELD":
            raise ValueError(f"{pid}: an NA needs a reason code from the config, got {reason_code!r}")
    elif status == WITHHELD:
        reason_code = "LICENCE_WITHHELD"
    elif reason_code is not None:
        raise ValueError(f"{pid}: a {status} carries no reason code")
    ec = evidence_class or p.get("evidence_class")
    sk = source_kind or p.get("source_kind")
    if ec not in K.cfg()["evidence_classes"]:
        raise ValueError(f"{pid}: unknown evidence class {ec!r}")
    if sk not in K.cfg()["source_kinds"]:
        raise ValueError(f"{pid}: unknown source kind {sk!r}")
    v = None if value is None else C.exact(value)
    shown = C.display(v)
    return dict(
        id=pid, category=p["category"], name=p["name"], label=p.get("label"), status=status,
        value=shown, value_exact=None if display_only or (v is not None and shown is None) else C.text(v),
        threshold=p.get("threshold"), op=p.get("op"), unit=p.get("unit"),
        reason_code=reason_code if status in (NA, WITHHELD) else None,
        fetch_hint=K.fetch_hint(reason_code) if status in (NA, WITHHELD) else None,
        explanation=explanation, inputs=list(inputs or []), history=list(history or []),
        evidence_class=ec, source_kind=sk, review_status=review_status, estimate_flag=bool(estimate_flag),
        flags=sorted(set(flags or [])), known_from=str(_date(known_from)) if known_from else None,
        as_of=str(_date(as_of)) if as_of else None, licensed=bool(p.get("licensed")),
        config_version=K.version(), config_sha256=K.sha256(), extra=dict(extra or {}))


def na(pid, code, explanation="", **kw):
    return result(pid, NA, reason_code=code, explanation=explanation, **kw)


def decide(pid, value, explanation="", **kw):
    """pass or fail by the pillar's own operator and threshold, exactly."""
    ok = C.check(value, K.op(pid), K.threshold(pid))
    return result(pid, PASS if ok else FAIL, value=value, explanation=explanation, **kw)


def price_problem(price_present, price_age_days, price_conflict=False):
    """The reason code for an unusable price, or None. Age is in calendar days on the evaluation date."""
    if not price_present:
        return "NO_PRICE"
    if price_conflict:
        return "PRICE_CONFLICT"
    if price_age_days is None or price_age_days > K.limit("price_max_age_days"):
        return "STALE_PRICE"
    return None


def not_known_yet(as_of, known_from):
    """True when the evidence was first known after the evaluation date."""
    a, k = _date(as_of), _date(known_from)
    return a is not None and k is not None and a < k


def wc_swing_flag(swing, ocf):
    """True when a working-capital swing is larger than wc_swing_flag_pct_of_ocf of operating cash flow
    (absolute values: a swing distorts FCF in either direction). Unknown inputs give False."""
    if swing is None or ocf is None:
        return False
    try:
        s, o = C.exact(swing), abs(C.exact(ocf))
    except (TypeError, ValueError, ArithmeticError):
        return False
    if o == 0:
        return s != 0
    return abs(s) > K.limit("wc_swing_flag_pct_of_ocf") * o


def withhold(rec):
    """The public copy of a licensed pillar result: status withheld, no value, no inputs that carry it."""
    if not rec.get("licensed"):
        return copy.deepcopy(rec)      # a public card must never share lists or dicts with the private record
    out = copy.deepcopy(rec)
    out.update(status=WITHHELD, value=None, value_exact=None, reason_code="LICENCE_WITHHELD",
               fetch_hint=K.fetch_hint("LICENCE_WITHHELD"), explanation="price or consensus data: shown on the private page only",
               inputs=[], history=[], extra={})
    return out
