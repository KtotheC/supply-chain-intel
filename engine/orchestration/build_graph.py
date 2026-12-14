"""Merge co-mention counts, text-classified relations and discovered companies
into site/chain.json for the page.

Link direction is always supplier -> customer:
  A says B is its supplier  -> B -> A   (verified)
  A says B is its customer  -> A -> B   (verified)
  anything else             -> by tier  (unverified lead), same-tier pairs dropped
Usage: python3 build_chain.py data/sec_edges.json data/relations.json data/discovered.json site/chain.json
"""
import json, sys
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec import identity as ID

def money(f): return f and f.get("val")

def main(sector, edges_f, rel_f, disc_f, out_f):
    TIERS = config.load_sector(sector).TIERS
    E = json.load(open(edges_f)); R = json.load(open(rel_f)); Dc = LIC.read_json(disc_f)
    nodes = {}
    for n in E["nodes"]:
        nodes[n["id"]] = dict(id=n["id"], name=n["name"], ticker=n.get("ticker"), cik=n.get("cik"), tier=n["tier"],
                              level=TIERS[n["tier"]][1], tierName=TIERS[n["tier"]][0])
    for c in Dc["companies"]:
        # the node's ticker is the company's equity line only (identity.quote_ticker: its equity_ticker; None for a debt,
        # preferred or unknown-type line, or a delisted, pending or unlisted equity), and so is its exchange; the share
        # count belongs to the equity, so a company with no equity line carries none
        tk = ID.quote_ticker(c)
        ex = next((x for t, x in zip(c.get("tickers") or [], c.get("exchanges") or []) if t == tk), None) if tk else None
        nodes["cik:" + c["cik"]] = dict(id="cik:" + c["cik"], name=(c["name"] or "").title() if (c["name"] or "").isupper() else c["name"],
            ticker=tk, cik=c["cik"], tier="disc", level=None, tierName="Discovered: " + (c.get("sicDesc") or "").capitalize(),
            disc=True, rev=money(c["revenue"]), revEnd=(c["revenue"] or {}).get("end"), ni=money(c["netIncome"]),
            flt=money(c["float"]), fltEnd=(c["float"] or {}).get("end"), exch=ex)
        m = c.get("metrics") or {}
        if not tk: m = {k: v for k, v in m.items() if k != "shares"}
        # market cap, EV and liquidity need a price; they stay null rather than borrowing the float. pxDate dates them, so it
        # is written only next to one of them; the public copy (licensing.scrub in write_split) nulls the date with the values
        # it withholds, and the private twin keeps both
        px = {k: m.get(x) for k, x in (("mcap", "market_cap"), ("ev", "enterprise_value"), ("adv", "adv_usd_30d"))}
        nodes["cik:" + c["cik"]].update(**px, pxDate=m.get("price_date") if any(v is not None for v in px.values()) else None,
            shares=m.get("shares"), cash=m.get("cash"), debt=m.get("debt"), bsDate=m.get("balance_sheet_date"))
    links = {}
    def link(s, c):
        return links.setdefault((s, c), dict(s=s, c=c, docs=0, verified=False, kinds=set(), pct=None, quotes=[]))
    # co-mention weights (universe only)
    for e in E["edges"]:
        a, b = nodes.get(e["source"]), nodes.get(e["target"])
        if not a or not b or a["level"] == b["level"]: continue
        s, c = (a, b) if a["level"] < b["level"] else (b, a)
        L = link(s["id"], c["id"]); L["docs"] += e["docs"]
        if not L.get("ev"): L["ev"] = e["evidence"][:1]
    # classified relationships (engine.verification.relationships)
    SUP = {"supplies": True, "licenses_to": True, "purchases_from": False, "licenses_from": False}
    for r in R["relationships"]:
        a, b = nodes.get(r["subject"]), nodes.get(r["object"])
        if not a or not b or r["type"] == "competes_with": continue
        t = r["type"]
        if t in SUP:
            s_, c_ = (a, b) if SUP[t] else (b, a)
            # confirmed = high confidence; medium is a likely lead that still needs review
            ver = r["confidence"] == "high"
            if r["confidence"] == "medium": L0 = link(*((a["id"], b["id"]) if SUP[t] else (b["id"], a["id"]))); L0["likely"] = True
        else:  # contract, partner, mention: direction by tier, never confirmed
            if a["level"] is None or b["level"] is None or a["level"] == b["level"]: continue
            s_, c_ = (a, b) if a["level"] < b["level"] else (b, a); ver = False
        L = link(s_["id"], c_["id"])
        L["verified"] |= ver; L["kinds"].add(t)
        L["corroborated"] = L.get("corroborated", False) or r["corroborated"]
        rank = {"high": 3, "medium": 2, "low": 1}
        if t in SUP and r["confidence"] != "low" and rank[r["confidence"]] > rank.get(L.get("conf"), 0): L["conf"] = r["confidence"]
        if r.get("exposure_pct") is not None and t == "supplies" and r["confidence"] != "low":  # supplier disclosed customer share of its revenue
            if r["exposure_pct"] > (L["pct"] or 0):
                L["pct"], L["pctQ"] = r["exposure_pct"], r.get("exposure_qualifier")
        if r.get("combined_exposure_pct") and t == "supplies": L["pctComb"] = r["combined_exposure_pct"]
        if r.get("contract_value_usd"): L["value"] = max(L.get("value") or 0, r["contract_value_usd"])
        for q in r["evidence"][:3]:
            L["quotes"].append(dict(t=q["passage"], by=a["name"], cls=t, conf=q["confidence"], form=q["form"], date=q["filing_date"],
                                    acc=q["accession"], url=q["url"], pct=q.get("exposure_pct"), pctQ=q.get("exposure_qualifier"), llm=bool(q.get("llm"))))
    out_links = []
    for L in links.values():
        L["kinds"] = sorted(L["kinds"])
        rank = {"high": 0, "medium": 1, "low": 2}
        L["quotes"] = sorted(L["quotes"], key=lambda q: (q["pct"] is None, rank.get(q["conf"], 3), q["cls"] not in SUP, -int(q["date"][:4]), len(q["t"])))[:4]
        if not L["docs"] and not L["quotes"]: continue
        out_links.append(L)
    used = {x for L in out_links for x in (L["s"], L["c"])}
    disc_nodes = [n for n in nodes.values() if n.get("disc") and n["id"] in used]
    for n in disc_nodes:  # place a discovered company one step upstream of the most upstream tracked company it supplies
        lv = [nodes[L["c"]]["level"] for L in out_links if L["s"] == n["id"] and nodes[L["c"]]["level"] is not None]
        lv2 = [nodes[L["s"]]["level"] for L in out_links if L["c"] == n["id"] and nodes[L["s"]]["level"] is not None]
        n["level"] = max(0, min(lv) - 1) if lv else min(6, max(lv2) + 1) if lv2 else 1
    keep = [n for n in nodes.values() if not n.get("disc") or n["id"] in used]
    LIC.write_split(out_f, dict(generated=E["generated"], window=E["window"], tiers=TIERS, nodes=keep, links=out_links,
                   candidates=[dict(name=c["name"], n=c["n"], filers=c["filers"], quote=dict(text=c["example"]["passage"], url=c["example"]["url"])) for c in R.get("candidates", []) if c.get("example")], excluded=E.get("excluded", [])), separators=(",", ":"))
    print(f"{len(keep)} nodes ({len(disc_nodes)} discovered), {len(out_links)} links, "
          f"{sum(L['verified'] for L in out_links)} verified, {sum(1 for L in out_links if L['pct'])} with % of revenue", file=sys.stderr)

def cli():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    a = ap.parse_args()
    d = config.data_dir(a.sector)
    main(a.sector, f"{d}/sec_edges.json", f"{d}/relationships.json", f"{d}/discovered.json", f"{config.sector_dir(a.sector)}/site/chain.json")

if __name__ == "__main__":
    cli()
