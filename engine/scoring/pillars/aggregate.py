"""Category scores, coverage, overall, band, ranking gates, patterns, weighted lens and the public view.

Consumes only result records (model.py); independent of how the pillar functions are called. All score
arithmetic is on Fractions; floats appear only in the returned card for display."""
from fractions import Fraction
from . import compare as C, config as K, model as M

CATEGORIES = ("financial", "supply_chain", "opportunity")
HUNDRED = Fraction(100)


def _records(results):
    ids = K.ids()
    by = {}
    for r in results:
        pid = r.get("id") if isinstance(r, dict) else None
        if pid not in ids:
            raise ValueError(f"unknown pillar id {pid!r}")
        if pid in by:
            raise ValueError(f"duplicate pillar id {pid}")
        by[pid] = r
    missing = [p for p in ids if p not in by]
    if missing:
        raise ValueError(f"missing pillar ids: {', '.join(missing)}")
    return by


def _score(passes, fails):
    n = passes + fails
    return None if n == 0 else Fraction(passes, n) * HUNDRED


def _fl(x):
    """Half-up 2dp float of an exact value."""
    return None if x is None else float(C.round_half_up(x, 2))


def _count(recs):
    out = dict(passes=0, fails=0, na=0, withheld=0)
    for r in recs:
        out[{M.PASS: "passes", M.FAIL: "fails", M.NA: "na", M.WITHHELD: "withheld"}[r["status"]]] += 1
    out["assessed"] = out["passes"] + out["fails"]
    return out


def _category_block(by, ids_in_view):
    cats, exact_scores = {}, {}
    for cat in CATEGORIES:
        c = _count([by[p] for p in K.ids(cat) if p in ids_in_view])
        s = _score(c["passes"], c["fails"])
        c["score"], c["score_exact"] = _fl(s), (None if s is None else C.text(s))
        cats[cat], exact_scores[cat] = c, s
    return cats, exact_scores


def band_for(overall):
    """(label, action) for a rounded overall score (Decimal, Fraction or number); None when overall is None."""
    if overall is None:
        return None, None
    for b in K.cfg()["bands"]:
        if C.check(overall, "ge", C.exact(b["ge"])):
            return b["label"], b["action"]
    raise ValueError(f"no band for {overall!r}")


def _status(by, pid):
    return by[pid]["status"]


def _passes(by, pid):
    return _status(by, pid) == M.PASS


def _gates(by, evidence_score, relationship_verified, open_conflicts):
    mr = K.cfg()["minimum_ranking"]
    cr, er = mr["count_rules"], mr["evidence_rules"]
    assessed = lambda ids: sum(by[p]["status"] in (M.PASS, M.FAIL) for p in ids)
    gates = []
    need = cr["per_category_assessed"]
    for cat in CATEGORIES:
        n = assessed(K.ids(cat))
        gates.append(dict(rule=f"{cat}_assessed_ge_{need}", kind="count", ok=n >= need,
                          detail=f"{n} of 8 {cat} pillars assessed; need {need}"))
    n = assessed(K.ids())
    gates.append(dict(rule=f"overall_assessed_ge_{cr['overall_assessed']}", kind="count",
                      ok=n >= cr["overall_assessed"], detail=f"{n} of 24 pillars assessed; need {cr['overall_assessed']}"))
    for pid in cr["require_assessed"]:
        ok = assessed([pid]) == 1
        gates.append(dict(rule=f"{pid}_assessed", kind="count", ok=ok,
                          detail=f"{pid} is {by[pid]['status']}" + ("" if ok else f" ({by[pid]['reason_code']})")))
    for key, label in (("any_of_valuation", "valuation"), ("any_of_intrinsic", "intrinsic_value")):
        ids = cr[key]
        ok = assessed(ids) >= 1
        gates.append(dict(rule=f"any_{label}_assessed", kind="count", ok=ok,
                          detail=f"{assessed(ids)} of {'/'.join(ids)} assessed; need at least 1"))
    if er["verified_relationship"]:
        ok = relationship_verified is True
        gates.append(dict(rule="relationship_verified", kind="evidence", ok=ok,
                          detail="supplier relationship verified" if ok else "supplier relationship not verified"))
    floor = er["evidence_score_ge"]
    try:
        ok = evidence_score is not None and C.check(evidence_score, "ge", floor)
    except (ValueError, ArithmeticError):   # NaN, infinity or text: no usable score, so the gate fails
        ok, evidence_score = False, None
    gates.append(dict(rule=f"evidence_score_ge_{floor}", kind="evidence", ok=ok,
                      detail=f"evidence score {evidence_score if evidence_score is not None else 'unknown'}; need {floor}"))
    if er["no_open_conflicts"]:
        oc = [open_conflicts] if isinstance(open_conflicts, str) and open_conflicts else \
            [] if isinstance(open_conflicts, str) else list(open_conflicts or ())
        gates.append(dict(rule="no_open_conflicts", kind="evidence", ok=not oc,
                          detail="no open conflicts" if not oc else f"{len(oc)} open conflict(s)"))
    return gates


def _patterns(by, scores):
    cfg = K.cfg()["patterns"]
    P = lambda i: _passes(by, i)
    ge = lambda cat, v: scores[cat] is not None and scores[cat] >= C.exact(v)
    lt = lambda cat, v: scores[cat] is not None and scores[cat] < C.exact(v)
    out = []
    c = cfg["compounder"]
    if ge("financial", c["financial_ge"]) and all(P(i) for i in c["all_pass"]):
        out.append("compounder")
    c = cfg["bottleneck_beneficiary"]
    if ge("supply_chain", c["supply_chain_ge"]) and all(P(i) for i in c["all_pass"]) and any(P(i) for i in c["any_pass"]):
        out.append("bottleneck_beneficiary")
    c = cfg["deep_value"]
    if any(all(P(i) for i in grp) for grp in c["any_of"]) and all(_status(by, i) != M.FAIL for i in c["not_fail"]):
        out.append("deep_value")
    c = cfg["turnaround"]
    fin_fails = sum(_status(by, i) == M.FAIL for i in K.ids("financial"))
    if fin_fails >= c["financial_fails_ge"] and any(P(i) for i in c["any_pass"]):
        out.append("turnaround")
    c = cfg["speculative_growth"]
    if all(P(i) for i in c["all_pass"]) and any(_status(by, i) == M.FAIL for i in c["any_fail"]):
        out.append("speculative_growth")
    c = cfg["value_trap"]
    if (sum(P(i) for i in c["opportunity_passes_of"]) >= c["min_passes"]
            and lt("supply_chain", c["supply_chain_lt"]) and lt("financial", c["financial_lt"])):
        out.append("value_trap")
    return out


def lens_v2(by):
    num = den = Fraction(0)
    for f in K.cfg()["weighted_lens_v2"]["factors"]:
        p = sum(by[i]["status"] == M.PASS for i in f["pillars"])
        n = p + sum(by[i]["status"] == M.FAIL for i in f["pillars"])
        if n == 0:
            continue
        w = C.exact(f["weight"])
        num += w * Fraction(p, n)
        den += w
    return None if den == 0 else _fl(num / den * HUNDRED)


def summarize(results, *, ticker=None, chain=None, evidence_score=None, relationship_verified=None,
              open_conflicts=()):
    by = _records(results)
    ids = K.ids()
    cats, ex = _category_block(by, set(ids))
    tally = _count([by[p] for p in ids])
    tally.pop("assessed")
    coverage = _fl(Fraction(tally["passes"] + tally["fails"], 24) * HUNDRED)
    overall_exact = None
    if all(ex[c] is not None for c in CATEGORIES):
        overall_exact = sum(ex.values()) / 3
    overall_dec = C.round_half_up(overall_exact, 2) if overall_exact is not None else None
    overall = None if overall_dec is None else float(overall_dec)
    band, action = band_for(overall_dec)
    gates = _gates(by, evidence_score, relationship_verified, open_conflicts)
    patterns = _patterns(by, ex)
    turnaround = "turnaround" in patterns
    ev_fail = any(g["kind"] == "evidence" and not g["ok"] for g in gates)
    count_fail = any(g["kind"] == "count" and not g["ok"] for g in gates)
    ranked = all(g["ok"] for g in gates) and not turnaround and overall is not None
    labels = K.cfg()["minimum_ranking"]
    if ev_fail:
        label = labels["label_when_evidence_rule_fails"]
    elif count_fail or overall is None:
        label = labels["label_when_count_rule_fails"]
    elif turnaround:
        label = "Turnaround queue"
    else:
        label = band
    queue = ("turnaround" if turnaround else "evidence_review" if ev_fail else
             "pillars_todo" if (count_fail or overall is None) else "ranked")
    s8 = by["S8"]
    s8_band = s8["extra"].get("exposure_band") if s8["status"] in (M.PASS, M.FAIL) else None
    pr = K.cfg()["priority_research"]
    priority = bool(
        ranked and s8["status"] == M.PASS and s8_band in pr["s8_band_in"]
        and all(ex[c] is not None and ex[c] >= C.exact(pr["each_category_ge"]) for c in CATEGORIES)
        and any(_passes(by, i) for i in pr["any_pass"]))
    return dict(
        ticker=ticker, chain=chain, pillars=[by[p] for p in ids], categories=cats, tally=tally,
        tally_text=f"{tally['passes']} passing - {tally['fails']} failing - {tally['na']} unavailable",
        coverage=coverage, overall=overall,
        possible_range=dict(low=tally["passes"], high=tally["passes"] + tally["na"], of=24),
        gates=gates, ranked=ranked, label=label, band=band, action=action, queue=queue,
        priority_research=priority, s8_band=s8_band, patterns=patterns, lens_v2=lens_v2(by),
        config_version=K.version(), config_sha256=K.sha256(), view="private")


def public_card(results, *, ticker=None, chain=None, evidence_score=None, relationship_verified=None,
                open_conflicts=()):
    by = {k: M.withhold(v) for k, v in _records(results).items()}
    pub = set(K.public_ids())
    cats, _ = _category_block(by, pub)
    pubrecs = [by[p] for p in K.ids() if p in pub]
    tally = _count(pubrecs)
    tally.pop("assessed")
    withheld = sum(by[p]["status"] == M.WITHHELD for p in K.ids())
    tally["withheld"] = withheld
    s8 = by["S8"]
    s8_band = s8["extra"].get("exposure_band") if s8["status"] in (M.PASS, M.FAIL) else None
    return dict(
        ticker=ticker, chain=chain, pillars=[by[p] for p in K.ids()], categories=cats, tally=tally,
        tally_text=(f"public view: {tally['passes']} passing - {tally['fails']} failing - "
                    f"{tally['na']} unavailable ({withheld} withheld)"),
        coverage=_fl(Fraction(tally["passes"] + tally["fails"], len(pub)) * HUNDRED), overall=None,
        possible_range=dict(low=tally["passes"], high=tally["passes"] + tally["na"], of=len(pub)),
        gates=[], ranked=False, label="public view", band=None, action=None, queue=None,
        priority_research=False, s8_band=s8_band, patterns=[], lens_v2=None,
        config_version=K.version(), config_sha256=K.sha256(), view="public")


def eye_test_key(card):
    t = card["tally"]
    return (-t["passes"], t["fails"], card.get("ticker") or "")


def eye_test_order(cards):
    return sorted(cards, key=eye_test_key)
