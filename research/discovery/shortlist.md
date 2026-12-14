# Discovery wave 2: what survived review

[note kept private]
`candidates.json` and `candidates.md`. The raw evaluations and reviews are in `raw/eval-batch{1,2,3}.json`.

## Result in one paragraph

We evaluated 24 public companies from the four chains: optical, gas turbines, electrical distribution and cooling. 21 of them are new to the engine. Each evaluation was checked by an adversarial reviewer. **None reached strong evidence, and the reviewer graded 21 of 24 as weak.** The three moderate names are Modine, DPC and IQE. None of the three is overlooked: Modine and DPC are covered and priced as AI or turbine plays, and IQE was among the UK's best-performing shares of 2026.

The main cause is access, not the companies. This session's network allows only SEC hosts, and the evaluation agents had no page-fetch tool. So for every non-US company the "primary" facts came from search-result snippets: TDnet and EDINET releases, cninfo and SZSE annual reports, NSE and BSE filings, and RNS announcements. The reviewers downgraded those facts accordingly. The engine now caps a record's evidence strength at the reviewer's grade, so self-labelled "verified" snippets no longer raise its rank.

We are therefore not presenting 20 names. Nine remain worth pursuing. Each needs one or two specific primary documents, listed below, to move it to moderate or strong, or to kill it.

## Still open: promising, needs research (9)

| Company | Listing | What it makes (node) | Why it is still open | The document that settles it |
|---|---|---|---|---|
| Shanghai Huaming Power Equipment | SZSE:002270 | On-load tap changers, including vacuum OLTCs (`oltc`, the most concentrated electrical node: top three about 82.5%) | About 29% net margin, a niche maker, no AI narrative found. But the tap-changer revenue split and the balance sheet are unread, and the data-center link rests on broker text only | 2025 annual report (disc.static.szse.cn, filed 2026-02-27): tap-changer revenue and profit. Q3 2026 report: cash and debt |
| Oxide Corporation | TSE:6521 | Bi-substituted rare-earth iron garnet, the Faraday rotator inside optical isolators (`faraday-rotator-garnet`) | [note kept private] | [note kept private] |
| Nippon Chemical Industrial | TSE:4092 | 6N red phosphorus, the feed for InP compounds (`high-purity-red-phosphorus-arsenic`); +60% capacity | [note kept private] | TDnet release of 2026-08-10: capex, tonnes, start date. Securities report (EDINET): product split |
| PVA TePla | XETRA:TPE | VGF crystal growers and InP synthesis systems (`vgf-crystal-growth-furnaces`, `inp-polycrystal-synthesis`) | [note kept private] | [note kept private] |
| IQE plc | AIM:IQE | Merchant InP and GaAs epiwafers (`inp-epiwafers`) | Moderate evidence: MACOM holds about 11-12% and buys epi; Tower is a customer. Not overlooked in the UK; the InP share of photonics revenue is undisclosed | RNS trading updates and the 2025 annual report: InP share, capex, MACOM supply terms |
| LU-VE | BIT:LUVE | Dry and adiabatic dry coolers for data-center heat rejection. The reviewer corrected the node: not microchannel coils | Hyperscaler framework of over EUR 100M in the first two years, non-binding; EUR 402.6M backlog; Texas plant. But the node is not shown to be scarce, with active competitors (LG, Modine, Kaltra) | FY2025 annual report and H1 2026 report: data-center share, net financial position, framework terms |
| Aixtron | XETRA:AIXA | MOCVD reactors; G10-AsP for InP lasers (`mocvd-reactors`) | [note kept private] | Q3 2026 release and 2025 annual report: end-market revenue, prepayments, share count |
| Jiangsu Nata Opto-electronic Material | SZSE:300346 | MO precursors including TMIn (`mocvd-precursors`) | [note kept private] | FY2025 annual report MD&A: TMIn revenue and customers |
| Azad Engineering | NSE:AZAD | Forged and machined turbine airfoils; MHI nozzle vane segments (`hot-section-airfoils`) | [note kept private] | NSE and BSE filings: contract values, consolidated PAT, share count |

## [note kept private]

- **Modine (NYSE:MOD)**: moderate evidence.
  - The reviewer moved its node from microchannel coils to data-center chillers, CDUs and air handlers.
  - [note kept private]
  - [note kept private]
- **DPC Holdings / Doncasters (NYSE:DPC)**: moderate evidence.
  - IPO'd in June 2026, covered, and already treated as a gas-turbine casting play.
  - IGT revenue is verified at $343.9M (42.3% of 9M revenue), but it includes non-airfoil parts.
- **Yunnan Germanium (SZSE:002428)**: [note kept private]
  - [note kept private]
  - The supplier is not named in the 10-Q; it was matched to Yunnan Germanium on amount and dates. The contract is cancellable without export approvals.

## Cheap but no moat at the node (5)

- **Magnetic Valley (SSE:688448)**: about 84% of revenue is maglev blowers for wastewater.
- **Morgan Advanced Materials (LSE:MGAM)**: ceramic-core revenue is unsized, and the large casters make their own cores.
- **SECO/WARWICK (WSE:SWG)**: turbine VIM orders are undisclosed, and profit is falling.
- **Veeco (NASDAQ:VECO)**: compound semiconductors were $40.2M (19%) in Q3, the 9M operating margin is about 4%, and the ACLS merger is pending.
- **Yash Highvoltage (BSE:544310)**: its first 245 kV bushing has only just shipped, so it does not yet produce the constrained product at scale.

## Pass (7)

- **AMG / ALD (AMS:AMG)**: furnaces are a minority of a lithium-driven group, and the Engineering backlog is falling.
- **Cleveland-Cliffs (NYSE:CLF)**: GOES is a small share of a $6B steel company.
- **Standex (NYSE:SXI)**: its grid link is generic LV/MV instrument transformers.
- **Baoguang (SSE:600379)**: wrong node, and vacuum-interrupter prices are falling.
- **Riber (EPA:ALRIB)**: makes MBE, not MOCVD, and is already re-rated several-fold.
- [note kept private]
- **Rasa Industries (TSE:4022)**: electronic materials are about 5% of sales.

## Leads the reviewers pointed to (next wave)

- **JX Advanced Metals (TSE:5016)**:
  - Makes InP substrates and is investing about JPY 20bn more.
  - Is the strategic investor in Oxide.
  - Is possibly the cleaner listed exposure to the InP substrate constraint than any name above.
- **Hot-section investment casting and thermal-barrier coating suppliers upstream of Azad**: the reviewer named this as the scarce turbine node. DPC is one; the private and non-US casters are not yet evaluated.
- **The customer side of InP**:
  - Customers' SEC filings are the one primary source reachable from here.
  - AAOI's, Lumentum's and Coherent's 10-Q/10-K describe prepayments, supply agreements and capacity, as AAOI's did for Yunnan Germanium.
  - Running that search systematically over all InP and transformer customers is the next step that needs no network change.

## What would unblock strong evidence

The engine's evidence classes work as intended: they kept 24 snippet-based cases from being presented as verified. Moving names to strong needs read access to the primary filing hosts:

- TDnet and EDINET: Japan.
- cninfo and the SZSE/SSE disclosure servers: China.
- HKEXnews: Hong Kong.
- BSE and NSE archives: India.
- An RNS mirror: UK.
- DART: Korea.
- MOPS: Taiwan.
- Company IR sites for the German, French and Italian names.

## Primary-source pass (2026-12-04)

[note kept private]

**Hosts.** Reachable: TDnet, cninfo (listing API and `static.cninfo.com.cn` PDFs), Investegate, iqep.com (PDFs need the disclaimer cookie), aixtron.com, pvatepla.com, SEC (not used). Blocked or unusable: EDINET API (needs a subscription key, HTTP 401; recorded as blocked, no key requested), `disclosure2.edinet-fsa.go.jp` (403), `disc.static.szse.cn` (403; cninfo mirrors were used instead), `www1.hkexnews.hk` (302, not opened), `nsearchives.nseindia.com` (failed at first, later answered 404 on guessed paths; filing names cannot be guessed), `www.bseindia.com` (200 but an empty JS shell; filing lists come only from `api.bseindia.com`, which is not allowed). `dart.fss.or.kr` and `mops.twse.com.tw` answer but were not needed. TDnet's listing goes back only to about 2026-10-26, so the 2026-08-10 Nippon Chemical release and the earlier Oxide and JX capex notices were not reachable. LU-VE: no allowed host, recorded as blocked and not worked around.

| Company | Old grade / situation | New grade / situation | Documents read | What changed |
|---|---|---|---|---|
| Shanghai Huaming (002270) | weak / promising, needs research | moderate / promising, needs research | 2025 annual report (`static.cninfo.com.cn/finalpage/2026-02-27/1224986242.PDF`), 2026 Q3 report (`.../2026-10-27/1225622378.PDF`) | Power-equipment revenue is RMB 2,102.3m, 86.63% of RMB 2,426.8m, gross margin 59.61%; tap-changer-only revenue is not disclosed. Net cash about RMB 0.3-0.4bn, 896.2m shares. The data-center link is generic overseas demand only. An H-share listing is pending (dilution risk medium) and receivables rose. Not overlooked: broker covered. |
| Oxide (6521) | weak / promising, needs research | moderate / promising, needs research | TDnet 2026-11-09 JX alliance notice, 2026-11-25 payment-completion notice, JX's own notice | [note kept private] |
| Nippon Chemical (4092) | weak / promising, needs research | weak / promising, needs research | TDnet tanshin 2026-11-12 (`140120261112575304.pdf`), buyback notice 2026-11-06 | The expansion release was not reachable, so capex, tonnes and start date remain unverified. Red phosphorus is not broken out: the Chemicals segment (JPY 9,682m, 45.8% of sales) was flat in the parts the filing describes. H1 net income of JPY 2,029m includes a one-off JPY 1,498m securities gain. Net debt about JPY 8.0bn; 8,651,034 shares net of treasury. Unproven, not killed. |
| PVA TePla (TPE) | weak / promising, needs research | weak / promising, needs research | Q3 2026 statement and presentation, Q1 2026 statement, H1 2026 report, 2025 annual report | InP orders exist (Q1: first systems for indium phosphide; Q3: first orders from a second customer) but no value, count or revenue share is disclosed. 9M orders EUR 273.4m, of which Metrology 54%, so the surge may not be InP. Net debt EUR 42.8m, 20.42m shares, authorized capital about 25%. Management's medium-term goal of about EUR 500m revenue was missed in the first record. |
| IQE (IQE) | weak / promising, needs research | moderate / promising, needs research | Investegate RNS (2026-11-17 trading update, 2026-12-01 voting rights, H1, FY2025, strategic review conclusion), iqep.com FY2025 annual report | InP share of Photonics is not disclosed (Photonics is 58.7% of FY2025 revenue and includes GaAs and defence). 1,333.1m shares. The MACOM stake (about 11.4%) and a secured convertible note (GBP 15m) carry IP step-in rights; supply volumes and prices are not disclosed. Dilution up to about 17% from the note and warrants. The strategic review ended with no sale. FY2025 loss was GBP 36.7m, not 31.5m. |
| Aixtron (AIXA) | weak / promising, needs research | moderate / promising, needs research | Q3 2026 group statement, Annual Report 2025, Lumentum release (2026-05-19), EUR 450m convertible release, all on aixtron.com | [note kept private] |
| Jiangsu Nata (300346) | weak / promising, needs research | moderate / promising, needs research (reviewer graded the verified facts strong; set to moderate because the thesis itself is unsized) | FY2025 annual report, H1 and Q3 2026 reports, buyback plan (cninfo) | [note kept private] |
| Azad Engineering (AZAD) | weak / promising, needs research | [note kept private] | none reachable | [note kept private] |
| LU-VE (LUVE) | weak / promising, needs research | unchanged (blocked) | none | No allowed host. |
| JX Advanced Metals (5016), new | none | moderate / pass | TDnet 2026-11-09 Q2 FY3/2027 tanshin, results deck, guidance revision, CB conversion-price notice, JX/Oxide release, Oxide payment completion | [note kept private] |

[note kept private]
