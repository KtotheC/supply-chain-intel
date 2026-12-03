"""Aviation aftermarket: engines, life-limited parts, repair and PMA replacement parts.

Starting universe for the GE90 and AIRI hypotheses (research/hypotheses). Small on
purpose: the discovery stage grows it from filings. Same format as datacenter.
Planned non-SEC sources: FAA PMA holders, FAA Airworthiness Directives.
"""
TIERS = {
    "materials": ("Superalloys, forgings & castings", 0),
    "parts":     ("Components & sub-assemblies", 1),
    "repair":    ("Component repair & PMA parts", 2),
    "engines":   ("Engine makers & overhaul", 3),
    "airframe":  ("Airframers & defense primes", 4),
}
ANCHOR_TIERS = {"materials", "parts", "repair", "engines", "airframe"}

COMPANIES = [
    ("CRS", "Carpenter Technology", "materials", ["Carpenter Technology"]),
    ("ATI", "ATI", "materials", ["ATI Inc.", "Allegheny Technologies"]),
    ("HWM", "Howmet Aerospace", "materials", ["Howmet"]),
    ("WWD", "Woodward", "parts", ["Woodward"]),
    ("AME", "AMETEK", "parts", ["AMETEK"]),
    ("AIRI", "Air Industries Group", "parts", ["Air Industries Group"]),
    ("TDG", "TransDigm", "parts", ["TransDigm"]),
    ("HEI", "HEICO", "repair", ["HEICO"]),
    ("SARO", "StandardAero", "repair", ["StandardAero"]),
    ("GE", "GE Aerospace", "engines", ["GE Aerospace", "General Electric"]),
    ("RTX", "RTX", "engines", ["RTX", "Pratt & Whitney", "Raytheon Technologies"]),
    ("BA", "Boeing", "airframe", ["Boeing"]),
    ("LMT", "Lockheed Martin", "airframe", ["Lockheed Martin"]),
]
EXCLUDE = {}
