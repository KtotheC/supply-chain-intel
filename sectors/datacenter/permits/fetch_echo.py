"""Data center air-permit facilities from EPA ECHO: NAICS 518210 plus name searches.
Run: python -m sectors.datacenter.permits.fetch_echo"""
import json, sys
from engine import config
from engine.ingestion.permits.echo import collect

NAMES = ["DATA CENTER", "DATACENTER", "AMAZON DATA", "MICROSOFT", "GOOGLE", "META PLATFORMS", "FACEBOOK",
         "VANTAGE", "QTS", "CYRUSONE", "DIGITAL REALTY", "EQUINIX", "STACK INFRASTRUCTURE", "ALIGNED",
         "CLOUDHQ", "COMPASS DATACENTERS", "IRON MOUNTAIN", "NTT", "SABEY", "SWITCH", "COREWEAVE", "ORACLE",
         "APPLIED DIGITAL", "CORE SCIENTIFIC", "EDGECORE", "PRIME DATA", "TIERPOINT", "FLEXENTIAL", "CRUSOE",
         "LINCOLN RACKHOUSE", "YONDR", "EDGECONNEX", "RAGINGWIRE", "CORESITE", "SERVERFARM", "PROVIDENCE DATA"]
QUERIES = [("naics_518210", {"p_ncs": "518210"})] + [("name:" + n, {"p_fn": n}) for n in NAMES]

if __name__ == "__main__":
    rows = collect(QUERIES)
    out = f"{config.data_dir('datacenter')}/echo_raw.json"
    json.dump(rows, open(out, "w"))
    print("unique facilities:", len(rows), "->", out, file=sys.stderr)
