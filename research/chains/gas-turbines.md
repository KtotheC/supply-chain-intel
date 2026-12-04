# Gas turbines powering AI data centers (grid and on-site generation) down to superalloy castings, forgings, coatings and their equipment

Chain file `sectors/datacenter/chains/gas-turbines.json`, updated 2026-12-04. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| GE Vernova gas equipment backlog plus slot reservation agreements | 122 GW (64 GW firm backlog + 58 GW slot reservations), up from 116 GW in Q2; target at least 130 GW by end-2026 | Q3 2026 (reported 2026-10-28) | trade_press | https://www.turbomachinerymag.com/view/ge-vernova-q3-2026-gas-power-backlog-122-gw-trench-acquisition | 'combined gas equipment backlog and slot reservations grew from 116 to 122 GW'; also GEV 8-K press release https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gevpressrelease3q26.htm |
| GE Vernova gas turbine shipments | 5 GW shipped in one quarter (~20 GW/yr run-rate); heavy-duty output planned at 70-80 units/yr from 2026 vs 55 previously | Q3 2026; capacity plan 2026 | trade_press | https://www.turbomachinerymag.com/view/ge-vernova-q3-2026-gas-power-backlog-122-gw-trench-acquisition ; news | https://oilprice.com/Energy/Energy-General/US-Power-Boom-Triggers-Global-Gas-Turbine-Shortage.amp.html (70-80 heavy-duty turbines/yr vs 55) |
| GE Vernova aeroderivative gas turbine unit orders | 57 units in Q3 2026 vs 9 in Q3 2025; 127 units in 9M 2026 vs 45 | Q3 2026 / 9M 2026 | web_snippet | https://fourweekmba.com/ai-ge-vernova-filing-buyers-ordered-57-jet-turbines-up-from-9/ | summary of GEV 10-Q unit order table |
| Data center share of GE Vernova gas contracts | ~20% of 100 GW under contract explicitly tied to data center load | Q1 2026 | trade_press | https://www.power-eng.com/gas/turbines/data-centers-drive-record-surge-in-ge-vernova-power-equipment-orders-as-turbine-slots-tighten-through-2030/ | ~80% utility/IPP/industrial, ~20% tied to data center load |
| Siemens Energy gas turbine orders and commitments | Record 42 GW of gas turbine unit orders; 104 GW of year-end commitments including 39 GW slot reservations; Gas Services orders EUR32.8bn (+45.9%); Gas Services backlog EUR74bn (+35%) | FY2026 (ended 2026-09-30), reported 2026-11 | trade_press | https://www.turbomachinerymag.com/view/siemens-energy-fy2026-record-backlog-164-billion-gas-services-orders | 'record 42 GW gas turbine unit orders and 104 GW in year-end commitments'; news | https://www.utilitydive.com/news/elevated-demand-for-gas-turbines-could-persist-through-2035-siemens-energy/874839/ |
| Mitsubishi Heavy Industries large-frame gas turbine orders | 8 GW in 1H FY2026 vs 16 GW in all of FY2025; GT backlog above JPY5 trillion at 2026-03-31; capacity to double vs FY2024 by FY2030 | 1H FY2026 (Apr-Sep 2026) | news | https://www.utilitydive.com/news/data-centers-mitsubishi-gas-turbines-earnings/875146/ ; trade_press | https://newswitch.jp/p/50699 (Nikkan Kogyo, 2026-11-02: backlog > [withheld], Japan+US capacity [withheld] FY2024 level by FY2030+) |
| Global gas turbine orders vs manufacturing capacity | ~103 GW of gas turbine orders in 2025 (+72% YoY); capacity of ~60-70 GW/yr against ~110 GW ordered | 2025 | industry_report | https://www.ornl.gov/organization-news/ornl-workshop-tackles-gas-turbine-supply-chain-crisis | 'Global gas turbine orders reached about 103 gigawatts in 2025, a 72 percent increase'; trade_press | https://www.ecmag.com/magazine/articles/article-detail/meeting-the-moment--turbine-makers-face-balancing-act-in-meeting-today-s-booming-market (110 GW orders vs 60-70 GW/yr capacity) |
| OEM capacity additions | GE Vernova + Siemens Energy + MHI adding ~28 GW of annual capacity over 2025-2030, ~80% of global additions | 2025-2030 | industry_report | https://pdf.dfcfw.com/pdf/H3_AP202611181831814095_1.pdf | Guosen Securities report: GE Vernova, Siemens Energy and MHI together add 28 GW of capacity 2025-2030, ~80% of global adds; constraints are single-crystal blades, vanes, structural forgings and specialty alloys |
| Lead time for new combined-cycle plants | ~5 years in 2025 vs ~3.5 years in 2023; up to ~7 years for some heavy-duty frames | 2025-2026 | news | https://oilprice.com/Energy/Energy-General/US-Power-Boom-Triggers-Global-Gas-Turbine-Shortage.amp.html | BNEF data cited |
| Hot-section casting revenue at the merchant foundries | Howmet gas turbine revenue $349M in Q3 2026 (+45% YoY); Doncasters IGT revenue $144.3M in Q3 2026 vs $100.9M (+43%) | Q3 2026 | sec_filing | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm | end-market table 'Gas Turbines 348 1 ... 349'; sec_filing | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm | 'IGT 144.3 100.9' |
| Doosan Enerbility 380 MW-class gas turbine orders from US big tech | 12 units contracted (Oct 2025-Mar 2026); first unit shipped to the US 2026-10-06 | 2025-2026 | trade_press | https://www.turbomachinerymag.com/view/doosan-enerbility-ships-first-380-mw-gas-turbine-to-u-s-for-spacexai-project ; news | https://www.asiae.co.kr/en/article/2026030618332449654 |
| Reciprocating engine and industrial turbine demand for data centers | Wartsila >1.6 GW of US data center engines (incl. 790 MW Texas plant with 42 x 50SG); Caterpillar record $78bn backlog with turbine orders running into 2030 | 2026 (Wartsila Apr 2026; Caterpillar Q3 2026) | company_release | https://www.wartsila.com/dnk/media/news/23-04-2026-wartsila-continues-to-expand-its-data-center-footprint-with-new-790-mw-order-in-texas-the-next-data-center-alley-3744599 ; trade_press | https://www.turbomachinerymag.com/view/caterpillar-q3-2026-record-78-billion-backlog-power-generation-turbines |
| US data center capacity additions (load driver) | 13.6 GW in 2026 and 36.3 GW in 2027 | 2026-2027 forecast | news | https://oilprice.com/Energy/Energy-General/The-Gas-Turbine-Shortage-Just-Became-AIs-Biggest-Constraint.amp.html | Goldman Sachs forecast cited |

## Tree

- **L1 Aeroderivative gas turbines (on-site / behind-the-meter power)** `gt-aeroderivative` (high, 0 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 2 makers)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 3 makers)
      - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 8 makers)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 4 makers)
    - **L3 Ceramic matrix composites (SiC/SiC) for hot-section parts** `cmc-components` (low, 0 makers)
    - **L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings** `mcraly-bond-coats` (medium, 9 makers)
      - **L3 Cobalt (superalloy grade)** `cobalt` (medium, 8 makers)
      - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 3 makers) (seen above)
    - **L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings** `sx-ds-eq-castings` (high, 8 makers)
      - **L3 Ceramic cores and investment shell systems** `ceramic-cores-shell` (high, 4 makers)
        - **L4 Ceramic core injection tooling and additive core printers** `core-tooling-am` (medium, 6 makers)
      - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 5 makers)
        - **L3 Cobalt (superalloy grade)** `cobalt` (medium, 8 makers) (seen above)
        - **L3 Hafnium** `hafnium` (medium, 4 makers)
        - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers) (seen above)
        - **L3 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (high, 3 makers)
        - **L3 Tantalum metal (superalloy grade)** `tantalum` (medium, 0 makers)
        - **L3 Tungsten (APT, tungsten metal powder) for superalloy melting** `tungsten` (medium, 1 makers)
        - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 3 makers)
      - **L4 Hot isostatic pressing (HIP) presses and services** `hip-services` (medium, 6 makers)
      - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 0 makers)
      - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 10 makers)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 3 makers) (seen above)
    - **L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263)** `combustor-sheet-alloys` (medium, 2 makers)
      - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 3 makers)
      - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (high, 5 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 9 makers)
    - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 2 makers)
    - **L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** `airfoil-machining` (medium, 10 makers)
    - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 8 makers) (seen above)
  - **L2 Gas turbine package content: supply chain kitting, piping, light fabrication** `gt-package-kitting` (low, 0 makers)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 7 makers)
    - **L3 Ceramic matrix composites (SiC/SiC) for hot-section parts** `cmc-components` (low, 0 makers) (seen above)
    - **L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings** `mcraly-bond-coats` (medium, 9 makers) (seen above)
    - **L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings** `sx-ds-eq-castings` (high, 8 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 3 makers) (seen above)
    - **L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** `airfoil-machining` (medium, 10 makers) (seen above)
    - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (high, 5 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 9 makers) (seen above)
    - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers) (seen above)
    - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 10 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 0 makers)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 1 makers)
  - **L2 Load gearboxes and high-speed precision reduction gearing** `precision-gearing` (medium, 1 makers)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 2 makers)
    - **L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** `large-forgings` (high, 7 makers)
      - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 8 makers) (seen above)
      - **L4 Hot isostatic pressing (HIP) presses and services** `hip-services` (medium, 6 makers) (seen above)
      - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 0 makers) (seen above)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 3 makers) (seen above)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 3 makers) (seen above)
    - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 5 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 9 makers) (seen above)
    - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 0 makers) (seen above)
    - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 10 makers) (seen above)
- **L1 Gas reciprocating engine power plants and gensets** `recip-gas-gensets` (medium, 0 makers)
- **L1 Heat recovery steam generators (HRSG) and bottoming cycle** `hrsg` (medium, 0 makers)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 1 makers) (seen above)
- **L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle)** `gt-heavy-duty` (high, 0 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 2 makers) (seen above)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 4 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 2 makers) (seen above)
  - **L2 Gas turbine package content: supply chain kitting, piping, light fabrication** `gt-package-kitting` (low, 0 makers) (seen above)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 7 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 0 makers) (seen above)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 1 makers) (seen above)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 2 makers) (seen above)
- **L1 Small and medium industrial gas turbines and gensets** `gt-industrial-midsize` (medium, 0 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 2 makers) (seen above)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 4 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 2 makers) (seen above)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 7 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 0 makers) (seen above)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 1 makers) (seen above)
  - **L2 Load gearboxes and high-speed precision reduction gearing** `precision-gearing` (medium, 1 makers) (seen above)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 2 makers) (seen above)
- **L1 Steam turbines and steam turbine generators for combined-cycle bottoming** `steam-turbine-bottoming` (medium, 0 makers)
- **L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines** `turbogenerator` (medium, 0 makers)
  - **L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings** `generator-retaining-rings` (medium, 0 makers)
  - **L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** `large-forgings` (high, 7 makers) (seen above)

## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Broadwind, Inc. (Brad Foote Gear Works) | NASDAQ:BWEN | [withheld] (2026-12-02) | precision-gearing | keep | Precision-machined gearing components and gearboxes for midsized natural gas turbines (for an unnamed leading OEM). Its  | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG | [withheld] (2026-11-07 (approx.)) | vacuum-heat-treat-braze | keep | Vector single-chamber high-pressure gas-quench vacuum furnaces for solution, age and braze cycles on gas turbine compone | https://www.secowarwick.com/en/?p=198693 |
| Howmet Aerospace | NYSE:HWM | unknown (-) | hot-section-airfoils | keep | Cast, machined and coated cooled turbine blades and vanes (airfoils) for industrial gas turbines and jet engines. Engine | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | sx-ds-eq-castings | keep | Vacuum investment castings (EQ/DS/SX) of IGT and aero turbine blades and vanes | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Carpenter Technology Corporation | NYSE:CRS | unknown (-) | superalloy-master-alloy | keep | Premium specialty alloys including nickel- and cobalt-base alloys (wrought superalloy mill products and remelted ingot)  | https://www.sec.gov/Archives/edgar/data/17843/000001784326000034/crs-20260630.htm |
| SIFCO Industries | NYSE American:SIF | unknown (-) | large-forgings | keep | Forgings and machined components for aircraft and industrial gas turbine engines, plus steam turbine blades (smaller par | https://www.sec.gov/Archives/edgar/data/90168/000009016826000025/sif-20260630.htm |
| Howmet Aerospace (rolled rings) | NYSE:HWM | unknown (-) | large-forgings | keep | Seamless rolled superalloy rings for aircraft engines and gas turbines. These are adjacent to wheels and discs, not whee | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Molymet (Molibdenos y Metales) | Santiago:MOLYMET | unknown (-) | rhenium | keep | Rhenium metal pellets and ammonium perrhenate from molybdenite roasting | https://www.argusmedia.com/ja/news-and-insights/latest-market-news/2781413-molymet-maritime-house-sign-re-recycling-mou-update |
| Howmet Aerospace (captive cores) | NYSE:HWM | unknown (-) | ceramic-cores-shell | keep | Captive ceramic cores for its own IGT and aero castings (Morristown TN, Whitehall MI) | https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| Woodward, Inc. | NASDAQ:WWD | unknown (-) | combustion-hardware | keep | Fuel, combustion-control and fluid systems for industrial gas turbines (fuel metering, valves, actuators, combustion con | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | seamless-rolled-rings | keep | Seamless rolled rings (mostly nickel superalloy) for jet engines and gas turbines | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Glencore | LSE:GLEN | unknown (-) | cobalt | keep | Cobalt hydroxide (DRC: KCC, Mutanda) and refined cobalt metal (cathode at Nikkelverk, Norway; briquettes at Murrin Murri | https://www.sec.gov/Archives/edgar/data/1907184/000117184326001993/elbm20251231_20f.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mcraly-bond-coats | keep | In-house advanced coatings on its own cast IGT airfoils (captive, not sold separately) | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Sulzer | SIX:SUN | unknown (-) | hot-gas-path-repair | keep | Gas turbine component repair and recoating (HICoat XTR TBC for F-class buckets) | https://www.sulzer.com/-/media/files/services/rotating-equipment-services/gas-turbine-services/product-information/hicoat_xtr_houston_e10309_en_web.pdf |
| GE Vernova | NYSE:GEV | unknown (-) | hot-gas-path-repair | keep | OEM repair centers for hot-gas-path parts (Greenville, Singapore) | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Azad Engineering | NSE/BSE:AZAD | unknown (-) | hot-section-airfoils | keep_flagged | Precision-machined and finished hot-section nozzle vane segments and turbine airfoils for MHI gas turbines. It also make | https://www.business-standard.com/markets/news/azad-engineering-stock-flies-14-after-order-win-from-japan-s-mitsubishi-124110400167_1.html |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | sx-ds-eq-castings | keep_flagged | VIM superalloy and titanium investment castings (subsidiary Aerolloy), including for industrial gas turbine applications | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | superalloy-master-alloy | keep_flagged | VIM superalloy ingots (and castings) | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| Japan Steel Works | TSE:5631 | unknown (-) | large-forgings | keep_flagged | Large steel forgings (rotor shafts) from Muroran; turbine use in the latest filing not stated | https://finance-frontend-pc-dist.west.edge.storage-yahoo.jp/disclosure/20260713/20260710591715.pdf |
| PTC Industries / Aerolloy | NSE:PTCIL | unknown (-) | large-forgings | keep_flagged | Open-die forgings on a new 4,500/5,100 t press (aero focus; IGT wheels not confirmed) | https://www.angelone.in/news/stocks/ptc-industries-subsidiary-aerolloy-expands-aerospace-manufacturing-with-new-forging-system |
| Centerra Gold (Langeloth Metallurgical Facility) | TSX / NYSE:CG / CGAU | unknown (-) | rhenium | keep_flagged | Ammonium perrhenate and rhenium metal pellets, recovered as by-products of roasting molybdenum concentrate at Langeloth, | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| Oerlikon Metco (OC Oerlikon) | SIX:OERL | unknown (-) | yttria-ysz-powder | keep_flagged | YSZ thermal spray powders for TBC; recycling yttrium | https://www.mining.com/web/rare-earth-shortages-worsen-in-us-aerospace-chips-despite-trade-truce/ |
| USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) | NASDAQ:USAR | unknown (-) | yttria-ysz-powder | keep_flagged | Yttrium-bearing heavy mixed rare earth carbonate (MREC) from Serra Verde's Pela Ema mine in Brazil, with sales from Nov  | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Morgan Advanced Materials (Technical Ceramics / Certech) | LSE:MGAM | unknown (-) | ceramic-cores-shell | keep_flagged | Merchant silica/alumina ceramic cores for investment-cast turbine blades (aero-led, IGT share unknown) | https://www.nasdaq.com/articles/morgan-advanced-materials-h1-earnings-call-highlights |
| Azad Engineering Ltd | NSE/BSE:AZAD | unknown (-) | combustion-hardware | keep_flagged | Precision-machined combustion commodities, blades and vanes for Siemens Energy gas turbines. Prior-run notes, not re-ver | https://powerline.net.in/2025/01/31/azad-engineering-secures-90-1-million-euros-contract-with-siemens-energy/ |
| Parker Hannifin Corp | NYSE:PH | unknown (-) | combustion-hardware | keep_flagged | Fuel nozzles for turbine engines, supplied through a joint venture with GE Aerospace (aero). Its role in IGT combustion  | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| Azad Engineering Ltd | NSE/BSE:AZAD | unknown (-) | compressor-airfoils | keep_flagged | Rotating and stationary compressor and turbine airfoils for advanced gas turbines (GE Vernova); stator vanes and rotor b | https://upstox.com/news/market-news/stocks/azad-engineering-share-price-jumps-10-on-960-crore-order-from-ge-vernova-international/article-140628 |
| SIFCO Industries, Inc. | NYSE American:SIF | unknown (-) | compressor-airfoils | keep_flagged | Forged OEM and aftermarket components for aircraft and industrial gas turbine engines, and steam turbine blades, in stee | https://www.sec.gov/Archives/edgar/data/90168/000162828025058405/sif-20250930.htm |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | casings-frames | keep_flagged | Investment castings (airfoils and structural parts) and seamless rolled rings, primarily for aircraft engines and gas tu | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Guizhou Hangyu Technology Development Co., Ltd. | Shanghai STAR Market:688239 | unknown (-) | casings-frames | keep_flagged | Ring-rolled and die forgings for aero engines and gas turbines (casing flange and structural rings) | https://wap.eastmoney.com/a/202610203901579850.html |
| Guizhou Hangyu Technology Development Co., Ltd. | Shanghai STAR Market:688239 | unknown (-) | seamless-rolled-rings | keep_flagged | Ring-rolled forgings (superalloy, titanium, steel) for aero engines and gas turbines | https://wap.eastmoney.com/a/202610203901579850.html |
| CMOC Group | HKEX / SSE:3993.HK / 603993.SS | unknown (-) | cobalt | keep_flagged | Cobalt hydroxide (an intermediate, not superalloy-grade metal) from the Tenke Fungurume and Kisanfu mines in the DRC | https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/a962_melxtrsxdecember202.htm |
| Umicore | Euronext Brussels:UMI | unknown (-) | cobalt | keep_flagged | Refining of cobalt into chemicals and fine powders at Kokkola (formerly Freeport Cobalt), from prior knowledge. Superall | https://www.sec.gov/Archives/edgar/data/831259/000083125925000006/fcx-20241231.htm |
| Sumitomo Metal Mining | TSE:5713 | unknown (-) | cobalt | keep_flagged | Electrolytic cobalt metal from the Niihama nickel refinery, fed with mixed sulphide from Philippine HPAL plants (Coral B | https://www.smm.co.jp/en/ |
| Sherritt International | TSX:S | unknown (-) | cobalt | keep_flagged | Refined cobalt (powder/briquettes) at the Fort Saskatchewan refinery, from mixed sulphides from the Moa joint venture in | https://www.sec.gov/Archives/edgar/data/1907184/000117184326001993/elbm20251231_20f.htm |
| Zhejiang Huayou Cobalt | SSE:603799 | unknown (-) | cobalt | keep_flagged | Cobalt chemicals and cobalt metal products. It also holds stakes in Indonesian HPAL plants producing mixed hydroxide (pr | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| Fujimi Incorporated | TSE:5384 | unknown (-) | mcraly-bond-coats | keep_flagged | Thermal-spray powders. Whether it makes MCrAlY grades, and whether it is qualified on IGT parts, was not verified. | https://www.fujimiinc.co.jp |
| PVA TePla | XETRA:TPE | unknown (2026-05) | vacuum-heat-treat-braze | keep_flagged | Industrial vacuum systems including vacuum brazing and heat-treatment furnaces. The company is mostly exposed to semicon | https://www.pvatepla.com |
| Chugai Ro | TSE:1964 | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Industrial furnaces including vacuum heat-treatment furnaces. IGT exposure was not verified. | https://www.chugai.co.jp |
| Bodycote | LSE:BOY | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Toll vacuum heat treatment, brazing and HIP services, including for IGT parts | https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm |
| Tocalo | TSE:3433 | unknown (-) | thermal-spray-equipment | keep_flagged | Thermal-spray coating services. Gas-turbine hot-section exposure is unverified. | https://www.tocalo.co.jp |
| Prodways Group | Euronext Paris:PWG | unknown (-) | core-tooling-am | keep_flagged | DLP/MOVINGLight printers that can print technical ceramics. Use for casting cores was not verified. | https://www.prodways.com |
| Makino Milling Machine | TSE:6135 | unknown (-) | airfoil-machining | keep_flagged | Machining centers with grinding capability (which replaced creep-feed grinders at Rolls-Royce Derby), EDM hole drilling  | https://mmsonline.com/articles/blade-grindings-need-for-speed |
| Starrag Group | SIX:STGN | unknown (-) | airfoil-machining | keep_flagged | 5-axis turbine blade and vane milling machines (prior knowledge) | https://www.starrag.com |
| Okamoto Machine Tool Works | TSE:6125 | unknown (-) | airfoil-machining | keep_flagged | Surface and creep-feed grinding machines | https://www.okamoto.co.jp |
| Sodick | TSE:6143 | unknown (-) | airfoil-machining | keep_flagged | EDM machines including small-hole EDM drilling | https://www.sodick.co.jp |
| Park-Ohio Holdings (Ajax-CECO-Erie Press, Ajax Tocco) | NASDAQ:PKOH | unknown (-) | forging-presses-ring-mills | not_checked | Engineers and installs mechanical forging presses and services the North American installed base of presses and hammers. | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | forging-presses-ring-mills | keep_flagged | Large forging presses (it has built a 10,000 t press, per the node brief) and HIP equipment | https://www.kobelco.co.jp/english/ |
| Danieli | Borsa Italiana:DAN | unknown (-) | forging-presses-ring-mills | keep_flagged | Open-die forging presses and manipulators (prior knowledge) | https://www.danieli.com |
| Bodycote | LSE:BOY | unknown (-) | hip-services | keep_flagged | HIP toll services (over 50 HIP vessels) plus heat treatment and brazing for aero and IGT castings | https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | hip-services | keep_flagged | HIP equipment | https://www.kobelco.co.jp/english/ |
| KEPCO KPS | KRX:051600 | unknown (-) | hot-gas-path-repair | keep_flagged | Power plant maintenance, including gas turbine overhaul and hot-part repair (prior knowledge, unverified) | https://www.sec.gov/Archives/edgar/data/887225/000119312526190113/d86100d20f.htm |
| Siemens Energy and Mitsubishi Heavy Industries service networks | XETRA / TSE:ENR / 7011 | unknown (-) | hot-gas-path-repair | keep_flagged | OEM hot-gas-path repair and life-extension services for their own fleets | https://www.powermag.com/gas-turbine-supply-chain-bottlenecks-could-reshape-the-generation-mix-in-2030-and-beyond/ |
| Almonty Industries Inc. | NASDAQ:ALM | unknown (-) | tungsten | keep_flagged | Tungsten (WO3) concentrate from the Sangdong mine (South Korea), which reached commercial operation in 2026 and is rampi | https://www.sec.gov/Archives/edgar/data/1670061/000149315226052705/ex99-1.htm |

## Makers by node

### L1 Aeroderivative gas turbines (on-site / behind-the-meter power) (`gt-aeroderivative`)

- Content per parent: Crusoe's 29 LM2500XPRESS units = 'nearly 1 GW' (~34 MW each), so ~30 units per GW. 50 MW-class (LM6000/PE6000): ~20 per GW. Estimate based on sourced unit sizes.
- Constraint: The hot section shares SX/DS castings, coatings and disc forgings with commercial jet engines, which are also at record build rates. GEV aero orders jumped 6x YoY in Q3 2026. Lead times are reported at 24+ months.
- Substitution: Moderate: recip gensets and industrial turbines compete for 10-60 MW blocks. Refurbished cores (ProEnergy) stretch supply.

### L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle) (`gt-heavy-duty`)

- Content per parent: Per GW of load: ~1.5-2.5 H-class units (a 7HA.03 is ~430 MW simple cycle; Doosan DGT6 is 380 MW). Estimate.
- Constraint: Three OEMs hold ~80% of capacity additions. Slots are sold into 2030-2031. Expansion is limited by hot-section castings, rotor forgings and specialty alloys, not by final assembly.
- Substitution: Hard: aeroderivatives, recips and fuel cells fill smaller blocks at higher $/kW. New entrants (Doosan, Chinese OEMs) take years to qualify.

### L1 Small and medium industrial gas turbines and gensets (`gt-industrial-midsize`)

- Content per parent: Titan 130 is ~16.5 MW and Titan 350 ~38 MW, so ~25-60 units per GW. Estimate.
- Constraint: Caterpillar is taking turbine orders into 2030 with no slack. Siemens Energy is lifting medium GT capacity from ~50 to ~80 units/yr. These units use the same castings and forgings base as larger machines.
- Substitution: Moderate: recips and aeroderivatives compete. OEM qualification of hot-section suppliers takes years.

### L1 Heat recovery steam generators (HRSG) and bottoming cycle (`hrsg`)

- Content per parent: 1 HRSG per gas turbine in combined cycle; none in simple cycle.
- Constraint: Steam turbine orders for combined cycle doubled in 2025. The few qualified HRSG fabricators (Korea, US, Europe) face shop-space and welder limits. No hard HRSG lead-time data was found.
- Substitution: Not needed in simple-cycle and aeroderivative plants, which is one reason those are growing.

### L1 Gas reciprocating engine power plants and gensets (`recip-gas-gensets`)

- Content per parent: Wartsila's 790 MW Texas plant uses 42 x 50SG engines (~19 MW each), so ~53 engines per GW. Arithmetic from the source.
- Constraint: Record backlogs, with Caterpillar booking large recips out to 2029. Uses large crankshaft/block castings and forgings but little superalloy. It is relevant mainly as a substitute that relieves turbine demand.
- Substitution: Substitutes for turbines in 10-50 MW blocks. Not a superalloy bottleneck.

### L1 Steam turbines and steam turbine generators for combined-cycle bottoming (`steam-turbine-bottoming`)

- Content per parent: One steam turbine per 1-2 gas turbines in combined cycle (2-on-1 is typical; ODEC Wildcat Point has 2 GTs + 2 HRSGs + 1 ST). None in simple cycle.
- Constraint: Data center projects commission frame units in simple cycle first and later convert to combined cycle by adding HRSGs and steam turbines (Fermi 10-Q). That defers bottoming-cycle demand but adds it later. Steam turbine rotors, last-stage blades and casings draw on the same forgemasters and foundries as gas turbines. No steam-turbine lead time was sourced this run.
- Substitution: Simple-cycle operation avoids it at an efficiency penalty. Recips and aeroderivatives are alternatives.

### L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines (`turbogenerator`)

- Content per parent: 1 per gas turbine, plus 1 per steam turbine in combined cycle.
- Constraint: Generator rotor shafts and retaining rings come from the same small set of heavy forgemasters as turbine rotors. No 2026 generator-specific lead-time data was found, so the constraint is unverified.
- Substitution: OEM-integrated. Independent makers (Brush, Toshiba, BHEL) are alternatives for some frames.

### L2 Hydrodynamic bearings and sealing systems (`bearings-seals`)

- Content per parent: 2-3 journal bearings and 1 thrust bearing per rotor, plus many seal segments. Estimate.
- Constraint: No evidence of an acute constraint was found. Several qualified makers exist. Not researched in depth.
- Substitution: Moderate to easy across qualified vendors.

### L2 Casings, exhaust frames and structural rings (`casings-frames`)

- Content per parent: One set per unit, tens of tonnes for heavy-duty frames. Estimate.
- Constraint: Trade press says turbine plant capacity is constrained by large castings and forgings from a very limited global supplier base. No casing-specific lead time was found.
- Substitution: Moderate: fabrication can replace some castings, with OEM redesign.
- Qualified makers: Only two makers have evidence this run: Howmet (gas turbine rolled rings and castings) and Guizhou Hangyu (rings and forgings with gas turbine LTAs). Heavy steel and ductile-iron casing castings and forgings come from a very limited global base (trade press). Candidates not re-verified this run: Doosan Enerbility, Japan Casting & Forging, Sheffield Forgemasters, Frisa, Wuxi Paike. Estimate: under 10 qualified sources for large heavy-duty casing castings worldwide.
- Concentration: High for large heavy-duty frame castings and forgings (a 'very limited global supplier base' per trade press). Moderate where fabrication can replace castings with OEM redesign.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | United States | NYSE:HWM | unknown | keep_flagged | Leader; Gas Turbines end-market revenue was $349M in Q3 2026 |  |
| Guizhou Hangyu Technology Development Co., Ltd. | China | Shanghai STAR Market:688239 | unknown | keep_flagged | Challenger: a Chinese ring forger whose new LTAs come mainly from gas turbines | supply_agreement Unnamed gas turbine customers 1H 2026 Backlog RMB8.876bn at 1H26 (+48.73%) |

### L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) (`combustion-hardware`)

- Content per parent: Heavy-duty frames have ~12-18 can combustors, each with a liner, transition piece and fuel nozzle set. Aero and industrial units use annular combustors. Estimate.
- Constraint: Fabrication needs certified welders and brazers (reported shortage) and coated superalloy sheet from a concentrated supply base. Fuel nozzles are OEM-specific and partly additively made.
- Substitution: Moderate: several aftermarket fabricators exist, but OEM qualification is required for new units.
- Qualified makers: OEM in-house production dominates new units (GE Vernova, Siemens Energy, MHI). Five independent suppliers have filing or news evidence this run: Woodward, Azad, Doncasters/DPC, Parker (aero nozzles) and CECO (adjacent). Known aftermarket or independent fabricators not re-verified this run: PSM (Hanwha Aerospace), Chromalloy, EthosEnergy, Sulzer. Estimate: fewer than 10 independent suppliers worldwide qualified with the big three OEMs for new-unit combustion parts.
- Concentration: Moderate to high for new units because OEM qualification is required. Fuel and combustion-control systems are concentrated in Woodward (plus Parker in aero nozzles). Independent hot-section and combustion component makers are gaining long-term deals and customer-funded capacity: DPC took $98.0M of capacity reservation fees in 9M 2026, and Azad holds a six-year Siemens Energy contract. Welder and brazer shortages and supply of coated superalloy sheet are the reported constraints.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DPC Holdings PLC (Doncasters) | United Kingdom | NYSE:DPC | [withheld] | keep | Major independent IGT hot-section and combustion component supplier. IGT revenue | capacity_reservation Unnamed OEM customers (aerospace and IGT) 2026 (9M to 2026-09-27) $98.0M capacity reservation fees received in 9M 2026 (FY2025: $10.1M); re |
| Woodward, Inc. | United States | NASDAQ:WWD | unknown | keep | Leader in gas turbine fuel and combustion-control systems. FY2025 power generati |  |
| Azad Engineering Ltd | India | NSE/BSE:AZAD | unknown | keep_flagged | Challenger: a low-cost-country supplier gaining multi-year OEM contracts with Si | supply_agreement Siemens Energy 2025-01 EUR90.1M |
| Parker Hannifin Corp | United States | NYSE:PH | unknown | keep_flagged | Big name; aero fuel nozzle incumbent |  |

### L2 Compressor blades and vanes (`compressor-airfoils`)

- Content per parent: Roughly 1,000-2,000 compressor airfoils per heavy-duty unit. Estimate.
- Constraint: Not superalloy castings, so less acute. Still needs precision forging, 5-axis milling and OEM qualification. Low-cost-country suppliers (India) are taking share under long-term agreements.
- Substitution: Moderate: several qualified forgers and machiners per OEM.
- Qualified makers: Only a few independent suppliers have evidence this run: Azad (GE Vernova, Siemens Energy, BHEL), SIFCO and Crawford United/Komtek (IGT forgings in general). OEMs also make airfoils in-house. Known qualified forgers and machiners not re-verified this run: Leistritz Turbinentechnik, Blades Technology, Hanwha Aerospace, PCC, Doncasters. Estimate: about 8-15 qualified compressor airfoil suppliers worldwide across the three big OEMs.
- Concentration: Moderate. Several qualified forgers and machiners per OEM. Share is moving to low-cost countries (India) under long-term agreements.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Azad Engineering Ltd | India | NSE/BSE:AZAD | unknown | keep_flagged | Challenger: a fast-growing low-cost-country supplier holding long-term agreement | supply_agreement GE Vernova International unknown (reported in upstox article) Rs960 crore; supply_agreement BHEL 2026-10 Rs52.68 crore; supply_agreement Siemen |
| SIFCO Industries, Inc. | United States | NYSE American:SIF | unknown | keep_flagged | Niche small-cap forger |  |

### L2 Gas turbine package content: supply chain kitting, piping, light fabrication (`gt-package-kitting`)

- Content per parent: One kit set per gas turbine package. Estimate.
- Constraint: Low: many fabricators and distributors can do this work. Demand rises with OEM shipments. Value is logistics and inventory management, not scarce capability.
- Substitution: Easy: OEMs can in-source or switch kitters.

### L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished (`hot-section-airfoils`)

- Content per parent: Several hundred cast airfoils per heavy-duty unit across ~4 stages (estimate). They are replaced at each hot-gas-path interval, so the aftermarket adds roughly as much demand again (estimate).
- Constraint: EPRI names hot-section blades and rotor forgings the primary bottlenecks. Howmet says customers' 2031 capacity is sold out and new commitments take ~2 years to become capacity because of equipment lead times. OEM part qualification takes 1-3 years.
- Substitution: Very hard: each design is OEM-specific and qualified part by part. Repair and refurbishment stretch supply. SpaceX and Boom are trying to vertically integrate, but analysts see SpaceX product ~4 years away.
- Qualified makers: About 5-7 merchant makers worldwide are qualified for finished IGT hot-section blades and vanes: Howmet (>50% of IGT blades per its CEO), PCC Airfoils, Doncasters/DPC, CPP (GE Aerospace is acquiring it), Chromalloy (mostly repair and aftermarket; not verified this session), and Yingliu (Siemens Energy's sole China source for F/H-class blades). Azad finishes MHI vane segments. On top of these sit OEM captive shops (MHI Takasago; Doosan in development) and entrants (SpaceX Bastrop). Concentration is very high: by inference from Howmet's stated share, Howmet plus PCC hold well over two-thirds of merchant IGT blade supply (estimate). Customers say capacity is sold out to 2031, and new capacity takes about 2 years. DPC's new 10-year IGT OEM contract, with the customer funding about 80% of the build-out, shows that OEMs are now paying to secure supply.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | [withheld] | keep | Challenger and No. 3 merchant IGT airfoil house (estimate). IGT revenue $144.3M  | supply_agreement Unnamed IGT OEM 2026-09-01 >$200M capacity investment (customer share ~80%); capacity_reservation Specific customers (unnamed) 2026-09-27 $98.0 |
| Jiangsu/Anhui Yingliu Electromechanical (Anhui Yingliu) | China | SSE:603308 | [withheld] | not_checked | Challenger and main Chinese merchant source. Siemens Energy's sole China supplie | other Siemens Energy 2026-04-24 |
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Leader. CEO says >50% of IGT blades. Gas Turbines revenue was $349M in Q3'26 (pe |  |
| PCC Airfoils (Precision Castparts Corp.) | US | subsidiary | unknown | not_checked | Leader, No. 2 in IGT airfoils (estimate). Large, one line. |  |
| Azad Engineering | India | NSE/BSE:AZAD | unknown | keep_flagged | Niche and rising. Single source to MHI for certain hot-section nozzle vane segme | supply_agreement Mitsubishi Heavy Industries 2026-03 Combined contract value USD 156.36M (single blog source; unverified); purchase_order Mitsubishi Heavy Indus |
| Consolidated Precision Products (CPP) | US | private | unknown | keep_flagged | Major casting house; GE is buying it to secure airfoil capacity | customer_investment GE Aerospace 2026-09-08 $11.75bn |
| SpaceX (Bastrop TX turbine blade foundry) | US | private | unknown | not_checked | Entrant; Jefferies sees product ~4 years away |  |

### L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control (`inlet-exhaust-emissions`)

- Content per parent: One inlet system, one exhaust system and (where required) one SCR/CO system per unit.
- Constraint: Order surges at specialists and catalyst lead times. Permitting pressure is rising: the Memphis xAI turbines operated without pollution controls. The constraint is medium, mostly fabrication shop capacity.
- Substitution: Moderate: several fabricators and catalyst makers.
- Qualified makers: CECO Environmental has strong filing evidence. Other makers carried from known_makers but not re-verified this run: Donaldson, Parker Hannifin, Camfil (inlet filtration); Cormetech, Johnson Matthey (SCR/CO catalysts). Estimate: about 10-20 fabricators and catalyst makers globally, of which a handful hold large OEM frame programs.
- Concentration: Moderate. Many fabricators, but large natural-gas-power orders are concentrating at specialists: CECO booked its largest-ever ~$300M order in Q1 2026, Q2 2026 orders of $798.5M (+191%) and a $1.82B backlog. EPA NSPS requires SCR for new large, high-utilization gas turbines (utility 10-K text), so each such unit needs SCR/CO.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| CECO Environmental Corp. | United States | NASDAQ:CECO | unknown | keep | Leader among independent gas turbine exhaust and emissions specialists. Record o | purchase_order Unnamed customer (natural gas power generation) 2026-Q1 ~$300M |

### L2 Load gearboxes and high-speed precision reduction gearing (`precision-gearing`)

- Content per parent: 1 load gearbox per mid-size or aero GT genset where speeds differ. Estimate.
- Constraint: Requires precision grinding and balancing capacity and OEM qualification. Demand is up with midsize turbine orders. Lead time is moderate and alternatives exist.
- Substitution: Moderate: several qualified gear houses globally.
- Qualified makers: Only Broadwind (Brad Foote) has filing and release evidence this run, as a supplier to a leading OEM of midsized natural gas turbines. Established turbo-gear houses not re-verified this run: RENK, Flender, Allen Gears, Philadelphia Gear (Timken), Voith BHS. Estimate: about 6-10 qualified load-gearbox and gear-set suppliers globally.
- Concentration: Moderate: several qualified gear houses, with lead time and precision grinding capacity as the constraint. Broadwind's orders are lumpy: Q3 2026 Gearing orders fell 38% because a large prior-year OEM power-gen order did not repeat. A TVA aeroderivative peaker exhibit confirms one 'gearbox with integral clutch' per unit.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadwind, Inc. (Brad Foote Gear Works) | United States | NASDAQ:BWEN | unknown | keep | Niche micro-cap. A qualified gearing supplier to a leading midsized-GT OEM. Q3 2 | supply_agreement Unnamed leading OEM of midsized natural gas turbines 2025-07 >$6M; purchase_order Unnamed leading OEM of midsized natural gas turbines 2026-03  |

### L2 Rotor wheels, discs, spacers and shafts (finished) (`rotor-wheels-discs-shafts`)

- Content per parent: Heavy-duty rotor: ~4 turbine wheels plus ~15-18 compressor discs/wheels and spacers (estimate). Large discs/spacers weigh 7,500-24,000 lb each (patent).
- Constraint: Wheel forgings take 2-3 years. Only a limited number of facilities worldwide make superalloy turbine-wheel forgings, and they also serve aerospace and defense. The 7FA fleet hitting rotor life limits adds replacement demand.
- Substitution: Very hard: alloy, ingot size and forging route are certified per design. Rotor life extension (MD&A, EthosEnergy) is the only near-term relief.
- Qualified makers: Finished heavy-duty rotor wheels and discs come mostly from OEM in-house machining (GE Vernova, Siemens Energy, MHI, Doosan), supplied with forgings from about 5-8 forgemasters (see large-forgings). Independent alternative-rotor and life-extension suppliers are few, about 2-3 (MD&A, EthosEnergy, Sulzer; only MD&A sourced here). Concentration is very high. The binding step is the superalloy wheel forging (2-3 years), not machining.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MD&A (Mechanical Dynamics & Analysis) | US | private | unknown | not_checked | Niche independent; one of the few non-OEM sources |  |
| PCC (Wyman-Gordon / PCC Forged Products) | US | subsidiary | unknown | not_checked | Leader in large superalloy forgings. Large, one line. |  |

### L3 Ceramic cores and investment shell systems (`ceramic-cores-shell`)

- Content per parent: At least one core per cooled casting, consumed (leached out) every time. Core yield losses multiply demand. Estimate.
- Constraint: Complex IGT cores are large and fragile and need precision injection tooling with long lead times. Foundries are adding core plants (Howmet Morristown and Whitehall, Doncasters Bochum large-core hall by end-2026). Merchant core makers are few. Shell and wax materials are much less constrained.
- Substitution: Hard: core design sets cooling performance. 3D-printed cores (Lithoz) are emerging for low-volume and new designs.
- Qualified makers: Most complex IGT cores are made captive by the big three foundries (Howmet, PCC, Doncasters). Merchant core makers are few, about 2-4 (Morgan Advanced Materials/Certech, CoorsTek, Chromalloy, plus printed-core entrants such as Lithoz). Concentration is very high for large IGT cores. Shell and wax materials (Remet, Ransom & Randolph, Paramelt, Blayson) are less constrained.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DPC Holdings (Doncasters, captive cores) | UK/Germany | NYSE:DPC | [withheld] | not_checked | Captive |  |
| Morgan Advanced Materials (Technical Ceramics / Certech) | UK | LSE:MGAM | unknown | keep_flagged | Leader among merchant core makers (estimate). Small/mid cap; market cap not foun |  |
| Howmet Aerospace (captive cores) | US | NYSE:HWM | unknown | keep | Captive leader |  |
| PCC Airfoils (captive) | US | subsidiary | unknown | not_checked | Captive |  |

### L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal (`chromium-metal-vacuum-grade`)

- Content per parent: About 8-22 wt% Cr in IGT superalloys (GTD-111 ~14%, IN-738 ~16%, Hastelloy X ~22%) and ~20-25% in MCrAlY bond coats. Typical compositions, estimate.
- Constraint: Few Western merchant producers (AMG Chrome UK, Delachaux France). Other supply is Russian and Chinese. All of this is unverified this run. RTX says it is largely dependent on foreign sources for chromium. Carpenter lists chromium among critical raw materials with volatile costs.
- Substitution: None at alloy level. Switching suppliers needs melter and OEM qualification.

### L3 Ceramic matrix composites (SiC/SiC) for hot-section parts (`cmc-components`)

- Content per parent: Not yet in volume heavy-duty IGT. A DOE-backed GE project targets cooled CMC nozzles. Estimate.
- Constraint: Fiber (Hi-Nicalon) and CVI capacity is captive to aerospace. Not a current IGT bottleneck, but a future pull on the same suppliers.
- Substitution: N/A today: superalloys are the incumbent.

### L3 Cobalt (superalloy grade) (`cobalt`)

- Content per parent: About 8-10 wt% in many Ni superalloys and ~50% in cobalt-base vane alloys. Estimate.
- Constraint: DRC export quota (2026 quota ~96,600 t, under half of prior output) pushed prices up. Over half of cobalt in North America goes to superalloys, which cannot easily substitute. The market is large relative to IGT demand, so this is a price risk more than an availability bottleneck.
- Substitution: Hard in vane alloys and bond coats.
- Qualified makers: Roughly 8-12 refineries outside China make superalloy-grade cobalt metal (cathode, rounds, briquettes, powder): Vale Port Colborne and Long Harbour (SEC-confirmed: 973 t + 2,266 t cobalt rounds in 2025), Glencore Nikkelverk and Murrin Murrin, Sumitomo Metal Mining Niihama, Sherritt Fort Saskatchewan, Umicore Kokkola, ERG/Chambishi, and Ambatovy. Several Chinese electrolytic-cobalt producers (Huayou, Jinchuan, GEM, Hanrui, Tengyuan) add to that. Only Vale's figure was verified this session; the rest of the list comes from prior knowledge. US projects such as USSM in Missouri, Electra in Ontario (battery-grade sulfate only) and Cobalt Blue are not yet producing.
- Concentration: Mine supply is very concentrated: the DRC produces about 70% or more (prior knowledge, not re-verified), mostly as hydroxide from CMOC and Glencore. Refining is concentrated in China. Superalloy-grade metal from outside China is a small pool led by Vale, Glencore, SMM, Sherritt and Umicore. As the node says, this is a price risk for IGT (2025 hydroxide prices rose more than 300% per the Cobalt Institute) more than a volume limit. GE Vernova's 10-K lists cobalt among materials it buys from a single supplier, a few suppliers, or one country.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vale Base Metals (Vale S.A.) | Canada (refineries) / Brazil (parent) | NYSE:VALE | unknown | not_checked | Leading non-Chinese producer of refined cobalt metal for alloys |  |
| Glencore | Switzerland | LSE:GLEN | unknown | keep | Leader (one of the top two global cobalt producers) |  |
| CMOC Group | China | HKEX / SSE:3993.HK / 603993.SS | unknown | keep_flagged | Largest cobalt miner by volume (prior knowledge). Its output is feedstock that m |  |
| Eurasian Resources Group (ERG) | Luxembourg / Kazakhstan; operations in DRC and Zambia | private | unknown | not_checked | Major DRC producer |  |
| Umicore | Belgium (Kokkola refinery, Finland) | Euronext Brussels:UMI | unknown | keep_flagged | Major non-Chinese cobalt refiner |  |
| Sumitomo Metal Mining | Japan | TSE:5713 | unknown | keep_flagged | Main Japanese cobalt metal producer |  |
| Sherritt International | Canada | TSX:S | unknown | keep_flagged | Niche Western cobalt refiner and a small-cap. Supply depends on Cuban feed. |  |
| Zhejiang Huayou Cobalt | China | SSE:603799 | unknown | keep_flagged | Leading Chinese cobalt refiner |  |

### L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) (`combustor-sheet-alloys`)

- Content per parent: Tens to hundreds of kg of sheet per combustor set. Estimate.
- Constraint: Supply is concentrated: one low-authority source calls Haynes the originator and primary producer of Hastelloy X. No 2026 shortage reports were found.
- Substitution: Moderate: VDM, Special Metals and ATI make equivalent grades, though OEM drawings call out specific alloys.
- Qualified makers: Two makers confirmed this run: Haynes (Hastelloy X and Haynes 230/282 for IGT combustion parts) and ATI (nickel alloy sheet and strip, energy/gas turbine focus). Others carried from known_makers but not re-verified: VDM Metals (Acerinox) and Special Metals (PCC). Estimate: 4-6 Western qualified cold-rolled sheet producers, plus Japanese and Chinese producers not verified.
- Concentration: High. A low-authority source calls Haynes the originator and primary global producer of Hastelloy X, and two corporate groups (Acerinox: Haynes + VDM; Berkshire/PCC: Special Metals) control much of the Western supply, with ATI as the main independent. No 2026 shortage reports were found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | United States | NYSE:ATI | [withheld] | keep | Major independent producer (big name) |  |
| Haynes International, Inc. | United States | subsidiary | unknown | not_checked | Leader; originator and primary global producer of Hastelloy X (low-authority sou |  |

### L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings (`generator-retaining-rings`)

- Content per parent: 2 retaining rings and 1 rotor forging per turbogenerator. Estimate.
- Constraint: Unverified. The turbogenerator node already says rotor shafts and retaining rings come from the same small set of heavy forgemasters as turbine rotors. SEC full-text search for 'retaining rings' with 'generator' returned 0 hits, and no 2026 lead time was found.
- Substitution: Older 18Mn5Cr rings are obsolete because of stress-corrosion cracking. No practical substitute.

### L3 Hafnium (`hafnium`)

- Content per parent: About 0.1-1.5 wt% in DS/EQ casting alloys. Estimate.
- Constraint: Global output is only 70-75 t/yr from four countries. China has effectively stopped export licences since Oct 2024. Overseas prices reached ~$13,115/kg in Apr 2026 (+140%). GE Vernova cites reliance on a single or small number of suppliers.
- Substitution: Moderate for IGT: Argus says IGT users have more room to substitute than aerospace.
- Qualified makers: Four producing countries (France, US, China, Russia) supply about 70-75 t/yr (Argus). Producers: ATI (US, confirmed in its 10-K); Framatome (France), Chepetsky Mechanical Plant (Russia) and Chinese nuclear-zirconium producers by country attribution. Westinghouse is listed as a possible US producer, not verified. Effectively 4-6 producers worldwide, and only 2 (ATI, Framatome) are freely accessible to Western buyers.
- Concentration: Extreme. Hafnium is a by-product of nuclear-grade zirconium purification, and output cannot respond to price. China has effectively stopped export licences since Oct 2024, and overseas prices rose from ~$5,000/kg to $13,114.75/kg by Apr 2026. GE Vernova's 10-K cites reliance on a single or small number of suppliers for hafnium, and Berkshire/PCC notes hafnium is found in only a few parts of the world. Semiconductor high-k precursors (Entegris) and sputtering materials (Materion) compete for supply.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | United States | NYSE:ATI | unknown | keep | Leader; the only confirmed Western public producer |  |
| Framatome | France | state_owned | unknown | not_checked | One of the few Western producers |  |
| Chepetsky Mechanical Plant (TVEL) | Russia | state_owned | unknown | not_checked | Russian producer; sanctions and access risk |  |
| Chinese hafnium producers (unidentified) | China | unknown | unknown | not_checked | Large domestic supply that is not reaching Western buyers |  |

### L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) (`large-forgings`)

- Content per parent: Large discs/spacers 7,500-24,000 lb each (patent). Aubert & Duval cites a 9,000 kg IN706 spacer.
- Constraint: Few forgemasters worldwide can make these, and the same houses serve aerospace and defense. Lead time for 7FA wheel replacements is 2-3 years. Heavy presses and remelt furnaces take years to add.
- Substitution: Very hard: Alloy 706 was adopted because 718 cannot be made in large enough ingots without segregation.
- Qualified makers: Large superalloy (Alloy 706/718) turbine wheel and spacer forgings come from about 4-6 houses: PCC Wyman-Gordon, ATI Ladish, Aubert & Duval, Saarschmiede, and possibly Japanese producers (unverified). Steel rotor and generator shafts come from about 5-7 (JSW, JCFC, Doosan, Kobe Steel, Saarschmiede, BOHLER/Buderus, China Erzhong/CFHI). Small US forgers (Komtek, SIFCO) make smaller IGT forgings, not large wheels. Concentration is very high, and 2-3-year lead times for 7FA wheels confirm it.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. (ATI Ladish / Forged Products) | US | NYSE:ATI | unknown | keep | Leader. Large, one line. |  |
| PCC Wyman-Gordon | US/UK | subsidiary | unknown | not_checked | Leader. Large, one line. |  |
| Aubert & Duval | France | private | unknown | not_checked | Leader in Europe |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | keep_flagged | Leader in large steel forgings |  |
| SIFCO Industries | US | NYSE American:SIF | unknown | keep | Niche micro-cap |  |
| PTC Industries / Aerolloy | India | NSE:PTCIL | unknown | keep_flagged | Entrant |  |
| Howmet Aerospace (rolled rings) | US | NYSE:HWM | unknown | keep | Leader in rings. Large, one line. |  |

### L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings (`mcraly-bond-coats`)

- Content per parent: 0.1-0.3 mm bond coat per coated airfoil. Estimate.
- Constraint: Powder atomization capacity is adequate. The bottleneck is OEM-qualified coating lines and the Co and Y content. Medium constraint.
- Substitution: Moderate: several qualified powder makers. Coating processes are qualified per part.
- Qualified makers: MCrAlY powders: about 4-6 qualified Western suppliers (Oerlikon Metco, Linde AMT/Praxair, Höganäs, Sandvik Osprey, possibly Fujimi), plus Chinese makers (BGRIMM and AECC institutes). Diffusion and Pt-aluminide coatings: done mostly in-house by OEMs and casting houses (Howmet, PCC, Doncasters, GE, Siemens Energy, MHI), plus roughly 5-10 independent approved lines (Chromalloy, Linde AMT, Sulzer, Turbocoating, Liburdi, IHI Ionbond as a CVD service provider). This is an estimate. The only SEC-verified coater is Howmet.
- Concentration: Moderate. Powder is a small oligopoly led by Oerlikon Metco and Linde AMT/Praxair. The binding constraint is OEM-qualified coating lines and the cobalt and yttrium content. SEC full-text search found no filer using 'MCrAlY' or 'aluminide coating', which confirms these are mostly non-SEC, non-US or captive businesses.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | not_checked | Leader in thermal-spray materials |  |
| Linde Advanced Material Technologies (formerly Praxair Surface Technologies) | USA | NYSE:LIN | unknown | not_checked | Leader. Inside Linde it is a small business whose growth is driving the 'Other'  |  |
| Höganäs | Sweden | private | unknown | not_checked | Challenger |  |
| Sandvik Osprey | UK / Sweden | Nasdaq Stockholm:SAND | unknown | not_checked | Niche |  |
| Chromalloy | USA | private | unknown | not_checked | Leading independent coater and repairer (~$1bn business across aviation, IGT and |  |
| Howmet Aerospace | USA | NYSE:HWM | unknown | keep | Captive. Holds over 50% of gas turbine castings (per parallel research notes). |  |
| Castolin Eutectic | Germany/UK | private | unknown | not_checked | Niche approved coating shop |  |
| IHI Ionbond | Switzerland/Japan | TSE:7013 | unknown | not_checked | Niche equipment and service provider |  |
| Fujimi Incorporated | Japan | TSE:5384 | unknown | keep_flagged | Niche (Japanese small/mid-cap) |  |

### L3 Rhenium (metal pellets, ammonium perrhenate) (`rhenium`)

- Content per parent: About 3 wt% in 2nd-generation SX alloys (CMSX-4, Rene N5, PWA1484) and ~6% in 3rd generation. Many IGT DS/EQ alloys are Re-free. Typical composition, estimate.
- Constraint: Pure by-product, so supply cannot respond to price. Molymet (~40 t/yr nameplate) dominates primary output. Prices rose ~90% in 2025. Recycling of blade scrap is the main swing source.
- Substitution: Hard in SX alloys. Re-lean alloys exist but need requalification.
- Qualified makers: Primary rhenium comes from a handful of molybdenite roasters: Molymet (dominant, ~40 t/yr nameplate), Centerra's Langeloth (US), KGHM (Poland), and state producers in Kazakhstan and Uzbekistan (unverified). Recycling of superalloy scrap (Heraeus, H.C. Starck, Maritime House and others) is the swing source. Concentration is very high: by-product supply cannot respond to price, and the 2025 price rose ~90%.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Molymet (Molibdenos y Metales) | Chile | Santiago:MOLYMET | unknown | keep | Leader, the largest primary producer (~40 t/yr nameplate) | mou Maritime House (private, Canada) |
| Centerra Gold (Langeloth Metallurgical Facility) | Canada (facility in Pennsylvania, US) | TSX / NYSE:CG / CGAU | unknown | keep_flagged | Niche. Likely the only US-based primary rhenium roaster (estimate). Rhenium is a |  |
| Maritime House | Canada | private | unknown | keep_flagged | Niche | mou Molymet |

### L3 Seamless rolled rings (superalloy, titanium, steel) (`seamless-rolled-rings`)

- Content per parent: Multiple rings per unit. Estimate.
- Constraint: Large superalloy rings need ring mills and heat-treat capacity shared with jet engines. Chinese ring forgers report gas turbine LTAs driving backlog growth.
- Substitution: Moderate: more makers than for wheel forgings, but OEM qualification is still needed.
- Qualified makers: Two makers have direct gas turbine evidence (Howmet, Guizhou Hangyu). PCC (Berkshire) has IGT product growth evidence, but rings are not confirmed this run. Others carried from known_makers but not re-verified: Carlton Forge Works (PCC), Frisa, Rotek, Wuxi Paike, Taewoong. Estimate: about 6-10 qualified large superalloy ring makers globally for GT.
- Concentration: Moderate to high for large superalloy rings, because ring mills and heat-treat capacity are shared with jet engines. Chinese ring forgers (Hangyu) are winning gas turbine LTAs, with backlog up 48.7% year on year.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | United States | NYSE:HWM | unknown | keep | Leader (big name); Gas Turbines revenue $349M in Q3 2026 |  |
| Guizhou Hangyu Technology Development Co., Ltd. | China | Shanghai STAR Market:688239 | unknown | keep_flagged | Challenger; new LTAs mainly from gas turbines; backlog RMB8.876bn at 1H 2026 (+4 | supply_agreement Unnamed gas turbine customers 1H 2026 unknown |
| Precision Castparts Corp. (incl. Carlton Forge Works) | United States | subsidiary | unknown | not_checked | Leader (big name) |  |

### L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) (`superalloy-master-alloy`)

- Content per parent: Casting master alloy: several kg per kg of finished blade (gates, risers, scrap). Revert is recycled. Estimate.
- Constraint: Few qualified melters. New VIM/VAR capacity arrives late 2027-2030 (Argus). A market report claims fewer than a dozen qualified VAR facilities and >52-week lead times for popular grades (low-confidence). Inputs include Re, Hf, Co and Ta with concentrated supply.
- Substitution: Hard: alloy chemistry is qualified per part. Melters cannot switch customers between grades quickly.
- Qualified makers: About 6-10 qualified VIM master-alloy and wrought-ingot melters serve IGT in the West: PCC Special Metals/Cannon-Muskegon, ATI, Carpenter, Doncasters (captive plus merchant), Haynes/VDM, Aubert & Duval, and Japanese makers (Daido, Proterial). India adds PTC/Aerolloy and MIDHANI; China adds Gaona, Fushun and WST. Cast-grade master alloy for IGT airfoils is concentrated in PCC (Cannon-Muskegon) plus captive melting at Howmet and Doncasters. New VIM/VAR capacity lands late 2027-2030.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | US | NYSE:ATI | unknown | keep | Leader. Large, one line. |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep | Niche merchant cast-grade melter |  |
| PCC (Special Metals / Cannon-Muskegon) | US | subsidiary | unknown | not_checked | Leader. Large, one line. |  |
| PTC Industries / Aerolloy Technologies | India | NSE:PTCIL | unknown | keep_flagged | Niche Indian entrant |  |
| Carpenter Technology Corporation | United States | NYSE:CRS | unknown | keep | One of roughly [withheld] Western premium nickel and cobalt alloy melters servin |  |

### L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings (`sx-ds-eq-castings`)

- Content per parent: One casting per airfoil or vane segment. Pour weight is several times finished weight. Yields on large SX IGT blades are low (estimate).
- Constraint: Very few qualified foundries; Howmet holds >50% of IGT blades. New furnace capacity takes 2+ years. OEM part qualification takes 1-3 years. Aerospace competes for the same foundries. GE Aerospace is buying CPP ($11.75bn) to secure airfoils. SpaceX and Boom are building captive foundries.
- Substitution: Very hard: process and alloy are qualified per part number. Chinese and Indian foundries (Yingliu, PTC/Aerolloy) are the main new sources.
- Qualified makers: Roughly 5-6 Western foundries are qualified for large IGT DS/SX/EQ airfoil castings: Howmet, PCC Airfoils, Doncasters, CPP, and Chromalloy (unverified). Add 1-2 Chinese (Yingliu, possibly others) and 1 Indian challenger (PTC/Aerolloy), plus MHI captive. Howmet holds >50% of IGT blades, so the top two likely exceed 70% (estimate). Entrants (SpaceX, Boom, Rangeview, HD Hyundai Marine Engine with Doosan) are years from qualified volume.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | [withheld] | keep | Challenger, No. 3 merchant (estimate). Mid-cap ~[withheld]. | customer_investment Unnamed IGT OEM 2026-09-01 [withheld] of a >[withheld] project |
| Anhui Yingliu Electromechanical | China | SSE:603308 | [withheld] | not_checked | Challenger; sole China source for Siemens Energy F/H blades |  |
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Leader, >50% of IGT blades |  |
| PCC Airfoils | US | subsidiary | unknown | not_checked | Leader, No. 2 (estimate) |  |
| Consolidated Precision Products (CPP) | US | private | unknown | keep_flagged | Major casting house | customer_investment GE Aerospace 2026-09-08 $11.75bn |
| PTC Industries / Aerolloy Technologies | India | NSE:PTCIL | unknown | keep_flagged | Niche Indian entrant and challenger. IGT qualification status not confirmed. |  |
| Rangeview (private) | US | private | unknown | not_checked | Entrant |  |
| SpaceX (Bastrop TX foundry) | US | private | unknown | not_checked | Entrant (~4 years from product per Jefferies) |  |

### L3 Tantalum metal (superalloy grade) (`tantalum`)

- Content per parent: About 6-9 wt% Ta in 2nd/3rd-generation SX alloys (CMSX-4 ~6.5%, PWA 1484 ~8.7%, Rene N5 ~6.5%) and ~1-4% in many DS/EQ IGT alloys. Typical compositions, estimate.
- Constraint: Mine supply is concentrated in central Africa (DRC and Rwanda, under conflict-mineral rules), with by-product output in Brazil and Australia. PCC (Berkshire 10-K) says tantalum is among metals 'found in only a few parts of the world'. RTX says it is 'largely dependent upon foreign sources' for tantalum. No 2026 tantalum shortage specific to superalloys was quantified this run.
- Substitution: None inside a qualified SX alloy. Some IGT DS/EQ alloys use less Ta.

### L3 Tungsten (APT, tungsten metal powder) for superalloy melting (`tungsten`)

- Content per parent: Roughly 2-10 wt% W in common IGT casting and SX alloys (IN-738 ~2.6%, GTD-111 ~3.8%, CMSX-4 ~6%, Mar-M247 ~10%). Typical compositions, estimate.
- Constraint: China supplies most tungsten and imposed export controls on tungsten products in Feb 2025. APT rose from US$330/MTU (Jan 2025) to US$862.5 (end-2025) and about US$2,250/MTU (13 Mar 2026), per Almonty's AIF. Ex-China mine supply is thin (Sangdong ramping to Phase I, Panasqueira). Superalloys are a small share of tungsten demand, so this is mainly a cost and China-dependence risk. No turbine-part delivery shortage was reported.
- Substitution: None inside a qualified alloy, because OEM alloy specs fix the W content. Recycling of superalloy revert recovers some W.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Almonty Industries Inc. | Canada (HQ Toronto; operations South Korea and Portugal) | NASDAQ:ALM | unknown | keep_flagged | One of very few ex-China tungsten concentrate sources at scale. It is two proces | supply_agreement Global Tungsten & Powders Corp. / Plansee Holding AG 2020-12-04 |

### L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot (`yttria-ysz-powder`)

- Content per parent: About 7-8 wt% Y2O3 in YSZ. TBC is 0.2-1 mm thick on IGT hot parts. Estimate.
- Constraint: China controls nearly all yttrium and has restricted exports since Apr 2025. Y oxide exports to the US fell to 0 t in May-Jun 2026. European prices are up ~4,400% and ex-China prices are ~$1,150/kg vs ~$9 in China. Two North American coating firms paused production, and GE Vernova said yttrium is a 'daily focus'. Lynas yttrium output is not due until 2028.
- Substitution: Hard: alternatives (gadolinium zirconate, ceria) perform worse or need requalification. Recycling of overspray helps at the margin.
- Qualified makers: Yttrium oxide feed is almost entirely Chinese and export-restricted (China's Y oxide exports to the US were 0 t in May-Jun 2026). Ex-China separated yttrium in 2026 is close to zero; ReElement (~200 t/yr from Dec 2026), USAR/LCM and Lynas (2028) are ramping. Qualified YSZ TBC powder makers are about 4-6 (Oerlikon Metco, Saint-Gobain, Höganäs, Treibacher, Linde/Praxair, plus Japanese and Chinese makers; most unverified here). The bottleneck is the Y oxide feed, not powder processing.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | keep_flagged | Leader in thermal spray materials |  |
| ReElement Technologies | US | private | unknown | not_checked | Entrant, ex-China |  |
| USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) | United States (mine in Brazil, metals plant in UK) | NASDAQ:USAR | unknown | keep_flagged | Upgrade of an existing not_checked entry. It is one of the first ex-China source | supply_agreement US SIIE, LLC 2026-11 |

### L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling (`airfoil-machining`)

- Content per parent: Hundreds of cooling holes per hot-section blade. Each blade passes several grinding and drilling ops. Estimate.
- Constraint: Machine builders are specialized (Swiss, German, Japanese). No 2026 lead-time data was found. Moderate constraint, with labor and programming time as factors.
- Substitution: Moderate: machining centers with grinding heads replace some creep-feed grinders.
- Qualified makers: About 10-15 specialist builders serve this step. Creep-feed and blade grinding: United Grinding (Blohm, Mägerle), Danobat, Elb-Schliff and Okamoto. Cooling-hole EDM and laser: GF Machining Solutions, Makino, Sodick, Winbro, TRUMPF and DMG Mori Lasertec. ECM/PECM: EMAG PEMTec and Voxel. 5-axis blade milling: Starrag, Liechti and Makino. Estimate. Approvals are per part and per process at the casting house.
- Concentration: Moderate. Each process is dominated by 2-4 Swiss, German or Japanese builders. No 2026 lead-time data was found this session. Ownership note to verify: GF Machining Solutions may have been sold to United Grinding Group (prior knowledge, unverified), which would concentrate grinding and EDM under one private owner.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| United Grinding Group (Blohm, Mägerle, Liechti, Studer) | Switzerland/Germany | private | unknown | not_checked | Leader |  |
| Makino Milling Machine | Japan | TSE:6135 | unknown | keep_flagged | Leader in machining-center grinding of nickel blades |  |
| Starrag Group | Switzerland | SIX:STGN | unknown | keep_flagged | Leader niche in blade milling (small-cap) |  |
| Okamoto Machine Tool Works | Japan | TSE:6125 | unknown | keep_flagged | Niche (small-cap) |  |
| Sodick | Japan | TSE:6143 | unknown | keep_flagged | Challenger (small-cap) |  |
| GF Machining Solutions | Switzerland | subsidiary | unknown | not_checked | Leader in EDM |  |
| Danobat | Spain | private | unknown | not_checked | Challenger |  |
| Winbro Group Technologies | UK | private | unknown | not_checked | Specialist leader in cooling-hole drilling cells |  |
| TRUMPF | Germany | private | unknown | not_checked | Challenger |  |
| EMAG (PEMTec) | Germany | private | unknown | not_checked | Niche |  |

### L4 Ceramic core injection tooling and additive core printers (`core-tooling-am`)

- Content per parent: One die set per core design per cavity. AM is economic below ~1,900 cores per design (MIT thesis).
- Constraint: Specialist die makers have long lead times on new designs. Printing shortens new-design lead time and is being adopted by entrants (Boom) and Safran.
- Substitution: Moderate: AM substitutes for tooling at low volumes.
- Qualified makers: Ceramic AM printers proven for SX/DS casting cores: Lithoz is the clear leader (bought by Boom; Safran uses AM cores). Challengers are 3DCeram Sinto, Prodways, Tethon 3D, Admatec (Nano Dimension) and XJet, plus Chinese makers such as Porimy and Beijing Ten Dimensions (unverified this session). Core injection dies are made mostly in captive tool rooms (Howmet, PCC, Doncasters) and small private shops. MPI is a known maker of core and wax injection presses. Estimate.
- Concentration: Lithoz has a dominant position in lithography-based ceramic manufacturing for cores. Tooling is fragmented and captive. The MIT thesis puts AM breakeven below about 1,900 cores per design. AM therefore substitutes for tooling on new and low-volume designs, which is where new entrants such as Boom are using it.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lithoz | Austria | private | unknown | keep | Leader | purchase_order Boom Supersonic 2026-11 |
| Tethon 3D | USA | private | unknown | not_checked | Niche |  |
| Prodways Group | France | Euronext Paris:PWG | unknown | keep_flagged | Niche (micro/small-cap) |  |
| 3DCeram Sinto | France/Japan | TSE:6339 | unknown | not_checked | Challenger |  |
| XJet | Israel | private | unknown | not_checked | Niche |  |
| MPI Incorporated | USA | private | unknown | not_checked | Niche (core injection equipment) |  |

### L4 EB-PVD thermal barrier coating systems (`eb-pvd-coaters`)

- Content per parent: An ALD XXL coater handles up to 200,000 blades/yr. A few coaters serve each major foundry or coater. Vendor figure.
- Constraint: Effectively two Western builders (ALD and Von Ardenne). Systems are custom and long-lead. AMG cites strong turbine blade coating furnace orders. Middle East project delays show supply-chain fragility for long-lead packages.
- Substitution: Hard for rotating blades. APS TBC is an alternative for vanes and combustors.
- Qualified makers: Two production-scale Western builders found: ALD Vacuum Technologies (AMG) and VON ARDENNE. The E.O. Paton institute in Ukraine is a historical designer of EB-PVD units, but its current commercial supply is unknown. Consarc (Inductotherm group) built at least one custom R&D unit. No named Chinese, Japanese, Korean or Indian builder of production coaters was found; their EB-PVD work appears as captive or institute use (AECC BIAM in China, ARCI/DMRL in India, TUBITAK MAM in Turkey).
- Concentration: Very high: effectively a duopoly (ALD, VON ARDENNE) for production coaters. ALD calls itself the global leader in EB technology for turbine blade coating (company claim). Coaters are run captively by coating houses and OEMs. Honeywell Greer SC added 2 EBPVD coaters in 2019 plus a third by mid-2020 for about $50M (https://www.honeywellaerospace.com/us/en/about-us/press-release/2019/06/honeywell-expands-capabilities-for-growing-coatings-business). Linde AMT (PG Technologies) sells EB-PVD TBC services (https://linde-amt.com/about-us/pg-technologies/services-and-capabilities). Research units exist at DLR (150 kW), UCSB (Consarc-built), ARCI Hyderabad, AECC BIAM and TUBITAK MAM. Substitute: Oerlikon Metco positions suspension plasma spray as a lower-capital alternative to EB-PVD for vanes and blades.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | [withheld] | not_checked | Leader. Self-described global leader in EB technology for turbine blade coating  |  |
| VON ARDENNE GmbH | Germany | private | unknown | not_checked | Challenger. It is the only other Western catalogue vendor of production EB-PVD T |  |
| E.O. Paton Electric Welding Institute - International Center for Electron Beam Technologies (ICEBT) | Ukraine | state_owned | unknown | not_checked | Niche/historical. An early developer of EB-PVD. Whether it sells production coat |  |
| Consarc Corporation | United States | private | unknown | not_checked | Niche (R&D units) |  |
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX Swiss Exchange:OERL | unknown | not_checked | Substitute technology supplier |  |

### L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines (`forging-presses-ring-mills`)

- Content per parent: Each wheel or shaft forging needs press time on a large press. Few presses can make the largest frame-turbine wheels. Estimate.
- Constraint: Multi-year build and commissioning. Very few heavy presses worldwide. Expansions are underway (JSW manipulator and remelting at Muroran, PTC 4,500/5,100 t press, P&W $200M forging in Georgia).
- Substitution: Very hard for the largest parts.
- Qualified makers: About 8-12 builders of heavy (10,000 t+) open- and closed-die presses, manipulators and radial-axial ring mills. West: SMS group (incl. ring rolling), Siempelkamp, Schuler/Andritz, Lasco, Danieli, Dango & Dienenthal (manipulators). Japan: Kobe Steel. China: China Erzhong, CITIC Heavy Industries, CFHI and Taiyuan Heavy, mostly serving the domestic market. Park-Ohio (Ajax-CECO-Erie Press) builds and services mechanical forging presses in North America. Estimate.
- Concentration: Very concentrated at the largest sizes. Only a handful of presses worldwide can forge the largest frame-turbine wheels, and new presses take years to build and commission. Users are adding capacity: JSW is adding a forging manipulator and remelting at Muroran (July 2026 filing), PTC/Aerolloy is commissioning a 4,500/5,100 t press, and P&W is spending $200M on forging in Georgia. That demand is the order pipeline for these builders.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings (Ajax-CECO-Erie Press, Ajax Tocco) | USA | NASDAQ:PKOH | unknown | not_checked | Niche (North American mechanical press builder and service). Not a builder of th |  |
| SMS group | Germany | private | unknown | not_checked | Leader |  |
| Siempelkamp | Germany | private | unknown | not_checked | Leader in very large presses |  |
| Schuler (Andritz) | Germany/Austria | Vienna:ANDR | unknown | not_checked | Challenger |  |
| Lasco Umformtechnik | Germany | private | unknown | not_checked | Niche |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Niche builder (large-cap) |  |
| Danieli | Italy | Borsa Italiana:DAN | unknown | keep_flagged | Challenger |  |
| Dango & Dienenthal | Germany | private | unknown | not_checked | Leader niche in manipulators |  |

### L4 Hot isostatic pressing (HIP) presses and services (`hip-services`)

- Content per parent: Most hot-section castings are HIPed once. Estimate.
- Constraint: Large vessels take long to build. Service capacity is being added for IGT (Bodycote Magny-Cours, Haag-Winden, London OH, Greenville SC). Medium constraint.
- Substitution: Moderate: captive HIP at large foundries.
- Qualified makers: Builders of large production HIP presses: about 4-6 (Quintus, Kobe Steel/Kobelco, EPSI, American Isostatic Presses, plus Chinese makers such as CISRI's Gangyan Haopu, unverified). Toll HIP for IGT castings: Bodycote is dominant (over 50 vessels). Kittyhawk, EPSI and AIP offer services, and Howmet, PCC and Doncasters run captive HIP. Estimate.
- Concentration: Concentrated. Bodycote leads toll HIP and is adding IGT-focused vessels at Magny-Cours (by end-2026) and London, Ohio (about a $20M vessel). Quintus and Kobelco dominate large-press supply. Ownership is consolidating: Veritas Capital, which owns Chromalloy (an IGT coater and repairer), agreed to buy Bodycote for GBP 1.65bn.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Bodycote | UK | LSE:BOY | unknown | keep_flagged | Leader | other Veritas Capital (also owner of Chromalloy) 2026-09 GBP 1.65bn |
| Quintus Technologies | Sweden | private | unknown | not_checked | Leader in HIP equipment |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Leader in HIP equipment (with Quintus) |  |
| EPSI (Engineered Pressure Systems International) | Belgium/USA | private | unknown | not_checked | Challenger |  |
| American Isostatic Presses (AIP) | USA | private | unknown | not_checked | Niche |  |
| Kittyhawk | USA | private | unknown | not_checked | Niche |  |

### L4 Hot-gas-path repair, refurbishment and rotor life extension shops (`hot-gas-path-repair`)

- Content per parent: Each repair cycle avoids a new set of airfoils. Repair intervals are ~24-32k hours. Estimate.
- Constraint: OEM-licensed repair capacity, certified welders and coating lines are short. Operators face compressed outage windows. Delays in new blade deliveries push operators toward repair.
- Substitution: It is itself the substitute for new parts. OEM-proprietary repairs limit independent shops on H-class.
- Qualified makers: Independent shops that can repair F-class hot-gas-path parts: roughly 6-10 globally (Chromalloy, Sulzer, EthosEnergy, PSM/Hanwha, MD&A, Liburdi, Allied Power Group, plus KEPCO KPS in Korea and BHEL in India). OEM networks (GE Vernova, Siemens Energy, MHI, Ansaldo, Doosan) hold most H-class and HA repairs because their repairs are proprietary. Estimate.
- Concentration: OEMs dominate, and independents are limited by proprietary designs on H-class. Capacity is tight: outage windows are compressed in 2026 (PSM), delays in new blades push operators to repair (POWER), and Chromalloy aims to roughly double in 3-5 years. Chromalloy's owner Veritas is also buying Bodycote (HIP and heat treat).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chromalloy | USA | private | unknown | not_checked | Leading independent (~$1bn revenue across aviation, IGT and defense; targeting a |  |
| Sulzer | Switzerland | SIX:SUN | unknown | keep | Leading independent |  |
| PSM (Power Systems Mfg.) | USA/Korea | KRX:012450 | unknown | not_checked | Independent challenger |  |
| GE Vernova | USA | NYSE:GEV | unknown | keep | Leader (OEM) |  |
| EthosEnergy | USA/UK | private | unknown | not_checked | Independent challenger |  |
| MD&A (Mechanical Dynamics & Analysis) | USA | private | unknown | not_checked | Independent niche |  |
| Liburdi | Canada | private | unknown | not_checked | Independent niche |  |
| KEPCO KPS | Korea | KRX:051600 | unknown | keep_flagged | Korean domestic leader (mid-cap); possibly overlooked |  |
| Siemens Energy and Mitsubishi Heavy Industries service networks | Germany / Japan | XETRA / TSE:ENR / 7011 | unknown | keep_flagged | Leader (OEM) |  |

### L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection (`ndt-ct-inspection`)

- Content per parent: 100% inspection of rotating parts and castings. Estimate.
- Constraint: Low: equipment makers report soft industrial demand (Comet X-ray systems -4.4% in 2025). The constraint is certified inspectors, not equipment.
- Substitution: Easy to moderate.

### L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) (`thermal-spray-equipment`)

- Content per parent: Every hot-section and combustion part is coated, and recoated at each repair. Estimate.
- Constraint: OEM-approved coating shops are limited. Coating materials (yttria) are the acute constraint more than the guns themselves.
- Substitution: Moderate: several equipment makers. Shop approvals are per OEM.
- Qualified makers: Equipment: about 6-9 makers of production plasma, HVOF and LPPS systems used on IGT parts. Oerlikon Metco and Linde AMT/Praxair dominate. GTV, Progressive Surface, Metallisation, Flame Spray Technologies, Northwest Mettech and Kermetico are smaller. OEM-approved IGT coating shops are the OEMs' in-house lines plus an estimated 10-20 independent shops worldwide (Chromalloy, Linde AMT, Sulzer, Castolin, EthosEnergy, Liburdi, Turbocoating, Curtiss-Wright Surface Technologies). Estimate.
- Concentration: Equipment is a duopoly at the top (Oerlikon Metco, Praxair/Linde AMT). Shop approvals are per OEM and per part, which limits capacity more than the guns do. Coating materials, especially yttria, are the acute constraint. SEC full-text search found almost no filers using 'thermal spray', so most of this capacity is private or non-US.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | not_checked | Leader |  |
| Linde Advanced Material Technologies (Praxair Surface Technologies) | USA | NYSE:LIN | unknown | not_checked | Leader |  |
| Castolin Eutectic | Germany/UK | private | unknown | not_checked | Niche approved shop |  |
| GTV Verschleissschutz | Germany | private | unknown | not_checked | Challenger |  |
| Progressive Surface | USA | private | unknown | not_checked | Challenger |  |
| Tocalo | Japan | TSE:3433 | unknown | keep_flagged | Leading Japanese thermal-spray service company (small/mid-cap) |  |
| Curtiss-Wright Surface Technologies | USA | NYSE:CW | unknown | not_checked | Niche |  |
| Metallisation Ltd | UK | private | unknown | not_checked | Niche |  |
| Northwest Mettech | Canada | private | unknown | not_checked | Niche |  |

### L4 Vacuum heat-treatment, solutioning and brazing furnaces (`vacuum-heat-treat-braze`)

- Content per parent: Every casting and coated part passes through several vacuum thermal cycles. Estimate.
- Constraint: Builders report record shipments and bookings for energy and aerospace. Large-format furnaces for IGT parts have longer lead times (not quantified).
- Substitution: Moderate: several qualified builders.
- Qualified makers: About 8-10 Western builders of large high-vacuum HPGQ heat-treat and braze furnaces used for IGT and aero castings: Ipsen, SECO/WARWICK, ALD (AMG), TAV, Solar Manufacturing, ECM, PVA TePla, G-M Enterprises and Vac Aero. Japan adds IHI, Chugai Ro and Ulvac. China adds BRIMET Huaxiang and Hunan Dingli/ACME, which serve its domestic market. This is an estimate. Only SECO/WARWICK, Ipsen and AMG have 2026 order evidence.
- Concentration: Moderately concentrated. Ipsen and SECO/WARWICK lead in aerospace and energy vacuum furnaces, ALD is strong in turbine-blade coating and heat-treat furnaces, and the rest are niche. SECO/WARWICK is an unusual listed small-cap (about [withheld]) with direct, repeated gas-turbine-component orders. Toll services (Bodycote, Solar Atmospheres, Vac Aero, Aalberts) add capacity.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland (US subsidiaries SECO/WARWICK Corp. and Retech Systems) | Warsaw Stock Exchange:SWG | [withheld] | keep | Challenger to leader in vacuum heat treatment; repeat supplier to a global energ | purchase_order Unnamed partner producing gas turbine components ('global energy technology leader') 2026-08-26; purchase_order Unnamed Japanese high-tech manufa |
| Ipsen | Germany/USA | private | unknown | not_checked | Leader. Record US shipments. |  |
| ALD Vacuum Technologies (AMG Engineering) | Germany/Netherlands | Euronext Amsterdam:AMG | unknown | not_checked | Leader in turbine-blade coating and vacuum metallurgy furnaces |  |
| PVA TePla | Germany | XETRA:TPE | unknown | keep_flagged | Niche in this node |  |
| TAV Vacuum Furnaces | Italy | private | unknown | not_checked | Challenger |  |
| Solar Manufacturing | USA | private | unknown | not_checked | Challenger (US) |  |
| ECM Technologies | France | private | unknown | not_checked | Niche |  |
| Chugai Ro | Japan | TSE:1964 | unknown | keep_flagged | Niche (Japanese small-cap) |  |
| Vac Aero International | Canada | private | unknown | not_checked | Niche |  |
| Bodycote | UK | LSE:BOY | unknown | keep_flagged | Leading service provider (being acquired by Veritas Capital) |  |

### L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces (`vacuum-melting-casting-furnaces`)

- Content per parent: Each foundry casting line needs several DS/SX furnaces. Throughput per furnace is a handful of molds per shift (estimate).
- Constraint: Very few qualified builders. Howmet says new capacity committed now arrives ~2 years later because of equipment lead times. Builder backlogs are elevated (AMG Engineering $370M).
- Substitution: Hard: process recipes are qualified to specific furnace designs.
- Qualified makers: About 4-6 builders are qualified for DS/SX casting, VIM, VAR and ESR furnaces: ALD (AMG) is the leader in DS/SX and EB-PVD coaters; Retech (SECO/WARWICK), Consarc (Inductotherm), INTECO (ESR/VAR) and Centorr serve niches; Chinese domestic builders serve China. Concentration is high; builder backlogs are elevated (AMG Engineering $370M), and equipment lead times put ~2 years between commitment and capacity.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Retech Systems (SECO/WARWICK) | US (parent Poland) | subsidiary | [withheld] | keep | Challenger | purchase_order Unnamed customer serving the power generation turbine industry |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep | Leader | purchase_order Various (unnamed) turbine blade casting and coating customers 2025 $317M intake (2025) |
| Centorr Vacuum Industries | US | private | unknown | not_checked | Niche |  |

## Bottleneck hypotheses

Written in the form: demand in units, content per unit, number of qualified makers, then one candidate with its market cap, capacity and agreements. The top three by rank were each given to a skeptic told to refute them. A refuted hypothesis is kept as a record of what does not hold.

### 1. gt-h1-dpc-igt-airfoil-castings: survived skeptic (confidence medium); evidence high

Global heavy-duty gas turbine production is expected to increase. GE Vernova shipped 54 heavy-duty units in 2025 (10-K) and plans 70-80 a year from 2026 (oilprice). Siemens Energy is lifting medium-GT capacity from ~50 to ~80 units a year. GE Vernova, Siemens Energy and MHI together are adding ~28 GW a year of capacity by 2030 (Guosen). Each heavy-duty unit requires several hundred DS/SX/EQ cast blades and vanes, plus roughly another set at each hot-gas-path interval (estimate, no source). Only about 5-7 merchant foundries are qualified for large IGT airfoils, and Howmet alone holds more than 50% of IGT blades (Howmet CEO). One of them, DPC Holdings / Doncasters (NYSE:DPC), has a market cap of ~[withheld] (2026-11-06). It is adding capacity: Bochum large-core hall by end-2026, automated shell line mid-2027, and an Auburn, AL superalloy plant under construction. It signed a minimum 10-year contract with an IGT OEM from 2026-09-01 for some of the 'largest and most complex DS/SX IGT blade and vane castings in the world'. The customer pays ~80% of the Bochum capex, and the deal is expected to add more than $100M of revenue at full run rate by 2030/31. DPC also received $98.0M of capacity reservation fees in 9M 2026 (RPO $199.1M).

- Path: L0 > gt-heavy-duty > hot-section-airfoils > sx-ds-eq-castings
- Demand: GE Vernova heavy-duty gas turbine orders were 135 units in 9M 2026 vs 69, while sales were 47 vs 44. Orders are running at 2.9x shipments (derived), so output, not demand, is binding. Heavy-duty sales were 54 in 2025, 48 in 2024 and 58 in 2023. Plan: 70-80 heavy-duty units a year from 2026 vs 55 before. Siemens Energy took a record 42 GW of GT orders in FY2026, with medium-GT capacity rising from 50 to 80 units a year. MHI plans to double GT capacity vs FY2024 by FY2030. (sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm | 'Orders in units ... Heavy-Duty Gas Turbines 55 20 135 69 ... Sales in units ... Heavy-Duty Gas Turbines 19 14 47 44'; sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/ge)
- Content per unit: Several hundred cast airfoils per heavy-duty unit across about 4 turbine stages, with a further set consumed at each hot-gas-path repair interval. Estimate from the chain tree; no primary blade count was found. Merchant-foundry revenue confirms the volume: Howmet gas turbine revenue was $349M in Q3'26 vs $241M (+45%) and $954M in 9M vs $678M. DPC IGT revenue was $144.3M vs $100.9M (+43%). (sec_filing | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm | 'Gas Turbines 348 1 — — 349' (Q3'26) vs 'Gas Turbines 241' (Q3'25); sec_filing | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm | 'IGT 144.3 100.9'; estimate for a)
- Qualified makers: about 5-7 merchant foundries (estimate). Howmet has >50% of IGT blades; Howmet plus PCC likely hold more than two-thirds (estimate).: Howmet Aerospace (NYSE:HWM), PCC Airfoils (Berkshire Hathaway), DPC Holdings / Doncasters (NYSE:DPC), Consolidated Precision Products (being acquired by GE Aerospace for $11.75bn), Anhui Yingliu (SSE:603308), Siemens Energy's sole China F/H blade source, Chromalloy (mostly repair; unverified), captive: MHI Takasago; entrants: SpaceX Bastrop, Boom
- Candidate: DPC Holdings PLC (Doncasters) (NYSE:DPC), market cap unknown
  - Capacity: Bochum, Germany expansion is ~80% customer-funded, with $31.2M of commitments at 2026-09-27. A 3,000 m2 large-core hall is due by end-2026 and an automated shell line by mid-2027 (foundrymag). A greenfield superalloy plant in Auburn, AL is under construction. Capex is elevated through 2027-28. Current utilization is not disclosed.
  - Agreements: A minimum 10-year contract (with extension provisions) with an unnamed IGT OEM from 2026-09-01 for a defined annual portfolio of blades and vanes. The customer contributes ~80% of the Bochum capex, and more than $100M of incremental revenue is expected at full run rate by 2030/31 (10-Q). $98.0M of capacity reservation fees were received in 9M 2026 (FY2025: $10.1M), with $199.1M RPO on long-term capacity reservations and $93.1M of deferred revenue from customer funding (10-Q). This was the fifth and largest strategic partnership; three of the five are IGT.
  - Check (confirmed): minimum 10-year contract with an IGT OEM from 2026-09-01 for DS/SX blade and vane castings: The Q3 2026 10-Q confirms all three points: the minimum 10-year term (with extension provisions), the Sept 1, 2026 start and the IGT OEM counterparty. One nuance: the contract covers 'a defined portfolio of gas turbine blades and vanes each year', and that portfolio 'includes' DS/SX castings, so it is not DS/SX-only. The company calls it its fifth strategic customer partnership and its largest so 
  - Check (confirmed): customer pays about 80% of the Bochum expansion capex: Confirmed in the 10-Q. The 80% is planned or anticipated, not yet fully paid. The Nov 12 earnings release (8-K Ex. 99.1) puts total project cost at more than $200M: 'customer-funding anticipated to equate to approximately 80% of the total capital cost of the project, of over $200 million'. That implies roughly $160M+ of customer funding. At Sep 27, 2026, $31.2M of committed but unspent capex relat
  - Check (confirmed): $98.0M of capacity reservation fees received in 9M 2026 and RPO of $199.1M: Both figures appear exactly in Note 3 of the Q3 2026 10-Q. The note also says: 'As of September 27, 2026, the Company has remaining performance obligations of $ 199.1 million associated with long-term capacity reservation arrangements with customers', recognized 'on a straight-line basis through to September 2036'. Deferred revenue was $107.7M in total: $25.8M current and $81.9M non-current. The f
  - Check (partly): is the 10-year customer named, or is Siemens Energy named as an LTA customer: The 10-year customer is not named. The 10-Q and the Nov 12 release only say 'an IGT OEM', and neither mentions Siemens. Siemens Energy is named as an LTA customer in the IPO prospectus (424B4, June 26, 2026). The prospectus also says the company's content is critical to Siemens Energy's F-class and H-class heavy-frame turbines, and lists GE Vernova, Ansaldo Energia and Doosan as IGT OEMs it works 
  - Check (confirmed): IGT share of revenue in Q3 2026: IGT revenue was $144.3M of $308.1M third-party revenue in Q3 2026, or 46.8% (my calculation from the 10-Q end-market table). It grew from $100.9M in Q3 2025, up 43%. For 9M 2026 the share was $343.9M of $813.4M, or 42.3%. For FY2025 it was 42% ($351M of $837M, per the 424B4).
- Profit impact: IGT was 46.8% of DPC Q3'26 revenue. Engine Products-Europe gross segment revenue rose 47.3% on 'output increase linked to the strong end market, including OEM build rates, cost price inflation pass-through and value-based pricing' (10-Q). 9M 2026 revenue was $813.4M with adjusted EBITDA of $146.1M (18.0%). The 9M GAAP net loss of $146.8M is driven by IPO-related items, including share-based compensation. The new contract's more than $100M of revenue at run rate is about 9% of annualized 2026 revenue (~$1.08B, derived). Because the customer funds ~80% of the capex, incremental returns on capital should be high. Pricing power is directly evidenced ('value-based pricing', reservation fees, take-or-pay per the release).
- Unknown: Number of cast airfoils per 7HA/9HA/SGT-8000H unit; Identity of the 10-year IGT OEM; DPC utilization and lead times; Source and basis of the [withheld] market cap figure (from the makers brief; primary quote not checked)
- Would be disproved by: GE Vernova heavy-duty shipments stay near 2025 levels (9M'26 was 47 vs 44) even as DPC expands, which would mean the bottleneck sits elsewhere (forgings, assembly) and casting volumes do not grow as modeled; OEMs in-source: GE Aerospace closes the CPP purchase and offers capacity to GE Vernova, or SpaceX/Boom captive foundries reach qualified volume, or MHI expands Takasago casting; Yingliu, PTC/Aerolloy or other Chinese and Indian foundries win F/H-class qualifications at Siemens Energy or GE Vernova at lower prices; Slot reservations (58 GW at GEV) fail to convert into orders, or capacity reservation fees prove to be mostly aerospace rather than IGT; The FY2026 10-K shows the 10-year contract carries volume flexibility rather than take-or-pay
- Skeptic: Market cap not verified. The [withheld] (2026-11-06) figure has no primary source; the hypothesis itself says the quote was not checked. The web search budget for this turn ran out (200-call shared limit), so no current quote could be found. The 10-Q cover lists [withheld] shares outstanding at 2026-11-02, so [withheld] would mean about [withheld] a share, below the [withheld] IPO price. That is derived, not sourced. Under the evidence rules market_cap_usd should be null until a dated figure is found.
- Skeptic: The per-unit content number (several hundred DS/SX/EQ airfoils per heavy-duty unit, plus a set at each hot-gas-path interval) still has no source. Merchant casting revenue backs up overall volume but not the per-unit count.
- Skeptic: The demand evidence leans on GE Vernova, but DPC's own prospectus points to Siemens Energy as its key heavy-frame customer: 'our content is critical to major heavy-frame gas turbine programs such as the F-class and H-class turbines manufactured by Siemens Energy', and 'trusted by major OEMs in the IGT end market, including Siemens Energy, as evidenced by our LTAs'. The 10-year OEM is not named; Siemens Energy is plausible but unconfirmed. GE Vernova unit numbers are therefore only indirect evidence for DPC.
- Skeptic: GE Vernova output has not yet reached 70-80 heavy-duty units a year. 9M'26 heavy-duty sales were 47 vs 44 (+7%), gas turbine GW shipped 12.8 vs 12.2 (+5%), and HA-class units fell to 15 from 19. Q3'26 (19 units, about 76 annualized) does show the ramp. Calendar 2026 reaches 70 only if Q4 is 23 or more units, against 10 in Q4'25. The 70-80 plan comes only from secondary press (oilprice), not a filing.

### 2. gt-h2-secowarwick-casting-heat-treat-furnaces: refuted by skeptic (confidence medium); evidence medium

Global IGT casting capacity is expected to increase. Howmet is adding a ~$70M Wichita Falls foundry plus capacity in Japan, Europe and Virginia. DPC is expanding Bochum and building Auburn. GE Aerospace is buying CPP, and SpaceX and Boom are building captive foundries. The number of new furnace lines is not disclosed (unknown). Each new casting line requires several VIM/DS/SX casting furnaces, and every casting passes through several vacuum heat-treat cycles (estimate). Howmet says capacity committed now arrives about 2 years later because of equipment lead times. Only about 4-6 builders are qualified for VIM/DS/SX casting furnaces (ALD/AMG, Retech/SECO-WARWICK, Consarc, INTECO, Centorr), and about 8-10 for large vacuum heat-treat furnaces. One of them, SECO/WARWICK (WSE:SWG), has a market cap of [withheld] (~[withheld], converted) as of ~2026-11-07. It discloses no capacity constraint. Its recent orders are repeat purchase orders, not multiyear agreements: a 10th Vector vacuum furnace for a gas-turbine-component partner (2026-08-26), and two custom VIM EQ/DS casting systems at its US subsidiary Retech for a power-generation turbine customer.

- Path: L0 > gt-heavy-duty > hot-section-airfoils > sx-ds-eq-castings > vacuum-melting-casting-furnaces > vacuum-heat-treat-braze
- Demand: Foundry capex is rising across the merchant base. Howmet: 'Capital expenditures are expected to remain elevated, with additional investments in capacity expansions to support aerospace and gas turbines market growth' (10-Q Q3'26), including a ~$70M Wichita Falls superalloy foundry for gas turbine blades and vanes. DPC: elevated capex through 2027-28, Bochum ~80% customer-funded. AMG Engineering cites 'exceptionally strong orders of turbine blade coating and induction furnaces' in 2025 ($317M intake). Ipsen USA booked more than $52M of vacuum furnaces in Q1'26 on energy and aerospace demand. (sec_filing | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm | 'additional investments in capacity expansions to support aerospace and gas turbines market growth'; news | https://www.areadevelopment.com/newsItems/9-29-2026/howmet-aerospace-wichita-falls-texas.shtml |)
- Content per unit: Several DS/SX/VIM furnaces per casting line. Each furnace pours a handful of molds per shift, and every casting gets HIP plus several vacuum solution, age and braze cycles (estimate from the tree; no per-line furnace count sourced). Howmet: capacity committed in Aug 2026 arrives ~Aug 2028 because of equipment lead times. (company_release | https://www.fool.com/earnings/call-transcripts/2026/08/13/howmet-aerospace-hwm-q2-2026-earnings-call-transcript/ | capacity committed Aug 2026 arrives ~Aug 2028 (per brief); estimate for furnaces per line)
- Qualified makers: about 4-6 for VIM/DS/SX casting furnaces; about 8-10 Western builders of large high-vacuum heat-treat furnaces (estimates): ALD Vacuum Technologies (AMG), Retech Systems (SECO/WARWICK), Consarc (Inductotherm), INTECO, Centorr Vacuum Industries, Ipsen, SECO/WARWICK Vector, TAV, Solar Manufacturing, PVA TePla, Chugai Ro
- Candidate: SECO/WARWICK S.A. (incl. Retech Systems) (Warsaw Stock Exchange:SWG), market cap [withheld] (2026-11-07 (approx.)) [source not re-opened]
  - Capacity: unknown; no backlog or utilization figure retrieved
  - Agreements: Purchase orders only, with no values and no counterparties named. A 10th Vector vacuum furnace for a partner 'producing high-performance gas turbine components' (company release 2026-08-26). A Vector furnace for blades and turbine parts for a Japanese customer (2026-06-24). Two customized VIM EQ and DS casting systems at Retech for a customer serving the power-generation turbine industry (trade press, undated). No multiyear agreement or customer investment.
  - Check (partly): latest revenue, order backlog and net profit: Two aggregators agree on [withheld] 2026 revenue of [withheld] ([withheld] YoY), taken from the QS 3/2026 report published 2026-11-12. Quartr's summary gives the 30-Sep-2026 order backlog as PLN 823.6m. It gives 9M 2026 net income as PLN 12.247m against PLN 21.618m (the 2025 figure includes a PLN 2.632m loss from discontinued operations), and the parent-attributable figure as PLN 11.852m (-44% YoY). Q3 2026 al
  - Check (unverified): share of orders from aerospace/energy or gas turbine customers: None of the sources I found break down orders or backlog by end market (aerospace, energy or gas turbines). The May 2026 Q1 investor presentation names aerospace & defence, modern energy and rare-earth processing as technology development areas, but gives no percentages. Recent order news is mostly aerospace: an aluminium solution-heat-treat line for an Indian aerospace producer (Oct 2026), a forg
  - Check (confirmed): Retech VIM EQ/DS casting system orders for power-generation turbine customers: A SECO/WARWICK release dated 18 March 2026 announces that Retech sold two customized VIM casting systems to a long-standing overseas partner in power-generation turbine manufacturing. Trade coverage says the systems support both equiaxed (EQ) and directionally solidified (DS) casting of nickel-based turbine components. The customer and the order value are not disclosed, and the release does not me
- Profit impact: This is a very small market cap (~[withheld]) against a capex wave at Howmet, DPC, CPP/GE and new captive foundries. A few custom VIM/DS casting systems or a run of Vector furnaces could be material to orders. SECO/WARWICK revenue, margins and energy share were not retrieved, so the size of the effect is unknown. Furnace builders sell one-off capital goods with project-margin risk; the recurring stream is service and spares, not contracted volume.
- Unknown: SECO/WARWICK revenue and order backlog; Furnace lead times in months; Names of the gas turbine component customers; Whether Retech's VIM EQ/DS systems are IGT-qualified at a major OEM supplier
- Would be disproved by: SECO/WARWICK quarterly reports show flat or falling order backlog through 2026-27, or energy/aerospace is a small share of orders; Foundry expansions are fed mainly by ALD (AMG) and captive or Chinese furnace builders, not Retech; Howmet's 2-year lead time turns out to be driven by tooling, cores or labor rather than furnaces; Margin dilution on custom systems (fixed-price project losses)
- Skeptic: Core numbers have no source, so the default-to-refuted rule applies. The number of new casting lines is 'unknown'. 'Several VIM/DS/SX furnaces per line' and 'several vacuum heat-treat cycles per casting' are labelled estimates from the tree. The 4-6 and 8-10 qualified-builder counts cite only 'industry_report | makers list ... (estimate)', which is the engine's own node list, not an outside source. SECO/WARWICK capacity, backlog, revenue and gas-turbine share are all 'unknown'. Without units of demand, content per unit, or the candidate's revenue, nothing here can be sized.
- Skeptic: The market leader's order book does not show a furnace squeeze. AMG Engineering (ALD) backlog was $370M at 2026-03-31 (euronext Q1 release) and $366M after Q3'26, with Q3 orders of $85M (AMG Q3 release 2026-11-05, recorded in shared notes /tmp/chainwork-gas-turbines/notes.md; the URL was not recorded). Q3 orders of $85M are about the 2025 run-rate of ~$79M a quarter ($317M a year). A flat backlog at the dominant VIM/DS/SX and coating-furnace builder argues against a builder-capacity bottleneck.
- Skeptic: Competing builders are taking orders, which points to supply responding rather than a 4-6 builder chokepoint. Ipsen USA booked a record >$52M of vacuum furnaces in Q1'26 on energy and aerospace demand (the hypothesis's own metal-am source). The engine's tree records Centorr with 'orders for multiple VIM furnaces' and $18M 1H26 revenue (metal-am.com/?p=117489). For the vacuum heat-treat node, the engine's own tree (sectors/datacenter/chains/gas-turbines.json) rates substitution 'Moderate: several qualified builders'.
- Skeptic: SECO/WARWICK's confirmed gas-turbine evidence sits mostly in the non-bottleneck node. The 10th Vector furnace (2026-08-26) and the Japanese Vector order (2026-06-24) are standard single-chamber vacuum heat-treat furnaces in a crowded market. The only evidence in the tight casting-furnace node is one undated trade-press item: Retech, two VIM EQ/DS systems for an unnamed power-generation turbine customer (themachinemaker.com). Its date, value and counterparty are unknown, and so is whether the customer is an IGT-OEM-qualified foundry.

### 3. gt-h3-ceco-exhaust-scr: refuted by skeptic (confidence low); evidence high

Global gas turbine orders are rising sharply. GE Vernova booked 112 gas turbine units in Q3 2026 vs 29, and 262 vs 114 over 9M (10-Q); its Power equipment RPO rose to $54.4B from $24.7B at YE2025. Each new unit requires one exhaust system and, for high-utilization US units, one SCR/CO emissions system (tree; regulatory basis not re-sourced this run). About 10-20 fabricators and catalyst makers exist, and only a handful hold large-frame programs (estimate). One of them, CECO Environmental (NASDAQ:CECO), has a market cap that was not found this run. Its backlog was [withheld] at 2026-09-30, up from [withheld] at YE2025 ([withheld] of it from the Thermon acquisition). Q3 2026 orders were $777.6M (+234%; +174% organic), 'primarily driven by demand for the Company's emissions and exhaust systems applications supporting large-scale natural gas power generation projects'. In Q1 2026 it booked a ~$300M order, its largest ever, for natural gas power generation (customer unnamed).

- Path: L0 > gt-heavy-duty > inlet-exhaust-emissions
- Demand: GE Vernova gas turbine orders: 112 units in Q3'26 vs 29; 9M 262 vs 114; 36.7 GW vs 19.6 GW. Power equipment RPO $54.4B at 2026-09-30 vs $24.7B at 2025-12-31. (sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm | 'Orders in units ... Gas Turbines 112 29 262 114 ... Gas Turbine Gigawatts 16.6 7.4 36.7 19.6'; 'Equipment $ 54,422 $ 24,707')
- Content per unit: One exhaust system per unit, and one SCR/CO system per unit where required. Simple-cycle peakers and combined-cycle HRSG-integrated SCRs both count. Arithmetic from the tree. The dollar content per unit was not sourced. (industry_report | chain tree node inlet-exhaust-emissions (estimate))
- Qualified makers: about 10-20 fabricators and catalyst makers globally, a handful on large-frame OEM programs (estimate): CECO Environmental (incl. Peerless, Effox-Flextor-Mader), Donaldson (inlet filtration, not re-verified), Camfil (inlet filtration, not re-verified), Cormetech (catalyst, not re-verified), Johnson Matthey (catalyst, not re-verified)
- Candidate: CECO Environmental Corp. (NASDAQ:CECO), market cap unknown (not found this run)
  - Capacity: Not disclosed. The 10-Q says projects ran 'without experiencing material delays', so no capacity constraint is reported.
  - Agreements: Purchase orders and backlog, not multiyear agreements. The ~[withheld] Q1 2026 order (largest single order in company history, natural gas power generation; customer unnamed) is seen only in an aggregator copy of the release (unverified). 'Our customers may have the right to cancel' (10-Q).
  - Check (confirmed): backlog of $2,193.5M at 2026-09-30 and Q3 2026 orders of $777.6M: Both figures match the Q3 2026 earnings release (8-K EX-99.1, Nov 9, 2026) and the Q3 10-Q. Context: Thermon contributed $273.3M of the backlog. The Thermon acquisition closed June 1, 2026, so the 205% YoY backlog growth is partly inorganic. Legacy CECO backlog is about $1,920M. Q3 orders of $777.6M were slightly below Q2 orders of $798.5M. The 10-Q says 'Substantially all backlog is expected to b
  - Check (partly): a ~$300M single order for natural gas power generation in 2026 (largest in company history); customer named?: Primary sources confirm a record natural gas power order booked in April 2026. The Q1 2026 release (Apr 28, 2026) headline reads 'Largest Natural Gas Power Order in Company History Booked in April 2026', and the body says April bookings were 'approximately over $450 million in new orders including the largest ever order in the Natural Gas Power market'. The March 12, 2026 Rule 425 release describe
  - Check (partly): gross margin trend on the power generation backlog: CECO does not disclose a gross margin for its power generation backlog. The direction is upward. In the Q1 2026 release (Apr 28, 2026) management said the Q1 contraction reflected the pump divestiture and 'the timing of lower margin jobs booked in early 2025', and that 'our backlog profile reflects higher margin projects, thus we expect higher gross margins in Q2 and throughout the remainder of th
  - Check (contradicted): Company identifier given as NASDAQ:CECO: CECO voluntarily moved its primary listing from Nasdaq to the Texas Stock Exchange. Its Q3 2026 release (Nov 9, 2026) identifies the company as '(TXSE: CECO)'. The ticker and CUSIP did not change.
- Profit impact: Engineered Systems Q3'26 segment profit was $50.0M vs $29.8M. 9M segment sales were $518.5M (+31% organic), 'led by backlog execution on large scale natural gas power generation projects'. With backlog up ~2.8x since YE2025, revenue visibility runs through 2027-28. The constraint is shop capacity and catalyst lead time, not qualification, so margin expansion depends on pricing discipline. Thermon integration adds a net-loss drag (Thermon net loss $28.6M in Q3).
- Unknown: CECO market cap; Dollar content of exhaust plus SCR per heavy-duty unit; CECO share of large-frame programs at GEV, Siemens Energy and MHI; Catalyst supply constraints
- Would be disproved by: Gross margin on the power generation backlog falls (fixed-price fabrication, steel costs), which would show volume without pricing power; Competitors (Chinese and Korean fabricators, OEM-integrated packages) win the 2027-28 frame programs; Order cancellations or pushouts as GEV slot reservations fail to convert; EPA loosens NSPS SCR requirements for peakers, cutting content per unit
- Skeptic: Refuted as a bottleneck thesis, not as a demand story. The GE Vernova order data and CECO's orders, backlog and margins check out against the 10-Q filings. The parts that make it a bottleneck do not: a few qualified makers, scarce shop capacity, fixed content per unit and a small-cap candidate. Each of these is either unsourced or contradicted by CECO's own filings.
- Skeptic: Qualified-maker count has no source, and CECO's own FY2025 10-K contradicts it. The 10-K (https://www.sec.gov/Archives/edgar/data/3197/000119312526085815/ceco-20251231.htm) says: 'The markets we serve are highly fragmented with numerous small and regional participants. We believe no single company competes with us across the full range of our solutions.' The '10-20 makers, a handful on large-frame programs' figure is an estimate with no source.
- Skeptic: The maker list is wrong for this node. Donaldson and Camfil make inlet filtration and do not compete in exhaust or SCR. It leaves out the HRSG makers, who supply the stack and the integrated SCR/CO section in combined-cycle plants. The repo's own hrsg node lists them: Nooter/Eriksen, Vogt Power, Doosan Enerbility, BHI, SNT Energy, John Cockerill, Thermax, Hangzhou Boiler/Xizi and NEM. In combined cycle, CECO is one possible supplier among these, not the default.
- Skeptic: The shop-capacity constraint is not supported. CECO's 10-K says 'Typically, on turnkey projects, we subcontract manufacturing...' and 'Our current capacity, with limited capital additions, is expected to be sufficient to meet production requirements for the near future.' The Q3 2026 10-Q says projects ran 'without experiencing material delays'. CECO can ship more, but its fabrication is outsourced and contestable, so the scarce capacity is not CECO's to price. The catalyst lead-time constraint has no source.

### 4. gt-h4-azad-hot-section-finishing: not reviewed; evidence low

Global gas turbine production is expected to increase. MHI plans to double GT capacity vs FY2024 by FY2030 (Nikkan Kogyo). GE Vernova targets 70-80 heavy-duty units a year from 2026 (oilprice). Siemens Energy is raising medium-GT output from ~50 to ~80 units a year. Each unit requires finished hot-section vane segments and airfoils, several hundred per heavy-duty unit (estimate). Only about 5-7 merchant makers are qualified for finished IGT hot-section airfoils. One of them, Azad Engineering (NSE/BSE:AZAD), has a market cap not found this run and capacity unknown. It reportedly holds:
- an 8-year single-source LTCPA with MHI for hot-section nozzle vane segments (March 2026, USD156.36M; blog only, unverified);
- a Rs960 crore long-term supply agreement with GE Vernova for rotating and stationary airfoils (news);
- a EUR90.1M six-year Siemens Energy contract for combustion commodities, blades and vanes (news).

- Path: L0 > gt-heavy-duty > hot-section-airfoils > compressor-airfoils
- Demand: MHI: GT backlog above JPY5tn at 2026-03-31, with capacity in Japan and the US doubling vs FY2024 by FY2030. GE Vernova heavy-duty orders: 135 units in 9M'26 vs 47 shipped (10-Q). (trade_press | https://newswitch.jp/p/50699 | backlog >[withheld], capacity [withheld] FY2024 by FY2030; sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm | 'Heavy-Duty Gas Turbines 55 20 [withheld] 69')
- Content per unit: Several hundred hot-section airfoils and vane segments per heavy-duty unit, plus 1,000-2,000 compressor airfoils (estimates from the tree). Whether Azad finishes castings bought from foundries or casts in-house is not known. (industry_report | chain tree nodes hot-section-airfoils, compressor-airfoils (estimates))
- Qualified makers: about 5-7 merchant finished hot-section airfoil makers (estimate); Azad is reported as single source to MHI for certain nozzle vane segments: Howmet, PCC Airfoils, DPC/Doncasters, CPP, Yingliu, Azad (machining/finishing, MHI), Chromalloy (unverified)
- Candidate: Azad Engineering Ltd (NSE/BSE:AZAD), market cap unknown (not found this run)
  - Capacity: unknown
  - Agreements: MHI: 8-year LTCPA (Mar 2026, USD156.36M), from a blog only and unverified. GE Vernova International: Rs960 crore long-term supply agreement for rotating and stationary airfoils (upstox news; date unknown; unverified). Siemens Energy: EUR90.1M over 6 years (Jan 2025; news; unverified). BHEL: Rs52.68 crore rate contract (Oct 2026; news; a rate contract may not commit volume).
  - Check (partly): 8-year single-source long-term contract with Mitsubishi Heavy Industries for hot-section nozzle vane segments (about USD156.36M, March 2026): Most of the claim holds: on 26 Mar 2026 Azad announced an 8-year Long Term Contract & Price Agreement (LTCPA) with MHI Japan, naming it a single-source supplier for hot-section (combustion) nozzle vane segments, which MHI had previously made in-house. The USD156.36M value is wrong for this deal. Reports say the company did not disclose the 2026 contract's value, citing confidentiality. USD156.36M 
  - Check (confirmed): Rs960 crore long-term supply agreement with GE Vernova for airfoils: Signed in January 2025, so it is not recent. The counterparty is GE Vernova International LLC, USA; the value is USD112M (Rs960 crore) over six years, for rotating and stationary airfoils for advanced gas turbine engines. There is a second, separate deal from May 2025: a six-year agreement with GE Steam Power GmbH (Switzerland) worth about Rs452.48 crore (about USD53.5M). Source is a Business Stan
  - Check (confirmed): EUR90.1M six-year Siemens Energy contract: Announced 31 Jan 2025 as a long-term contract and price agreement with Siemens Energy Global GmbH & Co KG: EUR90.1M (about Rs811 crore) over 6 years. Scope covers combustion commodities, cold blades and vanes, and machined parts and assemblies. It is separate from an earlier 5-year Siemens Energy award in July 2024. Not a related-party transaction.
  - Check (partly): latest annual revenue and EBITDA margin; does Azad cast or only machine: FY26 (year to Mar 2026), consolidated: revenue Rs602.98 crore (+31.8% YoY), EBITDA Rs225.31 crore at a 37.4% margin. Standalone: revenue Rs590.38 crore (vs Rs452.93 crore in FY25), EBITDA margin 36.9%, PAT Rs132.16 crore. These come from secondary coverage, not the exchange results filing. Casting: I found no company filing saying Azad casts in-house. An analyst note says the castings for the MHI 
- Profit impact: If verified, these are multi-year contracts with all three major OEMs from a low-cost-country supplier. Single-source status at MHI would give pricing leverage. Azad revenue, margins and market cap were not retrieved, so the size relative to the company is unknown. The contract values ([withheld] + [withheld] + [withheld]) spread over [withheld] years could be large relative to a mid-cap Indian engineering firm.
- Unknown: Market cap; Whether Azad casts or only machines; Contract exclusivity and take-or-pay terms; Capacity and lead times
- Would be disproved by: NSE/BSE disclosures show the MHI contract is smaller, non-exclusive, or covers non-hot-section parts; Azad only machines castings supplied by OEM-nominated foundries, so the casting bottleneck does not accrue to it; The valuation already discounts the contracts (check P/E); Qualification delays on new part numbers

### 5. gt-h5-ati-large-superalloy-forgings: not reviewed; evidence medium

Global heavy-duty gas turbine production is expected to increase from 54 GE Vernova units in 2025 to 70-80 a year from 2026 (10-K; oilprice). The 7FA fleet hitting rotor life limits adds replacement wheel demand (MD&A). Each heavy-duty rotor requires about 4 turbine wheels plus about 15-18 compressor discs and spacers, each 7,500-24,000 lb (estimate/patent). Only about 4-6 forge houses make large Alloy 706/718 wheel forgings, and wheel lead times are 2-3 years (MD&A, POWER). One of them, ATI Inc. (NYSE:ATI), has a market cap not found this run. It is adding a fifth VIM furnace at Monroe, NC (Argus) and says data center energy demand will keep driving demand. No IGT multiyear agreement or customer investment was found.

- Path: L0 > gt-heavy-duty > rotor-wheels-discs-shafts > large-forgings > superalloy-master-alloy
- Demand: GE Vernova heavy-duty sales: 54 (2025), 48 (2024), 58 (2023). Plan: 70-80 a year from 2026. 9M'26 heavy-duty orders 135 vs 69. Separately, independents (MD&A) report 7FA rotors reaching life limits. (sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm | 'Heavy-Duty Gas Turbines 54 48 58'; trade_press | https://www.powermag.com/the-clock-is-ticking-on-7fa-gas-turbine-rotors/ | MD&A: 2-3 years to manufacture wheels; only a limited number of facilities m)
- Content per unit: About 4 turbine wheels plus 15-18 compressor discs and spacers per heavy-duty rotor (estimate). Large discs and spacers weigh 7,500-24,000 lb (patent cited in tree). Aubert & Duval cites a 9,000 kg IN706 spacer. (company_site | https://aubertduval.com/wp-content/uploads/2024/12/Brochure-Turbines-terrestres.pdf | IN706 turbine spacer 9,000 kg; tree estimate)
- Qualified makers: about 4-6 houses for large superalloy wheels (estimate): PCC Wyman-Gordon (Berkshire), ATI Ladish / ATI Forged Products (NYSE:ATI), Aubert & Duval (private), Saarschmiede (private), possibly Japanese producers (unverified)
- Candidate: ATI Inc. (NYSE:ATI), market cap unknown (not found this run)
  - Capacity: Melting at Monroe and Bakers NC, Richland WA and Lockport NY (VIM, VAR, ESR). Adding a fifth VIM furnace at Monroe. Industry-wide, new VIM/VAR capacity arrives late 2027-2030 (Argus).
  - Agreements: None specific to IGT found. ATI's 10-K says specialty energy 'includes nuclear power generation and gas turbines' and that 'energy requirements to support data center growth will continue to drive demand'.
  - Check (partly): share of revenue from specialty energy / gas turbines in 2025-2026: Specialty Energy figures confirmed from SEC filings. FY2025: $257.3M, 6% of $4,587.4M sales, down from $284.6M (7%) in FY2024. 9M 2026: $201.2M, 5% of $3,836.3M. Q3 2026: $80.4M, 6% of $1,423.7M, up 49% YoY from $53.9M. TTM to Sep 2026: about 5.8%. Gas turbines on their own are NOT disclosed. ATI's Specialty Energy line covers both nuclear and gas turbines, and management said on the Q3 2026 call 
  - Check (partly): fifth VIM furnace at Monroe, NC: The fifth VIM furnace is confirmed by coverage of ATI's Q4 2025 earnings call (Feb 3, 2026). The call described a new primary-melt VIM in the nickel melt system, about a 25% increase in the VIM fleet, and new melt assets aimed at a $350M revenue run rate by mid-2028 with about 80% of output under contract. Start-up timing was given as 2H 2027 on the Q4 2025 call and 'by end of 2027' on the Q2 2026
  - Check (unverified): any long-term agreement with a gas turbine OEM: I found no evidence of an LTA with a named gas turbine OEM such as GE Vernova, Siemens Energy or Mitsubishi Power. No SEC filing I checked names one: the FY2025 10-K, the Q1-Q3 2026 10-Qs, the earnings releases, the 2025-2026 Item 1.01 8-Ks (credit and notes agreements) and the June 2026 424B5. A targeted web search also turned up nothing. The 10-K describes LTAs only with aerospace OEMs. The clos
- Profit impact: The constraint is the most severe in the tree after hot-section castings: 2-3 year lead times and very few presses. But ATI is a large, aerospace-led company where gas turbines are one part of specialty energy, so the profit change is moderate. No small-cap pure play with a confirmed large-wheel qualification was found. Guizhou Hangyu (rings, unknown cap) and Japan Steel Works (steel rotor shafts; turbine use not stated) are only adjacent.
- Unknown: ATI market cap; ATI IGT revenue share; Which forge houses supply GEV 7HA/9HA wheels; Lead times for HA-class wheels vs 7FA replacements
- Would be disproved by: ATI specialty energy revenue grows slower than aerospace through 2027, so IGT is not a material driver; Rotor life extension and alternative rotors (MD&A, EthosEnergy) absorb replacement demand; PCC Wyman-Gordon takes most new IGT wheel volume

### 6. gt-h6-amg-ald-ebpvd-and-vim: not reviewed; evidence medium

Global hot-section airfoil output is expected to rise with GE Vernova heavy-duty production going from 54 to 70-80 units a year, plus aero-engine build rates. The number of coaters needed is unknown. Each XXL EB-PVD coater handles up to 200,000 blades a year (vendor figure). Only 2 Western builders make production EB-PVD coaters (ALD/AMG and VON ARDENNE), and about 4-6 make VIM/DS/SX furnaces. One of them, AMG Critical Materials (Euronext Amsterdam:AMG, owner of ALD), has a market cap of ~[withheld] (dated 2026-07-21; year inferred from snippet). AMG Engineering is selecting a US expansion site. Q3 2026 orders were $85M, 'driven largely by strong orders of turbine blade coating and induction furnaces', but book-to-bill was 0.80x and backlog fell to $366M from $391M. No multiyear agreement was found.

- Path: L0 > gt-heavy-duty > hot-section-airfoils > yttria-ysz-powder > eb-pvd-coaters
- Demand: AMG Engineering: 2025 order intake was $317M on 'exceptionally strong orders of turbine blade coating and induction furnaces', with backlog $370M at 2026-03-31 and $366M at 2026-09-30. Demand is aero plus IGT; the split is not disclosed. (exchange_filing | https://live.euronext.com/en/products/equities/company-news/2026-05-06-amg-reports-better-expected-first-quarter-2026-results | backlog $370M; 2025 intake $317M; Q3'26 figures per AMG release 2026-11-05 (GlobeNewswire; URL not captured))
- Content per unit: One XXL coater coats up to 200,000 blades a year (vendor). Sizing estimate: if GE Vernova adds ~20 heavy-duty units a year with ~100-200 TBC-coated first- and second-stage airfoils each, that is roughly 2,000-4,000 extra blades a year, or 1-2% of one XXL coater. IGT growth alone therefore does not fill EB-PVD capacity; aero does. Many IGT vanes and combustors use APS TBC instead. (company_site | https://www.ald-vt.com/?p=1509 | XXL EB/PVD coaters, up to 200,000 turbine blades p.a.; estimate (my arithmetic))
- Qualified makers: 2 Western production EB-PVD builders; about 4-6 VIM/DS/SX furnace builders: ALD Vacuum Technologies (AMG), VON ARDENNE (private), E.O. Paton Institute (status unknown), Retech (SECO/WARWICK) for VIM casting, Consarc, INTECO
- Candidate: AMG Critical Materials N.V. (ALD Vacuum Technologies) (Euronext Amsterdam:AMG), market cap unknown
  - Capacity: Coater build lead time not disclosed. US expansion site selection under way (Q3 2026 release).
  - Agreements: None identified. Aggregate order intake only, with no counterparties.
  - Check (confirmed): AMG Engineering Q3 2026 order intake, book-to-bill and backlog: The Q3 2026 release (5 Nov 2026, 'AMG Increases Guidance Following Strong Third Quarter 2026 Earnings', GlobeNewswire, republished by Yahoo Finance and Manila Times) reports [withheld] of new orders, a [withheld] book-to-bill and a [withheld] backlog at [withheld] Sep 2026. Backlog was $391M at 30 Jun 2026 ('a small decrease compared to the $391 million as of June 30, 2026'). Ideal-Investisseur pu
  - Check (partly): share of Engineering orders from turbine blade coating and furnaces: The company names turbine blade coating and induction furnaces as the main drivers of Engineering orders, in both Q2 and Q3 2026. I found no percentage or dollar split of orders by product line. Any specific share claimed should be treated as unverified. The Q2 2026 release uses the same wording, and in Q2 2024 orders were 'driven by strong orders of remelting and turbine blade coating furnaces'.
  - Check (partly): US expansion of AMG Engineering: The Q3 2026 release says AMG Engineering has entered the site-selection stage for a US expansion. In the excerpts, the reason given is growth in its US aerospace end markets, not data centers or power generation. No location, capacity, capex, timeline, customer commitment or government funding was disclosed in what I found. The plan is real but early; there is no announced site or investment. Engi
- Profit impact: This is a near-duopoly in production EB-PVD and a leading position in DS/SX furnaces, so pricing should be firm. But AMG is a diversified critical-materials group (lithium, vanadium, chrome, etc.), and Engineering backlog fell in Q3'26 (book-to-bill 0.80x). IGT is a minor driver of coater demand by the arithmetic above. The profit leverage to the gas turbine bottleneck is modest.
- Unknown: Engineering segment profit share of AMG; IGT share of coater and furnace orders; Coater lead time; Market cap date certainty
- Would be disproved by: AMG Engineering book-to-bill stays below 1 through 2027; Suspension plasma spray (Oerlikon) displaces EB-PVD on IGT blades; Captive or Chinese furnace builders win the new foundry lines

### 7. gt-h7-usar-yttrium-tbc: not reviewed; evidence low

Global coated hot-section part output is expected to rise with turbine production (GE Vernova heavy-duty 54 to 70-80 a year; aero units 39 shipped in 9M'26 vs 16). Each coated blade, vane and combustor part requires a YSZ thermal barrier coat with about 7-8 wt% Y2O3, reapplied at each repair (estimate). Ex-China separated yttrium supply was near zero in 2026. China's yttrium oxide exports to the US were 0 t in May-Jun 2026, two North American coating firms paused production, and GE Vernova called yttrium a 'daily focus'. Only ReElement (~200 t/yr from Dec 2026) and Lynas (2028) are ramping. One adjacent company, USA Rare Earth (NASDAQ:USAR), has a market cap not found this run. It began selling yttrium-bearing heavy MREC from Serra Verde in Nov 2026 under a 15-year, 100% take-or-pay offtake with price floors. It does not make Y2O3 or YSZ powder.

- Path: L0 > gt-heavy-duty > hot-section-airfoils > yttria-ysz-powder
- Demand: GE Vernova aeroderivative sales were 39 units in 9M'26 vs 16, and heavy-duty sales 47 vs 44 (10-Q). Every new unit and every hot-gas-path repair consumes YSZ. (sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm | 'Aeroderivatives 13 6 39 16' (sales in units))
- Content per unit: About 7-8 wt% Y2O3 in YSZ. TBC is 0.2-1 mm thick on IGT hot parts (estimate from the tree). The tonnes of yttria per turbine were not sourced. (industry_report | chain tree node yttria-ysz-powder (estimate))
- Qualified makers: Y oxide feed: China dominant, ex-China close to zero in 2026. YSZ TBC powder makers: about 4-6 (Oerlikon Metco, Saint-Gobain, Höganäs, Treibacher, Linde AMT, plus Japanese and Chinese makers; mostly unverified).: Oerlikon Metco (SIX:OERL), Linde AMT (NYSE:LIN), Höganäs (private), ReElement (private, Y oxide), Lynas (Y from 2028), USA Rare Earth / Serra Verde / LCM (feed and metals)
- Candidate: USA Rare Earth, Inc. (Serra Verde, Less Common Metals) (NASDAQ:USAR), market cap unknown (not found this run)
  - Capacity: Serra Verde Phase 1 output is fully committed under offtake. Tonnage and yttrium grade were not quoted this run.
  - Agreements: 15-year, 100% take-or-pay offtake of Serra Verde Phase 1 heavy MREC to US SIIE, LLC, with guaranteed price floors (sales began Nov 2026; 10-Q). A separate MREC offtake (2026-04-20, Ex.10.5) prices yttrium off the yttrium oxide index less separation costs.
  - Check (partly): 15-year 100% take-or-pay offtake of Serra Verde Phase 1 heavy MREC with price floors; yttrium content: Confirmed: a take-or-pay offtake covering 100% of Phase 1, between Serra Verde's seller entity and US SIIE, LLC (an SPV funded by the U.S. government and private capital). Sales of heavy MREC started in Oct/Nov 2026. The price floors cover only Nd, Pr, Dy and Tb ($110, $110, $575 and $2,050 per kg oxide-equivalent), with annual escalation and 70% of any market-index upside. '15-year' is the compan
  - Check (partly): does USAR produce yttrium oxide or YSZ: Yttrium oxide: only demonstration-scale samples. In October 2026 USAR made its first yttrium oxide samples at its Wheat Ridge, CO solvent-extraction demo plant and delivered them to an unnamed 'major integrated defense, medical and specialty coatings company'. The 10-Q (filed 2026-11-12) says USAR does not own or operate commercial-scale rare earth separation capacity, so there is no commercial yt
- Profit impact: The constraint is the most acute current shortage in the chain. But USAR's yttrium is a by-product inside a mixed carbonate sold under a fixed offtake. Its earnings link to TBC yttria scarcity is indirect and unquantified, and it is driven more by magnet rare earths. No listed pure-play ex-China YSZ powder maker was identified.
- Unknown: USAR market cap; Yttrium tonnes in Serra Verde MREC; Who separates and converts to YSZ; Coater inventory cover in days
- Would be disproved by: China resumes yttrium oxide export licences to the US; Coaters' recycled overspray and inventories cover demand; The Serra Verde MREC carries little yttrium, or separation is done by the offtaker, not USAR

### 8. gt-h8-broadwind-kitting-gearing: not reviewed; evidence high

Global gas turbine package output is expected to increase: GE Vernova sold 86 gas turbine units in 9M 2026 vs 60 (+43%) and ordered 262 vs 114 (10-Q). Each package needs one kit of bought-in instrumentation & controls, valve assemblies, sensors, fuel-system components, junction boxes and wiring. Each mid-size or aeroderivative genset with a speed mismatch needs one load gearbox (10-K FY25; estimate). Qualified suppliers are many, not few: Broadwind names 'electrical supply distributors ... Gexpro and other small independent companies' in kitting, and four named gear houses plus OEM in-house capacity in gearing. One of them, Broadwind (NASDAQ:BWEN), has a market cap of [withheld] (2026-12-02). It has spare capacity 'subject to labor availability' and expanded its Sanford, NC lease in 2026. Its only multi-year arrangement is a 2-year gearing agreement with an unnamed midsize-GT OEM (>$6M minimum first-year commitment; release copy). IS sales are purchase orders. The evidence does not support a bottleneck hypothesis here.

- Path: L0 > gt-heavy-duty > gt-package-kitting > gt-industrial-midsize > precision-gearing
- Demand: GE Vernova gas turbine sales: 86 units in 9M'26 vs 60. Orders 262 vs 114. Broadwind IS orders were a record $19.6M in Q3'26 (+42%), with backlog of $56.7M (+58%). (sec_filing | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm | 'Sales in units ... Gas Turbines 32 20 86 60'; sec_filing | https://www.sec.gov/Archives/edgar/data/1120370/000117184326007370/exh_992.htm | 'Segment orders increased 42% y/y to a record $19.6 million )
- Content per unit: One kit set per gas turbine package (estimate). IS content: 'instrumentation & controls, valve assemblies, sensor devices, fuel system components, electrical junction boxes & wiring, and electromechanical devices'. One load gearbox per midsize or aero genset where speeds differ (estimate; a TVA aeroderivative peaker exhibit lists one 'gearbox with integral clutch' per unit). (sec_filing | https://www.sec.gov/Archives/edgar/data/1120370/000143774926007742/bwen20251231_10k.htm | 'The Company leverages a global supply chain to provide instrumentation & controls, valve assemblies, sensor devices, fuel system components, electrical junction boxes & wiring, and electromechanic)
- Qualified makers: many. Kitting is contestable by distributors; precision gearing has about 6-10 qualified houses globally (estimate).: Gexpro (distributor), small independent kitters, Overton Chicago Gear, Cincinnati Gearing Systems, Milwaukee Gear, Horsburgh & Scott, RENK, Flender, Allen Gears, Philadelphia Gear, Voith BHS (not re-verified), OEM in-house gear capacity
- Candidate: Broadwind, Inc. (NASDAQ:BWEN), market cap unknown
  - Capacity: Not constrained. The 10-K says 'Subject to labor availability, we have manufacturing capacity available that could support a significant increase in our annual revenues for gearing and industrial solutions'. Sanford IS lease enlarged in 2026. Cicero gearing lease cut to ~197k sq ft from Dec 2026.
  - Agreements: Gearing: a 2-year agreement with an unnamed 'leading OEM of midsized natural gas turbines', with a >[withheld] minimum first-year commitment (Jul 2025; investing.com copy of the release) and a [withheld] follow-on in Mar 2026. The order is confirmed in the 10-Q; values come from release copies only. IS: 'sales are generally based on individual POs'. GE Vernova is the >10% customer across IS and the former towers business. No customer investment.
- Profit impact: Volume leverage is real: IS revenue [withheld] and Gearing [withheld] in Q3'26, and continuing revenue is ~[withheld] annualized against a [withheld] market cap. But company adjusted EBITDA was 2.0% of revenue in Q3'26, continuing operations lost money in every 2026 quarter, and IS EBITDA margins range 10.8-17%. Corporate cost absorbs segment profit. Without pricing power, the turbine boom mainly lifts revenue, not margin.
- Unknown: Gas turbine OEM(s) behind the Gearing orders; Turbine models and customer sites served by IS; GE Vernova revenue split between wind and IS; Neville Island union contract renewal after Oct 2026
- Would be disproved by: (Of the no-bottleneck view) Broadwind discloses a multi-year, take-or-pay or customer-funded agreement with a GT OEM; IS segment margin rises structurally above ~20% while volumes grow, which would show pricing power; Filings reveal IS supplies a qualified, sole-sourced fuel-system or I&C assembly rather than bought-in kits

### Real bottleneck, but priced in

- Howmet Aerospace (NYSE:HWM): It holds the strongest position in the chain: over [withheld] of IGT blades, gas turbine revenue [withheld] in Q3'26, and customers reportedly sold out to 2031. But it is a large cap where gas turbines are about [withheld] of revenue ([withheld] of [withheld] in [withheld]'26, derived). The bottleneck is widely known and very likely priced in. No market cap was retrieved this run.
- GE Vernova (NYSE:GEV): Its Power segment EBITDA rose [withheld] in Q3'26 on pricing, and Power equipment RPO more than doubled to [withheld]. It is the main beneficiary of the turbine shortage and the most widely followed name in the theme.
- Anhui Yingliu (SSE:603308): Market cap ~[withheld] (~[withheld]) at 2026-09-09 against reported aero-engine and gas turbine orders of just over [withheld] in 2025. Its sole-source Siemens Energy F/H blade status is real but rests on news only. The valuation looks to already discount years of growth.
- Woodward (NASDAQ:WWD): It is a qualified incumbent in GT fuel and combustion control, and its FY2026 10-K cites data-center-driven power gen demand. But it is a large, aero-heavy company where IGT is a slice of the Industrial segment.
- ATI and Carpenter (NYSE:ATI, NYSE:CRS): Both are qualified superalloy melters and forgers with rising IGT demand, but both are large caps led by aerospace. IGT moves their earnings only modestly, and the aerospace supercycle is already in consensus.
- Siemens Energy, MHI, Linde (LAMT), Berkshire (PCC): These hold bottleneck positions inside much larger groups, so there is no direct leverage to the IGT constraint.

### Cheap, but no moat

- Broadwind (NASDAQ:BWEN): Market cap [withheld] against ~[withheld] of annualized continuing revenue with record gas turbine backlog. But IS kits purchased components and competes with distributors (Gexpro). Sales are cancellable POs, capacity is not scarce, adjusted EBITDA is [withheld] of revenue, and continuing operations lose money. It has volume exposure without a bottleneck.
- SIFCO Industries (NYSE American:SIF): A micro-cap forger of IGT and aero components and steam turbine blades. It makes smaller parts, not the large wheels that are scarce, and no IGT agreement or qualification evidence was found. Market cap not retrieved.
- Centerra Gold (TSX:CG / NYSE:CGAU): It owns one of very few US rhenium roasters (Langeloth), but rhenium is an immaterial by-product to a gold, copper and moly miner. The rhenium squeeze does not move its earnings.
- Almonty Industries (NASDAQ:ALM): It is an ex-China tungsten source with China-driven APT price upside. But superalloys are a small share of tungsten demand, its concentrate goes to GTP/Plansee, and the gas turbine pull is negligible to its economics.
- Park-Ohio (NASDAQ:PKOH): It builds and services mechanical forging presses in North America, not the [withheld] t hydraulic presses that limit IGT wheel forging.
- USA Rare Earth (NASDAQ:USAR): It has real yttrium-bearing feed under a 15-year take-or-pay offtake, but it does not make Y2O3 or YSZ, and the TBC shortage reaches it only indirectly. Market cap not retrieved, so whether it is cheap is unknown.

### Evidence gaps

- The web search budget was exhausted before this step. Market caps are missing for HWM, ATI, CRS, CECO, WWD, Azad, PTC Industries, Hangyu, JSW, Morgan Advanced Materials, USAR, Almonty, SIFCO, Oerlikon and Sulzer. The only sourced caps are DPC [withheld] (2026-11-06), Yingliu ~[withheld] (2026-09-09), SECO/WARWICK [withheld] (~2026-11-07), AMG [withheld] (2026-07-21, year inferred) and Broadwind [withheld] (2026-12-02).
- Airfoils per heavy-duty unit (blades and vanes by stage for 7HA/9HA/SGT-8000H/M501J) are estimates. No primary count was found, which weakens every hot-section content figure.
- Production vs plan conflict: GE Vernova shipped 47 heavy-duty units in 9M'26 (vs 44), about a 63/yr run-rate, while the oilprice article cites a 70-80/yr plan from 2026. The binding constraint behind flat shipments (castings, forgings or assembly) is not proven.
- The DPC 10-year IGT OEM counterparty is unnamed. The split of the $199.1M RPO and $98.0M reservation fees between aero and IGT is not disclosed. The >$200M project size and take-or-pay wording come only from release and slide summaries.
- Howmet's 'customers' 2031 IGT capacity sold out' and '~2 years from commitment to capacity because of equipment lead times' come from secondary summaries and the Q2 transcript cited in the brief, not re-read this run.
- SECO/WARWICK: order values, customer names, backlog and the energy share of revenue are all unknown. The Retech VIM EQ/DS order is undated.
- Azad: every agreement (MHI LTCPA, GEV Rs960 crore, Siemens Energy EUR90.1M) rests on blogs or news. No NSE/BSE filing was checked, and whether Azad casts or only machines is unknown.
- EB-PVD vs APS TBC usage on IGT blades is not quantified, so the AMG/ALD link to IGT is mostly inferred.
- Yttrium: coater inventory cover, actual yttria consumption per turbine, and whether any listed company is a pure ex-China YSZ supplier are all unknown.
- Large forgings: no small or mid-cap with a confirmed large-wheel (Alloy 706/718) IGT qualification was identified. Japan Steel Works' turbine use is not stated.
- Broadwind: the gas turbine OEM(s), turbine models and customer sites are not disclosed. The GE Vernova revenue split between wind and IS is not disclosed. The Q3 2026 earnings call transcript was not read.
- CECO: dollar content per turbine and the share of backlog tied to data-center-driven projects are not disclosed.

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| DPC Holdings PLC (Doncasters), NYSE:DPC | Unnamed IGT OEM | 2026-09-01 | capex co-funding (customer contributes ~80% of capacity expansion cost) | ~80% of a >$200M capacity investment at Bochum, Germany ($31.2M of commitments outstanding at 2026-09-27) | Minimum 10-year contract with extension provisions for a defined annual portfolio of gas turbine blades and vanes; take-or-pay; Doncasters f | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| DPC Holdings PLC (Doncasters), NYSE:DPC | Specific customers (unnamed aero/IGT OEMs) | 2026-09-27 | capacity reservation fees (cash received in advance) | $98.0M received in 9M 2026 ($10.1M in FY2025); $199.1M remaining performance obligations | Long-term capacity reservation arrangements, recorded as deferred revenue | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| DPC Holdings PLC (Doncasters), NYSE:DPC | Aero and IGT OEMs across five strategic partnerships | 2026-11-12 | customer funding plus OEM-owned assets | About two-thirds of total partnership investment; partnerships expected to add >$200M of incremental annual revenue | Volume commitments and take-or-pay. The first (aero) partnership funds airfoil capacity, with parts shipping in 2027. | https://za.investing.com/news/stock-market-news/doncasters-q3-2026-slides-record-results-drive-guidance-upgrade-93CH-4571175 |
| Consolidated Precision Products (private) | GE Aerospace (NYSE:GE) | 2026-09-08 | acquisition (100% equity) | $11.75bn | Acquisition to secure airfoil/casting capacity; close expected 2H27 | https://www.geaerospace.com/news/investor-relations/ir-updates/ge-aerospace-acquire-consolidated-precision-products |
| DPC Holdings PLC (Doncasters), NYSE:DPC | Unnamed aerospace and industrial gas turbine OEMs (five strategic customer partnerships, three of them IGT, in Germany and the UK) | 9M 2026 (to 2026-09-27); 10-Q filed 2026-11-12 | Capacity reservation fees (customer prepayment and funding, booked as deferred revenue) | $98.0M received in 9M 2026 (FY2025: $10.1M); remaining performance obligations $199.1M; deferred revenue of $93.1M reflects customer funding for the strategic partnerships | DPC commits to reserve and prioritize production capacity over the contract term in return for capacity arrangement fees, recognized ratably | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Consolidated Precision Products (CPP), castings supplier (private) | GE Aerospace (NYSE:GE) | 2026-09-08 (announcement, per prior-run notes) | Acquisition (100% equity) of a supplier by its customer | $11.75bn | Recorded in the chain's prior-run notes with only the domain geaerospace.com. The exact release URL and terms were not re-verified this run  | https://www.geaerospace.com |
| DPC Holdings PLC (Doncasters) | Unnamed IGT OEM and aerospace OEMs (five strategic customer partnerships) | 2026-11-12 | Capacity reservation fees and customer funding of capacity (recorded as deferred revenue) | $98.0M capacity reservation fees received in 9M 2026 (FY2025: $10.1M); $93.1M customer funding in deferred revenue; $199.1M remaining performance obligations on long-term capacity reservation arrangements | Revenue is recognized ratably as the stand-ready capacity reservation is provided. A minimum 10-year contract (with extensions) with an IGT  | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Baker Hughes Energy Services LLC (manufactured by GE Vernova as subcontractor) | Venture Global LNG, Inc. | 2026-03-05 | Reservation of dedicated manufacturing capacity | Redacted | Fifth Amended and Restated Letter of Agreement dated 5 Mar 2026. Baker Hughes 'shall cause to be reserved for VGLNG dedicated manufacturing  | https://www.sec.gov/Archives/edgar/data/2007855/000200785526000040/exhibit105-q12026.htm |
| Siemens Energy, Inc. | FirstEnergy (Mon Power and Potomac Edison) | 2026-10-28 | Gas turbine reservation agreement | Not disclosed; the plant is a 1,200 MW combined-cycle project with ~$2.7bn estimated capital investment | Reservation 'to support the proposed Maidsville Energy Center project schedule'. A CPCN was filed 13 Feb 2026. Data center agreements using  | https://www.sec.gov/Archives/edgar/data/1031296/000103129626000144/fe-20260930.htm |

## Dropped by verifiers (12)

- HD Hyundai Marine Engine (sx-ds-eq-castings): R&D and MOU stage. It does not make gas turbine castings commercially today. Revisit if a supply contract or qualification appears.
- Doosan Enerbility (sx-ds-eq-castings): Doosan is a gas turbine OEM and a buyer of castings, not a confirmed caster. Belongs at the OEM node, not this one.
- Crawford United (Komtek Forge) (large-forgings): CRAWA no longer exists as a listed company. Komtek Forge (IGT forgings) and CAD Enterprises were most likely part of the non-core businesses SPX sold on 2026-03-27 for $60M to an undisclosed buyer. Th
- Realloys (yttria-ysz-powder): Yttria is only an aspiration under evaluation. It is not produced.
- Lynas Rare Earths (yttria-ysz-powder): Not producing separated yttria today; a future ex-China source. Revisit in 2028. Also large cap.
- Energy Fuels (yttria-ysz-powder): No current or planned separated yttria production is disclosed. The EDGAR 'yttrium oxide' hit does not support yttria production.
- Crawford United Corp (Komtek Forge LLC) (compressor-airfoils): Wrong listing. CRAWA was acquired in February 2026. Komtek Forge belonged to the aerospace/industrial non-core businesses that SPX sold on 2026-03-27 to an undisclosed buyer, so it is no longer in a p
- US Strategic Metals (USSM) (cobalt): Pre-commercial and private, so it makes no product today. Keep only as a lead.
- Chilean Cobalt Corp. (cobalt): The exchange is OTCQB. There is no product, so this is a lead only.
- Electra Battery Materials (cobalt): There is no production today, and the planned product is battery sulfate rather than alloy-grade metal.
- Sulzer (thermal-spray-equipment): Sulzer does not make thermal-spray equipment; it sold Sulzer Metco to Oerlikon in 2014 (prior knowledge). Keep it in the hot-gas-path-repair node instead.
- Amaero Inc. (hip-services): The PM-HIP products are confirmed, but Amaero sells no HIP service for castings and has no IGT link. It does not fit this node.

