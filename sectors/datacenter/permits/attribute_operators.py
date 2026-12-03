"""Filter EPA ECHO air-permit facilities to data centers and attribute operators.

Run: python -m sectors.datacenter.permits.attribute_operators
"""
import json, re, sys

# (regex on facility name, operator node id, basis)
# basis "name": operator appears in the permit name.
# basis "alias": shell LLC tied to the operator in public reporting.
OPERATORS = [
    (r"\bAMAZON\b|\bVADATA\b", "AMZN", "name"),
    (r"\bMICROSOFT\b", "MSFT", "name"),
    (r"\bGOOGLE\b", "GOOGL", "name"),
    (r"\bGREATER KUDU\b|\bRAVEN NORTHBROOK\b", "META", "alias"),
    (r"\bORACLE\b", "ORCL", "name"),
    (r"\bEQUINIX\b", "EQIX", "name"),
    (r"\bDIGITAL REALTY\b|\bDIGITAL (LOUDOUN|LAKESIDE|GRAND AVENUE|THIRD)\b", "DLR", "name"),
    (r"\bIRON MOUNTAIN (DATA|INFORMATION)\b|^IRON MOUNTAIN$", "IRM", "name"),
    (r"\bCORE SCIENTIFIC\b", "CORZ", "name"),
    (r"\bCORESITE\b", "CoreSite", "name"),
    (r"\bVANTAGE (DATA|TX|WI)\b", "Vantage Data Centers", "name"),
    (r"\bQTS\b|QUALITY TECHNOLOGY SERVICES|QUALITY INVESTMENT PROPERTIES", "QTS", "name"),
    (r"\bCYRUS ?ONE\b", "CyrusOne", "name"),
    (r"\bALIGNED\b", "Aligned Data Centers", "name"),
    (r"\bSTACK INFRASTRUCTURE\b|^SI NVA", "Stack Infrastructure", "name"),
    (r"\bCOMPASS (DATACENTERS|IAD)\b", "Compass Datacenters", "name"),
    (r"\bEDGE ?CONNEX\b", "EdgeConneX", "name"),
    (r"\bCRUSOE\b", "Crusoe", "name"),
    (r"\bNTT GLOBAL\b", "NTT Data", "name"),
    (r"\bSWITCH LTD\b|\bSUPERNAP\b", "Switch", "name"),
    (r"\bTIERPOINT\b", "TierPoint", "name"),
    (r"\bFLEXENTIAL\b", "Flexential", "name"),
    (r"\bDATABANK\b", "DataBank", "name"),
    (r"\bH5 (DATA|FUND)\b", "H5 Data Centers", "name"),
    (r"\bNOVVA\b", "Novva", "name"),
    (r"\bCLOUD ?HQ\b", "CloudHQ", "name"),
    (r"\bYONDR\b", "Yondr", "name"),
    (r"\bSABEY\b", "Sabey", "name"),
    (r"\bNYDIG\b", "NYDIG", "name"),
    (r"\bEDGED\b", "EdgeCore/EdgED", "name"),
    (r"\bSTREAM DATA\b", "Stream Data Centers", "name"),
    (r"\bPRIME DATA\b", "Prime Data Centers", "name"),
    (r"\bCOLOGIX\b", "Cologix", "name"),
    (r"\bAPPLE INC\b", "Apple", "name"),
]
OPS = [(re.compile(p), op, basis) for p, op, basis in OPERATORS]
DC_NAME = re.compile(r"DATA ?C(ENTER|TR)|DATACENTER|DATA CAMPUS|COLOCATION|SUPERCOMP|HIGH PERFORMANCE COMPUT|DATA STORAGE|SERVER ?FARM")
# Name-search hits outside hosting NAICS are kept only when they look like data centers
# or match an operator pattern AND are not in clearly unrelated industries.
NOISE_NAICS = re.compile(r"^(11|21|22|31|32|33[0-8]|42|44|45|48|49|62|72|81)")

def keep(x):
    naics = (x.get("AIRNAICS") or "").strip()
    name = x["AIRName"].upper()
    if "518210" in naics: return True
    if DC_NAME.search(name): return True
    if any(rx.search(name) for rx, _, _ in OPS):
        codes = naics.split()
        return not codes or not all(NOISE_NAICS.match(c) for c in codes if c not in ("339999", "999999"))
    return False

def main(src, out):
    raw = json.load(open(src))
    rows = []
    for x in raw:
        if not keep(x): continue
        try: lat, lon = float(x["FacLat"]), float(x["FacLong"])
        except (TypeError, ValueError): continue
        name = x["AIRName"].upper()
        op, basis = None, None
        for rx, o, b in OPS:
            if rx.search(name): op, basis = o, b; break
        rows.append(dict(
            id=x["SourceID"], name=x["AIRName"].strip(), city=(x.get("AIRCity") or "").title(),
            state=x["AIRState"], county=x.get("AIRCounty"), lat=round(lat, 5), lon=round(lon, 5),
            status=x["AIRStatus"], programs=x.get("AIRPrograms"), naics=x.get("AIRNAICS"),
            operator=op, basis=basis, registry=x.get("RegistryID"),
            viol=x.get("AIRComplStatus"), url=f"https://echo.epa.gov/detailed-facility-report?fid={x.get('RegistryID')}"))
    json.dump(rows, open(out, "w"), indent=0)
    from collections import Counter
    print(len(rows), "facilities;", sum(1 for r in rows if r["operator"]), "attributed", file=sys.stderr)
    print(Counter(r["operator"] for r in rows).most_common(40), file=sys.stderr)
    print(Counter(r["state"] for r in rows).most_common(12), file=sys.stderr)

if __name__ == "__main__":
    from engine import config
    d = config.data_dir("datacenter")
    main(f"{d}/echo_raw.json", f"{d}/permits.json")
