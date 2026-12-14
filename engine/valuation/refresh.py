"""What to refresh, and when.

Each dataset has a cadence:
  daily          share price; market cap and EV; valuation percentiles (licensed: they come from provider prices)
  on new filing  shares outstanding, warrants and convertibles (10-K, 10-Q, 8-K); supply-chain relationships and
                 commercial commitments (10-K, 10-Q, 8-K and their exhibits)
  quarterly      revenue and earnings: a new 10-K or 10-Q

New filings are detected from SEC submissions (data.sec.gov, through engine.ingestion.sec.http.fetch: cached and
rate-limited): a filing of one of the dataset's forms dated after the latest one seen when the dataset was last
refreshed. State is kept per dataset:
  sectors/<sector>/data/refresh_state.json              unlicensed datasets and the latest filing seen per company
  private/sectors/<sector>/data/refresh_state.json      licensed datasets (never committed)
Run:
  python -m engine.valuation.refresh --sector datacenter [--private] [--dry-run] [--provider tiingo] [--tickers A,B]
--dry-run prints what is due and writes nothing. Without it, the datasets this module can run itself (the valuation
group: it calls engine.valuation.history) are run and their state recorded; for the rest the command is printed and
the state keeps "pending since", so a missed refresh stays visible. A day with no new filing and a current daily
dataset is "current".
"""
import argparse, datetime, json, os, sys
from engine import config
from engine.ingestion.market_data import licensing
from engine.valuation import structural

D = datetime.date.fromisoformat
PERIODIC = ("10-K", "10-Q", "10-K/A", "10-Q/A", "10-KT", "20-F", "40-F", "6-K")
EVENTS = PERIODIC + ("8-K", "8-K/A")
# name, cadence, forms that trigger it, licensed, how it is refreshed
DATASETS = [
    dict(name="share_price", cadence="daily", forms=(), licensed=True, runner="valuation", command="engine.valuation.history --provider <provider>"),
    dict(name="market_cap_ev", cadence="daily", forms=(), licensed=True, runner="valuation", command="engine.valuation.history --provider <provider>"),
    dict(name="valuation_percentiles", cadence="daily", forms=(), licensed=True, runner="valuation", command="engine.valuation.history --provider <provider>"),
    dict(name="shares_warrants_convertibles", cadence="on_new_filing", forms=EVENTS, licensed=False, runner="valuation", command="engine.valuation.history --provider <provider>"),
    dict(name="revenue_earnings", cadence="quarterly", forms=PERIODIC, licensed=False, runner=None, command="engine.discovery.sec_search --refresh"),
    dict(name="supply_chain_relationships", cadence="on_new_filing", forms=EVENTS, licensed=False, runner=None,
         command="engine.ingestion.sec.filing_text, engine.extraction.passages, engine.verification.relationships"),
    dict(name="commercial_commitments", cadence="on_new_filing", forms=EVENTS, licensed=False, runner=None, command="engine.extraction.commitments, engine.valuation.contracts"),
]
CADENCE_DAYS = {"quarterly": 100}   # a quarterly dataset with no new filing is also due after this many days

def last_business_day(today):
    d = D(today)
    while d.weekday() >= 5: d -= datetime.timedelta(days=1)
    return d.isoformat()

def latest_filings(subs, forms=EVENTS):
    """{cik: [{form, date, accn}]} (filings of the given forms) from {cik: submissions json}."""
    return {cik: [dict(form=x["form"], date=x["date"], accn=x["accn"]) for x in structural.filings(sub) if x["form"] in forms and x["date"]]
            for cik, sub in subs.items()}

def is_new(x, cik, seen, seen_accn):
    """A filing is new when dated after the latest seen for the company, or the same day with an accession number not seen then."""
    d = seen.get(cik) or ""
    if x["date"] != d: return x["date"] > d
    return cik in seen_accn and x.get("accn") not in seen_accn[cik]

def due(ds, last, seen, filings, today, seen_accn=None):
    """(due, reason, [ciks with a new filing]) for one dataset.
    last: ISO date of its last refresh or None; seen: {cik: latest filing date seen then}; seen_accn: {cik: accession numbers
    filed on that date}; filings: {cik: [filing]}."""
    seen_accn = seen_accn or {}
    if ds["cadence"] == "daily":
        lbd = last_business_day(today)
        if last is None: return True, "never refreshed", []
        return (last < lbd, f"last refreshed {last}, latest business day {lbd}" if last < lbd else "current", [])
    if last is None and not seen: return True, "never refreshed", sorted(filings)
    new = sorted(cik for cik, fl in filings.items() if any(x["form"] in ds["forms"] and is_new(x, cik, seen, seen_accn) for x in fl))
    if new: return True, f"new filings for {len(new)} companies since {last or 'the last partial run'}", new
    if ds["cadence"] in CADENCE_DAYS and (D(today) - D(last)).days > CADENCE_DAYS[ds["cadence"]]:
        return True, f"no new filing, but last refreshed {last} (more than {CADENCE_DAYS[ds['cadence']]} days)", []
    return False, "current", []

def state_paths(sector):
    pub = os.path.join(config.data_dir(sector), "refresh_state.json")
    return pub, licensing.private_twin(pub, create=False)

def load_state(sector):
    pub, priv = state_paths(sector)
    st = {"datasets": {}, "companies": {}}
    for p in (pub, priv):
        if os.path.exists(p):
            with open(p) as fh: j = json.load(fh)
            st["datasets"].update(j.get("datasets", {})); st["companies"].update(j.get("companies", {}))
    return st

def save_state(sector, st, today):
    """Licensed datasets go to private/, everything else to the tracked file."""
    pub, priv = state_paths(sector)
    lic = {d["name"] for d in DATASETS if d["licensed"]}
    licensing.write_text(pub, json.dumps(dict(sector=sector, updated=today, datasets={k: v for k, v in st["datasets"].items() if k not in lic},
                                              companies=st["companies"]), indent=1))
    licensing.write_text(licensing.private_twin(pub), json.dumps(dict(sector=sector, updated=today, datasets={k: v for k, v in st["datasets"].items() if k in lic}), indent=1))

def companies(sector, want=None):
    D_ = licensing.read_json(os.path.join(config.data_dir(sector), "discovered.json"))["companies"]
    from engine.ingestion.sec import identity as ID
    out = [(c["cik"], ID.quote_ticker(c)) for c in D_]        # the ticker the valuation run prices (identity.quote_ticker)
    return [(cik, t) for cik, t in out if t and (not want or t.upper() in want)]

def get_submissions(cos, fetch):
    subs, failed = {}, []
    for cik, t in cos:
        try:
            b = fetch(f"https://data.sec.gov/submissions/CIK{cik}.json")
            if b: subs[cik] = json.loads(b)
        except Exception as e:
            failed.append(t); print(f"{t}: submissions failed ({e})", file=sys.stderr)
    return subs, failed

def plan(sector, today, st, filings, tickers):
    """One entry per dataset: due or current, why, and the companies with new filings."""
    out = []
    for ds in DATASETS:
        s = st["datasets"].get(ds["name"], {})
        ok, why, ciks = due(ds, s.get("last_refresh"), s.get("seen", {}), filings, today, s.get("seen_accn", {}))
        out.append(dict(dataset=ds["name"], cadence=ds["cadence"], due=ok, reason=why, companies=[tickers.get(c, c) for c in ciks],
                        licensed=ds["licensed"], command=ds["command"], pending_since=s.get("pending_since")))
    return out

def main(argv=None, fetch=None, today=None, run_valuation=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--private", action="store_true", help="refresh with the full licensed outputs under private/")
    ap.add_argument("--dry-run", action="store_true", help="print what is due; write nothing")
    ap.add_argument("--provider", default="csv", help="price provider for the valuation datasets (csv, tiingo)")
    ap.add_argument("--tickers", default="")
    a = ap.parse_args(argv)
    today = today or datetime.date.today().isoformat()
    if fetch is None:
        from engine.ingestion.sec.http import fetch
    cos = companies(a.sector, {t.upper() for t in a.tickers.split(",") if t})
    tick = {cik: t for cik, t in cos}
    subs, failed = get_submissions(cos, fetch)
    filings = latest_filings(subs)
    st = load_state(a.sector)
    pl = plan(a.sector, today, st, filings, tick)
    for p in pl:
        print(f"{p['dataset']:<30} {p['cadence']:<14} {'DUE' if p['due'] else 'current':<8} {p['reason']}" + ("  [licensed: state under private/]" if p["licensed"] else ""))
        if p["due"] and p["companies"]: print(f"{'':<30} companies: {', '.join(p['companies'][:12])}" + (" ..." if len(p["companies"]) > 12 else ""))
        if p["due"] and p["dataset"] not in [d["name"] for d in DATASETS if d["runner"]]: print(f"{'':<30} run: python -m {p['command']} --sector {a.sector}")
    if failed: print(f"submissions not read for {len(failed)} companies: {', '.join(failed[:12])}; their filings were not checked", file=sys.stderr)
    if a.dry_run: return pl
    top = {}   # cik -> (latest filing date, accession numbers filed that day)
    for cik, fl in filings.items():
        if fl:
            m = max(x["date"] for x in fl); top[cik] = (m, sorted(x["accn"] for x in fl if x["date"] == m and x["accn"]))
    for cik, t in tick.items():
        if cik in filings:
            last = max(filings[cik], key=lambda x: x["date"], default=None)
            st["companies"][cik] = dict(ticker=t, checked=today, latest_filing=last and dict(form=last["form"], date=last["date"], accn=last["accn"]))
    run_it = any(p["due"] for p in pl if next(d for d in DATASETS if d["name"] == p["dataset"])["runner"] == "valuation")
    valued = None   # tickers the run valued; None: the runner does not say (every requested company is taken as valued)
    ran = False
    if run_it:
        argv2 = ["--sector", a.sector, "--provider", a.provider] + (["--private"] if a.private else []) + (["--tickers", a.tickers] if a.tickers else [])
        try:
            if run_valuation: res = run_valuation(argv2)
            else:
                from engine.valuation import history
                res = history.main(argv2)
            ran = True
            valued = None if res is None else {t.upper() for t in res}
        except BaseException as e:
            print(f"valuation refresh failed: {type(e).__name__}: {e}", file=sys.stderr)
            for ds in DATASETS:
                if ds["runner"] == "valuation": st["datasets"].setdefault(ds["name"], {})["last_error"] = f"{today}: {type(e).__name__}"
            if isinstance(e, KeyboardInterrupt): save_state(a.sector, st, today); raise
    # State is per company: a dataset is "refreshed" only when every company asked for was valued and the run was not a subset
    got = {cik for cik, t in tick.items() if valued is None or t.upper() in valued}
    whole = ran and not a.tickers.strip() and bool(tick) and got == set(tick)
    for p, ds in zip(pl, DATASETS):
        s = st["datasets"].setdefault(ds["name"], {})
        if ds["runner"] == "valuation" and p["due"] and ran:
            s.setdefault("seen", {}); s.setdefault("seen_accn", {}); s.setdefault("companies", {})
            for cik in got:
                s["companies"][cik] = dict(ticker=tick[cik], last_refresh=today)
                if cik in top: s["seen"][cik], s["seen_accn"][cik] = top[cik][0], top[cik][1]
            s["provider"] = a.provider
            if whole: s.update(last_refresh=today, pending_since=None, last_error=None, partial=None)
            else:
                s["pending_since"] = s.get("pending_since") or today
                s["partial"] = f"{today}: {len(got)} of {len(tick)} companies valued" + ("; --tickers subset" if a.tickers.strip() else "")
                if not got: s["last_error"] = f"{today}: no company valued"
        elif p["due"]:
            s["pending_since"] = s.get("pending_since") or today
    save_state(a.sector, st, today)
    return pl

if __name__ == "__main__":
    main()
