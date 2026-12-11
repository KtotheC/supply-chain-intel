# Gas turbines powering AI data centers (grid and on-site generation) down to superalloy castings, forgings, coatings and their equipment

Chain file `sectors/datacenter/chains/gas-turbines.json`, updated 2026-12-11. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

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

- **L1 Aeroderivative gas turbines (on-site / behind-the-meter power)** `gt-aeroderivative` (high, 12 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 10 makers)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 13 makers)
      - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers)
        - **L5 Hydraulic cylinders, pumps and heavy cast/fabricated press frames** `heavy-steel-plate-hydraulic-components` (medium, 0 makers)
        - **L5 Superalloy and alloy-steel ingots and billets** `superalloy-ingot-billet` (medium, 0 makers)
        - **L5 Vacuum arc and electroslag remelting furnaces (VAR/ESR)** `vacuum-remelt-furnaces` (medium, 0 makers)
      - **L4 Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought)** `superalloy-melt-stock` (medium, 0 makers)
      - **L4 Titanium billet** `titanium-mill-products` (medium, 0 makers)
      - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 17 makers)
        - **L5 Furnace controls, thermocouples and process software** `furnace-controls-software-var` (medium, 0 makers)
        - **L5 Heavy fabricated chambers** `large-fabricated-vessels-melt` (medium, 0 makers)
        - **L5 High-pressure gas quench blowers, motors and heat exchangers** `hpgq-quench-blowers-heat-exchangers` (medium, 0 makers)
        - **L5 High-purity graphite hot-zone parts and carbon felt insulation for furnaces** `furnace-hot-zone-graphite-insulation` (medium, 0 makers)
        - **L5 Molybdenum and tungsten heating elements, shields** `molybdenum-tungsten-heating-elements` (medium, 0 makers)
        - **L5 Vacuum pumps, halogen gas handling and scrubbers** `furnace-vacuum-pumps-gas-scrubbing` (medium, 0 makers)
    - **L3 Steel scrap, Cr-Mo ferroalloys and foundry sand** `alloy-steel-scrap-ferroalloys` (medium, 0 makers)
    - **L3 Very large steel ingots, castings and forgings (100+ tonne pieces)** `large-steel-castings-forgings-heavy` (high, 0 makers)
    - **L3 Very large vertical lathes, boring mills and heat-treat furnaces** `heavy-machining-boring-mills` (medium, 0 makers)
    - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 11 makers)
    - **L3 Ceramic matrix composites (SiC/SiC) for hot-section parts** `cmc-components` (low, 9 makers)
      - **L4 CVI/CVD furnaces for CMC and fibre coating** `cvi-furnaces-cmc` (medium, 0 makers)
      - **L4 Methyltrichlorosilane and other silane precursors** `cvi-precursor-gases` (medium, 0 makers)
      - **L4 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface** `sic-fibre` (high, 0 makers)
      - **L4 Thermal barrier, bond and environmental barrier coatings** `tbc-bond-coatings-aero` (medium, 0 makers)
    - **L3 Certified welders and brazers (labor)** `certified-welders-brazers` (medium, 0 makers)
    - **L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings** `mcraly-bond-coats` (medium, 17 makers)
      - **L3 Cobalt (superalloy grade)** `cobalt` (medium, 11 makers)
        - **L4 Cobalt hydroxide / mixed sulfide intermediates (DRC, Indonesia HPAL)** `copper-nickel-ore-cobalt-byproduct` (medium, 0 makers)
        - **L4 Solvent-extraction / electrowinning refinery equipment** `cobalt-refining-equipment` (medium, 0 makers)
      - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 5 makers)
        - **L4 Aluminum powder/granules for thermite reduction** `aluminum-powder-aluminothermic` (medium, 0 makers)
        - **L4 Chromium electrolysis cells and chromic acid or chrome alum solution plant** `chromium-electrowinning-cells` (medium, 0 makers)
        - **L4 Chromium oxide (Cr2O3) from chromite ore** `chromite-ore-chromium-oxide` (medium, 0 makers)
        - **L4 Vacuum degassing and de-hydrogenation furnaces** `vacuum-degassing-furnaces` (medium, 0 makers)
      - **L4 Gas atomisers (VIGA/EIGA) for powder** `vigaeiga-atomizers` (medium, 0 makers)
      - **L4 Heavy rare earth separation (yttrium oxide 99.9%+)** `heavy-rare-earth-separation-yttrium` (high, 13 makers)
        - **L5 Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic** `rare-earth-extractants-acids` (medium, 0 makers)
        - **L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** `heavy-ree-feedstock-ionic-clay-monazite` (medium, 0 makers)
        - **L5 Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation** `rare-earth-solvent-extraction-equipment` (medium, 0 makers)
      - **L4 Plasma spray / HVOF / CVD coating equipment** `coating-equipment-aero` (medium, 0 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers)
        - **L5 Vacuum plasma chambers, robotic manipulators, powder feeders** `vacuum-chambers-robots` (medium, 0 makers)
    - **L3 Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles** `metal-am-powder-bed-machines` (medium, 0 makers)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 13 makers) (seen above)
    - **L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings** `sx-ds-eq-castings` (high, 17 makers)
      - **L3 Ceramic cores and investment shell systems** `ceramic-cores-shell` (high, 9 makers)
        - **L4 Ceramic additive printers and slurries** `core-3d-printers` (medium, 3 makers)
          - **L5 High-purity fused silica grain and flour** `fused-silica-flour-feed` (low, 6 makers)
            - **L6 Electric arc fusion furnaces, mills and classifiers** `fused-silica-melting-furnaces` (medium, 0 makers)
            - **L6 High-purity quartz sand and lump** `high-purity-quartz-sand` (medium, 0 makers)
          - **L5 Photocurable ceramic slurry (silica/alumina/zircon in resin)** `photocurable-ceramic-slurry` (medium, 0 makers)
        - **L4 Ceramic core injection tooling and additive core printers** `core-tooling-am` (medium, 12 makers)
          - **L5 Hardened tool steel and carbide die stock** `tool-steel-die-blocks` (medium, 0 makers)
          - **L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting** `core-die-machining-equipment` (low, 9 makers)
            - **L6 Cast-iron/polymer-concrete machine bases** `machine-tool-castings-granite` (medium, 0 makers)
            - **L6 EDM brass and coated wire** `edm-wire-electrode` (medium, 0 makers)
            - **L6 Precision spindles, linear scales, ballscrews and CNC controls** `precision-spindles-scales-controls` (medium, 0 makers)
          - **L5 Photocurable ceramic slurry (silica/alumina/zircon in resin)** `photocurable-ceramic-slurry` (medium, 0 makers) (seen above)
        - **L4 High-temperature core firing furnaces and leaching autoclaves** `core-firing-kilns` (medium, 0 makers)
        - **L4 Precision core injection dies and presses** `core-injection-tooling` (low, 3 makers)
          - **L5 Hardened tool steel (H13-class) die blocks** `hardened-tool-steel` (medium, 0 makers)
          - **L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting** `core-die-machining-equipment` (low, 9 makers) (seen above)
        - **L4 Zircon sand/flour and fused silica flour** `calcined-zircon-flour` (medium, 9 makers)
          - **L5 Calcining kilns, micronizing mills and classifiers for zircon flour** `zircon-calcining-milling-equipment` (low, 7 makers)
            - **L6 Powder-processing line fabrication and controls** `zircon-calcining-milling-equipment-fab` (medium, 0 makers)
            - **L6 Refractory linings and heating elements for kilns** `refractory-lining-bricks` (medium, 0 makers)
            - **L6 Wear-resistant steel and ceramic castings for mills** `mill-wear-castings-steel` (medium, 0 makers)
            - **L6 Zirconia milling beads and mill liners** `bead-mill-media` (medium, 0 makers)
          - **L5 High-purity fused silica grain and flour** `fused-silica-flour-feed` (low, 6 makers) (seen above)
          - **L5 Zircon-bearing heavy mineral sands concentrate and primary zircon** `heavy-mineral-sands-zircon-concentrate` (medium, 0 makers)
      - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 21 makers)
        - **L3 Cobalt (superalloy grade)** `cobalt` (medium, 11 makers) (seen above)
        - **L3 Hafnium** `hafnium` (high, 8 makers)
          - **L4 Nuclear-grade zirconium feed (hafnium source)** `zirconium-hafnium-nuclear-zirconium-feed` (high, 0 makers)
          - **L4 Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces** `rhenium-hafnium-refining-equipment` (medium, 0 makers)
          - **L4 Zircon sand / zirconium oxychloride feedstock** `zircon-sand` (medium, 0 makers)
        - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 5 makers) (seen above)
        - **L3 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (high, 10 makers)
          - **L4 Ion-exchange resins and scrubbing equipment for rhenium capture** `rhenium-recovery-ion-exchange-resin` (medium, 0 makers)
          - **L4 Molybdenite concentrate from copper-moly mines** `molybdenite-concentrate` (medium, 0 makers)
          - **L4 Molybdenite concentrate roaster off-gas (rhenium feedstock)** `molybdenite-concentrate-roaster-gas` (high, 0 makers)
          - **L4 Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces** `rhenium-hafnium-refining-equipment` (medium, 0 makers) (seen above)
          - **L4 Rhenium-bearing superalloy scrap and revert** `rhenium-bearing-superalloy-scrap` (high, 0 makers)
        - **L3 Tantalum metal (superalloy grade)** `tantalum` (medium, 7 makers)
          - **L4 Electron-beam and vacuum melting furnaces for refractory metals** `electron-beam-melting-furnaces` (medium, 0 makers)
          - **L4 Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction)** `tantalum-chemical-separation` (medium, 0 makers)
          - **L4 Superalloy revert and scrap** `superalloy-scrap-revert` (medium, 0 makers)
          - **L4 Tantalum ore concentrate (tantalite, Ta2O5 basis)** `tantalum-concentrate` (medium, 0 makers)
        - **L3 Tungsten (APT, tungsten metal powder) for superalloy melting** `tungsten` (medium, 12 makers)
          - **L4 APT refinery equipment (autoclaves, ion exchange, crystallizers)** `apt-refinery-equipment` (medium, 0 makers)
          - **L4 Ammonium paratungstate (APT)** `ammonium-paratungstate` (high, 0 makers)
          - **L4 Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder** `apt-hydrogen-reduction-furnaces` (medium, 0 makers)
          - **L4 Tungsten ore concentrate (scheelite, wolframite)** `tungsten-concentrate-scheelite-wolframite` (medium, 0 makers)
          - **L4 W-bearing superalloy revert and scrap** `tungsten-superalloy-scrap-revert` (medium, 0 makers)
        - **L4 Nickel class 1 (pellet, briquette, rounds)** `nickel-class1` (medium, 0 makers)
        - **L4 Niobium / ferroniobium for Alloy 718** `niobium-ferroniobium` (medium, 0 makers)
        - **L4 Superalloy revert and scrap** `superalloy-scrap-revert` (medium, 0 makers) (seen above)
        - **L4 VIM crucible and ceramic refractory liners** `vim-crucibles-refractories` (medium, 0 makers)
        - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers)
          - **L5 High-vacuum pumps and gate valves** `high-vacuum-pumps-valves` (medium, 14 makers)
            - **L6 Helium leak detectors and clean-assembly test benches** `helium-leak-test-equipment` (medium, 0 makers)
            - **L6 Precision cast pump housings and rotors** `pump-rotor-housing-castings` (medium, 0 makers)
            - **L6 Precision machining and balancing equipment for turbo rotors** `rotor-balancing-5-axis-machining` (medium, 0 makers)
            - **L6 Vacuum pump oils and diffusion pump fluids** `vacuum-pump-fluids` (medium, 0 makers)
          - **L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts** `high-purity-graphite-hot-zones` (medium, 9 makers)
            - **L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces** `cip-graphitization-furnaces` (low, 7 makers)
              - **L7 Graphitising furnace power supply, resistor cores and electrodes** `graphitisation-furnace-power-electrodes` (medium, 0 makers)
              - **L7 Large high-pressure vessel forgings and wire-winding for CIP frames** `large-pressure-vessel-forgings` (low, 12 makers)
                - **L8 High-strength steel wire for pre-stressed wire winding** `high-strength-steel-winding-wire` (medium, 0 makers)
                - **L8 Vacuum-degassed Ni-Cr-Mo-V alloy steel ingots for heavy forgings** `vessel-steel-ingots-vacuum-degassed` (medium, 0 makers)
                - **L8 Very large open-die forging presses and heat-treatment furnaces** `large-open-die-forging-presses` (medium, 0 makers)
                - **L8 Wire-winding machines for pre-stressed vessels** `wire-winding-machines` (medium, 0 makers)
            - **L6 High-temperature halogen purification and CVD SiC coating for graphite** `cvd-sic-coating-and-purification` (medium, 15 makers)
              - **L7 Chlorine / fluorine-bearing purification gases** `halogen-purification-gases` (medium, 0 makers)
              - **L7 Halogen purification and CVD SiC coating furnaces** `graphite-purification-furnaces` (medium, 0 makers)
              - **L7 Methyltrichlorosilane (MTS) and hydrogen CVD precursor gases** `methyltrichlorosilane-sic-precursor` (medium, 0 makers)
              - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (low, 10 makers)
                - **L9 Halogen gases (chlorine/freon) for purification** `halogen-gases-purification` (medium, 0 makers)
                - **L9 Halogen purification furnaces** `graphite-purification-halogen` (medium, 0 makers)
            - **L6 Molybdenum and tungsten powder, sintering and rolling capacity** `mo-w-powder-sintering-capacity` (low, 7 makers)
              - **L7 Hydrogen reduction furnaces, high-temperature sintering furnaces, rolling and forging mills** `hydrogen-reduction-and-sintering-furnaces` (medium, 0 makers)
            - **L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (low, 4 makers)
              - **L7 Decant oil (FCC slurry oil) and coal tar feedstock** `decant-oil-coal-tar-feedstock` (medium, 0 makers)
              - **L7 Delayed coking and rotary calcining equipment for premium coke** `delayed-coker-calciner-equipment` (low, 11 makers)
                - **L8 Chrome-moly clad steel plate for coke drums** `coke-drum-clad-steel-plate` (medium, 0 makers)
                - **L8 Delayed coker licensing, engineering and construction** `delayed-coker-epc-licensing` (medium, 0 makers)
                - **L8 High-temperature refractory brick for calciner kilns** `refractory-kiln-lining` (medium, 0 makers)
                - **L8 Rotary kiln calciners and coolers** `rotary-calciner-kilns` (medium, 0 makers)
          - **L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software** `large-vacuum-chambers-controls` (medium, 7 makers)
            - **L6 Furnace process control software, thermal control and precision weighing/load cells** `furnace-control-software-weighing` (low, 3 makers)
              - **L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones** `furnace-hot-zone-graphite-heaters` (medium, 7 makers)
                - **L8 Calcined petroleum/pitch coke and coal-tar pitch binder** `needle-pitch-coke-binder` (medium, 0 makers)
                - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 10 makers)
                  - **L9 High-temperature graphitisation and CVI furnaces** `cvi-cvd-furnaces-felt` (medium, 0 makers)
                  - **L9 Rayon, PAN and pitch fibre precursors and carbon felt** `rayon-pan-pitch-carbon-fiber-felt-precursor` (medium, 0 makers)
                - **L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining** `graphite-graphitisation-furnaces-cip-presses` (medium, 6 makers)
                - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (low, 10 makers) (seen above)
              - **L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature** `high-temp-thermocouples-pyrometers` (low, 11 makers)
                - **L8 Calibration furnaces and reference standards** `thermocouple-calibration-furnaces` (medium, 0 makers)
                - **L8 Platinum-rhodium wire (B/S type)** `platinum-rhodium-wire` (medium, 0 makers)
                - **L8 Tungsten and rhenium alloy wire** `tungsten-rhenium-wire` (medium, 0 makers)
              - **L7 PLC, SCADA and multi-zone power/temperature controllers** `plc-scada-industrial-controllers` (medium, 0 makers)
              - **L7 Strain-gage load cells for charge/melt weighing** `load-cells-strain-gauges` (low, 9 makers)
                - **L8 Bonded foil strain gauge elements** `foil-strain-gauge-elements` (medium, 0 makers)
                - **L8 Dead-weight calibration and test rigs** `load-cell-calibration-test-rigs` (medium, 0 makers)
                - **L8 Stainless/alloy steel spring bodies** `load-cell-spring-body-steel` (medium, 0 makers)
            - **L6 Graphite heaters, insulation and ceramic crucibles** `graphite-heaters-insulation` (medium, 12 makers)
              - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 10 makers) (seen above)
              - **L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining** `graphite-graphitisation-furnaces-cip-presses` (medium, 6 makers) (seen above)
              - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (low, 10 makers) (seen above)
            - **L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters)** `mf-induction-power-supplies` (low, 6 makers)
              - **L7 High-current IGBT and SiC MOSFET power modules (1200V and above)** `sic-igbt-power-modules` (low, 10 makers)
                - **L8 200 mm silicon wafer fab capacity for IGBT dies** `8-inch-silicon-wafer-foundry` (high, 14 makers)
                  - **L9 Silicon wafers (200 mm epi and float-zone substrates)** `ai-chips:silicon-wafers-300mm` (medium, 0 makers)
                  - **L9 Used and refurbished 200 mm fab tools (implant, etch, furnace, backgrinding, backside process)** `200mm-wafer-fab-tools` (medium, 0 makers)
                - **L8 4H-SiC substrates (150/200 mm)** `sic-substrates` (medium, 12 makers)
                  - **L9 High-purity SiC powder source material** `high-purity-sic-powder` (medium, 0 makers)
                  - **L9 SiC PVT crystal growth furnaces (induction-heated)** `pvt-sic-growth-furnaces` (medium, 0 makers)
                  - **L9 SiC wire/laser slicing, grinding, CMP polishing and inspection tools** `sic-wafering-polishing-equipment` (medium, 0 makers)
                - **L8 Copper baseplates, silicone gel and gate-driver ICs** `cu-baseplate-gate-driver-ics` (medium, 0 makers)
                - **L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test)** `module-packaging-equipment` (low, 9 makers)
                  - **L9 Silver sintering paste and film (die attach material)** `silver-sintering-paste` (medium, 0 makers)
                - **L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates** `amb-dbc-ceramic-substrates` (medium, 9 makers)
                  - **L9 High-purity aluminium nitride powder** `aln-powder-high-purity` (medium, 0 makers)
                  - **L9 High-purity silicon nitride powder** `si3n4-powder` (medium, 0 makers)
                  - **L9 Oxygen-free copper foil/sheet and Ag-Cu-Ti active braze paste** `oxygen-free-copper-sheet` (medium, 0 makers)
                  - **L9 Vacuum and controlled-atmosphere brazing and DBC belt furnaces** `vacuum-brazing-furnaces` (medium, 0 makers)
              - **L7 High-power load test benches and cooling-water skids for power supply production** `power-supply-test-equipment` (medium, 0 makers)
              - **L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads** `resonant-capacitors-water-cooled` (low, 7 makers)
                - **L8 Capacitor winding and impregnation equipment** `capacitor-winding-machines` (medium, 0 makers)
                - **L8 Capacitor-grade polypropylene film (metallized or foil)** `metallized-polypropylene-film` (medium, 0 makers)
                - **L8 Oxygen-free copper tube and bar for water-cooled leads** `oxygen-free-copper-tube-busbar` (medium, 0 makers)
            - **L6 Large water-cooled stainless vacuum chambers and pumping** `water-cooled-vacuum-chambers` (low, 8 makers)
              - **L7 304L/316L stainless plate and pressure-vessel welding** `stainless-steel-plate-vessel` (medium, 0 makers)
              - **L7 High-capacity vacuum pump trains** `vacuum-pumping-systems-melt` (medium, 0 makers)
          - **L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths** `ceramic-crucibles-and-liquid-metal-bath` (low, 11 makers)
            - **L6 High-purity alumina powder** `high-purity-alumina-powder` (medium, 0 makers)
            - **L6 High-purity tin (Sn) for LMC baths** `tin-high-purity` (medium, 0 makers)
            - **L6 Isostatic presses and high-temperature sintering kilns for ceramics** `cold-isostatic-presses-and-sintering-kilns` (medium, 0 makers)
        - **L5 High-vacuum pumps and gate valves** `high-vacuum-pumps-valves` (medium, 14 makers) (seen above)
        - **L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software** `large-vacuum-chambers-controls` (medium, 7 makers) (seen above)
      - **L4 Ceramic core injection tooling and additive core printers** `core-tooling-am` (medium, 12 makers) (seen above)
      - **L4 Hot isostatic pressing (HIP) presses and services** `hip-services` (medium, 8 makers)
        - **L5 HIP presses (vessel builders)** `hip-presses-equipment` (high, 0 makers)
        - **L5 High-purity argon** `argon-gas` (medium, 0 makers)
        - **L5 Large pressure-vessel forgings and wire winding for HIP vessels** `high-pressure-vessels-forgings` (medium, 0 makers)
        - **L5 Molybdenum or graphite hot zones, argon compressors and controls for HIP** `hip-furnace-heating-elements` (medium, 0 makers)
      - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 7 makers)
        - **L5 Certified NDT inspectors (Level 2/3)** `ndt-certified-inspectors` (medium, 0 makers)
        - **L5 Industrial X-ray tubes and flat-panel detectors** `xray-tubes-detectors` (medium, 0 makers)
      - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 17 makers) (seen above)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
    - **L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263)** `combustor-sheet-alloys` (medium, 9 makers)
      - **L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** `chromium-metal-vacuum-grade` (medium, 5 makers) (seen above)
      - **L4 Nickel, cobalt, chromium, molybdenum and tungsten raw metals** `nickel-cobalt-feed` (medium, 0 makers)
      - **L4 Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip** `sheet-cold-rolling-mills` (medium, 0 makers)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
    - **L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings** `tbc-specialty-coatings` (high, 12 makers)
      - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 6 makers)
        - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (medium, 9 makers)
          - **L5 High-power electron beam guns and high-voltage power supplies** `ebeam-guns-power-supplies` (medium, 0 makers)
          - **L5 High-vacuum pumps (turbomolecular, diffusion, roots)** `high-vacuum-pumps` (medium, 0 makers)
          - **L5 Multi-axis part manipulators, rotation feedthroughs and fixtures** `multi-axis-manipulators-fixtures` (medium, 0 makers)
          - **L5 Specialised EB-PVD coater build and test engineering (ALD, VON ARDENNE)** `eb-pvd-builder-engineering` (medium, 0 makers)
        - **L4 Heavy rare earth separation (yttrium oxide 99.9%+)** `heavy-rare-earth-separation-yttrium` (high, 13 makers) (seen above)
        - **L4 Spray-drying, sintering and plasma densification equipment for YSZ powder** `plasma-spray-powder-agglomeration` (low, 12 makers)
          - **L5 High-temperature sintering furnaces** `debinding-sintering-furnaces` (medium, 0 makers)
          - **L5 Plasma spheroidization reactors** `spheroidization-furnaces` (medium, 0 makers)
          - **L5 RF induction and DC plasma torches and power supplies** `plasma-torch-rf-power-supplies` (medium, 0 makers)
          - **L5 Spray dryer atomizer wheels and nozzles** `spray-dryer-atomizers-nozzles` (medium, 0 makers)
          - **L5 Zirconia/alumina kiln furniture and MoSi2/SiC heating elements** `zirconia-sintering-furniture-heating-elements` (medium, 0 makers)
        - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers) (seen above)
        - **L4 Zircon / zirconium oxychloride and zirconia powder** `zirconia-zircon-feedstock` (medium, 1 makers)
      - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (medium, 9 makers) (seen above)
      - **L4 Platinum for PtAl bond coats** `platinum-group-metal-pt` (medium, 0 makers)
      - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 6 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 17 makers)
      - **L5 Certified superalloy welders and repair engineers** `certified-welder-labor` (medium, 0 makers)
      - **L5 Laser cladding, robotic welding and NDT inspection systems** `laser-cladding-ndt-systems` (medium, 0 makers)
      - **L5 Re-coating (aluminide, MCrAlY, thermal barrier) lines and powders** `coating-lines-tbc-mcraly` (medium, 0 makers)
      - **L5 Superalloy weld/braze filler wire and powders for repair** `superalloy-weld-braze-filler-powders` (medium, 0 makers)
      - **L5 Vacuum furnaces and heat-treat equipment** `vacuum-furnaces-heat-treat` (medium, 0 makers)
    - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers) (seen above)
    - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 17 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 6 makers)
    - **L3 12Cr stainless and titanium bar and billet** `stainless-12cr-bar-billet` (medium, 0 makers)
    - **L3 5-axis machining centres** `five-axis-blisk-machining` (medium, 0 makers)
    - **L3 Forging presses and ring mills** `forging-presses` (medium, 0 makers)
    - **L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** `airfoil-machining` (medium, 23 makers)
      - **L5 Airfoil machine tools: creep-feed grinders, 5-axis blade mills, EDM and laser drilling machines, ECM** `airfoil-machine-tools` (medium, 0 makers)
      - **L5 CBN and diamond superabrasive grinding wheels** `superabrasive-grinding-wheels` (medium, 0 makers)
      - **L5 CNC controls and high-precision spindles** `cnc-controls-spindles` (medium, 0 makers)
      - **L5 EDM electrodes (graphite, copper) and brass wire** `edm-electrodes-graphite-wire` (medium, 0 makers)
      - **L5 Industrial lasers for cooling-hole drilling** `laser-sources-drilling` (medium, 0 makers)
    - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
  - **L2 Engine and package test cells** `engine-test-cells` (medium, 0 makers)
  - **L2 Gas turbine package content: supply chain kitting, piping, light fabrication** `gt-package-kitting` (low, 3 makers)
    - **L3 Carbon and alloy steel pipe, fittings, flanges and valves** `carbon-alloy-steel-pipe-fittings` (medium, 0 makers)
    - **L3 Steel plate, sections and fasteners for light fabrication** `structural-steel-plate` (medium, 0 makers)
    - **L3 Welding, cutting and inspection equipment and certified welders** `welding-cutting-inspection-equipment` (medium, 0 makers)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 14 makers)
    - **L3 Ceramic cores and investment shell systems** `ceramic-cores-shell` (high, 9 makers) (seen above)
    - **L3 Ceramic matrix composites (SiC/SiC) for hot-section parts** `cmc-components` (low, 9 makers) (seen above)
    - **L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings** `mcraly-bond-coats` (medium, 17 makers) (seen above)
    - **L3 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (high, 10 makers) (seen above)
    - **L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings** `sx-ds-eq-castings` (high, 17 makers) (seen above)
    - **L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings** `tbc-specialty-coatings` (high, 12 makers) (seen above)
    - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 21 makers) (seen above)
    - **L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** `yttria-ysz-powder` (high, 6 makers) (seen above)
    - **L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** `airfoil-machining` (medium, 23 makers) (seen above)
    - **L4 EB-PVD thermal barrier coating systems** `eb-pvd-coaters` (medium, 9 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 17 makers) (seen above)
    - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 7 makers) (seen above)
    - **L4 Precision core injection dies and presses** `core-injection-tooling` (low, 3 makers) (seen above)
    - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers) (seen above)
    - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 17 makers) (seen above)
    - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 11 makers)
    - **L3 Babbitt (tin-based white metal) lining alloy** `babbitt-alloy` (medium, 0 makers)
    - **L3 Cobalt and nickel alloy wire and honeycomb foil (Haynes 25, Hastelloy X)** `seal-wire-hastelloy-haynes` (medium, 0 makers)
    - **L3 Large CNC grinding and boring machines for bearing shells** `cnc-bearing-grinding` (medium, 0 makers)
    - **L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** `thermal-spray-equipment` (medium, 14 makers) (seen above)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 8 makers)
    - **L3 Aqueous ammonia and urea reagent systems** `ammonia-urea-reagent` (medium, 0 makers)
    - **L3 Ceramic honeycomb extrusion, drying and calcining lines** `honeycomb-extrusion-lines` (medium, 0 makers)
    - **L3 Filter media (synthetic, glass fibre, PTFE membrane)** `filter-media-gt-inlet` (medium, 0 makers)
    - **L3 Heavy carbon and stainless steel plate** `stainless-carbon-steel-plate` (medium, 0 makers)
    - **L3 SCR and CO oxidation catalyst honeycomb modules (titania-vanadia, precious metal coated)** `scr-catalyst-honeycomb` (medium, 0 makers)
  - **L2 Load gearboxes and high-speed precision reduction gearing** `precision-gearing` (medium, 13 makers)
    - **L3 Carburizing and heat treatment furnaces and service** `heat-treat-carburizing` (medium, 0 makers)
    - **L3 Carburizing-grade alloy steel gear forgings and bars (e.g. 18CrNiMo7-6, 9310, AISI 4320)** `gear-steel-forgings` (medium, 0 makers)
    - **L3 Large CNC gear grinding machines and gear inspection equipment** `gear-grinding-machines` (medium, 0 makers)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 21 makers)
    - **L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** `large-forgings` (high, 16 makers)
      - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
      - **L4 Hot isostatic pressing (HIP) presses and services** `hip-services` (medium, 8 makers) (seen above)
      - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 7 makers) (seen above)
      - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
    - **L3 Seamless rolled rings (superalloy, titanium, steel)** `seamless-rolled-rings` (medium, 13 makers) (seen above)
    - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 21 makers) (seen above)
    - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
    - **L4 Hot-gas-path repair, refurbishment and rotor life extension shops** `hot-gas-path-repair` (medium, 17 makers) (seen above)
    - **L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** `ndt-ct-inspection` (low, 7 makers) (seen above)
    - **L4 Vacuum heat-treatment, solutioning and brazing furnaces** `vacuum-heat-treat-braze` (medium, 17 makers) (seen above)
    - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
  - **L2 Used serviceable CF6 / CFM56 jet engine cores** `used-jet-engine-cores` (medium, 0 makers)
  - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
- **L1 Gas reciprocating engine power plants and gensets** `recip-gas-gensets` (high, 15 makers)
  - **L2 Engine and genset test beds with load banks** `engine-test-beds` (medium, 0 makers)
  - **L2 Large CNC machining centers and crankshaft grinding machines** `engine-machining-centers` (medium, 0 makers)
  - **L2 Large engine crankshaft forgings and block/head castings** `crankshaft-forgings-engine` (medium, 0 makers)
  - **L2 Large-bore turbochargers** `large-bore-turbochargers` (medium, 0 makers)
  - **L2 Medium-voltage switchgear for engine plants** `mv-switchgear` (medium, 0 makers)
- **L1 Heat recovery steam generators (HRSG) and bottoming cycle** `hrsg` (medium, 17 makers)
  - **L2 Automated high-frequency finning and tube welding lines, heavy plate rolling and drum welding equipment** `hrsg-welding-finning-equipment` (medium, 0 makers)
  - **L2 Boiler plate and thick-wall drums/headers** `hrsg-boiler-plate-drums` (medium, 0 makers)
  - **L2 Finned boiler tubes (carbon and alloy steel, P91/P22)** `hrsg-finned-tubes` (medium, 0 makers)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 8 makers) (seen above)
  - **L2 SCR/CO catalyst modules** `scr-catalyst` (medium, 0 makers)
- **L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle)** `gt-heavy-duty` (high, 9 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 10 makers) (seen above)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 11 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 6 makers) (seen above)
  - **L2 Gas turbine package content: supply chain kitting, piping, light fabrication** `gt-package-kitting` (low, 3 makers) (seen above)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 14 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 11 makers) (seen above)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 8 makers) (seen above)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 21 makers) (seen above)
  - **L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** `superalloy-master-alloy` (high, 21 makers) (seen above)
  - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
  - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
- **L1 Small and medium industrial gas turbines and gensets** `gt-industrial-midsize` (high, 14 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 10 makers) (seen above)
  - **L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** `combustion-hardware` (medium, 11 makers) (seen above)
  - **L2 Compressor blades and vanes** `compressor-airfoils` (medium, 6 makers) (seen above)
  - **L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished** `hot-section-airfoils` (high, 14 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 11 makers) (seen above)
  - **L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** `inlet-exhaust-emissions` (medium, 8 makers) (seen above)
  - **L2 Load gearboxes and high-speed precision reduction gearing** `precision-gearing` (medium, 13 makers) (seen above)
  - **L2 Rotor wheels, discs, spacers and shafts (finished)** `rotor-wheels-discs-shafts` (high, 21 makers) (seen above)
  - **L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** `airfoil-machining` (medium, 23 makers) (seen above)
  - **L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** `vacuum-melting-casting-furnaces` (high, 7 makers) (seen above)
  - **L7 PLC, SCADA and multi-zone power/temperature controllers** `plc-scada-industrial-controllers` (medium, 0 makers) (seen above)
- **L1 Steam turbines and steam turbine generators for combined-cycle bottoming** `steam-turbine-bottoming` (medium, 18 makers)
  - **L2 Casings, exhaust frames and structural rings** `casings-frames` (medium, 10 makers) (seen above)
  - **L2 Hydrodynamic bearings and sealing systems** `bearings-seals` (low, 11 makers) (seen above)
  - **L2 Long last-stage blades (12Cr steel and titanium)** `steam-turbine-last-stage-blades` (medium, 0 makers)
  - **L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** `large-forgings` (high, 16 makers) (seen above)
  - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
- **L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines** `turbogenerator` (medium, 17 makers)
  - **L2 Copper conductor (stator bars, field winding)** `copper-bar` (medium, 0 makers)
  - **L2 Excitation systems and voltage regulators** `generator-excitation-systems` (medium, 0 makers)
  - **L2 Mica tape and VPI epoxy resin for stator bars** `mica-epoxy-stator-insulation` (medium, 0 makers)
  - **L2 Non-oriented electrical steel for stator cores** `generator-core-electrical-steel` (medium, 0 makers)
  - **L2 Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits** `rotor-machining-and-spin-test-equipment` (medium, 0 makers)
  - **L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings** `generator-retaining-rings` (medium, 14 makers)
    - **L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** `forging-presses-ring-mills` (medium, 12 makers) (seen above)
    - **L4 Hydraulic cold-expansion mandrels and large vertical lathes for rings** `ring-cold-expansion-equipment` (medium, 0 makers)
    - **L4 Nitrogen-alloyed 18Mn18Cr remelted (ESR) ingot** `18mn18cr-esr-ingot` (medium, 0 makers)
  - **L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** `large-forgings` (high, 16 makers) (seen above)
## Connections to other chains

- **Heavy-duty frame gas turbines (F/H class, simple and combined cycle)** (`gt-heavy-duty`)
  - one is made from the other: Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) in electrical-distribution (`lpt`) [hypothesis, research]. Every turbine-generator island needs a generator step-up transformer; large transformers are another long-lead item on the same plant.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in aero-engines (`rhenium`) [hypothesis, research]. Rhenium for 2nd/3rd generation SX alloys is shared with jet engines.
  - the same makers: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Large disc and rotor forgings come from the same forgemasters that serve jet engines.
  - a shared input: VIM remelt feedstock and master alloy for atomization in aero-engines (`superalloy-master-alloy`) [hypothesis, research]. VIM master alloy and remelt stock is shared with jet engines.
  - the same makers: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Howmet, PCC and Doncasters cast SX blades for both jet engines and frame turbines, so the two markets compete for foundry capacity.
- **Aeroderivative gas turbines (on-site / behind-the-meter power)** (`gt-aeroderivative`)
  - competing uses: Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts in aero-engines (`engine-aftermarket-mro`) [hypothesis, research]. Used CF6/CFM56 engines and shop capacity are being diverted into power conversions (ProEnergy, FTAI Power)
  - shared equipment: Large-engine test cells (GE90-rated, over 100,000 lbf) in aero-engines (`engine-test-cells`) [hypothesis, research]. Aero cores and converted packages require engine test cells
  - one is made from the other: Compressor module (booster and high-pressure compressor) in aero-engines (`mod-compressor`) [hypothesis, research]. The CF6-80C2 compressor family became the LM6000 core.
  - one is made from the other: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. LM6000 is built on the CF6-80C2 core and LM9000 on the GE90 (task brief). Core, turbine design and supply base carry over.
  - competing uses: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Core discs and shafts are the same powder-metal and wrought superalloy forgings used in jet engines
  - competing uses: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Aeroderivative cores compete with commercial jet engines (LEAP, CF6, CFM56) for the same single-crystal blade and coating capacity
- **Gas reciprocating engine power plants and gensets** (`recip-gas-gensets`)
  - a shared input: Medium-voltage switchgear, switchboards, e-houses and power control rooms in electrical-distribution (`mv-switchgear`) [hypothesis, research]. Engine plants need medium-voltage switchgear and e-houses
- **Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines** (`turbogenerator`)
  - a shared input: Copper and aluminum conductor (bar, rod, busbar stock) in electrical-distribution (`copper-bar`) [hypothesis, research]. Copper bar for stator bars and field winding.
  - a shared input: Transformer board, pressboard and insulation paper (cellulose) in electrical-distribution (`insulation-board`) [hypothesis, research]. Insulation material and impregnation skills overlap.
  - competing uses: Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) in electrical-distribution (`lpt`) [hypothesis, research]. Generator step-up transformers pair with each generator, and both compete for copper, electrical steel, insulation and winding labor at overlapping makers (Hitachi, Mitsubishi Electric, Toshiba, Siemens Energy, GE Vernova, BHEL).
  - a shared input: Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) in electrical-distribution (`winding-wire`) [hypothesis, research]. Copper conductors and insulation for windings.
- **Hot-section turbine blades (buckets) and vanes (nozzles), finished** (`hot-section-airfoils`)
  - competing uses: Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) in electrical-distribution (`lpt`) [hypothesis, research]. GSUs are required to connect each gas turbine to the grid; turbine buildout competes with data centers for the same transformer slots. Node id is a weak anchor; no GSU node found in other chains.
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Hollow cooling passages are formed by ceramic cores made in the same captive core plants.
  - one is made from the other: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. CMC is the substitute for metal airfoils in the hottest stages.
  - competing uses: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [verified, research]. Jet engine and power turbine blades and vanes are cast in the same foundries (Howmet, PCC, Doncasters), so data center turbine demand and engine demand draw on the same furnaces and cores.
  - the same product: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. Same castings, same foundries (Howmet, PCC, DPC, CPP, Chromalloy) serve jet engines and power turbines; they compete for scarce casting capacity.
  - the same makers: Low-pressure turbine module in aero-engines (`mod-lpt`) [hypothesis, research]. LM6000/LM9000 aeroderivatives share CF6/GE90 core and LPT designs; Howmet/PCC/Doncasters/Azad make airfoils for both.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Same VIM master alloy and revert stock.
  - a shared input: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. The same rhenium, hafnium, cobalt, tantalum and tungsten feed superalloy for both.
  - competing uses: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [verified, research]. Finished blades and vanes for IGT and aero share casting, coating and machining capacity.
  - the same product: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [verified, research]. Same casting process, same foundries (Howmet, PCC, Doncasters, CPP, Chromalloy) and same furnaces. Jet and IGT blades compete for the same scarce capacity.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. The same vacuum casting and SX furnaces are needed to expand.
- **Combustion hardware: liners, transition pieces, fuel nozzles (DLN)** (`combustion-hardware`)
  - a shared input: Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263) in aero-engines (`combustor-sheet-alloys`) [hypothesis, research]. Same Hastelloy X / Haynes 230 / Nimonic 263 sheet competes for mill capacity with jet engine combustors.
  - the same makers: Fuel pumps, metering units, actuators and engine sensors in aero-engines (`fuel-control-sensors`) [hypothesis, research]. Fuel nozzles and combustion hardware share makers (Woodward, Parker) and the same fuel delivery and control products used on aeroderivative turbines such as the LM6000.
  - shared equipment: Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles in aero-engines (`metal-am-powder-bed-machines`) [hypothesis, research]. Additively made fuel nozzles use the same powder-bed machines and cobalt-chrome/nickel powders.
  - the same product: Combustor module (liner, fuel nozzles, dome) in aero-engines (`mod-combustor`) [hypothesis, research]. Liners and fuel nozzles for jet and power-turbine combustors use similar alloys and makers.
  - the same makers: Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) in aero-engines (`mod-controls-fuel`) [hypothesis, research]. Woodward supplies fuel systems to both jet engines and gas turbines.
  - the same makers: Repair-cell integrators and OEM-approved process licences (Liburdi, Chromalloy, Sulzer) in aero-engines (`repair-cell-integrators`) [hypothesis, research]. Chromalloy, Sulzer and Liburdi repair combustion hardware for both fleets.
- **Rotor wheels, discs, spacers and shafts (finished)** (`rotor-wheels-discs-shafts`)
  - shared equipment: Heavy closed-die, isothermal presses and ring mills in aero-engines (`forging-presses`) [hypothesis, research]. Same heavy presses and ring mills.
  - shared equipment: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. Powder-metal disc route for aeroderivatives uses HIP and extrusion.
  - competing uses: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [verified, research]. Power turbine discs and wheels come from the same forges (ATI, PCC Wyman-Gordon, Aubert & Duval, JSW).
  - the same product: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Land-based gas turbine rotor wheels, discs and shafts are the same class of forgings from the same forgers.
  - the same makers: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Jet-engine disc forgings come from the same houses (PCC Wyman-Gordon, ATI, Howmet, Aubert & Duval, JSW, SIFCO) and compete for the same ingot and press capacity.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Alloy 718/706 VIM/VAR/ESR ingot is the same stock jet engines need.
  - shared equipment: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. VIM/VAR/ESR furnaces (ALD, Consarc, Retech, ULVAC) used for disc ingot.
- **Compressor blades and vanes** (`compressor-airfoils`)
  - the same product: Compressor blades, vanes, blisks and cases (titanium and nickel) in aero-engines (`compressor-airfoils-cases`) [hypothesis, research]. Compressor blades and vanes, same makers.
  - shared equipment: Compressor blades, vanes, blisks and cases (titanium and nickel) in aero-engines (`compressor-airfoils-cases`) [hypothesis, research]. Airfoil finish machining capacity is shared with the jet engine chain.
  - shared equipment: 5-axis and linear-friction/milling and electrochemical machining equipment for blisks in aero-engines (`five-axis-blisk-machining`) [hypothesis, research]. 5-axis machining capacity competes with jet engine blisk machining.
  - shared equipment: Heavy closed-die, isothermal presses and ring mills in aero-engines (`forging-presses`) [hypothesis, research]. Forging presses are shared inputs.
  - the same product: Compressor module (booster and high-pressure compressor) in aero-engines (`mod-compressor`) [hypothesis, research]. LM6000 uses the CF6-80C2 compressor design; same blade/vane and blisk machining base.
- **Casings, exhaust frames and structural rings** (`casings-frames`)
  - shared equipment: Compressor blades, vanes, blisks and cases (titanium and nickel) in aero-engines (`compressor-airfoils-cases`) [verified, research]. Rolled rings and casings use the same ring mills.
  - shared equipment: Very large vertical lathes, boring mills and heat-treat furnaces in aero-engines (`heavy-machining-boring-mills`) [hypothesis, research]. Casings need very large vertical lathes and boring mills.
  - competing uses: Very large steel ingots, castings and forgings (100+ tonne pieces) in aero-engines (`large-steel-castings-forgings-heavy`) [hypothesis, research]. Very large steel castings and forgings (Japan Steel Works, Kobe Steel, China First Heavy, China National Erzhong) are the same scarce heavy-foundry pool.
- **Hydrodynamic bearings and sealing systems** (`bearings-seals`)
  - competing uses: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [hypothesis, research]. Magnetic bearings are an alternative to hydrodynamic bearings only in small high-speed machines. Not a substitute for large turbines.
  - the same makers: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Waukesha Bearings (Dover) and SKF appear in both active-magnetic-bearing and turbine bearing contexts.
  - the same makers: Main shaft bearings (aerospace bearing steels, ceramic rolling elements) in aero-engines (`main-shaft-bearings`) [hypothesis, research]. Bearing makers serve both markets, though power turbines mostly use hydrodynamic bearings.
- **Load gearboxes and high-speed precision reduction gearing** (`precision-gearing`)
  - a shared input: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. Aero engine gearboxes and turbine gear sets draw on the same carburizing-grade forged gear steel and precision grinding capacity; weak link, hypothesis.
- **Inlet filtration, exhaust systems, silencers and SCR/CO emissions control** (`inlet-exhaust-emissions`)
  - the same makers: Acoustic silencers and inlet/exhaust ducting for engine test cells in aero-engines (`acoustic-silencers-test-cell`) [hypothesis, research]. Same product family (silencers and ducting) and overlapping fabricators such as Donaldson, Camfil.
  - a shared input: Heavy carbon and stainless steel plate in aero-engines (`stainless-carbon-steel-plate`) [hypothesis, research]. Heavy carbon and stainless plate is the main fabrication input.
- **Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings** (`sx-ds-eq-castings`)
  - competing uses: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Aeroderivative and heavy-duty turbine blade orders compete with jet engine blades for the same casting and core lines at Howmet, PCC and CPP.
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Same ceramic cores and shell systems.
  - competing uses: Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts in aero-engines (`engine-aftermarket-mro`) [hypothesis, research]. Spare and repair blades draw on the same casting capacity as new engines and power turbines.
  - shared equipment: Low-pressure turbine module in aero-engines (`mod-lpt`) [hypothesis, research]. Vacuum investment-casting furnaces and core tooling are shared across aero LPT and industrial castings.
  - competing uses: Rhenium (metal pellets, ammonium perrhenate) in aero-engines (`rhenium`) [hypothesis, research]. Jet-engine SX blades draw on the same small rhenium supply.
  - competing uses: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Data center gas turbine demand (GE Vernova LM6000/LM9000 and heavy frames) and jet engine ramp compete for the same aerospace-approved melt capacity, cast shops and trace-controlled stock.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Same master alloy and remelt stock.
  - one is made from the other: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Single-crystal and DS castings for turbines use the same alloys.
  - competing uses: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Same single-crystal and directionally solidified nickel castings from the same foundries (Howmet, PCC, Doncasters). Jet and data-center turbine orders draw on the same furnaces and cores. Howmet's sold-out 2031 industrial capacity is a CEO statement relayed by trade press.
  - the same product: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [verified, research]. Same single-crystal/DS superalloy investment castings made in the same foundries for aero engines and land-based gas turbines; aero and data-center turbines compete for the same furnaces and cores.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same VIM/DS/SX furnace makers.
- **Superalloy master alloy / VIM remelt ingot (cast and wrought grades)** (`superalloy-master-alloy`)
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Weak link: vacuum induction melting equipment is also used for rare earth alloy strip casting.
  - competing uses: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, research]. Bearing steel is melted VIM-VAR on furnaces also used for superalloy (Carpenter, ATI, Aubert & Duval).
  - a shared input: Hafnium in aero-engines (`hafnium`) [hypothesis, research]. Hafnium input is shared.
  - one is made from the other: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Powder disc alloy is atomized from clean VIM melts using the same furnace time.
  - a shared input: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Powder is atomized from the same VIM-melted superalloy master-alloy/remelt stock that land-based turbines use for cast and wrought parts, so both draw on nickel, cobalt, tantalum and tungsten supply.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in aero-engines (`rhenium`) [hypothesis, research]. Rhenium for single-crystal alloys comes from the same scarce supply.
  - competing uses: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Jet engine disc forgings consume the same wrought VIM/VAR ingot capacity.
  - a shared input: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Same VIM remelt ingot supply feeds disks and power turbine parts.
  - the same product: VIM remelt feedstock and master alloy for atomization in aero-engines (`superalloy-master-alloy`) [hypothesis, research]. Superalloy master alloy / VIM remelt ingot node in the gas-turbine chain; same product for power turbine castings (competing use of VIM capacity).
  - the same product: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [verified, research]. The same VIM remelt ingot feeds jet engine and industrial gas turbine blade castings; one set of vacuum furnaces serves both.
  - a shared input: Superalloy revert and scrap (returned foundry scrap, machining turnings) in aero-engines (`superalloy-scrap-revert`) [hypothesis, research]. Revert scrap is recycled into melts in both chains.
  - one is made from the other: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. These elements are melted into master alloy by the same melters (ATI, PCC, Carpenter, Haynes).
  - a shared input: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [verified, research]. Both use VIM nickel superalloy remelt stock from Cannon-Muskegon, ATI, Doncasters, Carpenter, PTC.
  - competing uses: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Titanium and superalloy remelt both draw on scarce vacuum arc remelt and forging capacity at ATI, PCC and Carpenter.
  - competing uses: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Superalloy ingot makers (ATI, PCC, Carpenter, Haynes) compete with titanium melters for VIM/VAR/ESR furnace deliveries and for the vendors' engineering time.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same furnace builders with full order books.
  - a shared input: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. VIM remelt feedstock for atomisation competes for the same furnaces.
- **Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors)** (`large-forgings`)
  - competing uses: Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts in aero-engines (`engine-aftermarket-mro`) [hypothesis, research]. Replacement life-limited disks compete with new-engine and power-turbine rotor forgings for the same forge and ring-mill capacity.
  - shared equipment: Heavy extrusion and forging presses in aero-engines (`forging-presses-ring-mills`) [hypothesis, research]. Same heavy presses and manipulators.
  - shared equipment: Induction and resistance heating systems for billets and dies in aero-engines (`induction-heating-furnaces-forging`) [hypothesis, research]. Land-based turbine disks and rotors and aero-engine disks are forged on the same presses fed by the same induction billet heaters.
  - the same makers: Very large steel ingots, castings and forgings (100+ tonne pieces) in aero-engines (`large-steel-castings-forgings-heavy`) [hypothesis, research]. Very large steel ingots and forgings use the same heavy presses.
  - competing uses: Low-pressure turbine module in aero-engines (`mod-lpt`) [hypothesis, research]. Land-based turbine disks and rotor forgings compete for superalloy melt and forge capacity.
  - the same makers: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Land-based gas turbine rotor wheels and discs come from the same forging houses (PCC Wyman-Gordon, ATI, Aubert & Duval) that consume disk powder and VIM ingot.
  - competing uses: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Disk and rotor forgings compete for the same melt, press and ring-mill capacity.
  - the same makers: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Same forgemasters (ATI, PCC Wyman-Gordon, Aubert & Duval, JSW, Howmet) serve jet-engine discs and compete for the same ingot and press time.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Alloy 718/706 VIM/ESR/VAR ingots.
  - competing uses: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Titanium and nickel forgings share the same forgers (ATI, PCC, Howmet) and presses. ATI's and Howmet's 10-Ks confirm sponge and sole-source dependence.
  - the same makers: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Same forging houses (ATI, PCC Wyman-Gordon, Aubert & Duval, Saarschmiede) press titanium engine disks and nickel/steel power-turbine rotors on the same heavy presses.
  - competing uses: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. Aero titanium and nickel forgings and gas-turbine large forgings draw on the same forging shops, so aero demand and AI-driven power turbine demand compete for forging and melt slots.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ATI and PCC supply ingot and forgings to both aero and power-turbine rotors.
- **Seamless rolled rings (superalloy, titanium, steel)** (`seamless-rolled-rings`)
  - the same makers: Compressor blades, vanes, blisks and cases (titanium and nickel) in aero-engines (`compressor-airfoils-cases`) [hypothesis, research]. Titanium and nickel compressor cases and rings are made by the same ring rollers.
  - the same makers: Heavy closed-die, isothermal presses and ring mills in aero-engines (`forging-presses`) [hypothesis, research]. Howmet rolled rings and ATI Ladish forged products, plus Park-Ohio (Ajax/Erie Press), appear in the gas-turbine chain; aeroderivative and industrial turbines compete with jet engines for the same press and ring-mill time (node id unverified, check index).
  - shared equipment: Heavy extrusion and forging presses in aero-engines (`forging-presses-ring-mills`) [hypothesis, research]. Same heavy presses and ring mills.
  - a shared input: Fan module (fan blades, fan case, fan frame) in aero-engines (`mod-fan`) [hypothesis, research]. Fan disks and cases draw on titanium and superalloy forging and ring-rolling capacity also used for power turbine rings.
  - shared equipment: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [verified, research]. Same ring mills (Howmet, Carlton).
  - the same makers: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Howmet and others roll rings for both jet engine cases and turbine uses.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Rings are rolled from VIM/VAR/ESR superalloy billet, the same scarce feedstock.
  - a shared input: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Titanium billet for titanium rings.
- **Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263)** (`combustor-sheet-alloys`)
  - the same product: Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263) in aero-engines (`combustor-sheet-alloys`) [verified, research]. Same Hastelloy X/Haynes 230/Nimonic 263 sheet used in jet-engine combustors; aero and industrial turbines compete for the same mill capacity.
  - a shared input: Combustor module (liner, fuel nozzles, dome) in aero-engines (`mod-combustor`) [hypothesis, research]. Hastelloy X, Haynes 230 and similar sheet feed both combustor types.
  - a shared input: Nickel, cobalt, rhenium primary metals in aero-engines (`nickel-cobalt-feed`) [hypothesis, research]. Nickel, cobalt, chromium, molybdenum feed.
- **Rhenium (metal pellets, ammonium perrhenate)** (`rhenium`)
  - a shared input: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. Rhenium alloying for SX blades is shared.
  - a shared input: Molybdenite concentrate from copper-moly mines in aero-engines (`molybdenite-concentrate`) [hypothesis, research]. Feedstock for rhenium recovery.
  - the same product: Rhenium (metal pellets, ammonium perrhenate) in aero-engines (`rhenium`) [verified, research]. Same rhenium pellets feed jet engine single-crystal blades, competing for fixed by-product supply.
  - shared equipment: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [hypothesis, research]. Hydrogen reduction furnaces and ion exchange plants.
  - the same product: Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) in aero-engines (`rhenium-moly-roaster-recovery`) [hypothesis, research]. Same rhenium feeds single-crystal blades in GE Vernova and other land-based turbines for data centers.
  - a shared input: Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) in aero-engines (`rhenium-moly-roaster-recovery`) [hypothesis, research]. Roaster off-gas recovery is the only primary source.
  - shared equipment: Ion-exchange resins and scrubbing equipment for rhenium capture in aero-engines (`rhenium-recovery-ion-exchange-resin`) [hypothesis, research]. Ion exchange resin and scrubbers capture rhenium.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Rhenium goes into second and third generation single-crystal alloys for both jet and power turbine blades.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Same rhenium for single-crystal blades in jet and power turbines, competing for a few tens of tonnes a year. Price rises come from secondary sources.
  - a shared input: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Rhenium for 2nd/3rd-gen SX alloys is the same scarce by-product metal used in gas turbine blades.
- **Hafnium** (`hafnium`)
  - competing uses: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Hafnium high-k precursors and sputter targets for chip fabs buy the same hafnium metal.
  - competing uses: High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal in ai-chips (`ruthenium-molybdenum-refined-metal`) [hypothesis, research]. Lists high-purity hafnium metal as a chip-fab input drawing on the same supply.
  - the same product: Hafnium in aero-engines (`hafnium`) [verified, research]. Same metal feeds jet-engine single-crystal blade alloys and gas-turbine DS/EQ alloys; competes for the same 70-75 t/yr.
  - the same product: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) in aero-engines (`hafnium-zirconium-separation`) [verified, research]. Land-based and aeroderivative gas turbine blade alloys use the same hafnium supply; GE Vernova flags hafnium as concentrated-supply input.
  - a shared input: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) in aero-engines (`hafnium-zirconium-separation`) [calculated, research]. Zr/Hf separation at nuclear zirconium refiners is the sole source of hafnium.
  - a shared input: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [verified, research]. Hafnium and rhenium feed single-crystal blades in both jet engines and GE Vernova aeroderivative/heavy-duty turbines (GE Vernova 10-K names hafnium as single-source-risk material).
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Hafnium is an alloying element in DS/SX castings; ATI also makes hafnium.
  - competing uses: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [verified, research]. Hafnium for blade alloys competes with nuclear control rods and chip precursors; GE Vernova 10-K names hafnium as a few-source input.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [verified, research]. Same hafnium. GE Vernova's 10-K names cobalt and hafnium as single or few-supplier inputs.
  - a shared input: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Hafnium alloying addition.
- **Cobalt (superalloy grade)** (`cobalt`)
  - the same product: Cobalt (metal) in cooling (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - the same product: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - a shared input: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Cobalt and other alloying elements for disk alloys also feed turbine superalloys.
  - a shared input: VIM remelt feedstock and master alloy for atomization in aero-engines (`superalloy-master-alloy`) [hypothesis, research]. Cobalt feeds both.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Superalloy-grade cobalt, tantalum and tungsten are shared elements between both chains.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Same superalloy-grade cobalt.
  - competing uses: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. Superalloy cobalt for turbine blades and combustor alloys competes with SmCo for non-Chinese alloy-grade metal.
  - competing uses: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. Turbine superalloy cobalt competes with SmCo for non-Chinese alloy-grade metal.
  - the same makers: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. Gas-turbines chain lists CMOC, Vale Base Metals, Sherritt and Jinchuan as cobalt makers. Exact node id not verified.
  - competing uses: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. Cobalt for SmCo (about 30% of alloy by mass) competes with superalloy cobalt for turbine parts for the same limited non-Chinese cobalt supply.
- **Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot** (`yttria-ysz-powder`)
  - the same makers: Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces in cooling (`ree-metallization-reduction`) [hypothesis, research]. USAR (LCM) and others produce yttrium metal and Dy/Tb metal.
  - the same makers: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Some cores use yttria-based or alumina refractories for reactive alloys; not confirmed for SX jet blades, shown only as a possible overlap.
  - a shared input: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. Rare-earth oxides (yttrium, ytterbium) are used in barrier coatings for CMC and in YSZ thermal barrier coatings on metal blades.
  - one is made from the other: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. YSZ powder made from this oxide
  - competing uses: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Jet and power-turbine thermal barrier coatings compete for China-dependent yttrium oxide. SEC filings confirm China's yttrium and ytterbium controls and that MKS is affected. Coating-shop stoppages come from Reuters via the research and are unverified.
  - a shared input: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [verified, research]. Same yttria zirconia.
  - a shared input: Ytterbium oxide and rare-earth disilicate EBC powders in aero-engines (`ytterbium-oxide`) [hypothesis, research]. Gas turbine TBC and CMC hot sections draw on the same Chinese-dependent heavy rare earth and spray-powder supply
  - the same product: YSZ ingots and powder in aero-engines (`yttria-ysz-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (yttria-ysz-powder).
- **MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings** (`mcraly-bond-coats`)
  - shared equipment: EB-PVD and thermal spray coating equipment in aero-engines (`coating-equipment-aero`) [hypothesis, research]. Same coating equipment (plasma spray guns, CVD/pack furnaces)
  - a shared input: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium content of MCrAlY and yttria for TBC compete for the same yttrium supply
  - the same product: MCrAlY bond coat powders and platinum-aluminide coatings in aero-engines (`mcraly-bond-coats`) [hypothesis, same_id]. Both chains have a node with the same node id (mcraly-bond-coats).
  - the same product: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Same MCrAlY and aluminide bond coats.
  - a shared input: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [verified, research]. Same powders and aluminide process.
  - a shared input: Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys) in aero-engines (`thermal-spray-powders`) [hypothesis, research]. MCrAlY powders are thermal spray powders from the same atomisers
- **Ceramic cores and investment shell systems** (`ceramic-cores-shell`)
  - the same product: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Same cores and shells for jet and power blades. Most are made inside the casters. Morgan's Certech is a merchant supplier, per a company-site snippet.
  - a shared input: Colloidal silica and ethyl silicate shell binders in aero-engines (`colloidal-silica-binders`) [hypothesis, research]. Land-based gas-turbine blade casting uses the same shell binders; node id unverified, check index.
  - a shared input: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. Ceramic cores and shells for blades are shared.
  - a shared input: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Ceramic cores and shells, largely captive to casters, plus Morgan/Certech and CoorsTek.
- **Ceramic matrix composites (SiC/SiC) for hot-section parts** (`cmc-components`)
  - the same product: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. Same SiC/SiC technology and the same fibre base. Jet engines (LEAP, GE9X) are where it was proven at scale. GE's 10-K confirms CMC investment, but no source read here proves the fibre or parts plants.
  - the same makers: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. GE Aerospace and Safran develop both composite fan parts and ceramic-matrix-composite hot-section parts, and compete for the same composites engineering base and OEM qualification staff. GE Vernova's aeroderivatives (LM6000 from CF6-80, LM9000 from GE90) run on the same engine families but use no composite fan.
  - the same product: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [verified, research]. The gas-turbines chain already lists CMC components, with CVD Equipment (CVV) as a CVI furnace maker ('GT link unverified'). This filing text now verifies the jet-engine CMC link: CVV sells production CVI systems for gas turbine jet engine CMCs. The same CMC technology goes into aeroderivative and heavy-duty turbine hot sections.
  - shared equipment: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [verified, research]. CVD Equipment's FY2025 10-K says it sells production CVI systems for gas-turbine jet-engine CMCs. At least five were ordered by one unnamed aerospace customer in 2022 to 2024.
  - the same product: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. Same SiC/SiC CMC family; fibre also feeds power-turbine CMC (LM9000 and GE Vernova hot-section parts) so aero and data-center turbines draw on one fibre base.
  - a shared input: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. SiC fibre and BN interface are the key scarce input.
  - one is made from the other: Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre in aero-engines (`sic-fibre-precursor-polycarbosilane`) [hypothesis, research]. Same SiC/SiC CMC fibre supplies power gas turbine hot parts.
  - the same product: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. EBC is the essential protective coating for the CMC parts in the gas-turbines chain; same CVI/CVD furnace makers such as CVD Equipment.
  - a shared input: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Environmental barrier coatings protect CMCs.
- **Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces** (`vacuum-melting-casting-furnaces`)
  - competing uses: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Gas-turbine blade casting furnaces draw on the same ALD, Retech, Consarc capacity.
  - shared equipment: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. SX casting furnaces consume the shells and cores, so casting furnace lead times and core supply set blade output together.
  - shared equipment: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. DS/SX casting furnaces by ALD, Retech, Consarc, Centorr serve both.
  - shared equipment: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. SX casting furnaces are the same equipment for aero and power blades.
  - shared equipment: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Titanium VAR and cold-hearth furnaces come from the same few builders (Consarc, Retech, ALD, INTECO).
  - shared equipment: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Same superalloy melt and casting furnaces need these pump trains.
  - the same product: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [verified, research]. Same VIM/VAR/ESR and SX casting furnaces and same builders (ALD, Retech, Consarc, Centorr, INTECO); engines and power turbines draw on the same few furnace vendors.
  - the same product: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. Same VIM, VAR and ESR furnaces and builders (ALD, Consarc, Retech, INTECO) serve superalloy melters for turbine disks and blades.
  - shared equipment: Chinese strip caster and vacuum sintering furnace builders in rare-earth-magnets (`chinese-vim-sc-builders`) [hypothesis, research]. Vacuum induction melting furnaces compete for the same vacuum furnace builders' capacity.
  - the same makers: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Vacuum induction melting furnaces from ALD and Consarc serve turbine castings and magnet alloy.
  - the same makers: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. ALD and Consarc vacuum induction furnaces serve turbine castings and magnet alloy.
  - competing uses: Chinese strip caster, HD furnace and field press builders (unnamed) in rare-earth-magnets (`ndfeb-equipment-chinese-builders`) [hypothesis, research]. Same VIM furnace builders serve turbine castings.
  - competing uses: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Turbine blade casting furnaces draw on the same builders' capacity; gas-turbine notes cite strong ALD and Retech orders.
  - the same makers: Qualified rare-earth strip-casting furnace builders (delivery slots) in rare-earth-magnets (`strip-caster-furnace-builders-capacity`) [hypothesis, research]. Same vacuum melting furnace builders serve turbine blade casting.
- **Vacuum heat-treatment, solutioning and brazing furnaces** (`vacuum-heat-treat-braze`)
  - competing uses: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, research]. Gas turbine vacuum heat-treat and braze furnaces draw on the same builders' order books (SECO/WARWICK, Ipsen, ALD, TAV).
  - the same makers: EB-PVD and thermal spray coating equipment in aero-engines (`coating-equipment-aero`) [hypothesis, research]. Vacuum furnace builders (ALD, ULVAC, SECO/WARWICK) overlap with coater builders.
  - the same makers: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. Vacuum furnace builders (SECO/WARWICK, Ipsen, PVA TePla) could build CVI-type furnaces. No CMC order from them was verified.
  - a shared input: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite hot zones and felt insulation are consumed by both furnace types.
  - the same product: Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection in aero-engines (`repair-equipment`) [hypothesis, research]. Brazing furnaces for repair are the same equipment class.
  - a shared input: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same vacuum pump suppliers.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ALD, SECO/WARWICK (Retech), PVA TePla and Consarc also build melting and SX casting furnaces; same engineering teams and hot-zone suppliers.
- **EB-PVD thermal barrier coating systems** (`eb-pvd-coaters`)
  - shared equipment: PVD sputtering and ALD/CVD tools in ai-chips (`pvd-sputter-systems`) [hypothesis, research]. Both are vacuum PVD equipment sharing electron guns, pumps and vacuum parts (ULVAC overlap); different applications.
  - the same product: EB-PVD and thermal spray coating equipment in aero-engines (`coating-equipment-aero`) [hypothesis, research]. Same EB-PVD coaters (ALD, VON ARDENNE).
  - competing uses: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Aero blade coating uses the same coaters and YSZ ingot supply.
  - shared equipment: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. EB-PVD coaters used for GE90/GE9X blades come from the same few equipment makers (ALD/AMG, VON ARDENNE).
  - the same makers: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, research]. ALD also builds vacuum and electron-beam furnaces.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ALD also builds EB-PVD coating systems for engine and turbine blades.
- **Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS)** (`thermal-spray-equipment`)
  - shared equipment: Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube in cooling (`zinc-arc-spray`) [hypothesis, research]. Same family of thermal spray equipment (arc wire guns), lower-end variant.
  - the same product: EB-PVD and thermal spray coating equipment in aero-engines (`coating-equipment-aero`) [hypothesis, research]. Same plasma and HVOF spray systems.
  - shared equipment: High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) in aero-engines (`mod-hpt`) [hypothesis, research]. Aero-engine HPT blades and vanes are coated on the same APS/LPPS/EB-PVD lines and by the same shops (Chromalloy, Curtiss-Wright, Howmet, Praxair).
  - shared equipment: Spray-drying and plasma densification equipment for YSZ and EBC powder in aero-engines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. Thermal spray coating shared with power turbines; same coating shops and powder makers serve both. Loose link, not verified.
  - shared equipment: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Plasma and HVOF spray systems for EBC and TBC.
- **Ceramic core injection tooling and additive core printers** (`core-tooling-am`)
  - shared equipment: Hot presses, sintering furnaces and precision grinding/lapping machines in ai-chips (`ceramic-sintering-grinding-equipment`) [hypothesis, research]. Ceramic sintering furnaces and grinding equipment overlap.
  - shared equipment: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Core injection dies and ceramic 3D printers are the same equipment.
  - the same product: Ceramic stereolithography and additive core printers in aero-engines (`core-am-printers`) [hypothesis, research]. Same ceramic stereolithography printers and makers (Lithoz, 3DCeram Sinto, Prodways, Tethon).
  - the same product: Precision ceramic core injection dies, presses and firing/leach equipment in aero-engines (`core-injection-tooling`) [hypothesis, research]. Same core injection dies and presses used for aero blades; shares die shops and 5-axis machines.
  - a shared input: Photocurable ceramic slurry (silica/alumina/zircon in resin) in aero-engines (`photocurable-ceramic-slurry`) [hypothesis, research]. Printed cores need photocurable ceramic slurry.
- **Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling** (`airfoil-machining`)
  - the same product: Compressor blades, vanes, blisks and cases (titanium and nickel) in aero-engines (`compressor-airfoils-cases`) [hypothesis, research]. Jet-engine compressor airfoils need the same milling/ECM finishing.
  - competing uses: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Jet-engine single-crystal blades compete for the same EDM and laser drilling cells and operators at Howmet and PCC.
  - shared equipment: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Cooling-hole drilling and creep-feed grinding capacity is the same for aero and power airfoils (inference).
  - shared equipment: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in aero-engines (`tool-steel-edm-5axis-machines`) [hypothesis, research]. Same classes of 5-axis mills, wire/sinker EDM and grinders; the same builders (Makino, Sodick, GF, Mitsubishi Electric) serve both chains and compete for the same capacity.
- **NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection** (`ndt-ct-inspection`)
  - a shared input: Wafer and mask inspection and metrology for yield in ai-chips (`wafer-inspection-metrology`) [hypothesis, research]. Both rely on X-ray/electron imaging detectors and high-resolution CT-style imaging components; the link is generic and not verified.
  - the same product: CT and optical inspection of cores and castings in aero-engines (`ct-inspection-cores`) [hypothesis, research]. CT inspection of cores and castings is the same technique and equipment.
  - a shared input: X-ray tubes and flat-panel detectors for industrial CT in aero-engines (`industrial-ct-xray-sources`) [hypothesis, research]. X-ray tubes and flat-panel detectors feed CT systems.
  - shared equipment: Industrial X-ray and CT inspection systems for powder, cans and billet in aero-engines (`powder-ct-xray-inspection`) [hypothesis, research]. Same family of X-ray and CT systems used for powder, cans and billet.
  - a shared input: Industrial X-ray tubes and flat-panel detectors in aero-engines (`xray-tubes-detectors`) [hypothesis, research]. Same tubes and detectors.
- **Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines** (`forging-presses-ring-mills`)
  - the same makers: Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel in electrical-distribution (`goes-cold-rolling-mills`) [hypothesis, research]. SMS group (private) also builds heavy forging presses and ring mills, so it sells into both chains.
  - the same makers: Horizontal extrusion presses (10-30 MN class, multi-strand) in cooling (`mpe-extrusion-presses`) [hypothesis, research]. Heavy forging and extrusion presses compete for the same builders' fabrication and machining capacity.
  - competing uses: 3D weaving looms, resin transfer presses and autoclaves in aero-engines (`composite-tooling-looms`) [hypothesis, research]. Heavy presses are a separate class from RTM presses, but Schuler (Andritz) appears in the gas-turbine chain and also makes composite presses; weak link only.
  - the same product: Heavy closed-die, isothermal presses and ring mills in aero-engines (`forging-presses`) [verified, research]. Same presses.
  - the same product: Heavy extrusion and forging presses in aero-engines (`forging-presses-ring-mills`) [hypothesis, same_id]. Both chains have a node with the same node id (forging-presses-ring-mills).
  - shared equipment: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. Gas turbine disk forging uses the same press class and tooling.
  - shared equipment: Compressor module (booster and high-pressure compressor) in aero-engines (`mod-compressor`) [hypothesis, research]. Jet-engine discs, rings and compressor parts use the same presses and ring mills; the same forgemasters serve both and compete for press time.
  - competing uses: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Isothermal and heavy closed-die forging presses and ring mills used for powder disks are the same scarce equipment base that aeroderivative and heavy-duty turbine wheels and shafts need.
  - shared equipment: Heavy forged/cast press frames, cylinders and large hydraulics in aero-engines (`press-fabrication-heavy-castings`) [hypothesis, research]. Heavy forging presses for power-turbine disks and rotors need the same frames, cylinders and builders (Siempelkamp, Schuler, Lasco, JSW).
  - shared equipment: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. Same heavy press and ring mill vendors and capacity.
  - shared equipment: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. Heavy presses and ring mills are capacity that titanium aero parts and gas turbine wheels compete for.
  - shared equipment: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. Titanium billet from sponge is forged and ring-rolled on the same heavy presses and ring mills used for power turbine rotor forgings.
- **Hot isostatic pressing (HIP) presses and services** (`hip-services`)
  - shared equipment: Vacuum melting, HIP, rolling and bonding equipment for targets in ai-chips (`target-vacuum-melting-hip-bonding`) [hypothesis, research]. HIP vessels also used for sputtering target consolidation.
  - a shared input: Large pressure-vessel forgings and wire winding for HIP vessels in aero-engines (`high-pressure-vessels-forgings`) [hypothesis, research]. Large pressure-vessel forgings and wire winding are inputs to HIP vessels.
  - shared equipment: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. Same HIP vessels and vendors (Quintus, Kobe) serve gas-turbine casting densification and powder consolidation.
  - a shared input: Molybdenum or graphite hot zones, argon compressors and controls for HIP in aero-engines (`hip-furnace-heating-elements`) [hypothesis, research]. Molybdenum or graphite hot zones and argon compressors for HIP.
  - the same makers: Hot isostatic presses and gas-pressure sintering furnaces for ceramics in aero-engines (`hip-gps-ceramic-sintering`) [hypothesis, research]. Quintus and Kobe Steel build the HIP vessels used by HIP service shops for turbine castings and powder parts.
  - the same product: HIP toll processing services (Bodycote, Wallwork, Kittyhawk, ITS, OWL) in aero-engines (`hip-services`) [hypothesis, research]. Same toll HIP service (Bodycote, Wallwork, Kittyhawk) serves jet-engine castings and IGT castings from the same vessels.
  - shared equipment: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Hot isostatic pressing consolidates powder-metal disk preforms.
  - shared equipment: Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings in aero-engines (`rotating-disks-llp`) [hypothesis, research]. HIP is used to consolidate powder-metal disk preforms.
- **Hot-gas-path repair, refurbishment and rotor life extension shops** (`hot-gas-path-repair`)
  - the same makers: Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts in aero-engines (`engine-aftermarket-mro`) [hypothesis, research]. Chromalloy and OEM shops repair hot parts for jet and power turbines with the same coating and brazing processes.
- **Tungsten (APT, tungsten metal powder) for superalloy melting** (`tungsten`)
  - a shared input: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Chip fabs use tungsten (WF6, targets) for contacts; the turbine chain also draws on tungsten supply. Inferred from product knowledge.
  - competing uses: High-purity tungsten metal powder for WF6 in ai-chips (`high-purity-tungsten-metal`) [hypothesis, research]. Chip makers buy very pure tungsten powder for WF6 gas and compete with superalloy melters for non-Chinese APT and powder.
  - competing uses: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. Elmet, a maker of jet-engine isothermal dies, is also the main US powder expander, so defense and aero demand compete for the same non-Chinese tungsten.
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Mo/W powder and sintering capacity in the jet-engine chain draws on the same APT, powder makers and China dependence.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Same tungsten.
  - the same product: Tungsten (APT, metal powder) in aero-engines (`tungsten`) [hypothesis, same_id]. Both chains have a node with the same node id (tungsten).
- **Tantalum metal (superalloy grade)** (`tantalum`)
  - competing uses: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Semiconductor sputter targets and barrier layers consume high-purity tantalum from the same refiners (Materion Konasol acquisition, JX).
  - competing uses: High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal in ai-chips (`ruthenium-molybdenum-refined-metal`) [hypothesis, research]. High-purity tantalum metal is also listed there for chip use.
  - a shared input: Cobalt, tantalum, tungsten and Class 1 nickel (superalloy grade) in aero-engines (`cobalt-superalloy`) [hypothesis, research]. Co/Ta/W superalloy-grade feed group.
  - a shared input: Powder-metal superalloy (gas-atomized nickel powder for disks) in aero-engines (`pm-superalloy-powder`) [hypothesis, research]. Tantalum and tungsten go into disk and blade superalloys in both aero and land turbines.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Same tantalum.
  - a shared input: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [verified, research]. Tantalum is one of the superalloy elements listed there.
  - the same product: Tantalum metal (superalloy grade) in aero-engines (`tantalum`) [verified, research]. Same superalloy-grade tantalum feeds jet-engine SX blade alloys, competing for the same refiners.
  - the same product: Tantalum (crucibles, sheet) in rare-earth-magnets (`tantalum`) [hypothesis, research]. Same metal and processors, but superalloy grade rather than sheet; tantalum is already mapped as constrained there.
- **High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal** (`chromium-metal-vacuum-grade`)
  - the same product: Vacuum-grade aluminothermic or electrolytic chromium metal in electrical-distribution (`chromium-metal-vacuum-grade`) [hypothesis, same_id]. Both chains have a node with the same node id (chromium-metal-vacuum-grade).
  - the same product: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr in electrical-distribution (`cr-powder`) [hypothesis, research]. Same family of vacuum-grade chromium metal (aluminothermic or electrolytic), also used for superalloy melting. They share producers and compete for the same low-gas Cr.
  - competing uses: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. CuCr contacts compete for the same chromium metal supply.
  - a shared input: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. Low-gas chromium metal feeds CuCr as well as superalloys; same scarce Chinese/Russian supply base.
  - the same product: Vacuum-grade chromium metal in aero-engines (`chromium-metal-vacuum-grade`) [hypothesis, research]. The jet-engine chain maps the same product.
  - competing uses: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Aerospace superalloys draw on the same limited Western supply of chromium metal.
  - the same product: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. Same vacuum-grade chromium.
- **Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings** (`generator-retaining-rings`)
  - competing uses: Very large steel ingots, castings and forgings (100+ tonne pieces) in aero-engines (`large-steel-castings-forgings-heavy`) [hypothesis, research]. Large forgemasters (Saarschmiede, JSW, Aubert & Duval) also serve aerospace; check exact node id in index file.
- **Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings** (`tbc-specialty-coatings`)
  - a shared input: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. CMC parts need an environmental barrier coating, a ceramic coating related to thermal barrier coating, and use the same coating houses and plasma-spray equipment.
  - a shared input: Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts in aero-engines (`engine-aftermarket-mro`) [hypothesis, research]. Re-coating at overhaul uses the same thermal barrier and bond coat materials and applicators as power turbines.
  - a shared input: Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) in aero-engines (`sx-turbine-blades-aero`) [hypothesis, research]. Same bond and thermal barrier coatings and coating service shops (Praxair Surface/Linde AMT, Oerlikon Metco, Chromalloy, Sulzer).
  - the same product: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [verified, research]. Same coatings for aeroderivative and heavy-duty gas turbine hot sections; jet engines and power turbines draw on the same coaters and powder.
- **Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software** (`large-vacuum-chambers-controls`)
  - the same product: Large water-cooled vacuum chambers, high-power induction power supplies and furnace controls in aero-engines (`large-vacuum-chambers-controls`) [hypothesis, same_id]. Both chains have a node with the same node id (large-vacuum-chambers-controls).
- **Isostatic graphite heaters and molybdenum/tungsten hot zone parts** (`high-purity-graphite-hot-zones`)
  - the same product: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite hot-zone parts for DS/SX furnaces
  - competing uses: PBN crucibles and high-purity graphite hot-zone parts in optical (`pbn-crucibles-graphite`) [hypothesis, research]. DS/SX casting furnace hot zones compete for isostatic graphite capacity.
  - the same product: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - the same product: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Same product family: isostatic graphite and refractory-metal hot-zone parts.
  - the same product: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - the same makers: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. The gas-turbine chain lists Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden and Fangda as graphite makers, and Entegris (POCO).
  - a shared input: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. Molybdenum hot-zone parts draw on the same refractory metal makers.
  - the same makers: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Gas-turbine DS/SX furnaces use the same graphite hot-zone makers.
  - the same makers: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. Same isostatic graphite suppliers for gas-turbine casting furnace hot zones.
- **Precision core injection dies and presses** (`core-injection-tooling`)
  - shared equipment: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Precision core injection dies and presses serve both markets.
  - the same product: Precision ceramic core injection dies, presses and firing/leach equipment in aero-engines (`core-injection-tooling`) [verified, research]. Same dies and presses serve industrial and aeroderivative turbine blade cores; already researched there.
- **Zircon sand/flour and fused silica flour** (`calcined-zircon-flour`)
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Zircon and fused silica flour feed shells and cores for all single-crystal casting.
  - the same makers: Fused silica, cristobalite and alumina flours and grains in aero-engines (`fused-silica-alumina-flours`) [hypothesis, research]. Zircon and fused silica flour are sold to the same core and shell makers.
  - the same product: Calcined zircon flour and sand for shells and cores in aero-engines (`zircon-flour-aero`) [hypothesis, research]. Same calcined zircon flour used in shells for industrial gas turbine blade castings; shared maker Chemours and shared mine suppliers.
- **Furnace process control software, thermal control and precision weighing/load cells** (`furnace-control-software-weighing`)
  - a shared input: Process control, mass flow controllers and furnace control software in aero-engines (`process-control-mfc-cvi`) [hypothesis, research]. Both are furnace process control. The same PLC, SCADA and thermal-control vendors apply.
- **High-power medium-frequency induction power supplies (IGBT/SiC inverters)** (`mf-induction-power-supplies`)
  - the same product: Medium-frequency induction power supplies in cooling (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: Rectifier/induction power supply expertise (shared) in aero-engines (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. Same IGBT/SiC medium-frequency induction supply.
  - the same product: Induction power supplies and furnace controls in rare-earth-magnets (`induction-power-supplies`) [hypothesis, research]. Same medium-frequency induction power supplies, used for vacuum induction melting of superalloys.
  - the same product: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [verified, research]. Same product (high-power medium-frequency induction supplies for vacuum induction melting) mapped in the gas-turbine chain with makers Park-Ohio, Inductotherm, TRUMPF Huettinger, Pillar, Ultraflex.
- **Premium petroleum/coal-tar coke and binder pitch for isostatic graphite** (`needle-coke-pitch-isographite`)
  - the same product: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Premium coke and binder pitch for isostatic graphite
  - the same product: Premium coke and binder pitch for isostatic graphite in optical (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - a shared input: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, research]. Graphite feedstock coke and pitch.
  - the same product: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - the same product: Premium coke and binder pitch for isostatic graphite in rare-earth-magnets (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
- **Cold isostatic presses and Acheson/LWG graphitisation furnaces** (`cip-graphitization-furnaces`)
  - the same product: Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite in optical (`cip-presses-graphite-forming`) [hypothesis, research]. Same equipment (CIP presses and Acheson/LWG furnaces) for isostatic graphite, mapped in the gas-turbine chain.
  - the same product: Large cold isostatic presses (CIP) in optical (`graphite-cip-presses`) [hypothesis, research]. Same CIP presses.
- **High-purity graphite heaters, insulation and baffles for DS/SX hot zones** (`furnace-hot-zone-graphite-heaters`)
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, research]. Same heater and hot-zone parts
  - the same product: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Same family of parts (graphite heaters, insulation, baffles for vacuum furnace hot zones) from the same makers; only furnace type differs.
  - a shared input: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. CVI furnaces use graphite heaters and insulation like DS/SX casting furnaces.
  - the same product: Graphite hot-zone parts in aero-engines (`furnace-hot-zone-graphite-heaters`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-hot-zone-graphite-heaters).
  - the same product: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Same graphite heaters, insulation and baffles; the gas-turbine DS/SX casting furnace hot zones draw on the same isostatic graphite makers.
- **High-current IGBT and SiC MOSFET power modules (1200V and above)** (`sic-igbt-power-modules`)
  - a shared input: Variable frequency drives and motor controls in cooling (`vfd`) [hypothesis, research]. High-current IGBT/SiC modules compete for the same module supply.
  - the same product: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
  - a shared input: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. The IGBT / SiC modules inside the inverter are the same part as in the gas-turbine chain.
  - the same product: High-current IGBT and SiC power modules in rare-earth-magnets (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
- **High-vacuum pumps and gate valves** (`high-vacuum-pumps-valves`)
  - the same makers: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. Same vacuum pump vendors.
  - a shared input: Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems in electrical-distribution (`vi-brazing-furnace`) [hypothesis, research]. High-vacuum pump and leak-test systems for vacuum interrupter brazing.
  - a shared input: Electron-beam columns, multibeam sources and SEM components in ai-chips (`ebeam-columns-electron-sources`) [hypothesis, research]. E-beam columns need ultra-high vacuum pumps like those in the turbine vacuum node (ULVAC).
  - the same makers: EUV lithography (scanners, optics, light source, mask blanks, pellicles) in ai-chips (`euv-lithography`) [hypothesis, research]. Vacuum pumps and valves are a shared input class (EUV tools run in vacuum, as do turbine furnaces), though the grades differ. The link is plausible but the node id match was not verified closely.
  - the same product: Dry vacuum pumps and gate valves in ai-chips (`high-vacuum-pumps-valves`) [calculated, research]. Same dry pumps and gate valves; semiconductor fabs compete for the same VAT, Edwards, Pfeiffer, Ebara and Ulvac output.
  - a shared input: Precision cast and machined pump rotors and housings in ai-chips (`vacuum-pump-castings-rotors`) [hypothesis, research]. Pump rotors and housings castings feed both.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Same high-vacuum pump makers sell to turbine-casting vacuum furnaces; EUV and e-beam columns (ULVAC in the turbine chain) also need high vacuum.
  - a shared input: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. Deposition and etch tools use the same class of vacuum pumps and valves as turbine casting furnaces.
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Melting-furnace vacuum pump trains for jet-engine superalloys use the same pumps.
  - the same makers: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Overlapping vacuum pump vendors.
  - the same makers: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same vacuum pump vendors (Pfeiffer, Edwards, Leybold).
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same VIM/VAR furnaces buy these pumps.
  - the same product: Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills in rare-earth-magnets (`vacuum-pumps-magnet-furnaces`) [hypothesis, research]. Same pump families.
- **Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths** (`ceramic-crucibles-and-liquid-metal-bath`)
  - one is made from the other: Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant in optical (`pbn-crucibles`) [hypothesis, research]. Another crystal-growth crucible niche, different material (pBN).
  - a shared input: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. High-purity alumina powder is the main crucible raw material.
  - competing uses: High-purity alumina, AlN, SiC and yttria powders in ai-chips (`high-purity-ceramic-powders`) [hypothesis, research]. High-purity alumina/yttria powders also feed semiconductor ceramics.
  - the same product: Melt crucibles, tundish and nozzle ceramics in aero-engines (`induction-melting-crucibles-refractories`) [hypothesis, research]. Melt crucible, tundish and nozzle ceramics (unpopulated).
  - the same product: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. VIM crucible and ceramic refractory liner node already maps Morgan, Vesuvius, RHI Magnesita, Shinagawa, TYK, Nippon Crucible, Saint-Gobain, Kyocera, Puyang, Lier and Chosun as makers.
  - the same makers: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. Same oxide crucible makers and zirconia/alumina grains serve power-turbine casting melts.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same VIM/DS furnace builders (ALD, Retech, Consarc, Centorr) specify and consume the crucibles and build LMC systems.
  - a shared input: Zirconia and zircon feedstock in aero-engines (`zirconia-zircon-feedstock`) [hypothesis, research]. Zirconia powder input.
- **Ceramic additive printers and slurries** (`core-3d-printers`)
  - the same makers: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Same casters and core makers consume the printers
  - the same product: Ceramic stereolithography and additive core printers in aero-engines (`core-am-printers`) [hypothesis, research]. The engine already lists Lithoz, Prodways, Tethon 3D, 3DCeram and XJet in the gas-turbines chain. The same printers serve land-based turbine cores. The node id is a guess, so check it against the index.
  - the same product: Photocurable ceramic slurry (silica/alumina/zircon in resin) in aero-engines (`photocurable-ceramic-slurry`) [hypothesis, research]. Same photocurable ceramic slurry
- **Platinum for PtAl bond coats** (`platinum-group-metal-pt`)
  - competing uses: Glass-melting furnaces and platinum-rhodium fibre-drawing bushings in ai-chips (`glass-yarn-furnace-bushings`) [hypothesis, research]. Platinum for PtAl bond coats competes for the same platinum supply
  - competing uses: Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn in ai-chips (`low-cte-glass-cloth`) [hypothesis, research]. Glass fibre is drawn through platinum-rhodium bushings, so platinum-group metal supply and refurbishment is shared. Inferred from general process knowledge.
- **Large water-cooled stainless vacuum chambers and pumping** (`water-cooled-vacuum-chambers`)
  - the same product: Heavy fabricated chambers and cranes for 20 t ingot furnaces in aero-engines (`large-fabricated-vessels-melt`) [hypothesis, research]. Heavy fabricated vacuum chambers for melting furnaces
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Vacuum pump trains for melting furnaces; same pump makers
  - the same makers: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same pump makers
  - the same product: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same furnace builders and the chamber is a sub-assembly of these furnaces
- **Graphite heaters, insulation and ceramic crucibles** (`graphite-heaters-insulation`)
  - competing uses: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, research]. Competes for the same isostatic graphite and felt capacity; SiC and semiconductor demand dominates
  - competing uses: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Silicon crystal growth uses the same isostatic graphite hot zones
  - the same product: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Same high-purity graphite heaters, felt and C/C hot-zone parts from the same makers, used in CVI furnaces for jet engines
  - the same product: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. VIM crucible and ceramic liners for superalloy melting
- **Molybdenum and tungsten powder, sintering and rolling capacity** (`mo-w-powder-sintering-capacity`)
  - a shared input: Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals in electrical-distribution (`mo-mn-metallization-paste`) [hypothesis, research]. Same molybdenum and tungsten powder capacity.
  - competing uses: High-purity tungsten metal powder for WF6 in ai-chips (`high-purity-tungsten-metal`) [hypothesis, research]. Semiconductor WF6 tungsten and AI demand compete for non-China tungsten
  - one is made from the other: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. TZM dies are made from the same Mo powder and mill capacity
  - a shared input: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. Same molybdenum powder, sintering and rolling capacity feeds TZM plate.
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Identical node mapped in the jet-engine chain
  - a shared input: Tungsten (APT, metal powder) in aero-engines (`tungsten`) [hypothesis, research]. Tungsten APT is the feedstock for W powder
  - one is made from the other: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Hot-zone parts are made from this powder and mill product
  - the same product: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Same capacity node in a second chain.
  - the same makers: Tungsten APT and high-purity tungsten powder in rare-earth-magnets (`tungsten-apt-powder-rare-earth`) [hypothesis, research]. Same W powder sintering makers compete for capacity.
- **High-temperature halogen purification and CVD SiC coating for graphite** (`cvd-sic-coating-and-purification`)
  - shared equipment: CVD SiC coating furnaces and graphite purification/graphitization furnaces in optical (`cvd-sic-coating-furnaces`) [hypothesis, research]. Same CVD SiC coating and purification furnaces.
  - the same product: SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE in optical (`sic-coated-graphite-susceptors`) [hypothesis, research]. The same CVD SiC-on-isostatic-graphite product, sold as susceptors for MOCVD and MBE.
  - competing uses: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite suppliers serve semiconductor crystal and silicon-carbide growth hot zones and compete for the same purified capacity.
  - the same product: Halogen purification and CVD SiC coating for graphite in aero-engines (`cvd-sic-coating-and-purification`) [hypothesis, research]. Same process node mapped for jet engines (CVI furnace hot zones).
  - shared equipment: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. CVD SiC coating on graphite uses the same type of high-temperature CVD reactor and the same halogen-silane chemistry as CVI of SiC matrix.
  - shared equipment: Halogen purification furnaces in aero-engines (`graphite-purification-halogen`) [hypothesis, research]. Halogen purification furnaces.
- **High-precision 5-axis milling, EDM and jig-grinding machines for die cutting** (`core-die-machining-equipment`)
  - the same product: Precision wire EDM machines for die cutting in cooling (`wire-edm-machines`) [hypothesis, research]. Wire EDM for die cutting in cooling extrusion dies
  - the same makers: Precision wire EDM machines for die cutting in cooling (`wire-edm-machines`) [hypothesis, research]. EDM and jig-grinding machines for die cutting from the same machine-tool makers
  - the same makers: Large 5-axis gantry machining centres for mould cutting in aero-engines (`large-5-axis-machining-centres`) [hypothesis, research]. 5-axis machining centres from the same builders
  - the same product: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in aero-engines (`tool-steel-edm-5axis-machines`) [hypothesis, research]. Same die-cutting machines for ceramic core tooling in jet engines
- **Hardened tool steel (H13-class) die blocks** (`hardened-tool-steel`)
  - the same product: Premium H13 hot-work tool steel for extrusion dies in cooling (`h13-die-steel`) [hypothesis, research]. Same H13-class die block product.
- **Zircon-bearing heavy mineral sands concentrate and primary zircon** (`heavy-mineral-sands-zircon-concentrate`)
  - the same product: Zircon-bearing heavy mineral sands concentrate and primary zircon in aero-engines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-mineral-sands-zircon-concentrate).
  - a shared input: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. Rutile for TiCl4 and zircon come from the same heavy mineral sands operators. Tronox supplies TiCl4 to ATTM by pipeline per its 10-Q.
  - the same makers: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. Rutile for TiCl4 and zircon come from the same heavy mineral sands miners and chloride-process operators.
  - a shared input: Calcined zircon flour and sand for shells and cores in aero-engines (`zircon-flour-aero`) [hypothesis, research]. Upstream zircon concentrate from heavy mineral sands feeds this node.
  - a shared input: Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) in rare-earth-magnets (`rare-earth-mining-concentrate`) [hypothesis, research]. The same mineral-sands concentrate is the source of zircon in the gas-turbine chain.
- **Calcining kilns, micronizing mills and classifiers for zircon flour** (`zircon-calcining-milling-equipment`)
  - the same makers: Rotary kilns, calciners, jet mills and classifiers for fine MgO in electrical-distribution (`mgo-calcining-kilns`) [hypothesis, research]. Rotary kilns, jet mills and classifiers for fine MgO come from the same powder-technology vendors.
  - a shared input: Zirconia milling beads and mill liners in ai-chips (`bead-mill-media`) [hypothesis, research]. Zirconia milling beads and liners are consumables of fine mills.
  - shared equipment: Flame/VMC spheroidizing furnaces, classifiers and jet mills in ai-chips (`vmc-flame-spheroidizing-furnaces`) [hypothesis, research]. Jet mills and fine classifiers are also needed for spheroidized filler powders.
  - the same product: Calcining kilns, micronizing mills and classifiers for zircon flour in aero-engines (`zircon-calcining-milling-equipment`) [verified, research]. Identical node in the aero-engines chain, serving the same calcined zircon flour for blade-casting shells.
  - shared equipment: Calcined zircon flour and sand for shells and cores in aero-engines (`zircon-flour-aero`) [hypothesis, research]. Calcining kilns and mills for zircon flour.
- **High-purity fused silica grain and flour** (`fused-silica-flour-feed`)
  - a shared input: ABF insulating film and its epoxy, silica filler and resin inputs in ai-chips (`abf-film-resin`) [hypothesis, research]. ABF needs sub-micron spherical silica, a finer grade from the same fused-silica industry (Denka).
  - competing uses: High-purity quartz sand / fused silica feedstock and silicon metal powder in ai-chips (`high-purity-quartz-silica-feed`) [hypothesis, research]. Competes for high-purity quartz feed; chips take far purer grades, so little real overlap in casting grade.
  - competing uses: High-purity quartz sand and fused-quartz crucibles for crystal growth in ai-chips (`hpq-quartz-crucibles`) [hypothesis, research]. Turbine investment-casting cores consume fused silica flour from overlapping quartz suppliers (Tosoh listed there).
  - the same makers: Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC in ai-chips (`spherical-silica-filler`) [hypothesis, research]. Japanese fused silica makers (Denka, Admatechs, Tatsumori) make spherical fused silica filler; casting flour is a different, ground (angular) product.
  - a shared input: Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D in ai-chips (`underfill-mold-compounds`) [hypothesis, research]. Spherical fused silica is the main filler in underfill and mold compound.
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Fused silica grain is the main core filler.
  - the same product: Fused silica, cristobalite and alumina flours and grains in aero-engines (`fused-silica-alumina-flours`) [hypothesis, research]. Same fused silica flour feed for investment casting cores and shells.
  - shared equipment: Electric arc fusion furnaces, mills and classifiers in aero-engines (`fused-silica-melting-furnaces`) [hypothesis, research]. Arc fusion furnaces, mills and classifiers are the same equipment.
  - a shared input: High-purity quartz sand and lump in aero-engines (`high-purity-quartz-sand`) [hypothesis, research]. High-purity quartz sand is the feed.
- **Heavy rare earth separation (yttrium oxide 99.9%+)** (`heavy-rare-earth-separation-yttrium`)
  - competing uses: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Dy/Tb and Y are co-separated from the same heavy REE feed and licensing regime; magnet demand competes for the same separation capacity.
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [verified, research]. Same feedstock.
  - competing uses: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Yttrium and Dy/Tb compete for the same scarce ex-China heavy SX stages.
  - a shared input: High-purity alumina, AlN, SiC and yttria powders in ai-chips (`high-purity-ceramic-powders`) [hypothesis, research]. Yttria powders for ceramic parts.
  - competing uses: Yttria and yttrium-oxyfluoride coating materials in ai-chips (`yttria-coating-materials`) [hypothesis, research]. Semiconductor chamber yttria coatings use the same Y2O3 supply.
  - the same product: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Same yttrium oxide separation feeds jet-engine TBC.
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [verified, research]. Same heavy REE feedstock.
  - a shared input: Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) in aero-engines (`mod-controls-fuel`) [hypothesis, research]. Weak link: heavy/rare-earth supply tightness (Sm, Dy) affects high-temperature magnets in actuators and sensors.
  - shared equipment: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [verified, research]. Same solvent extraction banks needed to expand.
  - a shared input: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. Yttrium separation, dominated by China, is the upstream chokepoint for both.
  - a shared input: Ytterbium oxide and rare-earth disilicate EBC powders in aero-engines (`ytterbium-oxide`) [hypothesis, research]. Same separation capacity
  - the same makers: Ytterbium oxide and rare-earth disilicate EBC powders in aero-engines (`ytterbium-oxide`) [hypothesis, research]. Heavy REE separators also make ytterbia for EBC powders.
  - the same makers: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. Same heavy rare earth separation plants, here for yttria for gas-turbine thermal barrier coatings.
  - competing uses: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Yttria for gas-turbine coatings comes out of the same separation plants.
  - the same product: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Same separation step (heavy rare earth separation) in the gas-turbine coating chain.
- **Zircon / zirconium oxychloride and zirconia powder** (`zirconia-zircon-feedstock`)
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [verified, research]. Zircon flour is a shell and core filler. Chemours' 10-K says its calcined zircon targets investment casting, and that zircon is under 5% of its Titanium Technologies sales.
  - a shared input: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. Same zirconia raw material.
  - a shared input: Calcined zircon flour and sand for shells and cores in aero-engines (`zircon-flour-aero`) [hypothesis, research]. Zircon is also the feedstock for zirconia and zirconium chemicals used in YSZ coatings.
  - the same product: Zirconia and zircon feedstock in aero-engines (`zirconia-zircon-feedstock`) [hypothesis, same_id]. Both chains have a node with the same node id (zirconia-zircon-feedstock).
- **Spray-drying, sintering and plasma densification equipment for YSZ powder** (`plasma-spray-powder-agglomeration`)
  - shared equipment: Hot-press/sintering furnaces and precision lapping/grinding machines in ai-chips (`sintering-lapping-equipment`) [hypothesis, research]. Ceramic sintering furnaces overlap.
  - shared equipment: Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers in ai-chips (`spheroidization-furnaces`) [hypothesis, research]. Plasma and flame spheroidization reactors serve both ceramic spray powders and electronics fillers.
  - shared equipment: Debinding and high-temperature sintering furnaces in aero-engines (`debinding-sintering-furnaces`) [hypothesis, research]. High-temperature sintering furnaces are the same class of equipment.
  - the same product: Spray-drying and plasma densification equipment for YSZ and EBC powder in aero-engines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. Same equipment for YSZ and EBC powder in the jet engine chain.
- **High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature** (`high-temp-thermocouples-pyrometers`)
  - the same makers: Fuel pumps, metering units, actuators and engine sensors in aero-engines (`fuel-control-sensors`) [hypothesis, research]. AMETEK appears in the jet engine chain as an engine-sensor maker and owns Land Instruments (pyrometers); node id not confirmed, so treat as maker-level link.
- **Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads** (`resonant-capacitors-water-cooled`)
  - a shared input: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. Water-cooled resonant capacitor banks are an input to the supply.
  - the same product: Water-cooled medium-frequency resonant capacitors in rare-earth-magnets (`resonant-capacitors-water-cooled`) [hypothesis, same_id]. Both chains have a node with the same node id (resonant-capacitors-water-cooled).
- **High-power load test benches and cooling-water skids for power supply production** (`power-supply-test-equipment`)
  - the same product: High-power load test benches and cooling-water skids in rare-earth-magnets (`power-supply-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (power-supply-test-equipment).
- **Decant oil (FCC slurry oil) and coal tar feedstock** (`decant-oil-coal-tar-feedstock`)
  - the same product: Decant oil (FCC slurry oil) and coal tar feedstock in optical (`decant-oil-coal-tar-feedstock`) [hypothesis, same_id]. Both chains have a node with the same node id (decant-oil-coal-tar-feedstock).
- **Delayed coking and rotary calcining equipment for premium coke** (`delayed-coker-calciner-equipment`)
  - the same product: Delayed coking and rotary calcining equipment in optical (`delayed-coker-calciner-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (delayed-coker-calciner-equipment).
  - shared equipment: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Same calciner equipment for calcined coke filler.
  - shared equipment: Calcined petroleum coke and coal-tar pitch binder in optical (`petroleum-coke-pitch-feedstock`) [hypothesis, research]. Same coker and calciner equipment.
  - the same makers: Rotary kilns, calciners, jet mills and classifiers for fine MgO in electrical-distribution (`mgo-calcining-kilns`) [hypothesis, research]. Rotary kiln builders such as FLSmidth and Metso also supply mineral calciners.
  - shared equipment: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, research]. Same coker and calciner equipment base for isostatic graphite coke.
  - the same product: Petroleum and pitch coke, binder pitch in aero-engines (`petroleum-needle-coke`) [hypothesis, research]. Same premium coke whose capacity this equipment adds.
- **Large high-pressure vessel forgings and wire-winding for CIP frames** (`large-pressure-vessel-forgings`)
  - the same product: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, research]. High-pressure vessel forgings for synthesis equipment draw on the same forgemaster pool.
  - the same product: Graphite heaters, insulation and high-pressure vessel steel forgings in aero-engines (`graphite-heating-elements-insulation`) [hypothesis, research]. Names high-pressure vessel steel forgings as an input.
  - shared equipment: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. Quintus HIP and CIP presses use the same wire-wound forged vessels; Kobe Steel makes both.
  - a shared input: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. HIP vessels need very large pressure-vessel forgings and wire-winding.
- **Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** (`isostatic-graphite-blocks-purification`)
  - the same product: High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD in optical (`high-purity-graphite-mandrels`) [hypothesis, research]. Competes for the same isostatic graphite capacity.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) in optical (`semiconductor-grade-isostatic-graphite`) [hypothesis, research]. Semiconductor-grade isostatic graphite is the same product family; semiconductor demand competes for the same press and purification capacity.
  - a shared input: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, research]. Moulds are machined from high-purity isostatic graphite, the same product made by the same few carbon makers.
  - the same product: High-purity isostatic graphite blocks (for moulds) in ai-chips (`isostatic-graphite-blocks-purification`) [verified, research]. Same fine-grain halogen-purified isostatic graphite blocks, used for moulds in ai-chips chain.
  - a shared input: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Source blocks for the hot zones.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [verified, research]. Same blocks feeding CVI and furnace hot zones for jet engine parts.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in rare-earth-magnets (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
- **Graphite felt insulation and carbon-carbon composite baffles** (`graphite-felt-cc-composites`)
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, research]. Graphite hot-zone parts and carbon felt insulation for furnaces
  - the same product: Graphite felt insulation and carbon-carbon composites in optical (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - the same makers: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite makers supply hot zones
  - a shared input: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, research]. Carbon fibre carbonising and graphitising furnaces draw on high-purity graphite and carbon felt. SGL Carbon is in both. Weak link.
  - the same makers: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, research]. SGL Carbon makes carbon-fibre-derived products and appears in gas-turbine graphite nodes; it is a separate product from aerospace prepreg.
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, research]. Same product mapped in the jet engine chain
  - a shared input: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Same graphite felt insulation and C/C baffles.
  - the same makers: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. CVI furnaces use the same felt and C/C hot-zone parts from the same makers
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in rare-earth-magnets (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
- **Calcined petroleum/pitch coke and coal-tar pitch binder** (`needle-pitch-coke-binder`)
  - the same product: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Same calcined coke and coal-tar pitch for isostatic graphite hot zones
- **Graphitisation furnaces, large cold isostatic presses and large-format graphite machining** (`graphite-graphitisation-furnaces-cip-presses`)
  - the same product: Graphitisation furnaces and cold isostatic presses in optical (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - shared equipment: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, research]. Graphite supply expansion needs the same cold isostatic presses and graphitisation furnaces.
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same equipment used for isostatic graphite for chip crystal growth moulds.
  - the same product: Graphitisation furnaces, large cold isostatic presses and graphite machining in aero-engines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same equipment node mapped in the jet engine chain; same graphite makers.
  - the same makers: Hot isostatic presses and gas-pressure sintering furnaces for ceramics in aero-engines (`hip-gps-ceramic-sintering`) [hypothesis, research]. Quintus and similar isostatic press builders also make HIP.
  - the same product: Cold isostatic presses and Acheson or LWG graphitisation furnaces in aero-engines (`isostatic-graphite-presses-graphitisation-furnaces`) [hypothesis, research]. Cold isostatic presses and Acheson graphitisation furnaces.
  - the same product: Graphitisation furnaces and cold isostatic presses in rare-earth-magnets (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
- **Silicon nitride AMB and alumina/AlN DBC ceramic substrates** (`amb-dbc-ceramic-substrates`)
  - the same makers: High-voltage porcelain, alumina ceramic and silicone-rubber housings in electrical-distribution (`ceramic-porcelain`) [hypothesis, research]. Alumina metallized ceramic makers (Kyocera, Maruwa) also make DBC substrates.
  - shared equipment: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, research]. AMB brazing uses vacuum/inert brazing furnaces
  - a shared input: High-purity aluminium nitride powder in ai-chips (`aln-powder-high-purity`) [hypothesis, research]. AlN DBC uses the same high-purity AlN powder and ceramic sintering
  - a shared input: Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling in ai-chips (`bonder-heater-head-ceramics`) [hypothesis, research]. AlN powder and sintered AlN ceramics are also used for DBC/AMB power substrates.
  - a shared input: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. AlN and Si3N4 powder and sintering capacity (Kyocera, Ferrotec, NGK) are shared with power-module substrates.
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Kyocera, Maruwa, Ferrotec, CeramTec and others make both precision ceramics and substrates
  - a shared input: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, research]. Silicon nitride powder and sintering capacity (CoorsTek, Kyocera) also serve silicon nitride AMB power-module substrates. This replaces the agent's electrical-distribution id, which does not exist.
  - shared equipment: Hot isostatic presses and gas-pressure sintering furnaces for ceramics in aero-engines (`hip-gps-ceramic-sintering`) [hypothesis, research]. Silicon nitride AMB substrates for power electronics are sintered in the same type of GPS furnace.
  - a shared input: High-purity silicon nitride powder in aero-engines (`si3n4-powder`) [hypothesis, research]. Si3N4 AMB substrates use the same powder; substrate demand competes for powder.
- **4H-SiC substrates (150/200 mm)** (`sic-substrates`)
  - shared equipment: CVD SiC coating furnaces and graphite purification/graphitization furnaces in optical (`cvd-sic-coating-furnaces`) [hypothesis, research]. CVD and high-temperature furnaces overlap with SiC growth furnace suppliers such as PVA TePla.
  - the same makers: SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE in optical (`sic-coated-graphite-susceptors`) [hypothesis, research]. Graphite crucibles and TaC/SiC-coated graphite parts from Toyo Tanso, Tokai Carbon, SGL, Mersen serve both SiC crystal growth and MOCVD susceptors.
  - one is made from the other: Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers in cooling (`power-semis-sic-igbt`) [hypothesis, research]. SiC power modules for cooling VFDs use the same substrates.
  - the same product: 4H-SiC substrates (150/200 mm) in cooling (`sic-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-substrates).
  - the same product: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, research]. Same SiC power module parent, same substrate input.
- **200 mm silicon wafer fab capacity for IGBT dies** (`8-inch-silicon-wafer-foundry`)
  - the same product: 200 mm silicon wafer fab capacity for IGBT dies in cooling (`8-inch-silicon-wafer-foundry`) [hypothesis, same_id]. Both chains have a node with the same node id (8-inch-silicon-wafer-foundry).
  - a shared input: Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers in cooling (`power-semis-sic-igbt`) [hypothesis, research]. Same IGBT dies feed VFD and bearing-amplifier power modules.
  - competing uses: Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) in ai-chips (`leading-edge-logic-fab`) [hypothesis, research]. Not the same node, but AI power-delivery ICs (PMIC/BCD) compete for 8-inch capacity that IGBT dies need.
  - the same makers: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. Infineon, Mitsubishi Electric and Fuji Electric make IGBTs for servo drives too.
  - a shared input: 300 mm prime silicon wafers (and polysilicon, quartz crucibles) in ai-chips (`silicon-wafers-300mm`) [hypothesis, research]. Silicon wafers are the input of 200 mm power-semiconductor fabs, and crystal growers allocate pullers across sizes.
  - the same product: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, research]. Same power-module node appears in the jet-engine chain.
- **Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test)** (`module-packaging-equipment`)
  - the same product: Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers in cooling (`power-semis-sic-igbt`) [hypothesis, research]. Same SiC/IGBT power modules used in cooling VFDs; competes for the same equipment.
  - the same makers: Test handlers, burn-in systems and SLT cells in ai-chips (`burn-in-slt-handlers`) [hypothesis, research]. Aehr, K&S and ASMPT sell test and bonding tools into both power and AI chip packaging.
  - the same product: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. Same IGBT/SiC power module family, built on the same tools.
  - the same makers: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, research]. Besi and K&S also sell die-attach tools for power-module packaging.
  - the same product: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, research]. Duplicate parent node in jet-engine chain.
- **Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** (`heavy-ree-feedstock-ionic-clay-monazite`)
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) in rare-earth-magnets (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock, used for yttrium separation.
  - the same product: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [verified, research]. The same feed is the upstream of yttria for turbine thermal-barrier coatings.
- **Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation** (`rare-earth-solvent-extraction-equipment`)
  - shared equipment: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [hypothesis, research]. Separation equipment upstream makes the NdPr oxide that feeds metallisation, and competes for the same separation capacity.
  - the same product: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Same product node mapped in the gas turbine chain.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
  - the same product: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. Same product grouping, mixer-settlers plus calcination kilns.
  - the same product: Solvent extraction mixer-settler banks and extractants in rare-earth-magnets (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
  - the same product: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Same SX equipment for yttrium and heavy rare earth separation for thermal barrier coatings.
  - the same product: Acid leaching, solvent-extraction circuits and reagents for long-loop recycling in rare-earth-magnets (`recycling-hydromet-reagents-equipment`) [hypothesis, research]. Same product class: solvent extraction banks, extractants and kilns for rare earth separation.
  - the same product: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid in rare-earth-magnets (`ree-solvent-extraction-equipment-extractants`) [hypothesis, research]. Same mixer-settler banks and extractants.
  - the same product: Mixer-settler banks and SX plant engineering in rare-earth-magnets (`sx-mixer-settler-equipment`) [hypothesis, research]. Same SX equipment node.
- **Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic** (`rare-earth-extractants-acids`)
  - the same product: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-extractants-acids).
  - a shared input: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Extractants P507/D2EHPA/Cyanex plus HCl and oxalic acid are the same inputs.
  - a shared input: Magnet swarf and end-of-life magnet scrap (feed) in rare-earth-magnets (`magnet-swarf-recycling-feed`) [hypothesis, research]. Long-loop recycling uses the same acids and extractants as primary rare-earth separation.
  - the same product: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [verified, research]. The gas-turbine chain has the same extractants and acids node, feeding yttria separation.
  - a shared input: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Same extractants (P507, D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic.
  - the same product: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [verified, research]. The same extractant node feeding yttria separation.
- **High-purity silicon nitride powder** (`si3n4-powder`)
  - the same product: High-purity silicon nitride powder in aero-engines (`si3n4-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (si3n4-powder).
- **High-purity aluminium nitride powder** (`aln-powder-high-purity`)
  - the same product: High-purity aluminium nitride powder in ai-chips (`aln-powder-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (aln-powder-high-purity).
- **Vacuum and controlled-atmosphere brazing and DBC belt furnaces** (`vacuum-brazing-furnaces`)
  - shared equipment: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. Vacuum/H2 brazing and metallizing furnaces.
  - the same product: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
  - the same makers: CAB furnace muffle, mesh belt and nitrogen supply in cooling (`cab-furnace-components`) [hypothesis, research]. Belt-furnace builders (Amtech/BTU, Ipsen) overlap with the CAB furnace builders.
  - the same product: Vacuum brazing furnaces and plate presses in cooling (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
- **Halogen purification furnaces** (`graphite-purification-halogen`)
  - the same product: Halogen purification furnaces in aero-engines (`graphite-purification-halogen`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-purification-halogen).
- **Halogen gases (chlorine/freon) for purification** (`halogen-gases-purification`)
  - the same product: Halogen gases (chlorine/freon) for purification in optical (`halogen-purification-gases`) [hypothesis, same_name]. Both chains have a node with the same name (halogen gases chlorine freon for purification).
- **Engine and package test cells** (`engine-test-cells`)
  - the same product: Large-engine test cells (GE90-rated, over 100,000 lbf) in aero-engines (`engine-test-cells`) [hypothesis, same_id]. Both chains have a node with the same node id (engine-test-cells).
- **Molybdenite concentrate from copper-moly mines** (`molybdenite-concentrate`)
  - the same product: Molybdenite concentrate from copper-moly mines in aero-engines (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
  - the same product: Molybdenite concentrate from copper-moly mines in rare-earth-magnets (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
- **Molybdenite concentrate roaster off-gas (rhenium feedstock)** (`molybdenite-concentrate-roaster-gas`)
  - the same product: Molybdenite concentrate roaster off-gas (rhenium feedstock) in aero-engines (`molybdenite-concentrate-roaster-gas`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate-roaster-gas).
- **Ion-exchange resins and scrubbing equipment for rhenium capture** (`rhenium-recovery-ion-exchange-resin`)
  - the same product: Ion-exchange resins and scrubbing equipment for rhenium capture in aero-engines (`rhenium-recovery-ion-exchange-resin`) [hypothesis, same_id]. Both chains have a node with the same node id (rhenium-recovery-ion-exchange-resin).
- **Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces** (`rhenium-hafnium-refining-equipment`)
  - the same product: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rhenium-hafnium-refining-equipment).
- **Nickel class 1 (pellet, briquette, rounds)** (`nickel-class1`)
  - the same product: Nickel class 1 (pellet, briquette, rounds) in aero-engines (`nickel-class1`) [hypothesis, same_id]. Both chains have a node with the same node id (nickel-class1).
- **Superalloy revert and scrap** (`superalloy-scrap-revert`)
  - the same product: Superalloy revert and scrap (returned foundry scrap, machining turnings) in aero-engines (`superalloy-scrap-revert`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-scrap-revert).
- **VIM crucible and ceramic refractory liners** (`vim-crucibles-refractories`)
  - the same product: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, same_id]. Both chains have a node with the same node id (vim-crucibles-refractories).
- **Medium-voltage switchgear for engine plants** (`mv-switchgear`)
  - the same product: Medium-voltage switchgear, switchboards, e-houses and power control rooms in electrical-distribution (`mv-switchgear`) [hypothesis, same_id]. Both chains have a node with the same node id (mv-switchgear).
- **Non-oriented electrical steel for stator cores** (`generator-core-electrical-steel`)
  - competing uses: Laminated transformer cores (cut, stacked, step-lap) in electrical-distribution (`core`) [hypothesis, research]. Generator stator cores use non-oriented electrical steel from the same mills and the same lamination processors.
  - competing uses: Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands in electrical-distribution (`goes-inhibitor-slabs`) [hypothesis, research]. Non-oriented electrical steel for generators competes for the same makers' melt shop and hot-strip capacity
  - the same makers: Phosphate/colloidal-silica tension insulation coating chemistry in electrical-distribution (`goes-insulation-coating`) [hypothesis, research]. Non-oriented generator-core steel carries the same class of phosphate-based insulation coating from the same mills.
  - one is made from the other: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) in cooling (`lamination-stamping-bonding-tooling`) [hypothesis, research]. Generator stator cores are also stamped laminations.
  - the same product: Electrical steel laminations for stator in rare-earth-magnets (`generator-core-electrical-steel`) [hypothesis, same_id]. Both chains have a node with the same node id (generator-core-electrical-steel).
  - a shared input: Direct-drive and medium-speed wind turbine generators in rare-earth-magnets (`wind-turbine-generators`) [hypothesis, research]. Stator laminations use electrical steel.
- **Mica tape and VPI epoxy resin for stator bars** (`mica-epoxy-stator-insulation`)
  - the same makers: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Elantas and Huntsman-type VPI epoxy resins for electrical insulation.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Stator bar vacuum-pressure impregnation also uses anhydride- or other epoxy resins from the same producers.
- **Copper conductor (stator bars, field winding)** (`copper-bar`)
  - the same product: Copper and aluminum conductor (bar, rod, busbar stock) in electrical-distribution (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
  - a shared input: Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) in electrical-distribution (`winding-wire`) [hypothesis, research]. Generator stator bars and field windings use the same copper
  - the same product: Copper winding wire/bar in rare-earth-magnets (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
  - a shared input: Direct-drive and medium-speed wind turbine generators in rare-earth-magnets (`wind-turbine-generators`) [hypothesis, research]. Copper windings.
- **Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits** (`rotor-machining-and-spin-test-equipment`)
  - shared equipment: UHV impulse/dielectric test and impregnation-curing equipment in electrical-distribution (`bushing-test-labs`) [hypothesis, research]. VPI tanks for stator insulation are similar to bushing impregnation vessels.
  - shared equipment: High-speed impeller machining and rotor balancing equipment in cooling (`precision-machining-balancing`) [hypothesis, research]. Rotor balancing and spin-test systems from Schenck (Duerr) serve both turbines and compressors.
  - the same product: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Balancing and spin test machines (Schenck/Duerr) overlap.
- **Very large steel ingots, castings and forgings (100+ tonne pieces)** (`large-steel-castings-forgings-heavy`)
  - the same product: Very large steel ingots, castings and forgings (100+ tonne pieces) in aero-engines (`large-steel-castings-forgings-heavy`) [hypothesis, same_id]. Both chains have a node with the same node id (large-steel-castings-forgings-heavy).
- **Very large vertical lathes, boring mills and heat-treat furnaces** (`heavy-machining-boring-mills`)
  - the same product: Very large vertical lathes, boring mills and heat-treat furnaces in aero-engines (`heavy-machining-boring-mills`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-machining-boring-mills).
- **Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles** (`metal-am-powder-bed-machines`)
  - the same product: Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles in aero-engines (`metal-am-powder-bed-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (metal-am-powder-bed-machines).
- **Certified welders and brazers (labor)** (`certified-welders-brazers`)
  - the same product: Certified welders in electrical-distribution (`certified-welders-brazers`) [hypothesis, same_id]. Both chains have a node with the same node id (certified-welders-brazers).
  - competing uses: Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) in electrical-distribution (`tank-cooling`) [hypothesis, research]. Certified welders are a shared scarce labour pool across heavy fabrication.
- **Forging presses and ring mills** (`forging-presses`)
  - the same product: Heavy closed-die, isothermal presses and ring mills in aero-engines (`forging-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (forging-presses).
- **5-axis machining centres** (`five-axis-blisk-machining`)
  - the same product: 5-axis and linear-friction/milling and electrochemical machining equipment for blisks in aero-engines (`five-axis-blisk-machining`) [hypothesis, same_id]. Both chains have a node with the same node id (five-axis-blisk-machining).
- **Heavy carbon and stainless steel plate** (`stainless-carbon-steel-plate`)
  - the same product: Carbon steel plate and sheet for tanks and radiators in electrical-distribution (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
  - a shared input: Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) in electrical-distribution (`tank-cooling`) [hypothesis, research]. Heavy carbon steel plate is the main input for tanks and for gas-turbine structures.
  - the same product: Heavy carbon and stainless steel plate in aero-engines (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
- **Chromium oxide (Cr2O3) from chromite ore** (`chromite-ore-chromium-oxide`)
  - the same product: Chromite ore and chromium oxide (Cr2O3) for reduction in electrical-distribution (`chromite-ore-chromium-oxide`) [hypothesis, same_id]. Both chains have a node with the same node id (chromite-ore-chromium-oxide).
- **Cobalt hydroxide / mixed sulfide intermediates (DRC, Indonesia HPAL)** (`copper-nickel-ore-cobalt-byproduct`)
  - a shared input: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. Hydroxide and sulfide intermediates from DRC and Indonesia are the feed for the refiners here.
- **Nickel, cobalt, chromium, molybdenum and tungsten raw metals** (`nickel-cobalt-feed`)
  - the same product: Nickel, cobalt, rhenium primary metals in aero-engines (`nickel-cobalt-feed`) [hypothesis, same_id]. Both chains have a node with the same node id (nickel-cobalt-feed).
- **Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip** (`sheet-cold-rolling-mills`)
  - the same makers: Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel in electrical-distribution (`goes-cold-rolling-mills`) [hypothesis, research]. Same family of 20-high reversing mills (Sendzimir type) from SMS group, Primetals, Danieli and Fives, used for nickel alloy strip; both draw on the same few builders' capacity.
  - the same makers: Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) in cooling (`cold-rolling-mills-thin-strip`) [hypothesis, research]. 20-high mills are also used for nickel alloy strip.
- **Nuclear-grade zirconium feed (hafnium source)** (`zirconium-hafnium-nuclear-zirconium-feed`)
  - the same product: Nuclear-grade zirconium feed (hafnium source) in aero-engines (`zirconium-hafnium-nuclear-zirconium-feed`) [hypothesis, same_id]. Both chains have a node with the same node id (zirconium-hafnium-nuclear-zirconium-feed).
- **Zircon sand / zirconium oxychloride feedstock** (`zircon-sand`)
  - the same product: Zircon sand / zirconium oxychloride feedstock in aero-engines (`zircon-sand`) [hypothesis, same_id]. Both chains have a node with the same node id (zircon-sand).
- **Gas atomisers (VIGA/EIGA) for powder** (`vigaeiga-atomizers`)
  - the same product: Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers in aero-engines (`vigaeiga-atomizers`) [hypothesis, same_id]. Both chains have a node with the same node id (vigaeiga-atomizers).
- **Plasma spray / HVOF / CVD coating equipment** (`coating-equipment-aero`)
  - the same product: EB-PVD and thermal spray coating equipment in aero-engines (`coating-equipment-aero`) [hypothesis, same_id]. Both chains have a node with the same node id (coating-equipment-aero).
- **Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought)** (`superalloy-melt-stock`)
  - the same product: Inconel 718/625 bar and tube in cooling (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
  - the same makers: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, research]. Carpenter, ATI and Aubert & Duval run the same VIM and VAR furnaces for turbine superalloys and aerospace bearing steel, so bearing steel competes with superalloy for remelt furnace time.
  - the same product: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
  - a shared input: Superalloy revert and scrap (returned foundry scrap, machining turnings) in aero-engines (`superalloy-scrap-revert`) [hypothesis, research]. Power-turbine castings and aero castings draw on the same melters and revert loops; id guessed from the aero node, not checked in the index file.
- **Titanium billet** (`titanium-mill-products`)
  - the same product: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, same_id]. Both chains have a node with the same node id (titanium-mill-products).
- **Tantalum ore concentrate (tantalite, Ta2O5 basis)** (`tantalum-concentrate`)
  - the same product: Tantalum ore concentrate (tantalite, Ta2O5 basis) in rare-earth-magnets (`tantalum-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (tantalum-concentrate).
- **Electron-beam and vacuum melting furnaces for refractory metals** (`electron-beam-melting-furnaces`)
  - the same product: Electron-beam and vacuum melting furnaces for refractory metals in rare-earth-magnets (`electron-beam-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (electron-beam-melting-furnaces).
- **Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction)** (`tantalum-chemical-separation`)
  - competing uses: Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte in rare-earth-magnets (`fluoride-salts-ndf3-lif`) [hypothesis, research]. Hydrofluoric-acid solvent-extraction and reduction plants for K2TaF7 draw on the same HF supply and fluoride chemistry handling.
  - the same product: Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) in rare-earth-magnets (`tantalum-chemical-separation`) [hypothesis, same_id]. Both chains have a node with the same node id (tantalum-chemical-separation).
- **Tungsten ore concentrate (scheelite, wolframite)** (`tungsten-concentrate-scheelite-wolframite`)
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Same scheelite/wolframite concentrate feeds W cathodes.
  - the same product: Tungsten ore concentrate (scheelite, wolframite) in rare-earth-magnets (`tungsten-concentrate-scheelite-wolframite`) [hypothesis, same_id]. Both chains have a node with the same node id (tungsten-concentrate-scheelite-wolframite).
- **Ammonium paratungstate (APT)** (`ammonium-paratungstate`)
  - the same product: Tungsten APT and high-purity tungsten powder in rare-earth-magnets (`tungsten-apt-powder-rare-earth`) [hypothesis, research]. Same APT product; same makers (Almonty, GTP, Elmet, Xiamen Tungsten) and the same Chinese export licensing.
- **Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder** (`apt-hydrogen-reduction-furnaces`)
  - the same product: Hydrogen reduction furnaces for APT to W powder in rare-earth-magnets (`apt-hydrogen-reduction-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (apt-hydrogen-reduction-furnaces).
  - shared equipment: Hydrogen sintering furnaces, swaging and rolling lines for W and Mo in rare-earth-magnets (`hydrogen-sintering-swaging-rolling-wm`) [hypothesis, research]. Hydrogen furnaces for APT to W powder are the upstream sibling of the sintering furnaces.
- **APT refinery equipment (autoclaves, ion exchange, crystallizers)** (`apt-refinery-equipment`)
  - the same product: APT refinery equipment (autoclaves, ion exchange, crystallizers) in rare-earth-magnets (`apt-refinery-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (apt-refinery-equipment).
- **Airfoil machine tools: creep-feed grinders, 5-axis blade mills, EDM and laser drilling machines, ECM** (`airfoil-machine-tools`)
  - the same makers: Precision wire EDM machines for die cutting in cooling (`wire-edm-machines`) [hypothesis, research]. EDM machines for turbine parts; same vendors
- **Industrial lasers for cooling-hole drilling** (`laser-sources-drilling`)
  - the same makers: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [hypothesis, research]. Industrial laser sources for cooling-hole drilling come from the same laser makers.
- **Photocurable ceramic slurry (silica/alumina/zircon in resin)** (`photocurable-ceramic-slurry`)
  - the same product: Photocurable ceramic slurry (silica/alumina/zircon in resin) in aero-engines (`photocurable-ceramic-slurry`) [hypothesis, same_id]. Both chains have a node with the same node id (photocurable-ceramic-slurry).
- **Hardened tool steel and carbide die stock** (`tool-steel-die-blocks`)
  - the same product: Premium H13 hot-work tool steel for extrusion dies in cooling (`h13-die-steel`) [hypothesis, research]. Hardened tool steel die stock overlaps.
- **Vacuum arc and electroslag remelting furnaces (VAR/ESR)** (`vacuum-remelt-furnaces`)
  - the same makers: Water-cooled copper crucibles, stingers and electron guns in aero-engines (`copper-crucibles-electrodes`) [hypothesis, research]. Same furnace builders (ALD, Consarc, Retech) and same wear parts serve disk-grade superalloy and titanium remelting for power turbines
  - shared equipment: Arc control and process-monitoring software (drip-short, melt-rate control) in aero-engines (`furnace-controls-software-var`) [hypothesis, research]. Same remelt furnaces and controls serve land-based turbine disks and blades. Node id is a hypothesis; check the gas-turbines chain index.
  - shared equipment: Heavy fabricated chambers and cranes for 20 t ingot furnaces in aero-engines (`large-fabricated-vessels-melt`) [hypothesis, research]. Same furnace families (ALD, Consarc) serve gas-turbine disk and casting alloys; node id name inferred from this chain, verify in the index.
  - shared equipment: VIM remelt feedstock and master alloy for atomization in aero-engines (`superalloy-master-alloy`) [hypothesis, research]. Same VIM furnace builders.
  - shared equipment: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Same vacuum induction, arc and electroslag furnace makers (Consarc/Inductotherm, ALD, Retech/SECO-WARWICK, Centorr) supply melters for both chains.
  - shared equipment: Aerospace titanium: sponge, ingot and billet for fan and compressor parts in aero-engines (`titanium-mill-products`) [hypothesis, research]. VAR furnaces (Consarc, Retech/SECO-WARWICK, INTECO) melt titanium, nickel and steel; the same few furnace makers serve all.
- **Large pressure-vessel forgings and wire winding for HIP vessels** (`high-pressure-vessels-forgings`)
  - the same product: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-vessels-forgings).
  - the same product: Large pressure-vessel forgings and wire winding for HIP vessels in aero-engines (`high-pressure-vessels-forgings`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-vessels-forgings).
- **Molybdenum or graphite hot zones, argon compressors and controls for HIP** (`hip-furnace-heating-elements`)
  - the same product: Molybdenum or graphite hot zones, argon compressors and controls for HIP in aero-engines (`hip-furnace-heating-elements`) [hypothesis, same_id]. Both chains have a node with the same node id (hip-furnace-heating-elements).
- **High-purity argon** (`argon-gas`)
  - competing uses: Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases in ai-chips (`electronic-specialty-gases`) [hypothesis, research]. Helium and argon from the same industrial-gas majors are used as atomizing gas for superalloy powder; helium is scarce. Node id approximate.
  - the same product: High-purity argon gas in aero-engines (`argon-gas`) [hypothesis, same_id]. Both chains have a node with the same node id (argon-gas).
- **High-temperature sintering furnaces** (`debinding-sintering-furnaces`)
  - the same product: Debinding and high-temperature sintering furnaces in aero-engines (`debinding-sintering-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (debinding-sintering-furnaces).
- **Plasma spheroidization reactors** (`spheroidization-furnaces`)
  - the same product: Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers in ai-chips (`spheroidization-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (spheroidization-furnaces).
- **High-purity graphite hot-zone parts and carbon felt insulation for furnaces** (`furnace-hot-zone-graphite-insulation`)
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-hot-zone-graphite-insulation).
- **Vacuum pumps, halogen gas handling and scrubbers** (`furnace-vacuum-pumps-gas-scrubbing`)
  - the same product: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-vacuum-pumps-gas-scrubbing).
- **Heavy fabricated chambers** (`large-fabricated-vessels-melt`)
  - the same product: Heavy fabricated chambers and cranes for 20 t ingot furnaces in aero-engines (`large-fabricated-vessels-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (large-fabricated-vessels-melt).
- **Molybdenum and tungsten heating elements, shields** (`molybdenum-tungsten-heating-elements`)
  - the same product: Molybdenum and tungsten sheet, rod and heating elements in rare-earth-magnets (`molybdenum-tungsten-heating-elements`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenum-tungsten-heating-elements).
  - the same product: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Mo/W worked parts from the same shops.
- **Furnace controls, thermocouples and process software** (`furnace-controls-software-var`)
  - the same product: Arc control and process-monitoring software (drip-short, melt-rate control) in aero-engines (`furnace-controls-software-var`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-controls-software-var).
- **High-purity tin (Sn) for LMC baths** (`tin-high-purity`)
  - the same product: High-purity tin for droplet generators in ai-chips (`tin-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (tin-high-purity).
- **High-purity alumina powder** (`high-purity-alumina-powder`)
  - a shared input: Porcelain and silicone-composite housings for bushings in electrical-distribution (`bushing-housings`) [hypothesis, research]. High-alumina porcelain uses alumina powder.
  - a shared input: High-voltage porcelain, alumina ceramic and silicone-rubber housings in electrical-distribution (`ceramic-porcelain`) [hypothesis, research]. Interrupter envelope ceramic uses the same high-purity alumina powder.
  - a shared input: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. High-purity alumina powder used for envelope ceramics.
  - the same product: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-alumina-powder).
- **Isostatic presses and high-temperature sintering kilns for ceramics** (`cold-isostatic-presses-and-sintering-kilns`)
  - shared equipment: Porcelain and silicone-composite housings for bushings in electrical-distribution (`bushing-housings`) [hypothesis, research]. Isostatic presses and kilns used for ceramics.
  - shared equipment: High-voltage porcelain, alumina ceramic and silicone-rubber housings in electrical-distribution (`ceramic-porcelain`) [hypothesis, research]. Isostatic presses and sintering kilns are used for ceramic forming here too.
- **EDM brass and coated wire** (`edm-wire-electrode`)
  - the same product: EDM brass and coated wire in cooling (`edm-wire-electrode`) [hypothesis, same_id]. Both chains have a node with the same node id (edm-wire-electrode).
  - a shared input: Precision wire EDM machines for die cutting in cooling (`wire-edm-machines`) [hypothesis, research]. Brass/coated EDM wire is the consumable of the same machines
- **High-purity quartz sand and lump** (`high-purity-quartz-sand`)
  - the same product: High-purity quartz sand and lump in aero-engines (`high-purity-quartz-sand`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-quartz-sand).
- **Electric arc fusion furnaces, mills and classifiers** (`fused-silica-melting-furnaces`)
  - the same product: Quartz fusion furnaces and glass-working lathes in optical (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
  - the same product: Electric arc fusion furnaces, mills and classifiers in aero-engines (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
- **Precision cast pump housings and rotors** (`pump-rotor-housing-castings`)
  - the same product: Precision cast iron housings and machined lobe rotors for Roots and screw pumps in aero-engines (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
  - the same product: Precision cast pump housings and rotors in rare-earth-magnets (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
- **Vacuum pump oils and diffusion pump fluids** (`vacuum-pump-fluids`)
  - the same product: Vacuum pump oils and PFPE fluids in aero-engines (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
  - the same product: Vacuum pump oils and diffusion pump fluids in rare-earth-magnets (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
- **Precision machining and balancing equipment for turbo rotors** (`rotor-balancing-5-axis-machining`)
  - the same product: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Turbo rotor balancing equipment.
- **Zirconia milling beads and mill liners** (`bead-mill-media`)
  - the same product: Zirconia milling beads and mill liners in ai-chips (`bead-mill-media`) [hypothesis, same_id]. Both chains have a node with the same node id (bead-mill-media).
- **Chlorine / fluorine-bearing purification gases** (`halogen-purification-gases`)
  - the same product: Halogen gases (chlorine/freon) for purification in optical (`halogen-purification-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (halogen-purification-gases).
- **Halogen purification and CVD SiC coating furnaces** (`graphite-purification-furnaces`)
  - the same product: Halogen purification and graphitization furnaces in optical (`graphite-purification-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-purification-furnaces).
- **Hydrogen reduction furnaces, high-temperature sintering furnaces, rolling and forging mills** (`hydrogen-reduction-and-sintering-furnaces`)
  - the same product: Hydrogen sintering furnaces, swaging and rolling lines for W and Mo in rare-earth-magnets (`hydrogen-sintering-swaging-rolling-wm`) [hypothesis, research]. Same family of hydrogen reduction and high-temperature sintering furnaces and rolling and forging mills for W/Mo; the same furnace vendors serve both.
- **High-capacity vacuum pump trains** (`vacuum-pumping-systems-melt`)
  - the same product: High-capacity vacuum pump trains in electrical-distribution (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: Dry, oil-sealed and Roots vacuum pump trains in rare-earth-magnets (`dry-roots-vacuum-pump-trains`) [hypothesis, research]. Same pump trains for VIM/VAR furnaces.
  - the same product: High-vacuum pumps and hydrogen-safe systems in rare-earth-magnets (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
- **Rotary kiln calciners and coolers** (`rotary-calciner-kilns`)
  - shared equipment: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. Rotary kiln calciners built by the same thermal-processing vendors; may compete for kiln-builder capacity.
- **Oxygen-free copper tube and bar for water-cooled leads** (`oxygen-free-copper-tube-busbar`)
  - a shared input: Copper tube, copper plate and refrigeration-grade copper in cooling (`copper-tube`) [hypothesis, research]. Oxygen-free copper tube uses the same refined cathode and drawing capacity.
- **Capacitor winding and impregnation equipment** (`capacitor-winding-machines`)
  - the same makers: Condenser-core winding machines, vacuum impregnation and curing autoclaves in electrical-distribution (`vacuum-impregnation-curing-equipment`) [hypothesis, research]. Capacitor winding and impregnation equipment is a related winding plus vacuum impregnation machine class and may share builders.
- **SiC PVT crystal growth furnaces (induction-heated)** (`pvt-sic-growth-furnaces`)
  - the same product: SiC PVT crystal growth furnaces (induction-heated) in cooling (`pvt-sic-growth-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (pvt-sic-growth-furnaces).
- **Carbon and alloy steel pipe, fittings, flanges and valves** (`carbon-alloy-steel-pipe-fittings`)
  - the same makers: Valves, sensors and electronic expansion valves in cooling (`valves-controls`) [hypothesis, research]. Industrial valve makers (Flowserve, Emerson) overlap with different product lines.
- **Steel plate, sections and fasteners for light fabrication** (`structural-steel-plate`)
  - a shared input: Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) in electrical-distribution (`tank-cooling`) [hypothesis, research]. Steel plate and sections for fabrication.
- **Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface** (`sic-fibre`)
  - the same product: Polycarbosilane preceramic polymer and chlorosilane feedstock in aero-engines (`polycarbosilane-precursor`) [calculated, research]. Same polymer and silane feedstock feeds SiC fibre for GE Vernova turbine CMC parts.
  - the same product: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-fibre).
- **CVI/CVD furnaces for CMC and fibre coating** (`cvi-furnaces-cmc`)
  - the same product: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, same_id]. Both chains have a node with the same node id (cvi-furnaces-cmc).
- **Methyltrichlorosilane and other silane precursors** (`cvi-precursor-gases`)
  - the same product: Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) in aero-engines (`cvi-precursor-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (cvi-precursor-gases).
- **Thermal barrier, bond and environmental barrier coatings** (`tbc-bond-coatings-aero`)
  - a shared input: MCrAlY bond coat powders and platinum-aluminide coatings in aero-engines (`mcraly-bond-coats`) [hypothesis, research]. Same MCrAlY powders and coating shops serve industrial/aeroderivative turbine blades and vanes (Sulzer publishes MCrAlY note for gas turbines); node id in the gas-turbines chain should be confirmed against all_nodes.json.
  - the same product: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, same_id]. Both chains have a node with the same node id (tbc-bond-coatings-aero).
- **Industrial X-ray tubes and flat-panel detectors** (`xray-tubes-detectors`)
  - the same product: Industrial X-ray tubes and flat-panel detectors in aero-engines (`xray-tubes-detectors`) [hypothesis, same_id]. Both chains have a node with the same node id (xray-tubes-detectors).


## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Howmet Aerospace | NYSE:HWM | unknown (-) | hot-section-airfoils | keep | Cast, machined and coated cooled turbine blades and vanes (airfoils) for industrial gas turbines and jet engines. Engine | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | hot-section-airfoils | keep | Turbine airfoils (blades and vanes) for IGT and aero, plus combustion heat tiles and near-flow-path seals. Vertically in | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | sx-ds-eq-castings | keep | Vacuum investment castings (EQ/DS/SX) of IGT and aero turbine blades and vanes | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | sx-ds-eq-castings | keep | Precision investment-cast IGT and aero turbine airfoils from in-house VIM superalloy. Casting at Deritend, Bochum and Ch | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | superalloy-master-alloy | keep | VIM, VAR and ESR nickel superalloy ingot and billet (Alloy 718/706 class) for discs and forgings, sold into specialty en | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | superalloy-master-alloy | keep | VIM superalloy (cast-grade master alloy) at R&C Sheffield UK and Bochum, used in-house and sold to other casting makers  | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Carpenter Technology Corporation | NYSE:CRS | unknown (-) | superalloy-master-alloy | keep | Premium specialty alloys including nickel- and cobalt-base alloys (wrought superalloy mill products and remelted ingot)  | https://www.sec.gov/Archives/edgar/data/17843/000001784326000034/crs-20260630.htm |
| ATI Inc. (ATI Ladish / Forged Products) | NYSE:ATI | unknown (-) | large-forgings | keep | Superalloy disc and rotor forgings for aero and gas turbines, made from in-house VIM/VAR/ESR ingot | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Molymet (Molibdenos y Metales) | Santiago:MOLYMET | unknown (-) | rhenium | keep | Rhenium metal pellets and ammonium perrhenate from molybdenite roasting | https://www.argusmedia.com/ja/news-and-insights/latest-market-news/2781413-molymet-maritime-house-sign-re-recycling-mou-update |
| Woodward, Inc. | NASDAQ:WWD | unknown (-) | combustion-hardware | keep | Fuel, combustion-control and fluid systems for industrial gas turbines (fuel metering, valves, actuators, combustion con | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| Broadwind, Inc. (Brad Foote Gear Works) | NASDAQ:BWEN | unknown (-) | precision-gearing | keep | Precision-machined gearing components and gearboxes for midsized natural gas turbines (for an unnamed leading OEM). Its  | https://www.sec.gov/Archives/edgar/data/1120370/000143774926007742/bwen20251231_10k.htm |
| CECO Environmental Corp. | NASDAQ:CECO | unknown (-) | inlet-exhaust-emissions | keep | Emissions-control and exhaust systems (exhaust, SCR/emissions management) for large natural gas power generation project | https://www.cecoenviro.com/wp-content/uploads/2024/02/Aarding-Gas-Turbine-Exhaust-Brochure.pdf |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | seamless-rolled-rings | keep | Seamless rolled rings (mostly nickel superalloy) for jet engines and gas turbines | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | combustor-sheet-alloys | keep | Nickel-based alloys in plate, sheet and strip (AA&S segment), sold into specialty energy including gas turbines. Which c | https://www.sec.gov/Archives/edgar/data/1018963/000162828026068145/ati-20260927.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | hafnium | keep | Hafnium and zirconium (reactor-grade zirconium and hafnium alloys, 'pioneered by ATI') from its zirconium operations, pl | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Almonty Industries Inc. | NASDAQ:ALM | unknown (-) | tungsten | keep | Tungsten (WO3) concentrate from the Sangdong mine (South Korea), which reached commercial operation in 2026 and is rampi | https://www.sec.gov/Archives/edgar/data/1670061/000149315226052705/ex99-1.htm |
| Chemours Co (calcined zircon) | NYSE:CC | unknown (-) | ceramic-cores-shell | keep | Calcined zircon for the precision investment casting industry (shell/core filler input) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | tbc-specialty-coatings | keep | In-house advanced coatings on its airfoils, including for heavy-duty and small/mid-size industrial gas turbines | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Saint-Gobain | EPA:SGO | unknown (-) | tbc-specialty-coatings | keep | YSZ thermal spray powders (per existing chain map) | https://www.coatingsolutions.saint-gobain.com/products/thermal-spray/plasma-spray/powders/zirconia-based |
| SECO/WARWICK S.A. (includes Retech Systems) | WSE:SWG | unknown (-) | large-vacuum-chambers-controls | keep | Vector vacuum furnaces, VIM JetCaster (25 kg) furnaces for DS and single crystal castings, VIM equiaxed casting furnaces | https://www.secowarwick.com/en/news/secowarwick-signs-a-new-contract-in-the-chinese-aviation-sector/ |
| The Chemours Company | NYSE:CC | unknown (-) | calcined-zircon-flour | keep | Calcined zircon for precision investment casting, foundry, ceramics (mined at Starke, Florida and Offerman, Georgia per  | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| USA Rare Earth, Inc. | NASDAQ:USAR | unknown (-) | heavy-rare-earth-separation-yttrium | keep | Yttrium oxide samples (Oct 2026), yttrium metal via LCM; Serra Verde feed | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| Alpha & Omega Semiconductor | NASDAQ:AOSL | unknown (-) | 8-inch-silicon-wafer-foundry | keep | Own 8-inch Oregon fab for MOSFET, IGBT | https://www.sec.gov/Archives/edgar/data/1387467/000162828026059261/aosl-20260630.htm |
| Rogers Corporation (curamik) | NYSE:ROG | unknown (-) | amb-dbc-ceramic-substrates | keep | DBC and AMB ceramic substrates (curamik) via Advanced Electronics Solutions segment | https://www.sec.gov/Archives/edgar/data/84748/000008474826000057/rog-20260930.htm |
| NGK Insulators / NGK Electronics Devices | TSE:5333 | unknown (-) | amb-dbc-ceramic-substrates | keep | Si3N4 AMB substrates | https://www.mynewsdesk.com/ngk/pressreleases/ngk-decides-to-increase-production-capacity-of-amb-substrates-for-power-semiconductor-modules-by-approximately-2-dot-5-times-3312158 |
| SIFCO Industries | NYSE American:SIF | unknown (-) | rotor-wheels-discs-shafts | keep | Forgings and machined components for aircraft and industrial gas and steam turbine engines (mostly smaller discs, rings  | https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm |
| Siemens Energy AG | XETRA:ENR | unknown (-) | gt-industrial-midsize | keep | SGT-400, SGT-800 (about 12-62 MW) industrial gas turbines (Finspang, Sweden) plus Dresser-Rand/aero legacy | https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/ |
| Baker Hughes Company | NASDAQ:BKR | unknown (-) | gt-industrial-midsize | keep | NovaLT 5/12/16 small-to-medium industrial gas turbines (Florence, Italy), drivers and power gen | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| GE Vernova | NYSE:GEV | unknown (-) | gt-industrial-midsize | keep | LM2500/LM6000 aeroderivative and small frame (6B) units that overlap the 5-60 MW class | https://www.sec.gov/Archives/edgar/data/1469395/000129281426002185/pamform20f_2025.htm |
| INNIO N.V. (Jenbacher, Waukesha) | US (IPO June 2026; exact exchange not verified):INIO | unknown (-) | recip-gas-gensets | keep | Jenbacher and Waukesha gas reciprocating engines and data center power plants; production in Austria, US, Canada | https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm |
| Wartsila Oyj | Nasdaq Helsinki:WRT1V | unknown (-) | recip-gas-gensets | keep | 34SG/50SG gas engine power plants; over 1.6 GW US data center engine orders (412 MW Ohio, 790 MW Texas, 429 MW utility) | https://www.wartsila.com/dnk/media/news/23-04-2026-wartsila-continues-to-expand-its-data-center-footprint-with-new-790-mw-order-in-texas-the-next-data-center-alley-3744599 |
| Cummins Inc. | NYSE:CMI | unknown (-) | recip-gas-gensets | keep | Natural gas and diesel gensets for data centers (QSK series), competitor to Caterpillar and mtu | https://www.sec.gov/Archives/edgar/data/26172/000002617226000009/cmi-20251231.htm |
| Power Solutions International | Nasdaq:PSIX | unknown (-) | recip-gas-gensets | keep | Spark-ignited engines and power systems (smaller, up to about 1 MW class); majority-influenced by Weichai America | https://www.sec.gov/Archives/edgar/data/1137091/000162828026071065/psix-20260930.htm |
| Donaldson Company | NYSE:DCI | unknown (-) | inlet-exhaust-emissions | keep | Gas turbine inlet filtration, silencers (Donasonic), inlet bleed heat | https://www.sec.gov/Archives/edgar/data/29644/000002964426000085/dci-20260731.htm |
| Doncasters / DPC Holdings | NYSE:DPC | unknown (-) | airfoil-machining | keep | Machined airfoils, cooling-hole drilling services | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm |
| Siemens Energy service network | XETRA:ENR | unknown (-) | hot-gas-path-repair | keep | OEM repair for Siemens/Westinghouse fleets | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Mitsubishi Heavy Industries (Mitsubishi Power) | TSE:7011 | unknown (-) | hot-gas-path-repair | keep | OEM repair for M701/H-class fleets | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Baker Hughes (Gas Technology Services) | NASDAQ:BKR | unknown (-) | hot-gas-path-repair | keep | OEM service/repair for its own turbines | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Caterpillar (Solar Turbines) | NYSE:CAT | unknown (-) | hot-gas-path-repair | keep | OEM repair for Solar fleets | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Hurco Companies | Nasdaq:HURC | unknown (-) | core-die-machining-equipment | keep | CNC machining centres including SRT five-axis line, built via Taiwan facility | https://www.sec.gov/Archives/edgar/data/315374/000110465926002512/hurc-20251031x10k.htm |
| Elmet Group Co. | NASDAQ (unconfirmed):ELMT | unknown (-) | mo-w-powder-sintering-capacity | keep | Tungsten and molybdenum powder, mill products and components (CMC division); plans 5x tungsten powder capacity | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| AMETEK (Land Instruments International, UK) | NYSE:AME | unknown (-) | high-temp-thermocouples-pyrometers | keep | Land is a long-established infrared and optical pyrometer / thermal imaging maker for metals and furnaces; AMETEK 10-K d | https://www.sec.gov/Archives/edgar/data/1037868/000103786826000016/ame-20251231.htm |
| Vishay Precision Group | NYSE:VPG | unknown (-) | load-cells-strain-gauges | keep | Foil strain gages and strain-gage load cells and force transducers (VPG Transducers, Stress-Tek); load cell production m | https://www.sec.gov/Archives/edgar/data/1487952/000143774926005982/vpg20251231_10k.htm |
| Kulicke and Soffa Industries | NASDAQ:KLIC | unknown (-) | module-packaging-equipment | keep | ASTERION wire and ribbon wedge bonders, pin and terminal welding, AVALINE clip attach for power modules | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| ASMPT | HKEX:0522 | unknown (-) | module-packaging-equipment | keep | SilverSAM silver sintering system, die attach, wire bonding for high-power modules | https://semi.asmpt.com/en/solutions/Power/high-power/ |
| Amtech Systems | NASDAQ:ASYS | unknown (-) | module-packaging-equipment | keep | Furnaces for DBC substrate, brazing and sintering (substrate and process furnaces, not module sintering presses) | https://www.sec.gov/Archives/edgar/data/720500/000095017024135825/asys-20240930.htm |
| Wolfspeed | NYSE:WOLF | unknown (-) | sic-substrates | keep | Bare and epitaxial SiC wafers, 150 and 200 mm, vertically integrated with its own devices | https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | sic-substrates | keep | 100/150/200 mm SiC substrates (semi-insulating and conductive) | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| IDEX (FTL Seals Technology) | NYSE:IEX | unknown (-) | bearings-seals | keep | High-integrity rotary seals and specialty bearings for power generation | https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm |
| Mistras Group | NYSE:MG | unknown (-) | ndt-ct-inspection | keep | NDT services and instruments | https://www.sec.gov/Archives/edgar/data/1436126/000162828026068961/mg-20260930.htm |
| Jiangsu/Anhui Yingliu Electromechanical (Anhui Yingliu) | SSE:603308 | unknown (-) | hot-section-airfoils | not_checked | Cast and machined F/H-class gas turbine blades for Siemens Energy (China), plus aero-engine and gas turbine hot-section  | https://news.qq.com/rain/a/20260424A07FAD00 |
| Azad Engineering | NSE/BSE:AZAD | unknown (-) | hot-section-airfoils | keep_flagged | Precision-machined and finished hot-section nozzle vane segments and turbine airfoils for MHI gas turbines. It also make | https://www.business-standard.com/markets/news/azad-engineering-stock-flies-14-after-order-win-from-japan-s-mitsubishi-124110400167_1.html |
| Anhui Yingliu Electromechanical | SSE:603308 | unknown (-) | sx-ds-eq-castings | not_checked | Vacuum investment castings of F/H-class gas turbine blades (Siemens Energy) and aero-engine hot-section parts | https://news.qq.com/rain/a/20260424A07FAD00 |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | sx-ds-eq-castings | keep_flagged | VIM superalloy and titanium investment castings (subsidiary Aerolloy), including for industrial gas turbine applications | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| PTC Industries / Aerolloy Technologies | NSE:PTCIL | unknown (-) | superalloy-master-alloy | keep_flagged | VIM superalloy ingots (and castings) | https://themachinemaker.com/news/aerolloy-technologies-commissions-world-class-vim-facility-to-manufacture-superalloys-and-large-investment-castings/ |
| Japan Steel Works | TSE:5631 | unknown (-) | large-forgings | keep_flagged | Large steel forgings (rotor shafts) from Muroran; turbine use in the latest filing not stated | https://finance-frontend-pc-dist.west.edge.storage-yahoo.jp/disclosure/20260713/20260710591715.pdf |
| PTC Industries / Aerolloy | NSE:PTCIL | unknown (-) | large-forgings | keep_flagged | Open-die forgings on a new 4,500/5,100 t press (aero focus; IGT wheels not confirmed) | https://www.angelone.in/news/stocks/ptc-industries-subsidiary-aerolloy-expands-aerospace-manufacturing-with-new-forging-system |
| Howmet Aerospace (rolled rings) | NYSE:HWM | unknown (-) | large-forgings | keep_flagged | Seamless rolled superalloy rings for aircraft engines and gas turbines. These are adjacent to wheels and discs, not whee | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Centerra Gold (Langeloth Metallurgical Facility) | TSX / NYSE:CG / CGAU | unknown (-) | rhenium | keep_flagged | Ammonium perrhenate and rhenium metal pellets, recovered as by-products of roasting molybdenum concentrate at Langeloth, | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| Oerlikon Metco (OC Oerlikon) | SIX:OERL | unknown (-) | yttria-ysz-powder | keep_flagged | YSZ thermal spray powders for TBC; recycling yttrium | https://www.mining.com/web/rare-earth-shortages-worsen-in-us-aerospace-chips-despite-trade-truce/ |
| USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) | NASDAQ:USAR | unknown (-) | yttria-ysz-powder | keep_flagged | Yttrium-bearing heavy mixed rare earth carbonate (MREC) from Serra Verde's Pela Ema mine in Brazil, with sales from Nov  | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| Morgan Advanced Materials (Technical Ceramics / Certech) | LSE:MGAM | unknown (-) | ceramic-cores-shell | keep_flagged | Merchant silica/alumina ceramic cores for investment-cast turbine blades (aero-led, IGT share unknown) | https://www.nasdaq.com/articles/morgan-advanced-materials-h1-earnings-call-highlights |
| Howmet Aerospace (captive cores) | NYSE:HWM | unknown (-) | ceramic-cores-shell | keep_flagged | Captive ceramic cores for its own IGT and aero castings (Morristown TN, Whitehall MI) | https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| DPC Holdings (Doncasters, captive cores) | NYSE:DPC | unknown (-) | ceramic-cores-shell | not_checked | Captive large ceramic cores and investment shells for IGT airfoils at Bochum | https://www.foundrymag.com/molds-cores/news/55369906/investment-casting-plant-expansion-underway-doncasters-precision-castings |
| Azad Engineering Ltd | NSE/BSE:AZAD | unknown (-) | combustion-hardware | keep_flagged | Precision-machined combustion commodities, blades and vanes for Siemens Energy gas turbines. Prior-run notes, not re-ver | https://powerline.net.in/2025/01/31/azad-engineering-secures-90-1-million-euros-contract-with-siemens-energy/ |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | combustion-hardware | keep_flagged | For industrial gas turbines: combustion heat tiles and near-flow-path seals, turbine airfoils (blades and vanes) and VIM | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Parker Hannifin Corp | NYSE:PH | unknown (-) | combustion-hardware | keep_flagged | Fuel nozzles for turbine engines, supplied through a joint venture with GE Aerospace (aero). Its role in IGT combustion  | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| Azad Engineering Ltd | NSE/BSE:AZAD | unknown (-) | compressor-airfoils | keep_flagged | Rotating and stationary compressor and turbine airfoils for advanced gas turbines (GE Vernova); stator vanes and rotor b | https://powerline.net.in/2025/01/20/azad-engineering-signs-supply-agreement-with-ge-vernova-international-for-112-million/ |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | casings-frames | keep_flagged | Investment castings (airfoils and structural parts) and seamless rolled rings, primarily for aircraft engines and gas tu | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Guizhou Hangyu Technology Development Co., Ltd. | Shanghai STAR Market:688239 | unknown (-) | casings-frames | keep_flagged | Ring-rolled and die forgings for aero engines and gas turbines (casing flange and structural rings) | https://wap.eastmoney.com/a/202610203901579850.html |
| Guizhou Hangyu Technology Development Co., Ltd. | Shanghai STAR Market:688239 | unknown (-) | seamless-rolled-rings | keep_flagged | Ring-rolled forgings (superalloy, titanium, steel) for aero engines and gas turbines | https://wap.eastmoney.com/a/202610203901579850.html |
| Glencore | LSE:GLEN | unknown (-) | cobalt | keep_flagged | Cobalt hydroxide (DRC: KCC, Mutanda) and refined cobalt metal (cathode at Nikkelverk, Norway; briquettes at Murrin Murri | https://www.sec.gov/Archives/edgar/data/1727255/000168316825001251/chilean_ex9901.htm |
| CMOC Group | HKEX / SSE:3993.HK / 603993.SS | unknown (-) | cobalt | keep_flagged | Cobalt hydroxide (an intermediate, not superalloy-grade metal) from the Tenke Fungurume and Kisanfu mines in the DRC | https://www.spglobal.com/energy/en/news-research/latest-news/metals/112326-drc-temporarily-suspends-cobalt-exports |
| Umicore | Euronext Brussels:UMI | unknown (-) | cobalt | keep_flagged | Refining of cobalt into chemicals and fine powders at Kokkola (formerly Freeport Cobalt), from prior knowledge. Superall | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Sumitomo Metal Mining | TSE:5713 | unknown (-) | cobalt | keep_flagged | Electrolytic cobalt metal from the Niihama nickel refinery, fed with mixed sulphide from Philippine HPAL plants (Coral B | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Sherritt International | TSX:S | unknown (-) | cobalt | keep_flagged | Refined cobalt (powder/briquettes) at the Fort Saskatchewan refinery, from mixed sulphides from the Moa joint venture in |  |
| Zhejiang Huayou Cobalt | SSE:603799 | unknown (-) | cobalt | keep_flagged | Cobalt chemicals and cobalt metal products. It also holds stakes in Indonesian HPAL plants producing mixed hydroxide (pr |  |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mcraly-bond-coats | keep_flagged | In-house advanced coatings on its own cast IGT airfoils (captive, not sold separately) | https://www.howmet.com |
| Fujimi Incorporated | TSE:5384 | unknown (-) | mcraly-bond-coats | keep_flagged | Thermal-spray powders. Whether it makes MCrAlY grades, and whether it is qualified on IGT parts, was not verified. | https://www.fujimiinc.co.jp |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Vector single-chamber high-pressure gas-quench vacuum furnaces for solution, age and braze cycles on gas turbine compone | https://www.secowarwick.com/en/?p=198693 |
| PVA TePla | XETRA:TPE | unknown (2026-05) | vacuum-heat-treat-braze | keep_flagged | Industrial vacuum systems including vacuum brazing and heat-treatment furnaces. The company is mostly exposed to semicon | https://www.pvatepla.com |
| Chugai Ro | TSE:1964 | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Industrial furnaces including vacuum heat-treatment furnaces. IGT exposure was not verified. | https://www.chugai.co.jp |
| Bodycote | LSE:BOY | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Toll vacuum heat treatment, brazing and HIP services, including for IGT parts | https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm |
| Tocalo | TSE:3433 | unknown (-) | thermal-spray-equipment | keep_flagged | Thermal-spray coating services. Gas-turbine hot-section exposure is unverified. | https://www.tocalo.co.jp |
| Prodways Group | Euronext Paris:PWG | unknown (-) | core-tooling-am | keep_flagged | DLP/MOVINGLight printers that can print technical ceramics. Use for casting cores was not verified. | https://www.lithoz.com/en/applications/aerospace/ |
| Makino Milling Machine | TSE:6135 | unknown (-) | airfoil-machining | keep_flagged | Machining centers with grinding capability (which replaced creep-feed grinders at Rolls-Royce Derby), EDM hole drilling  | https://mmsonline.com/articles/blade-grindings-need-for-speed |
| Starrag Group | SIX:STGN | unknown (-) | airfoil-machining | keep_flagged | 5-axis turbine blade and vane milling machines (prior knowledge) | https://www.starrag.com |
| Okamoto Machine Tool Works | TSE:6125 | unknown (-) | airfoil-machining | keep_flagged | Surface and creep-feed grinding machines | https://www.okamoto.co.jp |
| Sodick | TSE:6143 | unknown (-) | airfoil-machining | keep_flagged | EDM machines including small-hole EDM drilling | https://www.sodick.co.jp |
| Park-Ohio Holdings (Ajax-CECO-Erie Press, Ajax Tocco) | NASDAQ:PKOH | unknown (-) | forging-presses-ring-mills | not_checked | Engineers and installs mechanical forging presses and services the North American installed base of presses and hammers. | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | forging-presses-ring-mills | keep_flagged | Large forging presses (it has built a 10,000 t press, per the node brief) and HIP equipment | https://www.kobelco.co.jp/english/ |
| Danieli | Borsa Italiana:DAN | unknown (-) | forging-presses-ring-mills | keep_flagged | Open-die forging presses and manipulators (prior knowledge) | https://www.danieli.com |
| Bodycote | LSE:BOY | unknown (-) | hip-services | keep_flagged | HIP toll services (over 50 HIP vessels) plus heat treatment and brazing for aero and IGT castings | https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | hip-services | keep_flagged | HIP equipment | https://www.kobelco.co.jp/english/ |
| Sulzer | SIX:SUN | unknown (-) | hot-gas-path-repair | keep_flagged | Gas turbine component repair and recoating (HICoat XTR TBC for F-class buckets) | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| GE Vernova | NYSE:GEV | unknown (-) | hot-gas-path-repair | keep_flagged | OEM repair centers for hot-gas-path parts (Greenville, Singapore) | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| KEPCO KPS | KRX:051600 | unknown (-) | hot-gas-path-repair | keep_flagged | Power plant maintenance, including gas turbine overhaul and hot-part repair (prior knowledge, unverified) | https://www.sec.gov/Archives/edgar/data/887225/000119312526190113/d86100d20f.htm |
| Siemens Energy and Mitsubishi Heavy Industries service networks | XETRA / TSE:ENR / 7011 | unknown (-) | hot-gas-path-repair | keep_flagged | OEM hot-gas-path repair and life-extension services for their own fleets | https://www.powermag.com/gas-turbine-supply-chain-bottlenecks-could-reshape-the-generation-mix-in-2030-and-beyond/ |
| PVA TePla AG | Xetra:TPE | unknown (-) | vacuum-melting-casting-furnaces | keep_flagged | Vacuum and crystal-growing systems, including some metallurgical vacuum furnaces; turbine DS link unconfirmed. | https://www.secowarwick.com/en/ |
| ULVAC Inc. | Tokyo:6728 | unknown (-) | vacuum-melting-casting-furnaces | keep_flagged | Vacuum induction melting and sintering furnaces (named as a supplier in EMAT 10-Q for rare earth work); DS/SX casting no | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Morgan Advanced Materials (Certech) | LSE:MGAM | unknown (-) | ceramic-cores-shell | keep_flagged | Merchant injection-molded ceramic cores (P-52 material) for investment casting of turbine blades, made at Certech sites  | https://www.morganadvancedmaterials.com/en-gb/news-and-events/news/news-archive/half-year-2026-financial-results/ |
| Noritake Co., Limited | TSE:5331 | unknown (-) | ceramic-cores-shell | keep_flagged | Ceramic cores for precision casting (hollow turbine blades); researching 3D-printed cores | https://www.noritake.co.jp/eng/products/ceramic/middles/detail/113/ |
| Oerlikon (Metco) | SIX:OERL | unknown (-) | tbc-specialty-coatings | keep_flagged | YSZ, MCrAlY and other thermal spray powders and spray equipment; HOSP YSZ is its largest TBC material line | https://www.edisongroup.com/spark/oerlikon-six-oerl-materials-strength-drives-fy26-guidance-upgrade/ |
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
| Vishay Precision Group, Inc. | NYSE:VPG | unknown (-) | furnace-control-software-weighing | not_checked | Strain-gage load cells and force measurement (Stress-Tek, KELK) and foil strain gauges used in precision weighing; no ev | https://www.sec.gov/Archives/edgar/data/1487952/000143774926005982/vpg20251231_10k.htm |
| SECO/WARWICK S.A. (Retech Systems) | WSE:SWG | unknown (-) | furnace-control-software-weighing | not_checked | DS/SC and VIM furnaces with in-house PLC/PC control and closed-loop temperature and withdrawal control. | https://www.secowarwick.com/wp-content/uploads/2016/03/Vacuum-Induction-Melting-Furnaces-VIM.pdf |
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | mf-induction-power-supplies | not_checked | Induction heating and melting systems, including power supplies, from the Engineered Products segment (Ajax Tocco Magnet | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| Koppers Holdings Inc. | NYSE:KOP | unknown (-) | needle-coke-pitch-isographite | keep_flagged | Coal tar pitch (carbon pitch) via CMC segment; used for aluminum anodes and steel/graphite electrodes; binder pitch for  | https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm |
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
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Separated rare earth oxides incl. yttrium oxide; largest Chinese separator | https://news.metal.com/newscontent/103123160/China-Northern-Rare-Earth-Plans-to-Invest-153-Million-to-Establish-a-Joint-Venture-with-Jinlong-Rare-Earth-to-Build-a-5000-mt-Rare-Earth-Oxide-Separation-Production-Line-Project |
| Xiamen Tungsten (Jinlong Rare Earth) | SSE:600549 | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Rare earth separation incl. yttrium via Jinlong Rare Earth | https://rareearthexchanges.com/news/north-south-alliance-northern-rare-earth-and-xiamen-tungstens-jinlong-win-approval-for-new-separation-project/ |
| Shenghe Resources Holding | SSE:600392 | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Rare earth separation/trading incl. heavy REEs (yttrium unverified) | https://news.metal.com/newscontent/103123160 |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | REE oxide separation at White Mesa; yttrium oxide unverified | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | European separation at Silmet (yttrium unverified) | https://rareearthexchanges.com/news/yttrium-the-quiet-rare-earth-powering-modern-technology-and-why-its-in-short-supply/ |
| Solvay / Syensqo (La Rochelle) | Euronext Brussels:SOLB | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Historic rare earth separation at La Rochelle (yttrium unverified) | https://rareearthexchanges.com/news/yttrium-the-quiet-rare-earth-powering-modern-technology-and-why-its-in-short-supply/ |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Japanese rare earth separation; plans refinery for Dy/Tb/Y (Nikkei, June 2026) | https://www.cruxinvestor.com/posts/japans-shrinking-yttrium-stockpiles-put-a-premium-on-non-chinese-processors |
| Infineon Technologies | XETRA:IFX | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | IGBT dies on own 200 mm and 300 mm lines (Regensburg, Kulim, Dresden, Villach) | map-record |
| Mitsubishi Electric | TSE:6503 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | IGBT dies on in-house 200 mm lines, for own modules | map-record |
| Fuji Electric | TSE:6504 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | IGBT dies on in-house 200 mm lines (Matsumoto, Yamanashi) | map-record |
| Hua Hong Semiconductor | HKEX/SSE STAR:1347.HK / 688347.SS | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 8-inch foundry capacity including IGBT; three 8-inch fabs in Shanghai | https://www.cls.cn/detail/2369925 |
| China Resources Microelectronics | SSE STAR:688396 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | IDM with 6- and 8-inch lines making MOSFET and IGBT | https://www.cls.cn/detail/2369925 |
| Hangzhou Silan Microelectronics | SSE:600460 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | IDM with 8-inch lines making IGBT, MOSFET | https://www.cls.cn/detail/2369925 |
| Vanguard International Semiconductor | TWSE:5347 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 8-inch foundry capacity for power/BCD | https://www.trendforce.com/news/2026/01/14/news-8-inch-foundries-may-raise-prices-5-20-potentially-benefiting-umc-psmc-vanguard/ |
| Powerchip Semiconductor Manufacturing (PSMC) | TWSE:6770 | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 8-inch foundry capacity | https://www.trendforce.com/news/2026/01/14/news-8-inch-foundries-may-raise-prices-5-20-potentially-benefiting-umc-psmc-vanguard/ |
| United Microelectronics (UMC) | TWSE/NYSE:2303 / UMC | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 8-inch foundry and USJC 300 mm IGBT line with Denso | https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm |
| STMicroelectronics | NYSE/Euronext Paris:STM | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 200 mm fabs (Agrate, Ang Mo Kio, Catania) for power MOS; IGBT share unverified | https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm |
| Vishay Intertechnology | NYSE:VSH | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 8-inch fab in Itzehoe, 12-inch under construction; IGBT/MOSFET modules | https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm |
| Tower Semiconductor | NASDAQ/TASE:TSEM | unknown (-) | 8-inch-silicon-wafer-foundry | keep_flagged | 200 mm fabs (Fab 5 Japan to NTCJ per restructuring); power foundry | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Kyocera | TSE:6971 | unknown (-) | amb-dbc-ceramic-substrates | keep_flagged | Si3N4/AlN ceramic substrates and metallised ceramics (named on map) | https://www.eenewseurope.com/en/ngk-looks-to-europe-as-it-doubles-power-substrate-production/ |
| Ferrotec Holdings | TSE:6890 | unknown (-) | amb-dbc-ceramic-substrates | keep_flagged | DBC/AMB substrates (map record; Chinese operations) | map-record |
| Denka | TSE:4061 | unknown (-) | amb-dbc-ceramic-substrates | keep_flagged | Si3N4 ceramic substrates and AMB (named on map; from knowledge) | map-record |
| Maruwa | TSE:5344 | unknown (-) | amb-dbc-ceramic-substrates | not_checked | AlN/alumina/Si3N4 ceramic substrates (knowledge) | https://www.marketscreener.com/ |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | isostatic-graphite-blocks-purification | not_checked | POCO premium fine-grain graphite (EDM electrodes, hot glass contact materials, aerospace, optical, semiconductor); isost | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | isostatic-graphite-blocks-purification | keep_flagged | Isostatic graphite (IG series), the largest dedicated isostatic graphite maker (hypothesis from my knowledge; no source  | https://www.tanso.co.jp |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | isostatic-graphite-blocks-purification | keep_flagged | Fine-grain isostatic graphite and SiC-coated graphite alongside graphite electrodes and carbon black (knowledge, not sou | https://www.tokaicarbon.co.jp |
| SGL Carbon SE | XETRA:SGL | unknown (-) | isostatic-graphite-blocks-purification | not_checked | Isostatic and extruded specialty graphite (Graphite Solutions) (knowledge) | https://www.sglcarbon.com |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | isostatic-graphite-blocks-purification | not_checked | Isostatic graphite (Columbia, Tennessee plant; European plants) (press article) | https://www.wardsauto.com/news/archive-auto-Synthetic-graphite-manufacturer-Mersen-opens-tennessee-plant/688248/ |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | isostatic-graphite-blocks-purification | not_checked | Isostatic graphite and SiC-coated graphite (ceramics segment) (knowledge) | https://www.ibiden.com |
| Fangda Carbon New Material Co., Ltd. | SSE:600516 | unknown (-) | isostatic-graphite-blocks-purification | not_checked | Graphite electrodes and special/isostatic graphite (Chinese makers per prior map; not confirmed) | https://q.stock.sohu.com/cn/832175/srgc.shtml |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 | unknown (-) | isostatic-graphite-blocks-purification | not_checked | Special graphite (molded and isostatic), 2024 sales about 13,600 t, revenue about CNY 300m | https://q.stock.sohu.com/cn/832175/srgc.shtml |
| GE Vernova | NYSE:GEV | unknown (-) | gt-aeroderivative | not_checked | LM2500, LM2500XPRESS, LM6000, TM2500 and LM9000 aeroderivative packages; dominant installed base | https://www.sec.gov/Archives/edgar/data/1701605/000170160525000035/form10-kex103filingcopy.htm |
| Baker Hughes | NASDAQ:BKR | unknown (-) | gt-aeroderivative | not_checked | LM-family aero-derivative turbines for oil and gas and mechanical drive via the GE ADGTJV licence (BH field of use) | https://www.sec.gov/Archives/edgar/data/1701605/000170160525000035/form10-kex103filingcopy.htm |
| GE Aerospace | NYSE:GE | unknown (-) | gt-aeroderivative | not_checked | Owner of the underlying jet core designs (CF6, LM2500 gas generator) and JV partner; also uses LM2500 for marine and mob | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Siemens Energy | XETRA:ENR | unknown (-) | gt-aeroderivative | not_checked | SGT-A35 and SGT-A45 aeroderivative units (ex-Rolls-Royce Industrial Trent / RB211, acquired 2014) | https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/ |
| Mitsubishi Heavy Industries (Mitsubishi Power Aero) | TSE:7011 | unknown (-) | gt-aeroderivative | not_checked | FT8 MOBILEPAC and FT4000 aeroderivatives (originating from Pratt & Whitney FT8 design) | https://newswitch.jp/p/50699 |
| Rolls-Royce Holdings (MT30 marine/power) | LSE:RR. | unknown (-) | gt-aeroderivative | keep_flagged | MT30 (about 36 MW, Trent-derived) marine and power aeroderivative; Industrial Trent line sold to Siemens in 2014, MT30 r | https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/ |
| GE Vernova | NYSE:GEV | unknown (-) | gt-heavy-duty | not_checked | HA-class (7HA, 9HA) and F-class (7F, 9F) heavy-duty gas turbines plus services. 2025: 54 heavy-duty units sold (24 HA),  | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Siemens Energy AG | XETRA:ENR | unknown (-) | gt-heavy-duty | keep_flagged | SGT5-9000HL, SGT5-4000F, SGT6-9000HL, SGT6-5000F heavy-duty gas turbines | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Mitsubishi Heavy Industries (Mitsubishi Power) | TSE:7011 | unknown (-) | gt-heavy-duty | not_checked | M501JAC, M701JAC, M501GAC and M701F series heavy-duty gas turbines (Takasago) | https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/ |
| Doosan Enerbility | KRX:034020 | unknown (-) | gt-heavy-duty | keep_flagged | DGT6-300H, 380 MW class H-class gas turbine (combined cycle efficiency over 63%); also large forgings | https://www.segye.com/newsView/20251013514636 |
| Dongfang Electric Corp | SHA (also HKG:1072):600875 | unknown (-) | gt-heavy-duty | keep_flagged | F-class (G50) and E-class gas turbines for China, based on licensed Mitsubishi designs, and a domestic 300 MW class in d | map-record |
| Shanghai Electric Group | SHA (also HKG:2727):601727 | unknown (-) | gt-heavy-duty | keep_flagged | Heavy-duty gas turbines via a joint venture with Ansaldo Energia (licensed GT26 line) | https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/ |
| Bharat Heavy Electricals (BHEL) | NSE:BHEL | unknown (-) | gt-heavy-duty | keep_flagged | Gas turbines under Siemens licence; state-owned majority | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Anhui Yingliu Electromechanical Co. (Yingliu) | SSE:603308 | unknown (-) | hot-section-airfoils | keep_flagged | Investment-cast hot-section blades for Siemens Energy F/H-class turbines (sole China supplier per the map record) | https://www.screener.in/company/AZAD/ |
| PTC Industries Ltd (Aerolloy) | NSE:PTCIL | unknown (-) | hot-section-airfoils | keep_flagged | VIM superalloy investment castings (IGT applications per map record) | https://www.screener.in/company/AZAD/ |
| Mitsubishi Heavy Industries (in-house) | TSE:7011 | unknown (-) | hot-section-airfoils | keep_flagged | In-house casting and machining of its own IGT airfoils, supplemented by Azad | https://www.angelone.in/news/stocks/azad-engineering-share-price-surges-over-2-signs-8-year-contract-with-mitsubishi-heavy-industries |
| GE Vernova / GE Aerospace (in-house and Avio Aero) | NYSE:GEV | unknown (-) | hot-section-airfoils | keep_flagged | Captive casting for its own turbines. Avio Aero is a GE Aerospace unit (NYSE:GE). | https://www.sec.gov/Archives/edgar/data/4281/000110465926025539/tm268347d1_ex99-1.htm |
| Doosan Enerbility (in-house) and HD Hyundai Marine Engine | KRX:034020 | unknown (-) | hot-section-airfoils | keep_flagged | Doosan is developing its own IGT blade casting. HD Hyundai Marine Engine (KRX:071970) has a casting MOU with Doosan. Bot | https://www.angelone.in/news/stocks/azad-engineering-share-price-surges-over-2-signs-8-year-contract-with-mitsubishi-heavy-industries |
| ATI Inc. | NYSE:ATI | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Superalloy and specialty-steel ingot and forged disc/rotor-quality products via ATI Forged Products (ex-Ladish) | https://www.sec.gov/Archives/edgar/data/1067983/000119312526452412/brka-20260930.htm |
| Crawford United (Komtek Forge) | OTC:CRAWA | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Engineered forgings for industrial gas turbine and other markets (smaller parts) | https://www.sec.gov/Archives/edgar/data/47307/000143774925032860/crawa20250930_10q.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Forged jet-engine disks and seamless rolled rings; castings for IGTs. Large IGT rotor wheels not confirmed. | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Japan Steel Works | TSE:5631 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Very large ESR/VAR ingots and rotor forgings (steam turbine, generator, gas turbine shafts and discs) | https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article |
| Kobe Steel | TSE:5406 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Large forgings and heavy press capacity incl. turbine/aerospace forgings | https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article |
| Doosan Enerbility | KRX:034020 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | In-house large rotor forgings (its own DGT6 turbines) and steam-turbine rotors | https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | In-house rotor machining for M501J/JAC; forgings bought from JSW and others | https://www.utilitydive.com/news/mitsubishi-gas-turbine-manufacturing-capacity-expansion-supply-demand/759371/ |
| Guizhou Hangyu Technology | SSE STAR:688239 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Superalloy and titanium forgings (aerospace); gas turbine disc role unconfirmed | https://news.10jqka.com.cn/20261105/c681505153.shtml |
| Paike New Materials (Jiangsu Paike / Pacific forging) | SSE:605123 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Precision ring and disc forgings for aerospace and power; gas turbine casings, turbine discs reported, in supply chains  | https://m.gelonghui.com/news/5237635 |
| Gaona Aero Material | SZSE:300034 | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Superalloy ingot and forgings; disc supply to gas turbines unconfirmed | https://news.10jqka.com.cn/20261105/c681505153.shtml |
| PTC Industries (Aerolloy) | NSE:PTCIL | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | Titanium and superalloy forgings; large open-die press commissioned 2026 (map record) | https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article |
| GE Vernova, Siemens Energy, in-house OEM rotor shops | public | unknown (-) | rotor-wheels-discs-shafts | keep_flagged | In-house machining and assembly of finished rotors | https://www.utilitydive.com/news/siemens-gas-turbine-backlog-nears-70-gw-as-company-expands-manufacturing/827390/ |
| Doosan Enerbility | KRX:034020 | unknown (-) | large-forgings | keep_flagged | In-house large forgings and castings (Changwon), rotors for own turbines | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| Kobe Steel | TYO:5406 | unknown (-) | large-forgings | keep_flagged | Large forgings | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| China First Heavy Industries | SSE:601106 | unknown (-) | large-forgings | keep_flagged | Heavy forgings including turbine and generator rotors (own knowledge) | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| Larsen & Toubro (heavy forgings) | NSE:LT | unknown (-) | large-forgings | keep_flagged | Heavy forgings at Hazira (own knowledge) | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| Mishra Dhatu Nigam (MIDHANI) | NSE:MIDHANI | unknown (-) | large-forgings | keep_flagged | Superalloy melt and forged products (own knowledge) | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| PTC Industries | NSE:PTCIL | unknown (-) | large-forgings | keep_flagged | Open-die forgings, new large press | https://www.powermag.com/cracking-the-power-supply-chain-code/ |
| Freeport-McMoRan | NYSE:FCX | unknown (-) | rhenium | not_checked | Rhenium from molybdenum roasting | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf |
| KGHM Polska Miedz | WSE:KGH | unknown (-) | rhenium | not_checked | Rhenium from copper concentrate processing | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf |
| Jinduicheng Molybdenum Group | SSE:601958 | unknown (-) | rhenium | not_checked | Rhenium and ammonium perrhenate as moly by-product (listed by market research summaries) | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Rhenium-Molybdenum-Research-Competitive-41807894 |
| Daido Steel | TYO:5471 | unknown (-) | superalloy-master-alloy | not_checked | VIM/VAR nickel superalloys and special alloys | https://www.daido.co.jp |
| Nippon Yakin Kogyo | TYO:5480 | unknown (-) | superalloy-master-alloy | keep_flagged | High-nickel alloys, possibly VIM heat-resistant alloys; turbine-grade role unconfirmed | https://www.nyk.co.jp |
| Gaona Aero Material (CISRI-Gaona) | SZSE:300034 | unknown (-) | superalloy-master-alloy | not_checked | Cast and wrought superalloy master alloy and disc billets | https://www.qianzhan.com/analyst/detail/220/260609-b40784ba.html |
| Fushun Special Steel | SSE:600399 | unknown (-) | superalloy-master-alloy | keep_flagged | Superalloy VIM/ESR/VAR ingot and bar | https://www.qianzhan.com/analyst/detail/220/260609-b40784ba.html |
| Jiangsu Tunan Superalloy (Tunan) | SZSE:300855 | unknown (-) | superalloy-master-alloy | not_checked | Superalloy master alloy and castings | https://www.qianzhan.com/analyst/detail/220/260609-b40784ba.html |
| Western Superconducting Technologies | SSE STAR:688122 | unknown (-) | superalloy-master-alloy | not_checked | Superalloy ingot and bar alongside titanium | https://www.sse.com.cn |
| Shenzhen Wanze Group | SZSE:000534 | unknown (-) | superalloy-master-alloy | keep_flagged | Superalloy hot-end castings and master alloy; turbine-area participant | https://news.10jqka.com.cn/field/sr/20260826/59458583.shtml |
| Azad Engineering | NSE:AZAD | unknown (-) | sx-ds-eq-castings | keep_flagged | Machined hot-section nozzle vane segments for MHI (8-year agreement per map record); whether it casts them is unconfirme | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Gangyan Gaona (Beijing Gaona Materials) | SZSE (Shenzhen):300034 | unknown (-) | sx-ds-eq-castings | not_checked | Superalloy master alloy and castings; a social-media post calls it China's leading gas-turbine superalloy blade maker (u | https://xueqiu.com/1407092006/361775339 |
| Anhui Tunan Technology | SZSE (Shenzhen):300855 | unknown (-) | sx-ds-eq-castings | not_checked | Integrated precision castings and master alloy; 2023 superalloy sales about 3,693 t per a social-media post (unverified) | https://xueqiu.com/1407092006/361775339 |
| Wanze Co (Wanze Holdings) | SZSE (Shenzhen):000534 | unknown (-) | sx-ds-eq-castings | not_checked | Map record lists it as Chinese blade candidate; no evidence found. | https://t.cj.sina.com.cn/articles/view/1827021883/6ce6243b00102gv7o |
| Mitsubishi Heavy Industries (in-house) | TSE (Tokyo):7011 | unknown (-) | sx-ds-eq-castings | not_checked | In-house casting of its own turbine blades. | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| ULVAC, Inc. | Tokyo Stock Exchange:6728 | unknown (-) | eb-pvd-coaters | keep_flagged | Large vacuum evaporation and electron-beam deposition systems; turbine-blade EB-PVD supply unverified | https://www.ald-vt.com/?p=1509 |
| IHI Corporation (in-house) | Tokyo Stock Exchange:7013 | unknown (-) | eb-pvd-coaters | keep_flagged | Captive EB-PVD coating of its own blades; machine building unknown | https://www.ald-vt.com/?p=1509 |
| Kawasaki Heavy Industries | TSE:7012 | unknown (-) | gt-industrial-midsize | keep_flagged | GPB gas turbine gensets, about 1.5-30 MW (hypothesis from knowledge) | https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm |
| Mitsubishi Heavy Industries (Mitsubishi Power) | TSE:7011 | unknown (-) | gt-industrial-midsize | keep_flagged | H-25 (about 41 MW) industrial turbine and FT8 aeroderivative packages | https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/070326-interview-mitsubishi-power-gas-turbine-orders-stretch-to-2030-amid-ai-security-demand |
| IHI Corporation | TSE:7013 | unknown (-) | gt-industrial-midsize | keep_flagged | IHI IM270 (about 27 MW) and smaller gas turbines; Niigata Power Systems subsidiary packages (hypothesis) | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Capstone Green Energy Holdings (Capstone Energy Plus) | OTC/Nasdaq (confirm):CGEH | unknown (-) | gt-industrial-midsize | not_checked | Microturbines 30-1000 kW (sub-megawatt end of the class) | https://www.sec.gov/Archives/edgar/data/1009759/000110465926128474/cepl-20260930x10q.htm |
| Bharat Forge | BSE/NSE:500493 | unknown (-) | gt-industrial-midsize | keep_flagged | Entering with 1.25 MW marine gas turbine generators (map record) | https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/070326-interview-mitsubishi-power-gas-turbine-orders-stretch-to-2030-amid-ai-security-demand |
| Chinese makers (Dongfang Electric SZSE/SSE 600875, Shanghai Electric 601727, AECC Aero Engine and Harbin Electric) | public | unknown (-) | gt-industrial-midsize | not_checked | Domestic medium and heavy industrial gas turbines (R0110 about 10 MW class and others); exact products unverified | https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/070326-interview-mitsubishi-power-gas-turbine-orders-stretch-to-2030-amid-ai-security-demand |
| GE Vernova (HRSG business, ex-Alstom) | NYSE:GEV | unknown (-) | hrsg | not_checked | HRSGs bundled with its gas turbines; fabrication-method issue disclosed by Venture Global. | https://www.sec.gov/Archives/edgar/data/2007855/000200785525000010/vginc10-kxye2024.htm |
| Siemens Energy / NEM Energy | XETRA:ENR | unknown (-) | hrsg | not_checked | HRSGs via NEM Energy (Netherlands/Spain/China); search snippet says Korea's MiCo acquired NEM in September 2026 (unverif | https://www.sec.gov/Archives/edgar/data/2071778/000207177826000010/frmi-20251231.htm |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | hrsg | not_checked | HRSGs for its own gas turbine combined-cycle plants (Mitsubishi Power). | https://www.sec.gov/Archives/edgar/data/1717161/000129281426002446/cepuform20f_2025.htm |
| BHI Co., Ltd. | KOSDAQ:083650 | unknown (-) | hrsg | keep_flagged | HRSGs, supplied to Calpine (per map record). | internal:gas-turbines.json |
| SNT Energy | KRX:100840 | unknown (-) | hrsg | keep_flagged | HRSGs; map record cites a KRW128.2bn HRSG contract. | internal:gas-turbines.json |
| Doosan Enerbility | KRX:034020 | unknown (-) | hrsg | not_checked | Gas and steam turbines; HRSG role unclear (a snippet said its former HRSG business was sold to GE; unverified). Listed o | https://www.turbomachinerymag.com/view/doosan-enerbility-lands-first-north-american-steam-turbine-order |
| Babcock & Wilcox Enterprises | NYSE:BW | unknown (-) | hrsg | not_checked | Waste heat recovery and package boilers (over 5,000 installed); once-through steam generators; not confirmed as large co | https://www.sec.gov/Archives/edgar/data/1630805/000163080526000066/bwiroverview-august2026x.htm |
| Thermax Ltd | NSE:THERMAX | unknown (-) | hrsg | keep_flagged | Waste heat recovery boilers and smaller HRSGs for the Indian market. | internal:gas-turbines.json |
| Hangzhou Boiler Group / Xizi Clean Energy Equipment | SZSE:002534 | unknown (-) | hrsg | keep_flagged | Waste heat boilers and HRSGs for domestic gas turbine plants. | internal:gas-turbines.json |
| Hitachi Zosen (Kanadevia) | TSE:7004 | unknown (-) | hrsg | not_checked | Waste-heat and HRSG boilers (knowledge only). | internal:knowledge |
| Kawasaki Heavy Industries | TSE:7012 | unknown (-) | hrsg | not_checked | Small HRSGs for its own gas turbines (knowledge only). | internal:knowledge |
| Harbin Electric / Dongfang Electric / Shanghai Electric | HKEX/SSE:1133 / 600875 / 601727 | unknown (-) | hrsg | keep_flagged | Chinese boiler makers (Harbin Boiler, Dongfang Boiler, Shanghai Boiler) producing HRSGs for domestic F/E-class turbines  | internal:knowledge |
| BHEL | NSE:BHEL | unknown (-) | hrsg | keep_flagged | Indian boilers, including HRSGs (knowledge only). | internal:knowledge |
| Caterpillar Inc. | NYSE:CAT | unknown (-) | recip-gas-gensets | not_checked | G3520/CG260 gas engines, gensets, Solar Turbines; also FG Wilson, MWM, Perkins brands | https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm |
| Rolls-Royce Holdings (Power Systems, mtu) | LSE:RR. | unknown (-) | recip-gas-gensets | not_checked | mtu Series 4000 gas engines and gensets with fast-start for data centers | https://www.powermag.com/engine-power-plants-surge-as-data-centers-drive-unprecedented-demand/ |
| Generac Holdings | NYSE:GNRC | unknown (-) | recip-gas-gensets | keep_flagged | Natural gas gensets, ramping large-megawatt generators for data centers (engines partly sourced, e.g. Volvo/other) | https://www.sec.gov/Archives/edgar/data/1474735/000143774926004568/gnrc20251231_10k.htm |
| ERock, Inc. | unknown (US):EROC | unknown (-) | recip-gas-gensets | keep_flagged | Proprietary natural gas engines and generators in Houston; modular power for hyperscalers; 1,104 MW installed base | https://www.sec.gov/Archives/edgar/data/2110029/000119312526458698/eroc-20260930.htm |
| Weichai Power | SZSE / HKEX:000338.SZ / 2338.HK | unknown (-) | recip-gas-gensets | keep_flagged | Large gas engines and gensets (WP-series), owner of PSI, stake in Kion; named as competitor by Caterpillar | https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm |
| China Yuchai International | NYSE:CYD | unknown (-) | recip-gas-gensets | keep_flagged | Diesel and natural gas engines, mostly truck; genset engines | https://www.sec.gov/Archives/edgar/data/932695/000119312526191559/ck0000932695-20251231.htm |
| HD Hyundai Heavy Industries (HD Hyundai Power Systems / HiMSEN) | KRX:329180 | unknown (-) | recip-gas-gensets | keep_flagged | HiMSEN medium-speed engines (gas and dual-fuel) and gensets | https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm |
| Deutz AG; Kawasaki Heavy (TSE:7012); Mitsubishi Heavy (TSE:7011); Yanmar; Volvo Penta (AB Volvo); FPT/Iveco | public | unknown (-) | recip-gas-gensets | keep_flagged | Smaller gas engines/gensets; named as competitors; not verified for data center gas plants | https://www.sec.gov/Archives/edgar/data/26172/000002617226000009/cmi-20251231.htm |
| Capstone Energy Plus; Tecogen | CGEH / TGEN | unknown (-) | recip-gas-gensets | keep_flagged | Microturbines / small gas-engine CHP (sub-MW), marginal to data center scale | https://www.sec.gov/Archives/edgar/data/1009759/000110465926077817/cgeh-20260331x10k.htm |
| GE Vernova | NYSE:GEV | unknown (-) | steam-turbine-bottoming | not_checked | Combined-cycle steam turbines and generators (GE Steam Power heritage) | https://www.turbomachinerymag.com/view/steam-turbines-gas-turbine-bottleneck-siemens-energy |
| Siemens Energy | XETRA:ENR | unknown (-) | steam-turbine-bottoming | not_checked | Steam turbines for combined cycle and industrial | https://www.turbomachinerymag.com/view/steam-turbines-gas-turbine-bottleneck-siemens-energy |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | steam-turbine-bottoming | not_checked | Steam turbines in GTCC packages (Mitsubishi Power) | https://oilprice.com/Energy/Energy-General/The-Gas-Turbine-Shortage-Just-Became-AIs-Biggest-Constraint.html |
| Doosan Enerbility | KRX:034020 | unknown (-) | steam-turbine-bottoming | not_checked | Large steam turbines for CC and its own 330 MW gas turbine blocks | https://oilprice.com/Energy/Energy-General/The-Gas-Turbine-Shortage-Just-Became-AIs-Biggest-Constraint.html |
| Fuji Electric | TSE:6504 | unknown (-) | steam-turbine-bottoming | not_checked | Small/medium steam turbines (to ~100 MW class), from knowledge | https://www.fujielectric.com |
| Kawasaki Heavy Industries | TSE:7012 | unknown (-) | steam-turbine-bottoming | not_checked | Small industrial steam turbines (from knowledge) | https://www.khi.co.jp |
| Triveni Turbine | NSE:TRITURBINE | unknown (-) | steam-turbine-bottoming | keep_flagged | Industrial steam turbines up to about 100 MW; not large CC bottoming units | https://www.triveniturbines.com |
| Shanghai Electric Group | SSE / HKEX:601727 / 2727 | unknown (-) | steam-turbine-bottoming | keep_flagged | Large steam turbines and generators, China-focused | https://www.shanghai-electric.com |
| Dongfang Electric | SSE / HKEX:600875 / 1072 | unknown (-) | steam-turbine-bottoming | keep_flagged | Large steam turbines and generators | https://www.dec-group.com |
| Harbin Electric Corporation (Harbin Electric Co.) | HKEX:1133 | unknown (-) | steam-turbine-bottoming | keep_flagged | Large steam turbines and generators (from knowledge, ticker unverified) | https://www.hec-group.com |
| Hangzhou Steam Turbine Power Group | public | unknown (-) | steam-turbine-bottoming | keep_flagged | Industrial and small-medium steam turbines (from knowledge, ticker unverified) | https://www.hztc.cn |
| SIFCO Industries | NYSE American:SIF | unknown (-) | steam-turbine-bottoming | not_checked | Forged steam turbine blades (component only, not the turbine) | https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm |
| GE Vernova | NYSE:GEV | unknown (-) | turbogenerator | not_checked | Air- and hydrogen-cooled generators for its own gas and steam turbines (large Schenectady NY plant, historic) | https://www.sec.gov/Archives/edgar/data/2071778/000207177826000010/frmi-20251231.htm |
| Siemens Energy | XETRA:ENR | unknown (-) | turbogenerator | not_checked | Air- and hydrogen-cooled generators (Berlin, Erfurt, US components Fort Payne AL) | https://www.industrialinfo.com/news/article.jsp?newsitemID=352984 |
| Mitsubishi Electric | TSE:6503 | unknown (-) | turbogenerator | not_checked | Large turbogenerators for Mitsubishi Heavy gas and steam turbines (Kobe works) - hypothesis from own knowledge | https://www.powermag.com/?p=267451 |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | turbogenerator | not_checked | Turbogenerators for its own steam turbines; gas turbine generators partly in-house/with Mitsubishi Electric (hypothesis) | https://www.power-eng.com/gas/turbines/mitsubishi-power-gas-turbine-savannah-georgia/ |
| Hitachi (Hitachi Mitsubishi / Hitachi Energy not generators) | TSE:6501 | unknown (-) | turbogenerator | not_checked | Turbine generators for steam and some gas units (hypothesis, Hitachi works) | https://www.powermag.com/?p=267451 |
| Fuji Electric | TSE:6504 | unknown (-) | turbogenerator | not_checked | Turbine generators mainly for steam, geothermal and mid-size gas units (hypothesis) | https://www.powermag.com/?p=267451 |
| Doosan Enerbility | KRX:034020 | unknown (-) | turbogenerator | not_checked | Generators for its steam turbines and some gas turbine units (hypothesis); also heavy forgings | https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/ |
| Hyundai Electric & Energy Systems | KRX:267260 | unknown (-) | turbogenerator | keep_flagged | Industrial and turbine generators (Ulsan); main business transformers and switchgear. Generator size and gas-turbine rol | https://www.powermag.com/?p=267451 |
| WEG S.A. | B3:WEGE3 | unknown (-) | turbogenerator | keep_flagged | Synchronous turbogenerators for steam and small gas turbines, tens of MW class (hypothesis) | https://www.powermag.com/?p=267451 |
| Dongfang Electric | SSE / HKEX:600875 / 1072 | unknown (-) | turbogenerator | keep_flagged | Large turbogenerators (Dongfang Electric Machinery, Deyang) for coal, gas and nuclear | https://www.fortunebusinessinsights.com/turbo-generators-market-113250 |
| Shanghai Electric Group | SSE / HKEX:601727 / 2727 | unknown (-) | turbogenerator | keep_flagged | Large turbogenerators (Shanghai Electric Power Generation Equipment, Siemens heritage) | https://www.fortunebusinessinsights.com/turbo-generators-market-113250 |
| Harbin Electric Co. | HKEX:1133 | unknown (-) | turbogenerator | keep_flagged | Large turbogenerators (Harbin Electric Machinery) | https://www.fortunebusinessinsights.com/turbo-generators-market-113250 |
| Capstone Green Energy | OTC:CGEH | unknown (-) | turbogenerator | not_checked | Microturbine turbogenerators only (tens-hundreds of kW); not a large-frame maker | https://www.sec.gov/Archives/edgar/data/1009759/000110465926077817/cgeh-20260331x10k.htm |
| Guizhou Hangyu Technology | SSE STAR:688239 | unknown (-) | casings-frames | keep_flagged | Rings and forgings; gas turbine long-term agreements per map record | unknown (map record) |
| Wuxi Paike New Materials | SSE:605123 | unknown (-) | casings-frames | keep_flagged | Rolled rings; gas turbine use unverified | unknown (map record) |
| Doosan Enerbility | KRX:034020 | unknown (-) | casings-frames | keep_flagged | Turbine OEM with in-house large casting and machining (hypothesis); casing capability not verified | unknown (map record) |
| Korea Cast Iron Pipe Industry | public | unknown (-) | casings-frames | keep_flagged | Large cast steel parts, reportedly including turbine casings for Doosan Enerbility; ticker and market cap not checked | https://view.asiae.co.kr/en/article/2026061110161765606 |
| Japan Steel Works | TSE:5631 | unknown (-) | casings-frames | keep_flagged | Very large castings and forgings; casing role unverified | unknown (aero-engines chain node) |
| Hanwha Aerospace (PSM) | KRX:012450 | unknown (-) | combustion-hardware | keep_flagged | Aftermarket liners, fuel nozzles and transition pieces for GE 7B/7E/7EA frames through PSM and Hanwha Power. | https://www.psm.com/project/frame-7e |
| Sulzer | SIX:SUN | unknown (-) | combustion-hardware | keep_flagged | Equivalent (copy) transition pieces and liners, e.g. for GE MS9001E, plus repair. | https://www.sulzer.com/spain/-/media/files/services/spare-parts/brochures/ge_ms9001e_equivalentcombustioncomponents_en_e10256_5_2014_web.ashx?la=en |
| GE Vernova | NYSE:GEV | unknown (-) | combustion-hardware | keep_flagged | OEM combustion hardware for its own fleet. | https://www.sec.gov/ |
| Siemens Energy | XETRA:ENR | unknown (-) | combustion-hardware | keep_flagged | OEM combustion hardware for its own fleet. | https://www.powermag.com/ |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | combustion-hardware | keep_flagged | OEM combustion hardware for M501/M701 fleet. | https://www.powermag.com/ |
| DPC Holdings (Doncasters) | NYSE:DPC | unknown (-) | compressor-airfoils | keep_flagged | Named in map record as a compressor airfoil maker; not verified here | internal:map-record |
| Hanwha Aerospace | KRX:012450 | unknown (-) | compressor-airfoils | keep_flagged | Named in map record; not verified here | internal:map-record |
| Nederman Holding (Nederman Pneumafil) | Nasdaq Stockholm:NMAN | unknown (-) | inlet-exhaust-emissions | keep_flagged | Gas turbine inlet air filtration systems and replacement filters | https://www.nedermanmikropul.com/knowledge-center/nederman-pneumafil-at-the-2026-combine-cycle-power-users-conference |
| The Environmental Group Ltd (Baltec) | ASX:EGL | unknown (-) | inlet-exhaust-emissions | keep_flagged | Baltec exhaust and silencing systems for gas turbines (brochure) | https://environmental.com.au/wp-content/uploads/2026/07/EGL-Baltec-Brochure-Web.pdf |
| Parker-Hannifin (filtration) | NYSE:PH | unknown (-) | inlet-exhaust-emissions | keep_flagged | Gas turbine inlet filters (map record, unverified) | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| RENK Group AG | XETRA:R3NK | unknown (-) | precision-gearing | keep_flagged | Industrial and turbo gearboxes; reported to supply gas turbine to generator drivetrains for data centers | https://www.drweb.de/renk-gasturbinen-ki-rechenzentren/ |
| Timken (Philadelphia Gear) | NYSE:TKR | unknown (-) | precision-gearing | keep_flagged | Philadelphia Gear custom gear drives and turbine gearboxes | https://www.sec.gov/Archives/edgar/data/98362/000009836225000055/tkr-20241231.htm |
| Regal Rexnord (Altra gearing brands) | NYSE:RRX | unknown (-) | precision-gearing | keep_flagged | Industrial gear drives and gearboxes; turbine-grade role unverified | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| Kawasaki Heavy Industries | TSE:7012 | unknown (-) | precision-gearing | not_checked | In-house reduction gearing for its own mid-size turbines (own knowledge) | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| Sumitomo Heavy Industries | TSE:6302 | unknown (-) | precision-gearing | keep_flagged | Industrial gear reducers; turbine-grade high-speed gearing unverified | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| Elecon Engineering | NSE:ELECON | unknown (-) | precision-gearing | keep_flagged | Industrial gearboxes; turbine-grade unverified | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| China High Speed Transmission Equipment Group | HKEX:0658 | unknown (-) | precision-gearing | keep_flagged | Wind and industrial gearboxes; high-speed turbine gearing unverified | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| Hangzhou Advance Gearbox Group | SSE:601177 | unknown (-) | precision-gearing | keep_flagged | Marine and industrial gearboxes; turbine-grade unverified | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| Sibanye-Stillwater | NYSE:SBSW | unknown (-) | cobalt | keep_flagged | Produces and refines nickel and cobalt as by-product of PGM operations (small) | https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/sbsw-20251231.htm |
| Universal Stainless & Alloy Products | NASDAQ:USAP | unknown (-) | combustor-sheet-alloys | keep_flagged | Nickel alloys and high-temperature alloys as bar, billet and plate; sheet not confirmed. Ownership may have changed (rep | https://www.sec.gov/Archives/edgar/data/931584/000143774924010032/usap20231231c_10k.htm |
| Gaona Aero Material (Gangyan / CISRI) | SZSE:300034 | unknown (-) | combustor-sheet-alloys | keep_flagged | Chinese superalloys (GH-series, incl. GH3536 equivalent of Hastelloy X) and sheet; unverified |  |
| Nippon Yakin Kogyo | TSE:5480 | unknown (-) | combustor-sheet-alloys | keep_flagged | High-nickel and corrosion/heat resistant alloy sheet; Hastelloy-type grades not verified |  |
| Daido Steel | TSE:5471 | unknown (-) | combustor-sheet-alloys | keep_flagged | Heat-resistant nickel alloys (possible sheet/strip); unverified |  |
| Japan Steel Works (JSW) | TSE:5631 | unknown (-) | generator-retaining-rings | keep_flagged | Large generator and turbine rotor forgings; widely regarded as a leading supplier of very large forgings; retaining ring | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| Doosan Enerbility | KRX:034020 | unknown (-) | generator-retaining-rings | keep_flagged | Rotor and shaft forgings from its Changwon heavy forge, mostly for own turbines and generators; retaining rings unverifi | https://www.gevernova.com/gas-power/resources/articles/2026/generator-modernization-upgrades-gas-power-plants |
| Kobe Steel | TSE:5406 | unknown (-) | generator-retaining-rings | keep_flagged | Turbine generator rotor forgings (named in rotor forging market report) | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| Dongfang Electric (including China National Erzhong) | SSE (also HKEX:1072):600875 | unknown (-) | generator-retaining-rings | keep_flagged | Steam turbine generator rotor forgings; Erzhong heavy forge is state-owned and tied to Dongfang | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| Shanghai Electric (Shanghai Heavy Machinery Forging) | SSE:601727 | unknown (-) | generator-retaining-rings | keep_flagged | Rotor forgings for own turbine generators | https://pdf.marketpublishers.com/globalinfo/global-turbine-generator-rotor-forging-market-gir.pdf |
| China First Heavy Industries | SSE:601106 | unknown (-) | generator-retaining-rings | keep_flagged | Large forgings including rotors (from own knowledge) | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| Taiyuan Heavy Industry | SSE:600169 | unknown (-) | generator-retaining-rings | keep_flagged | Large forgings, possibly rotor forgings; unverified | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| BHEL | NSE:BHEL | unknown (-) | generator-retaining-rings | keep_flagged | In-house turbogenerator forged parts at Haridwar heavy forge, scope unverified | https://marketpublishers.com/report/engines-motors-power-equipment/turbines/global-300-700mw-steam-turbine-generator-rotor-forging-gir.html |
| TAT Technologies (Turbochrome subsidiary) | NASDAQ/TASE:TATT | unknown (-) | mcraly-bond-coats | keep_flagged | Coating powders for pack-cementation aluminide coatings and masking materials for aviation, via Turbochrome | https://www.sec.gov/Archives/edgar/data/808439/000117891326001363/zk2634525.htm |
| Bodycote | LSE:BOY | unknown (-) | mcraly-bond-coats | keep_flagged | Heat treatment and coating services including aluminide for aerospace and energy | https://www.bodycote.com |
| Sulzer | SIX:SUN | unknown (-) | mcraly-bond-coats | not_checked | Turbine coating and repair services | https://www.sulzer.com |
| ATI Inc. (Forged Products incl. former Ladish) | NYSE:ATI | unknown (-) | seamless-rolled-rings | not_checked | Nickel superalloys and forged products. 10-K says its alloys serve jet engine rings, casings, shafts. Ring rolling by AT | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Taewoong Co., Ltd. | KOSDAQ:044490 | unknown (-) | seamless-rolled-rings | keep_flagged | Ring-rolled forgings (shipbuilding, energy, aerospace). GT exposure unverified. | https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| Wuxi Paike New Materials Technology Co. | SSE:605123 | unknown (-) | seamless-rolled-rings | keep_flagged | High-temperature alloy and specialty alloy materials. Ring supply unverified. | https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| Balu Forge Industries Ltd | public | unknown (-) | seamless-rolled-rings | keep_flagged | Forgings. Acquired a large ring-rolling line for seamless rings (wind, aerospace, defence, power). | https://www.autocarpro.in/news/balu-forge-industries-acquires-large-scale-ring-rolling-production-line-134488 |
| Ningxia Orient Tantalum Industry (CNMC Ningxia Orient) | SZSE:000962 | unknown (-) | tantalum | keep_flagged | Tantalum, niobium metals, powders, alloys and ingot; China's largest refiner (hypothesis). | https://news.metal.com/en/newscontent/103963305-ningxia-orient-tantalum-updates-on-private-placement-projects-and-new-subsidiary-plans |
| AMG Critical Materials | Euronext Amsterdam:AMG | unknown (-) | tantalum | keep_flagged | Tantalum concentrate from Mibra mine, Brazil; ALD Vacuum makes the melting furnaces. Metal refining role unverified. | https://www.mordorintelligence.com/industry-reports/tantalum-market/companies |
| Materion Corp | NYSE:MTRN | unknown (-) | tantalum | keep_flagged | Tantalum products for semiconductor and other markets, incl. new Dangjin Korea site. Superalloy-grade role not shown. | https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm |
| Elmet Group Co. | unknown (SEC filer; listing not confirmed):ELMT | unknown (-) | tungsten | keep_flagged | Tungsten and molybdenum powder, mill products and ceramic-metal (CMC) parts; plans a JV to restart the Springer APT plan | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Blue Moon Metals Inc. | unknown (Toronto-based SEC filer):BMM | unknown (-) | tungsten | keep_flagged | Owns Springer tungsten-molybdenum property (Nevada) with an APT circuit and autoclave. Not producing; the plant needs a  | https://www.sec.gov/Archives/edgar/data/1732379/000155485526000717/ex993_3.htm |
| Guardian Metal Resources plc | NYSE American (also LSE: GMET):GMTL | unknown (-) | tungsten | keep_flagged | Nothing yet; tungsten developer (Pilot Mountain). Prospective concentrate supplier. | https://www.sec.gov/Archives/edgar/data/2039972/000165495426008413/a1035v.htm |
| Xiamen Tungsten Co., Ltd. | SSE:600549 | unknown (-) | tungsten | keep_flagged | Integrated tungsten chain: concentrate, APT, powder, carbide (general knowledge). | https://www.fastmarkets.com/insights/tungsten-markets-fragmenting-as-domestic-chinese-apt-market-diverges-from-exports/ |
| China Tungsten and Hightech Materials Co. | SZSE:000657 | unknown (-) | tungsten | keep_flagged | APT, powder, carbide (my knowledge, unverified). | https://www.fastmarkets.com/insights/chinese-tungsten-product-prices-surge-2025-export-controls-fresh-demand/ |
| Zhangyuan Tungsten Co. | SZSE:002378 | unknown (-) | tungsten | keep_flagged | APT, powder, carbide (my knowledge, unverified). | https://www.fastmarkets.com/insights/tungsten-markets-fragmenting-as-domestic-chinese-apt-market-diverges-from-exports/ |
| Masan High-Tech Materials | HOSE (Vietnam):MSR | unknown (-) | tungsten | keep_flagged | Nui Phao concentrate and tungsten chemicals; status of its H.C. Starck tungsten business unverified. | https://www.fastmarkets.com/insights/how-has-the-tungsten-market-evolved-from-2025-tungsten-explained-episode-1/ |
| Howmet Aerospace | NYSE:HWM | unknown (-) | airfoil-machining | keep_flagged | Finished hot-section airfoils incl. machining, grinding and cooling-hole drilling in-house | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Azad Engineering | NSE:AZAD | unknown (-) | airfoil-machining | keep_flagged | Precision-machined rotating and stationary compressor airfoils and hot-section nozzle segments under long-term agreement | engine-map:sectors/datacenter/chains/gas-turbines.json |
| SIFCO Industries | NYSE American:SIF | unknown (-) | airfoil-machining | keep_flagged | Forged and machined IGT/steam turbine components | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Jiangsu Yingliu Electromechanical (Anhui Yingliu) | SSE:603308 | unknown (-) | airfoil-machining | keep_flagged | Machined turbine blades for Siemens Energy F/H-class | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Hanwha Aerospace | KRX:012450 | unknown (-) | airfoil-machining | keep_flagged | Machined compressor and turbine airfoils | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | airfoil-machining | keep_flagged | In-house airfoil machining for own gas turbines | engine-map:sectors/datacenter/chains/gas-turbines.json |
| GE Vernova | NYSE:GEV | unknown (-) | airfoil-machining | keep_flagged | In-house machining at Greenville and Schenectady shops | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Siemens Energy | XETRA:ENR | unknown (-) | airfoil-machining | keep_flagged | In-house blade machining and repair | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Doosan Enerbility | KRX:034020 | unknown (-) | airfoil-machining | keep_flagged | In-house development of blade manufacture | engine-map:sectors/datacenter/chains/gas-turbines.json |
| Prodways Group | Euronext Paris:PWG | unknown (-) | core-3d-printers | keep_flagged | 3D printers and materials; ceramic-capable printing via its group companies (unconfirmed) | https://lboro.ac.uk/schools/meme/research-and-innovation/research-groups/additive-manufacturing/investment-casting/ |
| Makino Milling Machine | TSE:6135 | unknown (-) | core-tooling-am | keep_flagged | 5-axis machining centres and EDM for die cutting (equipment to tool shops) | https://www.makino.com |
| Sodick | TSE:6143 | unknown (-) | core-tooling-am | keep_flagged | Wire and sinker EDM and milling machines for die making | https://www.sodick.com |
| Danieli & C. (Danieli Breda) | Borsa Italiana:DAN | unknown (-) | forging-presses-ring-mills | keep_flagged | Open-die forging lines (Danieli Breda), 70 MN line for SMP Sheffield | https://www.aist.org/danieli-to-supply-new-forging-line-for-smp |
| Kobe Steel | Tokyo:5406 | unknown (-) | forging-presses-ring-mills | keep_flagged | Built and operates its own 10,000 t press; also builds presses via Kobelco machinery | https://www.kobelco.co.jp |
| Central Iron & Steel Research Institute / Gaona Aero Material | SZSE:300034 | unknown (-) | hip-services | keep_flagged | Superalloy castings and PM parts, likely with captive HIP | https://www.sec.gov/ |
| HEICO Corp (EthosEnergy Accessories and Components) | NYSE:HEI | unknown (-) | hot-gas-path-repair | keep_flagged | Acquired Ethos accessories/components business for industrial gas turbines (Feb 2026); repair scope unverified | https://www.sec.gov/Archives/edgar/data/46619/000004661926000020/hei-20260731.htm |
| MTU Aero Engines (MTU Maintenance) | XETRA:MTX | unknown (-) | hot-gas-path-repair | keep_flagged | Repair/overhaul of aeroderivative industrial turbines (own knowledge) | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Doosan Enerbility | KRX:034020 | unknown (-) | hot-gas-path-repair | keep_flagged | Large GT parts and service; repair scope unverified | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Ebara (Elliott), IHI, Kawasaki Heavy | TSE:6361/7013/7012 | unknown (-) | hot-gas-path-repair | keep_flagged | Turbomachinery/gas turbine service networks in Japan and Asia (own knowledge) | https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm |
| Tekna Holding ASA | Oslo Bors:TEKNA | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Induction plasma spheroidization and densification systems (Teksphero 15/40/80/200) and TekNano systems | https://live.euronext.com/en/products/equities/company-news/2026-06-30-tekna-secures-usd-81-million-multi-plasma-system-order |
| Oerlikon (Metco) | SIX:OERL | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Builds in-house spray-dry, sinter and plasma-densify lines for its own YSZ powders (not sold as equipment) | https://www.oerlikon.com |
| GEA Group | XETRA:G1A | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Spray dryers (GEA Niro) for ceramics and powders | https://www.gea.com |
| Hosokawa Micron Corp | TSE:6277 | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Spray dryers, powder processing and classification equipment | https://www.hosokawamicron.co.jp |
| Okawara Mfg Co | TSE:6378 | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Spray dryers and granulators (ticker and exact scope unverified) | https://www.okawara-mfg.com |
| SECO/WARWICK S.A. | Warsaw:SWG | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Vacuum and atmosphere heat-treatment and sintering furnaces | https://www.secowarwick.com |
| Noritake Co | TSE:5331 | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Industrial furnaces and ceramics processing equipment | https://www.noritake.co.jp |
| Chugai Ro Co | TSE:1964 | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Industrial furnaces including sintering | https://www.chugai-ro.co.jp |
| Oerlikon Metco (Oerlikon Surface Solutions) | SIX:OERL | unknown (-) | thermal-spray-equipment | keep_flagged | Thermal spray guns, plasma/HVOF systems, powders and coating services; most-cited market leader | https://www.marketsandmarkets.com/ResearchInsight/thermal-spray-coating-equipment-and-services-market.asp |
| Bodycote | LSE:BOY | unknown (-) | thermal-spray-equipment | keep_flagged | Thermal spray and other coating services for aerospace/energy | https://www.bodycote.com |
| Howmet Aerospace | NYSE:HWM | unknown (-) | thermal-spray-equipment | keep_flagged | In-house TBC/bond coating of its blades | https://www.sec.gov |
| ULVAC, Inc. | Tokyo Stock Exchange:6728 | unknown (-) | vacuum-heat-treat-braze | keep_flagged | Vacuum heat treatment and brazing furnaces (industrial segment, small part of revenue) | https://www.secowarwick.com/en/?p=195572 |
| Morgan Advanced Materials (Technical Ceramics / Thermal Ceramics) | LSE:MGAM | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | keep_flagged | Technical alumina/zirconia ceramics incl. crucibles and ceramic cores; crucible grade for VIM unverified | https://www.morganadvancedmaterials.com |
| Vesuvius plc | LSE:VSVS | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | keep_flagged | Foundry ceramics, crucibles and refractories (Foseco); VIM-grade unverified | https://www.vesuvius.com |
| Nippon Crucible Co. | TSE:5355 | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Graphite and ceramic crucibles | https://www.nipponcrucible.co.jp |
| Shinagawa Refractories | TSE:5351 | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Refractories incl. fine ceramics | https://www.shinagawa.co.jp |
| TYK Corporation | TSE:5363 | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Refractories and fine ceramics | https://www.tyk.co.jp |
| Saint-Gobain (ZirPro / Performance Ceramics) | Euronext Paris:SGO | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Zirconia and technical ceramics; crucible grade unverified | https://www.saint-gobain.com |
| Kyocera | TSE:6971 | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Technical alumina/zirconia ceramics | https://www.kyocera.com |
| Carborundum Universal (CUMI) | NSE:CARBORUNIV | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Alumina/zirconia ceramics and refractories (electro-minerals); crucible link unverified | https://www.cumi-murugappa.com |
| Puyang Refractories / Beijing Lier / Chosun Refractories | SZSE / SZSE / KRX:002225 / 002392 / 000480 | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Refractories; VIM-grade crucibles unverified (names carried from engine's aero-engines map) | https://www.szse.cn |
| Furnace builders for LMC systems (ALD/AMG, Retech/SECO-WARWICK, PVA TePla, Consarc, Centorr) | Euronext Amsterdam / WSE / Xetra:AMG / SWG / TPE | unknown (-) | ceramic-crucibles-and-liquid-metal-bath | not_checked | Build the DS/LMC furnace; SECO/WARWICK Jet Caster supports Bridgman and gas cooling; LMC bath capability not confirmed f | https://www.secowarwick.com/wp-content/uploads/2025/03/JetCaster.pdf |
| Makino Milling Machine | TSE:6135 | unknown (-) | core-die-machining-equipment | keep_flagged | 5-axis and high-speed vertical machining centres plus wire and sinker EDM for die and mould work | https://www.mreport.co.th/en/news/trend-and-innovation/140-japan-machine-tool-orders-2026-semiconductor-data-center |
| Sodick | TSE:6143 | unknown (-) | core-die-machining-equipment | keep_flagged | Wire and sinker EDM, high-speed milling | https://mtdcnc.com/event/sodi-tech/record-mach-orders-for-sodick/ |
| DMG Mori | TSE:6141 | unknown (-) | core-die-machining-equipment | keep_flagged | 5-axis machining centres, high-end mill-turn | https://www.jmtba.or.jp/english/wjmtbap/wp-content/uploads/2026/09/JMTBA-NOTES-2026-08.pdf |
| Mitsubishi Electric (EDM) | TSE:6503 | unknown (-) | core-die-machining-equipment | keep_flagged | Wire and sinker EDM machines | https://www.jmtba.or.jp/english/wjmtbap/wp-content/uploads/2026/09/JMTBA-NOTES-2026-08.pdf |
| Fanuc (Robocut wire EDM) | TSE:6954 | unknown (-) | core-die-machining-equipment | keep_flagged | Robocut wire EDM and Robodrill 5-axis | https://www.jmtba.or.jp/english/wjmtbap/wp-content/uploads/2026/09/JMTBA-NOTES-2026-08.pdf |
| Starrag Group | SIX:STGN | unknown (-) | core-die-machining-equipment | keep_flagged | 5-axis machining for aero blades and blisks, not die cutting | https://www.jmtba.or.jp/english/wjmtbap/wp-content/uploads/2026/09/JMTBA-NOTES-2026-08.pdf |
| Denka Co., Ltd. | TSE:4061 | unknown (-) | fused-silica-flour-feed | keep_flagged | Fused silica powders (mainly spherical fillers; casting-grade flour unconfirmed) | https://www.denka.co.jp |
| Jiangsu Pacific Quartz Co. | SSE:603688 | unknown (-) | fused-silica-flour-feed | keep_flagged | Quartz sand and fused quartz products; casting flour unconfirmed | https://www.pacific-quartz.com |
| Hubei Feilihua Quartz Glass Co. | SZSE:300395 | unknown (-) | fused-silica-flour-feed | keep_flagged | Fused quartz and quartz glass products; casting flour unconfirmed | https://www.feilihua.com |
| Imerys | Euronext Paris:NK | unknown (-) | fused-silica-flour-feed | keep_flagged | Investment casting minerals (possible fused silica/mullite); unverified | https://www.imerys.com |
| VAT Group AG | SIX Swiss Exchange:VACN | unknown (-) | high-vacuum-pumps-valves | keep_flagged | High-vacuum gate, transfer and butterfly valves | https://www.vatgroup.com/news/vat-media-release-on-half-year-2026-results |
| Ulvac Inc | Tokyo:6728 | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Dry, roots, diffusion, cryo pumps plus vacuum furnaces | https://www.ulvac.co.jp |
| Ebara Corporation | Tokyo:6361 | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Dry vacuum pumps, turbo pumps (incl. Osaka Vacuum) | https://www.ebara.com |
| Shimadzu Corporation | Tokyo:7701 | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Turbomolecular pumps | https://www.shimadzu.com |
| Agilent Technologies (Varian vacuum) | NYSE:A | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Turbo, ion and diffusion pumps (Varian) | https://www.agilent.com |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) | NYSE:IR | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Industrial vacuum pumps and compressors (liquid ring, rotary vane); not high-vacuum specific | https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm |
| MKS Inc | Nasdaq:MKSI | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Vacuum gauges, throttle and isolation valves | https://www.mks.com |
| Sumitomo Heavy Industries (CSA cryopumps) | Tokyo:6302 | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Cryopumps | https://www.shi.co.jp |
| Hanbell Precise Machinery | TWSE:8478 | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Screw vacuum pumps (also compressors) | https://www.hanbell.com |
| Atlas Copco AB (parent) | Nasdaq Stockholm:ATCO-A | unknown (-) | high-vacuum-pumps-valves | keep_flagged | Parent of Edwards and Leybold | https://www.atlascopcogroup.com |
| Hosokawa Micron Corporation (incl. Hosokawa Alpine, Hosokawa Micron Powder Systems) | TSE:6277 | unknown (-) | zircon-calcining-milling-equipment | keep_flagged | Air classifier mills, jet mills, fine classifiers, mechanofusion and powder processing systems | https://www.hosokawamicron.co.jp/ |
| Metso Corporation | Nasdaq Helsinki:METSO | unknown (-) | zircon-calcining-milling-equipment | keep_flagged | Rotary kilns/calciners, mineral processing and grinding mills for industrial minerals | https://www.metso.com/ |
| FLSmidth & Co | Nasdaq Copenhagen:FLS | unknown (-) | zircon-calcining-milling-equipment | keep_flagged | Rotary kilns, mills and classifiers for minerals and cement | https://www.flsmidth.com/ |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | cvd-sic-coating-and-purification | keep_flagged | Isostatic graphite with in-house purification and CVD SiC and TaC coated parts | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-SiC-Coated-Graphite-Components-44729241/ |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | cvd-sic-coating-and-purification | keep_flagged | CVD SiC (bulk and coated graphite) and purified graphite | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-CVD-SiC-Forecast-43680739 |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | cvd-sic-coating-and-purification | keep_flagged | Purified graphite and SiC-coated graphite parts | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-SiC-Coated-Graphite-Components-44729241/ |
| SGL Carbon SE | XETRA:SGL | unknown (-) | cvd-sic-coating-and-purification | keep_flagged | Purified and SiC-coated graphite | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-SiC-Coated-Graphite-Components-44729241/ |
| Morgan Advanced Materials plc | LSE:MGAM | unknown (-) | cvd-sic-coating-and-purification | not_checked | CVD SiC and technical ceramics | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-CVD-SiC-Forecast-43680739 |
| Ferrotec Holdings Corp. | TSE:6890 | unknown (-) | cvd-sic-coating-and-purification | not_checked | CVD SiC parts (via its ceramics and quartz units) | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-CVD-SiC-Forecast-43680739 |
| Entegris, Inc. (POCO Graphite) | Nasdaq:ENTG | unknown (-) | cvd-sic-coating-and-purification | not_checked | Purified graphite and SiC-coated graphite (SUPERSiC) | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-SiC-Coated-Graphite-Components-44729241/ |
| CVD Equipment Corp (CVV) | Nasdaq:CVV | unknown (-) | cvd-sic-coating-and-purification | keep_flagged | Silicon carbide coating services and CVD equipment (small; role in this chain minor) | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite blocks and machined heaters, hot-zone parts, SiC-coated graphite | https://newswitch.jp/p/41808 |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite and machined graphite parts (per engine map; not re-verified) | https://newswitch.jp/keyword/detail/8657 |
| SGL Carbon SE | XETRA:SGL | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite, graphite felt and C/C composite hot-zone parts (per engine map) | https://www.toyotanso.co.jp/Company/cp.all.TT.14.08.jp.pdf |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite, felt and C/C hot-zone parts | https://newswitch.jp/p/41808 |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | graphite-heaters-insulation | not_checked | Fine-grain POCO graphite and machined parts; Japan Poco Graphite subsidiary | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-12312025xex211.htm |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite and machined parts (per engine map) | https://newswitch.jp/keyword/detail/8657 |
| Fangda Carbon New Material Co., Ltd. | SSE:600516 | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite (per engine map) | https://newswitch.jp/keyword/detail/8657 |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 | unknown (-) | graphite-heaters-insulation | not_checked | Isostatic graphite (per engine map) | https://newswitch.jp/keyword/detail/8657 |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | graphite-heaters-insulation | not_checked | Graphite and technical-ceramic crucibles/hot-zone parts (per engine map) | https://newswitch.jp/keyword/detail/8657 |
| Vesuvius plc | LSE:VSVS | unknown (-) | graphite-heaters-insulation | not_checked | Ceramic crucibles and refractories for foundry/melting (per aero-engines map) | https://newswitch.jp/keyword/detail/8657 |
| Nippon Crucible Co. | TSE:5355 | unknown (-) | graphite-heaters-insulation | not_checked | Crucibles (per aero-engines map) | https://newswitch.jp/keyword/detail/8657 |
| Xiamen Tungsten | SSE:600549 | unknown (-) | mo-w-powder-sintering-capacity | keep_flagged | APT, tungsten and molybdenum powder, carbide; quotes powder at about 1,000 yuan/kg | https://news.metal.com/en/newscontent/104044214-xiamen-tungsten-resumes-long-term-contract-quotations-with-apt-priced-at-606000-yuanmt |
| Chongyi Zhangyuan Tungsten (China Tungsten High-Tech) | SZSE:002378 | unknown (-) | mo-w-powder-sintering-capacity | keep_flagged | APT, tungsten powder, carbide (from knowledge, ticker unverified) | https://news.metal.com/en/newscontent/104044214-xiamen-tungsten-resumes-long-term-contract-quotations-with-apt-priced-at-606000-yuanmt |
| Jinduicheng Molybdenum | SSE:601958 | unknown (-) | mo-w-powder-sintering-capacity | keep_flagged | Molybdenum concentrate, oxide, powder and Mo products (knowledge) | https://www.sec.gov |
| Retech Systems / SECO/WARWICK | Warsaw (WSE):SWG | unknown (-) | water-cooled-vacuum-chambers | keep_flagged | VIM casting furnaces, JetCaster VIM for turbine blades; chambers built in-house | https://themachinemaker.com/news/retech-secures-order-for-two-custom-vim-casting-systems-for-turbine-manufacturing/ |
| PVA TePla | Xetra:TPE | unknown (-) | water-cooled-vacuum-chambers | keep_flagged | Vacuum and crystal-growing furnaces; also vacuum casting | https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces |
| ULVAC Inc. | TSE:6728 | unknown (-) | water-cooled-vacuum-chambers | keep_flagged | Vacuum furnaces and vacuum pumps (own knowledge) | https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces |
| Danieli (Italy) | Borsa Italiana:DAN | unknown (-) | water-cooled-vacuum-chambers | keep_flagged | VIM and ESR furnaces for special steel/alloy | https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces |
| Fluor Corporation | NYSE:FLR | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Delayed coking licensing/engineering and EPC (Fluor Delayed Coking Initiative) | https://www.fluor.com/services-and-expertise/innovation-and-expertise/technologies-and-processes/fluor-delayed-coking-initiative |
| Sulzer Ltd | SIX:SUN | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Fractionator/separation internals for delayed coking | https://www.sulzer.com/en/shared/applications/refining-delayed-coking |
| Engineers India Ltd (with Indian Oil R&D) | NSE:ENGINERSIN | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Delayed coker engineering and licensing with Indian Oil R&D | https://www.iocl.com/download/RND/D_1.pdf |
| Larsen & Toubro | NSE:LT | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Heavy coke drum fabrication (from knowledge, unverified) | https://en.wikipedia.org/wiki/Delayed_coker |
| FLSmidth & Co | Nasdaq Copenhagen:FLS | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Rotary kilns and coolers; possible coke calciner supplier (knowledge) | https://en.wikipedia.org/wiki/Delayed_coker |
| Metso | Nasdaq Helsinki:METSO | unknown (-) | delayed-coker-calciner-equipment | keep_flagged | Rotary kilns and thermal processing (knowledge) | https://en.wikipedia.org/wiki/Delayed_coker |
| Fortive (Fluke Process Instruments) | NYSE:FTV | unknown (-) | high-temp-thermocouples-pyrometers | keep_flagged | Fluke Process Instruments (formerly Raytek/Ircon) makes industrial infrared pyrometers; the subsidiary exists in Fortive | https://www.sec.gov/Archives/edgar/data/1659166/000165916624000046/exhibit211subsidiariesofre.htm |
| Japan Steel Works | TSE:5631 | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Heavy forgings and pressure-vessel steel for nuclear/power and own high-pressure equipment; capable of this size; not co | https://www.jsw.co.jp/en/ |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Builds own isostatic presses and large forgings | https://www.kobelco.co.jp/english/ |
| Doosan Enerbility | KRX:034020 | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Heavy open-die forgings (turbine rotors, casings); capability only | https://www.doosanenerbility.com |
| China First Heavy Industries | SSE:601106 | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Very large forgings and press vessels; capability only | https://www.cfhi.com |
| Larsen & Toubro (heavy forgings) | NSE:LT | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Heavy forgings for pressure vessels; capability only | https://www.larsentoubro.com |
| Bharat Forge | NSE/BSE:500493 | unknown (-) | large-pressure-vessel-forgings | keep_flagged | Large forgings; capability only | https://www.bharatforge.com |
| Columbus McKinnon (Straightpoint/Crosby digital load cells) | NASDAQ:CMCO | unknown (-) | load-cells-strain-gauges | keep_flagged | Digital load cells and load monitoring systems for lifting (crane and rigging); not furnace weighing. | https://www.sec.gov/Archives/edgar/data/1005229/000100522926000022/cmco-20260331.htm |
| Mettler-Toledo International | NYSE:MTD | unknown (-) | load-cells-strain-gauges | keep_flagged | Weighing platform technology and industrial weighing modules and load cells. | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001037646 |
| Illinois Tool Works (Avery Weigh-Tronix) | NYSE:ITW | unknown (-) | load-cells-strain-gauges | keep_flagged | Weighing equipment via Avery Weigh-Tronix subsidiaries (listed in 10-K subsidiaries); load cell content unconfirmed. | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000049826 |
| MinebeaMitsumi (Minebea Intec) | TSE:6479 | unknown (-) | load-cells-strain-gauges | keep_flagged | Load cells and industrial weighing (Minebea Intec). | https://www.globalsources.com/knowledge/load-cells-for-sensitive-accurate-measurements/ |
| TE Connectivity | NYSE:TEL | unknown (-) | load-cells-strain-gauges | keep_flagged | Load cells and force sensors (sensor business). | https://www.globalsources.com/knowledge/load-cells-for-sensitive-accurate-measurements/ |
| Vishay Intertechnology (ESTA / Phawo medium-frequency capacitors) | NYSE:VSH | unknown (-) | resonant-capacitors-water-cooled | keep_flagged | Phawo water-cooled medium-frequency capacitors for induction furnaces, 150-5000 kvar, 75-8000 Hz | https://www.vishay.com/capacitors/power-heavy-current/induction-heating/ |
| SGL Carbon SE | XETRA:SGL | unknown (-) | graphite-felt-cc-composites | keep_flagged | SIGRATHERM soft and rigid graphite felt insulation and C/C parts for high-temperature furnaces | https://www.sglcarbon.com/en/markets-solutions/applications/high-temperature-furnaces |
| Mersen S.A. (Calcarb) | Euronext Paris:MRN | unknown (-) | graphite-felt-cc-composites | keep_flagged | GRAFSHIELD rigid and soft carbon insulation (Calcarb) | https://mersen.com/en/products/carbon-insulation/rigid-and-soft-carbon-insulation |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | graphite-felt-cc-composites | keep_flagged | Carbon felt insulation and C/C composites (from the map record; not verified here) | https://www.toyotanso.com |
| Kureha Corporation | TSE:4023 | unknown (-) | graphite-felt-cc-composites | keep_flagged | Pitch-based carbon fibre felt and rigid insulation (Carbolon), from own knowledge | https://www.kureha.co.jp |
| Hunan Jinbo (Jinbo Co.) | SSE STAR:688598 | unknown (-) | graphite-felt-cc-composites | keep_flagged | C/C composite thermal field parts and carbon felt (own knowledge; mainly PV) | https://www.sse.com.cn |
| Hunan Boyun New Materials | SZSE:002297 | unknown (-) | graphite-felt-cc-composites | keep_flagged | C/C composites (own knowledge, unverified) | https://www.szse.cn |
| Aehr Test Systems | NASDAQ:AEHR | unknown (-) | module-packaging-equipment | keep_flagged | FOX-XP/FOX-NP wafer-level and singulated die/module test and burn-in for SiC and GaN power devices | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| BE Semiconductor Industries (Besi) | Euronext Amsterdam:BESI | unknown (-) | module-packaging-equipment | keep_flagged | Die attach equipment (power and hybrid bonding); power-module specifics not confirmed | https://semi.asmpt.com/en/solutions/Power/high-power/ |
| Mycronic (MRSI Systems) | Nasdaq Stockholm:MYCR | unknown (-) | module-packaging-equipment | keep_flagged | High-accuracy die bonders (MRSI); power-module use unverified | https://semi.asmpt.com/en/solutions/Power/high-power/ |
| SICC Co., Ltd. (山东天岳... no: 山东烁... see note) Shandong Tianyue Advanced Materials is a separate firm; SICC here = SICC (天岳先进) | SSE STAR:688234 | unknown (-) | sic-substrates | not_checked | Conductive and semi-insulating SiC substrates, leader in 8-inch | https://www.trendforce.com/presscenter/news/20250512-12574.html |
| Resonac Holdings | TSE:4004 | unknown (-) | sic-substrates | keep_flagged | SiC epitaxial and bare SiC wafers (own knowledge) | https://www.trendforce.com/presscenter/news/20250512-12574.html |
| Soitec (SmartSiC) | Euronext Paris:SOI | unknown (-) | sic-substrates | keep_flagged | Engineered SiC substrates via layer transfer onto poly-SiC | https://www.soitec.com |
| Rohm (SiCrystal) | TSE:6963 | unknown (-) | sic-substrates | keep_flagged | SiC substrates via SiCrystal subsidiary, mainly captive | https://www.rohm.com |
| onsemi | NASDAQ:ON | unknown (-) | sic-substrates | keep_flagged | Captive SiC boule/substrate (ex GT Advanced Technologies) | https://www.onsemi.com |
| STMicroelectronics (Norstel, Catania) | NYSE/Euronext Paris:STM | unknown (-) | sic-substrates | keep_flagged | Captive SiC substrates (Norstel) and Chinese Sanan joint venture | https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm |
| Sanan Optoelectronics | SSE:600703 | unknown (-) | sic-substrates | keep_flagged | SiC substrates and devices (Hunan Sanan) | https://www.trendforce.com |
| Flowserve | NYSE:FLS | unknown (-) | bearings-seals | keep_flagged | Mechanical seals and gas seals for pumps and compressors. Turbine relevance is limited. | https://www.sec.gov/Archives/edgar/data/30625 |
| Curtiss-Wright | NYSE:CW | unknown (-) | bearings-seals | keep_flagged | Pump seals and fluid sealing products. Mostly nuclear, so peripheral. | https://www.sec.gov/Archives/edgar/data/26324 |
| Broadwind, Inc. (Broadwind Industrial Solutions, LLC) | NASDAQ:BWEN | unknown (-) | gt-package-kitting | keep_flagged | Supply chain solutions, light fabrication, inventory management, and kitting and assembly services, primarily for the co | https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm |
| GE Aerospace | NYSE:GE | unknown (-) | cmc-components | keep_flagged | Captive SiC fibre (Huntsville) and CMC shrouds/nozzles for its own jet engines | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Safran (Safran Ceramics) | EPA:SAF | unknown (-) | cmc-components | keep_flagged | CMC parts and 25% of NGS fibre JV | https://compositesworld.com/news/ge-aviation-to-build-ceramic-matrix-composite-factories |
| Nippon Carbon Co., Ltd. | TSE:5302 | unknown (-) | cmc-components | keep_flagged | Hi-Nicalon SiC fibre; 50% of NGS Advanced Fibers | https://compositesworld.com/news/ge-aviations-opens-cmc-facility-in-alabama |
| UBE Corporation | TSE:4208 | unknown (-) | cmc-components | keep_flagged | Tyranno SiC fibre (my knowledge) | https://www.sec.gov/ |
| Rolls-Royce Holdings | LSE:RR. | unknown (-) | cmc-components | keep_flagged | CMC development for its engines (own knowledge) | https://www.sec.gov/ |
| IHI Corporation | TSE:7013 | unknown (-) | cmc-components | keep_flagged | CMC development for engine/turbine parts (my knowledge) | https://www.sec.gov/ |
| Mitsubishi Heavy Industries | TSE:7011 | unknown (-) | cmc-components | keep_flagged | Developer of CMC for gas turbine parts (my knowledge, unverified) | https://www.sec.gov/ |
| Comet Holding (Yxlon) | SIX:COTN | unknown (-) | ndt-ct-inspection | keep_flagged | Industrial X-ray and CT inspection systems | https://www.grandviewresearch.com/industry-analysis/x-ray-non-destructive-testing-equipment-market-report |
| Nikon Corporation (Nikon Metrology) | TSE:7731 | unknown (-) | ndt-ct-inspection | keep_flagged | Industrial CT systems | https://www.grandviewresearch.com/industry-analysis/x-ray-non-destructive-testing-equipment-market-report |
| Team Inc (TISI) | NYSE:TISI | unknown (-) | ndt-ct-inspection | keep_flagged | NDT inspection services (process, pipeline, power); service, not equipment | https://www.sec.gov/Archives/edgar/data/318833/000031883326000007/tisi-20251231.htm |
| Illinois Tool Works (North Star Imaging, Magnaflux) | NYSE:ITW | unknown (-) | ndt-ct-inspection | keep_flagged | CT systems and penetrants | https://www.sec.gov/Archives/edgar/data/49826/000004982626000008/a20251231-ex21.htm |
| Varex Imaging | NASDAQ:VREX | unknown (-) | ndt-ct-inspection | keep_flagged | X-ray tubes and detectors | https://www.sec.gov/Archives/edgar/data/1681622/000168162226000086/exhibit211-10xk2026.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | large-forgings | not_checked | Superalloy and specialty-steel ingot, billet and forged disc and ring forgings (not finished rotor parts) | https://www.sec.gov/Archives/edgar/data/1067983/000119312526452412/brka-20260930.htm |
| Paike New Materials (Jiangsu Paike / Pacific forging) | SSE:605123 | unknown (-) | seamless-rolled-rings | not_checked | Precision seamless rolled ring and disc forgings (not finished machined rotor parts) | https://m.gelonghui.com/news/5237635 |
| Shenzhen Wanze Group | SZSE:000534 | unknown (-) | sx-ds-eq-castings | not_checked | Superalloy hot-end castings / turbine blades (unverified) | https://news.10jqka.com.cn/field/sr/20260826/59458583.shtml |
| Daiichi Kigenso Kagaku Kogyo (DKKK) | TYO:4082 | unknown (-) | zirconia-zircon-feedstock | not_checked | Zirconium chemicals and zirconia ceramic powders | https://dempa-digital.com/?p=698828 |
| Tosoh Corp | TYO:4042 | unknown (-) | yttria-ysz-powder | not_checked | Zirconia / yttria-stabilized zirconia ceramic powder (mainly for structural ceramics, fuel cells and similar uses), a ma | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |

## Makers by node

### L1 Aeroderivative gas turbines (on-site / behind-the-meter power) (`gt-aeroderivative`)

- Content per parent: Crusoe's 29 LM2500XPRESS units = 'nearly 1 GW' (~34 MW each), so ~30 units per GW. 50 MW-class (LM6000/PE6000): ~20 per GW. Estimate based on sourced unit sizes.
- Constraint: The hot section shares SX/DS castings, coatings and disc forgings with commercial jet engines, which are also at record build rates. GEV aero orders jumped 6x YoY in Q3 2026. Lead times are reported at 24+ months.
- Substitution: Moderate: recip gensets and industrial turbines compete for 10-60 MW blocks. Refurbished cores (ProEnergy) stretch supply.
- Qualified makers: GE Vernova, Siemens Energy, Mitsubishi and Rolls-Royce are the established OEMs; ProEnergy ships used-core units; FTAI and Boom are not yet shipping at scale
- Concentration: Highly concentrated: GE Vernova (LM family via the GE/Baker Hughes ADGTJV) holds the dominant installed base; Siemens Energy and Mitsubishi are small second sources.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova | US | NYSE:GEV | unknown | not_checked | dominant |  |
| Baker Hughes |  | NASDAQ:BKR | unknown | not_checked | licensed packager, oil and gas field |  |
| GE Aerospace |  | NYSE:GE | unknown | not_checked | core designer and JV partner |  |
| Siemens Energy | Germany | XETRA:ENR | unknown | not_checked | second source |  |
| Mitsubishi Heavy Industries (Mitsubishi Power Aero) | Japan | TSE:7011 | unknown | not_checked | niche |  |
| Rolls-Royce Holdings (MT30 marine/power) | UK | LSE:RR. | unknown | keep_flagged | minor in land power |  |
| ProEnergy Services | US | private | unknown | not_checked | largest non-OEM |  |
| Boom Supersonic | US | private | unknown | not_checked | entrant, not yet shipping |  |
| Vericor Power Systems | US | private | unknown | not_checked | small |  |
| Centrax Gas Turbines | UK | private | unknown | not_checked | small packager |  |
| Zorya-Mashproekt | Ukraine | state_owned | unknown | not_checked | marginal |  |
| Chinese aero-derived makers (AECC group, CSSC / Harbin Marine; Dongfang Electric 1072.HK licensed small turbines) | China | unknown | unknown | not_checked | domestic only |  |
| FTAI Aviation | US | NASDAQ:FTAI | unknown | drop | entrant, pre-revenue as far as read |  |

### L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle) (`gt-heavy-duty`)

- Content per parent: Per GW of load: ~1.5-2.5 H-class units (a 7HA.03 is ~430 MW simple cycle; Doosan DGT6 is 380 MW). Estimate.
- Constraint: Three OEMs hold ~80% of capacity additions. Slots are sold into 2030-2031. Expansion is limited by hot-section castings, rotor forgings and specialty alloys, not by final assembly.
- Substitution: Hard: aeroderivatives, recips and fuel cells fill smaller blocks at higher $/kW. New entrants (Doosan, Chinese OEMs) take years to qualify.
- Qualified makers: 4 non-Chinese OEMs with H-class product in service or delivery (GEV, Siemens Energy, MHI, Doosan); Ansaldo GT36 early service; Chinese licensees serve domestic market only.
- Concentration: Three OEMs plus Doosan take nearly all non-China orders. Q1 2026 US large-turbine orders per McCoy via Korean press: Doosan 7, GE Vernova 6, MHI 4, Siemens Energy 1 (hypothesis). The map record says three OEMs hold about 80% of capacity additions.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova | US | NYSE:GEV | unknown | not_checked | Largest by installed base and orders |  |
| Siemens Energy AG | Germany | XETRA:ENR | unknown | keep_flagged | Second Western OEM; backlog plus reservations about 95 GW (hypothesis) |  |
| Mitsubishi Heavy Industries (Mitsubishi Power) | Japan | TSE:7011 | unknown | not_checked | Third OEM; large-frame backlog about 80 turbines / 35 GW (hypothesis); 4 of 18 U |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | keep_flagged | New entrant; 7 of 18 US large-turbine orders in Q1 2026 (McCoy, via Korean press |  |
| Ansaldo Energia | Italy | private | unknown | not_checked | Smaller Western OEM, active in US and Middle East |  |
| Dongfang Electric Corp | China | SHA (also HKG:1072):600875 | unknown | keep_flagged | Domestic China OEM, licensed designs, limited export |  |
| Shanghai Electric Group | China | SHA (also HKG:2727):601727 | unknown | keep_flagged | Domestic China, licensed design |  |
| Harbin Electric Corporation | China | state_owned | unknown | not_checked | Domestic China |  |
| Bharat Heavy Electricals (BHEL) | India | NSE:BHEL | unknown | keep_flagged | Licensed domestic Indian OEM |  |

### L1 Small and medium industrial gas turbines and gensets (`gt-industrial-midsize`)

- Content per parent: Titan 130 is ~16.5 MW and Titan 350 ~38 MW, so ~25-60 units per GW. Estimate.
- Constraint: Caterpillar is taking turbine orders into 2030 with no slack. Siemens Energy is lifting medium GT capacity from ~50 to ~80 units/yr. These units use the same castings and forgings base as larger machines.
- Substitution: Moderate: recips and aeroderivatives compete. OEM qualification of hot-section suppliers takes years.
- Qualified makers: Unknown
- Concentration: Highly concentrated: Solar, Siemens Energy, Baker Hughes and Kawasaki are the main sources in 5-60 MW (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Solar Turbines Incorporated | US | NYSE:CAT | unknown | keep | Largest in the 1-25 MW class (hypothesis) |  |
| Siemens Energy AG | Germany | XETRA:ENR | unknown | keep |  |  |
| Baker Hughes Company | US | NASDAQ:BKR | unknown | keep |  |  |
| Kawasaki Heavy Industries | Japan | TSE:7012 | unknown | keep_flagged |  |  |
| Everllence (formerly MAN Energy Solutions) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries (Mitsubishi Power) | Japan | TSE:7011 | unknown | keep_flagged |  |  |
| IHI Corporation | Japan | TSE:7013 | unknown | keep_flagged |  |  |
| GE Vernova | US | NYSE:GEV | unknown | keep |  |  |
| Capstone Green Energy Holdings (Capstone Energy Plus) | US | OTC/Nasdaq (confirm):CGEH | unknown | not_checked |  |  |
| Bharat Forge | India | BSE/NSE:500493 | unknown | keep_flagged |  |  |
| Ansaldo Energia | Italy | private | unknown | not_checked |  |  |
| Zorya-Mashproekt (Ukraine) and UEC-Saturn (Russia) | Ukraine/Russia | state_owned | unknown | not_checked |  |  |
| Centrax, OPRA Turbines, Vericor, ProEnergy | UK/Netherlands/US | private | unknown | not_checked |  |  |
| Chinese makers (Dongfang Electric SZSE/SSE 600875, Shanghai Electric 601727, AECC Aero Engine and Harbin Electric) | China | public | unknown | not_checked |  |  |

### L1 Heat recovery steam generators (HRSG) and bottoming cycle (`hrsg`)

- Content per parent: 1 HRSG per gas turbine in combined cycle; none in simple cycle.
- Constraint: Steam turbine orders for combined cycle doubled in 2025. The few qualified HRSG fabricators (Korea, US, Europe) face shop-space and welder limits. No hard HRSG lead-time data was found.
- Substitution: Not needed in simple-cycle and aeroderivative plants, which is one reason those are growing.
- Qualified makers: Roughly 10-15 globally qualified for F/H/J-class HRSGs (hypothesis).
- Concentration: Concentrated: OEM-owned shops plus a few specialists (Nooter/Eriksen, Vogt, CMI, Korean boilermakers); share unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova (HRSG business, ex-Alstom) |  | NYSE:GEV | unknown | not_checked |  |  |
| Siemens Energy / NEM Energy |  | XETRA:ENR | unknown | not_checked |  |  |
| Mitsubishi Heavy Industries |  | TSE:7011 | unknown | not_checked |  |  |
| BHI Co., Ltd. | South Korea | KOSDAQ:083650 | unknown | keep_flagged |  |  |
| SNT Energy | South Korea | KRX:100840 | unknown | keep_flagged |  |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | not_checked |  |  |
| Babcock & Wilcox Enterprises |  | NYSE:BW | unknown | not_checked |  |  |
| Thermax Ltd | India | NSE:THERMAX | unknown | keep_flagged |  |  |
| Hangzhou Boiler Group / Xizi Clean Energy Equipment | China | SZSE:002534 | unknown | keep_flagged |  |  |
| Hitachi Zosen (Kanadevia) | Japan | TSE:7004 | unknown | not_checked |  |  |
| Kawasaki Heavy Industries | Japan | TSE:7012 | unknown | not_checked |  |  |
| Harbin Electric / Dongfang Electric / Shanghai Electric | China | HKEX/SSE:1133 / 600875 / 601727 | unknown | keep_flagged |  |  |
| BHEL | India | NSE:BHEL | unknown | keep_flagged |  |  |
| Nooter/Eriksen |  | private | unknown | not_checked |  |  |
| Vogt Power International |  | private | unknown | not_checked |  |  |
| John Cockerill / CMI |  | private | unknown | not_checked |  |  |
| Other private makers (Rentech, Cleaver-Brooks, Ansaldo Caldaie, Cethar, Aalborg) |  | private | unknown | not_checked |  |  |

### L1 Gas reciprocating engine power plants and gensets (`recip-gas-gensets`)

- Content per parent: Wartsila's 790 MW Texas plant uses 42 x 50SG engines (~19 MW each), so ~53 engines per GW. Arithmetic from the source.
- Constraint: Record backlogs, with Caterpillar booking large recips out to 2029. Uses large crankshaft/block castings and forgings but little superalloy. It is relevant mainly as a substitute that relieves turbine demand.
- Substitution: Substitutes for turbines in 10-50 MW blocks. Not a superalloy bottleneck.
- Concentration: Top makers by large gas engine sales: Caterpillar, Wartsila, INNIO, Rolls-Royce mtu, Cummins; Hypothesis, no share data found

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| INNIO N.V. (Jenbacher, Waukesha) |  | US (IPO June 2026; exact exchange not verified):INIO | unknown | keep |  | capacity framework 1.25 GW over three years Rehlko |
| Caterpillar Inc. |  | NYSE:CAT | unknown | not_checked |  |  |
| Wartsila Oyj | Finland | Nasdaq Helsinki:WRT1V | unknown | keep |  |  |
| Cummins Inc. |  | NYSE:CMI | unknown | keep |  |  |
| Rolls-Royce Holdings (Power Systems, mtu) |  | LSE:RR. | unknown | not_checked |  |  |
| Generac Holdings |  | NYSE:GNRC | unknown | keep_flagged |  |  |
| Power Solutions International |  | Nasdaq:PSIX | unknown | keep |  |  |
| ERock, Inc. |  | unknown (US):EROC | unknown | keep_flagged |  |  |
| Weichai Power | China | SZSE / HKEX:000338.SZ / 2338.HK | unknown | keep_flagged |  |  |
| China Yuchai International | China (Singapore-registered) | NYSE:CYD | unknown | keep_flagged |  |  |
| HD Hyundai Heavy Industries (HD Hyundai Power Systems / HiMSEN) | South Korea | KRX:329180 | unknown | keep_flagged |  |  |
| Everllence SE (formerly MAN Energy Solutions) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Rehlko (formerly Kohler Energy) |  | private | unknown | not_checked |  |  |
| Deutz AG; Kawasaki Heavy (TSE:7012); Mitsubishi Heavy (TSE:7011); Yanmar; Volvo Penta (AB Volvo); FPT/Iveco |  | public | unknown | keep_flagged |  |  |
| Capstone Energy Plus; Tecogen |  | CGEH / TGEN | unknown | keep_flagged |  |  |

### L1 Steam turbines and steam turbine generators for combined-cycle bottoming (`steam-turbine-bottoming`)

- Content per parent: One steam turbine per 1-2 gas turbines in combined cycle (2-on-1 is typical; ODEC Wildcat Point has 2 GTs + 2 HRSGs + 1 ST). None in simple cycle.
- Constraint: Data center projects commission frame units in simple cycle first and later convert to combined cycle by adding HRSGs and steam turbines (Fermi 10-Q). That defers bottoming-cycle demand but adds it later. Steam turbine rotors, last-stage blades and casings draw on the same forgemasters and foundries as gas turbines. No steam-turbine lead time was sourced this run.
- Substitution: Simple-cycle operation avoids it at an efficiency penalty. Recips and aeroderivatives are alternatives.
- Qualified makers: Unknown; at least 8 to 10 OEM-grade makers worldwide, 3 dominant in the West
- Concentration: GE Vernova, Siemens Energy and Mitsubishi lead outside China; Chinese big three dominate China (from knowledge, hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova |  | NYSE:GEV | unknown | not_checked | Top 3 global |  |
| Siemens Energy |  | XETRA:ENR | unknown | not_checked |  |  |
| Mitsubishi Heavy Industries |  | TSE:7011 | unknown | not_checked |  |  |
| Doosan Enerbility |  | KRX:034020 | unknown | not_checked |  |  |
| Doosan Skoda Power | Czech Republic | subsidiary | unknown | keep_flagged |  |  |
| Toshiba Energy Systems & Solutions | Japan | private | unknown | not_checked |  |  |
| Fuji Electric |  | TSE:6504 | unknown | not_checked |  |  |
| Kawasaki Heavy Industries |  | TSE:7012 | unknown | not_checked |  |  |
| Ebara (Elliott Group) | US/Japan | subsidiary | unknown | not_checked |  |  |
| Bharat Heavy Electricals (BHEL) |  | NSE:BHEL | unknown | not_checked |  |  |
| Triveni Turbine | India | NSE:TRITURBINE | unknown | keep_flagged |  |  |
| Shanghai Electric Group | China | SSE / HKEX:601727 / 2727 | unknown | keep_flagged |  |  |
| Dongfang Electric | China | SSE / HKEX:600875 / 1072 | unknown | keep_flagged |  |  |
| Harbin Electric Corporation (Harbin Electric Co.) | China | HKEX:1133 | unknown | keep_flagged |  |  |
| Hangzhou Steam Turbine Power Group | China | public | unknown | keep_flagged |  |  |
| Ansaldo Energia | Italy | private | unknown | not_checked |  |  |
| SIFCO Industries |  | NYSE American:SIF | unknown | not_checked | Component supplier |  |
| Nanjing Turbine & Electric, Kaluga Turbine Works, Ural Turbine Works, MAN Energy Solutions |  | unknown | unknown | not_checked |  |  |

### L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines (`turbogenerator`)

- Content per parent: 1 per gas turbine, plus 1 per steam turbine in combined cycle.
- Constraint: Generator rotor shafts and retaining rings come from the same small set of heavy forgemasters as turbine rotors. No 2026 generator-specific lead-time data was found, so the constraint is unverified.
- Substitution: OEM-integrated. Independent makers (Brush, Toshiba, BHEL) are alternatives for some frames.
- Qualified makers: Roughly 10-15 qualified large-generator makers worldwide (hypothesis); only about 3 OEM-integrated groups serve most US data-center gas turbine demand.
- Concentration: Highly concentrated in the turbine OEMs (GE Vernova, Siemens Energy, Mitsubishi group) plus Toshiba, Hitachi, Doosan, BHEL and Chinese state groups; share figures unknown.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova |  | NYSE:GEV | unknown | not_checked |  |  |
| Siemens Energy |  | XETRA:ENR | unknown | not_checked |  |  |
| Mitsubishi Electric |  | TSE:6503 | unknown | not_checked |  |  |
| Mitsubishi Heavy Industries |  | TSE:7011 | unknown | not_checked |  |  |
| Toshiba Energy Systems & Solutions |  | private | unknown | not_checked |  |  |
| Hitachi (Hitachi Mitsubishi / Hitachi Energy not generators) |  | TSE:6501 | unknown | not_checked |  |  |
| Fuji Electric |  | TSE:6504 | unknown | not_checked |  |  |
| Doosan Enerbility |  | KRX:034020 | unknown | not_checked |  |  |
| Hyundai Electric & Energy Systems |  | KRX:267260 | unknown | keep_flagged |  |  |
| WEG S.A. |  | B3:WEGE3 | unknown | keep_flagged |  |  |
| BHEL |  | NSE:BHEL | unknown | not_checked |  |  |
| Dongfang Electric |  | SSE / HKEX:600875 / 1072 | unknown | keep_flagged |  |  |
| Shanghai Electric Group |  | SSE / HKEX:601727 / 2727 | unknown | keep_flagged |  |  |
| Harbin Electric Co. |  | HKEX:1133 | unknown | keep_flagged |  |  |
| Ansaldo Energia |  | private | unknown | not_checked |  |  |
| Brush Turbogenerators |  | private | unknown | not_checked |  |  |
| Capstone Green Energy |  | OTC:CGEH | unknown | not_checked |  |  |

### L2 Hydrodynamic bearings and sealing systems (`bearings-seals`)

- Content per parent: 2-3 journal bearings and 1 thrust bearing per rotor, plus many seal segments. Estimate.
- Constraint: No evidence of an acute constraint was found. Several qualified makers exist. Not researched in depth.
- Substitution: Moderate to easy across qualified vendors.
- Qualified makers: Unknown. The map lists 6 makers. Several qualified vendors exist, but none could be verified.
- Concentration: Moderately concentrated by design family, with OEM-affiliated specialists. Not verified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Waukesha Bearings (Dover) |  | NYSE:DOV | unknown | keep_flagged |  |  |
| Kingsbury Inc. |  | private | unknown | not_checked |  |  |
| Miba AG |  | private | unknown | not_checked |  |  |
| John Crane (Smiths Group) |  | LSE:SMIN | unknown | keep_flagged |  |  |
| Technetics Group (Enpro) |  | NYSE:NPO | unknown | keep_flagged |  |  |
| Flowserve |  | NYSE:FLS | unknown | keep_flagged |  |  |
| Curtiss-Wright |  | NYSE:CW | unknown | keep_flagged |  |  |
| IDEX (FTL Seals Technology) |  | NYSE:IEX | unknown | keep |  |  |
| Eagle Industry / EKK |  | subsidiary | unknown | keep_flagged |  |  |
| Chromalloy (Veritas Capital) |  | private | unknown | not_checked |  |  |
| Oerlikon Metco (Oerlikon AG) |  | subsidiary | unknown | keep_flagged |  |  |
| Capstone Green Energy |  | OTC:CGEH | unknown | drop |  |  |

### L2 Casings, exhaust frames and structural rings (`casings-frames`)

- Content per parent: One set per unit, tens of tonnes for heavy-duty frames. Estimate.
- Constraint: Trade press says turbine plant capacity is constrained by large castings and forgings from a very limited global supplier base. No casing-specific lead time was found.
- Substitution: Moderate: fabrication can replace some castings, with OEM redesign.
- Qualified makers: unknown
- Concentration: Unknown; the map record's trade-press claim is that large castings and forgings come from a very limited global supplier base.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | United States | NYSE:HWM | unknown | keep_flagged | Leader; Gas Turbines end-market revenue was $349M in Q3 2026 |  |
| Guizhou Hangyu Technology Development Co., Ltd. | China | Shanghai STAR Market:688239 | unknown | keep_flagged | Challenger: a Chinese ring forger whose new LTAs come mainly from gas turbines | supply_agreement Unnamed gas turbine customers 1H 2026 Backlog RMB8.876bn at 1H26 (+48.73%) |
| Guizhou Hangyu Technology | China | SSE STAR:688239 | unknown | keep_flagged |  |  |
| Wuxi Paike New Materials | China | SSE:605123 | unknown | keep_flagged |  |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | keep_flagged |  |  |
| Korea Cast Iron Pipe Industry | South Korea | public | unknown | keep_flagged |  |  |
| Japan Casting & Forging (Nippon Steel group) | Japan | subsidiary | unknown | keep_flagged |  |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | keep_flagged |  |  |
| Sheffield Forgemasters | UK | state_owned | unknown | not_checked |  |  |
| Frisa | Mexico | private | unknown | not_checked |  |  |
| Broadwind, Inc. |  | NASDAQ:BWEN | unknown | drop |  |  |

### L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) (`combustion-hardware`)

- Content per parent: One set of liners, transition pieces and fuel nozzles per combustor can; a frame turbine has 12-24 cans, replaced every combustion inspection.
- Constraint: Fabrication needs certified welders and brazers (reported shortage) and coated superalloy sheet from a concentrated supply base. Fuel nozzles are OEM-specific and partly additively made.
- Substitution: Moderate: several aftermarket fabricators exist, but OEM qualification is required for new units.
- Qualified makers: OEM in-house production dominates new units (GE Vernova, Siemens Energy, MHI). Five independent suppliers have filing or news evidence this run: Woodward, Azad, Doncasters/DPC, Parker (aero nozzles) and CECO (adjacent). Known aftermarket or independent fabricators not re-verified this run: PSM (Hanwha Aerospace), Chromalloy, EthosEnergy, Sulzer. Estimate: fewer than 10 independent suppliers worldwide qualified with the big three OEMs for new-unit combustion parts.
- Concentration: Moderate to high for new units because OEM qualification is required. Fuel and combustion-control systems are concentrated in Woodward (plus Parker in aero nozzles). Independent hot-section and combustion component makers are gaining long-term deals and customer-funded capacity: DPC took $98.0M of capacity reservation fees in 9M 2026, and Azad holds a six-year Siemens Energy contract. Welder and brazer shortages and supply of coated superalloy sheet are the reported constraints.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Woodward, Inc. | United States | NASDAQ:WWD | unknown | keep | Leader in gas turbine fuel and combustion-control systems. FY2025 power generati |  |
| Azad Engineering Ltd | India | NSE/BSE:AZAD | unknown | keep_flagged | Challenger: a low-cost-country supplier gaining multi-year OEM contracts with Si | supply_agreement Siemens Energy 2025-01 EUR90.1M |
| DPC Holdings PLC (Doncasters) | United Kingdom | NYSE:DPC | unknown | keep_flagged | Major independent IGT hot-section and combustion component supplier. IGT revenue | capacity_reservation Unnamed OEM customers (aerospace and IGT) 2026 (9M to 2026-09-27) $98.0M capacity reservation fees received in 9M 2026 (FY2025: $10.1M); re |
| Parker Hannifin Corp | United States | NYSE:PH | unknown | keep_flagged | Big name; aero fuel nozzle incumbent |  |
| Hanwha Aerospace (PSM) | South Korea | KRX:012450 | unknown | keep_flagged | Aftermarket maker and repairer. |  |
| Sulzer | Switzerland | SIX:SUN | unknown | keep_flagged |  |  |
| GE Vernova | US | NYSE:GEV | unknown | keep_flagged |  |  |
| Siemens Energy | Germany | XETRA:ENR | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries | Japan | TSE:7011 | unknown | keep_flagged |  |  |
| EthosEnergy |  | private | unknown | not_checked |  |  |
| Chromalloy |  | private | unknown | not_checked |  |  |
| SIFCO Industries | US | NYSE American:SIF | unknown | drop |  |  |

### L2 Compressor blades and vanes (`compressor-airfoils`)

- Content per parent: Roughly 1,000-2,000 compressor airfoils per heavy-duty unit. Estimate.
- Constraint: Not superalloy castings, so less acute. Still needs precision forging, 5-axis milling and OEM qualification. Low-cost-country suppliers (India) are taking share under long-term agreements.
- Substitution: Moderate: several qualified forgers and machiners per OEM.
- Qualified makers: Only a few independent suppliers have evidence this run: Azad (GE Vernova, Siemens Energy, BHEL), SIFCO and Crawford United/Komtek (IGT forgings in general). OEMs also make airfoils in-house. Known qualified forgers and machiners not re-verified this run: Leistritz Turbinentechnik, Blades Technology, Hanwha Aerospace, PCC, Doncasters. Estimate: about 8-15 qualified compressor airfoil suppliers worldwide across the three big OEMs.
- Concentration: Unknown; fragmented with several qualified suppliers per OEM per the map record.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Azad Engineering Ltd | India | NSE/BSE:AZAD | unknown | keep_flagged | Challenger: a fast-growing low-cost-country supplier holding long-term agreement | supply_agreement GE Vernova International unknown (reported in upstox article) Rs960 crore; supply_agreement BHEL 2026-10 Rs52.68 crore; supply_agreement Siemen |
| PCC (Precision Castparts) |  | subsidiary | unknown | keep_flagged |  |  |
| DPC Holdings (Doncasters) | UK | NYSE:DPC | unknown | keep_flagged |  |  |
| Hanwha Aerospace | South Korea | KRX:012450 | unknown | keep_flagged |  |  |
| Leistritz Turbinentechnik | Germany | private | unknown | not_checked |  |  |
| Blades Technology | Israel | private | unknown | not_checked |  |  |
| SIFCO Industries, Inc. | United States | NYSE American:SIF | unknown | drop | Niche small-cap forger |  |
| Crawford United (Komtek Forge) | US | OTC:CRAWA | unknown | drop |  |  |
| TAT Technologies (Turbochrome) | Israel | NASDAQ:TATT | unknown | drop |  |  |

### L2 Gas turbine package content: supply chain kitting, piping, light fabrication (`gt-package-kitting`)

- Content per parent: One kit set per gas turbine package. Estimate.
- Constraint: Low: many fabricators and distributors can do this work. Demand rises with OEM shipments. Value is logistics and inventory management, not scarce capability.
- Substitution: Easy: OEMs can in-source or switch kitters.
- Qualified makers: Unknown
- Concentration: Unknown. Only one listed kitter (Broadwind) identified; the rest of the field is fragmented and private.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadwind, Inc. (Broadwind Industrial Solutions, LLC) | US | NASDAQ:BWEN | unknown | keep_flagged | Only listed pure-ish US kitter named; small cap. Sold the Abilene heavy fabricat |  |
| OEM in-house (GE Vernova, Siemens Energy, Mitsubishi Heavy, others) |  | unknown | unknown | not_checked |  |  |
| Regional fabricators and distributors (many, private, unnamed) |  | private | unknown | not_checked |  |  |

### L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished (`hot-section-airfoils`)

- Content per parent: Several hundred cast airfoils per heavy-duty unit across ~4 stages (estimate). They are replaced at each hot-gas-path interval, so the aftermarket adds roughly as much demand again (estimate).
- Constraint: EPRI names hot-section blades and rotor forgings the primary bottlenecks. Howmet says customers' 2031 capacity is sold out and new commitments take ~2 years to become capacity because of equipment lead times. OEM part qualification takes 1-3 years.
- Substitution: Very hard: each design is OEM-specific and qualified part by part. Repair and refurbishment stretch supply. SpaceX and Boom are trying to vertically integrate, but analysts see SpaceX product ~4 years away.
- Qualified makers: Few. Howmet, PCC, Doncasters and CPP (GE-bound) dominate in the West. Yingliu (China) and Azad (India, MHI vane segments) are the non-Western merchant suppliers on the map.
- Concentration: High. Howmet holds more than 50% of IGT blades (CEO, as reported). PCC and Doncasters take most of the rest of the independent market. OEM captives (GE, MHI) are a separate pool.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Leader. CEO says >50% of IGT blades. Gas Turbines revenue was $349M in Q3'26 (pe |  |
| PCC Airfoils (Precision Castparts Corp.) | US | NYSE:BRK-B | unknown | keep | Leader, No. 2 in IGT airfoils (estimate). Large, one line. |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep | Challenger and No. 3 merchant IGT airfoil house (estimate). IGT revenue $144.3M  | supply_agreement Unnamed IGT OEM 2026-09-01 >$200M capacity investment (customer share ~80%); capacity_reservation Specific customers (unnamed) 2026-09-27 $98.0 |
| Jiangsu/Anhui Yingliu Electromechanical (Anhui Yingliu) | China | SSE:603308 | unknown | not_checked | Challenger and main Chinese merchant source. Siemens Energy's sole China supplie | other Siemens Energy 2026-04-24 |
| Azad Engineering | India | NSE/BSE:AZAD | unknown | keep_flagged | Niche and rising. Single source to MHI for certain hot-section nozzle vane segme | supply_agreement Mitsubishi Heavy Industries 2026-03 Combined contract value USD 156.36M (single blog source; unverified); purchase_order Mitsubishi Heavy Indus |
| Consolidated Precision Products (CPP) | US | private | unknown | keep_flagged | Major casting house; GE is buying it to secure airfoil capacity | customer_investment GE Aerospace 2026-09-08 $11.75bn |
| SpaceX (Bastrop TX turbine blade foundry) | US | private | unknown | not_checked | Entrant; Jefferies sees product ~4 years away |  |
| Anhui Yingliu Electromechanical Co. (Yingliu) | China | SSE:603308 | unknown | keep_flagged | Chinese IGT blade caster serving a foreign OEM |  |
| PTC Industries Ltd (Aerolloy) | India | NSE:PTCIL | unknown | keep_flagged | Small Indian caster, IGT airfoil supply not confirmed |  |
| Chromalloy |  | private | unknown | not_checked |  |  |
| Mitsubishi Heavy Industries (in-house) | Japan | TSE:7011 | unknown | keep_flagged |  |  |
| GE Vernova / GE Aerospace (in-house and Avio Aero) | US | NYSE:GEV | unknown | keep_flagged |  |  |
| Doosan Enerbility (in-house) and HD Hyundai Marine Engine | South Korea | KRX:034020 | unknown | keep_flagged |  |  |
| SpaceX (Bastrop, TX foundry) |  | private | unknown | not_checked |  |  |
| GKN Aerospace TPC Components (Melrose) |  | subsidiary | unknown | drop |  |  |
| Wanze (000534), Tunan (300855), Gaona (300034) | China | public | unknown | drop |  |  |

### L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control (`inlet-exhaust-emissions`)

- Content per parent: One inlet system, one exhaust system and (where required) one SCR/CO system per unit.
- Constraint: Order surges at specialists and catalyst lead times. Permitting pressure is rising: the Memphis xAI turbines operated without pollution controls. The constraint is medium, mostly fabrication shop capacity.
- Substitution: Moderate: several fabricators and catalyst makers.
- Qualified makers: Estimate 10-20 fabricators and catalyst makers globally (map record); nine named here, only CECO verified with filings.
- Concentration: Moderate; many steel fabricators, few filter-house and catalyst suppliers. Evidence thin beyond CECO.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| CECO Environmental Corp. | United States | NASDAQ:CECO | unknown | keep | Leader among independent gas turbine exhaust and emissions specialists. Record o | purchase_order Unnamed customer (natural gas power generation) 2026-Q1 ~$300M |
| Donaldson Company |  | NYSE:DCI | unknown | keep |  |  |
| Camfil |  | private | unknown | not_checked |  |  |
| Nederman Holding (Nederman Pneumafil) |  | Nasdaq Stockholm:NMAN | unknown | keep_flagged |  |  |
| The Environmental Group Ltd (Baltec) |  | ASX:EGL | unknown | keep_flagged |  |  |
| AAF International |  | subsidiary | unknown | keep_flagged |  |  |
| Parker-Hannifin (filtration) |  | NYSE:PH | unknown | keep_flagged |  |  |
| Cormetech |  | private | unknown | not_checked |  |  |
| Johnson Matthey |  | LSE:JMAT | unknown | drop |  |  |

### L2 Load gearboxes and high-speed precision reduction gearing (`precision-gearing`)

- Content per parent: 1 load gearbox per mid-size or aero GT genset where speeds differ. Estimate.
- Constraint: Requires precision grinding and balancing capacity and OEM qualification. Demand is up with midsize turbine orders. Lead time is moderate and alternatives exist.
- Substitution: Moderate: several qualified gear houses globally.
- Qualified makers: Only Broadwind (Brad Foote) has filing and release evidence this run, as a supplier to a leading OEM of midsized natural gas turbines. Established turbo-gear houses not re-verified this run: RENK, Flender, Allen Gears, Philadelphia Gear (Timken), Voith BHS. Estimate: about 6-10 qualified load-gearbox and gear-set suppliers globally.
- Concentration: Moderate: several qualified gear houses, with lead time and precision grinding capacity as the constraint. Broadwind's orders are lumpy: Q3 2026 Gearing orders fell 38% because a large prior-year OEM power-gen order did not repeat. A TVA aeroderivative peaker exhibit confirms one 'gearbox with integral clutch' per unit.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadwind, Inc. (Brad Foote Gear Works) | United States | NASDAQ:BWEN | unknown | keep | Niche micro-cap. A qualified gearing supplier to a leading midsized-GT OEM. Q3 2 | supply_agreement Unnamed leading OEM of midsized natural gas turbines 2025-07 >$6M; purchase_order Unnamed leading OEM of midsized natural gas turbines 2026-03  |
| RENK Group AG | Germany | XETRA:R3NK | unknown | keep_flagged |  |  |
| Timken (Philadelphia Gear) | US | NYSE:TKR | unknown | keep_flagged |  |  |
| Flender GmbH | Germany | private | unknown | not_checked |  |  |
| Voith Group (Voith Turbo BHS) | Germany | private | unknown | not_checked |  |  |
| David Brown Santasalo | UK/Finland | private | unknown | not_checked |  |  |
| Allen Gears (Langley Holdings) | UK | private | unknown | not_checked |  |  |
| Regal Rexnord (Altra gearing brands) | US | NYSE:RRX | unknown | keep_flagged |  |  |
| Kawasaki Heavy Industries | Japan | TSE:7012 | unknown | not_checked |  |  |
| Sumitomo Heavy Industries | Japan | TSE:6302 | unknown | keep_flagged |  |  |
| Elecon Engineering | India | NSE:ELECON | unknown | keep_flagged |  |  |
| China High Speed Transmission Equipment Group | China | HKEX:0658 | unknown | keep_flagged |  |  |
| Hangzhou Advance Gearbox Group | China | SSE:601177 | unknown | keep_flagged |  |  |

### L2 Rotor wheels, discs, spacers and shafts (finished) (`rotor-wheels-discs-shafts`)

- Content per parent: Heavy-duty rotor: ~4 turbine wheels plus ~15-18 compressor discs/wheels and spacers (estimate). Large discs/spacers weigh 7,500-24,000 lb each (patent).
- Constraint: Wheel forgings take 2-3 years. Only a limited number of facilities worldwide make superalloy turbine-wheel forgings, and they also serve aerospace and defense. The 7FA fleet hitting rotor life limits adds replacement demand.
- Substitution: Very hard: alloy, ingot size and forging route are certified per design. Rotor life extension (MD&A, EthosEnergy) is the only near-term relief.
- Qualified makers: Unknown; handful of qualified forgemasters per OEM
- Concentration: High: a handful of forgemasters plus OEM in-house machining

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MD&A (Mechanical Dynamics & Analysis) | US | private | unknown | not_checked | Niche independent; one of the few non-OEM sources |  |
| PCC (Wyman-Gordon / PCC Forged Products) | US | subsidiary | unknown | keep_flagged | Leader in large superalloy forgings. Large, one line. |  |
| ATI Inc. |  | NYSE:ATI | unknown | keep_flagged |  |  |
| PCC Wyman-Gordon (Precision Castparts) |  | subsidiary | unknown | keep |  |  |
| SIFCO Industries |  | NYSE American:SIF | unknown | keep |  |  |
| Crawford United (Komtek Forge) |  | OTC:CRAWA | unknown | keep_flagged |  |  |
| Howmet Aerospace |  | NYSE:HWM | unknown | keep_flagged |  |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | keep_flagged |  |  |
| Kobe Steel | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Doosan Enerbility | Korea | KRX:034020 | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries | Japan | TSE:7011 | unknown | keep_flagged |  |  |
| Guizhou Hangyu Technology | China | SSE STAR:688239 | unknown | keep_flagged |  |  |
| Paike New Materials (Jiangsu Paike / Pacific forging) | China | SSE:605123 | unknown | keep_flagged |  |  |
| Gaona Aero Material | China | SZSE:300034 | unknown | keep_flagged |  |  |
| Bharat Heavy Electricals (BHEL) | India | NSE:BHEL | unknown | not_checked |  |  |
| PTC Industries (Aerolloy) | India | NSE:PTCIL | unknown | keep_flagged |  |  |
| voestalpine BOHLER Edelstahl | Austria | subsidiary | unknown | keep_flagged |  |  |
| Aubert & Duval | France | private | unknown | not_checked |  |  |
| Saarschmiede (Saarstahl group) | Germany | private | unknown | not_checked |  |  |
| MD&A and EthosEnergy |  | private | unknown | not_checked |  |  |
| GE Vernova, Siemens Energy, in-house OEM rotor shops |  | public | unknown | keep_flagged |  |  |

### L3 Ceramic cores and investment shell systems (`ceramic-cores-shell`)

- Content per parent: At least one core per cooled casting, consumed (leached out) every time. Core yield losses multiply demand. Estimate.
- Constraint: Complex IGT cores are large and fragile and need precision injection tooling with long lead times. Foundries are adding core plants (Howmet Morristown and Whitehall, Doncasters Bochum large-core hall by end-2026). Merchant core makers are few. Shell and wax materials are much less constrained.
- Substitution: Hard: core design sets cooling performance. 3D-printed cores (Lithoz) are emerging for low-volume and new designs.
- Qualified makers: unknown
- Concentration: Captive-dominated: Howmet, PCC, Doncasters and Chromalloy make most cores in-house; merchant cores come from a handful (Morgan/Certech, CoorsTek, Noritake, Avignon, Chinese makers). Not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Morgan Advanced Materials (Technical Ceramics / Certech) | UK | LSE:MGAM | unknown | keep_flagged | Leader among merchant core makers (estimate). Small/mid cap; market cap not foun |  |
| Howmet Aerospace (captive cores) | US | NYSE:HWM | unknown | keep_flagged | Captive leader |  |
| DPC Holdings (Doncasters, captive cores) | UK/Germany | NYSE:DPC | unknown | not_checked | Captive |  |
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
- Qualified makers: unknown
- Concentration: Believed concentrated in a few Western producers (UK, France, India) plus Chinese and Russian supply. Unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AMG Chrome (AMG Critical Materials) | UK / Germany | Euronext Amsterdam:AMG | unknown | not_checked |  |  |
| Delachaux Group (Delachaux Metallurgie) | France | private | unknown | not_checked |  |  |
| Metallurgical Products India | India | private | unknown | not_checked |  |  |
| Klyuchevsky Ferroalloy Plant | Russia | private | unknown | not_checked |  |  |
| Chinese aluminothermic and electrolytic chromium producers (unnamed) | China | unknown | unknown | not_checked |  |  |
| Outokumpu Oyj (pilot only) | Finland / US | Nasdaq Helsinki:OUT1V | unknown | drop |  |  |

### L3 Ceramic matrix composites (SiC/SiC) for hot-section parts (`cmc-components`)

- Content per parent: Not yet in volume heavy-duty IGT. A DOE-backed GE project targets cooled CMC nozzles. Estimate.
- Constraint: Fiber (Hi-Nicalon) and CVI capacity is captive to aerospace. Not a current IGT bottleneck, but a future pull on the same suppliers.
- Substitution: N/A today: superalloys are the incumbent.
- Qualified makers: unknown
- Concentration: Highly concentrated: fibre from Nippon Carbon/NGS, UBE and GE; parts from GE and Safran (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace |  | NYSE:GE | unknown | keep_flagged | Leader, captive |  |
| Safran (Safran Ceramics) |  | EPA:SAF | unknown | keep_flagged |  |  |
| Nippon Carbon Co., Ltd. |  | TSE:5302 | unknown | keep_flagged |  |  |
| UBE Corporation |  | TSE:4208 | unknown | keep_flagged |  |  |
| Rolls-Royce Holdings |  | LSE:RR. | unknown | keep_flagged |  |  |
| Precision Castparts (PCC) |  | subsidiary | unknown | keep |  |  |
| CoorsTek |  | private | unknown | not_checked |  |  |
| IHI Corporation |  | TSE:7013 | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries |  | TSE:7011 | unknown | keep_flagged |  |  |

### L3 Cobalt (superalloy grade) (`cobalt`)

- Content per parent: About 8-10 wt% in many Ni superalloys and ~50% in cobalt-base vane alloys. Estimate.
- Constraint: DRC export quota (2026 quota ~96,600 t, under half of prior output) pushed prices up. Over half of cobalt in North America goes to superalloys, which cannot easily substitute. The market is large relative to IGT demand, so this is a price risk more than an availability bottleneck.
- Substitution: Hard in vane alloys and bond coats.
- Qualified makers: Roughly 8-12 refineries outside China make superalloy-grade cobalt metal (cathode, rounds, briquettes, powder): Vale Port Colborne and Long Harbour (SEC-confirmed: 973 t + 2,266 t cobalt rounds in 2025), Glencore Nikkelverk and Murrin Murrin, Sumitomo Metal Mining Niihama, Sherritt Fort Saskatchewan, Umicore Kokkola, ERG/Chambishi, and Ambatovy. Several Chinese electrolytic-cobalt producers (Huayou, Jinchuan, GEM, Hanrui, Tengyuan) add to that. Only Vale's figure was verified this session; the rest of the list comes from prior knowledge. US projects such as USSM in Missouri, Electra in Ontario (battery-grade sulfate only) and Cobalt Blue are not yet producing.
- Concentration: Mine supply is very concentrated: the DRC produces about 70% or more (prior knowledge, not re-verified), mostly as hydroxide from CMOC and Glencore. Refining is concentrated in China. Superalloy-grade metal from outside China is a small pool led by Vale, Glencore, SMM, Sherritt and Umicore. As the node says, this is a price risk for IGT (2025 hydroxide prices rose more than 300% per the Cobalt Institute) more than a volume limit. GE Vernova's 10-K lists cobalt among materials it buys from a single supplier, a few suppliers, or one country.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vale Base Metals (Vale S.A.) | Canada (refineries) / Brazil (parent) | NYSE:VALE | unknown | keep | Leading non-Chinese producer of refined cobalt metal for alloys |  |
| Glencore | Switzerland | LSE:GLEN | unknown | keep_flagged | Leader (one of the top two global cobalt producers) |  |
| CMOC Group | China | HKEX / SSE:3993.HK / 603993.SS | unknown | keep_flagged | Largest cobalt miner by volume (prior knowledge). Its output is feedstock that m |  |
| Eurasian Resources Group (ERG) | Luxembourg / Kazakhstan; operations in DRC and Zambia | private | unknown | not_checked | Major DRC producer |  |
| Umicore | Belgium (Kokkola refinery, Finland) | Euronext Brussels:UMI | unknown | keep_flagged | Major non-Chinese cobalt refiner |  |
| Sumitomo Metal Mining | Japan | TSE:5713 | unknown | keep_flagged | Main Japanese cobalt metal producer |  |
| Sherritt International | Canada | TSX:S | unknown | keep_flagged | Niche Western cobalt refiner and a small-cap. Supply depends on Cuban feed. |  |
| Zhejiang Huayou Cobalt | China | SSE:603799 | unknown | keep_flagged | Leading Chinese cobalt refiner |  |
| Sibanye-Stillwater |  | NYSE:SBSW | unknown | keep_flagged |  |  |
| ERG (Eurasian Resources Group) |  | private | unknown | not_checked |  |  |
| Jinchuan Group International (HKEX:2362) / Norilsk Nickel / Jervois / GEM Co / Freeport Cobalt (Kokkola) / Shalina |  | unknown | unknown | not_checked |  |  |
| Nexa Resources |  | NYSE:NEXA | unknown | drop |  |  |
| Electra Battery Materials |  | NASDAQ:ELBM | unknown | drop |  |  |

### L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) (`combustor-sheet-alloys`)

- Content per parent: Tens to hundreds of kg of sheet per combustor set. Estimate.
- Constraint: Supply is concentrated: one low-authority source calls Haynes the originator and primary producer of Hastelloy X. No 2026 shortage reports were found.
- Substitution: Moderate: VDM, Special Metals and ATI make equivalent grades, though OEM drawings call out specific alloys.
- Qualified makers: Unknown; at least four Western mills (Haynes, VDM, Special Metals, ATI)
- Concentration: Highly concentrated: Acerinox (Haynes plus VDM) controls the originator of Hastelloy X and 230/282 plus a second main Western source; Special Metals and ATI are the other Western sources.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Haynes International, Inc. | United States | BME:ACX (parent) | unknown | keep | Leader; originator and primary global producer of Hastelloy X (low-authority sou |  |
| ATI Inc. | United States | NYSE:ATI | unknown | keep | Major independent producer (big name) |  |
| VDM Metals GmbH | Germany | BME:ACX (parent) | unknown | keep | Major European maker |  |
| Special Metals Corporation (PCC) | US/UK | subsidiary | unknown | keep_flagged |  |  |
| Universal Stainless & Alloy Products | US | NASDAQ:USAP | unknown | keep_flagged |  |  |
| Gaona Aero Material (Gangyan / CISRI) | China | SZSE:300034 | unknown | keep_flagged |  |  |
| Nippon Yakin Kogyo | Japan | TSE:5480 | unknown | keep_flagged |  |  |
| Daido Steel | Japan | TSE:5471 | unknown | keep_flagged |  |  |
| Fushun Special Steel / Baowu Special Metallurgy / Jiangsu Toland (China) | China | unknown | unknown | not_checked |  |  |

### L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings (`generator-retaining-rings`)

- Content per parent: 2 retaining rings and 1 rotor forging per turbogenerator. Estimate.
- Constraint: Unverified. The turbogenerator node already says rotor shafts and retaining rings come from the same small set of heavy forgemasters as turbine rotors. SEC full-text search for 'retaining rings' with 'generator' returned 0 hits, and no 2026 lead time was found.
- Substitution: Older 18Mn5Cr rings are obsolete because of stress-corrosion cracking. No practical substitute.
- Qualified makers: Unknown; likely under 15 worldwide (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Japan Steel Works (JSW) | Japan | TSE:5631 | unknown | keep_flagged |  |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | keep_flagged |  |  |
| Kobe Steel | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Nippon Steel / Japan Casting & Forging | Japan | TSE:5401 | unknown | keep_flagged |  |  |
| Dongfang Electric (including China National Erzhong) | China | SSE (also HKEX:1072):600875 | unknown | keep_flagged |  |  |
| Shanghai Electric (Shanghai Heavy Machinery Forging) | China | SSE:601727 | unknown | keep_flagged |  |  |
| China First Heavy Industries | China | SSE:601106 | unknown | keep_flagged |  |  |
| Taiyuan Heavy Industry | China | SSE:600169 | unknown | keep_flagged |  |  |
| VSG Energie- und Schmiedetechnik (Swiss Steel Group) | Germany | SIX:STLN | unknown | keep_flagged |  |  |
| BHEL | India | NSE:BHEL | unknown | keep_flagged |  |  |
| Saarschmiede (Saarstahl / SHS group) | Germany | private | unknown | not_checked |  |  |
| Scot Forge | US | private | unknown | not_checked |  |  |
| Ellwood Group | US | private | unknown | not_checked |  |  |
| Sheffield Forgemasters | UK | state_owned | unknown | not_checked |  |  |

### L3 Hafnium (`hafnium`)

- Content per parent: About 0.1-1.5 wt% in DS/EQ casting alloys. Estimate.
- Constraint: Global output is only 70-75 t/yr from four countries. China has effectively stopped export licences since Oct 2024. Overseas prices reached ~$13,115/kg in Apr 2026 (+140%). GE Vernova cites reliance on a single or small number of suppliers.
- Substitution: Moderate for IGT: Argus says IGT users have more room to substitute than aerospace.
- Qualified makers: Unknown; at most four to six refiners worldwide (ATI, Framatome, Westinghouse, Chepetsk, Chinese state producers)
- Concentration: Very high: four countries make nearly all supply (France, US, China, Russia); ex-China supply effectively limited to Framatome, ATI and Westinghouse.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | United States | NYSE:ATI | unknown | keep | Leader; the only confirmed Western public producer |  |
| Framatome | France | state_owned | unknown | not_checked | One of the few Western producers |  |
| Chepetsky Mechanical Plant (TVEL) | Russia | state_owned | unknown | not_checked | Russian producer; sanctions and access risk |  |
| Chinese hafnium producers (unidentified) | China | unknown | unknown | not_checked | Large domestic supply that is not reaching Western buyers |  |
| Westinghouse Electric Co. (Western Zirconium, Ogden UT) | US | private | unknown | not_checked |  |  |
| Chepetsky Mechanical Plant (Glazov, Russia) | Russia | state_owned | unknown | not_checked |  |  |
| Chinese zirconium/hafnium producers (e.g. CNNC Jinghuan Zirconium; others unidentified) | China | state_owned | unknown | not_checked |  |  |
| Nuclear Fuel Complex (Hyderabad) | India | state_owned | unknown | not_checked |  |  |
| Framatome (Jarrie, France) | France | subsidiary | unknown | drop |  |  |

### L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) (`large-forgings`)

- Content per parent: Large discs/spacers 7,500-24,000 lb each (patent). Aubert & Duval cites a 9,000 kg IN706 spacer.
- Constraint: Few forgemasters worldwide can make these, and the same houses serve aerospace and defense. Lead time for 7FA wheel replacements is 2-3 years. Heavy presses and remelt furnaces take years to add.
- Substitution: Very hard: Alloy 706 was adopted because 718 cannot be made in large enough ingots without segregation.
- Qualified makers: Large superalloy (Alloy 706/718) turbine wheel and spacer forgings come from about 4-6 houses: PCC Wyman-Gordon, ATI Ladish, Aubert & Duval, Saarschmiede, and possibly Japanese producers (unverified). Steel rotor and generator shafts come from about 5-7 (JSW, JCFC, Doosan, Kobe Steel, Saarschmiede, BOHLER/Buderus, China Erzhong/CFHI). Small US forgers (Komtek, SIFCO) make smaller IGT forgings, not large wheels. Concentration is very high, and 2-3-year lead times for 7FA wheels confirm it.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. (ATI Ladish / Forged Products) | US | NYSE:ATI | unknown | keep | Leader. Large, one line. |  |
| PCC Wyman-Gordon | US/UK | subsidiary | unknown | keep | Leader. Large, one line. |  |
| Aubert & Duval | France | private | unknown | not_checked | Leader in Europe |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | keep_flagged | Leader in large steel forgings |  |
| PTC Industries / Aerolloy | India | NSE:PTCIL | unknown | keep_flagged | Entrant |  |
| Howmet Aerospace (rolled rings) | US | NYSE:HWM | unknown | keep_flagged | Leader in rings. Large, one line. |  |
| Doosan Enerbility | Korea | KRX:034020 | unknown | keep_flagged |  |  |
| Kobe Steel | Japan | TYO:5406 | unknown | keep_flagged |  |  |
| Bohler Schmiedetechnik / Buderus Edelstahl | Austria/Germany | subsidiary | unknown | keep_flagged |  |  |
| Saarschmiede (Saarstahl group) | Germany | private | unknown | not_checked |  |  |
| China First Heavy Industries | China | SSE:601106 | unknown | keep_flagged |  |  |
| Larsen & Toubro (heavy forgings) | India | NSE:LT | unknown | keep_flagged |  |  |
| Mishra Dhatu Nigam (MIDHANI) | India | NSE:MIDHANI | unknown | keep_flagged |  |  |
| PTC Industries | India | NSE:PTCIL | unknown | keep_flagged |  |  |
| ATI Inc. |  | NYSE:ATI | unknown | not_checked |  |  |
| voestalpine BOHLER Edelstahl | Austria | subsidiary | unknown | not_checked |  |  |
| SIFCO Industries | US | NYSE American:SIF | unknown | drop | Niche micro-cap |  |
| Crawford United (Komtek Forge) | US | OTC:CRAWA | unknown | drop |  |  |

### L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings (`mcraly-bond-coats`)

- Content per parent: 0.1-0.3 mm bond coat per coated airfoil. Estimate.
- Constraint: Powder atomization capacity is adequate. The bottleneck is OEM-qualified coating lines and the Co and Y content. Medium constraint.
- Substitution: Moderate: several qualified powder makers. Coating processes are qualified per part.
- Qualified makers: Unknown
- Concentration: Powders fragmented; qualified coating capacity concentrated in OEM-approved shops (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | not_checked | Leader in thermal-spray materials |  |
| Linde Advanced Material Technologies (formerly Praxair Surface Technologies) | USA | NYSE:LIN | unknown | not_checked | Leader. Inside Linde it is a small business whose growth is driving the 'Other'  |  |
| Höganäs | Sweden | private | unknown | not_checked | Challenger |  |
| Sandvik Osprey | UK / Sweden | Nasdaq Stockholm:SAND | unknown | keep_flagged | Niche |  |
| Chromalloy | USA | private | unknown | not_checked | Leading independent coater and repairer (~$1bn business across aviation, IGT and |  |
| Howmet Aerospace | USA | NYSE:HWM | unknown | keep_flagged | Captive. Holds over 50% of gas turbine castings (per parallel research notes). |  |
| Castolin Eutectic | Germany/UK | private | unknown | not_checked | Niche approved coating shop |  |
| IHI Ionbond | Switzerland/Japan | TSE:7013 | unknown | not_checked | Niche equipment and service provider |  |
| Fujimi Incorporated | Japan | TSE:5384 | unknown | keep_flagged | Niche (Japanese small/mid-cap) |  |
| TAT Technologies (Turbochrome subsidiary) | Israel | NASDAQ/TASE:TATT | unknown | keep_flagged |  |  |
| Oerlikon Metco |  | subsidiary | unknown | keep_flagged |  |  |
| Linde Advanced Material Technologies (ex Praxair Surface Technologies) |  | subsidiary | unknown | keep_flagged |  |  |
| Bodycote | UK | LSE:BOY | unknown | keep_flagged |  |  |
| Hoganas |  | private | unknown | not_checked |  |  |
| Curtiss-Wright Surface Technologies (Sermatech) |  | subsidiary | unknown | keep_flagged |  |  |
| Sulzer | Switzerland | SIX:SUN | unknown | not_checked |  |  |
| Castolin Eutectic / APS Materials |  | private | unknown | not_checked |  |  |

### L3 Rhenium (metal pellets, ammonium perrhenate) (`rhenium`)

- Content per parent: About 3 wt% in 2nd-generation SX alloys (CMSX-4, Rene N5, PWA1484) and ~6% in 3rd generation. Many IGT DS/EQ alloys are Re-free. Typical composition, estimate.
- Constraint: Pure by-product, so supply cannot respond to price. Molymet (~40 t/yr nameplate) dominates primary output. Prices rose ~90% in 2025. Recycling of blade scrap is the main swing source.
- Substitution: Hard in SX alloys. Re-lean alloys exist but need requalification.
- Qualified makers: Unknown
- Concentration: World primary output about 81 t/yr in 2025; Chile (about 30 t, mostly Molymet), China (about 20 t) and Poland (about 10 t) are near three quarters (USGS snippet, hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Molymet (Molibdenos y Metales) | Chile | Santiago:MOLYMET | unknown | keep | Leader, the largest primary producer (~40 t/yr nameplate) | mou Maritime House (private, Canada) |
| Centerra Gold (Langeloth Metallurgical Facility) | Canada (facility in Pennsylvania, US) | TSX / NYSE:CG / CGAU | unknown | keep_flagged | Niche. Likely the only US-based primary rhenium roaster (estimate). Rhenium is a |  |
| Maritime House | Canada | private | unknown | keep_flagged | Niche | mou Molymet |
| Freeport-McMoRan | US | NYSE:FCX | unknown | not_checked |  |  |
| KGHM Polska Miedz | Poland | WSE:KGH | unknown | not_checked |  |  |
| Jinduicheng Molybdenum Group | China | SSE:601958 | unknown | not_checked |  |  |
| Zhezkazgan Sirekmet Republican Copper Company (Kazakhstan) | Kazakhstan | unknown | unknown | not_checked |  |  |
| Rhenium Alloys Inc. | US (Ohio) | private | unknown | not_checked |  |  |
| Heraeus (private) | Germany | private | unknown | not_checked |  |  |
| Maritime House (private) | Canada | private | unknown | not_checked |  |  |

### L3 Seamless rolled rings (superalloy, titanium, steel) (`seamless-rolled-rings`)

- Content per parent: Multiple rings per unit. Estimate.
- Constraint: Large superalloy rings need ring mills and heat-treat capacity shared with jet engines. Chinese ring forgers report gas turbine LTAs driving backlog growth.
- Substitution: Moderate: more makers than for wheel forgings, but OEM qualification is still needed.
- Qualified makers: Unknown
- Concentration: Not quantified. Documented Western makers are few: Howmet, PCC and ATI. China's Hangyu is the main fast-growing listed alternative.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | United States | NYSE:HWM | unknown | keep | Leader (big name); Gas Turbines revenue $349M in Q3 2026 |  |
| Guizhou Hangyu Technology Development Co., Ltd. | China | Shanghai STAR Market:688239 | unknown | keep_flagged | Challenger; new LTAs mainly from gas turbines; backlog RMB8.876bn at 1H 2026 (+4 | supply_agreement Unnamed gas turbine customers 1H 2026 unknown |
| Precision Castparts Corp. (incl. Carlton Forge Works) | United States | subsidiary | unknown | not_checked | Leader (big name) |  |
| PCC (Wyman-Gordon / Carlton Forge Works) |  | subsidiary | unknown | not_checked |  |  |
| ATI Inc. (Forged Products incl. former Ladish) | US | NYSE:ATI | unknown | not_checked |  |  |
| Taewoong Co., Ltd. | KR | KOSDAQ:044490 | unknown | keep_flagged |  |  |
| Wuxi Paike New Materials Technology Co. | CN | SSE:605123 | unknown | keep_flagged |  |  |
| Balu Forge Industries Ltd | IN | public | unknown | keep_flagged |  |  |
| Frisa Forjados | MX | private | unknown | not_checked |  |  |
| Rotek Inc. | US | private | unknown | not_checked |  |  |
| Aubert & Duval | FR | subsidiary | unknown | not_checked |  |  |
| Otto Fuchs / Weber Metals | DE | private | unknown | not_checked |  |  |
| Paike New Materials (Jiangsu Paike / Pacific forging) | China | SSE:605123 | unknown | not_checked |  |  |

### L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) (`superalloy-master-alloy`)

- Content per parent: Casting master alloy: several kg per kg of finished blade (gates, risers, scrap). Revert is recycled. Estimate.
- Constraint: Few qualified melters. New VIM/VAR capacity arrives late 2027-2030 (Argus). A market report claims fewer than a dozen qualified VAR facilities and >52-week lead times for popular grades (low-confidence). Inputs include Re, Hf, Co and Ta with concentrated supply.
- Substitution: Hard: alloy chemistry is qualified per part. Melters cannot switch customers between grades quickly.
- Qualified makers: Not established. A market report claims fewer than a dozen qualified VAR facilities worldwide (low confidence). About 8-12 Western groups plausibly qualified (hypothesis).
- Concentration: Western cast-and-wrought melting sits with roughly a dozen groups, ATI and PCC/Special Metals at the top (hypothesis). China is a separate, fast-growing cluster led by Gaona (18.19% share in 2025 per a Qianzhan snippet). Only Doncasters and Howmet-type integrated casters self-supply.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | US | NYSE:ATI | unknown | keep | Leader. Large, one line. |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep | Niche merchant cast-grade melter |  |
| PCC (Special Metals / Cannon-Muskegon) | US | subsidiary | unknown | keep_flagged | Leader. Large, one line. |  |
| PTC Industries / Aerolloy Technologies | India | NSE:PTCIL | unknown | keep_flagged | Niche Indian entrant |  |
| Carpenter Technology Corporation | United States | NYSE:CRS | unknown | keep | One of roughly [withheld] Western premium nickel and cobalt alloy melters servin |  |
| Haynes International (owned by Acerinox) | US/Spain | subsidiary | unknown | keep_flagged | Strong in combustor sheet alloys |  |
| VDM Metals (Acerinox) | Germany | subsidiary | unknown | not_checked |  |  |
| Universal Stainless & Alloy Products (now Aperam) | US/Luxembourg | subsidiary | unknown | not_checked | Small VIM shop; acquisition status unverified |  |
| PCC Special Metals / Cannon-Muskegon (Precision Castparts) | US | subsidiary | unknown | not_checked | Likely largest merchant supplier of SX master alloy (hypothesis) |  |
| Aubert & Duval | France | subsidiary | unknown | not_checked |  |  |
| Acciai Speciali Cogne (SMP) | Italy | private | unknown | not_checked |  |  |
| voestalpine BOHLER Edelstahl | Austria | subsidiary | unknown | not_checked |  |  |
| Daido Steel | Japan | TYO:5471 | unknown | not_checked |  |  |
| Proterial, Ltd. | Japan | private | unknown | not_checked |  |  |
| Nippon Yakin Kogyo | Japan | TYO:5480 | unknown | keep_flagged |  |  |
| Mishra Dhatu Nigam (MIDHANI) | India | state_owned | unknown | not_checked |  |  |
| Gaona Aero Material (CISRI-Gaona) | China | SZSE:300034 | unknown | not_checked | Largest Chinese superalloy producer, 18.19% share in 2025 (Qianzhan via search) |  |
| Fushun Special Steel | China | SSE:600399 | unknown | keep_flagged | Second in China by share (6.94%) |  |
| Jiangsu Tunan Superalloy (Tunan) | China | SZSE:300855 | unknown | not_checked | Top four in China |  |
| Western Superconducting Technologies | China | SSE STAR:688122 | unknown | not_checked |  |  |
| Shenzhen Wanze Group | China | SZSE:000534 | unknown | keep_flagged |  |  |

### L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings (`sx-ds-eq-castings`)

- Content per parent: One casting per airfoil or vane segment. Pour weight is several times finished weight. Yields on large SX IGT blades are low (estimate).
- Constraint: Very few qualified foundries; Howmet holds >50% of IGT blades. New furnace capacity takes 2+ years. OEM part qualification takes 1-3 years. Aerospace competes for the same foundries. GE Aerospace is buying CPP ($11.75bn) to secure airfoils. SpaceX and Boom are building captive foundries.
- Substitution: Very hard: process and alloy are qualified per part number. Chinese and Indian foundries (Yingliu, PTC/Aerolloy) are the main new sources.
- Qualified makers: About 5 Western merchant foundries qualified for large IGT SX/DS blades (Howmet, PCC, DPC, CPP, Chromalloy), 1 Chinese (Yingliu, map record), 1-2 Indian (Azad, PTC/Aerolloy), plus OEM in-house. Counts are unverified.
- Concentration: Very high. Howmet (more than 50% of industrial blades per map record), PCC, DPC/Doncasters, CPP and Chromalloy supply most Western airfoil castings. OEMs are integrating (MHI captive, GE buying CPP). Chinese and Indian entrants are small.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Leader, >50% of IGT blades |  |
| PCC Airfoils | US | NYSE:BRK-B | unknown | not_checked | Leader, No. 2 (estimate) |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep | Challenger, No. 3 merchant (estimate). Mid-cap ~[withheld]. | customer_investment Unnamed IGT OEM 2026-09-01 [withheld] of a >[withheld] project |
| Consolidated Precision Products (CPP) | US | private | unknown | keep_flagged | Major casting house | customer_investment GE Aerospace 2026-09-08 [withheld] |
| Anhui Yingliu Electromechanical | China | SSE:603308 | unknown | not_checked | Challenger; sole China source for Siemens Energy F/H blades |  |
| PTC Industries / Aerolloy Technologies | India | NSE:PTCIL | unknown | keep_flagged | Niche Indian entrant and challenger. IGT qualification status not confirmed. |  |
| Rangeview (private) | US | private | unknown | not_checked | Entrant |  |
| SpaceX (Bastrop TX foundry) | US | private | unknown | not_checked | Entrant (~4 years from product per Jefferies) |  |
| Chromalloy |  | private | unknown | not_checked | Mid-size caster/repairer |  |
| Azad Engineering | India | NSE:AZAD | unknown | keep_flagged | Qualified Indian supplier; casting role unconfirmed |  |
| Gangyan Gaona (Beijing Gaona Materials) | China | SZSE (Shenzhen):300034 | unknown | not_checked | Chinese candidate; IGT blade supply unverified |  |
| Anhui Tunan Technology | China | SZSE (Shenzhen):300855 | unknown | not_checked | Chinese candidate; IGT blade supply unverified |  |
| Wanze Co (Wanze Holdings) | China | SZSE (Shenzhen):000534 | unknown | not_checked | Unverified |  |
| Mitsubishi Heavy Industries (in-house) | Japan | TSE (Tokyo):7011 | unknown | not_checked | Captive |  |
| Pursuit Aerospace |  | private | unknown | not_checked |  |  |
| SpaceX (Bastrop TX) and Boom Supersonic captive foundries |  | private | unknown | not_checked |  |  |
| Shenzhen Wanze Group | China | SZSE:000534 | unknown | not_checked |  |  |
| HD Hyundai Marine Engine | South Korea | KRX:071970 | unknown | drop | Entrant, development stage |  |

### L3 Tantalum metal (superalloy grade) (`tantalum`)

- Content per parent: About 6-9 wt% Ta in 2nd/3rd-generation SX alloys (CMSX-4 ~6.5%, PWA 1484 ~8.7%, Rene N5 ~6.5%) and ~1-4% in many DS/EQ IGT alloys. Typical compositions, estimate.
- Constraint: Mine supply is concentrated in central Africa (DRC and Rwanda, under conflict-mineral rules), with by-product output in Brazil and Australia. PCC (Berkshire 10-K) says tantalum is among metals 'found in only a few parts of the world'. RTX says it is 'largely dependent upon foreign sources' for tantalum. No 2026 tantalum shortage specific to superalloys was quantified this run.
- Substitution: None inside a qualified SX alloy. Some IGT DS/EQ alloys use less Ta.
- Qualified makers: unknown
- Concentration: Few refiners (GAM, Taniobis/JX, Ningxia Orient, plus AMG/Taboca upstream) supply tantalum metal; mine supply concentrated in DRC.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Global Advanced Metals (GAM) |  | private | unknown | not_checked | One of the largest Western tantalum processors |  |
| Taniobis GmbH (JX Advanced Metals) | Germany/Japan | TSE:5016 | unknown | keep_flagged |  |  |
| Ningxia Orient Tantalum Industry (CNMC Ningxia Orient) | China | SZSE:000962 | unknown | keep_flagged |  |  |
| AMG Critical Materials |  | Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Materion Corp |  | NYSE:MTRN | unknown | keep_flagged |  |  |
| Mineracao Taboca (Minsur) |  | private | unknown | not_checked |  |  |
| Ulba Metallurgical Plant (Kazatomprom) |  | state_owned | unknown | not_checked |  |  |

### L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings (`tbc-specialty-coatings`)

- Constraint: Coating capacity and powders not checked here
- Substitution: Zirconia stabilized with magnesium or calcium instead of yttria, plus yttrium recycling (Under test by aerospace suppliers (Kitco/Reuters, 2026-09-21). Not qualified; durability at turbine temperatures is unproven and each part needs requalification. Low near-term feasibility.); Gadolinium zirconate or other rare-earth zirconate topcoats (Used for higher temperatures, but gadolinium is also a Chinese-controlled rare earth, so it is no escape.); Uncoated or ceramic matrix composite (CMC) parts (CMCs need EBCs, which usually contain yttrium or ytterbium silicates; no relief.)
- Qualified makers: unknown
- Concentration: Not quantified; qualified hot-section coating capacity sits with OEMs and a few independents (Howmet in-house, Chromalloy, Linde, Oerlikon, Sulzer).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace | US | NYSE:HWM | unknown | keep | Vertically integrated airfoil maker with captive coatings |  |
| Chromalloy |  | private | unknown | not_checked | Largest independent coater and repairer; goal to double the business in 3-5 year |  |
| Linde Advanced Material Technologies (Praxair Surface Technologies) |  | subsidiary | unknown | keep_flagged | One of the two largest merchant powder-plus-coating suppliers |  |
| Oerlikon (Metco) | Switzerland | SIX:OERL | unknown | keep_flagged |  |  |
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
- Qualified makers: Not determined.
- Concentration: China holds most mining and APT and powder refining. Outside China the named makers are GTP/Plansee, Sandvik's WBH, A.L.M.T., Elmet (powder), Almonty and Masan (concentrate).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Almonty Industries Inc. | Canada (HQ Toronto; operations South Korea and Portugal) | NASDAQ:ALM | unknown | keep | One of very few ex-China tungsten concentrate sources at scale. It is two proces | supply_agreement Global Tungsten & Powders Corp. / Plansee Holding AG 2020-12-04 |
| Elmet Group Co. | USA (Lewiston ME) | unknown (SEC filer; listing not confirmed):ELMT | unknown | keep_flagged |  | proposed JV, equity investment, concentrate supply, prepayment facility Blue Moon Metals; Department of War |
| Blue Moon Metals Inc. | Canada / USA | unknown (Toronto-based SEC filer):BMM | unknown | keep_flagged |  |  |
| Guardian Metal Resources plc | UK / USA | NYSE American (also LSE: GMET):GMTL | unknown | keep_flagged |  |  |
| Xiamen Tungsten Co., Ltd. | China | SSE:600549 | unknown | keep_flagged |  |  |
| China Tungsten and Hightech Materials Co. | China | SZSE:000657 | unknown | keep_flagged |  |  |
| Zhangyuan Tungsten Co. | China | SZSE:002378 | unknown | keep_flagged |  |  |
| Jiangxi Tungsten Holding Group | China | state_owned | unknown | not_checked |  |  |
| A.L.M.T. Corp. | Japan | subsidiary | unknown | keep_flagged |  |  |
| Global Tungsten & Powders | USA (Towanda PA) | subsidiary | unknown | keep_flagged |  |  |
| Wolfram Bergbau und Huetten | Austria | subsidiary | unknown | keep_flagged |  |  |
| Masan High-Tech Materials | Vietnam | HOSE (Vietnam):MSR | unknown | keep_flagged |  |  |
| Kennametal Inc. | USA | NYSE:KMT | unknown | drop |  |  |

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
| Tosoh Corp | Japan | TYO:4042 | unknown | not_checked |  |  |
| Energy Fuels Inc. |  | NYSE American / TSX:UUUU | unknown | drop |  |  |
| IperionX Ltd |  | NASDAQ / ASX:IPX | unknown | drop |  |  |
| IMC Rare Earths Ltd |  | ASX / SEC filer (6-K):IMC | unknown | drop |  |  |

### L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling (`airfoil-machining`)

- Content per parent: Hundreds of cooling holes per hot-section blade. Each blade passes several grinding and drilling ops. Estimate.
- Constraint: Machine builders are specialized (Swiss, German, Japanese). No 2026 lead-time data was found. Moderate constraint, with labor and programming time as factors.
- Substitution: Moderate: machining centers with grinding heads replace some creep-feed grinders.
- Qualified makers: Unknown
- Concentration: Machine-tool supply for blade grinding and EDM is concentrated in a few Swiss, German and Japanese builders; blade machining itself is concentrated in Howmet, PCC and OEM in-house shops. Unverified.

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
| Howmet Aerospace | US | NYSE:HWM | unknown | keep_flagged |  |  |
| PCC Airfoils (Precision Castparts) | US | subsidiary | unknown | keep_flagged |  |  |
| Doncasters / DPC Holdings | UK/US | NYSE:DPC | unknown | keep |  |  |
| Azad Engineering | India | NSE:AZAD | unknown | keep_flagged |  |  |
| SIFCO Industries | US | NYSE American:SIF | unknown | keep_flagged |  |  |
| Jiangsu Yingliu Electromechanical (Anhui Yingliu) | China | SSE:603308 | unknown | keep_flagged |  |  |
| Hanwha Aerospace | South Korea | KRX:012450 | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries | Japan | TSE:7011 | unknown | keep_flagged |  |  |
| GE Vernova | US | NYSE:GEV | unknown | keep_flagged |  |  |
| Siemens Energy | Germany | XETRA:ENR | unknown | keep_flagged |  |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | keep_flagged |  |  |
| Leistritz Turbinentechnik | Germany | private | unknown | not_checked |  |  |
| Chromalloy | US | private | unknown | not_checked |  |  |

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

### L4 Ceramic additive printers and slurries (`core-3d-printers`)

- Substitution: Conventional injection-moulded ceramic cores from hard steel dies (Fully proven and the incumbent route; dies take months and are the bottleneck for large IGT cores); Integrated printed core-shell structures (GE patents) (Emerging; reduces tooling steps)
- Qualified makers: unknown
- Concentration: Appears highly concentrated in a few private specialist vendors (Lithoz foremost), unverified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lithoz GmbH | Austria | private | unknown | not_checked |  |  |
| Prodways Group | France | Euronext Paris:PWG | unknown | keep_flagged |  |  |
| Tethon 3D | US | private | unknown | not_checked |  |  |

### L4 Precision core injection dies and presses (`core-injection-tooling`)

- Constraint: Complex IGT core tooling has long lead times per map record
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
- Qualified makers: Unknown; at least Safran and Boom use Lithoz printers
- Concentration: High for printers (Lithoz dominant); fragmented, mostly captive for dies

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lithoz | Austria | private | unknown | keep | Leader | purchase_order Boom Supersonic 2026-11 |
| Tethon 3D | USA | private | unknown | not_checked | Niche |  |
| Prodways Group | France | Euronext Paris:PWG | unknown | keep_flagged | Niche (micro/small-cap) |  |
| 3DCeram Sinto | France/Japan | TSE:6339 | unknown | keep_flagged | Challenger |  |
| XJet | Israel | private | unknown | not_checked | Niche |  |
| MPI Incorporated | USA | private | unknown | not_checked | Niche (core injection equipment) |  |
| Lithoz GmbH | Austria | private | unknown | not_checked |  |  |
| Makino Milling Machine | Japan | TSE:6135 | unknown | keep_flagged |  |  |
| Sodick | Japan | TSE:6143 | unknown | keep_flagged |  |  |
| GF Machining Solutions (Georg Fischer) | Switzerland | subsidiary | unknown | keep_flagged |  |  |
| Howmet / PCC / Doncasters / Chromalloy captive tool rooms |  | unknown | unknown | not_checked |  |  |
| Gardner Aerospace; Mayo Engineering; Laxminarayan Technologies |  | private | unknown | not_checked |  |  |

### L4 EB-PVD thermal barrier coating systems (`eb-pvd-coaters`)

- Content per parent: An ALD XXL coater handles up to 200,000 blades/yr. A few coaters serve each major foundry or coater. Vendor figure.
- Constraint: Per the existing node, effectively two Western builders (ALD, Von Ardenne) with custom long-lead systems; Chromalloy commissioned a new line in 2025.
- Substitution: Hard for rotating blades. APS TBC is an alternative for vanes and combustors.
- Qualified makers: Two production-scale Western builders found: ALD Vacuum Technologies (AMG) and VON ARDENNE. The E.O. Paton institute in Ukraine is a historical designer of EB-PVD units, but its current commercial supply is unknown. Consarc (Inductotherm group) built at least one custom R&D unit. No named Chinese, Japanese, Korean or Indian builder of production coaters was found; their EB-PVD work appears as captive or institute use (AECC BIAM in China, ARCI/DMRL in India, TUBITAK MAM in Turkey).
- Concentration: Very high: effectively a duopoly (ALD, VON ARDENNE) for production coaters. ALD calls itself the global leader in EB technology for turbine blade coating (company claim). Coaters are run captively by coating houses and OEMs. Honeywell Greer SC added 2 EBPVD coaters in 2019 plus a third by mid-2020 for about $50M (https://www.honeywellaerospace.com/us/en/about-us/press-release/2019/06/honeywell-expands-capabilities-for-growing-coatings-business). Linde AMT (PG Technologies) sells EB-PVD TBC services (https://linde-amt.com/about-us/pg-technologies/services-and-capabilities). Research units exist at DLR (150 kW), UCSB (Consarc-built), ARCI Hyderabad, AECC BIAM and TUBITAK MAM. Substitute: Oerlikon Metco positions suspension plasma spray as a lower-capital alternative to EB-PVD for vanes and blades.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | unknown | keep_flagged | Leader. Self-described global leader in EB technology for turbine blade coating  |  |
| VON ARDENNE GmbH | Germany | private | unknown | not_checked | Challenger. It is the only other Western catalogue vendor of production EB-PVD T |  |
| E.O. Paton Electric Welding Institute - International Center for Electron Beam Technologies (ICEBT) | Ukraine | state_owned | unknown | not_checked | Niche/historical. An early developer of EB-PVD. Whether it sells production coat |  |
| Consarc Corporation | United States | private | unknown | not_checked | Niche (R&D units) |  |
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX Swiss Exchange:OERL | unknown | not_checked | Substitute technology supplier |  |
| Sciaky Inc. | United States | private | unknown | not_checked | Minor or uncertain |  |
| ULVAC, Inc. | Japan | Tokyo Stock Exchange:6728 | unknown | keep_flagged | Possible Japanese supplier; unverified |  |
| IHI Corporation (in-house) | Japan | Tokyo Stock Exchange:7013 | unknown | keep_flagged | User, possibly builder |  |
| State institutes in China (e.g. AVIC Beijing Aeronautical Manufacturing Technology Research Institute), Ukraine (E.O. Paton Institute) and Russia | China/Ukraine/Russia | state_owned | unknown | not_checked | Captive, not merchant |  |

### L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines (`forging-presses-ring-mills`)

- Content per parent: Each wheel or shaft forging needs press time on a large press. Few presses can make the largest frame-turbine wheels. Estimate.
- Constraint: Multi-year build and commissioning. Very few heavy presses worldwide. Expansions are underway (JSW manipulator and remelting at Muroran, PTC 4,500/5,100 t press, P&W $200M forging in Georgia).
- Substitution: Very hard for the largest parts.
- Qualified makers: Unknown; at least 5 Western and several Chinese press builders
- Concentration: Few builders (SMS group, Danieli, Schuler, Siempelkamp, Lasco, Chinese state builders) for presses above 30,000 t; evidence is mostly hypothesis class.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings (Ajax-CECO-Erie Press, Ajax Tocco) | USA | NASDAQ:PKOH | unknown | not_checked | Niche (North American mechanical press builder and service). Not a builder of th |  |
| SMS group | Germany | private | unknown | not_checked | Leader |  |
| Siempelkamp | Germany | private | unknown | not_checked | Leader in very large presses |  |
| Schuler (Andritz) | Germany/Austria | Vienna:ANDR | unknown | keep_flagged | Challenger |  |
| Lasco Umformtechnik | Germany | private | unknown | not_checked | Niche |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Niche builder (large-cap) |  |
| Danieli | Italy | Borsa Italiana:DAN | unknown | keep_flagged | Challenger |  |
| Dango & Dienenthal | Germany | private | unknown | not_checked | Leader niche in manipulators |  |
| Danieli & C. (Danieli Breda) |  | Borsa Italiana:DAN | unknown | keep_flagged |  |  |
| Kobe Steel |  | Tokyo:5406 | unknown | keep_flagged |  |  |
| China National Erzhong Group (China Erzhong) | China | state_owned | unknown | not_checked |  |  |
| CITIC Heavy Industries / China First Heavy Industries / Taiyuan Heavy Industry |  | unknown | unknown | not_checked |  |  |
| Wagner Banning (SMS group) |  | subsidiary | unknown | drop |  |  |

### L4 Heavy rare earth separation (yttrium oxide 99.9%+) (`heavy-rare-earth-separation-yttrium`)

- Constraint: China controls separation; April 2025 export licensing on yttrium; US shipments down sharply; non-China supply pre-commercial (USAR samples Oct 2026).
- Substitution: Gadolinium zirconate or ceria-stabilised TBCs (Poor near term: lower performance or full OEM requalification; gadolinia is also China-controlled heavy REE.); Recycling of YSZ overspray (e.g. Oerlikon Metco) (Marginal supplement only.)
- Qualified makers: unknown; likely zero ex-China qualified sources of turbine-grade yttria as of Dec 2026
- Concentration: China holds nearly all yttrium separation (hypothesis); ex-China only pilot or sample stage

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | keep_flagged |  |  |
| China Rare Earth Resources and Technology | China | SZSE:000831 | unknown | keep_flagged |  |  |
| Xiamen Tungsten (Jinlong Rare Earth) | China | SSE:600549 | unknown | keep_flagged |  |  |
| Shenghe Resources Holding | China | SSE:600392 | unknown | keep_flagged |  |  |
| Other Chinese separators (Ganzhou/Jiangxi/Sichuan/Guangdong smelter-separators; names unconfirmed) | China | unknown | unknown | not_checked |  |  |
| USA Rare Earth, Inc. | US | NASDAQ:USAR | unknown | keep | pre-commercial |  |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | keep_flagged |  |  |
| Neo Performance Materials (Silmet, Estonia) | Estonia/Canada | TSX:NEO | unknown | keep_flagged |  |  |
| Solvay / Syensqo (La Rochelle) | France | Euronext Brussels:SOLB | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Santoku / Nippon Yttrium / Treibacher | Japan/Austria | private | unknown | not_checked |  |  |
| ReElement Technologies | US | private | unknown | not_checked |  |  |
| Aclara Resources / Arafura / Ucore / Vulcan Elements / Saskatchewan Research Council |  | unknown | unknown | not_checked |  |  |
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC | unknown | drop |  |  |
| Realloys Inc. | US/Canada | NASDAQ:ALOY | unknown | drop |  |  |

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
| Wallwork, Paulo, EPSI, American Isostatic Presses, Pressure Technology, Hiperbaric |  | private | unknown | not_checked |  |  |
| Central Iron & Steel Research Institute / Gaona Aero Material | China | SZSE:300034 | unknown | keep_flagged |  |  |
| Amaero Inc. | US (Tennessee) | Nasdaq / ASX:AMRO / 3DA | unknown | drop |  |  |
| Nikkiso Co. | Japan | TSE:6376 | unknown | drop |  |  |

### L4 Hot-gas-path repair, refurbishment and rotor life extension shops (`hot-gas-path-repair`)

- Content per parent: Each repair cycle avoids a new set of airfoils. Repair intervals are ~24-32k hours. Estimate.
- Constraint: OEM-licensed repair capacity, certified welders and coating lines are short. Operators face compressed outage windows. Delays in new blade deliveries push operators toward repair.
- Substitution: It is itself the substitute for new parts. OEM-proprietary repairs limit independent shops on H-class.
- Qualified makers: Roughly 8-12 meaningful independents plus 4-5 OEM networks (hypothesis; not counted from sources)
- Concentration: OEM-controlled for newest H/J classes; independents (Chromalloy, Sulzer, Ethos, PSM, MD&A, Liburdi) compete on E/F-class and aeroderivatives. No share data found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chromalloy | USA | private | unknown | not_checked | Leading independent (~$1bn revenue across aviation, IGT and defense; targeting a |  |
| Sulzer | Switzerland | SIX:SUN | unknown | keep_flagged | Leading independent |  |
| PSM (Power Systems Mfg.) | USA/Korea | KRX:012450 | unknown | keep_flagged | Independent challenger |  |
| GE Vernova | USA | NYSE:GEV | unknown | keep_flagged | Leader (OEM) |  |
| EthosEnergy | USA/UK | private | unknown | not_checked | Independent challenger |  |
| MD&A (Mechanical Dynamics & Analysis) | USA | private | unknown | not_checked | Independent niche |  |
| Liburdi | Canada | private | unknown | not_checked | Independent niche |  |
| KEPCO KPS | Korea | KRX:051600 | unknown | keep_flagged | Korean domestic leader (mid-cap); possibly overlooked |  |
| Siemens Energy and Mitsubishi Heavy Industries service networks | Germany / Japan | XETRA / TSE:ENR / 7011 | unknown | keep_flagged | Leader (OEM) |  |
| HEICO Corp (EthosEnergy Accessories and Components) |  | NYSE:HEI | unknown | keep_flagged |  |  |
| Siemens Energy service network |  | XETRA:ENR | unknown | keep |  |  |
| Mitsubishi Heavy Industries (Mitsubishi Power) |  | TSE:7011 | unknown | keep |  |  |
| Baker Hughes (Gas Technology Services) |  | NASDAQ:BKR | unknown | keep |  |  |
| Caterpillar (Solar Turbines) |  | NYSE:CAT | unknown | keep |  |  |
| MTU Aero Engines (MTU Maintenance) |  | XETRA:MTX | unknown | keep_flagged |  |  |
| Doosan Enerbility |  | KRX:034020 | unknown | keep_flagged |  |  |
| Ebara (Elliott), IHI, Kawasaki Heavy |  | TSE:6361/7013/7012 | unknown | keep_flagged |  |  |

### L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection (`ndt-ct-inspection`)

- Content per parent: 100% inspection of rotating parts and castings. Estimate.
- Constraint: Low: equipment makers report soft industrial demand (Comet X-ray systems -4.4% in 2025). The constraint is certified inspectors, not equipment.
- Substitution: Easy to moderate.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Waygate Technologies (Baker Hughes) |  | subsidiary | unknown | keep |  |  |
| Comet Holding (Yxlon) |  | SIX:COTN | unknown | keep_flagged |  |  |
| Nikon Corporation (Nikon Metrology) |  | TSE:7731 | unknown | keep_flagged |  |  |
| Team Inc (TISI) |  | NYSE:TISI | unknown | keep_flagged |  |  |
| Mistras Group |  | NYSE:MG | unknown | keep |  |  |
| Illinois Tool Works (North Star Imaging, Magnaflux) |  | NYSE:ITW | unknown | keep_flagged |  |  |
| Varex Imaging |  | NASDAQ:VREX | unknown | keep_flagged |  |  |
| Crawford United (CAD Enterprises) |  | OTC/US:CRAWA | unknown | drop |  |  |

### L4 Spray-drying, sintering and plasma densification equipment for YSZ powder (`plasma-spray-powder-agglomeration`)

- Constraint: Not researched.
- Substitution: Buy finished spray-grade YSZ powder instead of building the line (Oerlikon Metco, Saint-Gobain, Linde AMT, Treibacher, H.C. Starck/Fujimi etc.) (Easy for a coater, but moves the dependence to the powder makers); Fused-and-crushed YSZ (arc fusing then milling) avoids spray-drying (Established but gives blocky powder and a denser, less strain-tolerant coating; used for some applications); Suspension or solution precursor plasma spray (SPS/SPPS) uses a liquid slurry and needs no agglomerated powder (Under development and in limited use for turbine parts; not yet a broad substitute); EB-PVD ingot route for blades (Different process using YSZ ingots, used for premium blades, not a drop-in replacement)
- Qualified makers: Unknown; no OEM qualification of the equipment itself, only of the powder.
- Concentration: Spray dryers and furnaces are fragmented and general-purpose; plasma spheroidization reactors are concentrated in Tekna plus in-house builds.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tekna Holding ASA | Norway/Canada | Oslo Bors:TEKNA | unknown | keep_flagged |  |  |
| Oerlikon (Metco) | Switzerland | SIX:OERL | unknown | keep_flagged |  |  |
| GEA Group | Germany | XETRA:G1A | unknown | keep_flagged |  |  |
| SPX Flow (Anhydro) | US/Denmark | private | unknown | not_checked |  |  |
| Hosokawa Micron Corp | Japan | TSE:6277 | unknown | keep_flagged |  |  |
| Okawara Mfg Co | Japan | TSE:6378 | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw:SWG | unknown | keep_flagged |  |  |
| Noritake Co | Japan | TSE:5331 | unknown | keep_flagged |  |  |
| Chugai Ro Co | Japan | TSE:1964 | unknown | keep_flagged |  |  |
| Nabertherm | Germany | private | unknown | not_checked |  |  |
| Carbolite Gero (Verder) | UK/Germany | private | unknown | not_checked |  |  |
| Buchi Labortechnik, Spraying Systems Co, Fujisaki Electric, Changzhou Chinese dryer makers |  | private | unknown | not_checked |  |  |
| Sandvik (Kanthal) | Sweden | Nasdaq Stockholm:SAND | unknown | drop |  |  |
| SCI Engineered Materials | US | NASDAQ:SCIA | unknown | drop |  |  |

### L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) (`thermal-spray-equipment`)

- Content per parent: Every hot-section and combustion part is coated, and recoated at each repair. Estimate.
- Constraint: Not shown to be scarce; the existing node says materials are the acute constraint.
- Substitution: Moderate: several equipment makers. Shop approvals are per OEM.
- Qualified makers: Unknown
- Concentration: Not quantified; likely concentrated among a few OEM-approved shops and Oerlikon/Linde for equipment (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) | Switzerland | SIX:OERL | unknown | not_checked | Leader |  |
| Linde Advanced Material Technologies (Praxair Surface Technologies) | USA | NYSE:LIN | unknown | keep_flagged | Leader |  |
| Castolin Eutectic | Germany/UK | private | unknown | not_checked | Niche approved shop |  |
| GTV Verschleissschutz | Germany | private | unknown | not_checked | Challenger |  |
| Progressive Surface | USA | private | unknown | not_checked | Challenger |  |
| Tocalo | Japan | TSE:3433 | unknown | keep_flagged | Leading Japanese thermal-spray service company (small/mid-cap) |  |
| Curtiss-Wright Surface Technologies | USA | NYSE:CW | unknown | keep_flagged | Niche |  |
| Metallisation Ltd | UK | private | unknown | not_checked | Niche |  |
| Northwest Mettech | Canada | private | unknown | not_checked | Niche |  |
| Oerlikon Metco (Oerlikon Surface Solutions) | Switzerland | SIX:OERL | unknown | keep_flagged |  |  |
| Bodycote | UK | LSE:BOY | unknown | keep_flagged |  |  |
| Howmet Aerospace |  | NYSE:HWM | unknown | keep_flagged |  |  |
| Chromalloy (Veritas Capital) |  | private | unknown | not_checked |  |  |
| Lincotek (private), GTV Verschleissschutz (private), Thermion, Flame Spray (private), Kennametal Stellite (NYSE:KMT, powders and coatings), Fujimi (TYO:5384, thermal spray powders), Fraunhofer-linked Saint-Gobain (EPA:SGO) coatings, Progressive Surface/Metco Ardenne (EB-PVD, private) |  | unknown | unknown | not_checked |  |  |
| Sulzer (Sulzer Surface Solutions/Sulzer Metco heritage) | Switzerland | SIX:SUN | unknown | drop |  |  |

### L4 Vacuum heat-treatment, solutioning and brazing furnaces (`vacuum-heat-treat-braze`)

- Content per parent: Every casting and coated part passes through several vacuum thermal cycles. Estimate.
- Constraint: Builders report record shipments and bookings for energy and aerospace. Large-format furnaces for IGT parts have longer lead times (not quantified).
- Substitution: Moderate: several qualified builders.
- Qualified makers: About 5-6 builders with turbine-class references (hypothesis)
- Concentration: Top suppliers for turbine-class vacuum HPGQ furnaces are Ipsen, SECO/WARWICK, ALD, TAV and Solar; concentration estimate is hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland (US subsidiaries SECO/WARWICK Corp. and Retech Systems) | Warsaw Stock Exchange:SWG | unknown | keep_flagged | Challenger to leader in vacuum heat treatment; repeat supplier to a global energ | purchase_order Unnamed partner producing gas turbine components ('global energy technology leader') 2026-08-26; purchase_order Unnamed Japanese high-tech manufa |
| Ipsen | Germany/USA | private | unknown | not_checked | Leader. Record US shipments. |  |
| ALD Vacuum Technologies (AMG Engineering) | Germany/Netherlands | Euronext Amsterdam:AMG | unknown | not_checked | Leader in turbine-blade coating and vacuum metallurgy furnaces |  |
| PVA TePla | Germany | XETRA:TPE | unknown | keep_flagged | Niche in this node |  |
| TAV Vacuum Furnaces | Italy | private | unknown | not_checked | Challenger |  |
| Solar Manufacturing | USA | private | unknown | not_checked | Challenger (US) |  |
| ECM Technologies | France | private | unknown | not_checked | Niche |  |
| Chugai Ro | Japan | TSE:1964 | unknown | keep_flagged | Niche (Japanese small-cap) |  |
| Vac Aero International | Canada | private | unknown | not_checked | Niche |  |
| Bodycote | UK | LSE:BOY | unknown | keep_flagged | Leading service provider (being acquired by Veritas Capital) |  |
| ALD Vacuum Technologies GmbH | Germany | subsidiary | unknown | keep_flagged |  |  |
| Ipsen International | Germany/US | private | unknown | not_checked | Largest vacuum heat-treat furnace builder |  |
| Solar Manufacturing (Solar Atmospheres group) | US | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | private | unknown | not_checked |  |  |
| IHI Machinery and Furnace Co. (IHI Corp) | Japan | subsidiary | unknown | keep_flagged |  |  |
| ULVAC, Inc. | Japan | Tokyo Stock Exchange:6728 | unknown | keep_flagged |  |  |
| Carbolite Gero (Verder Group) / Nabertherm | Germany | private | unknown | not_checked |  |  |

### L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces (`vacuum-melting-casting-furnaces`)

- Content per parent: Each foundry casting line needs several DS/SX furnaces. Throughput per furnace is a handful of molds per shift (estimate).
- Constraint: Very few qualified builders. Howmet says new capacity committed now arrives ~2 years later because of equipment lead times. Builder backlogs are elevated (AMG Engineering $370M).
- Substitution: Hard: process recipes are qualified to specific furnace designs.
- Qualified makers: At least 3 Western builders (ALD, Consarc, Retech); exact qualified count unknown.
- Concentration: Few qualified Western DS/SX builders: ALD (AMG), Consarc (Inductotherm), Retech (SECO/WARWICK), plus small Centorr; China relies on imports for some furnace types.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep | Leader | purchase_order Various (unnamed) turbine blade casting and coating customers 2025 $317M intake (2025) |
| Retech Systems (SECO/WARWICK) | US (parent Poland) | Warsaw Stock Exchange:SWG | unknown | keep | Challenger | purchase_order Unnamed customer serving the power generation turbine industry |
| Centorr Vacuum Industries | US | private | unknown | not_checked | Niche |  |
| ALD Vacuum Technologies GmbH | Germany (US site in Rolla/Hanau group) | Euronext Amsterdam:AMG | unknown | keep_flagged | Leading Western builder |  |
| PVA TePla AG |  | Xetra:TPE | unknown | keep_flagged | Unconfirmed |  |
| Shenyang Vacuum Technology Institute and other Chinese builders | China | unknown | unknown | not_checked |  |  |
| ULVAC Inc. | Japan | Tokyo:6728 | unknown | keep_flagged |  |  |
| Consarc Corporation | USA (Rancocas NJ) | subsidiary | unknown | drop | Major Western builder |  |

### L4 Zircon / zirconium oxychloride and zirconia powder (`zirconia-zircon-feedstock`)

- Constraint: Zircon widely supplied (Iluka, Kenmare, others); not found constrained.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Daiichi Kigenso Kagaku Kogyo (DKKK) | Japan | TYO:4082 | unknown | not_checked |  |  |

### L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths (`ceramic-crucibles-and-liquid-metal-bath`)

- Constraint: Not researched.
- Substitution: Radiation (Bridgman) cooling and gas cooling (GCC) instead of an LMC bath (Established and the production default; LMC is an upgrade for large IGT blades. SECO/WARWICK lists Bridgman and gas cooling options for its Jet Caster. Liquid metal spray cooling (LMSC) is a research alternative to full immersion.); Alternative crucible chemistries (alumina vs zirconia vs yttria vs calcia vs graphite-lined/cold copper crucibles via VAR/skull melting) (Switching grades is feasible but needs requalification; cold-crucible/skull melting avoids ceramics but is a different furnace.)
- Qualified makers: Unknown
- Concentration: Unknown; no source found

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Morgan Advanced Materials (Technical Ceramics / Thermal Ceramics) | UK | LSE:MGAM | unknown | keep_flagged |  |  |
| Vesuvius plc | UK | LSE:VSVS | unknown | keep_flagged |  |  |
| Nippon Crucible Co. | Japan | TSE:5355 | unknown | not_checked |  |  |
| Shinagawa Refractories | Japan | TSE:5351 | unknown | not_checked |  |  |
| TYK Corporation | Japan | TSE:5363 | unknown | not_checked |  |  |
| Saint-Gobain (ZirPro / Performance Ceramics) | France | Euronext Paris:SGO | unknown | not_checked |  |  |
| Kyocera | Japan | TSE:6971 | unknown | not_checked |  |  |
| Carborundum Universal (CUMI) | India | NSE:CARBORUNIV | unknown | not_checked |  |  |
| Puyang Refractories / Beijing Lier / Chosun Refractories | China/Korea | SZSE / SZSE / KRX:002225 / 002392 / 000480 | unknown | not_checked |  |  |
| CoorsTek |  | private | unknown | not_checked |  |  |
| Furnace builders for LMC systems (ALD/AMG, Retech/SECO-WARWICK, PVA TePla, Consarc, Centorr) |  | Euronext Amsterdam / WSE / Xetra:AMG / SWG / TPE | unknown | not_checked |  |  |

### L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting (`core-die-machining-equipment`)

- Constraint: Not researched in this pass; generic machine-tool lead times not verified.
- Substitution: Buy dies from outside toolmakers or ceramic-core vendors rather than machining in-house (High; common practice); Additive manufactured or hard-machined dies, high-speed hard milling in place of EDM (Medium; reduces EDM need for some geometries); Chinese and Taiwanese machine builders (Qinchuan, Jier, Yeong Chin, Fair Friend) at lower cost (Medium for lower-accuracy work; lower for micron-grade dies)
- Qualified makers: No formal qualification; roughly 8-10 credible die-grade builders worldwide (hypothesis).
- Concentration: Moderately concentrated at the high-precision end (Japanese and Swiss builders), fragmented in the general 5-axis market (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Makino Milling Machine | Japan | TSE:6135 | unknown | keep_flagged |  |  |
| Sodick | Japan | TSE:6143 | unknown | keep_flagged |  |  |
| DMG Mori | Japan/Germany | TSE:6141 | unknown | keep_flagged |  |  |
| GF Machining Solutions | Switzerland | subsidiary | unknown | keep_flagged |  |  |
| Mitsubishi Electric (EDM) | Japan | TSE:6503 | unknown | keep_flagged |  |  |
| Fanuc (Robocut wire EDM) | Japan | TSE:6954 | unknown | keep_flagged |  |  |
| Hurco Companies | US | Nasdaq:HURC | unknown | keep |  |  |
| Starrag Group | Switzerland | SIX:STGN | unknown | keep_flagged |  |  |
| Other candidates (Hermle, Okuma 6103, Yamazaki Mazak private, Qinchuan Machine Tool, Yeong Chin, Fair Friend, Hyundai WIA 011210.KS) |  | unknown | unknown | not_checked |  |  |
| Okamoto Machine Tool Works | Japan | TSE:6125 | unknown | drop |  |  |

### L5 High-purity fused silica grain and flour (`fused-silica-flour-feed`)

- Constraint: Multiple suppliers (3M, Chinese processors); a partial zircon substitute rather than a bottleneck (hypothesis)
- Substitution: Zircon, alumina, mullite or aluminosilicate grain/flour in backup layers (High for backup layers (already widely used); fused silica is itself a partial substitute for zircon in non-face layers); Cristobalite or quartz flours (Medium; different expansion behaviour, used in some systems)
- Qualified makers: unknown
- Concentration: Unknown; fragmented with low barriers (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Denka Co., Ltd. |  | TSE:4061 | unknown | keep_flagged |  |  |
| Tatsumori Ltd. |  | private | unknown | not_checked |  |  |
| Jiangsu Pacific Quartz Co. |  | SSE:603688 | unknown | keep_flagged |  |  |
| Hubei Feilihua Quartz Glass Co. |  | SZSE:300395 | unknown | keep_flagged |  |  |
| Lianyungang processors (e.g. Lianyungang Chemsize) |  | unknown | unknown | not_checked |  |  |
| Imerys |  | Euronext Paris:NK | unknown | keep_flagged |  |  |
| 3M (fused silica business divested) |  | NYSE:MMM | unknown | drop | Former leader, now exited; successor unknown |  |
| Admatechs Co., Ltd. |  | subsidiary | unknown | drop |  |  |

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

### L5 High-vacuum pumps and gate valves (`high-vacuum-pumps-valves`)

- Constraint: Several vendors; VAT Group reported record orders from semiconductor demand, which competes for supply (snippet only).
- Substitution: Different vendor of the same pump or valve type (ISO standard flanges) (High: standard interfaces, several vendors worldwide.); Oil diffusion pumps instead of turbo or cryo pumps for large melt chambers (High and already common in large furnaces; cheaper and tolerant of metal vapor.); Chinese, Taiwanese or Korean pump and valve makers (Medium to high for non-aerospace furnaces; qualification for aerospace furnaces is by the furnace OEM.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| VAT Group AG | Switzerland | SIX Swiss Exchange:VACN | unknown | keep_flagged | Dominant in semiconductor gate valves. Market cap not stated by a primary source |  |
| Edwards Vacuum |  | subsidiary | unknown | keep_flagged |  |  |
| Leybold GmbH |  | subsidiary | unknown | keep_flagged |  |  |
| Ulvac Inc | Japan | Tokyo:6728 | unknown | keep_flagged |  |  |
| Ebara Corporation | Japan | Tokyo:6361 | unknown | keep_flagged |  |  |
| Shimadzu Corporation | Japan | Tokyo:7701 | unknown | keep_flagged |  |  |
| Agilent Technologies (Varian vacuum) | US | NYSE:A | unknown | keep_flagged |  |  |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) | US | NYSE:IR | unknown | keep_flagged |  |  |
| MKS Inc | US | Nasdaq:MKSI | unknown | keep_flagged |  |  |
| Sumitomo Heavy Industries (CSA cryopumps) | Japan | Tokyo:6302 | unknown | keep_flagged |  |  |
| Busch Vacuum Solutions |  | private | unknown | not_checked |  |  |
| Kashiyama Industries |  | private | unknown | not_checked |  |  |
| Hanbell Precise Machinery | Taiwan | TWSE:8478 | unknown | keep_flagged |  |  |
| Atlas Copco AB (parent) |  | Nasdaq Stockholm:ATCO-A | unknown | keep_flagged |  |  |
| Pfeiffer Vacuum Technology |  | subsidiary | unknown | drop |  |  |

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

### L5 Calcining kilns, micronizing mills and classifiers for zircon flour (`zircon-calcining-milling-equipment`)

- Constraint: No sourced evidence of equipment lead times; makers not identified in this research
- Substitution: Buy already-ground flour from Iluka, Tronox or Chinese and Indian zircon processors instead of building mills (High; flour is traded, so capacity can be added by contract rather than new equipment); Use alternative mill types (ball vs jet vs bead; electric vs fuel-fired kilns) from any vendor (High; equipment is interchangeable within limits of contamination and size spec)
- Qualified makers: Unknown; no sourced list of makers qualified by zircon flour producers
- Concentration: Fragmented. Equipment is general powder-technology machinery from many vendors; no evidence of supplier concentration (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hosokawa Micron Corporation (incl. Hosokawa Alpine, Hosokawa Micron Powder Systems) | Japan | TSE:6277 | unknown | keep_flagged |  |  |
| Netzsch (Netzsch-Feinmahltechnik, Netzsch Group) | Germany | private | unknown | not_checked |  |  |
| Metso Corporation | Finland | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |
| FLSmidth & Co | Denmark | Nasdaq Copenhagen:FLS | unknown | keep_flagged |  |  |
| thyssenkrupp Polysius (thyssenkrupp Industrial Solutions) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Nisshin Engineering Inc | Japan | private | unknown | not_checked |  |  |
| Fives Group; Eirich; Union Process; Sturtevant; Jet Pulverizer; Fluid Energy; many Chinese mill makers (e.g. Qingdao, Liaoning, Jiangsu powder machinery firms) |  | private | unknown | not_checked |  |  |
| Kurimoto Ltd | Japan | TSE:5602 | unknown | drop |  |  |
| Tantech Holdings Ltd | China | Nasdaq:TANH | unknown | drop |  |  |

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

### L6 High-temperature halogen purification and CVD SiC coating for graphite (`cvd-sic-coating-and-purification`)

- Constraint: Not researched.
- Substitution: Tantalum carbide (TaC) coating on graphite (Used for SiC crystal growth and some MOCVD at higher temperatures; costlier and also made by the same graphite houses (Toyo Tanso, Tokai Carbon).); Pyrolytic carbon or glassy-carbon coating, or pBN coating (Feasible for lower-demand uses; weaker erosion resistance.); Bulk CVD SiC or sintered SiC parts, or molybdenum/tungsten metal hot zones (Metal hot zones are standard for some vacuum furnaces; solid SiC parts are costly and hard to machine for large shapes.)
- Qualified makers: unknown
- Concentration: Reported by a market report snippet: top five CVD SiC makers hold about 90% (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Morgan Advanced Materials plc | United Kingdom | LSE:MGAM | unknown | not_checked |  |  |
| Ferrotec Holdings Corp. | Japan | TSE:6890 | unknown | not_checked |  |  |
| SKC Solmics (SKC Co. subsidiary) | South Korea | subsidiary | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | United States | Nasdaq:ENTG | unknown | not_checked |  |  |
| CoorsTek |  | private | unknown | not_checked |  |  |
| Schunk Xycarb Technology | Netherlands/Germany | private | unknown | not_checked |  |  |
| Bay Carbon |  | private | unknown | not_checked |  |  |
| Momentive Technologies |  | private | unknown | not_checked |  |  |
| Shenzhen ZhiCheng Semiconductor | China | unknown | unknown | not_checked |  |  |
| Semicera | China | unknown | unknown | not_checked |  |  |
| CVD Equipment Corp (CVV) | United States | Nasdaq:CVV | unknown | keep_flagged |  |  |

### L6 Furnace process control software, thermal control and precision weighing/load cells (`furnace-control-software-weighing`)

- Constraint: Chinese sources cited by the context file name control software and precision weighing as the gap; my Chinese search found no direct furnace-level confirmation.
- Substitution: Off-the-shelf PLC/SCADA and temperature controllers (Siemens, Eurotherm-type) integrated by the builder (High for hardware; the recipe-specific control tuning and thermal model is the proprietary part and is hard to substitute without years of casting data.); Chinese in-house developed continuous temperature measurement and interface control (CAS Institute of Metal Research) (Medium; research-level, reported by IMR award notice.)
- Concentration: Control stack is builder in-house at SECO/WARWICK (Retech) and ALD; component layer (load cells, PLCs) is fragmented. Low-priority node: no evidence of a stand-alone bottleneck.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vishay Precision Group, Inc. | US | NYSE:VPG | unknown | not_checked | Component maker (generic weighing); furnace link unconfirmed |  |
| SECO/WARWICK S.A. (Retech Systems) | Poland | WSE:SWG | unknown | not_checked | Builder with in-house controls |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | Euronext Amsterdam:AMG | unknown | not_checked | Builder; control stack in-house is unconfirmed |  |

### L6 Graphite heaters, insulation and ceramic crucibles (`graphite-heaters-insulation`)

- Constraint: Not researched.
- Substitution: Molybdenum or tungsten metal heaters and shields (all-metal hot zones) (Established for some furnaces but costly and limited at the highest temperatures and in carbon-sensitive melts; partial); Carbon-carbon composite instead of monolithic graphite for baffles and fixtures (Feasible; same maker pool (SGL, Mersen, Schunk)); Chinese-made graphite and refractories (Available and cheaper but caster qualification and export-control risk limit use in aero/IGT castings)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | not_checked |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | not_checked |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | not_checked |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | not_checked |  |  |
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | not_checked |  |  |
| Fangda Carbon New Material Co., Ltd. | China | SSE:600516 | unknown | not_checked |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | not_checked |  |  |
| Morgan Advanced Materials | UK | LSE:MGAM | unknown | not_checked |  |  |
| Schunk Carbon Technology / Schunk Xycarb | Germany | private | unknown | not_checked |  |  |
| Vesuvius plc | UK | LSE:VSVS | unknown | not_checked |  |  |
| Nippon Crucible Co. | Japan | TSE:5355 | unknown | not_checked |  |  |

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

### L6 Molybdenum and tungsten powder, sintering and rolling capacity (`mo-w-powder-sintering-capacity`)

- Constraint: Tungsten supply is China-concentrated (background knowledge); not verified.
- Substitution: Isostatic graphite heaters and felt (Already widely used in Bridgman furnaces; Mo/W preferred where carbon contamination must be avoided. Hypothesis.); Tantalum or niobium shields (Costlier and also scarce; limited)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. |  | NASDAQ (unconfirmed):ELMT | unknown | keep |  |  |
| Plansee Group / Global Tungsten & Powders (Towanda, PA) |  | private | unknown | not_checked |  |  |
| A.L.M.T. Corp. |  | subsidiary | unknown | keep_flagged |  |  |
| Xiamen Tungsten | China | SSE:600549 | unknown | keep_flagged |  |  |
| Chongyi Zhangyuan Tungsten (China Tungsten High-Tech) | China | SZSE:002378 | unknown | keep_flagged |  |  |
| Jinduicheng Molybdenum | China | SSE:601958 | unknown | keep_flagged |  |  |
| Nippon Tungsten |  | unknown | unknown | not_checked |  |  |
| H.C. Starck Solutions |  | HOSE:MSR | unknown | drop |  | supply agreement plus equity investment Elmet Group 2026-10 |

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

### L6 Large water-cooled stainless vacuum chambers and pumping (`water-cooled-vacuum-chambers`)

- Constraint: Custom fabrication; no lead-time data found.
- Substitution: Buy a complete furnace from a Western, Japanese or Chinese builder instead of a stand-alone chamber (Standard route; builders are many); Air-melt plus argon-shrouded or inert-gas casting for lower-grade alloys (Not feasible for modern single-crystal and DS blades needing vacuum)
- Qualified makers: Unknown
- Concentration: Unknown; furnace builders vertically integrate chambers

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | keep_flagged |  |  |
| Retech Systems / SECO/WARWICK |  | Warsaw (WSE):SWG | unknown | keep_flagged |  |  |
| Consarc (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| PVA TePla |  | Xetra:TPE | unknown | keep_flagged |  |  |
| ULVAC Inc. |  | TSE:6728 | unknown | keep_flagged |  |  |
| Danieli (Italy) |  | Borsa Italiana:DAN | unknown | keep_flagged |  |  |
| Edwards Vacuum / Leybold (Atlas Copco) |  | subsidiary | unknown | keep_flagged |  |  |
| Chinese furnace builders (Shenyang and Xi'an vacuum metallurgy furnace makers) |  | unknown | unknown | not_checked |  |  |

### L7 Delayed coking and rotary calcining equipment for premium coke (`delayed-coker-calciner-equipment`)

- Constraint: Not researched; premium cokers are dedicated, long-build assets. Makers not identified.
- Substitution: Buy calcined premium coke from existing producers or Chinese coke instead of building a coker (Feasible; the usual route for graphite makers.); Synthetic/pitch-based coke from coal tar via coal-tar coking batteries instead of petroleum delayed coking (Exists for pitch coke; needs different equipment.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fluor Corporation |  | NYSE:FLR | unknown | keep_flagged |  |  |
| Bechtel (ThruPlus delayed coking) |  | private | unknown | not_checked |  |  |
| Lummus Technology |  | private | unknown | not_checked |  |  |
| Sulzer Ltd |  | SIX:SUN | unknown | keep_flagged |  |  |
| DeltaValve |  | unknown | unknown | not_checked |  |  |
| Wilmer Industries (Sweden) |  | private | unknown | not_checked |  |  |
| Engineers India Ltd (with Indian Oil R&D) |  | NSE:ENGINERSIN | unknown | keep_flagged |  |  |
| Sinopec Engineering (Group) |  | subsidiary | unknown | keep_flagged |  |  |
| Larsen & Toubro |  | NSE:LT | unknown | keep_flagged |  |  |
| FLSmidth & Co |  | Nasdaq Copenhagen:FLS | unknown | keep_flagged |  |  |
| Metso |  | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |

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

### L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature (`high-temp-thermocouples-pyrometers`)

- Constraint: SEC full-text search for pyrometers/thermocouples returned zero filer hits; makers not evidenced.
- Substitution: Pt-Rh B/S-type thermocouples instead of W-Re (air use or shorter vacuum life); optical or two-colour pyrometers instead of contact probes; Mo/Ir-Rh or other refractory thermocouples (Partial: choice depends on atmosphere and temperature; pyrometers need clear line-of-sight and emissivity compensation.)
- Qualified makers: Unknown
- Concentration: Fragmented, low-volume niche; no evidence of concentration or shortage.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AMETEK (Land Instruments International, UK) | US/UK | NYSE:AME | unknown | keep |  |  |
| Fortive (Fluke Process Instruments) | US/Germany | NYSE:FTV | unknown | keep_flagged |  |  |
| Concept Alloys | US | private | unknown | not_checked |  |  |
| OMEGA Engineering (Dwyer Omega) | US | private | unknown | not_checked |  |  |
| Rhenium Alloys, Inc. | US | private | unknown | not_checked |  |  |
| Conax Technologies | US | private | unknown | not_checked |  |  |
| Vulcan Electric | US | private | unknown | not_checked |  |  |
| Tempsens Instruments (India) | India | unknown | unknown | not_checked |  |  |
| Rheniumet (Hunan, China) | China | unknown | unknown | not_checked |  |  |
| Heraeus (Electro-Nite / Heraeus Nexensos) | Germany | private | unknown | not_checked |  |  |
| Chino Corp / Yokogawa / Okazaki / Hioki (Japan) | Japan | unknown | unknown | not_checked |  |  |

### L7 Large high-pressure vessel forgings and wire-winding for CIP frames (`large-pressure-vessel-forgings`)

- Constraint: Not researched; plausible few forgemasters able to supply 2.4 m x 4.5 m vessels
- Substitution: Monolithic forged vessels without wire winding (heavier, thick-walled) (Feasible but needs bigger ingots and forging presses; Quintus states wire winding saves up to about 50% weight); Smaller or multiple CIPs, or die-moulded/vibration-moulded graphite instead of isostatic (Partial: limits block size or quality); Cast or welded plate vessels (Poor for fatigue at this pressure)
- Qualified makers: unknown
- Concentration: Probably very concentrated: a few heavy forgemasters globally and a single main CIP/HIP vessel designer (Quintus); unconfirmed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quintus Technologies (in-house wire winding; vessel forgings bought in) | Sweden | private | unknown | not_checked |  |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | keep_flagged |  |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Doosan Enerbility | South Korea | KRX:034020 | unknown | keep_flagged |  |  |
| China First Heavy Industries | China | SSE:601106 | unknown | keep_flagged |  |  |
| China National Erzhong Group | China | state_owned | unknown | not_checked |  |  |
| Japan Casting & Forging (Nippon Steel group) | Japan | subsidiary | unknown | keep_flagged |  |  |
| Sheffield Forgemasters | UK | state_owned | unknown | not_checked |  |  |
| Larsen & Toubro (heavy forgings) | India | NSE:LT | unknown | keep_flagged |  |  |
| Bharat Forge | India | NSE/BSE:500493 | unknown | keep_flagged |  |  |
| Saarschmiede (Saarstahl/GMH) | Germany | private | unknown | not_checked |  |  |
| Ellwood Group / Scot Forge / Lehigh Heavy Forge | US | private | unknown | not_checked |  |  |

### L7 Strain-gage load cells for charge/melt weighing (`load-cells-strain-gauges`)

- Constraint: Multiple makers (VPG, Columbus McKinnon digital load cells per SEC filings); commodity-scale.
- Substitution: Hydraulic or pneumatic load cells; or inferring melt weight from power/level sensors and pour-rate models (Feasible; weighing is standard and substitutes are inferior for accuracy (hypothesis).)
- Qualified makers: Not determined
- Concentration: Fragmented, commodity-scale; many makers worldwide (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vishay Precision Group | US | NYSE:VPG | unknown | keep | One of the largest dedicated load cell makers |  |
| Columbus McKinnon (Straightpoint/Crosby digital load cells) | US | NASDAQ:CMCO | unknown | keep_flagged |  |  |
| Mettler-Toledo International | US/Switzerland | NYSE:MTD | unknown | keep_flagged |  |  |
| Illinois Tool Works (Avery Weigh-Tronix) | US | NYSE:ITW | unknown | keep_flagged |  |  |
| MinebeaMitsumi (Minebea Intec) |  | TSE:6479 | unknown | keep_flagged |  |  |
| TE Connectivity |  | NYSE:TEL | unknown | keep_flagged |  |  |
| Flintec |  | private | unknown | not_checked |  |  |
| Zemic (China) |  | unknown | unknown | not_checked |  |  |
| Interface, Kistler, A&D (Japan), Keli, Tedea-Huntleigh (Vishay) |  | unknown | unknown | not_checked |  |  |
| Spectris (HBM/HBK, Hottinger Bruel & Kjaer) |  | public | unknown | drop |  |  |

### L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads (`resonant-capacitors-water-cooled`)

- Constraint: Niche, with few makers in my own recollection; nothing was checked here.
- Substitution: Oil-impregnated or older paper/foil capacitors; air-cooled units for lower power (Air-cooled works only at lower kvar density; water-cooled is standard for multi-MW supplies. Substitution between brands is common because units are built to catalog kvar/frequency/voltage (hypothesis).)
- Qualified makers: unknown
- Concentration: Appears to be a handful of specialist makers; no evidence of a shortage.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vishay Intertechnology (ESTA / Phawo medium-frequency capacitors) | US (ESTA capacitor plant in Germany/Europe, hypothesis) | NYSE:VSH | unknown | keep_flagged |  |  |
| Cornell Dubilier Electronics (WFC series) | US | private | unknown | not_checked |  |  |
| Celem Passive Components | Israel | private | unknown | not_checked |  |  |
| Dacpol | Poland | private | unknown | not_checked |  |  |
| ZEZ Silko | Czech Republic | private | unknown | not_checked |  |  |
| Topmay Electronic (China) | China | private | unknown | not_checked |  |  |
| Electronicon Kondensatoren (Germany); ICAR (Italy) |  | private | unknown | not_checked |  |  |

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

### L8 200 mm silicon wafer fab capacity for IGBT dies (`8-inch-silicon-wafer-foundry`)

- Constraint: TrendForce (via Chinese press): global 8-inch capacity to fall ~2.4% in 2026, tight until at least 1H27; new capacity 2-3 years.
- Substitution: Move IGBT die to 300 mm lines (Infineon Dresden/Villach; USJC with Denso, announced in UMC 20-F) (Real but takes years and capex; relieves 8-inch but only for makers with 300 mm power processes.); SiC MOSFET dies (150/200 mm SiC fabs) instead of silicon IGBT (Partial; needs gate-drive and tank redesign and SiC supply is its own constraint.); Second-source Chinese IGBT dies/foundry (Hua Hong, CR Micro, Silan, StarPower via foundries) (Good for standard footprints but those lines are also full and raising prices.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Infineon Technologies | Germany | XETRA:IFX | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503 | unknown | keep_flagged |  |  |
| Fuji Electric | Japan | TSE:6504 | unknown | keep_flagged |  |  |
| Hua Hong Semiconductor | China | HKEX/SSE STAR:1347.HK / 688347.SS | unknown | keep_flagged |  |  |
| China Resources Microelectronics | China | SSE STAR:688396 | unknown | keep_flagged |  |  |
| Hangzhou Silan Microelectronics | China | SSE:600460 | unknown | keep_flagged |  |  |
| Vanguard International Semiconductor | Taiwan | TWSE:5347 | unknown | keep_flagged |  |  |
| Powerchip Semiconductor Manufacturing (PSMC) | Taiwan | TWSE:6770 | unknown | keep_flagged |  |  |
| United Microelectronics (UMC) | Taiwan | TWSE/NYSE:2303 / UMC | unknown | keep_flagged |  |  |
| STMicroelectronics | Europe | NYSE/Euronext Paris:STM | unknown | keep_flagged |  |  |
| Alpha & Omega Semiconductor | US | NASDAQ:AOSL | unknown | keep |  |  |
| Vishay Intertechnology | US | NYSE:VSH | unknown | keep_flagged |  |  |
| Tower Semiconductor | Israel | NASDAQ/TASE:TSEM | unknown | keep_flagged |  |  |
| CRRC Times Electric | China | subsidiary | unknown | keep_flagged |  |  |
| StarPower Semiconductor | China | SSE:603290 | unknown | drop |  |  |
| Magnachip Semiconductor | Korea | NYSE:MX | unknown | drop |  |  |
| Samsung Electronics / TSMC (8-inch lines being cut) | Korea/Taiwan | KRX/TWSE:005930 / 2330 | unknown | drop |  |  |

### L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates (`amb-dbc-ceramic-substrates`)

- Constraint: Concentrated (Rogers, Ferrotec, NGK, KCC, Heraeus, Kyocera; five players >79.8% DBC share per market research) and 800V+ SiC modules favour Si3N4 AMB; but no confirmed 2026 shortage found.
- Substitution: Alumina or AlN DBC instead of Si3N4 AMB (Good for 1200 V Si IGBT industrial modules; worse cycling life for SiC at high power density.); Direct-plated copper (DPC) or thick-film substrates (Lower current and power only; not for 100+ kW modules.); Insulated metal substrate or moulded/lead-frame modules (Limited to lower voltage and power.)
- Qualified makers: unknown
- Concentration: Concentrated per map (a market report says five players hold more than 79.8% of DBC); unverified here.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Rogers Corporation (curamik) | US (Germany plant Eschenbach) | NYSE:ROG | unknown | keep |  |  |
| NGK Insulators / NGK Electronics Devices | Japan | TSE:5333 | unknown | keep |  |  |
| Kyocera | Japan | TSE:6971 | unknown | keep_flagged |  |  |
| Ferrotec Holdings | Japan/China | TSE:6890 | unknown | keep_flagged |  |  |
| Denka | Japan | TSE:4061 | unknown | keep_flagged |  |  |
| Maruwa | Japan | TSE:5344 | unknown | not_checked |  |  |
| Toshiba Materials (Toshiba Corp, unlisted since 2023) | Japan | private | unknown | not_checked |  |  |
| Heraeus Electronics | Germany | private | unknown | not_checked |  |  |
| Other likely makers not verified |  | unknown | unknown | not_checked |  |  |
| KCC Corporation | Korea | KRX:002380 | unknown | drop |  |  |

### L8 Graphite felt insulation and carbon-carbon composite baffles (`graphite-felt-cc-composites`)

- Constraint: Concentrated among a few makers; precursor supply not checked. Not evidenced.
- Substitution: Molybdenum or tungsten radiation shields in an all-metal hot zone (Established alternative for some furnaces but heavier and costlier; graphite hot zones dominate DS/SX casting); Ceramic fibre or alumina insulation (Limited to lower temperature or oxidising atmospheres; not suited above ~1600 C in vacuum)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. (Calcarb) | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Schunk Carbon Technology | Germany | private | unknown | not_checked |  |  |
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Kureha Corporation | Japan | TSE:4023 | unknown | keep_flagged |  |  |
| CFC Carbon (China) | China | private | unknown | not_checked |  |  |
| Max Graphite | unknown | private | unknown | not_checked |  |  |
| Hunan Jinbo (Jinbo Co.) | China | SSE STAR:688598 | unknown | keep_flagged |  |  |
| Hunan Boyun New Materials | China | SZSE:002297 | unknown | keep_flagged |  |  |
| Gansu HaoShi / Anssen Metallurgy Group and other Chinese felt makers | China | unknown | unknown | not_checked |  |  |

### L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining (`graphite-graphitisation-furnaces-cip-presses`)

- Constraint: Large CIPs and graphitisation lines are likely long-lead custom equipment (hypothesis); makers not identified.
- Substitution: Extruded or vibration-moulded graphite instead of isostatic graphite (Lower grade; not accepted for the finest hot-zone and semiconductor uses.); C/C composite or refractory metal parts (Partial)
- Qualified makers: unknown
- Concentration: Likely highly concentrated: a handful of press builders and mostly in-house furnaces at the graphite makers (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quintus Technologies (Avure) |  | private | unknown | not_checked |  |  |
| American Isostatic Presses (AIP) |  | private | unknown | not_checked |  |  |
| Sichuan Suohaipu (isostatic press maker) |  | private | unknown | not_checked |  |  |
| Seco/Warwick |  | subsidiary | unknown | keep_flagged |  |  |
| Chinese graphitisation furnace vendors (Hunan Jingtan, Zhuzhou Nuotian and others) |  | private | unknown | not_checked |  |  |
| Kobe Steel / Nikkiso (CIP) |  | unknown | unknown | not_checked |  |  |

### L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (`isostatic-graphite-blocks-purification`)

- Constraint: Few non-Chinese producers of large-format fine-grain blocks (hypothesis); no shortage evidence found.
- Substitution: Extruded or vibration-molded graphite (coarser grain) (Usable for large, less demanding hot-zone parts; lower strength and uniformity; commonly used where size exceeds isostatic press limits.); Carbon-carbon composite heaters, baffles and bolts (Strong substitute for baffles, fasteners and some heaters, but made from different supply chain (carbon fibre, CVI).); Molybdenum or tungsten metal hot zones (Established in some vacuum furnaces; costly and heavy; possible for smaller furnaces.)
- Qualified makers: Unknown
- Concentration: Unknown; likely concentrated in Japan, Germany, France, US and China (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | not_checked |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | not_checked |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | not_checked |  |  |
| Fangda Carbon New Material Co., Ltd. | China | SSE:600516 | unknown | not_checked |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | not_checked |  |  |
| Yunnan Five-Star New Material (Wuxing Graphite) | China | unknown | unknown | not_checked |  |  |
| Schunk Carbon Technology / Schunk Xycarb | Germany | private | unknown | not_checked |  |  |

### L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) (`module-packaging-equipment`)

- Constraint: Not researched; Aehr Test Systems (AEHR) appears in SEC search as burn-in/test supplier for SiC devices.
- Substitution: Solder die attach and Al wire bonding (conventional process) (Feasible for Si IGBT and lower-reliability needs; sintering plus Cu bonding preferred for SiC and high-temperature cycling (one 2025 paper reports 10-30X power-cycling improvement over high-lead solder).); Outsourced module assembly (OSAT such as Amkor) instead of buying tools (Amkor 10-K says it builds multi-die SiC power modules with copper clip interconnect)
- Qualified makers: unknown
- Concentration: Unknown; SEC-visible makers are K&S and Aehr, plus private European specialists.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kulicke and Soffa Industries | Singapore/US | NASDAQ:KLIC | unknown | keep |  |  |
| Aehr Test Systems | US | NASDAQ:AEHR | unknown | keep_flagged |  |  |
| ASMPT |  | HKEX:0522 | unknown | keep |  |  |
| BE Semiconductor Industries (Besi) |  | Euronext Amsterdam:BESI | unknown | keep_flagged |  |  |
| Mycronic (MRSI Systems) |  | Nasdaq Stockholm:MYCR | unknown | keep_flagged |  |  |
| Amtech Systems |  | NASDAQ:ASYS | unknown | keep |  |  |
| Boschman Technologies |  | private | unknown | not_checked |  |  |
| Hesse Mechatronics (heavy wire bonders) |  | private | unknown | not_checked |  |  |
| PINK GmbH |  | private | unknown | not_checked |  |  |

### L8 4H-SiC substrates (150/200 mm) (`sic-substrates`)

- Constraint: SiC wafers are widely supplied incl. Chinese makers, with EV demand soft; Wolfspeed shifted to 200mm and cut capex 90%. No shortage found. Only relevant to SiC modules.
- Substitution: Silicon IGBT modules instead of SiC MOSFET modules (Good for induction furnaces at lower frequency; SiC allows higher frequency. Already mainstream.); GaN or Si-based wafer approaches (SmartSiC bonded layer on poly-SiC reduces substrate use) (Partial; SmartSiC reuses the donor crystal and is early.)
- Qualified makers: Unknown; at least 4 volume merchant suppliers plus several captive makers.
- Concentration: 2024 n-type substrate revenue about 1.04B USD: top four (Wolfspeed 33.7%, TankeBlue about 17.3%, SICC about 17.1%, Coherent 13.9%) hold about 82% (TrendForce via trade press, hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Wolfspeed | US | NYSE:WOLF | unknown | keep | Largest, 33.7% of 2024 n-type substrate revenue (TrendForce, hypothesis) |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | 4th, 13.9% of 2024 revenue (hypothesis) |  |
| SICC Co., Ltd. (山东天岳... no: 山东烁... see note) Shandong Tianyue Advanced Materials is a separate firm; SICC here = SICC (天岳先进) | China | SSE STAR:688234 | unknown | not_checked | 2-3rd, about 17% 2024 share (hypothesis); ticker from own knowledge |  |
| TankeBlue Semiconductor (天科合达) | China | private | unknown | not_checked | About 17% share 2024, main supplier for Chinese power market (hypothesis). Listi |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| SK Siltron CSS | US/Korea | subsidiary | unknown | keep_flagged |  |  |
| Soitec (SmartSiC) | France | Euronext Paris:SOI | unknown | keep_flagged |  |  |
| Rohm (SiCrystal) | Japan/Germany | TSE:6963 | unknown | keep_flagged |  |  |
| onsemi | US | NASDAQ:ON | unknown | keep_flagged |  |  |
| STMicroelectronics (Norstel, Catania) | Italy/Sweden | NYSE/Euronext Paris:STM | unknown | keep_flagged |  |  |
| Sanan Optoelectronics | China | SSE:600703 | unknown | keep_flagged |  |  |
| Shandong Tianyue / Hebei Synlight / Semisic / Summit Crystal / Sino-American Silicon (5483.TWO) / GlobalWafers (6488.TWO) / Sumitomo Metal Mining (5713.T) / Senic (KOSDAQ) | Asia | unknown | unknown | not_checked |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Aeroderivative gas turbines (on-site / behind-the-meter power) (`gt-aeroderivative`)

Claims by class: verified 2, hypothesis 11, unknown 1 | priority high

1. **Product**: Complete 20-60 MW gas turbine generator packages built on a jet-engine core (gas generator) plus a power turbine, gearbox/generator, enclosure, controls and fuel system. Examples: GE LM2500/LM6000/LM2500XPRESS/TM2500 (trailer-mounted), Siemens Energy SGT-A35/A45, Mitsubishi Power Aero FT8/FT4000, Rolls-Royce MT30, ProEnergy PE6000 (CF6-80C2 core), FTAI Power (CFM56 core, planned). 50/60 Hz, dual-fuel capable, start to full load in about 5-10 minutes.
2. **Demand growth to 2030**: Strong but unquantified: orders at record levels in 2026 as data centers buy bridging power. GE Vernova aero orders reported up about 6x year on year in Q3 2026 (map record). Crusoe alone ordered 29 GEV 35 MW units; ProEnergy reports over 1 GW of PE6000 delivered to two data center clients. No reliable 2030 unit forecast found. (Press and map-record figures; no primary 2030 unit forecast read.) [hypothesis] <https://www.tomshardware.com/tech-industry/turbine-shortage-threatens-ai-datacenters-as-wait-times-stretch-into-2030>
3. **Makers**: 12 makers: 1 keep_flagged, 11 not_checked; listed: GE Vernova (NYSE:GEV), Baker Hughes (NASDAQ:BKR), GE Aerospace (NYSE:GE), Siemens Energy (XETRA:ENR), Mitsubishi Heavy Industries (Mitsubishi Power Aero) (TSE:7011), Rolls-Royce Holdings (MT30 marine/power) (LSE:RR.)
4. **Capacity**: Unknown. No source states annual unit output for the aero family. Capacity is bounded by jet-core hot-section parts and test cells shared with commercial engines. (No primary capacity disclosure found; GE and Baker Hughes LM production is not reported in units.) [unknown]
5. **Capacity expansions**: FTAI Aviation (NASDAQ:FTAI); Launched FTAI Power on Dec 30, 2025 to convert CFM56 aircraft engines into aeroderivative power turbines; R&D expense now booked for it; 2025-2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/1590364/000162828026068648/ftai-20260930.htm>; ProEnergy (private); Order from Crusoe for 13 PE6000 units (April 2026); over 1 GW PE6000 delivered to two data center clients; builds on used CF6-80C2 cores; 2026; announced [hypothesis] <https://decrypt.co/382890/ai-data-centers-used-jet-engines-power-turbines>; Mitsubishi Heavy Industries (TSE:7011); Expanding Savannah, Georgia gas turbine plant for about $490 million; doubling large gas turbine capacity from FY2030 vs FY2024. This is mainly large frame turbines, not the Aero line, so only indirect.; to FY2030; announced [hypothesis] <https://newswitch.jp/p/50699>
6. **Qualification and lead times**: Core and package must have a proven fleet track record (thousands of fleet hours), emissions permits (NOx/CO, SCR for sites), grid-code compliance, and OEM-controlled part numbers. New cores (Boom, FTAI CFM56 conversion) need conversion engineering and run testing; customers typically want reference plants. Used-core conversions need engine records and overhaul to OEM-level standards.; lead time Reported 24+ months for GEV aero (map record); EPRI says 18-36 months for smaller turbines; Enverus cites about 40 months for aeroderivatives vs up to 6 years for large combined-cycle (press). [hypothesis] <https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/>
7. **Substitutes**: Gas reciprocating engine gensets (Wartsila, Caterpillar, Jenbacher, Cummins); Wartsila told Reuters it booked about 3 GW of US data center orders since spring 2025: High for 10-20 MW blocks, slower ramp and bigger footprint; already being used at scale [hypothesis]; Industrial small/mid turbines (Solar Turbines Titan 130/250/350 under Caterpillar, Siemens SGT-800) and mobile units; Solaris Energy buys Solar Titan 350 systems per its 2025 10-Q exhibit: Moderate to high; heavier and slower starting but built on non-jet castings [hypothesis]; Refurbished or used-core re-engined units (ProEnergy PE6000, FTAI Power): Moderate; stretches supply but depends on a finite pool of used CF6/CFM56 engines [hypothesis]; Fuel cells (Bloom) and batteries for bridging: Moderate for part of the load; not full substitute at scale [hypothesis]
8. **Shortage and pricing evidence**: Shortage: EPRI reported average gas turbine prices rising from roughly $2,000/kW to $3,000/kW in about six months (all turbine classes). [hypothesis] <https://pgjonline.com/news/2026/september/dash-for-small-gas-turbines-set-to-impact-data-center-costs>; Shortage: Data centers are buying used jet engines because new power turbines take up to six years; ProEnergy Crusoe order for 13 PE6000 units in April 2026. [hypothesis] <https://decrypt.co/382890/ai-data-centers-used-jet-engines-power-turbines>; Shortage: Fermi Inc. 10-Q (Sept 30, 2026) discloses a master lease with Mobile Power Solutions for seven GE TM2500 Gen 4 mobile units with rent through 2045, and plans TM2500 units for early power. [verified] <https://www.sec.gov/Archives/edgar/data/2071778/000207177826000058/frmi-20260930.htm>; Pricing: Sellers are quoting multi-year lead times and rising $/kW, which signals pricing power for the few core owners; GE Vernova aero orders up about 6x year on year in Q3 2026 (map record, not independently read). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf>
9. **Inputs (suppliers to the makers)**: Hot-section turbine blades and vanes (component; constrained: yes); Rotor discs and shafts (component; constrained: yes); Combustion hardware (liners, nozzles) (component; constrained: unknown); Package content: enclosure, generator, controls, piping (component; constrained: unknown); Load gearboxes and precision gearing (component; constrained: unknown); Generators for aero packages (component; constrained: unknown); Inlet, exhaust and SCR/CO emissions control (component; constrained: unknown); Used serviceable CF6 / CFM56 jet engine cores (raw_material; constrained: yes; terminal: Feedstock pool from retired aircraft)
10. **Expansion equipment**: Engine and package test cells (equipment; constrained: unknown); Vacuum melting and SX casting furnaces (equipment; constrained: yes)

### L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle) (`gt-heavy-duty`)

Claims by class: verified 6, management_projection 3, hypothesis 10 | priority high

1. **Product**: Large 50/60 Hz frame gas turbine (about 200-570 MW simple cycle per unit; F-class around 250-300 MW, H/J/HL-class 330-570 MW in combined cycle), supplied as a turbine-generator island with long-term service agreements.
2. **Demand growth to 2030**: GE Vernova heavy-duty gas turbine orders rose from 41 units (2023) to 68 (2024) to 110 (2025); gas turbine gigawatts ordered rose 9.5 to 20.2 to 29.8 GW. GEV plans output of 24 GW/yr in 2028 and 30 GW in 2030 (from about 20 GW). Siemens Energy sees global installations of 110-120 GW/yr, up from 90-100 (press report). (GEV unit and GW figures are verified from its 10-K. The 2030 outlook figures come from search-result summaries (S&P Global, Power Magazine) that I could not open.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>
3. **Makers**: 9 makers: 5 keep_flagged, 4 not_checked; listed: GE Vernova (NYSE:GEV), Siemens Energy AG (XETRA:ENR), Mitsubishi Heavy Industries (Mitsubishi Power) (TSE:7011), Doosan Enerbility (KRX:034020), Dongfang Electric Corp (SHA (also HKG:1072):600875), Shanghai Electric Group (SHA (also HKG:2727):601727)
4. **Capacity**: Roughly 60-70 GW/yr global gas turbine manufacturing capacity (Wood Mackenzie, per search summary) against about 110 GW/yr of orders. GE Vernova shipped 15.3 GW (54 heavy-duty units) in 2025 and plans 24 GW in 2028 and 30 GW in 2030. (GEV 2025 shipments are verified. Industry totals and plans come from search summaries, not opened. Per-maker capacity for Siemens Energy, MHI, Doosan and the Chinese OEMs was not found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>
5. **Capacity expansions**: GE Vernova (NYSE:GEV); Raise annual gas turbine output from about 20 GW to 24 GW in 2028 and 30 GW in 2030; adds +10 GW/yr by 2030; capex unknown; 2028-2030; announced [management_projection] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>; Mitsubishi Heavy Industries (TYO:7011); Target at least 30% higher GTCC shipments by FY2028, evaluating a further 50%+ increase; adds +30% to +50%; capex unknown; FY2028 and later; announced [management_projection] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>; Siemens Energy (ETR:ENR); Raised its gas turbine demand outlook; capacity plans not itemised in the snippet; adds unknown; capex unknown; 2026; announced [management_projection] <https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/063026-siemens-energy-lifts-global-gas-turbine-outlook-on-data-center-demand>; Doosan Enerbility (KRX:034020); Ramping DGT6-300H: two 380 MW class units to the US by end 2026. An H-class capacity expansion was not found.; adds unknown; capex unknown; 2026; announced [hypothesis] <https://www.segye.com/newsView/20251013514636>
6. **Qualification and lead times**: The OEM designs and qualifies the whole machine: full-speed full-load validation in an OEM test bed, then years of fleet operating hours before banks and utilities accept a new class. Hot-section part suppliers must pass the OEM's source approval (first article, material and process certification, NDT and coating specifications) for each part number. A new frame turbine takes about a decade to develop and validate (own knowledge).; lead time Turbine slots are sold into 2029-2031. Hot-section part qualification takes 1-3 years (map record). Doosan took about 10 years from development to its first US order. [hypothesis] <https://www.power-eng.com/gas/turbines/data-centers-drive-record-surge-in-ge-vernova-power-equipment-orders-as-turbine-slots-tighten-through-2030/>
7. **Substitutes**: Aeroderivative turbines (gt-aeroderivative): Feasible for 30-100 MW blocks and on-site power, at higher cost per kW. They use the same SX castings as jet engines, so lead times are also 24+ months. [hypothesis]; Small and medium industrial gas turbines (gt-industrial-midsize): Good for behind-the-meter data center power in 5-50 MW blocks. Fermi Inc. is building on Siemens SGT-800 units. [verified]; Gas reciprocating engine plants (recip-gas-gensets): Fastest to deliver and modular. Per-unit size is only about 10-20 MW, with a larger footprint. Does not replace grid-scale combined cycle. [hypothesis]; Fuel cells, batteries, grid renewables or nuclear: Fuel cells ship now but at higher cost per kW and small volume. Nuclear and grid renewables will not arrive at scale before 2030. [hypothesis]; Used or refurbished frame turbines: Partial relief only; small supply, uncertain condition. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE Vernova bases capacity expansion on slot reservation agreements and deposits, and warns reservations may not convert to orders (paid placeholders). [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>; Shortage: GE Vernova equipment backlog roughly doubled in one year: equipment RPO $24.7B vs $12.5B. [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>; Shortage: GE Vernova discloses that specialty metals are limited or sole-sourced inputs. [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>; Shortage: Buyers report 3-5 year turbine procurement timelines. [verified] <https://www.sec.gov/Archives/edgar/data/886128/000110465925122302/fcel-20251031x10k.htm>; Shortage: Industry capacity 60-70 GW/yr vs about 110 GW orders; Siemens Energy booked out to fiscal 2028. [hypothesis] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>; Shortage: Doosan won 7 of 18 US large H-class orders in Q1 2026 (McCoy), ahead of GE Vernova (6), MHI (4) and Siemens Energy (1): customers move to any OEM with slots. [hypothesis] <https://ceoscoredaily.com/page/view/2026081810285016052>; Pricing: OEMs collect paid slot-reservation deposits; GEV equipment RPO doubled, consistent with price rises. No specific percentage price increase was found. [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm>
9. **Inputs (suppliers to the makers)**: Hot-section turbine blades and vanes, finished (component; constrained: yes); Rotor wheels, discs, spacers and shafts (finished) (component; constrained: yes); Combustion hardware: liners, transition pieces, fuel nozzles (DLN) (component; constrained: unknown); Compressor blades and vanes (component; constrained: unknown); Casings, exhaust frames and structural rings (component; constrained: unknown); Turbogenerators for gas and steam turbines (component; constrained: yes); Heat recovery steam generators (HRSG) and bottoming cycle (equipment; constrained: yes); Hydrodynamic bearings and sealing systems (component; constrained: unknown); Superalloy master alloy / VIM remelt ingot (material; constrained: yes); Gas turbine package content: kitting, piping, light fabrication (service; constrained: no)
10. **Expansion equipment**: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines (equipment; constrained: yes); Vacuum induction melting, DS/SX casting, VAR and ESR furnaces (equipment; constrained: yes)

### L1 Small and medium industrial gas turbines and gensets (`gt-industrial-midsize`)

Claims by class: verified 1, hypothesis 10, unknown 1 | priority high

1. **Product**: Packaged gas turbine generator set, 1 to 60 MW class: single- or two-shaft industrial turbine, gearbox, 50/60 Hz generator, enclosure, fuel skid, dry-low-emissions combustor, controls. Examples: Solar Titan 130/250/350, Siemens SGT-400/SGT-800, Baker Hughes NovaLT5/12/16, Kawasaki GPB series. Natural gas, some dual-fuel/hydrogen blend.
2. **Demand growth to 2030**: Strong but not quantified for this size class. EPRI counts 846 gas turbines (100.3 GW) ordered worldwide in 2025; Siemens Energy reports a 69 GW gas turbine backlog with over 60% of US orders linked to AI data centers; data centers are estimated at 20-30% of MW on order worldwide. No figure found for the 5-60 MW class alone. (Industry-wide figures from one web search (press snippets, not opened). Size-class split unknown.) [hypothesis] <https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/>
3. **Makers**: 14 makers: 4 keep, 5 keep_flagged, 5 not_checked; listed: Solar Turbines Incorporated (NYSE:CAT), Siemens Energy AG (XETRA:ENR), Baker Hughes Company (NASDAQ:BKR), Kawasaki Heavy Industries (TSE:7012), Everllence (formerly MAN Energy Solutions) (subsidiary), Mitsubishi Heavy Industries (Mitsubishi Power) (TSE:7011)
4. **Capacity**: Unknown. Map record states Siemens Energy is lifting medium gas turbine capacity from about 50 to about 80 units per year and Caterpillar is taking turbine orders into 2030. No verified unit capacity found for Solar, Baker Hughes or Kawasaki. (No primary source read.) [unknown]
5. **Capacity expansions**: Siemens Energy; Lift medium gas turbine capacity from about 50 to about 80 units per year (from map record, not re-verified); announced [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/070326-interview-mitsubishi-power-gas-turbine-orders-stretch-to-2030-amid-ai-security-demand>
6. **Qualification and lead times**: OEM qualification of each hot-section casting, forging, coating and combustor supplier takes years (material specification, first-article testing, engine test). Packaged units also need emissions permits and grid or site interconnection. Lead times for new turbines are reported at 3 to 5+ years for large units; small-unit lead times not verified.; lead time Hot-section supplier qualification: multiple years (hypothesis). Turbine delivery slots into 2030 per map record. [hypothesis] <https://www.tomshardware.com/tech-industry/turbine-shortage-threatens-ai-datacenters-as-wait-times-stretch-into-2030>
7. **Substitutes**: Gas reciprocating engine gensets (Caterpillar, Jenbacher/INNIO, Wartsila, Cummins, Rolls-Royce mtu): High for units up to about 20 MW per site block; already winning data center orders on early delivery per press snippet; also supply-limited. [hypothesis]; Aeroderivative turbines and mobile aero units (GE LM2500/LM6000, Mitsubishi FT8, ProEnergy): High for 30-60 MW blocks; same constraint on castings. [hypothesis]; Fuel cells (Bloom) and batteries: Moderate for bridging; fuel cells already deployed on site. [hypothesis]; Microturbines (Capstone, under 1 MW): Low for scale; useful for small modules. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Gas turbine wait times reach five years or more; Mitsubishi Power signing deliveries for 2031-34; costs rising sharply. [hypothesis] <https://www.utilitydive.com/news/5-year-waits-and-rising-costs-how-demand-is-redefining-the-gas-turbine-mar/813385/>; Shortage: Carpenter Technology says FY2026 results reflect higher demand in power generation for new and refurbished industrial gas turbines (alloy input demand). [verified] <https://www.sec.gov/Archives/edgar/data/17843/000001784326000034/crs-20260630.htm>; Shortage: Map record: Caterpillar taking turbine orders into 2030 with no slack. [hypothesis] <https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm>; Pricing: Costs of gas turbines rising sharply with multi-year queues, indicating OEM pricing power (heavy-duty evidence; midsize not isolated). [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/052025-us-gas-fired-turbine-wait-times-as-much-as-seven-years-costs-up-sharply>
9. **Inputs (suppliers to the makers)**: Hot-section turbine blades and vanes (component; constrained: yes); Combustion hardware (component; constrained: unknown); Rotor wheels, discs, shafts (component; constrained: yes); Precision gearing (component; constrained: unknown); Bearings and seals (component; constrained: unknown); Generators (air-cooled, 50/60 Hz) (component; constrained: unknown); Turbine control systems (component; constrained: unknown)
10. **Expansion equipment**: Casting furnaces (equipment; constrained: yes); Airfoil machining equipment (equipment; constrained: unknown)

### L1 Heat recovery steam generators (HRSG) and bottoming cycle (`hrsg`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Triple-pressure reheat or single/dual-pressure HRSG modules (horizontal natural-circulation for F/H/J-class gas turbines; vertical once-through for some), 100-500+ MWth each, with finned P91/P22/carbon-steel tubing, ASME/EN-stamped drums, headers, ductwork, stack, duct burners and SCR/CO catalyst housing. Typically one HRSG per gas turbine.
2. **Demand growth to 2030**: Strong growth; no verified HRSG-specific number found. Large gas turbine backlogs are at records and one HRSG is needed per combined-cycle gas turbine; combined-cycle steam turbine orders reportedly doubled in 2025. (Inferred from gas turbine backlog (market-report snippet: GE Vernova gas turbine backlog about 83 GW at end 2025) and the map note on steam turbine orders. HRSG units track combined-cycle share of orders, which is lower in data-center on-site builds.) [hypothesis] <https://www.meticulousresearch.com/product/heat-recovery-steam-generators-market-7396>
3. **Makers**: 17 makers: 6 keep_flagged, 11 not_checked; listed: GE Vernova (HRSG business, ex-Alstom) (NYSE:GEV), Siemens Energy / NEM Energy (XETRA:ENR), Mitsubishi Heavy Industries (TSE:7011), BHI Co., Ltd. (KOSDAQ:083650), SNT Energy (KRX:100840), Doosan Enerbility (KRX:034020)
4. **Capacity**: Unknown. No verified global HRSG shop capacity figure found. (Not found in SEC or the one web search. Qualitatively constrained by shop space and welders at Korean, US and European fabricators (map record, unverified).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Pressure-equipment code stamps (ASME S/U and NB, EN 13445/PED, Indian IBR, China TSG), welding procedure and welder qualifications for P91/P92 and thin-wall finned tube, OEM approval of thermal design and track record on F/H/J-class turbines (HRSGs are often designed to the OEM's gas-turbine exhaust data), plus customer audits. Lead time for a new qualified shop is years; an HRSG order typically ships 12-24 months after award (hypothesis, not verified).; lead time Hypothesis: about 12-24 months from order; no verified current figure found. [hypothesis]
7. **Substitutes**: Simple-cycle or aeroderivative turbines with no HRSG (lower efficiency, no steam bottoming): Already used by most fast-deploy data-center sites; the main way to avoid HRSG lead times, at the cost of 15-25 points of efficiency and more fuel. [hypothesis]; Unfired package boilers or Organic Rankine/Kalina waste-heat systems: Only for small units; cannot replace HRSGs for 300+ MW combined-cycle blocks. [hypothesis]; Reciprocating engines with small heat recovery: Alternative on-site power path with less steam-cycle content; limited unit size. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Map record notes combined-cycle steam turbine orders doubled in 2025 and the few qualified HRSG fabricators face shop-space and welder limits; no hard HRSG lead-time or price data found. [hypothesis] <internal:sectors/datacenter/chains/gas-turbines.json>; Shortage: Fermi Inc. holds a contract with Siemens Energy for six gas turbines, six HRSG units and one steam turbine for a combined-cycle plant, showing HRSGs are being bundled into OEM equipment supply for data-center campuses. [verified] <https://www.sec.gov/Archives/edgar/data/2071778/000207177826000010/frmi-20251231.htm>; Shortage: Venture Global disclosed HRSG leaks from a fabrication-method change by GE, requiring remediation, which shows quality-qualification risk in HRSG supply. [verified] <https://www.sec.gov/Archives/edgar/data/2007855/000200785525000010/vginc10-kxye2024.htm>
9. **Inputs (suppliers to the makers)**: Finned boiler tubes (carbon and alloy steel, P91/P22) (component; constrained: unknown); Boiler plate and thick-wall drums/headers (material; constrained: unknown; terminal: Commodity steel plate/forgings; large forgings overlap existing node large-forgings.); SCR/CO catalyst modules (component; constrained: unknown)
10. **Expansion equipment**: Automated high-frequency finning and tube welding lines, heavy plate rolling and drum welding equipment (equipment; constrained: unknown)

### L1 Gas reciprocating engine power plants and gensets (`recip-gas-gensets`)

Claims by class: verified 3, management_projection 2, hypothesis 5, unknown 1 | priority high

1. **Product**: Spark-ignited natural-gas piston engines of about 1-20 MW each (medium-speed 34-50 cm bore such as Wartsila 34SG/50SG, INNIO Jenbacher J920, Caterpillar G3520/CG260, mtu Series 4000 gas, HD Hyundai HiMSEN), coupled to a synchronous generator, packaged as gensets or multi-engine plants of 10 to 1000+ MW. Pipeline gas, lean-burn/low-NOx, full load in about 2-5 minutes, N+1 redundancy.
2. **Demand growth to 2030**: Very high; no quantified 2030 market forecast found. Evidence: INNIO data center equipment revenue 9M 2026 $802.4M vs $208.7M 9M 2025 (about 3.8x); Caterpillar order backlog $51.2B at 2025 year-end vs $30.0B a year earlier, largest increase in Power and Energy; Cummins says data center demand extends six to eight quarters; Wartsila over 1.6 GW of US data center engine orders (press). (Company-reported revenue and backlog (verified); no third-party 2030 forecast obtained (web budget used), so 2030 growth itself is unknown.) [verified] <https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm>
3. **Makers**: 15 makers: 4 keep, 8 keep_flagged, 3 not_checked; listed: INNIO N.V. (Jenbacher, Waukesha) (US (IPO June 2026; exact exchange not verified):INIO), Caterpillar Inc. (NYSE:CAT), Wartsila Oyj (Nasdaq Helsinki:WRT1V), Cummins Inc. (NYSE:CMI), Rolls-Royce Holdings (Power Systems, mtu) (LSE:RR.), Generac Holdings (NYSE:GNRC)
4. **Capacity**: Unknown in total. INNIO says it is executing self-funded capacity expansions in Europe and North America; no unit or GW per year figure found. Hypothesis: industry large-engine output is only several GW per year, sold out into 2028-2029. (No filing quantifies annual output; Caterpillar reportedly booking large engines to 2029 (map record, hypothesis).) [unknown] <https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm>
5. **Capacity expansions**: INNIO; Self-funded capacity expansions in Europe and North America; Jenbach factory model replicated for US data center equipment assembly; supplier asset expansion; 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm>; Generac; Ramping capacity and capabilities for large megawatt generators for data centers; 2025-2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1474735/000143774926004568/gnrc20251231_10k.htm>
6. **Qualification and lead times**: Engine models need emissions certification (EPA/NSPS, EU), grid-code and fast-start validation, and customer acceptance testing; data center buyers want proven N+1 plant references and 24/7 service networks. New large-bore designs take years of field validation. Key components (crankshaft forgings, blocks, turbochargers, generators) need supplier qualification.; lead time Hypothesis: 18-36 months for large engines/plants; Cummins reports demand visibility of six to eight quarters; Caterpillar reportedly booking out to 2029. [hypothesis] <https://www.sec.gov/Archives/edgar/data/26172/000002617226000009/cmi-20251231.htm>
7. **Substitutes**: Aeroderivative and industrial gas turbines (gt-industrial-midsize): Direct competitor in 20-50+ MW; turbines are also sold out and superalloy-constrained, so engines relieve rather than replace them. [hypothesis]; Fuel cells (Bloom) and microturbines (Capstone): Feasible, smaller blocks, different supply constraints. [hypothesis]; Diesel gensets, with batteries: Easy for backup, limited for prime power by permits and fuel. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Capacity reservations: INNIO and Rehlko framework for 1.25 GW of Jenbacher engines over three years, after an earlier 700 MW reservation [hypothesis] <https://www.powermag.com/engine-power-plants-surge-as-data-centers-drive-unprecedented-demand/>; Shortage: Caterpillar backlog $51.2B vs $30.0B; Cummins visibility six to eight quarters [verified] <https://www.sec.gov/Archives/edgar/data/18230/000001823026000008/cat-20251231.htm>; Pricing: Customers pay prepayments: INNIO cash flow benefited from growing customer pre-payments tied to Equipment Order Intake [verified] <https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm>
9. **Inputs (suppliers to the makers)**: Large engine crankshaft forgings and block/head castings (component; constrained: unknown); Large-bore turbochargers (component; constrained: unknown); Generators/alternators for gensets (component; constrained: unknown); Medium-voltage switchgear for engine plants (component; constrained: unknown)
10. **Expansion equipment**: Large CNC machining centers and crankshaft grinding machines (equipment; constrained: unknown); Engine and genset test beds with load banks (equipment; constrained: unknown)

### L1 Steam turbines and steam turbine generators for combined-cycle bottoming (`steam-turbine-bottoming`)

Claims by class: verified 1, management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Condensing or back-pressure steam turbine plus generator for roughly 100 to 500 MW combined-cycle blocks: HP/IP/LP sections, CrMoV alloy-steel rotor forgings, 12Cr stainless or titanium last-stage blades, cast CrMo casings, valves, bearings and controls; 1 to 3 pressure levels, usually with reheat.
2. **Demand growth to 2030**: Strong rise tied to combined-cycle builds. A web snippet says combined-cycle steam turbine orders doubled in 2025; no reliable 2030 figure found. (Secondary snippet; heavy-duty gas turbine slots reach 2031, and each combined-cycle block needs a steam turbine, so demand follows gas turbine deliveries with a lag. Simple-cycle first/conversion later at data centers defers part of it.) [hypothesis] <https://www.turbomachinerymag.com/view/steam-turbines-gas-turbine-bottleneck-siemens-energy>
3. **Makers**: 18 makers: 6 keep_flagged, 12 not_checked; listed: GE Vernova (NYSE:GEV), Siemens Energy (XETRA:ENR), Mitsubishi Heavy Industries (TSE:7011), Doosan Enerbility (KRX:034020), Doosan Skoda Power (subsidiary), Fuji Electric (TSE:6504)
4. **Capacity**: Unknown. No sourced global or per-maker steam turbine capacity found. GE Vernova stated plan for gas turbines 20 to 30 GW/yr by 2030 (snippet) implies a matching steam turbine need. (Not found in SEC filings or search; web search budget was 1 query.) [unknown]
5. **Capacity expansions**: Siemens Energy; Added about 30 units of medium-size gas turbine capacity since 2025 and plans 15 more (gas turbines; steam turbine expansion not found); announced [hypothesis] <https://oilprice.com/Energy/Energy-General/The-Gas-Turbine-Shortage-Just-Became-AIs-Biggest-Constraint.html>; GE Vernova; Plan to raise turbine manufacturing from 20 GW to 30 GW per year by 2030 (gas turbines); announced [management_projection] <https://industrialsectorinsights.substack.com/p/ge-vernova>
6. **Qualification and lead times**: Customer-proven blade and rotor design, OEM guarantee of heat rate and output, forging and casting material approvals (ASTM/EN grades), overspeed balance testing, grid code compliance. Aftermarket or new entrants need references; EPC owners favour OEM that also supplies the gas turbine.; lead time GE Vernova markets CC steam turbines as installable in 8 months or less; a Siemens Energy supplier contract shows 12 to 15 month delivery (vendor figures). Overall CC plant lead times about 5 years vs 3.5 in 2023 (snippet). [hypothesis] <https://www.turbomachinerymag.com/view/steam-turbines-gas-turbine-bottleneck-siemens-energy>
7. **Substitutes**: Simple-cycle operation (no steam turbine): High near term; costs roughly a third of the output efficiency; Fermi 10-Q describes frame units commissioned simple-cycle first. [hypothesis]; Reciprocating engines and aeroderivatives: Medium; modular, no bottoming cycle, but lower scale efficiency. [hypothesis]; Organic Rankine cycle or used/refurbished steam turbines (Fermi bought one used steam turbine with 6B units): Medium for small blocks only. [verified]
8. **Shortage and pricing evidence**: Shortage: Heavy-duty gas turbine slots reach 2031 and CC plant lead times lengthened to about five years, but steam turbine lead times are shorter (8-15 months) and not a stated bottleneck; no steam turbine price increases found. [hypothesis] <https://www.turbomachinerymag.com/view/gas-turbine-backlogs-ai-data-center-demand-q-a-mark-axford>
9. **Inputs (suppliers to the makers)**: Large alloy-steel rotor forgings (HP/IP/LP rotors) (component; constrained: yes); Long last-stage blades (12Cr steel and titanium) (component; constrained: unknown); Casings and cast steel pressure parts (component; constrained: yes); Bearings and seals (component; constrained: unknown); Generators coupled to the steam turbine (equipment; constrained: yes)
10. **Expansion equipment**: Heavy forging presses and large machining/balancing equipment (equipment; constrained: yes)

### L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines (`turbogenerator`)

Claims by class: verified 1, hypothesis 10 | priority medium

1. **Product**: Large two-pole synchronous generators, 3,000 or 3,600 rpm, directly coupled to a gas or steam turbine. Frame-class gas turbine units are roughly 100-500 MVA; air-cooled (or air/water-cooled) is standard up to about 350-400 MVA, hydrogen-cooled with water-cooled stator above that. Form: forged one-piece rotor (alloy steel, about 3-4 m wing of copper windings in slots, sealed by non-magnetic retaining rings), laminated stator core of thin electrical-steel sheets, copper stator bars with mica-epoxy insulation, plus an excitation system. Built to grid-code requirements (IEC 60034-3 / IEEE C50.13).
2. **Demand growth to 2030**: Roughly 50%+ growth in annual large gas turbine output capacity (to about 102 GW/yr by 2030 per BNEF), so generators for gas and steam turbines grow about in step. Not generator-specific. (BNEF summary seen as a search snippet only; page not opened. Each gas turbine and each bottoming steam turbine needs one generator.) [hypothesis] <https://about.bnef.com/insights/finance/global-gas-turbine-manufacturing-outlook-crunch-for-now/>
3. **Makers**: 17 makers: 5 keep_flagged, 12 not_checked; listed: GE Vernova (NYSE:GEV), Siemens Energy (XETRA:ENR), Mitsubishi Electric (TSE:6503), Mitsubishi Heavy Industries (TSE:7011), Hitachi (Hitachi Mitsubishi / Hitachi Energy not generators) (TSE:6501), Fuji Electric (TSE:6504)
4. **Capacity**: Unknown. A commercial market report claims only three facilities worldwide can make 1,200 MW-class monoblock rotors, with 18-24 month lead times (unverified). (No maker publishes generator output in units. No SEC or exchange filing found giving generators per year.) [hypothesis] <https://www.fortunebusinessinsights.com/turbo-generators-market-113250>
5. **Capacity expansions**: Siemens Energy (ETR:ENR); Expanding production of copper and insulation electrical components for generators at Fort Payne, Alabama; announced [hypothesis] <https://www.industrialinfo.com/news/article.jsp?newsitemID=352984>; GE Vernova (NYSE:GEV); Plans to deliver up to about 80 heavy-duty gas turbines per year, which pulls through generators; announced [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article.jsp?newsitemID=352984>; Mitsubishi Heavy Industries (TSE:7011); Around $490M US investment (Savannah, Georgia) and facility expansions to 2028 for gas turbine output; 35 GW backlog; announced [hypothesis] <https://www.power-eng.com/gas/turbines/mitsubishi-power-gas-turbine-savannah-georgia/>
6. **Qualification and lead times**: OEM frames are qualified as a matched turbine-generator train: thermal and rotor dynamics, short-circuit and grid-code compliance, factory overspeed spin test and full-load tests, years of field reference. Customers buy the generator with the turbine; independents must prove compatibility with the OEM turbine and controls. Insulation systems need long thermal-endurance and partial-discharge qualification. Retrofit or alternative-generator entry for a frame takes years.; lead time Not sourced for 2026. Rotor forging and machining are typically the longest step (hypothesis, 12-24 months). [hypothesis] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>
7. **Substitutes**: Aeroderivative or reciprocating-engine gensets (Caterpillar, Wartsila, Cummins) with their own smaller alternators for on-site data center power: Feasible for tens of MW blocks, already used; avoids the large turbogenerator but with more units and different supply chains. [hypothesis]; Fuel cells (Bloom Energy) bypass rotating generators entirely: Feasible and being contracted by data centers; cost and gas supply limits scale. [hypothesis]; Buy a different OEM's or an independent generator (Toshiba, Brush type, BHEL, WEG, Hyundai Electric) for a given turbine: Possible for some frames and for steam turbines; limited by OEM integration and warranties. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: BNEF lists generators among upstream bottlenecks (with blades, forgings, specialty alloys, labor) limiting turbine delivery; Siemens Energy is expanding US generator electrical component production (copper and insulation parts) in Fort Payne, Alabama. [hypothesis] <https://about.bnef.com/insights/finance/global-gas-turbine-manufacturing-outlook-crunch-for-now/>; Shortage: Fermi Inc. 10-K states combustion turbine orders are backlogged at Siemens Energy and GE Vernova (turbine-level, not generator-level). [verified] <https://www.sec.gov/Archives/edgar/data/2071778/000207177826000010/frmi-20251231.htm>
9. **Inputs (suppliers to the makers)**: Large alloy-steel rotor forgings (generator rotors) (component; constrained: yes); Generator retaining rings (non-magnetic steel) (component; constrained: unknown); Non-oriented electrical steel for stator cores (material; constrained: unknown); Mica tape and VPI epoxy resin for stator bars (material; constrained: unknown); Copper conductor (stator bars, field winding) (material; constrained: unknown; terminal: Raw material); Excitation systems and voltage regulators (component; constrained: no)
10. **Expansion equipment**: Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits (equipment; constrained: unknown)

### L2 Hydrodynamic bearings and sealing systems (`bearings-seals`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority low

1. **Product**: Tilting-pad journal and thrust bearings (babbitt-lined steel or copper-alloy shoes, 0.2-1 m diameter), brush seals (Haynes 25 / Inconel bristles), abradable and honeycomb seals (Hastelloy X / Haynes 214 honeycomb, thermal-spray abradables), and dry gas seals for gas-turbine drivetrains and fuel/compressor systems.
2. **Demand growth to 2030**: Roughly follows heavy-duty and midsize gas turbine unit output. GE Vernova and Siemens Energy are raising output, with slots sold into 2030-31 (per the parent map). No bearing- or seal-specific demand forecast found. (Derived from parent turbine ramp. No primary source read for this part.) [hypothesis] <https://www.turbomachinerymag.com/category/auxiliaries-components>
3. **Makers**: 11 makers: 1 keep, 7 keep_flagged, 3 not_checked; listed: Waukesha Bearings (Dover) (NYSE:DOV), John Crane (Smiths Group) (LSE:SMIN), Technetics Group (Enpro) (NYSE:NPO), Flowserve (NYSE:FLS), Curtiss-Wright (NYSE:CW), IDEX (FTL Seals Technology) (NYSE:IEX)
4. **Capacity**: Unknown. No maker publishes bearing or seal capacity. (No capacity figures found in SEC filings or search results.) [unknown]
5. **Capacity expansions**: Clark Seals (private); Major expansion of its seal manufacturing facility in Tulsa, OK. It is not clearly a gas turbine supplier.; May 2025; announced [hypothesis] <https://www.bicmagazine.com/resources/supplier-news/teadit-to-break-ground-on-80-000-square-foot-facility-expansion/>
6. **Qualification and lead times**: The turbine OEM qualifies each bearing and seal design against its own rotor-dynamics model. Qualification covers babbitt bonding, oil-film stability and shop spin or rig testing. Brush and abradable seals need rig and engine testing against OEM wear and leakage specs. Dry gas seals are qualified per compressor or generator. All of this is design-specific.; lead time Unknown. Hypothesis: 12 to 24 months for a new OEM qualification, and months for repeat orders. [hypothesis]
7. **Substitutes**: Other qualified vendors' bearings and seals (several exist): Moderate to easy once qualified, but each swap needs OEM sign-off. [hypothesis]; Magnetic bearings or air bearings (only for small turbines and microturbines, e.g. Capstone): Not feasible for large heavy-duty frames. Capstone's 10-K says its air bearing system replaces ball bearings and oil in microturbines. [verified]; Labyrinth seals in place of brush seals: Easy but costs efficiency. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A market-report snippet names dry gas seals as a long-lead item that can slow procurement timing. This is the only shortage-adjacent evidence found, and the snippet was not opened. [hypothesis] <https://www.turbomachinerymag.com/category/auxiliaries-components>
9. **Inputs (suppliers to the makers)**: Babbitt (tin-based white metal) lining alloy (material; constrained: no; terminal: Commodity alloy.); Cobalt and nickel alloy wire and honeycomb foil (Haynes 25, Hastelloy X) (material; constrained: unknown)
10. **Expansion equipment**: Thermal spray systems (plasma and HVOF) for abradable coatings (equipment; constrained: no); Large CNC grinding and boring machines for bearing shells (equipment; constrained: unknown; terminal: General machine tools.)

### L2 Casings, exhaust frames and structural rings (`casings-frames`)

Claims by class: hypothesis 9, unknown 1 | priority medium

1. **Product**: Low-alloy and Cr-Mo steel castings (for example ASTM A217 / A356 grades), ductile iron, or welded plate fabrications and rolled rings, supplied rough or finish-machined to OEM drawings. Single pieces run to tens of tonnes, usually split horizontally. Specific OEM grades are not publicly stated; this is a hypothesis from general industry practice.
2. **Demand growth to 2030**: No casing-specific forecast found. Demand follows heavy-duty turbine output, which the OEMs are ramping several-fold from 2024. Exact multiple unknown. (The search result states GE Vernova had 116 GW of gas turbine capacity under contract at end of Q2 2026. The map record cites a 122 GW backlog plus reservations. Each turbine needs one casing set, so casing demand tracks turbine shipments with no casing-specific number.) [hypothesis] <https://www.utilitydive.com/news/mitsubishi-gas-turbine-manufacturing-capacity-expansion-supply-demand/759371/>
3. **Makers**: 10 makers: 8 keep_flagged, 2 not_checked; listed: Howmet Aerospace Inc. (NYSE:HWM), Guizhou Hangyu Technology Development Co., Ltd. (Shanghai STAR Market:688239), Guizhou Hangyu Technology (SSE STAR:688239), Wuxi Paike New Materials (SSE:605123), Doosan Enerbility (KRX:034020), Korea Cast Iron Pipe Industry (public)
4. **Capacity**: Unknown. No sourced figure for global heavy casting or fabrication capacity for gas turbine casings. (No company or industry source found in this pass.) [unknown]
5. **Capacity expansions**: Mitsubishi Heavy Industries (Mitsubishi Power); $490M expansion of Savannah Machinery Works, Georgia, adding machining capacity for turbine parts; announced Oct 2026 per search snippet. Not confirmed as casings, but machining of large parts is a casing bottleneck.; adds Described as doubling the plant; no unit given; capex $490M; 2026; announced [hypothesis] <https://www.credenceresearch.com/news/mitsubishi-power-490-million-savannah-gas-turbine-plant-expansion>; Doncasters (DPC Holdings, NYSE:DPC); Three-year program at Bochum, Germany to expand DS furnace and large coremaking capacity for large IGT castings. These are blades/vanes, not casings. Listed for context only.; adds unknown; capex $52M; 2025-2027; under_construction [hypothesis] <https://www.doncasters.com/news/doncasters-announces-52-million-investment-in-bochum-manufacturing-facility>
6. **Qualification and lead times**: OEM drawing approval, first-article inspection, material test and non-destructive testing (radiography, ultrasonic, magnetic particle) of heavy sections, foundry audit, and large-machine-tool capability. Hypothesis from general practice; no source found.; lead time Unknown. The map record notes no casing-specific lead time was found. New foundry qualification likely takes 1-3 years (hypothesis). [hypothesis]
7. **Substitutes**: Welded plate fabrications in place of castings: Moderate. It needs OEM redesign and weld qualification, but it widens the supplier base to heavy fabricators such as Broadwind (Industrial Solutions does light fabrication for the CC gas turbine market per its 10-Q). [hypothesis]; Forged or seamless rolled rings for ring-shaped sections: Feasible for rings only, not for large complex casing halves. [hypothesis]; Ductile iron versus steel casting for cooler compressor casings: Already used by OEMs where the temperature allows. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Trade press says turbine plant capacity is constrained by large castings and forgings from a very limited supplier base (from the map record). No casing-specific shortage, price or lead-time data found. [hypothesis] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>; Pricing: A Korean cast-steel maker, Korea Cast Iron Pipe Industry, is said to benefit from Doosan Enerbility's gas turbine growth through demand for large cast steel parts including turbine casings. Not confirmed from a primary source. [hypothesis] <https://view.asiae.co.kr/en/article/2026061110161765606>
9. **Inputs (suppliers to the makers)**: Very large steel ingots, castings and forgings (100+ tonne pieces) (component; constrained: yes); Seamless rolled rings (superalloy, titanium, steel) (component; constrained: unknown); Steel scrap, Cr-Mo ferroalloys and foundry sand (raw_material; constrained: no; terminal: Commodity raw materials.)
10. **Expansion equipment**: Very large vertical lathes, boring mills and heat-treat furnaces (equipment; constrained: unknown); Heavy forging presses, manipulators, ring-rolling mills (equipment; constrained: unknown)

### L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) (`combustion-hardware`)

Claims by class: verified 2, hypothesis 7, unknown 1 | priority medium

1. **Product**: Combustor liners and transition pieces (formed, welded, TBC-coated nickel/cobalt sheet, Hastelloy X / Haynes 230 / Nimonic 263 class), cast or additively built fuel nozzles and dry-low-NOx premixers, caps and flow sleeves. OEM-specific engineered parts per frame (F/H/J class, aeroderivative, mid-size).
2. **Demand growth to 2030**: No part-specific figure found. Proxy: OEM turbine production capacity expected to rise roughly 30% by 2030, and the installed base that generates replacement demand keeps growing. (S&P Global estimate via web search snippet; combustion consumables follow new-unit shipments and fleet hours.) [hypothesis] <https://www.spglobal.com/energy/en/news-research/blog/electric-power/082526-global-gas-turbine-demand-enters-new-growth-cycle>
3. **Makers**: 11 makers: 1 keep, 8 keep_flagged, 2 not_checked; listed: Woodward, Inc. (NASDAQ:WWD), Azad Engineering Ltd (NSE/BSE:AZAD), DPC Holdings PLC (Doncasters) (NYSE:DPC), Parker Hannifin Corp (NYSE:PH), Hanwha Aerospace (PSM) (KRX:012450), Sulzer (SIX:SUN)
4. **Capacity**: Unknown. No maker publishes combustion-part capacity. (Not disclosed; OEMs keep it in house or with contract suppliers.) [unknown]
5. **Capacity expansions**: Ansaldo Energia (private/state-backed, Italy); Genoa factory raised output in 2025 and launched a 2026-2027 capacity growth program (gas turbine overall, not combustion-specific).; announced [hypothesis] <https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/>
6. **Qualification and lead times**: New-unit parts must be qualified by the turbine OEM (drawings, process specs, weld and braze procedure approval, coating spec, flow and emissions testing). Aftermarket copy parts need engine-specific reverse engineering, field validation and customer acceptance; certified welders and brazers required.; lead time Not found. Hypothesis: 12-24 months for new OEM supplier approval; months for aftermarket copy parts. [hypothesis]
7. **Substitutes**: Aftermarket and repair-shop liners, transition pieces and nozzles (Sulzer, EthosEnergy, Chromalloy, PSM and others): Moderate to high for the installed fleet; limited for the newest H/J-class units that are OEM-controlled. [hypothesis]; Repair and recoat of used hardware instead of new parts: High for liners and transition pieces for a limited number of cycles; nozzles are repaired by re-machining. [hypothesis]; Additive manufacturing of fuel nozzles in place of cast and brazed assemblies: Already used by OEMs; reduces part count rather than replacing the supplier base. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Woodward reports power generation sales increased in FY2026 mainly because of higher data center demand for base and backup power. [verified] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>; Shortage: Aftermarket price inflation and tight spring 2026 outage season for gas turbine parts reported by PSM (Hanwha). Not opened. [hypothesis] <https://blog.psm.com/blog/gas-turbine-prices-up-195.-heres-what-it-means-for-your-maintenance>; Pricing: Woodward cites price realization in its results (defense services text); no combustion-specific price increase found. [verified] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
9. **Inputs (suppliers to the makers)**: Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) (material; constrained: yes); Thermal barrier coatings for liners (process; constrained: unknown); Certified welders and brazers (labor) (service; constrained: yes; terminal: Labor skill pool)
10. **Expansion equipment**: Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles (equipment; constrained: unknown); Vacuum heat-treatment, solutioning and brazing furnaces (equipment; constrained: unknown)

### L2 Compressor blades and vanes (`compressor-airfoils`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Forged or bar-machined 12Cr martensitic stainless steel and titanium compressor rotating blades and stationary vanes, finish-machined, 14-18 stages per turbine, to OEM drawings and material specifications.
2. **Demand growth to 2030**: Roughly proportional to gas turbine output; OEM slots are sold into 2030-2031 per the map record. No airfoil-specific forecast found. (Inferred from the map record; no dedicated source found.) [hypothesis]
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Azad Engineering Ltd (NSE/BSE:AZAD), PCC (Precision Castparts) (subsidiary), DPC Holdings (Doncasters) (NYSE:DPC), Hanwha Aerospace (KRX:012450)
4. **Capacity**: Unknown. No global or maker-level capacity figure found. (Not found via SEC search or the single web search.) [unknown]
5. **Capacity expansions**: Azad Engineering; Lean manufacturing facility at Tunikibollaram, Hyderabad, to meet capacity commitments to GE Vernova Steam Power Services; completed [hypothesis] <https://www.outlookbusiness.com/corporate/azad-engineering-inks-54-million-pact-with-ge-vernovas-steam-power-services>
6. **Qualification and lead times**: OEM-specific drawing, material and process qualification (forging, machining, surface finish, fatigue and inspection) with first-article approval. Typically many months to years; not verified from a source.; lead time unknown [hypothesis]
7. **Substitutes**: OEM in-house machining or other qualified forgers and machiners: Moderate: several qualified suppliers per OEM per the map record [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Azad signed long-term supply agreements with GE Vernova: about USD 112M (Jan 2025) for rotating and stationary gas turbine airfoils, and about USD 53.5M (May 2025, 6 years) for stationary airfoils for steam and other power systems [hypothesis] <https://powerline.net.in/2025/01/20/azad-engineering-signs-supply-agreement-with-ge-vernova-international-for-112-million/>
9. **Inputs (suppliers to the makers)**: 12Cr stainless and titanium bar and billet (material; constrained: unknown; terminal: Commodity-like specialty steel and titanium mill product)
10. **Expansion equipment**: Forging presses and ring mills (equipment; constrained: unknown); 5-axis machining centres (equipment; constrained: unknown)

### L2 Gas turbine package content: supply chain kitting, piping, light fabrication (`gt-package-kitting`)

Claims by class: verified 1, calculated 1, hypothesis 2, unknown 1 | priority low

1. **Product**: Kits of piping, fittings, valves, fasteners and light fabricated steel parts, delivered to the OEM's assembly line so a gas turbine package or combined-cycle balance-of-plant can be built. Carbon and alloy steel pipe spools, small skids and frames, and bagged and tagged hardware per OEM drawing and bill of materials (form: kits, sub-assemblies, welded fabrications).
2. **Demand growth to 2030**: Unknown as a market figure. Demand tracks OEM gas turbine shipments, which the map reports as slot-sold into 2030-2031. Broadwind Industrial Solutions revenue rose from $20.9M to $32.8M for nine months 2025 vs 2026 (+57%), and orders rose 42% year on year in Q3 2026 on new gas turbine projects. (32,828 / 20,882 = 1.57 using Broadwind 10-Q figures ($ thousands). No third-party market forecast was found.) [calculated] <https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Broadwind, Inc. (Broadwind Industrial Solutions, LLC) (NASDAQ:BWEN)
4. **Capacity**: Unknown. No total or per-maker capacity figures found; this is service capacity (labor, floor space, welders), not a measured unit capacity. (Not disclosed in the sources checked.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM supplier approval (quality system such as ISO 9001, welding procedure and welder qualification, material traceability and inspection documentation, ERP/inventory integration with the OEM). No specialised product certification found.; lead time Weeks to months to onboard; a hypothesis, not sourced. [hypothesis]
7. **Substitutes**: OEM in-house kitting, or switching to another regional fabricator or distributor: Easy to moderate; many shops have the equipment. Switching cost is mainly qualification and bill-of-materials knowledge. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found. Broadwind describes demand pull (new gas turbine projects, Industrial Solutions orders +42% YoY) but no allocation, price increases or long-term agreements were found for kitting. [verified] <https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm>
9. **Inputs (suppliers to the makers)**: Carbon and alloy steel pipe, fittings, flanges and valves (component; constrained: no; terminal: Commodity steel products, not worth decomposing for this part); Steel plate, sections and fasteners for light fabrication (raw_material; constrained: no; terminal: Commodity raw material)
10. **Expansion equipment**: Welding, cutting and inspection equipment and certified welders (equipment; constrained: unknown; terminal: Standard shop equipment)

### L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished (`hot-section-airfoils`)

Claims by class: verified 2, hypothesis 13, unknown 1 | priority high

1. **Product**: Finished, cooled and coated nickel-superalloy turbine blades (rotating, called buckets by GE) and vanes (stationary, called nozzles) for the first 3-4 turbine stages of industrial gas turbines: single-crystal (SX), directionally solidified (DS) or equiaxed investment castings with internal cooling passages, machined, cooling holes drilled, then bond coat plus ceramic thermal barrier coating.
2. **Demand growth to 2030**: Strong, unquantified for blades alone. Howmet says its IGT business could roughly double revenue to about $2B in 3-5 years. Turbine OEM customers say 2031 is sold out. (Press coverage of Howmet statements, seen only as search snippets. DPC's 10-Q states that electricity demand the grid cannot meet is raising demand for gas turbines and IGT parts. No independent unit forecast to 2030 found.) [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>
3. **Makers**: 14 makers: 3 keep, 7 keep_flagged, 4 not_checked; listed: Howmet Aerospace (NYSE:HWM), PCC Airfoils (Precision Castparts Corp.) (NYSE:BRK-B), DPC Holdings PLC (Doncasters) (NYSE:DPC), Jiangsu/Anhui Yingliu Electromechanical (Anhui Yingliu) (SSE:603308), Azad Engineering (NSE/BSE:AZAD), Anhui Yingliu Electromechanical Co. (Yingliu) (SSE:603308)
4. **Capacity**: Unknown. No maker publishes blade or vane output in units. Howmet holds more than 50% of IGT blades, and its customers' capacity through 2031 is reported sold out. (Capacity appears only through expansion projects and sold-out statements.) [unknown] <https://www.fool.com/earnings/call-transcripts/2026/08/13/howmet-aerospace-hwm-q2-2026-earnings-call-transcript/>
5. **Capacity expansions**: Howmet Aerospace; Superalloy foundry expansion at Wichita Falls, Texas (blades, airfoils and vanes for gas turbines), with a $5.275M city incentive package.; capex about $70M per map record (not re-verified); construction could begin as early as February (2026 per snippet); announced [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; Howmet Aerospace; Ceramic-core plant expansion in Morristown, Tennessee. Reuters reported five plants being built or expanded.; started Q2 2025; under_construction [hypothesis] <https://www.fool.com/earnings/call-transcripts/2026/08/13/howmet-aerospace-hwm-q2-2026-earnings-call-transcript/>; Doncasters (DPC Holdings); US$52M investment at Bochum, Germany to make the largest IGT castings: new hall by end-2026, automated shell line mid-2027, programme through 2028.; capex $52M; 2026-2028; under_construction [hypothesis] <https://www.doncasters.com/news/doncasters-announces-52-million-investment-in-bochum-manufacturing-facility>; Doncasters (DPC Holdings); Greenfield superalloy facility in Auburn, Alabama under construction (Argus reports $50M). Of DPC's $62.4M unspent capex commitments at 2026-09-27, $31.2M is the Bochum project.; capex $50M per Argus (hypothesis). $31.2M Bochum commitment outstanding (verified); under construction as of 2026-09-27; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; GKN Aerospace (Melrose); Investing in its foundry TPC Components after a 2025 acquisition, to strengthen in-house superalloy castings (jet-led, IGT not confirmed).; unknown [hypothesis] <https://www.doncasters.com/?p=11803>
6. **Qualification and lead times**: The turbine maker (GE Vernova, Siemens Energy, MHI, Ansaldo and others) qualifies each part number: alloy chemistry, casting process and furnace, ceramic core system, inspection (X-ray, CT, grain etch), mechanical testing and coating. Each design is OEM specific. A foundry typically needs a long-term agreement and tooling investment before approval.; lead time OEM part qualification 1-3 years. New casting furnaces and core plants take about 2 years from order to capacity. [hypothesis] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>
7. **Substitutes**: Repair and refurbishment of used blades and vanes (Chromalloy, Sulzer, OEM service shops, PSM) to stretch supply: Partial and real. Reuse cycles are limited, and repair needs the same coating and welding capacity that is also short. [hypothesis]; Ceramic matrix composite (CMC) hot-section parts: Low in IGTs for now. Mainly jet engines and a few advanced classes. Does not remove the need for metal blades and vanes. [hypothesis]; Captive foundries by OEMs or entrants (MHI in-house, GE/CPP acquisition, SpaceX Bastrop): Takes years and still depends on the same furnaces, cores and alloys. Not near-term relief. [hypothesis]; Different power equipment: reciprocating gensets, fuel cells: Avoids the part but is a different product with different cost, size and delivery. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Howmet says customers' 2031 capacity is sold out and 2032 will likely sell out soon. It is building or expanding about five plants, including Wichita Falls (foundry) and Morristown (ceramic cores). (2026-08-13) [hypothesis] <https://www.fool.com/earnings/call-transcripts/2026/08/13/howmet-aerospace-hwm-q2-2026-earnings-call-transcript/>; Shortage: DPC signed a minimum 10-year contract with an IGT OEM for a defined portfolio of blades and vanes each year, its fifth and largest strategic partnership. Long-term agreements of this kind indicate tight supply. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; Shortage: Azad Engineering signed an 8-year long-term contract and pricing agreement with MHI as single-source supplier of hot-section nozzle vane segments. Combined MHI contracts are about $156M (INR 1,387 crore). (2026-03) [hypothesis] <https://www.angelone.in/news/stocks/azad-engineering-share-price-surges-over-2-signs-8-year-contract-with-mitsubishi-heavy-industries>; Pricing: Multi-year contract and pricing agreements (Azad-MHI 8 years, DPC 10 years) show suppliers are getting multi-year volume and price visibility. No explicit price-increase percentage found. (2026-03) [hypothesis] <https://www.angelone.in/news/stocks/azad-engineering-share-price-surges-over-2-signs-8-year-contract-with-mitsubishi-heavy-industries>
9. **Inputs (suppliers to the makers)**: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings (component; constrained: yes); Ceramic cores and investment shell systems (component; constrained: yes); Superalloy master alloy / VIM remelt ingot (material; constrained: unknown); Rhenium (and hafnium, cobalt, tantalum, tungsten) (raw_material; constrained: unknown; terminal: Raw material.); Thermal barrier and bond coatings (MCrAlY, TBC) (process; constrained: unknown); Airfoil machining: grinding, cooling-hole EDM/laser drilling, ECM (process; constrained: unknown)
10. **Expansion equipment**: Vacuum induction melting and DS/SX investment casting furnaces (equipment; constrained: yes); Ceramic core injection tooling and 3D-printed cores (equipment; constrained: yes); Electron-beam PVD and thermal-spray coaters (equipment; constrained: unknown); CT, X-ray and non-destructive inspection (equipment; constrained: unknown)
- Import warning: hot-section-airfoils.maker DPC Holdings PLC (Doncasters).agreements[0]: class 'supply' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control (`inlet-exhaust-emissions`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Per turbine: inlet filter house (multi-stage filters, weather hoods, anti-icing or cooling), exhaust ducting, diffuser, stack, inlet and exhaust silencers, CO oxidation catalyst and SCR catalyst modules with ammonia injection grid. Carbon or stainless steel plate fabrications plus ceramic honeycomb catalysts.
2. **Demand growth to 2030**: Tracks new gas turbine installations. GE Vernova reported gas turbine reservations plus backlog of about 100 GW (Q1 2026, up from 83 GW). Proxy: CECO Q2 2026 orders $798.5M (+191%), backlog $1,819.1M (+164%). No source-stated 2030 market size verified. (Proxy from OEM backlog and one supplier's orders; not a market forecast.) [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/ge-vernovas-global-natural-gas-turbine-reservations-and-order-backlog-grows-to-100-gw--356705>
3. **Makers**: 8 makers: 2 keep, 4 keep_flagged, 2 not_checked; listed: CECO Environmental Corp. (NASDAQ:CECO), Donaldson Company (NYSE:DCI), Nederman Holding (Nederman Pneumafil) (Nasdaq Stockholm:NMAN), The Environmental Group Ltd (Baltec) (ASX:EGL), AAF International (subsidiary), Parker-Hannifin (filtration) (NYSE:PH)
4. **Capacity**: Unknown. No global or per-maker capacity figure found. (Map record estimates 10-20 fabricators and catalyst makers globally; constraint is shop and catalyst-line capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Designs must be approved by the turbine OEM (inlet pressure drop, filter efficiency, acoustic and exhaust back-pressure limits) and meet permit emission limits (EPA NSPS requires SCR for large high-utilization turbines per utility 10-Ks). Catalyst needs performance guarantees (NOx, ammonia slip, pressure drop). Welding and pressure-code certifications for fabricators.; lead time Not verified; map record cites catalyst lead times and shop capacity as the pinch. Hypothesis: catalyst and large exhaust systems are the long items, many months. [hypothesis] <https://www.camfil.com/en/about-us/we-are-camfil/our-offering/power-systems>
7. **Substitutes**: Dry low-NOx combustors reduce but do not eliminate the need for SCR: Partial; permits for large units still require SCR/CO [hypothesis]; Onsite units run without controls (xAI Memphis case): Legally and politically risky; permitting pressure rising [hypothesis]; Alternative fabricators for steelwork; other filter brands: High for steelwork and filters, low for catalyst [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CECO booked ~$300M largest single order in its history in Q1 2026 for natural gas power generation; Q2 2026 orders +191% and backlog $1.82B. [verified] <https://www.barchart.com/story/news/3752312/ceco-environmental-reports-second-quarter-2026-results>
9. **Inputs (suppliers to the makers)**: SCR and CO oxidation catalyst honeycomb modules (titania-vanadia, precious metal coated) (component; constrained: unknown); Heavy carbon and stainless steel plate (material; constrained: no; terminal: Commodity steel); Filter media (synthetic, glass fibre, PTFE membrane) (material; constrained: unknown); Aqueous ammonia and urea reagent systems (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Ceramic honeycomb extrusion, drying and calcining lines (equipment; constrained: unknown)

### L2 Load gearboxes and high-speed precision reduction gearing (`precision-gearing`)

Claims by class: management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Epicyclic or parallel-shaft reduction gearbox taking turbine output speed (roughly 5,000-15,000 rpm) down to 1,500/1,800 rpm generator speed; carburized, precision-ground alloy-steel gear sets (high AGMA/ISO accuracy grade), API 613/677-style special-purpose gear units for about 5-60 MW, with tilting-pad bearings and lube system; sold as complete gear units or as precision machined gear components.
2. **Demand growth to 2030**: Unknown as a number. Demand follows aeroderivative and mid-size turbine orders for behind-the-meter data center power; no gearbox-specific forecast found. (Broadwind Q3 2026 10-Q: Gearing orders fell 38% y/y only because a significant power generation order from a leading gas turbine OEM in the prior year did not recur (lumpy but shows demand). Web search: global gas turbine backlog about 110 GW vs 60-70 GW annual capacity.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm>
3. **Makers**: 13 makers: 1 keep, 7 keep_flagged, 5 not_checked; listed: Broadwind, Inc. (Brad Foote Gear Works) (NASDAQ:BWEN), RENK Group AG (XETRA:R3NK), Timken (Philadelphia Gear) (NYSE:TKR), Regal Rexnord (Altra gearing brands) (NYSE:RRX), Kawasaki Heavy Industries (TSE:7012), Sumitomo Heavy Industries (TSE:6302)
4. **Capacity**: Unknown; no total or per-maker gear capacity published. RENK says it will more than triple annual transmission output in Germany to above 2,000 units by 2030 (mostly defense/marine transmissions, not turbine gearboxes). (Only RENK's group-level figure found, via press.) [unknown] <https://defence-industry.eu/renk-plans-to-more-than-triple-transmission-output-above-2000-units-by-2030-investing-up-to-e325-million-across-germany/>
5. **Capacity expansions**: RENK Group; Expansion of gearbox production at Rheine plus up to EUR 325 million across Germany by 2028 to more than triple transmission output by 2030; adds transmissions above 2,000 units per year by 2030; capex up to EUR 325 million (group, mostly defense/industrial); through 2028-2030; announced [management_projection] <https://defence-industry.eu/renk-plans-to-more-than-triple-transmission-output-above-2000-units-by-2030-investing-up-to-e325-million-across-germany/>
6. **Qualification and lead times**: OEM supplier qualification and first-article/back-to-back testing; precision gear grinding and balancing; API 613/677 conformance and string testing for special-purpose gear units; typical lead time for new units on the order of 12-18 months (hypothesis).; lead time about 12-18 months (hypothesis) [hypothesis]
7. **Substitutes**: Other qualified gear houses (RENK, Flender, Voith, Timken/Philadelphia Gear, David Brown Santasalo, Allen Gears): Moderate: several qualified houses globally, but switching needs OEM requalification. [hypothesis]; Direct-drive turbines with generators running at turbine speed via power electronics, or grid-speed (3,000/3,600 rpm) small turbines that skip the gearbox: Possible for some designs but not a drop-in swap for existing mid-size frames. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No gearbox-specific shortage or price-increase evidence found; the gas turbine market itself is tight (backlog about 110 GW vs 60-70 GW/yr capacity) and a search result says RENK supplies the mechanics between turbine and generator for data center turbines. [hypothesis] <https://www.drweb.de/renk-gasturbinen-ki-rechenzentren/>
9. **Inputs (suppliers to the makers)**: Carburizing-grade alloy steel gear forgings and bars (e.g. 18CrNiMo7-6, 9310, AISI 4320) (material; constrained: unknown); Carburizing and heat treatment furnaces and service (process; constrained: unknown; terminal: Mature commodity process)
10. **Expansion equipment**: Large CNC gear grinding machines and gear inspection equipment (equipment; constrained: unknown)

### L2 Rotor wheels, discs, spacers and shafts (finished) (`rotor-wheels-discs-shafts`)

Claims by class: verified 1, hypothesis 10, unknown 1 | priority high

1. **Product**: Finished, machined rotor parts: compressor and turbine wheels/discs, spacers, tie bolts and shafts. Hot turbine discs of large-frame units use Alloy 706/718 nickel-iron/nickel superalloy; compressor discs and shafts use NiCrMoV / 12Cr / 3.5NiCrMoV steels. Supplied as heat-treated, ultrasonically inspected, machined forgings from VIM+ESR/VAR (superalloy) or ESR/VAR (steel) ingot, to OEM-certified drawings. Aeroderivative units reuse jet-engine disc grades (718, Waspaloy, some powder metal). Grades and forms are engineering knowledge, not read in a filing (hypothesis).
2. **Demand growth to 2030**: No part-level figure found. Demand tracks large and medium gas turbine output: OEM slot reservations run into 2030-2031 and OEMs are roughly doubling or adding 40%+ output (MHI doubling capacity vs 2024; Siemens Energy adding ~15 large units in 2027 on a ~35 base). Replacement/life-extension rotor demand adds on top. (Derived from OEM capacity statements in a web-search summary; no primary source opened. Rotors scale roughly 1:1 with units shipped.) [hypothesis] <https://www.utilitydive.com/news/siemens-gas-turbine-backlog-nears-70-gw-as-company-expands-manufacturing/827390/>
3. **Makers**: 21 makers: 2 keep, 14 keep_flagged, 5 not_checked; listed: PCC (Wyman-Gordon / PCC Forged Products) (subsidiary), ATI Inc. (NYSE:ATI), PCC Wyman-Gordon (Precision Castparts) (subsidiary), SIFCO Industries (NYSE American:SIF), Crawford United (Komtek Forge) (OTC:CRAWA), Howmet Aerospace (NYSE:HWM)
4. **Capacity**: Unknown. No published worldwide count of qualified large-rotor forging lines or tonnage. Qualitative: only a handful of facilities worldwide can make and service these rotors. (No maker discloses rotor-wheel capacity; web summary says only a handful of facilities have the equipment.) [unknown] <https://about.bnef.com/insights/industry-and-buildings/global-gas-turbine-manufacturing-outlook-crunch-for-now/>
5. **Capacity expansions**: PTC Industries (NSE:PTCIL); 4,500/5,100 t open-die press commissioned 2026 (from map record); completed [hypothesis] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526452412/brka-20260930.htm>; Japan Steel Works (TSE:5631); Muroran forging manipulator and remelting expansion (from map record); unknown [hypothesis] <https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article>
6. **Qualification and lead times**: OEM-specific approval of alloy, ingot size, melt route (VIM+ESR/VAR), forging reduction ratio, grain size, heat treatment, ultrasonic and mechanical test results, with first-article rotor tests and typically spin or engine validation. Aerospace-type process approvals (Nadcap) help but do not replace OEM approval. Third-party 7FA/7EA rotors need reverse-engineering and operator acceptance.; lead time 2-3 years for wheel forgings (map record); superalloy forgings for life extension carry multi-year lead times (web summary) [hypothesis] <https://www.industrialsage.com/gas-turbine-manufacturing-capacity-bottleneck/>
7. **Substitutes**: Rotor life extension and refurbishment (MD&A, EthosEnergy, OEM repair) to avoid new wheels: Only near-term relief; limited by remaining life and the same forging supply for replacement discs [hypothesis]; Alternative-source 7FA/7EA rotors from MD&A: Works for older fleets only; not for new HA-class or new-build units [hypothesis]; Different alloy or forging route: Very hard: certified per design, re-qualification takes years [hypothesis]; Reciprocating engine gensets instead of turbines: Avoids the part entirely for small on-site loads (see recip-gas-gensets) but not for grid-scale [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Wheel forgings take 2-3 years; 7FA fleet rotor life limits add replacement demand (map record, not independently verified) [hypothesis] <https://www.industrialsage.com/gas-turbine-manufacturing-capacity-bottleneck/>; Shortage: Pratt & Whitney investing $200M in forging capacity in Georgia and Howmet adding capacity as gas turbine demand rises, evidence of tight forging supply [hypothesis] <https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article>; Pricing: Berkshire Hathaway (PCC) reports higher sales of aerospace and industrial gas turbine products for power, driven by strong demand and higher prices, partly pass-through of raw material costs [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526452412/brka-20260930.htm>
9. **Inputs (suppliers to the makers)**: Large superalloy and alloy-steel rotor forgings (component; constrained: yes); Superalloy master alloy / VIM remelt ingot (material; constrained: yes); Rotor life extension and repair shops (service; constrained: yes)
10. **Expansion equipment**: Heavy forging presses, manipulators and ring mills (equipment; constrained: yes); VIM/VAR/ESR furnaces (equipment; constrained: unknown)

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

### L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal (`chromium-metal-vacuum-grade`)

Claims by class: management_projection 2, hypothesis 5, unknown 2 | priority medium

1. **Product**: Chromium metal, minimum 99.0 to 99.8 percent Cr, with low nitrogen, sulfur, oxygen, hydrogen and iron. It comes as aluminothermic lump or granule (often vacuum-degassed), or as electrolytic flake or plate (often de-hydrogenated). Specifications such as ASTM B 540 grades and OEM or melter purchasing specs apply. The alloying-grade form is lump or crushed metal. MCrAlY powder makers and CuCr contact makers also use powder or crushed metal.
2. **Demand growth to 2030**: Unknown. Demand is tied to superalloy melt volume (cast and wrought turbine alloys), MCrAlY powders and CuCr contacts. The chromium metal share is small in tonnes against stainless-steel chromium use. No specific growth figure was found. (No source found. The one web search returned only market-research page titles, none of which was opened.) [unknown]
3. **Makers**: 5 makers: 5 not_checked; listed: AMG Chrome (AMG Critical Materials) (Euronext Amsterdam:AMG)
4. **Capacity**: Unknown. No verified total or by-maker capacity found. (The single web search gave no tonnage. A search snippet said AMG Chrome was adding a vacuum degassing furnace, online in Q2 2025, with no tonnage. A price report snippet said high-purity capacity is a tighter bottleneck than ore supply. Neither source was opened.) [unknown] <https://www.asianmetal.com/news/2301286/Chrome-Industry-Annual-Report-2025>
5. **Capacity expansions**: AMG Critical Materials (AMG Chrome); Vacuum degassing furnace to expand output of second-step degassed high-purity chromium metal, stated as online in Q2 2025 per a search snippet; adds Unknown; capex Unknown; Q2 2025 (planned); unknown [management_projection] <https://www.asianmetal.com/news/2301286/Chrome-Industry-Annual-Report-2025>; Outokumpu Oyj (Finland, Nasdaq Helsinki:OUT1V); Pilot plant in New Hampshire for high-purity chromium metal and enriched ferrochromium, about 45 million USD, per a search snippet; adds Pilot scale; capex About 45 million USD (snippet); Unknown; announced [management_projection] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-chromium.pdf>
6. **Qualification and lead times**: Chemical limits on N, S, O, H, Pb, Bi, Sn and Zn at ppm level. Melters (VIM and VAR) and OEMs approve each source, and a change of chromium source is a change to the alloy's approved raw-material list. Hypothesis from general industry knowledge.; lead time Unknown. Likely 6 to 18 months for melt trials and OEM approval (hypothesis). [hypothesis]
7. **Substitutes**: Ferrochrome, including low-carbon grades: Not acceptable for superalloys because iron, nitrogen and carbon are too high. It is used in stainless steel only. [hypothesis]; Recycled superalloy revert (scrap) supplying part of the chromium: Partial only. Revert already supplies a large share of the charge, but virgin Cr is still needed for chemistry adjustment. [hypothesis]; Chromium from other grades of metal (electrolytic versus aluminothermic): Possible after qualification. Each route has different impurities. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A search snippet said production capacity for high-purity chromium is a tighter bottleneck than raw ore supply. The page was not opened. [hypothesis] <https://www.asianmetal.com/news/2301286/Chrome-Industry-Annual-Report-2025>
9. **Inputs (suppliers to the makers)**: Chromium oxide (Cr2O3) from chromite ore (chemical; constrained: unknown; terminal: Mined raw material and basic chemical); Aluminum powder/granules for thermite reduction (raw_material; constrained: no; terminal: Commodity)
10. **Expansion equipment**: Vacuum degassing and de-hydrogenation furnaces (equipment; constrained: unknown); Chromium electrolysis cells and chromic acid or chrome alum solution plant (equipment; constrained: unknown)

### L3 Ceramic matrix composites (SiC/SiC) for hot-section parts (`cmc-components`)

Claims by class: hypothesis 5, unknown 1 | priority low

1. **Product**: SiC fibre-reinforced SiC CMC shrouds, nozzles/vanes and combustor liners: low-oxygen SiC fibre (Hi-Nicalon Type S class), BN interphase, CVI and/or melt-infiltrated SiC matrix, environmental barrier coating on top; net-shape parts qualified to engine-maker specifications.
2. **Demand growth to 2030**: Strong growth driven by aero engines; not quantified for industrial gas turbines. GE said in 2016 CMC demand would grow tenfold in a decade. (Only a 2016 GE press release seen as a search snippet; no 2025-26 figure found. Power-turbine CMC use is not confirmed in current filings I read.) [hypothesis] <https://www.geaerospace.com/news/press-releases/other-news-information/ge-aviation-build-unique-materials-factories>
3. **Makers**: 9 makers: 1 keep, 7 keep_flagged, 1 not_checked; listed: GE Aerospace (NYSE:GE), Safran (Safran Ceramics) (EPA:SAF), Nippon Carbon Co., Ltd. (TSE:5302), UBE Corporation (TSE:4208), Rolls-Royce Holdings (LSE:RR.), Precision Castparts (PCC) (subsidiary)
4. **Capacity**: unknown (No published tonnage or part-count capacity found. Fibre capacity is held by NGS Advanced Fibers (Japan; Nippon Carbon 50%, GE 25%, Safran 25%) and GE's Huntsville fibre plant, both captive to aero engines.) [unknown]
5. **Capacity expansions**: GE Aerospace; Huntsville, Alabama SiC fibre plant and CMC tape plant (original $200M+ programme); later expansions unverified; 2015-2018 original; 2024-26 not found; unknown [hypothesis] <https://compositesworld.com/news/ge-aviations-opens-cmc-facility-in-alabama>
6. **Qualification and lead times**: Fibre lot certification, interphase/matrix process control, mechanical and oxidation/steam-recession testing, environmental barrier coating qualification, then engine-programme certification of each part. Hypothesis: multi-year for a new entrant.; lead time unknown (CVI cycles last weeks; hypothesis) [hypothesis]
7. **Substitutes**: Nickel superalloy blades/vanes with film cooling and thermal barrier coatings (incumbent): Fully feasible today; the incumbent for all current land-based gas turbines. [hypothesis]; Oxide/oxide CMC or C/SiC for cooler parts such as liners: Partial; lower temperature capability. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface (material; constrained: yes); Methyltrichlorosilane and other silane precursors (chemical; constrained: unknown; terminal: Commodity chemical); Thermal barrier, bond and environmental barrier coatings (process; constrained: unknown)
10. **Expansion equipment**: CVI/CVD furnaces for CMC and fibre coating (equipment; constrained: unknown)

### L3 Cobalt (superalloy grade) (`cobalt`)

Claims by class: management_projection 2, hypothesis 7 | priority medium

1. **Product**: Refined cobalt metal (electrolytic cathode, rounds or broken cathode, about 99.8% Co or better, low sulfur/carbon/trace elements for vacuum melting) used as VIM charge in nickel superalloys and cobalt-base vane alloys, and as feed for NiCoCrAlY bond-coat powders
2. **Demand growth to 2030**: Unknown for superalloy cobalt specifically; follows turbine and aero-engine builds. Total cobalt demand is driven mostly by batteries. (No primary source read in this pass.) [hypothesis]
3. **Makers**: 11 makers: 1 keep, 7 keep_flagged, 3 not_checked; listed: Vale Base Metals (Vale S.A.) (NYSE:VALE), Glencore (LSE:GLEN), CMOC Group (HKEX / SSE:3993.HK / 603993.SS), Umicore (Euronext Brussels:UMI), Sumitomo Metal Mining (TSE:5713), Sherritt International (TSX:S)
4. **Capacity**: Not quantified. Vale 2025 refined output: 973 t cobalt metal (Port Colborne) plus 2,266 t cobalt rounds (Long Harbour). DRC export quota reported at 96,600 t/yr for 2026-27 by S&P; other reports say 87,000 t (2026) and 65,250 t (2027). (Vale figures from its 2025 20-F; quota figures from search snippets not opened, so conflicting.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm>
5. **Capacity expansions**: Electra Battery Materials (NASDAQ:ELBM); Cobalt refinery expansion in Ontario producing cobalt sulfate from hydroxide (battery chemical focus, not superalloy metal).; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1907184/000117184326007872/exh_991.htm>; Chilean Cobalt Corp (COBA) with Glencore offtake; Concentrate to be processed into cobalt hydroxide/intermediates at US Strategic Metals (Missouri).; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1727255/000168316825001251/chilean_ex9901.htm>
6. **Qualification and lead times**: Alloy melters qualify cobalt lots to chemistry specs (low S, C, Pb, Bi, Se, Te etc.) and OEM-approved melt sources. Commodity cobalt is not itself OEM-qualified, but melters buy from approved refiners.; lead time Unknown [hypothesis]
7. **Substitutes**: Cobalt-free or low-cobalt nickel superalloys; nickel-iron alloys: Hard in vane alloys (FSX-414, X-40) and bond coats; requalification takes years. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Chinese cobalt sulfate rose over 30% and standard-grade cobalt metal almost 15% in four trading days after the DRC's 23 Nov 2026 export suspension; cobalt metal about twice its level before the first suspension in Feb 2025. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1907184/000117184326007872/exh_991.htm>; Shortage: DRC halted all cobalt exports for about four months from 30 Nov 2026. [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/112326-drc-temporarily-suspends-cobalt-exports>; Pricing: Producers/state hold pricing power through quotas; superalloy buyers are price takers. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1907184/000117184326007872/exh_991.htm>
9. **Inputs (suppliers to the makers)**: Cobalt hydroxide / mixed sulfide intermediates (DRC, Indonesia HPAL) (raw_material; constrained: yes; terminal: Mined by-product of copper and nickel)
10. **Expansion equipment**: Solvent-extraction / electrowinning refinery equipment (equipment; constrained: unknown)
- Import warning: cobalt.shortage_evidence[0]: class 'verified (as stated by the company; price claim itself is third-party)' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) (`combustor-sheet-alloys`)

Claims by class: verified 1, management_projection 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: Cold-rolled sheet, strip and plate in solution-annealed condition: Hastelloy X (UNS N06002, AMS 5536), Haynes 230 (N06230, AMS 5878), Haynes 282 (N07208, precipitation-hardened), Nimonic 263 (N07263, AMS 5872). Typically 0.5-3 mm sheet/coil, certified chemistry, grain size and cleanliness to OEM and AMS specs. Chinese equivalent GH3536 (Hastelloy X).
2. **Demand growth to 2030**: Not quantified for this product. Gas turbine OEM orders and backlogs are sharply up for AI/grid power, so combustion-hardware sheet demand should rise at least in line with turbine builds plus the aftermarket; no figure found. (Inference from turbine order growth in the parent chain; no product-level forecast located.) [hypothesis]
3. **Makers**: 9 makers: 3 keep, 5 keep_flagged, 1 not_checked; listed: Haynes International, Inc. (BME:ACX (parent)), ATI Inc. (NYSE:ATI), VDM Metals GmbH (BME:ACX (parent)), Special Metals Corporation (PCC) (subsidiary), Universal Stainless & Alloy Products (NASDAQ:USAP), Gaona Aero Material (Gangyan / CISRI) (SZSE:300034)
4. **Capacity**: Unknown. No public capacity figure for combustor sheet specifically; Haynes/VDM/Special Metals/ATI do not disclose per-grade sheet capacity. (Not found in SEC search or the single web search.) [unknown]
5. **Capacity expansions**: Acerinox / Haynes (Kokomo, Indiana); About $200M investment over four years in the combined US business, mostly about $170M at Haynes Kokomo (equipment modernisation and capacity increase); adds unknown; capex about $200M; 2024-2028; announced [management_projection] <https://www.businesswire.com/news/home/20241121792639/en/Acerinox-Completes-the-Acquisition-of-Haynes-International>
6. **Qualification and lead times**: Mill and heat-lot approval by each turbine OEM (GE Vernova, Siemens Energy, MHI) to proprietary and AMS specs, plus fabricator process qualification (welding, forming, coatings). Equivalent grades are interchangeable only after OEM drawing change.; lead time Not found; typical specialty sheet lead times of months, and new-mill OEM approval 1-3 years (hypothesis). [hypothesis]
7. **Substitutes**: Equivalent grades from another mill (VDM, Special Metals, ATI, Chinese GH3536 makers): Moderate: metallurgically similar but needs OEM re-approval. [hypothesis]; Ceramic matrix composite liners (GE/Safran in aero engines): Low near term for industrial turbines; cost and maturity. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Competitor set for nickel-based alloys and superalloys at ATI is named as Haynes International and VDM Metals (Acerinox), indicating a concentrated field. [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
9. **Inputs (suppliers to the makers)**: Nickel, cobalt, chromium, molybdenum and tungsten raw metals (raw_material; constrained: unknown; terminal: Raw material); VIM/ESR remelt ingot for sheet (material; constrained: unknown)
10. **Expansion equipment**: VIM, ESR and VAR furnaces (equipment; constrained: unknown); Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip (equipment; constrained: unknown)

### L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings (`generator-retaining-rings`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Forged rotor body (alloy steel such as 26NiCrMoV 14-5 / 3.5NiCrMoV vacuum-degassed) and end retaining rings (18Mn18Cr nitrogen-alloyed austenitic, e.g. Böhler P900 / P2000 or Carpenter Pyromet 18-18 Plus type), cold-expanded to roughly 1,100-1,400 MPa yield, bores and outer diameter machined; per-unit one rotor forging and two rings.
2. **Demand growth to 2030**: Unknown as a number for this part. Demand follows large gas and steam turbine generator orders; OEMs (GE Vernova, Siemens Energy, MHI) have said gas turbine slots are sold out into 2029-2030, implying several-fold higher order rates than 2020-2023. (No filing quantifies generator rotor forging volume. Derived from OEM backlog commentary and a Power Magazine piece noting forging and shop capacity constraints in gas turbines. Not checked against a primary source in this pass.) [hypothesis] <https://www.powermag.com/?p=267451>
3. **Makers**: 14 makers: 10 keep_flagged, 4 not_checked; listed: Japan Steel Works (JSW) (TSE:5631), Doosan Enerbility (KRX:034020), Kobe Steel (TSE:5406), Nippon Steel / Japan Casting & Forging (TSE:5401), Dongfang Electric (including China National Erzhong) (SSE (also HKEX:1072):600875), Shanghai Electric (Shanghai Heavy Machinery Forging) (SSE:601727)
4. **Capacity**: Unknown. No source states worldwide capacity of generator rotor forgings or retaining rings. (SEC full-text search returned 0 hits for generator rotor forgings or retaining rings across make/buy cues; web search found only paid market-report listings.) [unknown]
5. **Capacity expansions**: Ansaldo Energia (private/state-backed); Genoa factory raised output in 2025, with a capacity-growth program for 2026-27 (turbine components, not specific to retaining rings); 2025-2027; announced [hypothesis] <https://www.powermag.com/?p=267451>
6. **Qualification and lead times**: OEM-specific qualification of each forgemaster and each ingot route (melting, ESR, degassing), mechanical and ultrasonic testing, stress-corrosion and magnetic permeability testing for rings; generator OEMs approve forging sources by drawing and process. Typically years to qualify a new source.; lead time Not verified for 2026. Large rotor forgings historically 12-24 months; hypothesis. [hypothesis]
7. **Substitutes**: Older 18Mn5Cr rings: Obsolete; prone to stress-corrosion cracking, being replaced in the installed base. [hypothesis]; Composite or non-metallic retaining rings (fibre-wound): Used in some small machines; not accepted for large turbogenerators. [hypothesis]; Alternative low-alloy magnetic rings with non-magnetic insert: Used in some designs for the centre of the rotor; not a general substitute. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Gas-turbine industry faces constraints on forgings and shop capacity (generic, not generator-specific). [hypothesis] <https://www.powermag.com/?p=267451>
9. **Inputs (suppliers to the makers)**: Large superalloy and alloy-steel rotor forgings (component; constrained: yes); Nitrogen-alloyed 18Mn18Cr remelted (ESR) ingot (material; constrained: unknown)
10. **Expansion equipment**: Heavy forging presses, manipulators, ring-rolling mills (equipment; constrained: yes); Hydraulic cold-expansion mandrels and large vertical lathes for rings (equipment; constrained: unknown; terminal: Specialised in-house tooling at forgemasters; makers unknown.)

### L3 Hafnium (`hafnium`)

Claims by class: verified 2, hypothesis 7 | priority high

1. **Product**: Hafnium metal as crystal bar, sponge or vacuum-melted ingot/chunk, typically 99%+ (alloy-grade, with the zirconium content typically a few percent) and supplied to master-alloy melters; high-purity grades (99.95%) for sputtering/precursors. Grade for superalloy use is set by the alloy maker's specification (hypothesis from industry knowledge).
2. **Demand growth to 2030**: Not quantified from a primary source. Drivers: gas turbine and aero casting growth plus semiconductor high-k and nuclear; supply is the limiting factor rather than demand. (No forecast of hafnium tonnage found; SMM attributes the 2026 price surge to AI chip demand and Chinese export controls.) [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
3. **Makers**: 8 makers: 1 keep, 7 not_checked; listed: ATI Inc. (NYSE:ATI)
4. **Capacity**: Global pure hafnium metal output about 70-75 t/yr from four countries (France, US, China, Russia); no maker split verified. (Argus figure carried in the map record and repeated in search results; not opened. USGS MCS 2026 zirconium-hafnium chapter exists but was not read.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zirconium-hafnium.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hafnium chemistry and residuals (Zr content, oxygen, other trace elements) are written into the superalloy master-alloy specification, so the melter and the casting house must approve each hafnium source. Changing source needs lot-by-lot chemistry checks; changing alloy is far harder. Lead times for a new refiner are not documented; hypothesis: months for supplier approval, years for new refining capacity.; lead time Unknown [hypothesis]
7. **Substitutes**: Lower-hafnium or hafnium-free alloy chemistries (e.g. reduced-Hf CM247 variants); stock recycling of Hf-bearing foundry scrap and revert: Moderate for industrial gas turbines (Argus cited in map record says IGT has more room than aerospace); hard where alloy is qualified per part. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Overseas hafnium price rose about 140% to about $13,115/kg by April 2026; China export licences effectively stopped. [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>; Shortage: GE Vernova discloses reliance on a single or small number of suppliers for hafnium. [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681025000011/gev-20241231.htm>; Shortage: PCC (Berkshire) lists hafnium among raw materials found in only a few parts of the world. [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm>; Shortage: Argus reports hafnium near a two-year high and a trader without a Chinese export licence since Oct 2024. [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2740115-hafnium-approaches-two-year-high-on-fresh-demand>; Pricing: Refiners outside China have pricing power given the price surge; contract terms not found. [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
9. **Inputs (suppliers to the makers)**: Nuclear-grade zirconium feed (hafnium source) (material; constrained: yes); Zircon sand / zirconium oxychloride feedstock (raw_material; constrained: unknown; terminal: Mined raw material)
10. **Expansion equipment**: Zr/Hf solvent extraction, Kroll reduction and crystal-bar refining equipment (equipment; constrained: unknown)

### L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) (`large-forgings`)

Claims by class: verified 1, hypothesis 9, unknown 1 | priority high

1. **Product**: Open-die and closed-die forgings: nickel superalloy (Alloy 706, 718, A286-type) wheels, discs, spacers and stub shafts from VIM+ESR/VAR triple-melt ingots; alloy-steel (NiCrMoV, 1CrMoV, 12Cr) compressor wheels, turbine and generator rotor shafts; 18Mn18Cr retaining-ring forgings. Supplied heat-treated, ultrasonically tested, rough or semi-machined to OEM specs (hypothesis from own knowledge; spec numbers not verified).
2. **Demand growth to 2030**: About +50% in global gas turbine manufacturing capacity by 2030 (to ~102 GW/yr per BNEF); forging demand should track this plus 7FA-fleet rotor replacement. (BNEF figure seen only as a search snippet; forging demand inferred, not measured.) [hypothesis] <https://about.bnef.com/insights/finance/global-gas-turbine-manufacturing-outlook-crunch-for-now/>
3. **Makers**: 16 makers: 2 keep, 10 keep_flagged, 4 not_checked; listed: ATI Inc. (ATI Ladish / Forged Products) (NYSE:ATI), PCC Wyman-Gordon (subsidiary), Japan Steel Works (TSE:5631), PTC Industries / Aerolloy (NSE:PTCIL), Howmet Aerospace (rolled rings) (NYSE:HWM), Doosan Enerbility (KRX:034020)
4. **Capacity**: unknown (No maker-level tonnage or press-count found; no total worldwide capacity figure located in the searches.) [unknown]
5. **Capacity expansions**: PTC Industries (NSE:PTCIL); 4,500/5,100 t open-die press commissioned 2026; completed [hypothesis] <https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm>; Japan Steel Works (TYO:5631); Muroran forging/remelting expansion; investor deck notes rising demand for GTCC rotor shafts; unknown [hypothesis] <https://edinetdb.jp/company/E01232/presentations/>
6. **Qualification and lead times**: OEM-specific material and process approval per part family (ingot melt practice, forging reduction, heat treatment, ultrasonic grain-noise limits, mechanical test of prolongations), plus first-article and often a trial rotor. Same houses serve aerospace so approvals are shared in part.; lead time Wheel forgings 2-3 years per map record; EPRI expects 4-5 year lead times on turbines to persist [hypothesis] <https://www.powermag.com/the-clock-is-ticking-on-7fa-gas-turbine-rotors/>
7. **Substitutes**: Aftermarket or re-engineered rotors (MD&A, EthosEnergy) and rotor life extension: Partial: reduces replacement demand but still needs forgings [hypothesis]; Alloy 718 in place of 706 for large wheels: Very hard: 718 segregates in very large ingots (map record) [hypothesis]; Powder-metal or additive discs: Not feasible at multi-tonne scale for industrial wheels [hypothesis]
8. **Shortage and pricing evidence**: Shortage: EPRI experts name rotor forgings and hot-section blades as primary gas turbine bottlenecks; large turbine lead times above five years reported [hypothesis] <https://www.powermag.com/cracking-the-power-supply-chain-code/>; Shortage: Gas turbine prices forecast to rise sharply by 2027 (headline: prices up 195% by 2027, Wood Mackenzie) [hypothesis] <https://www.utilitydive.com/news/gas-turbine-supply-crunch-set-to-raise-prices-195-by-2027-woodmac/816904/>; Pricing: SIFCO reports raw material price increases from lead times and inflation (a forger being squeezed, not a price setter) [verified] <https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm>
9. **Inputs (suppliers to the makers)**: Superalloy ingots and remelt (VIM, ESR, VAR) (material; constrained: yes); Generator retaining rings (component; constrained: unknown)
10. **Expansion equipment**: Heavy forging presses and manipulators (equipment; constrained: yes); VIM, ESR and VAR furnaces (equipment; constrained: yes)

### L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings (`mcraly-bond-coats`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Spray powders: gas-atomised NiCrAlY / CoNiCrAlY / NiCoCrAlY(+Hf/Si/Re variants), typically 15-45 or 45-90 micron cuts for LPPS/HVOF/APS (grades such as Amdry 995/9951, Metco 4*, Praxair CO-210/NI-343), to OEM or AMS 4/ PWA/GE B50TF specs. Coatings: pack, above-pack or CVD aluminide, Pt-aluminide (about 5-8 micron Pt electroplate then aluminise), applied to blades, vanes and combustor parts and qualified per part.
2. **Demand growth to 2030**: Unknown for this node specifically; follows hot-section airfoil and combustion-part output, which OEMs are ramping (heavy-duty turbine slots sold out to about 2029-2030) (Derived from parent node demand; no primary source on coating volumes found. Market-report figures for MCrAlY powder conflict (USD 68M to 2.15B) and are not usable.) [hypothesis] <https://www.intelmarketresearch.com/mcraly-alloy-powder-market-15386>
3. **Makers**: 17 makers: 8 keep_flagged, 9 not_checked; listed: Oerlikon Metco (OC Oerlikon) (SIX:OERL), Linde Advanced Material Technologies (formerly Praxair Surface Technologies) (NYSE:LIN), Sandvik Osprey (Nasdaq Stockholm:SAND), Howmet Aerospace (NYSE:HWM), IHI Ionbond (TSE:7013), Fujimi Incorporated (TSE:5384)
4. **Capacity**: Unknown (No public capacity figures found for powder or coating lines; map says powder atomisation is adequate and OEM-qualified coating lines are the limit) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Powder: lot-by-lot chemistry, oxygen, particle-size and flow qualification to OEM spec. Coating process: per-part, per-site qualification by the turbine OEM (process control documents, test coupons, microstructure and thickness checks), plus aerospace-style NADCAP accreditation commonly required.; lead time Roughly 6-18 months to qualify a new coating line or source for a given part (hypothesis) [hypothesis]
7. **Substitutes**: Alternative bond coat families (aluminide only vs MCrAlY vs Pt-aluminide) or different powder vendors: Moderate: swapping vendors for powder is feasible after requalification; swapping coating type means redesign of the part [hypothesis]; Newer cold-spray or EB-PVD MCrAlY routes and lower-cost coating chemistries: Limited, still part-specific qualification [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Cobalt metal (raw_material; constrained: yes; terminal: Raw material); Yttrium metal/oxide (raw_material; constrained: unknown; terminal: Raw material)
10. **Expansion equipment**: Gas atomisers (VIGA/EIGA) for powder (equipment; constrained: unknown); Plasma spray / HVOF / CVD coating equipment (equipment; constrained: unknown)

### L3 Rhenium (metal pellets, ammonium perrhenate) (`rhenium`)

Claims by class: verified 2, hypothesis 7 | priority high

1. **Product**: Rhenium metal pellets or powder (about 99.99% Re, hydrogen-reduced then pressed and sintered) and ammonium perrhenate (APR), the intermediate salt. Sold to superalloy melters. Recycled blade scrap is a parallel feed.
2. **Demand growth to 2030**: Not quantified from a primary source. Direction is up: blade demand for Re-bearing single-crystal alloys is rising while world supply is flat at about 81 t/yr. (USGS 2026 snippet: 2025 world output 81 t, +1% on 2024. SMM: structural supply gap persists.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>
3. **Makers**: 10 makers: 1 keep, 2 keep_flagged, 7 not_checked; listed: Molymet (Molibdenos y Metales) (Santiago:MOLYMET), Centerra Gold (Langeloth Metallurgical Facility) (TSX / NYSE:CG / CGAU), Freeport-McMoRan (NYSE:FCX), KGHM Polska Miedz (WSE:KGH), Jinduicheng Molybdenum Group (SSE:601958)
4. **Capacity**: About 81 t/yr world primary output in 2025 (Chile 30 t, China 20 t, Poland 10 t, Kazakhstan 1 t). Molymet nameplate about 40 t/yr per the map record. Recycling is extra and unquantified. (USGS figures read as snippet only; Molymet nameplate from map record.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Alloy-grade pellets (about 99.9 to 99.99% purity, low sulfur and chloride, controlled trace elements) must meet the superalloy melter's specification and each turbine OEM's approved-source rules. Qualification is per supplier and feed route.; lead time Unknown; hypothesis of months per lot release and 1 to 2 years for a new route. [hypothesis]
7. **Substitutes**: Re-lean or Re-free single-crystal alloys: Possible but needs full alloy and part requalification over years, with lower creep life. [hypothesis]; Ruthenium-bearing alloys: Exist, but ruthenium is also scarce and costly; not a near-term swing. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Prices rose strongly in 2025 and early 2026 as ammonium rhenate feed stayed short; mid-2026 pellet price about 46,000 yuan/kg in China. (2026-07) [hypothesis] <https://news.metal.com/newscontent/103990014-smm-analysis-h1-2026-china-rhenium-market-semi-annual-review>; Shortage: Centerra's Langeloth facility, a US rhenium-capable plant, had operations suspended in January 2026. (2026-03-23) [verified] <https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm>; Shortage: RTX says it depends on foreign sources for rhenium. (2026-02-06) [verified] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000006/rtx-20251231.htm>; Pricing: By-product supply is price-inelastic; some Chinese sellers were reported holding back offers in the price surge. (2026) [hypothesis] <https://news.metal.com/newscontent/103862418-China-Rhenium-Market-Analysis>
9. **Inputs (suppliers to the makers)**: Molybdenite concentrate from copper-moly mines (raw_material; constrained: yes; terminal: Mined raw material); Molybdenite concentrate roaster off-gas (rhenium feedstock) (process; constrained: yes); Ion-exchange resins and scrubbing equipment for rhenium capture (material; constrained: unknown); Rhenium-bearing superalloy scrap and revert (raw_material; constrained: yes)
10. **Expansion equipment**: Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces (equipment; constrained: unknown)

### L3 Seamless rolled rings (superalloy, titanium, steel) (`seamless-rolled-rings`)

Claims by class: hypothesis 10, unknown 1 | priority medium

1. **Product**: Seamless rolled and contoured rings, from about 0.3 m to over 3 m in diameter. Alloys include Inconel 718, Waspaloy, Haynes 282, A286 and Rene 41 for the hot section. Titanium alloys (Ti-6Al-4V) and low-alloy or stainless steels (12Cr, 17-4PH, 9-12Cr) are used for compressor and cooler sections. Ring-rolled from pierced billet, then heat-treated and rough machined to OEM material specifications. Contoured (profiled) rings and flash-welded rings are variants.
2. **Demand growth to 2030**: Not quantified for rings. Howmet reported industrial gas turbine revenue up about 45% year on year in Q3 2026. Large-turbine OEM backlogs run to 2029-2030. Ring demand follows turbine builds, plus aero-engine growth that shares the same capacity. (Derived from a web-search snippet on Howmet gas-turbine growth. No ring-specific forecast found. A MarkNtel aircraft-ring market estimate of about USD 1.32bn (2026) to USD 2.98bn (2032) is third-party and aerospace only.) [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>
3. **Makers**: 13 makers: 1 keep, 4 keep_flagged, 8 not_checked; listed: Howmet Aerospace Inc. (NYSE:HWM), Guizhou Hangyu Technology Development Co., Ltd. (Shanghai STAR Market:688239), Precision Castparts Corp. (incl. Carlton Forge Works) (subsidiary), PCC (Wyman-Gordon / Carlton Forge Works) (subsidiary), ATI Inc. (Forged Products incl. former Ladish) (NYSE:ATI), Taewoong Co., Ltd. (KOSDAQ:044490)
4. **Capacity**: Unknown. No public tonnage or ring-mill count found for gas-turbine rings. Capacity is constrained by large ring mills, vacuum-melted billet and heat-treat, shared with jet engines. (No source states ring capacity; not checked beyond one web search and SEC full text.) [unknown]
5. **Capacity expansions**: Balu Forge Industries (India, NSE-listed); Acquired a large ring-rolling production line for seamless forged rings (wind, aerospace, defence, power). Not shown to be gas-turbine superalloy.; announced [hypothesis] <https://www.autocarpro.in/news/balu-forge-industries-acquires-large-scale-ring-rolling-production-line-134488?amp=1>; Doncasters; USD 52m investment in Bochum, Germany manufacturing facility. Relevance to rings unconfirmed, as the site is mainly castings and fabrication.; announced [hypothesis] <https://www.doncasters.com/news/doncasters-announces-52-million-investment-in-bochum-manufacturing-facility>
6. **Qualification and lead times**: Each OEM (GE Vernova, Siemens Energy, Mitsubishi Power, Ansaldo, Solar/Baker Hughes) approves the forger, its melt source and its process, and requires first-article tests and heat-lot traceability. Aerospace work also needs AS9100 and Nadcap approval of heat treatment and NDT. Superalloy rings need ultrasonic inspection and mechanical tests per heat lot.; lead time Typically 12 to 24 months to qualify a new source for a rotating or critical ring, and longer for the hottest alloys. Billet lead times are a further 6 to 12 months. Both are from industry knowledge, not verified. [hypothesis]
7. **Substitutes**: Welded fabricated rings from rolled plate or bar: Possible for low-stress steel casings and flanges. Not accepted for hot-section and rotating-adjacent superalloy parts because of fatigue and weld-defect risk. Class: hypothesis. [hypothesis]; Open-die forged or cast rings (cast-and-machined casings): Cast rings suit some casings. The seamless rolled structure is preferred where fatigue life matters. Needs OEM re-qualification. Class: hypothesis. [hypothesis]; Flash-welded rolled-band rings: Already used as a lower-cost route for some sizes. The map lists it as a related phrase. Class: hypothesis. [hypothesis]; Additive manufacturing or powder metallurgy near-net rings: Immature for large rings. Class: hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Chinese ring forger Guizhou Hangyu reports order backlog of RMB8.876bn (+48.7%) mid-2026, driven by new long-term agreements mainly for gas turbines (from the map record; not independently confirmed here). [hypothesis] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm>; Shortage: Howmet is adding superalloy foundry capacity (casting, not rings) because of gas-turbine demand, and turbine-supplier tightness is general. No ring-specific price increase or allocation was found. [hypothesis] <https://www.industrialinfo.com/iirenergy/industry-news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>
9. **Inputs (suppliers to the makers)**: Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) (material; constrained: yes); Titanium billet (material; constrained: unknown)
10. **Expansion equipment**: Ring-rolling mills and forging presses (equipment; constrained: yes); Heat-treatment furnaces (equipment; constrained: unknown)
- Import warning: seamless-rolled-rings.substitutes[0]: no class; treated as hypothesis
- Import warning: seamless-rolled-rings.substitutes[1]: no class; treated as hypothesis
- Import warning: seamless-rolled-rings.substitutes[2]: no class; treated as hypothesis
- Import warning: seamless-rolled-rings.substitutes[3]: no class; treated as hypothesis

### L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) (`superalloy-master-alloy`)

Claims by class: verified 2, management_projection 1, hypothesis 12 | priority high

1. **Product**: Nickel superalloy VIM bar/ingot: cast grades CMSX-4, Rene N5, GTD-111, IN738, IN939, MAR-M247 as remelt bar; wrought grades Alloy 718/706, Waspaloy, Alloy 720 as VIM electrode or VIM+VAR/ESR (triple-melt) ingot, to OEM material specifications and AMS, with tight limits on oxygen, nitrogen, sulphur, tramp elements and inclusions.
2. **Demand growth to 2030**: Not found as a number for melt stock. Directionally strong: Argus says alloy makers must balance aerospace against defence and industrial gas turbines. A Chinese industry snippet puts Chinese superalloy output at 22,000 t (2018) rising to 62,000 t (2025), roughly 16% a year. (Chinese growth rate calculated as (62/22)^(1/7)-1 = 16% a year on unverified snippet inputs. No primary-source global tonnage demand forecast through 2030 found.) [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2860247-jet-engines-driving-nickel-pq-titanium-demand>
3. **Makers**: 21 makers: 3 keep, 6 keep_flagged, 12 not_checked; listed: ATI Inc. (NYSE:ATI), DPC Holdings PLC (Doncasters) (NYSE:DPC), PCC (Special Metals / Cannon-Muskegon) (subsidiary), PTC Industries / Aerolloy Technologies (NSE:PTCIL), Carpenter Technology Corporation (NYSE:CRS), Haynes International (owned by Acerinox) (subsidiary)
4. **Capacity**: Global VIM/VAR superalloy capacity not found. ATI's fifth VIM furnace at Monroe NC is said to add about 9,000 t/yr (Argus) and about 25% to ATI's VIM fleet, implying an ATI fleet near 36,000 t/yr; 80% of the new output is under contract. Chinese superalloy production is cited at about 62,000 t in 2025. One unnamed Chinese listed company reports 5,000 t wrought and 5,000 t cast master alloy capacity at Q1 2026, with 3,000 t more wrought in 2026. (ATI fleet = 9,000 / 0.25 = 36,000 t/yr (arithmetic on two unverified press figures, so hypothesis). The unnamed Chinese figure is attributed to no maker.) [hypothesis] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>
5. **Capacity expansions**: ATI (NYSE:ATI); Fifth VIM furnace at Monroe, NC; adds about 9,000 t/yr (Argus); about 25% of ATI VIM fleet; capex unknown; start-up 2H 2027; $350M revenue run rate targeted mid-2028; announced [management_projection] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>; DPC Holdings / Doncasters (NYSE:DPC); Greenfield superalloy production facility, Auburn AL; adds unknown; capex about $50M (Argus, hypothesis); under construction; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; Acciai Speciali Cogne (SMP), Italy (private); Project Vulcan: new 18 t VIM furnace, two 20 t ESR and two 20 t VAR furnaces ordered from Consarc; adds unknown; capex unknown; unknown; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2860247-jet-engines-driving-nickel-pq-titanium-demand>; Unnamed Chinese listed producer; 3,000 t additional wrought superalloy capacity in 2026 on top of 5,000 t wrought and 5,000 t cast master alloy at Q1 2026; adds 3,000 t wrought; capex unknown; 2026; unknown [hypothesis] <https://news.10jqka.com.cn/field/sr/20260903/59654683.shtml>
6. **Qualification and lead times**: Each melt shop and furnace is approved by each engine or turbine OEM against its material specification (chemistry, cleanliness, inclusion rating, mechanical tests on trial heats), plus aerospace-type quality systems (Nadcap, AS9100). Rotating discs need triple melt (VIM, ESR, VAR) with fully qualified process windows. Cast master alloy is approved per grade and per foundry. A new furnace needs trial melts and re-approval by every customer before it ships production material.; lead time New furnace roughly 2+ years from order to production (Howmet says equipment lead times mean capacity committed now arrives about 2 years later); customer requalification adds an estimated 12-24 months. A market brief claims over 52 weeks lead time for popular grades (low confidence). [hypothesis] <https://www.meticulousresearch.com/meticulous-next/nickel-superalloy-supply-outlook-2026-2034>
7. **Substitutes**: Buying from a different qualified melter: Slow: each grade and furnace is qualified per part and per OEM, so switching takes over a year. [hypothesis]; In-house melting by foundries and forgers (Doncasters, Howmet, Chinese integrated groups): Already common; adds capacity only with new furnaces (about 2+ years). [hypothesis]; Higher revert (recycled scrap) content in the charge: Partly feasible; limited by OEM revert caps and cleanliness rules. [hypothesis]; Alloys with less rhenium or hafnium: Long term only: needs redesign and recertification of every part. [hypothesis]; Powder metallurgy, cobalt-based or ceramic composite parts: Not a direct substitute for large cast and forged parts in the near term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: EPRI experts say rotor forgings and hot-section blades are the main gas turbine bottlenecks, with competition for nickel superalloy intensifying; raw material availability generally not the issue. [hypothesis] <https://finance.yahoo.com/news/gas-turbine-supply-chain-bottlenecks-130656088.html>; Shortage: New VIM/VAR capacity arrives only 2027-2030 (ATI 2H27; SMP Project Vulcan; Doncasters Auburn AL). [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2860247-jet-engines-driving-nickel-pq-titanium-demand>; Pricing: ATI reports favorable pricing and mix in its specialty segment while ramping a new nickel superalloy and expansions; says 80% of the new fifth-furnace output is contracted before start-up. [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026068145/ati-20260927.htm>
9. **Inputs (suppliers to the makers)**: Nickel class 1 (pellet, briquette, rounds) (raw_material; constrained: no; terminal: Commodity metal); Rhenium (metal pellets, ammonium perrhenate) (raw_material; constrained: yes); Hafnium (raw_material; constrained: yes); Cobalt (superalloy grade) (raw_material; constrained: yes); Tantalum metal (superalloy grade) (raw_material; constrained: unknown; terminal: Raw material); Tungsten (APT, metal powder) for superalloy melting (raw_material; constrained: unknown; terminal: Raw material); High-purity vacuum-grade chromium metal (raw_material; constrained: unknown; terminal: Raw material); Niobium / ferroniobium for Alloy 718 (raw_material; constrained: unknown; terminal: Raw material); Superalloy revert and scrap (raw_material; constrained: unknown); VIM crucible and ceramic refractory liners (component; constrained: unknown)
10. **Expansion equipment**: Vacuum induction melting, VAR and ESR furnaces (equipment; constrained: yes); Large water-cooled vacuum chambers, induction power supplies and furnace controls (equipment; constrained: unknown); High-vacuum pumps and gate valves (equipment; constrained: unknown)

### L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings (`sx-ds-eq-castings`)

Claims by class: verified 5, management_projection 1, hypothesis 10, unknown 1 | priority high

1. **Product**: Vacuum investment-cast nickel-superalloy turbine blades, vanes and segments in single-crystal (SX), directionally solidified (DS) and equiaxed (EQ) grain structure, with internal cooling passages formed by ceramic cores. Typical alloys: SX second/third-generation (CMSX-4, Rene N5/N6, PWA 1484; rhenium-bearing), DS (GTD-111 DS, Rene 80 DS, CM 247 LC), EQ (IN738LC, GTD-111, MAR-M-247). Delivered as as-cast, heat-treated, X-ray/CT-inspected castings per OEM part-number specification; the OEM or a finishing shop then machines, drills cooling holes and coats them. (Alloy grades are from general knowledge, hypothesis.)
2. **Demand growth to 2030**: Strong double-digit growth through 2026 and likely to 2030. Howmet gas-turbine end-market revenue was $349M in Q3 2026 vs $241M in Q3 2025 (+45%, calculated). DPC IGT revenue was $144.3M vs $100.9M (+43%, calculated). A Chinese brokerage view (Guoxin, Nov 2026, citing BloombergNEF) has global gas-turbine manufacturing capacity rising from 67 GW (2025) to 102 GW (2030), about +52%. No casting-specific 2030 figure found. (Reported 2026 growth is verified; the 2030 figure is a secondary report of a forecast and is not casting-specific.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm>
3. **Makers**: 17 makers: 2 keep, 3 keep_flagged, 12 not_checked; listed: Howmet Aerospace (NYSE:HWM), PCC Airfoils (NYSE:BRK-B), DPC Holdings PLC (Doncasters) (NYSE:DPC), Anhui Yingliu Electromechanical (SSE:603308), PTC Industries / Aerolloy Technologies (NSE:PTCIL), Azad Engineering (NSE:AZAD)
4. **Capacity**: Unknown in units. No source gives blade counts for the world or any maker. Qualitative: Howmet says customers' 2031 capacity is sold out and new commitments take about 2 years to become capacity (map record, not re-verified). (Only capex was found, not capacity: DPC $62.4M unspent committed capex including $31.2M for Bochum; an IGT OEM will fund about 80% of a >$200M DPC programme.) [unknown] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>
5. **Capacity expansions**: Howmet Aerospace; Superalloy foundry expansion in Wichita Falls, Texas for gas-turbine blades, airfoils and vanes (city council approved $5.275M incentive); ceramic cores plant in Morristown, Tennessee started Q2 2025. Map record cites about $70M.; adds unknown; capex about $70M (map record, not re-verified); 2025-2027; under_construction [hypothesis] <https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; DPC Holdings (Doncasters); Bochum, Germany expansion for vacuum-cast blades and vanes: about $52M three-year programme, new 3,000 sq m hall (ground works spring 2026); $31.2M committed at 27 Sep 2026.; adds unknown; capex $52M (company news); $31.2M committed; 2025-2028; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; DPC Holdings (Doncasters); IGT-OEM-funded capacity programme: >$200M, ~80% paid by OEM, minimum 10-year contract, >$100M added annual revenue by 2032.; adds >$100M annual revenue by 2032; capex >$200M; to 2032; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; GE Aerospace / Consolidated Precision Products; Acquisition of CPP for [withheld], vertical integration of castings (ownership change, no new capacity by itself).; adds none directly; capex [withheld] purchase price; announced 2026; close 2H27; announced [hypothesis] <https://www.foundrymag.com/molds-cores/news/55403676/ge-investing-1175b-to-integrate-component-casting-ge-aerospace>; Pursuit Aerospace; Investment casting expansion in Tunis, Tunisia, completion expected 2H27 (aerospace; IGT airfoil relevance unconfirmed).; adds unknown; capex unknown; 2H27; under_construction [hypothesis] <https://www.foundrymag.com/molds-cores/news/55369906/investment-casting-plant-expansion-underway-doncasters-precision-castings>
6. **Qualification and lead times**: Alloy and process are qualified per part number by each OEM (GE Vernova, Siemens Energy, MHI, Ansaldo, Solar/Caterpillar). A new foundry must show controlled melting and casting, dimensional accuracy, grain structure (no stray grains), X-ray/CT and mechanical-test results, then first-article and engine validation. For SX parts the furnace, core and shell system are frozen into the qualification, so moving a part means requalification.; lead time OEM part qualification 1-3 years; new furnace capacity 2+ years (both from the map record, unverified). DPC's customer-funded programme pays off by 2032, which implies roughly 5 years from investment to revenue. [hypothesis] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>
7. **Substitutes**: Wrought or powder-metallurgy blades: Not feasible for hot-section airfoils; wrought alloys lack creep strength at blade temperatures. [hypothesis]; Ceramic matrix composites (SiC/SiC) for shrouds and some vanes: Partial and growing, mostly aero engines and static parts. Rotating industrial blades still need SX/DS castings, and CMC supply is small. [hypothesis]; Additive-manufactured nickel airfoils: Emerging for prototypes and repairs; not qualified for large first-stage SX blades. [hypothesis]; Alternative foundries (China: Yingliu; India: PTC/Aerolloy, Azad) or OEM in-house casting (MHI, GE via CPP, SpaceX and Boom captive foundries): The real route to more supply, but each part number needs 1-3 years of requalification, so no quick relief. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: An IGT OEM will fund about 80% of a >$200M DPC capacity investment under a minimum 10-year contract (DPC's fifth strategic customer partnership): customers are paying to secure casting capacity. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; Shortage: GE Aerospace agreed to buy CPP for $11.75B to secure casting capacity (trade press headline); close est. 2H27 per map record. (2026-09-09) [hypothesis] <https://leehamnews.com/2026/09/09/ge-aerospace-moves-to-secure-critical-engine-casting-capacity/>; Shortage: Howmet says capital spending will stay elevated for capacity expansions to support aerospace and gas-turbine growth. (2026-10-29) [verified] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm>; Pricing: DPC cites value-based pricing as a driver: Engine Products adjusted EBITDA +70% on revenue +43%, margin up 380 bps to 23.8% in Q3 2026. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; Pricing: Howmet Engine Products segment adjusted EBITDA margin was 33.4% in 2025, 30.8% in 2024 and 27.0% in 2023. (2026-05-28) [verified] <https://www.sec.gov/Archives/edgar/data/4281/000110465926067497/hwm-20260528_d2.htm>
9. **Inputs (suppliers to the makers)**: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) (material; constrained: yes); Ceramic cores and investment shell systems (component; constrained: yes); Rhenium (metal pellets, ammonium perrhenate) (raw_material; constrained: yes; terminal: By-product raw material); Hafnium (raw_material; constrained: yes; terminal: By-product raw material)
10. **Expansion equipment**: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces (equipment; constrained: yes); Ceramic core injection tooling and additive core printers (equipment; constrained: unknown)
- Import warning: sx-ds-eq-castings.maker DPC Holdings PLC (Doncasters).agreements[0]: class 'customer-funded capacity' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L3 Tantalum metal (superalloy grade) (`tantalum`)

Claims by class: verified 2, hypothesis 9, unknown 2 | priority medium

1. **Product**: Tantalum metal as ingot, crushed ingot, chips or granules and in some cases Fe-Ta or Ni-Ta master alloy; superalloy specifications call for 99.9%+ purity with low oxygen, nitrogen and carbon, usually from electron-beam-melted ingot. Exact customer specifications were not found in public sources (hypothesis).
2. **Demand growth to 2030**: Unknown for superalloy-grade tantalum specifically. Directional: turbine and aero-engine alloy demand rises with the data-centre gas-turbine buildout, but tantalum use is a few percent of alloy weight. (No quantified superalloy-tantalum forecast found; market-research vendor reports are paywalled.) [unknown] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tantalum.pdf>
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Taniobis GmbH (JX Advanced Metals) (TSE:5016), Ningxia Orient Tantalum Industry (CNMC Ningxia Orient) (SZSE:000962), AMG Critical Materials (Euronext Amsterdam:AMG), Materion Corp (NYSE:MTRN)
4. **Capacity**: Unknown. No verified capacity for superalloy-grade tantalum by maker. One vendor snippet cites 697 t semiconductor-grade tantalum output in 2024 (low confidence). (Capacity data only in paywalled or vendor reports.) [unknown] <https://marketpublishers.com/report/other-chemicals-products/global-tantalum-4-semiconductors-market-bosson.html>
5. **Capacity expansions**: Materion (NYSE:MTRN); Acquired tantalum manufacturing assets in Dangjin, South Korea from Konasol (semiconductor and adjacent markets, not superalloy).; adds not found; capex not found; 2025-07-09; completed [verified] <https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm>; Global Advanced Metals; New purification process at Boyertown PA reported to raise superconducting niobium yield 18% (niobium, not Ta).; adds not found; capex not found; 2026; completed [hypothesis] <https://news.metal.com/ru/newscontent/104034131-gam-запускает-передовой-процесс-очистки-повышая-выход-сверхпроводящего-ниобия-на-18>; Ningxia Orient Tantalum (SZ:000962); Private placement projects update and new subsidiary plans.; adds not found; capex not found; 2026; announced [hypothesis] <https://news.metal.com/en/newscontent/103963305-ningxia-orient-tantalum-updates-on-private-placement-projects-and-new-subsidiary-plans>
6. **Qualification and lead times**: Aerospace and turbine alloy specs (OEM and master-alloy specifications) approve a named source and process for each ingredient. Changing the tantalum supplier means requalifying the master alloy, and often castings. Conflict-mineral traceability (Dodd-Frank 1502, RMI/RMAP smelter conformance) is also needed. Details are hypothesis.; lead time Not found. Likely 6-18 months for source change (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm>
7. **Substitutes**: Lower-tantalum or tantalum-free alloy chemistries (some industrial gas turbine DS/EQ alloys use less Ta): Not feasible inside a qualified SX alloy; new alloy would need full re-certification. Partial for IGT parts. [hypothesis]; Niobium or tungsten or rhenium partial substitution in alloy design: Alloy redesign; years of testing. [hypothesis]; Recycled superalloy scrap (revert) carrying tantalum: Already widely used; USGS says recycling may be up to 30% of consumption at some processors. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Argus headline says tantalum prices stay at historically high levels, supported by electronics and tantalum-bearing alloy demand (page date labels inconsistent). [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2894336-downstream-demand-supports-ta-at-historic-highs>; Shortage: US government support for GAM: DLA tantalum contract of up to US$100 million and EXIM US$25 million to Global Advanced Metals (Aug 2026), as presented by Chilwa Minerals. [hypothesis] <https://www.sec.gov/Archives/edgar/data/2113605/000121390026124283/ea031369201ex99-1.htm>; Shortage: RTX says it is largely dependent on foreign sources for tantalum (from map record). [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm>; Pricing: Prices reported at historic highs in 2026; Ningxia Orient reportedly plans to source Fe-Ta-Nb alloys from Taboca; sustainability of raw material prices questioned. [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2894336-downstream-demand-supports-ta-at-historic-highs>
9. **Inputs (suppliers to the makers)**: Tantalum ore concentrate (tantalite, Ta2O5 basis) (raw_material; constrained: yes; terminal: Mined raw material); Recycled superalloy scrap and revert (raw_material; constrained: unknown; terminal: Recycled feed)
10. **Expansion equipment**: Electron-beam and vacuum melting furnaces for refractory metals (equipment; constrained: unknown); Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) (process; constrained: unknown)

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

### L3 Tungsten (APT, tungsten metal powder) for superalloy melting (`tungsten`)

Claims by class: verified 2, management_projection 3, hypothesis 8 | priority medium

1. **Product**: Tungsten metal powder (typically 99.9%+ W, low oxygen, carbon and trace elements, 1-10 micron) or pellets, made by hydrogen reduction of ammonium paratungstate (APT, about 88-89% WO3). Feeds vacuum induction melting of nickel superalloys. Many alloys carry roughly 4-12% W (examples: Rene 80, Mar-M-247, CMSX-4 about 6%). Also supplied as Ni-W or W-Re master alloys.
2. **Demand growth to 2030**: Unknown for the superalloy use specifically. Overall tungsten demand is usually put at low single-digit percent growth a year, driven by defense, carbide tools and semiconductors. Gas turbine superalloy demand grows with turbine output. (No sourced forecast of W demand for superalloys was found within the search budget (one web search used). Growth comment is from general knowledge.) [hypothesis]
3. **Makers**: 12 makers: 1 keep, 10 keep_flagged, 1 not_checked; listed: Almonty Industries Inc. (NASDAQ:ALM), Elmet Group Co. (unknown (SEC filer; listing not confirmed):ELMT), Blue Moon Metals Inc. (unknown (Toronto-based SEC filer):BMM), Guardian Metal Resources plc (NYSE American (also LSE: GMET):GMTL), Xiamen Tungsten Co., Ltd. (SSE:600549), China Tungsten and Hightech Materials Co. (SZSE:000657)
4. **Capacity**: Global tungsten supply is roughly 80-85 kt W per year, about 80% from China (general knowledge, not sourced here). No sourced APT or powder capacity by maker. Elmet expects a five-fold increase in its powder capacity. (Industry totals from general knowledge. Company capacity is not disclosed except in announced expansions.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
5. **Capacity expansions**: Elmet Group Co. (ELMT); JV to restart and expand the Springer APT plant (Nevada), equity investment in Blue Moon Metals, concentrate supply, tungsten prepayment facility; over $165M of capacity investment at Lewiston ME, Coldwater MI and Euclid OH with a five-fold powder capacity increase.; adds Powder capacity five-fold (baseline not stated); capex More than $165M; DoW package up to about $450M; Proposed Nov 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Blue Moon Metals Inc. (BMM); Closed purchase of the Springer tungsten-molybdenum property (Nevada) on 10 Feb 2026 for US$18.5M plus 2% NSR royalty (half later repurchased). Site has an APT circuit with autoclave; to become a processing hub.; adds Not stated; capex US$18.5M acquisition; Closed Feb 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/1732379/000155485526002351/ex992_2.htm>; Almonty Industries (ALM); Sangdong mine (South Korea) reactivated and ramping to Phase I; intends to pursue a Korea Exchange listing.; adds Not stated in documents opened; capex Not found; 2026 ramp; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1670061/000149315226052705/ex99-1.htm>; Guardian Metal Resources (GMTL); Pilot Mountain tungsten project (Nevada) funded in part by a DoW Title III DPA award for its pre-feasibility study. Developer with no production.; adds None yet; capex Not found; FY to June 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/2039972/000165495426008413/a1035v.htm>
6. **Qualification and lead times**: The OEM alloy specification fixes the W content and the trace-element limits (sulfur, oxygen, tramp elements such as Pb and Bi that hurt single-crystal creep). The melter qualifies the powder lot or master alloy against the spec, and OEMs approve the alloy producer's input chain. US defense origin rules restrict Chinese-origin tungsten, which pushes qualification toward non-Chinese APT and powder.; lead time Not found. A new powder source likely needs months of chemistry and melt-trial approval (hypothesis). [hypothesis]
7. **Substitutes**: Molybdenum, tantalum or rhenium partly replacing W in alloy chemistry: Not inside a qualified alloy, because W content is fixed by specification. A new alloy needs years of requalification. [hypothesis]; Recycled superalloy revert carrying W: Already widely used and cuts virgin W purchases, but cannot cover all demand. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: APT rose from US$330/MTU (Jan 2025) to about US$862.5 (end 2025) and about US$2,250/MTU (13 Mar 2026), per Almonty's AIF as recorded in the map. No turbine-part delivery shortage was reported. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1670061/000149315226011503/ex99-1.htm>; Shortage: Export APT (CIF Rotterdam/Baltimore) reportedly went from about $900-940/mtu in January 2026 to $1,650-1,900 by mid-February. Chinese domestic APT fell from April and was about $1,008-1,025/mtu on 20 Aug 2026, so the market split into a Chinese and a Western price. China reportedly allowed only 15 exporters for 2026-2027. [hypothesis] <https://www.fastmarkets.com/insights/tungsten-markets-fragmenting-as-domestic-chinese-apt-market-diverges-from-exports/>; Shortage: Department of War expects up to about $450M of investments and commitments to Elmet for tungsten mining, processing and manufacturing, including restart of the Springer APT plant. [management_projection] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026123746/ea031320701ex99-1.htm>; Pricing: Western tungsten prices sit well above Chinese domestic prices, so pricing power lies with non-China producers and licensed Chinese exporters. Almonty reportedly has a floor-price offtake with Global Tungsten & Powders. [hypothesis] <https://www.thestandard.com.hk/world/article/349480/Tungsten-market-split-drives-new-Western-price-tools>
9. **Inputs (suppliers to the makers)**: Tungsten ore concentrate (scheelite, wolframite) (raw_material; constrained: yes; terminal: Mined raw material.); Ammonium paratungstate (APT) (chemical; constrained: yes); W-bearing superalloy revert and scrap (raw_material; constrained: unknown; terminal: Recycled feedstock stream.)
10. **Expansion equipment**: Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder (equipment; constrained: unknown); APT refinery equipment (autoclaves, ion exchange, crystallizers) (equipment; constrained: unknown)

### L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot (`yttria-ysz-powder`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority high

1. **Product**: Y2O3 oxide (typically 99.9-99.99% purity, separated from heavy rare earths by solvent extraction) used to make yttria-stabilized zirconia (YSZ, usually 6-8 wt% Y2O3 in ZrO2) spray powder: agglomerated/sintered or fused-and-crushed, plasma-spray grade particle size, for air-plasma-spray TBC topcoats; also EB-PVD ingots and suspension precursors.
2. **Demand growth to 2030**: Unknown for YSZ powder specifically. Qualitative: demand rising with gas turbine and aeroengine build-out (GE Vernova gas backlog plus slot reservations 122 GW, Q3 2026), but no quantified tonnage forecast to 2030 found. (No primary-source tonnage forecast found; YSZ-specific forecast not searched.) [unknown]
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Oerlikon Metco (OC Oerlikon) (SIX:OERL), USA Rare Earth, Inc. (incl. Serra Verde and Less Common Metals) (NASDAQ:USAR), Oerlikon Metco (Oerlikon Surface Solutions) (SIX:OERL), Tosoh Corp (TYO:4042)
4. **Capacity**: Unknown. Non-China separated yttrium oxide capacity is tiny and pre-commercial; China dominates. China exported 934 t yttrium oxide Jan-Sep 2026 (-26% y/y) per a search summary. (Search-summary figure, not opened. No maker-level YSZ powder capacity found.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-yttrium.pdf>
5. **Capacity expansions**: USA Rare Earth; First commercial-grade yttrium oxide samples delivered to a major customer from the Wheat Ridge, CO solvent extraction demonstration plant; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Energy Fuels; Heavy rare earth separation including yttrium; acquiring Australian Strategic Materials; Donald project with yttria and zirconia content; announced [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326001182/exhibit99-2.htm>
6. **Qualification and lead times**: Coating shops and turbine OEMs qualify spray powder by specification: chemistry (SiO2, TiO2, Fe2O3, HfO2 limits), non-transformable t' phase, particle size distribution and flowability, then coating tests and engine/rig approval. Changing powder source usually means requalifying the coating process. Specific lead times not found. [hypothesis]
7. **Substitutes**: Gadolinium zirconate / rare-earth zirconate TBCs (still need heavy rare earths, so not an escape from China supply): Low to medium; in development, requalification needed [hypothesis]; Scandia- or ceria-stabilized zirconia, or hafnia-based stabilizers: Low; not qualified at scale [hypothesis]; Recycled or reclaimed YSZ powder and coating scrap: Partial; unverified [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Yttrium oxide priced far higher outside China; one source cites about 125x Europe vs China, and the existing chain map cites a 75% drop in US yttrium shipments and coating firms pausing production (Reuters via Kitco, 2026-02-26). (2026-09) [hypothesis] <https://www.miningweekly.com/article/how-obscure-yttrium-became-a-global-flashpoint---reuters-column-2026-09-14>
9. **Inputs (suppliers to the makers)**: Heavy rare earth separation (yttrium oxide 99.9%+) (process; constrained: yes); Zircon / zirconium oxychloride and zirconia powder (raw_material; constrained: no; terminal: Mined mineral sands and commodity chemicals)
10. **Expansion equipment**: Spray-drying, sintering and plasma densification equipment for YSZ powder (equipment; constrained: unknown)

### L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling (`airfoil-machining`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Finished airfoils: hot-section blades and vanes (cast nickel superalloy, equiaxed/DS/single crystal) with roots ground to about 5-10 micron tolerance, film-cooling holes (0.3-1 mm) drilled by EDM/laser, and compressor blades (stainless/titanium/Ni forgings) milled or ECM-finished. The part is the machining service plus the machine tools.
2. **Demand growth to 2030**: Hot-section airfoil volume for industrial gas turbines is expected to grow strongly; Rystad reports record 100 GW of gas turbine and engine orders in 2025, about 30% above OEM delivery ability. No machining-specific growth figure found. (Order data for turbines implies proportional demand for finished airfoils; machining content per blade is roughly constant. US machine tool orders were also up about 26-33% year over year in early 2026 (AMT).) [hypothesis] <https://www.rystadenergy.com/insights/gas-turbine-report-H2-2026>
3. **Makers**: 23 makers: 1 keep, 14 keep_flagged, 8 not_checked; listed: Makino Milling Machine (TSE:6135), Starrag Group (SIX:STGN), Okamoto Machine Tool Works (TSE:6125), Sodick (TSE:6143), GF Machining Solutions (subsidiary), Howmet Aerospace (NYSE:HWM)
4. **Capacity**: Unknown. Not published by anyone; capacity is set by installed grinders, EDM/laser cells and skilled operators at each blade maker. (No public figure found. Howmet says commitments take about 2 years to turn into capacity because of equipment lead times (per map record).) [unknown] <https://www.aluminummarketupdate.crugroup.com/growth-markets/howmet-ceo-gas-turbine-market-has-been-biggest-change-to-my-thinking/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM (GE Vernova, Siemens Energy, MHI) qualifies each machined blade part by part: first-article inspection, process freeze (changes to machine, program, EDM parameters need re-approval), recast-layer and metallurgical checks on drilled holes, flow testing of cooling holes. New machining sources take 1-3 years; a new machine on an existing part needs weeks to months of requalification.; lead time Machine-tool lead times not found for 2026; hypothesis 6-18 months for creep-feed grinders and 5-axis blade centers, to be confirmed. [hypothesis] <engine-map:sectors/datacenter/chains/gas-turbines.json>
7. **Substitutes**: Multi-axis machining centers with grinding heads in place of dedicated creep-feed grinders: Moderate; works for some roots, but each part needs re-approval [hypothesis]; Laser or water-guided laser drilling in place of EDM for cooling holes: Moderate; already used widely, but recast layer limits on single-crystal parts and coatings [hypothesis]; Additive manufacturing or near-net casting to reduce machining: Low to moderate near term; cooling holes and roots still need finishing [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Machine tool demand is surging; US orders up about [withheld] (Jan-Feb 2026) and nearly [withheld] YTD by April-May 2026, which can lengthen builders' lead times (2026-05) [hypothesis] <https://www.americanmachinist.com/news/news/55390987/machine-tool-demand-up30-ytd-usmto-may-2026>
9. **Inputs (suppliers to the makers)**: CBN and diamond superabrasive grinding wheels (component; constrained: unknown); EDM electrodes (graphite, copper) and brass wire (material; constrained: no; terminal: Commodity consumable.); Industrial lasers for cooling-hole drilling (component; constrained: unknown); CNC controls and high-precision spindles (component; constrained: unknown)
10. **Expansion equipment**: Airfoil machine tools: creep-feed grinders, 5-axis blade mills, EDM and laser drilling machines, ECM (equipment; constrained: unknown)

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

### L4 Ceramic additive printers and slurries (`core-3d-printers`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Photopolymer ceramic slurry (silica, alumina or zircon powder in UV-curable resin) and vat-photopolymerization (SLA/DLP) printers that make green ceramic cores, which are then debound and sintered. Cores must be leachable, thermally stable and dimensionally accurate.
2. **Demand growth to 2030**: unknown; adoption is early, mainly prototyping, growing for large IGT cores with long-lead dies (No sourced forecast found. Search found only research and patent material showing active interest.) [hypothesis] <https://lboro.ac.uk/schools/meme/research-and-innovation/research-groups/additive-manufacturing/investment-casting/>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Prodways Group (Euronext Paris:PWG)
4. **Capacity**: unknown (No installed-base or output figures found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Cores must match the casting alloy and cycle (fired strength, leach rate, dimensional repeatability) and be approved by the turbine OEM and caster before use on flight or grid parts. Hypothesis from general industry knowledge.; lead time unknown [hypothesis]
7. **Substitutes**: Conventional injection-moulded ceramic cores from hard steel dies: Fully proven and the incumbent route; dies take months and are the bottleneck for large IGT cores [hypothesis]; Integrated printed core-shell structures (GE patents): Emerging; reduces tooling steps [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Photocurable ceramic slurry (silica/alumina/zircon in resin) (material; constrained: unknown); High-purity fused silica grain and flour (raw_material; constrained: unknown)
10. **Expansion equipment**: Ceramic core firing and leach equipment (equipment; constrained: unknown)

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

### L4 Ceramic core injection tooling and additive core printers (`core-tooling-am`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: (a) Hardened tool-steel or carbide multi-part core injection dies (tight tolerance, one set per core design) plus injection/transfer presses; (b) industrial ceramic stereolithography printers (e.g. Lithoz CeraFab S65 class, about 40 micron lateral resolution) with photocurable silica/alumina slurry, plus debinding and sintering furnaces. Output: leachable cores for single-crystal and directionally solidified industrial gas turbine blades and vanes.
2. **Demand growth to 2030**: No quantified forecast found. Direction: strongly up, because new IGT/aeroderivative casting capacity is being added and printed-core adoption is starting (Safran, Boom). (Derived from capacity expansion announcements for core plants and printer orders; no market-size source read.) [hypothesis] <https://3dprint.com/321272/safran-buys-three-lithoz-3d-printers-for-casting-cores/>
3. **Makers**: 12 makers: 1 keep, 5 keep_flagged, 6 not_checked; listed: Prodways Group (Euronext Paris:PWG), 3DCeram Sinto (TSE:6339), Makino Milling Machine (TSE:6135), Sodick (TSE:6143), GF Machining Solutions (Georg Fischer) (subsidiary)
4. **Capacity**: Unknown. Lithoz S65 stated at up to 150 layers per hour; total installed base of core-grade printers not found. (No installed-base or die-shop capacity data found.) [unknown]
5. **Capacity expansions**: Safran Aircraft Engines; Three Lithoz CeraFab S65 printers installed at Gennevilliers to build up serial production of printed casting cores; Oct 2025; completed [hypothesis] <https://www.lithoz.com/en/lithoz-has-installed-cerafab-s65-printers-to-build-casting-parts-for-safran-aircraft-engines/>; Boom Supersonic; Three CeraFab S65 printers purchased for Superpower turbine cores; 2026; announced [hypothesis] <https://3dprinting.com/news/boom-supersonic-buys-three-lithoz-cerafab-s65-printers-to-3d-print-ceramic-casting-cores-with-lcm-technology/>
6. **Qualification and lead times**: Die makers must hold aerospace/energy quality approvals (AS9100 type) and be approved by each caster/OEM, with each core design validated by casting trials and dimensional CT inspection. Printed cores need material (e.g. LithaCore 450) and process qualification per OEM; Lithoz and Safran co-developed formulations over several years.; lead time New die sets: many months (hypothesis). Printers: months to delivery, then multi-year qualification. [hypothesis] <https://www.lithoz.com/en/lithoz-has-installed-cerafab-s65-printers-to-build-casting-parts-for-safran-aircraft-engines/>
7. **Substitutes**: Printing instead of dies for low-volume or new designs: Moderate and growing; dies remain cheaper per part at volume. [hypothesis]; Binder-jet or other ceramic AM routes, and soft-tooling (3D-printed or cast-resin dies) for prototypes: Limited for production cores today. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Boom Supersonic reportedly bought three Lithoz CeraFab S65 printers to print cores for Superpower, its 42 MW gas turbine for AI data centers; entrants are turning to printing to avoid die lead times. [hypothesis] <https://3dprinting.com/news/boom-supersonic-buys-three-lithoz-cerafab-s65-printers-to-3d-print-ceramic-casting-cores-with-lcm-technology/>
9. **Inputs (suppliers to the makers)**: Photocurable ceramic slurry (silica/alumina in resin) (material; constrained: unknown); Hardened tool steel and carbide die stock (material; constrained: no; terminal: Commodity metal stock)
10. **Expansion equipment**: 5-axis milling, EDM and jig-grinding machines (equipment; constrained: no); Debinding/sintering furnaces for printed cores (equipment; constrained: unknown)

### L4 EB-PVD thermal barrier coating systems (`eb-pvd-coaters`)

Claims by class: hypothesis 8 | priority medium

1. **Product**: Production electron-beam physical vapor deposition (EB-PVD) coating machines for turbine blades and vanes: a high-vacuum coating chamber, 2-4 high-power electron guns, ceramic ingot feeders (YSZ rods), preheat chamber, load-lock and multi-axis part manipulators, with vacuum pumping and process control. They deposit a roughly 100-300 micron columnar yttria-stabilised zirconia layer on bond-coated airfoils. Large mass-production systems and small R&D/pilot coaters exist.
2. **Demand growth to 2030**: Not quantified. Qualitative: demand follows coated hot-section blade and vane output, which Howmet says is sold out to about 2031; no coater-specific growth figure found. (Derived from the parent node evidence (Howmet sold-out capacity, EPRI bottleneck statement); not verified here.) [hypothesis]
3. **Makers**: 9 makers: 3 keep_flagged, 6 not_checked; listed: ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), Oerlikon Metco (OC Oerlikon) (SIX Swiss Exchange:OERL), ULVAC, Inc. (Tokyo Stock Exchange:6728), IHI Corporation (in-house) (Tokyo Stock Exchange:7013)
4. **Capacity**: Unknown. Western merchant supply is two builders; annual unit output not disclosed. Rough guess: low single digits to roughly ten production systems per year worldwide. (Inference from the map record and builder size; no unit figures found.) [hypothesis] <https://www.ald-vt.com/?p=1515>
5. **Capacity expansions**: Chromalloy (private, Veritas Capital); New EB-PVD coating line commissioned (carried from the map record; not confirmed here, a web search for the order found nothing); adds unknown; capex unknown; 2025; completed [hypothesis] <https://www.ald-vt.com/?p=1509>
6. **Qualification and lead times**: Two layers: the tool must demonstrate beam stability, thickness and columnar microstructure uniformity, ingot chemistry and vacuum quality on coupons and blades; the engine OEM (GE, Siemens Energy, MHI, Ansaldo) must then approve the coating shop and process per part number with thermal cycling, adhesion and engine-test validation.; lead time Custom system build and commissioning commonly 12-24 months; OEM requalification adds roughly 6-18 months (estimate). [hypothesis] <https://www.ald-vt.com/?p=1509>
7. **Substitutes**: Air plasma spray or suspension plasma spray TBC for vanes, combustor liners and static parts: Established for static parts; lower strain tolerance so not accepted for the most stressed rotating blades. Different equipment (Oerlikon Metco, Linde AMT). [hypothesis]; PS-PVD (plasma spray physical vapor deposition) giving columnar-like coatings: Emerging; not widely qualified for IGT blades. [hypothesis]; Directed vapor deposition (Directed Vapor Technologies, private): Niche small vendor; limited qualification. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Map record says only two Western builders supply custom long-lead systems and Chromalloy commissioned a new line in 2025. No independent price, allocation or backlog figure for coaters found. [hypothesis] <https://www.ald-vt.com/?p=1509>
9. **Inputs (suppliers to the makers)**: Yttria-stabilized zirconia ingots and powder (coating feedstock) (material; constrained: yes); High-power electron beam guns and high-voltage power supplies (component; constrained: unknown); High-vacuum pumps (turbomolecular, diffusion, roots) (component; constrained: no); Multi-axis part manipulators, rotation feedthroughs and fixtures (component; constrained: unknown; terminal: Engineered mechanical parts made by the tool builders.)
10. **Expansion equipment**: Specialised EB-PVD coater build and test engineering (ALD, VON ARDENNE) (service; constrained: yes)

### L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines (`forging-presses-ring-mills`)

Claims by class: verified 1, management_projection 1, hypothesis 13, unknown 1 | priority medium

1. **Product**: Hydraulic open-die presses (about 12-80 MN for mid-size shops, up to 300+ MN class for the largest rotor and aerospace forgings), closed-die presses (30,000-60,000 t class, e.g. 60 MN at Aubert & Duval Pamiers, 30,000 t at Safran Gennevilliers), radial-axial ring mills, forging manipulators, reheat furnaces and press-line automation, matched to VIM/VAR/ESR remelt output.
2. **Demand growth to 2030**: Not quantified by any source found. Equipment demand follows forging demand: gas turbine OEM slot reservations and jet-engine disc and ring demand. The 2024-2026 wave of announced press orders (Safran, Aubert & Duval, SMP, Sheffield Forgemasters, Nakamura, PTC, Perryman) shows a clear upcycle. (Inferred from the count of press orders found in one web search plus the map record; no market-size forecast found.) [hypothesis] <https://defence-industry.eu/safran-aircraft-engines-invests-e150-million-in-new-30000-tonne-forging-press-at-historic-gennevilliers-site/>
3. **Makers**: 12 makers: 5 keep_flagged, 7 not_checked; listed: Park-Ohio Holdings (Ajax-CECO-Erie Press, Ajax Tocco) (NASDAQ:PKOH), Schuler (Andritz) (Vienna:ANDR), Kobe Steel (Kobelco) (TSE:5406), Danieli (Borsa Italiana:DAN), Danieli & C. (Danieli Breda) (Borsa Italiana:DAN), Kobe Steel (Tokyo:5406)
4. **Capacity**: Unknown. No source gives worldwide counts of presses above 30,000 t. Known capacity items are individual presses (see expansions). Typical lead time for a new heavy press is 2-4 years. (No data found; SEC full-text search returned only incidental mentions.) [unknown] <https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm>
5. **Capacity expansions**: PTC Industries / Aerolloy Technologies (NSE:PTCIL); 4,500/5,100 tonne open-die forging system installed and trialled at Lucknow; adds 4,500/5,100 t press; 31 March 2026; completed [hypothesis] <https://www.sms-group.com/press-and-media/press-releases>; Safran Aircraft Engines (EPA:SAF); 30,000-tonne forging press at Gennevilliers; capex EUR 150M; fully operational by 2029; announced [management_projection] <https://www.safran-group.com/pressroom/safran-upgrades-and-strenghtens-forging-capabilities-historic-gennevilliers-site-2026-04-13>; Aubert & Duval (Eramet group, EPA:ERA); SMS 60 MN closed-die press at Pamiers for turbine disks and shafts; capex EUR 75M for the forging technology project; commissioning reported 2026; under_construction [hypothesis] <https://www.sms-group.com/plants/reference-detail/closed-die-forging-press-aubert-duval-france-280>; Special Melted Products (Sheffield); 70 MN forging line from Danieli Breda; selected Jan 2026; announced [hypothesis] <https://www.aist.org/danieli-to-supply-new-forging-line-for-smp>; Sheffield Forgemasters; UK's largest open-die press within a GBP 1.3bn recapitalisation; 2025-2026; under_construction [hypothesis] <https://www.bdaily.co.uk/articles/2025/09/24/sheffield-plant-forges-ahead-with-giant-press>; Nakamura Iron Works (Japan); 12.5 MN ultra-high-speed open-die press from SMS group, final acceptance signed; January 2026; completed [hypothesis] <https://www.aist.org/nakamura-signs-fac-for-open-die-forging-press-from-sms-group>; Perryman (Howmet); New titanium forging line with 40/45 MN open-die press commissioned; 2025-2026; completed [hypothesis] <https://www.sms-group.com/press-and-media/press-releases/press-release-detail/sms-group-successfully-commissions-fully-integrated-and-automated-forging-line-at-perryman-in-the-usa>; Haynes International (Acerinox, BME:ANA); SMS radial forging machine for high-performance alloys, Indiana; 2025-2026; under_construction [hypothesis] <https://www.sms-group.com/press-and-media/press-releases/press-release-detail/sms-group-supplies-a-high-performance-radial-forging-machine-to-boost-haynes-high-performance-alloy-production>; Japan Steel Works (TYO:5631); Muroran manipulator and remelting expansion (from map record; not re-verified here); announced [hypothesis] <https://www.jsw.co.jp>
6. **Qualification and lead times**: Equipment is qualified by the buyer rather than a regulator. The forged parts made on it must pass OEM and aerospace process approvals (for example GE, Siemens Energy, Rolls-Royce, Safran specifications), which require demonstrated press force and control, temperature control, and ultrasonic inspection. New presses typically need months of trials before parts qualify.; lead time Order to commissioning about 2-4 years (hypothesis from announced projects: Safran press operational 2029; Aubert & Duval Pamiers press commissioning reported 2026 after a 2024 announcement). [hypothesis] <https://www.engineeringnews.co.za/article/aubert-duval-invests-in-sms-group-closed-die-forging-press-for-manufacturing-innovative-forgings-to-support-the-decarbonization-trend-of-its-main-customers-2024-03-11>
7. **Substitutes**: Near-net-shape alternatives: powder metallurgy plus hot isostatic pressing, additive manufacturing, large castings: Partial for small parts; poor for large rotor wheels and shafts that need forged grain structure. Does not remove the need for presses. [hypothesis]; Lower-force presses with more forging steps or buying forgings from Indian/Chinese shops: Works for mid-size airfoil and ring parts, not for the largest wheels. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Outage of a single 5,000-ton press at Ampco-Pittsburgh's US forged-roll business hurt segment results in Q3 2026, illustrating how scarce and critical heavy presses are. [verified] <https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm>; Shortage: Many simultaneous press orders in Europe, UK, Japan, India and the US in 2024-2026 indicate tight forging capacity. [hypothesis] <https://www.aist.org/danieli-to-supply-new-forging-line-for-smp>
9. **Inputs (suppliers to the makers)**: Superalloy and alloy-steel ingots and billets (material; constrained: unknown); Hydraulic cylinders, pumps and heavy cast/fabricated press frames (component; constrained: unknown; terminal: Generic heavy-machinery components, not decomposed further)
10. **Expansion equipment**: Vacuum arc and electroslag remelting furnaces (VAR/ESR) (equipment; constrained: unknown)
- Import warning: forging-presses-ring-mills.substitutes[0]: no class; treated as hypothesis
- Import warning: forging-presses-ring-mills.substitutes[1]: no class; treated as hypothesis

### L4 Heavy rare earth separation (yttrium oxide 99.9%+) (`heavy-rare-earth-separation-yttrium`)

Claims by class: verified 3, management_projection 1, hypothesis 11 | priority high

1. **Product**: Yttrium oxide (Y2O3) at 99.9% (3N) to 99.99% (4N) purity, as white oxide powder, produced by solvent extraction of rare earth feed, precipitation and calcination. Feeds yttria-stabilized zirconia (7-8 wt% Y2O3) for thermal barrier coatings, and yttrium metal for MCrAlY bond coats.
2. **Demand growth to 2030**: Unknown for turbine-coating yttria specifically; S&P Global scenario implies ~754 t/yr ex-China Y oxide supply by 2028 if costs reach $8-9/kg. (Only a draft S&P scenario seen in a search snippet; no source quantifying turbine demand growth. USGS MCS 2026 not opened.) [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20Y%20-%20Oct26.pdf>
3. **Makers**: 13 makers: 1 keep, 8 keep_flagged, 4 not_checked; listed: China Northern Rare Earth (Group) High-Tech (SSE:600111), China Rare Earth Resources and Technology (SZSE:000831), Xiamen Tungsten (Jinlong Rare Earth) (SSE:600549), Shenghe Resources Holding (SSE:600392), USA Rare Earth, Inc. (NASDAQ:USAR), Energy Fuels Inc. (NYSE American / TSX:UUUU)
4. **Capacity**: Global total not found. China separation dominates (>90% of yttrium oxide, hypothesis). Ex-China commercial capacity effectively nil as of Dec 2026: samples only (USAR); ReElement ~200 t/yr planned from Dec 2026; Lynas 2028. (Search snippets and map record; no primary capacity filings for yttrium alone.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
5. **Capacity expansions**: USA Rare Earth (NASDAQ:USAR); Wheat Ridge CO solvent extraction demo plant produced first yttrium oxide samples; yttrium metal via LCM (Apr 2026); Serra Verde heavy REE feed; adds samples only; capex unknown; Oct 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Lynas Rare Earths (ASX:LYC); Yttrium separation at Malaysian plant planned early 2028; adds unknown; capex unknown; early 2028; announced [management_projection] <https://rareearthexchanges.com/news/yttrium-the-quiet-rare-earth-powering-modern-technology-and-why-its-in-short-supply/>; Shin-Etsu Chemical (TYO:4063); New domestic Japanese refinery for Dy, Tb and yttrium (Nikkei, June 2026); adds undisclosed; capex unknown; unknown; announced [hypothesis] <https://www.cruxinvestor.com/posts/japans-shrinking-yttrium-stockpiles-put-a-premium-on-non-chinese-processors>; Northern Rare Earth / Xiamen Tungsten Jinlong JV; 5,000 t/yr oxide separation line incl. Y, Dy, Tb; capacity swap, no net China addition; completion expected 2026; adds 5,000 t/yr mixed oxides; capex conflicting figures, unverified; 2026; under_construction [hypothesis] <https://news.metal.com/newscontent/103123160/China-Northern-Rare-Earth-Plans-to-Invest-153-Million-to-Establish-a-Joint-Venture-with-Jinlong-Rare-Earth-to-Build-a-5000-mt-Rare-Earth-Oxide-Separation-Production-Line-Project>; ReElement Technologies (private); ~200 t/yr Y oxide planned from Dec 2026 (map record, unverified); adds ~200 t/yr; capex unknown; Dec 2026; announced [hypothesis] <https://www.spglobal.com/energy/en/news-research/blog/metals/033126-rare-earths-unpacked-5-things-to-know-about-global-supply-chain-shakeup>; Energy Fuels (NYSE American/TSX:UUUU); Acquiring Australian Strategic Materials via scheme; yttrium output unverified; adds unknown; capex unknown; 2026; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326003884/exhibit99-1.htm>
6. **Qualification and lead times**: Chemical purity 99.9%+ Y2O3 with low Fe, Si, Ca and radioactive Th/U; powder maker converts to YSZ, then turbine OEM and coater lot qualification. A new ex-China source must pass powder-maker then OEM requalification.; lead time Not found; hypothesis 12-24 months OEM requalification plus 3-5+ years to build a separation plant. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
7. **Substitutes**: Gadolinium zirconate or ceria-stabilised TBCs: Poor near term: lower performance or full OEM requalification; gadolinia is also China-controlled heavy REE. [hypothesis]; Recycling of YSZ overspray (e.g. Oerlikon Metco): Marginal supplement only. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ex-China yttrium at a large premium to Chinese domestic prices; divergence more pronounced for yttrium than Dy/Tb as of late Sept 2026. (2026-11-13) [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Shortage: Ex-China yttrium oxide ~$1,100/kg vs ~$9/kg in China; Chinese Y oxide exports to US zero in May-June 2026; export controls since April 2025. (2026) [hypothesis] <https://rareearthexchanges.com/news/china-yttrium-separation-export-pricing/>; Shortage: Coherent says China export restrictions on yttrium disrupted supply chains and raised costs. (2026-08-14) [verified] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm>; Pricing: Chinese separators/traders hold pricing power via export licensing; ~125-fold ex-China price gap reported. (2026) [hypothesis] <https://oilprice.com/Metals/Commodities/Yttriums-125-Fold-Price-Gap-Looms-Over-Trump-Xi-Talks-in-Shenzhen.amp.html>
9. **Inputs (suppliers to the makers)**: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) (raw_material; constrained: yes; terminal: Mined raw material); Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic (chemical; constrained: unknown; terminal: Commodity process chemicals)
10. **Expansion equipment**: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation (equipment; constrained: unknown)

### L4 Hot isostatic pressing (HIP) presses and services (`hip-services`)

Claims by class: verified 1, hypothesis 7 | priority medium

1. **Product**: HIP toll processing of nickel/cobalt superalloy (and titanium) castings and powder-metal parts, and the HIP vessels themselves. Typical process: about 1,100-1,230 C, 100-175 MPa argon, 2-4 h hold, controlled cooling, to OEM and AMS specifications with NADCAP-type accreditation. Vessels range up to roughly 1-2 m diameter for IGT casings and large blades; services are sold per load. Specific OEM spec numbers not verified.
2. **Demand growth to 2030**: Not quantified. Qualitatively strong because HIP volume follows IGT and aero casting output, which OEMs are ramping for data-center power. (Inferred from Bodycote adding HIP capacity explicitly for aerospace, IGT and defence. No sourced HIP market growth figure found.) [hypothesis] <https://www.metal-am.com/bodycote-expands-us-hip-and-heat-treatment-capacity/>
3. **Makers**: 8 makers: 3 keep_flagged, 5 not_checked; listed: Bodycote (LSE:BOY), Kobe Steel (Kobelco) (TSE:5406), Central Iron & Steel Research Institute / Gaona Aero Material (SZSE:300034)
4. **Capacity**: Not totalled. Bodycote alone is reported to run more than 50 HIP vessels (map record); global toll plus captive total unknown. (Map record figure; not confirmed from a primary source in this pass.) [hypothesis]
5. **Capacity expansions**: Bodycote (LSE:BOY); Over EUR20m at Magny-Cours, France adding several large-format HIP vessels; two new HIP vessels at Haag-Winden, Germany; HIP and heat-treatment additions at Greenville SC; new two-bar vacuum furnace at Roselle NJ; adds unknown; capex over EUR20m (Magny-Cours); Magny-Cours fully operational by end 2026; under_construction [hypothesis] <https://www.metal-am.com/bodycote-expands-us-hip-and-heat-treatment-capacity/>; Amaero Inc. (Nasdaq: AMRO / ASX: 3DA); Powder-metal HIP (PM-HIP) production of large near-net-shape components in Tennessee; adds unknown; capex unknown; 2026; unknown [verified] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>
6. **Qualification and lead times**: Each HIP site and cycle must be approved by the casting or forging customer and OEM (Siemens Energy, GE Vernova, MHI, Ansaldo and aero primes) with accredited furnace surveys and process control. New vessels need pressure-vessel code certification. Lead time to build and commission a large vessel is many months to over a year (hypothesis, not sourced).; lead time Large vessel: roughly 12-24 months (hypothesis) [hypothesis]
7. **Substitutes**: Captive HIP at large foundries (Howmet, PCC, Doncasters and others): Moderate: available to large players, but needs capital and approvals [hypothesis]; Casting process improvements that reduce porosity, or additive/forged routes that need no HIP: Low for rotating IGT hot-section castings, which usually require HIP [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Bodycote added HIP vessels at Magny-Cours (over EUR20m, fully operational by end 2026), Haag-Winden (two vessels) and Greenville SC, citing IGT, aerospace and defence demand ramp. No price-increase or allocation evidence found. [hypothesis] <https://www.metal-am.com/bodycote-expands-us-hip-and-heat-treatment-capacity/>
9. **Inputs (suppliers to the makers)**: Large pressure-vessel forgings and wire winding for HIP vessels (component; constrained: unknown); Molybdenum or graphite hot zones, argon compressors and controls for HIP (component; constrained: unknown); High-purity argon (raw_material; constrained: no; terminal: Commodity industrial gas)
10. **Expansion equipment**: HIP presses (vessel builders) (equipment; constrained: yes)

### L4 Hot-gas-path repair, refurbishment and rotor life extension shops (`hot-gas-path-repair`)

Claims by class: verified 3, management_projection 1, hypothesis 7, unknown 1 | priority medium

1. **Product**: Service: strip of old coatings, crack and tip weld/braze repair, heat treatment, re-coating (aluminide/MCrAlY/thermal barrier) and re-qualification of turbine blades, vanes, transition pieces/combustor liners and shrouds returned to the gas turbine; plus rotor inspection, disk/bore life assessment, blade-row replacement and life-extension work on heavy-duty frame (E/F/H-class) and aeroderivative gas turbines. Output is a repaired part meeting OEM or repair-station specs with traceability and NDT/metallurgical release.
2. **Demand growth to 2030**: Not quantified directly. Gas turbine MRO market est. ~US$17.5bn in 2026 growing ~4.9%/yr to 2031 (third-party estimate); demand driven by an installed fleet run harder and extended because new units are sold out. Treat as mid-single-digit growth with upside from deferred new builds. (Industry-report figure seen in a search snippet, not opened; qualitative support from GE Vernova life-extension orders (five 9F units in Egypt, Sept 2026).) [hypothesis] <https://www.mordorintelligence.com/industry-reports/gas-turbine-mro-market>
3. **Makers**: 17 makers: 4 keep, 9 keep_flagged, 4 not_checked; listed: Sulzer (SIX:SUN), PSM (Power Systems Mfg.) (KRX:012450), GE Vernova (NYSE:GEV), KEPCO KPS (KRX:051600), Siemens Energy and Mitsubishi Heavy Industries service networks (XETRA / TSE:ENR / 7011), HEICO Corp (EthosEnergy Accessories and Components) (NYSE:HEI)
4. **Capacity**: Unknown. No source states total or per-shop repair capacity; map record says Chromalloy targets doubling in 3-5 years. (No capacity data found in SEC filings or the one allowed web search.) [unknown]
5. **Capacity expansions**: GE Vernova (Singapore repair center); Expanded scope to HA-class rotor repair; adds unknown; capex unknown; announced 2023; completed [hypothesis] <https://www.ge.com/news/press-releases/ge-expands-repair-solutions-singapore-center-scope-to-boost-ha-gas-turbines-services>; Chromalloy (Veritas); Target to double capacity in 3-5 years (from map record; unverified); adds 2x; capex unknown; 3-5 years; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1633858/000119312526458389/ck0001633858-20260930.htm>; HEICO (EthosEnergy Accessories and Components); Acquired EthosEnergy Accessories and Components LLC and Ltd; adds unknown; capex unknown; 2026-02; completed [verified] <https://www.sec.gov/Archives/edgar/data/46619/000004661926000020/hei-20260731.htm>
6. **Qualification and lead times**: OEM-licensed or OEM-approved repair procedures (especially H/J-class, where OEM data are proprietary); certified welders and brazers for superalloys; coating lines and vacuum furnaces; NDT and metallurgical lab; repair-engineering approval by plant owner/insurer; FAA/EASA repair-station certificates for aeroderivatives. Independents build a repair process per part number and need customer process qualification.; lead time Repair turnaround weeks to a few months per set versus 1-3 years for new blade castings; qualifying a new independent shop takes years (hypothesis). [hypothesis]
7. **Substitutes**: Buy new OEM or aftermarket hot-section parts: Low near term: new blades/vanes are limited by castings supply; repair is itself the substitute for new. [hypothesis]; OEM-only repair for H/J-class: Independents restricted on newest classes, limiting supply for those fleets [hypothesis]; Exchange pools of refurbished spare sets: Shortens outages but depends on same shop capacity [hypothesis]
8. **Shortage and pricing evidence**: Shortage: PSM blog (headline) says gas turbine prices up 195%; snippet cites orders ~110 GW vs 60-70 GW manufacturing capacity, pushing operators toward repair/extension [hypothesis] <https://blog.psm.com/blog/gas-turbine-prices-up-195.-heres-what-it-means-for-your-maintenance>; Shortage: Berkshire Hathaway (PCC) reports industrial gas turbine product sales growth with higher prices and pass-through of raw-material costs, evidence of upstream tightness [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526452412/brka-20260930.htm>; Pricing: No repair price-increase figures found; Baker Hughes names independents as competitors in gas technology services [verified] <https://www.sec.gov/Archives/edgar/data/1701605/000170160526000007/bkr-20251231.htm>
9. **Inputs (suppliers to the makers)**: Re-coating (aluminide, MCrAlY, thermal barrier) lines and powders (process; constrained: unknown); Superalloy weld/braze filler wire and powders for repair (material; constrained: unknown); Certified superalloy welders and repair engineers (service; constrained: yes; terminal: Skilled labor, not decomposable)
10. **Expansion equipment**: Vacuum furnaces and heat-treat equipment (equipment; constrained: unknown); Laser cladding, robotic welding and NDT inspection systems (equipment; constrained: unknown)

### L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection (`ndt-ct-inspection`)

Claims by class: verified 1, hypothesis 2, unknown 1 | priority low

1. **Product**: Inspection equipment and certified inspection services: digital radiography and industrial CT of cast blades and cooling passages, immersion or phased-array ultrasonic inspection of disc and rotor forgings, fluorescent penetrant inspection (FPI) lines with Nadcap accreditation, and Laue/X-ray diffraction checks of single-crystal orientation.
2. **Demand growth to 2030**: Unknown for this node specifically. Industry-report snippets put the X-ray NDT equipment market at about USD 4.4B in 2025 rising to 7.6B by 2033 (about 7% a year); figures vary widely by definition. Part inspection demand tracks casting and forging output. (Search snippets from market-research vendors; paywalled pages not opened. Map record says Comet industrial X-ray systems sales fell 4.4% in 2025.) [hypothesis] <https://www.grandviewresearch.com/industry-analysis/x-ray-non-destructive-testing-equipment-market-report>
3. **Makers**: 7 makers: 2 keep, 5 keep_flagged; listed: Waygate Technologies (Baker Hughes) (subsidiary), Comet Holding (Yxlon) (SIX:COTN), Nikon Corporation (Nikon Metrology) (TSE:7731), Team Inc (TISI) (NYSE:TISI), Mistras Group (NYSE:MG), Illinois Tool Works (North Star Imaging, Magnaflux) (NYSE:ITW)
4. **Capacity**: Unknown. No capacity data found for inspection equipment or certified inspector headcount. (No SEC or web source states capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Nadcap accreditation for NDT (FPI, radiography, ultrasonic) and heat treat; certified Level 2/3 inspectors (NAS410 / EN4179); OEM-specific inspection specifications and approved procedures; calibrated reference standards. Crawford United's CAD unit states Nadcap FPI accreditation.; lead time Equipment typically months; Nadcap accreditation and inspector certification take about 1 to 2 years (hypothesis, own knowledge). [verified] <https://www.sec.gov/Archives/edgar/data/47307/000143774925015227/crawa20250331_10q.htm>
7. **Substitutes**: Alternative methods (eddy current, thermography, phased-array ultrasonics, CT instead of film radiography): Easy to moderate; requires customer re-approval of procedures [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Industrial X-ray tubes and flat-panel detectors (component; constrained: no); Certified NDT inspectors (Level 2/3) (service; constrained: yes; terminal: Labor/certification)
10. **Expansion equipment**: unknown [unknown]

### L4 Spray-drying, sintering and plasma densification equipment for YSZ powder (`plasma-spray-powder-agglomeration`)

Claims by class: verified 1, hypothesis 6, unknown 2 | priority low

1. **Product**: Industrial spray dryers (atomizer wheel or nozzle, drying chamber, cyclone and bag collection), high-temperature sintering furnaces (about 1200-1600 C, air atmosphere), and induction (RF) or DC plasma torches with reactor, feeder and collector for fusing or spheroidizing powder. Output is spray-grade 7-8 wt% YSZ with roughly 20-125 micron particle size, good flow and controlled porosity (agglomerated-and-sintered, or hollow spherical HOSP).
2. **Demand growth to 2030**: Unknown for this equipment; demand follows YSZ spray powder volume, which follows gas turbine hot-section coating volume. No quantified 2030 figure found. (No source found in this pass; no budget left to search.) [unknown]
3. **Makers**: 12 makers: 8 keep_flagged, 4 not_checked; listed: Tekna Holding ASA (Oslo Bors:TEKNA), Oerlikon (Metco) (SIX:OERL), GEA Group (XETRA:G1A), Hosokawa Micron Corp (TSE:6277), Okawara Mfg Co (TSE:6378), SECO/WARWICK S.A. (Warsaw:SWG)
4. **Capacity**: Unknown. No installed-base or output figures found for YSZ powder lines. (Not found.) [unknown]
5. **Capacity expansions**: SCI Engineered Materials (NASDAQ:SCIA); Installed plasma spheroidization equipment in Q3 2026 for advanced-materials/additive powders (not stated to be YSZ); Q3 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/830616/000110465926119901/scia-20260930x10q.htm>
6. **Qualification and lead times**: Equipment itself is not qualified by turbine OEMs; the powder it produces is (OEM specifications such as GE, Siemens Energy, Mitsubishi and Rolls-Royce coating specs, plus AMS or OEM powder specs on particle size distribution, flowability, purity and phase). A powder maker changing dryer, furnace or plasma route must requalify the powder with each OEM and coater. Lead time for the machines themselves is not documented (hypothesis: months for dryers and furnaces, longer for custom plasma systems).; lead time Equipment lead time unknown; powder requalification typically many months (hypothesis). [hypothesis]
7. **Substitutes**: Buy finished spray-grade YSZ powder instead of building the line (Oerlikon Metco, Saint-Gobain, Linde AMT, Treibacher, H.C. Starck/Fujimi etc.): Easy for a coater, but moves the dependence to the powder makers [hypothesis]; Fused-and-crushed YSZ (arc fusing then milling) avoids spray-drying: Established but gives blocky powder and a denser, less strain-tolerant coating; used for some applications [hypothesis]; Suspension or solution precursor plasma spray (SPS/SPPS) uses a liquid slurry and needs no agglomerated powder: Under development and in limited use for turbine parts; not yet a broad substitute [hypothesis]; EB-PVD ingot route for blades: Different process using YSZ ingots, used for premium blades, not a drop-in replacement [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price increase found for spray dryers, sintering furnaces or plasma spheroidizing systems for this use. Tekna reports strong order intake for plasma systems from critical-minerals and powder customers (Tekna: USD 8.1M multi-plasma-system order, June 2026), which shows demand but no allocation. [hypothesis] <https://live.euronext.com/en/products/equities/company-news/2026-06-30-tekna-secures-usd-81-million-multi-plasma-system-order>
9. **Inputs (suppliers to the makers)**: Yttrium oxide and YSZ powder (material; constrained: yes); RF induction and DC plasma torches and power supplies (component; constrained: unknown); Spray dryer atomizer wheels and nozzles (component; constrained: no); Zirconia/alumina kiln furniture and MoSi2/SiC heating elements (component; constrained: no)
10. **Expansion equipment**: High-temperature sintering furnaces (equipment; constrained: no); Plasma spheroidization reactors (equipment; constrained: unknown)

### L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) (`thermal-spray-equipment`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Torches/guns (APS, HVOF, LPPS/VPS), powder feeders, robot manipulators, vacuum chambers, booths with process control; and the coating service itself: bond coat 100-300 um MCrAlY plus 6-8 wt% YSZ topcoat 200-500 um on OEM-specified parts, to OEM specifications.
2. **Demand growth to 2030**: Unknown for this equipment specifically. Market-research firms put thermal spray equipment at roughly USD 14 billion in 2025-26 growing about 6-7% a year; turbine coating demand follows hot-section part volumes, which are rising with the gas turbine order surge. (Industry-report figures from search snippets, not opened; conflicting between vendors.) [hypothesis] <https://www.gminsights.com/industry-analysis/thermal-spray-equipment-market>
3. **Makers**: 14 makers: 6 keep_flagged, 8 not_checked; listed: Oerlikon Metco (OC Oerlikon) (SIX:OERL), Linde Advanced Material Technologies (Praxair Surface Technologies) (NYSE:LIN), Tocalo (TSE:3433), Curtiss-Wright Surface Technologies (NYSE:CW), Oerlikon Metco (Oerlikon Surface Solutions) (SIX:OERL), Bodycote (LSE:BOY)
4. **Capacity**: Unknown. No source states installed spray-booth, vacuum-chamber or coating-shop capacity. (Nothing found; no vendor discloses it.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Coating shops are approved per OEM (GE, Siemens Energy, MHI and others), per part number and per process specification, with audited spray parameters, metallography, bond-strength and thickness testing. Equipment makers need no OEM approval for the machine, but the process on it must be qualified. Typical shop approval is 6-24 months (hypothesis).; lead time Spray equipment lead times about 6-12 months for LPPS/VPS chambers, shorter for APS/HVOF (hypothesis). [hypothesis]
7. **Substitutes**: EB-PVD ceramic topcoat for blades instead of APS (already used on aero and some blade stages): Moderate: different equipment (electron-beam coaters, makers include Ardenne and Sulzer), more expensive; already used on some parts. [hypothesis]; Diffusion aluminide / platinum-aluminide (pack, CVD) instead of sprayed MCrAlY bond coat: Moderate: bond coat only, not a topcoat; per-part requalification. [hypothesis]; Cold spray and suspension plasma spray as newer methods: Low for primary TBC near term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence that spray equipment or coating-shop capacity is scarce; the binding constraint is yttria/YSZ material. Not checked beyond one web search and SEC search. [hypothesis] <https://www.gminsights.com/industry-analysis/thermal-spray-equipment-market>
9. **Inputs (suppliers to the makers)**: Yttria-stabilized zirconia powder (material; constrained: yes); MCrAlY bond coat powders (material; constrained: no)
10. **Expansion equipment**: Vacuum plasma chambers, robotic manipulators, powder feeders (equipment; constrained: unknown)

### L4 Vacuum heat-treatment, solutioning and brazing furnaces (`vacuum-heat-treat-braze`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Batch vacuum furnaces, typically 10^-5 to 10^-2 mbar class, graphite or all-metal hot zones, rated to 1,200-1,350 C, with 6-20 bar (some 25 bar) high-pressure gas quench, temperature uniformity roughly +/-5 C (AMS 2750 class), large work zones for IGT parts (e.g. about 1.2 m x 1.2 m x 1.8 m), plus vacuum brazing and annealing models. Source for large work zone: SECO/WARWICK order reported by trade press.
2. **Demand growth to 2030**: Not quantified for the furnace category; demand follows IGT and aero casting/forging expansion. Rystad says gas turbine and engine orders hit a record ~100 GW in 2025. Furnace-builder order books are described as record. (Trade press and vendor statements only; no market-size figure found.) [hypothesis] <https://www.rystadenergy.com/insights/gas-turbine-report-H2-2026>
3. **Makers**: 17 makers: 7 keep_flagged, 10 not_checked; listed: SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG), ALD Vacuum Technologies (AMG Engineering) (Euronext Amsterdam:AMG), PVA TePla (XETRA:TPE), Chugai Ro (TSE:1964), Bodycote (LSE:BOY), ALD Vacuum Technologies GmbH (subsidiary)
4. **Capacity**: Unknown. Ipsen reported 14 vacuum furnaces shipped in Feb 26-Mar 31 2026 from its US centre and Q1 2026 vacuum furnace bookings above $52M; global builder output for large turbine-class furnaces not found. (Single-company snippet; no industry total.) [hypothesis] <https://www.metal-am.com/ipsen-ships-record-number-of-vacuum-furnaces/>
5. **Capacity expansions**: Consolidated Precision Products (buyer); Installing a SECO/WARWICK annealing furnace to relieve stress in single-crystal turbine blade castings; announced [hypothesis] <https://www.foundrymag.com/finishing/news/55313534/aerospace-foundry-orders-vacuum-furnace-seco-warwick-group>; SECO/WARWICK; Large Vector furnace for a Japanese metal treatment firm producing gas turbine components; June 2026; announced [hypothesis] <https://www.secowarwick.com/en/?p=195572>
6. **Qualification and lead times**: Furnace must meet AMS 2750 pyrometry classes and customer/OEM process specifications (GE, Siemens Energy, Mitsubishi Power) and NADCAP for heat treating at the processor; the buyer, not the builder, qualifies the process, but a builder needs proven references with SX/DS loads. Lead times for large units are reported as long (not quantified); typical custom vacuum furnace 9-18 months (hypothesis).; lead time Not quantified in found sources; knowledge estimate 9-18 months. [hypothesis]
7. **Substitutes**: Processing at third-party heat treaters (Bodycote, Solar Atmospheres, Paulo) instead of buying furnaces: Partial; they also buy the same furnaces [hypothesis]; Inert-atmosphere or hydrogen retort furnaces for some brazing and annealing: Low for SX solution treatment; acceptable for some braze or repair work [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ipsen record shipments (14 furnaces in five weeks) and Q1 2026 bookings above $52M, expects energy and aerospace demand to continue through 2026. [hypothesis] <https://www.metal-am.com/ipsen-ships-record-number-of-vacuum-furnaces/>; Shortage: SECO/WARWICK delivered a tenth Vector furnace to a global energy technology leader for gas turbine components; repeat orders. [hypothesis] <https://www.secowarwick.com/en/?p=198693>
9. **Inputs (suppliers to the makers)**: High-purity graphite hot-zone parts and carbon felt insulation for furnaces (component; constrained: unknown); Vacuum pumps, halogen gas handling and scrubbers (equipment; constrained: unknown); High-pressure gas quench blowers, motors and heat exchangers (component; constrained: unknown); Heavy fabricated chambers (component; constrained: unknown); Molybdenum and tungsten heating elements, shields (material; constrained: unknown; terminal: Refractory metal commodity inputs); Furnace controls, thermocouples and process software (component; constrained: no)
10. **Expansion equipment**: unknown [unknown]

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

### L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths (`ceramic-crucibles-and-liquid-metal-bath`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: (a) Melt crucibles: sintered or fused ceramic pots, typically high-purity alumina, magnesia-alumina spinel, stabilised zirconia or yttria/calcia types, from a few kg (R&D) to several hundred kg (production VIM/DS furnaces), low porosity and low reactivity to nickel superalloy containing Al, Ti, Hf, Ta; plus pouring cups, filters and tundish liners. (b) Liquid metal cooling (LMC) bath: a heated, stirred pool of high-purity molten tin (or aluminum in some designs) beside or under the DS/SX furnace; the hot ceramic shell mould is lowered into it to extract heat faster than radiation (Bridgman) cooling.
2. **Demand growth to 2030**: Not found. Proxy: IGT/aero blade and vane casting volumes rising; Howmet and others are adding DS/SX capacity, and each new furnace consumes crucibles and (for LMC) a tin bath. Order of magnitude demand rise is probably tied to casting output growth (mid-teens % CAGR for IGT castings per management claims on the parent node), not independently sourced. (Inference from parent node vacuum-melting-casting-furnaces (builder backlogs, Howmet capacity expansions). No crucible-specific demand figure found.) [hypothesis]
3. **Makers**: 11 makers: 2 keep_flagged, 9 not_checked; listed: Morgan Advanced Materials (Technical Ceramics / Thermal Ceramics) (LSE:MGAM), Vesuvius plc (LSE:VSVS), Nippon Crucible Co. (TSE:5355), Shinagawa Refractories (TSE:5351), TYK Corporation (TSE:5363), Saint-Gobain (ZirPro / Performance Ceramics) (Euronext Paris:SGO)
4. **Capacity**: Unknown. Crucible makers do not disclose capacity for VIM-grade ceramics; tin is a ~300 kt/yr world commodity so bath metal volume (tonnes per furnace) is immaterial to supply. (Nothing found in SEC full-text search (zero hits for zirconia/alumina crucible manufacturers or liquid metal cooling in 10-K/20-F/40-F/10-Q since Dec 2023) or in the single web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: casters qualify crucible grade per alloy and furnace (purity, density, thermal-shock resistance, no inclusion shedding; heat-by-heat trials, often 6-12 months, and customer/OEM process-change approval where cast parts are qualified to AMS/OEM specs). LMC adds qualification of bath purity, bath temperature control and tin-contamination checks on the castings. Not verified.; lead time Unknown [hypothesis] <https://obtturbine.com/liquid-metal-cooling-method>
7. **Substitutes**: Radiation (Bridgman) cooling and gas cooling (GCC) instead of an LMC bath: Established and the production default; LMC is an upgrade for large IGT blades. SECO/WARWICK lists Bridgman and gas cooling options for its Jet Caster. Liquid metal spray cooling (LMSC) is a research alternative to full immersion. [hypothesis]; Alternative crucible chemistries (alumina vs zirconia vs yttria vs calcia vs graphite-lined/cold copper crucibles via VAR/skull melting): Switching grades is feasible but needs requalification; cold-crucible/skull melting avoids ceramics but is a different furnace. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity tin (Sn) for LMC baths (raw_material; constrained: unknown; terminal: Commodity metal; small tonnage per furnace.); High-purity alumina powder (material; constrained: unknown); Zirconia/zircon feedstock (material; constrained: unknown)
10. **Expansion equipment**: Isostatic presses and high-temperature sintering kilns for ceramics (equipment; constrained: unknown)

### L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting (`core-die-machining-equipment`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Die-grade machine tools: 5-axis vertical milling/machining centres (high-speed, thermally stabilised, roughly 1-5 micron positioning), wire EDM and sinker EDM machines (surface roughness Ra below 0.2 micron, hardened H13 capable), and jig grinders (micron roundness). Specific accuracy figures are hypothesis-class.
2. **Demand growth to 2030**: Japan machine tool orders up 42.5% y/y in Oct 2026 and 43.2% cumulative Jan-Oct 2026; JMTBA forecast 2026 orders of about 2 trillion yen (+24.7%), driven by semiconductor and data center demand. No forecast to 2030 found; turbine-die share is a small slice. (Trade-press summaries of JMTBA data; JMTBA primary PDFs were not opened.) [hypothesis] <https://tradingeconomics.com/japan/machine-tool-orders/news/600268>
3. **Makers**: 9 makers: 1 keep, 7 keep_flagged, 1 not_checked; listed: Makino Milling Machine (TSE:6135), Sodick (TSE:6143), DMG Mori (TSE:6141), GF Machining Solutions (subsidiary), Mitsubishi Electric (EDM) (TSE:6503), Fanuc (Robocut wire EDM) (TSE:6954)
4. **Capacity**: Unknown. Machine-tool builders do not publish unit capacity at the die-grade level; total worldwide capacity not found. (No primary source found.) [unknown]
5. **Capacity expansions**: Makino Milling Machine; Third domestic manufacturing facility in Fujiyoshida, Yamanashi, to shorten lead times for large machine tools; 2026; completed [hypothesis] <https://www.mreport.co.th/en/news/trend-and-innovation/140-japan-machine-tool-orders-2026-semiconductor-data-center>
6. **Qualification and lead times**: Casting houses buy on machine accuracy, repeatability, thermal stability, service and CNC/CAM ecosystem. There is no formal customer qualification of machine tools in the aerospace sense; shops validate through trial dies and metrology. Lead times not verified.; lead time Not verified; Makino reports building a third domestic factory to cut large-machine lead times (hypothesis, trade-press snippet). [hypothesis]
7. **Substitutes**: Buy dies from outside toolmakers or ceramic-core vendors rather than machining in-house: High; common practice [hypothesis]; Additive manufactured or hard-machined dies, high-speed hard milling in place of EDM: Medium; reduces EDM need for some geometries [hypothesis]; Chinese and Taiwanese machine builders (Qinchuan, Jier, Yeong Chin, Fair Friend) at lower cost: Medium for lower-accuracy work; lower for micron-grade dies [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Makino has built a third domestic factory in Fujiyoshida to cut lead times for large machine tools, and says early procurement of critical components will be essential as competition intensifies. Sodick reports strong orders at MACH 2026. [hypothesis] <https://mtdcnc.com/event/sodi-tech/record-mach-orders-for-sodick/>
9. **Inputs (suppliers to the makers)**: Precision spindles, linear scales, ballscrews and CNC controls (component; constrained: unknown); Cast-iron/polymer-concrete machine bases (material; constrained: no; terminal: Commodity castings); EDM brass and coated wire (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 High-purity fused silica grain and flour (`fused-silica-flour-feed`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority low

1. **Product**: Glassy (amorphous) silica made by electric-arc melting high-purity quartz sand, then crushed, milled and size-graded. Coarse grain (about 30-200 mesh) is stucco for backup coats; flour (about 200 mesh to 5-45 micron) goes into slurries and some ceramic cores. Casting grade is typically above 99.5% SiO2, low in alkali, iron and radioactivity, with very low thermal expansion (specific grades are hypothesis from general knowledge).
2. **Demand growth to 2030**: unknown; follows investment-cast blade and vane volumes (hypothesis: roughly mid single digit percent a year) (No source found in this pass; inferred from turbine and aero engine build-rate growth.) [hypothesis]
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Denka Co., Ltd. (TSE:4061), Jiangsu Pacific Quartz Co. (SSE:603688), Hubei Feilihua Quartz Glass Co. (SZSE:300395), Imerys (Euronext Paris:NK)
4. **Capacity**: unknown (No maker capacity for casting-grade fused silica found. Global fused silica is a small niche next to zircon.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Foundry qualifies slurry and stucco lots on purity, particle size distribution, slurry viscosity and shell strength/leach behaviour; aerospace primes and engine OEM specs apply for flight blades, less so for industrial gas turbine parts. Lead time estimated months for a new supplier (hypothesis). [hypothesis]
7. **Substitutes**: Zircon, alumina, mullite or aluminosilicate grain/flour in backup layers: High for backup layers (already widely used); fused silica is itself a partial substitute for zircon in non-face layers [hypothesis]; Cristobalite or quartz flours: Medium; different expansion behaviour, used in some systems [hypothesis]
8. **Shortage and pricing evidence**: Shortage: 3M sold its fused silica business in June 2025 for immaterial proceeds slightly below book value, which signals low margin and no scarcity pricing, not shortage. [verified] <https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm>
9. **Inputs (suppliers to the makers)**: High-purity quartz sand and lump (raw_material; constrained: no; terminal: Mined raw material)
10. **Expansion equipment**: Electric arc fusion furnaces, mills and classifiers (equipment; constrained: unknown)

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

### L5 High-vacuum pumps and gate valves (`high-vacuum-pumps-valves`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Turbomolecular, cryogenic, diffusion and roots/screw-booster pumps rated to 1e-4 mbar or better plus the bulk backing pumps; manual or pneumatic DN100-DN630 ISO-F/CF high-vacuum gate valves and butterfly/throttle valves, leak rate about 1e-9 mbar l/s, for VIM/VAR/DS-SX casting furnaces.
2. **Demand growth to 2030**: Not established for superalloy furnaces specifically. Demand is dominated by semiconductor wafer-fab equipment (WFE), which one source says analysts expect to grow about 20% in 2026 to about USD 145 billion; furnace-driven demand is a small fraction. (Search snippet only; no direct superalloy-furnace pump demand figure found.) [hypothesis] <https://www.vatgroup.com/news/vat-media-release-on-half-year-2026-results>
3. **Makers**: 14 makers: 12 keep_flagged, 2 not_checked; listed: VAT Group AG (SIX Swiss Exchange:VACN), Edwards Vacuum (subsidiary), Leybold GmbH (subsidiary), Ulvac Inc (Tokyo:6728), Ebara Corporation (Tokyo:6361), Shimadzu Corporation (Tokyo:7701)
4. **Capacity**: Unknown. No unit capacity figure found for pumps or valves. (No source found; VAT adding more than 700 FTE in H1 2026, over half in Malaysia, indicates capacity ramp.) [unknown] <https://www.vatgroup.com/news/vat-media-release-on-half-year-2026-results>
5. **Capacity expansions**: VAT Group (SWX:VACN); Adding more than 700 staff in H1 2026, mainly Malaysia; preparing already-installed shell capacity in Malaysia; 2026; under_construction [hypothesis] <https://www.vatgroup.com/news/vat-media-release-on-half-year-2026-results>
6. **Qualification and lead times**: Furnace OEMs specify the pump/valve model into the furnace design; leak-rate and ultimate-pressure acceptance tests at the furnace maker and user. Swapping brands is a re-specification but standard ISO flanges make it routine. Not an AS9100 or Nadcap item itself (the furnace and casting process are). Lead time not verified.; lead time Unknown; semiconductor demand may extend lead times (hypothesis). [hypothesis]
7. **Substitutes**: Different vendor of the same pump or valve type (ISO standard flanges): High: standard interfaces, several vendors worldwide. [hypothesis]; Oil diffusion pumps instead of turbo or cryo pumps for large melt chambers: High and already common in large furnaces; cheaper and tolerant of metal vapor. [hypothesis]; Chinese, Taiwanese or Korean pump and valve makers: Medium to high for non-aerospace furnaces; qualification for aerospace furnaces is by the furnace OEM. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: VAT reported record order intake driven by data center and advanced chip fab build-out; orders up 85% in H1 2026 while sales fell, indicating a backlog. This is semiconductor-driven, not a confirmed shortage for furnace users. (2026) [hypothesis] <https://www.vatgroup.com/news/vat-media-release-on-half-year-2026-results>
9. **Inputs (suppliers to the makers)**: Precision cast pump housings and rotors (component; constrained: unknown); Vacuum pump oils and diffusion pump fluids (chemical; constrained: no; terminal: Commodity fluids)
10. **Expansion equipment**: Helium leak detectors and clean-assembly test benches (equipment; constrained: unknown); Precision machining and balancing equipment for turbo rotors (equipment; constrained: unknown)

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

### L5 Calcining kilns, micronizing mills and classifiers for zircon flour (`zircon-calcining-milling-equipment`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Rotary or electric calcining kilns (about 1,000-1,400 C), wear-resistant (ceramic or zirconia-lined) ball, bead or jet mills, and air classifiers/sieving lines producing zircon flour (typically around 325-mesh down to roughly 5-45 micron median size, low iron and low radioactivity) for investment-casting shell and core slurries.
2. **Demand growth to 2030**: Unknown for the equipment itself; follows zircon flour demand, which tracks investment-cast turbine and aero blade volume (low to mid single digit to roughly 10 percent a year) (No source found for equipment-specific demand. Derived from the gas-turbine and aero casting buildout noted elsewhere in the chain. Equipment is bought only when flour capacity is added, so demand is lumpy and small relative to the general powder-processing market.) [hypothesis]
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Hosokawa Micron Corporation (incl. Hosokawa Alpine, Hosokawa Micron Powder Systems) (TSE:6277), Metso Corporation (Nasdaq Helsinki:METSO), FLSmidth & Co (Nasdaq Copenhagen:FLS), thyssenkrupp Polysius (thyssenkrupp Industrial Solutions) (subsidiary)
4. **Capacity**: Unknown. No global capacity figure exists for this equipment class; it is catalog machinery from many suppliers. (SEC full-text searches for zircon flour, classifier mills, jet mills and ball mills returned no relevant maker disclosures (only Tantech and cement/lime kiln users). No web search was used (budget limited to 1 and not spent).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Mostly commercial: the flour producer qualifies the finished flour with the foundry (particle size distribution, iron and impurity levels, shell strength), not the machine itself. Equipment needs wear-resistant, low-contamination linings and dust and radioactivity (NORM) handling. Lead time for a kiln or mill line is plausibly 6-18 months (hypothesis).; lead time about 6-18 months for engineered lines; weeks to a few months for standard mills (hypothesis) [hypothesis]
7. **Substitutes**: Buy already-ground flour from Iluka, Tronox or Chinese and Indian zircon processors instead of building mills: High; flour is traded, so capacity can be added by contract rather than new equipment [hypothesis]; Use alternative mill types (ball vs jet vs bead; electric vs fuel-fired kilns) from any vendor: High; equipment is interchangeable within limits of contamination and size spec [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Zirconia milling beads and mill liners (component; constrained: unknown); Refractory linings and heating elements for kilns (component; constrained: no; terminal: Commodity industrial refractories); Wear-resistant steel and ceramic castings for mills (material; constrained: no; terminal: Generic wear materials)
10. **Expansion equipment**: Powder-processing line fabrication and controls (service; constrained: unknown)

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

### L6 High-temperature halogen purification and CVD SiC coating for graphite (`cvd-sic-coating-and-purification`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Purified (ash typically below 5-20 ppm; semiconductor grade below 5 ppm) isostatic graphite parts, and the same parts coated with a gas-tight CVD beta-SiC layer (roughly 50-200 micrometres thick, greater than 99.999% pure for semiconductor use). Forms: heaters, susceptors and wafer carriers, crucibles, hot-zone fixtures, with machining done before coating.
2. **Demand growth to 2030**: Unknown for the turbine-furnace use. Third-party market reports (paywalled) forecast growth in SiC-coated graphite through 2032, driven by SiC and GaN power and LED/MOCVD epitaxy rather than turbines. (Only search-result snippets of market-research reports; no figures read. Turbine-casting demand follows DS/SX casting-furnace additions, which are small in graphite terms.) [hypothesis] <https://www.marketresearch.com/APO-Research-Inc-v4273/Global-SiC-Coated-Graphite-Components-44729241/>
3. **Makers**: 15 makers: 6 keep_flagged, 9 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), Mersen S.A. (Euronext Paris:MRN), SGL Carbon SE (XETRA:SGL), Morgan Advanced Materials plc (LSE:MGAM), Ferrotec Holdings Corp. (TSE:6890)
4. **Capacity**: Unknown. No total or per-maker capacity figure found. (No filing or company source read.) [unknown]
5. **Capacity expansions**: Semicera (Chinese SiC/TaC/PyC coater, listing unknown); Announced a new manufacturing facility for SiC, TaC and PyC coatings; announced [hypothesis] <https://www.semi-cera.com/news/semicera-announces-new-manufacturing-facility-for-advanced-sic-tac-and-pyc-coating-technologies/>
6. **Qualification and lead times**: Customer qualification on ash content (GDMS or glow-discharge analysis), outgassing, coating adhesion and thermal-cycling life; semiconductor and epitaxy users qualify for months. Furnace hot-zone users test in-process contamination. Lead times not found. [hypothesis]
7. **Substitutes**: Tantalum carbide (TaC) coating on graphite: Used for SiC crystal growth and some MOCVD at higher temperatures; costlier and also made by the same graphite houses (Toyo Tanso, Tokai Carbon). [hypothesis]; Pyrolytic carbon or glassy-carbon coating, or pBN coating: Feasible for lower-demand uses; weaker erosion resistance. [hypothesis]; Bulk CVD SiC or sintered SiC parts, or molybdenum/tungsten metal hot zones: Metal hot zones are standard for some vacuum furnaces; solid SiC parts are costly and hard to machine for large shapes. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Methyltrichlorosilane (MTS) and hydrogen CVD precursor gases (chemical; constrained: unknown; terminal: Commodity organosilicon chemical); Chlorine / fluorine-bearing purification gases (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Halogen purification and CVD SiC coating furnaces (equipment; constrained: unknown)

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

### L6 Graphite heaters, insulation and ceramic crucibles (`graphite-heaters-insulation`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Consumable hot-zone parts of vacuum casting furnaces (VIM, directional-solidification, single-crystal): (a) heaters, susceptors, baffles, radiation shields and mould supports machined from fine-grain, high-density, halogen-purified isostatic graphite; (b) rigid or soft graphite/carbon-fibre felt insulation and carbon-carbon composite panels; (c) ceramic melt crucibles and liners (alumina, zirconia, magnesia, spinel) for induction melting of nickel and cobalt superalloys. Exact grade (grain size, density, ash ppm) is furnace-OEM and caster specific; no primary source stating a spec was found (hypothesis). Wear items replaced on a schedule.
2. **Demand growth to 2030**: Unknown for casting-furnace hot zones. Demand follows the installed base and run-hours of VIM/DS/SX furnaces (casting capacity additions at Howmet, PCC, Doncasters, etc.), not a sized figure. Toyo Tanso plans group sales of 46.1bn JPY (FY2025) to 74bn JPY by 2030, driven by SiC semiconductors rather than casting. (No primary source sizing hot-zone graphite or crucible demand for casting; plan figure is a search snippet (hypothesis).) [unknown] <https://edinetdb.jp/company/E01223/midterm-plans/>
3. **Makers**: 12 makers: 12 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Ibiden Co., Ltd. (TSE:4062)
4. **Capacity**: Unknown worldwide and by maker for casting-grade parts. Toyo Tanso only: raising isostatic graphite base-material capacity about 30% vs 2019 by 2024, and a new Takuma plant in 2025 (JPY 5bn, capacity +50% vs 2022, reported). (Japanese trade press via search summary; articles not opened. No tonnage totals found.) [hypothesis] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (TSE:5310); Isostatic graphite capacity increase at Kagawa/Takuma sites, including new plant reported for 2025; adds about +30% vs 2019 (by 2024); about +50% vs 2022 (new plant); capex JPY 76.5bn FY24-28 plan; JPY 5bn new plant (reported); 2024-2025; unknown [hypothesis] <https://newswitch.jp/p/41808>
6. **Qualification and lead times**: Casters and furnace builders qualify graphite grade and supplier per furnace design: purity (low ash/metal ppm to avoid melt contamination and carbon pickup), density and thermal-shock behaviour, tight machining tolerance on large parts; crucibles qualified for melt cleanliness and reaction with Ni/Co/Al/Ti/Hf melts. Specifics not found in a primary source.; lead time Unknown; large blocks need weeks of baking/graphitisation cycles (hypothesis). [hypothesis]
7. **Substitutes**: Molybdenum or tungsten metal heaters and shields (all-metal hot zones): Established for some furnaces but costly and limited at the highest temperatures and in carbon-sensitive melts; partial [hypothesis]; Carbon-carbon composite instead of monolithic graphite for baffles and fixtures: Feasible; same maker pool (SGL, Mersen, Schunk) [hypothesis]; Chinese-made graphite and refractories: Available and cheaper but caster qualification and export-control risk limit use in aero/IGT castings [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (component; constrained: unknown); Zirconia/alumina melt crucibles and liquid-metal-cooling baths (component; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces and cold isostatic presses (equipment; constrained: unknown)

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

### L6 Molybdenum and tungsten powder, sintering and rolling capacity (`mo-w-powder-sintering-capacity`)

Claims by class: verified 2, management_projection 2, hypothesis 6, unknown 1 | priority low

1. **Product**: Mo and W powder (about 2-6 micron, 99.95%+ purity, unverified), sintered bar, rolled sheet and plate, TZM and Mo-La alloy mill products and drawn W wire for furnace heating elements and shields. Exact customer specifications were not found.
2. **Demand growth to 2030**: Elmet cites about +4.0% CAGR for global tungsten and molybdenum demand; furnace-specific growth unknown (Company investor presentation slide, Sept 2026) [management_projection] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026099734/ea030468201ex99-3.htm>
3. **Makers**: 7 makers: 1 keep, 4 keep_flagged, 2 not_checked; listed: Elmet Group Co. (NASDAQ (unconfirmed):ELMT), A.L.M.T. Corp. (subsidiary), Xiamen Tungsten (SSE:600549), Chongyi Zhangyuan Tungsten (China Tungsten High-Tech) (SZSE:002378), Jinduicheng Molybdenum (SSE:601958)
4. **Capacity**: Unknown in total. Elmet plans a five-fold increase in its US tungsten powder capacity; absolute tonnage not found. (Total and by-maker capacity not found in primary sources) [unknown] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
5. **Capacity expansions**: Elmet Group Co.; Five-fold expansion of tungsten powder capacity, with over $165M capex across Lewiston ME, Coldwater MI and Euclid OH; adds 5x existing tungsten powder capacity; capex more than $165M; 2026 onward; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Elmet Group Co.; About $100M toward strategic investment in Masan High-Tech Materials (H.C. Starck Solutions) with multi-year tungsten supply agreement; Oct 2026; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026106420/ea030742001ex99-1.htm>
6. **Qualification and lead times**: Furnace OEM or foundry specific purity, density and grain-structure specs, certified mill products. Not found in a primary source; hypothesis.; lead time Unknown [hypothesis]
7. **Substitutes**: Isostatic graphite heaters and felt: Already widely used in Bridgman furnaces; Mo/W preferred where carbon contamination must be avoided. Hypothesis. [hypothesis]; Tantalum or niobium shields: Costlier and also scarce; limited [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Tungsten prices roughly doubled-to-1.5x in 2026 as Chinese export curbs tightened global supply; APT around 606,000 yuan/mt in Aug 2026 after peaking near 1 million; Xiamen Tungsten medium powder 1,000 yuan/kg (2026-08) [hypothesis] <https://news.metal.com/en/newscontent/104044214-xiamen-tungsten-resumes-long-term-contract-quotations-with-apt-priced-at-606000-yuanmt>; Shortage: Elmet notes favorable pricing on tungsten products and a US Department of War $450M committed capital program for tungsten supply chain (2026-11-09) [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Shortage: Patterson-UTI cites higher tungsten powder costs (2026-11-02) [verified] <https://www.sec.gov/Archives/edgar/data/889900/000088990026000072/pten-20260930.htm>; Pricing: Western powder makers benefit from export-restriction-driven price rises and government funding [management_projection] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026099734/ea030468201ex99-3.htm>
9. **Inputs (suppliers to the makers)**: Tungsten (APT, tungsten metal powder) (raw_material; constrained: yes); Molybdenum oxide and concentrate (raw_material; constrained: unknown; terminal: Mined raw material)
10. **Expansion equipment**: Hydrogen reduction furnaces, high-temperature sintering furnaces, rolling and forging mills (equipment; constrained: unknown)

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

### L6 Large water-cooled stainless vacuum chambers and pumping (`water-cooled-vacuum-chambers`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Double-wall, water-cooled stainless steel (typically 304L/316L) pressure vessels for vacuum induction melting (VIM) and directional-solidification / single-crystal casting furnaces, rated for high vacuum, with ports for melt chamber, mold chamber, lock, observation and feedthroughs, plus the pumping train (rotary/roots backing pumps and diffusion, turbomolecular or cryo pumps) and leak-tight door seals. Built to order per furnace; melt classes roughly 25 kg to several hundred kg for casting furnaces.
2. **Demand growth to 2030**: Not quantified for chambers alone; furnace demand reported rising, notably in Asia (Web search snippet: SECO/WARWICK reported significant increased demand for aviation VIM furnaces across Asia; several 2025-26 VIM orders (Danieli to Galperti, Retech for DS casting and power-generation turbine customers, Aerolloy/PTC in India, Ellwood Quality Steels). No numeric forecast found.) [hypothesis] <https://www.secowarwick.com/en/?p=177279>
3. **Makers**: 8 makers: 6 keep_flagged, 2 not_checked; listed: ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), Retech Systems / SECO/WARWICK (Warsaw (WSE):SWG), PVA TePla (Xetra:TPE), ULVAC Inc. (TSE:6728), Danieli (Italy) (Borsa Italiana:DAN), Edwards Vacuum / Leybold (Atlas Copco) (subsidiary)
4. **Capacity**: Unknown (No furnace or chamber output figures found; builders deliver a handful of casting furnaces per year each (hypothesis from own knowledge).) [unknown]
5. **Capacity expansions**: Danieli (for Galperti Special Alloys); 8 t VIM and 10 t ESR furnace supply, start-up second half 2026; 2H 2026; announced [hypothesis] <https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces>; Aerolloy Technologies (PTC Industries); Commissioned VIM furnace for superalloys, Sept 2025; 2025-09; completed [hypothesis] <https://www.airframer.com/news/release/aerolloy-technologies-commissions-advanced-vacuum-induction-melting-vim>
6. **Qualification and lead times**: Pressure-vessel and vacuum-leak (helium mass spectrometer, typically below 1e-9 mbar l/s class) acceptance; furnace must be proven by the foundry's casting trials and customer (turbine OEM) process approval, so the whole furnace is what gets qualified. Hypothesis from own knowledge.; lead time Furnace lead times of roughly 12-24 months (hypothesis); no chamber-specific lead time found. [hypothesis]
7. **Substitutes**: Buy a complete furnace from a Western, Japanese or Chinese builder instead of a stand-alone chamber: Standard route; builders are many [hypothesis]; Air-melt plus argon-shrouded or inert-gas casting for lower-grade alloys: Not feasible for modern single-crystal and DS blades needing vacuum [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: 304L/316L stainless plate and pressure-vessel welding (material; constrained: no; terminal: yes); High-capacity vacuum pump trains (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L7 Delayed coking and rotary calcining equipment for premium coke (`delayed-coker-calciner-equipment`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Delayed coking unit (heater, paired coke drums of clad Cr-Mo steel, fractionator, hydraulic decoking system, unheading valves) and rotary kiln calciner with cooler and off-gas system, sized for premium/needle coke feedstock. Specific grade/specification not found in primary sources.
2. **Demand growth to 2030**: Unknown; no equipment orders found. Premium-coke demand is driven mainly by steel electrodes and battery anodes, with isostatic graphite a small share. (No source found in this pass.) [unknown]
3. **Makers**: 11 makers: 7 keep_flagged, 4 not_checked; listed: Fluor Corporation (NYSE:FLR), Sulzer Ltd (SIX:SUN), Engineers India Ltd (with Indian Oil R&D) (NSE:ENGINERSIN), Sinopec Engineering (Group) (subsidiary), Larsen & Toubro (NSE:LT), FLSmidth & Co (Nasdaq Copenhagen:FLS)
4. **Capacity**: Unknown. Bechtel states more than 70 licensed ThruPlus delayed coking units globally (company claim). No equipment fabrication capacity figure found. (Web search snippet only.) [hypothesis] <https://www.bechtel.com/wp-content/uploads/2026/03/ThruPlus-Delayed-Coking_2026.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Refiners buy from licensors with proven references. Coke drums need pressure-vessel code fabrication (ASME-type) in clad Cr-Mo plate; Fluor's Delayed Coking Initiative standardizes drum metallurgy and dimensions and lists licensors, clad plate makers and drum fabricators as the key groups. Calciner design is proven on pilot runs with the specific coke.; lead time Not found; a new coker plus EPC typically takes several years (hypothesis). [hypothesis] <https://www.fluor.com/services-and-expertise/innovation-and-expertise/technologies-and-processes/fluor-delayed-coking-initiative>
7. **Substitutes**: Buy calcined premium coke from existing producers or Chinese coke instead of building a coker: Feasible; the usual route for graphite makers. [hypothesis]; Synthetic/pitch-based coke from coal tar via coal-tar coking batteries instead of petroleum delayed coking: Exists for pitch coke; needs different equipment. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Chrome-moly clad steel plate for coke drums (material; constrained: unknown); High-temperature refractory brick for calciner kilns (material; constrained: unknown; terminal: Commodity-like consumable)
10. **Expansion equipment**: Delayed coker licensing, engineering and construction (service; constrained: unknown); Rotary kiln calciners and coolers (equipment; constrained: unknown)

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

### L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature (`high-temp-thermocouples-pyrometers`)

Claims by class: hypothesis 3, unknown 1 | priority low

1. **Product**: Tungsten-rhenium (types C/D/G: W5Re/W26Re, W3Re/W25Re) sheathed thermocouples for vacuum/inert furnaces up to ~2300 C; platinum-rhodium B-type (Pt30Rh/Pt6Rh) and S-type thermocouples for air/oxidizing use to ~1600-1800 C; disposable immersion tips for melts; and optical/two-colour pyrometers for non-contact melt, mold and shell temperature.
2. **Demand growth to 2030**: Unknown; likely tracks investment-casting furnace additions (single-digit to low double-digit % per year), not separately quantified (No source found that sizes this niche; inferred from turbine casting capacity expansion on the parent chain.) [hypothesis]
3. **Makers**: 11 makers: 1 keep, 1 keep_flagged, 9 not_checked; listed: AMETEK (Land Instruments International, UK) (NYSE:AME), Fortive (Fluke Process Instruments) (NYSE:FTV)
4. **Capacity**: Unknown; no maker capacity disclosed (No filings or releases quantify thermocouple or pyrometer output. Searches returned only product listings.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Calibration traceable to national standards; furnaces for aerospace casting are typically audited to AMS 2750 pyrometry (thermocouple class, system accuracy tests, uniformity surveys) and Nadcap heat-treat/pyrometry. Thermocouples are consumables replaced on schedule. Lead time for standard types likely days to weeks (hypothesis).; lead time Not evidenced; hypothesis weeks [hypothesis]
7. **Substitutes**: Pt-Rh B/S-type thermocouples instead of W-Re (air use or shorter vacuum life); optical or two-colour pyrometers instead of contact probes; Mo/Ir-Rh or other refractory thermocouples: Partial: choice depends on atmosphere and temperature; pyrometers need clear line-of-sight and emissivity compensation. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Tungsten and rhenium alloy wire (material; constrained: unknown); Platinum-rhodium wire (B/S type) (material; constrained: no; terminal: Precious metal alloy)
10. **Expansion equipment**: Calibration furnaces and reference standards (equipment; constrained: no)

### L7 Large high-pressure vessel forgings and wire-winding for CIP frames (`large-pressure-vessel-forgings`)

Claims by class: hypothesis 5, unknown 1 | priority low

1. **Product**: Forged alloy-steel cylinders, yokes and end closures for cold isostatic presses with work zones up to about 2.4 m diameter x 4.5 m, designed to ASME VIII Div. 3-type high-pressure rules, then pre-stressed with high-strength steel wire (wire-wound vessel and wire-wound frame). Exact grade and specification not found in a primary source (hypothesis: quenched and tempered Ni-Cr-Mo-V low-alloy steel, vacuum degassed, ultrasonically tested).
2. **Demand growth to 2030**: unknown (No order or installed-base data for large CIP or HIP vessels found. Only a few units a year; growth follows isostatic graphite and HIP capacity additions (see parent node).) [unknown]
3. **Makers**: 12 makers: 7 keep_flagged, 5 not_checked; listed: Japan Steel Works (TSE:5631), Kobe Steel (Kobelco) (TSE:5406), Doosan Enerbility (KRX:034020), China First Heavy Industries (SSE:601106), Japan Casting & Forging (Nippon Steel group) (subsidiary), Larsen & Toubro (heavy forgings) (NSE:LT)
4. **Capacity**: Unknown. Quintus says wire-wound technology scales to about 2000 L cylinder volume for HIPs; the 2400 x 4500 mm CIP vessel (about 20 cubic metres) delivered to Henan Lingchuang in 2023 is the largest reported. Number of forgemasters able to supply such forgings not quantified. (Search snippets from Quintus site and parent node record; not opened) [hypothesis] <https://quintustechnologies.com/products/material-densification/cold-isostatic-presses/large-cip-systems/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Pressure-equipment code approval (ASME VIII Div. 3 or equivalent PED/Chinese rules), forgemaster qualification by the press builder, ingot melt practice with vacuum degassing, ultrasonic and fracture-toughness testing, fatigue-life design for cyclic load, wire tensile certification. Specific supplier approvals not found.; lead time Unknown; hypothesis 12-24 months for heavy forgings plus winding and assembly [hypothesis] <https://quintustechnologies.com/products/material-densification/cold-isostatic-presses/large-cip-systems/>
7. **Substitutes**: Monolithic forged vessels without wire winding (heavier, thick-walled): Feasible but needs bigger ingots and forging presses; Quintus states wire winding saves up to about 50% weight [hypothesis]; Smaller or multiple CIPs, or die-moulded/vibration-moulded graphite instead of isostatic: Partial: limits block size or quality [hypothesis]; Cast or welded plate vessels: Poor for fatigue at this pressure [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Vacuum-degassed Ni-Cr-Mo-V alloy steel ingots for heavy forgings (material; constrained: unknown); High-strength steel wire for pre-stressed wire winding (material; constrained: unknown)
10. **Expansion equipment**: Very large open-die forging presses and heat-treatment furnaces (equipment; constrained: yes); Wire-winding machines for pre-stressed vessels (equipment; constrained: unknown)

### L7 Strain-gage load cells for charge/melt weighing (`load-cells-strain-gauges`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Foil strain-gage load cells (stainless or alloy-steel shear-beam or compression type, tens of kg to tonnes, OIML C3-class accuracy, temperature-compensated, mV/V or digital output) mounted with thermal isolation under VIM crucibles or charge hoppers. A VIM-specific grade is not published (hypothesis).
2. **Demand growth to 2030**: Unknown for this niche; demand follows new VIM/DS-SX furnaces, a tiny share of the global load cell market. (No source found sizing the furnace-weighing niche.) [unknown]
3. **Makers**: 9 makers: 1 keep, 5 keep_flagged, 3 not_checked; listed: Vishay Precision Group (NYSE:VPG), Columbus McKinnon (Straightpoint/Crosby digital load cells) (NASDAQ:CMCO), Mettler-Toledo International (NYSE:MTD), Illinois Tool Works (Avery Weigh-Tronix) (NYSE:ITW), MinebeaMitsumi (Minebea Intec) (TSE:6479), TE Connectivity (NYSE:TEL)
4. **Capacity**: Unknown; global load cell output is millions of units a year (hypothesis) with ample spare capacity. (No maker capacity figures found. VPG says it moved load cell manufacturing to India and China (verified).) [unknown] <https://www.sec.gov/Archives/edgar/data/1487952/000143774926005982/vpg20251231_10k.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Calibration and accuracy class certification (OIML/NTEP for legal-for-trade, not needed for process weighing); furnace builder validates thermal and vacuum compatibility. Lead time not found (hypothesis: weeks).; lead time Unknown; likely weeks [hypothesis]
7. **Substitutes**: Hydraulic or pneumatic load cells; or inferring melt weight from power/level sensors and pour-rate models: Feasible; weighing is standard and substitutes are inferior for accuracy (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Bonded foil strain gauge elements (component; constrained: no); Stainless/alloy steel spring bodies (material; constrained: no; terminal: Commodity steel bar.)
10. **Expansion equipment**: Dead-weight calibration and test rigs (equipment; constrained: unknown)

### L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads (`resonant-capacitors-water-cooled`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Film (metallized polypropylene) or film/foil power capacitors rated roughly 150-5,000 kvar, about 0.5-10 kHz (up to 70 kHz for high-frequency units), 800-3,000 V, with internal water-cooled heat-sink plates; plus water-cooled copper busbars and coil leads (often hollow copper tube) for the resonant tank circuit.
2. **Demand growth to 2030**: unknown; no source found. Follows induction furnace and vacuum casting furnace orders for turbine blade casting expansion. (No data located in SEC filings or search results.) [unknown]
3. **Makers**: 7 makers: 1 keep_flagged, 6 not_checked; listed: Vishay Intertechnology (ESTA / Phawo medium-frequency capacitors) (NYSE:VSH)
4. **Capacity**: unknown (No maker capacity figures found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace OEMs (and the induction power supply builder) specify the capacitor to the supply's frequency, voltage, kvar and cooling circuit; capacitors need type testing for ripple current, thermal rise and partial discharge, and a field record in induction melting. Not verified against a primary source.; lead time unknown (hypothesis: weeks to a few months; catalog items). [hypothesis]
7. **Substitutes**: Oil-impregnated or older paper/foil capacitors; air-cooled units for lower power: Air-cooled works only at lower kvar density; water-cooled is standard for multi-MW supplies. Substitution between brands is common because units are built to catalog kvar/frequency/voltage (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Capacitor-grade polypropylene film (metallized or foil) (material; constrained: unknown); Oxygen-free copper tube and bar for water-cooled leads (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Capacitor winding and impregnation equipment (equipment; constrained: unknown)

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

### L8 200 mm silicon wafer fab capacity for IGBT dies (`8-inch-silicon-wafer-foundry`)

Claims by class: verified 4, hypothesis 9 | priority high

1. **Product**: Processed 200 mm silicon wafers carrying 1200 V to 3300 V trench field-stop IGBT dies and freewheeling diodes, thinned and with backside implant and metal, supplied as wafers or sawn dies for module assembly (my own knowledge, hypothesis). Note some high-power IGBT is also built on 300 mm (Infineon).
2. **Demand growth to 2030**: No IGBT-specific 2030 figure found. 8-inch power demand is rising (AI data-center power ICs, discretes, IGBTs) while global 8-inch capacity falls about 2.4% in 2026 with negative growth through 1H27. (TrendForce figures read from search snippets only, not opened.) [hypothesis] <https://www.trendforce.com/news/2026/01/15/news-global-8-inch-wafer-market-tightens-samsung-giheung-s7-tsmc-closures-put-china-fabs-in-spotlight/>
3. **Makers**: 14 makers: 1 keep, 13 keep_flagged; listed: Infineon Technologies (XETRA:IFX), Mitsubishi Electric (TSE:6503), Fuji Electric (TSE:6504), Hua Hong Semiconductor (HKEX/SSE STAR:1347.HK / 688347.SS), China Resources Microelectronics (SSE STAR:688396), Hangzhou Silan Microelectronics (SSE:600460)
4. **Capacity**: Unknown in wafers per month. Global 8-inch capacity -2.4% in 2026; utilization about 85-90% in 2026 vs 75-80% in 2025; Hua Hong reportedly ran 109.5% utilization in Q3 2025. No per-maker figures verified. (Search snippets only (TrendForce, Chinese financial press).) [hypothesis] <https://www.cls.cn/detail/2369925>
5. **Capacity expansions**: Vishay Intertechnology; Building a 12-inch fab in Itzehoe next to its existing 8-inch fab; expanding Newport fab; announced [verified] <https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm>; United Microelectronics (USJC) with Denso; IGBT line on 300 mm wafers at USJC in Japan; announced [verified] <https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm>; Tower Semiconductor; Restructuring Japan operations: Tower takes full ownership of 300mm Fab 7, NTCJ takes the 200mm Fab 5; announced [verified] <https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm>; TSMC; Closing 8-inch Fab 5 by end-2027 (capacity reduction, not expansion); announced [hypothesis] <https://www.trendforce.com/news/2026/01/15/news-global-8-inch-wafer-market-tightens-samsung-giheung-s7-tsmc-closures-put-china-fabs-in-spotlight/>
6. **Qualification and lead times**: Each IGBT die needs its own process qualification at the module maker (reliability, avalanche and short-circuit ruggedness, HTRB, power cycling). A foundry change means re-qualifying the die and module. Industrial grade here, not automotive. Typical time is 12-24 months (hypothesis, own knowledge). New 8-inch capacity takes 2-3 years per TrendForce via the map record.; lead time New capacity 2-3 years (map record, TrendForce via Chinese press). [hypothesis]
7. **Substitutes**: Move IGBT die to 300 mm lines (Infineon Dresden/Villach; USJC with Denso, announced in UMC 20-F): Real but takes years and capex; relieves 8-inch but only for makers with 300 mm power processes. [verified]; SiC MOSFET dies (150/200 mm SiC fabs) instead of silicon IGBT: Partial; needs gate-drive and tank redesign and SiC supply is its own constraint. [hypothesis]; Second-source Chinese IGBT dies/foundry (Hua Hong, CR Micro, Silan, StarPower via foundries): Good for standard footprints but those lines are also full and raising prices. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: 8-inch foundries notified [withheld] price rises; Q1 to Q2 2026 average rise [withheld]; mature-node price rises extend into 2027. [hypothesis] <https://www.trendforce.com/news/2026/01/14/news-8-inch-foundries-may-raise-prices-5-20-potentially-benefiting-umc-psmc-vanguard/>; Shortage: China Resources Micro raised MOSFET/IGBT prices 10%+ in Feb 2026; Silan followed in March with 10%; Macmic about 10% on some IGBT; Jiejie Micro 10-20%. [hypothesis] <https://www.cls.cn/detail/2369925>; Pricing: Foundry price rises of [withheld] on 8-inch; extension into 2027 forecast. [hypothesis] <https://www.trendforce.com/presscenter/news/20260630-13127.html>
9. **Inputs (suppliers to the makers)**: Silicon wafers (200 mm epi and float-zone substrates) (material; constrained: unknown)
10. **Expansion equipment**: Used and refurbished 200 mm fab tools (implant, etch, furnace, backgrinding, backside process) (equipment; constrained: unknown)

### L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates (`amb-dbc-ceramic-substrates`)

Claims by class: hypothesis 7 | priority medium

1. **Product**: Ceramic plate with copper bonded on both sides: alumina (Al2O3) or AlN (about 170-200 W/mK) for DBC; Si3N4 (about 80-90 W/mK, high fracture toughness, typically 0.32 mm) with 0.3-0.8 mm oxygen-free copper for AMB. Supplied as master cards or etched, Ni/Ag-plated circuit substrates for 1200-3300 V modules.
2. **Demand growth to 2030**: About 12.5% CAGR 2025-2031 for SiN AMB substrates (one market report); low confidence. (Market-research figure surfaced in a search snippet; not opened. Driver is EV SiC inverters.) [hypothesis] <https://www.eenewseurope.com/en/ngk-looks-to-europe-as-it-doubles-power-substrate-production/>
3. **Makers**: 9 makers: 2 keep, 3 keep_flagged, 4 not_checked; listed: Rogers Corporation (curamik) (NYSE:ROG), NGK Insulators / NGK Electronics Devices (TSE:5333), Kyocera (TSE:6971), Ferrotec Holdings (TSE:6890), Denka (TSE:4061), Maruwa (TSE:5344)
4. **Capacity**: Total unknown. NGK alone: AMB output from about 100,000 to about 250,000 units/month (2.5x) by FY2026 per its plan. (Only NGK's own plan found; no verified industry total.) [hypothesis] <https://www.mynewsdesk.com/ngk/pressreleases/ngk-decides-to-increase-production-capacity-of-amb-substrates-for-power-semiconductor-modules-by-approximately-2-dot-5-times-3312158>
5. **Capacity expansions**: NGK Insulators (NGK Electronics Devices, NCDK, Malaysia); Raise AMB substrate capacity about 2.5x to about 250,000 units/month by FY2026; [withheld] investment; also studying a European base; sales target [withheld] by FY2030; adds about +150,000 units/month; capex JPY 5bn; by FY2026; announced [hypothesis] <https://www.mynewsdesk.com/ngk/pressreleases/ngk-decides-to-increase-production-capacity-of-amb-substrates-for-power-semiconductor-modules-by-approximately-2-dot-5-times-3312158>
6. **Qualification and lead times**: Module makers qualify each substrate source per module design (thermal cycling, partial discharge, peel strength, void rate); automotive PPAP/IATF 16949 for EV use. Lead time hypothesis: 6-18 months. Not verified.; lead time unknown [hypothesis]
7. **Substitutes**: Alumina or AlN DBC instead of Si3N4 AMB: Good for 1200 V Si IGBT industrial modules; worse cycling life for SiC at high power density. [hypothesis]; Direct-plated copper (DPC) or thick-film substrates: Lower current and power only; not for 100+ kW modules. [hypothesis]; Insulated metal substrate or moulded/lead-frame modules: Limited to lower voltage and power. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity silicon nitride powder (raw_material; constrained: unknown); High-purity aluminium nitride powder (raw_material; constrained: unknown); Oxygen-free copper foil/sheet and Ag-Cu-Ti active braze paste (material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Vacuum and controlled-atmosphere brazing and DBC belt furnaces (equipment; constrained: unknown)

### L8 Graphite felt insulation and carbon-carbon composite baffles (`graphite-felt-cc-composites`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Soft felt (rayon- or PAN-based, graphitised, a few mm thick), rigid felt boards and cylinders (felt bonded with resin or CVI carbon, then graphitised and purified), and carbon-carbon (C/C) composite plates, baffles, bolts and shields. Low-ash, high-purity grades for vacuum furnaces at about 1500-2000+ C. Grades and densities are hypothesis (vendor marketing pages only).
2. **Demand growth to 2030**: unknown (No source found for felt or C/C growth. Derived demand follows casting furnace builds and wear replacement; larger users are PV and semiconductor furnaces.) [unknown]
3. **Makers**: 10 makers: 6 keep_flagged, 4 not_checked; listed: SGL Carbon SE (XETRA:SGL), Mersen S.A. (Calcarb) (Euronext Paris:MRN), Toyo Tanso Co., Ltd. (TSE:5310), Kureha Corporation (TSE:4023), Hunan Jinbo (Jinbo Co.) (SSE STAR:688598), Hunan Boyun New Materials (SZSE:002297)
4. **Capacity**: unknown (No maker capacity found; not disclosed in SEC filings (zero hits for graphite felt, rigid graphite insulation or carbon felt in 10-K/20-F).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace OEM and foundry qualification on ash and purity, outgassing, thermal conductivity and dimensional stability over cycles. Lead times unknown (hypothesis: months for a custom hot-zone set).; lead time unknown [hypothesis]
7. **Substitutes**: Molybdenum or tungsten radiation shields in an all-metal hot zone: Established alternative for some furnaces but heavier and costlier; graphite hot zones dominate DS/SX casting [hypothesis]; Ceramic fibre or alumina insulation: Limited to lower temperature or oxidising atmospheres; not suited above ~1600 C in vacuum [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Rayon, PAN and pitch fibre precursors and carbon felt (raw_material; constrained: unknown); (self) (component; constrained: no; terminal: yes)
10. **Expansion equipment**: High-temperature graphitisation and CVI furnaces (equipment; constrained: unknown)

### L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining (`graphite-graphitisation-furnaces-cip-presses`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Cold isostatic presses (CIP, up to ~2,000 bar, vessels several metres long), Acheson/LWG graphitisation furnaces (above ~2,800 C), halogen purification furnaces and large-format graphite machining centres, used to make isostatic graphite blocks.
2. **Demand growth to 2030**: unknown; no figure found for equipment demand. Isostatic graphite demand is driven by semiconductors, solar and hot-zone use. (Not found within the single web search allowed.) [unknown]
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Seco/Warwick (subsidiary)
4. **Capacity**: unknown (No installed-base data for CIPs or graphitisation furnaces found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment must hold uniform pressure and temperature to give isotropic, defect-free blocks; purification and furnace profiles are proprietary to each graphite maker. Lead times are likely 1-2+ years for large CIPs (hypothesis).; lead time Hypothesis: 12-24+ months [hypothesis]
7. **Substitutes**: Extruded or vibration-moulded graphite instead of isostatic graphite: Lower grade; not accepted for the finest hot-zone and semiconductor uses. [hypothesis]; C/C composite or refractory metal parts: Partial [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Premium coke and binder pitch for isostatic graphite (raw_material; constrained: unknown; terminal: Raw material); Large pressure-vessel forgings and wire winding for CIP and HIP vessels (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (`isostatic-graphite-blocks-purification`)

Claims by class: hypothesis 9 | priority low

1. **Product**: Fine-grain isostatic graphite blocks (typically grain 5-20 micron, density about 1.75-1.90 g/cm3, near-isotropic), halogen-purified to low ash for furnace heaters, baffles and susceptors; supplied as rectangular blocks, cylinders and rings, with press size limiting machined part size. No DS/SX casting-furnace spec found; grade detail is hypothesis.
2. **Demand growth to 2030**: Unknown for the turbine-casting use; no sourced growth forecast found. Broad Chinese special-graphite output grew from 55,935 t (2020) to 121,339 t (2024), about 2.2x in four years (about 21% CAGR), per an industry-association figure. (Industry-body figure seen only as a search snippet; covers all special graphite, including molded; arithmetic CAGR is mine. Turbine-specific demand not found.) [hypothesis] <https://www.chyxx.com/industry/1224709.html>
3. **Makers**: 10 makers: 2 keep_flagged, 8 not_checked; listed: Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Ibiden Co., Ltd. (TSE:4062)
4. **Capacity**: Global total unknown. China special-graphite output about 121,000 t in 2024 (all fine-structure, molded plus isostatic). Named plants: Yunnan Five-Star (Wuxing) Phase II targeting 65,000 t/yr in 2025 (isostatic, >99.99% purity, reported); Mersen Columbia, Tennessee designed 2,000 t/yr, planned 4,000 t/yr by end-2024; Dongfang Tanso sold about 13,600 t of special graphite in 2024. (All figures are press or search snippets that I could not open; sales volumes are not capacity. Capacity for Toyo Tanso, Tokai Carbon, SGL, Entegris POCO, Ibiden, Schunk not found.) [hypothesis] <https://news.metal.com/newscontent/103455252-The-annual-capacity-of-Wuxing-Graphite-Phase-II-will-reach-65000-mt>
5. **Capacity expansions**: Yunnan Five-Star New Material (Wuxing); Phase II isostatic graphite, target 65,000 t/yr; adds up to 65,000 t/yr (reported); lines started May 2025; target within 2025; under_construction [hypothesis] <https://news.metal.com/newscontent/103455252-The-annual-capacity-of-Wuxing-Graphite-Phase-II-will-reach-65000-mt>; Mersen; Columbia, Tennessee isostatic graphite plant, 2,000 to 4,000 t/yr plan; adds 2,000 t/yr increment (plan by end-2024); plan to end-2024; unknown [hypothesis] <https://www.wardsauto.com/news/archive-auto-Synthetic-graphite-manufacturer-Mersen-opens-tennessee-plant/688248/>
6. **Qualification and lead times**: For furnace parts the buyer checks density, grain size, flexural strength, ash and metal impurity (halogen-purified for contamination-sensitive hot zones), and block size and homogeneity; qualification is usually part of the furnace builder's or casting house's hot-zone design. Specific DS/SX casting qualification not found.; lead time Not found; production cycle of the block is months (hypothesis). [hypothesis]
7. **Substitutes**: Extruded or vibration-molded graphite (coarser grain): Usable for large, less demanding hot-zone parts; lower strength and uniformity; commonly used where size exceeds isostatic press limits. [hypothesis]; Carbon-carbon composite heaters, baffles and bolts: Strong substitute for baffles, fasteners and some heaters, but made from different supply chain (carbon fibre, CVI). [hypothesis]; Molybdenum or tungsten metal hot zones: Established in some vacuum furnaces; costly and heavy; possible for smaller furnaces. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: No price increases, allocation or prepayment found. Dongfang Tanso reported lower special-graphite volume and price in 2024 amid weak solar demand and competition, signalling oversupply in China rather than pricing power. [hypothesis] <https://q.stock.sohu.com/cn/832175/srgc.shtml>
9. **Inputs (suppliers to the makers)**: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite (raw_material; constrained: unknown); Halogen gases (chlorine/freon) for purification (chemical; constrained: no; terminal: Commodity gas)
10. **Expansion equipment**: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining (equipment; constrained: unknown); Halogen purification furnaces (equipment; constrained: unknown)

### L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) (`module-packaging-equipment`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority low

1. **Product**: Production and test tools for 1200V+ IGBT/SiC power modules: pressure silver-sintering presses, die bonders, heavy Al/Cu wire and ribbon wedge bonders, clip attach and terminal/pin welders, power-cycling and burn-in/test systems.
2. **Demand growth to 2030**: Not found for this equipment; follows SiC/IGBT module volume growth (No source found in the searches made.) [unknown]
3. **Makers**: 9 makers: 3 keep, 3 keep_flagged, 3 not_checked; listed: Kulicke and Soffa Industries (NASDAQ:KLIC), Aehr Test Systems (NASDAQ:AEHR), ASMPT (HKEX:0522), BE Semiconductor Industries (Besi) (Euronext Amsterdam:BESI), Mycronic (MRSI Systems) (Nasdaq Stockholm:MYCR), Amtech Systems (NASDAQ:ASYS)
4. **Capacity**: Unknown (No unit output figures found for any maker.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Module makers qualify each tool and process (sintering pressure/temperature profile, bond pull/shear strength, power-cycling lifetime) before volume production; tool-level qualification is routine and customer-specific. Lead times not found. [hypothesis]
7. **Substitutes**: Solder die attach and Al wire bonding (conventional process): Feasible for Si IGBT and lower-reliability needs; sintering plus Cu bonding preferred for SiC and high-temperature cycling (one 2025 paper reports 10-30X power-cycling improvement over high-lead solder). [hypothesis]; Outsourced module assembly (OSAT such as Amkor) instead of buying tools: Amkor 10-K says it builds multi-die SiC power modules with copper clip interconnect [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Silver sintering paste and film (die attach material) (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L8 4H-SiC substrates (150/200 mm) (`sic-substrates`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Polished single-crystal 4H silicon carbide wafers, 150 mm and 200 mm, n-type conductive (about 350 um thick) for power MOSFET and diode dies, with low micropipe and basal-plane-dislocation density; sold bare or as epitaxial wafers. Semi-insulating SiC (RF and optical) is a separate niche.
2. **Demand growth to 2030**: No verified 2030 substrate figure. 2024 N-type substrate revenue fell 9% to about 1.04B USD (TrendForce); long-term demand described as strong with 200 mm roadmap. Growth rate to 2030 unknown. (Search snippet only; no 2030 number found.) [hypothesis] <https://iconnect007.com/article/145294/global-sic-substrate-revenue-declines-9-in-2024-longterm-demand-remains-strong-as-8inch-roadmap-gains-momentum/145291/ein>
3. **Makers**: 12 makers: 2 keep, 7 keep_flagged, 3 not_checked; listed: Wolfspeed (NYSE:WOLF), Coherent Corp. (NYSE:COHR), SICC Co., Ltd. (山东天岳... no: 山东烁... see note) Shandong Tianyue Advanced Materials is a separate firm; SICC here = SICC (天岳先进) (SSE STAR:688234), Resonac Holdings (TSE:4004), SK Siltron CSS (subsidiary), Soitec (SmartSiC) (Euronext Paris:SOI)
4. **Capacity**: Not found in total. Market is oversupplied by Chinese capacity (hypothesis). Wolfspeed says it completed device capacity move from 150 to 200 mm in fiscal 2025. (No capacity figures in SEC searches or the one web search.) [unknown] <https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm>
5. **Capacity expansions**: Wolfspeed; 200 mm SiC materials portfolio launched 2025 and device capacity moved to 200 mm; capex cut per map record; completed [verified] <https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm>; Coherent; Industry-first 200 mm semi-insulating SiC substrates; large-volume manufacturing of 100/150/200 mm; completed [verified] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm>
6. **Qualification and lead times**: Device makers qualify substrates by wafer lot: defect density (micropipes, BPD, TSD), resistivity, bow/warp, then epi and device reliability. Auto grade takes 1-2 years; industrial induction-furnace use is less strict. Hypothesis from own knowledge.; lead time Unknown; qualification of a new substrate source about 6-18 months (hypothesis) [hypothesis]
7. **Substitutes**: Silicon IGBT modules instead of SiC MOSFET modules: Good for induction furnaces at lower frequency; SiC allows higher frequency. Already mainstream. [hypothesis]; GaN or Si-based wafer approaches (SmartSiC bonded layer on poly-SiC reduces substrate use): Partial; SmartSiC reuses the donor crystal and is early. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found; 2024 substrate revenue fell 9% and Chinese makers gained share, signalling oversupply and price pressure. (2025-05) [hypothesis] <https://iconnect007.com/article/145294/global-sic-substrate-revenue-declines-9-in-2024-longterm-demand-remains-strong-as-8inch-roadmap-gains-momentum/145291/ein>; Pricing: Weak: Chinese supply and soft EV demand are pushing wafer prices down (own knowledge plus the snippet on steep price declines). (2025-05) [hypothesis] <https://www.trendforce.com/presscenter/news/20250512-12574.html>
9. **Inputs (suppliers to the makers)**: High-purity SiC powder source material (raw_material; constrained: unknown; terminal: Powder feedstock); High-purity graphite crucibles with TaC/SiC coating (component; constrained: unknown)
10. **Expansion equipment**: SiC PVT crystal growth furnaces (induction-heated) (equipment; constrained: unknown); SiC wire/laser slicing, grinding, CMP polishing and inspection tools (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 Aeroderivative gas turbines (on-site / behind-the-meter power) `gt-aeroderivative` (researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (researched; constrained: unknown)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (researched; constrained: unknown)
      - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes)
        - L5 Hydraulic cylinders, pumps and heavy cast/fabricated press frames `heavy-steel-plate-hydraulic-components` (not researched; terminal: Generic heavy-machinery components, not decomposed further; constrained: unknown)
        - L5 Superalloy and alloy-steel ingots and billets `superalloy-ingot-billet` (not researched; constrained: unknown)
        - L5 Vacuum arc and electroslag remelting furnaces (VAR/ESR) `vacuum-remelt-furnaces` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) `superalloy-melt-stock` (not researched; constrained: yes)
      - L4 Titanium billet `titanium-mill-products` (not researched; constrained: unknown)
      - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (researched; constrained: unknown)
        - L5 Furnace controls, thermocouples and process software `furnace-controls-software-var` (not researched; constrained: no)
        - L5 Heavy fabricated chambers `large-fabricated-vessels-melt` (not researched; constrained: unknown)
        - L5 High-pressure gas quench blowers, motors and heat exchangers `hpgq-quench-blowers-heat-exchangers` (not researched; constrained: unknown)
        - L5 High-purity graphite hot-zone parts and carbon felt insulation for furnaces `furnace-hot-zone-graphite-insulation` (not researched; constrained: unknown)
        - L5 Molybdenum and tungsten heating elements, shields `molybdenum-tungsten-heating-elements` (not researched; terminal: Refractory metal commodity inputs; constrained: unknown)
        - L5 Vacuum pumps, halogen gas handling and scrubbers `furnace-vacuum-pumps-gas-scrubbing` (not researched; constrained: unknown)
    - L3 Steel scrap, Cr-Mo ferroalloys and foundry sand `alloy-steel-scrap-ferroalloys` (not researched; terminal: Commodity raw materials.; constrained: no)
    - L3 Very large steel ingots, castings and forgings (100+ tonne pieces) `large-steel-castings-forgings-heavy` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L3 Very large vertical lathes, boring mills and heat-treat furnaces `heavy-machining-boring-mills` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (researched; constrained: unknown)
    - L3 Ceramic matrix composites (SiC/SiC) for hot-section parts `cmc-components` (researched)
      - L4 CVI/CVD furnaces for CMC and fibre coating `cvi-furnaces-cmc` (not researched; constrained: unknown)
      - L4 Methyltrichlorosilane and other silane precursors `cvi-precursor-gases` (not researched; terminal: Commodity chemical; constrained: unknown)
      - L4 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface `sic-fibre` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 Thermal barrier, bond and environmental barrier coatings `tbc-bond-coatings-aero` (not researched; constrained: unknown)
    - L3 Certified welders and brazers (labor) `certified-welders-brazers` (not researched; terminal: Labor skill pool; constrained: yes)
    - L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings `mcraly-bond-coats` (researched)
      - L3 Cobalt (superalloy grade) `cobalt` (researched)
        - L4 Cobalt hydroxide / mixed sulfide intermediates (DRC, Indonesia HPAL) `copper-nickel-ore-cobalt-byproduct` (not researched; terminal: Mined by-product of copper and nickel; constrained: yes)
        - L4 Solvent-extraction / electrowinning refinery equipment `cobalt-refining-equipment` (not researched; constrained: unknown)
      - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (researched)
        - L4 Aluminum powder/granules for thermite reduction `aluminum-powder-aluminothermic` (not researched; terminal: Commodity; constrained: no)
        - L4 Chromium electrolysis cells and chromic acid or chrome alum solution plant `chromium-electrowinning-cells` (not researched; constrained: unknown)
        - L4 Chromium oxide (Cr2O3) from chromite ore `chromite-ore-chromium-oxide` (not researched; terminal: Mined raw material and basic chemical; constrained: unknown)
        - L4 Vacuum degassing and de-hydrogenation furnaces `vacuum-degassing-furnaces` (not researched; constrained: unknown)
      - L4 Gas atomisers (VIGA/EIGA) for powder `vigaeiga-atomizers` (not researched; constrained: unknown)
      - L4 Heavy rare earth separation (yttrium oxide 99.9%+) `heavy-rare-earth-separation-yttrium` (researched; constrained: yes)
        - L5 Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic `rare-earth-extractants-acids` (not researched; terminal: Commodity process chemicals; constrained: unknown)
        - L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) `heavy-ree-feedstock-ionic-clay-monazite` (not researched; terminal: Mined raw material; constrained: yes)
        - L5 Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation `rare-earth-solvent-extraction-equipment` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Plasma spray / HVOF / CVD coating equipment `coating-equipment-aero` (not researched; constrained: unknown)
      - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no)
        - L5 Vacuum plasma chambers, robotic manipulators, powder feeders `vacuum-chambers-robots` (not researched; constrained: unknown)
    - L3 Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles `metal-am-powder-bed-machines` (not researched; constrained: unknown)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (researched; constrained: unknown) (seen above)
    - L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings `sx-ds-eq-castings` (researched; constrained: yes)
      - L3 Ceramic cores and investment shell systems `ceramic-cores-shell` (researched; constrained: yes)
        - L4 Ceramic additive printers and slurries `core-3d-printers` (researched; constrained: no)
          - L5 High-purity fused silica grain and flour `fused-silica-flour-feed` (researched; constrained: no)
            - L6 Electric arc fusion furnaces, mills and classifiers `fused-silica-melting-furnaces` (not researched; constrained: unknown)
            - L6 High-purity quartz sand and lump `high-purity-quartz-sand` (not researched; terminal: Mined raw material; constrained: no)
          - L5 Photocurable ceramic slurry (silica/alumina/zircon in resin) `photocurable-ceramic-slurry` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L4 Ceramic core injection tooling and additive core printers `core-tooling-am` (researched; constrained: unknown)
          - L5 Hardened tool steel and carbide die stock `tool-steel-die-blocks` (not researched; terminal: Commodity metal stock; constrained: no)
          - L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting `core-die-machining-equipment` (researched; constrained: unknown)
            - L6 Cast-iron/polymer-concrete machine bases `machine-tool-castings-granite` (not researched; terminal: Commodity castings; constrained: no)
            - L6 EDM brass and coated wire `edm-wire-electrode` (not researched; constrained: unknown)
            - L6 Precision spindles, linear scales, ballscrews and CNC controls `precision-spindles-scales-controls` (not researched; constrained: unknown)
          - L5 Photocurable ceramic slurry (silica/alumina/zircon in resin) `photocurable-ceramic-slurry` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass) (seen above)
        - L4 High-temperature core firing furnaces and leaching autoclaves `core-firing-kilns` (not researched; terminal: Generic industrial furnaces; makers not researched; constrained: unknown)
        - L4 Precision core injection dies and presses `core-injection-tooling` (researched; constrained: unknown)
          - L5 Hardened tool steel (H13-class) die blocks `hardened-tool-steel` (not researched; terminal: Commodity specialty steel; constrained: no)
          - L5 High-precision 5-axis milling, EDM and jig-grinding machines for die cutting `core-die-machining-equipment` (researched; constrained: unknown) (seen above)
        - L4 Zircon sand/flour and fused silica flour `calcined-zircon-flour` (researched; constrained: unknown)
          - L5 Calcining kilns, micronizing mills and classifiers for zircon flour `zircon-calcining-milling-equipment` (researched; constrained: unknown)
            - L6 Powder-processing line fabrication and controls `zircon-calcining-milling-equipment-fab` (not researched; constrained: unknown)
            - L6 Refractory linings and heating elements for kilns `refractory-lining-bricks` (not researched; terminal: Commodity industrial refractories; constrained: no)
            - L6 Wear-resistant steel and ceramic castings for mills `mill-wear-castings-steel` (not researched; terminal: Generic wear materials; constrained: no)
            - L6 Zirconia milling beads and mill liners `bead-mill-media` (not researched; constrained: unknown)
          - L5 High-purity fused silica grain and flour `fused-silica-flour-feed` (researched; constrained: no) (seen above)
          - L5 Zircon-bearing heavy mineral sands concentrate and primary zircon `heavy-mineral-sands-zircon-concentrate` (not researched; terminal: Mined mineral; cannot be decomposed meaningfully further; constrained: yes)
      - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (researched; constrained: yes)
        - L3 Cobalt (superalloy grade) `cobalt` (researched) (seen above)
        - L3 Hafnium `hafnium` (researched)
          - L4 Nuclear-grade zirconium feed (hafnium source) `zirconium-hafnium-nuclear-zirconium-feed` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L4 Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces `rhenium-hafnium-refining-equipment` (not researched; constrained: unknown)
          - L4 Zircon sand / zirconium oxychloride feedstock `zircon-sand` (not researched; terminal: Mined raw material; constrained: unknown)
        - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (researched) (seen above)
        - L3 Rhenium (metal pellets, ammonium perrhenate) `rhenium` (researched; constrained: unknown)
          - L4 Ion-exchange resins and scrubbing equipment for rhenium capture `rhenium-recovery-ion-exchange-resin` (not researched; constrained: unknown)
          - L4 Molybdenite concentrate from copper-moly mines `molybdenite-concentrate` (not researched; terminal: Mined raw material; constrained: yes)
          - L4 Molybdenite concentrate roaster off-gas (rhenium feedstock) `molybdenite-concentrate-roaster-gas` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L4 Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces `rhenium-hafnium-refining-equipment` (not researched; constrained: unknown) (seen above)
          - L4 Rhenium-bearing superalloy scrap and revert `rhenium-bearing-superalloy-scrap` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L3 Tantalum metal (superalloy grade) `tantalum` (researched)
          - L4 Electron-beam and vacuum melting furnaces for refractory metals `electron-beam-melting-furnaces` (not researched; constrained: unknown)
          - L4 Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) `tantalum-chemical-separation` (not researched; constrained: unknown)
          - L4 Superalloy revert and scrap `superalloy-scrap-revert` (not researched; terminal: Recycled feed; constrained: unknown)
          - L4 Tantalum ore concentrate (tantalite, Ta2O5 basis) `tantalum-concentrate` (not researched; terminal: Mined raw material; constrained: yes)
        - L3 Tungsten (APT, tungsten metal powder) for superalloy melting `tungsten` (researched)
          - L4 APT refinery equipment (autoclaves, ion exchange, crystallizers) `apt-refinery-equipment` (not researched; constrained: unknown)
          - L4 Ammonium paratungstate (APT) `ammonium-paratungstate` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L4 Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder `apt-hydrogen-reduction-furnaces` (not researched; constrained: unknown)
          - L4 Tungsten ore concentrate (scheelite, wolframite) `tungsten-concentrate-scheelite-wolframite` (not researched; terminal: Mined raw material.; constrained: yes)
          - L4 W-bearing superalloy revert and scrap `tungsten-superalloy-scrap-revert` (not researched; terminal: Recycled feedstock stream.; constrained: unknown)
        - L4 Nickel class 1 (pellet, briquette, rounds) `nickel-class1` (not researched; terminal: Commodity metal; constrained: no)
        - L4 Niobium / ferroniobium for Alloy 718 `niobium-ferroniobium` (not researched; terminal: Raw material; constrained: unknown)
        - L4 Superalloy revert and scrap `superalloy-scrap-revert` (not researched; terminal: Recycled feed; constrained: unknown) (seen above)
        - L4 VIM crucible and ceramic refractory liners `vim-crucibles-refractories` (not researched; constrained: unknown)
        - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes)
          - L5 High-vacuum pumps and gate valves `high-vacuum-pumps-valves` (researched; constrained: no)
            - L6 Helium leak detectors and clean-assembly test benches `helium-leak-test-equipment` (not researched; constrained: unknown)
            - L6 Precision cast pump housings and rotors `pump-rotor-housing-castings` (not researched; constrained: unknown)
            - L6 Precision machining and balancing equipment for turbo rotors `rotor-balancing-5-axis-machining` (not researched; constrained: unknown)
            - L6 Vacuum pump oils and diffusion pump fluids `vacuum-pump-fluids` (not researched; terminal: Commodity fluids; constrained: no)
          - L5 Isostatic graphite heaters and molybdenum/tungsten hot zone parts `high-purity-graphite-hot-zones` (researched; constrained: unknown)
            - L6 Cold isostatic presses and Acheson/LWG graphitisation furnaces `cip-graphitization-furnaces` (researched; constrained: unknown)
              - L7 Graphitising furnace power supply, resistor cores and electrodes `graphitisation-furnace-power-electrodes` (not researched; terminal: Generic electrical and carbon commodities; constrained: no)
              - L7 Large high-pressure vessel forgings and wire-winding for CIP frames `large-pressure-vessel-forgings` (researched; constrained: unknown)
                - L8 High-strength steel wire for pre-stressed wire winding `high-strength-steel-winding-wire` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
                - L8 Vacuum-degassed Ni-Cr-Mo-V alloy steel ingots for heavy forgings `vessel-steel-ingots-vacuum-degassed` (not researched; constrained: unknown)
                - L8 Very large open-die forging presses and heat-treatment furnaces `large-open-die-forging-presses` (not researched; constrained: yes)
                - L8 Wire-winding machines for pre-stressed vessels `wire-winding-machines` (not researched; constrained: unknown)
            - L6 High-temperature halogen purification and CVD SiC coating for graphite `cvd-sic-coating-and-purification` (researched; constrained: unknown)
              - L7 Chlorine / fluorine-bearing purification gases `halogen-purification-gases` (not researched; terminal: Commodity chemical; constrained: no)
              - L7 Halogen purification and CVD SiC coating furnaces `graphite-purification-furnaces` (not researched; constrained: unknown)
              - L7 Methyltrichlorosilane (MTS) and hydrogen CVD precursor gases `methyltrichlorosilane-sic-precursor` (not researched; terminal: Commodity organosilicon chemical; constrained: unknown)
              - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (researched; constrained: unknown)
                - L9 Halogen gases (chlorine/freon) for purification `halogen-gases-purification` (not researched; terminal: Commodity gas; constrained: no)
                - L9 Halogen purification furnaces `graphite-purification-halogen` (not researched; constrained: unknown)
            - L6 Molybdenum and tungsten powder, sintering and rolling capacity `mo-w-powder-sintering-capacity` (researched; constrained: unknown)
              - L7 Hydrogen reduction furnaces, high-temperature sintering furnaces, rolling and forging mills `hydrogen-reduction-and-sintering-furnaces` (not researched; constrained: unknown)
            - L6 Premium petroleum/coal-tar coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (researched; constrained: unknown)
              - L7 Decant oil (FCC slurry oil) and coal tar feedstock `decant-oil-coal-tar-feedstock` (not researched; terminal: Refinery and coke-oven by-product commodity; constrained: unknown)
              - L7 Delayed coking and rotary calcining equipment for premium coke `delayed-coker-calciner-equipment` (researched; constrained: unknown)
                - L8 Chrome-moly clad steel plate for coke drums `coke-drum-clad-steel-plate` (not researched; constrained: unknown)
                - L8 Delayed coker licensing, engineering and construction `delayed-coker-epc-licensing` (not researched; constrained: unknown)
                - L8 High-temperature refractory brick for calciner kilns `refractory-kiln-lining` (not researched; terminal: Commodity-like consumable; constrained: unknown)
                - L8 Rotary kiln calciners and coolers `rotary-calciner-kilns` (not researched; constrained: unknown)
          - L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software `large-vacuum-chambers-controls` (researched; constrained: unknown)
            - L6 Furnace process control software, thermal control and precision weighing/load cells `furnace-control-software-weighing` (researched; constrained: unknown)
              - L7 High-purity graphite heaters, insulation and baffles for DS/SX hot zones `furnace-hot-zone-graphite-heaters` (researched; constrained: unknown)
                - L8 Calcined petroleum/pitch coke and coal-tar pitch binder `needle-pitch-coke-binder` (not researched; terminal: Refinery and coke-oven by-products; constrained: no)
                - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (researched; constrained: unknown)
                  - L9 High-temperature graphitisation and CVI furnaces `cvi-cvd-furnaces-felt` (not researched; constrained: unknown)
                  - L9 Rayon, PAN and pitch fibre precursors and carbon felt `rayon-pan-pitch-carbon-fiber-felt-precursor` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
                - L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining `graphite-graphitisation-furnaces-cip-presses` (researched; constrained: unknown)
                - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (researched; constrained: unknown) (seen above)
              - L7 High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature `high-temp-thermocouples-pyrometers` (researched; constrained: unknown)
                - L8 Calibration furnaces and reference standards `thermocouple-calibration-furnaces` (not researched; constrained: no)
                - L8 Platinum-rhodium wire (B/S type) `platinum-rhodium-wire` (not researched; terminal: Precious metal alloy; constrained: no)
                - L8 Tungsten and rhenium alloy wire `tungsten-rhenium-wire` (not researched; constrained: unknown)
              - L7 PLC, SCADA and multi-zone power/temperature controllers `plc-scada-industrial-controllers` (not researched; constrained: unknown)
              - L7 Strain-gage load cells for charge/melt weighing `load-cells-strain-gauges` (researched; constrained: no)
                - L8 Bonded foil strain gauge elements `foil-strain-gauge-elements` (not researched; constrained: no)
                - L8 Dead-weight calibration and test rigs `load-cell-calibration-test-rigs` (not researched; constrained: unknown)
                - L8 Stainless/alloy steel spring bodies `load-cell-spring-body-steel` (not researched; terminal: Commodity steel bar.; constrained: no)
            - L6 Graphite heaters, insulation and ceramic crucibles `graphite-heaters-insulation` (researched; constrained: unknown)
              - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (researched; constrained: unknown) (seen above)
              - L8 Graphitisation furnaces, large cold isostatic presses and large-format graphite machining `graphite-graphitisation-furnaces-cip-presses` (researched; constrained: unknown) (seen above)
              - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (researched; constrained: unknown) (seen above)
            - L6 High-power medium-frequency induction power supplies (IGBT/SiC inverters) `mf-induction-power-supplies` (researched; constrained: unknown)
              - L7 High-current IGBT and SiC MOSFET power modules (1200V and above) `sic-igbt-power-modules` (researched; constrained: unknown)
                - L8 200 mm silicon wafer fab capacity for IGBT dies `8-inch-silicon-wafer-foundry` (researched; constrained: yes)
                  - L9 Silicon wafers (200 mm epi and float-zone substrates) `ai-chips:silicon-wafers-300mm` (not researched; constrained: unknown)
                  - L9 Used and refurbished 200 mm fab tools (implant, etch, furnace, backgrinding, backside process) `200mm-wafer-fab-tools` (not researched; constrained: unknown)
                - L8 4H-SiC substrates (150/200 mm) `sic-substrates` (researched; constrained: unknown)
                  - L9 High-purity SiC powder source material `high-purity-sic-powder` (not researched; terminal: Powder feedstock; constrained: unknown)
                  - L9 SiC PVT crystal growth furnaces (induction-heated) `pvt-sic-growth-furnaces` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
                  - L9 SiC wire/laser slicing, grinding, CMP polishing and inspection tools `sic-wafering-polishing-equipment` (not researched; constrained: unknown)
                - L8 Copper baseplates, silicone gel and gate-driver ICs `cu-baseplate-gate-driver-ics` (not researched; terminal: Commodity metals, polymers and standard driver ICs; constrained: no)
                - L8 Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) `module-packaging-equipment` (researched; constrained: unknown)
                  - L9 Silver sintering paste and film (die attach material) `silver-sintering-paste` (not researched; constrained: unknown)
                - L8 Silicon nitride AMB and alumina/AlN DBC ceramic substrates `amb-dbc-ceramic-substrates` (researched; constrained: unknown)
                  - L9 High-purity aluminium nitride powder `aln-powder-high-purity` (not researched; constrained: unknown)
                  - L9 High-purity silicon nitride powder `si3n4-powder` (not researched; constrained: unknown)
                  - L9 Oxygen-free copper foil/sheet and Ag-Cu-Ti active braze paste `oxygen-free-copper-sheet` (not researched; terminal: Commodity metal; constrained: no)
                  - L9 Vacuum and controlled-atmosphere brazing and DBC belt furnaces `vacuum-brazing-furnaces` (not researched; constrained: unknown)
              - L7 High-power load test benches and cooling-water skids for power supply production `power-supply-test-equipment` (not researched; terminal: Generic industrial equipment; constrained: no)
              - L7 Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads `resonant-capacitors-water-cooled` (researched; constrained: unknown)
                - L8 Capacitor winding and impregnation equipment `capacitor-winding-machines` (not researched; constrained: unknown)
                - L8 Capacitor-grade polypropylene film (metallized or foil) `metallized-polypropylene-film` (not researched; constrained: unknown)
                - L8 Oxygen-free copper tube and bar for water-cooled leads `oxygen-free-copper-tube-busbar` (not researched; terminal: Commodity metal; constrained: no)
            - L6 Large water-cooled stainless vacuum chambers and pumping `water-cooled-vacuum-chambers` (researched; constrained: unknown)
              - L7 304L/316L stainless plate and pressure-vessel welding `stainless-steel-plate-vessel` (not researched; terminal: no reason given; constrained: no)
              - L7 High-capacity vacuum pump trains `vacuum-pumping-systems-melt` (not researched; constrained: unknown)
          - L5 Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths `ceramic-crucibles-and-liquid-metal-bath` (researched; constrained: unknown)
            - L6 High-purity alumina powder `high-purity-alumina-powder` (not researched; constrained: unknown)
            - L6 High-purity tin (Sn) for LMC baths `tin-high-purity` (not researched; terminal: Commodity metal; small tonnage per furnace.; constrained: unknown)
            - L6 Isostatic presses and high-temperature sintering kilns for ceramics `cold-isostatic-presses-and-sintering-kilns` (not researched; constrained: unknown)
        - L5 High-vacuum pumps and gate valves `high-vacuum-pumps-valves` (researched; constrained: no) (seen above)
        - L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software `large-vacuum-chambers-controls` (researched; constrained: unknown) (seen above)
      - L4 Ceramic core injection tooling and additive core printers `core-tooling-am` (researched; constrained: unknown) (seen above)
      - L4 Hot isostatic pressing (HIP) presses and services `hip-services` (researched)
        - L5 HIP presses (vessel builders) `hip-presses-equipment` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L5 High-purity argon `argon-gas` (not researched; terminal: Commodity industrial gas; constrained: no)
        - L5 Large pressure-vessel forgings and wire winding for HIP vessels `high-pressure-vessels-forgings` (not researched; constrained: unknown)
        - L5 Molybdenum or graphite hot zones, argon compressors and controls for HIP `hip-furnace-heating-elements` (not researched; constrained: unknown)
      - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (researched; constrained: unknown)
        - L5 Certified NDT inspectors (Level 2/3) `ndt-certified-inspectors` (not researched; terminal: Labor/certification; constrained: yes)
        - L5 Industrial X-ray tubes and flat-panel detectors `xray-tubes-detectors` (not researched; constrained: no)
      - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (researched; constrained: unknown) (seen above)
      - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
    - L3 Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) `combustor-sheet-alloys` (researched; constrained: yes)
      - L3 High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal `chromium-metal-vacuum-grade` (researched) (seen above)
      - L4 Nickel, cobalt, chromium, molybdenum and tungsten raw metals `nickel-cobalt-feed` (not researched; terminal: Raw material; constrained: unknown)
      - L4 Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip `sheet-cold-rolling-mills` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
    - L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings `tbc-specialty-coatings` (researched; constrained: unknown)
      - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched)
        - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (researched; constrained: yes)
          - L5 High-power electron beam guns and high-voltage power supplies `ebeam-guns-power-supplies` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L5 High-vacuum pumps (turbomolecular, diffusion, roots) `high-vacuum-pumps` (not researched; constrained: no)
          - L5 Multi-axis part manipulators, rotation feedthroughs and fixtures `multi-axis-manipulators-fixtures` (not researched; terminal: Engineered mechanical parts made by the tool builders.; constrained: unknown)
          - L5 Specialised EB-PVD coater build and test engineering (ALD, VON ARDENNE) `eb-pvd-builder-engineering` (not researched; constrained: yes)
        - L4 Heavy rare earth separation (yttrium oxide 99.9%+) `heavy-rare-earth-separation-yttrium` (researched; constrained: yes) (seen above)
        - L4 Spray-drying, sintering and plasma densification equipment for YSZ powder `plasma-spray-powder-agglomeration` (researched; constrained: unknown)
          - L5 High-temperature sintering furnaces `debinding-sintering-furnaces` (not researched; constrained: no)
          - L5 Plasma spheroidization reactors `spheroidization-furnaces` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L5 RF induction and DC plasma torches and power supplies `plasma-torch-rf-power-supplies` (not researched; constrained: unknown)
          - L5 Spray dryer atomizer wheels and nozzles `spray-dryer-atomizers-nozzles` (not researched; constrained: no)
          - L5 Zirconia/alumina kiln furniture and MoSi2/SiC heating elements `zirconia-sintering-furniture-heating-elements` (not researched; constrained: no)
        - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no) (seen above)
        - L4 Zircon / zirconium oxychloride and zirconia powder `zirconia-zircon-feedstock` (not researched; terminal: Mined mineral sands and commodity chemicals; constrained: no)
      - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (researched; constrained: yes) (seen above)
      - L4 Platinum for PtAl bond coats `platinum-group-metal-pt` (not researched; terminal: Commodity precious metal.; constrained: unknown)
      - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no) (seen above)
    - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched) (seen above)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (researched; constrained: yes)
      - L5 Certified superalloy welders and repair engineers `certified-welder-labor` (not researched; terminal: Skilled labor, not decomposable; constrained: yes)
      - L5 Laser cladding, robotic welding and NDT inspection systems `laser-cladding-ndt-systems` (not researched; constrained: unknown)
      - L5 Re-coating (aluminide, MCrAlY, thermal barrier) lines and powders `coating-lines-tbc-mcraly` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L5 Superalloy weld/braze filler wire and powders for repair `superalloy-weld-braze-filler-powders` (not researched; constrained: unknown)
      - L5 Vacuum furnaces and heat-treat equipment `vacuum-furnaces-heat-treat` (not researched; constrained: unknown)
    - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no) (seen above)
    - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (researched; constrained: unknown) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (researched; constrained: unknown)
    - L3 12Cr stainless and titanium bar and billet `stainless-12cr-bar-billet` (not researched; terminal: Commodity-like specialty steel and titanium mill product; constrained: unknown)
    - L3 5-axis machining centres `five-axis-blisk-machining` (not researched; constrained: unknown)
    - L3 Forging presses and ring mills `forging-presses` (not researched; constrained: unknown)
    - L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling `airfoil-machining` (researched; constrained: unknown)
      - L5 Airfoil machine tools: creep-feed grinders, 5-axis blade mills, EDM and laser drilling machines, ECM `airfoil-machine-tools` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L5 CBN and diamond superabrasive grinding wheels `superabrasive-grinding-wheels` (not researched; constrained: unknown)
      - L5 CNC controls and high-precision spindles `cnc-controls-spindles` (not researched; constrained: unknown)
      - L5 EDM electrodes (graphite, copper) and brass wire `edm-electrodes-graphite-wire` (not researched; terminal: Commodity consumable.; constrained: no)
      - L5 Industrial lasers for cooling-hole drilling `laser-sources-drilling` (not researched; constrained: unknown)
    - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
  - L2 Engine and package test cells `engine-test-cells` (not researched; constrained: unknown)
  - L2 Gas turbine package content: supply chain kitting, piping, light fabrication `gt-package-kitting` (researched; constrained: unknown)
    - L3 Carbon and alloy steel pipe, fittings, flanges and valves `carbon-alloy-steel-pipe-fittings` (not researched; terminal: Commodity steel products, not worth decomposing for this part; constrained: no)
    - L3 Steel plate, sections and fasteners for light fabrication `structural-steel-plate` (not researched; terminal: Commodity raw material; constrained: no)
    - L3 Welding, cutting and inspection equipment and certified welders `welding-cutting-inspection-equipment` (not researched; terminal: Standard shop equipment; constrained: unknown)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (researched; constrained: yes)
    - L3 Ceramic cores and investment shell systems `ceramic-cores-shell` (researched; constrained: yes) (seen above)
    - L3 Ceramic matrix composites (SiC/SiC) for hot-section parts `cmc-components` (researched) (seen above)
    - L3 MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings `mcraly-bond-coats` (researched) (seen above)
    - L3 Rhenium (metal pellets, ammonium perrhenate) `rhenium` (researched; constrained: unknown) (seen above)
    - L3 Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings `sx-ds-eq-castings` (researched; constrained: yes) (seen above)
    - L3 Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings `tbc-specialty-coatings` (researched; constrained: unknown) (seen above)
    - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (researched; constrained: yes) (seen above)
    - L3 Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot `yttria-ysz-powder` (researched) (seen above)
    - L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling `airfoil-machining` (researched; constrained: unknown) (seen above)
    - L4 EB-PVD thermal barrier coating systems `eb-pvd-coaters` (researched; constrained: yes) (seen above)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (researched; constrained: yes) (seen above)
    - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (researched; constrained: unknown) (seen above)
    - L4 Precision core injection dies and presses `core-injection-tooling` (researched; constrained: unknown) (seen above)
    - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no) (seen above)
    - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (researched; constrained: unknown) (seen above)
    - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (researched; constrained: unknown)
    - L3 Babbitt (tin-based white metal) lining alloy `babbitt-alloy` (not researched; terminal: Commodity alloy.; constrained: no)
    - L3 Cobalt and nickel alloy wire and honeycomb foil (Haynes 25, Hastelloy X) `seal-wire-hastelloy-haynes` (not researched; constrained: unknown)
    - L3 Large CNC grinding and boring machines for bearing shells `cnc-bearing-grinding` (not researched; terminal: General machine tools.; constrained: unknown)
    - L4 Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) `thermal-spray-equipment` (researched; constrained: no) (seen above)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (researched; constrained: unknown)
    - L3 Aqueous ammonia and urea reagent systems `ammonia-urea-reagent` (not researched; terminal: Commodity chemical; constrained: no)
    - L3 Ceramic honeycomb extrusion, drying and calcining lines `honeycomb-extrusion-lines` (not researched; constrained: unknown)
    - L3 Filter media (synthetic, glass fibre, PTFE membrane) `filter-media-gt-inlet` (not researched; constrained: unknown)
    - L3 Heavy carbon and stainless steel plate `stainless-carbon-steel-plate` (not researched; terminal: Commodity steel; constrained: no)
    - L3 SCR and CO oxidation catalyst honeycomb modules (titania-vanadia, precious metal coated) `scr-catalyst-honeycomb` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Load gearboxes and high-speed precision reduction gearing `precision-gearing` (researched; constrained: unknown)
    - L3 Carburizing and heat treatment furnaces and service `heat-treat-carburizing` (not researched; terminal: Mature commodity process; constrained: unknown)
    - L3 Carburizing-grade alloy steel gear forgings and bars (e.g. 18CrNiMo7-6, 9310, AISI 4320) `gear-steel-forgings` (not researched; constrained: unknown)
    - L3 Large CNC gear grinding machines and gear inspection equipment `gear-grinding-machines` (not researched; constrained: unknown)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (researched; constrained: yes)
    - L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) `large-forgings` (researched; constrained: yes)
      - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
      - L4 Hot isostatic pressing (HIP) presses and services `hip-services` (researched) (seen above)
      - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (researched; constrained: unknown) (seen above)
      - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
    - L3 Seamless rolled rings (superalloy, titanium, steel) `seamless-rolled-rings` (researched; constrained: unknown) (seen above)
    - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (researched; constrained: yes) (seen above)
    - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
    - L4 Hot-gas-path repair, refurbishment and rotor life extension shops `hot-gas-path-repair` (researched; constrained: yes) (seen above)
    - L4 NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection `ndt-ct-inspection` (researched; constrained: unknown) (seen above)
    - L4 Vacuum heat-treatment, solutioning and brazing furnaces `vacuum-heat-treat-braze` (researched; constrained: unknown) (seen above)
    - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
  - L2 Used serviceable CF6 / CFM56 jet engine cores `used-jet-engine-cores` (not researched; terminal: Feedstock pool from retired aircraft; constrained: yes)
  - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
- L1 Gas reciprocating engine power plants and gensets `recip-gas-gensets` (researched)
  - L2 Engine and genset test beds with load banks `engine-test-beds` (not researched; constrained: unknown)
  - L2 Large CNC machining centers and crankshaft grinding machines `engine-machining-centers` (not researched; constrained: unknown)
  - L2 Large engine crankshaft forgings and block/head castings `crankshaft-forgings-engine` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Large-bore turbochargers `large-bore-turbochargers` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Medium-voltage switchgear for engine plants `mv-switchgear` (not researched; constrained: unknown)
- L1 Heat recovery steam generators (HRSG) and bottoming cycle `hrsg` (researched)
  - L2 Automated high-frequency finning and tube welding lines, heavy plate rolling and drum welding equipment `hrsg-welding-finning-equipment` (not researched; constrained: unknown)
  - L2 Boiler plate and thick-wall drums/headers `hrsg-boiler-plate-drums` (not researched; terminal: Commodity steel plate/forgings; large forgings overlap existing node large-forgings.; constrained: unknown)
  - L2 Finned boiler tubes (carbon and alloy steel, P91/P22) `hrsg-finned-tubes` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (researched; constrained: unknown) (seen above)
  - L2 SCR/CO catalyst modules `scr-catalyst` (not researched; constrained: unknown)
- L1 Heavy-duty frame gas turbines (F/H class, simple and combined cycle) `gt-heavy-duty` (researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (researched; constrained: unknown) (seen above)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (researched; constrained: unknown) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (researched; constrained: unknown) (seen above)
  - L2 Gas turbine package content: supply chain kitting, piping, light fabrication `gt-package-kitting` (researched; constrained: unknown) (seen above)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (researched; constrained: yes) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (researched; constrained: unknown) (seen above)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (researched; constrained: unknown) (seen above)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (researched; constrained: yes) (seen above)
  - L3 Superalloy master alloy / VIM remelt ingot (cast and wrought grades) `superalloy-master-alloy` (researched; constrained: yes) (seen above)
  - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
  - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
- L1 Small and medium industrial gas turbines and gensets `gt-industrial-midsize` (researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (researched; constrained: unknown) (seen above)
  - L2 Combustion hardware: liners, transition pieces, fuel nozzles (DLN) `combustion-hardware` (researched; constrained: unknown) (seen above)
  - L2 Compressor blades and vanes `compressor-airfoils` (researched; constrained: unknown) (seen above)
  - L2 Hot-section turbine blades (buckets) and vanes (nozzles), finished `hot-section-airfoils` (researched; constrained: yes) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (researched; constrained: unknown) (seen above)
  - L2 Inlet filtration, exhaust systems, silencers and SCR/CO emissions control `inlet-exhaust-emissions` (researched; constrained: unknown) (seen above)
  - L2 Load gearboxes and high-speed precision reduction gearing `precision-gearing` (researched; constrained: unknown) (seen above)
  - L2 Rotor wheels, discs, spacers and shafts (finished) `rotor-wheels-discs-shafts` (researched; constrained: yes) (seen above)
  - L4 Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling `airfoil-machining` (researched; constrained: unknown) (seen above)
  - L4 Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces `vacuum-melting-casting-furnaces` (researched; constrained: yes) (seen above)
  - L7 PLC, SCADA and multi-zone power/temperature controllers `plc-scada-industrial-controllers` (not researched; constrained: unknown) (seen above)
- L1 Steam turbines and steam turbine generators for combined-cycle bottoming `steam-turbine-bottoming` (researched)
  - L2 Casings, exhaust frames and structural rings `casings-frames` (researched; constrained: unknown) (seen above)
  - L2 Hydrodynamic bearings and sealing systems `bearings-seals` (researched; constrained: unknown) (seen above)
  - L2 Long last-stage blades (12Cr steel and titanium) `steam-turbine-last-stage-blades` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) `large-forgings` (researched; constrained: yes) (seen above)
  - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
- L1 Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines `turbogenerator` (researched)
  - L2 Copper conductor (stator bars, field winding) `copper-bar` (not researched; terminal: Raw material; constrained: unknown)
  - L2 Excitation systems and voltage regulators `generator-excitation-systems` (not researched; constrained: no)
  - L2 Mica tape and VPI epoxy resin for stator bars `mica-epoxy-stator-insulation` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Non-oriented electrical steel for stator cores `generator-core-electrical-steel` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits `rotor-machining-and-spin-test-equipment` (not researched; constrained: unknown)
  - L3 Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings `generator-retaining-rings` (researched; constrained: unknown)
    - L4 Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines `forging-presses-ring-mills` (researched; constrained: yes) (seen above)
    - L4 Hydraulic cold-expansion mandrels and large vertical lathes for rings `ring-cold-expansion-equipment` (not researched; terminal: Specialised in-house tooling at forgemasters; makers unknown.; constrained: unknown)
    - L4 Nitrogen-alloyed 18Mn18Cr remelted (ESR) ingot `18mn18cr-esr-ingot` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L3 Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) `large-forgings` (researched; constrained: yes) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| INNIO N.V. (new to the engine) | US listing, June 2026 IPO (exchange not verified):INIO | unknown (unknown) | strong | recip-gas-gensets | INNIO makes Jenbacher and Waukesha gas piston engines. Data centers use them as quicker-to-get on-site power while large turbines are booked into the 2030s. Its 10-Q shows equipment is about 60% of nine-month revenue and data center equipment about 29%. It is a recent IPO and new to the engine. It i | Market cap and lockup status; Engine capacity expansion and lead times; Share of data center orders from reservations; Majority shareholder |
| Broadwind, Inc. | NASDAQ:BWEN | unknown (unknown) | moderate | gt-package-kitting, precision-gearing | Broadwind is a small company that assembles kits of piping and light fabricated parts for combined-cycle gas turbine plants, and its Brad Foote unit makes precision gears. Industrial Solutions was about half of revenue in nine months 2026, so exposure is material. The weakness is that kitting has no | Customer concentration (a single OEM likely); Backlog and margins; Whether gearing is used in gas turbine packages; Market cap |
| SECO/WARWICK S.A. (owner of Retech Systems) | Warsaw Stock Exchange:SWG | unknown (unknown) | moderate | vacuum-melting-casting-furnaces, large-vacuum-chambers-controls | Builds vacuum induction melt (VIM) casting systems for equiaxed and directionally solidified casting of nickel turbine components, and JetCaster DS/SC furnaces. It is the only listed pure-play maker with company-release evidence of turbine casting furnace orders. Constraint: DS/SX furnaces are custo | Market capitalization unknown. It is a small-cap WSE name and probably inside the target size range, but that is not confirmed.; Turbine DS/SX share of the [withheld] backlog and the order values are  |
| SIFCO Industries, Inc. | NYSE American:SIF | unknown (unknown) | moderate | rotor-wheels-discs-shafts, airfoil-machining, steam-turbine-bottoming | SIFCO is a small forger in Cleveland. It hammers hot metal into shaped parts such as discs, rings and turbine blades, then machines them. Its 10-K lists parts for aircraft and industrial gas turbines and steam turbine blades. It does not make the largest rotor wheels, which come from a few forgemast | Energy segment share of net sales and growth; Whether it forges any gas-turbine-grade discs or only steam blades and small rings; Capacity and press constraints; Market cap |
| USA Rare Earth, Inc. | NASDAQ:USAR | unknown (unknown) | moderate | heavy-rare-earth-separation-yttrium | Yttrium oxide is the ceramic powder in thermal barrier coatings. Almost all separation is in China, and ex-China oxide is reported at about $1,100/kg against about $9/kg inside China (hypothesis). USA Rare Earth produced its first yttrium oxide samples in October 2026. It is sample stage, not volume | Yttrium oxide purity and tonnes per year; Supply from Serra Verde and who funds it; Customers in coatings; Market cap |
| AMG Critical Materials N.V. (ALD Vacuum Technologies) (new to the engine) | Euronext Amsterdam:AMG | unknown (unknown) | weak | vacuum-melting-casting-furnaces, large-vacuum-chambers-controls | ALD is the AMG Engineering division. It makes turbine blade coating and crystallization furnaces and VIM/VAR systems, and it is one of the few Western builders (ALD, Consarc, Retech). AMG Engineering is a minority of group revenue, which is mostly lithium, vanadium, antimony and other critical-mater | Not an SEC filer, so no filing was read.; DS/SX furnace share of Engineering revenue.; Why the backlog declined y/y despite a 'very strong' quarter.; Market cap not found.; Whether AMG's lithium and v |
| Crawford United Corporation (Komtek Forge) (dropped by a verifier) (new to the engine) | OTC:CRAWA | unknown (unknown) | weak | rotor-wheels-discs-shafts, large-forgings, compressor-airfoils | Crawford United is a small holding company. Its Komtek Forge unit makes engineered forgings for industrial gas turbines and aerospace. It is small, which suits the screen. The forgings are smaller parts, not the biggest rotor wheels. I could not confirm in SEC full-text search that gas turbines are  | Gas turbine share of revenue; Which turbine OEMs it is qualified with; Primary-source filing text on Komtek; Sourced market cap |
| Morgan Advanced Materials plc (Certech) | LSE:MGAM | unknown (unknown) | weak | ceramic-cores-shell, furnace-hot-zone-graphite-heaters | Makes ceramic cores for cooled turbine airfoils through its Certech business, and also sells thermal-ceramic and graphite products into hot zones. Constraint: cores and shells gate cooled-airfoil output. The Aviation Week opinion piece (snippet) describes casting-chain imbalance with rising prices a | Core revenue and capacity.; Whether Morgan has an offer pending or any change in status.; Market cap not found; probably small-cap.; Qualified core makers beyond Certech and the casters' captive core  |
| PVA TePla AG | Xetra:TPE | unknown (unknown) | weak | vacuum-melting-casting-furnaces | A listed vacuum furnace and crystal growing company named as a possible DS/SX furnace builder. It is worth a check only because it is a small-cap listed vacuum furnace maker. Earnings are driven mostly by semiconductor and crystal growing equipment, not turbine casting. | Does PVA TePla build DS/SX or Bridgman furnaces for turbine casters at all?; Market cap and turbine share of orders. |
| Rogers Corporation (curamik) (new to the engine) | NYSE:ROG | unknown (unknown) | weak | amb-dbc-ceramic-substrates | Rogers makes copper-bonded ceramic plates that power semiconductor modules sit on. Those modules sit inside the electrical systems of turbine generator and data center power equipment. Mid-cap with real exposure to this node. This is further from the turbine than the superalloy parts, so it is a pow | Share of revenue from curamik; Whether AMB capacity is tight; Direct link to turbine-related power electronics; Market cap |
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
- Howmet Aerospace: Confirmed maker of IGT airfoils and rings, but about [withheld] of revenue and a large cap. Likely already on the engine's shortlist logic as the dominant maker.
- DPC Holdings (Doncasters): Strong evidence (IGT is about 42% of nine-month revenue) but I could not check the shortlist outcome via the record in the time available; the earlier shortlist printed only 5 names and DPC is not among them, so it merits full evaluation. It is flagged here as a watch for the parent rather than listed, because market cap and listing detail were not verified.
- Berkshire Hathaway (PCC): PCC is immaterial to a huge parent and not separately investable.
- GE Vernova, Siemens Energy, Mitsubishi Heavy, Doosan Enerbility: Turbine OEMs and large caps. They are the demand side or captive makers, not constrained parts suppliers.
- Caterpillar, Cummins, Wartsila, Rolls-Royce: Large caps where gas engines or turbines are not a small, constrained part.
- Toyo Tanso, SECO/WARWICK, AMG, Morgan Advanced Materials, PVA TePla: Already on the earlier shortlist for this chain.
- Chinese rare earth and tungsten state-linked groups (China Northern Rare Earth, Xiamen Tungsten, etc.): Product (yttrium) unverified and large state-linked caps; no primary-source evidence found.
- Shin-Etsu, Solvay, Neo Performance, Energy Fuels: Yttrium oxide production not verified; large or diversified. Energy Fuels' 10-Q matched only a generic phrase.
- Azad Engineering, PTC Industries: Strong map evidence on long-term agreements but already in the engine and not re-verified here; no SEC evidence available. Worth a check against the earlier shortlist.
- Hanwha Aerospace, Sulzer, HEICO, Oerlikon, Linde, Curtiss-Wright: Diversified large caps where the turbine part is immaterial.
- Foundries (Hua Hong, UMC, Vanguard, PSMC, Tower, STMicro, Infineon): 8-inch IGBT capacity is far from the turbine and evidence is price rises only. Product unverified for IGBT dies; mostly large caps.
- Entegris (POCO), SGL Carbon, Mersen, Ibiden, Tokai Carbon: Isostatic graphite is a small share of revenue or a large cap; no shortage evidence.
- Generac, Power Solutions International, China Yuchai, Weichai: Engines are not the constrained turbine part; PSI makes small engines of about 1 MW and above class, Weichai is a large cap.
- Capstone Green Energy: Microturbines in the sub-megawatt range, not a data center scale constraint.

### Chain findings

- The real bottleneck is single-crystal/DS casting capacity and the 2-year equipment lead time to add it (Howmet statement in the engine context), more than any one input. The only builder-side evidence is order flow: SECO/WARWICK vacuum sales +52% y/y, Centorr's record backlog (private), and the 18 Mar 2026 Retech turbine VIM order. No builder discloses lead times, prices or prepayments.
- Only 3 Western DS/SX furnace builders were identified: ALD (listed via AMG), Retech (listed via SECO/WARWICK) and Consarc (private). Only SECO/WARWICK is a near pure-play with a company release on turbine casting. Chinese casters reportedly import from ALD or Consarc, but that is Chinese industry research and hypothesis.
- Sub-assembly nodes show no evidence of constraint: no shortage or price rise for induction power supplies, control software or load cells; none for core injection dies or presses; and graphite hot-zone supply looks oversupplied (Benchmark/Nasdaq piece; Toyo Tanso expects limited FY2026 recovery). GrafTech electrode price rises ([withheld] or more, Sept 2026) are a different grade and should not be read across.
- Yttrium is a real input constraint (Reuters Feb 2026: US yttrium shipments down about 75% in 2026 versus 2025; two coating firms paused production, a third stopped selling yttrium oxide), but it is not confirmed at the part level. USA Rare Earth has only sample-scale yttrium oxide; the USAR-Dow offtake of April 2026 is the one verified contract term.
- Power modules (IGBT/SiC) are tight, with Infineon price notices in 2026 citing AI data center demand, but the driver is 8-inch wafer capacity in the broad market, not induction furnaces. They are multi-sourced and off the turbine bottleneck.
- Evidence in this run is thin. Most claims stay hypothesis because the verifier could not open pages, and my SEC full-text searches for vacuum induction furnaces and DS/SX casting returned no useful filer hits. I did not use the web search budget. The list is therefore short on purpose: 5 names, one moderate and four weak. No market cap could be verified, so every market cap is null. Treat the list as a screen for follow-up, not a conclusion.
- The constrained layer is hot-section castings and large forgings, not the turbine OEMs. Howmet's 10-Q describes Engine Products as investment castings including airfoils and seamless rolled rings for aircraft and gas turbine applications. Customers' 2031 capacity is reportedly sold out (map record, hypothesis).
- Pass revenue figures put DPC (Doncasters) most exposed to gas turbines among public casters: IGT was $343.9M of $813.4M nine-month third-party revenue (about 42%, from the pass input, not re-read), compared with about 12.6% for Howmet. This makes DPC the purest listed turbine-casting play and a clear full-evaluation candidate (not on the earlier five-name shortlist).
- Yttrium is a real chokepoint but ex-China supply is sample-stage. USA Rare Earth's 8-K (2026-11-09) says first yttrium oxide samples came in October 2026. No ex-China producer was found at commercial volume in SEC text, so the gap between ex-China and China prices (about $1,100/kg vs about $9/kg per the map record) is unlikely to close before 2027.
- Data centers are using gas piston engines as a faster alternative to turbines. INNIO's data center equipment was about 29% of nine-month revenue, and Fermi's 10-K lists a mix of GE TM2500, Siemens SGT-800 and SGT6-5000F, and GE 6B units. That shows buyers are mixing aeroderivative, mid-size, and heavy frame turbines to get power sooner.
- Small SEC-visible parts makers (SIFCO, Broadwind, Crawford United) have only generic gas turbine language in their filings. SIFCO's customer concentration is high (three customers and subcontractors about 41%). None give shortage, price or contract evidence, so they are weaker than the casting and alloy names.
- SEC full-text search did not return hits for rare phrases (yttrium oxide as manufacturer, DBC substrates, IGT castings) under the make cue, so the foreign and private makers (Chinese separators, Japanese graphite and forging houses, Indian casters) cannot be confirmed from filings. Their evidence stays at hypothesis class in this pass.
- Not constrained on the evidence found: steam turbines (lead times of 8-15 months per the map), SiC substrates (oversupplied, Chinese share gains), fused silica flour (3M exited), thermal spray equipment, and generic vacuum or graphite hot-zone parts. These can be deprioritised.
- Two web searches were not used, since SEC tools gave the main evidence. Market caps for every candidate remain null because no source stating a market capitalization was read.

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
| Elmet Group | US Department of War | 2026-11-24 | package of investments and commitments |  | Up to about $450M (expected) | https://www.sec.gov/Archives/edgar/data/2101698/000121390026123746/ea031320701ex99-1.htm |
| Guardian Metal Resources | US Department of War | 2026-09-17 | Title III DPA award |  | Amount not extracted | https://www.sec.gov/Archives/edgar/data/2039972/000165495426008413/a1035v.htm |

## Dropped by verifiers (60)

- HD Hyundai Marine Engine (sx-ds-eq-castings): R&D and MOU stage. It does not make gas turbine castings commercially today. Revisit if a supply contract or qualification appears.
- Doosan Enerbility (sx-ds-eq-castings): Doosan is a gas turbine OEM and a buyer of castings, not a confirmed caster. Belongs at the OEM node, not this one.
- Crawford United (Komtek Forge) (large-forgings): CRAWA no longer exists as a listed company. Komtek Forge (IGT forgings) and CAD Enterprises were most likely part of the non-core businesses SPX sold on 2026-03-27 for $60M to an undisclosed buyer. Th
- Realloys (yttria-ysz-powder): Yttria is only an aspiration under evaluation. It is not produced.
- Lynas Rare Earths (yttria-ysz-powder): Not producing separated yttria today; a future ex-China source. Revisit in 2028. Also large cap.
- Energy Fuels Inc. (yttria-ysz-powder): The cited exhibit is a technical report for the Donald project that only lists Y2O3 and ZrO2 as abbreviations and uses yttrium in resource estimation; it does not say Energy Fuels sells yttria or YSZ 
- Crawford United Corp (Komtek Forge LLC) (compressor-airfoils): Wrong listing. CRAWA was acquired in February 2026. Komtek Forge belonged to the aerospace/industrial non-core businesses that SPX sold on 2026-03-27 to an undisclosed buyer, so it is no longer in a p
- US Strategic Metals (USSM) (cobalt): Pre-commercial and private, so it makes no product today. Keep only as a lead.
- Chilean Cobalt Corp. (cobalt): The exchange is OTCQB. There is no product, so this is a lead only.
- Electra Battery Materials (cobalt): Not producing; battery-grade sulfate, not superalloy metal.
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
- KCC Corporation (amb-dbc-ceramic-substrates): Only evidence is a marketscreener homepage and the map record; KCC is mainly paints and silicones, and no AMB/DBC source was found. Revisit only with a primary source.
- Lynas Rare Earths (heavy-rare-earth-separation-yttrium): Yttrium is planned from 2028, so not a maker today; keep only as a future entrant.
- Realloys Inc. (heavy-rare-earth-separation-yttrium): Filing says only that it is evaluating yttrium, samarium and gadolinium oxide production, so it is not a maker.
- StarPower Semiconductor (8-inch-silicon-wafer-foundry): The finding itself says mostly fabless and a buyer of wafers. Belongs under module makers, not wafer foundry.
- Magnachip Semiconductor (8-inch-silicon-wafer-foundry): Buyer of 8-inch wafers since selling its Cheongju fab in 2020, as the 10-K says.
- Samsung Electronics / TSMC (8-inch lines being cut) (8-inch-silicon-wafer-foundry): Both are reducing 8-inch capacity; not a growth maker for this part. Two separate companies merged in one record.
- GKN Aerospace TPC Components (Melrose) (hot-section-airfoils): No IGT airfoil supply shown; source URL is a Doncasters page that does not match the claim. Jet-led foundry only.
- Wanze (000534), Tunan (300855), Gaona (300034) (hot-section-airfoils): Names only with an unrelated evidence URL; Wanze (000534) is a property/real-estate-related name per my knowledge and likely mismatched with superalloy casting; Tunan (300855) Tu Nan is the Chinese ca
- SIFCO Industries (large-forgings): Submitted entry itself says smaller forgings, not large rotors; SIFCO belongs under rotor-wheels-discs-shafts (small parts), not large-forgings. 10-K confirms IGT components.
- Hitachi (TSE:6501) (turbogenerator): Source is own-knowledge only and likely outdated. Drop unless a primary source shows a current product.
- SIFCO Industries (combustion-hardware): Forgings (turbine components, steam blades), not combustion sheet parts. The cited 10-K is real, but it does not support combustion hardware. Drop for this node.
- Outokumpu Oyj (pilot only) (chromium-metal-vacuum-grade): Not a producer: a planned pilot plant at most, resting on a snippet attributed to a USGS PDF that was not opened. Outokumpu is a stainless steel maker. An R&D aspiration is not a maker.
- Broadwind, Inc. (casings-frames): Its own 10-Q describes light fabrication, kitting and supply chain services for combined cycle turbines, not casings or frames. Drop for this node (keep under precision-gearing).
- SIFCO Industries, Inc. (compressor-airfoils): Forgings and steam turbine blades; compressor airfoils not shown. Drop for this node.
- TAT Technologies (Turbochrome) (compressor-airfoils): MRO and repair, not new manufacture. Its own 20-F/6-K text: Turbochrome specializes in MRO services for turbine vanes and blades, compressor vanes and blades. Drop as a maker.
- Johnson Matthey (inlet-exhaust-emissions): No evidence, and the cited URL is a Donaldson 10-K. Plausible only for emission catalysts, not inlet or exhaust hardware. Also in the engine's AI chips chain (as a chemical supplier). Drop for lack of
- Nexa Resources (cobalt): Cement is a zinc-refining purification residue sold for further processing. It is not cobalt metal and not a superalloy input.
- Framatome (Jarrie, France) (hafnium): Not a public maker. Hafnium at Jarrie is plausible from knowledge, but drop from the public-company list.
- Kennametal Inc. (tungsten): 10-K says it makes tungsten carbide tooling; it is a buyer of tungsten, not a supplier to superalloy melters. Drop as tungsten maker for this chain.
- Wagner Banning (SMS group) (forging-presses-ring-mills): Private; not a public maker.
- Nikkiso Co. (hip-services): Only own knowledge, no primary source. The ticker 6376 is believed to be Nikkiso, but this was not checked. Nikkiso is a CIP/HIP equipment maker, which is equipment and not a HIP toll service. Drop fr
- SCI Engineered Materials (plasma-spray-powder-agglomeration): The 10-Q says the company RECEIVED and INSTALLED plasma spheroidization equipment, so it is a buyer and user, not an equipment maker. Drop as a maker of this part.
- Sandvik (Kanthal) (plasma-spray-powder-agglomeration): Heating elements are a component of furnaces, not agglomeration equipment. Drop from this node.
- Sulzer (Sulzer Surface Solutions/Sulzer Metco heritage) (thermal-spray-equipment): Sulzer sold Sulzer Metco in 2014 (it is now Oerlikon Metco), so the Metco heritage no longer sits with Sulzer. Own knowledge only. Sulzer may offer turbine coating repair services but is not a thermal
- Tantech Holdings Ltd (zircon-calcining-milling-equipment): Equipment is for its own bamboo charcoal production; it does not sell it. Not a maker for this part.
- Okamoto Machine Tool Works (core-die-machining-equipment): Surface and profile grinders are not core-die machining; fit is weak and unsourced.
- 3M (fused silica business divested) (fused-silica-flour-feed): 3M no longer makes it; sold June 2025 per 10-K. Product page likely stale.
- Admatechs Co., Ltd. (fused-silica-flour-feed): Spherical filler is a different grade; parent link unverified; no casting evidence.
- Pfeiffer Vacuum Technology (high-vacuum-pumps-valves): No public listing to track.
- Kurimoto Ltd (zircon-calcining-milling-equipment): Even the finder flags it unconfirmed for zircon flour; no source.
- Spectris (HBM/HBK, Hottinger Bruel & Kjaer) (load-cells-strain-gauges): No longer a public company if the 2025 takeover completed; listing wrong. Re-add as private HBK only if the engine tracks private makers.
- H.C. Starck Solutions (mo-w-powder-sintering-capacity): Wrong parent in the record. Drop as a separate Masan-linked maker; fold into Elmet. Masan is a tungsten supplier/investee of Elmet, not the owner of H.C. Starck Solutions; other H.C. Starck units (Eur
- Capstone Green Energy (bearings-seals): Captive air bearings in its own product, not a supplier of bearings or seals. It is a turbine maker (competitor), not a part maker for this node. Company renamed.
- Crawford United (CAD Enterprises) (ndt-ct-inspection): Uses Nadcap-accredited FPI in-house on its own aerospace parts. It is a user of NDT, not a maker of NDT or CT equipment or an inspection-service vendor. SEC search for 'Crawford United Nadcap' returne
- FTAI Aviation (gt-aeroderivative): Confirmation 2026-12-11: The 10-Q quoted on file describes FTAI Power as a platform launched Dec 30, 2025, with R&D costs for aeroderivative turbines. That is an announced plan in R&D, not production 

