# Customers investing in their suppliers

Found by `engine/discovery/customer_investments.py`: EDGAR full-text search of 8-Ks since 2024-06-17 for 47 large buyers and 11 instrument phrases, then a sentence in the filing must name the buyer next to the instrument with the filer as recipient. Reviewed by hand on 2026-12-04. Research output, not investment advice.

These are not revenue. A note is debt and possible dilution, a prepayment is a liability, a warrant is possible dilution. A warrant that vests on purchases does say how much the customer may buy (the cap), which is a ceiling and not a commitment.

27 confirmed, 9 rejected of 36 candidates.

## What the sweep shows

- The common form is a **warrant that vests on purchases** (Amazon: AAOI, ALAB, MRVL, QCOM, SNX; Microsoft: ATEN; Google: MRVL; Oracle: BE; CoreWeave: APLD, BLZE). The vesting cap discloses the purchase volume the customer has in mind: ALAB up to $6.5B, QCOM up to $60B of payments.
- **NVIDIA buys stock outright** in suppliers it depends on: Coherent $2B, Intel $5B, Corning (warrants), Lumentum and Marvell (convertible preferred).
- **Small-cap examples are rare and the most informative**: Micron's notes into Silvaco (twice), Coherent's prepayment and Lumentum's deposits at AXT, CoreWeave's warrants at Backblaze, Microsoft's warrant at A10 Networks.
- Side finding: Marvell and Lumentum signed a merger agreement on 2026-11-01 (Marvell 8-K, Exhibit 2.1). Lumentum is AXT's largest indium phosphide customer and holds AXT's capacity agreement.
- Not covered yet: investments disclosed only in 10-Q/10-K footnotes, buyers outside the list of 47, and companies that do not file with the SEC.

## Confirmed

| Buyer | Supplier | Instrument | First seen | Relevance | Note |
|---|---|---|---|---|---|
| Amazon | APPLIED OPTOELECTRONICS, INC. (AAOI) | warrant | 2025-03-13 | datacenter | Amazon warrant tied to a transaction agreement (2025-03-13). Terms in the exhibits; not yet extracted. AAOI is outside the current universe. [filing](https://www.sec.gov/Archives/edgar/data/1158114/000168316825001580/appliedopto_8k.htm) |
| Amazon | Astera Labs, Inc. (ALAB) | warrant | 2026-02-10 | datacenter | Recorded: ALAB-AMAZON-WARRANT-2026. [filing](https://www.sec.gov/Archives/edgar/data/1736297/000110465926012606/tm265461d1_ex10-1.htm) |
| Amazon | Marvell Technology, Inc. (MRVL) | warrant | 2025-12-02 | datacenter | Amazon warrant for 1,045,171 shares (2025-12). Large cap. [filing](https://www.sec.gov/Archives/edgar/data/1835632/000119312525305271/d81371d8k.htm) |
| Amazon | QUALCOMM INC/DE (QCOM) | warrant | 2026-09-08 | datacenter | Recorded: QCOM-AMAZON-WARRANT-2026. [filing](https://www.sec.gov/Archives/edgar/data/804328/000110465926105718/tm2623289d1_8k.htm) |
| Amazon | TD SYNNEX CORP (SNX) | warrant | 2026-06-03 | datacenter | Recorded: SNX-AMAZON-WARRANT-2026. [filing](https://www.sec.gov/Archives/edgar/data/1177394/000119312526255599/d126897d8k.htm) |
| Coherent | AXT INC (AXTI) | prepayment | 2026-07-02 | datacenter | Already recorded: AXTI-COHERENT-PREPAYMENT. [filing](https://www.sec.gov/Archives/edgar/data/1051627/000143774926022557/axti20260630_8k.htm) |
| CoreWeave | Applied Digital Corp. (APLD) | warrant | 2025-06-02 | datacenter | CoreWeave warrants issued with Polaris Forge leases (2025). APLD is outside the current universe. [filing](https://www.sec.gov/Archives/edgar/data/1144879/000149315225012458/form8-k.htm) |
| CoreWeave | Backblaze, Inc. (BLZE) | prepayment | 2026-06-23 | datacenter | Recorded: BLZE-COREWEAVE-WARRANTS-2026 (4,194,876 shares at $7.60). [filing](https://www.sec.gov/Archives/edgar/data/1462056/000162828026044804/a42additionalwarrant.htm) |
| Google | Marvell Technology, Inc. (MRVL) | warrant | 2026-08-19 | datacenter | Google warrant for up to 58,970,907 shares at $206.58 (2026-08-18). Large cap. [filing](https://www.sec.gov/Archives/edgar/data/1835632/000119312526356217/d412696d8k.htm) |
| Meta | ADVANCED MICRO DEVICES INC (AMD) | warrant | 2026-02-24 | datacenter | Meta warrant for 160M AMD shares (2026-02-23). Large cap. [filing](https://www.sec.gov/Archives/edgar/data/2488/000000248826000045/amd-20260223.htm) |
| Micron | NETLIST INC (NLST) | equity | 2026-10-06 | datacenter | Settlement, not a supply investment: Micron bought 10M shares for $1M with a $600M five-year patent licence. Recorded as NLST-MICRON-LICENSE-2026 (contract) and NLST-MICRON-SHARES-2026. [filing](https://www.sec.gov/Archives/edgar/data/1282631/000110465926113897/tm2626949d1_8k.htm) |
| Micron | Silvaco Group, Inc. (SVCO) | convertible_note | 2026-08-06 | datacenter | Already recorded: SVCO-MICRON-NOTE-2026. [filing](https://www.sec.gov/Archives/edgar/data/1943289/000162828026054383/svco-20260806.htm) |
| Microsoft | A10 Networks, Inc. (ATEN) | warrant | 2026-08-05 | datacenter | Recorded: ATEN-MICROSOFT-WARRANT-2026. [filing](https://www.sec.gov/Archives/edgar/data/1580808/000158080826000041/aten-20260803.htm) |
| NVIDIA | Applied Digital Corp. (APLD) | equity | 2025-01-14 | datacenter | NVIDIA named as a strategic investor in APLD (press release, 2025-01). Terms not in this document. [filing](https://www.sec.gov/Archives/edgar/data/1144879/000114487925000005/apldq225earningsrelease.htm) |
| NVIDIA | COHERENT CORP. (COHR) | equity | 2026-03-02 | datacenter | NVIDIA bought $2B of Coherent stock at $256.80 (2026-03-02). [filing](https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm) |
| NVIDIA | CORNING INC /NY (GLW) | equity | 2026-05-06 | datacenter | NVIDIA warrants on up to 15M+ Corning shares with a long-term partnership (2026-05-06). [filing](https://www.sec.gov/Archives/edgar/data/24741/000120677426000273/glw4631061-8k.htm) |
| NVIDIA | INTEL CORP (INTC) | equity | 2025-09-18 | datacenter | NVIDIA bought $5.0B of Intel stock at $23.28 (2025-09-15). [filing](https://www.sec.gov/Archives/edgar/data/50863/000005086325000204/intc-20251226.htm) |
| NVIDIA | Lumentum Holdings Inc. (LITE) | equity | 2026-03-02 | datacenter | NVIDIA bought Lumentum Series A convertible preferred (2026-03-02). [filing](https://www.sec.gov/Archives/edgar/data/1633978/000119312526085412/d41019d8k.htm) |
| NVIDIA | Marvell Technology, Inc. (MRVL) | equity | 2026-03-31 | datacenter | NVIDIA bought Marvell Series A convertible preferred (2026-03-31). [filing](https://www.sec.gov/Archives/edgar/data/1835632/000119312526134462/d113606d8k.htm) |
| OpenAI | ADVANCED MICRO DEVICES INC (AMD) | warrant | 2025-10-06 | datacenter | OpenAI warrant for 160M AMD shares (2025-10). Large cap. [filing](https://www.sec.gov/Archives/edgar/data/2488/000119312525230895/d28189dex41.htm) |
| Oracle | Bloom Energy Corp (BE) | warrant | 2026-04-13 | datacenter | Oracle warrant for about 3.53M Bloom Energy shares (2026-04-09). Fuel cells for data center power. [filing](https://www.sec.gov/Archives/edgar/data/1664703/000162828026024896/be-20260413.htm) |
| Amazon | Air Transport Services Group, Inc. (ATSG) | convertible_note | 2024-11-04 | other | Amazon warrants from air-cargo leasing (2016 onward); not data center. [filing](https://www.sec.gov/Archives/edgar/data/894081/000095010324015854/dp220297_ex0201.htm) |
| Apple | MP Materials Corp. / DE (MP) | prepayment | 2025-07-15 | other | Apple $200M prepayment for magnets (2025-07); a clean example of the pattern outside data centers. [filing](https://www.sec.gov/Archives/edgar/data/1801368/000119312525159093/d904727d8k.htm) |
| GE Vernova | AirJoule Technologies Corp. (AIRJ) | equity | 2025-04-24 | adjacent | GE Vernova Ventures anchored a ~$15M PIPE (2025-04); GE Vernova is a JV partner, not a customer. Not recorded as a customer investment. [filing](https://www.sec.gov/Archives/edgar/data/1855474/000121390025034821/ea023936001ex99-1_airjoule.htm) |
| Google | AST SpaceMobile, Inc. (ASTS) | equity | 2024-06-25 | other | Google strategic investment (2024); satellites, not data center. [filing](https://www.sec.gov/Archives/edgar/data/1780312/000149315224025017/ex99-1.htm) |
| Honeywell | ESS Tech, Inc. (GWH) | warrant | 2026-06-23 | adjacent | Honeywell UOP $15M equipment prepayment plus performance warrants (2023); flow batteries. [filing](https://www.sec.gov/Archives/edgar/data/1819438/000181943826000053/updatedriskfactors2026sodi.htm) |
| Lockheed Martin | Terran Orbital Corp (LLAP) | convertible_note | 2024-07-23 | other | Lockheed convertible notes (2022); company later acquired by Lockheed. [filing](https://www.sec.gov/Archives/edgar/data/1835512/000095017024115945/llap-20241021.htm) |

## Rejected

| Buyer | Filer | Why |
|---|---|---|
| AMD | SANMINA CORP | Dividend paid to AMD in Sanmina's purchase of ZT Systems manufacturing; AMD is the seller, not an investor. |
| Amazon | Rivian Automotive, Inc. / DE | Sentence is about Amazon buying vans, not an investment in this filing. |
| Boeing | Archer Aviation Inc. | Shares and warrants are acquisition consideration paid to Boeing as seller. |
| CoreWeave | Great Elm Group, Inc. | Outbound: Great Elm invested in a CoreWeave-related vehicle. |
| GE Aerospace | Starfighters Space, Inc. | The $17.5M investor is not GE; GE is a design-review partner. |
| Lumentum | Marvell Technology, Inc. | Not an investment: an Agreement and Plan of Merger between Marvell and Lumentum dated 2026-11-01. Material for the optical chain (Lumentum is AXT's largest InP customer). |
| Microsoft | PLAYSTUDIOS, Inc. | Outbound: PLAYSTUDIOS bought back shares from Microsoft. |
| NVIDIA | Allbirds, Inc. | Allbirds buys NVIDIA GPUs with its own convertible-note proceeds. |
| Tesla | Sunrun Inc. | The convertible notes are Sunrun's own; Tesla is a marketing partner. |
