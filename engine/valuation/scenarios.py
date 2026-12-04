"""Scenario and reverse valuation for one company. Pure functions, no I/O.

  scenario(case)  bear / base / bull inputs for 2030 -> net income, EPS and the equity value at exit P/E multiples
  reverse(...)    what 2030 equity value, net income and revenue each outcome (2x, 3x, ...) needs, and which
                  outcomes given scenarios reach at each multiple

A missing input gives None and a reason, never a default: no margin means no net income, no share count
means no EPS. Illustrative arithmetic on stated assumptions, not a forecast.
"""
import math

PE = (10, 15, 20, 25)
OUTCOMES = (2, 3, 5, 10)

def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def usd(v):
    if v is None: return "unknown"
    a = abs(v)
    s = f"${a/1e9:.2f}B" if a >= 1e9 else f"${a/1e6:.1f}M" if a >= 1e6 else f"${a:,.0f}"
    return ("-" if v < 0 else "") + s

def _g(x): return f"{x:g}"

def scenario(case, pe=PE):
    """case: revenue_2030_usd, net_margin_2030 (fraction) or net_income_2030_usd, shares_2030 or (shares_now and dilution).
    Returns net_income_2030_usd, eps_2030, shares_2030, values (one per P/E: equity_value_usd, per_share_usd),
    missing (field -> reason) and basis (the arithmetic)."""
    case = case or {}
    why, basis = {}, []
    ni = case.get("net_income_2030_usd")
    rev, mg = case.get("revenue_2030_usd"), case.get("net_margin_2030")
    if ni is not None and not _num(ni):
        why["net_income_2030_usd"] = "net_income_2030_usd is not a number"; ni = None
    if ni is not None:
        basis.append(f"net income {usd(ni)} (given)")
        if _num(rev) and _num(mg) and abs(rev * mg - ni) > 0.01 * max(abs(ni), 1):
            basis.append(f"note: revenue x margin = {usd(rev * mg)} differs from the given net income; the given net income is used")
    else:
        if rev is None or mg is None:
            why["net_income_2030_usd"] = "needs net_income_2030_usd, or revenue_2030_usd and net_margin_2030 (" + ", ".join(k for k, v in (("revenue_2030_usd", rev), ("net_margin_2030", mg)) if v is None) + " missing)"
        elif not _num(rev) or rev < 0:
            why["net_income_2030_usd"] = "revenue_2030_usd is not a non-negative number"
        elif not _num(mg) or abs(mg) > 1:
            why["net_income_2030_usd"] = "net_margin_2030 must be a fraction between -1 and 1 (0.12 for 12%)"
        else:
            ni = rev * mg
            basis.append(f"net income = {usd(rev)} x {_g(mg)} = {usd(ni)}")
    sh = case.get("shares_2030")
    if sh is not None and not (_num(sh) and sh > 0):
        why["shares_2030"] = "shares_2030 is not a positive number"; sh = None
    if sh is None and "shares_2030" not in why:
        now, dil = case.get("shares_now"), case.get("dilution")
        if _num(now) and now > 0 and _num(dil) and dil > -1:
            sh = now * (1 + dil)
            basis.append(f"shares 2030 = {now:,.0f} x (1 + {_g(dil)}) = {sh:,.0f}")
        else:
            why["shares_2030"] = "needs shares_2030, or shares_now and dilution"
    eps = ni / sh if ni is not None and sh else None
    if eps is not None: basis.append(f"EPS = {usd(ni)} / {sh:,.0f} = ${eps:.2f}")
    elif ni is not None: why["eps_2030"] = why.get("shares_2030")
    values = []
    for p in pe:
        v = dict(pe=p, equity_value_usd=None, per_share_usd=None, reason=None)
        if ni is None: v["reason"] = why.get("net_income_2030_usd")
        elif ni <= 0: v["reason"] = "net income 2030 is not positive, so a P/E value is not meaningful"
        else:
            v["equity_value_usd"] = ni * p
            if sh: v["per_share_usd"] = eps * p
            else: v["reason"] = "equity value only: " + why["shares_2030"]
        values.append(v)
    return dict(net_income_2030_usd=ni, eps_2030=eps, shares_2030=sh, values=values, missing=why, basis="; ".join(basis) if basis else "no inputs")

def reverse(market_cap_usd, shares_now=None, shares_2030=None, net_debt_usd=None, outcomes=OUTCOMES, pe=PE, net_margin=None, scenarios=None):
    """What each outcome needs. Outcome k means the value per share is k times today's.
    With shares_now and shares_2030 the equity value is scaled by shares_2030 / shares_now (dilution); without both
    no dilution is assumed and the result says so (dilution_applied False).
    scenarios: {name: case} (see scenario); each is placed against the outcomes at each P/E."""
    if not (_num(market_cap_usd) and market_cap_usd > 0):
        return dict(error="market cap missing or not positive", needs=None, scenarios=None, basis="no market cap: nothing to work back from")
    dil = _num(shares_now) and shares_now > 0 and _num(shares_2030) and shares_2030 > 0
    scale = shares_2030 / shares_now if dil else 1.0
    head = f"market cap {usd(market_cap_usd)}; " + (f"dilution: shares {shares_now:,.0f} -> {shares_2030:,.0f}, equity scaled x{scale:.3f} so the per-share outcome is k" if dil
                                                    else "dilution not applied (shares now and in 2030 are not both given), so an outcome is k x market cap")
    if net_debt_usd is not None: head += f"; net debt {usd(net_debt_usd)} (enterprise value = equity + net debt)"
    mg_ok = _num(net_margin) and 0 < net_margin <= 1
    needs = []
    for k in outcomes:
        eq = k * market_cap_usd * scale
        row = dict(outcome=k, equity_value_needed_usd=eq, enterprise_value_needed_usd=(eq + net_debt_usd) if net_debt_usd is not None else None, by_pe=[])
        b = [f"{_g(k)}x: equity = {_g(k)} x {usd(market_cap_usd)}" + (f" x {scale:.3f}" if dil else "") + f" = {usd(eq)}"]
        for p in pe:
            ni = eq / p
            r = dict(pe=p, net_income_needed_usd=ni, revenue_needed_usd=ni / net_margin if mg_ok else None,
                     revenue_reason=None if mg_ok else ("no net margin given" if net_margin is None else "net margin must be a fraction above 0 and at most 1 (0.12 for 12%)"))
            row["by_pe"].append(r)
            b.append(f"at {_g(p)}x P/E net income = {usd(eq)} / {_g(p)} = {usd(ni)}" + (f", revenue at {_g(net_margin)} margin = {usd(ni)} / {_g(net_margin)} = {usd(r['revenue_needed_usd'])}" if mg_ok else ""))
        row["basis"] = "; ".join(b)
        needs.append(row)
    out = dict(market_cap_usd=market_cap_usd, dilution_applied=dil, share_scale=scale, net_debt_usd=net_debt_usd, outcomes=list(outcomes), pe=list(pe), needs=needs, scenarios=None, basis=head)
    if scenarios:
        res = {}
        for name, case in scenarios.items():
            s = scenario(case, pe)
            case = case or {}
            now = case.get("shares_now") if _num(case.get("shares_now")) and case.get("shares_now") > 0 else shares_now
            own = _num(now) and now > 0 and s["shares_2030"] and s["shares_2030"] > 0
            sc_scale = s["shares_2030"] / now if own else 1.0       # only a case that states its own share count is scaled
            note = "" if own else "; no dilution stated for this case, so none applied"
            ni = s["net_income_2030_usd"]
            rows = []
            for v in s["values"]:
                eq = v["equity_value_usd"]
                mult = eq / (market_cap_usd * sc_scale) if eq is not None else None
                rows.append(dict(pe=v["pe"], equity_value_usd=eq, multiple_of_market_cap=mult,
                                 reaches=[k for k in outcomes if mult is not None and mult >= k - 1e-9],
                                 reason=v["reason"] if eq is None else None))
            # the P/E at which this scenario just reaches each outcome
            pe_needed = {k: (k * market_cap_usd * sc_scale / ni if ni and ni > 0 else None) for k in outcomes}
            res[name] = dict(net_income_2030_usd=ni, eps_2030=s["eps_2030"], shares_scale=sc_scale, by_pe=rows, pe_needed=pe_needed, missing=s["missing"],
                             basis=s["basis"] + f"; per-share multiple = equity / ({usd(market_cap_usd)} x {sc_scale:.3f}){note}")
        out["scenarios"] = res
    return out
