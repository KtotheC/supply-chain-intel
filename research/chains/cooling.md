# AI data center cooling: chillers, coolant distribution units, liquid cooling loops and heat rejection, and the components they are built from

Chain file `sectors/datacenter/chains/cooling.json`, updated 2026-12-04. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| AAON order backlog (company-stated, Nov 10 2026 investor presentation); AAON also states 4x increase in data center manufacturing capacity since 2024 | $1.9B backlog; 4x data center capacity | Q3 2026 / as of presentation date | https://www.sec.gov/Archives/edgar/data/824142/000162828026074089/irpresentationnovember20.htm (8-K EX-99.1, filed 2026-11-16; presentation dated 2026-11-10) |
| Modine Data Centers now a separate reportable segment (effective April 1 2026); sells chillers, dry coolers, CRAH/CRAC, fan walls, rear-door heat exchangers, CDUs, immersion; March 2026 long-term capacity agreement with a strategic data center customer | segment sales figure not retrieved | FQ2 FY2027 (quarter ended 2026-09-30) | https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm (10-Q filed 2026-11-04) |
| Vertiv backlog at end of FY2025; Q4 2025 book-to-bill 2.9x; Q3 2026 organic orders >100% YoY and net sales +61% YoY; Vertiv no longer discloses orders | ~$15B backlog (FY2025); orders >2x YoY (Q3 2026) | FY2025 and Q3 2026 | https://www.nasdaq.com/articles/vertivs-15-billion-backlog-loudest-ai-signal-2026 ; https://247wallst.com/cards/vertiv-q3-2026-earnings-vrt-01m60zybj74azc2wscfpvp2ym4 (search snippets, secondary) |
| LU-VE order book at March 2026 (+43% vs Mar 2025); Q1 2026 product sales EUR151M (+13.1%) | EUR300.9M order book | Q1 2026 | https://lu-ve.com/news/q1-2026-results-approved/ (search snippet only, page not opened) |
| LU-VE multi-year framework agreement with an unnamed global hyperscaler, potential value over EUR100M over first two years, subject to orders; LU-VE Nordics SEK81.6M (~EUR7.45M) data center contract for adiabatic dry coolers (Dec 2025); Texas plant expansion adding ~200 workers over 18-24 months | >EUR100M potential (2 years) | Dec 2025 to 2028 | https://lu-ve.com/news/lu-ve-nordics-accelerates-in-data-center-cooling-new-strategic-contract-in-sweden-worth-e7-5-million/ ; https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/ (snippets) |
| Chiller lead times in late 2026: air-cooled screw and magnetic-bearing data center frames 24-40 weeks; air-cooled centrifugal 36-52 weeks; water-cooled centrifugal 30-56+ weeks | 24-56+ weeks | late 2026 | https://terrapincg.com/news/data-center-chiller-cost-lead-times-2026 (contractor article, search snippet) |
| Liquid cooling/CDU tightness: a CDU assembly line in Qingdao reportedly booked through end of December; competitor CDU lead times reportedly one year; Chinese national standard GB/T 48023-2026 for cold-plate liquid cooling effective Feb 2027 | booked to Dec 2026; ~1 year (reported) | 2026 | https://finance.ifeng.com/c/8xsnIxp7PfM ; https://www.fierce-network.com/cloud/ai-boom-heats-demand-data-center-cooling-tech (snippets) |
| New data center capacity under construction in US (cited in Tecogen 10-K as of end 2024) | 6,350 MW | end 2024 | https://www.sec.gov/Archives/edgar/data/1537435/000153743526000013/tgen-20251231.htm (10-K filed 2026-03-19) |
| Rack density target for AI liquid-cooled modules (AIB Data Centers 8-K: 150 kW/rack liquid cooling, 9-10 month modular delivery) | 150 kW/rack | 2026 | https://www.sec.gov/Archives/edgar/data/2070542/000121390026098580/ea030497101ex99-1.htm (8-K 2026-09-10) |

## Tree

- **L1 CRAH units, CRAC units, air handlers and fan walls** `crah-fanwalls` (medium, 0 makers)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 0 makers)
    - **L3 Copper tube, copper plate and refrigeration-grade copper** `copper-tube` (medium, 0 makers)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (medium, 0 makers)
    - **L3 Sintered NdFeB permanent magnets and rare earths** `ndfeb-magnets` (high, 11 makers)
      - **L4 Dysprosium and terbium oxides/metal (heavy rare earths)** `heavy-rare-earths-dy-tb` (high, 4 makers)
        - **L5 Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces** `ree-metallization-reduction` (high, 0 makers)
        - **L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** `heavy-ree-feedstock-ionic-clay-monazite` (medium, 0 makers)
        - **L5 Magnet swarf and end-of-life magnet scrap** `magnet-swarf-recycling-feed` (medium, 0 makers)
        - **L5 Solvent-extraction separation circuits and extractants for heavy REE** `ree-solvent-extraction-separation` (medium, 0 makers)
      - **L4 NdPr metal and strip-cast alloy** `ndpr-metal-alloy` (high, 0 makers)
      - **L4 Rotor retention sleeves and magnet coatings** `rotor-sleeve` (medium, 0 makers)
      - **L4 Samarium and cobalt for SmCo** `samarium-cobalt` (medium, 0 makers)
      - **L4 Strip casters, jet mills, vacuum sintering furnaces** `magnet-furnaces-strip-caster` (high, 0 makers)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers)
    - **L3 Aluminium brazing sheet, fin stock and header material** `brazing-sheet-fin` (medium, 7 makers)
      - **L4 Cladding hot-roll bonding and thin-gauge cold rolling mills** `cladding-rolling-mills` (medium, 0 makers)
      - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers)
        - **L5 CAB furnace muffle, mesh belt and nitrogen supply** `cab-furnace-components` (medium, 0 makers)
        - **L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs** `nocolok-flux-fluoroaluminate` (low, 3 makers)
          - **L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid** `acid-grade-fluorspar-hf` (medium, 0 makers)
          - **L6 Fluoride-resistant reactors, filtration and drying/milling lines** `fluoride-reactors-dryers` (medium, 0 makers)
          - **L6 Potassium hydroxide or potassium fluoride and aluminium hydroxide** `potassium-hydroxide-fluoride` (medium, 0 makers)
      - **L4 Primary aluminium, Al-Si cladding alloy and rolling slab** `aluminium-ingot-rolling-slab` (medium, 0 makers)
    - **L3 Aluminium multi-port extruded (MPE) flat tube** `multiport-tube` (medium, 5 makers)
      - **L4 H13 hot-work tool steel and die nitriding** `extrusion-die-steel` (medium, 0 makers)
      - **L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet** `mpe-billet-3003` (medium, 0 makers)
      - **L4 Multi-port (porthole) extrusion presses and precision dies** `mpe-extrusion-presses-dies` (medium, 5 makers)
        - **L5 Horizontal extrusion presses (10-30 MN class, multi-strand)** `mpe-extrusion-presses` (medium, 0 makers)
        - **L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding)** `mpe-precision-dies` (low, 5 makers)
          - **L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks** `h13-esr-die-steel` (medium, 0 makers)
          - **L6 Vacuum heat treatment and gas/plasma nitriding services** `nitriding-heat-treat` (medium, 0 makers)
        - **L5 Precision wire EDM machines for die cutting** `wire-edm-machines` (medium, 0 makers)
        - **L5 Premium H13 hot-work tool steel for extrusion dies** `h13-die-steel` (medium, 0 makers)
      - **L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube** `zinc-arc-spray` (medium, 0 makers)
    - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers) (seen above)
    - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 0 makers)
- **L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row)** `cdu` (high, 0 makers)
  - **L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed)** `bphe` (medium, 0 makers)
    - **L3 Copper tube, copper plate and refrigeration-grade copper** `copper-tube` (medium, 0 makers) (seen above)
    - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers) (seen above)
  - **L2 Circulation pumps (centrifugal and canned-motor)** `pumps` (medium, 0 makers)
  - **L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type)** `quick-disconnects` (high, 0 makers)
    - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 0 makers) (seen above)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Valves, sensors and electronic expansion valves** `valves-controls` (low, 0 makers)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 0 makers)
- **L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll)** `chillers` (high, 0 makers)
  - **L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed)** `bphe` (medium, 0 makers) (seen above)
  - **L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll)** `chiller-compressors` (high, 7 makers)
    - **L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors** `mag-bearing-motors` (high, 6 makers)
      - **L3 High-speed rotor balancing, automatic winding and motor test equipment** `rotor-balancing-winding-equipment` (medium, 0 makers)
      - **L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers** `power-semis-sic-igbt` (medium, 0 makers)
      - **L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings** `rotor-sleeve-sensors` (medium, 0 makers)
      - **L3 Sintered NdFeB permanent magnets and rare earths** `ndfeb-magnets` (high, 11 makers) (seen above)
      - **L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors** `thin-gauge-electrical-steel` (low, 10 makers)
        - **L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills)** `cold-rolling-mills-thin-strip` (medium, 0 makers)
        - **L4 High-purity iron, ferrosilicon, boron, niobium inputs** `high-silicon-feedstock-pig-iron` (medium, 0 makers)
        - **L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon** `rapid-solidification-ribbon-casting` (medium, 0 makers)
        - **L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing)** `lamination-stamping-bonding-tooling` (medium, 0 makers)
    - **L3 High-speed impeller machining and rotor balancing equipment** `precision-machining-balancing` (medium, 0 makers)
    - **L3 Sintered NdFeB permanent magnets and rare earths** `ndfeb-magnets` (high, 11 makers) (seen above)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 0 makers) (seen above)
  - **L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric)** `refrigerants` (medium, 0 makers)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Valves, sensors and electronic expansion valves** `valves-controls` (low, 0 makers) (seen above)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 0 makers) (seen above)
- **L1 Direct-to-chip cold plates and loop manifolds** `cold-plates` (medium, 0 makers)
  - **L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type)** `quick-disconnects` (high, 0 makers) (seen above)
  - **L3 Copper tube, copper plate and refrigeration-grade copper** `copper-tube` (medium, 0 makers) (seen above)
  - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 0 makers) (seen above)
- **L1 Dry coolers and adiabatic coolers (heat rejection)** `dry-coolers` (high, 0 makers)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 0 makers) (seen above)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (medium, 0 makers) (seen above)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 0 makers) (seen above)
- **L1 Immersion cooling tanks and dielectric fluids** `immersion` (low, 0 makers)
- **L1 Rear-door heat exchangers** `rdhx` (low, 0 makers)

## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Johnson Controls (YORK) | NYSE:JCI | unknown (-) | chiller-compressors | keep | YORK YZ and YMC2 active-magnetic-bearing centrifugal chillers, in-house compressors | https://www.york.com/insights/2023/not-all-magnetic-bearings-are-created-equal |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | ndfeb-magnets | keep | Sintered NdFeB magnets, 600 tpa Stillwater OK; owns Less Common Metals (UK) and Serra Verde Pela Ema mine (Sept 2026) | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| Hanbell Precise Machinery | TWSE:8478 | unknown (-) | chiller-compressors | keep_flagged | Screw compressors (RE-MI VFD) and RTM VFD oil-free magnetic-bearing centrifugal compressors for chillers; plants in Shan | https://ejarn.com/detail.php?id=81395 |
| Trane Technologies | NYSE:TT | unknown (-) | chiller-compressors | keep_flagged | In-house centrifugal and screw compressors for own chillers; HSWE magnetic-bearing chiller launched in Asia Pacific | https://uanalyze.com.tw/articles/6969159344 |
| Carrier Global | NYSE:CARR | unknown (-) | chiller-compressors | keep_flagged | In-house compressors for chillers; expanding Texas chiller capacity | https://uanalyze.com.tw/articles/2435257619 |
| Modine Manufacturing | NYSE:MOD | unknown (-) | microchannel-coils | keep_flagged | Heat exchanger coils (incl. aluminium microchannel) and coating for data center; chillers | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| Sanhua Intelligent Controls | SZSE:002050 | unknown (-) | microchannel-coils | keep_flagged | MCHE condensers and evaporators, BPHE, EXVs for data center | https://stock.10jqka.com.cn/20261030/c681299469.shtml |
| Zhejiang Yinlun Machinery | SZSE:002126 | unknown (-) | microchannel-coils | keep_flagged | Thermal management incl. aluminium heat exchangers; liquid cooling for compute centres (microchannel specifically not co | https://finance.eastmoney.com/a/202607253821149034.html |
| LU-VE S.p.A. | Borsa Italiana:LUVE | unknown (-) | microchannel-coils | keep_flagged | Dry and adiabatic coolers, air coolers; Jacksonville TX plant | https://lu-ve.com/news/luve-global-data-center-cooling-technology-made-in-usa/ |
| AAON | NASDAQ:AAON | unknown (-) | microchannel-coils | keep_flagged | Heating and cooling coils (AAON Coil Products); microchannel not confirmed; mostly captive | https://www.sec.gov/Archives/edgar/data/824142/000082414226000088/aaon-20260930.htm |
| Hydro (Norsk Hydro) precision tubes | Oslo:NHY | unknown (-) | microchannel-coils | keep_flagged | Aluminium precision tubes incl. micro-channel tubes (input) | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| Elval Halcor (Viohalco) | Athens:ELHA | unknown (-) | microchannel-coils | keep_flagged | Aluminium rolled/brazing and copper products positioned for data centres | https://www.elvalhalcor.com/en/ir-newsletter-7/aluminium-and-copper-solutions-positions-elvalhalcor-in-growing-data-centres-market |
| SECO/WARWICK | Warsaw:SWG | unknown (-) | microchannel-coils | keep_flagged | Controlled-atmosphere brazing (CAB) furnaces for aluminium heat exchangers (expansion equipment) | https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165 |
| SECO/WARWICK S.A. | WSE:SWG | unknown (-) | cab-brazing-furnaces | keep_flagged | CAB brazing lines (continuous and batch), vacuum, aluminium process and melting furnaces | https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165 |
| Solvay (Nocolok brand flux) | Euronext Brussels:SOLB | unknown (-) | cab-brazing-furnaces | keep_flagged | Nocolok potassium fluoroaluminate fluxes (standard, Li, Zn, paste, Drystatic); listing and brand ownership post-2023 spl | https://www.solvay.com/en/product/nocolok-flux |
| Hydro (Norsk Hydro ASA) | Oslo:NHY | unknown (-) | multiport-tube | keep_flagged | Large aluminium extruder (Hydro Extrusions, incl. ex-Sapa); the map lists it as a MPE tube maker; Hydro's data-centre pa | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) | SZSE:002540 | unknown (-) | multiport-tube | keep_flagged | Aluminium extrusions, over 90% auto-industry revenue, thermal-management aluminium tubes and profiles; 14 kt AC aluminiu | https://pdf.dfcfw.com/pdf/H3_AP202605061821990970_1.pdf |
| Gränges AB | public | unknown (-) | brazing-sheet-fin | keep_flagged | Aluminium strip for brazed heat exchangers (brazing sheet, fin stock), 800 kt total rolling capacity | https://prod.granges.com/contentassets/0fc3ddcf7f9d4dbe8870cb0917625b8b/granges_hex-catalogue_2025.pdf |
| Constellium SE | NYSE:CSTM | unknown (-) | brazing-sheet-fin | keep_flagged | Heat exchanger materials among automotive rolled products | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| UACJ Corp | public | unknown (-) | brazing-sheet-fin | keep_flagged | Brazing sheet for heat exchangers (not verified this run) | https://patentsgazette.uspto.gov/week43/OG/html/1539-4/US12454741-20251028.html |
| Kobe Steel | public | unknown (-) | brazing-sheet-fin | keep_flagged | Aluminium brazing sheet (not verified this run) | https://newswitch.jp/p/50700 |
| Garrett Motion Inc. | Nasdaq:GTX | unknown (-) | mag-bearing-motors | keep_flagged | High-speed electric motors, inverters and an oil-free air-foil-bearing E-Cooling centrifugal compressor for HVAC and dat | https://www.sec.gov/Archives/edgar/data/1735707/000173570726000034/gtx-20260930.htm |
| SKF (AB SKF) | Nasdaq Stockholm:SKF-B | unknown (-) | mag-bearing-motors | keep_flagged | Active magnetic bearings plus high-speed PM motors (MBx series) for oil-free centrifugal chillers; SKF's S2M magnetic be | https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/ |
| Magnetic Valley Technology (磁谷科技) | Shanghai STAR Market:688448 | unknown (-) | mag-bearing-motors | keep_flagged | Magnetic-levitation air and refrigerant compressors with in-house magnetic bearings, high-speed motors and drives; chill | https://wap.stockstar.com/detail/IG2026111800000077 |
| Solvay (Nocolok brand) | Euronext Brussels:SOLB | unknown (-) | nocolok-flux-fluoroaluminate | keep_flagged | Nocolok potassium fluoroaluminate flux and variants (Li, Cs, Zn, Drystatic, CB), CAS 60304-36-1 | https://www.solvay.com/en/product/nocolok-flux |
| Honeywell Advanced Materials (metal brazing flux) | NASDAQ:HON | unknown (-) | nocolok-flux-fluoroaluminate | keep_flagged | Potassium tetrafluoroaluminate powder flux (product 01732) for aluminium brazing | https://advancedmaterials.honeywell.com/us/en/products/metal-brazing-flux/powder-flux/potassium-tetrafluoroaluminate-01732 |
| Danieli & C. Officine Meccaniche S.p.A. (Danieli Breda) | Borsa Italiana:DAN / DANR | unknown (-) | mpe-extrusion-presses-dies | keep_flagged | Horizontal aluminium extrusion presses (front-loading, direct, 28-60 MN seen in orders) and complete extrusion plants. B | https://danieli.com/en/products/products-processes-and-technologies/extrusion-presses-non-ferrous-extrusion-plants_26_46.htm |
| UACJ Corporation (tube maker, die know-how holder) | public | unknown (-) | mpe-extrusion-presses-dies | keep_flagged | Not a press maker; holds US 12,454,741 B2 (granted 2025-10-28) on aluminium alloy extruded multi-hole tube for heat exch | https://patentsgazette.uspto.gov/week43/OG/html/1539-4/US12454741-20251028.html |
| MP Materials Corp. | NYSE:MP | unknown (-) | ndfeb-magnets | keep_flagged | NdFeB permanent magnets at Independence Facility (Fort Worth), began December 2025; NdPr oxide/metal from Mountain Pass | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Neo Performance Materials | TSX:NEO | unknown (-) | ndfeb-magnets | keep_flagged | Sintered NdFeB magnets at Narva, Estonia | https://www.miningweekly.com/article/neo-secures-126m-grant-from-eu-innovation-fund-ahead-of-permanent-magnet-scale-up-2026-10-20 |
| Energy Fuels Inc. | NYSE:UUUU | unknown (-) | ndfeb-magnets | keep_flagged | Rare earth oxides; 10-Q search hit shows 'Pending Acquisition of Vacuumschmelze GmbH & Co.' (passage not quotable) | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| JL Mag Rare-Earth | public | unknown (-) | ndfeb-magnets | keep_flagged | Sintered NdFeB; 2025 sales 25,300 t, capacity 40,000 t/yr | https://caifuhao.eastmoney.com/news/20260617084051461237630 |
| Ningbo Yunsheng | public | unknown (-) | ndfeb-magnets | keep_flagged | Sintered NdFeB, ~14,000 t 2025 sales | https://caifuhao.eastmoney.com/news/20260617084051461237630 |
| Zhong Ke San Huan | public | unknown (-) | ndfeb-magnets | keep_flagged | Sintered NdFeB, ~13,000 t 2025 sales | https://caifuhao.eastmoney.com/news/20260617084051461237630 |
| Shin-Etsu Chemical / Proterial / TDK | public | unknown (-) | ndfeb-magnets | not_checked | Established sintered NdFeB makers outside China; large caps, magnets a small part of revenue | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| Evolution Metals & Technologies Corp. | Nasdaq:EMAT | unknown (-) | ndfeb-magnets | keep_flagged | Plans sintered and bonded magnet manufacture; binding POs for ULVAC Korea sintered NdFeB systems reported (snippet). Not | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Nippon Kinzoku Co., Ltd. (with subsidiary Nikkin Electromagnetic) | TSE:5491 | unknown (-) | thin-gauge-electrical-steel | keep_flagged | Ultra-thin electrical steel strip: ST series NO (0.05/0.08/0.10/0.15 mm) and GT series grain-oriented, sold as 'Fine Eco | https://www.steelorbis.com/steel-news/latest-news/nippon-kinzoku-expands-global-sales-of-ultra-thin-electrical-steel-strips-1463965.htm |
| Qingdao Yunlu Advanced Materials Technology Co. | Shanghai STAR:688190 | unknown (-) | thin-gauge-electrical-steel | keep_flagged | Amorphous alloy ribbon and nanocrystalline ribbon/products (cores); 2025 revenue per annual-report summary: amorphous ~R | https://basic.10jqka.com.cn/688190/operate.html |
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | thin-gauge-electrical-steel | not_checked | GOES and NOES electrical steel (Butler Works, Zanesville; the 10-Q glossary defines GOES and NOES). Mostly transformer s | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| ArcelorMittal | NYSE/Euronext:MT | unknown (-) | thin-gauge-electrical-steel | not_checked | iCARe NOES for e-motors; planned Calvert AL NOES up to 150 kt/yr | https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm |
| POSCO Holdings | NYSE/KRX:PKX | unknown (-) | thin-gauge-electrical-steel | not_checked | Electrical steel (JV POSCO-Poggenamp Electrical Steel Pvt in India per 20-F) | https://www.sec.gov/Archives/edgar/data/889132/000119312526188766/d26797d20f.htm |
| Baosteel (Baoshan Iron & Steel) | Shanghai:600019 | unknown (-) | thin-gauge-electrical-steel | keep_flagged | 0.10 mm and 0.15 mm high-grade NO steel (B10AHV900M, B15AHV950M launched May 2025) | https://english.shanghai.gov.cn/en-IndustrialInnovation-Scitechcenter/20250922/dd4c54c4b3b04e8ab5ba41b272badb87.html |
| Worthington Steel | NYSE:WS | unknown (-) | thin-gauge-electrical-steel | not_checked | Electrical steel laminations (stamping) downstream of the steel; recorded Electrical Steel long-lived asset impairment ( | https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm |
| Hydro (Norsk Hydro) precision tubes | Oslo:NHY | unknown (-) | mpe-precision-dies | keep_flagged | Makes micro channel tubes; in-house die capability is likely but not confirmed in the sources read. | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| voestalpine High Performance Metals (Bohler/Uddeholm) | Vienna:VOE | unknown (-) | mpe-precision-dies | keep_flagged | Hot-work die steel incl. Uddeholm QRO 90 Supreme (H13, ESR) used for extrusion dies; supplier of die steel, not of dies. | https://www.voestalpine.com/highperformancemetals/en/applications/hot-extrusion/ |
| Live Ventures (Precision Marshall) | Nasdaq:LIVE | unknown (-) | mpe-precision-dies | not_checked | Distributes pre-finished decarb-free tool and die steel; a distributor, not a die maker. | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045742 |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | On-spec Dy oxide and Tb oxide at pilot scale at White Mesa Mill, Utah; commercial NdPr; heavy circuit under construction | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Refined REO at Mountain Pass; separated Tb/Dy expected from end 2026; also NdFeB magnets | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| USA Rare Earth, Inc. (incl. Serra Verde, Brazil) | Nasdaq:USAR | unknown (-) | heavy-rare-earths-dy-tb | not_checked | Serra Verde ionic-clay MREC containing Nd, Pr, Dy, Tb (called the only scaled non-Asian producer of all four); Wheat Rid | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |

## Makers by node

### L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) (`cdu`)

- Content per parent: 1 CDU per roughly 0.5-2.5 MW (unknown, product specific); contains 1-2 heat exchangers and 2-3 pumps.
- Constraint: Reported lead times of up to a year at some vendors and fully booked lines in China (press, hypothesis); pump, BPHE, VFD and control supply.
- Substitution: Rack-level in-row CDU vs facility-level; direct facility-water cooling in few cases.

### L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll) (`chillers`)

- Content per parent: 1 chiller per roughly 1-3 MW of heat load per module (unknown, not sourced); compressors 2-6 per unit.
- Constraint: Lead times reported 24-56+ weeks (contractor article, hypothesis); compressor, coil and VFD supply; factory test capacity.
- Substitution: Free cooling/dry coolers cut chiller hours in cool climates; liquid-cooled warm-water designs reduce chiller size but rarely eliminate them.

### L1 Direct-to-chip cold plates and loop manifolds (`cold-plates`)

- Content per parent: One cold plate per GPU/CPU package; several per server tray. Not sourced.
- Constraint: Skiving/machining capacity, leak testing, nickel plating, qualification with NVIDIA and server OEMs.
- Substitution: Two-phase cold plates, immersion.

### L1 CRAH units, CRAC units, air handlers and fan walls (`crah-fanwalls`)

- Content per parent: Unknown.
- Constraint: EC fans, chilled-water coils, VFDs.
- Substitution: Rear-door heat exchangers and direct liquid cooling reduce air load.

### L1 Dry coolers and adiabatic coolers (heat rejection) (`dry-coolers`)

- Content per parent: Coil area and fan count scale with MW rejected; exact bill of materials unknown.
- Constraint: Coil capacity (microchannel and fin-tube), EC fan and motor supply, aluminium and copper price; regional plant capacity (e.g., LU-VE Texas expansion).
- Substitution: Cooling towers (water use, permitting) vs dry coolers (power and footprint); closed-circuit coolers.

### L1 Immersion cooling tanks and dielectric fluids (`immersion`)

- Content per parent: Unknown.
- Constraint: Fluid supply (fluorinated fluids phase-out risk), server qualification.
- Substitution: Cold plates dominate current AI deployments.

### L1 Rear-door heat exchangers (`rdhx`)

- Content per parent: 1 per rack where used.
- Constraint: Coils and fans; modest.
- Substitution: Direct liquid cooling.

### L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) (`bphe`)

- Content per parent: 1-2 per CDU.
- Constraint: Vacuum brazing furnace capacity, stainless plate; few global makers.
- Substitution: Gasketed plate or shell-and-tube.

### L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) (`chiller-compressors`)

- Content per parent: 1-6 compressors per chiller (hypothesis, unit dependent); compressor is a large share of chiller cost (unknown, not sourced).
- Constraint: Few merchant makers of magnetic-bearing compressors; Danfoss is adding a third Turbocor plant at Nordborg (completion planned 2026) and Tallahassee doubled capacity (May 2024), indicating capacity tightness (Danfoss and trade press, not opened). Needs high-speed PM motors (rare earth magnets), magnetic bearing controllers and sensors, precision machining, and refrigerant transitions (R1234ze, R513A, R515B, R600a).
- Substitution: Screw or scroll compressors with oil (bigger, less efficient part-load); in-house compressors at Trane, Carrier, JCI, Daikin.
- Qualified makers: unknown
- Concentration: Unquantified. Merchant oil-free supply appears concentrated in Danfoss Turbocor, with Hanbell and Copeland as alternatives; large OEMs (Trane, JCI, Carrier, Daikin) make compressors in-house.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danfoss (Turbocor) | Denmark/USA | private | unknown | not_checked | Pioneer and merchant leader in oil-free compressors |  |
| Hanbell Precise Machinery | Taiwan | TWSE:8478 | unknown | keep_flagged |  |  |
| Copeland LP | USA | private | unknown | not_checked |  |  |
| Trane Technologies |  | NYSE:TT | unknown | keep_flagged |  |  |
| Johnson Controls (YORK) |  | NYSE:JCI | unknown | keep |  |  |
| Carrier Global |  | NYSE:CARR | unknown | keep_flagged |  |  |
| Daikin, Mitsubishi Heavy, Hitachi, LG, Midea, Bitzer, Frascold, Fusheng, Highly |  | unknown | unknown | not_checked |  |  |

### L2 EC fans and motors for heat rejection and air handling (`ec-fans`)

- Content per parent: Several to dozens of fans per dry cooler or fan wall.
- Constraint: Magnet and electronics supply; European makers concentrated.
- Substitution: AC fans with VFDs.

### L2 Copper-tube aluminium-fin and chilled-water coils (`fin-tube-coils`)

- Content per parent: Unknown.
- Constraint: Copper tube supply and price; fin press tooling.
- Substitution: Microchannel coils.

### L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors (`mag-bearing-motors`)

- Content per parent: 1 motor/bearing set per oil-free compressor.
- Constraint: NdFeB magnets (Dy/Tb), controller electronics, tight balancing.
- Substitution: Oil-lubricated bearings with VFD motors.
- Qualified makers: Unknown
- Concentration: Few specialists: SKF, Calnetix, Danfoss (captive), Magnetic Valley, plus the Garrett and Emerson alternatives. Not verified beyond that.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Garrett Motion Inc. | Switzerland/US | Nasdaq:GTX | unknown | keep_flagged | Substitute-technology entrant; makes the whole rotor system itself |  |
| SKF (AB SKF) | Sweden | Nasdaq Stockholm:SKF-B | unknown | keep_flagged | Largest identified specialist supplier of magnetic-bearing motor systems; large  |  |
| Magnetic Valley Technology (磁谷科技) | China | Shanghai STAR Market:688448 | unknown | keep_flagged | Vertically integrated Chinese specialist and the most direct small-cap exposure  | other Bitzer China 2026-05 |
| Calnetix Technologies | US | private | unknown | not_checked | Specialist supplier; ownership not confirmed by me |  |
| Danfoss Turbocor | Denmark | private | unknown | not_checked | Captive, vertically integrated |  |
| Celeroton, Sapphire Technologies, Bitzer, Xinlei (鑫磊股份) |  | unknown | unknown | not_checked | Not researched further |  |
| Dover Corp (Waukesha Bearings) | US | NYSE:DOV | unknown | drop | Large cap, one line; not confirmed as a chiller supplier |  |
| Emerson Copeland oil-free centrifugal | US | NYSE:EMR | unknown | drop | Alternative technology, large cap, one line |  |

### L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units (`microchannel-coils`)

- Content per parent: A dry cooler or air-cooled chiller carries from several to dozens of coil slabs; area scales with MW rejected. Not sourced.
- Constraint: Coil makers are expanding (LU-VE Texas, Modine); requires multiport tube, brazing sheet/fin stock, CAB furnaces and nocolok flux; aluminium premium and tariffs; qualification for glycol and corrosion.
- Substitution: Copper-tube aluminium-fin coils (cheaper per unit, heavier, more refrigerant); round-tube plate-fin.
- Qualified makers: unknown
- Concentration: Fragmented at coil level (Modine, Sanhua, Kaltra, LU-VE, Kelvion, ThermoKey, Danfoss, Dunan, API, many Chinese); upstream MPE tube and brazing sheet more concentrated (Hydro, Chalco/Chinese mills, Gränges, Constellium, Novelis, Elval Halcor) - concentration not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Modine Manufacturing | US | NYSE:MOD | unknown | keep_flagged | Coils to data center customers; long-term capacity agreement | capacity_reservation unnamed strategic data center customer 2026-03 more than $4B 2027-2029 per call summaries (hypothesis) |
| Sanhua Intelligent Controls | China | SZSE:002050 | unknown | keep_flagged |  |  |
| Zhejiang Yinlun Machinery | China | SZSE:002126 | unknown | keep_flagged |  |  |
| LU-VE S.p.A. | Italy | Borsa Italiana:LUVE | unknown | keep_flagged |  |  |
| Kaltra | unknown | private | unknown | not_checked |  |  |
| Kelvion | Germany | private | unknown | not_checked |  |  |
| Danfoss, Dunan, API Heat Transfer | Denmark / Spain / US | private | unknown | not_checked |  |  |
| AAON | US | NASDAQ:AAON | unknown | keep_flagged |  |  |
| Hydro (Norsk Hydro) precision tubes | Norway | Oslo:NHY | unknown | keep_flagged |  |  |
| Elval Halcor (Viohalco) | Greece | Athens:ELHA | unknown | keep_flagged |  |  |
| SECO/WARWICK | Poland | Warsaw:SWG | unknown | keep_flagged |  |  |
| ThermoKey S.p.A. | Italy | subsidiary | unknown | drop |  |  |

### L2 Circulation pumps (centrifugal and canned-motor) (`pumps`)

- Content per parent: 2-3 per CDU.
- Constraint: Lead times at large pump makers.
- Substitution: Magnetic-drive pumps.

### L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) (`quick-disconnects`)

- Content per parent: 2 couplings per cold-plate branch; dozens per rack (hypothesis).
- Constraint: Few qualified suppliers, tight sealing tolerances, qualification with GPU vendors, EPDM and seal compounds; demand surge from GB200/GB300 racks.
- Substitution: Welded or fixed connections in limited use; limited.

### L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) (`refrigerants`)

- Content per parent: Charge scales with chiller size.
- Constraint: HFO supply from a few producers; HFC phase-down regulation; fluorspar and HF feedstock.
- Substitution: Natural refrigerants (R600a, ammonia, CO2) are in development; Danfoss R600a compressor planned for Q4 2027.

### L2 Valves, sensors and electronic expansion valves (`valves-controls`)

- Content per parent: Unknown.
- Constraint: Generally available.
- Substitution: Several vendors.

### L2 Variable frequency drives and motor controls (`vfd`)

- Content per parent: 1 per motor or shared.
- Constraint: Power semiconductors; usually adequate.
- Substitution: EC motors, soft starters.

### L3 Aluminium brazing sheet, fin stock and header material (`brazing-sheet-fin`)

- Content per parent: Largest weight fraction of a microchannel coil (unknown share).
- Constraint: Few rolling mills make thin clad brazing sheet; qualification time; Section 232 aluminium tariffs and Midwest premium.
- Substitution: Pre-clad fins vs flux-coated; copper coils.
- Qualified makers: Unknown
- Concentration: Unknown; a handful of rolled-product makers named, no share data.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elval Halcor (Cenergy Holdings) | Greece | Euronext Brussels, Athens:CENER | unknown | keep_flagged |  |  |
| Gränges AB | Sweden | public | unknown | keep_flagged |  |  |
| Kibar Americas / Assan Aluminyum (Kibar Holding) |  | private | unknown | not_checked |  |  |
| Constellium SE | France | NYSE:CSTM | unknown | keep_flagged |  |  |
| UACJ Corp |  | public | unknown | keep_flagged |  |  |
| Kobe Steel |  | public | unknown | keep_flagged |  |  |
| Chalco (Aluminum Corp of China) |  | state_owned | unknown | not_checked |  |  |
| Novelis Inc. |  | subsidiary | unknown | drop |  |  |

### L3 Copper tube, copper plate and refrigeration-grade copper (`copper-tube`)

- Content per parent: Large by weight in copper-coil units.
- Constraint: Copper price and US tariffs; metal pass-through.
- Substitution: Aluminium microchannel.

### L3 Aluminium multi-port extruded (MPE) flat tube (`multiport-tube`)

- Content per parent: Core flow element of each coil slab.
- Constraint: Specialised extrusion dies and presses; few makers outside Asia and auto suppliers.
- Substitution: Copper tube.
- Qualified makers: unknown
- Concentration: Unknown. Evidence limited to a handful of snippets; global MPE tube makers likely concentrated in China, Europe and Japan but not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hydro (Norsk Hydro ASA) | Norway | Oslo:NHY | unknown | keep_flagged | large cap, one line only |  |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) | China | SZSE:002540 | unknown | keep_flagged | mid-cap Chinese extruder; candidate worth checking in the annual report for flat |  |
| Kaltra GmbH | Austria | private | unknown | not_checked | private; customer of tubes |  |
| Shandong Wanchuang Metal Technology | China | private | unknown | not_checked | private Chinese maker |  |
| Shandong Sunshine Aluminium (Yangguang) | China | unknown | unknown | not_checked |  |  |
| Zhejiang Hailiang (Hailiang Co.) | China | SZSE:002203 | unknown | drop | unverified |  |
| Chalco (Aluminum Corp of China) | China | SSE / HKEX:601600 / 2600 | unknown | drop |  |  |

### L3 Sintered NdFeB permanent magnets and rare earths (`ndfeb-magnets`)

- Content per parent: Unknown.
- Constraint: China concentration, export controls.
- Substitution: Induction or ferrite motors.
- Qualified makers: Unknown for chiller grade; roughly 4-6 non-China producers at scale.
- Concentration: China dominates sintered NdFeB and Dy/Tb; ex-China makers (Japan, VAC) are established but small, and new US and EU plants are only starting.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | US leader being built; 10X Northlake target | supply_agreement US Department of War (DoW) 2025-10 |
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | keep | Early ex-China integrated mine-to-magnet |  |
| Arnold Magnetic Technologies (Compass Diversified) | US | NYSE:CODI | unknown | keep | Processor of non-China sourced magnets incl. SmCo |  |
| Neo Performance Materials | Canada/Estonia | TSX:NEO | unknown | keep_flagged |  | award EU Innovation Fund 2026-10-20 up to EUR 126 million |
| Energy Fuels Inc. | US | NYSE:UUUU | unknown | keep_flagged |  |  |
| Vacuumschmelze (VAC) | Germany | private | unknown | not_checked |  |  |
| JL Mag Rare-Earth | China | public | unknown | keep_flagged |  |  |
| Ningbo Yunsheng | China | public | unknown | keep_flagged |  |  |
| Zhong Ke San Huan | China | public | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical / Proterial / TDK | Japan | public | unknown | not_checked |  |  |
| Evolution Metals & Technologies Corp. | US | Nasdaq:EMAT | unknown | keep_flagged |  |  |

### L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (`thin-gauge-electrical-steel`)

- Constraint: Not researched; low-loss thin laminations are needed for 500 Hz+ electrical frequency, but no shortage evidence found.
- Substitution: Standard 0.35 mm / 0.50 mm NO silicon steel with lower frequency or larger motor (accept higher core loss) (High; widely available but gives lower efficiency/more heat at high frequency); 0.20-0.27 mm high-grade NO steel from large integrated mills (Baosteel, POSCO, Nippon Steel, JFE, thyssenkrupp, Cliffs, ArcelorMittal) (High; many qualified makers); Amorphous / nanocrystalline cores (Medium-low for rotating machines (brittle, hard to laminate, lower saturation flux density); used in some high-frequency motor prototypes. Yunlu says amorphous motors are a growth application (Everbright report snippet).); Cobalt-iron (Hiperco type) and soft magnetic composites (Technically feasible for highest speed, but costly; not researched)
- Qualified makers: unknown
- Concentration: Thin-gauge (under 0.15 mm) electrical steel looks concentrated in a few specialists (Nippon Kinzoku group claimed sole Japanese maker below 0.10 mm; Baosteel, Shagang, thyssenkrupp, JFE, Nippon Steel) while amorphous ribbon is concentrated in Proterial/Metglas, Yunlu, AT&M and Vacuumschmelze. Counts of qualified makers not verified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Kinzoku Co., Ltd. (with subsidiary Nikkin Electromagnetic) | Japan | TSE:5491 | unknown | keep_flagged | niche specialist in the thinnest gauges; most relevant public find for this node |  |
| Qingdao Yunlu Advanced Materials Technology Co. | China | Shanghai STAR:688190 | unknown | keep_flagged | claimed world's largest amorphous strip maker (unverified research-report claim) |  |
| Proterial, Ltd. (Metglas Inc., Conway SC) | Japan / US / India | private | unknown | not_checked |  |  |
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | not_checked |  |  |
| ArcelorMittal | Luxembourg | NYSE/Euronext:MT | unknown | not_checked |  |  |
| POSCO Holdings | South Korea | NYSE/KRX:PKX | unknown | not_checked |  |  |
| Baosteel (Baoshan Iron & Steel) | China | Shanghai:600019 | unknown | keep_flagged |  |  |
| Shagang (Jiangsu Shagang) | China | private | unknown | not_checked |  |  |
| Worthington Steel | US | NYSE:WS | unknown | not_checked |  |  |
| Nippon Steel, JFE Steel, thyssenkrupp Electrical Steel, Aperam, Tata Steel, Vacuumschmelze (private) |  | unknown | unknown | not_checked |  |  |
| Advanced Technology & Materials Co. (Antaike / AT&M) | China | Shenzhen:000969 | unknown | drop |  |  |

### L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux (`cab-brazing-furnaces`)

- Content per parent: One furnace line supports many coils per day.
- Constraint: Furnace lead time 12 months or more (unverified).
- Substitution: Mechanical expanded copper coils.
- Qualified makers: unknown
- Concentration: Few identified CAB line makers (SECO/WARWICK, Abbott, plus unidentified Chinese makers); flux dominated by branded Nocolok from Solvay; unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland | WSE:SWG | unknown | keep_flagged | One of the most experienced CAB makers (300+ systems); US and China subsidiaries |  |
| Abbott Furnace Company | USA | private | unknown | not_checked |  |  |
| Solvay (Nocolok brand flux) | Belgium | Euronext Brussels:SOLB | unknown | keep_flagged |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |

### L4 Dysprosium and terbium oxides/metal (heavy rare earths) (`heavy-rare-earths-dy-tb`)

- Constraint: Ex-China Dy and Tb oxide priced about 16x China levels in Q3 2026 (Benchmark, hypothesis); China export controls; needed for high-temperature coercivity.
- Substitution: Grain-boundary diffusion to cut Dy/Tb content per magnet (Already widely used; reduces but does not eliminate heavy REE need); Heavy-REE-free or Ce/La-substituted NdFeB grades, ferrite or SmCo magnets, or induction/reluctance motor designs for chiller compressors (Possible with lower temperature margin or efficiency; SmCo has its own Sm supply issue; compressor makers need redesign and requalification); Recycled Dy/Tb from magnet swarf and scrap (Early commercial-sample stage (USA Rare Earth, Energy Fuels, Evolution Metals); small volumes)
- Qualified makers: Ex-China: about 1 scaled (Lynas) plus pilot-scale Energy Fuels and USA Rare Earth; roughly 4-6 by 2028 if projects deliver.
- Concentration: China about 99% of Dy/Tb oxide output in 2025 (trade press, hypothesis). Ex-China separated supply essentially Lynas, with Energy Fuels pilot, MP Materials starting end 2026 and developers behind.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC | unknown | keep_flagged | Largest ex-China heavy REE separator | supply_agreement JARE (Japan Australia Rare Earths) 2026-03 |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | keep_flagged | US heavy REE separator, pilot | award US Office of Strategic Capital 2026 |
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | Largest US rare earth producer; Tb/Dy not yet produced | supply_agreement US Department of War 2025-10 |
| USA Rare Earth, Inc. (incl. Serra Verde, Brazil) | US/Brazil | Nasdaq:USAR | unknown | not_checked | Ex-China heavy REE feedstock |  |
| Iluka Resources | Australia | ASX:ILU | unknown | drop | Planned |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | drop | Chinese incumbent; China ~99% of Dy/Tb oxide per trade press |  |
| REalloys Inc. | US | Nasdaq:ALOY | unknown | drop | Development-stage |  |
| IMC Rare Earths Ltd | Brazil | SEC filer (6-K), listing not confirmed:IMC | unknown | drop | Developer |  |
| NioCorp Developments | US | Nasdaq/TSX:NB | unknown | drop | Developer |  |

### L4 Helium leak testing, skiving and microchannel machining equipment (`leak-test-skiving`)

- Content per parent: Unknown.
- Constraint: Modine adding e-coat line itself, suggests available equipment.
- Substitution: Pressure decay testing.

### L4 Multi-port (porthole) extrusion presses and precision dies (`mpe-extrusion-presses-dies`)

- Constraint: Only datapoint: a Chinese maker uses an Italian Danieli horizontal press. Other press builders (e.g. SMS, UBE, Presezzi) and die shops are my own recall, not sourced; lead times not found.
- Substitution: Conventional (non-porthole) or indirect presses, or folded/welded multi-port tube (e.g. brazed-insert or roll-formed tube) (Folded/welded tube is used for some heat exchanger tubes but extruded MPE is the standard for microchannel coils; patents describe alternative routes such as joining two extruded halves in the die (US8191393). Feasibility for dry-cooler scale is uncertain.); Fin-and-tube copper coils (separate node fin-tube-coils) (Demand-side substitute for the whole microchannel coil; not a substitute for the press itself.)
- Qualified makers: unknown
- Concentration: unknown; press building appears concentrated among a handful of Italian, German, Japanese and Chinese builders (my recall, only Danieli and Presezzi confirmed by search results)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danieli & C. Officine Meccaniche S.p.A. (Danieli Breda) | Italy | Borsa Italiana:DAN / DANR | unknown | keep_flagged | leading Western press builder; no MPE-specific order found for 2025-2026 |  |
| SMS group GmbH | Germany | private | unknown | not_checked |  |  |
| Presezzi Extrusion S.p.A. | Italy | private | unknown | not_checked |  |  |
| UBE Machinery Corporation, Ltd. | Japan | private | unknown | not_checked | Japanese press builder, no source found |  |
| UACJ Corporation (tube maker, die know-how holder) | Japan | public | unknown | keep_flagged |  |  |
| Taiyuan Heavy Industry Co., Ltd. | China | Shanghai:600169 | unknown | drop |  |  |

### L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) (`mpe-precision-dies`)

- Constraint: Die design and flow-tuning know-how is the likely choke, but no source found on die shops, prices or lead times.
- Substitution: Welded or folded tube with inserts instead of extruded MPE (Low for microchannel coils; MPE is the standard form. Own inference.); Copper-tube fin coils (Feasible but heavier, costlier and less compact; already a separate node (fin-tube-coils).)
- Qualified makers: unknown
- Concentration: Unknown. Die shops are mostly captive or small and private; no source found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hydro (Norsk Hydro) precision tubes | Norway | Oslo:NHY | unknown | keep_flagged |  |  |
| voestalpine High Performance Metals (Bohler/Uddeholm) | Austria | Vienna:VOE | unknown | keep_flagged |  |  |
| Chalco aluminium (microchannel tube tooling library) |  | unknown | unknown | not_checked |  |  |
| HTS-alu |  | private | unknown | not_checked |  |  |
| Live Ventures (Precision Marshall) | US | Nasdaq:LIVE | unknown | not_checked |  |  |
| Carpenter Technology | US | NYSE:CRS | unknown | drop |  |  |

### L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs (`nocolok-flux-fluoroaluminate`)

- Constraint: Solvay is the prominent branded maker; other makers (Chinese, Japanese) not identified in budget; no shortage evidence.
- Substitution: Vacuum brazing without flux (Mg-bearing filler alloy) (Feasible for some parts such as plate heat exchangers, but slower and costlier. Not used for high-volume microchannel coils.); Flux-clad or pre-fluxed brazing sheet and fluxless CAB sheet with Ni or Si-modified surfaces (Partial. Still consumes the same flux chemistry, or needs special sheet.); Other makers of equivalent KAlF4 flux (China, Japan, US) (Multiple suppliers appear to exist, so Solvay is not a sole source.)
- Qualified makers: unknown
- Concentration: Unknown. Solvay is the branded leader; other producers exist in China and likely Japan and the US, but shares were not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Solvay (Nocolok brand) | Belgium | Euronext Brussels:SOLB | unknown | keep_flagged | Best-known branded maker |  |
| Honeywell Advanced Materials (metal brazing flux) | US | NASDAQ:HON | unknown | keep_flagged |  |  |
| Jiaozuo (Henan) cryolite and potassium cryolite producers, e.g. Do-Fluoride group | China | private | unknown | not_checked |  |  |
| Stella Chemifa | Japan | Tokyo:4109 | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) (`chiller-compressors`)

Claims by class: hypothesis 8, unknown 2 | priority high

1. **Product**: Refrigerant compressors for data center chillers: oil-free magnetic-bearing (or aero-lift/ceramic-bearing) VFD centrifugal, roughly 100-450 TR per unit, on R134a/R1234ze/R513A; semi-hermetic VFD twin-screw for air-cooled chillers; scroll for small units. Danfoss lists data-center models TGS380 and TTS450 and a high-SST option for leaving water up to 28-30C.
2. **Demand growth to 2030**: unknown; no quantified compressor-unit forecast found (Indirect signals only: Trane Q3 2026 backlog $12.5B (+73%), JCI backlog $23B (+43%), Carrier >$600M Texas chiller expansion. Counter-signal: some AI designs rely less on chillers.) [unknown] <https://terrapincg.com/news/data-center-chiller-cost-lead-times-2026>
3. **Makers**: 7 makers: 1 keep, 3 keep_flagged, 3 not_checked; listed: Hanbell Precise Machinery (TWSE:8478), Trane Technologies (NYSE:TT), Johnson Controls (YORK) (NYSE:JCI), Carrier Global (NYSE:CARR)
4. **Capacity**: unknown globally and by maker; Danfoss Turbocor Tallahassee expansion reported as doubling or tripling capacity (sources conflict) (Danfoss pages seen only as search snippets; no unit counts found.) [hypothesis] <https://www.danfoss.com/en-us/about-danfoss/news/cf/danfoss-turbocor-holds-grand-opening-ceremony-for-new-turbocor-facility-in-tallahassee/>
5. **Capacity expansions**: Danfoss (private); New Turbocor plant Tallahassee FL; Nordborg site due 2026; unknown [hypothesis] <https://danfoss.com/en-us/about-danfoss/news/dcs/danfoss-breaks-ground-on-new-turbocor-manufacturing-facility>; Carrier (NYSE:CARR); Over $600M Texas chiller capacity (finished chillers, not compressors); 3 years, operating 2027; announced [hypothesis] <https://uanalyze.com.tw/articles/2435257619>
6. **Qualification and lead times**: Chiller OEM qualification of compressor and VFD/bearing controls, AHRI certification, refrigerant-specific redesign; magnetic-bearing units need high-speed motor, bearing controller and drive co-design. Durations not found. [unknown]
7. **Substitutes**: Ceramic/refrigerant-lubricated or aero-lift bearing oil-free centrifugal (Copeland, YORK alternatives to magnetic bearings): Feasible at the compressor level; it is an alternative design, not new supply [hypothesis]; Screw or scroll compressors in place of centrifugal: Feasible for air-cooled and smaller chillers; less efficient at large scale [hypothesis]; Chiller-free liquid cooling at higher water temperature (dry coolers): Partial and growing; reduces compressor demand [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Trane CEO said supplier capacity, not Trane plants, is the tighter constraint; supply-chain pressure expected 6-9 more months (2026-11-13) [hypothesis] <https://uanalyze.com.tw/articles/6969159344>; Shortage: Chiller lead times now set the construction calendar; compressor-specific shortage not confirmed (2026-11-26) [hypothesis] <https://resident.com/business-and-finance-resources/2026/11/26/chiller-lead-times-now-set-the-construction-calendar>
9. **Inputs (suppliers to the makers)**: High-speed PM motors, magnetic bearings and drives for oil-free compressors (component; constrained: unknown); Sintered NdFeB magnets (material; constrained: unknown); VFDs and motor controls (component; constrained: unknown)
10. **Expansion equipment**: High-speed impeller machining and rotor balancing equipment (equipment; constrained: unknown)

### L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors (`mag-bearing-motors`)

Claims by class: verified 1, management_projection 2, hypothesis 8 | priority high

1. **Product**: Matched rotor system for oil-free centrifugal chiller compressors: high-speed permanent-magnet synchronous motor (SKF brochure range 15,000-40,000 r/min, 90-900 kW), active magnetic bearings (radial and axial, with position sensors and touchdown bearings), and a high-frequency VFD/bearing controller co-designed with them. Garrett's alternative is an air-foil-bearing rotor above 90,000 rpm with its own high-speed motor and inverter.
2. **Demand growth to 2030**: Unknown in units. Only indirect: a Chinese market-research snippet puts the magnetic-bearing market at RMB 2.765bn in 2024 (+20.8% y/y) and RMB 3.03bn in 2025. No 2030 figure found. (Industry-report snippet that could not be opened. Demand follows oil-free chiller volumes for AI data centers; Trane, LG, Vertiv, Danfoss and Sapphire are all launching or expanding such products.) [hypothesis] <https://www.chyxx.com/industry/1248992.html>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Garrett Motion Inc. (Nasdaq:GTX), SKF (AB SKF) (Nasdaq Stockholm:SKF-B), Magnetic Valley Technology (磁谷科技) (Shanghai STAR Market:688448)
4. **Capacity**: Unknown. Only maker-level figure: Magnetic Valley plans phase 1 of a magnetic-levitation compressor plant at 3,000 units/yr (RMB 305m), in use Dec 2028. No global, SKF, Calnetix or Waukesha figure found. (Company plan reported in a press snippet. SKF says MBx raises high-speed motor output but trade press gives no numbers.) [management_projection] <https://wap.stockstar.com/detail/IG2026111800000077>
5. **Capacity expansions**: SKF; MBx active magnetic bearing series for high-speed centrifugal chillers, modular with automatic winding; shown at Chillventa Oct 2026; 2026; announced [hypothesis] <https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/>; Magnetic Valley (688448.SS); RMB 305m phase-1 plant, 3,000 magnetic-levitation compressors/yr; JV with Bitzer China (Bitzer Magnetic Valley centrifugal compressor, Nanjing) and one with Epic Data for chillers; capex RMB 305m; in use Dec 2028; announced [management_projection] <https://wap.stockstar.com/detail/IG2026111800000077>; Garrett Motion; E-Cooling oil-free compressor with in-house high-speed motor and inverter; a further award secured in Q3 2026; Multistack data center platform; production H2 2027; announced [verified] <https://www.sec.gov/Archives/edgar/data/1735707/000173570726000034/gtx-20260930.htm>
6. **Qualification and lead times**: Rotor-dynamic and control co-design of motor, bearings and VFD with the compressor; touchdown-bearing and ride-through validation; chiller OEM qualification of the whole compressor. Specific durations not found.; lead time Unknown. SKF says MBx is designed to shorten lead times, which implies current lead times are a concern, but no figures were published. [hypothesis] <https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/>
7. **Substitutes**: Air-foil bearings with high-speed motor (Garrett E-Cooling, above 90,000 rpm): Real and being commercialised: Multistack selected it for Asia-Pacific data center platforms, with production in H2 2027; Trane integration announced. Garrett's claims are its own and unverified. [hypothesis]; Self-levitating shaft without electromagnetic bearings (Emerson Copeland oil-free centrifugal): Commercial product from a large cap; reduces dependence on active-magnetic-bearing suppliers. [hypothesis]; Oil-lubricated screw/scroll compressors, or in-house rotor systems (Danfoss Turbocor): Fully feasible but lower efficiency; Danfoss makes its own. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: SKF positions MBx magnetic bearings as shortening lead times for data center chillers; the open question is how fast SKF can scale. This indicates tightness but is not a verified shortage. [hypothesis] <https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/>; Shortage: Chinese broker report says domestic share of high-power magnetic bearings is at most 30% and of high-speed PM synchronous motors at most 20%, so China depends on imports for this product. [hypothesis] <https://data.eastmoney.com/report/info/AP202607311827529777.html>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB / SmCo rotor magnets (high-temperature grades) (component; constrained: yes); Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (material; constrained: unknown); Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers (component; constrained: unknown); Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings (component; constrained: unknown)
10. **Expansion equipment**: High-speed rotor balancing, automatic winding and motor test equipment (equipment; constrained: unknown)

### L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units (`microchannel-coils`)

Claims by class: verified 1, hypothesis 11, unknown 1 | priority medium

1. **Product**: All-aluminium parallel-flow heat exchanger: multi-port extruded (MPE) flat tubes (3003-type alloys, zinc-flash/arc-sprayed) between aluminium headers, with louvered fins from clad brazing/fin stock, joined in a one-shot controlled-atmosphere (Nocolok flux) brazing furnace, helium/pressure leak tested, then coated (e-coat) for outdoor use. Used as condenser/dry-cooler coils with low-GWP and natural refrigerants.
2. **Demand growth to 2030**: unknown (no figure found). Qualitative signals only: Kaltra reports +250% y/y microchannel coil sales for data centers; Modine reports coil sales to data center customers as the driver of Heat Transfer growth. (No tonnes/unit forecast found. Modine 10-Q read: higher heat exchanger coil sales to data center customers. Kaltra growth figure is a search snippet (hypothesis).) [unknown] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>
3. **Makers**: 11 makers: 8 keep_flagged, 3 not_checked; listed: Modine Manufacturing (NYSE:MOD), Sanhua Intelligent Controls (SZSE:002050), Zhejiang Yinlun Machinery (SZSE:002126), LU-VE S.p.A. (Borsa Italiana:LUVE), AAON (NASDAQ:AAON), Hydro (Norsk Hydro) precision tubes (Oslo:NHY)
4. **Capacity**: Only Kaltra figure found: about 3 million microchannel heat exchangers/yr at main site plus second factory at nominal 800,000/yr. No global total found. (Search snippet from kaltra.com; page not opened. Units are coils of unspecified size, not comparable across makers.) [hypothesis] <https://www.kaltra.com/single-post/2024/11/29/expanding-manufacturing-facilities-for-mche>
5. **Capacity expansions**: Modine (MOD); New automated e-coat line at Jacksonville, Texas roughly doubling microchannel coating capacity (search summary, not opened); adds about 2x coating capacity at plant; capex unknown; October 2026; announced [hypothesis] <https://nasdaq.com/articles/riding-ai-data-center-cooling-wave-modines-5-year-runway>; Kaltra (private); Second microchannel coil factory, nominal 800k units/yr, plus main site 3M units/yr; adds 800,000 units/yr; capex unknown; 2024-2025; completed [hypothesis] <https://www.kaltra.com/single-post/2024/11/29/expanding-manufacturing-facilities-for-mche>; Kelvion (private, Triton); 55,000 m2 new data centre production space incl. 42,000 m2 Tulsa plant and added space at Opole, Poland; adds floor space only; capex unknown; announced Aug 2025; announced [hypothesis] <https://www.hvacinformed.com/news/kelvion-expands-us-production-data-center-cooling-co-1607016728-ga.1754979402.html>; LU-VE (BIT: LUVE); Expanding Jacksonville, Texas site to produce largest dry/adiabatic coolers in the US; first unit built; adds unknown; capex unknown; 2025; completed [hypothesis] <https://lu-ve.com/news/luve-global-data-center-cooling-technology-made-in-usa/>; Vertiv (VRT) via ThermoKey; Acquired ThermoKey S.p.A. (Italy, microchannel and dry coolers); available production capacity expected to support Vertiv thermal expansion; adds unknown; capex price undisclosed in sources seen; announced 2026-03-23, closed 2026-06-12; completed [verified] <https://www.sec.gov/Archives/edgar/data/1674101/000119312526120863/d94872dex991.htm>; SECO/WARWICK (WSE: SWG) customers in China; New CAB brazing line supplied for data centre and rail heat exchanger production in China; adds unknown; capex unknown; 2025-2026; completed [hypothesis] <https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165>
6. **Qualification and lead times**: OEM qualification of coil design (pressure, corrosion/SWAAT testing, coating, leak rate), refrigerant compatibility; coil makers often supply dry-cooler/chiller OEMs. Qualification time and furnace lead time not found.; lead time unknown [hypothesis]
7. **Substitutes**: Copper-tube aluminium-fin coils (node fin-tube-coils): High but with penalties: bigger, heavier, more refrigerant charge, exposed to copper price volatility; API Heat Transfer brochure itself cites copper price volatility. Already common for chilled water. [hypothesis]; Brazed plate heat exchangers displacing air-side coils in liquid loops: Partial, different application (liquid-to-liquid). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Modine signed a long-term capacity agreement with a strategic data center customer (March 2026); call summaries put it at more than $4B of cooling products over 2027-2029 (value from secondary summary). (2026-03) [hypothesis] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>; Shortage: CRU reports fin stock for data center cooling is in focus (title only seen). (2026) [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Aluminium multi-port extruded (MPE) flat tube (component; constrained: unknown); Aluminium clad brazing sheet, fin stock, header material (material; constrained: unknown)
10. **Expansion equipment**: Controlled-atmosphere brazing furnaces and Nocolok flux (equipment; constrained: unknown); Helium leak testing and coating (e-coat) lines (equipment; constrained: no)
- Import warning: microchannel-coils.substitutes[0]: no class; treated as hypothesis
- Import warning: microchannel-coils.substitutes[1]: no class; treated as hypothesis
- Import warning: microchannel-coils.shortage_evidence[0]: class 'verified (existence); hypothesis (value)' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L3 Aluminium brazing sheet, fin stock and header material (`brazing-sheet-fin`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Rolled aluminium for brazed heat exchangers: clad brazing sheet (3xxx core clad with 4xxx Al-Si filler, ~0.2-2 mm) for headers, side plates and tank plates; thin 3xxx/1xxx/8xxx fin stock strip (~0.05-0.15 mm) for louvered fins in Nocolok controlled-atmosphere brazed microchannel coils. Exact alloys and gauges were not verified from a primary source (general industry knowledge, hypothesis).
2. **Demand growth to 2030**: Kibar Americas forecasts more than 26 million lb (about 11.8 kt) of additional annual fin stock demand from announced data centers. No brazing sheet forecast found. (Single supplier conference forecast reported by CRU AMU, seen only in a search summary. 26 Mlb x 0.4536 = 11.8 kt (calculated).) [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Elval Halcor (Cenergy Holdings) (Euronext Brussels, Athens:CENER), Gränges AB (public), Constellium SE (NYSE:CSTM), UACJ Corp (public), Kobe Steel (public)
4. **Capacity**: Unknown for brazing sheet and fin stock specifically. Gränges states total rolling capacity of 800 kt across Americas, Asia and Europe after a finished multi-year program. (Gränges figure is from a search snippet of its site and 2025 annual report, not opened. No product-level capacity found.) [hypothesis] <https://www.granges.com/globalassets/05.-investerare/04.-rapporter-och-presentationer/2026/02.-annual-report-2025/granges-annual-and-sustainability-report-2025.pdf>
5. **Capacity expansions**: Gränges; Multi-year investment program finalized to 800 kt capacity; no fin stock data-center specific expansion found; completed [hypothesis] <https://www.granges.com/globalassets/05.-investerare/04.-rapporter-och-presentationer/2026/02.-annual-report-2025/granges-annual-and-sustainability-report-2025.pdf>; UACJ; JPY 19.9bn hot rolling expansion at US subsidiary, +54 kt/yr from FY2029; mainly beverage can stock, not brazing sheet; adds 54 kt/yr; capex JPY 19.9bn; from FY2029; announced [hypothesis] <https://newswitch.jp/p/50700>
6. **Qualification and lead times**: Not found in this run. Expected: alloy and cladding chemistry fit with Nocolok CAB brazing, post-braze strength and corrosion (SWAAT) performance, gauge tolerance. No lead-time data found (unknown). [unknown]
7. **Substitutes**: Copper tube with aluminium fin coils (fin stock still needed): Feasible but heavier and costlier; still uses aluminium fin stock, so does not remove the dependency [hypothesis]; Brazed plate heat exchangers (stainless): Different function (liquid-to-liquid); not a drop-in for air-cooled coils [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CRU AMU headline says data center cooling puts fin stock in focus; no price, allocation or lead-time data found [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Primary aluminium, Al-Si cladding alloy and rolling slab (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Controlled-atmosphere brazing furnaces and Nocolok flux (equipment; constrained: unknown); Cladding hot-roll bonding and thin-gauge cold rolling mills (equipment; constrained: unknown)

### L3 Aluminium multi-port extruded (MPE) flat tube (`multiport-tube`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Thin-wall (about 0.2-0.5 mm webs, 1-3 mm thick, 12-50+ mm wide) multi-port (microchannel) flat tube extruded in 1xxx/3xxx alloys (e.g. 3003 modified, with a zinc arc-sprayed or Zn-flux layer for corrosion protection), supplied in coils or cut lengths to microchannel coil makers; Kaltra now offers thicker-wall tubes with sacrificial zinc layer for hydronic/data-centre water coils (search snippet, 2026). Needs porthole/multi-port dies and high-ratio extrusion presses.
2. **Demand growth to 2030**: No unit/tonnage forecast for data-centre MPE tube found. Only indirect proxies: Kaltra reports +250% y/y sales of its data-centre microchannel coils (Sep 2025) and expanded coil capacity to 3,000,000 units/yr in 2025; a market-research page puts the parallel-flow flat tube market at about USD 546 m for MPE in 2025 with about 6.4% CAGR to 2032 (generic, auto/HVAC dominated). (Search snippets only; I could not open the pages. Data-centre share of MPE tube demand is unknown.) [hypothesis] <https://www.kaltra.com/single-post/2025/09/12/microchannel-coils-data-center-sales-growth>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Hydro (Norsk Hydro ASA) (Oslo:NHY), Jiangsu Asia-Pacific Light Alloy Technology (Yatai) (SZSE:002540)
4. **Capacity**: Unknown globally. Only plant-level datapoint: Shandong Wanchuang Metal Technology (private, China) 30,000 t/yr of microchannel aluminium flat tube on an Italian Danieli 1-out-of-6 horizontal press (industry directory). (Directory entry seen via search snippet; no filing or company page read.) [hypothesis] <https://www.chyxx.com/industry/1221926.html>
5. **Capacity expansions**: Kaltra (private, Austria; coil maker, tube user); Expanded microchannel coil capacity to 3,000,000 units/yr via continuous CAB furnaces, fin formers and semi-automatic core assembly; tube-processing station for manifold tubes up to 2400 mm (Nov 2025); thicker-wall multiport tubes with zinc layer (2026); adds 3,000,000 coil units/yr total (coils, not tube); capex unknown; 2025-2026; completed [hypothesis] <https://kaltra.com/single-post/2025/04/23/kaltra-mche-production-capacity>; Jiangsu Asia-Pacific Light Alloy Technology (Yatai) SZSE 002540; '14,000 t/yr high-efficiency, corrosion-resistant household air-conditioner aluminium tube' project under construction; Qinghai subsidiary 100,000 t green-power aluminium materials project main plant completed 2025, lines commissioning; group plans about 600 kt aluminium capacity by 2027 (older 2024 plan, 270 kt then); adds 14 kt (AC tube, not confirmed as MPE flat tube); 100 kt Qinghai (general aluminium materials); capex unknown; 2025-2026; under_construction [hypothesis] <https://wap.stockstar.com/detail/RB2026012200029468>
6. **Qualification and lead times**: Tube dimensional tolerance (wall, port geometry), zinc coating weight/uniformity and brazeability (CAB, Nocolok) must be proven in the coil maker's brazing line and corrosion tests (SWAAT/ASTM G85). Data-centre coil makers also need leak/burst rating for refrigerant and glycol duty. Exact customer qualification times not found.; lead time Not found (unknown). Die development and press commissioning are typically months, but not sourced. [hypothesis]
7. **Substitutes**: Copper-tube aluminium-fin (RTPF) coils (map node fin-tube-coils): Fully feasible but larger, heavier and more copper-intensive; the usual fallback if MPE tube were short. Cost and charge penalty. [hypothesis]; Round aluminium-tube / serpentine aluminium coils: Niche; lower performance. [hypothesis]; Imported tube (China/Europe) vs domestic US supply: Possible; no evidence of US tariff or trade data collected here. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: None found for MPE tube itself. Map node already noted 'no shortage evidence'. A CRU article titled 'Data centre cooling puts fin stock in focus' exists (aluminiummarketupdate.crugroup.com), indicating attention to HVAC aluminium inputs, but I could not read it and fin stock is a different node. [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet (material; constrained: no); Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube (process; constrained: unknown)
10. **Expansion equipment**: Multi-port (porthole) extrusion presses and precision dies (1-out-of-6 or multi-strand horizontal presses, high-ratio, thin-wall tooling) (equipment; constrained: unknown); H13 hot-work tool steel and die nitriding (material; constrained: no; terminal: Commodity tool steel and generic machining.)

### L3 Sintered NdFeB permanent magnets and rare earths (`ndfeb-magnets`)

Claims by class: verified 3, hypothesis 12, unknown 1 | priority high

1. **Product**: Sintered Nd-Fe-B rotor magnets for high-speed PM motors in oil-free chiller compressors: high-coercivity grades (H, SH, UH, EH; 120-200C operation) carrying Dy/Tb by grain-boundary diffusion or alloying, Ni-Cu-Ni or epoxy coated, with a rotor retention sleeve (carbon fibre or Inconel). Sm2Co17 SmCo is the alternative for the highest temperatures. Form: blocks or arc segments, ground to tolerance and magnetised after assembly.
2. **Demand growth to 2030**: Not found for chiller-grade magnets. Third parties forecast strong overall NdFeB growth (EV, wind, robotics); no tonnage figure was opened. (No primary source with a 2030 NdFeB tonnage forecast was read.) [unknown] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm>
3. **Makers**: 11 makers: 2 keep, 7 keep_flagged, 2 not_checked; listed: MP Materials Corp. (NYSE:MP), USA Rare Earth, Inc. (Nasdaq:USAR), Arnold Magnetic Technologies (Compass Diversified) (NYSE:CODI), Neo Performance Materials (TSX:NEO), Energy Fuels Inc. (NYSE:UUUU), JL Mag Rare-Earth (public)
4. **Capacity**: China dominates. Chinese 2025 sales (June 2026 article, snippet only): JL Mag 25,300 t (capacity 40,000 t/yr, 60,000 t/yr by 2027), Zhenghai ~24,000 t, Ningbo Yunsheng ~14,000 t, Zhong Ke San Huan ~13,000 t. Ex-China: MP Materials target ~10,000 t/yr (10X commissioning from 2028), Neo Narva 2,000 t/yr (phase 1B 5,000 t/yr planned), USA Rare Earth Stillwater 600 t/yr. Japanese makers and VAC have no capacity figure retrieved. No global total found. (Chinese figures are a search summary of an unopened article; ex-China figures from a company release (verified for USAR 600 tpa) and snippets.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
5. **Capacity expansions**: MP Materials; Independence Facility (Fort Worth) began NdFeB magnet manufacturing December 2025; 10X campus in Northlake, TX, construction began spring 2026; group target ~10,000 t/yr; adds 10X contributes to ~10,000 t/yr total; capex more than $1.25 billion for 10X (company, via search snippet); 10X commissioning from 2028; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth; Stillwater 600 tpa plant with first sales Sept 2026; Blacksburg SC metals and magnets facility groundbreaking Sept 2026; LCM Europe 3,750 tpa metal/alloy plant in development; adds 600 tpa now; capex unknown; Stillwater live; others unknown; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Neo Performance Materials; Narva, Estonia: 2,000 t/yr phase 1A in commercial production; phase 1B to 5,000 t/yr planned with EUR 126m EU Innovation Fund grant; adds 2,000 t/yr, +3,000 planned; capex about EUR 400 million estimated for expansion (press); phase 1B 2-3 years; completed [hypothesis] <https://rareearthexchanges.com/news/neo-performance-narva-magnet-production/>; JL Mag (Jiangxi Jinli); Baotou project to lift capacity from 40,000 to 60,000 t/yr by 2027; adds 20,000 t/yr; capex RMB 1.05 billion (snippet); 2027; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260617084051461237630>; Vulcan Elements / ReElement Technologies; Scale to 10,000 t NdFeB magnet capability funded by Office of Strategic Capital loans; adds 10,000 t (target); capex OSC loans $620 million (Vulcan) and $80 million (ReElement), matched by private capital; unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1590715/000165495425012526/arec_8k.htm>
6. **Qualification and lead times**: Chiller OEMs buy magnets as part of a motor or rotor, not directly: the motor maker (e.g. Danfoss Turbocor, Johnson Controls/York, Trane, Carrier) qualifies the grade for continuous high-temperature, high-speed duty (demagnetisation margin, coating corrosion resistance, sleeve fit, balance). New ex-China makers must also show Dy/Tb traceability. No published equipment lead times found; ULVAC Japan plans up to 12 vacuum melting furnaces per year, implying furnace supply is capacity-limited.; lead time Unknown for chiller-grade; plausibly 6-18 months for a new magnet source to be approved (hypothesis, no source). [hypothesis] <https://www.bisinfotech.com/ulvac-establishes-japan-based-production-for-rare-earth-magnet-vacuum-melting-furnaces/>
7. **Substitutes**: SmCo (Sm2Co17): better thermal stability, costlier; samarium supply is also China-concentrated.: Technically proven for high-temperature rotors; cost penalty and own supply concentration limit use. [hypothesis]; Induction or reluctance motors with conventional bearings: Loses the efficiency and compactness that justify oil-free PM compressors; a redesign, not a drop-in swap. [hypothesis]; Rare-earth-free iron-nitride or other new magnet chemistries: Not at commercial scale for this duty; not researched. [hypothesis]; Lower-Dy grades via grain-boundary diffusion: Cuts heavy rare earth content per magnet but does not remove Nd/Pr or the need for Dy/Tb at high temperature. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Arnold Magnetic (Compass Diversified) net sales rose on demand for non-China sourced magnets, partly offset by material and production constraints. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm>; Shortage: Ex-China heavy rare earth prices surged: Dy oxide CIF Europe up 56% to $3,500/kg and Tb oxide $6,745/kg by September 2026, about 16x the China price. (2026-Q3) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Shortage: Polar Power says there are limited global suppliers of neodymium magnets meeting its standard. (2026-11-23) [verified] <https://www.sec.gov/Archives/edgar/data/1622345/000149315226053820/form10-q.htm>; Pricing: DoW price floor for MP's NdPr products for about ten years from Oct 1, 2025 through Dec 31, 2035. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Dysprosium and terbium oxides/metal (heavy rare earths) (material; constrained: yes); NdPr metal and strip-cast alloy (material; constrained: yes); Samarium and cobalt for SmCo (material; constrained: unknown); Rotor retention sleeves and magnet coatings (component; constrained: unknown)
10. **Expansion equipment**: Strip casters, jet mills, vacuum sintering furnaces (equipment; constrained: yes)

### L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (`thin-gauge-electrical-steel`)

Claims by class: management_projection 1, hypothesis 13 | priority low

1. **Product**: Non-oriented (NO) silicon steel in thin gauges (0.05-0.20 mm; e.g. 0.10/0.15/0.20 mm high-Si, low-core-loss at 400 Hz-2 kHz+ test frequencies), plus grain-oriented ultra-thin strip (Nippon Kinzoku GT series), cobalt-iron (Hiperco type) for the very highest-speed rotors, and amorphous (Fe-based, ~25 um ribbon) or nanocrystalline (Fe-Si-B-Cu-Nb, ~18-25 um ribbon) cores. Delivered as coil/strip to lamination stampers (stamping/etching/bonding) who supply motor makers. For an oil-free chiller compressor motor (tens of thousands of rpm, electrical frequency of several hundred Hz to ~1 kHz), thin-gauge NO steel is the realistic mainstream choice; amorphous/nanocrystalline are niche because ribbon is brittle and hard to stamp.
2. **Demand growth to 2030**: Unknown for this niche (chiller compressor motors are a very small slice of thin-gauge steel demand). Only third-party segment estimate found: ultra-thin NGO electrical steel market US$383.0M in 2025 to US$797.8M by 2034 (about 8.5% CAGR, my arithmetic: (797.79/383.03)^(1/9)-1). Demand is driven mainly by EV traction motors, not data center cooling. (Single paid-market-report snippet; could not open report; not specific to chiller compressors.) [hypothesis] <https://www.theinsightpartners.com/reports/ultra-thin-non-grain-oriented-electrical-steel-ngoes-market>
3. **Makers**: 10 makers: 3 keep_flagged, 7 not_checked; listed: Nippon Kinzoku Co., Ltd. (with subsidiary Nikkin Electromagnetic) (TSE:5491), Qingdao Yunlu Advanced Materials Technology Co. (Shanghai STAR:688190), Cleveland-Cliffs Inc. (NYSE:CLF), ArcelorMittal (NYSE/Euronext:MT), POSCO Holdings (NYSE/KRX:PKX), Baosteel (Baoshan Iron & Steel) (Shanghai:600019)
4. **Capacity**: No global thin-gauge (<=0.20 mm) capacity figure found. Maker-level data points only: Proterial Metglas India amorphous plant 30,000 t/yr planned (Oct 2026 start target); Metglas global amorphous capacity cited as 100 kMT/yr (2010 figure, company overview); ArcelorMittal Calvert AL NOES plant up to 150,000 t/yr (broad NOES, not thin-gauge specific); Cleveland-Cliffs Butler GOES +25% for ~$200M. (Mixed trade-press and company statements; only the ArcelorMittal figure was read in a primary filing and it is generic NOES.) [hypothesis] <https://rareearthexchanges.com/?p=191349>
5. **Capacity expansions**: ArcelorMittal; Calvert, Alabama NOES plant, up to 150,000 t/yr (EV and industrial motors); adds up to 150,000 t/yr NOES; capex unknown; announced 2025-02-06; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm>; Proterial (Hitachi Metals successor); Metglas (India) Pvt Ltd, Sri City, Andhra Pradesh, 30,000 t/yr amorphous ribbon; Proterial [withheld], Shirdi Sai Electricals [withheld]; formed 2025-06-30; construction Jan 2026, operations target Oct 2026; adds [withheld] t/yr; capex unknown; start target Oct 2026; under_construction [hypothesis] <https://www.pv-magazine-india.com/press-releases/proterial-to-establish-a-production-site-for-amorphous-metal-material-metglas-in-india>; JFE Steel; Kurashiki electrical steel sheet expansion, additional expansion startup FY starting April 2026, tripling works capacity of top-grade NO sheet for EV drive motors; adds 3x Kurashiki top-grade NO capacity; capex unknown; FY2026 start; announced [hypothesis] <https://www.industrialinfo.com/news/article/japans-jfe-steel-to-expand-electrical-steel-sheet-capacity-in-kurashiki--324511>; Qingdao Yunlu Advanced Materials; Board ended the 'ultra-thin nanocrystalline strip and devices' project in Jan 2025 and redirected proceeds to alloy powder and 10,000-tonne-class new amorphous projects; adds n/a; capex unknown; 2025-01; cancelled [hypothesis] <https://static.cninfo.com.cn/finalpage/2025-01-28/1222448110.PDF>; Cleveland-Cliffs; Butler Works GOES modernisation, about $200M, up to +25% GOES output (transformer steel, not motor thin-gauge); adds up to 25% of GOES; capex about $200M; showcased 2026-10-06; under_construction [hypothesis] <https://gmk.center/en/news/cleveland-cliffs-is-investing-200-million-in-the-expansion-of-the-butler-works-plant-in-the-us/>
6. **Qualification and lead times**: Motor maker qualifies steel grade by core-loss at operating frequency/flux, lamination stampability, bonding/annealing process, and rotor mechanical strength at tip speed. Thin-gauge stock is usually bought through lamination stampers. No primary source found on qualification time; typical motor-core qualification is a design-in (months to 1-2 years) - this is an unsourced estimate.; lead time unknown [hypothesis]
7. **Substitutes**: Standard 0.35 mm / 0.50 mm NO silicon steel with lower frequency or larger motor (accept higher core loss): High; widely available but gives lower efficiency/more heat at high frequency [hypothesis]; 0.20-0.27 mm high-grade NO steel from large integrated mills (Baosteel, POSCO, Nippon Steel, JFE, thyssenkrupp, Cliffs, ArcelorMittal): High; many qualified makers [hypothesis]; Amorphous / nanocrystalline cores: Medium-low for rotating machines (brittle, hard to laminate, lower saturation flux density); used in some high-frequency motor prototypes. Yunlu says amorphous motors are a growth application (Everbright report snippet). [hypothesis]; Cobalt-iron (Hiperco type) and soft magnetic composites: Technically feasible for highest speed, but costly; not researched [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found for thin-gauge motor-grade steel or amorphous ribbon serving chiller motors. Tightness exists in GOES for transformers (Butler is sole US GOES producer; DLA sole-source $400M five-year contract up to 53,000 net tons, July 2026), which is a different product and not this node. (2026-07) [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/cleveland-cliffswins-us-defense-contractworth400-million-1462295.htm>; Pricing: Cleveland-Cliffs publishes a monthly electrical steel surcharge table; grain-oriented surcharge $315/nt (Jan 2026) to $435 (Apr) then ~$390-415 (Oct 2026 table). A surcharge, not base price; no year-over-year comparison. [hypothesis] <https://www.clevelandcliffs.com/_assets/_a633a2ae81aed054642af0480f020f83/clevelandcliffs/db/1185/12008/description/CLF_SurchargeTable_Electrical_102026.pdf>
9. **Inputs (suppliers to the makers)**: High-purity iron, ferrosilicon, boron, niobium inputs (raw_material; constrained: no; terminal: Commodity alloy and ore inputs)
10. **Expansion equipment**: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) (equipment; constrained: unknown); Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon (equipment; constrained: unknown); Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) (equipment; constrained: unknown)

### L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux (`cab-brazing-furnaces`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: Continuous (radiation/belt-type, about 1000-1900 mm belt) and batch controlled-atmosphere brazing (CAB) lines for aluminium: dry-off oven, brazing furnace under dry nitrogen, cooling chamber; plus non-corrosive potassium fluoroaluminate (Nocolok-type) flux powder or paste (CAS 60304-36-1, incl. Li and Zn variants).
2. **Demand growth to 2030**: unknown: no quantified CAB-line or flux demand forecast to 2030 found (Only qualitative company statements of growing CAB demand incl. data-center cooling plates.) [unknown]
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: SECO/WARWICK S.A. (WSE:SWG), Solvay (Nocolok brand flux) (Euronext Brussels:SOLB)
4. **Capacity**: unknown: no global CAB-line output or flux tonnage found (SECO/WARWICK says 300+ CAB systems installed worldwide (installed base, not annual capacity).) [unknown] <https://secowarwick.com/wp-content/uploads/2025/03/CAB_Systems.pdf>
5. **Capacity expansions**: SECO/WARWICK; Orders: two CAB lines for China and Mexico (Oct 2025, China line 1900 mm for battery cooling plates); Feb 2026 1000 mm CAB line for data-center cooling plates; repeat CAB upgrade for Chinese partner; announced [hypothesis] <https://heat-exchanger-world.com/?p=73228>
6. **Qualification and lead times**: Furnace must be proven on the customer's alloy/clad and flux loading with atmosphere control; coil makers run trial brazes. Flux variants (Li, Zn) are selected per alloy and corrosion need. No lead times found.; lead time unknown [hypothesis]
7. **Substitutes**: Vacuum (fluxless) brazing furnaces: Used for some cold plates and heat exchangers; slower, batch, costlier; not the norm for high-volume microchannel coils. [hypothesis]; Mechanically expanded copper-tube/aluminium-fin coils (different coil technology): Substitute at coil level, lower performance; see fin-tube-coils node. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: SECO/WARWICK Feb 2026 release: new 1000 mm continuous CAB line for a Chinese thermal-solutions maker, output incl. cold plates and 3D vapor chambers for data centers and rail parts; company cites growing CAB demand. Not a shortage or price rise. (2026-02-04) [hypothesis] <https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165>
9. **Inputs (suppliers to the makers)**: Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs (chemical; constrained: unknown)
10. **Expansion equipment**: CAB furnace muffle, mesh belt and nitrogen supply (component; constrained: unknown)

### L4 Dysprosium and terbium oxides/metal (heavy rare earths) (`heavy-rare-earths-dy-tb`)

Claims by class: verified 2, management_projection 3, hypothesis 9, unknown 1 | priority high

1. **Product**: Separated Dy2O3 and Tb4O7 oxide (typically 99.5%+ REO purity) and Dy/Tb metal or Dy-Fe/Tb-Fe alloy, used as additives in sintered NdFeB (via alloying or grain-boundary diffusion) to raise coercivity for high-temperature grades. Energy Fuels (10-Q 2026-11-04) states Tb and Dy are 'added to most high-end rare earth permanent magnets to increase coercivity and high-temperature performance'.
2. **Demand growth to 2030**: Not found as a quantified Dy/Tb tonnage forecast; only price and policy evidence. Demand pull is rising from US/EU/Japan defence and magnet-localisation programmes (e.g. DoW sourcing restrictions from 2027-01-01). (No primary-source Dy/Tb demand forecast through 2030 retrieved. REalloys 8-K (2026-11-13) states DoW sourcing restrictions take effect 2027-01-01 and it believes demand for non-Chinese NdPr, Dy and Tb will grow (management view). Data-center chiller share of Dy/Tb demand is unknown.) [unknown] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>
3. **Makers**: 4 makers: 3 keep_flagged, 1 not_checked; listed: Lynas Rare Earths (ASX:LYC), Energy Fuels Inc. (NYSE American / TSX:UUUU), MP Materials Corp. (NYSE:MP), USA Rare Earth, Inc. (incl. Serra Verde, Brazil) (Nasdaq:USAR)
4. **Capacity**: Ex-China separated Dy/Tb capacity is tiny and only now ramping. Known/planned: Energy Fuels Phase 1 expansion adds up to about 21 tpa Tb oxide and 122 tpa Dy oxide (under construction, approved Q3 2026); REalloys targets about 50 tpa Dy+Tb oxide metallization facility, commissioning Q1 2028; Lynas separating Dy/Tb in Malaysia since 2025, with heavy circuit expansion starting Dec quarter 2026 (capacity tonnage not found); MP Materials expects first separated Tb/Dy by end 2026. China held about 99% of Dy and Tb oxide output in 2025 (trade press). (Company-stated planned capacities are management projections; total world and China capacity not found in primary sources.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American: UUUU); Phase 1 White Mesa Mill expansion for heavy REE oxides: up to ~21 tpa Tb, 122 tpa Dy, 148 tpa Sm, 21 tpa Eu, 143 tpa Gd; debt to come from OSC conditional loan commitment up to USD 725m, 20-year; adds 21 tpa Tb, 122 tpa Dy (oxide); capex Not found; Construction approved Q3 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (NYSE: MP); Refining SEG+ stream; expects first separated Tb and Dy by end 2026; extending HREE refining at Mountain Pass under DoW transactions; NdPr price floor ~10 years to 2035; adds Not stated; capex Not found; Separated Tb/Dy expected end 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; REalloys (Nasdaq: ALOY); Heavy Rare Earth Metallization Facility, ~50 tpa Dy+Tb oxide; non-binding term sheet with US Army for processing facility at Tooele Army Depot; adds ~50 tpa Dy+Tb oxide; capex Not found; Commissioning Q1 2028; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>; Lynas (ASX: LYC); Heavy REE separation in Malaysia (Dy May 2025, Tb June 2025, Sm March 2026); further heavy circuit expansion to start Dec quarter 2026; agreed to acquire Meteoric Resources (Caldeira, Brazil) Oct 2026; adds Not found; capex Not found; Dec quarter 2026; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2748095-lynas-rare-earth-output-rises-in-3q>; USA Rare Earth (Nasdaq: USAR) with Serra Verde (Brazil); Serra Verde combination closed Sept 2026; Stage 1 optimisation complete; commercial shipments of MREC from Oct 2026, sales Nov 2026; Wheat Ridge CO produced Dy oxide samples from swarf; adds Not stated; capex Not found; Stage 1 Sept 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
6. **Qualification and lead times**: Magnet makers qualify oxide/metal on purity, REO ratios and traceability; ex-China demo and pilot procurement is driving price. Customers (Japanese magnet makers) need non-Chinese chain-of-custody. Lead times: new separation circuits take years (REalloys metallization 2028; Energy Fuels expansion under construction); USA Rare Earth is sending Dy oxide samples for qualification (July 2026).; lead time Roughly 2-4 years from approval to commissioning for new heavy separation/metallization capacity (inferred from announced timelines) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
7. **Substitutes**: Grain-boundary diffusion to cut Dy/Tb content per magnet: Already widely used; reduces but does not eliminate heavy REE need [hypothesis]; Heavy-REE-free or Ce/La-substituted NdFeB grades, ferrite or SmCo magnets, or induction/reluctance motor designs for chiller compressors: Possible with lower temperature margin or efficiency; SmCo has its own Sm supply issue; compressor makers need redesign and requalification [hypothesis]; Recycled Dy/Tb from magnet swarf and scrap: Early commercial-sample stage (USA Rare Earth, Energy Fuels, Evolution Metals); small volumes [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China exported no Dy or Tb oxide directly to Japan in 2026 per Chinese customs data (trade press); Japanese magnet makers drawing down stockpiles; heavy REE export controls since April 2025. (2026-11) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Shortage: IMC Rare Earths 6-K: Dy and Tb 'have been under Chinese export controls since April 2025' and are what magnet makers outside China find hardest to secure. (2026-12-03) [verified] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055156/ex99-1.htm>; Pricing: Benchmark: CIF Europe Dy oxide about 16.3x DDP China price, up from 6.8x at end Q2 2026. SMM quote 2026-11-05: Europe Dy oxide US$3,300-4,200/kg vs US$215-220/kg China. Fastmarkets CIP global assessment US$2,500-3,500/kg. (Different benchmarks; trade-press snippets, not opened.) (2026-11) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Pricing: Lynas heavy product marketed at premium to Chinese benchmarks; JARE (Japan) amended deal commits to buy 50% of Lynas heavy REE output, with NdPr floor USD 110/kg. (2026-03) [hypothesis] <https://news.metal.com/es/newscontent/103799173-Lynas-Amends-Supply-Deal-with-JARE-Securing-5000-Tons-of-NdPr-and-Heavy-Rare-Earths-Annually>
9. **Inputs (suppliers to the makers)**: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) (raw_material; constrained: yes; terminal: Mined ore/concentrate); Magnet swarf and end-of-life magnet scrap (raw_material; constrained: unknown; terminal: Scrap feedstock)
10. **Expansion equipment**: Solvent-extraction separation circuits and extractants for heavy REE (equipment; constrained: unknown); Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces (process; constrained: yes)

### L4 Multi-port (porthole) extrusion presses and precision dies (`mpe-extrusion-presses-dies`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Horizontal direct aluminium extrusion presses (typically ~10-30 MN class, single or multi-strand, high extrusion ratio, run with porthole/bridge dies and mandrels for thin-wall flat tube) plus precision multi-port dies (H13 hot-work tool steel, wire-EDM cut, nitrided, 0.2-0.4 mm webs/walls), with ancillary coil-winding or straight-length handling, zinc-arc-spray and inline inspection. Specification details are from patents and general knowledge; no vendor spec sheet was read.
2. **Demand growth to 2030**: unknown (No source found for MPE-tube-specific press or die demand. Only a general market-research listing (aluminium extrusion press market USD 240.15M in 2025, CAGR 6.19%) surfaced in a search snippet; not opened, treat as hypothesis and not specific to MPE.) [unknown] <https://www.marketresearch.com/360iResearch-v4164/Aluminium-Extrusion-Press-Type-Hybrid-43495912>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Danieli & C. Officine Meccaniche S.p.A. (Danieli Breda) (Borsa Italiana:DAN / DANR), UACJ Corporation (tube maker, die know-how holder) (public)
4. **Capacity**: unknown (No global MPE press count, press-builder output or die-shop capacity found.) [unknown]
5. **Capacity expansions**: ALCOMET AD (Bulgaria, general extrusion, not MPE); First extrusion achieved on newly installed 40 MN Presezzi press, March 2026; 2026-03; completed [hypothesis] <https://www.alcircle.com/news/tag/aluminium-extrusion/8>
6. **Qualification and lead times**: Press builders are qualified by the tube maker on press stability, billet temperature control, die-flow balance and straightness. Die shops require iterative trial extrusions to tune flow in thin-wall multi-port dies. Patent literature states that smaller multi-port tubing otherwise needs costly high-capacity presses or reduced extrusion ratio, or multi-strand runs with extra downstream equipment. Lead times for presses and dies not found.; lead time unknown [hypothesis] <https://patents.justia.com/patent/20020121120>
7. **Substitutes**: Conventional (non-porthole) or indirect presses, or folded/welded multi-port tube (e.g. brazed-insert or roll-formed tube): Folded/welded tube is used for some heat exchanger tubes but extruded MPE is the standard for microchannel coils; patents describe alternative routes such as joining two extruded halves in the die (US8191393). Feasibility for dry-cooler scale is uncertain. [hypothesis]; Fin-and-tube copper coils (separate node fin-tube-coils): Demand-side substitute for the whole microchannel coil; not a substitute for the press itself. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Premium H13 hot-work tool steel for extrusion dies (material; constrained: unknown)
10. **Expansion equipment**: Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) (component; constrained: unknown); Precision wire EDM machines for die cutting (equipment; constrained: no); Horizontal extrusion presses (10-30 MN class, multi-strand) (equipment; constrained: unknown)

### L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) (`mpe-precision-dies`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Hot-work steel (H13 / 1.2344 / SKD61 type, premium ESR or vacuum-degassed) porthole/bridge die sets (die, mandrel, backer, bolster) with multi-strand, multi-port cavities for 1xxx/3xxx aluminium flat microchannel tube; wire-EDM cut and nitrided. Consumable tooling. A Chalco tooling page lists microchannel tube dies by size (HL40, HL50, 48x5, 53x6.5 mm).
2. **Demand growth to 2030**: unknown; no die demand figure found. Demand derives from MPE tube volume for HVAC, auto, dry coolers and CDUs. (No die-market figures in 5 web searches or SEC full text.) [unknown]
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Hydro (Norsk Hydro) precision tubes (Oslo:NHY), voestalpine High Performance Metals (Bohler/Uddeholm) (Vienna:VOE), Live Ventures (Precision Marshall) (Nasdaq:LIVE)
4. **Capacity**: unknown (No die capacity, die-shop count or lead-time data found. Likely mostly captive (extruder in-house die shops) plus small private die shops (hypothesis).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Die design and flow tuning (FEA of mandrel deflection, bridge and weld-chamber geometry, bearing lengths) proven by extrusion trials. A Harbin Institute of Technology paper studies mandrel deflection and cavity eccentricity in micro porthole dies. Tube customers qualify the tube, not the die.; lead time unknown; no source found [hypothesis] <https://scholar.hit.edu.cn/en/publications/%E9%93%9D%E5%90%88%E9%87%91%E5%BE%AE%E5%9E%8B%E7%83%AD%E7%AE%A1%E5%88%86%E6%B5%81%E6%8C%A4%E5%8E%8B%E6%A8%A1%E5%85%B7%E5%8F%98%E5%BD%A2%E5%88%86%E6%9E%90%E4%B8%8E%E4%BC%98%E5%8C%96%E7%A0%94%E7%A9%B6/>
7. **Substitutes**: Welded or folded tube with inserts instead of extruded MPE: Low for microchannel coils; MPE is the standard form. Own inference. [hypothesis]; Copper-tube fin coils: Feasible but heavier, costlier and less compact; already a separate node (fin-tube-coils). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Premium ESR/vacuum-degassed H13 hot-work die steel blocks (material; constrained: unknown)
10. **Expansion equipment**: Wire-EDM and precision die-sinking machines (equipment; constrained: unknown); Vacuum heat treatment and gas/plasma nitriding services (process; constrained: no; terminal: Commodity heat-treatment service)

### L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs (`nocolok-flux-fluoroaluminate`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Non-corrosive potassium fluoroaluminate (KAlF4 / K2AlF5, CAS 60304-36-1) fine white powder flux for controlled-atmosphere brazing of aluminium; standard grade plus variants (Li, Cs, Zn, electrostatic/drystatic, flux-coated binder grades) and flux-clad paste/slurry forms. Made from hydrofluoric acid (from acid-grade fluorspar, 97% CaF2), aluminium hydroxide and potassium hydroxide or potassium fluoride.
2. **Demand growth to 2030**: unknown (No tonnage or $ forecast found from a primary source. Demand scales with brazed-aluminium heat exchanger output (automotive radiators and condensers, HVAC microchannel coils); data-center share is small versus automotive/HVAC. Paid market-report pages exist (cir.cn) but were not opened.) [unknown]
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: Solvay (Nocolok brand) (Euronext Brussels:SOLB), Honeywell Advanced Materials (metal brazing flux) (NASDAQ:HON)
4. **Capacity**: unknown (No capacity disclosure by Solvay or any other maker found. Solvay pages are marketing only.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Coil makers qualify flux through braze trials and process control: particle size, flux loading (g/m2), moisture and K/Al ratio, plus furnace dew point and oxygen levels. Variants (Li, Cs) tie to specific alloys and Mg-containing brazing sheet. Switching the flux supplier needs a re-run of braze, corrosion and leak-test validation. Lead time numbers were not found.; lead time unknown [hypothesis] <https://www.solvay.com/en/product/nocolok-li-flux>
7. **Substitutes**: Vacuum brazing without flux (Mg-bearing filler alloy): Feasible for some parts such as plate heat exchangers, but slower and costlier. Not used for high-volume microchannel coils. [hypothesis]; Flux-clad or pre-fluxed brazing sheet and fluxless CAB sheet with Ni or Si-modified surfaces: Partial. Still consumes the same flux chemistry, or needs special sheet. [hypothesis]; Other makers of equivalent KAlF4 flux (China, Japan, US): Multiple suppliers appear to exist, so Solvay is not a sole source. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid (chemical; constrained: unknown; terminal: Mined ore and commodity acid); Potassium hydroxide or potassium fluoride and aluminium hydroxide (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Fluoride-resistant reactors, filtration and drying/milling lines (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 CRAH units, CRAC units, air handlers and fan walls `crah-fanwalls` (not researched)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (not researched)
    - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (not researched)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (not researched)
    - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown)
      - L4 Dysprosium and terbium oxides/metal (heavy rare earths) `heavy-rare-earths-dy-tb` (researched; constrained: yes)
        - L5 Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces `ree-metallization-reduction` (not researched; constrained: yes; not followed: depth limit)
        - L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) `heavy-ree-feedstock-ionic-clay-monazite` (not researched; terminal: Mined ore/concentrate; constrained: yes)
        - L5 Magnet swarf and end-of-life magnet scrap `magnet-swarf-recycling-feed` (not researched; terminal: Scrap feedstock; constrained: unknown)
        - L5 Solvent-extraction separation circuits and extractants for heavy REE `ree-solvent-extraction-separation` (not researched; constrained: unknown; not followed: depth limit)
      - L4 NdPr metal and strip-cast alloy `ndpr-metal-alloy` (not researched; constrained: yes; not followed: breadth limit)
      - L4 Rotor retention sleeves and magnet coatings `rotor-sleeve` (not researched; constrained: unknown)
      - L4 Samarium and cobalt for SmCo `samarium-cobalt` (not researched; constrained: unknown)
      - L4 Strip casters, jet mills, vacuum sintering furnaces `magnet-furnaces-strip-caster` (not researched; constrained: yes; not followed: breadth limit)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched)
    - L3 Aluminium brazing sheet, fin stock and header material `brazing-sheet-fin` (researched; constrained: unknown)
      - L4 Cladding hot-roll bonding and thin-gauge cold rolling mills `cladding-rolling-mills` (not researched; constrained: unknown)
      - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown)
        - L5 CAB furnace muffle, mesh belt and nitrogen supply `cab-furnace-components` (not researched; constrained: unknown)
        - L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs `nocolok-flux-fluoroaluminate` (researched; constrained: unknown)
          - L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid `acid-grade-fluorspar-hf` (not researched; terminal: Mined ore and commodity acid; constrained: unknown)
          - L6 Fluoride-resistant reactors, filtration and drying/milling lines `fluoride-reactors-dryers` (not researched; constrained: unknown)
          - L6 Potassium hydroxide or potassium fluoride and aluminium hydroxide `potassium-hydroxide-fluoride` (not researched; terminal: Commodity chemical; constrained: no)
      - L4 Primary aluminium, Al-Si cladding alloy and rolling slab `aluminium-ingot-rolling-slab` (not researched; terminal: Commodity metal; constrained: no)
    - L3 Aluminium multi-port extruded (MPE) flat tube `multiport-tube` (researched; constrained: unknown)
      - L4 H13 hot-work tool steel and die nitriding `extrusion-die-steel` (not researched; terminal: Commodity tool steel and generic machining.; constrained: no)
      - L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet `mpe-billet-3003` (not researched; constrained: no)
      - L4 Multi-port (porthole) extrusion presses and precision dies `mpe-extrusion-presses-dies` (researched; constrained: unknown)
        - L5 Horizontal extrusion presses (10-30 MN class, multi-strand) `mpe-extrusion-presses` (not researched; constrained: unknown)
        - L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) `mpe-precision-dies` (researched; constrained: unknown)
          - L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks `h13-esr-die-steel` (not researched; constrained: unknown; not followed: depth limit)
          - L6 Vacuum heat treatment and gas/plasma nitriding services `nitriding-heat-treat` (not researched; terminal: Commodity heat-treatment service; constrained: no)
        - L5 Precision wire EDM machines for die cutting `wire-edm-machines` (not researched; constrained: no)
        - L5 Premium H13 hot-work tool steel for extrusion dies `h13-die-steel` (not researched; constrained: unknown)
      - L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube `zinc-arc-spray` (not researched; constrained: unknown)
    - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown) (seen above)
    - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (not researched; constrained: no)
- L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) `cdu` (not researched)
  - L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) `bphe` (not researched)
    - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (not researched) (seen above)
    - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown) (seen above)
  - L2 Circulation pumps (centrifugal and canned-motor) `pumps` (not researched)
  - L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) `quick-disconnects` (not researched)
    - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (not researched; constrained: no) (seen above)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched) (seen above)
  - L2 Valves, sensors and electronic expansion valves `valves-controls` (not researched)
  - L2 Variable frequency drives and motor controls `vfd` (not researched)
- L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll) `chillers` (not researched)
  - L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) `bphe` (not researched) (seen above)
  - L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) `chiller-compressors` (researched)
    - L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors `mag-bearing-motors` (researched)
      - L3 High-speed rotor balancing, automatic winding and motor test equipment `rotor-balancing-winding-equipment` (not researched; constrained: unknown)
      - L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers `power-semis-sic-igbt` (not researched; constrained: unknown)
      - L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings `rotor-sleeve-sensors` (not researched; constrained: unknown)
      - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown) (seen above)
      - L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors `thin-gauge-electrical-steel` (researched; constrained: unknown)
        - L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) `cold-rolling-mills-thin-strip` (not researched; constrained: unknown)
        - L4 High-purity iron, ferrosilicon, boron, niobium inputs `high-silicon-feedstock-pig-iron` (not researched; terminal: Commodity alloy and ore inputs; constrained: no)
        - L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon `rapid-solidification-ribbon-casting` (not researched; constrained: unknown)
        - L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) `lamination-stamping-bonding-tooling` (not researched; constrained: unknown)
    - L3 High-speed impeller machining and rotor balancing equipment `precision-machining-balancing` (not researched; constrained: unknown)
    - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown) (seen above)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (not researched) (seen above)
  - L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) `refrigerants` (not researched)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched) (seen above)
  - L2 Valves, sensors and electronic expansion valves `valves-controls` (not researched) (seen above)
  - L2 Variable frequency drives and motor controls `vfd` (not researched) (seen above)
- L1 Direct-to-chip cold plates and loop manifolds `cold-plates` (not researched)
  - L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) `quick-disconnects` (not researched) (seen above)
  - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (not researched) (seen above)
  - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (not researched; constrained: no) (seen above)
- L1 Dry coolers and adiabatic coolers (heat rejection) `dry-coolers` (not researched)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (not researched) (seen above)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (not researched) (seen above)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched) (seen above)
  - L2 Variable frequency drives and motor controls `vfd` (not researched) (seen above)
- L1 Immersion cooling tanks and dielectric fluids `immersion` (not researched)
- L1 Rear-door heat exchangers `rdhx` (not researched)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. (new to the engine) | NYSE American (TSX: EF):UUUU | unknown (-) | moderate | heavy-rare-earths-dy-tb, ndfeb-magnets | Constraint: Dy and Tb are the heavy rare earths that lift coercivity in high-temperature NdFeB (used in chiller compressor rotors; chiller-grade use is plausible but unconfirmed). China held about 99% of Dy/Tb oxide output in 2025 and has controlled exports since April 2025. Ex-China Dy oxide trades | Dy/Tb not yet commercial; delivery date.; Offtake contracts.; VAC acquisition status.; Market cap.; Whether chiller motor magnets use Dy/Tb grades at all. |
| MP Materials Corp. (new to the engine) | NYSE:MP | unknown (-) | moderate | ndfeb-magnets, heavy-rare-earths-dy-tb | Constraint: few non-China sintered magnet sources. Position: magnet revenue only began December 2025; target about 10,000 t/yr (10X commissioning from 2028); first separated Tb/Dy expected by end 2026. A DoW price floor on NdPr runs from 2025-10-01 to 2035-12-31 (research claim; verifier says no dat | Confirm DoW terms from the 8-K.; Market cap.; Chiller-grade magnet qualification.; Whether the product is material to chiller supply at all. |
| Modine Manufacturing (new to the engine) | NYSE:MOD | unknown (-) | moderate | microchannel-coils | Constraint: chiller and coil capacity for data centers is committed years ahead. Position: Modine confirms in its 10-Q (filed 2026-11-04) a March 2026 long-term capacity agreement with one unnamed strategic data center customer. The agreement is reported to carry an upfront cash payment, but the amo | Contract value, take-or-pay terms and the margin on it (read the 8-K and the 10-Q note text).; Is any microchannel coil made by Modine, or only coated?; Market cap not found (the verifier's cap_date 2 |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | moderate | ndfeb-magnets, heavy-rare-earths-dy-tb | Constraint: ex-China magnet capacity. Stillwater plant 600 t/yr, first magnet sales September 2026; includes Serra Verde (Brazil) heavy rare earth supply. Verifier kept it (product confirmed). Known to the engine, so re-evaluation only. | Customer list and chiller/HVAC share.; Market cap.; Ramp versus 600 t/yr. |
| LU-VE S.p.A. (new to the engine) | Borsa Italiana (Euronext Milan):LUVE | unknown (2026-11-13) | weak | microchannel-coils | Constraint: dry coolers and condensers for data center heat rejection. Position: a heat exchanger and dry cooler maker, but microchannel share was not found. Earnings lever: data center dry cooler demand. Verifier note: the stock has already re-rated by roughly [withheld], so discovery value is part | Data center share of revenue and order backlog (company annual report/results release).; Microchannel versus round-tube mix.; Primary-source market cap. |
| Lynas Rare Earths (new to the engine) | ASX:LYC | unknown (-) | weak | heavy-rare-earths-dy-tb | Constraint: the only scaled ex-China Dy/Tb separator (Malaysia, since 2025), with a heavy circuit expansion starting the December 2026 quarter. Heavy product is marketed at a premium to Chinese benchmarks. Earnings lever: Dy/Tb is a small but growing share of revenue, and ex-China prices are far abo | Read Lynas ASX quarterly for heavy tonnage and pricing.; JARE terms and date.; Currency and date of the cap figure.; Large cap: does Dy/Tb move earnings enough? |
| Magnetic Valley Technology (磁谷科技) (new to the engine) | Shanghai STAR Market:688448 | unknown (-) | weak | mag-bearing-motors | Constraint: oil-free chiller compressors need a matched high-speed PM motor, magnetic bearings and drive. A Chinese broker report (hypothesis) says domestic share is at most 30% for high-power magnetic bearings and at most 20% for high-speed PM motors, so the product is import-dependent. Position: m | Data center share of sales.; Bitzer China relationship, binding status and date.; Market cap and the pending bonus issue.; Product verification: verifier marked product unverified. |
| Neo Performance Materials (new to the engine) | TSX:NEO | unknown (-) | weak | ndfeb-magnets | Constraint: ex-China sintered NdFeB, with the Narva (Estonia) plant at 2,000 t/yr and phase 1B at 5,000 t/yr planned. A grant of up to EUR 126m from the EU Innovation Fund was reported around 2026-10-20. A grant is not a supply agreement. Earnings lever: Narva ramp against European localisation dema | Primary source for grant.; Customer contracts and chiller/HVAC share.; Market cap. |
| Nippon Kinzoku Co., Ltd. (new to the engine) | Tokyo Stock Exchange:5491 | unknown (-) | weak | thin-gauge-electrical-steel | Thin-gauge grain-oriented strip (GT series) for high-frequency motors. Small cap, plausibly few makers. However no shortage or demand evidence exists for chiller motors, so this is a speculative watch item rather than a strong candidate. | Any chiller or data center customer.; Capacity and margin.; Market cap. |
| SECO/WARWICK S.A. | Warsaw Stock Exchange (WSE):SWG | unknown (-) | weak | cab-brazing-furnaces | Constraint: every brazed-aluminium coil and cold-plate line needs a controlled-atmosphere brazing furnace, a niche with few qualified makers (Abbott, Ipsen and SECO/WARWICK appear in the research; the maker count is unknown). Position: a Feb 2026 company release reports a new 1000 mm continuous CAB  | Resolve the AP/CAB segment conflict from the annual report.; CAB order backlog and lead time.; Market cap.; Whether SECO/WARWICK's CAB share is real or Abbott/Ipsen dominate. |

### Private makers to watch

- Danfoss Turbocor (Danfoss A/S (private)): Oil-free magnetic-bearing compressor leader; lists data center models TGS380 and TTS450; Tallahassee expansion reported to double or triple capacity (sources conflict).
- Copeland LP (Blackstone majority (Emerson minority, unverified)): Major compressor maker; the most likely competing supplier to the listed chiller OEMs.
- Kaltra (private): Reports +250% y/y data center microchannel coil sales; about 3 million microchannel units/yr at main site plus a second factory at 800,000/yr; now offers thicker-wall zinc-protected tube for water coils.
- Kelvion (Triton (unverified)): Large heat exchanger maker; microchannel and dry cooler exposure plausible.
- Abbott Furnace Company (private): CAB furnace maker; competitor to SECO/WARWICK.
- Calnetix Technologies (private): High-speed motor and magnetic bearing supplier.
- Proterial / Metglas (Bain Capital-led (unverified)): Amorphous ribbon; 30,000 t/yr India plant targeted for Oct 2026 start.
- Vacuumschmelze (VAC) (Pending acquisition by Energy Fuels (10-Q headline, unconfirmed)): High-end magnets; ties to the Energy Fuels thesis.
- Shandong Wanchuang Metal Technology (private): 30,000 t/yr microchannel flat tube on a Danieli press (undated industry directory).

### Rejected

- ThermoKey S.p.A.: Verifier dropped it. Acquired by Vertiv (closing 2026-06-11, confirmed in Vertiv 10-Q); price undisclosed, no listing of its own. Parent Vertiv is large and well known.
- Garrett Motion (GTX): Verifier marked the product claim refuted. E-Cooling compressor is pre-production; Q3 2026 net sales were $930m, mostly turbochargers. Not material and already known to the engine.
- Hanbell Precise Machinery: Listing unverified: results found the mainland A-share company (SZSE) and nothing for TWSE:8478. No evidence on chiller compressors in data centers. Resolve listing before any evaluation.
- Emerson / Copeland oil-free centrifugal: Verifier dropped. Copeland majority is owned by Blackstone (verifier memory, unverified), so EMR no longer owns it.
- Dover (Waukesha Bearings): Verifier dropped. Large cap, small unquantified exposure.
- Advanced Technology & Materials (AT&M): Verifier dropped: amorphous/nanocrystalline strip, not electrical steel; evidence was a forum post.
- Iluka Resources: Verifier dropped: Eneabba refinery planned and not producing; evidence was an unverified industry report.
- China Northern Rare Earth: Verifier dropped (refuted): mostly light rare earths, not Dy/Tb.
- REalloys, IMC Rare Earths, NioCorp: Verifier dropped. Pre-revenue; do not make Dy/Tb today. NioCorp's Traxys agreement (2026-10-13, SEC exhibit) is signed but conditional on project financing and redacted.
- Novelis / Hindalco: Verifier dropped: no product evidence; Novelis has no stock of its own.
- Hailiang, Chalco, Stella Chemifa, Taiyuan Heavy Industry, Carpenter Technology: Verifier dropped: no primary evidence for the node.
- Sanhua, Zhejiang Yinlun, Yatai (Jiangsu Asia-Pacific Light Alloy): Not selected: no primary source for data center microchannel products (Sanhua well covered by analysts; Yinlun unsupported; Yatai over 90% automotive).
- AAON: Coils mostly captive to its own equipment; weak for the coil node.
- Norsk Hydro, Elval Halcor/Cenergy, Gränges, Constellium, UACJ, Kobe Steel, voestalpine: Large diversified aluminium or steel groups; data center cooling exposure remote or unquantified, no primary evidence. Elval Halcor entries are duplicated with the parent mislabelled (Viohalco versus Cenergy).
- SKF, Trane, Johnson Controls, Carrier: Large caps; compressors are not a material earnings swing outside the group (chillers are for Trane/JCI/Carrier, but they are well known and not new).
- Arnold Magnetic (Compass Diversified): Product confirmed but it is one subsidiary of a diversified holding company; parent cap does not apply and earnings impact is diluted.
- Danieli: Press maker for the whole aluminium industry; no MPE-specific link; only a Hydro Suzhou press order, undated and automotive.

### Chain findings

- The bottleneck most clearly evidenced is at the chiller system level (Trane CEO: supplier capacity, not Trane plants, is the tighter constraint; chiller lead times set the construction calendar). Both statements are hypothesis (secondary reports). A compressor-specific shortage is NOT confirmed.
- The one verified commitment in the chain is Modine's March 2026 long-term capacity agreement with an unnamed data center customer (SEC 10-Q). The reported value (over $4B, $165M upfront) is unverified. It covers cooling products and chillers, and is not tied to microchannel coils.
- The hardest physical constraint found is upstream and far from cooling: ex-China Dy/Tb heavy rare earths (Chinese export controls since April 2025, ex-China price about 16x China). It reaches chillers only through high-temperature NdFeB rotor magnets, and the chiller-grade link is unconfirmed. Chiller demand is a tiny slice of Dy/Tb demand, so treat this as a related-chain lead, not a cooling play.
- Microchannel coil inputs show no shortage evidence: MPE tube, brazing sheet, fin stock, CAB furnaces, flux and dies all lack price, allocation or lead-time data. Only qualitative demand (Kaltra +250% y/y, Kibar's 26M lb additional fin stock forecast, both hypothesis) and a CRU headline on fin stock were found.
- Thin-gauge electrical steel and amorphous core material: no shortage found. Tightness in GOES is a transformer issue, a different node.
- Verifier corrections matter: ThermoKey is inside Vertiv, SECO/WARWICK is a furnace maker not a coil maker, Hanbell's listing is unconfirmed, Energy Fuels is NYSE American UUUU (not TSX:UUUU), and Modine is not confirmed as a microchannel maker.
- Verification limits: this pass used no web searches and only a few SEC probes (known-company grep; a 'magnetic bearing' buyer search returned only irrelevant filers). All market caps are null or rejected because no source-stated market capitalization was found. Most non-US names (Magnetic Valley, LU-VE, Lynas, Neo, Nippon Kinzoku) rest on trade press or aggregators and need exchange-filing checks before evaluation.

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| Energy Fuels | US Office of Strategic Capital (government) | 2026 | loan commitment | up to USD 725m | conditional, senior secured, 20-year tenor | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials | US Department of War | 2025-10 | price floor agreement plus offtake/investment transactions | NdPr price floor ~10 years to 2035 | Price Protection Agreement from 2025-10-01 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas | JARE (Japan) | 2026-03 | offtake with price floor | 5,000 t/yr NdPr, 50% of heavy output | USD 110/kg NdPr floor (trade press) | https://news.metal.com/es/newscontent/103799173-Lynas-Amends-Supply-Deal-with-JARE-Securing-5000-Tons-of-NdPr-and-Heavy-Rare-Earths-Annually |

## Dropped by verifiers (15)

- Advanced Technology & Materials Co. (Antaike / AT&M) (thin-gauge-electrical-steel): unverified
- Iluka Resources (heavy-rare-earths-dy-tb): unverified
- China Northern Rare Earth (Group) High-Tech (heavy-rare-earths-dy-tb): refuted
- REalloys Inc. (heavy-rare-earths-dy-tb): refuted
- IMC Rare Earths Ltd (heavy-rare-earths-dy-tb): refuted
- NioCorp Developments (heavy-rare-earths-dy-tb): refuted
- Dover Corp (Waukesha Bearings) (mag-bearing-motors): unverified
- Emerson Copeland oil-free centrifugal (mag-bearing-motors): unverified
- ThermoKey S.p.A. (microchannel-coils): ThermoKey is no longer an independent acquirable company and has no listing, so it is not an investable discovery. The listed parent is Vertiv (VRT), a large, well-known cap. Treat it as a verified mi
- Zhejiang Hailiang (Hailiang Co.) (multiport-tube): Only an undated industry directory lists it. It is a copper tube maker. Drop until a primary source appears.
- Chalco (Aluminum Corp of China) (multiport-tube): No evidence at all. Drop.
- Novelis Inc. (brazing-sheet-fin): No evidence for the product. Drop until one appears.
- Stella Chemifa (nocolok-flux-fluoroaluminate): No evidence; the input admits it is background knowledge only. Drop.
- Taiyuan Heavy Industry Co., Ltd. (mpe-extrusion-presses-dies): No evidence; recall only. Drop.
- Carpenter Technology (mpe-precision-dies): No evidence for this node. Drop.

