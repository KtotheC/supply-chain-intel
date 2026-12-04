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
    ("purchases_from", 2, _rx(rf"\b(rely|relies|relied|depend|depends|dependent)\s+(heavily\s+|primarily\s+|substantially\s+|significantly\s+)?(up)?on\b(?!\s+(\w+\s+){{0,3}}(adoption|demand|spending|success|growth|ability|continued)\b){W}{B}(?![^.;]{{0,120}}\b(demand|revenues?|purchases from us|orders|obligations under|as a customer|capacity|adoption|spending)\b)")),
    ("purchases_from", 2, _rx(rf"{B}{W}\b(is|was|are|has been|remains)\s+(our|the company.s|its)\s+(sole|single|primary|principal|largest|main|key|major|exclusive)?\s*(supplier|source|foundry|vendor|manufacturer|contract manufacturer|provider)")),
    ("purchases_from", 2, _rx(rf"\b(sole|single|limited)[- ]source{W}{B}|{B}{W}\b(sole|single)[- ]source")),
    ("purchases_from", 2, _rx(rf"\b(manufactured|fabricated|produced|assembled|packaged|tested|supplied|provided)\s+(for us\s+)?by\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"\b(we|the company|it)\s+(purchase|purchases|purchased|procure|procures|source|sources|buy|buys|bought|obtain|obtains|lease|leases)\b{W}\bfrom\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"\b(our\s+)?(suppliers|vendors|foundries|contract manufacturers|subcontractors|foundry partners)\s*,?\s*(include|including|such as|like|are|primarily)\b{W}{B}")),
    ("purchases_from", 2, _rx(rf"{B}{W}\b(manufactures|fabricates|assembles|produces|supplies|provides|packages)\s+(substantially all\s+|all\s+|most\s+|a majority\s+|certain\s+)?(of\s+)?(our|us\b|the company.s)")),
    ("purchases_from", 2, _rx(rf"\b(purchases|purchase commitments|purchase obligations|payments)\s+(from|to)\s+{B}")),
    ("purchases_from", 2, _rx(rf"\b(purchase|buy|procure|source|obtain|license)\s+(?!orders?\b)(\w+\s+){{0,4}}?from\s+{B}")),
    ("purchases_from", 2, _rx(rf"{B}{W}\b(accounted for|represented)\b{W}\d{{1,2}}(\.\d+)?\s?%[^.;]{{0,80}}\b(purchases|inventory purchases|cost of (revenue|sales|goods sold))\b")),
    ("purchases_from", 1, _rx(r"\b(suppliers?|vendors?|foundr(y|ies)|wafers?|contract manufactur\w*|sole[- ]sourced?|single[- ]sourced?|procure\w*|supply agreement)\b")),
    # A sells to B
    ("supplies", 2, _rx(rf"{B}{W}\baccounted for\b{W}\d{{1,2}}(\.\d+)?\s?%(?![^.;]{{0,80}}\b(purchases|inventory|cost of|payables)\b)")),
    ("supplies", 2, _rx(rf"\d{{1,2}}(\.\d+)?\s?%\s+of\s+(our\s+|the company.s\s+|its\s+)?(total\s+|net\s+|consolidated\s+)*(revenues?|sales|net sales)\b{W}{B}")),
    ("supplies", 2, _rx(rf"\b(sales|shipments|revenues?|deliveries)\s+(to|from)\s+{B}")),
    ("supplies", 2, _rx(rf"{B}{W}\b(is|was|became|remains|has been)\s+(one of\s+)?(our|the company.s|its)\s+(largest|biggest|most significant|significant|major|principal|key|anchor|primary|first)?\s*(customer|client|tenant|offtaker|end customer)s?")),
    ("supplies", 2, _rx(rf"\b(our\s+)?(customers|clients|tenants|end customers|end users)\s*,?\s*(include|including|such as|like|are|consist of)\b{W}{B}")),
    ("supplies", 2, _rx(rf"\b(we|the company|it)\s+(sell|sells|sold|supply|supplies|supplied|deliver|delivers|delivered|ship|ships|shipped|provide|provides|provided|lease|leases|leased)\b{W}\bto\b\s+{B}")),
    ("supplies", 2, _rx(rf"{B}[^.;:%]{{0,40}}?\b(purchased|purchases|ordered|orders|awarded us|selected us|selected the company|leased|signed|committed to (purchase|lease|buy))\b")),
    ("supplies", 2, _rx(rf"\b(purchase orders?|orders?|awards?|backlog)\s+(from|with|for)\s+{B}")),
    ("supplies", 2, _rx(rf"{B}{W}\b(agrees|agreed|shall|will|would like|wishes|intends)\s+(to\s+)?(purchase|buy|order|procure)\b|\bcontracted (demand|revenue|capacity|volumes?)\s+(from|with)\s+{B}|\breserv\w*\s[^.;]{{0,60}}\bcapacity\b[^.;]{{0,60}}\bfor\s+{B}")),
    ("supplies", 2, _rx(rf"\b(lease|colocation|capacity|power purchase|offtake)\s+agreements?\s+(with|for)\s+{B}")),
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

# Contexts where a named company is not a commercial counterparty. Type is kept, confidence drops to low
# so the passage goes to review instead of the graph.
CONTEXT = [
    ("litigation", _rx(r"\b(complaint|lawsuit|litigation|infring\w*|plaintiffs?|defendants?|patent suit|ITC|USITC|arbitration|filed suit|sued)\b")),
    ("biography", _rx(r"\b(he|she)\s+(served|was|held|joined|led|built|managed|oversaw|worked)\b|\b(he|she)\s+has\s+(over\s+|more than\s+|nearly\s+)?\d+\s+years\b|\b(prior to joining|while at|previously served|was employed by|served as|years at|years of (business|industry|leadership|experience))\b")),
    ("transaction", _rx(r"\b(sold|divested|divestiture of|acquired|acquisition of|merger with|to acquire)\b[^.;]{0,80}\b(business|segment|division|company|assets|stake)\b")),
    ("third_party", _rx(r"\b(our|its)\s+(competitors|customers|peers)\s+(rely|relies|depend|depends|use|uses|purchase|source)\b|\bmost of our competitors\b"
                        r"|<B>[^.;]{0,40}\b(signed|entered into|announced|struck|inked)\b[^.;]{0,60}\b(agreements?|deals?|contracts?|ppas?)\s+with\s+(?!us\b|the company\b)[A-Z]")),
    ("competition", _rx(r"\b(competitive landscape|we compete|compete with|competitors? (include|such as|are)|primary competitors|principal competitors)\b")),
    ("membership", _rx(r"\b(founding members?|consortium|members include|industry group|standards body|signed on as)\b")),
]
PROSPECTIVE = _rx(r"\b(prospective|potential|possible|future|target(ed)?)\s+(target\s+)?(customers?|clients?|tenants?|offtakers?)\b|\bnon-binding\b|\bletters? of intent\b")
PCT = _rx(r"(\d{1,2}(?:\.\d{1,2})?)\s?%")
QUALIFIER = _rx(r"\b(more than|greater than|over|in excess of|at least|exceeding|exceeded)\s+(?:approximately\s+)?$")
COMBINED = _rx(r"\b(combined|together|collectively|in the aggregate|aggregate of|in total)\b")
VERB = _rx(r"\b(accounted for|represented|comprised|constituted|were|was)\b")
YEARISH = _rx(r"^\W*(in\s+)?(the\s+)?(fiscal\s+(year\s+)?)?(years?\s+)?\d{4}\W*$")

def revenue_share(t, share_rx=None):
    """B's own share of A's revenue from an anonymized passage, or None.
    Returns (pct, qualifier) where qualifier is None, 'more_than' or 'combined'."""
    if B not in t or not (share_rx or PCT_REV).search(t): return None
    pcts = [m for m in PCT.finditer(t)]
    if not pcts: return None
    b = t.index(B)
    after = [m for m in pcts if m.start() > b]
    if "respectively" in t.lower():
        v = VERB.search(t, b)
        if v:
            # names listed before the verb, aligned to the percentages listed right after it
            items = [x for x in re.split(r",\s*(?:and\s+)?|\s+and\s+", t[:v.start()]) if x.strip() and not YEARISH.match(x)
                     and (x.strip()[0].isupper() or x.strip().startswith(B))]   # drops appositives ("two of our partners")
            run = [m for m in pcts if m.start() > v.start()]
            idx = next((i for i, x in enumerate(items) if B in x), None)
            if idx is not None and len(items) > 1:
                k = len(items) - idx              # position counted from the end of the name list
                group = run[:len(items)]
                if len(group) >= k: run = [group[len(group) - k]]
            m = run[0] if run else None
        else:
            m = after[0] if after else pcts[0]
    else:
        m = after[0] if after else pcts[-1]
    if m is None: return None
    qual = "more_than" if QUALIFIER.search(t[max(0, m.start() - 40):m.start()]) else None
    if COMBINED.search(t[max(0, m.start() - 60):m.end() + 40]) and t.count(B) == 1 and re.search(r"\b(two|three|four|both)\b|\band\b", t[:m.start()]):
        qual = "combined"
    return float(m.group(1)), qual

PCT_REV = _rx(r"(\d{1,2}(?:\.\d{1,2})?)\s?%\s+(?:and\s+\d{1,2}(?:\.\d{1,2})?\s?%\s+)?of\s+(?:our\s+|the\s+company.s\s+|its\s+)?(?:total\s+|net\s+|consolidated\s+)*(?:revenues?|sales|net sales)(?!\s+backlog)")
SEGMENT_BASIS = _rx(r"%\s+of\s+[^.;%]{0,30}?\b(sales|revenues?)\s+(from|of|in|for)\s+(our|the|its|that)\s+[\w\s&-]{0,40}?\b(business|segment|division|unit|product line)s?\b")
PCT_PURCH = _rx(r"(\d{1,2}(?:\.\d{1,2})?)\s?%[^.;]{0,60}?\bof\s+(?:our\s+|the\s+company.s\s+|its\s+)?(?:total\s+)?(?:product\s+)?(?:purchases|inventory purchases|cost of (?:revenue|sales|goods sold)|raw materials?)")
MONEY = _rx(r"\$\s?(\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*(billion|million|thousand|bn|mm|m)\b")
SCALE = {"billion": 1e9, "bn": 1e9, "million": 1e6, "mm": 1e6, "m": 1e6, "thousand": 1e3}
DIRECTIONAL = {"supplies", "purchases_from", "licenses_to", "licenses_from"}
OPPOSITE = {"supplies": "purchases_from", "purchases_from": "supplies", "licenses_to": "licenses_from", "licenses_from": "licenses_to"}
# Tie-break order when two anchored patterns match equally often: the more specific relationship wins.
PRIORITY = ["licenses_to", "licenses_from", "supplies", "purchases_from", "competes_with", "contract_with", "partner"]

# How firmly B is committed to buying from A, strongest first. Read from A's passage.
COMMITMENT = [
    ("capacity_reservation", 5, _rx(r"\bcapacity reservation\b|\breserv(e|es|ed|ing)\s+(production\s+|manufacturing\s+|the product\s+)?capacity\b|\breserved capacity\b")),
    ("purchase_commitment", 5, _rx(r"\btake[- ]or[- ]pay\b|\bminimum (purchase|order)s?\s*(quantit(y|ies)|commitments?|obligations?|volumes?)?\b|\b(annual\s+)?purchase commitments?\b|\bcommitted to (purchase|buy|lease)\b|\bprepa(id|y|yment)s?\b[^.;]{0,40}\b(capacity|supply|wafers?|units?)\b")),
    ("supply_agreement", 4, _rx(r"\b(long[- ]term|multi[- ]?year|master|global)?\s*(development and\s+)?supply agreements?\b|\bsupply agreements?\b[^.;]{0,80}\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(\(\d+\)\s*)?[- ]?years?\b")),
    ("material_contract", 4, _rx(r"\$\s?\d[\d,.]*\s*(billion|million)\b[^.;]{0,80}\b(agreement|contract|orders?|award|backlog|commitment)\b|\b(agreement|contract|orders?|award)\b[^.;]{0,80}\$\s?\d[\d,.]*\s*(billion|million)\b")),
    ("contracted", 4, _rx(r"\bcontracted (demand|revenue|capacity|volumes?)\b|\bunder (a |an )?(long-term |multi-?year )?(contract|agreement)\b")),
    ("distribution", 2, _rx(r"\b(distribution|distributor|reseller|resale|sales and marketing|marketing|channel partner|referral)\s+(agreement|partnership|arrangement|rights)\b|\bfor the sale and distribution of\b|\bcommercially reasonable efforts\b|\bdiscounts? for purchases\b")),
    ("strategic_investment", 2, _rx(r"\b(note purchase agreement|convertible (promissory )?note|securities purchase agreement|equity investment|strategic investment|invested\s+\$)\b")),
    ("prospective", 0, _rx(r"\bmemorandum of understanding\b|\bmou\b|\bletters? of intent\b|\bnon-binding\b|\bno definitive agreements?\b|\bnegotiat\w+ (of )?(a |the )?(definitive|final|long-term)\b|\bbasis for (the )?negotiation\b|\b(intend|intends|expect|expects) to enter into\b")),
]
COMMIT_RANK = {k: r for k, r, _ in COMMITMENT} | {"material_customer": 3, "customer": 1}

def commitment(t, out):
    """Strongest commitment the passage states, or None.

    For supplies it is B's commitment to buy from A; for purchases_from, A's commitment to B;
    for contract_with the direction is not stated and the reader must check it."""
    if out["type"] not in ("supplies", "purchases_from", "contract_with") or out["confidence"] == "low": return None
    found = [(r, k) for k, r, rx in COMMITMENT if rx.search(t)]
    if (out.get("exposure_pct") or 0) >= 10 and not out.get("exposure_basis"): found.append((3, "material_customer"))
    if not found: return "customer" if out["type"] == "supplies" else None
    if any(k == "prospective" for _, k in found): return "prospective"   # an MOU or LOI commits no one
    return max(found)[1]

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
    for name, rx in CONTEXT:
        if name == "competition" and out["type"] not in DIRECTIONAL: continue
        if out["type"] != "mentions" and rx.search(t):
            out["confidence"] = "low"; out["signals"].append(f"context:{name}")
    if out["type"] == "supplies" and out["confidence"] != "low" and PROSPECTIVE.search(t):
        out["confidence"] = "low"; out["signals"].append("context:prospective")
    share = revenue_share(t) if out["type"] == "supplies" else None
    if share:
        pct, qual = share
        if qual == "combined":
            out["combined_exposure_pct"] = pct    # shared with other named customers: not B's own share
        else:
            out["exposure_pct"] = pct             # B's share of A's revenue
            if qual: out["exposure_qualifier"] = qual
            if SEGMENT_BASIS.search(t): out["exposure_basis"] = "segment"   # share of one business line only
    share = revenue_share(t, PCT_PURCH) if out["type"] == "purchases_from" else None
    if share and share[1] != "combined":
        out["purchase_share_pct"] = share[0]   # B's share of A's purchases
    c = commitment(t, out)
    if c: out["commitment"] = c
    m = MONEY.search(t)
    if m and out["type"] in DIRECTIONAL | {"contract_with"}:
        out["contract_value_usd"] = float(m.group(1).replace(",", "")) * SCALE[m.group(2).lower()]
    return out
