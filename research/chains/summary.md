# Supply-chain research: optical interconnect and gas turbines (2026-12-04)

Research output, not investment advice. Details, sources and skeptic reviews are in
[optical.md](optical.md) and [gas-turbines.md](gas-turbines.md); the per-company checks are in
[verified_claims.json](verified_claims.json).

## How this was produced

1. A research agent mapped each chain from end demand (L0) to manufacturing enablers (L4): 40 nodes for
   optical, 42 for gas turbines, each with content per parent unit, why supply is constrained,
   substitution and known makers.
2. Discovery agents searched worldwide for makers of each node (company filings, exchange disclosures,
   trade press), including companies that file nothing with the SEC. A second agent tried to disprove
   each small or unknown-size listed maker. Kept: 189 makers in optical (146 listed), 142 in gas turbines
   (66 listed); 21 dropped.
3. A hypothesis agent wrote ranked hypotheses in the form: demand in units, content per unit, number of
   qualified makers, one candidate with market cap, capacity and agreements. Skeptics tried to refute
   the top three in each chain.
4. Verification agents checked the market caps and agreement claims for 19 companies; a second agent
   re-opened each source. SEC documents could always be re-opened. Most non-US sources (exchange sites,
   Asian and European press) are outside this environment's network allowlist, so many non-US
   figures stay marked "source not re-opened".

## What held up

| Chain | Node | Candidate | Market cap | What is confirmed | Skeptic |
|---|---|---|---|---|---|
| Gas turbines | DS/SX hot-section castings | DPC Holdings (Doncasters), NYSE:DPC | ~[withheld] (Nov 2026, not re-opened) | Minimum 10-year contract with an unnamed IGT OEM from 2026-09-01; customer funds ~80% of a >$200M Bochum expansion; $98.0M capacity reservation fees in 9M 2026; RPO $199.1M through 2036; IGT 46.8% of Q3 revenue, +43% (10-Q) | survived, medium |
| Optical | InP substrates | AXT, NASDAQ:AXTI | [withheld] (user, 2026-12-01) | Lumentum capacity reservation to 2031 with $43.5M deposit; Coherent $22.3M prepayment; capacity doubling in 2026 surpassed; backlog awaiting Chinese export permits (10-Q, 8-K) | survived, medium |

Neither is a small cap. DPC fits the target form of the hypothesis best: few qualified makers,
customer-funded capacity, a multi-year minimum contract. But at about [withheld] it is not overlooked.

## What did not hold

- **SECO/WARWICK (furnaces, market cap [withheld])**: refuted. No sourced capacity constraint, and the leading
  furnace builder's backlog (AMG Engineering) is flat with book-to-bill 0.80x.
- **CECO Environmental (exhaust and SCR)**: demand confirmed (backlog $2.19B), but refuted as a
  bottleneck. Its own 10-K calls the market "highly fragmented".
- **LandMark (CW laser epi)** and **Aixtron (InP MOCVD)**: refuted as written. The demand figure was laser
  capacity, not demand, and market caps were unsourced. Both now verify as large caps (~[withheld] and
  ~[withheld], sources not re-opened).
- **Broadwind**: no bottleneck. It kits bought-in content and competes with distributors; see
  [../hypotheses/broadwind.md](../hypotheses/broadwind.md).

## Unreviewed but worth the next look (small or mid caps with agreements)

| Company | Node | Market cap | Agreement or customer investment | Evidence |
|---|---|---|---|---|
| IQE plc (LSE AIM:IQE) | Merchant InP epiwafers | ~[withheld] (Nov 2026, not re-opened) | MACOM: GBP30.0M equity (~12%), GBP15.0M five-year convertible note, long-term supply agreements, board seats; multi-year InP epi supply to Tower | MACOM SEC filings; Tower 6-K |
| Azad Engineering (NSE:AZAD) | Hot-section and compressor airfoils | not converted ([withheld] quoted) | MHI 8-year single-source vane segments; GE Vernova USD112M over 6 years; Siemens Energy EUR90.1M over 6 years; FY26 EBITDA margin 37% | press only; exchange filings not reachable |
| Oxide Corp (TSE:6521) | Faraday rotator garnet | unknown | JPY1.455B + 0.841B rotator capex; no customer agreement found | Japanese press |
| Yunnan Germanium (SZSE:002428) | InP substrates | ~[withheld] (not re-opened) | AAOI five-year framework from 2026-11-02, annual purchases up to ~$194M, prepayments | AAOI 10-Q |

## Customer investments found by the chains and the 8-K sweep

Beyond Micron's notes into Silvaco: Amazon warrants vesting on purchases (AAOI up to $4B,
Astera Labs up to $6.5B, Qualcomm up to $60B, TD SYNNEX, Marvell); Microsoft at A10 Networks; Google at
Marvell; Oracle at Bloom Energy; CoreWeave at Backblaze and Applied Digital; NVIDIA equity in Coherent,
Lumentum, Corning, Marvell and Intel; MACOM in IQE; Lumentum and Coherent deposits at AXT; Tower's $290M
of silicon photonics prepayments; DPC's capacity reservation fees. See
[../customer_investments.md](../customer_investments.md).

Side finding: Marvell and Lumentum signed a merger agreement dated 2026-11-01 (Marvell 8-K, Exhibit 2.1).
Lumentum holds AXT's capacity agreement.

## Gaps that limit the conclusions

- Market caps outside the US: needs either a price source or network access to exchange sites.
- Per-unit content (airfoils per heavy-duty turbine, lasers per module by architecture) mostly
  estimated; no primary bill-of-materials numbers.
- The research agents shared a 200-search budget and ran out, so some non-SEC figures (TrendForce laser
  capacity, Reuters share split) were not re-checked.
- Four chains not yet run: semiconductor yields (SVCO), cooling (TGEN, LU-VE), electrical distribution
  (BWEN/MCM: transformer cores, electrical steel, bushings), AI server power (AOSL).
