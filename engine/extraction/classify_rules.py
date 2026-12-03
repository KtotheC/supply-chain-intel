"""Deterministic relationship classification for one passage.

The passage comes from filer A's document and names company B. The name of B
is replaced by the token <B> before matching, so patterns can be anchored to
B's position ("we rely on <B>", "<B> accounted for 21% of revenue").

Relationship types, always read as "A <type> B":
  supplies        A sells to B (B is A's customer)            -> A is a potential beneficiary
  purchases_from  A buys from B (B is A's supplier)
  competes_with   A and B compete
  licenses_to     A licenses technology to B (royalty revenue for A)
  licenses_from   A licenses technology from B
  contract_with   an agreement with B whose direction the text does not settle
  partner         joint venture, investment, alliance
  mentions        named, no relationship established

confidence: high   = an anchored pattern for the chosen type, no conflicting anchored pattern
            medium = only unanchored cue words, or an anchored pattern with weaker conflicts
            low    = mentions, or conflicting signals; candidates for the LLM stage
"""
import re

B = "<B>"
W = r"[^.;:]{0,140}?"  # same clause, lazily

def _rx(s): return re.compile(s, re.I)

# (type, strength, pattern). strength 2 = anchored to <B>, 1 = cue words only.
PATTERNS = [
    # A buys from B
    ("purchases_from", 2, _rx(rf"\b(rely|relies|relied|depend|depends|dependent)\s+(heavily\s+|primarily\s+|substantially\s+|significantly\s+)?(up)?on\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"{B}{W}\b(is|was|are|has been|remains)\s+(our|the company.s|its)\s+(sole|single|primary|principal|largest|main|key|major|exclusive)?\s*(supplier|source|foundry|vendor|manufacturer|contract manufacturer|provider)")),
    ("purchases_from", 2, _rx(rf"\b(sole|single|limited)[- ]source{W}{B}|{B}{W}\b(sole|single)[- ]source")),
    ("purchases_from", 2, _rx(rf"\b(manufactured|fabricated|produced|assembled|packaged|tested|supplied|provided)\s+(for us\s+)?by\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"\b(we|the company|it)\s+(purchase|purchases|purchased|procure|procures|source|sources|buy|buys|bought|obtain|obtains|lease|leases)\b{W}\bfrom\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"\b(our\s+)?(suppliers|vendors|foundries|contract manufacturers|subcontractors|foundry partners)\s*,?\s*(include|including|such as|like|are|primarily)\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"{B}{W}\b(manufactures|fabricates|assembles|produces|supplies|provides|packages)\s+(substantially all\s+|all\s+|most\s+|a majority\s+|certain\s+)?(of\s+)?(our|us\b|the company.s)")),
    ("purchases_from", 2, _rx(rf"\b(purchases|purchase commitments|purchase obligations|payments)\s+(from|to)\s+{B}")),
    ("purchases_from", 1, _rx(r"\b(suppliers?|vendors?|foundr(y|ies)|wafers?|contract manufactur\w*|sole[- ]sourced?|single[- ]sourced?|procure\w*|supply agreement)\b")),
    # A sells to B
    ("supplies", 2, _rx(rf"{B}{W}\baccounted for\b{W}\d{{1,2}}(\.\d+)?\s?%")),
    ("supplies", 2, _rx(rf"\d{{1,2}}(\.\d+)?\s?%\s+of\s+(our\s+|the company.s\s+|its\s+)?(total\s+|net\s+|consolidated\s+)*(revenues?|sales|net sales)\b{W}{B}")),
    ("supplies", 2, _rx(rf"\b(sales|shipments|revenues?|deliveries)\s+(to|from)\s+{B}")),
    ("supplies", 2, _rx(rf"{B}{W}\b(is|was|became|remains|has been)\s+(one of\s+)?(our|the company.s|its)\s+(largest|biggest|most significant|significant|major|principal|key|anchor|primary|first)?\s*(customer|client|tenant|offtaker|end customer)s?")),
    ("supplies", 2, _rx(rf"\b(our\s+)?(customers|clients|tenants|end customers|end users)\s*,?\s*(include|including|such as|like|are|consist of)\b{W}{B}")),
    ("supplies", 2, _rx(rf"\b(we|the company|it)\s+(sell|sells|sold|supply|supplies|supplied|deliver|delivers|delivered|ship|ships|shipped|provide|provides|provided|lease|leases|leased)\b{W}\bto\b\s+{B}")),
    ("supplies", 2, _rx(rf"{B}[^.;:%]{{0,40}}?\b(purchased|purchases|ordered|orders|awarded us|selected us|selected the company|leased|signed|committed to (purchase|lease|buy))\b")),
    ("supplies", 2, _rx(rf"\b(purchase orders?|orders?|awards?|backlog)\s+(from|with|for)\s+{B}")),
    ("supplies", 2, _rx(rf"\b(lease|colocation|hosting|capacity|power purchase|offtake|master services|supply|services)\s+agreements?\s+(with|for)\s+{B}")),
    ("supplies", 1, _rx(r"\b(customers?|clients?|tenants?|accounted for|% of (our )?(total |net )?(revenue|sales)|backlog|offtake|hyperscal\w*)\b")),
    # competition
    ("competes_with", 2, _rx(rf"\b(compete|competes|competed|competing)\s+(directly\s+|primarily\s+)?(with|against)\b{W}{B}|\bcompetitors\s*,?\s*(include|including|such as|like|are)\b{W}{B}|{B}{W}\b(is|are)\s+(a\s+|our\s+)?(principal\s+|primary\s+|major\s+|main\s+)?competitors?")),
    ("competes_with", 1, _rx(r"\bcompet(e|es|ed|ing|itors?|ition|itive)\b")),
    # licensing
    ("licenses_to", 2, _rx(rf"\b(license|licenses|licensed|licensing)\s+(our|its)\b{W}\bto\b\s+{B}|{B}{W}\b(licenses|licensed|pays|paid)\s+(our|us|royalt)|\broyalt(y|ies)\s+(revenue\s+)?(from|paid by|received from)\s+{B}")),
    ("licenses_from", 2, _rx(rf"\b(we|the company|it)\s+(license|licenses|licensed|in-license\w*)\b{W}\bfrom\b\s+{B}|\broyalt(y|ies)\s+(to|payable to|paid to)\s+{B}|\blicensed from\s+{B}")),
    # agreements without direction
    ("contract_with", 2, _rx(rf"\b(agreement|contract|arrangement|memorandum of understanding|mou|letter of intent|purchase order)\s+(with|from)\s+{B}|{B}{W}\b(agreement|contract)\b")),
    ("contract_with", 1, _rx(r"\b(agreements?|contracts?|awarded|award)\b")),
    # partnerships and investment
    ("partner", 2, _rx(rf"\b(partnership|partnered|partner|collaboration|collaborate|joint venture|strategic alliance|strategic relationship)\s+(with|between)\b{W}{B}|{B}{W}\b(invested|investment|equity stake|warrants?)\b")),
    ("partner", 1, _rx(r"\b(partner(s|ship|ed)?|collaborat\w+|joint venture|invest(ed|ment))\b")),
]

PCT_REV = _rx(r"(\d{1,2}(?:\.\d{1,2})?)\s?%\s+(?:and\s+\d{1,2}(?:\.\d{1,2})?\s?%\s+)?of\s+(?:our\s+|the\s+company.s\s+|its\s+)?(?:total\s+|net\s+|consolidated\s+)*(?:revenues?|sales|net sales)")
PCT_PURCH = _rx(r"(\d{1,2}(?:\.\d{1,2})?)\s?%\s+of\s+(?:our\s+|the\s+company.s\s+|its\s+)?(?:total\s+)?(?:purchases|inventory purchases|cost of (?:revenue|sales|goods sold)|raw materials?)")
MONEY = _rx(r"\$\s?(\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*(billion|million|thousand|bn|mm|m)\b")
SCALE = {"billion": 1e9, "bn": 1e9, "million": 1e6, "mm": 1e6, "m": 1e6, "thousand": 1e3}
DIRECTIONAL = {"supplies", "purchases_from", "licenses_to", "licenses_from"}
OPPOSITE = {"supplies": "purchases_from", "purchases_from": "supplies", "licenses_to": "licenses_from", "licenses_from": "licenses_to"}
# Tie-break order when two anchored patterns match equally often: the more specific relationship wins.
PRIORITY = ["licenses_to", "licenses_from", "supplies", "purchases_from", "competes_with", "contract_with", "partner"]

def anonymize(text, name):
    """Replace every occurrence of B's matched name with <B>."""
    return re.sub(r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])", B, text)

def classify(passage, name):
    """Classify a passage from A's filing that names B (matched as `name`)."""
    t = anonymize(passage, name)
    strong, weak = {}, {}
    for typ, strength, rx in PATTERNS:
        if rx.search(t):
            (strong if strength == 2 else weak)[typ] = (strong if strength == 2 else weak).get(typ, 0) + 1
    out = dict(type="mentions", confidence="low", signals=sorted([f"{k}:anchored" for k in strong] + [f"{k}:cue" for k in weak]))
    if strong:
        # anchored competition and licensing beat generic customer/supplier cue words
        best = max(strong, key=lambda k: (strong[k], -PRIORITY.index(k)))
        conflicts = [k for k in strong if k != best and (k == OPPOSITE.get(best) or (best in DIRECTIONAL) != (k in DIRECTIONAL) and k != "contract_with")]
        out["type"] = best
        out["confidence"] = "high" if not conflicts else "medium" if strong[best] > max(strong[k] for k in conflicts) else "low"
    elif weak:
        directional = {k: v for k, v in weak.items() if k in DIRECTIONAL}
        if len(directional) == 1:
            out["type"], out["confidence"] = next(iter(directional)), "medium"
        elif not directional:
            best = max(weak, key=lambda k: (weak[k], -PRIORITY.index(k)))
            out["type"], out["confidence"] = best, "medium" if best == "competes_with" else "low"
        else:
            out["type"], out["confidence"] = "mentions", "low"
    m = PCT_REV.search(t)
    if m and out["type"] == "supplies" and B in t:
        out["exposure_pct"] = float(m.group(1))   # B's share of A's revenue
    m = PCT_PURCH.search(t)
    if m and out["type"] == "purchases_from" and B in t:
        out["purchase_share_pct"] = float(m.group(1))   # B's share of A's purchases
    m = MONEY.search(t)
    if m and out["type"] in DIRECTIONAL | {"contract_with"}:
        out["contract_value_usd"] = float(m.group(1).replace(",", "")) * SCALE[m.group(2).lower()]
    return out
