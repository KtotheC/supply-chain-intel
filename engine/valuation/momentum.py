"""Are we late on the move? How far each backlog-screen company's stock has already moved.

For each company that passes the backlog screen, a research run gathers the share price, its 52-week high, the move over a
year and since the backlog growth first became public, valuation against the company's own history, and analyst consensus
against what the backlog implies. A second researcher re-checks the numbers that drive the call, and a final review across
all companies resolves the open numbers and makes the calls consistent. This module turns that run (workflow output) and a
notes file (the reconciled per-company summary) into one file the site reads.

Every price here comes from quote sites and search snippets, so the whole output is private: it is written only under
private/ (ignored by git) and never to a tracked file. There is no public copy.

  python -m engine.valuation.momentum build <run.json> [--notes notes.json] [--date YYYY-MM-DD]
  python -m engine.valuation.momentum report

Calls:
  early      the price has not moved much on the backlog, and consensus sits below what the backlog or guided run-rate implies
  mid        it has moved, but consensus or valuation still leave room
  late       the big move is done, valuation is above its own history, consensus is at or above the backlog
  priced_in  the backlog story is fully known and valued
  unclear    not enough data

Research output, not investment advice."""
import argparse, datetime, json, os
from engine import config
from engine.ingestion.market_data import licensing as L

CALLS = ("early", "mid", "late", "priced_in", "unclear")
CALL_TEXT = dict(early="Early", mid="Mid", late="Late", priced_in="Priced in", unclear="Unclear")
CALL_HELP = dict(
    early="The price has not moved much on the backlog, and consensus sits below what the backlog or the guided run-rate implies.",
    mid="The price has moved, but consensus or valuation still leave some room.",
    late="The big move is done: valuation is above the company's own history and consensus already reflects the backlog.",
    priced_in="The backlog story is fully known and valued: the price has gone nowhere since it became public and consensus matches it.",
    unclear="Not enough data to make a call.")
CONFIDENCE = ("low", "moderate", "high")
STATUS = ("confirmed", "corrected", "unconfirmed", "not_rechecked")
NUMBERS = ("price", "high_52w", "change_1y", "since")
NOTE = ("How far each backlog-screen company's stock has already moved. Prices come from quote sites and search snippets, "
        "so this file is private and never copied into a tracked file. Each call was checked by a second researcher and a "
        "final review. Research output, not investment advice.")


def path():
    """private/research/backlog/momentum.json. There is deliberately no tracked twin."""
    return os.path.join(config.private_dir("research", "backlog"), "momentum.json")


def report_path(): return os.path.join(config.private_dir("research", "backlog"), "momentum.md")


def _private(p):
    """Refuse to write outside private/: every value here is from a quote site."""
    base = os.path.realpath(config.private_dir(create=False))
    if not os.path.realpath(p).startswith(base + os.sep): raise ValueError(f"momentum data is private; refusing to write {p}")
    return p


def _num(v): return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
def _str(v): return v if isinstance(v, str) else ""


def _number(value, status=None, note="", date=""):
    return dict(value=_num(value), status=status if status in STATUS else "not_rechecked", note=_str(note), date=_str(date))


def entry(res, check=None, final=None, resolved=(), notes=None, name=""):
    """One company's record from its research result, its check, the final review's verdict and the notes."""
    n, check, final = notes or {}, check or {}, final or {}
    inf = res.get("inflection") if isinstance(res.get("inflection"), dict) else {}
    over = n.get("numbers") if isinstance(n.get("numbers"), dict) else {}
    have_check = bool(check)
    def num(key, value, date=""):
        o = over.get(key) if isinstance(over.get(key), dict) else {}
        v = o["value"] if "value" in o else value
        st = o.get("status") or ("not_rechecked" if not have_check else "unconfirmed")
        return _number(v, st, o.get("note", ""), o.get("date", date))
    call = n.get("call") or final.get("verdict") or check.get("verdict") or res.get("verdict") or "unclear"
    if call not in CALLS: call = "unclear"
    conf = n.get("confidence") or final.get("confidence") or "low"
    hist = n.get("vs_history") if isinstance(n.get("vs_history"), dict) else {}
    return dict(
        ticker=res["ticker"], name=name or _str(n.get("name")) or res["ticker"],
        call=call, confidence=conf if conf in CONFIDENCE else "low",
        first_call=_str(res.get("verdict")), check_call=_str(check.get("verdict")),
        one_line=_str(n.get("one_line")) or _str(final.get("one_line")),
        price=num("price", res.get("price"), _str(res.get("price_date"))[:10]),
        price_date_text=_str(res.get("price_date")),
        high_52w=num("high_52w", res.get("high_52w")),
        pct_from_high=num("pct_from_high", res.get("pct_from_high")),
        change_1y=num("change_1y", res.get("change_1y")), change_1y_basis=_str(res.get("change_1y_basis")),
        change_3y=_num(res.get("change_3y")),
        since=dict(num("since", inf.get("change_since")), date=_str(n.get("since_date")) or _str(inf.get("date")), event=_str(inf.get("event")),
                   price_before=_num(inf.get("price_before"))),
        vs_history=dict(label=_str(hist.get("label")), text=_str(hist.get("text"))),
        valuation_now=_str(res.get("valuation_now")), valuation_history=_str(res.get("valuation_history")),
        consensus=_str(res.get("consensus")), backlog_vs_consensus=_str(res.get("backlog_vs_consensus")),
        market_awareness=_str(res.get("market_awareness")), reasoning=_str(res.get("reasoning")),
        data_problems=_str(res.get("data_problems")),
        check=dict(status=_str(check.get("status")) or "none", reason=_str(check.get("reason")),
                   corrections=[dict(field=_str(c.get("field")), old=_str(c.get("old")), new=_str(c.get("new")), why=_str(c.get("why")),
                                     source=_str(c.get("source"))) for c in check.get("corrections") or [] if isinstance(c, dict)]),
        resolved=[dict(field=_str(r.get("field")), value=_str(r.get("value")), sources=_str(r.get("sources")), effect=_str(r.get("effect")))
                  for r in resolved if isinstance(r, dict)],
        sources=[dict(url=_str(s.get("url")), date=_str(s.get("date")), says=_str(s.get("says"))) for s in res.get("sources") or [] if isinstance(s, dict)],
        note=_str(n.get("note")))


def _names():
    """Company names from the deep dives (private copy first)."""
    out = {}
    for p in (os.path.join(config.private_dir("research", "backlog", create=False), "deep-dives.json"),
              os.path.join(config.ROOT, "research", "backlog", "deep-dives.json")):
        if os.path.exists(p):
            with open(p) as fh:
                for c in json.load(fh).get("companies") or []: out.setdefault(c.get("ticker"), c.get("name") or "")
    return out


def build(run, notes=None, date=None, names=None):
    """The momentum file from a run ({results, checks, critic}) and notes ({as_of, overall, companies: {TICKER: {...}}})."""
    notes = notes or {}
    names = _names() if names is None else names
    checks = {c.get("ticker"): c for c in run.get("checks") or [] if isinstance(c, dict)}
    critic = run.get("critic") if isinstance(run.get("critic"), dict) else {}
    final = {f.get("ticker"): f for f in critic.get("final") or [] if isinstance(f, dict)}
    resolved = {}
    for r in critic.get("resolved") or []:
        if isinstance(r, dict): resolved.setdefault(r.get("ticker"), []).append(r)
    per = notes.get("companies") if isinstance(notes.get("companies"), dict) else {}
    comps = [entry(r, checks.get(r.get("ticker")), final.get(r.get("ticker")), resolved.get(r.get("ticker"), ()), per.get(r.get("ticker")),
                   names.get(r.get("ticker"), ""))
             for r in run.get("results") or [] if isinstance(r, dict) and r.get("ticker")]
    order = {c: i for i, c in enumerate(("early", "mid", "priced_in", "late", "unclear"))}
    comps.sort(key=lambda c: (order[c["call"]], c["ticker"]))
    counts = {c: sum(1 for x in comps if x["call"] == c) for c in CALLS}
    return dict(generated=date or datetime.date.today().isoformat(), as_of=_str(notes.get("as_of")), note=NOTE,
                question="Are we late on the move? Has the share price already moved to reflect the backlog growth?",
                overall=_str(notes.get("overall")) or _str(critic.get("overall")), counts=counts, calls=CALL_HELP,
                inconsistencies=[dict(tickers=_str(i.get("tickers")), issue=_str(i.get("issue")), fix=_str(i.get("fix")))
                                 for i in critic.get("inconsistencies") or [] if isinstance(i, dict)],
                method=_str(notes.get("method")), companies=comps)


def load(p=None):
    p = p or path()
    if not os.path.exists(p): return None
    with open(p) as fh: return json.load(fh)


def _pc(v, sign=True):
    return "n/a" if not isinstance(v, (int, float)) else f"{100 * v:+.0f}%" if sign else f"{100 * v:.0f}%"


def render(d):
    out = [f"# Are we late on the move? ({d.get('as_of') or d.get('generated')})", "", "Private copy only: prices come from quote sites. Research output, not investment advice.", ""]
    if d.get("overall"): out += [d["overall"], ""]
    out += ["| Company | Call | Confidence | 1 year | From 52-week high | Since backlog became public | Valuation vs own history |", "|---|---|---|---|---|---|---|"]
    for c in d.get("companies") or []:
        s = c["since"]
        out.append(f"| {c['name']} ({c['ticker']}) | {CALL_TEXT.get(c['call'], c['call'])} | {c['confidence']} | {_pc(c['change_1y']['value'])} | "
                   f"{_pc(c['pct_from_high']['value'])} | {_pc(s['value'])}{' (' + s['date'][:10] + ')' if s.get('date') and s.get('value') is not None else ''} | "
                   f"{c['vs_history']['label'] or 'n/a'} |")
    out += [""]
    for c in d.get("companies") or []:
        out += [f"## {c['name']} ({c['ticker']}): {CALL_TEXT.get(c['call'], c['call'])}, {c['confidence']} confidence", ""]
        if c.get("one_line"): out += [c["one_line"], ""]
        out += [f"- Price {c['price']['value']} ({c['price_date_text'] or c['price']['date']}; {c['price']['status'].replace('_', ' ')})",
                f"- Valuation now: {c['valuation_now']}", f"- Against its history: {c['vs_history']['text'] or c['valuation_history']}",
                f"- Consensus: {c['consensus']}", f"- Backlog against consensus: {c['backlog_vs_consensus']}",
                f"- Second check ({c['check']['status']}): {c['check']['reason']}", ""]
    return "\n".join(out) + "\n"


def write(d, p=None):
    p = _private(p or path())
    L.write_text(p, json.dumps(d, indent=1, ensure_ascii=False))
    L.write_text(_private(os.path.join(os.path.dirname(p), "momentum.md")), render(d))
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description="Are we late on the move? (private)")
    ap.add_argument("cmd", choices=["build", "report"])
    ap.add_argument("run", nargs="?")
    ap.add_argument("--notes")
    ap.add_argument("--date")
    a = ap.parse_args(argv)
    if a.cmd == "report":
        d = load()
        if not d: raise SystemExit("no momentum file yet; run build first")
        write(d); print(report_path()); return
    if not a.run: raise SystemExit("build needs the run file")
    with open(a.run) as fh: run = json.load(fh)
    run = run.get("result", run)
    notes = None
    if a.notes:
        with open(a.notes) as fh: notes = json.load(fh)
    d = build(run, notes, a.date)
    print(f"{len(d['companies'])} companies -> {write(d)} (private only)")


if __name__ == "__main__":
    main()
