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
      - **L3 Ceramic cores and investment shell systems** `ceramic-cores-shell` (high, 9 makers)
        - **L4 Ceramic additive printers and slurries** `core-3d-printers` (medium, 0 makers)
        - **L4 Ceramic core injection tooling and additive core printers** `core-tooling-am` (medium, 6 makers)
        - **L4 High-temperature core firing furnaces and leaching autoclaves** `core-firing-kilns` (medium, 0 makers)
        - **L4 Precision core injection dies and presses** `core-injection-tooling` (low, 3 makers)
          - **L5 Hardened tool steel (H13-class) die blocks** `hardened-tool-steel` (medium, 0 makers)
          - **L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting** `core-die-machining-equipment` (medium, 0 makers)
        - **L4 Zircon sand/flour and fused silica flour** `calcined-zircon-flour` (medium, 9 makers)
          - **L5 Calcining kilns, micronizing mills and classifiers for zircon flour** `zircon-calcining-milling-equipment` (medium, 0 makers)
          - **L5 High-purity fused silica grain and flour** `fused-silica-flour-feed` (medium, 0 makers)
          - **L5 Zircon-bearing heavy mineral sands concentrate and primary zircon** `heavy-mineral-sands-zircon-concentrate` (medium, 0 makers)
      - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 5 makers)
        - **L3 Cobalt (superalloy grade)** `cobalt` (medium, 8 makers) (seen above)
        - **L3 Hafnium** `hafnium` (medium, 4 makers)
        - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers) (seen above)
        - **L3 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (high, 3 makers)
        - **L3 Tantalum metal (superalloy grade)** `tantalum` (medium, 0 makers)
        - **L3 Tungsten (APT, tungsten metal powder) for superalloy melting** `tungsten` (medium, 1 makers)
        - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers)
          - **L5 High-vacuum pumps and gate valves** `high-vacuum-pumps-valves` (medium, 0 makers)
          - **L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts** `high-purity-graphite-hot-zones` (medium, 9 makers)
            - **L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces** `cip-graphitization-furnaces` (low, 7 makers)
              - **L7 Graphitising furnace power supply, resistor cores and electrodes** `graphitisation-furnace-power-electrodes` (medium, 0 makers)
              - **L7 Large high-pressure vessel forgings and wire-winding for CIP frames** `large-pressure-vessel-forgings` (medium, 0 makers)
            - **L6 High-temperature halogen purification and CVD SiC coating for graphite** `cvd-sic-coating-and-purification` (medium, 0 makers)
            - **L6 Molybdenum and tungsten powder, sintering and rolling capacity** `mo-w-powder-sintering-capacity` (medium, 0 makers)
            - **L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (low, 4 makers)
              - **L7 Decant oil (FCC slurry oil) and coal tar feedstock** `decant-oil-coal-tar-feedstock` (medium, 0 makers)
              - **L7 Delayed coking and rotary calcining equipment for premium coke** `delayed-coker-calciner-equipment` (medium, 0 makers)
          - **L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software** `large-vacuum-chambers-controls` (medium, 7 makers)
            - **L6 Furnace process control software, thermal control and precision weighing/load cells** `furnace-control-software-weighing` (low, 3 makers)
              - **L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones** `furnace-hot-zone-graphite-heaters` (medium, 7 makers)
                - **L8 Calcined petroleum/pitch coke and coal-tar pitch binder** `needle-pitch-coke-binder` (medium, 0 makers)
                - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 0 makers)
                - **L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers)
                - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers)
              - **L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature** `high-temp-thermocouples-pyrometers` (medium, 0 makers)
              - **L7 PLC, SCADA and multi-zone power/temperature controllers** `plc-scada-industrial-controllers` (medium, 0 makers)
              - **L7 Strain-gage load cells for charge/melt weighing** `load-cells-strain-gauges` (medium, 0 makers)
            - **L6 Graphite heaters, insulation and ceramic crucibles** `graphite-heaters-insulation` (medium, 0 makers)
            - **L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters)** `mf-induction-power-supplies` (low, 6 makers)
              - **L7 High-current IGBT and SiC MOSFET power modules (1200V and above)** `sic-igbt-power-modules` (low, 10 makers)
                - **L8 200 mm silicon wafer fab capacity for IGBT dies** `8-inch-silicon-wafer-foundry` (high, 0 makers)
                - **L8 4H-SiC substrates (150/200 mm)** `sic-substrates` (medium, 0 makers)
                - **L8 Copper baseplates, silicone gel and gate-driver ICs** `cu-baseplate-gate-driver-ics` (medium, 0 makers)
                - **L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test)** `module-packaging-equipment` (medium, 0 makers)
                - **L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates** `amb-dbc-ceramic-substrates` (medium, 0 makers)
              - **L7 High-power load test benches and cooling-water skids for power supply production** `power-supply-test-equipment` (medium, 0 makers)
              - **L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads** `resonant-capacitors-water-cooled` (medium, 0 makers)
            - **L6 Large water-cooled stainless vacuum chambers and pumping** `water-cooled-vacuum-chambers` (medium, 0 makers)
          - **L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths** `ceramic-crucibles-and-liquid-metal-bath` (medium, 0 makers)
      - **L4 Hot isostatic pressing (HIP) presses and services** `hip-services` (medium, 6 makers)
      - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 0 makers)
      - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 10 makers)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
    - **L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263)** `combustor-sheet-alloys` (medium, 2 makers)
      - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 5 makers)
      - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (high, 5 makers)
      - **L4 Heavy rare earth separation (yttrium oxide 99.9%+)** `heavy-rare-earth-separation-yttrium` (high, 0 makers)
      - **L4 Spray-drying, sintering and plasma densification equipment for YSZ powder** `plasma-spray-powder-agglomeration` (medium, 0 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers) (seen above)
      - **L4 Zircon / zirconium oxychloride and zirconia powder** `zirconia-zircon-feedstock` (medium, 0 makers)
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
    - **L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings** `tbc-specialty-coatings` (high, 12 makers)
      - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 5 makers) (seen above)
      - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (high, 5 makers) (seen above)
      - **L4 Platinum for PtAl bond coats** `platinum-group-metal-pt` (medium, 0 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 9 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 5 makers) (seen above)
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
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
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
| Woodward, Inc. | NASDAQ:WWD | unknown (-) | combustion-hardware | keep | Fuel, combustion-control and fluid systems for industrial gas turbines (fuel metering, valves, actuators, combustion con | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | seamless-rolled-rings | keep | Seamless rolled rings (mostly nickel superalloy) for jet engines and gas turbines | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Glencore | LSE:GLEN | unknown (-) | cobalt | keep | Cobalt hydroxide (DRC: KCC, Mutanda) and refined cobalt metal (cathode at Nikkelverk, Norway; briquettes at Murrin Murri | https://www.sec.gov/Archives/edgar/data/1907184/000117184326001993/elbm20251231_20f.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mcraly-bond-coats | keep | In-house advanced coatings on its own cast IGT airfoils (captive, not sold separately) | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Sulzer | SIX:SUN | unknown (-) | hot-gas-path-repair | keep | Gas turbine component repair and recoating (HICoat XTR TBC for F-class buckets) | https://www.sulzer.com/-/media/files/services/rotating-equipment-services/gas-turbine-services/product-information/hicoat_xtr_houston_e10309_en_web.pdf |
| GE Vernova | NYSE:GEV | unknown (-) | hot-gas-path-repair | keep | OEM repair centers for hot-gas-path parts (Greenville, Singapore) | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Chemours Co (calcined zircon) | NYSE:CC | unknown (-) | ceramic-cores-shell | keep | Calcined zircon for the precision investment casting industry (shell/core filler input) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | tbc-specialty-coatings | keep | In-house advanced coatings on its airfoils, including for heavy-duty and small/mid-size industrial gas turbines | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Saint-Gobain | EPA:SGO | unknown (-) | tbc-specialty-coatings | keep | YSZ thermal spray powders (per existing chain map) | https://www.coatingsolutions.saint-gobain.com/products/thermal-spray/plasma-spray/powders/zirconia-based |
| SECO/WARWICK S.A. (includes Retech Systems) | WSE:SWG | unknown (-) | large-vacuum-chambers-controls | keep | Vector vacuum furnaces, VIM JetCaster (25 kg) furnaces for DS and single crystal castings, VIM equiaxed casting furnaces | https://www.secowarwick.com/en/news/secowarwick-signs-a-new-contract-in-the-chinese-aviation-sector/ |
| The Chemours Company | NYSE:CC | unknown (-) | calcined-zircon-flour | keep | Calcined zircon for precision investment casting, foundry, ceramics (mined at Starke, Florida and Offerman, Georgia per  | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Koppers Holdings Inc. | NYSE:KOP | [withheld] (2026-08-05) | needle-coke-pitch-isographite | keep_flagged | Coal tar pitch (carbon pitch) via CMC segment; used for aluminum anodes and steel/graphite electrodes; binder pitch for  | https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm |
| Vishay Precision Group, Inc. | NYSE:VPG | [withheld] (2026-08) | furnace-control-software-weighing | not_checked | Strain-gage load cells and force measurement (Stress-Tek, KELK) and foil strain gauges used in precision weighing; no ev | https://www.sec.gov/Archives/edgar/data/1487952/000143774926005982/vpg20251231_10k.htm |
| Oerlikon (Metco) | SIX:OERL | [withheld] (2026-08) | tbc-specialty-coatings | keep_flagged | YSZ, MCrAlY and other thermal spray powders and spray equipment; HOSP YSZ is its largest TBC material line | https://www.edisongroup.com/spark/oerlikon-six-oerl-materials-strength-drives-fy26-guidance-upgrade/ |
| Azad Engineering | NSE/BSE:AZAD | unknown (-) | hot-section-airfoils | keep_flagged | Precision-machined and finished hot-section nozzle vane segments and turbine airfoils for MHI gas turbines. It also make | https://www.business-standard.com/markets/news/azad-engineering-stock-flies-14-after-order-win-from-japan-s-mitsubishi-124110400167_1.html |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | sx-ds-eq-castings | keep_flagged | VIM superalloy and titanium investment castings (subsidiary Aerolloy), including for industrial gas turbine applications | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | superalloy-master-alloy | keep_flagged | VIM superalloy ingots (and castings) | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| Japan Steel Works | TSE:5631 | unknown (-) | large-forgings | keep_flagged | Large steel forgings (rotor shafts) from Muroran; turbine use in the latest filing not stated | https://finance-frontend-pc-dist.west.edge.storage-yahoo.jp/disclosure/20260713/20260710591715.pdf |
| PTC Industries / Aerolloy | NSE:PTCIL | unknown (-) | large-forgings | keep_flagged | Open-die forgings on a new 4,500/5,100 t press (aero focus; IGT wheels not confirmed) | https://www.angelone.in/news/stocks/ptc-industries-subsidiary-aerolloy-expands-aerospace-manufacturing-with-new-forging-system |
| Centerra Gold (Langeloth Metallurgical Facility) | TSX / NYSE:CG / CGAU | unknown (-) | rhenium | keep_flagged | Ammonium perrhenate and rhenium metal pellets, recovered as by-products of roasting molybdenum concentrate at Langeloth, | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| Oerlikon Metco (OC Oerlikon) | SIX:OERL | unknown (-) | yttria-ysz-powder | keep_flagged | YSZ thermal spray powders for TBC; recycling yttrium | https://www.mining.com/web/rare-earth-shortages-worsen-in-us-aerospace-chips-despite-trade-truce/ |
| USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) | NASDAQ:USAR | unknown (-) | yttria-ysz-powder | keep_flagged | Yttrium-bearing heavy mixed rare earth carbonate (MREC) from Serra Verde's Pela Ema mine in Brazil, with sales from Nov  | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| Morgan Advanced Materials (Technical Ceramics / Certech) | LSE:MGAM | unknown (-) | ceramic-cores-shell | keep_flagged | Merchant silica/alumina ceramic cores for investment-cast turbine blades (aero-led, IGT share unknown) | https://www.nasdaq.com/articles/morgan-advanced-materials-h1-earnings-call-highlights |
| Howmet Aerospace (captive cores) | NYSE:HWM | unknown (-) | ceramic-cores-shell | keep_flagged | Captive ceramic cores for its own IGT and aero castings (Morristown TN, Whitehall MI) | https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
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
| PVA TePla AG | Xetra:TPE | unknown (-) | vacuum-melting-casting-furnaces | keep_flagged | Vacuum and crystal-growing systems, including some metallurgical vacuum furnaces; turbine DS link unconfirmed. | https://www.secowarwick.com/en/ |
| ULVAC Inc. | Tokyo:6728 | unknown (-) | vacuum-melting-casting-furnaces | keep_flagged | Vacuum induction melting and sintering furnaces (named as a supplier in EMAT 10-Q for rare earth work); DS/SX casting no | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Morgan Advanced Materials (Certech) | LSE:MGAM | unknown (-) | ceramic-cores-shell | keep_flagged | Merchant injection-molded ceramic cores (P-52 material) for investment casting of turbine blades, made at Certech sites  | https://www.morganadvancedmaterials.com/en-gb/news-and-events/news/news-archive/half-year-2026-financial-results/ |
| Noritake Co., Limited | TSE:5331 | unknown (-) | ceramic-cores-shell | keep_flagged | Ceramic cores for precision casting (hollow turbine blades); researching 3D-printed cores | https://www.noritake.co.jp/eng/products/ceramic/middles/detail/113/ |
| Bodycote | LSE:BOY | unknown (-) | tbc-specialty-coatings | keep_flagged | Heat treatment and HIP for aerospace and IGT; also offers coatings (not verified for hot-section TBC) | https://www.bodycote.com/?p=83324 |
| Sulzer | SIX:SUN | unknown (-) | tbc-specialty-coatings | keep_flagged | HICoat and TBC coating services for F-class buckets (per existing chain map) |  |
| Tocalo | TYO:3433 | unknown (-) | tbc-specialty-coatings | keep_flagged | Thermal spray coating services; gas turbine exposure unverified |  |
| Tosoh Corp | TYO:4042 | unknown (-) | tbc-specialty-coatings | keep_flagged | Zirconia powders (yttria-stabilized); coating-grade link unverified |  |
| Daiichi Kigenso Kagaku Kogyo (DKKK) | TYO:4082 | unknown (-) | tbc-specialty-coatings | keep_flagged | Zirconium chemicals and zirconia; turbine coating grade unverified | https://dempa-digital.com/?p=698828 |
| Sandvik (Osprey) | STO:SAND | unknown (-) | tbc-specialty-coatings | keep_flagged | Gas-atomized MCrAlY and alloy powders |  |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | large-vacuum-chambers-controls | not_checked | Induction heating and melting systems, power supplies, transformers, inverters; built to customer specification | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| PVA TePla AG | Xetra:TPE | unknown (-) | large-vacuum-chambers-controls | not_checked | Vacuum and crystal-growing furnaces (semiconductor focus); DS casting relevance not established | https://stock3.com/news/pva-tepla-reitet-auf-der-ki-welle-auftragseingang-164-17061611 |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite (Kagawa; CIP grades), machined graphite and carbon-carbon parts; semiconductor and furnace hot-zone u | https://newswitch.jp/p/41808 |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic and extruded graphite, graphite felt/insulation, CFC parts for high-temperature furnaces. | https://www.nasdaq.com/articles/graphite-market-forecast-top-trends-graphite-2026 |
| SGL Carbon SE | Xetra:SGL | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic and fine-grain graphite, rigid and soft graphite felt insulation, CFC and SiC-coated parts for high-temperatur | https://www.nasdaq.com/articles/graphite-market-forecast-top-trends-graphite-2026 |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic fine-grain graphite plus graphite electrodes (Japanese headline indicates restructuring of electrode business) | https://www.nikkan.co.jp/articles/view/00628563 |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic (fine-grain special) graphite, a minor business versus IC substrates and ceramics | none |
| Entegris (POCO Graphite) | NASDAQ:ENTG | unknown (-) | high-purity-graphite-hot-zones | not_checked | POCO specialty fine-grain graphite, mainly semiconductor and EDM |  |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | calcined-zircon-flour | keep_flagged | Zircon sand co-product of mineral sands (Namakwa, KZN, Cooljarloo); foundry molding sand use named in 10-K; investment-c | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm |
| Iluka Resources | ASX:ILU | unknown (-) | calcined-zircon-flour | keep_flagged | Zircon sand and concentrate from Western Australian and Murray Basin mines; casting-grade flour not verified | https://announcements.asx.com.au/asxpdf/20260728/pdf/0723lrry1qs81t.pdf |
| Kenmare Resources plc | LSE/Euronext Dublin:KMR | unknown (-) | calcined-zircon-flour | keep_flagged | Primary zircon and zircon concentrate from Moma, Mozambique | https://www.miningweekly.com/article/ilmenite-market-conditions-remained-challenging-zircon-market-continued-to-tighten-in-q3-kenmare-2026-10-15 |
| Rio Tinto (Richards Bay Minerals, QMM Madagascar) | LSE/ASX/NYSE:RIO | unknown (-) | calcined-zircon-flour | keep_flagged | Zircon (RBM) and zirsil (QMM) as co-products | https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm |
| 3M Company (fused silica for investment casting) | NYSE:MMM | unknown (-) | calcined-zircon-flour | keep_flagged | Fused silica grains, flours and advanced shell systems for investment casting | https://multimedia.3m.com/mws/media/1048978O/3m-fused-silica-advanced-shell-systems-gm2.pdf |
| Imerys (investment casting line; zircon sourcing unverified) | Euronext Paris:NK | unknown (-) | calcined-zircon-flour | keep_flagged | Minerals for investment casting (page exists; products not read) | https://imerys.com/da/node/1828 |
| Oerlikon Metco (Oerlikon Surface Solutions) | SIX:OERL | unknown (-) | yttria-ysz-powder | keep_flagged | YSZ thermal spray powders (from existing node knowledge, not re-verified) |  |
| SECO/WARWICK S.A. (Retech Systems) | WSE:SWG | unknown (-) | furnace-control-software-weighing | not_checked | DS/SC and VIM furnaces with in-house PLC/PC control and closed-loop temperature and withdrawal control. | https://www.secowarwick.com/wp-content/uploads/2016/03/Vacuum-Induction-Melting-Furnaces-VIM.pdf |
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | mf-induction-power-supplies | not_checked | Induction heating and melting systems, including power supplies, from the Engineered Products segment (Ajax Tocco Magnet | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| GrafTech International Ltd | NYSE:EAF | unknown (-) | needle-coke-pitch-isographite | keep_flagged | Petroleum needle coke at Seadrift (Port Lavaca, Texas), mostly consumed internally for graphite electrodes; also says it | https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm |
| Phillips 66 | NYSE:PSX | unknown (-) | needle-coke-pitch-isographite | keep_flagged | Petroleum needle coke (specialty), named by GrafTech and Novonix as a producer/supplier | https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm |
| Kobe Steel (Kobelco) Machinery - Isostatic Pressing | TSE:5406 | unknown (-) | cip-graphitization-furnaces | not_checked | Wet-bag and dry-bag CIPs for carbon, refractories, ceramics | https://www.kobelco.co.jp/english/products/machinery/ip/cip/ |
| SECO/WARWICK | WSE:SWG | unknown (-) | cip-graphitization-furnaces | not_checked | Graphitization furnace (chamber/hydrogen/graphite) listed | https://www.directindustry.com/prod/seco-warwick/product-16223-2659007.html |
| Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Fangda (graphite makers) | public | unknown (-) | cip-graphitization-furnaces | not_checked | Mostly build/specify own Acheson/LWG furnaces; they are customers of this node, not merchant suppliers (unconfirmed) | https://www.toyotanso.co.jp/Brand/index_en.html |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | furnace-hot-zone-graphite-heaters | keep_flagged | Isotropic graphite, C/C composites, machined furnace parts; strongest in SiC semiconductor and furnace uses | https://edinetdb.jp/company/E01223/text?fy=2025 |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | furnace-hot-zone-graphite-heaters | keep_flagged | Fine carbon (isotropic graphite) and graphite electrodes; casting hot-zone supply not verified | https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm |
| SGL Carbon SE | Xetra:SGL | unknown (-) | furnace-hot-zone-graphite-heaters | keep_flagged | Isostatic and extruded graphite, graphite felt, C/C composites for high-temperature furnaces (general knowledge, unsourc | https://www.sec.gov/Archives/edgar/data/1315257/000095017024052678/kop-20240331.htm |
| Mersen SA | Euronext Paris:MRN | unknown (-) | furnace-hot-zone-graphite-heaters | keep_flagged | Isostatic graphite, graphite felt and C/C parts for high-temperature furnaces (general knowledge, unsourced) | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | furnace-hot-zone-graphite-heaters | not_checked | POCO premium graphite for EDM electrodes, glass contact, aerospace, optical; graphite synthesis. Hot-zone supply to cast | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | furnace-hot-zone-graphite-heaters | not_checked | Thermal ceramics, carbon and graphite products, furnace insulation (general knowledge) | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Infineon Technologies | XETRA/Frankfurt:IFX | unknown (-) | sic-igbt-power-modules | not_checked | IGBT and SiC modules (EconoDUAL, PrimePACK, XHP, 62 mm) - market leader in IGBT modules | https://www.cls.cn/detail/2369925 |
| Mitsubishi Electric | TSE:6503 | unknown (-) | sic-igbt-power-modules | not_checked | IGBT (HVIGBT, LV100), SiC MOSFET modules; Yole 2025 rank 4 in power semiconductors | https://eetimes.itmedia.co.jp/ee/spv/2604/16/news070.html |
| Fuji Electric | TSE:6504 | unknown (-) | sic-igbt-power-modules | keep_flagged | IGBT modules (X series, 7th gen), SiC hybrid/full-SiC modules for industrial drives | https://eetimes.itmedia.co.jp/ee/spv/2607/10/news072_2.html |
| Wolfspeed | NYSE:WOLF | unknown (-) | sic-igbt-power-modules | keep_flagged | SiC MOSFET dies and power modules; SiC substrates/wafers | https://www.businesswire.com/news/home/20260204660401/en/Wolfspeed-Reports-Financial-Results-for-the-Second-Quarter-of-Fiscal-2026 |
| StarPower Semiconductor (斯达半导体) | SSE:603290 | unknown (-) | sic-igbt-power-modules | keep_flagged | IGBT modules (1200V-1700V) for industrial, new energy, EV; SiC modules; 2025 revenue RMB4.012bn (+18.3%) | https://finance.sina.cn/stock/jdts/2026-07-12/detail-inihpucx7855644.d.html |
| Macmic Science & Technology (宏微科技) | SSE STAR:688711 | unknown (-) | sic-igbt-power-modules | keep_flagged | IGBT and fast-recovery diode modules, SiC modules | https://finance.sina.cn/stock/jdts/2026-07-12/detail-inihpucx7855644.d.html |
| Vishay Intertechnology | NYSE:VSH | unknown (-) | sic-igbt-power-modules | keep_flagged | IGBT and MOSFET power modules for solar inverters and HEV/EV (low-to-mid volume, inside Diodes business) | https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm |
| Littelfuse (IXYS) | NASDAQ:LFUS | unknown (-) | sic-igbt-power-modules | keep_flagged | IGBT and SiC power semiconductors and modules (IXYS heritage); SEC search flags Littelfuse as IGBT maker (10 hits) | https://www.sec.gov/Archives/edgar/data/889331/000162828026067807/lfus-20260926.htm |
| STMicroelectronics | NYSE/Euronext Paris/Borsa Italiana:STM | unknown (-) | sic-igbt-power-modules | not_checked | SiC MOSFET and IGBT devices and modules (ACEPACK) | https://www.cls.cn/detail/2369925 |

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
- Qualified makers: unknown
- Concentration: Captive-dominated: Howmet, PCC, Doncasters and Chromalloy make most cores in-house; merchant cores come from a handful (Morgan/Certech, CoorsTek, Noritake, Avignon, Chinese makers). Not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DPC Holdings (Doncasters, captive cores) | UK/Germany | NYSE:DPC | [withheld] | not_checked | Captive |  |
| Morgan Advanced Materials (Technical Ceramics / Certech) | UK | LSE:MGAM | unknown | keep_flagged | Leader among merchant core makers (estimate). Small/mid cap; market cap not foun |  |
| Howmet Aerospace (captive cores) | US | NYSE:HWM | unknown | keep_flagged | Captive leader |  |
| PCC Airfoils (captive) | US | subsidiary | unknown | not_checked | Captive |  |
| Morgan Advanced Materials (Certech) | United Kingdom | LSE:MGAM | unknown | keep_flagged |  |  |
| Noritake Co., Limited | Japan | TSE:5331 | unknown | keep_flagged |  |  |
| Precision Castparts (PCC) |  | subsidiary | unknown | keep_flagged |  |  |
| Chemours Co (calcined zircon) | US | NYSE:CC | unknown | keep |  |  |
| Lithoz / Prodways / Tethon 3D |  | private | unknown | not_checked |  |  |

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

### L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings (`tbc-specialty-coatings`)

- Substitution: Zirconia stabilized with magnesium or calcium instead of yttria, plus yttrium recycling (Under test by aerospace suppliers (Kitco/Reuters, 2026-09-21). Not qualified; durability at turbine temperatures is unproven and each part needs requalification. Low near-term feasibility.); Gadolinium zirconate or other rare-earth zirconate topcoats (Used for higher temperatures, but gadolinium is also a Chinese-controlled rare earth, so it is no escape.); Uncoated or ceramic matrix composite (CMC) parts (CMCs need EBCs, which usually contain yttrium or ytterbium silicates; no relief.)
- Qualified makers: unknown
- Concentration: Not quantified; qualified hot-section coating capacity sits with OEMs and a few independents (Howmet in-house, Chromalloy, Linde, Oerlikon, Sulzer).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon (Metco) | Switzerland | SIX:OERL | [withheld] | keep_flagged |  |  |
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Vertically integrated airfoil maker with captive coatings |  |
| Chromalloy |  | private | unknown | not_checked | Largest independent coater and repairer; goal to double the business in 3-5 year |  |
| Linde Advanced Material Technologies (Praxair Surface Technologies) |  | subsidiary | unknown | keep_flagged | One of the two largest merchant powder-plus-coating suppliers |  |
| Bodycote | UK | LSE:BOY | unknown | keep_flagged |  |  |
| Sulzer | Switzerland | SIX:SUN | unknown | keep_flagged |  |  |
| Tocalo | Japan | TYO:3433 | unknown | keep_flagged |  |  |
| Tosoh Corp | Japan | TYO:4042 | unknown | keep_flagged |  |  |
| Daiichi Kigenso Kagaku Kogyo (DKKK) | Japan | TYO:4082 | unknown | keep_flagged |  |  |
| Saint-Gobain | France | EPA:SGO | unknown | keep |  |  |
| Hoganas |  | private | unknown | not_checked |  |  |
| Sandvik (Osprey) | Sweden | STO:SAND | unknown | keep_flagged |  |  |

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
- Qualified makers: unknown
- Concentration: China dominates yttrium oxide separation; non-China supply is pre-commercial.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | keep_flagged | Leader in thermal spray materials |  |
| ReElement Technologies | US | private | unknown | not_checked | Entrant, ex-China |  |
| USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) | United States (mine in Brazil, metals plant in UK) | NASDAQ:USAR | unknown | keep_flagged | Upgrade of an existing not_checked entry. It is one of the first ex-China source | supply_agreement US SIIE, LLC 2026-11 |
| Oerlikon Metco (Oerlikon Surface Solutions) |  | SIX:OERL | unknown | keep_flagged |  |  |
| Saint-Gobain, Tosoh, Daiichi Kigenso (existing node makers) |  | unknown | unknown | not_checked |  |  |
| Energy Fuels Inc. |  | NYSE American / TSX:UUUU | unknown | drop |  |  |
| IperionX Ltd |  | NASDAQ / ASX:IPX | unknown | drop |  |  |
| IMC Rare Earths Ltd |  | ASX / SEC filer (6-K):IMC | unknown | drop |  |  |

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

### L4 Zircon sand/flour and fused silica flour (`calcined-zircon-flour`)

- Substitution: Fused silica flour/grain (3M, Chinese suppliers) replacing part of zircon flour in backup/shell layers (Partial. Common for backup coats; prime coats against reactive superalloys (Hf, Ti, Al, Y) generally still use zircon or yttria/alumina. A Chinese seller claims partial replacement is possible (unverified).); Alumina, yttria or cobalt-aluminate facecoats (Used for reactive alloys but costlier; not found in sourced evidence here.)
- Qualified makers: unknown
- Concentration: Few non-Chinese producers; Chemours is the only verified North American calcined casting-grade source; global primary zircon is dominated by Iluka, Tronox, Rio Tinto, Kenmare plus Chinese output (share figures not verified).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| The Chemours Company | US | NYSE:CC | unknown | keep | Major North American calcined zircon supplier |  |
| Tronox Holdings plc | UK/US (mines in South Africa, Australia, Brazil) | NYSE:TROX | unknown | keep_flagged | One of the largest zircon producers globally |  |
| Iluka Resources | Australia | ASX:ILU | unknown | keep_flagged | Largest zircon producer outside China by common accounts (not verified here) |  |
| Kenmare Resources plc | Ireland / Mozambique (Moma) | LSE/Euronext Dublin:KMR | unknown | keep_flagged | Mid-size producer; supply constrained |  |
| Rio Tinto (Richards Bay Minerals, QMM Madagascar) | UK/Australia | LSE/ASX/NYSE:RIO | unknown | keep_flagged | Large producer; zircon immaterial to group |  |
| 3M Company (fused silica for investment casting) | US | NYSE:MMM | unknown | keep_flagged | Substitute-side supplier (fused silica) |  |
| Remet Corporation (private; owner not confirmed) | US/UK | private | unknown | not_checked | Shell-materials processor |  |
| Imerys (investment casting line; zircon sourcing unverified) | France | Euronext Paris:NK | unknown | keep_flagged | Unknown |  |
| Chinese zircon flour and fused silica traders/processors (e.g. Lianyungang Chemsize) | China | unknown | unknown | not_checked | Low-cost fringe supply; aerospace qualification unlikely |  |
| Energy Fuels Inc (Base Resources Toliara/Kwale, Donald JV) | US | NYSE American / TSX:UUUU | unknown | drop | Emerging; zircon as co-product |  |

### L4 Precision core injection dies and presses (`core-injection-tooling`)

- Substitution: Ceramic 3D printing of cores (3DCeram/Sinto, Avignon Ceramic partnership) removes the injection die for prototypes and complex cores (Growing for prototypes and low volume; not shown at production volume for turbine airfoils); Additively manufactured die inserts with conformal thermal control (Gardner with Material Solutions and Invest Tech) improve die performance but still need dies (Already used; reduces die iteration, does not remove the die)
- Qualified makers: unknown; likely a handful of specialist toolmakers plus captive tool rooms
- Concentration: Largely captive within the three or four big airfoil casters and core makers; external toolmakers are few and opaque.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Gardner Aerospace (Gardner Group, Derby UK) | UK | private | unknown | not_checked | specialist toolmaker |  |
| Mayo Engineering | UK | private | unknown | not_checked |  |  |
| Laxminarayan Technologies (Kolhapur) | India | private | unknown | not_checked |  |  |
| Howmet Aerospace (captive tool rooms, ceramics) |  | NYSE:HWM | unknown | drop |  |  |
| PCC Airfoils / Howmet-type captives (Berkshire Hathaway) |  | subsidiary | unknown | drop |  |  |
| Sinto Group | Japan | TSE:6339 | unknown | drop |  |  |
| Morgan Advanced Materials (Certech) | UK | LSE:MGAM | unknown | drop |  |  |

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
- Constraint: Per the existing node, effectively two Western builders (ALD, Von Ardenne) with custom long-lead systems; Chromalloy commissioned a new line in 2025.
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
- Constraint: Not shown to be scarce; the existing node says materials are the acute constraint.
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
- Qualified makers: At least 3 Western builders (ALD, Consarc, Retech); exact qualified count unknown.
- Concentration: Few qualified Western DS/SX builders: ALD (AMG), Consarc (Inductotherm), Retech (SECO/WARWICK), plus small Centorr; China relies on imports for some furnace types.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Retech Systems (SECO/WARWICK) | US (parent Poland) | Warsaw Stock Exchange:SWG | [withheld] | keep | Challenger | purchase_order Unnamed customer serving the power generation turbine industry |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep | Leader | purchase_order Various (unnamed) turbine blade casting and coating customers 2025 $317M intake (2025) |
| Centorr Vacuum Industries | US | private | unknown | not_checked | Niche |  |
| ALD Vacuum Technologies GmbH | Germany (US site in Rolla/Hanau group) | Euronext Amsterdam:AMG | unknown | keep_flagged | Leading Western builder |  |
| PVA TePla AG |  | Xetra:TPE | unknown | keep_flagged | Unconfirmed |  |
| Shenyang Vacuum Technology Institute and other Chinese builders | China | unknown | unknown | not_checked |  |  |
| ULVAC Inc. | Japan | Tokyo:6728 | unknown | keep_flagged |  |  |
| Consarc Corporation | USA (Rancocas NJ) | subsidiary | unknown | drop | Major Western builder |  |

### L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts (`high-purity-graphite-hot-zones`)

- Constraint: Not researched in this run.
- Substitution: Carbon-fibre composite (CFC) / carbon felt heaters and shields, or extruded/moulded (non-isostatic) graphite (Partial for non-critical zones (insulation, shields); isostatic fine-grain graphite preferred for heaters and large-section parts. Inference, unverified.); Molybdenum / tungsten metal hot zones (all-metal) (Established alternative for clean carbon-free hot zones; costlier, heavier, and a redesign for an installed LMC/Bridgman furnace. Inference, unverified.)
- Qualified makers: unknown; casting-specific qualified count not found
- Concentration: Isostatic graphite appears concentrated in a few Japanese and Western makers (Toyo Tanso, Tokai Carbon, Ibiden, SGL, Mersen, Entegris/POCO, Schunk) plus a growing Chinese tier; unverified, from background knowledge.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged | Global leader in isostatic graphite (background knowledge; not verified this run |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged | Large Western graphite specialist |  |
| SGL Carbon SE | Germany | Xetra:SGL | unknown | keep_flagged | Major Western maker |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged | Secondary to Toyo Tanso in isostatic graphite (background knowledge) |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged | Niche (background knowledge, unverified) |  |
| Entegris (POCO Graphite) | United States | NASDAQ:ENTG | unknown | not_checked | US specialty graphite; large cap |  |
| Plansee Group (incl. Global Tungsten & Powders) | Austria / US | private | unknown | not_checked | Leading refractory-metal hot zone maker (background knowledge) |  |
| Schunk Carbon Technology | Germany | private | unknown | not_checked |  |  |
| Chinese isostatic graphite makers (e.g. Fangda Carbon, others) | China | unknown | unknown | not_checked |  |  |
| H.C. Starck Solutions (Masan High-Tech Materials) | Germany / Vietnam | HOSE:MSR | unknown | drop | Refractory metal specialist (background knowledge) |  |

### L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software (`large-vacuum-chambers-controls`)

- Constraint: Chinese sources cite control software and precision weighing as the gap; no Western supplier data found.
- Substitution: Buy blades from existing casters rather than build new furnaces (Short-term only; casters are the same constrained base); Additive manufacturing of airfoils / equiaxed or DS instead of SX for industrial turbines (Partial; heavy-duty turbine first-stage blades still need DS/SX); Domestic Chinese furnace builders (Chinese sources cite control software and precision weighing as the gap) (Chinese buyers still import from SECO/WARWICK, indicating gap persists; no Chinese builder named in searches)
- Concentration: Few qualified DS/SX furnace builders (SECO/WARWICK, ALD/AMG, Consarc and a few Chinese in-house or domestic builders). Sub-assembly supplier data is not publicly disclosed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. (includes Retech Systems) | Poland | WSE:SWG | unknown | keep |  | purchase_order Chinese aviation/gas turbine manufacturers (unnamed) 2025-09 to 2025-11 |
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | unknown | not_checked |  |  |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) | US | NASDAQ:PKOH | unknown | not_checked |  |  |
| Consarc Corporation |  | private | unknown | not_checked |  |  |
| Inductotherm Group / Pillar Induction |  | private | unknown | not_checked |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |
| PVA TePla AG | Germany | Xetra:TPE | unknown | not_checked |  |  |

### L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces (`cip-graphitization-furnaces`)

- Constraint: Not researched; large CIP vessels and baking/graphitising furnaces plausibly gate capacity.
- Substitution: Extruded or vibration-moulded graphite (coarser grain) instead of isostatic (Poor for SC/DS furnace heaters needing fine grain/high strength/purity; fine for some other parts); Carbon-carbon composite heaters and insulation instead of isostatic graphite (Partial, already widely used in vacuum furnace hot zones); LWG vs Acheson furnace (process choice) (Interchangeable routes; LWG has lower energy use and shorter cycle per a supplier-directory source)
- Qualified makers: unknown
- Concentration: Large-vessel CIP supply appears concentrated in a handful of makers (Quintus, Kobelco, Chinese domestic firms); graphitisation furnaces are largely in-house at graphite makers. Evidence thin.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quintus Technologies (Avure lineage) | Sweden | private | unknown | not_checked | Leading Western large-CIP maker |  |
| Kobe Steel (Kobelco) Machinery - Isostatic Pressing | Japan | TSE:5406 | unknown | not_checked |  |  |
| Avure Technologies (historic) / Mersen in-house press |  | unknown | unknown | not_checked |  |  |
| TPY / Chinese CIP makers (Chinasun, Pacific Machine) | China | private | unknown | not_checked |  |  |
| Ajax TOCCO Magnethermic | USA | subsidiary | unknown | keep_flagged |  |  |
| SECO/WARWICK | Poland | WSE:SWG | unknown | not_checked |  |  |
| Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Fangda (graphite makers) |  | public | unknown | not_checked |  |  |

### L6 Furnace process control software, thermal control and precision weighing/load cells (`furnace-control-software-weighing`)

- Constraint: Chinese sources cited by the context file name control software and precision weighing as the gap; my Chinese search found no direct furnace-level confirmation.
- Substitution: Off-the-shelf PLC/SCADA and temperature controllers (Siemens, Eurotherm-type) integrated by the builder (High for hardware; the recipe-specific control tuning and thermal model is the proprietary part and is hard to substitute without years of casting data.); Chinese in-house developed continuous temperature measurement and interface control (CAS Institute of Metal Research) (Medium; research-level, reported by IMR award notice.)
- Concentration: Control stack is builder in-house at SECO/WARWICK (Retech) and ALD; component layer (load cells, PLCs) is fragmented. Low-priority node: no evidence of a stand-alone bottleneck.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vishay Precision Group, Inc. | US | NYSE:VPG | unknown | not_checked | Component maker (generic weighing); furnace link unconfirmed |  |
| SECO/WARWICK S.A. (Retech Systems) | Poland | WSE:SWG | unknown | not_checked | Builder with in-house controls |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | Euronext Amsterdam:AMG | unknown | not_checked | Builder; control stack in-house is unconfirmed |  |

### L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters) (`mf-induction-power-supplies`)

- Constraint: Few builders (Inductotherm, Ajax Tocco, Pillar); no shortage data found.
- Substitution: Older SCR/thyristor and motor-generator medium-frequency supplies (Feasible but lower efficiency and controllability. Still installed in the field.); SiC MOSFET modules in place of IGBT (Already being adopted (Trumpf TruHeat MF G3 is SiC-based; SiCtech and Wolfspeed sell SiC induction modules). Not a substitute for the supply, but a technology shift that moves the bottleneck to the semiconductor.); In-house power supplies built by the furnace maker (ALD and Consarc-type builders typically integrate third-party supplies. Not verified.)
- Qualified makers: unknown
- Concentration: Few named Western builders (Inductotherm, Ajax Tocco, Pillar, Trumpf, Ultraflex). I found no verified share data and no shortage evidence. The Chinese, Japanese, Korean and Indian induction vendors were not researched.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | US | NASDAQ:PKOH | unknown | not_checked | One of the main Western builders. Its induction business serves ferrous and non- |  |
| Inductotherm Group (Inductotherm Corp; includes Consarc, Inductoheat, Radyne) | US | private | unknown | not_checked | The largest Western induction vendor. |  |
| TRUMPF Huettinger (TruHeat MF G3) | Germany | private | unknown | not_checked | Specialist in SiC-based generators, but its range tops out at 300 kW per unit, b |  |
| Pillar Induction | US | private | unknown | not_checked | Named maker only; no new evidence. |  |
| SiCtech Induction |  | unknown | unknown | not_checked | Module vendor, not a finished-supply maker. |  |
| Ultraflex Power Technologies | US | private | unknown | not_checked | Small private builder. |  |

### L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite (`needle-coke-pitch-isographite`)

- Constraint: Needle coke is tight in electrode segment (GrafTech 10-K: pitch needle coke is made from coal tar pitch). Isostatic grades use finer isotropic cokes; supply tightness not verified.
- Substitution: Pitch-derived mesophase or coal-tar-based coke instead of petroleum isotropic coke (Already used by some producers; grade-specific, needs requalification); Carbon-carbon composite or CFC hot zones replacing isostatic graphite heaters (Partial; used in some furnace hot zones, does not remove the coke and pitch dependency (pitch/PAN based)); Molybdenum or tungsten heaters (Possible in some vacuum furnaces; casting furnaces for SX/DS commonly use graphite, so limited)
- Qualified makers: unknown
- Concentration: Ex-China needle coke is concentrated in four producers per GrafTech 10-K; isotropic-grade coke and binder pitch concentration not established.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Koppers Holdings Inc. | US (operations incl. Denmark, Australia, China, UK) | NYSE:KOP | unknown | keep_flagged | Coal tar pitch supplier, listed small cap |  |
| GrafTech International Ltd | US | NYSE:EAF | unknown | keep_flagged | One of four ex-China needle coke producers |  |
| Phillips 66 | US | NYSE:PSX | unknown | keep_flagged | Large cap, one line only |  |
| Chinese needle/pitch coke makers (various) | China | unknown | unknown | not_checked |  |  |
| Petrocokes Japan Ltd. | Japan | subsidiary | unknown | drop |  |  |
| Rain Carbon Inc. | US/India/Europe | subsidiary | unknown | drop |  |  |

### L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones (`furnace-hot-zone-graphite-heaters`)

- Constraint: Not researched here; hot-zone thermal design sets the gradient. Worth a dedicated check (isostatic graphite and C/C suppliers).
- Substitution: C/C composite heaters, baffles and fasteners instead of monolithic graphite (Already used; higher cost, same carbon supplier base.); Refractory metal (Mo, W, Ta) heaters and shields (Feasible for shields; low for main heaters in large induction or Bridgman hot zones.)
- Qualified makers: Unknown
- Concentration: Not established from sources. Likely a handful of non-Chinese isostatic and felt producers plus Chinese suppliers (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged | Among the largest isostatic graphite producers (general knowledge, unsourced) |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged | Major Japanese graphite player |  |
| SGL Carbon SE | Germany | Xetra:SGL | unknown | keep_flagged | Leading European furnace graphite and felt supplier |  |
| Mersen SA | France | Euronext Paris:MRN | unknown | keep_flagged | Major isostatic graphite and furnace felt supplier |  |
| Entegris, Inc. (POCO Graphite) | United States | NASDAQ:ENTG | unknown | not_checked | Fine-grain specialty graphite, small part of a semiconductor materials group |  |
| Morgan Advanced Materials | United Kingdom | LSE:MGAM | unknown | not_checked | Already in engine; link to this node is hypothesis |  |
| Schunk Carbon Technology | Germany | private | unknown | not_checked |  |  |

### L7 High-current IGBT and SiC MOSFET power modules (1200V and above) (`sic-igbt-power-modules`)

- Constraint: No shortage data found for these modules in induction use. Large-module suppliers are concentrated (Infineon, Mitsubishi Electric, Fuji Electric, Semikron Danfoss, Wolfspeed for SiC). That list is from my own knowledge and not verified here, apart from Wolfspeed marketing SiC for induction heating (search snippet).
- Substitution: Switch between Si IGBT and SiC MOSFET modules (Partial: needs gate-drive and resonant-tank redesign; SiC allows higher frequency and is already marketed for induction heating (Wolfspeed). Both draw on tight supply.); Second-source module from another maker in same footprint (Infineon, Mitsubishi, Fuji, Semikron Danfoss, Chinese makers such as StarPower, Macmic) (Good for standard footprints; Chinese IGBT makers are the likeliest price-down source when the shortage eases (Futurum). Qualification is the cost.); Discrete IGBTs in parallel instead of modules, or thyristor/older topology induction supplies (Possible at lower power/frequency; thyristor-based supplies are a legacy option but inferior in control. Furnace OEMs mostly use modules.)
- Qualified makers: At least 8 credible module makers for 1200V+ (Infineon, Mitsubishi, Fuji, Semikron Danfoss, Wolfspeed, StarPower, Macmic, Littelfuse and others); standard footprints are multi-sourced.
- Concentration: Large-module supply concentrated in about five or six firms (Infineon, Mitsubishi Electric, Fuji Electric, Semikron Danfoss, onsemi/ST, plus Chinese StarPower and Macmic); roughly based on press rankings (Omdia, Yole), unverified. Furnace OEMs are minor buyers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Infineon Technologies | Germany | XETRA/Frankfurt:IFX | unknown | not_checked | Largest power module maker; large cap, one line |  |
| Mitsubishi Electric | Japan | TSE:6503 | unknown | not_checked | Top-4 global; new Fukuoka plant Oct 2026; Mar 2026 basic agreement to integrate  |  |
| Fuji Electric | Japan | TSE:6504 | unknown | keep_flagged | Top-5 Japanese power semiconductor maker (Yole 2025) |  |
| Semikron Danfoss | Germany | private | unknown | not_checked | Module specialist (not a wafer-fab giant) |  |
| Wolfspeed | US | NYSE:WOLF | unknown | keep_flagged | SiC specialist; exited Chapter 11 29 Sep 2025; marketed for induction heating (p |  |
| StarPower Semiconductor (斯达半导体) | China | SSE:603290 | unknown | keep_flagged | Largest Chinese IGBT module maker; RMB1.5bn convertible approved for SiC/GaN mod |  |
| Macmic Science & Technology (宏微科技) | China | SSE STAR:688711 | unknown | keep_flagged | Small-cap Chinese IGBT module maker; raised some IGBT prices [withheld] in 2026 |  |
| Vishay Intertechnology | US | NYSE:VSH | unknown | keep_flagged | Minor module player; diversified |  |
| Littelfuse (IXYS) | US | NASDAQ:LFUS | unknown | keep_flagged | Mid-cap; power modules a minority of revenue |  |
| STMicroelectronics | Switzerland/France/Italy | NYSE/Euronext Paris/Borsa Italiana:STM | unknown | not_checked | Top-4 power semiconductor firm per Omdia (via CLS); large cap, one line |  |
| Alpha & Omega Semiconductor | US | NASDAQ:AOSL | unknown | drop | Marginal for this node |  |
| Toshiba / Rohm (planned power semiconductor integration) | Japan | TSE:6502 (Toshiba delisted 2023, private under JIP) / 6963 (Rohm) | unknown | drop | Rohm is TSE-listed; Toshiba is private (JIP-owned); March 2026 basic agreement w |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L3 Ceramic cores and investment shell systems (`ceramic-cores-shell`)

Claims by class: hypothesis 8, unknown 1 | priority high

1. **Product**: Leachable ceramic cores (silica-based with zircon/cristobalite fillers, or alumina-based for reactive alloys) injection-molded or 3D-printed, fired, and leached out to form internal cooling passages in single-crystal/DS cast blades and vanes; plus multi-layer ceramic shell (fused silica/zircon/alumina flours and colloidal silica or ethyl-silicate binders) over wax patterns. Large IGT cores are long, thin and fragile.
2. **Demand growth to 2030**: GE Aerospace expects airfoil (blade and vane) demand to grow roughly 30% by 2030; gas turbine OEM backlogs (GE Vernova 122 GW incl. reservations; Siemens Energy 104 GW commitments) imply sustained rising cooled-airfoil and core demand. No core-specific unit forecast found. (Trade press summary of GE Aerospace statement; core volume tracks cooled airfoil casting volume.) [hypothesis] <https://leehamnews.com/2026/09/09/ge-aerospace-moves-to-secure-critical-engine-casting-capacity/>
3. **Makers**: 9 makers: 1 keep, 5 keep_flagged, 3 not_checked; listed: Morgan Advanced Materials (Technical Ceramics / Certech) (LSE:MGAM), Howmet Aerospace (captive cores) (NYSE:HWM), DPC Holdings (Doncasters, captive cores) (NYSE:DPC), PCC Airfoils (captive) (subsidiary), Morgan Advanced Materials (Certech) (LSE:MGAM), Noritake Co., Limited (TSE:5331)
4. **Capacity**: unknown (No maker publishes core capacity; most capacity is captive (Howmet, PCC, Doncasters, Chromalloy).) [unknown]
5. **Capacity expansions**: Howmet Aerospace (NYSE:HWM); Whitehall, Michigan casting plant expansion completed April 2026 enabling ceramic core production for jet engines and gas turbines; April 2026; completed [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; Doncasters; Three-year program adding DS furnace capacity and large coremaking capability (Bochum); 2025-2027; under_construction [hypothesis] <https://www.foundrymag.com/molds-cores/news/55369906/investment-casting-plant-expansion-underway-doncasters-precision-castings>
6. **Qualification and lead times**: Core material/geometry is qualified within the airfoil casting part (OEM and foundry process specifications, dimensional and yield qualification per part number). Injection tooling for new core designs takes months; printing cuts it from 1-2 months (die) to 1-2 weeks per Noritake-cited comparison.; lead time Core die tooling ~1-2 months for new designs (Noritake research, hypothesis); full part qualification multi-year (not sourced). [hypothesis] <https://mono.ipros.com/product/detail/2000613867>
7. **Substitutes**: 3D-printed (Lithoz, Prodways, Tethon) ceramic cores/molds: Growing for prototypes and low-volume; Honeywell used Prodways printing for ceramic molds. Not yet shown at IGT production volume. [hypothesis]; Refractory-metal (Mo/Pt) or integrated cores: Niche; not a drop-in substitute [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Aviation Week opinion describes supply-demand imbalance in castings: rising prices, extended lead times, constrained capacity (snippet only; no core-specific shortage figure). [hypothesis] <https://aviationweek.com/aerospace/manufacturing-supply-chain/opinion-why-ge-aerospaces-cpp-acquisition-could-be>; Shortage: GE Aerospace moving to secure critical casting capacity (CPP acquisition). [hypothesis] <https://leehamnews.com/2026/09/09/ge-aerospace-moves-to-secure-critical-engine-casting-capacity/>
9. **Inputs (suppliers to the makers)**: Zircon sand/flour and fused silica flour (raw_material; constrained: unknown)
10. **Expansion equipment**: Precision core injection dies and presses (equipment; constrained: unknown); Ceramic additive printers and slurries (equipment; constrained: no); High-temperature core firing furnaces and leaching autoclaves (equipment; constrained: unknown; terminal: Generic industrial furnaces; makers not researched)

### L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings (`tbc-specialty-coatings`)

Claims by class: verified 1, hypothesis 12, unknown 1 | priority high

1. **Product**: Applied coating systems on turbine blades, vanes and combustor parts. Bond coat: MCrAlY (CoNiCrAlY/NiCoCrAlY, applied by LPPS/VPS, HVOF or cathodic arc) or diffusion aluminide / platinum-aluminide. Ceramic topcoat: 6-8 wt% yttria-stabilized zirconia (YSZ), applied by air plasma spray (APS) or EB-PVD, with gadolinium zirconate as a newer option. Environmental barrier coatings (EBC) are for CMC parts. Delivered as an OEM-qualified coating service or in-house line, plus the powders and ingot that feed it.
2. **Demand growth to 2030**: Unknown as a coating-specific figure. It scales with new and refurbished hot-section parts, since every airfoil and combustor part is coated (Howmet says 2031 capacity is sold out). (Derived from the parent node (hot-section airfoils); no primary-source coating volume found. A market-research page (Market Intelo) was seen in search but not opened, so its figures are not used.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm>
3. **Makers**: 12 makers: 2 keep, 8 keep_flagged, 2 not_checked; listed: Howmet Aerospace (NYSE:HWM), Linde Advanced Material Technologies (Praxair Surface Technologies) (subsidiary), Oerlikon (Metco) (SIX:OERL), Bodycote (LSE:BOY), Sulzer (SIX:SUN), Tocalo (TYO:3433)
4. **Capacity**: Unknown in total. Qualified capacity is set by OEM-approved coating lines, not by powder. (No aggregate figure found. Oerlikon Metco added about 100 t/yr of advanced ceramics capacity in a 2014 release (old, not opened).) [unknown]
5. **Capacity expansions**: Chromalloy (private, Veritas); New Oldsmar, Florida facility with a new EB-PVD thermal barrier coating system for HPT blades and vanes; over $50M capital equipment investment; capex over $50M (company statement via search snippet); commissioned Aug 2025; completed [hypothesis] <https://www.americanmachinist.com/news/chromalloy-expands-coating-precision-machining-airfoil-components>; Oerlikon (SIX:OERL); Michigan metal powder plant enlargement being evaluated for 2028. This is metal (additive) powder, not YSZ. No YSZ expansion found.; 2028 evaluation; announced [hypothesis] <https://www.metal-am.com/oerlikon-plans-michigan-facility-expansion-to-meet-future-am-demand/>; Bodycote (LSE:BOY); New vacuum furnace at Roselle NJ and HIP and heat-treatment capacity at Greenville SC for aerospace, defence and IGT. Heat treat and HIP, not coatings.; July 2026; completed [hypothesis] <https://www.bodycote.com/?p=83324>; ReElement Technologies (private) / USA Rare Earth (NASDAQ:USAR); Non-China yttrium oxide supply planned (see yttria-ysz-powder node): ReElement about 200 t/yr from Dec 2026; USAR yttrium metal from Apr 2026; 2026-2028; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/exhibit105-svdowofftakeagr.htm>
6. **Qualification and lead times**: OEM approval of the coating process and shop (GE, Siemens Energy, MHI specifications), plus Nadcap-type accreditation. Powder chemistry and morphology are locked into the part qualification, so changing the YSZ supplier or stabilizer needs requalification. The parent node puts part qualification at 1-3 years.; lead time EB-PVD coater systems are custom and long-lead (see eb-pvd-coaters). Part qualification 1-3 years (parent node figure). [hypothesis]
7. **Substitutes**: Zirconia stabilized with magnesium or calcium instead of yttria, plus yttrium recycling: Under test by aerospace suppliers (Kitco/Reuters, 2026-09-21). Not qualified; durability at turbine temperatures is unproven and each part needs requalification. Low near-term feasibility. [hypothesis]; Gadolinium zirconate or other rare-earth zirconate topcoats: Used for higher temperatures, but gadolinium is also a Chinese-controlled rare earth, so it is no escape. [hypothesis]; Uncoated or ceramic matrix composite (CMC) parts: CMCs need EBCs, which usually contain yttrium or ytterbium silicates; no relief. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Reuters (Feb 2026): two North American firms that buy yttrium for coatings temporarily paused production; a third ran out and stopped selling yttrium-oxide products. Yttrium shipments to the US were down about 75% in 2026 vs 2025. (2026-02-26) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-02-26/rare-earth-shortages-worsen-us-aerospace-chips-despite-trade-truce>; Shortage: Some aerospace sources said engine production has not yet been disrupted, so the shortage is real in the input but not confirmed at the part level. (2026-09-21) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-09-21/aerospace-suppliers-test-rare-earth-alternatives-ease-reliance-china>; Shortage: Yttrium offtake terms are being written into rare-earth contracts (USA Rare Earth - Dow offtake agreement, April 2026, priced against a yttrium-oxide index). (2026-04-20) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/exhibit105-svdowofftakeagr.htm>; Pricing: Coating shops are sellers of qualified capacity. Chromalloy said it invested over $50M in equipment and aims to double the business in 3-5 years, which implies strong demand. No price increase found. [hypothesis] <https://www.chromalloy.com/chromalloy-celebrates-belac-strategic-expansion/>
9. **Inputs (suppliers to the makers)**: Yttrium oxide and YSZ powder (material; constrained: yes); MCrAlY powders and aluminide/platinum-aluminide (material; constrained: unknown); Platinum for PtAl bond coats (raw_material; constrained: unknown; terminal: Commodity precious metal.)
10. **Expansion equipment**: EB-PVD coating systems (equipment; constrained: yes); APS, HVOF and LPPS thermal spray systems (equipment; constrained: no)

### L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot (`yttria-ysz-powder`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority high

1. **Product**: Y2O3 oxide (typically 99.9-99.99% purity, separated from heavy rare earths by solvent extraction) used to make yttria-stabilized zirconia (YSZ, usually 6-8 wt% Y2O3 in ZrO2) spray powder: agglomerated/sintered or fused-and-crushed, plasma-spray grade particle size, for air-plasma-spray TBC topcoats; also EB-PVD ingots and suspension precursors.
2. **Demand growth to 2030**: Unknown for YSZ powder specifically. Qualitative: demand rising with gas turbine and aeroengine build-out (GE Vernova gas backlog plus slot reservations 122 GW, Q3 2026), but no quantified tonnage forecast to 2030 found. (No primary-source tonnage forecast found; YSZ-specific forecast not searched.) [unknown]
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: Oerlikon Metco (OC Oerlikon) (SIX:OERL), USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) (NASDAQ:USAR), Oerlikon Metco (Oerlikon Surface Solutions) (SIX:OERL)
4. **Capacity**: Unknown. Non-China separated yttrium oxide capacity is tiny and pre-commercial; China dominates. China exported 934 t yttrium oxide Jan-Sep 2026 (-26% y/y) per a search summary. (Search-summary figure, not opened. No maker-level YSZ powder capacity found.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-yttrium.pdf>
5. **Capacity expansions**: USA Rare Earth; First commercial-grade yttrium oxide samples delivered to a major customer from the Wheat Ridge, CO solvent extraction demonstration plant; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Energy Fuels; Heavy rare earth separation including yttrium; acquiring Australian Strategic Materials; Donald project with yttria and zirconia content; announced [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326001182/exhibit99-2.htm>
6. **Qualification and lead times**: Coating shops and turbine OEMs qualify spray powder by specification: chemistry (SiO2, TiO2, Fe2O3, HfO2 limits), non-transformable t' phase, particle size distribution and flowability, then coating tests and engine/rig approval. Changing powder source usually means requalifying the coating process. Specific lead times not found. [hypothesis]
7. **Substitutes**: Gadolinium zirconate / rare-earth zirconate TBCs (still need heavy rare earths, so not an escape from China supply): Low to medium; in development, requalification needed [hypothesis]; Scandia- or ceria-stabilized zirconia, or hafnia-based stabilizers: Low; not qualified at scale [hypothesis]; Recycled or reclaimed YSZ powder and coating scrap: Partial; unverified [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Yttrium oxide priced far higher outside China; one source cites about 125x Europe vs China, and the existing chain map cites a 75% drop in US yttrium shipments and coating firms pausing production (Reuters via Kitco, 2026-02-26). (2026-09) [hypothesis] <https://www.miningweekly.com/article/how-obscure-yttrium-became-a-global-flashpoint---reuters-column-2026-09-14>
9. **Inputs (suppliers to the makers)**: Heavy rare earth separation (yttrium oxide 99.9%+) (process; constrained: yes); Zircon / zirconium oxychloride and zirconia powder (raw_material; constrained: no; terminal: Mined mineral sands and commodity chemicals)
10. **Expansion equipment**: Spray-drying, sintering and plasma densification equipment for YSZ powder (equipment; constrained: unknown)

### L4 Zircon sand/flour and fused silica flour (`calcined-zircon-flour`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Investment-casting grade zircon: calcined, low-radioactivity zircon (ZrSiO4) sand (about 80-120 mesh stucco) and micronized flour (roughly 5-45 micron, density about 4.5-4.7 g/cm3) for prime-coat slurry and facings; plus fused silica flour/grain for backup slurries and shells. Chinese trade listings give the flour size and density figures (unverified marketplace sources). Zircon is used in the prime slurry and/or stucco by most investment casting foundries (Springer paper, older; hypothesis).
2. **Demand growth to 2030**: unknown (no sourced zircon-for-casting tonnage forecast found) (Only qualitative signals found: a May 2026 ChemAnalyst item says aerospace and industrial casting customers lifted zircon flour intake (hypothesis, aggregator). Supply-side evidence (Iluka, Kenmare) shows tightening outside China, which is the binding factor rather than casting demand.) [unknown] <https://www.chemanalyst.com/NewsAndDeals/NewsDetails/will-zircon-sand-prices-continue-to-rise-amid-tightening-supply-43929>
3. **Makers**: 9 makers: 1 keep, 6 keep_flagged, 2 not_checked; listed: The Chemours Company (NYSE:CC), Tronox Holdings plc (NYSE:TROX), Iluka Resources (ASX:ILU), Kenmare Resources plc (LSE/Euronext Dublin:KMR), Rio Tinto (Richards Bay Minerals, QMM Madagascar) (LSE/ASX/NYSE:RIO), 3M Company (fused silica for investment casting) (NYSE:MMM)
4. **Capacity**: Iluka guides roughly 180 kt zircon in 2026 (all grades); Kenmare primary zircon only 9.7 kt in H1 2026. Casting-grade calcined/milled flour capacity by maker is unknown. (Figures from search-result summaries of Iluka (ASX) and Kenmare (RNS) reports, which I could not open. Total world flour capacity not found. Investment casting is a small slice of zircon use versus ceramics (Tronox 10-K lists ceramics glazes, zirconium chemicals, refractories, foundry molding sand).) [hypothesis] <https://www.iluka.com/media/4dpeod0c/iluka-resources-limited-2026-half-year-results-teleconference-transcript.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Casting foundries and shell makers (e.g. Remet) qualify zircon by particle size, chemistry and radioactivity/impurity limits in prime coats; changing flour source in aerospace-turbine cores/shells is a controlled process change. Specific qualification durations not found.; lead time unknown [hypothesis] <https://www.remet.com/us/?p=10697>
7. **Substitutes**: Fused silica flour/grain (3M, Chinese suppliers) replacing part of zircon flour in backup/shell layers: Partial. Common for backup coats; prime coats against reactive superalloys (Hf, Ti, Al, Y) generally still use zircon or yttria/alumina. A Chinese seller claims partial replacement is possible (unverified). [hypothesis]; Alumina, yttria or cobalt-aluminate facecoats: Used for reactive alloys but costlier; not found in sourced evidence here. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Zircon-bearing heavy mineral sands concentrate and primary zircon (raw_material; constrained: yes; terminal: Mined mineral; cannot be decomposed meaningfully further); High-purity fused silica grain and flour (material; constrained: no)
10. **Expansion equipment**: Calcining kilns, micronizing mills and classifiers for zircon flour (equipment; constrained: unknown)

### L4 Precision core injection dies and presses (`core-injection-tooling`)

Claims by class: hypothesis 5, unknown 2 | priority low

1. **Product**: Hardened tool-steel (often H13 or similar) mating die halves precision machined (5-axis milling, wire/sinker EDM, jig grinding) to micron tolerances to inject ceramic core slurry (silica or alumina) for cooled turbine airfoils, plus low/medium-pressure ceramic injection presses (roughly 6 to 400 t clamp). Each new airfoil design needs its own die set. Specification detail beyond this was not found in primary sources.
2. **Demand growth to 2030**: unknown (no sourced figure for core dies or presses) (Derived demand: GE Vernova gas backlog plus slot reservations of 122 GW (Q3 2026) and Siemens Energy gas orders imply more airfoil and core programs, but no tooling-specific number was found. Context file source: GE Vernova Q3 2026 release (hypothesis for this node).) [unknown]
3. **Makers**: 3 makers: 3 not_checked
4. **Capacity**: unknown (No public figure for global die or press output. Dies are mostly built in captive tool rooms and by a few specialist toolmakers; none disclose capacity.) [unknown]
5. **Capacity expansions**: Doncasters (private); Bochum plant being expanded as centre of excellence for core manufacturing; Groton shell line commissioned July 2025; 2025; completed [hypothesis] <https://www.doncasters.com/news/groton-expansion-reaches-major-milestone>
6. **Qualification and lead times**: Dies must hold core dimensional tolerance after shrinkage on firing and match the OEM airfoil design; the toolmaker needs OEM or core-maker approval and design-data access. Typical die lead time not found; the node description says tooling lead time gates new programs (unverified).; lead time unknown [hypothesis] <https://patents.google.com/patent/US11541452>
7. **Substitutes**: Ceramic 3D printing of cores (3DCeram/Sinto, Avignon Ceramic partnership) removes the injection die for prototypes and complex cores: Growing for prototypes and low volume; not shown at production volume for turbine airfoils [hypothesis]; Additively manufactured die inserts with conformal thermal control (Gardner with Material Solutions and Invest Tech) improve die performance but still need dies: Already used; reduces die iteration, does not remove the die [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary-source evidence of a core-die or core-press shortage, price rise, allocation or prepayment found. SEC full-text searches for core injection, ceramic core, core dies and investment casting dies returned no relevant filer hits. [hypothesis] <https://www.sec.gov/cgi-bin/srch-edgar>
9. **Inputs (suppliers to the makers)**: Hardened tool steel (H13-class) die blocks (material; constrained: no; terminal: Commodity specialty steel)
10. **Expansion equipment**: High-precision 5-axis milling, EDM and jig-grinding machines for die cutting (equipment; constrained: unknown)

### L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces (`vacuum-melting-casting-furnaces`)

Claims by class: hypothesis 10, unknown 2 | priority high

1. **Product**: Batch or semi-continuous vacuum induction melt and mold-withdrawal furnaces for nickel superalloy investment casting: Bridgman (radiant-heated, water-cooled chill) and liquid-metal-cooling (LMC, Sn or Al bath) DS/SX furnaces, plus VIM EQ/DS casting systems. Typically a melt chamber plus a mold chamber at about 1e-3 to 1e-4 mbar, multi-zone graphite heaters, controlled withdrawal. Sized for large IGT airfoils (up to roughly 0.5 m and longer). Custom, built to order.
2. **Demand growth to 2030**: Unknown as a unit figure. Qualitative: furnace builders report record bookings tied to turbine casting; GE Vernova gas equipment backlog plus reservations of 122 GW (Q3 2026) implies casters must add furnace capacity for 2028-2031 deliveries. No source found giving DS/SX furnace units to 2030. (No primary figure for furnace units. Demand inferred from turbine backlog in the chain context file (hypothesis).) [unknown] <https://www.secowarwick.com/en/news/two-vim-casting-systems-for-advanced-turbine-manufacturing/>
3. **Makers**: 7 makers: 2 keep, 3 keep_flagged, 2 not_checked; listed: ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), Retech Systems (SECO/WARWICK) (Warsaw Stock Exchange:SWG), ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), PVA TePla AG (Xetra:TPE), ULVAC Inc. (Tokyo:6728)
4. **Capacity**: Unknown. No builder discloses annual DS/SX furnace output; the global installed base is estimated as a few hundred units at most (hypothesis, no source). (Not found in filings or releases. ALD is expanding its Hanau site (third expansion, completion Q2 2027), and AMG Engineering is in site selection for a US expansion, which indicates builder capacity is the constraint.) [unknown] <https://www.metal-am.com/ald-vacuum-technologies-to-expand-hanau-manufacturing-facility/>
5. **Capacity expansions**: ALD Vacuum Technologies (AMG); Third expansion of Hanau manufacturing facility; adds unknown; capex unknown; completion Q2 2027; under_construction [hypothesis] <https://www.metal-am.com/ald-vacuum-technologies-to-expand-hanau-manufacturing-facility/>; AMG Engineering; US expansion site selection, citing US aerospace demand; adds unknown; capex unknown; unknown; announced [hypothesis] <https://quartr.com/events/amg-critical-materials-n-v-amg-q3-2026_3gG9wchz>
6. **Qualification and lead times**: Furnace itself is qualified through the caster's process: thermal-gradient mapping, grain-defect (freckle, stray grain, low-angle boundary) yield and OEM process approval (GE, Siemens Energy, MHI, Doosan, Safran, RTX) per airfoil part number. Casters add furnaces under an existing approved process; a new furnace type or new site needs OEM re-approval.; lead time Equipment lead time about 2 years from order to production use per the Howmet statement in the engine context (builders' own lead times not disclosed); OEM part qualification 1-3 years. [hypothesis] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm>
7. **Substitutes**: Additive manufacturing (SLM/EBM) of airfoils and cooled inserts: Low for single-crystal hot-section airfoils at volume; not qualified for SX creep properties; partial for combustor parts. [hypothesis]; Equiaxed or conventionally cast blades (less capable, lower efficiency) using standard VIM furnaces: Medium for cooler stages and older frames; not for F/H/J-class first-stage blades. [hypothesis]; Used or refurbished furnaces and in-house builds (Chinese, Russian designs): Medium, China indigenizing; Western OEM qualification unlikely near-term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Centorr reported one of the largest backlogs in its 72-year history (first-half 2026 revenue $18M). [hypothesis] <https://www.metal-am.com/?p=117489>; Shortage: SECO/WARWICK Q1 2026 backlog about PLN 713.8M, new orders +56% y/y to PLN 206M; vacuum segment sales +52% y/y (group-level, not turbine-only). [hypothesis] <https://quartr.com/events/seco-warwick-sa-seco-warwick-q1-2026_FViRJwfi>; Shortage: Chinese industry research says domestic builders lag in control software and precision weighing for VAR, so Chinese casters import from ALD (Germany) or Consarc (US); implies few qualified suppliers. [hypothesis] <https://cj.sina.com.cn/articles/view/7426890874/1baad5c7a001014vmx>; Pricing: No price increases, prepayments or long-term agreements found for DS/SX furnaces. [hypothesis] <https://www.heattreattoday.com/?p=70266>
9. **Inputs (suppliers to the makers)**: Isostatic graphite heaters and molybdenum/tungsten hot zone parts (material; constrained: unknown); High-vacuum pumps and gate valves (component; constrained: no); Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths (material; constrained: unknown)
10. **Expansion equipment**: Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software (component; constrained: unknown)

### L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts (`high-purity-graphite-hot-zones`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Hot-zone consumables for Bridgman and liquid-metal-cooling DS/SX furnaces: (a) isostatic (cold isostatically pressed) fine-grain, high-density, high-purity graphite (heaters, susceptors, baffles/radiation shields, crucible supports, mold-chill plates), machined to drawing, often purified and sometimes SiC/pyrolytic-carbon coated; (b) rigid graphite or carbon-fibre felt insulation and CFC parts; (c) refractory-metal hot zones: molybdenum and tungsten heating elements, sheet radiation shields, TZM/Mo-La hardware. Grade-level specification (grain size, density, ash ppm, thermal-shock behaviour) is customer/furnace-OEM specific and was not found in a primary source this run.
2. **Demand growth to 2030**: unknown. No primary-source figure found for isostatic graphite or Mo/W hot-zone demand from casting furnaces. Indirect driver only: furnace builders report elevated backlogs (see parent node) and Howmet says new casting capacity is gated by ~2-year equipment lead times; hot-zone consumables follow furnace installed base and run-hours. (Isostatic graphite demand is dominated by semiconductor/SiC/silicon crystal-growth, EDM, nuclear and metallurgy uses; DS/SX casting is a small niche of it. Market-report CAGRs seen only as search-result titles (not opened) so not recorded.) [unknown]
3. **Makers**: 9 makers: 5 keep_flagged, 4 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Mersen S.A. (Euronext Paris:MRN), SGL Carbon SE (Xetra:SGL), Tokai Carbon Co., Ltd. (TSE:5301), Ibiden Co., Ltd. (TSE:4062), Entegris (POCO Graphite) (NASDAQ:ENTG)
4. **Capacity**: unknown. Only a Toyo Tanso statement (via Japanese trade press snippet) that it was raising isostatic graphite base-material capacity ~30% during 2024 at its Kagawa plant. (Search snippet of newswitch.jp (Nikkan Kogyo group) summarised by the search tool; article not opened. No worldwide tonnage total or by-maker split found.) [hypothesis] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (TYO:5310); Isostatic graphite base-material capacity increase at Kagawa plant (~+30%); capex plan FY24-28 reported JPY76.5bn; adds ~30% of isostatic graphite base-material capacity; capex JPY76.5bn over FY24-28 (as summarised by search tool); 2024 (capacity); FY2024-28 (capex); unknown [hypothesis] <https://newswitch.jp/p/41808>
6. **Qualification and lead times**: Hot-zone parts are qualified at the furnace-OEM / casting-house level: purity (low ash, no contaminants that poison nickel superalloy melts), dimensional stability, thermal-shock and oxidation/erosion life, no particle shedding into mould. Furnace OEMs typically specify the graphite grade in the furnace design, so switching is a design change, not a purchase swap (inference, unverified).; lead time unknown (not found in primary sources) [hypothesis]
7. **Substitutes**: Carbon-fibre composite (CFC) / carbon felt heaters and shields, or extruded/moulded (non-isostatic) graphite: Partial for non-critical zones (insulation, shields); isostatic fine-grain graphite preferred for heaters and large-section parts. Inference, unverified. [hypothesis]; Molybdenum / tungsten metal hot zones (all-metal): Established alternative for clean carbon-free hot zones; costlier, heavier, and a redesign for an installed LMC/Bridgman furnace. Inference, unverified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Adjacent, NOT isostatic: GrafTech (EAF graphite electrodes) announced closure of its Monterrey Mexico plant (capacity after closure [withheld] kt/yr); press reports electrode price rises of [withheld]/t (March 2026) and at least [withheld] (Sept 2026). Shows synthetic-graphite tightness in the electrode segment only; no direct evidence for isostatic grades. (2026-10-23) [hypothesis] <https://www.sec.gov/Archives/edgar/data/931148/000093114826000085/a2026-3qearningspressrelea.htm>; Pricing: No primary-source evidence of isostatic graphite or Mo/W hot-zone price increases, allocation or LTAs found. Not established. [hypothesis] <https://www.nasdaq.com/press-release/graftech-announces-graphite-electrode-price-increase-2026-03-26>
9. **Inputs (suppliers to the makers)**: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite (raw_material; constrained: unknown); Molybdenum and tungsten powder, sintering and rolling capacity (material; constrained: unknown)
10. **Expansion equipment**: Cold isostatic presses and Acheson/LWG graphitisation furnaces (equipment; constrained: unknown); High-temperature halogen purification and CVD SiC coating for graphite (process; constrained: unknown)
- Import warning: high-purity-graphite-hot-zones.shortage_evidence[0]: class 'verified (closure, capacity); price rises are hypothesis (press)' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software (`large-vacuum-chambers-controls`)

Claims by class: hypothesis 7, unknown 2 | priority medium

1. **Product**: Sub-assemblies of VIM/DS/SX casting furnaces: water-cooled stainless vacuum chambers (typically 25-200+ kg melt class, up to 1700C+ nickel and cobalt melts), medium-frequency solid-state induction power supplies (hundreds of kW to MW class), vacuum pumping, withdrawal/mold-heater (Bridgman or LMC) mechanics, and PLC/thermal control and weighing software. Built to order per furnace.
2. **Demand growth to 2030**: unknown (no unit-level forecast found); proxy: turbine OEM slot reservations 122 GW at GE Vernova (Q3 2026) and SECO/WARWICK China DS/SX furnace orders in 2025 (No furnace-unit demand series found. Proxies only: GEV backlog+reservations 122 GW; AMG Engineering backlog $366M at 30 Sep 2026 (down from $402M a year earlier). A market-report snippet cites 18-24 month lead times for DS furnaces (hypothesis, unopened).) [unknown] <https://www.secowarwick.com/en/news/secowarwick-signs-a-new-contract-in-the-chinese-aviation-sector/>
3. **Makers**: 7 makers: 1 keep, 6 not_checked; listed: SECO/WARWICK S.A. (includes Retech Systems) (WSE:SWG), ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), Park-Ohio Holdings (Ajax Tocco Magnethermic) (NASDAQ:PKOH), PVA TePla AG (Xetra:TPE)
4. **Capacity**: unknown; a handful of qualified builders worldwide, each producing a limited number of DS/SX furnaces per year (No unit capacity disclosed by any builder. Context file notes elevated builder backlogs (AMG Engineering $370M).) [unknown]
5. **Capacity expansions**: AMG Engineering (ALD); US site selection for expansion given US aerospace demand; 2026; announced [hypothesis] <https://www.trivano.com/persbericht/772836-772836.html>
6. **Qualification and lead times**: Furnace builder must prove thermal-gradient control, withdrawal-speed repeatability, mold-heater and chiller uniformity and weighing/melt control to the casting house; castings house then requalifies furnace per OEM (GE, Siemens, MHI, Safran etc) specs. Control software is part of that qualification.; lead time Report snippet: 18-24 months for DS furnaces (hypothesis); SECO/WARWICK notes DS/SX furnace orders are shipped within ~1 year in its releases (not confirmed) [hypothesis] <https://markwideresearch.com/gas-turbine-blades-and-vanes-market>
7. **Substitutes**: Buy blades from existing casters rather than build new furnaces: Short-term only; casters are the same constrained base [hypothesis]; Additive manufacturing of airfoils / equiaxed or DS instead of SX for industrial turbines: Partial; heavy-duty turbine first-stage blades still need DS/SX [hypothesis]; Domestic Chinese furnace builders (Chinese sources cite control software and precision weighing as the gap): Chinese buyers still import from SECO/WARWICK, indicating gap persists; no Chinese builder named in searches [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AMG Engineering (ALD Vacuum) order backlog $366M at Q3 2026 vs $402M a year before; 'very strong' quarter, US expansion site selection under way [hypothesis] <https://www.trivano.com/persbericht/772836-772836.html>; Shortage: AMG Q3 2025: strong sales of turbine blade coating furnaces; Engineering orders $87M driven by induction furnaces [hypothesis] <https://live.euronext.com/en/products/equities/company-news/2025-11-05-amg-reports-strong-third-quarter-2025-results>
9. **Inputs (suppliers to the makers)**: Furnace process control software, thermal control and precision weighing/load cells (component; constrained: unknown); High-power medium-frequency induction power supplies (IGBT/SiC inverters) (component; constrained: unknown); Large water-cooled stainless vacuum chambers and pumping (component; constrained: unknown); Graphite heaters, insulation and ceramic crucibles (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces (`cip-graphitization-furnaces`)

Claims by class: hypothesis 9, unknown 1 | priority low

1. **Product**: (a) Large-vessel cold isostatic presses (wet-bag/dry-bag, up to ~150-200 MPa, work zones up to 2.4 m dia x 4.5 m) used to mould isotropic (isostatic) graphite blocks; (b) Acheson batch and lengthwise (LWG) graphitisation furnaces running ~2,800-3,000C for graphitising baked carbon; plus baking furnaces and purification furnaces. Mostly custom-engineered capital equipment; graphitisers often design their own furnaces.
2. **Demand growth to 2030**: unknown (No equipment-order data found. Proxy only: China special-graphite output (CCIA members) rose from 55,935 t (2020) to 121,339 t (2024), roughly 21% CAGR (calculated 121339/55935 = 2.17x over 4 yrs), but this is driven by PV/semiconductor/EDM, not turbine casting.) [unknown] <https://www.chyxx.com/industry/1224709.html>
3. **Makers**: 7 makers: 1 keep_flagged, 6 not_checked; listed: Kobe Steel (Kobelco) Machinery - Isostatic Pressing (TSE:5406), Ajax TOCCO Magnethermic (subsidiary), SECO/WARWICK (WSE:SWG), Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Fangda (graphite makers) (public)
4. **Capacity**: Unknown. Only data point: Quintus built a CIP with 2400 mm x 4500 mm vessel for Henan Lingchuang Special Material (Sept 2023), described as world's largest. Number of installed large graphite CIPs worldwide not found. (Search snippet of Quintus release; not opened) [hypothesis] <https://quintustechnologies.com/news/lingchuang>
5. **Capacity expansions**: Toyo Tanso; Capex JPY 9,812m with construction in progress JPY 7,595m at March 2026, tied to capacity expansion (profile source; secondary); medium-term plan FY2029 sales JPY82bn; under_construction [hypothesis] <https://www2.jpx.co.jp/disc/53100/140120250221580014.pdf>; Mersen; Isostatic graphite production started in Columbia, Tennessee (semiconductor focus); completed [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>; Henan Lingchuang Special Material; Largest-vessel CIP purchased from Quintus for isostatic graphite; completed [hypothesis] <https://quintustechnologies.com/news/lingchuang>
6. **Qualification and lead times**: Equipment is qualified by the graphite maker, not the end user: vessel pressure certification (pressure-vessel codes), wire-wound/yoke design for large diameters, uniform pressure and temperature control. The real gate is graphite process know-how (pitch/coke blend, mesophase fines, multiple impregnation and re-bake cycles, 6-12 month total cycle) rather than the machine. Lead times for large CIPs and graphitising furnaces not found.; lead time unknown [hypothesis]
7. **Substitutes**: Extruded or vibration-moulded graphite (coarser grain) instead of isostatic: Poor for SC/DS furnace heaters needing fine grain/high strength/purity; fine for some other parts [hypothesis]; Carbon-carbon composite heaters and insulation instead of isostatic graphite: Partial, already widely used in vacuum furnace hot zones [hypothesis]; LWG vs Acheson furnace (process choice): Interchangeable routes; LWG has lower energy use and shorter cycle per a supplier-directory source [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence found of shortage, lead-time stretch or price increase for CIPs or graphitisation furnaces themselves. Constraint is plausible only for very large vessels (very few suppliers) and is unproven. [hypothesis] <https://quintustechnologies.com/products/material-densification/cold-isostatic-presses/large-cip-systems/>
9. **Inputs (suppliers to the makers)**: Large high-pressure vessel forgings and wire-winding for CIP frames (component; constrained: unknown); Graphitising furnace power supply, resistor cores and electrodes (component; constrained: no; terminal: Generic electrical and carbon commodities)
10. **Expansion equipment**: unknown [unknown]

### L6 Furnace process control software, thermal control and precision weighing/load cells (`furnace-control-software-weighing`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Closed-loop DS/SX solidification control stack inside Bridgman/LMC vacuum casting furnaces: PLC/PC process control with data acquisition, multi-zone heater power control, withdrawal-position control, thermocouple/pyrometer temperature feedback, and strain-gauge load cells for melt/charge weighing. Form: embedded software, controllers and sensors integrated by the furnace builder. Specific grade not published.
2. **Demand growth to 2030**: unknown (no stand-alone market figure found; demand derives from number of DS/SX furnaces ordered) (Furnace orders are elevated (SECO/WARWICK two VIM EQ/DS systems for a power-generation turbine customer; AMG Engineering backlog $370M per chain context) but no unit forecast for the control layer was found.) [unknown]
3. **Makers**: 3 makers: 3 not_checked; listed: Vishay Precision Group, Inc. (NYSE:VPG), SECO/WARWICK S.A. (Retech Systems) (WSE:SWG), ALD Vacuum Technologies (AMG Critical Materials) (Euronext Amsterdam:AMG)
4. **Capacity**: unknown (Control software is builder in-house; load cells and controllers are commodity-scale products. No capacity data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Repeatable temperature gradient and withdrawal control validated through turbine OEM (e.g. Siemens Energy) casting trials. Retech DS/SC models advertise closed-loop control of temperature and withdrawal position. Control stack is qualified as part of the whole furnace and casting process, not stand-alone.; lead time unknown [hypothesis] <https://www.secowarwick.com/wp-content/uploads/2016/03/Vacuum-Induction-Melting-Furnaces-VIM.pdf>
7. **Substitutes**: Off-the-shelf PLC/SCADA and temperature controllers (Siemens, Eurotherm-type) integrated by the builder: High for hardware; the recipe-specific control tuning and thermal model is the proprietary part and is hard to substitute without years of casting data. [hypothesis]; Chinese in-house developed continuous temperature measurement and interface control (CAS Institute of Metal Research): Medium; research-level, reported by IMR award notice. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence of a shortage of control software, thermal controllers or load cells. Chain context says Chinese sources name control software and precision weighing as a gap for domestic furnaces, but my Chinese search found no furnace-level confirmation. Constraint is likely a builder know-how issue, not a component shortage. [hypothesis] <https://imr.cas.cn/xwzx/tzgg/202306/P020230606342871927214.pdf>
9. **Inputs (suppliers to the makers)**: High-purity graphite heaters, insulation and baffles for DS/SX hot zones (component; constrained: unknown); High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature (component; constrained: unknown); Strain-gage load cells for charge/melt weighing (component; constrained: no); PLC, SCADA and multi-zone power/temperature controllers (component; constrained: no; terminal: yes)
10. **Expansion equipment**: unknown [unknown]

### L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters) (`mf-induction-power-supplies`)

Claims by class: verified 1, hypothesis 4, unknown 2 | priority low

1. **Product**: Solid-state medium-frequency (about 0.5-10 kHz) induction power supplies, hundreds of kW to multi-MW, built on IGBT or SiC MOSFET inverters. They feed the melting and mold-heating coils in vacuum induction melting and Bridgman casting furnaces. Needs: water-cooled, output tuned to a resonant load, constant-power control, vacuum-compatible coil leads.
2. **Demand growth to 2030**: unknown (No sourced unit or dollar forecast found. The only market report surfaced was a paywalled GII listing (100Hz-10kHz induction furnace), whose figures I could not open. Demand is derived from casting-furnace builds and is dwarfed by steel, foundry and forging induction demand.) [unknown] <https://www.giiresearch.com/report/qyr1963151-global-100hz-10khz-induction-furnace-if-industry.html>
3. **Makers**: 6 makers: 6 not_checked; listed: Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) (NASDAQ:PKOH)
4. **Capacity**: unknown (No capacity data for any maker found. Inductotherm reportedly commissioned a 14 MW IGBT unit (trade press snippet only).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Power supplies are qualified as part of the furnace and the casting process (blade-casting parameters: melt superheat, withdrawal rate, thermal gradient). Qualification effort sits mostly with the furnace builder and the airfoil caster, not the power supply. No lead-time data found. [hypothesis]
7. **Substitutes**: Older SCR/thyristor and motor-generator medium-frequency supplies: Feasible but lower efficiency and controllability. Still installed in the field. [hypothesis]; SiC MOSFET modules in place of IGBT: Already being adopted (Trumpf TruHeat MF G3 is SiC-based; SiCtech and Wolfspeed sell SiC induction modules). Not a substitute for the supply, but a technology shift that moves the bottleneck to the semiconductor. [hypothesis]; In-house power supplies built by the furnace maker: ALD and Consarc-type builders typically integrate third-party supplies. Not verified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, allocation, price increase or lead-time evidence found for induction power supplies in SEC filings or in the single web search. [verified] <https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm>
9. **Inputs (suppliers to the makers)**: High-current IGBT and SiC MOSFET power modules (1200V and above) (component; constrained: unknown); Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads (component; constrained: unknown)
10. **Expansion equipment**: High-power load test benches and cooling-water skids for power supply production (equipment; constrained: no; terminal: Generic industrial equipment)

### L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite (`needle-coke-pitch-isographite`)

Claims by class: verified 4, hypothesis 6 | priority low

1. **Product**: Fine-grained isotropic/premium coke (calcined, milled to micron-scale flour) plus coal-tar binder pitch (and impregnation pitch), used as filler and binder in cold-isostatic-pressed (CIP) graphite blocks for hot-zone heaters, insulation and crucibles. Needle coke (anisotropic, low CTE) is the electrode/anode grade; isostatic grades use isotropic or mesophase-derived cokes with low ash/metal content. Exact grade specs were not found in primary sources.
2. **Demand growth to 2030**: unknown for isostatic-grade coke and pitch; only third-party generic needle coke volume figures (about 2.2-2.7 Mt in 2025 to 2.6-3.2 Mt in 2026, mutually inconsistent) (Market-research summaries only; they disagree by about 20%. Isostatic graphite demand drivers (semiconductor, SiC and PV hot zones, vacuum furnaces) are not specific to gas-turbine casting, a tiny share of demand.) [hypothesis] <https://www.giiresearch.com/report/moi1910478-needle-coke-market-share-analysis-industry-trends.html>
3. **Makers**: 4 makers: 3 keep_flagged, 1 not_checked; listed: Koppers Holdings Inc. (NYSE:KOP), GrafTech International Ltd (NYSE:EAF), Phillips 66 (NYSE:PSX)
4. **Capacity**: Not found for isotropic coke or binder pitch. Ex-China needle coke is highly concentrated in four producers (Phillips 66, GrafTech via Seadrift, Petrocokes Japan Ltd., and one more name cut off in the extract). (GrafTech 10-K quote shown is truncated after Petrocokes Japan Ltd.; fourth producer not read. Capacity by maker not found.) [verified] <https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm>
5. **Capacity expansions**: Koppers; Discontinued distillation at a US site in October 2026 and shifted production to Nyborg, Denmark coal tar distillation facility (consolidation, a reduction of US pitch capacity rather than expansion); October 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm>; Toyo Tanso; Raise isotropic graphite material capacity for semiconductor use by about 30% vs 2019 within 2024 (press report; this is downstream graphite, not coke); 2024; unknown [hypothesis] <https://newswitch.jp/p/41808>
6. **Qualification and lead times**: Isostatic graphite makers qualify cokes by ash, CTE, particle shape and batch consistency; the multi-month bake and graphitisation cycle makes each qualification trial slow. Specific qualification times were not found; this is inference.; lead time unknown (secondary report claims about 18 months for isostatic graphite itself, unverified) [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
7. **Substitutes**: Pitch-derived mesophase or coal-tar-based coke instead of petroleum isotropic coke: Already used by some producers; grade-specific, needs requalification [hypothesis]; Carbon-carbon composite or CFC hot zones replacing isostatic graphite heaters: Partial; used in some furnace hot zones, does not remove the coke and pitch dependency (pitch/PAN based) [hypothesis]; Molybdenum or tungsten heaters: Possible in some vacuum furnaces; casting furnaces for SX/DS commonly use graphite, so limited [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Petroleum needle coke open-market supply is concentrated and GrafTech states its Seadrift coke is superior to what peers can buy, and that coal tar pitch and decant oil have had significant price fluctuations. This is electrode-segment evidence, not isostatic-grade evidence. (2026-02-13) [verified] <https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm>; Shortage: Novonix says it may source specialty petroleum needle coke from Phillips 66 or a select few other suppliers (concentrated supplier base). (2026-02-26) [verified] <https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm>
9. **Inputs (suppliers to the makers)**: Decant oil (FCC slurry oil) and coal tar feedstock (raw_material; constrained: unknown; terminal: Refinery and coke-oven by-product commodity)
10. **Expansion equipment**: Delayed coking and rotary calcining equipment for premium coke (equipment; constrained: unknown)

### L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones (`furnace-hot-zone-graphite-heaters`)

Claims by class: verified 1, hypothesis 6, unknown 2 | priority medium

1. **Product**: Machined, purified fine-grain isostatic or extruded graphite for resistance heaters, susceptors, heat shields, baffles, crucible supports and moulds; plus rigid or soft graphite felt insulation and carbon-carbon (C/C) composite sheets, bolts and baffles. Parts are large and hold tolerance above ~1500 C in vacuum, and are wear items. No source I could open states a DS/SX hot-zone spec, so grade and purity detail is hypothesis.
2. **Demand growth to 2030**: Unknown. No source sizes DS/SX hot-zone graphite demand. It scales with new vacuum casting furnaces in the parent node plus replacement cadence. (Nothing found. Toyo Tanso's plan targets company sales rising from 46.1bn JPY (FY2025) to 74bn JPY by 2030, driven by SiC semiconductors, not casting.) [unknown] <https://edinetdb.jp/company/E01223/midterm-plans/>
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (Xetra:SGL), Mersen SA (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Morgan Advanced Materials (LSE:MGAM)
4. **Capacity**: Unknown for the DS/SX segment. Toyo Tanso planned material capacity about 30% above 2019 by end-2024 (older plan). (No global isostatic graphite or hot-zone-part capacity figure found.) [unknown] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (TSE 5310); Capacity build-out for isostatic graphite and SiC-coated graphite; later plan says capex will be selective; adds About 30% above 2019 by 2024 (older plan); capex About 76.5bn JPY over the older plan period (snippet); 2024-2028 plan; revised 2026-2030 plan; unknown [hypothesis] <https://newswitch.jp/p/41808>
6. **Qualification and lead times**: Parts are built to furnace OEM or foundry drawings and validated by casting trials; a graphite grade or purity change can alter gradient and carbon pickup, so foundries re-qualify via casting yield and metallurgy. Not documented in any source I opened.; lead time Unknown. Large isostatic blocks need long bake and graphitisation cycles (unsourced). [hypothesis]
7. **Substitutes**: C/C composite heaters, baffles and fasteners instead of monolithic graphite: Already used; higher cost, same carbon supplier base. [hypothesis]; Refractory metal (Mo, W, Ta) heaters and shields: Feasible for shields; low for main heaters in large induction or Bridgman hot zones. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ATI 10-K says graphite electrodes and helium/argon used in melting are at times limited and subject to price inflation. Adjacent product (melting electrodes), not hot-zone graphite. (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>; Shortage: English and Japanese searches found no isostatic graphite allocation or lead-time stress. A Nasdaq/Benchmark piece describes graphite oversupply in 2025, and Toyo Tanso expects limited FY2026 recovery. This node is probably not a hard bottleneck today. (2026) [hypothesis] <https://www.nasdaq.com/articles/graphite-market-forecast-top-trends-graphite-2026>; Pricing: No hot-zone-specific price increase found. Adjacent: GrafTech raised graphite electrode prices (minimum 30% reported, Sept 2026); electrodes are a different grade. (2026-09) [hypothesis] <https://www.morningstar.com/news/business-wire/20260904871949/graftech-announces-graphite-electrode-price-increase>
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (component; constrained: unknown); Calcined petroleum/pitch coke and coal-tar pitch binder (raw_material; constrained: no; terminal: Refinery and coke-oven by-products)
10. **Expansion equipment**: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining (equipment; constrained: unknown)

### L7 High-current IGBT and SiC MOSFET power modules (1200V and above) (`sic-igbt-power-modules`)

Claims by class: hypothesis 14 | priority low

1. **Product**: Isolated power modules, 1200V to 3300V class, 300 A to >1,000 A per module (62 mm, EconoDUAL/PrimePACK/XHP-type, or custom half-bridge/full-bridge/IPM), silicon IGBT with FWD or SiC MOSFET dies on DBC or AMB ceramic substrates with Cu baseplate, used as the switching element of 100-1000 kW class medium-frequency (1-10 kHz or higher with SiC) induction furnace inverters. Industrial grade, not automotive-qualified.
2. **Demand growth to 2030**: Unknown for induction-furnace use specifically. Broader power-semiconductor demand is rising on AI data centers (Infineon CEO reportedly expects ~EUR2.5bn AI data center revenue in FY2027). Induction furnace inverters are a tiny share of total module demand. (Only press-level (CLS / TMTPost) figures for AI data centers; nothing found for induction heating or vacuum casting furnaces. Their buying volume is negligible next to EV and data center demand; they compete for the same modules.) [hypothesis] <https://www.cls.cn/detail/2369925>
3. **Makers**: 10 makers: 6 keep_flagged, 4 not_checked; listed: Infineon Technologies (XETRA/Frankfurt:IFX), Mitsubishi Electric (TSE:6503), Fuji Electric (TSE:6504), Wolfspeed (NYSE:WOLF), StarPower Semiconductor (斯达半导体) (SSE:603290), Macmic Science & Technology (宏微科技) (SSE STAR:688711)
4. **Capacity**: No total capacity figure found. The binding constraint is 8-inch (200 mm) silicon wafer capacity: TrendForce forecasts global 8-inch capacity down ~2.4% in 2026, with contraction through at least 1H27; new capacity takes 2-3 years to ramp. (Chinese press summaries (Eastmoney/10jqka) of TrendForce; not read at primary level. Mitsubishi Electric earlier planned to double power semiconductor capacity over 5 years (JPY130bn, 2021 plan) with a 12-inch fab; not verified in a filing here.) [hypothesis] <https://finance.eastmoney.com/a/202602273656950791.html>
5. **Capacity expansions**: Mitsubishi Electric; New power semiconductor plant in Fukuoka (design-to-production), full operation planned Oct 2026; 8-inch SiC wafer fab under construction in Kikuchi, Kumamoto (prototyping); capex unknown (earlier plan JPY130bn/5 years from 2021); Full operation Oct 2026; under_construction [hypothesis] <https://eetimes.itmedia.co.jp/ee/spv/2604/16/news070.html>; Infineon; EUR5bn Dresden Smart Power Fab (200/300 mm) start-up planned summer 2026; extra EUR500m to accelerate AI power capacity; capex EUR5bn (fab) + EUR500m; Summer 2026; under_construction [hypothesis] <https://futurumgroup.com/insights/infineons-5-billion-dresden-fab-reshapes-the-global-power-semiconductor-supply-chain/>; StarPower (603290.SH); Convertible bond up to RMB1.5bn approved, mainly for automotive-grade SiC MOSFET module and GaN module capacity; capex up to RMB1.5bn; unknown; announced [hypothesis] <https://finance.sina.cn/stock/jdts/2026-07-12/detail-inihpucx7855644.d.html>; Wolfspeed; Exited Chapter 11 on 29 Sep 2025 with $3.7bn debt relief; Durham 150mm fab shut, production moved to 200mm Mohawk Valley fab; capex cut 90% y/y; capex capex down 90% y/y (Q2 FY26); FY2026; completed [hypothesis] <https://www.businesswire.com/news/home/20260204660401/en/Wolfspeed-Reports-Financial-Results-for-the-Second-Quarter-of-Fiscal-2026>
6. **Qualification and lead times**: Furnace OEMs qualify modules per inverter platform: thermal cycling, short-circuit ruggedness, gate-driver and busbar compatibility, EMI/dv-dt. Industrial redesign to a different module footprint typically takes months to a couple of years. Drop-in footprints (62 mm, EconoDUAL) are multi-sourced, so second-sourcing is easier than for custom IPMs. Not verified by a source.; lead time Reports of 30-52 weeks for some power semiconductor devices in 2026 (sources disagree: ~40 weeks early 2026, up to 52 weeks, up to 30 weeks for some IDMs). Wafer fab ramp 2-3 years. [hypothesis] <https://www.773grp.com/blogs/news/tagged/ev>
7. **Substitutes**: Switch between Si IGBT and SiC MOSFET modules: Partial: needs gate-drive and resonant-tank redesign; SiC allows higher frequency and is already marketed for induction heating (Wolfspeed). Both draw on tight supply. [hypothesis]; Second-source module from another maker in same footprint (Infineon, Mitsubishi, Fuji, Semikron Danfoss, Chinese makers such as StarPower, Macmic): Good for standard footprints; Chinese IGBT makers are the likeliest price-down source when the shortage eases (Futurum). Qualification is the cost. [hypothesis]; Discrete IGBTs in parallel instead of modules, or thyristor/older topology induction supplies: Possible at lower power/frequency; thyristor-based supplies are a legacy option but inferior in control. Furnace OEMs mostly use modules. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Infineon issued second 2026 price notice (26 May, effective 1 July) citing AI data center deployment causing supply shortages of several power switches and ICs; first adjustment in April. Price rises of [withheld] reported across power semiconductors; automotive-grade Si IGBT [withheld] (TrendForce analyst). (2026-05) [hypothesis] <https://www.cls.cn/detail/2369925>; Shortage: Macmic (688711.SH) said it raised prices on some IGBTs by ~10%; many Chinese makers absorbed costs rather than follow. (2026) [hypothesis] <https://finance.sina.cn/stock/jdts/2026-07-12/detail-inihpucx7855644.d.html>; Shortage: Tom's Hardware reports Infineon allegedly hiking prices on power switches amid AI boom. (2026) [hypothesis] <https://www.tomshardware.com/pc-components/power-supplies/infineon-allegedly-hikes-prices-of-power-switches-and-ics-amid-ai-boom-knock-on-pricing-could-impact-virtually-all-electronic-devices>; Pricing: Infineon able to push two price rounds in 2026; but Chinese domestic makers partly absorbing, limiting pricing power for the sector (2026-02-25) [hypothesis] <https://finance.eastmoney.com/a/202602253653831114.html>
9. **Inputs (suppliers to the makers)**: Silicon nitride AMB and alumina/AlN DBC ceramic substrates (component; constrained: unknown); 4H-SiC substrates (150/200 mm) (material; constrained: unknown); 200 mm silicon wafer fab capacity for IGBT dies (process; constrained: yes); Copper baseplates, silicone gel and gate-driver ICs (component; constrained: no; terminal: Commodity metals, polymers and standard driver ICs)
10. **Expansion equipment**: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 Aeroderivative gas turbines (on-site / behind-the-meter power) `gt-aeroderivative` (not researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (not researched)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (not researched)
      - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (not researched)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (not researched)
    - L3 Ceramic matrix composites (SiC/SiC) for hot-section parts `cmc-components` (not researched)
    - L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings `mcraly-bond-coats` (not researched)
      - L3 Cobalt (superalloy grade) `cobalt` (not researched)
      - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (not researched)
      - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (not researched; constrained: no)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (not researched) (seen above)
    - L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings `sx-ds-eq-castings` (not researched)
      - L3 Ceramic cores and investment shell systems `ceramic-cores-shell` (researched)
        - L4 Ceramic additive printers and slurries `core-3d-printers` (not researched; constrained: no)
        - L4 Ceramic core injection tooling and additive core printers `core-tooling-am` (not researched)
        - L4 High-temperature core firing furnaces and leaching autoclaves `core-firing-kilns` (not researched; terminal: Generic industrial furnaces; makers not researched; constrained: unknown)
        - L4 Precision core injection dies and presses `core-injection-tooling` (researched; constrained: unknown)
          - L5 Hardened tool steel (H13-class) die blocks `hardened-tool-steel` (not researched; terminal: Commodity specialty steel; constrained: no)
          - L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting `core-die-machining-equipment` (not researched; constrained: unknown)
        - L4 Zircon sand/flour and fused silica flour `calcined-zircon-flour` (researched; constrained: unknown)
          - L5 Calcining kilns, micronizing mills and classifiers for zircon flour `zircon-calcining-milling-equipment` (not researched; constrained: unknown)
          - L5 High-purity fused silica grain and flour `fused-silica-flour-feed` (not researched; constrained: no)
          - L5 Zircon-bearing heavy mineral sands concentrate and primary zircon `heavy-mineral-sands-zircon-concentrate` (not researched; terminal: Mined mineral; cannot be decomposed meaningfully further; constrained: yes)
      - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (not researched)
        - L3 Cobalt (superalloy grade) `cobalt` (not researched) (seen above)
        - L3 Hafnium `hafnium` (not researched)
        - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (not researched) (seen above)
        - L3 Rhenium (metal pellets, ammonium perrhenate) `rhenium` (not researched)
        - L3 Tantalum metal (superalloy grade) `tantalum` (not researched)
        - L3 Tungsten (APT, tungsten metal powder) for superalloy melting `tungsten` (not researched)
        - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched)
          - L5 High-vacuum pumps and gate valves `high-vacuum-pumps-valves` (not researched; constrained: no)
          - L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts `high-purity-graphite-hot-zones` (researched; constrained: unknown)
            - L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces `cip-graphitization-furnaces` (researched; constrained: unknown)
              - L7 Graphitising furnace power supply, resistor cores and electrodes `graphitisation-furnace-power-electrodes` (not researched; terminal: Generic electrical and carbon commodities; constrained: no)
              - L7 Large high-pressure vessel forgings and wire-winding for CIP frames `large-pressure-vessel-forgings` (not researched; constrained: unknown)
            - L6 High-temperature halogen purification and CVD SiC coating for graphite `cvd-sic-coating-and-purification` (not researched; constrained: unknown)
            - L6 Molybdenum and tungsten powder, sintering and rolling capacity `mo-w-powder-sintering-capacity` (not researched; constrained: unknown)
            - L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (researched; constrained: unknown)
              - L7 Decant oil (FCC slurry oil) and coal tar feedstock `decant-oil-coal-tar-feedstock` (not researched; terminal: Refinery and coke-oven by-product commodity; constrained: unknown)
              - L7 Delayed coking and rotary calcining equipment for premium coke `delayed-coker-calciner-equipment` (not researched; constrained: unknown)
          - L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software `large-vacuum-chambers-controls` (researched; constrained: unknown)
            - L6 Furnace process control software, thermal control and precision weighing/load cells `furnace-control-software-weighing` (researched; constrained: unknown)
              - L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones `furnace-hot-zone-graphite-heaters` (researched; constrained: unknown)
                - L8 Calcined petroleum/pitch coke and coal-tar pitch binder `needle-pitch-coke-binder` (not researched; terminal: Refinery and coke-oven by-products; constrained: no)
                - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (not researched; constrained: unknown)
                - L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown)
                - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown; not followed: depth limit)
              - L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature `high-temp-thermocouples-pyrometers` (not researched; constrained: unknown)
              - L7 PLC, SCADA and multi-zone power/temperature controllers `plc-scada-industrial-controllers` (not researched; terminal: no reason given; constrained: no)
              - L7 Strain-gage load cells for charge/melt weighing `load-cells-strain-gauges` (not researched; constrained: no)
            - L6 Graphite heaters, insulation and ceramic crucibles `graphite-heaters-insulation` (not researched; constrained: unknown)
            - L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters) `mf-induction-power-supplies` (researched; constrained: unknown)
              - L7 High-current IGBT and SiC MOSFET power modules (1200V and above) `sic-igbt-power-modules` (researched; constrained: unknown)
                - L8 200 mm silicon wafer fab capacity for IGBT dies `8-inch-silicon-wafer-foundry` (not researched; constrained: yes; not followed: depth limit)
                - L8 4H-SiC substrates (150/200 mm) `sic-substrates` (not researched; constrained: unknown)
                - L8 Copper baseplates, silicone gel and gate-driver ICs `cu-baseplate-gate-driver-ics` (not researched; terminal: Commodity metals, polymers and standard driver ICs; constrained: no)
                - L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) `module-packaging-equipment` (not researched; constrained: unknown)
                - L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates `amb-dbc-ceramic-substrates` (not researched; constrained: unknown; not followed: depth limit)
              - L7 High-power load test benches and cooling-water skids for power supply production `power-supply-test-equipment` (not researched; terminal: Generic industrial equipment; constrained: no)
              - L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads `resonant-capacitors-water-cooled` (not researched; constrained: unknown)
            - L6 Large water-cooled stainless vacuum chambers and pumping `water-cooled-vacuum-chambers` (not researched; constrained: unknown)
          - L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths `ceramic-crucibles-and-liquid-metal-bath` (not researched; constrained: unknown)
      - L4 Hot isostatic pressing (HIP) presses and services `hip-services` (not researched)
      - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (not researched)
      - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (not researched)
      - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched) (seen above)
    - L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) `combustor-sheet-alloys` (not researched)
      - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (not researched) (seen above)
    - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched)
      - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (not researched; constrained: yes)
      - L4 Heavy rare earth separation (yttrium oxide 99.9%+) `heavy-rare-earth-separation-yttrium` (not researched; constrained: yes; not followed: agent cap for this run)
      - L4 Spray-drying, sintering and plasma densification equipment for YSZ powder `plasma-spray-powder-agglomeration` (not researched; constrained: unknown)
      - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (not researched; constrained: no) (seen above)
      - L4 Zircon / zirconium oxychloride and zirconia powder `zirconia-zircon-feedstock` (not researched; terminal: Mined mineral sands and commodity chemicals; constrained: no)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (not researched)
    - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (not researched; constrained: no) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (not researched)
    - L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling `airfoil-machining` (not researched)
    - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (not researched) (seen above)
  - L2 Gas turbine package content: supply chain kitting, piping, light fabrication `gt-package-kitting` (not researched)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (not researched)
    - L3 Ceramic matrix composites (SiC/SiC) for hot-section parts `cmc-components` (not researched) (seen above)
    - L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings `mcraly-bond-coats` (not researched) (seen above)
    - L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings `sx-ds-eq-castings` (not researched) (seen above)
    - L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings `tbc-specialty-coatings` (researched)
      - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched) (seen above)
      - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (not researched; constrained: yes) (seen above)
      - L4 Platinum for PtAl bond coats `platinum-group-metal-pt` (not researched; terminal: Commodity precious metal.; constrained: unknown)
      - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (not researched; constrained: no) (seen above)
    - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched) (seen above)
    - L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling `airfoil-machining` (not researched) (seen above)
    - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (not researched; constrained: yes) (seen above)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (not researched) (seen above)
    - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (not researched; constrained: no) (seen above)
    - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (not researched) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (not researched)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (not researched)
  - L2 Load gearboxes and high-speed precision reduction gearing `precision-gearing` (not researched)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (not researched)
    - L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) `large-forgings` (not researched)
      - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (not researched) (seen above)
      - L4 Hot isostatic pressing (HIP) presses and services `hip-services` (not researched) (seen above)
      - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (not researched) (seen above)
      - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched) (seen above)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (not researched) (seen above)
    - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (not researched) (seen above)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (not researched) (seen above)
    - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (not researched) (seen above)
    - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (not researched) (seen above)
- L1 Gas reciprocating engine power plants and gensets `recip-gas-gensets` (not researched)
- L1 Heat recovery steam generators (HRSG) and bottoming cycle `hrsg` (not researched)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (not researched) (seen above)
- L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle) `gt-heavy-duty` (not researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (not researched) (seen above)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (not researched) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (not researched) (seen above)
  - L2 Gas turbine package content: supply chain kitting, piping, light fabrication `gt-package-kitting` (not researched) (seen above)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (not researched) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (not researched) (seen above)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (not researched) (seen above)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (not researched) (seen above)
- L1 Small and medium industrial gas turbines and gensets `gt-industrial-midsize` (not researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (not researched) (seen above)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (not researched) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (not researched) (seen above)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (not researched) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (not researched) (seen above)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (not researched) (seen above)
  - L2 Load gearboxes and high-speed precision reduction gearing `precision-gearing` (not researched) (seen above)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (not researched) (seen above)
- L1 Steam turbines and steam turbine generators for combined-cycle bottoming `steam-turbine-bottoming` (not researched)
- L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines `turbogenerator` (not researched)
  - L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings `generator-retaining-rings` (not researched)
  - L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) `large-forgings` (not researched) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. (owner of Retech Systems) | Warsaw Stock Exchange:SWG | unknown (unknown) | moderate | vacuum-melting-casting-furnaces, large-vacuum-chambers-controls | Builds vacuum induction melt (VIM) casting systems for equiaxed and directionally solidified casting of nickel turbine components, and JetCaster DS/SC furnaces. It is the only listed pure-play maker with company-release evidence of turbine casting furnace orders. Constraint: DS/SX furnaces are custo | Market capitalization unknown. It is a small-cap WSE name and probably inside the target size range, but that is not confirmed.; Turbine DS/SX share of the [withheld] backlog and the order values are  |
| AMG Critical Materials N.V. (ALD Vacuum Technologies) (new to the engine) | Euronext Amsterdam:AMG | unknown (unknown) | weak | vacuum-melting-casting-furnaces, large-vacuum-chambers-controls | ALD is the AMG Engineering division. It makes turbine blade coating and crystallization furnaces and VIM/VAR systems, and it is one of the few Western builders (ALD, Consarc, Retech). AMG Engineering is a minority of group revenue, which is mostly lithium, vanadium, antimony and other critical-mater | Not an SEC filer, so no filing was read.; DS/SX furnace share of Engineering revenue.; Why the backlog declined y/y despite a 'very strong' quarter.; Market cap not found.; Whether AMG's lithium and v |
| Morgan Advanced Materials plc (Certech) | LSE:MGAM | unknown (unknown) | weak | ceramic-cores-shell, furnace-hot-zone-graphite-heaters | Makes ceramic cores for cooled turbine airfoils through its Certech business, and also sells thermal-ceramic and graphite products into hot zones. Constraint: cores and shells gate cooled-airfoil output. The Aviation Week opinion piece (snippet) describes casting-chain imbalance with rising prices a | Core revenue and capacity.; Whether Morgan has an offer pending or any change in status.; Market cap not found; probably small-cap.; Qualified core makers beyond Certech and the casters' captive core  |
| PVA TePla AG | Xetra:TPE | unknown (unknown) | weak | vacuum-melting-casting-furnaces | A listed vacuum furnace and crystal growing company named as a possible DS/SX furnace builder. It is worth a check only because it is a small-cap listed vacuum furnace maker. Earnings are driven mostly by semiconductor and crystal growing equipment, not turbine casting. | Does PVA TePla build DS/SX or Bridgman furnaces for turbine casters at all?; Market cap and turbine share of orders. |
| Toyo Tanso Co., Ltd. (new to the engine) | TSE:5310 | unknown (unknown) | weak | high-purity-graphite-hot-zones, furnace-hot-zone-graphite-heaters | A specialist isostatic graphite maker with sales of [withheld] in FY2025 (aggregator figure, hypothesis). Isostatic graphite is the material for hot-zone heaters and baffles in DS/SX furnaces, but this is a hot-zone input that follows the furnace installed base, not equipment. A Nasdaq/Benchmark pie | Share of sales going to casting and vacuum furnaces.; Market cap not found.; A Japanese securities report (yuho) would settle the product and segment facts. |

### Private makers to watch

- Consarc Corporation (Inductotherm Group (private, Rudolph family)): One of 3 Western DS/SX and VIM furnace builders. Only a Chinese web snippet as evidence; competes with ALD and Retech for caster furnace orders.
- Centorr Vacuum Industries (private): Reported one of the largest backlogs in its 72-year history, first-half 2026 revenue $18M (hypothesis, company statement not read).
- Chromalloy (Veritas Capital): Invested over $50M in coating equipment and aims to double the business in 3-5 years, signalling coating-capacity demand. Not independently verified.
- Plansee Group (incl. Global Tungsten & Powders) (Plansee family): Molybdenum and tungsten hot-zone parts for DS/SX furnaces.
- Schunk Carbon Technology (Schunk Group (family)): Graphite heaters and insulation for vacuum furnaces.
- Quintus Technologies (Kobe Steel per a Kobelco page snippet (unverified)): Built the world's largest cold isostatic press (Sept 2023), the only supplier data point for graphite block pressing.
- Gardner Aerospace, Mayo Engineering, Laxminarayan Technologies (private): Possible core-die toolmakers. No shortage evidence found.
- Lithoz, Prodways, Tethon 3D (private): 3D-printed ceramic cores, a possible route around core tooling limits.
- Remet Corporation (owner not confirmed): Investment-casting shell materials (zircon and fused silica flours).
- Shenyang Vacuum Technology Institute and other Chinese furnace builders (unknown): Domestic Chinese alternatives to ALD and Consarc, reportedly behind on control software and weighing.

### Rejected

- Consarc Corporation: Verifier dropped it. Private (Inductotherm Group), and the only evidence was a Chinese web snippet. Kept on the private watch list instead.
- H.C. Starck Solutions (Masan High-Tech Materials): Verifier dropped it. It makes molybdenum and tungsten products, not graphite. No evidence supplied, and ownership may have changed.
- Petrocokes Japan Ltd.: Verifier dropped it. Unlisted entity, parent not verified.
- Rain Carbon Inc.: Verifier dropped it. Pitch and calcined coke, no isotropic graphite evidence.
- Energy Fuels, IperionX, IMC Rare Earths: Verifier dropped them. None makes YSZ-grade yttria or casting zircon. The sources only list oxide abbreviations, state a positioning plan, or describe exploration.
- Alpha & Omega Semiconductor, Toshiba/Rohm integration: Verifier dropped them. AOSL makes appliance IGBT modules only. Toshiba is not listed, so the 6502 ticker is wrong, and the integration deal is trade press with binding status unverified.
- Howmet captive tooling, PCC/Howmet-type captives, Sinto Group, Morgan as tooling supplier: Verifier dropped them. Unsourced duplicates, no evidence of Sinto core tooling, and Morgan is a core maker rather than a tooling supplier.
- Howmet Aerospace (HWM): Confirmed as a captive caster and coater, but a large cap and not a merchant supplier. It is the buyer whose statements show the constraint, so it is evidence rather than a candidate.
- Chemours (CC): Calcined zircon product confirmed, but zircon co-products are under 5% of Titanium Technologies net sales. Would not move earnings materially.
- Saint-Gobain, Linde, Oerlikon, Tosoh, DKKK, Tocalo, Sulzer, Sandvik, Bodycote: Large or diversified caps where the coating or powder product is immaterial. The verifier found the cited URL irrelevant for Tosoh, Sulzer, Tocalo and Sandvik. Saint-Gobain YSZ powder confirmed from a company page but immaterial to the group. Oerlikon market cap is aggregator-only.
- Vishay Precision Group, Park-Ohio, Wolfspeed, StarPower, Macmic, Infineon and other power-module and induction names: Off-product relative to DS/SX equipment. Power modules are multi-sourced, and induction is a small part of Park-Ohio's Engineered Products segment. No shortage evidence for induction supplies or control software.
- GrafTech, Phillips 66, Koppers: Evidence is electrode-grade coke. Koppers isostatic binder use is unconfirmed and its [withheld] market cap was nulled by the verifier.
- Tronox, Iluka, Kenmare, Rio Tinto, 3M, Imerys: Raw-material producers with no casting-grade evidence, or immaterial to the group. Kenmare has a non-binding takeover proposal (delisting risk).
- Noritake Co., Limited: Verifier kept as flagged with a snippet only and the ticker unconfirmed. Needs a securities report before a full evaluation.
- USA Rare Earth (USAR): First yttrium oxide samples (Q3 2026 release, 2026-11-09) are sample scale, not commercial. A feedstock watch item, not a turbine-chain supplier.

### Chain findings

- The real bottleneck is single-crystal/DS casting capacity and the 2-year equipment lead time to add it (Howmet statement in the engine context), more than any one input. The only builder-side evidence is order flow: SECO/WARWICK vacuum sales +52% y/y, Centorr's record backlog (private), and the 18 Mar 2026 Retech turbine VIM order. No builder discloses lead times, prices or prepayments.
- Only 3 Western DS/SX furnace builders were identified: ALD (listed via AMG), Retech (listed via SECO/WARWICK) and Consarc (private). Only SECO/WARWICK is a near pure-play with a company release on turbine casting. Chinese casters reportedly import from ALD or Consarc, but that is Chinese industry research and hypothesis.
- Sub-assembly nodes show no evidence of constraint: no shortage or price rise for induction power supplies, control software or load cells; none for core injection dies or presses; and graphite hot-zone supply looks oversupplied (Benchmark/Nasdaq piece; Toyo Tanso expects limited FY2026 recovery). GrafTech electrode price rises ([withheld] or more, Sept 2026) are a different grade and should not be read across.
- Yttrium is a real input constraint (Reuters Feb 2026: US yttrium shipments down about 75% in 2026 versus 2025; two coating firms paused production, a third stopped selling yttrium oxide), but it is not confirmed at the part level. USA Rare Earth has only sample-scale yttrium oxide; the USAR-Dow offtake of April 2026 is the one verified contract term.
- Power modules (IGBT/SiC) are tight, with Infineon price notices in 2026 citing AI data center demand, but the driver is 8-inch wafer capacity in the broad market, not induction furnaces. They are multi-sourced and off the turbine bottleneck.
- Evidence in this run is thin. Most claims stay hypothesis because the verifier could not open pages, and my SEC full-text searches for vacuum induction furnaces and DS/SX casting returned no useful filer hits. I did not use the web search budget. The list is therefore short on purpose: 5 names, one moderate and four weak. No market cap could be verified, so every market cap is null. Treat the list as a screen for follow-up, not a conclusion.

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
- Candidate: SECO/WARWICK S.A. (incl. Retech Systems) (Warsaw Stock Exchange:SWG), market cap unknown
  - Capacity: unknown; no backlog or utilization figure retrieved
  - Agreements: Purchase orders only, with no values and no counterparties named. A 10th Vector vacuum furnace for a partner 'producing high-performance gas turbine components' (company release 2026-08-26). A Vector furnace for blades and turbine parts for a Japanese customer (2026-06-24). Two customized VIM EQ and DS casting systems at Retech for a customer serving the power-generation turbine industry (trade press, undated). No multiyear agreement or customer investment.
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

## Dropped by verifiers (25)

- HD Hyundai Marine Engine (sx-ds-eq-castings): R&D and MOU stage. It does not make gas turbine castings commercially today. Revisit if a supply contract or qualification appears.
- Doosan Enerbility (sx-ds-eq-castings): Doosan is a gas turbine OEM and a buyer of castings, not a confirmed caster. Belongs at the OEM node, not this one.
- Crawford United (Komtek Forge) (large-forgings): CRAWA no longer exists as a listed company. Komtek Forge (IGT forgings) and CAD Enterprises were most likely part of the non-core businesses SPX sold on 2026-03-27 for $60M to an undisclosed buyer. Th
- Realloys (yttria-ysz-powder): Yttria is only an aspiration under evaluation. It is not produced.
- Lynas Rare Earths (yttria-ysz-powder): Not producing separated yttria today; a future ex-China source. Revisit in 2028. Also large cap.
- Energy Fuels Inc. (yttria-ysz-powder): The cited exhibit is a technical report for the Donald project that only lists Y2O3 and ZrO2 as abbreviations and uses yttrium in resource estimation; it does not say Energy Fuels sells yttria or YSZ 
- Crawford United Corp (Komtek Forge LLC) (compressor-airfoils): Wrong listing. CRAWA was acquired in February 2026. Komtek Forge belonged to the aerospace/industrial non-core businesses that SPX sold on 2026-03-27 to an undisclosed buyer, so it is no longer in a p
- US Strategic Metals (USSM) (cobalt): Pre-commercial and private, so it makes no product today. Keep only as a lead.
- Chilean Cobalt Corp. (cobalt): The exchange is OTCQB. There is no product, so this is a lead only.
- Electra Battery Materials (cobalt): There is no production today, and the planned product is battery sulfate rather than alloy-grade metal.
- Sulzer (thermal-spray-equipment): Sulzer does not make thermal-spray equipment; it sold Sulzer Metco to Oerlikon in 2014 (prior knowledge). Keep it in the hot-gas-path-repair node instead.
- Amaero Inc. (hip-services): The PM-HIP products are confirmed, but Amaero sells no HIP service for castings and has no IGT link. It does not fit this node.
- H.C. Starck Solutions (Masan High-Tech Materials) (high-purity-graphite-hot-zones): Makes Mo/W products, not graphite; no evidence supplied; ownership may have changed.
- Petrocokes Japan Ltd. (needle-coke-pitch-isographite): GrafTech 10-K names it as a producer, but no listing and parent unverified.
- Rain Carbon Inc. (needle-coke-pitch-isographite): Pitch and calcined coke, no isotropic graphite evidence; only an industry-report mention.
- Alpha & Omega Semiconductor (sic-igbt-power-modules): Appliance IGBT modules only; not relevant to induction or casting equipment.
- Toshiba / Rohm (planned power semiconductor integration) (sic-igbt-power-modules): Toshiba is not listed, so the 6502 entry is wrong; the integration agreement is from trade press and its binding status is unverified.
- Consarc Corporation (vacuum-melting-casting-furnaces): Private, no listed parent; only a Chinese web snippet.
- Energy Fuels Inc (Base Resources Toliara/Kwale, Donald JV) (calcined-zircon-flour): Primary business is uranium/rare earths; HMS projects are development or co-product, no investment-casting zircon supply shown. Not a maker of this product.
- Howmet Aerospace (captive tool rooms, ceramics) (core-injection-tooling): Captive tooling claim rests on a node description, no source; duplicates the Howmet cores listing.
- PCC Airfoils / Howmet-type captives (Berkshire Hathaway) (core-injection-tooling): Duplicate of PCC; tooling not evidenced; the 'Howmet-type' label is not a company.
- Sinto Group (core-injection-tooling): No evidence Sinto makes core injection tooling; the partnership may be via a 3DCeram subsidiary.
- Morgan Advanced Materials (Certech) (core-injection-tooling): It is a core maker (see ceramic-cores-shell), not a tooling supplier.
- IperionX Ltd (yttria-ysz-powder): Not a maker, as the finder itself says. Feasibility study sentence: project 'can pair zircon production with yttrium supply for YSZ applications'. It is a titanium powder company; this is a management
- IMC Rare Earths Ltd (yttria-ysz-powder): Explorer with drill core; no production. Its 6-K (2026-12-03) merely says yttrium is essential to YSZ thermal barrier coatings, which is a general statement.

