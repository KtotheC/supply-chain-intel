# AI data center electrical distribution: grid and site transformers, switchgear and the materials and parts they are built from

Chain file `sectors/datacenter/chains/electrical-distribution.json`, updated 2026-12-04. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| US power transformer supply deficit (2025 est.) | ~30% power transformers; 6-10% distribution transformers (Wood Mackenzie, figures differ between pieces) | 2025 | https://www.woodmac.com/news/opinion/transformer-troubles-manufacturing-and-policy-constraints-hit-us-transformer-supply/ (via web search summary, not opened) |
| Average lead time, power transformers / generator step-up units | 128 weeks / 144 weeks (WoodMac Q2 2025 survey); GSU >160 weeks by Q1 2026 per one secondary report | Q2 2025 and Q1 2026 | https://www.woodmac.com/zh/news/opinion/supply-shortages-and-an-inflexible-market-give-rise-to-high-power-transformer-lead-times/ ; https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| US import dependence | ~80% of power transformers and ~50% of distribution transformers imported (estimate) | 2025-2026 | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ ; https://kitco.com/news/off-the-wire/2026-05-11/us-power-transformer-buyers-scramble-imports-factory-slots |
| Data center electrical equipment lead times (Applied Digital, AI Day deck filed with SEC) | Generator, UPS, switchgear, PDU lead times shown in weeks bands (e.g. 72-96 weeks for one item vs 8-12 in 2019); the deck chart is garbled in the extract, so item-to-number mapping is unreliable | 2019 vs 2025/26 | SEC 8-K exhibit, Applied Digital Corp. (APLD), snippet from engine full-text search, 2026 filing; URL not captured |
| Powell Industries backlog | $2.7B at 2026-09-30, +96% y/y; FY26 orders $2.6B (+124%); Q4 revenue $397M; data-center-driven commercial/other revenue +179% in Q4; 35% of backlog | FY2026 (Sep 2026) | https://www.sec.gov/Archives/edgar/data/0000080420/000008042026000139/ex991-powlq4xfy2026earning.htm (8-K, 2026-11-16; seen via search summary) |
| New OEM capacity: Hitachi Energy Mississippi transformer plant | ~$528M (about 80bn yen), production from 2029, capacity more than doubled | 2026-2029 | https://dempa-digital.com/article/725911 (2026-09-20) via search snippet |
| New OEM capacity: Siemens Energy Charlotte transformer plant | $150M, production early 2027 | 2027 | Foley / Power Magazine via search snippet |
| Hyperscale campus transformer need example | Galaxy Helios: 6 main power transformers installed, 800 MW approved; +830 MW ERCOT approval Jan 2026 (total >1.6 GW) | 2025-2026 | Galaxy Digital 10-K/8-K, engine full-text search 2026 |
| Industry statement of GOES as constraint | Cleveland-Cliffs states it is the sole US GOES producer; GOES prices up almost 100% since Jan 2020 (WoodMac) | 2020-2026 | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm (10-Q 2026-10-20) for the proposed-rule/GOES risk language; price figure from WoodMac snippet |
| DOE distribution transformer efficiency rule | Forgent 10-K (FY ended 2026-06-30): meeting new standards will require amorphous steel instead of GOES in a portion of its transformers; amorphous steel price significantly higher than GOES | FY2026 | https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm (10-K filed 2026-09-15) |
| Not found | No primary source gives data-center-attributable transformer units, GW or $ per year through 2030. McKinsey 'transformer supercycle' and eenews '$65B US power equipment market' pieces exist (hypothesis, titles only). | to 2030 | https://www.mckinsey.com/industries/electric-power-and-natural-gas/our-insights/the-transformer-supercycle-why-demand-is-outrunning-supply |

## Tree

- **L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power)** `L0` (high, 0 makers)
  - **L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power)** `L0` (high, 0 makers) (seen above)
  - **L1 Busway, bus duct, UPS, static switches and PDUs (white-space power)** `busway-ups-pdu` (medium, 0 makers)
    - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 0 makers)
  - **L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)** `lpt` (high, 0 makers)
    - **L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials** `hv-bushings` (high, 8 makers)
      - **L3 Aluminium and copper conductor tubes and flanges** `alu-conductor-tubes` (medium, 0 makers)
      - **L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation** `ri-paper-resin-cores` (medium, 8 makers)
        - **L4 Bushing-grade epoxy resin, hardener and filler casting systems** `bushing-epoxy-system` (medium, 0 makers)
        - **L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves** `vacuum-impregnation-curing-equipment` (medium, 0 makers)
        - **L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores** `rip-core-paper-foil` (medium, 4 makers)
          - **L5 Aluminium foil for grading layers** `aluminium-grading-foil` (medium, 0 makers)
          - **L5 Creping and fine-paper machines for electrotechnical grades** `crepe-paper-machines` (medium, 0 makers)
          - **L5 Low-conductivity softwood sulphate (kraft) pulp** `softwood-kraft-pulp` (medium, 0 makers)
          - **L5 Polyester nonwoven web for RIS cores** `rip-synthetic-nonwoven-web` (medium, 1 makers)
            - **L6 Filled epoxy resin and anhydride hardener for vacuum impregnation** `epoxy-ris-resin` (medium, 0 makers)
            - **L6 Polyester (PET) polymer chip** `pet-chip` (medium, 0 makers)
            - **L6 Spunbond nonwoven production lines (wide-width)** `pet-spunbond-lines` (medium, 0 makers)
      - **L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings** `ceramic-porcelain` (low, 0 makers)
      - **L3 Porcelain and silicone-composite housings for bushings** `bushing-housings` (medium, 0 makers)
      - **L3 UHV impulse/dielectric test and impregnation-curing equipment** `bushing-test-labs` (medium, 0 makers)
    - **L2 Laminated transformer cores (cut, stacked, step-lap)** `core` (high, 0 makers)
      - **L3 Amorphous metal ribbon (iron-based, e.g. Metglas)** `amorphous` (medium, 0 makers)
      - **L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades** `goes` (high, 12 makers)
        - **L4 Ferrosilicon, pig iron/scrap, electricity** `goes-ferrosilicon-power` (medium, 0 makers)
        - **L4 High-purity MgO annealing separator and insulating coating chemicals** `goes-mgo-coating` (medium, 4 makers)
          - **L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines** `goes-mgo-kilns` (medium, 0 makers)
          - **L5 Seawater/bittern magnesium hydroxide and calcined magnesite feedstock** `goes-mgo-feedstock` (medium, 0 makers)
          - **L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals** `goes-mgo-additives` (medium, 0 makers)
        - **L4 High-temperature box annealing, decarburization and coating line furnaces for GOES** `goes-annealing-furnaces` (medium, 9 makers)
          - **L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry)** `goes-process-licences` (medium, 10 makers)
            - **L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control)** `goes-steelmaking-inhibitors` (medium, 0 makers)
            - **L6 High-purity, controlled-reactivity MgO annealing separator** `mgo-annealing-separator` (medium, 5 makers)
              - **L7 Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived)** `seawater-magnesium-hydroxide` (medium, 0 makers)
              - **L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO** `mgo-calcining-kilns` (medium, 0 makers)
              - **L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds)** `separator-additives` (medium, 0 makers)
            - **L6 Laser/mechanical domain-refinement equipment** `goes-domain-refinement-lasers` (medium, 0 makers)
            - **L6 Phosphate/colloidal-silica tension insulation coating chemistry** `goes-insulation-coating` (medium, 0 makers)
          - **L5 Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing** `hydrogen-atmosphere-and-refractories` (medium, 0 makers)
          - **L5 Turnkey continuous decarburizing/coating lines** `turnkey-line-vendors` (medium, 0 makers)
        - **L4 Laser domain-refinement (scribing) systems for Hi-B GOES** `goes-laser-scribing` (low, 4 makers)
          - **L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics** `high-power-fiber-laser` (medium, 0 makers)
        - **L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands** `goes-inhibitor-slabs` (medium, 0 makers)
        - **L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel** `goes-cold-rolling-mills` (medium, 0 makers)
      - **L4 Core cutting and stacking lines and slitting/annealing lines** `core-lines` (medium, 0 makers)
    - **L2 On-load tap changers and de-energized tap changers for power transformers** `oltc` (high, 7 makers)
      - **L2 Vacuum interrupters and vacuum circuit breaker poles** `vac-interrupter` (medium, 10 makers)
        - **L3 CuCr (copper-chromium) contact material and contact discs** `cucr-contact` (medium, 6 makers)
          - **L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr** `cr-powder` (medium, 0 makers)
          - **L4 Oxygen-free copper powder/billet** `cu-powder-ofhc` (medium, 0 makers)
          - **L4 Precision machining and contact-disc finishing** `cucr-machining` (medium, 0 makers)
          - **L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces** `cucr-sintering-furnaces` (medium, 0 makers)
        - **L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings** `ceramic-porcelain` (low, 0 makers) (seen above)
        - **L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization)** `metallized-alumina-envelope` (medium, 6 makers)
          - **L4 High-purity alumina powder (95% Al2O3 body grade)** `high-purity-alumina-powder` (medium, 0 makers)
          - **L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding** `ceramic-forming-sintering-equipment` (medium, 0 makers)
          - **L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals** `mo-mn-metallization-paste` (medium, 0 makers)
          - **L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces** `vacuum-brazing-furnaces` (medium, 0 makers)
        - **L3 OFHC copper, stainless sheet and shield stock** `ofhc-copper` (medium, 0 makers)
        - **L3 Stainless steel welded or hydroformed metal bellows** `vi-bellows` (medium, 0 makers)
        - **L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems** `vi-brazing-furnace` (medium, 0 makers)
      - **L3 Copper-chromium contact material and ceramic envelopes for interrupters** `cu-cr-contact` (medium, 0 makers)
      - **L3 Endurance, dielectric and mechanical test rigs for OLTCs** `oltc-test-equipment` (medium, 0 makers)
      - **L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts)** `oltc-precision-machining` (medium, 0 makers)
    - **L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)** `tank-cooling` (medium, 0 makers)
    - **L2 Transformer board, pressboard and insulation paper (cellulose)** `insulation-board` (medium, 0 makers)
    - **L2 Transformer monitoring, DGA sensors, protection relays** `gas-monitoring` (low, 0 makers)
    - **L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)** `winding-wire` (high, 0 makers)
      - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 0 makers) (seen above)
    - **L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters** `insulating-fluid` (medium, 0 makers)
    - **L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit)** `coil-winding-vpd` (medium, 0 makers)
  - **L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms** `mv-switchgear` (high, 0 makers)
    - **L2 Vacuum interrupters and vacuum circuit breaker poles** `vac-interrupter` (medium, 10 makers) (seen above)
    - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 0 makers) (seen above)
    - **L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air)** `sf6-free` (low, 0 makers)
  - **L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations)** `dist-xfmr` (high, 0 makers)
    - **L2 Laminated transformer cores (cut, stacked, step-lap)** `core` (high, 0 makers) (seen above)
    - **L2 On-load tap changers and de-energized tap changers for power transformers** `oltc` (high, 7 makers) (seen above)
    - **L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)** `tank-cooling` (medium, 0 makers) (seen above)
    - **L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)** `winding-wire` (high, 0 makers) (seen above)
    - **L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters** `insulating-fluid` (medium, 0 makers) (seen above)
- **L1 Busway, bus duct, UPS, static switches and PDUs (white-space power)** `busway-ups-pdu` (medium, 0 makers) (seen above)
- **L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)** `lpt` (high, 0 makers) (seen above)
- **L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms** `mv-switchgear` (high, 0 makers) (seen above)
- **L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations)** `dist-xfmr` (high, 0 makers) (seen above)

## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | goes | keep | GOES at Butler Works (PA), the only US maker; also NOES. 10-Q lists GOES in its product offering. | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) | NYSE ADR / KRX:PKX / 005490 | unknown (-) | goes | keep | GOES at Pohang; 20-F lists POSCO-Poggenamp Electrical Steel Pvt (India). Product detail not read. | https://www.sec.gov/Archives/edgar/data/889132/000119312526480734/d166728dex991.htm |
| Huntsman Corp (epoxy for bushings) | NYSE:HUN | unknown (-) | hv-bushings | keep | Epoxy and insulating resin systems for transformers, switchgear and bushings (input supplier, not bushing maker) | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Huntsman Corporation (Advanced Materials, Araldite) | NYSE:HUN | unknown (-) | ri-paper-resin-cores | keep | Epoxy and polyurethane insulating materials; the 10-K names insulating materials for motors, generators, switchgear, dis | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Cleveland-Cliffs Inc | NYSE:CLF | unknown (-) | goes-process-licences | keep | Only US GOES source (Butler Works) | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) | NASDAQ:PKOH | unknown (-) | goes | not_checked | Induction heating and melting equipment; the filing names 'electrical steel processing' and 'electrical steel and power  | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Nippon Steel Corporation | TSE:5401 | unknown (-) | goes | keep_flagged | Hi-B and domain-refined GOES; owner of US Steel, which plans a GOES line at Big River | https://newswitch.jp/p/47464 |
| JFE Steel (JFE Holdings) | TSE:5411 | unknown (-) | goes | keep_flagged | GOES in Japan; with JSW in India, targeting 350 kt/yr | https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html |
| JSW Steel (JSW Electrical Steel JV with JFE) | NSE/BSE:JSWSTEEL | unknown (-) | goes | keep_flagged | GOES at Vijayanagar and Nashik, jointly with JFE Steel | https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html |
| Baoshan Iron & Steel (Baosteel, China Baowu) | SSE:600019 | unknown (-) | goes | keep_flagged | Hi-B GOES; listed by Zhiyan as a main listed GOES maker | https://www.stcn.com/article/detail/1230184.html |
| Shougang Co., Ltd (Shougang Zhixin / Qian'an) | SZSE:000959 | unknown (-) | goes | keep_flagged | Hi-B and laser-refined GOES (Qian'an); named in the Zhiyan list | https://www.chyxx.com/industry/1264540.html |
| Hunan Valin Steel (Hunan Hualing) | SZSE:000932 | unknown (-) | goes | keep_flagged | Reported new GOES lines: phase 1 100 kt, phase 2 H1 2027 | https://caifuhao.eastmoney.com/news/20260412093339043132990 |
| Stalprodukt S.A. | WSE:STP | unknown (-) | goes | keep_flagged | Named in the node hint as a GOES maker; not confirmed by any source I read | https://www.parkiet.com/spolka/stalprodukt |
| Standex International (Grid Technologies) | NYSE:SXI | unknown (-) | hv-bushings | keep_flagged | Instrument transformers, current sensors and bushings (small grid-tech segment) | https://www.sec.gov/Archives/edgar/data/310354/000143774926027789/sxi20260630_10k.htm |
| CG Power and Industrial Solutions | public | unknown (-) | hv-bushings | keep_flagged | RIP bushings (claims ~650% capacity increase in 12 months) | https://www.tndindia.com/cg-is-well-positioned-to-make-the-most-of-the-strong-demand-environment/ |
| Shandong/Jiangsu Huaming Power Equipment (华明装备) | SZSE:002270 | unknown (-) | oltc | not_checked | On-load tap changers (core business, incl. vacuum OLTCs), de-energized tap changers, transformer accessories | https://stock.stockstar.com/notice/SN2026022600035889.shtml |
| Hyosung Heavy Industries (tap changers) | public | unknown (-) | oltc | keep_flagged | OLTCs (mentioned as capturing regional procurement share) | https://hyosunghico.s3.us-east-2.amazonaws.com/Transformer+Catalog.pdf |
| ABB / Mitsubishi Electric (vacuum interrupters) | TSE:6503 / SIX:ABBN | unknown (-) | oltc | keep_flagged | Vacuum interrupters; Mitsubishi lists interrupters for OLTC | https://www.mitsubishielectric.com/eig/energysystems/products/switchgear/vi/index.html |
| Yash Highvoltage Ltd | BSE:544310 | unknown (2026-11-20) | ri-paper-resin-cores | keep_flagged | RIP/RIS and other HV transformer bushings. It is a core consumer rather than a core maker today; it plans in-house RIP/R | https://www.tndindia.com/trial-production-at-yash-highvoltage-transformer-bushing-factory-expected-in-h1fy27/amp/ |
| CG Power and Industrial Solutions | NSE/BSE:CGPOWER | unknown (-) | ri-paper-resin-cores | keep_flagged | RIP bushings, with capacity reportedly up about 650% in 12 months. Whether it makes its own cores is unknown. | https://www.tndindia.com/cg-is-well-positioned-to-make-the-most-of-the-strong-demand-environment/ |
| Sieyuan Electric | SZSE:002028 | unknown (-) | ri-paper-resin-cores | keep_flagged | 420 kV RIP bushings (Greek national grid project press release); core supply chain unknown. | https://www.thailand-business-news.com/pr-news/sieyuan-electrics-420-kv-rip-bushings-successfully-applied-in-a-core-project-of-the-greek-national-grid |
| Hubbell Inc | NYSE:HUBB | unknown (-) | ri-paper-resin-cores | keep_flagged | Utility T&D components including bushings. Large cap, one line only; not confirmed as HV condenser bushing maker. | https://www.sec.gov/Archives/edgar/data/48898/000162828026007500/hubb-20251231.htm |
| GE Vernova | NYSE:GEV | unknown (-) | ri-paper-resin-cores | keep_flagged | RIP/RIS dry bushings up to 245 kV (Sesto San Giovanni) | https://transformer-technology.com/ge-vernova-expands-manufacturing-facility-in-sesto-san-giovanni-italy/ |
| Andritz (Andritz Metals) | Vienna:ANDR | unknown (-) | goes-annealing-furnaces | keep_flagged | Annealing/coating lines and a new furnace concept for electrical steel, mainly NGO | https://eurometal.net/andritz-sets-focus-on-electrical-steel-technology/ |
| Danieli | Borsa Italiana:DAN | unknown (-) | goes-annealing-furnaces | not_checked | Electrical steel processing equipment (not confirmed for GOES in this research) | https://news.metal.com/newscontent/103855608-SMM-SteelUtva-Silosi-AD-Kovin-selects-Danieli-for-new-ERW-tube-line |
| Chugai Ro | TSE:1964 | unknown (-) | goes-annealing-furnaces | not_checked | Industrial furnaces incl. annealing lines; GOES capability unconfirmed | https://www.steelorbis.com/steel-news/latest-news/japans-chugai-ro-delivers-electric-bright-annealing-line-to-romanias-otelinox-1474287.htm |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) | NASDAQ:PKOH | unknown (-) | goes-annealing-furnaces | not_checked | Induction heating/melting equipment; no evidence found of GOES annealing furnaces | https://www.sec.gov/cgi-bin/browse-edgar?company=park-ohio |
| Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) | public | unknown (-) | goes-laser-scribing | not_checked | Large steelmakers are believed to run scribing lines in-house. I did not confirm this from a source. They are named as l | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7442260 |
| IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) | public | unknown (-) | goes-laser-scribing | not_checked | Possible suppliers of high-power fibre or solid-state laser sources and scanners. No source shows any supplying scribing | https://www.coherent.com/zh/machines-systems/laser-marking-engraving/powerline-series |
| Tateho Chemical Industries Co., Ltd. | TSE:unverified | unknown (-) | goes-mgo-coating | keep_flagged | Electrical-steel-grade MgO for annealing separators, made from bittern (seawater magnesium). Its recruitment page says i | https://jsite.mhlw.go.jp/hyogo-roudoukyoku/content/contents/002504228.pdf |
| Konoshima Chemical Co., Ltd. | TSE:unverified | unknown (-) | goes-mgo-coating | keep_flagged | Likely MgO for annealing separators, listed from my training knowledge and not confirmed by any source here. It is one o | https://konoshima.co.jp/eng/corporate/outline.html |
| Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) | NYSE:MLM | unknown (-) | goes-mgo-coating | not_checked | Magnesia and magnesium hydroxide products in the US. No evidence found of electrical-steel-grade MgO. Listed only as a p | https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm |
| Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) | SSE:600379 | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters (MV, with 126 kV and 252 kV in development). Largest Chinese maker by its own claim. | https://stock.10jqka.com.cn/20261022/c680971009.shtml |
| Meidensha Corporation | TSE:6508 | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters and vacuum circuit breakers (including 'green' SF6-free HV VCBs). Sells interrupters externally from | https://www.areadevelopment.com/newsItems/10-21-2025/meiden-america-switchgear-gray-court-south-carolina.shtml |
| Chengdu Xuguang Electronics (旭光电子) | SSE:600353 | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters and ceramic parts (named in market-report vendor lists). Ticker and listing come from my own knowled | https://finance.eastmoney.com/a/202609283885236183.html |
| Eaton Corporation plc | NYSE:ETN | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters for its VCBs and Cooper OLTCs. Large cap, one line only. | https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp |
| Siemens AG | XETRA:SIE | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters (in-house for switchgear). Large cap. | https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp |
| ABB Ltd | SIX:ABBN | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters for its own VCBs. Large cap. | https://www.abb.com/global/en/areas/electrification/medium-voltage/grid-components/core-components/vacuum-interrupters-poles |
| Mitsubishi Electric Corporation | TSE:6503 | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters for its own VCBs. Large cap. | https://www.mitsubishielectric.com/eig/energysystems/products/switchgear/vi/index.html |
| JFE Holdings (JFE Steel) | TSE:5411 | unknown (-) | goes-process-licences | keep_flagged | Hi-B, domain-refined GOES and the know-how shared into the JSW JFE JV | https://aist.org/jsw-steel-and-jfe-sign-agreement-for-electrical-steel-technology |
| Nippon Steel Corp | TSE:5401 | unknown (-) | goes-process-licences | keep_flagged | Highest-grade low-loss domain-refined GOES; planned GOES line at US Steel Big River | https://newswitch.jp/p/47464 |
| POSCO Holdings (POSCO) | NYSE / KRX:PKX / 005490 | unknown (-) | goes-process-licences | keep_flagged | Hi-B GOES (Pohang) | https://www.sec.gov/Archives/edgar/data/889132/000119312526480734/d166728dex991.htm |
| JSW Steel (50% of JSW JFE Electrical Steel) | NSE/BSE:JSWSTEEL | unknown (-) | goes-process-licences | keep_flagged | GOES via 50:50 JV using JFE technology, Vijayanagar and Nashik | https://aist.org/jsw-steel-establishes-electrical-steel-jv |
| Baoshan Iron & Steel (Baosteel) | SSE:600019 | unknown (-) | goes-process-licences | keep_flagged | Hi-B GOES, ~500 kt of China's 620 kt in 2023 (snippet) | https://www.stcn.com/article/detail/1230184.html |
| Hualing Steel (Valin) | SZSE:000932 | unknown (-) | goes-process-licences | keep_flagged | High-induction GOES, 100 kt/yr, expanding | https://caifuhao.eastmoney.com/news/20260412093339043132990 |
| Jiuquan Iron & Steel (Jiugang) | SSE:600307 | unknown (-) | goes-process-licences | keep_flagged | Trial-produced high-induction GOES (Nov 2026) | https://www.stdaily.com/web/gdxw/2026-11/19/content_615849.html |
| Aperam | Euronext Amsterdam:APAM | unknown (-) | goes-process-licences | keep_flagged | Electrical steel (GOES in Brazil, unconfirmed) | https://www.aperam.com/about-us/plants/timoteo/ |
| Shaanxi Sirui Advanced Materials (斯瑞新材) | SSE STAR:688102 | unknown (2026-05) | cucr-contact | keep_flagged | CuCr and CuW medium/high-voltage contact products (contact discs) plus high-strength high-conductivity copper alloys, op | https://news.10jqka.com.cn/20260924/c680273547.shtml |
| Zhejiang Baoguang (宝光股份, Baoguang Co.) | SSE:600379 | unknown (-) | cucr-contact | keep_flagged | Vacuum interrupters and vacuum switchgear, reportedly with in-house CuCr (full chain control per engine notes) | https://basic.10jqka.com.cn/600379/operate.html |
| Modison Metals Limited | public | unknown (-) | cucr-contact | not_checked | Copper chromium discs for MV/HV; powder metallurgy or melt-alloyed in house | https://m.indiamart.com/modison-metals/medium-high-voltage.html |
| Meidensha (Japan) | TSE:6508 (unverified) | unknown (-) | cucr-contact | keep_flagged | Vacuum interrupters with in-house CuCr; claim of ultra-high-purity CuCr from a vendor sales page only | https://xbrele.com/?p=2802 |
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) | SSE:600379 | unknown (2026-09-11) | metallized-alumina-envelope | keep_flagged | Metallized alumina ceramic envelopes for vacuum interrupters (0.38-252 kV) alongside its own vacuum interrupters; powder | https://stock.10jqka.com.cn/20261022/c680971009.shtml |
| Carborundum Universal Ltd (CUMI) - Murugappa Group | NSE (also BSE):CARBORUNIV | unknown (-) | metallized-alumina-envelope | keep_flagged | High-purity alumina metallized ceramic cylinders for vacuum interrupters (Mo-Mn plus Ni plating); self-described world n | https://www.cumi-murugappa.com/ceramics/ic/products/metallised-cylinders-for-vaccum-interrupters/ |
| Kyocera Corp | TSE:6971 | unknown (-) | metallized-alumina-envelope | keep_flagged | Ceramic insulator tubes (metallized) for vacuum interrupters, MV switchgear about 6-80 kV, with dedicated mass-productio | https://global.kyocera.com/prdct/fc/product/category/metalize/metalize009.html |
| Tateho Chemical Industries Co., Ltd. | Tokyo (unverified):unverified | unknown (-) | mgo-annealing-separator | keep_flagged | Silicon-steel-grade MgO for annealing separators (patent filing for MgO for annealing separators and GOES, JP6472767B2 p | https://marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silicon-Steel-Grade-Magnesium-41809196 |
| ICL Group Ltd. | NYSE/TASE:ICL | unknown (-) | mgo-annealing-separator | not_checked | Magnesia products within specialty minerals (ICL-IP listed in a silicon-steel MgO maker report); steel-grade MgO not con | https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm |
| Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) | MLM | unknown (-) | mgo-annealing-separator | not_checked | Magnesia-based products; no GOES separator link found. | https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm |

## Makers by node

### L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) (`busway-ups-pdu`)

- Content per parent: Per MW of IT load; unknown.
- Constraint: Copper and aluminum busbar; lead times 24-96 weeks (APLD deck, ambiguous).
- Substitution: Cable vs busway; 800 VDC architectures and solid-state transformers (Eaton-Resilient, Exascale) could displace some LV transformer content (hypothesis).

### L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) (`dist-xfmr`)

- Content per parent: Many units per campus; unknown count.
- Constraint: Deficit ~6-10% (hypothesis); GOES supply and DOE efficiency rule shift core material; labor.
- Substitution: Amorphous or dry-type cores; modular substations.

### L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) (`lpt`)

- Content per parent: Roughly 1 or more HV transformers per campus substation (Galaxy Helios used 6 for 800 MW); hypothesis, scales with MW.
- Constraint: Lead times 128-160+ weeks, about 80% of US supply imported, few factories (hypothesis; WoodMac, Power Magazine). New plants arrive 2027-2029.
- Substitution: None at HV; buyers pre-purchase, refurbish or use smaller modular units.

### L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms (`mv-switchgear`)

- Content per parent: One lineup per campus block; unknown.
- Constraint: Switchgear lead times long (Applied Digital deck; item mapping unreliable); Powell backlog $2.7B (hypothesis until 8-K opened).
- Substitution: Modular skids and e-houses speed field work but use the same breakers and gear.

### L2 Laminated transformer cores (cut, stacked, step-lap) (`core`)

- Content per parent: Core steel is a large share of transformer weight and cost; exact share unknown.
- Constraint: Core supply follows GOES; Worthington Steel is ramping a Monterrey transformer core site through 2026 (Worthington investor deck, 8-K).
- Substitution: Amorphous cores; wound cores.

### L2 Transformer monitoring, DGA sensors, protection relays (`gas-monitoring`)

- Content per parent: 1 set per large unit.
- Constraint: Moderate; sensors and electronics.
- Substitution: Offline sampling.

### L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials (`hv-bushings`)

- Content per parent: 3 to 6 or more bushings per transformer (three-phase HV plus LV and neutral); one set per unit.
- Constraint: Qualified makers are few and often owned by transformer OEMs; named by CWIEME (Mar 2026) as most often flagged schedule bottleneck after raw materials (hypothesis).
- Substitution: RIP and synthetic replace OIP but require different qualification; no substitute for the part.
- Qualified makers: Few; effectively Hitachi Energy and Trench at 420-800 kV, plus emerging Chinese and Indian makers (unverified)
- Concentration: High. Two global suppliers dominate EHV bushings; domestic entrants in India and China are still qualifying UHV classes.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hitachi Energy | Sweden/Switzerland (global) | TSE:6501 | unknown | keep | Global leader, large cap, one line only |  |
| Trench Group (incl. HSP US, Hochspannungsgeraete Porz) | Germany | private | unknown | not_checked | One of the two top global bushing suppliers; Charlotte plant opened July 2026 |  |
| Standex International (Grid Technologies) | USA | NYSE:SXI | unknown | keep_flagged |  |  |
| Huntsman Corp (epoxy for bushings) | USA | NYSE:HUN | unknown | keep |  |  |
| CG Power and Industrial Solutions | India | public | unknown | keep_flagged |  |  |
| Yash Highvoltage | India | unknown | unknown | not_checked |  |  |
| TARIL (Transformers and Rectifiers India) | India | unknown | unknown | not_checked |  |  |
| BHEL | India | state_owned | unknown | not_checked |  |  |
| Siemens Energy | Germany | XETRA:ENR | unknown | drop |  |  |
| GE Vernova |  | NYSE:GEV | unknown | drop |  |  |

### L2 Transformer board, pressboard and insulation paper (cellulose) (`insulation-board`)

- Content per parent: Small by cost, critical by schedule.
- Constraint: A handful of qualified suppliers; high-density pressboard needs long qualification.
- Substitution: Aramid paper (Nomex) for dry-type.

### L2 On-load tap changers and de-energized tap changers for power transformers (`oltc`)

- Content per parent: One per regulating transformer (typically one per three-phase unit; 3 single-phase for some designs).
- Constraint: Described as an oligopoly mainly MR (Reinhausen) and Huaming (Qualitrol, CWIEME); MR claims delivery time cut to 10 weeks (vendor claim).
- Substitution: Off-circuit tap changers for non-regulating units; electronic tap changers still early.
- Qualified makers: Roughly 3 global-scale makers plus a handful of regional (Korea, India, China) makers; exact count not verified.
- Concentration: Highly concentrated: top 3 ~82.5% of revenue (Huaming prospectus per third-party snippet); MR ~50%, Huaming ~18% (broker snippet).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shandong/Jiangsu Huaming Power Equipment (华明装备) | China | SZSE:002270 | unknown | not_checked | Global #2 by a broker-quoted 17.9% share in 2024; tap-changer gross margin 59.6% |  |
| Maschinenfabrik Reinhausen GmbH (MR) | Germany | private | unknown | not_checked | Global leader |  |
| Hitachi Energy (ABB Power Grids heritage; owned by Hitachi) | Switzerland/Sweden | subsidiary | unknown | not_checked | Global top-3 (large cap, one line) |  |
| Elprom Heavy Industries | Unknown (listed by report snippets) | unknown | unknown | not_checked |  |  |
| Hyosung Heavy Industries (tap changers) | South Korea | public | unknown | keep_flagged |  |  |
| Suzhou Silver Technology | China | unknown | unknown | not_checked |  |  |
| ABB / Mitsubishi Electric (vacuum interrupters) | Switzerland/Japan | TSE:6503 / SIX:ABBN | unknown | keep_flagged |  |  |

### L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) (`tank-cooling`)

- Content per parent: Large by weight, moderate by cost; unknown.
- Constraint: Heavy fabrication capacity and welders; Broadwind sold or reclassified Abilene heavy fabrication.
- Substitution: Corrugated vs panel radiators.

### L2 Vacuum interrupters and vacuum circuit breaker poles (`vac-interrupter`)

- Content per parent: Vacuum OLTC: typically 3 interrupters (one per phase) plus bypass in the diverter or selector assembly. Per-unit count not verified.
- Constraint: Copper-chromium contact material, ceramic envelopes and brazing yield; few specialist makers.
- Substitution: SF6 breakers (being phased out in the EU).
- Qualified makers: unknown (OLTC-grade interrupter qualified makers not established)
- Concentration: Top 5 vendors about 46% of global revenue in 2025 (hypothesis, one report). Big integrated groups (Eaton, ABB, Siemens, Meidensha, Mitsubishi) mostly make their own, and Baoguang leads in China. Reinhausen keeps OLTC interrupters in-house.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) | China | SSE:600379 | unknown | keep_flagged | Domestic share number one, stated in a broker report |  |
| Meidensha Corporation | Japan | TSE:6508 | unknown | keep_flagged |  |  |
| Chengdu Xuguang Electronics (旭光电子) | China | SSE:600353 | unknown | keep_flagged |  |  |
| Eaton Corporation plc | US/Ireland | NYSE:ETN | unknown | keep_flagged |  |  |
| Siemens AG | Germany | XETRA:SIE | unknown | keep_flagged |  |  |
| ABB Ltd | Switzerland | SIX:ABBN | unknown | keep_flagged |  |  |
| Mitsubishi Electric Corporation | Japan | TSE:6503 | unknown | keep_flagged |  |  |
| Maschinenfabrik Reinhausen (MR) | Germany | private | unknown | not_checked |  |  |
| Toshiba (private since 2023) | Japan | private | unknown | not_checked |  |  |
| Wuhan Feite | China | unknown | unknown | not_checked |  |  |
| Henan Pinggao Electric | China | SSE:600312 | unknown | drop |  |  |

### L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) (`winding-wire`)

- Content per parent: Copper is the largest cost input after steel (hypothesis).
- Constraint: Copper prices; CTC is made by a small group of specialist drawers.
- Substitution: Aluminum windings in distribution units.

### L3 Amorphous metal ribbon (iron-based, e.g. Metglas) (`amorphous`)

- Content per parent: Used in a portion of distribution units; unknown share.
- Constraint: Few ribbon casters; price significantly above GOES (Forgent 10-K).
- Substitution: GOES.

### L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings (`ceramic-porcelain`)

- Content per parent: Per bushing or bottle.
- Constraint: Specialist kilns, firing yield.
- Substitution: Composite (silicone) housings.

### L3 Copper and aluminum conductor (bar, rod, busbar stock) (`copper-bar`)

- Content per parent: Large by weight in switchgear, busway, windings.
- Constraint: Copper tightness noted by WoodMac and CoBank (hypothesis).
- Substitution: Aluminum.

### L3 CuCr (copper-chromium) contact material and contact discs (`cucr-contact`)

- Constraint: A few specialist makers; some interrupter makers produce it in-house (Baoguang says it controls the full chain). No lead-time or shortage data found.
- Substitution: CuW (copper-tungsten) contacts for HV and OLTC duty (Used in higher-voltage and some tap-changer contacts; Sirui makes both CuCr and CuW. Partial substitute, not for general MV VCB.); Other Cu-based (CuCrZr, CuCr with Te/Bi additives) (Niche or older; CuCr remains standard); SF6 or air interrupters (avoid vacuum) (Contradicts SF6-free trend; not a real substitute)
- Qualified makers: unknown
- Concentration: Highly concentrated in China by claim (Sirui about 50% global, unverified); other volume is in-house at integrated interrupter makers (ABB, Baoguang, Meidensha) and specialists (Plansee, Doduco). Not confirmed by primary sources.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Sirui Advanced Materials (斯瑞新材) | China | SSE STAR:688102 | unknown | keep_flagged | Largest CuCr contact maker by claimed share: >60% China, ~50% global (Nov 2024 b |  |
| Zhejiang Baoguang (宝光股份, Baoguang Co.) | China | SSE:600379 | unknown | keep_flagged | Integrated interrupter maker; self-supplies contacts |  |
| Plansee Group (Plansee SE) | Austria | private | unknown | not_checked |  |  |
| Doduco (Germany) | Germany | private | unknown | not_checked |  |  |
| Modison Metals Limited | India | public | unknown | not_checked |  |  |
| Meidensha (Japan) | Japan | TSE:6508 (unverified) | unknown | keep_flagged |  |  |
| Xuguang Electronics (旭光电子) | China | SSE:600353 | unknown | drop | Interrupter maker, CuCr buyer or self-producer |  |
| Jiangyin Electrical Alloy (江阴电工合金) |  | public | unknown | drop |  |  |
| ABB (in-house) | Switzerland | public | unknown | drop |  |  |

### L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades (`goes`)

- Content per parent: Not found. Core steel mass depends on transformer rating; no verified tonnes-per-MVA figure.
- Constraint: Very few producers worldwide; Cleveland-Cliffs the sole US maker; prices up almost 100% since 2020 (WoodMac snippet); makers curtailing; imports under Section 232 derivative tariffs.
- Substitution: Amorphous metal (higher cost; DOE rule may force it into some products per Forgent 10-K); NOES not equivalent.
- Qualified makers: Unknown; no primary source found for the number of qualified suppliers per OEM
- Concentration: Outside China only a handful of GOES producers appear to exist: Cleveland-Cliffs (sole US maker), Nippon Steel, JFE, POSCO, thyssenkrupp and JSW, plus Russia's NLMK and Chinese mills. China holds the largest capacity share (about 4.1-4.5 Mt, with more than 2 Mt more planned) and is in oversupply at the low end. Concentration figures by maker are not verified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | keep | Sole US GOES source; vertically integrated into transformers via the Weirton pla |  |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) | US | NASDAQ:PKOH | unknown | not_checked | Possible expansion-equipment supplier (hypothesis); already in engine known list |  |
| Nippon Steel Corporation | Japan | TSE:5401 | unknown | keep_flagged | Technology leader in premium low-loss GOES (secondary reports) |  |
| JFE Steel (JFE Holdings) | Japan | TSE:5411 | unknown | keep_flagged | Large Hi-B maker, expanding in India |  |
| JSW Steel (JSW Electrical Steel JV with JFE) | India | NSE/BSE:JSWSTEEL | unknown | keep_flagged | Largest Indian GOES maker; third-party description says JFE and JSW expand to 35 |  |
| POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) | South Korea | NYSE ADR / KRX:PKX / 005490 | unknown | keep | Major Hi-B maker |  |
| Baoshan Iron & Steel (Baosteel, China Baowu) | China | SSE:600019 | unknown | keep_flagged | Largest Chinese maker |  |
| Shougang Co., Ltd (Shougang Zhixin / Qian'an) | China | SZSE:000959 | unknown | keep_flagged | Chinese Hi-B maker; GOES share of revenue unknown |  |
| Hunan Valin Steel (Hunan Hualing) | China | SZSE:000932 | unknown | keep_flagged | New entrant (retail post, low reliability) |  |
| thyssenkrupp Electrical Steel (Gelsenkirchen, Isbergues) | Germany/France | XETRA:TKA | unknown | keep_flagged | European leader, curtailing output because of Asian imports |  |
| Stalprodukt S.A. | Poland | WSE:STP | unknown | keep_flagged | unverified |  |
| NLMK / VIZ-Stal; Aperam South America (Timoteo); Acciai Speciali Terni; Tata Steel; Jiugang; Baotou Weifeng; Puyang |  | unknown | unknown | not_checked | Not researched |  |
| Ansteel (Angang Steel) and Taiyuan Iron & Steel (TISCO) | China | SZSE/SSE/HKEX:000898 / 000825 | unknown | drop | Secondary Chinese makers |  |
| Worthington Steel, Inc. | US | NYSE:WS | unknown | drop | Core lamination processor; downstream of GOES |  |
| Forgent Power Solutions, Inc. | US | NYSE:FPS | unknown | drop | Demand-side buyer |  |

### L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters (`insulating-fluid`)

- Content per parent: Thousands of litres per large unit.
- Constraint: Naphthenic base oil is concentrated; esters rely on vegetable oil feed.
- Substitution: Mineral oil vs ester; dry-type avoids fluid.

### L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (`metallized-alumina-envelope`)

- Constraint: Few specialist ceramics makers; not verified. Xuguang appears to make ceramic parts in-house.
- Substitution: Glass envelopes (Used historically and in niche products; low for modern high-current or high-voltage interrupters.); Higher-purity or other ceramics (e.g. 99% alumina) and in-house production by interrupter makers (In-house production is already the model for Baoguang and apparently Xuguang; this removes merchant supply rather than substituting the material.); Non-vacuum technology (SF6, dry air) for switchgear (Reduces envelope need only where vacuum is avoided; the SF6-free trend favors vacuum.)
- Qualified makers: Unknown; CUMI claims world no. 2 merchant position.
- Concentration: Merchant supply appears concentrated in a few specialists (Kyocera, CUMI, Baoguang, CeramTec, Innovacera); the largest interrupter makers integrate in-house. Not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) | China | SSE:600379 | unknown | keep_flagged | Global vacuum interrupter leader per a broker report; metallized ceramics called |  |
| Carborundum Universal Ltd (CUMI) - Murugappa Group | India | NSE (also BSE):CARBORUNIV | unknown | keep_flagged |  |  |
| Kyocera Corp | Japan | TSE:6971 | unknown | keep_flagged |  |  |
| CeramTec GmbH | Germany | private | unknown | not_checked |  |  |
| Xiamen Innovacera Advanced Materials | China | private | unknown | not_checked |  |  |
| CoorsTek | US | private | unknown | not_checked |  |  |
| Chengdu Xuguang Electronics (旭光电子) | China | SSE:600353 | unknown | drop |  |  |
| Maruwa Co (5344) | Japan | TSE:5344 | unknown | drop |  |  |

### L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (`ri-paper-resin-cores`)

- Constraint: No shortage evidence found for bushing-specific grades. Huntsman 10-K names bushing insulating materials as a product line.
- Substitution: RIS (resin-impregnated synthetic, polyester) in place of crepe paper (Already commercial (Moser Glaser, Hitachi Energy). It removes the hygroscopic paper but still needs epoxy and specialist synthetic substrate.); OIP (kraft paper plus mineral oil) instead of RIP/RIS (Established and used for the large installed base. It brings oil and fire risk, which dry types avoid, so utilities are moving to dry types.)
- Qualified makers: unknown
- Concentration: Unknown for the materials. Bushing makers appear largely vertically integrated, and Yash imports its cores. The OIP/RIP bushing market is concentrated in a few makers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Huntsman Corporation (Advanced Materials, Araldite) | US | NYSE:HUN | unknown | keep | Resin supplier. I could not confirm that it supplies RIP/RIS impregnation resin  |  |
| Yash Highvoltage Ltd | India | BSE:544310 | unknown | keep_flagged | Bushing maker moving into cores. This is an indirect play on the core material. |  |
| CG Power and Industrial Solutions | India | NSE/BSE:CGPOWER | unknown | keep_flagged |  |  |
| Sieyuan Electric | China | SZSE:002028 | unknown | keep_flagged |  |  |
| Hubbell Inc | US | NYSE:HUBB | unknown | keep_flagged |  |  |
| Hitachi Energy (ABB heritage) |  | subsidiary | unknown | keep |  |  |
| Pfiffner Group (Moser Glaser) |  | private | unknown | not_checked |  |  |
| GE Vernova |  | NYSE:GEV | unknown | keep_flagged |  |  |

### L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) (`sf6-free`)

- Content per parent: Tens of kg per GIS bay.
- Constraint: 3M exit from Novec fluids shifted supply to alternatives; EU F-gas rules drive timing (hypothesis).
- Substitution: Vacuum plus dry air.

### L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) (`coil-winding-vpd`)

- Content per parent: Capacity per factory.
- Constraint: Test-lab and VPD capacity gate new plants; long to build (hypothesis).
- Substitution: None.

### L4 Core cutting and stacking lines and slitting/annealing lines (`core-lines`)

- Content per parent: Capital equipment; one line serves many transformers.
- Constraint: Few machine builders; new factories and Worthington's Monterrey ramp depend on them (hypothesis).
- Substitution: Manual stacking, with lower quality and throughput.

### L4 High-temperature box annealing, decarburization and coating line furnaces for GOES (`goes-annealing-furnaces`)

- Constraint: No source read states lead times or maker counts. Inferred from the process being specialised.
- Substitution: Amorphous metal cores (avoid GOES and its furnaces) (Partial; Forgent 10-K says new efficiency standards require amorphous in part of its transformer range, price significantly above GOES. Single-source ribbon supply.); Buying GOES from existing producers instead of building lines (Short-term, but GOES itself is the bottleneck.)
- Qualified makers: About 4-6 vendors with recent GOES line orders found (Fives, Tenova, John Cockerill, Primetals; Andritz mainly NGO); hypothesis.
- Concentration: Few vendors, mostly private or diversified; the real constraint is GOES process know-how at the producers, not furnaces.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fives Group (Fives Stein / Fives Pillard) | France | private | unknown | not_checked | Most active GOES line vendor in 2026 results |  |
| Tenova (Techint Group) | Italy | private | unknown | not_checked |  |  |
| John Cockerill (India Limited) | Belgium | private | unknown | not_checked |  |  |
| Primetals Technologies | UK/Japan/Austria | subsidiary | unknown | not_checked |  |  |
| Andritz (Andritz Metals) | Austria | Vienna:ANDR | unknown | keep_flagged |  |  |
| Danieli | Italy | Borsa Italiana:DAN | unknown | not_checked |  |  |
| SMS group | Germany | private | unknown | not_checked |  |  |
| Chugai Ro | Japan | TSE:1964 | unknown | not_checked |  |  |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) | USA | NASDAQ:PKOH | unknown | not_checked |  |  |

### L4 Laser domain-refinement (scribing) systems for Hi-B GOES (`goes-laser-scribing`)

- Constraint: Not researched; search budget used.
- Substitution: Mechanical scribing or grooving, and chemical or electrolytic etched grooves (heat-proof domain refinement, which survives stress-relief annealing) (Used for wound cores that need annealing, where laser scribing does not survive. Not a general substitute for stacked cores.); Amorphous metal ribbon cores, or thinner-gauge high-permeability GOES, which cut loss without scribing (A Forgent Power Solutions FY2026 10-K says new efficiency standards will require amorphous steel in part of its transformer products. It also says amorphous steel costs significantly more than GOES. So it is a partial, costly substitute.)
- Qualified makers: unknown. No qualified equipment vendor was identified.
- Concentration: Unknown. The route seems to be mostly captive in-house lines at steelmakers plus a few niche line builders, but that is a hypothesis with no source behind it.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fraunhofer IWS Dresden (Laser Magnetic Domain Refinement, LMDR, test system) | Germany | private | unknown | not_checked |  |  |
| Unnamed vendor of a 'Laser Scribing System' (Google Sites page) |  | unknown | unknown | not_checked |  |  |
| Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) |  | public | unknown | not_checked |  |  |
| IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) |  | public | unknown | not_checked |  |  |

### L4 High-purity MgO annealing separator and insulating coating chemicals (`goes-mgo-coating`)

- Constraint: Not researched; no source.
- Substitution: Alumina or mullite-based annealing separators (film-free or surface-smooth GOES) (Used for some special grades per patents. Not a drop-in replacement for standard high-permeability glass-film grades.); Chinese domestic MgO (Shanxi Yinsheng) displacing Japanese imports (Reported to be already happening in China (per a search summary), which suggests the Japanese supplier position is not absolute.)
- Qualified makers: unknown
- Concentration: Probably concentrated in a few Japanese specialty makers plus a Chinese domestic leader, but unverified. Only Tateho (company page via snippet) and Shanxi Yinsheng (news snippet) are supported by any source.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tateho Chemical Industries Co., Ltd. | Japan | TSE:unverified | unknown | keep_flagged | One of the Japanese specialty MgO makers. Share unknown. |  |
| Konoshima Chemical Co., Ltd. | Japan | TSE:unverified | unknown | keep_flagged |  |  |
| Shanxi Yinsheng Technology | China | private | unknown | not_checked |  |  |
| Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) | US | NYSE:MLM | unknown | not_checked |  |  |
| Ube Material Industries, Ltd. | Japan | subsidiary | unknown | drop |  |  |

### L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (`rip-core-paper-foil`)

- Constraint: Yash says RIP/RIS cores are imported, so it relies on a small set of foreign core makers. No maker of the crepe paper or synthetic web was named. The foil is a commodity.
- Substitution: Synthetic polyester nonwoven (RIS) instead of crepe paper (Already commercial (Hitachi Energy EasyDry), but only one major bushing maker confirmed; swaps one specialist web for another); Resin-impregnated fibreglass (RIF) (Proprietary, niche, one vendor); Aluminium foil (Commodity; no substitute needed)
- Qualified makers: unknown (at least 2 bushing-paper makers, Ahlstrom and Nordic Paper, plus Hitachi Energy's undisclosed nonwoven source)
- Concentration: Likely highly concentrated (two to three Western paper makers confirmed for bushing-grade paper), but share data not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ahlstrom (electrotechnical papers, ex Ahlstrom-Munksjo) | Finland/Sweden | private | unknown | not_checked |  |  |
| Nordic Paper Holding AB | Sweden | private | unknown | not_checked |  |  |
| Weidmann Electrical Technology | Switzerland | private | unknown | not_checked |  |  |
| Hitachi Energy (bushing maker, in-house RIS core winding) | Sweden/global | subsidiary | unknown | not_checked |  |  |

### L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (`goes-process-licences`)

- Constraint: Inference from JV structure; hypothesis.
- Substitution: Amorphous metal cores (Forgent says new US standards require amorphous in part of its transformer line) (Real but partial; amorphous steel price is significantly higher than GOES per Forgent 10-K; ribbon supply is narrow.); Buying finished GOES instead of licensing know-how (Feasible for conventional grades; Chinese entrants develop own know-how (Jiugang trial of high-induction GOES Nov 2026; Hualing 100 kt/yr).); Independent in-house development (Chinese route) (Proven but took decades; Baosteel ~500 kt of China's 620 kt output in 2023 (snippet).)
- Qualified makers: Roughly 4-6 firms at premium Hi-B level; exact count not verified.
- Concentration: Hi-B, domain-refined know-how concentrated in Japan (Nippon Steel, JFE), Korea (POSCO), China (Baosteel, others catching up) and Europe (thyssenkrupp); new entrants (JSW JFE) depend on licensors. US supply relies on a single mill (Cleveland-Cliffs Butler).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JFE Holdings (JFE Steel) | Japan | TSE:5411 | unknown | keep_flagged |  |  |
| Nippon Steel Corp | Japan | TSE:5401 | unknown | keep_flagged |  |  |
| POSCO Holdings (POSCO) | South Korea | NYSE / KRX:PKX / 005490 | unknown | keep_flagged |  |  |
| JSW Steel (50% of JSW JFE Electrical Steel) | India | NSE/BSE:JSWSTEEL | unknown | keep_flagged |  |  |
| Cleveland-Cliffs Inc | United States | NYSE:CLF | unknown | keep |  |  |
| Baoshan Iron & Steel (Baosteel) | China | SSE:600019 | unknown | keep_flagged |  |  |
| Hualing Steel (Valin) | China | SZSE:000932 | unknown | keep_flagged |  |  |
| Jiuquan Iron & Steel (Jiugang) | China | SSE:600307 | unknown | keep_flagged |  |  |
| thyssenkrupp Electrical Steel |  | subsidiary | unknown | keep_flagged |  |  |
| Aperam | Luxembourg/Brazil | Euronext Amsterdam:APAM | unknown | keep_flagged |  |  |

### L5 Polyester nonwoven web for RIS cores (`rip-synthetic-nonwoven-web`)

- Constraint: Supplier to Hitachi Energy not identified; likely a handful of qualified nonwoven makers
- Substitution: Crepe/kraft paper cores (RIP, OIP) (High. This is the incumbent technology, but paper takes up moisture and needs drying. It is not a short-term fix if RIS designs are already qualified.); Other synthetic substrates (e.g. glass or aramid mat) (Low to medium. Not found in use for RIS cores; would need requalification.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Freudenberg Performance Materials (Freudenberg SE) | Germany | private | unknown | not_checked | Only identified supplier of RIS bushing-specific nonwoven. This is a finding fro |  |

### L6 High-purity, controlled-reactivity MgO annealing separator (`mgo-annealing-separator`)

- Constraint: Patent filings show specialist Japanese MgO suppliers (Tateho Chemical JP6472767B2) and JFE in-house patents; no capacity or shortage data found.
- Substitution: In-house MgO production or tolling by steelmakers (JFE and others hold separator patents) (Possible for large integrated steelmakers; limited for others.); Alumina-based or MgO-free separators (for example Al2O3 coating, no forsterite film, used for some high-grade GOES) (Niche; reduces but does not remove demand. Mullite/Al(OH)3 blends still contain MgO (patent snippet).)
- Qualified makers: Unknown
- Concentration: Appears concentrated: a handful of specialist Japanese makers plus one dominant Chinese private maker (Shanxi Yinsheng) per search snippets. Not verified; no shares found outside China.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tateho Chemical Industries Co., Ltd. | Japan | Tokyo (unverified):unverified | unknown | keep_flagged |  |  |
| Shanxi Yinsheng Technology | China | private | unknown | not_checked |  |  |
| ICL Group Ltd. | Israel | NYSE/TASE:ICL | unknown | not_checked |  |  |
| Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) | United States | MLM | unknown | not_checked |  |  |
| Hebei Mgshen Technology (Hebei Magnesia God) | China | unknown | unknown | not_checked |  |  |
| Konoshima Chemical Co., Ltd. | Japan | unverified | unknown | drop |  |  |
| Ube Material Industries, Ltd. | Japan | subsidiary | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials (`hv-bushings`)

Claims by class: management_projection 3, hypothesis 10 | priority high

1. **Product**: Condenser-type bushings for power transformers and GSUs, 52 kV to 800 kV AC and HVDC: oil-impregnated paper (OIP), resin-impregnated paper (RIP) and resin-impregnated synthetic (RIS/RIF) dry types, with porcelain or silicone-composite housings, aluminium conductor tubes and condenser foils/crepe paper cores. The bottleneck is 230-765 kV and UHV classes.
2. **Demand growth to 2030**: Not found as a bushing-specific figure. Demand follows large power transformer and GSU volumes; Trench says it will put EUR 400M into worldwide capacity by 2030, implying management expects substantial growth. (Trench EUR 400M figure comes from a search snippet; no bushing unit forecast was read in a primary source.) [hypothesis] <https://www.businesswire.com/news/home/20260730417952/en/>
3. **Makers**: 8 makers: 2 keep, 2 keep_flagged, 4 not_checked; listed: Hitachi Energy (TSE:6501), Standex International (Grid Technologies) (NYSE:SXI), Huntsman Corp (epoxy for bushings) (NYSE:HUN), CG Power and Industrial Solutions (public)
4. **Capacity**: Total world capacity unknown. HSP US Charlotte: up to 3,500 dry-type (25 kV class) bushings/yr initially. Yash Highvoltage (India): plus about 6,000 RIP/RIS bushings/yr. CG Power claims ~650% RIP capacity increase over 12 months. (All figures are company statements seen only as search snippets; no filing opened. Unknown for most makers.) [hypothesis] <https://www.energetica-india.net/news/yash-highvoltage-plans-inr-151-crore-fund-raise-to-expand-into-550-kv-transformer-bushing-market>
5. **Capacity expansions**: Hitachi Energy (Hitachi 6501.T); $106M expansion of Alamo, Tennessee transformer component plant (bushings up to 800 kV, dry bushings for HVDC/AC); capex $106M; operational by mid-2027; under_construction [management_projection] <https://www.hitachienergy.com/in/en/news-and-events/press-releases/2025/08/hitachi-energy-invests-106-million-usd-to-expand-transformer-component-manufacturing-capacity-at-facility-in-alamo-tennessee>; Hitachi Energy; $250M additional program (bushings, insulation) and about $300M in China for transformers, UHV bushings and tap changers; capex $250M + $300M; 2025-2027; announced [management_projection] <https://hitachienergy.com/news-and-events/press-releases/2025/03/hitachi-energy-invests-additional-250-million-usd-to-address-global-transformer-shortage>; Trench Group / HSP US (private); New Charlotte, NC dry-type bushing plant, >$60M, 25 kV class initially; 230 kV deliveries end 2026, 765 kV from early 2028; capex >$60M; opened July 2026, ramp through 2027; completed [management_projection] <https://www.businesswire.com/news/home/20260730417952/en/>; Yash Highvoltage (India); RIP/RIS plant adding about 6,000 bushings/yr, extension to 550 kV, INR 151 crore preferential issue; capex INR 1.51 billion fund raise; 2025-2026; announced [hypothesis] <https://mercomindia.com/yash-highvoltage-to-raise-₹1-51-billion-preferential-share-issue>; TARIL (India); INR 1,250 crore across three Gujarat plants including bushings (OIP, RIP, RIF up to 800 kV); capex INR 12.5 billion; unknown; announced [hypothesis] <https://mercomindia.com/taril-to-invest-₹12-5-billion-to-manufacture-transformer-components>
6. **Qualification and lead times**: Utility and transformer-OEM qualification: type tests (dielectric, thermal, seismic) to IEC 60137 / IEEE C57.19.00 and OEM design approvals (general industry practice, not sourced here). Each voltage class is qualified separately and UHV classes take longest. Chinese UHV dry bushings only entered project use in 2026 after import dependence.; lead time 765 kV bushing delivery more than 15-18 months (GE Vernova T&D India); Trench CEO interview mentions two-year bushing lead times (snippet only). First 765 kV deliveries from Trench Charlotte not until early 2028. [hypothesis] <https://powerpeakdigest.com/765kv-bushing-supply-delays-ge-vernova/>
7. **Substitutes**: Switch from OIP to RIP/RIS dry bushings (no oil, fire safe): Partial and under way; the dry type is the growth segment (Yash order mix 82-85% RIP) but it needs separate qualification and the same resin-paper and housing inputs. [hypothesis]; Another qualified bushing vendor: Few vendors are qualified at 420-800 kV; Hitachi Energy, Trench, and to a lesser degree Chinese and Indian makers. Low near-term feasibility. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE Vernova India cannot source 765 kV bushings domestically and imports them, with lead times beyond 15-18 months holding up 765 kV deliveries [hypothesis] <https://powerpeakdigest.com/765kv-bushing-supply-delays-ge-vernova/>; Shortage: Overall power transformer lead times of up to 4 years in the US; Wood Mackenzie 128 weeks average for power transformers and 144 weeks for GSUs (transformer, not bushing specific) [hypothesis] <https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market/>; Pricing: No bushing price increase data found. UHV bushings described as high price and long delivery in China (import dependent). [hypothesis] <https://www.stdaily.com/web/gdxw/2026-03/23/content_490574.html>
9. **Inputs (suppliers to the makers)**: Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (material; constrained: unknown); Porcelain and silicone-composite housings for bushings (component; constrained: unknown); Aluminium and copper conductor tubes and flanges (raw_material; constrained: no; terminal: Commodity metal and generic machining.)
10. **Expansion equipment**: UHV impulse/dielectric test and impregnation-curing equipment (equipment; constrained: unknown)

### L2 On-load tap changers and de-energized tap changers for power transformers (`oltc`)

Claims by class: verified 2, hypothesis 10 | priority high

1. **Product**: Diverter-switch/selector-switch OLTCs (oil-immersed or vacuum-interrupter type; in-tank and compartment types; roughly 10-72.5 kV class up to EHV 800 kV+ transformers, rated currents to ~3,500 A), plus de-energized (off-circuit) tap switches, with motor-drive units and control; vacuum OLTCs use vacuum interrupters as the switching element.
2. **Demand growth to 2030**: Unknown in units. Market-research estimates put the OLTC equipment market at about USD 0.88bn (2025) to 0.91bn (2026); vacuum type forecast +6.2% CAGR to 2031. Demand tracks power-transformer orders, which are growing on grid and data center load. (Mordor Intelligence snippet via web search (not opened); paywalled report listings only. No primary-source unit forecast found.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/on-load-tap-changer-equipment-market>
3. **Makers**: 7 makers: 2 keep_flagged, 5 not_checked; listed: Shandong/Jiangsu Huaming Power Equipment (华明装备) (SZSE:002270), Hitachi Energy (ABB Power Grids heritage; owned by Hitachi) (subsidiary), Hyosung Heavy Industries (tap changers) (public), ABB / Mitsubishi Electric (vacuum interrupters) (TSE:6503 / SIX:ABBN)
4. **Capacity**: Unknown. No primary-source global or per-maker unit capacity found. Concentration: Huaming prospectus (Frost & Sullivan, via third-party) puts top 3 at ~82.5% of revenue; a broker note puts MR at 50.2% and Huaming at 17.9% global share in 2024. (Both figures are secondary snippets (Energy Solutions Intelligence; May-2026 broker research summarised in search result), not opened.) [hypothesis] <https://energy-solutions.co/supply-chain/grid-equipment/on-load-tap-changer-manufacturing-and-service-parts>
5. **Capacity expansions**: Maschinenfabrik Reinhausen (private); Global investment initiative: further expansion of US plant (Humboldt, Tennessee) focused on OLTCs; new plant in Italy; Suzhou China capacity expansion; Regensburg main-plant expansion/automation; CEDASPE new plant in Carpiano (Milan); Trissino Italy and MESSKO Oberursel capacity increases; adds Not stated; capex Not found (size and cost not in search results); 2024-2026; under_construction [verified] <https://onload.reinhausen.com/en/12-2025/future-factory-expansions-at-reinhausen-worldwide/>; Hitachi Energy (parent Hitachi, TSE 6501); Transformer components factory in Dilovasi, Turkiye (13,000 sq m) opened 2026; USD 300m China transformer and components expansion; adds Not stated; capex USD 300m (China, per secondary snippet); 2026; completed [verified] <https://www.hitachienergy.com/jp/ja/news-and-events/features/2026/04/powering-the-next-chapter-hitachi-energy-inaugurates-transformer-components-factory-in-dilovas-turkiye>; Shandong Huaming / Jiangsu Huaming Power Equipment (SZSE 002270); No specific 2025-26 expansion found in search; adds unknown; capex unknown; unknown; unknown [hypothesis] <https://stock.stockstar.com/notice/SN2026022600035889.shtml>
6. **Qualification and lead times**: Transformer OEMs type-test OLTCs together with the transformer design (IEC 60214-1 / IEEE C57.131); utilities often specify approved OLTC brands; reliability record (millions of operations, field history) favours incumbents. Typical qualification duration not found.; lead time Reinhausen claims 10-16 week OLTC delivery (company marketing, 'only 16 weeks'); third-party estimate 65-90 weeks for vacuum OLTCs in NA/EU through 2027 (single unverified source). Conflicting; unresolved. [hypothesis] <https://www.reinhausen.com/newsroom/news/ready-when-you-are-only-16-weeks-delivery-time-for-oltcs-made-by-reinhausen>
7. **Substitutes**: Off-circuit (de-energized) tap switches or fixed taps for distribution units: Partial: fine for distribution/dry-type where voltage regulation under load is not needed; not for grid power transformers and regulating GSUs. [hypothesis]; Alternative OLTC brands (Hitachi Energy, Huaming, Elprom, Hyosung, Easun, CGL etc.): Possible but each needs transformer-design integration and type testing; share is concentrated. [hypothesis]; Power-electronic/solid-state or thyristor-assisted tap changers, separate voltage regulators: Niche; not at power-transformer scale today. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Tap changers named as a bottleneck input to transformers alongside insulation, bushings, steel; MR reports its largest investment program in history, with delivery times being cut [hypothesis] <https://transformer-magazine.com/magazine/fast-delivery-times-combined-with-world-renowned-legendary-quality-the-largest-investment-program-in-reinhausens-history-is-paying-off/>; Shortage: Vacuum OLTC lead times 65-90 weeks in NA/EU through 2027 (single third-party estimate) [hypothesis] <https://energy-solutions.co/supply-chain/grid-equipment/on-load-tap-changer-manufacturing-and-service-parts>; Pricing: Huaming tap-changer gross margin stable above 50% over 2016-2025, 59.6% in 2025 (broker report via snippet) indicates pricing power [hypothesis] <https://stock.stockstar.com/notice/SN2026022600035889.shtml>
9. **Inputs (suppliers to the makers)**: Vacuum interrupters for vacuum-type OLTCs (component; constrained: unknown); Copper-chromium contact material and ceramic envelopes for interrupters (material; constrained: unknown); Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) (component; constrained: unknown)
10. **Expansion equipment**: Endurance, dielectric and mechanical test rigs for OLTCs (equipment; constrained: unknown)

### L2 Vacuum interrupters and vacuum circuit breaker poles (`vac-interrupter`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Sealed vacuum interrupter bottles: metallized alumina ceramic envelope, CuCr contacts, stainless bellows, copper/steel shields, getter. OLTC-grade duty is low current (about 400 A) and high step voltage (about 1,500 V, per Reinhausen VACUTAP VI pages) but needs very high endurance (Reinhausen cites a 600,000-operation interrupter exchange module). That is a different duty from MV circuit-breaker interrupters (12-40.5 kV, 25-63 kA).
2. **Demand growth to 2030**: Unknown for OLTC-grade interrupters. Only generic vacuum interrupter market-size figures were found (about USD 3.28B in 2025 per one report). SF6-free switchgear is a second driver, and Meidensha said in 2025 that US SF6-free VCB sales are rising. (Paid market-research snippets from different publishers. No OLTC-specific unit forecast found. A top-5 vendor share of about 46% of revenue was reported (hypothesis).) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp>
3. **Makers**: 10 makers: 7 keep_flagged, 3 not_checked; listed: Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) (SSE:600379), Meidensha Corporation (TSE:6508), Chengdu Xuguang Electronics (旭光电子) (SSE:600353), Eaton Corporation plc (NYSE:ETN), Siemens AG (XETRA:SIE), ABB Ltd (SIX:ABBN)
4. **Capacity**: Unknown globally. Only Shaanxi Baoguang volume found: more than 1.53 million vacuum interrupters produced and sold in 2025. (Single Chinese broker-report snippet via search. Not opened, no primary filing read.) [hypothesis] <https://pdf.dfcfw.com/pdf/H3_AP202608211828260135_1.pdf>
5. **Capacity expansions**: Meiden America Switchgear (subsidiary of Meidensha, TSE 6508); Expansion of Gray Court, SC plant. It makes HV vacuum circuit breakers and is the North American hub for Meiden vacuum interrupters.; adds Unknown; capex USD 9.2M (one report says 9.3M), 43 jobs; Announced 2025-10-14, completion expected May 2026; announced [hypothesis] <https://www.areadevelopment.com/newsItems/10-21-2025/meiden-america-switchgear-gray-court-south-carolina.shtml>; Shaanxi Baoguang (SSE 600379); 126 kV interrupter in engineering validation, 252 kV single-break nearing completion of type tests. No capacity expansion capex found.; adds unknown; capex unknown; 2025 annual-report period; unknown [hypothesis] <https://pdf.dfcfw.com/pdf/H3_AP202609111829261657_1.pdf>
6. **Qualification and lead times**: OLTC makers (Reinhausen, Hitachi Energy, Eaton/Cooper, and others) must qualify the interrupter on electrical endurance (hundreds of thousands of operations), contact resistance and leak rate. Interrupter design is tied to each OLTC design, so this is a long qualification that tends to favour captive supply. Not verified from primary sources.; lead time Unknown [hypothesis] <https://www.reinhausen.com/productdetail/on-load-tap-changers/vacutap-vi>
7. **Substitutes**: Resistor-type or reactor-type oil-immersed diverter switches (conventional OLTC): High. This is the incumbent for most large transformers and needs no interrupter, but it needs oil maintenance and it is losing share to vacuum designs. [hypothesis]; Thyristor or hybrid solid-state OLTC: Low to medium. Niche or developmental. [hypothesis]; De-energized tap changers, or no tap-changing at the transformer: Partial. Only fits fixed-ratio applications. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No explicit vacuum interrupter shortage, allocation or price-increase evidence found. SEC full-text search returned zero hits for 'vacuum interrupter(s)' and 'tap changer(s)' in 10-K, 20-F, 10-Q, 8-K and 6-K filings over the past 3 years, so this is an unlisted, non-US market. Constraint is inferred from the few makers and from captive supply. (2026-12-04) [hypothesis] <https://www.reinhausen.com/productdetail/on-load-tap-changers/vacutap-vi>
9. **Inputs (suppliers to the makers)**: CuCr (copper-chromium) contact material and contact discs (material; constrained: unknown); Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (component; constrained: unknown); Stainless steel welded or hydroformed metal bellows (component; constrained: unknown); OFHC copper, stainless sheet and shield stock (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems (equipment; constrained: unknown)

### L3 CuCr (copper-chromium) contact material and contact discs (`cucr-contact`)

Claims by class: management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: CuCr contact discs/cups (typically Cr 25-50 wt%, e.g. CuCr25/CuCr50) for vacuum interrupters, made by powder metallurgy (sintering/infiltration) or vacuum arc/induction melting; low-gas, high-purity, controlled Cr particle size; delivered as machined discs or cup/spiral-slot contacts (1-245 kV VCBs, vacuum-type OLTC interrupters).
2. **Demand growth to 2030**: Not found as tonnes or units. Only a promotional market-report snippet: global CuCr contact market USD 1.45bn (2025) to USD 2.65bn (2034), 6.5% CAGR. Demand tracks vacuum interrupter volumes, which are rising with SF6-free MV switchgear. (Single promotional report summary seen in a search snippet; not opened, not a primary source.) [hypothesis] <https://social.cigar-cloud.com/blogs/80114/Global-Copper-Chromium-CuCr-Contact-Material-for-Medium-Voltage-Vacuum>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Shaanxi Sirui Advanced Materials (斯瑞新材) (SSE STAR:688102), Zhejiang Baoguang (宝光股份, Baoguang Co.) (SSE:600379), Modison Metals Limited (public), Meidensha (Japan) (TSE:6508 (unverified))
4. **Capacity**: Unknown. No maker has published CuCr tonnage. Sirui claims about 60% China and about 50% global share of CuCr contacts (Nov 2024 broker report), which implies it is the largest single supplier. (No capacity data found; share claim is a broker-report snippet.) [unknown] <https://www.cls.cn/detail/2128185>
5. **Capacity expansions**: Xuguang Electronics (SSE 600353); Up to RMB 355m for phase 1 of high-voltage (126 kV and above) vacuum interrupter industrialization, 20,000 units per year. Interrupter expansion, not CuCr, but adds CuCr demand at 126 kV+.; adds 20,000 HV interrupters/yr; capex up to RMB 355m; announced April 2025; announced [management_projection] <https://cj.sina.com.cn/articles/view/2311077472/89c03e6002002bv54>
6. **Qualification and lead times**: Interrupter makers qualify contact material per type via interrupting-capability, chopping-current, dielectric and life tests (IEC 62271-100). Gas content, Cr particle size and density control are critical. Full chain control (in-house CuCr) is common at ABB-type integrated makers and at Baoguang.; lead time Not found; type-test cycles typically many months (hypothesis). [hypothesis] <https://www.abb.com/global/en/areas/electrification/medium-voltage/grid-components/core-components/vacuum-interrupters-poles>
7. **Substitutes**: CuW (copper-tungsten) contacts for HV and OLTC duty: Used in higher-voltage and some tap-changer contacts; Sirui makes both CuCr and CuW. Partial substitute, not for general MV VCB. [hypothesis]; Other Cu-based (CuCrZr, CuCr with Te/Bi additives): Niche or older; CuCr remains standard [hypothesis]; SF6 or air interrupters (avoid vacuum): Contradicts SF6-free trend; not a real substitute [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, allocation or lead-time evidence found. Baoguang 2025 report cites price pressure from falling vacuum switch prices and copper/silver cost, i.e. downstream is price-competitive, not tight. [hypothesis] <https://basic.10jqka.com.cn/600379/operate.html>
9. **Inputs (suppliers to the makers)**: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr (material; constrained: unknown); Oxygen-free copper powder/billet (raw_material; constrained: no; terminal: Commodity metal covered by copper-bar node)
10. **Expansion equipment**: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces (equipment; constrained: unknown); Precision machining and contact-disc finishing (process; constrained: no; terminal: Generic machining)
- Import warning: cucr-contact.substitutes[0]: no class; treated as hypothesis
- Import warning: cucr-contact.substitutes[1]: no class; treated as hypothesis
- Import warning: cucr-contact.substitutes[2]: no class; treated as hypothesis

### L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades (`goes`)

Claims by class: verified 4, hypothesis 11 | priority high

1. **Product**: Cold-rolled silicon steel (about 3% Si) with Goss texture, coated, 0.18-0.35 mm strip. Conventional CGO, high-permeability Hi-B, and laser or mechanically domain-refined Hi-B grades for large power and distribution transformer cores. Supplied as slit coil.
2. **Demand growth to 2030**: No global tonnage forecast to 2030 verified. Indicative: thyssenkrupp says demand keeps growing (one report: triple by 2050). China grid investment plan of RMB 4 trillion for 2026-2030 (15th Five-Year Plan) is cited as demand support. Indian demand growth cited by JFE Steel for the India expansion. (Secondary reports and search snippets only. US demand context: the Cleveland-Cliffs 10-Q is read, but it contains no tonnage forecast. Quantified 2030 demand is unknown.) [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/thyssenkrupp-to-cut-goes-production-in-germany-and-france-amid-import-surge-in-eu-1424310.htm>
3. **Makers**: 12 makers: 2 keep, 8 keep_flagged, 2 not_checked; listed: Cleveland-Cliffs Inc. (NYSE:CLF), Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) (NASDAQ:PKOH), Nippon Steel Corporation (TSE:5401), JFE Steel (JFE Holdings) (TSE:5411), JSW Steel (JSW Electrical Steel JV with JFE) (NSE/BSE:JSWSTEEL), POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) (NYSE ADR / KRX:PKX / 005490)
4. **Capacity**: China: about 4.08 Mt effective capacity (Mysteel) or about 4.51 Mt (SMM and Zhiyan) at end 2025; 2025 output 3.45 Mt; 2026 forecast about 4.9 Mt, about 80% Hi-B; more than 2 Mt more awaiting commissioning 2026-2030. Rest of world total not found. JFE and JSW India target 350 kt/yr. (China figures come from industry-report snippets (SMM, Mysteel, Zhiyan) that I could not open. Non-China capacity by maker was not found in a primary source. Cleveland-Cliffs is the only US maker (secondary reports).) [hypothesis] <https://news.metal.com/newscontent/103781937-SMM-Silicon-Steel-In-Depth---Capacity-Chapter-Silicon-Steel-Landscape-Undergoes-Dramatic-Changes-High-End-Surges-Low-End>
5. **Capacity expansions**: Cleveland-Cliffs (NYSE: CLF); Butler Works GOES expansion, about 200 million USD, up to 25% more GOES volume, DOE award of 75 million USD reported; adds up to 25% of Butler GOES volume; capex about 200 million USD; Completion early 2028 (reported); DOE timetable 2029; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/cleveland-cliffs-hosts-us-energy-officials-at-butler-works-to-showcase-goes-expansion-1482174.htm>; JFE Steel with JSW (India); Expansion of GOES capacity at two Indian sites (Vijayanagar, Nashik) to 350 kt/yr total; adds to 350 kt/yr total; capex about JPY 120 billion; Vijayanagar full output FY2027; Nashik complete FY2030; announced [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html>; US Steel / Nippon Steel (Big River Steel, Arkansas); New GOES production line at Big River, per US Steel medium-term plan reported in Japanese press; adds unknown; capex unknown; Mass production from 2028 or later; announced [hypothesis] <https://newswitch.jp/p/47464>; Chinese mills (Hunan Valin 000932.SZ reported, Baotou Weifeng, Puyang, Hongwang, Jiugang); Hunan Valin (Valin Steel) reported phase 1 100 kt/yr plus phase 2 in H1 2027 toward 200 kt/yr (low-reliability retail forum post). Jiugang reported successful trial of high-induction GOES (Nov 2026).; adds 100-200 kt/yr (Valin); capex unknown; 2027; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260412093339043132990>; ArcelorMittal (NYSE/Euronext: MT); Calvert, Alabama NOES plant up to 150 kt/yr. This is non-oriented, not GOES. Listed to avoid confusion.; adds 150 kt NOES; capex unknown; announced Feb 2025; announced [verified] <https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm>
6. **Qualification and lead times**: Transformer OEMs and utilities qualify grade, core-loss guarantee (W17/50) and supplier by supplier. Loss guarantees tie to DOE 2027 efficiency rules in the US. Domain refinement (laser scribing) and tight thickness and coating consistency are required for the lowest-loss grades. Time to qualify a new mill's grade was not found in a primary source.; lead time Unknown. Cliffs Butler expansion completion reported as early 2028 (DOE timetable 2029); US Steel Big River GOES line mass production after 2028 (Japanese press); JFE/JSW India full output FY2027 (Vijayanagar), Nashik by FY2030. [hypothesis] <https://www.utilitydive.com/news/cleveland-cliffs-confirms-150-million-electric-transformer-weirton-plant/723363/>
7. **Substitutes**: Amorphous metal ribbon (Metglas, Hitachi Metals/Proterial, Chinese makers) for distribution transformer cores: Real but limited: Forgent 10-K says new standards will force amorphous in part of its range, at a significantly higher price and needing design and process changes. Not a substitute for large power transformers. [verified]; Non-oriented electrical steel (NOES): Poor for transformers: higher core loss. Suitable for motors and generators only. [hypothesis]; Lower grade CGO instead of Hi-B domain-refined: Possible only where efficiency rules allow. Raises losses and weight. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US transformer shortage cited in a Presidential proclamation quoted in the US Steel 10-K: transformers are in short supply and distribution transformers are critical to the grid; steel derivative tariffs were extended to certain transformers. (2025-01-31) [verified] <https://www.sec.gov/Archives/edgar/data/1163302/000116330225000018/x-20241231.htm>; Shortage: Mexico agreed to a strict monitoring regime for exports of GOES-containing products into the US (USTR), per Antero Midstream 10-K trade-policy text. (2025-02-12) [verified] <https://www.sec.gov/Archives/edgar/data/1623925/000155837025000862/am-20241231x10k.htm>; Pricing: Mixed picture. Ex-China CRGO price held firm in H1 2026 due to transformer-maker constraints (Procurement Resource, unverified). China CRGO ex-works East China about 1,548-1,608 USD/t in Sept (year unconfirmed, likely 2026), down from 1,636-1,725 two weeks earlier (Fastmarkets). Low-end Chinese grades in oversupply; high-end tight. (2026) [hypothesis] <https://www.procurementresource.com/resource-center/grain-oriented-electrical-steel-price-trends>; Pricing: EU makers lack pricing power: thyssenkrupp Electrical Steel cut production at Gelsenkirchen and Isbergues because imports from Asia surged; European Commission opened a GOES safeguard investigation. (2026-03) [hypothesis] <https://www.thyssenkrupp-steel.com/en/newsroom/press-releases/thyssenkrupp-electrical-steel-extends-production-cuts-at-its-isbergues-site-in-france.html>
9. **Inputs (suppliers to the makers)**: Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands (material; constrained: no); High-purity MgO annealing separator and insulating coating chemicals (chemical; constrained: unknown); Ferrosilicon, pig iron/scrap, electricity (raw_material; constrained: no; terminal: yes)
10. **Expansion equipment**: High-temperature box annealing, decarburization and coating line furnaces for GOES (equipment; constrained: unknown); Laser domain-refinement (scribing) systems for Hi-B GOES (equipment; constrained: unknown); Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel (equipment; constrained: unknown)

### L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (`metallized-alumina-envelope`)

Claims by class: hypothesis 9, unknown 1 | priority medium

1. **Product**: Tubular 92-96% Al2O3 ceramic cylinders (often glazed) with Mo-Mn (moly-manganese) metallized ends plus Ni plating, hermetic and vacuum-tight, brazed to Cu/stainless end caps to form the vacuum interrupter envelope. Rated roughly 0.38 kV to 252 kV (Baoguang) or about 6-80 kV (Kyocera MV tubes). Needs tight dimensional tolerance and leak-free metallization.
2. **Demand growth to 2030**: No unit or tonne figure found. Only a market-report figure: global vacuum interrupter market of about USD 3.18bn in 2025 growing about 4.6% CAGR to 2032 (QYResearch via newscast.jp). Ceramic envelope demand follows vacuum interrupter units, plus a shift of MV switchgear to vacuum and SF6-free designs, and OLTC vacuum designs. (Secondary market-research snippet read via search result, not the report. No envelope unit data.) [hypothesis] <https://newscast.jp/smart/news/6138853>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Shaanxi Baoguang Vacuum Electric Device (宝光股份) (SSE:600379), Carborundum Universal Ltd (CUMI) - Murugappa Group (NSE (also BSE):CARBORUNIV), Kyocera Corp (TSE:6971)
4. **Capacity**: Unknown. No total or by-maker envelope capacity found. Xuguang plans 20,000 high-voltage vacuum interrupters per year (interrupters, not ceramic tubes). (Searches returned no capacity figures for any ceramic maker. Baoguang annual report would hold it but was not opened.) [unknown] <https://cj.sina.com.cn/articles/view/2311077472/89c03e6002002bv54>
5. **Capacity expansions**: Chengdu Xuguang Electronics (600353.SS); Project to build industrialization (phase 1) of high-voltage vacuum interrupters, 20,000 per year; 126 kV product passed type tests. This is interrupters, which implies in-house ceramic demand.; capex up to RMB 355m; announced 2025; progress not verified; announced [hypothesis] <https://cj.sina.com.cn/articles/view/2311077472/89c03e6002002bv54>; Shaanxi Baoguang (600379.SS); Metallized ceramics pushed into 126 kV and 252 kV single-break products plus CT tube, X-ray tube, accelerator and semiconductor equipment uses. No capacity figure found.; capex unknown; 2026; unknown [hypothesis] <https://stock.10jqka.com.cn/20261022/c680971009.shtml>; ABB (SIX:ABBN); USD 22m investment at Nashik including vacuum interrupter factory expansion (interrupters, not ceramic).; capex USD 22m; unknown; unknown [hypothesis] <https://www.abb.com/global/en/areas/electrification/medium-voltage/grid-components/core-components/vacuum-interrupters-poles>
6. **Qualification and lead times**: Hermetic leak rate and metallization peel strength after brazing, dimensional tolerance, withstand voltage, and outgassing control. Interrupter makers qualify each envelope supplier on their own interrupter designs. CUMI describes product approvals from 2008-09 before orders from major global interrupter makers, i.e. multi-year approval. Baoguang says 50+ years of alumina metallization know-how and a vertically integrated chain (powder, forming, sintering, metallization, vacuum brazing).; lead time Customer approval cycle of years (CUMI example, hypothesis). Equipment lead times not found. A market-report snippet of weak authority says alumina envelopes and vacuum brazing furnaces, not copper machining, set lead times. [hypothesis] <https://www.cumi-murugappa.com/ceramics/ic/products/metallised-cylinders-for-vaccum-interrupters/>
7. **Substitutes**: Glass envelopes: Used historically and in niche products; low for modern high-current or high-voltage interrupters. [hypothesis]; Higher-purity or other ceramics (e.g. 99% alumina) and in-house production by interrupter makers: In-house production is already the model for Baoguang and apparently Xuguang; this removes merchant supply rather than substituting the material. [hypothesis]; Non-vacuum technology (SF6, dry air) for switchgear: Reduces envelope need only where vacuum is avoided; the SF6-free trend favors vacuum. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary-source shortage, allocation or price-increase evidence found for ceramic envelopes. A weak-source report claims high-purity alumina adds about 35% to material cost and vacuum sealing limits supplier capacity. [hypothesis] <https://www.industryresearch.biz/zh/market-reports/ceramic-vacuum-interrupter-market-116157>
9. **Inputs (suppliers to the makers)**: High-purity alumina powder (95% Al2O3 body grade) (material; constrained: unknown); Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals (material; constrained: unknown)
10. **Expansion equipment**: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (equipment; constrained: unknown); Isostatic/dry presses, high-temperature sintering kilns, precision grinding (equipment; constrained: unknown)

### L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (`ri-paper-resin-cores`)

Claims by class: hypothesis 8, unknown 1 | priority medium

1. **Product**: Condenser core materials for HV bushings: (a) crepe paper (RIP) or polyester-based synthetic fabric/mat (RIS) wound with aluminium grading foils, vacuum-impregnated with epoxy; (b) kraft paper for OIP cores (oil-impregnated); (c) bushing-grade cycloaliphatic/anhydride-cured epoxy casting systems. Specification: low partial discharge, low tan delta, void-free impregnation up to 245-800 kV class.
2. **Demand growth to 2030**: Unknown for the material itself. Proxy only: RIP/RIF bushing market USD 1.21bn in 2025 to USD 2.03bn by 2034 (5.9% CAGR); Yash Highvoltage plans +6,000 RIP/RIS bushings/yr (Industry-report snippet and company statement via trade press; neither opened. No tonnage figure for crepe paper or epoxy found.) [hypothesis] <https://www.dri.co.jp/auto/report/oga/260127-rip-and-rif-bushings-market-outlook.html>
3. **Makers**: 8 makers: 2 keep, 5 keep_flagged, 1 not_checked; listed: Huntsman Corporation (Advanced Materials, Araldite) (NYSE:HUN), Yash Highvoltage Ltd (BSE:544310), CG Power and Industrial Solutions (NSE/BSE:CGPOWER), Sieyuan Electric (SZSE:002028), Hubbell Inc (NYSE:HUBB), Hitachi Energy (ABB heritage) (subsidiary)
4. **Capacity**: unknown (No tonnage or core-unit capacity for crepe paper, foil or bushing epoxy found. Bushing makers mostly make cores in-house (ABB/Hitachi Energy, Trench, Pfiffner/Moser Glaser, GE Vernova, Southwire). Yash Highvoltage currently imports RIP/RIS cores.) [unknown]
5. **Capacity expansions**: Yash Highvoltage (BSE:544310); Greenfield Vadodara bushing plant that will also make RIP/RIS cores in-house, replacing imported cores; RIP bushing range raised from 245 kV to 550 kV; adds about 6,000 RIP/RIS bushings per year; capex unknown; Trial production expected H1 FY27 (by Sept 2026); I could not confirm it started; announced [hypothesis] <https://www.tndindia.com/trial-production-at-yash-highvoltage-transformer-bushing-factory-expected-in-h1fy27/amp/>; GE Vernova; Added RIP and RIS dry bushing lines up to 245 kV at Sesto San Giovanni, Italy; adds unknown; capex unknown; reported March 2026; announced [hypothesis] <https://transformer-technology.com/ge-vernova-expands-manufacturing-facility-in-sesto-san-giovanni-italy/>; CG Power (India); RIP bushing capacity up about 650% over 12 months; adds about 6.5x; capex unknown; 2025-2026; unknown [hypothesis] <https://www.tndindia.com/tag/ris-bushings/>; Southwire (private, US); Charlotte plant makes dry bushings (RIP/RIS) 25-765 kV; adds unknown; capex unknown; 2026; completed [hypothesis] <https://www.renewableenergyworld.com/?p=80798140887>
6. **Qualification and lead times**: Material is qualified inside the bushing type test (IEC 60137 / IEEE C57.19.00: partial discharge, tan delta, thermal stability, impulse). Changing paper or resin grade means requalifying the bushing design, and utilities and transformer OEMs then re-approve it. Lead time not found.; lead time unknown [hypothesis]
7. **Substitutes**: RIS (resin-impregnated synthetic, polyester) in place of crepe paper: Already commercial (Moser Glaser, Hitachi Energy). It removes the hygroscopic paper but still needs epoxy and specialist synthetic substrate. [hypothesis]; OIP (kraft paper plus mineral oil) instead of RIP/RIS: Established and used for the large installed base. It brings oil and fire risk, which dry types avoid, so utilities are moving to dry types. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (material; constrained: unknown); Bushing-grade epoxy resin, hardener and filler casting systems (chemical; constrained: no)
10. **Expansion equipment**: Condenser-core winding machines, vacuum impregnation and curing autoclaves (equipment; constrained: unknown)

### L4 High-temperature box annealing, decarburization and coating line furnaces for GOES (`goes-annealing-furnaces`)

Claims by class: verified 3, calculated 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Process furnaces for GOES: (a) high-temperature annealing (secondary recrystallisation, c.1,150-1,200 C, hydrogen/nitrogen atmosphere) as batch box/bell furnaces or, newer, continuous tunnel furnaces; (b) continuous decarburizing/nitriding and MgO/insulation-coating lines (typically ~100 kt/yr per line); (c) annealing/pickling and flattening/coating lines. Large custom-engineered, multi-year turnkey lines.
2. **Demand growth to 2030**: Unknown in furnace units. Proxy: announced GOES line orders in 2025-26 include two 100 kt/yr decarburizing/coating lines (Sanbao, China) and JSW JFE Nashik CRGO expansion from 50 kt to 250 kt/yr (about +200 kt/yr). Each new kt of GOES needs matching annealing capacity. (Derived from trade-press order reports (search snippets, not opened); no furnace-market forecast found.) [hypothesis] <https://www.steel-technology.com/index.php/pressreleases/fives-to-supply-full-electrical-steel-lines-to-sanbao-group>
3. **Makers**: 9 makers: 1 keep_flagged, 8 not_checked; listed: Primetals Technologies (subsidiary), Andritz (Andritz Metals) (Vienna:ANDR), Danieli (Borsa Italiana:DAN), Chugai Ro (TSE:1964), Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) (NASDAQ:PKOH)
4. **Capacity**: Unknown. Qualified GOES-furnace suppliers appear to be roughly 5-8 globally (Fives, Tenova, John Cockerill, Primetals, Andritz, SMS, Danieli, Ebner, Chugai Ro, plus in-house designs at Japanese/Chinese GOES makers); no capacity figures found. (Maker count is a hypothesis from order reports; no source states furnace output or lead time.) [unknown]
5. **Capacity expansions**: JSW JFE Electrical Steel Nashik (JSW Steel / JFE 50:50 JV); CRGO expansion 50 kt to 250 kt/yr; tunnel furnaces from John Cockerill India, three lines from Tenova; adds about 200 kt/yr (calculated from 250-50); announced [calculated] <https://johncockerill.com/en/press-and-news/news/jsw-jfe-electrical-steel-nashik-private-limited-awards-major-contract-to-john-cockerill-india-limited-for-high-temperature-tunnel-furnaces/>; Sanbao Group / Fujian Kunbao New Materials; Two decarburizing and coating lines, 100 kt/yr each, from Fives; adds 200 kt/yr; announced [hypothesis] <https://www.steel-technology.com/index.php/pressreleases/fives-to-supply-full-electrical-steel-lines-to-sanbao-group>; Shanxi Jingang New Materials; ESP line from Primetals aimed at high-value grades incl. GO and NGO electrical steel; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/chinas-shanxi-jingang-new-materials-technology-orders-esp-line-from-primetals-1412513.htm>; ArcelorMittal; Calvert, Alabama electrical steel facility, up to 150 kt/yr NOES (non-oriented, not GOES); announced [verified] <https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm>
6. **Qualification and lead times**: Process know-how is held mainly by GOES producers (Nippon Steel, JFE, POSCO, Baosteel, Cogent, ArcelorMittal, Thyssenkrupp) who often design in-house; furnace vendors need proven GOES references (atmosphere control, temperature uniformity, MgO coating handling). New entrants (JSW JFE, Sanbao, Yongfeng) buy turnkey lines from vendors, in JSW JFE's case with JFE technology licence. Not confirmed by a read primary source.; lead time Unknown; multi-year project cycle (orders 2025, plants later). Hypothesis. [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>
7. **Substitutes**: Amorphous metal cores (avoid GOES and its furnaces): Partial; Forgent 10-K says new efficiency standards require amorphous in part of its transformer range, price significantly above GOES. Single-source ribbon supply. [verified]; Buying GOES from existing producers instead of building lines: Short-term, but GOES itself is the bottleneck. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No furnace-specific shortage or lead-time evidence found. Downstream GOES tightness is covered at the GOES node. [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
9. **Inputs (suppliers to the makers)**: Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing (component; constrained: unknown)
10. **Expansion equipment**: GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (process; constrained: yes); Turnkey continuous decarburizing/coating lines (equipment; constrained: unknown)

### L4 Laser domain-refinement (scribing) systems for Hi-B GOES (`goes-laser-scribing`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority low

1. **Product**: Line-integrated or standalone laser scribing stations that put periodic strain or groove lines across the width of coated, heat-flattened GOES strip, spaced 3-10 mm apart along the strip, to subdivide magnetic domains and cut core loss. They use high-power fibre (Yb) or YAG lasers, scanner or polygon optics, strip tracking, and coating-integrity and core-loss monitoring.
2. **Demand growth to 2030**: unknown (No source found that sizes the number of scribing lines. Demand follows domain-refined (laser-scribed) GOES volume, which rises with grid and data-center transformer demand. Not quantified here.) [unknown]
3. **Makers**: 4 makers: 4 not_checked; listed: Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) (public), IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) (public)
4. **Capacity**: unknown. Installed scribing lines and annual systems built were not found. Mills mostly run in-house lines, and the sellers are unclear. (No SEC filing, exchange filing or searchable web source states the number of lines or the output of equipment makers.) [unknown]
5. **Capacity expansions**: Cleveland-Cliffs (NYSE:CLF); Only GOES producer in the US. Its 10-Q (2026-10-20) mentions GOES. No laser-scribing line or scribing equipment purchase was found in the text I retrieved.; unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm>
6. **Qualification and lead times**: The scribe must match mill line speed and strip width, keep the insulation coating intact (the web search result notes coating-integrity monitoring is paired with the system), and reach target core loss without damaging the coating. Qualification is done by each steelmaker on its own grades, then again by the transformer customer. Lead times were not found.; lead time unknown [hypothesis] <https://sites.google.com/site/wwwtophightechit/eng/products/laser-scribing-system>
7. **Substitutes**: Mechanical scribing or grooving, and chemical or electrolytic etched grooves (heat-proof domain refinement, which survives stress-relief annealing): Used for wound cores that need annealing, where laser scribing does not survive. Not a general substitute for stacked cores. [hypothesis]; Amorphous metal ribbon cores, or thinner-gauge high-permeability GOES, which cut loss without scribing: A Forgent Power Solutions FY2026 10-K says new efficiency standards will require amorphous steel in part of its transformer products. It also says amorphous steel costs significantly more than GOES. So it is a partial, costly substitute. [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 High-purity MgO annealing separator and insulating coating chemicals (`goes-mgo-coating`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Reactive, low-impurity MgO powder (citric acid activity CAA, hydration and slurry viscosity controlled, low CaO/B/Cl/S, fine particle-size distribution) with additives (Ti, Sb, Sr, B, rare-earth compounds, sulfates/chlorides) applied as an aqueous slurry on decarburised GOES strip before 1,100-1,200 C coil box annealing. It reacts with the SiO2 surface layer to form the forsterite (Mg2SiO4) glass film. A second layer is a phosphate/colloidal-silica tension coating applied after annealing. Patents also describe alumina or mullite separators with 28-50% MgO as an alternative for some grades (high-permeability, film-free grades).
2. **Demand growth to 2030**: Not found directly. Demand is derived from GOES output. Rule of thumb is roughly 10-20 kg of MgO per tonne of steel, which is my own estimate and unverified. (No source found. The search tools returned only patents and a Chinese industry-portal note (non-primary) that China's GOES capacity was about 2.09 Mt in 2022, up 16.1% year on year. Tonnage for MgO is therefore unknown.) [hypothesis] <https://www.chyxx.com/industry/1264540.html>
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: Tateho Chemical Industries Co., Ltd. (TSE:unverified), Konoshima Chemical Co., Ltd. (TSE:unverified), Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) (NYSE:MLM)
4. **Capacity**: unknown (No global capacity found. Only claim found: Shanxi Yinsheng Technology (private) capacity of 15,000 t/yr heading to 20,000 t/yr, with more than 70% of the domestic China market for silicon-steel MgO.) [unknown] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The mill qualifies each MgO lot and supplier on film adhesion, magnetic loss and permeability. Patents show recipe, CAA, particle size and impurity limits tuned to each mill's inhibitor and annealing practice. A new supplier needs coil-scale trials, so qualification is probably many months to years. This is inferred and not sourced.; lead time unknown [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11168376>
7. **Substitutes**: Alumina or mullite-based annealing separators (film-free or surface-smooth GOES): Used for some special grades per patents. Not a drop-in replacement for standard high-permeability glass-film grades. [hypothesis]; Chinese domestic MgO (Shanxi Yinsheng) displacing Japanese imports: Reported to be already happening in China (per a search summary), which suggests the Japanese supplier position is not absolute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Seawater/bittern magnesium hydroxide and calcined magnesite feedstock (raw_material; constrained: unknown; terminal: Natural brine or mineral raw material.); Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals (chemical; constrained: unknown)
10. **Expansion equipment**: High-purity MgO calcining kilns, milling and classification, and slurry-coating lines (equipment; constrained: unknown)

### L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (`rip-core-paper-foil`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: (a) Electrotechnical kraft paper to IEC 60554 / bushing grades, plain for OIP cores and creped (stretchable) for RIP cores, made from softwood sulphate pulp, very low conductivity and ash; (b) synthetic nonwoven (polyester) web for RIS cores (Hitachi Energy EasyDry, 52-550 kV, <=5000 A); (c) aluminium foil inserts for capacitive grading. Form: slit reels wound with foil onto the conductor.
2. **Demand growth to 2030**: unknown (no tonnage found for bushing-grade paper or web) (No primary figure found. Demand follows HV transformer and bushing output (grid and data-center load growth); Ahlstrom and Nordic Paper product pages show 765 kV approval, no volume data.) [unknown]
3. **Makers**: 4 makers: 4 not_checked; listed: Hitachi Energy (bushing maker, in-house RIS core winding) (subsidiary)
4. **Capacity**: unknown for bushing/crepe grades. Nordic Paper total paper output 277 kt (2025), 285 kt (2024), all grades. (Company sustainability data page snippet, total company output only; electrotechnical share not disclosed.) [hypothesis] <https://www.nordic-paper.com/en/sustainability/reporting-and-data/sustainability-data>
5. **Capacity expansions**: Weidmann; Transformerboard plant in China, USD 220M, 38,000 m2; Middletown Ohio plant; Croatia laminated board (opened 19 Sep 2025). These are pressboard/board, not bushing crepe paper.; capex USD 220M (China); announced [hypothesis] <https://transformer-technology.com/weidmann-announces-220m-investment-in-new-transformerboard-facility-in-china-transformer-technology-news/>
6. **Qualification and lead times**: Bushing makers qualify paper grade and lot against partial-discharge, tan delta, moisture and mechanical (creping stretch) specs; ultimately type-tested at the bushing and transformer level. Ahlstrom lists dedicated bushing papers; Nordic Paper cites 5B2-2H1 and 5B2-2M3 grades and 765 kV approval.; lead time unknown; not found [hypothesis] <https://www.ahlstrom.com/products/insulation-paper/insulation-paper-for-bushing/>
7. **Substitutes**: Synthetic polyester nonwoven (RIS) instead of crepe paper: Already commercial (Hitachi Energy EasyDry), but only one major bushing maker confirmed; swaps one specialist web for another [hypothesis]; Resin-impregnated fibreglass (RIF): Proprietary, niche, one vendor [hypothesis]; Aluminium foil: Commodity; no substitute needed [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Polyester nonwoven web for RIS cores (material; constrained: unknown); Low-conductivity softwood sulphate (kraft) pulp (raw_material; constrained: no; terminal: Wood fibre raw material); Aluminium foil for grading layers (material; constrained: no; terminal: Commodity metal foil)
10. **Expansion equipment**: Creping and fine-paper machines for electrotechnical grades (equipment; constrained: unknown)

### L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (`goes-process-licences`)

Claims by class: verified 1, hypothesis 10 | terminal: Know-how/IP and tacit process knowledge cannot be decomposed physically; investable upstream items are MgO separator and laser/line equipment. | priority medium

1. **Product**: Proprietary process recipe and IP for high-permeability (Hi-B), domain-refined GOES: steelmaking chemistry (3% Si, AlN/MnS or Cu-based inhibitors), hot-band normalisation, cold rolling, decarburisation/nitriding, MgO annealing-separator formulation and coating, high-temperature box anneal (secondary recrystallisation, Goss texture), insulating tension-coating, and laser/mechanical/chemical domain refinement. Held as patents plus tacit plant know-how; transferred only via JV, licence or acquisition.
2. **Demand growth to 2030**: Not found as a know-how-specific figure. Indirect: JFE/JSW JV plans GOES capacity in India to rise to 350 kt/yr (Vijayanagar ~100 kt, Nashik ~250 kt) by FY2030; China has >2 Mt/yr of further GOES capacity waiting to start 2026-2030 (SMM, search snippet). Demand for licensable know-how is tied to new-entrant projects. (Web-search snippets only; no primary document opened.) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html>
3. **Makers**: 10 makers: 1 keep, 9 keep_flagged; listed: JFE Holdings (JFE Steel) (TSE:5411), Nippon Steel Corp (TSE:5401), POSCO Holdings (POSCO) (NYSE / KRX:PKX / 005490), JSW Steel (50% of JSW JFE Electrical Steel) (NSE/BSE:JSWSTEEL), Cleveland-Cliffs Inc (NYSE:CLF), Baoshan Iron & Steel (Baosteel) (SSE:600019)
4. **Capacity**: Not a physical capacity; the scarce resource is the number of firms that can run high-permeability domain-refined recipes at scale: Nippon Steel, JFE, POSCO, Baosteel, thyssenkrupp, partly Cleveland-Cliffs. Chinese GOES capacity ~4.5 Mt/yr in 2025, mostly conventional grades. (Search snippets only.) [hypothesis] <https://news.metal.com/newscontent/103781937-smm-silicon-steel-in-depth---capacity-chapter-silicon-steel-landscape-undergoes-dramatic-changes-high-end-surges-low-end>
5. **Capacity expansions**: JSW JFE Electrical Steel (50:50 JSW Steel / JFE Steel); GOES expansion to 350 kt/yr total in India; adds 350 kt/yr combined; capex About 120 bn yen additional; total about 290 bn yen incl. 2024 set-up and 2025 Nashik acquisition (Japanese press); Vijayanagar full production FY2027; Nashik FY2028 to FY2030; announced [hypothesis] <https://machinist.in/2025/08/jsw-steel-and-jfe-steel-to-expand-goes-capacity-in-india-to-350000-tpa/>; Hualing Steel (Valin Group); Stage 1 100 kt/yr high-induction GOES; stage 2 second 100 kt line 1H2027; 300 kt by 2029; adds +200 kt; capex unknown; 2027-2029; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260412093339043132990>; Nippon Steel / US Steel; Reported GOES line at Big River, volume production 2028 or later; adds unknown; capex unknown; 2028+; announced [hypothesis] <https://newswitch.jp/p/47464>
6. **Qualification and lead times**: Know-how cannot be bought with equipment. Furnace/line vendors (Tenova, ordered by JSW JFE) supply lines, but grade capability depends on inhibitor control, MgO/coating chemistry and domain-refinement recipes held by the JV partner. Product then needs transformer-maker qualification (core-loss guarantees, multi-year).; lead time Years: JSW-JFE Vijayanagar announced 2023-24, full production targeted FY2027; Nashik phased FY2028-FY2030. Licence terms not disclosed. [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>
7. **Substitutes**: Amorphous metal cores (Forgent says new US standards require amorphous in part of its transformer line): Real but partial; amorphous steel price is significantly higher than GOES per Forgent 10-K; ribbon supply is narrow. [verified]; Buying finished GOES instead of licensing know-how: Feasible for conventional grades; Chinese entrants develop own know-how (Jiugang trial of high-induction GOES Nov 2026; Hualing 100 kt/yr). [hypothesis]; Independent in-house development (Chinese route): Proven but took decades; Baosteel ~500 kt of China's 620 kt output in 2023 (snippet). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No global shortage evidenced: Chinese GOES prices reported near the bottom in April 2026 despite transformer export boom; thyssenkrupp curtailing output. US is the supply-constrained region. [hypothesis] <https://www.cls.cn/detail/2341238>; Pricing: US exposure: Cleveland-Cliffs Butler is the only US GOES source; trade protection exists (Mexico GOES-containing product export monitoring regime noted in a US 10-K). Pricing power is regional: Europe is oversupplied with Asian imports and thyssenkrupp cut/halted GOES output. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1623925/000155837025000862/am-20241231x10k.htm>
9. **Inputs (suppliers to the makers)**: High-purity, controlled-reactivity MgO annealing separator (chemical; constrained: unknown); Phosphate/colloidal-silica tension insulation coating chemistry (chemical; constrained: unknown); Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control) (process; constrained: no; terminal: Commodity metallurgical inputs; the know-how itself is this node.)
10. **Expansion equipment**: Laser/mechanical domain-refinement equipment (equipment; constrained: unknown)

### L5 Polyester nonwoven web for RIS cores (`rip-synthetic-nonwoven-web`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Wide-roll (up to about 5000 mm per Freudenberg) spunbond polyester (PET) nonwoven, non-hydrophilic, uniform thickness and basis weight, wound with aluminium grading foils into condenser cores and then vacuum-impregnated with epoxy (RIS). Exact grammage and thickness for HV bushings were not found.
2. **Demand growth to 2030**: unknown (no tonnage found); derivative of HV bushing demand, which follows large power transformer volumes. Not quantified here. (No source found on RIS bushing volumes or nonwoven tonnage. RIS is described as a growing alternative to paper-based RIP, but no figure was found.) [unknown]
3. **Makers**: 1 makers: 1 not_checked
4. **Capacity**: unknown (No capacity figure found for bushing-grade nonwoven at any maker. Freudenberg states only a 5000 mm maximum roll width.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Bushing makers qualify the web through dielectric, partial-discharge, moisture and thermal-aging type tests of the finished bushing (IEC/IEEE bushing standards). Specific durations and requirements were not found.; lead time unknown; a hypothesis is multi-year, because the web is a design input to type-tested HV bushings (inference, not sourced) [hypothesis] <https://www.freudenberg-pm.com/en/markets-solutions/transformer-bushing>
7. **Substitutes**: Crepe/kraft paper cores (RIP, OIP): High. This is the incumbent technology, but paper takes up moisture and needs drying. It is not a short-term fix if RIS designs are already qualified. [hypothesis]; Other synthetic substrates (e.g. glass or aramid mat): Low to medium. Not found in use for RIS cores; would need requalification. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Filled epoxy resin and anhydride hardener for vacuum impregnation (chemical; constrained: unknown); Polyester (PET) polymer chip (raw_material; constrained: no; terminal: Commodity polymer feedstock)
10. **Expansion equipment**: Spunbond nonwoven production lines (wide-width) (equipment; constrained: unknown)

### L6 High-purity, controlled-reactivity MgO annealing separator (`mgo-annealing-separator`)

Claims by class: hypothesis 6 | priority medium

1. **Product**: Fine silicon-steel-grade MgO powder (from calcined Mg(OH)2 or seawater/brine magnesia) applied as a water slurry to decarburized GOES strip before the coil box anneal. Key specs: high purity (low CaO, B, Cl, S, Fe), controlled citric-acid activity (reactivity) and hydration/ignition-loss behaviour, tight particle size and surface area, with additives (TiO2, Sr/Sb/B/S compounds) tuned per customer to form the forsterite glass film, retain inhibitors and set coating tension. Patent listings (search results, not opened) include US 11,097,955 and US 11,001,907 'Magnesium oxide for annealing separators, and grain-oriented magnetic steel sheet' and US 11,773,462 / 11,168,376 on separator compositions.
2. **Demand growth to 2030**: Unknown in tonnes. Demand is derived from GOES output. Announced GOES additions: JFE/JSW India JVs to 350 kt/yr combined (about JPY 120 bn); Nippon Steel Hirohata about +40% capacity (2020 plan, cumulative about JPY 104 bn). Third-party report: 2026 global high-purity MgO market $776 m (all end uses). (No source states annealing-separator tonnage or kg of MgO per tonne of GOES; none computed. Growth is inferred only from GOES expansions reported in search snippets.) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html>
3. **Makers**: 5 makers: 1 keep_flagged, 4 not_checked; listed: Tateho Chemical Industries Co., Ltd. (Tokyo (unverified):unverified), ICL Group Ltd. (NYSE/TASE:ICL), Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) (MLM)
4. **Capacity**: Global total unknown. Shanxi Yinsheng (private, China): 13 rotary-kiln lines, CNY 440 m cumulative investment, about 15 kt/yr running, target 20 kt/yr, claims over 70% of China's domestic share (company-promoted, unverified). (Single Chinese press report (Science and Technology Daily, 2025-05-20) and a ThePaper corporate feature; no Japanese or other maker capacity found.) [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
5. **Capacity expansions**: Shanxi Yinsheng Technology (private); Scale-up from about 15 kt/yr toward 20 kt/yr silicon-steel MgO; adds about 5 kt/yr (target minus current); unknown [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
6. **Qualification and lead times**: Not found in primary sources. Inferred: separator chemistry is co-developed with each steelmaker (patents by JFE, Nippon Steel, POSCO, Baosteel are formulation-specific), so a new MgO source needs lot-by-lot reactivity and film-quality trials on production coils and likely 1-3 years of qualification. This is inference only.; lead time Unknown [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
7. **Substitutes**: In-house MgO production or tolling by steelmakers (JFE and others hold separator patents): Possible for large integrated steelmakers; limited for others. [hypothesis]; Alumina-based or MgO-free separators (for example Al2O3 coating, no forsterite film, used for some high-grade GOES): Niche; reduces but does not remove demand. Mullite/Al(OH)3 blends still contain MgO (patent snippet). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) (raw_material; constrained: unknown; terminal: Mineral or seawater-derived feedstock); Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) (chemical; constrained: unknown)
10. **Expansion equipment**: Rotary kilns, calciners, jet mills and classifiers for fine MgO (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power) `L0` (not researched)
  - L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power) `L0` (not researched) (seen above)
  - L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) `busway-ups-pdu` (not researched)
    - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (not researched)
  - L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) `lpt` (not researched)
    - L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials `hv-bushings` (researched)
      - L3 Aluminium and copper conductor tubes and flanges `alu-conductor-tubes` (not researched; terminal: Commodity metal and generic machining.; constrained: no)
      - L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation `ri-paper-resin-cores` (researched; constrained: unknown)
        - L4 Bushing-grade epoxy resin, hardener and filler casting systems `bushing-epoxy-system` (not researched; constrained: no)
        - L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves `vacuum-impregnation-curing-equipment` (not researched; constrained: unknown)
        - L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores `rip-core-paper-foil` (researched; constrained: unknown)
          - L5 Aluminium foil for grading layers `aluminium-grading-foil` (not researched; terminal: Commodity metal foil; constrained: no)
          - L5 Creping and fine-paper machines for electrotechnical grades `crepe-paper-machines` (not researched; constrained: unknown)
          - L5 Low-conductivity softwood sulphate (kraft) pulp `softwood-kraft-pulp` (not researched; terminal: Wood fibre raw material; constrained: no)
          - L5 Polyester nonwoven web for RIS cores `rip-synthetic-nonwoven-web` (researched; constrained: unknown)
            - L6 Filled epoxy resin and anhydride hardener for vacuum impregnation `epoxy-ris-resin` (not researched; constrained: unknown)
            - L6 Polyester (PET) polymer chip `pet-chip` (not researched; terminal: Commodity polymer feedstock; constrained: no)
            - L6 Spunbond nonwoven production lines (wide-width) `pet-spunbond-lines` (not researched; constrained: unknown; not followed: depth limit)
      - L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings `ceramic-porcelain` (not researched)
      - L3 Porcelain and silicone-composite housings for bushings `bushing-housings` (not researched; constrained: unknown)
      - L3 UHV impulse/dielectric test and impregnation-curing equipment `bushing-test-labs` (not researched; constrained: unknown)
    - L2 Laminated transformer cores (cut, stacked, step-lap) `core` (not researched)
      - L3 Amorphous metal ribbon (iron-based, e.g. Metglas) `amorphous` (not researched)
      - L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades `goes` (researched)
        - L4 Ferrosilicon, pig iron/scrap, electricity `goes-ferrosilicon-power` (not researched; terminal: no reason given; constrained: no)
        - L4 High-purity MgO annealing separator and insulating coating chemicals `goes-mgo-coating` (researched; constrained: unknown)
          - L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines `goes-mgo-kilns` (not researched; constrained: unknown)
          - L5 Seawater/bittern magnesium hydroxide and calcined magnesite feedstock `goes-mgo-feedstock` (not researched; terminal: Natural brine or mineral raw material.; constrained: unknown)
          - L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals `goes-mgo-additives` (not researched; constrained: unknown)
        - L4 High-temperature box annealing, decarburization and coating line furnaces for GOES `goes-annealing-furnaces` (researched; constrained: unknown)
          - L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) `goes-process-licences` (researched; terminal: Know-how/IP and tacit process knowledge cannot be decomposed physically; investable upstream items are MgO separator and laser/line equipment.; constrained: yes)
            - L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control) `goes-steelmaking-inhibitors` (not researched; terminal: Commodity metallurgical inputs; the know-how itself is this node.; constrained: no)
            - L6 High-purity, controlled-reactivity MgO annealing separator `mgo-annealing-separator` (researched; constrained: unknown)
              - L7 Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) `seawater-magnesium-hydroxide` (not researched; terminal: Mineral or seawater-derived feedstock; constrained: unknown)
              - L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO `mgo-calcining-kilns` (not researched; constrained: unknown; not followed: depth limit)
              - L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) `separator-additives` (not researched; constrained: unknown)
            - L6 Laser/mechanical domain-refinement equipment `goes-domain-refinement-lasers` (not researched; constrained: unknown; not followed: breadth limit)
            - L6 Phosphate/colloidal-silica tension insulation coating chemistry `goes-insulation-coating` (not researched; constrained: unknown)
          - L5 Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing `hydrogen-atmosphere-and-refractories` (not researched; constrained: unknown)
          - L5 Turnkey continuous decarburizing/coating lines `turnkey-line-vendors` (not researched; constrained: unknown)
        - L4 Laser domain-refinement (scribing) systems for Hi-B GOES `goes-laser-scribing` (researched; constrained: unknown)
          - L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics `high-power-fiber-laser` (not researched; constrained: unknown)
        - L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands `goes-inhibitor-slabs` (not researched; constrained: no)
        - L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel `goes-cold-rolling-mills` (not researched; constrained: unknown)
      - L4 Core cutting and stacking lines and slitting/annealing lines `core-lines` (not researched)
    - L2 On-load tap changers and de-energized tap changers for power transformers `oltc` (researched)
      - L2 Vacuum interrupters and vacuum circuit breaker poles `vac-interrupter` (researched)
        - L3 CuCr (copper-chromium) contact material and contact discs `cucr-contact` (researched; constrained: unknown)
          - L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr `cr-powder` (not researched; constrained: unknown; not followed: agent cap for this run)
          - L4 Oxygen-free copper powder/billet `cu-powder-ofhc` (not researched; terminal: Commodity metal covered by copper-bar node; constrained: no)
          - L4 Precision machining and contact-disc finishing `cucr-machining` (not researched; terminal: Generic machining; constrained: no)
          - L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces `cucr-sintering-furnaces` (not researched; constrained: unknown)
        - L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings `ceramic-porcelain` (not researched) (seen above)
        - L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) `metallized-alumina-envelope` (researched; constrained: unknown)
          - L4 High-purity alumina powder (95% Al2O3 body grade) `high-purity-alumina-powder` (not researched; constrained: unknown; not followed: breadth limit)
          - L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding `ceramic-forming-sintering-equipment` (not researched; constrained: unknown)
          - L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals `mo-mn-metallization-paste` (not researched; constrained: unknown)
          - L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces `vacuum-brazing-furnaces` (not researched; constrained: unknown; not followed: agent cap for this run)
        - L3 OFHC copper, stainless sheet and shield stock `ofhc-copper` (not researched; terminal: Commodity metal; constrained: no)
        - L3 Stainless steel welded or hydroformed metal bellows `vi-bellows` (not researched; constrained: unknown)
        - L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems `vi-brazing-furnace` (not researched; constrained: unknown)
      - L3 Copper-chromium contact material and ceramic envelopes for interrupters `cu-cr-contact` (not researched; constrained: unknown)
      - L3 Endurance, dielectric and mechanical test rigs for OLTCs `oltc-test-equipment` (not researched; constrained: unknown)
      - L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) `oltc-precision-machining` (not researched; constrained: unknown)
    - L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) `tank-cooling` (not researched)
    - L2 Transformer board, pressboard and insulation paper (cellulose) `insulation-board` (not researched)
    - L2 Transformer monitoring, DGA sensors, protection relays `gas-monitoring` (not researched)
    - L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) `winding-wire` (not researched)
      - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (not researched) (seen above)
    - L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters `insulating-fluid` (not researched)
    - L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) `coil-winding-vpd` (not researched)
  - L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms `mv-switchgear` (not researched)
    - L2 Vacuum interrupters and vacuum circuit breaker poles `vac-interrupter` (researched) (seen above)
    - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (not researched) (seen above)
    - L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) `sf6-free` (not researched)
  - L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) `dist-xfmr` (not researched)
    - L2 Laminated transformer cores (cut, stacked, step-lap) `core` (not researched) (seen above)
    - L2 On-load tap changers and de-energized tap changers for power transformers `oltc` (researched) (seen above)
    - L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) `tank-cooling` (not researched) (seen above)
    - L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) `winding-wire` (not researched) (seen above)
    - L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters `insulating-fluid` (not researched) (seen above)
- L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) `busway-ups-pdu` (not researched) (seen above)
- L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) `lpt` (not researched) (seen above)
- L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms `mv-switchgear` (not researched) (seen above)
- L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) `dist-xfmr` (not researched) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. (new to the engine) | NYSE:CLF | unknown (-) | moderate | goes, goes-process-licences | It is reported as the only US source of GOES (Butler works; the sole-source claim still needs a primary 10-K properties page). Its 10-Q dated 2026-10-20 defines 'GOES' in its glossary, which is verified text. The product could matter at the margin for pricing and tariff protection: US distribution t | GOES tonnage and revenue.; Butler capacity and the status of the DOE-funded expansion.; Whether this is material to earnings.; Market cap. |
| Shanghai Huaming Power Equipment (华明装备) (new to the engine) | SZSE:002270 | unknown (-) | moderate | oltc | Tap changers are its core business, with a reported global share of about 17.9% in 2024 and a gross margin on tap changers of 59.6% in 2025 (broker report). Both are hypothesis-class. OLTC is a concentrated niche: the top 3 hold about 82.5% of revenue per a prospectus-derived figure, and MR (private | Tap-changer share of revenue and profit.; Real global share, which is a broker figure.; Capacity and utilisation.; Export growth, and any US/EU qualification.; Market cap (stock re-rated in 2026, so a |
| Aperam S.A. (new to the engine) | Euronext Amsterdam:APAM | unknown (-) | weak | goes, goes-process-licences | The verifier names it the best candidate for upgrade, with small GOES capacity (about 60 kt, Timoteo, Brazil). The 2.5 Mt figure includes stainless. GOES would move earnings only if Western pricing recovers; EU makers currently lack pricing power because of Asian imports and the EU safeguard probe. | GOES revenue share.; The EU safeguard decision date and duty level.; Plants page confirmation of capacity.; Market cap. |
| CG Power and Industrial Solutions (new to the engine) | NSE/BSE:CGPOWER | unknown (-) | weak | hv-bushings, ri-paper-resin-cores | A search snippet (energetica-india.net, 2026-11-10, not opened) says CG approved [withheld] crore capex including OIP bushing capacity, and the company claims about a 650% RIP capacity increase over 12 months (no base figure, so unusable as a capacity number). CG is a diversified electrical group, s | NSE/BSE filing for the capex.; Bushing revenue.; Whether this is captive-only. |
| Carborundum Universal Ltd (CUMI) (new to the engine) | NSE (also BSE 513375):CARBORUNIV | unknown (2026-07-31) | weak | metallized-alumina-envelope | It claims a world number-two merchant position in metallized ceramics (self-description, not verified). Vacuum interrupter envelopes (95% Al2O3, Mo-Mn metallization) could grow with vacuum and SF6-free switchgear and vacuum OLTCs. The product line was not confirmed by any readable result, and cerami | Whether it supplies interrupter envelopes.; Ceramics segment revenue split.; Market cap. |
| Konoshima Chemical Co., Ltd. (dropped by a verifier) (new to the engine) | TSE (Standard):4026 | unknown (-) | weak | goes-mgo-coating, mgo-annealing-separator | A small-cap Japanese magnesia and ceramics chemical maker. Listing 4026 is corroborated by the company outline and two web results. The link to GOES annealing separator MgO is NOT confirmed. The verifier kept it flagged on the GOES coating node and dropped it on the separator node. I include it only | Whether it makes silicon-steel-grade MgO at all.; Market cap.; Customers. |
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) (new to the engine) | SSE:600379 | unknown (-) | weak | vac-interrupter, metallized-alumina-envelope, cucr-contact | It is a vertically integrated vacuum-interrupter maker, with metallized ceramics as an emerging line above 10% of 2025 revenue and claimed in-house CuCr. Reported 2025 revenue is about RMB 1.26bn (search summary), more than 1.53m interrupters were sold, and overseas revenue is about 12%. Earnings co | Whether it makes OLTC-grade interrupters (about 400 A, 1,500 V step, 600k operations).; Ceramic envelope revenue.; In-house CuCr.; The current market cap.; Revenue and margin trend. |
| Shaanxi Sirui Advanced Materials (斯瑞新材) (new to the engine) | SSE STAR:688102 | unknown (-) | weak | cucr-contact | It claims about 60% of China's and about 50% of global CuCr contact supply (Nov 2024 broker report, hypothesis). That would make it the largest single supplier of the contact material used in vacuum interrupters and OLTC interrupters. Reported 2025 revenue is [withheld] ([withheld]) and net profit [ | Electrical-contact segment revenue and margin.; Whether the share claim holds.; Customer concentration (Chinese interrupter makers).; Cr powder supply (unexplored branch).; Market cap. |
| Standex International Corp (Grid Technologies) (new to the engine) | NYSE:SXI | unknown (-) | weak | hv-bushings | The FY2026 10-K says: 'Our grid technologies products include instrument transformers, current sensors and bushings.' It is a primary source read by me and by the verifier. The line has no voltage class, no type (OIP/RIP/resin-paper) and no volume. It is likely small low- and medium-voltage bushings | Bushing voltage class and revenue.; Grid Technologies segment size and growth.; Whether any exposure to HV transformer demand exists. |
| Yash Highvoltage Ltd (new to the engine) | BSE:544310 | unknown (2026-11-20) | weak | hv-bushings, ri-paper-resin-cores | Bushings are its main business (aggregator description: high-voltage and high-current transformer bushings). It plans about 6,000 more RIP/RIS bushings per year (trade press, management_projection, unverified). Earnings would rise if Indian and export transformer makers need non-GE/non-Hitachi bushi | Voltage classes actually made (RIP or OIP; 245 kV or higher).; Capacity and order book.; Customers.; Whether the cap has already re-rated.; The 2025 listing prospectus. |

### Private makers to watch

- Maschinenfabrik Reinhausen (MR) (Family-owned, Germany (Scherer or Scheubeck family; the research gave two names, unverified)): Global OLTC leader (broker figure 50.2% share in 2024). Reports its largest investment programme in history and cuts delivery times; claims 10-16 week OLTC delivery (company marketing).
- Trench Group (incl. HSP US) (Private equity owned (owner not verified)): One of the few qualified makers at 420-800 kV. It plans EUR 400M of capacity by 2030, and its first 765 kV deliveries from Charlotte are not before early 2028.
- Hitachi Energy (Hitachi Ltd (TSE:6501)): A subsidiary, not separately listed. Capex of about $106M in Tennessee (initial $97M per state release) with a mid-2027 target is management projection.
- Shanxi Yinsheng Technology (Private, China): Silicon-steel MgO separator maker. Claims over 70% of China's domestic share and about 15 kt/yr running (company-promoted, unverified).
- Tateho Chemical Industries (Unresolved: listing not found, may be unlisted): Candidate Japanese MgO separator maker; verifier could not find a securities code.
- Fives, Tenova, John Cockerill, SMS group (Private groups): GOES furnace and processing-line suppliers (about 4-6 vendors with recent GOES line orders), but no furnace-specific lead-time evidence.
- Freudenberg Performance Materials, Ahlstrom, Weidmann, Pfiffner (Freudenberg SE (family); others private): Suppliers of RIS nonwoven web and electrotechnical papers for bushing cores; no constraint evidence.
- Plansee, Doduco (Private): CuCr contact material suppliers, a competitor to Sirui.
- Nordic Paper Holding AB (Coniferous Bidco (delisted after 2025-09-23)): Bushing-grade paper maker, now private. Not investable as a listed name.

### Rejected

- Worthington Steel (WS): Verifier: refuted. It is a buyer and processor of electrical steel, not a GOES maker.
- Forgent Power Solutions (FPS): Verifier: refuted as a maker. It is a transformer maker that consumes GOES. Its 10-K (FY2026-06-30) says new efficiency standards will require amorphous steel in a portion of its products instead of GOES, and amorphous steel costs significantly more. It is a customer and a possible downstream node, not a discovery candidate here.
- Huntsman Corp (HUN): Verified as an epoxy and insulating-resin supplier, but the 10-K does not name RIP or OIP and Advanced Materials is a small part of a large chemical group, so there is no material earnings exposure.
- Park-Ohio Holdings (Ajax Tocco/Magnethermic): Not new to the engine, and induction heating furnace link to GOES is low confidence. SEC full-text search for induction heating returned nothing useful. No constraint evidence.
- Nippon Steel, JFE Holdings, POSCO Holdings, Baosteel: Large caps. GOES is plausibly material for none of them in earnings terms. Product unverified for Nippon Steel (the US Steel 10-K shows Big River with a non-grain-oriented line, not GOES). JFE/JSW JV figures (JPY 120bn, 350 kt) are trade press only. POSCO's 20-F lists the POSCO-Poggenamp electrical steel JV (verified) but shows no GOES volume.
- JSW Steel: GOES via a JV with JFE is not yet material and its status is unverified.
- thyssenkrupp AG: GOES output is being cut because of Asian imports, the sale of the steel unit was called off in May 2026, and the electrical steel unit is immaterial to a large conglomerate.
- Ansteel / TISCO, Jiugang, Shougang Co., Hunan Valin: Ansteel/TISCO dropped by the verifier (two firms merged into one node, aggregator evidence only). Jiugang is R&D-stage. Shougang's GOES may sit in an unlisted group unit. Valin needs an exchange announcement. No primary evidence for any.
- Stalprodukt S.A.: No evidence that it makes rather than processes GOES; ticker not re-verified.
- Siemens Energy, GE Vernova, Hitachi Energy (Hitachi Ltd), Eaton, Siemens AG, ABB, Mitsubishi Electric, Kyocera, Meidensha: Either buyers/OEMs (Siemens Energy, GE Vernova) or mega-caps with negligible exposure to a single component line. Hitachi Energy bushing capex ([withheld] total, [withheld] initial per the Tennessee state release) is a management projection with mid-2027 timing. Meidensha rose about [withheld] from July to October 2026, and its interrupter scale is unknown.
- Hubbell (HUBB): The only verified item is a distribution-class utility bushing in a list. It is not an HV condenser bushing and has no link to the core node.
- Hyosung Heavy Industries, Henan Pinggao Electric, Sieyuan Electric: Likely users or buyers of tap changers, interrupters and bushings rather than makers. The evidence is vendor lists and syndicated press releases.
- Chengdu Xuguang Electronics (600353): Mixed company whose market value is driven by aluminum nitride ceramics and AI-chip packaging themes. Interrupters are a minor line, and the verifier dropped it from the CuCr and envelope nodes.
- Ube Material Industries, Maruwa, Jiangyin Electrical Alloy, ABB in-house CuCr: No evidence of the products; verifier dropped. Tateho Chemical has an unresolved listing and may be unlisted, so it is out of scope until verified.
- Modison Ltd: Marketplace listing only; CuCr volume unverified; ticker not checked.
- Andritz, Danieli, Chugai Ro, Primetals/MHI: Annealing-furnace equipment makers are large, diversified, and show no furnace-specific shortage or lead-time evidence.

### Chain findings

- The clearest hard constraint is at the transformer level, not the materials level. A Presidential proclamation quoted in the US Steel 10-K says transformers are in short supply, and steel derivative tariffs were extended to certain transformers. Wood Mackenzie lead times (128 weeks for power transformers, 144 weeks for GSUs) are hypothesis.
- GOES is regionally tight, not globally tight. The US is the supply-constrained region (Cleveland-Cliffs Butler is the only US source; expansion finishes early 2028, DOE schedule 2029). China has surplus low-end capacity (prices near the bottom in April 2026, more than 2 Mt more awaiting commissioning 2026-2030), and thyssenkrupp cut GOES output in Europe because of Asian imports. Premium domain-refined Hi-B is held by about 4-6 firms (Nippon Steel, JFE, POSCO, Baosteel, thyssenkrupp, partly Cliffs), which is not verified.
- The strongest-sounding bottleneck evidence is for HV bushings ([withheld] kV delivery more than [withheld] months at GE Vernova India; two-year leadtimes in a Trench interview), but it is all hypothesis and the leading makers (Hitachi Energy, Trench, MR) are private or buried inside mega-caps. Listed pure-ish exposure is scarce (Yash Highvoltage, CG Power).
- OLTC is the most concentrated node (top 3 about 82.5% of revenue, a broker-derived figure), and the one listed non-captive maker found is Huaming. MR is family-owned. OLTC lead times conflict (10-16 weeks marketed by MR versus 65-90 weeks for vacuum OLTCs per a single estimate), so the bottleneck is unproven.
- Upstream materials nodes (CuCr, ceramic envelopes, MgO separator, nonwoven web, crepe paper) show no shortage, allocation or price-increase evidence. Baoguang's own report cites price pressure in vacuum switches. These nodes are plausible suppliers rather than demonstrated bottlenecks. Do not treat them as constraints without new evidence.
- SEC full-text search found no US filer mentioning tap changers, and the only bushing maker among US filers is Standex (a single sentence). The constrained supply base is therefore mostly non-US, unlisted or inside mega-caps, and discovery would need exchange filings in China, Japan and India. I did not have access to them: no web searches were used and no non-SEC filing was read, so the Asian candidates rest on the upstream agents' search snippets.
- Unchecked: no WebSearch was used by me. Market caps are all null (no source stating market capitalization with a date was read); Yash Highvoltage's aggregator figure is excluded.

## Dropped by verifiers (14)

- Ansteel (Angang Steel) and Taiyuan Iron & Steel (TISCO) (goes): Two distinct companies merged into one node; the only evidence is an aggregator listing, so defaulting to drop/unverified. Revisit if a filing is found.
- Worthington Steel, Inc. (goes): Not a GOES maker; buyer/processor. Drop from the maker list (could be a downstream node).
- Forgent Power Solutions, Inc. (goes): Consumer of GOES, not a maker. Drop from maker list.
- Ube Material Industries, Ltd. (goes-mgo-coating): Only evidence is an unverified-assignee patent and training knowledge: default to drop.
- Konoshima Chemical Co., Ltd. (mgo-annealing-separator): Contradictory to goes-mgo-coating verdict of keep_flagged: both rest on the same no-evidence basis; default drop here, but could be upgraded in the other node if a primary source on separator supply a
- Ube Material Industries, Ltd. (mgo-annealing-separator): No evidence; drop.
- Siemens Energy (hv-bushings): No evidence at all that it makes bushings. As a transformer OEM it is a buyer, so drop from the maker list; keep only as a customer.
- GE Vernova (hv-bushings): The entry itself says GEV is a buyer of HV bushings, so it is a customer, not a maker, on the hv-bushings node. The Sesto San Giovanni claim on the other node is separate (see below). The product is r
- Henan Pinggao Electric (vac-interrupter): Only evidence is a market-report vendor list; Pinggao is an HV switchgear maker and likely a consumer of interrupters.
- Xuguang Electronics (旭光电子) (cucr-contact): No evidence it makes CuCr contacts; dropped from this node (kept under vac-interrupter). Project size figures differ between sources (RMB 355m phase 1 vs RMB 559m total in 2026 press).
- Jiangyin Electrical Alloy (江阴电工合金) (cucr-contact): No CuCr evidence and no ticker; filing was not opened.
- Chengdu Xuguang Electronics (旭光电子) (metallized-alumina-envelope): Do not infer interrupter envelopes from its AlN/HTCC ceramics. Dropped from this node; kept under vac-interrupter as flagged.
- ABB (in-house) (cucr-contact): In-house contacts are an inference; no CuCr statement; large cap with one immaterial line.
- Maruwa Co (5344) (metallized-alumina-envelope): No evidence of interrupter envelopes; evidence URL belongs to a different company.

