# Discovery wave 2: what survived review

Written 2026-12-04. Research output, not investment advice. The full records, scenarios and reverse valuations are in
`candidates.json` and `candidates.md`. The raw evaluations and reviews are in `raw/eval-batch{1,2,3}.json`.

## Result in one paragraph

We evaluated 24 public companies from the four chains: optical, gas turbines, electrical distribution and cooling. 21 of them are new to the engine. Each evaluation was checked by an adversarial reviewer. **None reached strong evidence, and the reviewer graded 21 of 24 as weak.** The three moderate names are Modine, DPC and IQE. None of the three is overlooked: Modine and DPC are covered and priced as AI or turbine plays, and IQE was among the UK's best-performing shares of 2026.

The main cause is access, not the companies. This session's network allows only SEC hosts, and the evaluation agents had no page-fetch tool. So for every non-US company the "primary" facts came from search-result snippets: TDnet and EDINET releases, cninfo and SZSE annual reports, NSE and BSE filings, and RNS announcements. The reviewers downgraded those facts accordingly. The engine now caps a record's evidence strength at the reviewer's grade, so self-labelled "verified" snippets no longer raise its rank.

We are therefore not presenting 20 names. Nine remain worth pursuing. Each needs one or two specific primary documents, listed below, to move it to moderate or strong, or to kill it.

## Still open: promising, needs research (9)

| Company | Listing | What it makes (node) | Why it is still open | The document that settles it |
|---|---|---|---|---|
| Shanghai Huaming Power Equipment | SZSE:002270 | On-load tap changers, including vacuum OLTCs (`oltc`, the most concentrated electrical node: top three about 82.5%) | About 29% net margin, a niche maker, no AI narrative found. But the tap-changer revenue split and the balance sheet are unread, and the data-center link rests on broker text only | 2025 annual report (disc.static.szse.cn, filed 2026-02-27): tap-changer revenue and profit. Q3 2026 report: cash and debt |
| Oxide Corporation | TSE:6521 | Bi-substituted rare-earth iron garnet, the Faraday rotator inside optical isolators (`faraday-rotator-garnet`) | JX Advanced Metals is placing about [withheld] at [withheld] a priced strategic data point. Factory 6 expansion from 2H FY2/2027. But the stock went limit-up on 2026-11-09, and rotator revenue, capacity and customers are unknown | TDnet release on the JX placement and whether it closed on 2026-11-25. The 1H FY2/2027 tanshin for segment revenue |
| Nippon Chemical Industrial | TSE:4092 | 6N red phosphorus, the feed for InP compounds (`high-purity-red-phosphorus-arsenic`); +60% capacity | Real InP demand, confirmed by JX's JPY 20bn substrate expansion. But the stock already trades on the InP theme ([withheld] to [withheld] to [withheld]), and the expansion may be small: the 2021 doubling cost about [withheld] against [withheld] sales | TDnet release of 2026-08-10: capex, tonnes, start date. Securities report (EDINET): product split |
| PVA TePla | XETRA:TPE | VGF crystal growers and InP synthesis systems (`vgf-crystal-growth-furnaces`, `inp-polycrystal-synthesis`) | Merchant furnaces for the InP substrate constraint, about [withheld] market cap. But the InP order size is undisclosed, and the large substrate makers may build their own furnaces | 2025 annual report and 9M 2026 report (company IR site): InP orders within [withheld] intake |
| IQE plc | AIM:IQE | Merchant InP and GaAs epiwafers (`inp-epiwafers`) | Moderate evidence: MACOM holds about 11-12% and buys epi; Tower is a customer. Not overlooked in the UK; the InP share of photonics revenue is undisclosed | RNS trading updates and the 2025 annual report: InP share, capex, MACOM supply terms |
| LU-VE | BIT:LUVE | Dry and adiabatic dry coolers for data-center heat rejection. The reviewer corrected the node: not microchannel coils | Hyperscaler framework of over EUR 100M in the first two years, non-binding; EUR 402.6M backlog; Texas plant. But the node is not shown to be scarce, with active competitors (LG, Modine, Kaltra) | FY2025 annual report and H1 2026 report: data-center share, net financial position, framework terms |
| Aixtron | XETRA:AIXA | MOCVD reactors; G10-AsP for InP lasers (`mocvd-reactors`) | Lumentum orders; Q3 EBIT margin about 31%. But it is well covered, and the market cap is about [withheld], not the [withheld] the record holds | Q3 2026 release and 2025 annual report: end-market revenue, prepayments, share count |
| Jiangsu Nata Opto-electronic Material | SZSE:300346 | MO precursors including TMIn (`mocvd-precursors`) | Known InP concept stock at about [withheld] trailing earnings. The reviewer estimates TMIn at only about 2-4% of revenue | FY2025 annual report MD&A: TMIn revenue and customers |
| Azad Engineering | NSE:AZAD | Forged and machined turbine airfoils; MHI nozzle vane segments (`hot-section-airfoils`) | Real OEM contracts (MHI, GE Vernova, Siemens Energy). But it is crowded: three brokers, over [withheld] trailing earnings. The reviewer says the scarce node, castings and coatings, sits upstream of Azad | NSE and BSE filings: contract values, consolidated PAT, share count |

## Real but probably priced in (3)

- **Modine (NYSE:MOD)**: moderate evidence.
  - The reviewer moved its node from microchannel coils to data-center chillers, CDUs and air handlers.
  - About [withheld] forward earnings, and the stock jumped [withheld] on the deal. The true market cap is likely about [withheld], not the [withheld] in the record.
  - At the record's base case, a [withheld] return would need a [withheld] P/E in 2030.
- **DPC Holdings / Doncasters (NYSE:DPC)**: moderate evidence.
  - IPO'd in June 2026, covered, and already treated as a gas-turbine casting play.
  - IGT revenue is verified at $343.9M (42.3% of 9M revenue), but it includes non-airfoil parts.
- **Yunnan Germanium (SZSE:002428)**: about [withheld] market cap.
  - The only primary item is AAOI's 10-Q: an annual InP contract of up to about [withheld], with prepayments up to [withheld].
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
- **Sirui (SSE:688102)**: contacts are about [withheld] of revenue at a stale [withheld] market cap.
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

Research output, not investment advice. This pass read primary filings that the earlier pass could only see as search snippets. Records are in `research/discovery/candidates.json`; raw agent output and the adversarial reviews are in `research/discovery/raw/primary-pass/`. Each company was researched by one agent and then re-checked by a separate reviewer who reopened the same documents. Where the record carries a market cap, it is still a hypothesis: no dated close from an exchange source was reachable, so market caps and USD conversions are not primary data.

**Hosts.** Reachable: TDnet, cninfo (listing API and `static.cninfo.com.cn` PDFs), Investegate, iqep.com (PDFs need the disclaimer cookie), aixtron.com, pvatepla.com, SEC (not used). Blocked or unusable: EDINET API (needs a subscription key, HTTP 401; recorded as blocked, no key requested), `disclosure2.edinet-fsa.go.jp` (403), `disc.static.szse.cn` (403; cninfo mirrors were used instead), `www1.hkexnews.hk` (302, not opened), `nsearchives.nseindia.com` (failed at first, later answered 404 on guessed paths; filing names cannot be guessed), `www.bseindia.com` (200 but an empty JS shell; filing lists come only from `api.bseindia.com`, which is not allowed). `dart.fss.or.kr` and `mops.twse.com.tw` answer but were not needed. TDnet's listing goes back only to about 2026-10-26, so the 2026-08-10 Nippon Chemical release and the earlier Oxide and JX capex notices were not reachable. LU-VE: no allowed host, recorded as blocked and not worked around.

| Company | Old grade / situation | New grade / situation | Documents read | What changed |
|---|---|---|---|---|
| Shanghai Huaming (002270) | weak / promising, needs research | moderate / promising, needs research | 2025 annual report (`static.cninfo.com.cn/finalpage/2026-02-27/1224986242.PDF`), 2026 Q3 report (`.../2026-10-27/1225622378.PDF`) | Power-equipment revenue is RMB 2,102.3m, 86.63% of RMB 2,426.8m, gross margin 59.61%; tap-changer-only revenue is not disclosed. Net cash about RMB 0.3-0.4bn, 896.2m shares. The data-center link is generic overseas demand only. An H-share listing is pending (dilution risk medium) and receivables rose. Not overlooked: broker covered. |
| Oxide (6521) | weak / promising, needs research | moderate / promising, needs research | TDnet 2026-11-09 JX alliance notice, 2026-11-25 payment-completion notice, JX's own notice | The placement closed on 2026-11-25: 890,000 shares at JPY 3,088, JPY 2,748.32m gross (JPY 2,723.32m estimated net), 12,519,367 shares after. JPY 2,498m goes to Faraday rotator capex (furnaces roughly double). The price was a [withheld] premium to the 2026-11-06 close of [withheld]. FY2/2026 revenue JPY 10,040m, operating profit JPY 542.7m, but net loss JPY 538m (three straight net-loss years). Rotator revenue, customers and cash/debt remain unknown (1H tanshin outside the TDnet window). |
| Nippon Chemical (4092) | weak / promising, needs research | weak / promising, needs research | TDnet tanshin 2026-11-12 (`140120261112575304.pdf`), buyback notice 2026-11-06 | The expansion release was not reachable, so capex, tonnes and start date remain unverified. Red phosphorus is not broken out: the Chemicals segment (JPY 9,682m, 45.8% of sales) was flat in the parts the filing describes. H1 net income of JPY 2,029m includes a one-off JPY 1,498m securities gain. Net debt about JPY 8.0bn; 8,651,034 shares net of treasury. Unproven, not killed. |
| PVA TePla (TPE) | weak / promising, needs research | weak / promising, needs research | Q3 2026 statement and presentation, Q1 2026 statement, H1 2026 report, 2025 annual report | InP orders exist (Q1: first systems for indium phosphide; Q3: first orders from a second customer) but no value, count or revenue share is disclosed. 9M orders EUR 273.4m, of which Metrology 54%, so the surge may not be InP. Net debt EUR 42.8m, 20.42m shares, authorized capital about 25%. Management's medium-term goal of about EUR 500m revenue was missed in the first record. |
| IQE (IQE) | weak / promising, needs research | moderate / promising, needs research | Investegate RNS (2026-11-17 trading update, 2026-12-01 voting rights, H1, FY2025, strategic review conclusion), iqep.com FY2025 annual report | InP share of Photonics is not disclosed (Photonics is 58.7% of FY2025 revenue and includes GaAs and defence). 1,333.1m shares. The MACOM stake (about 11.4%) and a secured convertible note (GBP 15m) carry IP step-in rights; supply volumes and prices are not disclosed. Dilution up to about 17% from the note and warrants. The strategic review ended with no sale. FY2025 loss was GBP 36.7m, not 31.5m. |
| Aixtron (AIXA) | weak / promising, needs research | moderate / promising, needs research | Q3 2026 group statement, Annual Report 2025, Lumentum release (2026-05-19), EUR 450m convertible release, all on aixtron.com | Q3 revenue EUR 183.6m, EBIT margin 31%, orders EUR 274.9m, backlog EUR 549.4m with InP optical the majority. Optoelectronics was over 61% of 9M equipment revenue. Cash EUR 944.8m includes EUR 309.0m of customer prepayments; the earlier record missed the [withheld] convertible (conversion price [withheld]). 112.85m shares. The Lumentum release gives no order value. Not a candidate: well covered and the price is unsourced. |
| Jiangsu Nata (300346) | weak / promising, needs research | moderate / promising, needs research (reviewer graded the verified facts strong; set to moderate because the thesis itself is unsized) | FY2025 annual report, H1 and Q3 2026 reports, buyback plan (cninfo) | TMIn revenue, volume and customers are not disclosed in any of them. The Precursors line is [withheld] ([withheld] of revenue) and is mostly low-value ALD/CVD material; the MO sources business faces LED price declines. About [withheld] trailing earnings on a hypothesis price. Net cash about CNY 1.9bn. Economically closer to "priced in" than the label suggests. |
| Azad Engineering (AZAD) | weak / promising, needs research | weak / exceptional but probably priced in | none reachable | No primary filing could be opened (BSE and NSE listings are not reachable). Class labels were corrected downward and unit scaling fixed; every figure is hypothesis. Covered by brokers at around [withheld] trailing earnings. |
| LU-VE (LUVE) | weak / promising, needs research | unchanged (blocked) | none | No allowed host. |
| JX Advanced Metals ([withheld]), new | none | moderate / pass | TDnet 2026-11-09 Q2 FY3/2027 tanshin, results deck, guidance revision, CB conversion-price notice, JX/Oxide release, Oxide payment completion | InP capacity goes to [withheld] FY2025 over four years, up to [withheld] in the deck and up to [withheld] in the Oxide release (the deck's staged capex sums to about [withheld], so the two are consistent). Thin-film materials is guided at JPY 200bn of JPY 1,050bn (19%); the InP part is not disclosed, and the JPY 15bn (about 1.4%) estimate is a hypothesis. Net debt JPY 369.8bn, 894.04m shares. Not a clean InP play: a large diversified group driven by copper and FX, widely followed. Its capex is a useful demand signal for the other InP names. |

What the pass settled: the InP demand signal is real and primary-sourced (JX capacity ladder, Aixtron backlog, PVA TePla second-customer orders, the Oxide placement). What it did not settle: how much of any listed company's revenue is InP-specific. None of the nine reaches "candidate", because no company discloses an InP revenue line and no market cap rests on an exchange close.
