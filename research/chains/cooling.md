# AI data center cooling: chillers, coolant distribution units, liquid cooling loops and heat rejection, and the components they are built from

[note kept private]

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| AAON order backlog (company-stated, Nov 10 2026 investor presentation); AAON also states 4x increase in data center manufacturing capacity since 2024 | $1.9B backlog; 4x data center capacity | Q3 2026 / as of presentation date | https://www.sec.gov/Archives/edgar/data/824142/000162828026074089/irpresentationnovember20.htm (8-K EX-99.1, filed 2026-11-16; presentation dated 2026-11-10) |
| Modine Data Centers now a separate reportable segment (effective April 1 2026); sells chillers, dry coolers, CRAH/CRAC, fan walls, rear-door heat exchangers, CDUs, immersion; March 2026 long-term capacity agreement with a strategic data center customer | segment sales figure not retrieved | FQ2 FY2027 (quarter ended 2026-09-30) | https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm (10-Q filed 2026-11-04) |
| LU-VE multi-year framework agreement with an unnamed global hyperscaler, potential value over EUR100M over first two years, subject to orders; LU-VE Nordics SEK81.6M (~EUR7.45M) data center contract for adiabatic dry coolers (Dec 2025); Texas plant expansion adding ~200 workers over 18-24 months | >EUR100M potential (2 years) | Dec 2025 to 2028 | https://lu-ve.com/news/lu-ve-nordics-accelerates-in-data-center-cooling-new-strategic-contract-in-sweden-worth-e7-5-million/ ; https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/ (snippets) |
| Chiller lead times in late 2026: air-cooled screw and magnetic-bearing data center frames 24-40 weeks; air-cooled centrifugal 36-52 weeks; water-cooled centrifugal 30-56+ weeks | 24-56+ weeks | late 2026 | https://terrapincg.com/news/data-center-chiller-cost-lead-times-2026 (contractor article, search snippet) |
| New data center capacity under construction in US (cited in Tecogen 10-K as of end 2024) | 6,350 MW | end 2024 | https://www.sec.gov/Archives/edgar/data/1537435/000153743526000013/tgen-20251231.htm (10-K filed 2026-03-19) |
| Rack density target for AI liquid-cooled modules (AIB Data Centers 8-K: 150 kW/rack liquid cooling, 9-10 month modular delivery) | 150 kW/rack | 2026 | https://www.sec.gov/Archives/edgar/data/2070542/000121390026098580/ea030497101ex99-1.htm (8-K 2026-09-10) |

## Tree

- **L1 CRAH units, CRAC units, air handlers and fan walls** `crah-fanwalls` (medium, 14 makers)
  - **L2 Chilled-water coils (copper tube, aluminium fin)** `chilled-water-coils` (medium, 0 makers)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 9 makers)
    - **L3 Aluminium fin stock foil** `aluminium-fin-stock` (medium, 0 makers)
    - [note kept private]
      - **L4 Refined copper cathode / billet** `copper-cathode-ofhc` (medium, 0 makers)
      - **L4 Tube extrusion, drawing and inner-groove forming lines** `tube-drawing-equipment` (medium, 0 makers)
    - **L3 Progressive fin presses and expanders** `fin-press-tooling` (medium, 0 makers)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (high, 10 makers)
    - **L3 High-speed rotor balancing, automatic winding and motor test equipment** `rotor-balancing-winding-equipment` (low, 6 makers)
      - **L4 Precision spindles, bearings and machine bases for balancing machines** `precision-machine-castings-spindles` (medium, 0 makers)
      - **L4 Servo drives, controllers and precision wire-tension components** `servo-motion-control-components` (medium, 0 makers)
    - **L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers** `power-semis-sic-igbt` (medium, 19 makers)
      - **L4 200 mm silicon wafer fab capacity for IGBT dies** `8-inch-silicon-wafer-foundry` (high, 0 makers)
      - **L4 4H-SiC substrates (150/200 mm)** `sic-substrates` (medium, 0 makers)
      - **L4 AlSiC baseplates and DBC/AMB ceramic substrates (Si3N4/AlN)** `alsic-baseplates-dbc-amb-substrates` (medium, 0 makers)
      - **L4 Isolated gate-driver ICs and DSP/microcontrollers** `gate-driver-ics-dsp-controllers` (medium, 0 makers)
      - **L4 Power module packaging equipment (silver sintering, wire/ribbon bonding, vacuum soldering, die attach)** `power-module-packaging-equipment` (medium, 0 makers)
      - **L4 SiC PVT crystal growth furnaces (induction-heated)** `pvt-sic-growth-furnaces` (medium, 0 makers)
      - **L4 Wafer-level and module burn-in and test systems for SiC and IGBT** `power-device-burn-in-test` (medium, 0 makers)
    - [note kept private]
      - **L4 Dysprosium and terbium oxides/metal (heavy rare earths)** `heavy-rare-earths-dy-tb` (high, 3 makers)
        - [note kept private]
          - **L6 Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte** `hydrofluoric-acid-calcium-reductant` (medium, 0 makers)
          - **L6 Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles** `rare-earth-metal-vacuum-reduction-furnaces` (medium, 0 makers)
        - **L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** `heavy-ree-feedstock-ionic-clay-monazite` (medium, 0 makers)
        - **L5 Magnet swarf and end-of-life magnet scrap** `magnet-swarf-recycling-feed` (medium, 0 makers)
        - [note kept private]
          - **L6 Mixer-settler banks, pumps and organic-phase tankage for SX** `mixer-settler-banks` (medium, 0 makers)
          - **L6 Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid** `rare-earth-extractants-acids` (high, 0 makers)
      - **L4 NdPr metal and strip-cast alloy** `ndpr-metal-alloy` (high, 7 makers)
        - **L5 Magnet swarf and end-of-life magnet scrap** `magnet-swarf-recycling-feed` (medium, 0 makers) (seen above)
        - **L5 Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces** `electrolysis-furnaces-metallization` (high, 0 makers)
        - **L5 Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes** `fluoride-salts-neodymium-fluoride` (medium, 0 makers)
        - **L5 Separated NdPr oxide** `ndpr-oxide` (high, 1 makers)
      - **L4 Rotor retention sleeves and magnet coatings** `rotor-sleeve` (low, 1 makers)
      - **L4 Samarium and cobalt for SmCo** `samarium-cobalt` (medium, 11 makers)
        - **L5 Cobalt (metal)** `cobalt` (medium, 0 makers)
        - **L5 Samarium oxide and samarium metal (rare-earth separation and metallization)** `samarium-oxide-metal` (high, 0 makers)
      - **L4 Strip casters, jet mills, vacuum sintering furnaces** `magnet-furnaces-strip-caster` (high, 7 makers)
        - **L5 Medium-frequency induction power supplies** `mf-induction-power-supplies` (medium, 0 makers)
        - **L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** `vacuum-furnace-hot-zones` (medium, 0 makers)
        - **L5 Vacuum induction, arc and electroslag furnaces** `vim-var-esr-furnaces` (medium, 0 makers)
    - **L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors** `thin-gauge-electrical-steel` (low, 10 makers)
      - **L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills)** `cold-rolling-mills-thin-strip` (medium, 8 makers)
        - **L5 Hardened work rolls and backup rolls for 20-high mills** `mill-work-rolls` (medium, 0 makers)
        - **L5 High-temperature annealing furnaces** `goes-annealing-furnaces` (medium, 0 makers)
      - **L4 High-purity iron, ferrosilicon, boron, niobium inputs** `high-silicon-feedstock-pig-iron` (medium, 0 makers)
      - **L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon** `rapid-solidification-ribbon-casting` (low, 7 makers)
        - **L5 Casting line builders (in-house at Metglas, Yunlu, AT&M, VAC)** `ribbon-casting-line-builders` (medium, 0 makers)
        - **L5 Copper-alloy chill wheels, slot nozzles and crucibles** `copper-chromium-casting-wheels` (medium, 0 makers)
        - **L5 Iron, ferrosilicon, ferroboron and niobium/copper alloying feedstock** `iron-boron-ferroalloys` (medium, 0 makers)
      - **L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing)** `lamination-stamping-bonding-tooling` (low, 10 makers)
        - **L5 High-speed precision stamping presses and die-grinding/wire-EDM machines** `high-speed-stamping-presses` (medium, 0 makers)
        - **L5 Insulating coating and self-bonding varnish for laminations** `bonding-varnish-adhesives` (medium, 0 makers)
        - **L5 Stress-relief annealing furnaces** `lamination-annealing-furnaces` (medium, 0 makers)
        - **L5 Tungsten carbide and tool steel for progressive dies** `progressive-die-tool-steel-carbide` (medium, 0 makers)
  - **L2 Fin presses, tube expanders and brazing lines for coils** `coil-fin-press-tube-expander` (medium, 0 makers)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers)
    - **L3 Aluminium brazing sheet, fin stock and header material** `brazing-sheet-fin` (medium, 7 makers)
      - **L4 Cladding hot-roll bonding and thin-gauge cold rolling mills** `cladding-rolling-mills` (medium, 12 makers)
        - **L5 Mill work rolls, roll grinders and strip annealing furnaces for aluminium** `rolling-mill-work-rolls-and-annealing` (medium, 0 makers)
      - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers)
        - **L5 CAB furnace muffle, mesh belt and nitrogen supply** `cab-furnace-components` (low, 2 makers)
          - **L6 Industrial nitrogen (liquid or on-site generation)** `industrial-nitrogen-supply` (medium, 0 makers)
          - **L6 Nickel-chromium heat-resistant alloy wire and plate for belts and muffles** `nickel-chromium-alloy-wire` (medium, 0 makers)
        - **L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs** `nocolok-flux-fluoroaluminate` (low, 3 makers)
          - **L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid** `acid-grade-fluorspar-hf` (medium, 0 makers)
          - **L6 Fluoride-resistant reactors, filtration and drying/milling lines** `fluoride-reactors-dryers` (low, 4 makers)
            - **L7 HF-resistant alloys and linings (Hastelloy/Monel, PTFE/PFA lining)** `hf-resistant-alloys-linings` (medium, 0 makers)
          - **L6 Potassium hydroxide or potassium fluoride and aluminium hydroxide** `potassium-hydroxide-fluoride` (medium, 0 makers)
      - **L4 Primary aluminium, Al-Si cladding alloy and rolling slab** `aluminium-ingot-rolling-slab` (medium, 0 makers)
    - **L3 Aluminium multi-port extruded (MPE) flat tube** `multiport-tube` (medium, 5 makers)
      - **L4 H13 hot-work tool steel and die nitriding** `extrusion-die-steel` (medium, 0 makers)
      - **L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet** `mpe-billet-3003` (low, 14 makers)
        - **L5 DC casting tables and homogenising furnaces for billet** `casthouse-dc-casting-homogenising-furnaces` (medium, 0 makers)
        - **L5 Horizontal extrusion presses (10-30 MN class, multi-strand)** `mpe-extrusion-presses` (medium, 9 makers)
          - **L6 Heavy machine tools (large boring mills, gantry machining) for press building** `heavy-machining-boring-capacity` (medium, 0 makers)
          - **L6 High-pressure hydraulic pumps, cylinders and servo valves for heavy presses** `hydraulic-pumps-valves-heavy-press` (medium, 0 makers)
          - **L6 Large steel forgings and castings for press frames, tie rods and containers** `heavy-steel-forgings-castings-press-frames` (medium, 0 makers)
      - **L4 Multi-port (porthole) extrusion presses and precision dies** `mpe-extrusion-presses-dies` (medium, 5 makers)
        - **L5 Horizontal extrusion presses (10-30 MN class, multi-strand)** `mpe-extrusion-presses` (medium, 9 makers) (seen above)
        - **L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding)** `mpe-precision-dies` (low, 5 makers)
          - **L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks** `h13-esr-die-steel` (low, 4 makers)
            - **L7 5-axis milling, wire/sinker EDM and jig grinders for micron die making** `tool-steel-edm-5axis-machines` (medium, 0 makers)
            - **L7 Chromium, molybdenum and vanadium alloy additions** `ferroalloys-cr-mo-v` (medium, 0 makers)
            - **L7 ESR/VAR remelting furnaces and large open-die forging presses** `esr-furnaces-forging-presses` (medium, 0 makers)
          - **L6 Vacuum heat treatment and gas/plasma nitriding services** `nitriding-heat-treat` (medium, 0 makers)
        - **L5 Precision wire EDM machines for die cutting** `wire-edm-machines` (low, 8 makers)
          - **L6 EDM brass and coated wire** `edm-wire-electrode` (medium, 0 makers)
          - **L6 Machine bases, linear guides, scales, servo and CNC controls** `precision-ceramic-granite-frames` (medium, 0 makers)
        - **L5 Premium H13 hot-work tool steel for extrusion dies** `h13-die-steel` (low, 7 makers)
          - **L6 ESR and vacuum degassing furnaces and open-die forging presses** `esr-vacuum-remelting-furnaces` (medium, 0 makers)
          - **L7 Chromium, molybdenum and vanadium alloy additions** `ferroalloys-cr-mo-v` (medium, 0 makers) (seen above)
      - **L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube** `zinc-arc-spray` (low, 6 makers)
        - **L5 High-purity zinc wire / zinc ingot** `zinc-wire-high-purity` (medium, 0 makers)
        - **L5 Twin-wire arc-spray guns and in-line tube integration** `arc-spray-guns-in-line` (medium, 0 makers)
    - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers) (seen above)
    - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 3 makers)
      - **L5 Helium (tracer gas)** `helium-gas` (medium, 0 makers)
      - **L5 Turbomolecular vacuum pumps and mass spectrometer sensors** `mass-spectrometer-vacuum-pumps` (medium, 0 makers)
  - **L2 Sheet steel, aluminium and copper tube** `sheet-steel-aluminium-copper` (medium, 0 makers)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 19 makers)
    - **L3 DC-link film and electrolytic capacitors and heat sinks** `drive-dc-link-capacitors` (medium, 0 makers)
    - **L3 Drive assembly, SMT and full-load test equipment** `drive-assembly-test-equipment` (medium, 0 makers)
    - **L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers** `power-semis-sic-igbt` (medium, 19 makers) (seen above)
- **L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row)** `cdu` (high, 10 makers)
  - **L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed)** `bphe` (medium, 8 makers)
    - **L3 316/304 stainless steel strip for plates** `stainless-strip-316` (medium, 0 makers)
    - **L3 Copper and nickel brazing foil/paste** `braze-filler-copper-nickel` (medium, 0 makers)
    - [note kept private]
    - **L3 Vacuum brazing furnaces and plate presses** `vacuum-brazing-furnaces` (high, 0 makers)
    - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers) (seen above)
  - **L2 Circulation pumps (centrifugal and canned-motor)** `pumps` (medium, 14 makers)
    - **L3 CNC machining centers, balancing and hydraulic test rigs** `cnc-machining-and-pump-test-rigs` (medium, 0 makers)
    - **L3 Cast and machined pump housings and impellers (cast iron, stainless steel, bronze)** `pump-castings-impellers` (medium, 0 makers)
    - **L3 Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps** `pump-motors-and-drives` (medium, 0 makers)
    - **L3 Mechanical seals, carbon/ceramic bearings** `mechanical-seals-bearings` (medium, 0 makers)
  - **L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type)** `quick-disconnects` (high, 13 makers)
    - **L3 CNC multi-axis and Swiss-type turning centers** `cnc-swiss-turning-machines` (medium, 0 makers)
    - **L3 EPDM and fluoroelastomer seals and EPDM/PTFE hose compound** `epdm-fkm-seals` (medium, 0 makers)
    - **L3 Helium leak testing and cleanroom assembly lines** `helium-leak-test-cleanroom-assembly` (medium, 0 makers)
    - **L3 Precision-machined stainless steel (316L), brass and aluminium coupling bodies** `stainless-brass-machined-bodies` (medium, 0 makers)
    - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 3 makers) (seen above)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Valves, sensors and electronic expansion valves** `valves-controls` (low, 11 makers)
    - **L3 Brass forgings and stainless valve bodies** `brass-stainless-valve-bodies` (medium, 0 makers)
    - **L3 Stepper motors, actuator motors and control electronics** `stepper-motors-actuator-electronics` (medium, 0 makers)
    - **L3 Valve assembly, leak and flow test equipment** `valve-assembly-test-equipment` (medium, 0 makers)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 19 makers) (seen above)
- **L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll)** `chillers` (high, 25 makers)
  - **L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed)** `bphe` (medium, 8 makers) (seen above)
  - **L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll)** `chiller-compressors` (high, 7 makers)
    - **L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors** `mag-bearing-motors` (high, 6 makers)
      - **L3 High-speed rotor balancing, automatic winding and motor test equipment** `rotor-balancing-winding-equipment` (low, 6 makers) (seen above)
      - **L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers** `power-semis-sic-igbt` (medium, 19 makers) (seen above)
      - **L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings** `rotor-sleeve-sensors` (medium, 4 makers)
        - **L4 CNC filament-winding and shrink-fit presses for sleeves** `filament-winding-machines` (medium, 0 makers)
        - **L4 Carbon fibre and filament-winding resin for rotor sleeves** `carbon-fibre-prepreg` (medium, 0 makers)
        - **L4 Eddy-current and inductive position sensors and amplifier electronics** `magnetic-position-sensor-electronics` (medium, 0 makers)
        - **L4 Inconel 718/625 bar and tube** `superalloy-melt-stock` (medium, 0 makers)
        - **L4 Silicon nitride ceramic bearing elements** `bearing-steels-si3n4` (medium, 0 makers)
      - [note kept private]
      - **L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors** `thin-gauge-electrical-steel` (low, 10 makers) (seen above)
    - **L3 High-speed impeller machining and rotor balancing equipment** `precision-machining-balancing` (low, 8 makers)
    - [note kept private]
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 9 makers) (seen above)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (high, 10 makers) (seen above)
  - **L2 Factory chiller test chambers and load banks (at rated load and ambient)** `chiller-test-stands` (medium, 0 makers)
  - [note kept private]
    - **L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid** `acid-grade-fluorspar-hf` (medium, 0 makers) (seen above)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Valves, sensors and electronic expansion valves** `valves-controls` (low, 11 makers) (seen above)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 19 makers) (seen above)
- **L1 Direct-to-chip cold plates and loop manifolds** `cold-plates` (high, 12 makers)
  - **L2 Electroless nickel plating chemistry and lines** `nickel-plating` (medium, 0 makers)
  - **L2 Helium and pressure-decay leak test systems** `helium-leak-test-systems` (medium, 0 makers)
  - **L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type)** `quick-disconnects` (high, 13 makers) (seen above)
  - **L2 Skiving and CNC micro-machining centers** `skiving-cnc-machines` (medium, 0 makers)
  - [note kept private]
  - **L4 Helium leak testing, skiving and microchannel machining equipment** `leak-test-skiving` (low, 3 makers) (seen above)
- **L1 Dry coolers and adiabatic coolers (heat rejection)** `dry-coolers` (high, 12 makers)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 9 makers) (seen above)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (high, 10 makers) (seen above)
  - **L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units** `microchannel-coils` (medium, 11 makers) (seen above)
  - **L2 Variable frequency drives and motor controls** `vfd` (low, 19 makers) (seen above)
  - [note kept private]
  - **L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** `cab-brazing-furnaces` (medium, 4 makers) (seen above)
- **L1 Immersion cooling tanks and dielectric fluids** `immersion` (medium, 11 makers)
  - **L2 Fluorinated two-phase fluids (HFE/fluoroketone) and fluorspar feedstock** `fluorinated-two-phase-fluids` (high, 0 makers)
  - **L2 GTL base oils / PAO / ester dielectric base stocks** `gtl-base-oils-pao` (medium, 0 makers)
  - **L2 Stainless steel tank fabrication, pumps and plate heat exchangers** `immersion-tank-fabrication` (medium, 0 makers)
- **L1 Rear-door heat exchangers** `rdhx` (low, 6 makers)
  - **L2 Copper-tube aluminium-fin and chilled-water coils** `fin-tube-coils` (medium, 9 makers) (seen above)
  - **L2 EC fans and motors for heat rejection and air handling** `ec-fans` (high, 10 makers) (seen above)
  - **L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type)** `quick-disconnects` (high, 13 makers) (seen above)
## Connections to other chains

- **Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row)** (`cdu`)
  - the same makers: Busway, bus duct, UPS, static switches and PDUs (white-space power) in electrical-distribution (`busway-ups-pdu`) [hypothesis, research]. Vertiv, nVent, Schneider (Motivair) and AirJoule/BitSink sell both white-space power and coolant distribution units.
- **Direct-to-chip cold plates and loop manifolds** (`cold-plates`)
  - a shared input: High-purity copper cathode / feedstock in ai-chips (`copper-cathode-ofhc`) [hypothesis, research]. Both ultimately rely on high-purity copper cathode.
  - a shared input: Oxygen-free copper and CuCrZr alloy plate, forgings and tube in aero-engines (`ofhc-copper-cucrzr`) [hypothesis, research]. Oxygen-free copper plate competes for the same OFHC copper supply base.
- **Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll)** (`chiller-compressors`)
  - one is made from the other: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. Oil-free magnetic-bearing centrifugal compressors contain the PM motor.
- **Brazed plate heat exchangers (stainless, copper- or nickel-brazed)** (`bphe`)
  - shared equipment: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) in aero-engines (`custom-furnace-builders-cvi`) [hypothesis, research]. Vacuum brazing furnaces come from the same custom vacuum furnace builders (SECO/WARWICK, Ipsen, ALD) that compete for furnace capacity.
- **EC fans and motors for heat rejection and air handling** (`ec-fans`)
  - the same makers: Electric motors and drives for dry pumps in optical (`pump-motors-and-drives`) [hypothesis, research]. Small brushless motors and drives; overlapping motor makers (Nidec, Sanyo Denki).
  - a shared input: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. EC fan drive boards use the same class of MOSFET/IGBT power chips and microcontrollers.
  - a shared input: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Both use sintered NdFeB magnets; EC fan rotors compete for the same magnet supply.
  - a shared input: Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets in rare-earth-magnets (`bonded-hot-deformed-ndfeb`) [hypothesis, research]. Cooling fan and pump motors may use bonded magnets (e.g. Arnold bonded magnets in commercial refrigeration motors). The node id was not checked in the index file.
  - the same product: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. EC fan motors with PM rotors for heat rejection.
  - the same makers: Hard-disk drive voice-coil and spindle motors in rare-earth-magnets (`hdd-motors`) [hypothesis, research]. Nidec (TSE:6594) is the dominant spindle-motor maker and also appears in cooling and AI-chips chains; node id is a guess.
  - competing uses: Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) in rare-earth-magnets (`rare-earth-mining-concentrate`) [hypothesis, research]. Chiller compressor and pump motors in the cooling chain depend on the same NdPr and Dy/Tb mined supply that EV, wind and defense demand also draw on.
- **Variable frequency drives and motor controls** (`vfd`)
  - a shared input: High-current IGBT and SiC MOSFET power modules (1200V and above) in gas-turbines (`sic-igbt-power-modules`) [hypothesis, research]. High-current IGBT/SiC modules compete for the same module supply.
  - a shared input: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. Same IGBT/SiC power modules and MCUs feed servo drives and VFDs.
  - the same makers: Electric motors and drives for dry pumps in ai-chips (`pump-motors-and-drives`) [hypothesis, research]. Drive makers such as Yaskawa, Nidec, Delta and Mitsubishi Electric also supply motors and drives to other chains.
  - a shared input: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, research]. Same IGBT/SiC power module product.
- **Valves, sensors and electronic expansion valves** (`valves-controls`)
  - the same makers: Carbon and alloy steel pipe, fittings, flanges and valves in gas-turbines (`carbon-alloy-steel-pipe-fittings`) [hypothesis, research]. Industrial valve makers (Flowserve, Emerson) overlap with different product lines.
  - the same makers: MFC sensors, micro-valves, ceramics and UHP valves/fittings in ai-chips (`mfc-sensors-valves-components`) [hypothesis, research]. Different product (semiconductor-grade valves) but the same type of precision-valve makers; low overlap.
  - the same makers: Fuel pumps, metering units, actuators and engine sensors in aero-engines (`fuel-control-sensors`) [hypothesis, research]. Precision valves, sensors and actuators draw on the same makers (Parker, Eaton, Sensata, AMETEK).
  - the same makers: Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) in aero-engines (`mod-controls-fuel`) [hypothesis, research]. Precision valves, pressure/temperature sensors and electronic controls overlap with data center cooling valves and sensors (Parker, Crane, AMETEK type makers); hypothesis.
- **Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric)** (`refrigerants`)
  - the same makers: SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) in electrical-distribution (`sf6-free`) [hypothesis, research]. Fluorochemical makers (Chemours, Honeywell, Daikin, Arkema, SRF, Gujarat Fluorochemicals) overlap with low-GWP refrigerants and compete for fluorine chemistry capacity.
  - competing uses: Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) in ai-chips (`fluorspar-hydrofluoric-acid`) [hypothesis, research]. Semiconductor fluorine gases and refrigerants both draw on HF supply.
- **High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors** (`mag-bearing-motors`)
  - competing uses: Hydrodynamic bearings and sealing systems in gas-turbines (`bearings-seals`) [hypothesis, research]. Magnetic bearings are an alternative to hydrodynamic bearings only in small high-speed machines. Not a substitute for large turbines.
  - the same makers: Main shaft bearings (aerospace bearing steels, ceramic rolling elements) in aero-engines (`main-shaft-bearings`) [hypothesis, research]. SKF is in magnetic bearings for chillers and is also an aerospace bearing maker (SKF is listed in the cooling chain).
  - the same product: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. Magnetic-bearing chiller motors and fan motors in cooling are the downstream users of this chain's sintered magnets.
  - the same makers: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. High-speed permanent-magnet motor makers (Nidec, Allient-type motor firms) overlap with EV traction motor makers.
  - the same product: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in rare-earth-magnets (`mag-bearing-motors`) [hypothesis, same_id]. Both chains have a node with the same node id (mag-bearing-motors).
  - one is made from the other: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [verified, research]. High-speed permanent-magnet motors for magnetic-bearing chillers are a downstream user of this node.
- **Copper tube, copper plate and refrigeration-grade copper** (`copper-tube`)
  - a shared input: Oxygen-free copper tube and bar for water-cooled leads in gas-turbines (`oxygen-free-copper-tube-busbar`) [hypothesis, research]. Oxygen-free copper tube uses the same refined cathode and drawing capacity.
  - competing uses: Busway, bus duct, UPS, static switches and PDUs (white-space power) in electrical-distribution (`busway-ups-pdu`) [hypothesis, research]. Copper bar/tube for busway competes with cooling coils for copper semi-fabricated supply.
  - the same makers: Copper and aluminum conductor (bar, rod, busbar stock) in electrical-distribution (`copper-bar`) [hypothesis, research]. Same copper fabricators (Mueller, Wieland) and same copper cathode/billet input compete for copper supply.
  - a shared input: OFHC copper, stainless sheet and shield stock in electrical-distribution (`ofhc-copper`) [hypothesis, research]. OFHC copper plate/foil for cold plates shares high-purity copper input.
  - a shared input: Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) in electrical-distribution (`winding-wire`) [hypothesis, research]. Competes for copper rod/cathode
- **Sintered NdFeB permanent magnets and rare earths** (`ndfeb-magnets`)
  - competing uses: Electron-beam columns, multibeam sources and SEM components in ai-chips (`ebeam-columns-electron-sources`) [hypothesis, research]. Magnetic lenses use high-grade magnetic materials; volumes are tiny next to cooling-pump motors, so this is a weak link.
  - a shared input: Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) in aero-engines (`mod-controls-fuel`) [hypothesis, research]. Torque motors, resolvers and speed sensors use rare-earth magnets (mainly samarium-cobalt for high temperature) competing for the same magnet supply chain.
  - a shared input: Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets in rare-earth-magnets (`bonded-hot-deformed-ndfeb`) [hypothesis, research]. Uses the same NdPr metal and alloy as sintered magnets.
  - the same product: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [verified, research]. This chain's deep node sintered-ndfeb-magnets is the same product as the cooling chain's shallow ndfeb-magnets.
  - competing uses: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. Magnetic-bearing chiller compressors and EV motors compete for the same high-grade sintered magnets.
  - one is made from the other: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [verified, research]. Sintered NdFeB magnets are the output of this equipment.
  - the same product: Magnet machining, coating, grain-boundary diffusion and magnetising in rare-earth-magnets (`magnet-finishing-coating-machining`) [hypothesis, research]. Cooling chain's NdFeB magnets are finished by this step.
  - one is made from the other: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [hypothesis, research]. Recycled alloy and oxide re-enter sintered NdFeB production used in magnetic-bearing chiller motors.
  - one is made from the other: Magnet swarf and end-of-life magnet scrap (feed) in rare-earth-magnets (`magnet-swarf-recycling-feed`) [hypothesis, research]. Recycled alloy and oxide feed back into sintered NdFeB magnets for chiller compressors, magnetic-bearing motors and EC fans.
  - one is made from the other: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. This alloy is the feedstock for the sintered NdFeB magnets in chiller compressor and fan motors.
  - the same product: Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) in rare-earth-magnets (`rare-earth-mining-concentrate`) [hypothesis, research]. Earlier chains already list MP, Lynas, Neo, USA Rare Earth and China Northern Rare Earth as rare earth makers; this node is their upstream mining layer (node id is a best guess).
  - the same product: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [verified, research]. The cooling chain's shallow NdFeB node is the same sintered magnet. The same makers apply (JL Mag, Shin-Etsu, TDK, MP, USA Rare Earth). Cooling's chiller compressor, pump and fan motors draw on it.
  - the same product: Direct-drive and medium-speed wind turbine generators in rare-earth-magnets (`wind-turbine-generators`) [hypothesis, research]. Same NdFeB magnet input, competing for the same capacity.
- **Controlled-atmosphere and vacuum brazing furnaces and nocolok flux** (`cab-brazing-furnaces`)
  - shared equipment: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Vacuum brazing furnaces (PVA TePla VI.Braze is marketed for vacuum interrupter assembly) come from the same builders.
  - the same makers: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, research]. Controlled-atmosphere and vacuum brazing furnaces for heat exchangers; SECO/WARWICK and Ipsen are common makers.
  - shared equipment: Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection in aero-engines (`repair-equipment`) [hypothesis, research]. Vacuum and controlled-atmosphere brazing furnaces: the same makers and constrained furnace capacity serve data center cold plates and heat exchangers.
- **Helium leak testing, skiving and microchannel machining equipment** (`leak-test-skiving`)
  - competing uses: Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases in ai-chips (`electronic-specialty-gases`) [hypothesis, research]. Helium for leak-testing liquid-cooling parts competes with fab helium use, per the Qatar shortage noted by the research agent.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Inficon and Pfeiffer sell helium leak detectors to cooling-part makers and chip-tool builders.
- **Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors** (`thin-gauge-electrical-steel`)
  - the same makers: Amorphous metal ribbon (iron-based, e.g. Metglas) in electrical-distribution (`amorphous`) [hypothesis, research]. The cooling chain lists amorphous and nanocrystalline core material, and Proterial and Yunlu appear in both chains.
  - competing uses: Laminated transformer cores (cut, stacked, step-lap) in electrical-distribution (`core`) [hypothesis, research]. Thin-gauge silicon steel and amorphous ribbon for high-frequency motors compete for the same electrical-steel and Metglas ribbon supply.
  - competing uses: Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) in electrical-distribution (`dist-xfmr`) [hypothesis, research]. Thin silicon steel / amorphous also used in high-frequency motors; competes for electrical steel capacity.
  - the same makers: Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands in electrical-distribution (`goes-inhibitor-slabs`) [hypothesis, research]. Same electrical-steel producers (Cliffs, Nippon, POSCO, Baosteel) and shared hot-rolling/cold-rolling capacity
  - the same makers: Phosphate/colloidal-silica tension insulation coating chemistry in electrical-distribution (`goes-insulation-coating`) [hypothesis, research]. Thin-gauge silicon steel for motors is insulation-coated by the same mills (Nippon Steel, JFE, POSCO, Baosteel, Cleveland-Cliffs), so coating chemistry and coating lines are shared.
  - a shared input: Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) in electrical-distribution (`lpt`) [hypothesis, research]. Both draw on silicon electrical steel (grain-oriented for transformers, thin-gauge for motors); same producers and annealing/coating capacity.
  - a shared input: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. High-frequency motor cores need thin-gauge electrical steel.
  - the same product: Electrical steel laminations for stators in rare-earth-magnets (`thin-gauge-electrical-steel`) [hypothesis, same_id]. Both chains have a node with the same node id (thin-gauge-electrical-steel).
- **Dysprosium and terbium oxides/metal (heavy rare earths)** (`heavy-rare-earths-dy-tb`)
  - a shared input: Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) in optical (`faraday-rotator-garnet`) [hypothesis, research]. Heavy rare earths (Tb/Gd/Y group) under the same China export controls; Tb is used in some rotators and Gd/Ga in SGGG substrates.
  - competing uses: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Dy/Tb and Y are co-separated from the same heavy REE feed and licensing regime; magnet demand competes for the same separation capacity.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium is co-separated with Dy and Tb from the same heavy-REE feed, so those separators compete for the same capacity
  - a shared input: Thermal barrier, bond and environmental barrier coatings in aero-engines (`tbc-bond-coatings-aero`) [hypothesis, research]. The same Chinese heavy rare earth export-licensing regime covers magnet metals for cooling motors and yttrium and ytterbium for coatings.
  - competing uses: Ytterbium oxide and rare-earth disilicate EBC powders in aero-engines (`ytterbium-oxide`) [hypothesis, research]. Non-China heavy REE separation is being built mainly for Dy/Tb magnets and competes for the same capacity
  - one is made from the other: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. Output of this node (separated Dy and Tb oxide) is the input to the cooling chain's Dy/Tb oxide and metal node.
  - the same product: Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources in rare-earth-magnets (`heavy-rare-earths-dy-tb`) [verified, research]. The same Dy and Tb oxide and metal supply. This chain adds ex-China producers (Lynas, Energy Fuels, MP) and prices.
  - one is made from the other: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [verified, research]. Dy/Tb oxide and metal derive from this feed after separation.
  - competing uses: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [hypothesis, research]. Scrap is a near-term non-Chinese Dy/Tb source, and reduced-Dy designs lower demand for it.
  - a shared input: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [hypothesis, research]. Carester and MP use recycled magnets as feed for Dy/Tb separation; reduced-Dy designs lower demand for the same scarce material.
  - one is made from the other: Recycled magnet swarf and end-of-life magnet oxide feed in rare-earth-magnets (`magnet-swarf-and-end-of-life-recycled-feed`) [hypothesis, research]. Recycled oxide competes with and supplements primary Dy/Tb
  - competing uses: Magnet swarf and end-of-life magnet scrap (feed) in rare-earth-magnets (`magnet-swarf-recycling-feed`) [hypothesis, research]. Swarf is the main non-Chinese near-term source of Dy and Tb, so recyclers compete with every magnet maker for the same scarce heavy rare earths.
  - one is made from the other: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Dy and Tb oxide are outputs of this separation step.
  - a shared input: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [verified, research]. Dy and Tb for high-coercivity grades and diffusion; same oxide and metal supply.
- **High-speed impeller machining and rotor balancing equipment** (`precision-machining-balancing`)
  - shared equipment: Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits in gas-turbines (`rotor-machining-and-spin-test-equipment`) [hypothesis, research]. Rotor balancing and spin-test systems from Schenck (Duerr) serve both turbines and compressors.
  - the same makers: Five-axis blisk milling, ECM and inspection equipment in aero-engines (`five-axis-machining-blisk`) [hypothesis, research]. Same class of 5-axis machine for blisks and impellers; Starrag and DMG Mori named there.
  - competing uses: Large 5-axis gantry machining centres for mould cutting in aero-engines (`large-5-axis-machining-centres`) [hypothesis, research]. Aero engine makers compete for the same 5-axis machine capacity.
- **CAB furnace muffle, mesh belt and nitrogen supply** (`cab-furnace-components`)
  - the same makers: Vacuum and controlled-atmosphere brazing and DBC belt furnaces in gas-turbines (`vacuum-brazing-furnaces`) [hypothesis, research]. Belt-furnace builders (Amtech/BTU, Ipsen) overlap with the CAB furnace builders.
  - a shared input: Helium, nitrogen and argon inert gas supply in aero-engines (`inert-process-gases-helium-nitrogen`) [hypothesis, research]. Same industrial nitrogen supply base.
- **Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet** (`mpe-billet-3003`)
  - the same makers: Copper and aluminum conductor (bar, rod, busbar stock) in electrical-distribution (`copper-bar`) [hypothesis, research]. Hydro appears as aluminium conductor stock supplier there.
- **Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube** (`zinc-arc-spray`)
  - shared equipment: Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) in gas-turbines (`thermal-spray-equipment`) [hypothesis, research]. Same family of thermal spray equipment (arc wire guns), lower-end variant.
  - the same makers: Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys) in aero-engines (`thermal-spray-powders`) [hypothesis, research]. Thermal-spray equipment makers (Oerlikon Metco, Sulzer, Linde AMT) also supply arc-spray hardware; different product, same industrial base.
- **Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers** (`power-semis-sic-igbt`)
  - a shared input: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, research]. Same IGBT dies feed VFD and bearing-amplifier power modules.
  - the same product: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) in gas-turbines (`module-packaging-equipment`) [hypothesis, research]. Same SiC/IGBT power modules used in cooling VFDs; competes for the same equipment.
  - one is made from the other: 4H-SiC substrates (150/200 mm) in gas-turbines (`sic-substrates`) [hypothesis, research]. SiC power modules for cooling VFDs use the same substrates.
- **Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings** (`rotor-sleeve-sensors`)
  - the same makers: Hydrodynamic bearings and sealing systems in gas-turbines (`bearings-seals`) [hypothesis, research]. Waukesha Bearings (Dover) and SKF appear in both active-magnetic-bearing and turbine bearing contexts.
  - a shared input: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, research]. Silicon nitride bearing balls/rings for touchdown bearings use the same Si3N4 ceramic bearing material as aero main-shaft bearings.
  - a shared input: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, research]. Carbon fibre is one option for rotor containment sleeves in data-centre cooling pumps/motors; a different grade, but same fibre industry and PAN precursor.
  - competing uses: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. Carbon-fibre rotor sleeves for high-speed motors use the same fibre industry, at tiny volume next to aerospace.
  - a shared input: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. High-speed motor rotor sleeves for oil-free chillers also use carbon fibre; the same aerospace-grade fibre makers compete for it.
  - competing uses: PAN precursor fibre and acrylonitrile (from propylene and ammonia) in aero-engines (`pan-precursor-acrylonitrile`) [hypothesis, research]. Carbon-fibre rotor containment sleeves draw on the same carbon fibre and precursor capacity (hypothesis).
  - a shared input: High-purity silicon nitride powder in aero-engines (`si3n4-powder`) [hypothesis, research]. Si3N4 powder feeds ceramic bearing elements.
  - a shared input: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. Inconel sleeve stock comes from the nickel superalloy supply chain.
- **High-speed rotor balancing, automatic winding and motor test equipment** (`rotor-balancing-winding-equipment`)
  - the same product: Precision machining and balancing equipment for turbo rotors in gas-turbines (`rotor-balancing-5-axis-machining`) [hypothesis, research]. Turbo rotor balancing equipment.
  - the same product: Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits in gas-turbines (`rotor-machining-and-spin-test-equipment`) [hypothesis, research]. Balancing and spin test machines (Schenck/Duerr) overlap.
  - the same product: Stator winding and magnet-assembly machinery in ai-chips (`motor-winding-machines`) [hypothesis, research]. Same stator winding machinery (Nittoku, Aumann, Odawara) listed in the AI chips chain.
  - shared equipment: Precision rotor profile grinding and balancing machines in aero-engines (`rotor-grinding-machines`) [hypothesis, research]. Rotor balancing machines are shared.
  - shared equipment: Defense and aerospace motors, actuators and guidance systems in rare-earth-magnets (`defense-aerospace-actuators`) [hypothesis, research]. Stator winding equipment used for actuator and fan motors.
  - shared equipment: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. Rotor balancing and automatic winding equipment is shared.
  - the same product: High-speed rotor balancing, automatic winding and motor test equipment in rare-earth-magnets (`rotor-balancing-winding-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rotor-balancing-winding-equipment).
- **Acid-grade fluorspar (97% CaF2) and hydrofluoric acid** (`acid-grade-fluorspar-hf`)
  - the same product: Acid-grade fluorspar and anhydrous HF in ai-chips (`acid-grade-fluorspar-hf`) [hypothesis, same_id]. Both chains have a node with the same node id (acid-grade-fluorspar-hf).
  - a shared input: Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases in ai-chips (`electronic-specialty-gases`) [hypothesis, research]. NF3, WF6 and HF all come from fluorspar-based fluorine chemistry, which also feeds brazing flux for cooling hardware.
  - a shared input: EUV and ArF photoresists and high-purity process chemicals in ai-chips (`euv-photoresist-chemicals`) [hypothesis, research]. Electronic-grade HF etchants and fluorinated resist components derive from the same fluorspar chain.
  - a shared input: Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte in rare-earth-magnets (`fluoride-salts-ndf3-lif`) [hypothesis, research]. Acid-grade fluorspar and HF also feed refrigerants and fluoroaluminate flux, so they compete for the same HF capacity.
- **Premium H13 hot-work tool steel for extrusion dies** (`h13-die-steel`)
  - the same product: Hardened tool steel (H13-class) die blocks in gas-turbines (`hardened-tool-steel`) [hypothesis, research]. Same H13-class die block product.
  - the same product: Hardened tool steel and carbide die stock in gas-turbines (`tool-steel-die-blocks`) [hypothesis, research]. Hardened tool steel die stock overlaps.
  - the same product: Hot-work tool steel blocks for dies in aero-engines (`tool-steel-h13`) [hypothesis, research]. Same H13 die steel blocks, used for aerospace forging and extrusion dies.
- **Precision wire EDM machines for die cutting** (`wire-edm-machines`)
  - the same makers: Airfoil machine tools: creep-feed grinders, 5-axis blade mills, EDM and laser drilling machines, ECM in gas-turbines (`airfoil-machine-tools`) [hypothesis, research]. EDM machines for turbine parts; same vendors
  - the same product: High-precision 5-axis milling, EDM and jig-grinding machines for die cutting in gas-turbines (`core-die-machining-equipment`) [hypothesis, research]. Wire EDM for die cutting in cooling extrusion dies
  - the same makers: High-precision 5-axis milling, EDM and jig-grinding machines for die cutting in gas-turbines (`core-die-machining-equipment`) [hypothesis, research]. EDM and jig-grinding machines for die cutting from the same machine-tool makers
  - a shared input: EDM brass and coated wire in gas-turbines (`edm-wire-electrode`) [hypothesis, research]. Brass/coated EDM wire is the consumable of the same machines
  - the same product: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in aero-engines (`tool-steel-edm-5axis-machines`) [hypothesis, research]. Same wire/sinker EDM machine category used for micron die making
- **Horizontal extrusion presses (10-30 MN class, multi-strand)** (`mpe-extrusion-presses`)
  - the same makers: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Heavy forging and extrusion presses compete for the same builders' fabrication and machining capacity.
  - the same makers: Heavy extrusion and forging presses in aero-engines (`forging-presses-ring-mills`) [hypothesis, research]. Heavy extrusion and forging presses come from the same few builders (Danieli, SMS group, CITIC Heavy, Schuler, Siempelkamp).
  - shared equipment: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. The aero chain maps extrusion presses for powder and titanium billet; the same press-builder base and heavy hydraulic content.
  - the same makers: Heavy forged/cast press frames, cylinders and large hydraulics in aero-engines (`press-fabrication-heavy-castings`) [hypothesis, research]. Extrusion presses use similar heavy frames and cylinders; Danieli is named in both.
- **Strip casters, jet mills, vacuum sintering furnaces** (`magnet-furnaces-strip-caster`)
  - shared equipment: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Weak link: vacuum induction melting equipment is also used for rare earth alloy strip casting.
  - competing uses: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Gas-turbine blade casting furnaces draw on the same ALD, Retech, Consarc capacity.
  - shared equipment: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Vacuum sintering furnaces are also used for sintered magnets; same builder pool (ULVAC, Shimadzu and others).
  - the same product: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Same NdFeB magnets and therefore same production equipment.
  - shared equipment: Debinding and high-temperature sintering furnaces in aero-engines (`debinding-sintering-furnaces`) [hypothesis, research]. High-temperature vacuum sintering furnaces overlap.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ULVAC, Retech, Consarc and ALD also supply rare-earth magnet furnaces.
  - the same product: Chinese strip caster and vacuum sintering furnace builders in rare-earth-magnets (`chinese-vim-sc-builders`) [hypothesis, research]. Same strip caster and vacuum sintering furnace product in the data center cooling chain.
  - the same product: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Cooling chain already lists strip casters, jet mills and vacuum sintering furnaces for magnets.
  - shared equipment: Hydrogen processing (HPMS) furnaces and drive disassembly machines in rare-earth-magnets (`hydrogen-processing-furnaces-hpms`) [hypothesis, research]. Cooling chain maps strip casters, jet mills and vacuum sintering furnaces, the same builders as hydrogen decrepitation furnaces.
  - the same product: Oxygen-free jet mills and classifiers in rare-earth-magnets (`jet-mill-classifier-systems`) [calculated, research]. The cooling chain lists strip casters, jet mills and vacuum sintering furnaces as one equipment node; same jet mills.
  - the same makers: Oxygen-free jet mills and classifiers in rare-earth-magnets (`jet-mill-classifier-systems`) [hypothesis, research]. Gas-turbine chain node for flame furnaces, classifiers and jet mills lists the same powder-equipment makers (Hosokawa Micron TSE:6277). Node id is approximate; I saw only the truncated text 'roidizing-furnaces'.
  - the same product: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [verified, research]. Cooling chain already lists strip casters, jet mills and vacuum sintering furnaces as magnet equipment.
  - the same product: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [verified, research]. The cooling chain already maps strip casters, jet mills and sintering furnaces. ULVAC's order from Evolution Metals is confirmed in an SEC 10-Q.
  - the same product: Chinese strip caster, HD furnace and field press builders (unnamed) in rare-earth-magnets (`ndfeb-equipment-chinese-builders`) [calculated, research]. Same equipment set (strip casters, jet mills, sintering furnaces) mapped from the cooling chain; known makers there are ULVAC, SECO/WARWICK, ALD, Hosokawa and Shenyang Guangtai Vacuum.
  - shared equipment: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [verified, research]. Strip casters and sintering furnaces gate alloy and magnet capacity; EMAT bought furnaces from ULVAC Korea.
  - the same makers: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [hypothesis, research]. Cooling chain already lists strip casters, jet mills and sintering furnaces from ULVAC, SECO/WARWICK, ALD and Consarc; same makers and same ULVAC order books.
  - the same makers: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Strip casters, jet mills and sintering furnaces come from the same builders.
  - shared equipment: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Strip casters, jet mills and vacuum sintering furnaces are the same equipment set.
  - shared equipment: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. Vacuum induction melting, jet mills, magnetic-field presses and sintering furnaces are the same equipment used for NdFeB (strip casters apply less to SmCo).
  - the same makers: Qualified rare-earth strip-casting furnace builders (delivery slots) in rare-earth-magnets (`strip-caster-furnace-builders-capacity`) [hypothesis, research]. Consarc and others build VIM furnaces for several chains.
  - the same product: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. The data center cooling chain already carries a strip caster / jet mill / sintering furnace node; this node is a sub-component of it.
- **NdPr metal and strip-cast alloy** (`ndpr-metal-alloy`)
  - shared equipment: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Separation equipment upstream makes the NdPr oxide that feeds metallisation, and competes for the same separation capacity.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. NdPr metal and alloy feed NdFeB magnets for servo motors in the AI chip equipment chain.
  - the same product: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [verified, research]. The same NdPr metal and strip-cast alloy node. Makers are LCM/USA Rare Earth, Energy Fuels' Korean plant and MP Materials, all confirmed in SEC filings.
  - the same product: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [verified, research]. The cooling chain's NdPr metal and alloy node is the product these cells make; same makers (LCM/USAR, Energy Fuels KMP, MP Materials).
  - the same makers: Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) in rare-earth-magnets (`reo-metallization-furnaces`) [verified, research]. Same makers (Less Common Metals, Energy Fuels KMP, REalloys) also make NdPr metal and alloy.
  - a shared input: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [verified, research]. NdPr metal and strip-cast alloy is the direct raw material of every sintered magnet.
- **Samarium and cobalt for SmCo** (`samarium-cobalt`)
  - the same makers: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Shin-Etsu, TDK, Proterial make both NdFeB and SmCo.
  - a shared input: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, research]. Cobalt metal is the main input by weight.
  - shared equipment: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same solvent-extraction separation plants that produce samarium oxide.
  - the same product: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. SmCo magnets for aerospace torque motors compete for the same scarce non-China SmCo capacity.
  - competing uses: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. SmCo magnets and superalloys both consume cobalt, and DRC export quotas affect both.
  - one is made from the other: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. SmCo magnet makers (Arnold, VAC, EEC) are the buyers of this cobalt.
  - one is made from the other: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. Cooling chain lists Arnold SmCo (RECOMA) and Electron Energy; they consume the cobalt. Exact node id not verified.
  - a shared input: Defense and aerospace motors, actuators and guidance systems in rare-earth-magnets (`defense-aerospace-actuators`) [hypothesis, research]. Same samarium and SmCo supply feeds defense actuators and data-center high-temperature motors.
  - the same makers: SmCo vacuum induction melting and alloy making in rare-earth-magnets (`samarium-cobalt-alloy-melting`) [hypothesis, research]. Arnold RECOMA SmCo is already listed under the cooling chain's magnet nodes (node id not verified; matched by maker name in the index file)
  - competing uses: Samarium oxide and samarium metal in rare-earth-magnets (`samarium-oxide-metal`) [hypothesis, research]. Cooling chain's rare-earth magnet constraint (Chinese metal/alloy makers, Shenghe, China Northern) shares the same Chinese separators and export licensing; node id not verified in index.
  - the same product: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [verified, research]. The same SmCo magnets. Arnold (NYSE:CODI) is confirmed in its parent's 10-K. VAC and Electron Energy are also makers.
- **Rotor retention sleeves and magnet coatings** (`rotor-sleeve`)
  - a shared input: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Same NdFeB magnets and platers as servo motors
  - a shared input: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, research]. Same carbon fibre and epoxy prepreg producers (Toray, Teijin, Hexcel) supply the sleeve fibre
  - the same makers: Magnet machining, coating, grain-boundary diffusion and magnetising in rare-earth-magnets (`magnet-finishing-coating-machining`) [hypothesis, research]. Magnet coatings and rotor sleeves are applied by the same magnet finishers for chiller motors.
- **Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing)** (`lamination-stamping-bonding-tooling`)
  - one is made from the other: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, research]. Generator stator cores are also stamped laminations.
  - shared equipment: Laminated transformer cores (cut, stacked, step-lap) in electrical-distribution (`core`) [hypothesis, research]. Lamination cutting and annealing equipment overlaps with motor-lamination tooling.
  - shared equipment: Core cutting and stacking lines and slitting/annealing lines in electrical-distribution (`core-lines`) [hypothesis, research]. Thin lamination stamping/annealing equipment overlaps in technique and possibly vendors
  - the same makers: Core cutting and stacking lines and slitting/annealing lines in electrical-distribution (`core-lines`) [hypothesis, research]. Transformer core cutting/stacking lines and motor lamination stamping share Worthington-type processors and electrical steel supply.
  - shared equipment: High-temperature box annealing, decarburization and coating line furnaces for GOES in electrical-distribution (`goes-annealing-furnaces`) [hypothesis, research]. Stress-relief annealing furnaces overlap with electrical-steel annealing furnaces; Park-Ohio Ajax induction equipment appears in both.
- **Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon** (`rapid-solidification-ribbon-casting`)
  - the same product: Amorphous metal ribbon (iron-based, e.g. Metglas) in electrical-distribution (`amorphous`) [hypothesis, research]. Casting lines make the amorphous ribbon; same makers (Proterial/Metglas, Yunlu, AT&M).
  - shared equipment: Amorphous metal ribbon (iron-based, e.g. Metglas) in electrical-distribution (`amorphous`) [hypothesis, research]. Planar-flow melt-spinning casting lines are the same equipment class.
  - shared equipment: Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) in electrical-distribution (`dist-xfmr`) [hypothesis, research]. Amorphous ribbon casting lines serve transformer cores.
  - the same product: Planar-flow melt-spinning casting lines in electrical-distribution (`rapid-solidification-ribbon-casting`) [hypothesis, same_id]. Both chains have a node with the same node id (rapid-solidification-ribbon-casting).
- **Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills)** (`cold-rolling-mills-thin-strip`)
  - the same makers: Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip in gas-turbines (`sheet-cold-rolling-mills`) [hypothesis, research]. 20-high mills are also used for nickel alloy strip.
  - shared equipment: High-temperature box annealing, decarburization and coating line furnaces for GOES in electrical-distribution (`goes-annealing-furnaces`) [hypothesis, research]. High-temperature annealing and coating lines.
  - the same product: Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel in electrical-distribution (`goes-cold-rolling-mills`) [hypothesis, research]. Same Sendzimir/SMS/Primetals mills for silicon steel.
  - shared equipment: Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel in electrical-distribution (`goes-cold-rolling-mills`) [hypothesis, research]. Same equipment class: thin-strip cold rolling mills and annealing lines for silicon steel (Sendzimir-type), from the same builders.
- **Premium ESR/vacuum-degassed H13 hot-work die steel blocks** (`h13-esr-die-steel`)
  - shared equipment: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, research]. ESR/VAR remelting furnaces and Carpenter are shared with die steel.
  - shared equipment: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in aero-engines (`tool-steel-edm-5axis-machines`) [hypothesis, research]. Die shops machine H13 blocks with EDM and 5-axis machines. This is the same kit the die-making step in both chains needs.
  - the same product: Hot-work tool steel blocks for dies in aero-engines (`tool-steel-h13`) [hypothesis, research]. Same hot-work tool-steel blocks, used for forging dies in aero-engines.
- **Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** (`heavy-ree-feedstock-ionic-clay-monazite`)
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Same feedstock.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in gas-turbines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - a shared input: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same feedstock
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - a shared input: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. Takes MREC and xenotime feed as input, the same feedstock node as in cooling, aero-engines and gas-turbines.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) in rare-earth-magnets (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock, used for Dy and Tb in motors.
  - the same product: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [verified, research]. The identical heavy-REE feedstock (ionic clay mixed carbonate, xenotime, monazite). Serra Verde, now owned by USA Rare Earth, is the one operating ex-China ionic-clay source (10-Q).
  - a shared input: Thorium and uranium residue handling and radioactive waste permits for monazite processing in rare-earth-magnets (`rare-earth-radioactive-residue-management`) [hypothesis, research]. Monazite and xenotime feedstock is the source of the radioactive residue; same Energy Fuels and Lynas feed streams.
- **Solvent-extraction separation circuits and extractants for heavy REE** (`ree-solvent-extraction-separation`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Tb oxide is also used in Faraday rotator garnets; competes for the same terbium.
  - competing uses: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium and Dy/Tb compete for the same scarce ex-China heavy SX stages.
  - a shared input: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [hypothesis, research]. Extractants P507/D2EHPA/Cyanex plus HCl and oxalic acid are the same inputs.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same product node mapped in the gas turbine chain.
  - competing uses: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. NdFeB servo magnets compete for Dy/Tb.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium oxide separation uses the same heavy-REE SX capacity; Energy Fuels, USAR, Neo Silmet, Chinese separators overlap.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same mixer-settler banks, extractants and kilns for rare earth separation.
  - a shared input: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [hypothesis, research]. Cyanex extractants (Syensqo) and Lewatit resins used in both.
  - shared equipment: Hydrometallurgy and solvent-extraction plant engineering in aero-engines (`solvent-extraction-plant-engineering`) [hypothesis, research]. SX plant engineering (Metso) serves REE circuits.
  - the same product: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. The cooling chain already maps heavy rare earth SX circuits, which is this same process, so the node can be merged.
  - shared equipment: Recycled magnet swarf and end-of-life magnet oxide feed in rare-earth-magnets (`magnet-swarf-and-end-of-life-recycled-feed`) [hypothesis, research]. Recycling oxide route uses the same solvent-extraction separation
  - a shared input: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. The same extractants feed every solvent-extraction rare earth separation circuit (MP, Lynas, Energy Fuels, USA Rare Earth, Neo, Solvay).
  - a shared input: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [verified, research]. This node is the consumable input to the SX separation circuits (Lynas, MP, Energy Fuels, Neo, USAR).
  - the same product: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [verified, research]. The same solvent-extraction separation circuits. Separators are Lynas, MP, Energy Fuels and Neo. Energy Fuels' 10-Q confirms commercial NdPr and pilot-scale Dy/Tb.
  - the same makers: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Separators (Energy Fuels, MP, USAR, Neo, Lynas) are the customers of this equipment.
  - shared equipment: Acid leaching, solvent-extraction circuits and reagents for long-loop recycling in rare-earth-magnets (`recycling-hydromet-reagents-equipment`) [hypothesis, research]. Same mixer-settler separation circuits used for primary heavy rare earths; recyclers compete for the same engineering firms and extractants.
  - the same product: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid in rare-earth-magnets (`ree-solvent-extraction-equipment-extractants`) [hypothesis, research]. SX circuits and extractants for heavy REE.
- **Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces** (`ree-metallization-reduction`)
  - the same makers: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. USAR (LCM) and others produce yttrium metal and Dy/Tb metal.
  - a shared input: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. NdFeB magnets for servo motors use the same Dy/Tb metal.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same ex-China rare earth separators and metal makers (USAR/LCM, Energy Fuels, Neo) also serve yttrium, which also competes for processing capacity.
- **Magnet swarf and end-of-life magnet scrap** (`magnet-swarf-recycling-feed`)
  - the same product: E-scrap and hard-drive shredding and pre-sorting networks in rare-earth-magnets (`ewaste-hdd-shredding-presorting`) [hypothesis, research]. Cooling chain already lists magnet recycled feed; data-centre fan/pump motor magnets and retired data-centre drives share the same decommissioning flow.
  - a shared input: Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) in rare-earth-magnets (`magnet-identification-sorting-tech`) [hypothesis, research]. Same scrap magnet feed that this equipment helps sort.
  - the same product: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [verified, research]. The same swarf and end-of-life scrap feed. MP and USA Rare Earth confirm recycling plans in their filings.
  - the same product: Recycled magnet swarf and end-of-life magnet oxide feed in rare-earth-magnets (`magnet-swarf-and-end-of-life-recycled-feed`) [verified, research]. Same scrap feed: magnet swarf and end-of-life magnets
  - the same product: Magnet swarf and end-of-life magnet scrap (feed) in rare-earth-magnets (`magnet-swarf-recycling-feed`) [verified, research]. The cooling chain already maps this same node as feed to NdPr metal and heavy rare earths; the product is identical.
  - competing uses: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Recycled feed competes for the same small ex-China alloy capacity.
  - a shared input: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Recycled swarf is an alternative feed to this separation step (MP recycling at Mountain Pass).
  - a shared input: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Magnet swarf and end-of-life scrap are recycled into new alloy.
  - a shared input: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. SmCo swarf from grinding is a recyclable source of samarium and cobalt, like NdFeB swarf.
- **Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** (`vacuum-furnace-hot-zones`)
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in optical (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in electrical-distribution (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Same product mapped in the cooling chain.
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
- **Medium-frequency induction power supplies** (`mf-induction-power-supplies`)
  - the same product: High-power medium-frequency induction power supplies (IGBT/SiC inverters) in gas-turbines (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: Rectifier/induction power supply expertise (shared) in aero-engines (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. Same product in the magnet-furnace branch of the cooling chain.
  - the same product: Induction power supplies and furnace controls in rare-earth-magnets (`induction-power-supplies`) [hypothesis, research]. Same product used in rare-earth metal melting and strip casting upstream of cooling-related magnets.
  - the same product: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. Same node name mapped in the data center cooling chain (rare-earth metal melting).
- **Vacuum induction, arc and electroslag furnaces** (`vim-var-esr-furnaces`)
  - the same product: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vim-var-esr-furnaces).
  - the same makers: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. The cooling chain already lists ULVAC, ALD, Consarc and Retech for vacuum melting. This is the same builder set, now needed for rare-earth alloy.
- **Separated NdPr oxide** (`ndpr-oxide`)
  - the same product: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [verified, research]. Separated NdPr oxide is the main output.
- **Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes** (`fluoride-salts-neodymium-fluoride`)
  - the same product: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [verified, research]. Same node mapped in data center cooling chain (magnet supply for pumps and fans)
  - a shared input: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Fluoride salts and graphite used in the molten-salt electrolysis bath.
  - shared equipment: Tungsten APT and high-purity tungsten powder in rare-earth-magnets (`tungsten-apt-powder-rare-earth`) [hypothesis, research]. W cathodes used in the same electrolysis cells.
- **Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces** (`electrolysis-furnaces-metallization`)
  - shared equipment: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [verified, research]. That node lists vacuum induction melting and strip-casting furnaces for rare earth metal and alloy making.
  - shared equipment: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Strip-casting and vacuum induction melting furnaces are used both to make NdFeB alloy flake and, upstream, metal from electrolysis.
  - shared equipment: Chinese strip caster, HD furnace and field press builders (unnamed) in rare-earth-magnets (`ndfeb-equipment-chinese-builders`) [hypothesis, research]. Vacuum induction melting and strip-casting furnaces are shared with rare-earth metal and alloy production.
  - the same product: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [verified, research]. Molten-salt electrolysis cells and vacuum induction melting furnaces are the same equipment set.
  - shared equipment: Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) in rare-earth-magnets (`reo-metallization-furnaces`) [hypothesis, research]. Same family of vacuum and molten-salt furnaces used for rare-earth metal making in the cooling chain.
  - shared equipment: Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) in rare-earth-magnets (`water-cooled-copper-chill-wheels`) [hypothesis, research]. The cooling chain maps vacuum induction melting and strip-casting furnaces as a node. This part is a component of the same strip-casting machine.
- **Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte** (`hydrofluoric-acid-calcium-reductant`)
  - the same product: Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte in rare-earth-magnets (`fluoride-salts-ndf3-lif`) [hypothesis, research]. The cooling chain maps anhydrous HF, fluorinating agents and molten-salt electrolyte as a node for the same class of fluoride salts used in rare-earth metal reduction.
  - a shared input: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Anhydrous HF is the fluorination reagent
  - the same product: Anhydrous hydrofluoric acid and fluorinating agents in rare-earth-magnets (`hydrofluoric-acid-calcium-reductant`) [hypothesis, same_id]. Both chains have a node with the same node id (hydrofluoric-acid-calcium-reductant).
- **Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles** (`rare-earth-metal-vacuum-reduction-furnaces`)
  - the same makers: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Metal reduction and VIM furnaces are built by the same vendors.
  - shared equipment: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Vacuum melting and reduction furnaces come from the same suppliers.
  - shared equipment: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Same vacuum induction and reduction furnaces.
  - the same product: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [verified, research]. Calcium-reduction and vacuum furnaces for Dy, Tb and Sm metal.
  - the same product: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Same node id in the data center cooling chain (vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles) with the same four builders.
  - shared equipment: Tantalum (crucibles, sheet) in rare-earth-magnets (`tantalum`) [hypothesis, research]. Cooling chain maps the same furnaces with tantalum or tungsten crucibles.
- **Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid** (`rare-earth-extractants-acids`)
  - the same product: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-extractants-acids).
  - a shared input: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. Oxalic acid is the precipitant here and is listed in the extractants and acids node.
  - the same product: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. This node is the upstream chemistry of the extractants node already mapped in the cooling chain (P507/PC88A, D2EHPA, Cyanex, with Syensqo, Daihachi and Chinese P507 producers as makers).
  - the same product: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [verified, research]. The cooling chain already maps the same extractants and acids, and names Syensqo Cyanex, Daihachi PC88A and Chinese P507 producers.
  - a shared input: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Same extractant and acid supply.
  - the same product: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [verified, research]. The same extractants (P507/PC88A, D2EHPA, Cyanex) and acids. USA Rare Earth's 10-Q confirms difficulty obtaining reagents and equipment. Maker attribution (Syensqo, Daihachi) is unverified.
  - a shared input: Acid leaching, solvent-extraction circuits and reagents for long-loop recycling in rare-earth-magnets (`recycling-hydromet-reagents-equipment`) [hypothesis, research]. Recycling circuits use the same extractants (P507, PC88A, Cyanex) and HCl/oxalic acid.
  - the same product: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid in rare-earth-magnets (`ree-solvent-extraction-equipment-extractants`) [hypothesis, research]. Same extractants plus HCl/oxalic acid input.
- **Mixer-settler banks, pumps and organic-phase tankage for SX** (`mixer-settler-banks`)
  - the same product: Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) in rare-earth-magnets (`mixer-settler-fabrication`) [verified, research]. Same product: mixer-settler banks, pumps and organic-phase tankage for SX, with the same known makers (Metso, Chinese turnkey vendors).
  - the same product: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. The same mixer-settler banks and organic tankage.
  - the same product: Mixer-settler banks and SX plant engineering in rare-earth-magnets (`sx-mixer-settler-equipment`) [hypothesis, research]. Same mixer-settler banks and organic tankage for SX.
- **5-axis milling, wire/sinker EDM and jig grinders for micron die making** (`tool-steel-edm-5axis-machines`)
  - the same product: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in aero-engines (`tool-steel-edm-5axis-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (tool-steel-edm-5axis-machines).
- **Vacuum brazing furnaces and plate presses** (`vacuum-brazing-furnaces`)
  - the same product: Vacuum and controlled-atmosphere brazing and DBC belt furnaces in gas-turbines (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
  - the same product: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
- **Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps** (`pump-motors-and-drives`)
  - the same product: Electric motors and drives for dry pumps in optical (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors and drives for dry pumps in ai-chips (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. PM/EC circulator pump motors.
  - the same product: Electric motors and drives for dry pumps in rare-earth-magnets (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
- **Mechanical seals, carbon/ceramic bearings** (`mechanical-seals-bearings`)
  - the same makers: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, research]. SKF appears in the data center cooling chain (bearings). It is also a main-shaft bearing and aero-qualified steel producer (Ovako). The cross-link node id is a best guess, so check the index.
  - the same makers: Main shaft bearings (aerospace bearing steels, ceramic rolling elements) in aero-engines (`main-shaft-bearings`) [hypothesis, research]. SKF (AB SKF) appears in the data center cooling chain; the same company is a major aerospace bearing maker. Bearing steel and ceramic ball makers compete with industrial and EV bearing demand.
- **Refined copper cathode / billet** (`copper-cathode-ofhc`)
  - the same product: High-purity copper cathode / rod in electrical-distribution (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
  - the same product: High-purity copper cathode / feedstock in ai-chips (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
- **4H-SiC substrates (150/200 mm)** (`sic-substrates`)
  - the same product: 4H-SiC substrates (150/200 mm) in gas-turbines (`sic-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-substrates).
- **200 mm silicon wafer fab capacity for IGBT dies** (`8-inch-silicon-wafer-foundry`)
  - the same product: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, same_id]. Both chains have a node with the same node id (8-inch-silicon-wafer-foundry).
- **SiC PVT crystal growth furnaces (induction-heated)** (`pvt-sic-growth-furnaces`)
  - the same product: SiC PVT crystal growth furnaces (induction-heated) in gas-turbines (`pvt-sic-growth-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (pvt-sic-growth-furnaces).
- **Carbon fibre and filament-winding resin for rotor sleeves** (`carbon-fibre-prepreg`)
  - the same product: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, same_id]. Both chains have a node with the same node id (carbon-fibre-prepreg).
- **Inconel 718/625 bar and tube** (`superalloy-melt-stock`)
  - the same product: Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) in gas-turbines (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
  - the same product: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) in aero-engines (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
- **Silicon nitride ceramic bearing elements** (`bearing-steels-si3n4`)
  - the same product: Vacuum-melted bearing steels and silicon nitride balls in aero-engines (`bearing-steels-si3n4`) [hypothesis, same_id]. Both chains have a node with the same node id (bearing-steels-si3n4).
- **High-temperature annealing furnaces** (`goes-annealing-furnaces`)
  - the same product: High-temperature box annealing, decarburization and coating line furnaces for GOES in electrical-distribution (`goes-annealing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (goes-annealing-furnaces).
- **Samarium oxide and samarium metal (rare-earth separation and metallization)** (`samarium-oxide-metal`)
  - one is made from the other: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Sm oxide is made in this step and then reduced to metal.
  - the same product: Samarium oxide and samarium metal in rare-earth-magnets (`samarium-oxide-metal`) [verified, research]. The same samarium oxide and metal. USA Rare Earth's 10-Q confirms limited samarium metal for LCM. MP's $150m DoW samarium loan is confirmed in the MP 10-Q.
  - a shared input: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. Samarium oxide and metal feed both chains; supply is mostly Chinese and controlled.
- **Cobalt (metal)** (`cobalt`)
  - the same product: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - the same product: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - the same product: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. Cooling chain lists cobalt metal for SmCo in chiller and motor magnets.
  - the same product: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. The cooling chain lists cobalt metal for SmCo as well.
- **EDM brass and coated wire** (`edm-wire-electrode`)
  - the same product: EDM brass and coated wire in gas-turbines (`edm-wire-electrode`) [hypothesis, same_id]. Both chains have a node with the same node id (edm-wire-electrode).


## Public small and unknown-cap makers (under $2B)

| Company | Listing | [note kept private] | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Johnson Controls (YORK) | NYSE:JCI | unknown (-) | chiller-compressors | keep | YORK YZ and YMC2 active-magnetic-bearing centrifugal chillers, in-house compressors | https://www.york.com/insights/2023/not-all-magnetic-bearings-are-created-equal |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | ndfeb-magnets | keep | Sintered NdFeB magnets, 600 tpa Stillwater OK; owns Less Common Metals (UK) and Serra Verde Pela Ema mine (Sept 2026) | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| ULVAC, Inc. | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | magnet-furnaces-strip-caster | keep | Vacuum induction melting furnaces, strip casters and continuous vacuum sintering furnaces for NdFeB; sells via ULVAC Kor | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | ndpr-metal-alloy | keep | NdPr metal and alloy at the Independence Facility, Fort Worth, Texas (also sells oxide, and NdFeB magnets since Dec 2025 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Energy Fuels Inc. (Korean Metals Plant via ASM) | NYSE American:UUUU | unknown (-) | ree-metallization-reduction | keep | Dy, Tb and NdPr metals and NdFeB alloy at the Korean Metals Plant, South Korea, acquired with ASM on 2026-08-28 | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| USA Rare Earth, Inc. (Less Common Metals, Cheshire UK) | Nasdaq:USAR | unknown (-) | ree-metallization-reduction | keep | Rare earth metals, alloys and strip cast, including conversion of Dy/Tb oxide to metal at LCM | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Energy Fuels Inc. | NYSE American:UUUU | unknown (-) | ree-solvent-extraction-separation | keep | White Mesa Mill SX circuits: commercial NdPr (Phase 1, 850 to 1,000 tpy) and on-spec Dy and Tb oxide at pilot scale; Pha | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | ree-solvent-extraction-separation | keep | Mountain Pass SXD (didymium) and SXH (bulk heavy REE separation) circuits; adding dedicated heavy REE separation | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| voestalpine High Performance Metals (Böhler / Uddeholm) | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | h13-esr-die-steel | keep | ESR/vacuum-degassed H13 (Uddeholm Orvar Supreme, Böhler W302 ISOBLOC) from the Kapfenberg and Hagfors tool-steel mills | https://www.voestalpine.com/highperformancemetals/canada/en-ca/products/superior-h13/ |
| Vertiv Holdings | NYSE:VRT | unknown (-) | cdu | keep | CDUs across thermal chain | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm |
| Modine Manufacturing (Modexus) | NYSE:MOD | unknown (-) | cdu | keep | CDUs within indoor products | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| AAON (BASX) | Nasdaq:AAON | unknown (-) | cdu | keep | Proprietary BASX CDU launched 2025 | https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm |
| Super Micro Computer | Nasdaq:SMCI | unknown (-) | cdu | keep | CDUs in DCBBS | https://www.sec.gov/Archives/edgar/data/1375365/000137536526000022/smci-20260630.htm |
| Sanmina | Nasdaq:SANM | unknown (-) | cdu | keep | CDUs in rack-integrated systems | https://www.sec.gov/Archives/edgar/data/897723/000089772326000048/sanm-20261003.htm |
| Trane Technologies | NYSE:TT | unknown (-) | chillers | keep | Air- and water-cooled centrifugal, screw, scroll chillers (CenTraVac, Series R, Sintesis); owns Stellar/LiquidStack stak | https://www.sec.gov/Archives/edgar/data/1466258/000162828026068122/tt-20260930.htm |
| Carrier Global | NYSE:CARR | unknown (-) | chillers | keep | AquaEdge/AquaForce centrifugal and screw chillers, 30CF air-cooled centrifugal; also Toshiba Carrier in Japan | https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm |
| Johnson Controls (York) | NYSE:JCI | unknown (-) | chillers | keep | YORK YZ magnetic-bearing centrifugal, YVAA/YVFA air-cooled screw chillers; Johnson Controls-Hitachi JV | https://www.sec.gov/Archives/edgar/data/833444/000083344426000108/jci-20260930.htm |
| Daikin Industries (Daikin Applied, McQuay, Airedale-rival; Smardt) | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown (-) | chillers | keep | Magnetic-bearing and screw/scroll chillers, Pathfinder/Trailblazer; Daikin Applied Americas, Europe | https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm |
| Modine Manufacturing (Airedale by Modine) | NYSE:MOD | unknown (-) | chillers | keep | Data center chillers (Airedale), modular chillers in HVAC Technologies; Data Centers is its own reported segment from Ap | https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm |
| Vertiv Holdings Co (incl. ThermoKey S.p.A.) | NYSE:VRT | unknown (-) | dry-coolers | keep | Heat rejection incl. dry coolers; ThermoKey acquired June 2026 | https://www.sec.gov/Archives/edgar/data/1674101/000162828026042641/exhibit991vrt-q220266122026.htm |
| NN Inc | Nasdaq:NNBR | unknown (-) | quick-disconnects | keep | Liquid cooling connectors for data center thermal management (Data Center & Electric Grid end market) | https://www.sec.gov/Archives/edgar/data/918541/000091854126000120/nnbr-20260930.htm |
| Gates Industrial Corp plc | NYSE:GTES | unknown (-) | quick-disconnects | keep | Hose and coupling portfolios plus data center pumps for CDUs; hoses for liquid cooling | https://www.sec.gov/Archives/edgar/data/1718512/000162828026007719/gtes-20251231.htm |
| Modine Manufacturing | NYSE:MOD | unknown (-) | fin-tube-coils | keep | Round-tube plate-fin heat exchanger coils sold to HVAC&R and data center cooling markets; also dry coolers | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| Ampco-Pittsburgh (Aerofin, Air & Liquid segment) | NYSE:AP | unknown (-) | fin-tube-coils | keep | Custom-engineered finned tube heat exchange coils for OEMs, commercial, nuclear and industrial markets | https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm |
| Vishay Intertechnology | NYSE:VSH | unknown (-) | power-semis-sic-igbt | keep | IGBT and MOSFET power modules (via Diodes/MaxPower), SiC and silicon MOSFETs | https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm |
| Worthington Steel | NYSE:WS | unknown (-) | lamination-stamping-bonding-tooling | keep | Precision electrical steel laminations (stamping) for EV, industrial motor, generator and transformer; 52% of Sitem Grou | https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm |
| Constellium SE | NYSE:CSTM | unknown (-) | mpe-billet-3003 | keep | Extrusion billet produced in own casthouses, mostly consumed internally | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| voestalpine High Performance Metals (Bohler/Uddeholm) | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | h13-die-steel | keep | Superior H13 ESR and Uddeholm QRO 90 Supreme hot-work steels | https://www.voestalpine.com/highperformancemetals/usa/en-us/products/voestalpine-superior-h13-esr/ |
| Chemours Co | NYSE:CC | unknown (-) | immersion | keep | Two-phase fluorinated immersion/direct-to-chip fluids (Faizeon brand), Opteon-family chemistry | https://www.sec.gov/Archives/edgar/data/1627223/000162722326000032/cc-ex99_1.htm |
| Shell plc (Shell Lubricants) | NYSE:SHEL; also listed on LSE (symbol there not recorded) | unknown (-) | immersion | keep | GTL-based single-phase immersion cooling fluids; Intel-certified 2025 | https://www.sec.gov/Archives/edgar/data/1306965/000162828026017024/shel-20251231.htm |
| Modine Manufacturing | NYSE:MOD | unknown (-) | immersion | keep | Immersion cooling systems/tanks (TMGcore IP) | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| Modine Manufacturing | NYSE:MOD | unknown (-) | rdhx | keep | Data center rear door heat exchangers and CDUs within its Climate Solutions / Data Center Solutions business; the SEC fu | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| Super Micro Computer | Nasdaq:SMCI | unknown (-) | rdhx | keep | Own-brand RDHx (10-120 kW) sold with its racks; likely sourced from contract coil makers, so it is a brand/integrator mo | https://www.sec.gov/Archives/edgar/data/1375365/000137536526000022/smci-20260630.htm |
| Emerson Electric (Copeland/Final Control) | NYSE:EMR | unknown (-) | valves-controls | keep | Control valves, solenoid valves (Discrete Automation); Final Control segment valves | https://www.sec.gov/Archives/edgar/data/32604/000003260425000087/emr-20250930.htm |
| Mueller Industries | NYSE:MLI | unknown (-) | valves-controls | keep | Refrigeration valves and fittings, coaxial heat exchangers (HVAC/R) | https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm |
| Rockwell Automation | NYSE:ROK | unknown (-) | vfd | keep | Low-voltage (PowerFlex) and medium-voltage variable frequency drives | https://www.sec.gov/Archives/edgar/data/1024478/000102447826000048/rok-20260930.htm |
| Hanbell Precise Machinery | TWSE:8478 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chiller-compressors | keep_flagged | Screw compressors (RE-MI VFD) and RTM VFD oil-free magnetic-bearing centrifugal compressors for chillers; plants in Shan | https://ejarn.com/detail.php?id=81395 |
| Trane Technologies | NYSE:TT | unknown (-) | chiller-compressors | keep_flagged | In-house centrifugal and screw compressors for own chillers; HSWE magnetic-bearing chiller launched in Asia Pacific |  |
| Carrier Global | NYSE:CARR | unknown (-) | chiller-compressors | keep_flagged | In-house compressors for chillers; expanding Texas chiller capacity |  |
| Modine Manufacturing | NYSE:MOD | unknown (-) | microchannel-coils | keep_flagged | Heat exchanger coils (incl. aluminium microchannel) and coating for data center; chillers | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| Sanhua Intelligent Controls | SZSE:002050 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | microchannel-coils | keep_flagged | MCHE condensers and evaporators, BPHE, EXVs for data center | https://refindustry.com/news/new-items/sanhua-expands-product-range-for-data-center-cooling-applications/ |
| Zhejiang Yinlun Machinery | SZSE:002126 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | microchannel-coils | keep_flagged | Thermal management incl. aluminium heat exchangers; liquid cooling for compute centres (microchannel specifically not co |  |
| LU-VE S.p.A. | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | microchannel-coils | keep_flagged | Dry and adiabatic coolers, air coolers; Jacksonville TX plant | https://lu-ve.com/news/luve-global-data-center-cooling-technology-made-in-usa/ |
| AAON | Nasdaq:AAON | unknown (-) | microchannel-coils | keep_flagged | Heating and cooling coils (AAON Coil Products); microchannel not confirmed; mostly captive | https://www.sec.gov/Archives/edgar/data/824142/000082414226000088/aaon-20260930.htm |
| Hydro (Norsk Hydro) precision tubes | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown (-) | microchannel-coils | keep_flagged | Aluminium precision tubes incl. micro-channel tubes (input) | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| Elval Halcor (Viohalco) | Athens:ELHA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | microchannel-coils | keep_flagged | Aluminium rolled/brazing and copper products positioned for data centres | https://www.elvalhalcor.com/en/ir-newsletter-7/aluminium-and-copper-solutions-positions-elvalhalcor-in-growing-data-centres-market |
| SECO/WARWICK | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | microchannel-coils | keep_flagged | Controlled-atmosphere brazing (CAB) furnaces for aluminium heat exchangers (expansion equipment) | https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165 |
| SECO/WARWICK S.A. | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cab-brazing-furnaces | keep_flagged | CAB brazing lines (continuous and batch), vacuum, aluminium process and melting furnaces | https://www.alcircle.com/news/press-release/new-seco-warwick-cab-line-supports-production-for-data-centres-and-rail-transport-in-china-117165 |
| Solvay (Nocolok brand flux) | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown (-) | cab-brazing-furnaces | keep_flagged | Nocolok potassium fluoroaluminate fluxes (standard, Li, Zn, paste, Drystatic); listing and brand ownership post-2023 spl | https://www.solvay.com/en/product/nocolok-flux |
| Hydro (Norsk Hydro ASA) | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown (-) | multiport-tube | keep_flagged | Large aluminium extruder (Hydro Extrusions, incl. ex-Sapa); the map lists it as a MPE tube maker; Hydro's data-centre pa | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) | SZSE:002540 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | multiport-tube | keep_flagged | [note kept private] |  |
| Gränges AB | listing not verified (research names Nasdaq Stockholm); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | brazing-sheet-fin | keep_flagged | Aluminium strip for brazed heat exchangers (brazing sheet, fin stock), 800 kt total rolling capacity | https://prod.granges.com/contentassets/0fc3ddcf7f9d4dbe8870cb0917625b8b/granges_hex-catalogue_2025.pdf |
| Constellium SE | NYSE:CSTM | unknown (-) | brazing-sheet-fin | keep_flagged | Heat exchanger materials among automotive rolled products | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| UACJ Corp | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | brazing-sheet-fin | keep_flagged | Brazing sheet for heat exchangers (not verified this run) | https://patentsgazette.uspto.gov/week43/OG/html/1539-4/US12454741-20251028.html |
| Kobe Steel | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | brazing-sheet-fin | keep_flagged | Aluminium brazing sheet (not verified this run) | https://newswitch.jp/p/50700 |
| Garrett Motion Inc. | Nasdaq:GTX | unknown (-) | mag-bearing-motors | keep_flagged | High-speed electric motors, inverters and an oil-free air-foil-bearing E-Cooling centrifugal compressor for HVAC and dat | https://www.sec.gov/Archives/edgar/data/1735707/000173570726000034/gtx-20260930.htm |
| SKF (AB SKF) | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mag-bearing-motors | keep_flagged | Active magnetic bearings plus high-speed PM motors (MBx series) for oil-free centrifugal chillers; SKF's S2M magnetic be | https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/ |
| Magnetic Valley Technology (磁谷科技) | Shanghai STAR Market:688448 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mag-bearing-motors | keep_flagged | Magnetic-levitation air and refrigerant compressors with in-house magnetic bearings, high-speed motors and drives; chill |  |
| Solvay (Nocolok brand) | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown (-) | nocolok-flux-fluoroaluminate | keep_flagged | Nocolok potassium fluoroaluminate flux and variants (Li, Cs, Zn, Drystatic, CB), CAS 60304-36-1 | https://www.solvay.com/en/product/nocolok-flux |
| Honeywell Advanced Materials (metal brazing flux) | Nasdaq:HON | unknown (-) | nocolok-flux-fluoroaluminate | keep_flagged | Potassium tetrafluoroaluminate powder flux (product 01732) for aluminium brazing | https://advancedmaterials.honeywell.com/us/en/products/metal-brazing-flux/powder-flux/potassium-tetrafluoroaluminate-01732 |
| Danieli & C. Officine Meccaniche S.p.A. (Danieli Breda) | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-extrusion-presses-dies | keep_flagged | Horizontal aluminium extrusion presses (front-loading, direct, 28-60 MN seen in orders) and complete extrusion plants. B | https://danieli.com/en/products/products-processes-and-technologies/extrusion-presses-non-ferrous-extrusion-plants_26_46.htm |
| UACJ Corporation (tube maker, die know-how holder) | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | mpe-extrusion-presses-dies | keep_flagged | Not a press maker; holds US 12,454,741 B2 (granted 2025-10-28) on aluminium alloy extruded multi-hole tube for heat exch | https://patentsgazette.uspto.gov/week43/OG/html/1539-4/US12454741-20251028.html |
| MP Materials Corp. | NYSE:MP | unknown (-) | ndfeb-magnets | keep_flagged | NdFeB permanent magnets at Independence Facility (Fort Worth), began December 2025; NdPr oxide/metal from Mountain Pass | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Neo Performance Materials | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ndfeb-magnets | keep_flagged | Sintered NdFeB magnets at Narva, Estonia | https://www.miningweekly.com/article/neo-secures-126m-grant-from-eu-innovation-fund-ahead-of-permanent-magnet-scale-up-2026-10-20 |
| Energy Fuels Inc. | NYSE American:UUUU | unknown (-) | ndfeb-magnets | keep_flagged | Rare earth oxides; 10-Q search hit shows 'Pending Acquisition of Vacuumschmelze GmbH & Co.' (passage not quotable) | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| JL Mag Rare-Earth | listing not verified (research names SZSE / HKEX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | ndfeb-magnets | keep_flagged | [note kept private] |  |
| Ningbo Yunsheng | listing not verified (research names SSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | ndfeb-magnets | keep_flagged | [note kept private] |  |
| Zhong Ke San Huan | listing not verified (research names SZSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | ndfeb-magnets | keep_flagged | [note kept private] |  |
| Evolution Metals & Technologies Corp. | Nasdaq:EMAT | unknown (-) | ndfeb-magnets | keep_flagged | Plans sintered and bonded magnet manufacture; binding POs for ULVAC Korea sintered NdFeB systems reported (snippet). Not | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Nippon Kinzoku Co., Ltd. (with subsidiary Nikkin Electromagnetic) | TSE:5491 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | thin-gauge-electrical-steel | keep_flagged | Ultra-thin electrical steel strip: ST series NO (0.05/0.08/0.10/0.15 mm) and GT series grain-oriented, sold as 'Fine Eco | https://www.steelorbis.com/steel-news/latest-news/nippon-kinzoku-expands-global-sales-of-ultra-thin-electrical-steel-strips-1463965.htm |
| Qingdao Yunlu Advanced Materials Technology Co. | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | thin-gauge-electrical-steel | keep_flagged | [note kept private] | https://static.cninfo.com.cn/finalpage/2025-01-28/1222448110.PDF |
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | thin-gauge-electrical-steel | not_checked | GOES and NOES electrical steel (Butler Works, Zanesville; the 10-Q glossary defines GOES and NOES). Mostly transformer s | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| ArcelorMittal | NYSE:MT; also listed on Euronext (symbol there not recorded) | unknown (-) | thin-gauge-electrical-steel | not_checked | iCARe NOES for e-motors; planned Calvert AL NOES up to 150 kt/yr | https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm |
| POSCO Holdings | NYSE:PKX; also listed on KRX (symbol there not recorded) | unknown (-) | thin-gauge-electrical-steel | not_checked | Electrical steel (JV POSCO-Poggenamp Electrical Steel Pvt in India per 20-F) | https://www.sec.gov/Archives/edgar/data/889132/000119312526188766/d26797d20f.htm |
| Baosteel (Baoshan Iron & Steel) | Shanghai:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | thin-gauge-electrical-steel | keep_flagged | 0.10 mm and 0.15 mm high-grade NO steel (B10AHV900M, B15AHV950M launched May 2025) | https://english.shanghai.gov.cn/en-IndustrialInnovation-Scitechcenter/20250922/dd4c54c4b3b04e8ab5ba41b272badb87.html |
| Worthington Steel | NYSE:WS | unknown (-) | thin-gauge-electrical-steel | not_checked | Electrical steel laminations (stamping) downstream of the steel; recorded Electrical Steel long-lived asset impairment ( | https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm |
| Hydro (Norsk Hydro) precision tubes | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown (-) | mpe-precision-dies | keep_flagged | Makes micro channel tubes; in-house die capability is likely but not confirmed in the sources read. | https://hydro.com/us/global/aluminum/products/precision-tubes/micro-channel-tubes |
| voestalpine High Performance Metals (Bohler/Uddeholm) | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-precision-dies | keep_flagged | Hot-work die steel incl. Uddeholm QRO 90 Supreme (H13, ESR) used for extrusion dies; supplier of die steel, not of dies. | https://www.voestalpine.com/highperformancemetals/en/applications/hot-extrusion/ |
| Live Ventures (Precision Marshall) | Nasdaq:LIVE | unknown (-) | mpe-precision-dies | not_checked | Distributes pre-finished decarb-free tool and die steel; a distributor, not a die maker. | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045742 |
| Lynas Rare Earths | ASX:LYC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Separated Dy and Tb oxide (and Sm oxide) at Kuantan/Malaysia; only scaled non-China separator per trade press | https://fastmarkets.com/insights/lynas-to-produce-dysprosium-terbium-oxide-in-malaysia |
| Energy Fuels Inc. | NYSE American:UUUU | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | On-spec Dy oxide and Tb oxide at pilot scale at White Mesa Mill, Utah; commercial NdPr; heavy circuit under construction | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| USA Rare Earth, Inc. (incl. Serra Verde, Brazil) | Nasdaq:USAR | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Serra Verde ionic-clay MREC containing Nd, Pr, Dy, Tb (called the only scaled non-Asian producer of all four); Wheat Rid | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| SECO/WARWICK S.A. (Retech) | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | magnet-furnaces-strip-caster | keep_flagged | Vacuum furnaces and Retech melting systems; NdFeB-specific supply not confirmed | https://rareearthexchanges.com/?p=178593 |
| Hosokawa Micron Corporation (Hosokawa Alpine jet mills) | TSE:6277 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | magnet-furnaces-strip-caster | keep_flagged | Jet mills and powder processing; NdFeB use unconfirmed | https://rareearthexchanges.com/?p=187294 |
| Energy Fuels Inc. (Korean Metals Plant via acquired Australian Strategic Materials) | NYSE American:UUUU | unknown (-) | ndpr-metal-alloy | not_checked | NdPr, Dy and Tb metals and NdFeB alloy at KMP, South Korea. ASM was acquired Aug 28, 2026. Planned American Metals Plant | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| ReAlloys Inc. | Nasdaq:ALOY | unknown (-) | ndpr-metal-alloy | keep_flagged | Rare earth metals, alloys and magnet materials at Euclid, Ohio for the Defense Logistics Agency; funded NdPr metallisati | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| Neo Performance Materials | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ndpr-metal-alloy | keep_flagged | Separated rare earths and magnets, and per search snippet and my knowledge some metal and alloy in China (Zibo/Jiangyin) |  |
| Chinese metal and alloy makers (China Northern Rare Earth SSE:600111, Shenghe SSE:600392, China Rare Earth Resources SZSE:000831, Xiamen Tungsten SSE:600549, Ganzhou/Baotou smelters; magnet makers JL Mag, Zhong Ke San Huan, Ningbo Yunsheng with in-house alloy) | public | unknown (-) | ndpr-metal-alloy | not_checked | NdPr metal and strip-cast alloy, the large majority of world supply. Which listed company makes how much was not verifie | https://www.spglobal.com/energy/en/news-research/blog/metals/033126-rare-earths-unpacked-5-things-to-know-about-global-supply-chain-shakeup |
| MP Materials Corp. (Independence, Fort Worth TX) | NYSE:MP | unknown (-) | ree-metallization-reduction | keep_flagged | Rare earth metal, alloy and magnets; Dy/Tb metal capacity not confirmed (NdPr metal confirmed in general terms) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| REalloys Inc. (PMTCM Euclid, Ohio; SRC arrangement) | Nasdaq:ALOY | unknown (-) | ree-metallization-reduction | keep_flagged | Rare earth metals, alloys and magnet materials at Euclid, OH (for DLA); Dy/Tb metallization planned 1H 2028 | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| LS Eco Energy (Vietnam metal plant) | KOSDAQ:229640 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-metallization-reduction | keep_flagged | Rare earth metal plant under construction in Vietnam; Dy/Tb not confirmed | https://www.spglobal.com/energy/en/news-research/latest-news/metals/012726-rare-earth-supply-bottlenecks-set-to-persist-in-2026.html |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-metallization-reduction | keep_flagged | Chinese rare earth metals and alloys incl. Dy/Tb (from own knowledge, not verified this pass) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas Rare Earths | ASX:LYC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Only clear commercial ex-China separator of Dy and Tb oxide (Malaysia, Kuantan) | https://fastmarkets.com/insights/lynas-to-produce-dysprosium-terbium-oxide-in-malaysia |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Silmet SX separation of REE incl. heavy; expanding per trade press | https://www.aol.com/articles/west-scrambles-fill-heavy-rare-081659104.html |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Largest Chinese SX separator; P507 process pioneer | https://rareearthexchanges.com/?p=192589 |
| Shenghe Resources Holding | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Rare earth separation (Chinese separator, also holds Peak/Serra Verde-linked interests per knowledge) | https://rareearthexchanges.com/?p=187829 |
| China Rare Earth Resources and Technology | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Ganzhou/Jiangxi ionic-clay heavy REE separation (knowledge, hypothesis) | https://rareearthexchanges.com/?p=187829 |
| Xiamen Tungsten (rare earth division, Jinlong Rare Earth) | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Rare earth separation incl. heavy (knowledge, hypothesis) | https://rareearthexchanges.com/?p=187829 |
| Daido Steel | Tokyo:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | h13-esr-die-steel | keep_flagged | SKD61 / DHA-WORLD hot-work die steel, ESR and vacuum-melted | https://markwideresearch.com/special-steel-for-mold-market |
| AirJoule Technologies | Nasdaq:AIRJ | unknown (-) | cdu | not_checked | CDUs and dry coolers | https://www.sec.gov/Archives/edgar/data/1855474/000185547426000006/airj-20260930.htm |
| Innventure (Accelsius) | Nasdaq:INV | unknown (-) | cdu | not_checked | Two-phase CDUs | https://www.sec.gov/Archives/edgar/data/2001557/000200155726000194/ocpspringdaleprfinal.htm |
| Flex (JetCool) | Nasdaq:FLEX | unknown (-) | cdu | not_checked | Rack-level CDU | https://www.storagereview.com/news/flex-launches-scalable-rack-level-cdu |
| Mitsubishi Electric (incl. Climaveneta / Mitsubishi Electric Hydronics & IT Cooling Systems) | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Air- and water-cooled chillers, data center chillers via Climaveneta/RC Group in Italy | https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm |
| Mitsubishi Heavy Industries (Thermal Systems) | TSE:7011 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Centrifugal turbo chillers and heat pumps (ETI series), absorption chillers | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Vertiv Holdings | NYSE:VRT | unknown (-) | chillers | keep_flagged | Liebert AFC air-cooled free-cooling chillers, Liebert AFC/XD chillers, plus thermal management; Vertiv is the map's list | https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm |
| AAON (BASX) | Nasdaq:AAON | unknown (-) | chillers | not_checked | Coupled economizing chillers and free-cooling chillers for data centers (BASX); also packaged rooftop units | https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm |
| Tecogen | NYSE American:TGEN | unknown (-) | chillers | keep_flagged | Small natural-gas-engine-driven chillers; not a data center chiller supplier today | https://www.sec.gov/Archives/edgar/data/1537435/000153743526000097/tgen-20260930.htm |
| Envicool Technology | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Precision air conditioning, liquid cooling and chillers for data centers (China) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Shenling Environment Systems | SZSE:301018 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Chillers and precision cooling for data centers (China) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Midea Group (Midea Building Technologies, Clivet) | SZSE:000333 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Midea Group Co., Ltd./ADR (CIK 2039784); not verified as this company)) | unknown (-) | chillers | keep_flagged | Centrifugal and screw chillers; owns Clivet (Italy) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Gree Electric Appliances | SZSE:000651 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Magnetic-bearing centrifugal and screw chillers | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Haier Smart Home (Haier commercial HVAC) | SSE:600690 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Magnetic-bearing and screw chillers | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Samsung Electronics (FläktGroup) | KRX:005930 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Chillers and data center cooling through FläktGroup (acquired 2025) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| LG Electronics | KRX:066570 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Magnetic-bearing centrifugal and screw chillers; data center cooling push | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Ebara Corporation (Ebara Refrigeration Equipment & Systems) | TSE:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | not_checked | Turbo and absorption chillers | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Hitachi (Johnson Controls-Hitachi Air Conditioning; Hitachi Global Air Solutions) | TSE:6501 (no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US equity line) | unknown (-) | chillers | not_checked | Chillers via JV with Johnson Controls | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Thermax | NSE:THERMAX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | not_checked | Absorption and some vapor-compression chillers (India) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Blue Star | NSE:BLUESTARCO (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Blue Star Foods Corp. (CIK 1730773); not verified as this company)) | unknown (-) | chillers | keep_flagged | Screw and centrifugal chillers, data center cooling (India) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| Voltas | NSE:VOLTAS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | chillers | keep_flagged | Screw and centrifugal chillers (India) | https://www.marketsandmarkets.com/ResearchInsight/data-center-chillers-companies.asp |
| LU-VE S.p.A. | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | dry-coolers | not_checked | Dry coolers, adiabatic coolers, air-cooled heat exchangers; Texas plant expanding | https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/ |
| Modine Manufacturing (now Modexus Solutions per Nov-2026 8-K) | NYSE:MOD | unknown (-) | dry-coolers | not_checked | Dry coolers within Data Centers segment | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| AAON, Inc. (BASX) | Nasdaq:AAON | unknown (-) | dry-coolers | keep_flagged | Air-cooled heat rejection with adiabatic assist for data centers | https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm |
| AirJoule Technologies Corp. (BitSink) | Nasdaq:AIRJ | unknown (-) | dry-coolers | not_checked | Closed-loop dry coolers via acquired BitSink | https://www.sec.gov/Archives/edgar/data/1855474/000185547426000006/airj-20260930.htm |
| Capstone Energy Plus (Tecogen group) | Nasdaq:CEPL | unknown (-) | dry-coolers | not_checked | Packages dry coolers into microturbine/absorption chiller data center solutions (likely integrates, not makes) | https://www.sec.gov/Archives/edgar/data/1009759/000110465926063188/cgeh-20260518xex99d1.htm |
| Alfa Laval AB | Nasdaq Stockholm:ALFA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | dry-coolers | keep_flagged | Dry coolers (known to map, not verified this pass) | https://www.alfalaval.com |
| Envicool (Shenzhen Envicool, SZSE:002837) | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | dry-coolers | keep_flagged | Data center and liquid cooling incl. outdoor dry coolers (per map record; not verified) | https://www.envicool.com |
| Amphenol Corporation | NYSE:APH | unknown (-) | quick-disconnects | not_checked | UQD/UQDB, BMQC, MQD, SHQD liquid cooling connectors (Amphenol Industrial) | https://www.mouser.in/new/amphenol/amphenol-uqd-uqdb-connectors/ |
| Parker-Hannifin | NYSE:PH | unknown (-) | quick-disconnects | not_checked | Quick couplings, hoses and fittings for liquid cooling (from knowledge) | https://www.parker.com |
| Eaton Corporation plc | NYSE:ETN | unknown (-) | quick-disconnects | not_checked | Couplings and hoses (Aeroquip); also acquired Boyd thermal (liquid cooling) in Mar 2026 per a search snippet | https://www.eaton.com |
| Nitto Kohki Co., Ltd. | TSE:6151 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | quick-disconnects | keep_flagged | Cupla quick couplings (named on the map; liquid cooling use unverified) | https://www.nittokohki.com |
| Shenzhen Envicool Technology | listing not verified (research names SZSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | quick-disconnects | keep_flagged | Intelligent Connection quick disconnects (named on the map); CDUs | https://www.envicool.com |
| Fositek | listing not verified (research names TWSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | quick-disconnects | keep_flagged | Quick disconnects for liquid cooling (my knowledge, unverified, ticker not confirmed) | https://www.fositek.com |
| TAT Technologies Ltd | Nasdaq:TATT; also listed on TASE (symbol there not recorded) | unknown (-) | cold-plates | not_checked | Design and manufacture of heat exchangers and cold plates (TAT Israel OEM activity); mainly aerospace, not confirmed for | https://www.sec.gov/Archives/edgar/data/808439/000117891326001363/zk2634525.htm |
| Flex Ltd (JetCool) | Nasdaq:FLEX | unknown (-) | cold-plates | not_checked | JetCool microconvective fully-sealed cold plates, direct liquid-to-chip products and CDUs | https://www.sec.gov/Archives/edgar/data/866374/000086637425000027/flex-20250331.htm |
| Innventure (Accelsius) | Nasdaq:INV | unknown (-) | cold-plates | keep_flagged | Accelsius two-phase direct-to-chip cooling (two-phase cold plates) | https://www.sec.gov/Archives/edgar/data/2001557/000200155726000060/innv-20251231.htm |
| Super Micro Computer | Nasdaq:SMCI | unknown (-) | cold-plates | keep_flagged | Rack-scale direct-to-chip cold plate solutions (integrator; in-house vs bought plates unverified) | https://www.sec.gov/Archives/edgar/data/1375365/000137536526000022/smci-20260630.htm |
| Asia Vital Components (AVC) | TWSE:3017 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | keep_flagged | Cold plates, thermal modules, manifolds for Nvidia GB200/GB300 racks; estimated 40-50% share (hypothesis) | https://cryptobriefing.com/asia-vital-components-double-sided-cold-plates/ |
| Auras Technology | TPEx:3324 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | keep_flagged | Cooling modules, cold plates and manifold modules for Nvidia (ticker from own knowledge) | https://www.trendforce.com/news/2025/03/10/news-nvidia-to-unveil-gb300-at-gtc-with-shipment-reportedly-to-begin-in-may-driving-cooling-demands/ |
| Delta Electronics | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | not_checked | Cold plates, CDUs, liquid cooling (map record; unverified here) | https://www.trendforce.com/news/2025/03/10/news-nvidia-to-unveil-gb300-at-gtc-with-shipment-reportedly-to-begin-in-may-driving-cooling-demands/ |
| Cooler Master | TWSE:2461 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | keep_flagged | Cold plates / liquid cooling modules (map record; ticker from own knowledge) | https://www.trendforce.com/news/2025/03/10/news-nvidia-to-unveil-gb300-at-gtc-with-shipment-reportedly-to-begin-in-may-driving-cooling-demands/ |
| Jentech Precision Industrial | TWSE:3653 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | keep_flagged | Precision metal parts; map lists as cold plate maker (own knowledge: GPU heat spreaders, cold plate parts) | https://www.trendforce.com/news/2025/03/10/news-nvidia-to-unveil-gb300-at-gtc-with-shipment-reportedly-to-begin-in-may-driving-cooling-demands/ |
| Shenzhen Envicool Technology | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-plates | keep_flagged | Liquid cooling incl. cold plates and CDUs (map record; own knowledge) | https://www.trendforce.com/news/2025/03/10/news-nvidia-to-unveil-gb300-at-gtc-with-shipment-reportedly-to-begin-in-may-driving-cooling-demands/ |
| Modine Manufacturing | NYSE:MOD | unknown (-) | crah-fanwalls | not_checked | CRAH/CRAC, precision air handling units, fan walls (incl. Airedale brand), chillers, RDHx, CDUs | https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm |
| AAON, Inc. (incl. BASX) | Nasdaq:AAON | unknown (-) | crah-fanwalls | not_checked | CRAH units, fan coil walls, direct evaporative coolers, overhead fan coil units, packaged air handlers, in-row cooling | https://www.sec.gov/Archives/edgar/data/824142/ |
| Vertiv Holdings | NYSE:VRT | unknown (-) | crah-fanwalls | keep_flagged | Liebert CRAC/CRAH, fan walls, air handlers; founder of the CRAC category | https://www.vertiv.com/en-asia/about/news-and-events/news-releases/2026/vertiv-announces-expansion-of-manufacturing-capacity-spanning-infrastructure-solutions-power-and-rack-systems-to-meet-rising-demand/ |
| Trane Technologies | NYSE:TT | unknown (-) | crah-fanwalls | not_checked | CRAH and air handlers (data center CRAH launch Aug 2025 per trade tags) | https://www.datacenterdynamics.com/en/tags/crah/ |
| Johnson Controls (York) | NYSE:JCI | unknown (-) | crah-fanwalls | not_checked | Air handlers and data center cooling | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Carrier Global | NYSE:CARR | unknown (-) | crah-fanwalls | not_checked | Air handlers, data center cooling | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Munters Group | Nasdaq Stockholm:MTRS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | crah-fanwalls | keep_flagged | Data-center air handling, SyCool evaporative units, fan-wall cooling | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Schneider Electric (Uniflair) | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | crah-fanwalls | keep_flagged | CRAH/CRAC, chilled water air handlers | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Daikin Industries | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown (-) | crah-fanwalls | not_checked | Applied air handlers, CRAH (Daikin Applied) | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | crah-fanwalls | not_checked | Data-center air conditioning (knowledge) | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Shenzhen Envicool Technology | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | crah-fanwalls | keep_flagged | Precision air conditioning/CRAC for data centers, liquid cooling | https://faxiangongchang.com/en/reports/ai-data-center-manufacturing-ledger-2026 |
| Systemair | Nasdaq Stockholm:SYSR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | crah-fanwalls | keep_flagged | Air handling units, fans for data centers (knowledge) | https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa |
| Alfa Laval | Nasdaq Stockholm:ALFA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | bphe | keep_flagged | Copper- and nickel-brazed plate heat exchangers; CB450 up to 2.5 MW for CDUs; custom exchanger in Boyd CDU | https://www.alfalaval.com/media/news/2026/alfa-laval-introduces-cb450-its-largest-copper-brazed-plate-heat-exchanger/ |
| Sanhua Intelligent Controls | 002050 (listings unpaired: SZSE / HKEX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | bphe | not_checked | Named on the map as BPHE maker; not verified this pass | https://www.sec.gov/Archives/edgar/data/29905/000002990526000009/dov-20251231.htm |
| Hisaka Works | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | bphe | not_checked | Plate heat exchangers (map-listed; unverified, ticker not confirmed) | https://www.alfalaval.com/ |
| Madison Air Solutions Corp | NYSE:MAIR | unknown (-) | ec-fans | keep_flagged | HVAC/air-quality maker; becoming owner of ebm-papst fan business (pending/announced); also its own air handling and fans |  |
| Delta Electronics | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ec-fans | keep_flagged | DC/EC axial and blower cooling fans; large fan business (Delta Electronics Fan Solutions) | https://www.sec.gov/Archives/edgar/data/2098430/000162828026070541/spa_annexcombinedselecte.htm |
| Nidec Corporation | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ec-fans | keep_flagged | Fans and motors incl. EC fans (Nidec Servo/Nidec Motor Europe) | https://www.sec.gov/Archives/edgar/data/2098430/000162828026070541/spa_annexcombinedselecte.htm |
| Sanyo Denki | TSE:6516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ec-fans | keep_flagged | San Ace DC cooling fans, including server/data center and large-size fans | https://www.sec.gov/Archives/edgar/data/2098430/000162828026070541/spa_annexcombinedselecte.htm |
| Regal Rexnord | NYSE:RRX | unknown (-) | ec-fans | keep_flagged | EC motors and fans (Genteq, Regal HVAC motors) | https://www.sec.gov/Archives/edgar/data/2098430/000162828026070541/spa_annexcombinedselecte.htm |
| AAON, Inc. (AAON Coil Products) | Nasdaq:AAON | unknown (-) | fin-tube-coils | not_checked | Heating and cooling coils, mostly captive for AAON and BASX units, plus semi-custom coil products | https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm |
| LU-VE S.p.A. | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | fin-tube-coils | keep_flagged | Finned-pack heat exchangers and OEM cooling coils, dry/adiabatic coolers for data centers | https://go.luvegroup.com/data-center-cooling |
| Lennox International (Heatcraft Worldwide Refrigeration) | NYSE:LII | unknown (-) | fin-tube-coils | keep_flagged | Coils for HVAC and refrigeration (captive and sold) | https://www.sec.gov/Archives/edgar/data/1069202/000106920226000096/lii-20260930.htm |
| Xylem Inc. (Bell and Gossett, Lowara) | NYSE:XYL | unknown (-) | pumps | not_checked | Bell and Gossett inline and end-suction circulators and Lowara pumps used in HVAC, chilled water and CDU loops | https://www.marketsandmarkets.com/Market-Reports/data-center-cdu-pumps-market-154749129.html |
| KSB SE and Co. KGaA | Frankfurt:KSB / Frankfurt:KSB3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | keep_flagged | Etabloc, Calio, Etaline circulators and chilled-water pumps | https://www.ksb.com |
| Ebara Corporation | TSE:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | keep_flagged | Building-services and chilled-water centrifugal pumps (Ebara Pumps Europe/Italy, Terry), also cited as CDU pump maker in | https://www.ebara.com |
| Flowserve Corporation | NYSE:FLS | unknown (-) | pumps | keep_flagged | Engineered centrifugal pumps for large cooling-water and process loops | https://www.flowserve.com |
| The Gorman-Rupp Company | NYSE:GRC | unknown (-) | pumps | keep_flagged | [note kept private] | https://www.sec.gov/Archives/edgar/data/42682/000119312526439904/grc-20261028.htm |
| Sulzer Ltd | SIX:SUN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | keep_flagged | Large engineered centrifugal pumps for facility cooling water | https://www.sulzer.com |
| Ingersoll Rand (Nash and others) | NYSE:IR | unknown (-) | pumps | not_checked | Industrial pumps; not core to CDU circulators | https://www.irco.com |
| Zhejiang Shimge Pump Industry | SZSE:002534 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | keep_flagged | Small water pumps incl. circulators; liquid cooling exposure unknown | https://www.shimge.com |
| Feilong Auto Components | SZSE:002536 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | keep_flagged | Automotive electric and mechanical water pumps, reported entering data center liquid cooling pumps | https://www.datamintelligence.com/blogs/cdu-supply-chain-automotive-thermal-suppliers-data-center-liquid-cooling |
| Nidec Corporation | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | pumps | not_checked | Pumps and motors for CDUs (map lists Nidec as CDU maker) | https://www.nidec.com |
| Chemours | NYSE:CC | unknown (-) | refrigerants | not_checked | Opteon refrigerants including R-1234yf and HFO blends; stationary refrigerants for chillers and data centers; two-phase  | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Solstice Advanced Materials (ex-Honeywell) | Nasdaq:SOLS | unknown (-) | refrigerants | not_checked | Low-GWP refrigerants (Solstice line, R-1234ze(E), R-1234yf, blends) for HVAC/R, chillers and data centers | https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm |
| Dow Inc. | NYSE:DOW | unknown (-) | refrigerants | not_checked | Propylene glycol (world's largest producer of propylene oxide and propylene glycol), basis for coolant loops | https://www.sec.gov/Archives/edgar/data/1751788/000175178826000018/dow-20251231.htm |
| Arkema | Euronext Paris:AKE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | keep_flagged | Forane low-GWP refrigerants incl. R1234ze, R513A-type blends (my knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Daikin Industries | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown (-) | refrigerants | not_checked | Fluorochemicals and low-GWP refrigerants (R32, HFO blends), also a chiller maker (my knowledge) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Orbia (Koura) | BMV:ORBIA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | keep_flagged | Zephex fluorinated refrigerants and HF (my knowledge) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| SRF Ltd | NSE:SRF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | keep_flagged | Fluorochemicals, refrigerants incl. HFOs (my knowledge) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Gujarat Fluorochemicals | NSE:FLUOROCHEM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | keep_flagged | Refrigerant gases (my knowledge) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| LyondellBasell | NYSE:LYB | unknown (-) | refrigerants | not_checked | Propylene oxide and glycol (my knowledge) | https://www.sec.gov/Archives/edgar/data/1751788/000175178826000018/dow-20251231.htm |
| Mueller Industries | NYSE:MLI | unknown (-) | copper-tube | not_checked | Copper tube (Domestic Piping Systems, Great Lakes Copper in Canada, European operations, Bison Metals in Oklahoma) for H | https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm |
| Berkshire Hathaway (Cerro Flow Products, Wolverine-type Plumbing & Refrigeration group) | NYSE:BRK-B / NYSE:BRK-A | unknown (-) | copper-tube | not_checked | Copper tubing and fittings in Plumbing & Refrigeration group (Cerro) | https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm |
| Zhejiang Hailiang Co. (Hailiang Group) | SZSE:002203 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | copper-tube | keep_flagged | Copper tube, including air-conditioning tube | https://www.futuremarketinsights.com/reports/copper-data-centers-market |
| Kobe Steel (Kobelco and Materials Copper Tube) | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | copper-tube | not_checked | Copper tube for air-conditioning (own knowledge) | https://www.futuremarketinsights.com/reports/copper-data-centers-market |
| Poongsan Corp | KRX:103140 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | copper-tube | keep_flagged | Copper tube and brass strip (own knowledge) | https://www.futuremarketinsights.com/reports/copper-data-centers-market |
| UACJ Corp | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | copper-tube | not_checked | Copper tube alongside aluminium (own knowledge, already in engine) | https://www.futuremarketinsights.com/reports/copper-data-centers-market |
| Infineon Technologies | XETRA:IFX (no current SEC reports (SEC reporting terminated 2010-08-06, 15F-12B 0000950123-10-073750); no verified US equity line) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and SiC modules (EconoPACK/EasyPACK/PrimePACK), gate drivers, XMC/PSoC microcontrollers | https://www.gminsights.com/industry-analysis/ev-power-module-market |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and SiC power modules (NX, LV100, J1 series); owns Vincotech | https://eetimes.itmedia.co.jp/ee/spv/2604/16/news070.html |
| Fuji Electric | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and SiC modules (M-series, 7th gen X series) for industrial drives | https://www.gminsights.com/industry-analysis/ev-power-module-market |
| STMicroelectronics | NYSE:STM; also listed on Euronext Paris (symbol there not recorded) | unknown (-) | power-semis-sic-igbt | not_checked | SiC MOSFETs and modules, STM32 microcontrollers, gate drivers | https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm |
| onsemi | Nasdaq:ON | unknown (-) | power-semis-sic-igbt | not_checked | SiC and IGBT power modules, SiC MOSFETs | https://www.sec.gov/Archives/edgar/data/ |
| Littelfuse (IXYS) | Nasdaq:LFUS | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and SiC modules and discretes (from IXYS acquisition) | https://www.sec.gov/Archives/edgar/data/889331/000162828026067807/lfus-20260926.htm |
| Alpha & Omega Semiconductor | Nasdaq:AOSL | unknown (-) | power-semis-sic-igbt | not_checked | IGBTs, integrated power modules for appliances and motors, 1200 V SiC (AlphaSiC) | https://www.sec.gov/Archives/edgar/data/1387467/000162828026059261/aosl-20260630.htm |
| Wolfspeed | NYSE:WOLF | unknown (-) | power-semis-sic-igbt | not_checked | SiC wafers, MOSFET dies and SiC power modules | https://www.businesswire.com/news/home/20260204660401/en/Wolfspeed-Reports-Financial-Results-for-the-Second-Quarter-of-Fiscal-2026 |
| ROHM | TSE:6963 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | SiC MOSFETs and SiC power modules; owns SiCrystal (wafers) | https://www.sec.gov/Archives/edgar/data/ |
| StarPower Semiconductor (斯达半导体) | SSE:603290 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and SiC modules for industrial drives, EV and renewables |  |
| Macmic Science & Technology (宏微科技) | SSE STAR:688711 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT and fast-recovery diode modules | https://www.sec.gov/Archives/edgar/data/ |
| Hangzhou Silan Microelectronics | SSE:600460 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | not_checked | IGBT modules and IPMs, gate drivers (own 8-inch fabs) | https://www.sec.gov/Archives/edgar/data/ |
| Sanken Electric | TSE:6707 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | power-semis-sic-igbt | keep_flagged | IGBT and intelligent power modules for motors (my knowledge) | https://www.sec.gov/Archives/edgar/data/ |
| Microchip Technology | Nasdaq:MCHP | unknown (-) | power-semis-sic-igbt | keep_flagged | SiC modules and dsPIC DSP controllers (my knowledge) | https://www.sec.gov/Archives/edgar/data/ |
| Starrag Group | SIX:STGN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | precision-machining-balancing | keep_flagged | 5-axis machining centres for blisks and impellers (already mapped in aero-engines chain) | https://www.starrag.com |
| DMG Mori Co. | TSE:6141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | precision-machining-balancing | keep_flagged | 5-axis machining centres for impellers | https://www.dmgmori.com |
| Makino Milling Machine | TSE:6135 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | precision-machining-balancing | keep_flagged | High-precision 5-axis machining centres (hypothesis from own knowledge) | https://www.makino.co.jp |
| Okuma Corp | TSE:6103 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | precision-machining-balancing | keep_flagged | 5-axis machining centres (own knowledge) | https://www.okuma.co.jp |
| Nittoku Co., Ltd. | TSE:6145 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rotor-balancing-winding-equipment | keep_flagged | Automatic coil and stator winding machines, mainly for EV and industrial motors | https://www.sphericalinsights.com/blogs/top-20-companies-in-the-global-coil-winding-machine-market-2026-2035-spherical-insights-analysis |
| Aumann AG | XETRA:AAG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rotor-balancing-winding-equipment | keep_flagged | Winding and automation lines for e-mobility motors, including hairpin and stator winding | https://markwideresearch.com/stator-winding-machine-market |
| Duerr AG (Schenck RoTec balancing machines) | XETRA:DUE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rotor-balancing-winding-equipment | keep_flagged | Schenck RoTec rotor balancing machines | https://www.schenck-rotec.com/int/product/manually-operated-balancing-machines/ |
| AB SKF (S2M magnetic bearing unit) | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rotor-sleeve-sensors | keep_flagged | Active magnetic bearing systems including sensors and touchdown bearings for compressors; SKF is the only maker the map  | https://www.energy.gov/femp/magnetic-bearing-chiller-compressors |
| Granges AB | Nasdaq Stockholm:GRNG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Brazing strip and fin stock for heat exchangers (core business); clad rolling mills in Sweden, China, US | https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/ |
| UACJ Corporation | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Clad brazing sheet and fin stock | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| Kobe Steel | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Brazing sheet / fin stock aluminium strip (Moka) | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| Norsk Hydro ASA | Oslo:NHY (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Rolled products including heat exchanger strip | https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm |
| Henan Mingtai Aluminum | SSE:601677 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Aluminium rolled products incl. fin/brazing stock | https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/ |
| Danieli & C. | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cladding-rolling-mills | keep_flagged | Rolling mills (equipment), mainly steel, some aluminium | https://www.sec.gov/Archives/edgar/data/1243429/000124342926000075/mt-20260630.htm |
| Andritz AG (Andritz Metals) | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-rolling-mills-thin-strip | keep_flagged | Cold rolling mills and annealing/coating lines for electrical steel | https://www.aist.org/andritz-selected-to-supply-new-u-s-electrical-steel-facility |
| Danieli & C. | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-rolling-mills-thin-strip | keep_flagged | Cold mills and strip processing lines | https://www.sec.gov/Archives/edgar/data/887153/000121390025044060/ea0241763-20f_grupo.htm |
| CITIC Heavy Industries | SSE:601608 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-rolling-mills-thin-strip | keep_flagged | Cold rolling mills (from own knowledge) | https://www.sec.gov |
| China First Heavy Industries | SSE:601106 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cold-rolling-mills-thin-strip | keep_flagged | Rolling mills (from own knowledge) | https://www.sec.gov |
| Mitsui High-tec | TSE:6966 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | lamination-stamping-bonding-tooling | keep_flagged | Precision progressive-die motor cores (rotor/stator laminations), EV traction cores; also makes the dies; plants in Japa | https://en.wikipedia.org/wiki/Mitsui_High-tec |
| Compass Diversified (Arnold Magnetic Technologies, Precision Strip and Foil) | NYSE:CODI | unknown (-) | lamination-stamping-bonding-tooling | not_checked | Ultra-thin rolled foil sold for motor laminations (strip supplier, not a stamper) | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Hydro (Norsk Hydro ASA) | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown (-) | mpe-billet-3003 | keep_flagged | Extrusion billet from own casthouses, incl. Sapa-heritage extrusion; also precision tubes | https://www.chalcoaluminum.com/knowledge/aluminum-microchannel-tube-2506-lwd |
| Alcoa Corp | NYSE:AA | unknown (-) | mpe-billet-3003 | keep_flagged | Value-add billet from smelter casthouses, sold to external customers | https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm |
| Century Aluminum | Nasdaq:CENX | unknown (-) | mpe-billet-3003 | keep_flagged | Billet cast at Sebree smelter, sold at premium | https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm |
| Kaiser Aluminum | Nasdaq:KALU | unknown (-) | mpe-billet-3003 | keep_flagged | Billet for aerospace and hard-alloy extrusion; not coil-grade low-impurity product | https://www.sec.gov/Archives/edgar/data/811596/000119312526059575/kalu-20251231.htm |
| Hindalco Industries | NSE:HINDALCO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Extrusion billet from Indian smelters and casthouses | https://www.chalcoaluminum.com/knowledge/aluminum-microchannel-tube-2506-lwd |
| Nanshan Aluminium | SSE:600219 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Aluminium billet and extrusions in China (hypothesis) |  |
| Yunnan Aluminium | SZSE:000807 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Billet from hydro-powered smelters (hypothesis) |  |
| China Hongqiao Group | HKEX:1378 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Aluminium billet and alloy (hypothesis) |  |
| Press Metal Aluminium | Bursa Malaysia:PMETAL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Billet from Sarawak smelters and extrusion (hypothesis) |  |
| Metlen Energy & Metals | MTLN (listings unpaired: LSE / Athens); SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Metlen Energy & Metals PLC/ADR (CIK 2090231); not verified as this company) | unknown (-) | mpe-billet-3003 | keep_flagged | Billet from Aluminium of Greece (hypothesis) |  |
| UACJ Corporation | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Casthouse billet for in-house extrusion (heat-exchanger tube die know-how) |  |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) | SZSE:002540 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-billet-3003 | keep_flagged | Casts own billet for MPE tube (hypothesis) |  |
| Qingdao Yunlu Advanced Materials Technology Co. | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rapid-solidification-ribbon-casting | keep_flagged | Amorphous and nanocrystalline ribbon and cores; builds own casting lines | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Amorphous-Nanocrystalline-Ribbons-Research-41812595 |
| Advanced Technology & Materials Co. (AT&M / Antai Technology) | Shenzhen:000969 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | rapid-solidification-ribbon-casting | keep_flagged | Amorphous and nanocrystalline ribbon (Antai Technology amorphous unit); ticker and exchange from my knowledge, not verif | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Amorphous-Nanocrystalline-Ribbons-Research-41812595 |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | samarium-cobalt | keep_flagged | SmCo magnets alongside NdFeB (magnet division) | https://www.duramag.com/techtalk/ |
| TDK Corporation | TSE:6762 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | SmCo sintered magnets | https://www.duramag.com/techtalk/ |
| Daido Steel (Daido Electronics) | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | Magnets possibly incl. SmCo | https://www.duramag.com/techtalk/ |
| Zhong Ke San Huan | SZSE:000970 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | NdFeB and SmCo magnets (SmCo share unknown) | https://www.duramag.com/techtalk/ |
| Ningbo Yunsheng | SSE:600366 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | NdFeB; SmCo possible, unverified | https://www.duramag.com/techtalk/ |
| Yantai Zhenghai Magnetic Material | SZSE:300224 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | NdFeB and possibly SmCo | https://www.duramag.com/techtalk/ |
| Chengdu Galaxy Magnets | SZSE:300127 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | samarium-cobalt | keep_flagged | SmCo and bonded NdFeB (hypothesis) | https://www.duramag.com/techtalk/ |
| Oerlikon Metco (OC Oerlikon) | SIX Swiss Exchange:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | zinc-arc-spray | keep_flagged | Electric arc wire spray systems (EcoArc 350) usable for zinc; not tied to MPE tube | https://oerlikon.com/metco/en/products-services/thermal-spray-equipment/system-platforms/electric-arc-wire/ecoarc-350-electric-arc-wire-spray-system |
| Hydro (Norsk Hydro ASA) | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown (-) | zinc-arc-spray | keep_flagged | Applies zinc arc spray in-house on its aluminium tubes (user of process, not equipment seller) | https://www.shapesbyhydro.com/en/knowledge/zinc-arc-spray-keeps-your-aluminium-tubes-working-longer/ |
| Zinc wire suppliers (Umicore EURONEXT:UMI, Korea Zinc KRX:010130, Nyrstar private; zinc wire for thermal spray not confirmed per company) | public | unknown (-) | zinc-arc-spray | not_checked | Zinc metal / possible thermal-spray zinc wire (unverified) | https://www.metallisation.com/thermal-spray-products/ |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | cab-furnace-components | keep_flagged | CAB furnace systems including muffle and conveyor design; separate sale of muffle or belt spares not confirmed | https://secowarwick.com/wp-content/uploads/2025/03/CAB_Systems.pdf |
| Daido Steel | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | h13-die-steel | keep_flagged | SKD61 (H13) hot-work die steel | https://www.sec.gov/Archives/edgar/data/1094517/000119312526273320/d175179dex991.htm |
| Carpenter Technology | NYSE:CRS | unknown (-) | h13-die-steel | keep_flagged | Pyrotough 78 (modified H13) and other tool steels | https://www.sec.gov/Archives/edgar/data/17843/000001784326000045/crs-20260930.htm |
| Gerdau (special steels) | not an investable equity (equity security unresolved) | unknown (-) | h13-die-steel | keep_flagged | Tool steel and forged bars from special steel segment (grade not stated) | https://www.sec.gov/Archives/edgar/data/1073404/000141057825000353/ggb-20241231x20f.htm |
| Danieli & C. Officine Meccaniche | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-extrusion-presses | keep_flagged | Horizontal aluminium and copper extrusion presses and lines | https://www.giiresearch.com/report/ires1960341-aluminium-extrusion-press-market-by-press-type.html |
| Shibaura Machine (ex Toshiba Machine) | TSE:6104 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-extrusion-presses | keep_flagged | Hydraulic extrusion presses (from own recall; not sourced) | https://www.giiresearch.com/report/ires1960341-aluminium-extrusion-press-market-by-press-type.html |
| Shanghai Electric (heavy machinery) | SSE:601727 / HKEX:2727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | mpe-extrusion-presses | keep_flagged | Extrusion presses | https://www.giiresearch.com/report/ires1960341-aluminium-extrusion-press-market-by-press-type.html |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | wire-edm-machines | keep_flagged | Wire-cut EDM machines (MV, MP series) plus CNC controls | https://www.marketresearch.com/QYResearch-Group-v3531/CNC-EDM-Machine-Global-Share-41094915 |
| Sodick | TSE:6143 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | wire-edm-machines | keep_flagged | Wire EDM, sinker EDM, linear-motor machines | https://www.marketresearch.com/QYResearch-Group-v3531/CNC-EDM-Machine-Global-Share-41094915 |
| Makino Milling Machine | TSE:6135 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | wire-edm-machines | keep_flagged | Wire EDM (U-series) and sinker EDM besides machining centres | https://www.marketresearch.com/QYResearch-Group-v3531/CNC-EDM-Machine-Global-Share-41094915 |
| Fanuc | TSE:6954 (not registered for SEC periodic reports (F-6EF 0001104659-26-117241 2026-10-20); no verified US equity line) | unknown (-) | wire-edm-machines | keep_flagged | Robocut wire EDM | https://www.marketresearch.com/QYResearch-Group-v3531/CNC-EDM-Machine-Global-Share-41094915 |
| GMM Pfaudler Ltd | NSE:GMMPFAUDLR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | fluoride-reactors-dryers | keep_flagged | Glass-lined, fluoropolymer-lined and Equilloy alloy reactors and process systems; not confirmed for flux plants | https://www.gmmpfaudler.com/product-lines/pfaudler-1 |
| Navin Fluorine International | NSE:NAVINFLUOR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | immersion | keep_flagged | Contract manufacturer of Chemours two-phase immersion fluid (per DCD snippet) | https://www.datacenterdynamics.com/en/tags/immersion-cooling-fluid/ |
| FUCHS SE | XETRA:FPE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | immersion | keep_flagged | Immersion cooling fluids (named in market report) | https://www.marketsandmarkets.com/ResearchInsight/data-center-immersion-cooling-fluids-companies.asp |
| Vertiv Holdings | NYSE:VRT | unknown (-) | rdhx | keep_flagged | CoolLoop RDHx chilled-water door up to 80 kW; Liebert DCD rear door family; owns Coolcentric (acquired earlier, per map) | https://www.vertiv.com/en-us/about/news-and-events/corporate-news/vertiv-announces-global-launch-of-chilled-water-rear-door-heat-exchanger-for-ai-and-hpc-applications/ |
| nVent Electric | NYSE:NVT | unknown (-) | rdhx | keep_flagged | Rear-door cooling units per map record and knowledge; unverified here | https://www.nvent.com |
| Belimo Holding AG | SIX:BEAN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists BELIMO Holding AG/ADR (CIK 2109234); not verified as this company)) | unknown (-) | valves-controls | keep_flagged | HVAC actuators, characterized and electronic pressure-independent control valves, energy valves, sensors; marketed for C | https://blog.belimo.com/blog/control-solution-for-ai-data-center-cooling |
| Zhejiang Sanhua Intelligent Controls | SZSE:002050 / HKEX:2050 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Zhejiang Sanhua Intelligent Controls Co., Ltd./ADR (CIK 2076398); not verified as this company)) | unknown (-) | valves-controls | keep_flagged | Electronic expansion valves, electronic ball valves, solenoid valves, controllers, pressure switches | https://refindustry.com/news/new-items/sanhua-expands-product-range-for-data-center-cooling-applications/ |
| Parker Hannifin (Sporlan division) | NYSE:PH | unknown (-) | valves-controls | keep_flagged | Sporlan refrigerant expansion valves and controls (division existence confirmed in 10-K executive bios; products from kn | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| Honeywell International | Nasdaq:HON | unknown (-) | valves-controls | keep_flagged | Building control valves, actuators and sensors (knowledge) | https://www.sec.gov/Archives/edgar/data/32604/000003260425000087/emr-20250930.htm |
| Badger Meter | NYSE:BMI | unknown (-) | valves-controls | keep_flagged | Flow meters and flow instrumentation (water; possible fit for coolant flow metering, not evidenced for data centers) | https://www.sec.gov/Archives/edgar/data/9092/000119312526430469/bmi-20260930.htm |
| Flowserve | NYSE:FLS | unknown (-) | valves-controls | keep_flagged | Industrial control valves (process; not evidenced for data center cooling) | https://www.sec.gov/Archives/edgar/data/30625/000003062526000026/fls-20260930.htm |
| Saginomiya Seisakusho | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | valves-controls | keep_flagged | Refrigeration/HVAC valves and EEVs (knowledge, listed on map) | https://refindustry.com/news/new-items/sanhua-expands-product-range-for-data-center-cooling-applications/ |
| Franklin Electric | Nasdaq:FELE | unknown (-) | vfd | keep_flagged | Pump-application VFDs and controls (water systems), small relative to the big drive makers | https://www.sec.gov/Archives/edgar/data/38725/000003872526000009/fele-20251231.htm |
| ABB | SIX Swiss Exchange:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | vfd | keep_flagged | Low- and medium-voltage drives; world's largest drives maker (hypothesis); launched HVAC drives for hyperscale data cent | https://www.marketsandmarkets.com/Market-Reports/data-center-motor-drives-market-72760594.html |
| Siemens AG | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | vfd | keep_flagged | SINAMICS low- and medium-voltage drives (own knowledge) | https://www.siemens.com |
| Schneider Electric | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Altivar drives (own knowledge) | https://www.se.com |
| Eaton | NYSE:ETN | unknown (-) | vfd | keep_flagged | Low and medium voltage drives (own knowledge) | https://www.eaton.com |
| Yaskawa Electric | TSE:6506 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Industrial and HVAC drives (own knowledge) | https://www.yaskawa.com |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | FR-series inverters (own knowledge) | https://www.mitsubishielectric.com |
| Fuji Electric | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Inverters and large drives (own knowledge) | https://www.fujielectric.com |
| Delta Electronics | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | VFD series drives (own knowledge) | https://www.deltaww.com |
| Shenzhen Inovance Technology | SZSE:300124 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Low-voltage and medium-voltage drives (own knowledge) | https://www.inovance.com |
| Shenzhen INVT Electric | SZSE:002334 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | General and HVAC drives (own knowledge) | https://www.invt.com |
| LS Electric | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Starvert drives (own knowledge) | https://www.ls-electric.com |
| WEG | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | CFW drives and motors (own knowledge) | https://www.weg.net |
| Nidec | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | vfd | keep_flagged | Drives (Nidec Control Techniques, Leroy-Somer); data-centre HVAC drives page seen | https://moen.nidec.com/en-US/drives/Industries/HVAC/Data-centres |
| Hitachi | TSE:6501 (no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US equity line) | unknown (-) | vfd | keep_flagged | Industrial inverters (own knowledge) | https://www.hitachi.com |
| INFICON Holding AG | SIX Swiss Exchange:IFCN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Inficon Holding AG/ADR (CIK 2035057); not verified as this company)) | unknown (-) | leak-test-skiving | keep_flagged | Helium and tracer-gas leak detectors, sniffers and leak-test systems; markets them for data center cooling cold plates,  | https://www.inficon.com/en/leak-detection-for-data-center-cooling |
| Atlas Copco AB (Leybold, Edwards) | Nasdaq Stockholm:ATCO-A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | leak-test-skiving | keep_flagged | Helium leak detectors (Leybold) | https://www.leybold.com |
| Lennox International | NYSE:LII | unknown (-) | dry-coolers | not_checked | Industrial process chillers, condensing units, unit coolers and air-cooled condensers (commercial refrigeration) | https://www.sec.gov/Archives/edgar/data/1069202/000106920226000028/lii-20251231.htm |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ndpr-oxide | not_checked | Operates rare earth solvent-extraction separation to produce separated oxides, mainly light rare earths (the P507 route) | https://rareearthexchanges.com/?p=192589 |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | ndfeb-magnets | not_checked | [note kept private] | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| TDK Corporation | TSE:6762 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ndfeb-magnets | not_checked | [note kept private] | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| Shenghe Resources | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-metallization-reduction | not_checked | Dy/Tb metal and alloy by calciothermic and electrolytic routes (own knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Xiamen Tungsten (rare earth) | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-metallization-reduction | not_checked | Dy/Tb metal and alloy by calciothermic and electrolytic routes (own knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| China Rare Earth Resources and Technology | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | ree-metallization-reduction | not_checked | Dy/Tb metal and alloy by calciothermic and electrolytic routes (own knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Solvay | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Rare earth separation at La Rochelle (knowledge, unverified entity) | https://www.aol.com/articles/west-scrambles-fill-heavy-rare-081659104.html |
| Syensqo | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | ree-solvent-extraction-separation | keep_flagged | Rare earth separation at La Rochelle (knowledge, unverified entity) | https://www.aol.com/articles/west-scrambles-fill-heavy-rare-081659104.html |
| Zhejiang Juhua | SSE:600160 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | not_checked | Chinese refrigerant and fluoropolymer producers (my knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Dongyue Group | HKEX:189 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | refrigerants | not_checked | Chinese refrigerant and fluoropolymer producers (my knowledge, not verified) | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| ElvalHalcor (Halcor copper tube) | Athens:ELHA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown (-) | copper-tube | not_checked | Copper tube and copper products (Halcor); already in engine for the cooling chain | https://www.futuremarketinsights.com/reports/copper-data-centers-market |
| Cenergy Holdings | CENER (listings unpaired: Euronext Brussels / Athens); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown (-) | copper-tube | not_checked | Copper tube and copper products (Halcor); already in engine for the cooling chain | https://www.futuremarketinsights.com/reports/copper-data-centers-market |

## Makers by node

### L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) (`cdu`)

- Content per parent: 1 CDU per roughly 0.5-2.5 MW (unknown, product specific); contains 1-2 heat exchangers and 2-3 pumps.
- Constraint: Reported lead times of up to a year at some vendors and fully booked lines in China (press, hypothesis); pump, BPHE, VFD and control supply.
- Substitution: Rack-level in-row CDU vs facility-level; direct facility-water cooling in few cases.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vertiv Holdings |  | NYSE:VRT | unknown | keep |  |  |
| Modine Manufacturing (Modexus) |  | NYSE:MOD | unknown | keep |  |  |
| AAON (BASX) |  | Nasdaq:AAON | unknown | keep |  |  |
| CoolIT Systems |  | subsidiary | unknown | keep |  |  |
| Super Micro Computer |  | Nasdaq:SMCI | unknown | keep |  |  |
| AirJoule Technologies |  | Nasdaq:AIRJ | unknown | not_checked |  |  |
| Sanmina |  | Nasdaq:SANM | unknown | keep |  |  |
| Innventure (Accelsius) |  | Nasdaq:INV | unknown | not_checked |  |  |
| Flex (JetCool) |  | Nasdaq:FLEX | unknown | not_checked |  |  |
| Schneider Electric (Motivair), nVent, Boyd, Trane (LiquidStack), Delta, Envicool, Gaolan, Nidec |  | unknown | unknown | not_checked |  |  |
| SuperX AI Technology |  | Nasdaq:SUPX | unknown | drop |  |  |
| Gates Industrial (pumps for CDUs) |  | NYSE:GTES | unknown | drop |  |  |

### L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll) (`chillers`)

- Content per parent: 1 chiller per roughly 1-3 MW of heat load per module (unknown, not sourced); compressors 2-6 per unit.
- Constraint: Lead times reported 24-56+ weeks (contractor article, hypothesis); compressor, coil and VFD supply; factory test capacity.
- Substitution: Free cooling/dry coolers cut chiller hours in cool climates; liquid-cooled warm-water designs reduce chiller size but rarely eliminate them.
- Qualified makers: unknown
- Concentration: Top five (Trane, Carrier, JCI/York, Daikin, Mitsubishi Electric) dominate large data center chillers (hypothesis, inferred from Comfort Systems 10-K and map record); no share data found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Trane Technologies |  | NYSE:TT | unknown | keep | [note kept private] |  |
| Carrier Global |  | NYSE:CARR | unknown | keep |  |  |
| Johnson Controls (York) |  | NYSE:JCI | unknown | keep |  |  |
| Daikin Industries (Daikin Applied, McQuay, Airedale-rival; Smardt) |  | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown | keep |  |  |
| Mitsubishi Electric (incl. Climaveneta / Mitsubishi Electric Hydronics & IT Cooling Systems) |  | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries (Thermal Systems) |  | TSE:7011 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Vertiv Holdings |  | NYSE:VRT | unknown | keep_flagged |  |  |
| Modine Manufacturing (Airedale by Modine) |  | NYSE:MOD | unknown | keep |  |  |
| AAON (BASX) |  | Nasdaq:AAON | unknown | not_checked |  |  |
| Tecogen |  | NYSE American:TGEN | unknown | keep_flagged |  |  |
| Envicool Technology |  | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shenling Environment Systems |  | SZSE:301018 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Midea Group (Midea Building Technologies, Clivet) |  | SZSE:000333 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Midea Group Co., Ltd./ADR (CIK 2039784); not verified as this company)) | unknown | keep_flagged |  |  |
| Gree Electric Appliances |  | SZSE:000651 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Haier Smart Home (Haier commercial HVAC) |  | SSE:600690 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Samsung Electronics (FläktGroup) |  | KRX:005930 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| LG Electronics |  | KRX:066570 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Ebara Corporation (Ebara Refrigeration Equipment & Systems) |  | TSE:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Hitachi (Johnson Controls-Hitachi Air Conditioning; Hitachi Global Air Solutions) |  | TSE:6501 (no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US equity line) | unknown | not_checked |  |  |
| Swegon / Blue Box (Latour) |  | subsidiary | unknown | keep_flagged |  |  |
| Thermax |  | NSE:THERMAX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Blue Star |  | NSE:BLUESTARCO (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Blue Star Foods Corp. (CIK 1730773); not verified as this company)) | unknown | keep_flagged |  |  |
| Voltas |  | NSE:VOLTAS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Stulz | Germany | private | unknown | not_checked |  |  |
| Kaltra, Dunham-Bush, Rittal and other private/regional makers |  | unknown | unknown | not_checked |  |  |
| Lennox International |  | NYSE:LII | unknown | drop |  |  |

### L1 Direct-to-chip cold plates and loop manifolds (`cold-plates`)

- Content per parent: One cold plate per GPU/CPU package; several per server tray. Not sourced.
- Constraint: Skiving/machining capacity, leak testing, nickel plating, qualification with NVIDIA and server OEMs.
- Substitution: Two-phase cold plates, immersion.
- Qualified makers: Unknown
- Concentration: Reportedly concentrated in Taiwan thermal-module makers, with AVC estimated at 40-50% of GB200/GB300 plates (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TAT Technologies Ltd | Israel | Nasdaq:TATT; also listed on TASE (symbol there not recorded) | unknown | not_checked |  |  |
| Flex Ltd (JetCool) | Singapore/US | Nasdaq:FLEX | unknown | not_checked |  |  |
| CoolIT Systems | Canada | subsidiary | unknown | keep |  |  |
| Innventure (Accelsius) | US | Nasdaq:INV | unknown | keep_flagged |  |  |
| Super Micro Computer | US | Nasdaq:SMCI | unknown | keep_flagged |  |  |
| Asia Vital Components (AVC) | Taiwan | TWSE:3017 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Auras Technology | Taiwan | TPEx:3324 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Delta Electronics | Taiwan | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Cooler Master | Taiwan | TWSE:2461 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Jentech Precision Industrial | Taiwan | TWSE:3653 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shenzhen Envicool Technology | China | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Boyd Corporation | US | private | unknown | not_checked |  |  |
| AAON (BASX) | US | Nasdaq:AAON | unknown | drop |  |  |
| SuperX AI Technology | Singapore | Nasdaq:SUPX | unknown | drop |  |  |
| Dana Inc | US | NYSE:DAN | unknown | drop |  |  |

### L1 CRAH units, CRAC units, air handlers and fan walls (`crah-fanwalls`)

- Content per parent: Unknown.
- Constraint: EC fans, chilled-water coils, VFDs.
- Substitution: Rear-door heat exchangers and direct liquid cooling reduce air load.
- Qualified makers: Unknown
- Concentration: Fragmented across about 10-15 global brands; Vertiv, Schneider, STULZ, Modine, Munters, Trane, JCI, Carrier and AAON hold most of the data-center share (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Modine Manufacturing | US | NYSE:MOD | unknown | not_checked | Major; Data Centers is now its own reportable segment |  |
| AAON, Inc. (incl. BASX) | US | Nasdaq:AAON | unknown | not_checked | Mid-size; BASX data-center line |  |
| Vertiv Holdings | US | NYSE:VRT | unknown | keep_flagged | Global leader |  |
| Trane Technologies | Ireland/US | NYSE:TT | unknown | not_checked |  |  |
| Johnson Controls (York) | Ireland/US | NYSE:JCI | unknown | not_checked |  |  |
| Carrier Global | US | NYSE:CARR | unknown | not_checked |  |  |
| Munters Group | Sweden | Nasdaq Stockholm:MTRS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Schneider Electric (Uniflair) | France | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Daikin Industries | Japan | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown | not_checked |  |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Shenzhen Envicool Technology | China | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| STULZ | Germany | private | unknown | not_checked |  |  |
| Systemair | Sweden | Nasdaq Stockholm:SYSR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Other private: Airedale (Modine), Rittal, Kelvion | various | private | unknown | not_checked |  |  |
| Lennox International (Nortek Data Center Cooling) | US | NYSE:LII | unknown | drop |  |  |

### L1 Dry coolers and adiabatic coolers (heat rejection) (`dry-coolers`)

- Content per parent: Roughly one dry cooler MW of heat rejection per MW of IT load in air-/chiller-free liquid designs (hypothesis, not sourced).
- Constraint: Coil capacity (microchannel and fin-tube), EC fan and motor supply, aluminium and copper price; regional plant capacity (e.g., LU-VE Texas expansion).
- Substitution: Cooling towers (water use, permitting) vs dry coolers (power and footprint); closed-circuit coolers.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| LU-VE S.p.A. | Italy | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked | Leading European specialist |  |
| Modine Manufacturing (now Modexus Solutions per Nov-2026 8-K) | US | NYSE:MOD | unknown | not_checked |  |  |
| Vertiv Holdings Co (incl. ThermoKey S.p.A.) | US | NYSE:VRT | unknown | keep |  |  |
| AAON, Inc. (BASX) | US | Nasdaq:AAON | unknown | keep_flagged |  |  |
| AirJoule Technologies Corp. (BitSink) | US | Nasdaq:AIRJ | unknown | not_checked |  |  |
| Capstone Energy Plus (Tecogen group) | US | Nasdaq:CEPL | unknown | not_checked |  |  |
| Alfa Laval AB | Sweden | Nasdaq Stockholm:ALFA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Kelvion | Germany | private | unknown | not_checked |  |  |
| Guentner | Germany | private | unknown | not_checked |  |  |
| Baltimore Aircoil / EVAPCO / SPX Cooling (SPX Technologies NYSE:SPXC) |  | private | unknown | not_checked |  |  |
| Envicool (Shenzhen Envicool, SZSE:002837) | China | SZSE:002837 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Lennox International |  | NYSE:LII | unknown | not_checked |  |  |

### L1 Immersion cooling tanks and dielectric fluids (`immersion`)

- Content per parent: Unknown.
- Constraint: Fluid supply (fluorinated fluids phase-out risk), server qualification.
- Substitution: Cold plates dominate current AI deployments.
- Qualified makers: At least Shell (Intel certified 2025); others unknown
- Concentration: Two-phase fluorinated fluids concentrated in Chemours (plus contract maker Navin); single-phase fluids spread across oil majors and lubricant firms.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chemours Co | US | NYSE:CC | unknown | keep | Leading two-phase fluid maker after 3M exit (hypothesis) |  |
| Shell plc (Shell Lubricants) | UK | NYSE:SHEL; also listed on LSE (symbol there not recorded) | unknown | keep | First Intel-certified immersion fluid |  |
| Modine Manufacturing | US | NYSE:MOD | unknown | keep |  |  |
| LiquidStack |  | subsidiary | unknown | keep_flagged |  |  |
| Navin Fluorine International | India | NSE:NAVINFLUOR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Perstorp (Synmerse DC) | Sweden | subsidiary | unknown | keep_flagged |  |  |
| FUCHS SE | Germany | XETRA:FPE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Castrol (BP) |  | subsidiary | unknown | keep_flagged |  |  |
| Submer | Spain | private | unknown | not_checked |  |  |
| GRC (Green Revolution Cooling) | US | private | unknown | not_checked |  |  |
| Iceotope, Asperitas | UK/NL | private | unknown | not_checked |  |  |
| One Stop Systems | US | Nasdaq:OSS | unknown | drop |  |  |

### L1 Rear-door heat exchangers (`rdhx`)

- Content per parent: 1 per rack where used.
- Constraint: Coils and fans; modest.
- Substitution: Direct liquid cooling.
- Qualified makers: unknown
- Concentration: Fragmented and low-barrier; no evidence of concentration or shortage.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Modine Manufacturing | US | NYSE:MOD | unknown | keep | Coil/heat-exchanger manufacturer with in-house RDHx |  |
| Super Micro Computer | US | Nasdaq:SMCI | unknown | keep | Server OEM selling RDHx as part of DLC-2 stack |  |
| Vertiv Holdings | US | NYSE:VRT | unknown | keep_flagged | [note kept private] |  |
| Motivair (Schneider Electric) | US | subsidiary | unknown | keep_flagged |  |  |
| nVent Electric | UK/US | NYSE:NVT | unknown | keep_flagged |  |  |
| Stulz | Germany | private | unknown | not_checked |  |  |
| Dell Technologies | US | NYSE:DELL | unknown | drop |  |  |

### L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) (`bphe`)

- Content per parent: 1-2 per CDU.
- Constraint: Vacuum brazing furnace capacity, stainless plate; few global makers.
- Substitution: Gasketed plate or shell-and-tube.
- Qualified makers: unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SWEP International (Dover) | Sweden/US | parent NYSE:DOV | unknown | not_checked | world-leading BPHE supplier |  |
| Alfa Laval | Sweden | Nasdaq Stockholm:ALFA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Danfoss | Denmark | private | unknown | not_checked |  |  |
| Sanhua Intelligent Controls | China | 002050 (listings unpaired: SZSE / HKEX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | not_checked |  |  |
| Kelvion | Germany | private | unknown | not_checked |  |  |
| Hisaka Works | Japan | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | not_checked |  |  |
| Tranter |  | private | unknown | not_checked |  |  |
| Funke | Germany | private | unknown | not_checked |  |  |

### L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) (`chiller-compressors`)

- Content per parent: 1-6 compressors per chiller (hypothesis, unit dependent); compressor is a large share of chiller cost (unknown, not sourced).
- Constraint: Few merchant makers of magnetic-bearing compressors; Danfoss is adding a third Turbocor plant at Nordborg (completion planned 2026) and Tallahassee doubled capacity (May 2024), indicating capacity tightness (Danfoss and trade press, not opened). Needs high-speed PM motors (rare earth magnets), magnetic bearing controllers and sensors, precision machining, and refrigerant transitions (R1234ze, R513A, R515B, R600a).
- Substitution: Screw or scroll compressors with oil (bigger, less efficient part-load); in-house compressors at Trane, Carrier, JCI, Daikin.
- Qualified makers: unknown
- Concentration: Unquantified. Merchant oil-free supply appears concentrated in Danfoss Turbocor, with Hanbell and Copeland as alternatives; large OEMs (Trane, JCI, Carrier, Daikin) make compressors in-house.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danfoss (Turbocor) | Denmark/USA | private | unknown | not_checked | Pioneer and merchant leader in oil-free compressors |  |
| Hanbell Precise Machinery | Taiwan | TWSE:8478 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Copeland LP | USA | private | unknown | not_checked |  |  |
| Trane Technologies |  | NYSE:TT | unknown | keep_flagged |  |  |
| Johnson Controls (YORK) |  | NYSE:JCI | unknown | keep |  |  |
| Carrier Global |  | NYSE:CARR | unknown | keep_flagged |  |  |
| Daikin, Mitsubishi Heavy, Hitachi, LG, Midea, Bitzer, Frascold, Fusheng, Highly |  | unknown | unknown | not_checked |  |  |

### L2 EC fans and motors for heat rejection and air handling (`ec-fans`)

- Content per parent: Several to dozens of fans per dry cooler or fan wall.
- Constraint: Magnet and electronics supply; European makers concentrated.
- Substitution: AC fans with VFDs.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ebm-papst Group | Germany | private | unknown | not_checked | Global leader in EC fans | acquisition SPA Madison Air Solutions 2026-08-17 ~US$5.4bn headline (press) |
| Madison Air Solutions Corp |  | NYSE:MAIR | unknown | keep_flagged | Acquirer of the leading EC fan maker |  |
| Ziehl-Abegg SE | Germany | private | unknown | not_checked | Second German leader |  |
| Delta Electronics | Taiwan | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Nidec Corporation | Japan | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Sanyo Denki | Japan | TSE:6516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Regal Rexnord | US | NYSE:RRX | unknown | keep_flagged |  |  |
| Chart Industries | US | not an investable equity (equity delisted 2026-07-16, 25-NSE 0000876661-26-000623; reporting terminated 2026-07-29, 15-12G 0001193125-26-322203); parent Nasdaq:BKR | unknown | keep_flagged |  |  |
| Greenheck | US | private | unknown | not_checked |  |  |
| Rosenberg Ventilatoren | Germany | private | unknown | not_checked |  |  |
| Loar Holdings (LMB Fans and Motors) | US | NYSE:LOAR | unknown | drop |  |  |

### L2 Copper-tube aluminium-fin and chilled-water coils (`fin-tube-coils`)

- Content per parent: Unknown.
- Constraint: Copper tube supply and price; fin press tooling.
- Substitution: Microchannel coils.
- Qualified makers: unknown
- Concentration: Fragmented; large HVAC groups largely captive

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Modine Manufacturing | US | NYSE:MOD | unknown | keep |  |  |
| AAON, Inc. (AAON Coil Products) | US | Nasdaq:AAON | unknown | not_checked |  |  |
| Ampco-Pittsburgh (Aerofin, Air & Liquid segment) | US | NYSE:AP | unknown | keep |  |  |
| LU-VE S.p.A. | Italy | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Lennox International (Heatcraft Worldwide Refrigeration) | US | NYSE:LII | unknown | keep_flagged |  |  |
| Guentner | Germany | private | unknown | not_checked |  |  |
| Kelvion | Germany | private | unknown | not_checked |  |  |
| Super Radiator Coils | US | private | unknown | not_checked |  |  |
| Carrier, Trane, Johnson Controls, Vertiv, Daikin, Mestek (OTC:MCCK), Blue Star (NSE), Sanhua (SZSE:002050), Yinlun (SZSE:002126) |  | unknown | unknown | not_checked |  |  |
| Luvata (Mitsubishi Materials) | Finland | subsidiary | unknown | drop |  |  |

### L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors (`mag-bearing-motors`)

- Content per parent: 1 motor/bearing set per oil-free compressor.
- Constraint: NdFeB magnets (Dy/Tb), controller electronics, tight balancing.
- Substitution: Oil-lubricated bearings with VFD motors.
- Qualified makers: Unknown
- Concentration: Few specialists: SKF, Calnetix, Danfoss (captive), Magnetic Valley, plus the Garrett and Emerson alternatives. Not verified beyond that.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Garrett Motion Inc. | Switzerland/US | Nasdaq:GTX | unknown | keep_flagged | Substitute-technology entrant; makes the whole rotor system itself |  |
| SKF (AB SKF) | Sweden | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | [note kept private] |  |
| Magnetic Valley Technology (磁谷科技) | China | Shanghai STAR Market:688448 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | [note kept private] |  |
| Calnetix Technologies | US | private | unknown | not_checked | Specialist supplier; ownership not confirmed by me |  |
| Danfoss Turbocor | Denmark | private | unknown | not_checked | Captive, vertically integrated |  |
| Celeroton, Sapphire Technologies, Bitzer, Xinlei (鑫磊股份) |  | unknown | unknown | not_checked | Not researched further |  |
| Dover Corp (Waukesha Bearings) | US | NYSE:DOV | unknown | drop | [note kept private] |  |
| Emerson Copeland oil-free centrifugal | US | NYSE:EMR | unknown | drop | [note kept private] |  |

### L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units (`microchannel-coils`)

- Content per parent: A dry cooler or air-cooled chiller carries from several to dozens of coil slabs; area scales with MW rejected. Not sourced.
- Constraint: Coil makers are expanding (LU-VE Texas, Modine); requires multiport tube, brazing sheet/fin stock, CAB furnaces and nocolok flux; aluminium premium and tariffs; qualification for glycol and corrosion.
- Substitution: Copper-tube aluminium-fin coils (cheaper per unit, heavier, more refrigerant); round-tube plate-fin.
- Qualified makers: unknown
- Concentration: Fragmented at coil level (Modine, Sanhua, Kaltra, LU-VE, Kelvion, ThermoKey, Danfoss, Dunan, API, many Chinese); upstream MPE tube and brazing sheet more concentrated (Hydro, Chalco/Chinese mills, Gränges, Constellium, Novelis, Elval Halcor) - concentration not quantified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Modine Manufacturing | US | NYSE:MOD | unknown | keep_flagged | Coils to data center customers; long-term capacity agreement |  |
| Sanhua Intelligent Controls | China | SZSE:002050 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Zhejiang Yinlun Machinery | China | SZSE:002126 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| LU-VE S.p.A. | Italy | Borsa Italiana:LUVE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Kaltra | unknown | private | unknown | not_checked |  |  |
| Kelvion | Germany | private | unknown | not_checked |  |  |
| Danfoss, Dunan, API Heat Transfer | Denmark / Spain / US | private | unknown | not_checked |  |  |
| AAON | US | Nasdaq:AAON | unknown | keep_flagged |  |  |
| Hydro (Norsk Hydro) precision tubes | Norway | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown | keep_flagged |  |  |
| Elval Halcor (Viohalco) | Greece | Athens:ELHA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| SECO/WARWICK | Poland | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| ThermoKey S.p.A. | Italy | subsidiary | unknown | drop |  |  |

### L2 Circulation pumps (centrifugal and canned-motor) (`pumps`)

- Content per parent: 2-3 per CDU.
- Constraint: Lead times at large pump makers.
- Substitution: Magnetic-drive pumps.
- Qualified makers: unknown
- Concentration: Fragmented; a handful of large HVAC pump groups (Grundfos, Xylem, Wilo, KSB, Armstrong, Taco, Ebara) lead, but pumps are mature and CDU makers can second-source or use in-house or automotive pumps. Not a concentrated chokepoint.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Xylem Inc. (Bell and Gossett, Lowara) | US | NYSE:XYL | unknown | not_checked | Top-3 HVAC circulator supplier in North America (hypothesis) |  |
| Grundfos Holding A/S | Denmark | private | unknown | not_checked |  |  |
| Wilo SE | Germany | private | unknown | not_checked |  |  |
| KSB SE and Co. KGaA | Germany | Frankfurt:KSB / Frankfurt:KSB3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Listed ordinary and preferred shares; Klein family controlled (hypothesis) |  |
| Ebara Corporation | Japan | TSE:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Armstrong Fluid Technology | Canada | private | unknown | not_checked |  |  |
| Taco Comfort Solutions | US | private | unknown | not_checked |  |  |
| Flowserve Corporation | US | NYSE:FLS | unknown | keep_flagged |  |  |
| The Gorman-Rupp Company | US | NYSE:GRC | unknown | keep_flagged |  |  |
| Sulzer Ltd | Switzerland | SIX:SUN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Ingersoll Rand (Nash and others) | US | NYSE:IR | unknown | not_checked |  |  |
| Zhejiang Shimge Pump Industry | China | SZSE:002534 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Feilong Auto Components | China | SZSE:002536 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Nidec Corporation | Japan | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Franklin Electric Co. | US | Nasdaq:FELE | unknown | drop |  |  |
| Pentair plc (Aurora, Myers) | US/Ireland | NYSE:PNR | unknown | drop |  |  |
| Tsurumi Manufacturing | Japan | TSE:6309 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Nanfang Pump Industry | China | SZSE:300145 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Kirloskar Brothers | India | NSE:KIRLOSBROS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) (`quick-disconnects`)

- Content per parent: 2 couplings per cold-plate branch; dozens per rack (hypothesis).
- Constraint: Few qualified suppliers, tight sealing tolerances, qualification with GPU vendors, EPDM and seal compounds; demand surge from GB200/GB300 racks.
- Substitution: Welded or fixed connections in limited use; limited.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| NN Inc | US | Nasdaq:NNBR | unknown | keep |  |  |
| Gates Industrial Corp plc | US/UK | NYSE:GTES | unknown | keep |  |  |
| Amphenol Corporation | US | NYSE:APH | unknown | not_checked |  |  |
| Parker-Hannifin | US | NYSE:PH | unknown | not_checked |  |  |
| CPC (Colder Products), part of Dover | US | parent NYSE:DOV | unknown | not_checked |  |  |
| Eaton Corporation plc | Ireland/US | NYSE:ETN | unknown | not_checked |  |  |
| Danfoss A/S | Denmark | private | unknown | not_checked |  |  |
| Staubli International AG | Switzerland | private | unknown | not_checked |  |  |
| Ideal Tridon Group (Foster Manufacturing) | US | private | unknown | not_checked |  |  |
| Nitto Kohki Co., Ltd. | Japan | TSE:6151 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shenzhen Envicool Technology | China | listing not verified (research names SZSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Koolance | US | private | unknown | not_checked |  |  |
| Fositek | Taiwan | listing not verified (research names TWSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |

### L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) (`refrigerants`)

- Content per parent: Charge scales with chiller size.
- Constraint: HFO supply from a few producers; HFC phase-down regulation; fluorspar and HF feedstock.
- Substitution: Natural refrigerants (R600a, ammonia, CO2) are in development; Danfoss R600a compressor planned for Q4 2027.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chemours |  | NYSE:CC | unknown | not_checked |  |  |
| Solstice Advanced Materials (ex-Honeywell) |  | Nasdaq:SOLS | unknown | not_checked |  |  |
| Dow Inc. |  | NYSE:DOW | unknown | not_checked |  |  |
| Arkema |  | Euronext Paris:AKE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Daikin Industries |  | TSE:6367 (not registered for SEC periodic reports (F-6EF 0001193805-25-001254 2025-09-04); no verified US equity line) | unknown | not_checked |  |  |
| Orbia (Koura) |  | BMV:ORBIA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| SRF Ltd |  | NSE:SRF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Gujarat Fluorochemicals |  | NSE:FLUOROCHEM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| LyondellBasell |  | NYSE:LYB | unknown | not_checked |  |  |
| Zhejiang Juhua | China | SSE:600160 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Dongyue Group | China | HKEX:189 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Sanmei | China | unknown | unknown | not_checked |  |  |

### L2 Valves, sensors and electronic expansion valves (`valves-controls`)

- Content per parent: Unknown.
- Constraint: Generally available.
- Substitution: Several vendors.
- Qualified makers: Unknown
- Concentration: Fragmented; several global vendors, none dominant for data center cooling (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Belimo Holding AG | Switzerland | SIX:BEAN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists BELIMO Holding AG/ADR (CIK 2109234); not verified as this company)) | unknown | keep_flagged | Leading global HVAC actuator/valve maker |  |
| Danfoss A/S | Denmark | private | unknown | not_checked |  |  |
| Zhejiang Sanhua Intelligent Controls | China | SZSE:002050 / HKEX:2050 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Zhejiang Sanhua Intelligent Controls Co., Ltd./ADR (CIK 2076398); not verified as this company)) | unknown | keep_flagged |  |  |
| Parker Hannifin (Sporlan division) | US | NYSE:PH | unknown | keep_flagged |  |  |
| Emerson Electric (Copeland/Final Control) | US | NYSE:EMR | unknown | keep |  |  |
| Mueller Industries | US | NYSE:MLI | unknown | keep |  |  |
| Honeywell International | US | Nasdaq:HON | unknown | keep_flagged |  |  |
| Badger Meter | US | NYSE:BMI | unknown | keep_flagged |  |  |
| Flowserve | US | NYSE:FLS | unknown | keep_flagged |  |  |
| Saginomiya Seisakusho | Japan | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Zhejiang Dunan / Fujikoki / Johnson Controls / Siemens / Sensata |  | unknown | unknown | not_checked |  |  |

### L2 Variable frequency drives and motor controls (`vfd`)

- Content per parent: 1 per motor or shared.
- Constraint: Power semiconductors; usually adequate.
- Substitution: EC motors, soft starters.
- Qualified makers: Unknown; roughly 10 global drive makers are plausibly qualified for hyperscale cooling.
- Concentration: Moderately concentrated among about 10 global automation groups (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Rockwell Automation | US | NYSE:ROK | unknown | keep |  |  |
| Franklin Electric | US | Nasdaq:FELE | unknown | keep_flagged |  |  |
| ABB | Switzerland | SIX Swiss Exchange:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | keep_flagged |  |  |
| Siemens AG | Germany | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| Schneider Electric | France | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Eaton | Ireland/US | NYSE:ETN | unknown | keep_flagged |  |  |
| Yaskawa Electric | Japan | TSE:6506 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Fuji Electric | Japan | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Delta Electronics | Taiwan | TWSE:2308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shenzhen Inovance Technology | China | SZSE:300124 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shenzhen INVT Electric | China | SZSE:002334 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| LS Electric | South Korea | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| WEG | Brazil | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Nidec | Japan | TSE:6594 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Danfoss Drives | Denmark | private | unknown | not_checked |  |  |
| Hitachi | Japan | TSE:6501 (no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US equity line) | unknown | keep_flagged |  |  |
| Toshiba (Schneider Toshiba Inverter) | Japan | private | unknown | not_checked |  |  |
| Hope Wind / Sinee / Hiconics (China) | China | unknown | unknown | not_checked |  |  |
| Leonardo DRS | US | Nasdaq:DRS | unknown | drop |  |  |
| American Superconductor (AMSC) | US | Nasdaq:AMSC | unknown | drop |  |  |
| Johnson Controls / Trane / Carrier (embedded chiller drives) | US | public | unknown | drop |  |  |

### L3 Aluminium brazing sheet, fin stock and header material (`brazing-sheet-fin`)

- Content per parent: Largest weight fraction of a microchannel coil (unknown share).
- Constraint: Few rolling mills make thin clad brazing sheet; qualification time; Section 232 aluminium tariffs and Midwest premium.
- Substitution: Pre-clad fins vs flux-coated; copper coils.
- Qualified makers: Unknown
- Concentration: Unknown; a handful of rolled-product makers named, no share data.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elval Halcor (Cenergy Holdings) | Greece | parent CENER (listings unpaired: Euronext Brussels / Athens) | unknown | keep_flagged |  |  |
| Gränges AB | Sweden | listing not verified (research names Nasdaq Stockholm); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Kibar Americas / Assan Aluminyum (Kibar Holding) |  | private | unknown | not_checked |  |  |
| Constellium SE | France | NYSE:CSTM | unknown | keep_flagged |  |  |
| UACJ Corp |  | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Kobe Steel |  | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Chalco (Aluminum Corp of China) |  | state_owned | unknown | not_checked |  |  |
| Novelis Inc. |  | not an investable equity (equity not listed (no ticker in SEC company_tickers_exchange.json; latest listing filing RW 0001193125-24-234460, 2024-10-08)); parent NSE:HINDALCO | unknown | drop |  |  |

### L3 Copper tube, copper plate and refrigeration-grade copper (`copper-tube`)

- Content per parent: Large by weight in copper-coil units.
- Constraint: Copper price and US tariffs; metal pass-through.
- Substitution: Aluminium microchannel.
- Qualified makers: unknown
- Concentration: Unknown; fragmented across US, European, Japanese, Korean and Chinese fabricators

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mueller Industries |  | NYSE:MLI | unknown | not_checked |  |  |
| Jungwoo-Mueller (South Korean JV of Mueller) | South Korea | subsidiary | unknown | not_checked |  |  |
| Berkshire Hathaway (Cerro Flow Products, Wolverine-type Plumbing & Refrigeration group) |  | NYSE:BRK-B / NYSE:BRK-A | unknown | not_checked |  |  |
| Wieland-Werke AG | Germany | private | unknown | not_checked |  |  |
| KME | Germany/Italy | private | unknown | not_checked |  |  |
| Luvata (owned by Mitsubishi Materials) | Finland/UK/Japan | subsidiary | unknown | not_checked |  |  |
| Golden Dragon Precise Copper Tube Group | China | unknown | unknown | not_checked |  |  |
| Zhejiang Hailiang Co. (Hailiang Group) | China | SZSE:002203 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Kobe Steel (Kobelco and Materials Copper Tube) | Japan | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Poongsan Corp | South Korea | KRX:103140 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Wolverine Tube | US | private | unknown | not_checked |  |  |
| UACJ Corp | Japan | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| ElvalHalcor (Halcor copper tube) | Greece | Athens:ELHA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Cenergy Holdings | Greece | CENER (listings unpaired: Euronext Brussels / Athens); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | not_checked |  |  |

### L3 Aluminium multi-port extruded (MPE) flat tube (`multiport-tube`)

- Content per parent: Core flow element of each coil slab.
- Constraint: Specialised extrusion dies and presses; few makers outside Asia and auto suppliers.
- Substitution: Copper tube.
- Qualified makers: unknown
- Concentration: Unknown. Evidence limited to a handful of snippets; global MPE tube makers likely concentrated in China, Europe and Japan but not quantified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hydro (Norsk Hydro ASA) | Norway | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown | keep_flagged | [note kept private] |  |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) | China | SZSE:002540 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | [note kept private] |  |
| Kaltra GmbH | Austria | private | unknown | not_checked | private; customer of tubes |  |
| Shandong Wanchuang Metal Technology | China | private | unknown | not_checked | private Chinese maker |  |
| Shandong Sunshine Aluminium (Yangguang) | China | unknown | unknown | not_checked |  |  |
| Zhejiang Hailiang (Hailiang Co.) | China | SZSE:002203 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop | unverified |  |
| Chalco (Aluminum Corp of China) | China | SSE:601600 / HKEX:2600 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists ALUMINUM CORP OF CHINA LTD (CIK 1161611); not verified as this company)) | unknown | drop |  |  |

### L3 Sintered NdFeB permanent magnets and rare earths (`ndfeb-magnets`)

- Content per parent: Unknown.
- Constraint: China concentration, export controls.
- Substitution: Induction or ferrite motors.
- Qualified makers: Unknown for chiller grade; roughly 4-6 non-China producers at scale.
- Concentration: China dominates sintered NdFeB and Dy/Tb; ex-China makers (Japan, VAC) are established but small, and new US and EU plants are only starting.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | US leader being built; 10X Northlake target | supply_agreement US Department of War (DoW) 2025-10 |
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | keep | Early ex-China integrated mine-to-magnet |  |
| Arnold Magnetic Technologies (Compass Diversified) | US | parent NYSE:CODI | unknown | keep | Processor of non-China sourced magnets incl. SmCo |  |
| Neo Performance Materials | Canada/Estonia | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  | award EU Innovation Fund 2026-10-20 up to EUR 126 million |
| Energy Fuels Inc. | US | NYSE American:UUUU | unknown | keep_flagged |  |  |
| Vacuumschmelze (VAC) | Germany | private | unknown | not_checked |  |  |
| JL Mag Rare-Earth | China | listing not verified (research names SZSE / HKEX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Ningbo Yunsheng | China | listing not verified (research names SSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Zhong Ke San Huan | China | listing not verified (research names SZSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Evolution Metals & Technologies Corp. | US | Nasdaq:EMAT | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | not_checked |  |  |
| Proterial | Japan | private | unknown | not_checked |  |  |
| TDK Corporation | Japan | TSE:6762 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |

### L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers (`power-semis-sic-igbt`)

- Constraint: Not researched here; Garrett cites ultra-high-switching-frequency inverters.
- Substitution: Silicon IGBT instead of SiC MOSFET (High for lower-speed motors. SiC is needed only for very high switching frequency, so the bearing amplifier or very high-speed motor is the case where silicon is hard to use.); Discrete MOSFETs or IGBTs in place of integrated modules (Medium; possible at lower power with more board and thermal work.); GaN devices for the low-voltage bearing amplifier stage (Medium; Navitas and Power Integrations are developing GaN, but it is less proven at 400 V and above.); Different compressor (oil-lubricated bearings, grid-speed drives) that removes the high-frequency inverter (Medium; this is a system change that gives up oil-free efficiency.)
- Qualified makers: Unknown; at least 15 module makers identified, 6 or more in each of Japan, China, Europe and the US.
- Concentration: Top 10 IGBT module makers about 85% and top 10 SiC module makers about 87% of the 2025 market (report snippet, hypothesis). Infineon leads with over 12% of EV power modules.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Infineon Technologies | Germany | XETRA:IFX (no current SEC reports (SEC reporting terminated 2010-08-06, 15F-12B 0000950123-10-073750); no verified US equity line) | unknown | not_checked | Leader in IGBT modules and overall power semiconductors |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Fuji Electric | Japan | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Semikron Danfoss | Germany/Denmark | private | unknown | not_checked | Major industrial module maker |  |
| STMicroelectronics | Switzerland/Italy/France | NYSE:STM; also listed on Euronext Paris (symbol there not recorded) | unknown | not_checked |  |  |
| onsemi | US | Nasdaq:ON | unknown | not_checked |  |  |
| Vishay Intertechnology | US | NYSE:VSH | unknown | keep | Small module player; power modules are a minor part of the Diodes business |  |
| Littelfuse (IXYS) | US | Nasdaq:LFUS | unknown | not_checked |  |  |
| Alpha & Omega Semiconductor | US (fabs in Oregon, China) | Nasdaq:AOSL | unknown | not_checked |  |  |
| Wolfspeed | US | NYSE:WOLF | unknown | not_checked |  |  |
| ROHM | Japan | TSE:6963 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| StarPower Semiconductor (斯达半导体) | China | SSE:603290 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Macmic Science & Technology (宏微科技) | China | SSE STAR:688711 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| BYD Semiconductor | China | subsidiary | unknown | keep_flagged |  |  |
| Zhuzhou CRRC Times Electric / Times Semiconductor | China | subsidiary | unknown | keep_flagged |  |  |
| Hangzhou Silan Microelectronics | China | SSE:600460 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Toshiba Electronic Devices & Storage | Japan | private | unknown | not_checked |  |  |
| Sanken Electric | Japan | TSE:6707 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Microchip Technology | US | Nasdaq:MCHP | unknown | keep_flagged |  |  |
| Texas Instruments | US | Nasdaq:TXN | unknown | drop |  |  |
| Power Integrations | US | Nasdaq:POWI | unknown | drop |  |  |

### L3 High-speed impeller machining and rotor balancing equipment (`precision-machining-balancing`)

- Constraint: Not researched; no sources.
- Substitution: Cast or forged impellers finished on 3-axis or 4-axis machines, or contract machining shops (Contract machining is a feasible way to avoid buying machines; castings are less accurate and rarely used for high-speed compressors.); Additive manufacturing of impellers (Emerging, limited for high-speed titanium or aluminium wheels.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Schenck RoTec (Duerr Group) | Germany | parent XETRA:DUE | unknown | keep_flagged | global leader per its own materials |  |
| Hofmann (American Hofmann / Hofmann Intelligent Balancing Systems) | Germany/US | private | unknown | not_checked |  |  |
| CIMAT (Ascential Technologies) | UK | private | unknown | not_checked |  |  |
| Shanghai Jianping and MBS Balance System | China | unknown | unknown | not_checked |  |  |
| Starrag Group | Switzerland | SIX:STGN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| DMG Mori Co. | Japan | TSE:6141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Makino Milling Machine | Japan | TSE:6135 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Okuma Corp | Japan | TSE:6103 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Hurco Companies | US | Nasdaq:HURC | unknown | drop |  |  |
| Hyundai WIA | Korea | KRX:011210 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Tongtai Machine & Tool | Taiwan | TWSE:4526 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L3 High-speed rotor balancing, automatic winding and motor test equipment (`rotor-balancing-winding-equipment`)

- Constraint: SKF cites automatic winding in MBx; makers and lead times not found.
- Substitution: Manual or semi-automatic winding and in-house or contract balancing (Feasible at low chiller volumes (Turbocor-type motors are low volume); poor consistency at scale.); General-purpose servo-driven winding cells from automation integrators (Partly feasible.)
- Qualified makers: unknown
- Concentration: Winding machinery looks concentrated in a handful of Japanese, German and Italian specialists (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nittoku Co., Ltd. | Japan | TSE:6145 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Aumann AG | Germany | XETRA:AAG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Duerr AG (Schenck RoTec balancing machines) | Germany | XETRA:DUE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Marsilli S.p.A. | Italy | private | unknown | not_checked |  |  |
| Odawara Engineering / Odawara Automation | Japan / USA | private | unknown | not_checked |  |  |
| Tecnomatic, Statomat, Jovil, Hofmann, Balance Systems, Kokusai Keisokuki, Chinese balancer makers |  | unknown | unknown | not_checked |  |  |
| Shimadzu Corporation | Japan | TSE:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown | drop |  |  |
| Ono Sokki Co., Ltd. | Japan | TSE:6858 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Meidensha Corporation | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Chroma ATE Inc. | Taiwan | TWSE:2360 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Hioki E.E. Corporation | Japan | TSE:6866 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings (`rotor-sleeve-sensors`)

- Constraint: Not researched; SKF's announcement mentions ceramic technologies.
- Substitution: Inconel sleeve vs carbon-fibre sleeve (design choice between the two) (Both used; switching requires a rotor redesign); Refrigerant-lubricated ceramic ball bearings (e.g. YORK-described alternative) or Copeland's mechanical Aero-lift bearings avoid magnetic bearings and so this whole part (Already commercial for some chiller compressors)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AB SKF (S2M magnetic bearing unit) |  | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Danfoss Turbocor |  | private | unknown | not_checked |  |  |
| Mecos (Switzerland) |  | private | unknown | not_checked |  |  |
| Calnetix Technologies |  | private | unknown | not_checked |  |  |
| Waukesha Bearings (Dover) |  | parent NYSE:DOV | unknown | drop |  |  |

### L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (`thin-gauge-electrical-steel`)

- Constraint: Not researched; low-loss thin laminations are needed for 500 Hz+ electrical frequency, but no shortage evidence found.
- Substitution: Standard 0.35 mm / 0.50 mm NO silicon steel with lower frequency or larger motor (accept higher core loss) (High; widely available but gives lower efficiency/more heat at high frequency); 0.20-0.27 mm high-grade NO steel from large integrated mills (Baosteel, POSCO, Nippon Steel, JFE, thyssenkrupp, Cliffs, ArcelorMittal) (High; many qualified makers); Amorphous / nanocrystalline cores (Medium-low for rotating machines (brittle, hard to laminate, lower saturation flux density); used in some high-frequency motor prototypes. Yunlu says amorphous motors are a growth application (Everbright report snippet).); Cobalt-iron (Hiperco type) and soft magnetic composites (Technically feasible for highest speed, but costly; not researched)
- Qualified makers: unknown
- Concentration: Thin-gauge (under 0.15 mm) electrical steel looks concentrated in a few specialists (Nippon Kinzoku group claimed sole Japanese maker below 0.10 mm; Baosteel, Shagang, thyssenkrupp, JFE, Nippon Steel) while amorphous ribbon is concentrated in Proterial/Metglas, Yunlu, AT&M and Vacuumschmelze. Counts of qualified makers not verified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Kinzoku Co., Ltd. (with subsidiary Nikkin Electromagnetic) | Japan | TSE:5491 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | niche specialist in the thinnest gauges; most relevant public find for this node |  |
| Qingdao Yunlu Advanced Materials Technology Co. | China | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | claimed world's largest amorphous strip maker (unverified research-report claim) |  |
| Proterial, Ltd. (Metglas Inc., Conway SC) | Japan / US / India | private | unknown | not_checked |  |  |
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | not_checked |  |  |
| ArcelorMittal | Luxembourg | NYSE:MT; also listed on Euronext (symbol there not recorded) | unknown | not_checked |  |  |
| POSCO Holdings | South Korea | NYSE:PKX; also listed on KRX (symbol there not recorded) | unknown | not_checked |  |  |
| Baosteel (Baoshan Iron & Steel) | China | Shanghai:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shagang (Jiangsu Shagang) | China | private | unknown | not_checked |  |  |
| Worthington Steel | US | NYSE:WS | unknown | not_checked |  |  |
| Nippon Steel, JFE Steel, thyssenkrupp Electrical Steel, Aperam, Tata Steel, Vacuumschmelze (private) |  | unknown | unknown | not_checked |  |  |
| Advanced Technology & Materials Co. (Antaike / AT&M) | China | Shenzhen:000969 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux (`cab-brazing-furnaces`)

- Content per parent: One furnace line supports many coils per day.
- Constraint: Furnace lead time 12 months or more (unverified).
- Substitution: Mechanical expanded copper coils.
- Qualified makers: unknown
- Concentration: Few identified CAB line makers (SECO/WARWICK, Abbott, plus unidentified Chinese makers); flux dominated by branded Nocolok from Solvay; unverified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | One of the most experienced CAB makers (300+ systems); US and China subsidiaries |  |
| Abbott Furnace Company | USA | private | unknown | not_checked |  |  |
| Solvay (Nocolok brand flux) | Belgium | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown | keep_flagged |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |

### L4 Cladding hot-roll bonding and thin-gauge cold rolling mills (`cladding-rolling-mills`)

- Constraint: Not researched
- Substitution: Bare fin stock plus brazing filler/ cladded tubes or paste; or copper-tube/aluminium-fin coils (see fin-tube-coils) (Partial. Copper-tube coils avoid brazing sheet but are heavier and costlier; filler-clad tube is possible for some designs.)
- Qualified makers: unknown
- Concentration: Few thin-gauge clad mills worldwide (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Granges AB |  | Nasdaq Stockholm:GRNG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Novelis Inc. (incl. ex-Aleris Duffel) |  | not an investable equity (equity not listed (no ticker in SEC company_tickers_exchange.json; latest listing filing RW 0001193125-24-234460, 2024-10-08)); parent NSE:HINDALCO | unknown | not_checked |  |  |
| UACJ Corporation |  | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Kobe Steel |  | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Norsk Hydro ASA |  | Oslo:NHY (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Henan Mingtai Aluminum |  | SSE:601677 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Elval Halcor (Cenergy Holdings) |  | parent CENER (listings unpaired: Euronext Brussels / Athens) | unknown | keep_flagged |  |  |
| Assan Aluminyum |  | private | unknown | not_checked |  |  |
| SMS group (mill builder) |  | private | unknown | not_checked |  |  |
| Primetals Technologies |  | parent TSE:7011 | unknown | keep_flagged |  |  |
| Danieli & C. |  | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Achenbach Buschhutten |  | private | unknown | not_checked |  |  |
| Constellium SE |  | NYSE:CSTM | unknown | drop |  |  |
| Jiangsu Dingsheng New Materials |  | SSE:603876 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) (`cold-rolling-mills-thin-strip`)

- Constraint: Not researched; capex-heavy (JFE tripling Kurashiki, Cliffs $200M Butler), lead times not found.
- Substitution: Amorphous or nanocrystalline ribbon (cast directly, no cold rolling) (Partial; already used in some transformers and high-frequency motors, more costly.); Retrofit existing mills (Feasible only for NOES, not for thin GOES.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Andritz AG (Andritz Metals) |  | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Danieli & C. |  | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Primetals Technologies (Mitsubishi Heavy Industries) |  | subsidiary | unknown | not_checked |  |  |
| SMS group |  | private | unknown | not_checked |  |  |
| Fives Group |  | private | unknown | not_checked |  |  |
| CITIC Heavy Industries |  | SSE:601608 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| China First Heavy Industries |  | SSE:601106 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Tenova (Techint) |  | private | unknown | not_checked |  |  |

### L4 Dysprosium and terbium oxides/metal (heavy rare earths) (`heavy-rare-earths-dy-tb`)

- Constraint: Ex-China Dy and Tb oxide priced about 16x China levels in Q3 2026 (Benchmark, hypothesis); China export controls; needed for high-temperature coercivity.
- Substitution: Grain-boundary diffusion to cut Dy/Tb content per magnet (Already widely used; reduces but does not eliminate heavy REE need); Heavy-REE-free or Ce/La-substituted NdFeB grades, ferrite or SmCo magnets, or induction/reluctance motor designs for chiller compressors (Possible with lower temperature margin or efficiency; SmCo has its own Sm supply issue; compressor makers need redesign and requalification); Recycled Dy/Tb from magnet swarf and scrap (Early commercial-sample stage (USA Rare Earth, Energy Fuels, Evolution Metals); small volumes)
- Qualified makers: Ex-China: about 1 scaled (Lynas) plus pilot-scale Energy Fuels and USA Rare Earth; roughly 4-6 by 2028 if projects deliver.
- Concentration: China about 99% of Dy/Tb oxide output in 2025 (trade press, hypothesis). Ex-China separated supply essentially Lynas, with Energy Fuels pilot, MP Materials starting end 2026 and developers behind.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Largest ex-China heavy REE separator | supply_agreement JARE (Japan Australia Rare Earths) 2026-03 |
| Energy Fuels Inc. | US | NYSE American:UUUU | unknown | keep_flagged | US heavy REE separator, pilot | award US Office of Strategic Capital 2026 |
| USA Rare Earth, Inc. (incl. Serra Verde, Brazil) | US/Brazil | Nasdaq:USAR | unknown | keep_flagged | Ex-China heavy REE feedstock |  |
| MP Materials Corp. | US | NYSE:MP | unknown | drop | Largest US rare earth producer; Tb/Dy not yet produced | supply_agreement US Department of War 2025-10 |
| Iluka Resources | Australia | ASX:ILU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop | Planned |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop | Chinese incumbent; China ~99% of Dy/Tb oxide per trade press |  |
| REalloys Inc. | US | Nasdaq:ALOY | unknown | drop | Development-stage |  |
| IMC Rare Earths Ltd | Brazil | not an investable equity (equity security unresolved; SEC reports not current (no periodic report on file; registered: 2026-07-28, 8-A12B 0001493152-26-034960)) | unknown | drop | Developer |  |
| NioCorp Developments | US | Nasdaq:NB; also listed on TSX (symbol there not recorded) | unknown | drop | Developer |  |

### L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) (`lamination-stamping-bonding-tooling`)

- Constraint: Not researched; Park-Ohio (PKOH) says electrical steel is a strong demand end market for its industrial equipment (Q3 2026 release), suggesting annealing/heating equipment demand, but its relevance to thin-gauge motor laminations is unconfirmed.
- Substitution: Laser or etch cutting instead of stamping (low volume, ultra-thin gauge) (Feasible for prototypes and low volume; slower and costlier per part); Amorphous/nanocrystalline or soft magnetic composite cores instead of stacked laminations (Niche; brittle ribbon is hard to form, SMC has higher loss); Vertical integration: motor maker stamps in-house (Common among large motor makers; so stampers are not a hard bottleneck)
- Qualified makers: unknown
- Concentration: Reported to be concentrated at the top (Mitsui High-tec 40-60%+ of automotive motor cores, unverified); chiller-motor share unknown.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Worthington Steel |  | NYSE:WS | unknown | keep |  |  |
| Sitem Group (Worthington Steel 52% JV) |  | subsidiary | unknown | keep |  |  |
| Mitsui High-tec | Japan | TSE:6966 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Widely reported market leader in motor cores (claims of 40% to 60%+, unverified) |  |
| Compass Diversified (Arnold Magnetic Technologies, Precision Strip and Foil) |  | NYSE:CODI | unknown | not_checked |  |  |
| Tempel Steel |  | private | unknown | not_checked |  |  |
| Kienle+Spiess | Germany | private | unknown | not_checked |  |  |
| Feintool (fine blanking and lamination stamping) | Switzerland | unknown | unknown | not_checked |  |  |
| Chinese lamination makers (e.g. Weite, Jinfan; listing not verified) | China | unknown | unknown | not_checked |  |  |
| Schuler (Andritz) |  | subsidiary | unknown | keep_flagged |  |  |
| Bruderer (Switzerland, private), Aida Engineering (TSE:6118), Komatsu Industries (Komatsu TSE:6301), Amada (TSE:6113) |  | unknown | unknown | not_checked |  |  |
| Park-Ohio Holdings (Ajax TOCCO induction heating) |  | Nasdaq:PKOH | unknown | drop |  |  |

### L4 Helium leak testing, skiving and microchannel machining equipment (`leak-test-skiving`)

- Content per parent: Unknown.
- Constraint: Modine adding e-coat line itself, suggests available equipment.
- Substitution: Pressure decay testing.
- Qualified makers: unknown
- Concentration: Leak detectors dominated by a few vacuum specialists (INFICON, Leybold/Atlas Copco, Pfeiffer/Busch); skiving equipment makers not identified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| INFICON Holding AG | Switzerland | SIX Swiss Exchange:IFCN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Inficon Holding AG/ADR (CIK 2035057); not verified as this company)) | unknown | keep_flagged | Leading specialist leak-detection maker; share and revenue materiality not found |  |
| Atlas Copco AB (Leybold, Edwards) | Sweden | Nasdaq Stockholm:ATCO-A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Pfeiffer Vacuum (Busch Group) | Germany | private | unknown | not_checked |  |  |
| Hurco Companies | US | Nasdaq:HURC | unknown | drop |  |  |

### L4 Strip casters, jet mills, vacuum sintering furnaces (`magnet-furnaces-strip-caster`)

- Constraint: Few non-Chinese makers; ULVAC Japan capped near 12 melting furnaces a year; some non-Chinese plants reportedly still use Chinese equipment (snippets).
- Substitution: Buy Chinese-made strip casters, jet mills and furnaces (Cheapest and most available, and reportedly used even by some non-Chinese plants, but export-control risk and customer or government exclusion rules limit it.); Alternative magnet routes (bonded magnets, hot-deformed, ferrite or rare-earth-free motors) that avoid sintering lines (Partial; lower performance, so only for some motors.); Recycling routes (HPMS hydrogen processing of scrap) skipping strip casting (Early scale only; still needs jet mill and sintering furnaces.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep | Best-known ex-China supplier | equipment supply (via ULVAC Korea, subsidiary) Evolution Metals & Technologies (Nasdaq:EMAT) 2026-05-13 $3.8M outstanding at 2026-09-30 |
| SECO/WARWICK S.A. (Retech) | Poland | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| AMG Critical Materials (ALD Vacuum Technologies) |  | subsidiary | unknown | keep_flagged |  |  |
| Hosokawa Micron Corporation (Hosokawa Alpine jet mills) | Japan | TSE:6277 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Consarc (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| Gasbarre Technologies |  | private | unknown | not_checked |  |  |
| Shenyang Guangtai Vacuum Technology | China | unknown | unknown | not_checked |  |  |

### L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet (`mpe-billet-3003`)

- Constraint: Standard aluminium billet from remelters and primary producers; no shortage evidence found.
- Substitution: Direct use of 1xxx/6063 standard extrusion billet instead of modified 3003 (Partial; changes brazing and corrosion behaviour, needs re-qualification.); Copper tube and aluminium-fin coils instead of microchannel aluminium coils (Possible but heavier, costlier and copper-linked; avoids billet altogether.)
- Qualified makers: unknown
- Concentration: Fragmented; many smelters and remelters cast billet; tube makers often cast in-house.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hydro (Norsk Hydro ASA) |  | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown | keep_flagged |  |  |
| Chalco (Aluminum Corp of China) |  | SSE:601600 / HKEX:2600 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists ALUMINUM CORP OF CHINA LTD (CIK 1161611); not verified as this company)) | unknown | not_checked |  |  |
| Constellium SE |  | NYSE:CSTM | unknown | keep |  |  |
| Alcoa Corp |  | NYSE:AA | unknown | keep_flagged |  |  |
| Century Aluminum |  | Nasdaq:CENX | unknown | keep_flagged |  |  |
| Kaiser Aluminum |  | Nasdaq:KALU | unknown | keep_flagged |  |  |
| Hindalco Industries |  | NSE:HINDALCO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Nanshan Aluminium |  | SSE:600219 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Yunnan Aluminium |  | SZSE:000807 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| China Hongqiao Group |  | HKEX:1378 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Press Metal Aluminium |  | Bursa Malaysia:PMETAL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Metlen Energy & Metals |  | MTLN (listings unpaired: LSE / Athens); SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Metlen Energy & Metals PLC/ADR (CIK 2090231); not verified as this company) | unknown | keep_flagged |  |  |
| UACJ Corporation |  | TSE:5741 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Jiangsu Asia-Pacific Light Alloy Technology (Yatai) |  | SZSE:002540 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Novelis |  | parent NSE:HINDALCO | unknown | drop |  |  |

### L4 Multi-port (porthole) extrusion presses and precision dies (`mpe-extrusion-presses-dies`)

- Constraint: Only datapoint: a Chinese maker uses an Italian Danieli horizontal press. Other press builders (e.g. SMS, UBE, Presezzi) and die shops are my own recall, not sourced; lead times not found.
- Substitution: Conventional (non-porthole) or indirect presses, or folded/welded multi-port tube (e.g. brazed-insert or roll-formed tube) (Folded/welded tube is used for some heat exchanger tubes but extruded MPE is the standard for microchannel coils; patents describe alternative routes such as joining two extruded halves in the die (US8191393). Feasibility for dry-cooler scale is uncertain.); Fin-and-tube copper coils (separate node fin-tube-coils) (Demand-side substitute for the whole microchannel coil; not a substitute for the press itself.)
- Qualified makers: unknown
- Concentration: unknown; press building appears concentrated among a handful of Italian, German, Japanese and Chinese builders (my recall, only Danieli and Presezzi confirmed by search results)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danieli & C. Officine Meccaniche S.p.A. (Danieli Breda) | Italy | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | leading Western press builder; no MPE-specific order found for 2025-2026 |  |
| SMS group GmbH | Germany | private | unknown | not_checked |  |  |
| Presezzi Extrusion S.p.A. | Italy | private | unknown | not_checked |  |  |
| UBE Machinery Corporation, Ltd. | Japan | private | unknown | not_checked | Japanese press builder, no source found |  |
| UACJ Corporation (tube maker, die know-how holder) | Japan | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12) | unknown | keep_flagged |  |  |
| Taiyuan Heavy Industry Co., Ltd. | China | Shanghai:600169 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L4 NdPr metal and strip-cast alloy (`ndpr-metal-alloy`)

- Constraint: Ex-China metallisation scarce; USAR LCM and MP, Neo are building it.
- Substitution: Ferrite magnets (Possible for some fans and pumps but with a large size and efficiency penalty. Not suitable for high-efficiency magnetic-bearing compressor motors.); Induction or switched-reluctance motors without magnets (Feasible for fans and pumps at lower efficiency. Magnetic-bearing chillers largely rely on PM motors.); Iron-nitride or other rare-earth-free magnets (Niron and others) (Early commercial stage, not at scale before 2030.); Buying alloy or magnets directly from China, or using recycled magnet swarf (China supply is the incumbent route but is export-control exposed. Recycling is small (USAR reports NdPr from recycled magnets).)
- Qualified makers: unknown
- Concentration: China holds roughly 84% of NdPr separation (hypothesis) and a similar or larger share of metal and alloy. Ex-China metal is made by MP Materials, Less Common Metals (USAR), Energy Fuels' Korean plant and small newcomers.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | US | NYSE:MP | unknown | keep | Largest ex-China integrated NdPr maker. Metal sold under long-term GM supply agr |  |
| Energy Fuels Inc. (Korean Metals Plant via acquired Australian Strategic Materials) | US/Canada, plant in South Korea | NYSE American:UUUU | unknown | not_checked | Newly entered metal maker |  |
| Less Common Metals Ltd (UK) | UK | parent Nasdaq:USAR | unknown | keep | Longest-established ex-China metal and strip-cast alloy maker, in Ellesmere Port |  |
| ReAlloys Inc. | US (Euclid, Ohio) and Canada (Saskatchewan Research Council off-take) | Nasdaq:ALOY | unknown | keep_flagged | Small, newly active |  |
| Neo Performance Materials | Canada, plants in Estonia, China, Thailand | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Hypothesis only |  |
| Chinese metal and alloy makers (China Northern Rare Earth SSE:600111, Shenghe SSE:600392, China Rare Earth Resources SZSE:000831, Xiamen Tungsten SSE:600549, Ganzhou/Baotou smelters; magnet makers JL Mag, Zhong Ke San Huan, Ningbo Yunsheng with in-house alloy) | China | public | unknown | not_checked | Dominant |  |
| Vulcan Elements, Ucore, Aclara, Arafura, Saskatchewan Research Council, IREL |  | unknown | unknown | not_checked | Planned |  |
| Solvay (La Rochelle) and Shin-Etsu, Proterial, Sumitomo Metal Mining, TDK and others | France, Japan | public | unknown | drop | Mostly captive consumers |  |

### L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon (`rapid-solidification-ribbon-casting`)

- Constraint: Not researched; casting lines are largely proprietary and built in-house by Metglas, Yunlu, AT&M, Vacuumschmelze.
- Substitution: Grain-oriented or thin-gauge silicon steel (0.1 mm non-oriented) for motors and transformers (Feasible; cheaper and available but higher core loss at high frequency); Ferrite or powder cores for high-frequency inductors (Feasible for lower power; lower saturation flux)
- Qualified makers: unknown
- Concentration: Few makers; Metglas dominates outside China, Chinese firms (Yunlu, AT&M and others) dominate domestically (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Proterial, Ltd. (Metglas Inc., Conway SC) | Japan/US | private | unknown | not_checked |  |  |
| Qingdao Yunlu Advanced Materials Technology Co. | China | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Advanced Technology & Materials Co. (AT&M / Antai Technology) | China | Shenzhen:000969 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Vacuumschmelze (VAC) | Germany | private | unknown | not_checked |  |  |
| Zhaojing Science and Technology | China | unknown | unknown | not_checked |  |  |
| Jiangsu Guoneng Alloy Technology | China | unknown | unknown | not_checked |  |  |
| Henan Zhongyue Amorphous | China | unknown | unknown | not_checked |  |  |

### L4 Rotor retention sleeves and magnet coatings (`rotor-sleeve`)

- Constraint: Not researched.
- Substitution: Inconel or titanium metal sleeve instead of carbon fibre (Proven and used, but higher eddy-current loss and weight; carbon fibre preferred above roughly 100 m/s surface speed); Interior-magnet (buried) rotor designs that need no surface sleeve (Feasible at lower speeds; limited at very high speed)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danfoss Turbocor (Danfoss A/S) |  | private | unknown | not_checked |  |  |
| Toray Industries | Japan | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Teijin (Tenax) | Japan | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Hexcel | US | NYSE:HXL | unknown | drop |  |  |
| Carpenter Technology | US | NYSE:CRS | unknown | drop |  |  |

### L4 Samarium and cobalt for SmCo (`samarium-cobalt`)

- Constraint: Not researched.
- Substitution: Sintered NdFeB with dysprosium/terbium for temperature (the parent node) (Good to about 180-200 C but needs heavy rare earths, also export-controlled; the usual chiller-rotor choice); Rotor cooling or other motor types (induction, switched-reluctance, ferrite; iron-nitride early stage) (Feasible but loses efficiency/power density)
- Qualified makers: Unknown
- Concentration: Non-China SmCo supply is a handful of mostly private specialists (Arnold, VAC, Electron Energy) plus Japanese conglomerates; China holds most volume and nearly all samarium metal.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Arnold Magnetic Technologies (RECOMA SmCo) |  | parent NYSE:CODI | unknown | keep |  |  |
| Vacuumschmelze (VAC) | Germany | private | unknown | not_checked |  |  |
| Electron Energy Corporation | US | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | keep_flagged |  |  |
| TDK Corporation | Japan | TSE:6762 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Proterial Ltd (ex-Hitachi Metals) | Japan | private | unknown | not_checked |  |  |
| Daido Steel (Daido Electronics) | Japan | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Zhong Ke San Huan | China | SZSE:000970 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Ningbo Yunsheng | China | SSE:600366 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Yantai Zhenghai Magnetic Material | China | SZSE:300224 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Chengdu Galaxy Magnets | China | SZSE:300127 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| USA Rare Earth (Less Common Metals) - samarium metal/alloy feed |  | Nasdaq:USAR | unknown | drop |  |  |

### L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube (`zinc-arc-spray`)

- Constraint: Kaltra 2026 release mentions sacrificial zinc layer; suppliers of the spray equipment and zinc wire not identified.
- Substitution: Zinc-bearing brazing flux (Zn flux coating) applied before brazing (Established alternative used by some coil makers; slightly different corrosion profile.); Zinc-free long-life alloys or post-braze e-coat/polymer coatings (e.g. coil coatings) (Partial; e-coat is used on finished coils, but does not replace sacrificial protection for all uses.)
- Qualified makers: unknown
- Concentration: Process know-how is held by the tube makers; equipment and wire are commodity-like with many vendors.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (OC Oerlikon) |  | SIX Swiss Exchange:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Metallisation Ltd |  | private | unknown | not_checked |  |  |
| Thermion (private) |  | private | unknown | not_checked |  |  |
| Chinese arc spray machine makers (e.g. Shijiazhuang Xinri; private) | China | private | unknown | not_checked |  |  |
| Hydro (Norsk Hydro ASA) |  | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown | keep_flagged |  |  |
| Zinc wire suppliers (Umicore EURONEXT:UMI, Korea Zinc KRX:010130, Nyrstar private; zinc wire for thermal spray not confirmed per company) |  | public | unknown | not_checked |  |  |

### L5 CAB furnace muffle, mesh belt and nitrogen supply (`cab-furnace-components`)

- Constraint: Not researched.
- Substitution: Vacuum brazing furnaces (no flux, no nitrogen, no belt) (Feasible for some plates but slower and costlier per part. Mesh-belt CAB remains the volume route. Class hypothesis.); Batch (chamber) CAB furnaces without a mesh belt (Feasible for low-volume producers. Seco/Warwick offers a Universal CAB batch furnace. Class hypothesis.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Abbott Furnace Company | US | private | unknown | not_checked |  |  |
| Amtech Systems (BTU International) | US | Nasdaq:ASYS | unknown | drop |  |  |

### L5 Premium H13 hot-work tool steel for extrusion dies (`h13-die-steel`)

- Constraint: Not researched; assumed multiple qualified steelmakers (recall: Uddeholm, voestalpine BOHLER, Daido), unsourced.
- Substitution: Other hot-work grades (H11, H10, H21, 1.2367) or non-ESR H13 (High for lower-duty dies; premium ESR grades give longer die life for porthole dies. Hypothesis.); Coated or nitrided dies, powder-metallurgy hot-work steels (Partial; these complement rather than replace H13. Hypothesis.)
- Qualified makers: unknown
- Concentration: Premium ESR H13 appears concentrated in a few European, Japanese and US mills; hypothesis.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| voestalpine High Performance Metals (Bohler/Uddeholm) |  | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep |  |  |
| Daido Steel |  | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Carpenter Technology |  | NYSE:CRS | unknown | keep_flagged |  |  |
| Universal Stainless & Alloy Products |  | not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated 2025-02-03, 15-12G 0001193125-25-018936); parent Euronext Amsterdam:APAM | unknown | keep_flagged |  |  |
| Gerdau (special steels) |  | not an investable equity (equity security unresolved) | unknown | keep_flagged |  |  |
| Proterial, Ltd. (ex Hitachi Metals; Yasugi DAC grades) |  | private | unknown | not_checked |  |  |
| Crucible Industries (Nu-Die ESR) |  | private | unknown | not_checked |  |  |

### L5 Horizontal extrusion presses (10-30 MN class, multi-strand) (`mpe-extrusion-presses`)

- Constraint: Few builders (Danieli, SMS, Presezzi, UBE, Chinese builders) but no lead time or backlog data found.
- Substitution: Buy MPE tube from existing extruders (Chinese and others) instead of installing presses (Feasible near term. It moves the constraint to tube suppliers and does not remove the need for presses.); Used or refurbished presses (Partly feasible. Refurbished presses are widely traded, but thin-wall MPE needs modern controls and precision.); Alternative heat-exchanger tube (round copper or aluminium tube-fin, or stamped or formed plates) (Feasible for some designs, with a performance and cost penalty versus MPE microchannel.)
- Qualified makers: Unknown
- Concentration: Premium segment appears concentrated in a handful of European and Japanese builders, with Chinese builders serving volume. This is not quantified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danieli & C. Officine Meccaniche | Italy | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Premium European builder; map record notes a Chinese MPE maker uses a Danieli pr |  |
| SMS group (incl. Loewy) | Germany | private | unknown | not_checked |  |  |
| Presezzi Extrusion | Italy | private | unknown | not_checked |  |  |
| UBE Machinery / UBE Corporation | Japan | unknown | unknown | not_checked |  |  |
| Shibaura Machine (ex Toshiba Machine) | Japan | TSE:6104 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Taiyuan Heavy Industry (TZCO) | China | state_owned | unknown | not_checked |  |  |
| Shanghai Electric (heavy machinery) | China | SSE:601727 / HKEX:2727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| China National Heavy Machinery Research Institute | China | state_owned | unknown | not_checked |  |  |
| Xinxinke Extrusion (Chinese press builder) | China | private | unknown | not_checked |  |  |
| CITIC Heavy Industries (China First Heavy Industries) | China | SSE:601106 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |
| Bosch Rexroth (hydraulic drives for presses) | Germany | subsidiary | unknown | drop |  |  |

### L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) (`mpe-precision-dies`)

- Constraint: Die design and flow-tuning know-how is the likely choke, but no source found on die shops, prices or lead times.
- Substitution: Welded or folded tube with inserts instead of extruded MPE (Low for microchannel coils; MPE is the standard form. Own inference.); Copper-tube fin coils (Feasible but heavier, costlier and less compact; already a separate node (fin-tube-coils).)
- Qualified makers: unknown
- Concentration: Unknown. Die shops are mostly captive or small and private; no source found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hydro (Norsk Hydro) precision tubes | Norway | Oslo:NHY (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists HYDRO POWER TECHNOLOGIES, INC. (CIK 1365359); lists Hydro One Ltd (CIK 1712356); not verified as this company)) | unknown | keep_flagged |  |  |
| voestalpine High Performance Metals (Bohler/Uddeholm) | Austria | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Chalco aluminium (microchannel tube tooling library) |  | unknown | unknown | not_checked |  |  |
| HTS-alu |  | private | unknown | not_checked |  |  |
| Live Ventures (Precision Marshall) | US | Nasdaq:LIVE | unknown | not_checked |  |  |
| Carpenter Technology | US | NYSE:CRS | unknown | drop |  |  |

### L5 Separated NdPr oxide (`ndpr-oxide`)

- Constraint: China holds about 84% of separation. S&P expects ex-China NdPr output of 27 kt by 2028 (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |

### L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs (`nocolok-flux-fluoroaluminate`)

- Constraint: Solvay is the prominent branded maker; other makers (Chinese, Japanese) not identified in budget; no shortage evidence.
- Substitution: Vacuum brazing without flux (Mg-bearing filler alloy) (Feasible for some parts such as plate heat exchangers, but slower and costlier. Not used for high-volume microchannel coils.); Flux-clad or pre-fluxed brazing sheet and fluxless CAB sheet with Ni or Si-modified surfaces (Partial. Still consumes the same flux chemistry, or needs special sheet.); Other makers of equivalent KAlF4 flux (China, Japan, US) (Multiple suppliers appear to exist, so Solvay is not a sole source.)
- Qualified makers: unknown
- Concentration: Unknown. Solvay is the branded leader; other producers exist in China and likely Japan and the US, but shares were not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Solvay (Nocolok brand) | Belgium | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown | keep_flagged | Best-known branded maker |  |
| Honeywell Advanced Materials (metal brazing flux) | US | Nasdaq:HON | unknown | keep_flagged |  |  |
| Jiaozuo (Henan) cryolite and potassium cryolite producers, e.g. Do-Fluoride group | China | private | unknown | not_checked |  |  |
| Stella Chemifa | Japan | Tokyo:4109 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop |  |  |

### L5 Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces (`ree-metallization-reduction`)

- Constraint: Metallization capacity ex-China is minimal; REalloys plans ~50 tpa by Q1 2028 (management projection).
- Substitution: Buy Dy/Tb metal or alloy from Chinese metallizers (Works today but exposed to Chinese export controls; that exposure is why ex-China plants are being built.); Use less heavy rare earth (grain-boundary diffusion with Dy/Tb fluoride) or heavy-REE-free magnet grades (Still needs Dy/Tb in fluoride or metal form, so it reduces volume but not the conversion step.); Skip metal: direct reduction-diffusion or oxide routes, or recycled magnet swarf converted to alloy (Early stage. USA Rare Earth reported dysprosium from recycled magnets (July 2026 S&P headline, not opened).)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. (Korean Metals Plant via ASM) | South Korea (plant), US (parent) | NYSE American:UUUU | unknown | keep | One of few ex-China Dy/Tb metal producers |  |
| USA Rare Earth, Inc. (Less Common Metals, Cheshire UK) | UK (LCM), US (parent) | Nasdaq:USAR | unknown | keep | Commercial-scale metal and alloy producer outside Asia (S&P Global, July 2026 su |  |
| MP Materials Corp. (Independence, Fort Worth TX) | US | NYSE:MP | unknown | keep_flagged |  |  |
| REalloys Inc. (PMTCM Euclid, Ohio; SRC arrangement) | US / Canada | Nasdaq:ALOY | unknown | keep_flagged |  |  |
| LS Eco Energy (Vietnam metal plant) | Vietnam / South Korea | KOSDAQ:229640 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical (in-house metal for magnets); Proterial; Santoku; Neo Performance Materials (TSX:NEO) | Japan / Estonia | unknown | unknown | not_checked |  |  |
| Shenghe Resources | China | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Xiamen Tungsten (rare earth) | China | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| China Rare Earth Resources and Technology | China | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | not_checked |  |  |
| Other Chinese smelter-metallizers (Ganzhou/Jiangxi, Sichuan, Baotou) | China | group | unknown | not_checked |  |  |

### L5 Solvent-extraction separation circuits and extractants for heavy REE (`ree-solvent-extraction-separation`)

- Constraint: Energy Fuels and Lynas are adding heavy circuits; equipment makers and extractant suppliers not identified in my searches.
- Substitution: Magnet recycling feed (swarf, end-of-life) separated through the same SX circuits or shorter hydrometallurgical routes (Partial; still needs separation of Dy/Tb, but feed is easier. USA Rare Earth and MP (Apple) pursuing.); Ion exchange or chromatography and membrane/ionic-liquid separation (e.g. ReElement, Phoenix Tailings) (Early commercial; unproven at multi-hundred-tonne scale.); Dy/Tb-free magnet designs (grain-boundary diffusion to cut heavy REE use, ferrite or Ce-based magnets, de-rating motors) (Reduces but does not remove demand; high-temperature motors still need heavy REE.)
- Qualified makers: Roughly 1 commercial ex-China heavy separator (Lynas); 5 to 8 at pilot or build stage.
- Concentration: Chinese separators hold about 98% of heavy REE separation capacity (hypothesis); ex-China only Lynas commercial.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. |  | NYSE American:UUUU | unknown | keep | Leading US heavy REE separator by project stage; pilot only |  |
| MP Materials Corp. |  | NYSE:MP | unknown | keep | Bulk heavy separation (SXH) operating; separated Dy/Tb at pilot per trade press  |  |
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Dominant ex-China |  |
| Neo Performance Materials (Silmet, Estonia) | Canada/Estonia | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | European separator, small |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | China dominates about 98% of heavy separation (hypothesis) |  |
| Shenghe Resources Holding | China | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Chinese separator |  |
| China Rare Earth Resources and Technology | China | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Chinese heavy separator |  |
| Xiamen Tungsten (rare earth division, Jinlong Rare Earth) | China | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Chinese separator |  |
| Saskatchewan Research Council (Reealloys partner) | Canada | state_owned | unknown | not_checked | Small ex-China operator |  |
| Solvay | Belgium | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown | keep_flagged | European separator |  |
| Syensqo | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged | European separator |  |
| USA Rare Earth, Inc. |  | Nasdaq:USAR | unknown | drop | Pilot/demo stage |  |
| Iluka Resources | Australia | ASX:ILU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop | Under construction |  |
| Aclara Resources | Canada/Chile/Brazil/US | TSX:ARA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | drop | Development |  |
| NioCorp Developments |  | Nasdaq:NB | unknown | drop | Development |  |
| Ucore Rare Metals | Canada | [note kept private] | unknown | drop | Development |  |

### L5 Precision wire EDM machines for die cutting (`wire-edm-machines`)

- Constraint: Mature multi-vendor machine tool category (recall: Sodick, Makino, Fanuc, GF); unsourced.
- Substitution: Sinker EDM, or 5-axis milling/jig grinding for part of the geometry (Poor for 0.2-0.4 mm thin webs in hardened steel; wire EDM is the standard method); Chinese high-speed reciprocating wire-cut machines or Taiwanese CHMER/Excetek machines (Feasible for rough and mid-accuracy cuts; finishing precision lower); Outsourcing die cutting to a die shop that already owns the machines (High)
- Qualified makers: 5 major makers (Mitsubishi Electric, Fanuc, Sodick, Makino, GF), plus Taiwanese and Chinese tiers
- Concentration: Top 5 about 47% of revenue per one industry-report snippet (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged | Reported leader, over 15% share (industry-report snippet) |  |
| Sodick | Japan | TSE:6143 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Makino Milling Machine | Japan | TSE:6135 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Fanuc | Japan | TSE:6954 (not registered for SEC periodic reports (F-6EF 0001104659-26-117241 2026-10-20); no verified US equity line) | unknown | keep_flagged |  |  |
| GF Machining Solutions (Georg Fischer) | Switzerland | parent SIX:GF | unknown | keep_flagged |  |  |
| CHMER EDM | Taiwan | private | unknown | not_checked |  |  |
| Seibu Electric & Machinery | Japan | private | unknown | not_checked |  |  |
| Excetek Technologies | Taiwan | unknown | unknown | not_checked |  |  |

### L6 Fluoride-resistant reactors, filtration and drying/milling lines (`fluoride-reactors-dryers`)

- Constraint: Not researched; no evidence
- Substitution: Fluoropolymer (PTFE/PFA) lined steel vessels vs Hastelloy or other nickel alloy vs graphite or rubber lining (Interchangeable by service condition and temperature; all are established practice (hypothesis)); Buy flux from an existing maker instead of building plant (Not a substitute for a new flux maker)
- Qualified makers: unknown
- Concentration: Fragmented, generic chemical-process equipment; no evidence of concentration

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GMM Pfaudler Ltd | India | NSE:GMMPFAUDLR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| De Dietrich Process Systems |  | private | unknown | not_checked |  |  |
| Jiangsu Yangyang Chemical Equipments Manufacture | China | unknown | unknown | not_checked |  |  |
| Zibo Taiji Industrial Enamel | China | unknown | unknown | not_checked |  |  |

### L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks (`h13-esr-die-steel`)

- Constraint: No shortage or lead-time source found; one supplier blog (unverified) cites multi-week delays for large billets. Premium grades come from a few mills (voestalpine/Uddeholm, Bohler, Proterial, Daido, Carpenter).
- Substitution: Standard (non-remelted) vacuum-degassed H13 (High. It is common, shorter die life on thin-wall dies, and it is a fallback if premium supply is tight.); Premium proprietary hot-work grades (Uddeholm Orvar Supreme, Böhler W302 ISOBLOC, Daido DHA-WORLD / DH31-EX, Proterial DAC-MAGIC) (High. They are premium-H13 alternatives, mostly from the same mills.); Chinese 4Cr5MoSiV1 ESR (domestic mills) (High on price. Tier-1 extruders vary in acceptance.); Powder-metallurgy or higher-alloy hot-work steels, coated or nitrided dies (Medium. They cost more and are used for the hardest dies.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| voestalpine High Performance Metals (Böhler / Uddeholm) |  | Vienna:VOE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep |  |  |
| Daido Steel |  | Tokyo:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)) | unknown | keep_flagged |  |  |
| Proterial (formerly Hitachi Metals; DAC-MAGIC, SKD61) | Japan | private | unknown | not_checked |  |  |
| Aichi Steel / Sanyo Special Steel / Kobe Steel / Nippon Koshuya (Japan), Chinese ESR tool-steel mills (Fushun Special Steel, Dongbei Special Steel, Baowu special metallurgy), Erasteel (Eramet, Paris:ERA), Sidenor and Ovako-type mills in Europe |  | unknown | unknown | not_checked |  |  |
| Carpenter Technology |  | NYSE:CRS | unknown | drop |  |  |
| Gerdau (special steel segment) |  | not an investable equity (equity security unresolved) | unknown | drop |  |  |
| Live Ventures (Precision Marshall) |  | Nasdaq:LIVE | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) (`cdu`)

Claims by class: hypothesis 7 | priority high

1. **Product**: Skid or cabinet unit with brazed plate heat exchanger, redundant pumps, valves, filtration, sensors and PLC controls; roughly 100 kW to several MW per unit; treated water or glycol technology loop isolating facility water from server cold plates.
2. **Demand growth to 2030**: Not quantified from a primary source. LiquidStack's CEO says demand is 4-5x supply today (press); Modine guides Climate Solutions revenue CAGR ~27% FY22-FY27E. (Press quote and company target; no independent market-size figure verified.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown in total. CoolIT says it builds hundreds of CDUs per month; Yinlun plate-exchanger line sized for about 15,000 CDU units a year from Dec 2026 (press). (Search snippets only; not opened.) [hypothesis]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hyperscaler and NVIDIA reference-design qualification per GPU generation, UL/CE safety listing, factory acceptance test with heat load, redundancy (N+1 pumps), leak detection, cleanliness of wetted parts.; lead time Up to about one year at some vendors (press) [hypothesis]
7. **Substitutes**: Facility-level CDU versus in-rack or in-row CDU: Interchangeable by design choice; both still need a CDU. [hypothesis]; Direct facility-water cooling without a CDU: Rare; loses loop isolation and filtration. [hypothesis]; Immersion cooling with its own heat exchanger: Niche; also needs heat-exchange skids. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CDU demand is 4-5x supply and some vendors quote one-year lead times [hypothesis] <https://www.fierce-network.com/cloud/ai-boom-heats-demand-data-center-cooling-tech>
9. **Inputs (suppliers to the makers)**: Brazed plate heat exchangers (component; constrained: unknown); Circulation pumps (component; constrained: unknown); Variable frequency drives (component; constrained: unknown); Valves, sensors and controls (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]
- Import warning: cdu.substitutes[0]: no class; treated as hypothesis
- Import warning: cdu.substitutes[1]: no class; treated as hypothesis
- Import warning: cdu.substitutes[2]: no class; treated as hypothesis

### L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll) (`chillers`)

Claims by class: verified 3, hypothesis 7, unknown 1 | priority high

1. **Product**: Packaged vapor-compression chillers, roughly 100 kW to 5 MW+ per unit: air-cooled screw or scroll, air-cooled centrifugal, water-cooled centrifugal (often oil-free magnetic-bearing) and free-cooling/economizing chillers. Refrigerants R-134a, R-513A, R-1234ze, R-515B. Variable-speed drives, factory-tested at rated load, with warm-water (about 25-30C supply) versions for liquid cooling.
2. **Demand growth to 2030**: No agreed 2030 figure. Research houses put data center chillers at roughly 0.9 to 3.8 billion USD in 2026 with CAGRs of about 9% to 15% (P&S 15.3% 2026-2032; GMI 9.6% to 2035; MarketsandMarkets 9.0% 2026-2032; Asia-Pacific 17.9%). Dell'Oro cited as seeing nearly 200 GW of data center capacity added through 2030 with thermal management leading growth. (Paid market-research summaries seen only as search snippets; definitions differ and are not comparable.) [hypothesis] <https://www.marketsandmarkets.com/PressReleases/data-center-chillers.asp>
3. **Makers**: 25 makers: 5 keep, 14 keep_flagged, 6 not_checked; listed: Trane Technologies (NYSE:TT), Carrier Global (NYSE:CARR), Johnson Controls (York) (NYSE:JCI), Daikin Industries (Daikin Applied, McQuay, Airedale-rival; Smardt) (TSE:6367), Mitsubishi Electric (incl. Climaveneta / Mitsubishi Electric Hydronics & IT Cooling Systems) (TSE:6503), Mitsubishi Heavy Industries (Thermal Systems) (TSE:7011)
4. **Capacity**: Unknown. No maker discloses chiller units or tons per year. Only disclosed test capacity found: AAON's Tulsa test center handles up to a 540-ton chiller system. (No source states aggregate or per-maker output.) [unknown] <https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm>
5. **Capacity expansions**: AAON (BASX); Introduced a water-free Free Cooling Chiller platform for large-scale data center heat rejection; expanded data center products and test facility; completed [verified] <https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm>; Modine; Reorganized into a separate Data Centers segment (chillers, air handling, CDUs) and retained it as pure-play climate solutions business; completed [verified] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>; Carrier; Launched AquaEdge 30CF air-cooled centrifugal chiller aimed at data centers; completed [hypothesis] <https://www.grandviewresearch.com/industry-analysis/data-center-chillers-market-report>; Trane; Expanded Sintesis eXcellent GVAF air-cooled chiller range for industrial and data center use; completed [hypothesis] <https://www.psmarketresearch.com/market-analysis/data-center-chiller-market-report>
6. **Qualification and lead times**: Data center operators and their engineers require factory witness testing at rated load, uptime-tier design references, controls and BMS integration, low-GWP refrigerant compliance (US AIM Act, EU F-gas), AHRI 550/590 or Eurovent certification, and UL/CE listings. Large centrifugal chillers need qualified oil-free compressors and drives. Hyperscalers run their own vendor qualification, typically 6-18 months (hypothesis).; lead time Reported lead times 24-56+ weeks for large units (contractor article cited on the map, hypothesis). [hypothesis]
7. **Substitutes**: Free cooling, dry coolers and adiabatic coolers in cool climates (no compressor at all): High in cool/temperate sites; warm sites still need trim chillers. [hypothesis]; Warm-water direct-to-chip liquid cooling (30C+ supply) with dry coolers: Medium-high; cuts chiller size, but air-cooled portion of AI halls and peak hot days still need chillers. [hypothesis]; Direct expansion / CRAC units and chiller-less designs, cooling towers with water-side economizers: Medium; trade water use or efficiency. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Lead times of 24-56+ weeks for chillers reported by a contractor article (from the map record; not re-read here) [verified] <https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm>
9. **Inputs (suppliers to the makers)**: Compressors for data center chillers (centrifugal incl. oil-free magnetic-bearing, screw, scroll) (component; constrained: yes); Variable frequency drives and motor controls (component; constrained: unknown); Microchannel heat exchanger coils (component; constrained: unknown); Copper-tube aluminium-fin coils (component; constrained: unknown); Low-GWP refrigerants (chemical; constrained: unknown; terminal: Commodity chemical); EC fans and motors (component; constrained: unknown); Brazed plate and shell-and-tube evaporators (component; constrained: unknown)
10. **Expansion equipment**: Factory chiller test chambers and load banks (at rated load and ambient) (equipment; constrained: unknown)

### L1 Direct-to-chip cold plates and loop manifolds (`cold-plates`)

Claims by class: management_projection 1, hypothesis 7 | priority high

1. **Product**: Copper (C1100 or oxygen-free) or aluminium base with skived or micro-machined fins/microchannels, bonded or brazed lid, nickel plating, flatness within tens of microns at the chip interface, rated for water/propylene-glycol coolant, leak tested; sold with manifolds, hoses and quick disconnects as rack-level loops. Specific pressure and channel dimensions not verified.
2. **Demand growth to 2030**: Unknown quantified; direction strongly up. Nvidia GB200/GB300 racks and successors are liquid-cooled by design, and the market is moving from near-zero in 2023 to the default for AI racks. (No primary-source number found within budget. Trade press (TrendForce, via web search snippet) says liquid cooling adoption continues to rise with Blackwell. Supermicro 10-K describes direct-to-chip cold plate rack solutions as a core offering.) [hypothesis] <https://www.trendforce.com/presscenter/news/20250724-12653.html>
3. [note kept private]
4. **Capacity**: Unknown in aggregate. Only maker-level hints: Asia Vital Components reportedly plans >50% liquid-cooling capacity increase in 2027, mostly in Vietnam, capex NT$15-17bn, and is estimated at 40-50% of GB200/GB300 cold plate share. (From one web search summary citing a crypto/news aggregator; not opened or verified.) [hypothesis] <https://cryptobriefing.com/asia-vital-components-double-sided-cold-plates/>
5. **Capacity expansions**: Asia Vital Components (TWSE:3017); Liquid cooling capacity increase of more than 50% in 2027, mainly Vietnam; capex NT$15-17 billion planned; 2027; announced [management_projection] <https://cryptobriefing.com/asia-vital-components-double-sided-cold-plates/>
6. **Qualification and lead times**: Qualification with Nvidia (reference design / approved vendor list) and with server ODMs/OEMs (Foxconn, Quanta, Wistron/Wiwynn, Supermicro, Dell, HPE); thermal performance and flow-resistance validation per chip, 100% leak testing, coolant compatibility and corrosion testing (nickel plating), reliability cycling. Early GB200 ramp had leak and overheating problems resolved by suppliers (Tom's Hardware, snippet).; lead time Unknown; typically many months for design-in per new GPU generation (hypothesis). [hypothesis] <https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-gb200-production-ramps-up-after-suppliers-tackle-ai-server-overheating-and-liquid-cooling-leaks>
7. **Substitutes**: Two-phase direct-to-chip cold plates (Accelsius, others): Emerging; Innventure/Accelsius sells it but volumes small [hypothesis]; Immersion cooling (single/two-phase): Niche for AI racks; Nvidia reference designs are cold-plate [hypothesis]; Air cooling with large heat sinks / rear-door heat exchangers: Not feasible at GB200+ rack power densities; used only for lower-power chips and residual heat [hypothesis]; Embedded microfluidic cooling in the chip package or lid: R&D / early stage [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Copper plate, bar and refrigeration-grade copper (material; constrained: unknown); Liquid cooling quick disconnects, manifolds and hoses (component; constrained: unknown); Electroless nickel plating chemistry and lines (process; constrained: unknown; terminal: Mature surface finishing process)
10. **Expansion equipment**: Skiving and CNC micro-machining centers (equipment; constrained: unknown); Helium and pressure-decay leak test systems (equipment; constrained: unknown)

### L1 CRAH units, CRAC units, air handlers and fan walls (`crah-fanwalls`)

Claims by class: verified 1, management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Room-level or building-level air handling units for data halls: CRAH (chilled-water coil plus fans, 50 kW to over 1 MW per unit), CRAC (direct-expansion, own compressor), large air handlers and EC-fan 'fan walls' (arrays of 6-30 plug fans behind a chilled-water coil, 100 kW to several MW). Specified by airflow (m3/h), sensible kW, chilled-water supply temperature (increasingly 20-30C), fan-array N+1 redundancy, BMS/Modbus controls. Delivered as factory-built, often containerised or skid-mounted units.
2. **Demand growth to 2030**: Data center HVAC market about 11.3% CAGR 2026-2033 (USD 4.8B in 2026 per one research house). Air-side share per rack is falling as liquid cooling grows, but absolute air handling still grows with GW added (Dell'Oro: nearly 200 GW of data center capacity added through 2030). Net: roughly 8-12% a year volume growth, my estimate. (Industry report figures from search snippets; net-of-liquid-substitution is my inference.) [hypothesis] <https://www.grandviewresearch.com/industry-analysis/data-center-hvac-systems-market-report>
3. [note kept private]
4. **Capacity**: Unknown. No company discloses CRAH or fan-wall units per year. Industry total not found. (No capacity figures found in search or SEC text.) [unknown]
5. **Capacity expansions**: Vertiv; Four new or expanded manufacturing facilities in the Americas for data center infrastructure; two additional South Carolina sites expected to raise regional capacity about 7x when ramped (not CRAH-specific); adds about 7x regional capacity (South Carolina); capex not found; announced March 2026; announced [management_projection] <https://www.vertiv.com/en-asia/about/news-and-events/news-releases/2026/vertiv-announces-expansion-of-manufacturing-capacity-spanning-infrastructure-solutions-power-and-rack-systems-to-meet-rising-demand/>; STULZ; Launched 3.5 MW unit combining CDU and fan-wall air cooling (Sept 2026) and 2.5 MW CDU (Jan 2026); adds product launch, not capacity; capex not found; 2026; completed [hypothesis] <https://www.blackridgeresearch.com/blog/list-of-top-data-center-cooling-equipment-suppliers-usa>
6. **Qualification and lead times**: Hyperscaler vendor approval, factory witness testing of airflow and kW at stated water temperature, UL/CE, AHRI or Eurovent certification, BMS integration; fan-wall designs are re-validated per site. Lead times are driven by project schedule, typically 20-40 weeks (hypothesis).; lead time Hypothesis: about 6-10 months for large orders; Vertiv and Modine flag capacity build-out. [hypothesis] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>
7. **Substitutes**: Rear-door heat exchangers and direct-to-chip liquid cooling remove heat before it reaches room air, reducing CRAH load: High for AI racks; liquid cannot carry 100% of heat so air handling remains for 10-30% of load [hypothesis]; In-row cooling units and overhead fan coil units: Medium-high; same coil/fan suppliers [hypothesis]; Direct evaporative / free-air cooling air handlers: Medium; climate-dependent, AAON and Munters sell these [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Modine reorganised into pure-play Data Centers and Commercial HVAC segments effective April 1, 2026 after retaining data-center cooling businesses; indicates strong demand for chillers, air handlers, fan walls. No explicit shortage or price increase found. [verified] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>
9. **Inputs (suppliers to the makers)**: EC fans and motors for heat rejection and air handling (component; constrained: unknown); Variable frequency drives and motor controls (component; constrained: unknown); Chilled-water coils (copper tube, aluminium fin) (component; constrained: unknown); Sheet steel, aluminium and copper tube (raw_material; constrained: no; terminal: Raw commodities)
10. **Expansion equipment**: Fin presses, tube expanders and brazing lines for coils (equipment; constrained: unknown)

### L1 Dry coolers and adiabatic coolers (heat rejection) (`dry-coolers`)

Claims by class: verified 4, hypothesis 8 | priority high

1. **Product**: Factory-built, fan-driven finned-coil heat exchangers (dry coolers) that reject the heat of a closed facility water/glycol loop to outside air; adiabatic variants add evaporative pre-cooling (wetted pads or sprays) for hot days. Form: modular V- or flat-bank units, typically 100 kW to several MW per unit, aluminium microchannel or copper-tube/aluminium-fin coils, EC fans, galvanised or stainless frame, glycol-rated, pressure and leak tested.
2. **Demand growth to 2030**: No quantified 2030 market figure found. Qualitative: strong growth as liquid-cooled AI sites run warm-water loops that suit dry coolers. LU-VE reported Q1 2026 product sales +13.1% y/y and an order book of EUR 300.9M (+43% vs March 2025). (LU-VE figures are from a trade-press search snippet that I did not open in a primary filing. No industry-report 2030 number was found within the search budget.) [hypothesis] <https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/>
3. [note kept private]
4. **Capacity**: Unknown in total. LU-VE Jacksonville, Texas site now over 30,000 m2 (trade press); no maker publishes units or MW per year. (Only floor area from a snippet; no MW or unit capacity found.) [hypothesis] <https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/>
5. **Capacity expansions**: LU-VE S.p.A.; Expansion of Jacksonville, Texas plant to over 30,000 m2 for dry/adiabatic coolers, about 200 hires; first unit produced for first customer order; ties to an April 2026 hyperscaler framework agreement (one outlet says EUR 100M, unverified); adds Unknown; capex Unknown; 2026; under_construction [hypothesis] <https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/>; Vertiv Holdings Co; Completed acquisition of ThermoKey S.p.A. (Italy) for heat rejection, dry coolers and manufacturing capacity in EMEA; adds Not stated; capex Not disclosed in release read; 2026-06-12; completed [verified] <https://www.sec.gov/Archives/edgar/data/1674101/000162828026042641/exhibit991vrt-q220266122026.htm>; AAON, Inc.; Acquired BASX; offers air-cooled heat rejection with adiabatic assist and a water-free free-cooling chiller for data centers; adds Not stated; capex Not stated; 2025; completed [verified] <https://www.sec.gov/Archives/edgar/data/824142/000082414226000005/aaon-20251231.htm>; AirJoule Technologies Corp.; Acquired BitSink (modular blocks, dry coolers, switchboards, PDUs) for modular AI sites; adds Not stated; capex Not stated; 2026-09/11; completed [verified] <https://www.sec.gov/Archives/edgar/data/1855474/000185547426000003/airj-ex99_1.htm>
6. **Qualification and lead times**: Hyperscaler approval of thermal performance (capacity ratings, e.g. Eurovent), glycol compatibility, UL/ETL listing for North America, wind/seismic and noise ratings, ASME/PED pressure code for coils, factory witness tests. Sales usually through OEM/system integrators and EPCs, so a new maker needs reference projects.; lead time Not found; unit lead times of months, with factory slots reserved by framework agreements (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1855474/000185547426000006/airj-20260930.htm>
7. **Substitutes**: Evaporative cooling towers (open or closed circuit): High technically and cheaper in energy, but consume large water volumes and face permitting limits; dry coolers win where water is scarce. [hypothesis]; Air-cooled chillers with free-cooling coils (heat rejection built into chiller): High; widely used, but less efficient and larger compressor load. [hypothesis]; Hybrid/adiabatic coolers: Variant of the same product, included here. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: LU-VE order book up 43% year over year to EUR 300.9M, plus a hyperscaler framework agreement, suggests capacity booked ahead; no explicit allocation or price-increase statement found. (2026-05-19) [hypothesis] <https://theenergymag.com/news/2026-05-19/lu-ve-texas-ai-cooling/>; Shortage: IREN states procurement under way for chillers, dry coolers and CDUs for liquid-cooled capacity (buyer evidence of demand, not shortage). (2025-01-21) [verified] <https://www.sec.gov/Archives/edgar/data/1878848/000114036125001477/ny20037451x2_ex99-1.htm>
9. **Inputs (suppliers to the makers)**: Microchannel heat exchanger coils (component; constrained: yes); Copper-tube aluminium-fin coils (component; constrained: unknown); EC fans and motors (component; constrained: yes); Copper tube (material; constrained: unknown; terminal: yes)
10. **Expansion equipment**: Controlled-atmosphere brazing furnaces (equipment; constrained: unknown)

### L1 Immersion cooling tanks and dielectric fluids (`immersion`)

Claims by class: verified 3, management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Sealed tank (single-phase, open bath) or sealed vessel (two-phase, boiling fluid) holding servers submerged in electrically non-conductive dielectric fluid, with heat exchanger and pumps; fluids are synthetic hydrocarbons (GTL base oils, PAO, esters) for single-phase or fluorinated fluids (PFAS-class hydrofluoroethers and fluoroketones) for two-phase. Needs OEM or CPU-vendor fluid compatibility certification.
2. **Demand growth to 2030**: Market-research estimates for immersion fluids in 2026 conflict widely (USD 0.23B to 2.6B); no reliable 2030 figure verified. Growth likely strong off a small base but cold plates take most AI volume. (Search snippets of MarketsandMarkets, GMI and others; definitions differ, treat as unreliable.) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/data-center-immersion-cooling-fluids-companies.asp>
3. [note kept private]
4. **Capacity**: Unknown. No maker discloses fluid or tank capacity. (Not found in SEC filings or search.) [unknown]
5. **Capacity expansions**: Chemours; Formally launching Faizeon liquid cooling portfolio: four two-phase direct-to-chip and one immersion fluid; Nov 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1627223/000162722326000032/cc-ex99_1.htm>; Navin Fluorine; Selected by Chemours to manufacture its two-phase immersion fluid (May 2025, per DCD snippet); 2025; unknown [hypothesis] <https://www.datacenterdynamics.com/en/tags/immersion-cooling-fluid/>; Modine; Bought TMGcore single/two-phase immersion IP and assets for $12.0M; Jan 2024; completed [verified] <https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm>; Perstorp; Launched Synmerse DC immersion fluid (Oct 2024) and expanded DC liquid cooling portfolio Feb 2026; 2024-2026; completed [hypothesis] <https://www.perstorp.com/en/news_center/news/2026/february/perstorp_expands_data_center_liquid_cooling_portfolio>
6. **Qualification and lead times**: Fluid must be materially compatible with server components and certified by chip/server vendors (Intel certified Shell's fluid in 2025 after two years of testing); two-phase fluids need low-GWP/PFAS regulatory clearance; tanks need server-OEM warranty support.; lead time About 2 years for Intel data center certification per Shell filing; tank deployments months. [verified] <https://www.sec.gov/Archives/edgar/data/1306965/000162828026017024/shel-20251231.htm>
7. **Substitutes**: Direct-to-chip cold plates with CDUs: High; already dominant in AI racks (Nvidia GB200 class) per map record [hypothesis]; Air cooling / rear-door heat exchangers: Limited at AI rack densities [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No verified shortage or allocation. Exits (MARA quit two-phase immersion product line; Bitfarms de-energized 2 MW immersion pilot) show demand weakness outside AI. [verified] <https://www.sec.gov/Archives/edgar/data/1507605/000150760526000007/mara-20251231.htm>; Pricing: Trade press says a small pool of dielectric fluid suppliers understand their market power (concentration) [hypothesis] <https://www.theregister.com/2025/02/25/immersion_cooling_dielectric_liquid_market_concentration>
9. **Inputs (suppliers to the makers)**: GTL base oils / PAO / ester dielectric base stocks (chemical; constrained: no); Fluorinated two-phase fluids (HFE/fluoroketone) and fluorspar feedstock (chemical; constrained: yes); Stainless steel tank fabrication, pumps and plate heat exchangers (component; constrained: no; terminal: Commodity fabrication)
10. **Expansion equipment**: unknown [unknown]

### L1 Rear-door heat exchangers (`rdhx`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Water-cooled finned-coil door (passive, or active with fans) that replaces the back door of a server rack and cools the hot exhaust air before it enters the room; typically 20-120 kW per door, fed by chilled or warm facility water, often through a CDU.
2. **Demand growth to 2030**: unknown; qualitatively rising but as a minority share of liquid cooling, with direct-to-chip taking most AI racks (No RDHx-specific market forecast found with a verifiable source. Supermicro (July 2026) expanded its RDHx line to ten models up to 120 kW, and its FY2026 10-K lists rear door heat exchangers in its DLC-2 stack, showing continued product investment. Not quantified.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1375365/000137536526000022/smci-20260630.htm>
3. [note kept private]
4. **Capacity**: unknown (No maker discloses RDHx unit capacity. Coil and sheet-metal assembly is generic and scalable; capacity is set by coil lines (CDU/coil capacity at Modine, Vertiv, etc.) rather than a dedicated bottleneck.) [unknown]
5. **Capacity expansions**: Vertiv (NYSE:VRT); Global launch of chilled-water CoolLoop RDHx for AI/HPC, up to 80 kW per rack; adds unknown; capex unknown; 2025; completed [hypothesis] <https://www.vertiv.com/en-us/about/news-and-events/corporate-news/vertiv-announces-global-launch-of-chilled-water-rear-door-heat-exchanger-for-ai-and-hpc-applications/>; Super Micro Computer (NASDAQ:SMCI); Ten RDHx models from 10 kW to 120 kW (240 kW per rack) added to DCBBS liquid cooling line; adds product line, not capacity; capex unknown; 2026; completed [hypothesis] <https://www.supermicro.com/en/pressreleases/supermicro-expands-end-end-dcbbs-liquid-cooling-portfolio-rear-door-heat-exchangers>
6. **Qualification and lead times**: Pressure rating and leak testing of coil and hoses (leak consequences in the rack are severe), rack-fit (EIA/ORv3/MGX, door swing, weight), airflow and approach-temperature performance with specific server fan curves, condensation control (supply water above dew point), compatibility with the facility water loop and CDU, and OEM/hyperscaler approval; often certified with the server OEM (Supermicro, Dell, HPE, Lenovo).; lead time unknown; no shortage reported for RDHx. Typical custom-order lead times are weeks to a few months (hypothesis). [hypothesis] <https://www.supermicro.com/en/pressreleases/supermicro-expands-end-end-dcbbs-liquid-cooling-portfolio-rear-door-heat-exchangers>
7. **Substitutes**: Direct-to-chip cold plates with CDU (the main alternative; RDHx often complements it): High; already the dominant approach for GPU racks above ~50 kW; RDHx is a niche or retrofit option [hypothesis]; Liquid-to-air sidecar / in-row cooling units / immersion: High; same function at rack or row level [hypothesis]; Conventional CRAH/CRAC air cooling with containment: Works only to roughly 15-30 kW per rack [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Fin-and-tube / microchannel water coils (component; constrained: no); EC fans (active doors) (component; constrained: unknown); Quick disconnects and hoses (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) (`bphe`)

Claims by class: management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Brazed plate heat exchangers for liquid-to-liquid CDU duty: stainless (316-type) plates, copper- or nickel-brazed, glycol/water at moderate pressure, from tens of kW to over 1 MW per unit, with low approach temperature (about 2-4 K) and low pressure drop.
2. **Demand growth to 2030**: No sourced numeric forecast found; qualitatively strong. Dover calls data center cooling an increasing opportunity and SWEP says it will more than double large-product capacity. (Only company statements; no market-size forecast read.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/29905/000002990526000009/dov-20251231.htm>
3. [note kept private]
4. **Capacity**: Unknown (no unit totals found) (Not disclosed in sources found.) [unknown]
5. **Capacity expansions**: SWEP (Dover, NYSE:DOV); Announced further global capacity expansion, more than doubling capacity for larger-size products, for AI data center demand; capex about $30M additional (search snippet); 2026-2027; announced [management_projection] <https://www.dovercorporation.com/news/in-the-news/post/2026/05/13/swep-expands-production-capacity-to-serve-growing-global-ai-data-center-demand>
6. **Qualification and lead times**: CDU makers must qualify plates for pressure rating, leak-tightness (helium/pressure test), glycol/coolant chemical compatibility and approach-temperature performance; custom large units are designed per CDU (e.g. Alfa Laval custom exchanger in Boyd 2.3 MW in-row CDU).; lead time Unknown [hypothesis] <https://www.alfalaval.com/media/news/2026/alfa-laval-introduces-cb450-its-largest-copper-brazed-plate-heat-exchanger/>
7. **Substitutes**: Gasketed plate heat exchangers: Feasible but larger, with gasket leak risk; used in bigger facility CDUs. [hypothesis]; Shell-and-tube exchangers: Feasible but bulky and costlier for small approach temperatures. [hypothesis]; Fusion-bonded/welded plate exchangers: Partial [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: 316/304 stainless steel strip for plates (material; constrained: unknown); Copper and nickel brazing foil/paste (material; constrained: unknown)
10. **Expansion equipment**: Vacuum brazing furnaces and plate presses (equipment; constrained: yes)

### L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) (`chiller-compressors`)

Claims by class: hypothesis 8, unknown 2 | priority high

1. **Product**: Refrigerant compressors for data center chillers: oil-free magnetic-bearing (or aero-lift/ceramic-bearing) VFD centrifugal, roughly 100-450 TR per unit, on R134a/R1234ze/R513A; semi-hermetic VFD twin-screw for air-cooled chillers; scroll for small units. Danfoss lists data-center models TGS380 and TTS450 and a high-SST option for leaving water up to 28-30C.
2. [note kept private]
3. **Makers**: 7 makers: 1 keep, 3 keep_flagged, 3 not_checked; listed: Hanbell Precise Machinery (TWSE:8478), Trane Technologies (NYSE:TT), Johnson Controls (YORK) (NYSE:JCI), Carrier Global (NYSE:CARR)
4. **Capacity**: unknown globally and by maker; Danfoss Turbocor Tallahassee expansion reported as doubling or tripling capacity (sources conflict) (Danfoss pages seen only as search snippets; no unit counts found.) [hypothesis] <https://www.danfoss.com/en-us/about-danfoss/news/cf/danfoss-turbocor-holds-grand-opening-ceremony-for-new-turbocor-facility-in-tallahassee/>
5. [note kept private]
6. **Qualification and lead times**: Chiller OEM qualification of compressor and VFD/bearing controls, AHRI certification, refrigerant-specific redesign; magnetic-bearing units need high-speed motor, bearing controller and drive co-design. Durations not found. [unknown]
7. **Substitutes**: Ceramic/refrigerant-lubricated or aero-lift bearing oil-free centrifugal (Copeland, YORK alternatives to magnetic bearings): Feasible at the compressor level; it is an alternative design, not new supply [hypothesis]; Screw or scroll compressors in place of centrifugal: Feasible for air-cooled and smaller chillers; less efficient at large scale [hypothesis]; Chiller-free liquid cooling at higher water temperature (dry coolers): Partial and growing; reduces compressor demand [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: High-speed PM motors, magnetic bearings and drives for oil-free compressors (component; constrained: unknown); Sintered NdFeB magnets (material; constrained: unknown); VFDs and motor controls (component; constrained: unknown)
10. **Expansion equipment**: High-speed impeller machining and rotor balancing equipment (equipment; constrained: unknown)

### L2 EC fans and motors for heat rejection and air handling (`ec-fans`)

Claims by class: hypothesis 6, unknown 1 | priority high

1. **Product**: Axial fans (700-1,250 mm for dry coolers/chillers) and backward-curved plug fans (355-1,000 mm for CRAH units and fan walls) with an integrated brushless permanent-magnet (EC) motor and built-in electronic commutation/speed control (0-10V or Modbus), IP54-IP55, 230/400V three-phase, typically 0.5-10 kW each; high-efficiency (IE5-class) designs with low-noise blades, often in arrays of 4-40 fans.
2. [note kept private]
3. [note kept private]
4. **Capacity**: Unknown. ebm-papst states more than 250 million fans installed worldwide (cumulative); no annual unit capacity by maker found. (Not found in SEC filings or snippets.) [unknown] <https://www.ebmpapst.com/at/en/newsroom/news/2026/ebm-papstxmadisonair.html>
5. [note kept private]
6. **Qualification and lead times**: HVAC OEMs (dry cooler, chiller and CRAH makers) qualify fans on air performance (AMCA/ISO 5801 data), sound, efficiency class (ErP/IE5 in EU), IP rating, EMC/harmonics, and UL/CE/CSA certification; 1-3 year product-specific validation with each OEM and design-in to coil/casing geometry. Hyperscaler sites add reliability and BMS/Modbus integration.; lead time Unknown; typical industry fan lead times 8-20 weeks (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: AC motor fans with variable frequency drives: Feasible and already used; lower efficiency at part load, bulkier, extra VFD cost and cabling; slows nothing but increases energy use and footprint. [hypothesis]; Alternative EC makers (Chinese or Indian EC fan makers, Delta, Nidec, Sanyo Denki): Feasible for small and mid sizes; large-diameter, low-noise units need OEM re-qualification. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Sintered NdFeB permanent magnets and rare earths (material; constrained: yes); Power modules and MCUs for EC drive boards (component; constrained: unknown); Electrical steel laminations for stators (material; constrained: unknown)
10. **Expansion equipment**: Stator winding, rotor balancing and motor test equipment (equipment; constrained: unknown)

### L2 Copper-tube aluminium-fin and chilled-water coils (`fin-tube-coils`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Round copper tube expanded into stacked aluminium (sometimes coated or copper) fin plates; chilled-water, DX and condenser coils for CRAH units, fan walls, dry coolers and chillers
2. **Demand growth to 2030**: Unknown as a product-specific figure; coil demand follows data center cooling build-out, which Modine and LU-VE both cite as a priority growth end market (No coil-specific forecast found with the one allowed search; growth is inferred from customers' data center focus.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm>
3. [note kept private]
4. **Capacity**: Unknown; no industry or per-maker coil capacity figure found (Not disclosed in the filings searched; LU-VE Jacksonville TX expansion is 19,000 sqm of floor space (dry coolers, which contain coils) but coil output is not stated.) [unknown] <https://lu-ve.com/news/luve-global-data-center-cooling-technology-made-in-usa/>
5. **Capacity expansions**: LU-VE Group; Jacksonville, Texas plant expansion of 19,000 sqm to produce dry and adiabatic coolers for data centers locally; shipments from Q1 2026; under_construction [hypothesis] <https://lu-ve.com/news/luve-global-data-center-cooling-technology-made-in-usa/>
6. **Qualification and lead times**: Coil must meet customer pressure rating and AHRI 410 performance certification (hypothesis); copper/aluminium or coated fins for corrosion; leak and pressure tested. OEM qualification of an outside coil supplier typically needs sample testing and plant audit; no sole-source qualification burden found in filings.; lead time Unknown; fin press tooling and large custom coils reported as the pacing items (map record: fin press tooling) [hypothesis]
7. **Substitutes**: Microchannel (all-aluminium) coils: Feasible and growing in condensers and dry coolers; lower refrigerant charge and no copper, but harder to use with water coils and for corrosion; map record names it as the substitute [hypothesis]; Direct liquid cooling reducing room-air coils: Partial: liquid-to-chip cuts air load but heat rejection to outdoors still needs coils in dry coolers [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Copper tube (ACR / inner-grooved) (material; constrained: unknown); Aluminium fin stock foil (material; constrained: unknown; terminal: Commodity rolled aluminium)
10. **Expansion equipment**: Progressive fin presses and expanders (equipment; constrained: unknown)

### L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors (`mag-bearing-motors`)

Claims by class: verified 1, management_projection 2, hypothesis 8 | priority high

1. **Product**: Matched rotor system for oil-free centrifugal chiller compressors: high-speed permanent-magnet synchronous motor (SKF brochure range 15,000-40,000 r/min, 90-900 kW), active magnetic bearings (radial and axial, with position sensors and touchdown bearings), and a high-frequency VFD/bearing controller co-designed with them. Garrett's alternative is an air-foil-bearing rotor above 90,000 rpm with its own high-speed motor and inverter.
2. **Demand growth to 2030**: Unknown in units. Only indirect: a Chinese market-research snippet puts the magnetic-bearing market at RMB 2.765bn in 2024 (+20.8% y/y) and RMB 3.03bn in 2025. No 2030 figure found. (Industry-report snippet that could not be opened. Demand follows oil-free chiller volumes for AI data centers; Trane, LG, Vertiv, Danfoss and Sapphire are all launching or expanding such products.) [hypothesis] <https://www.chyxx.com/industry/1248992.html>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Garrett Motion Inc. (Nasdaq:GTX), SKF (AB SKF) (Nasdaq Stockholm:SKF-B), Magnetic Valley Technology (磁谷科技) (Shanghai STAR Market:688448)
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Rotor-dynamic and control co-design of motor, bearings and VFD with the compressor; touchdown-bearing and ride-through validation; chiller OEM qualification of the whole compressor. Specific durations not found.; lead time Unknown. SKF says MBx is designed to shorten lead times, which implies current lead times are a concern, but no figures were published. [hypothesis] <https://refindustry.com/news/skf-to-unveil-mbx-magnetic-bearings-for-oil-free-data-center-chillers/>
7. [note kept private]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Sintered NdFeB / SmCo rotor magnets (high-temperature grades) (component; constrained: yes); Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (material; constrained: unknown); Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers (component; constrained: unknown); Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings (component; constrained: unknown)
10. **Expansion equipment**: High-speed rotor balancing, automatic winding and motor test equipment (equipment; constrained: unknown)

### L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units (`microchannel-coils`)

Claims by class: verified 1, hypothesis 11, unknown 1 | priority medium

1. **Product**: All-aluminium parallel-flow heat exchanger: multi-port extruded (MPE) flat tubes (3003-type alloys, zinc-flash/arc-sprayed) between aluminium headers, with louvered fins from clad brazing/fin stock, joined in a one-shot controlled-atmosphere (Nocolok flux) brazing furnace, helium/pressure leak tested, then coated (e-coat) for outdoor use. Used as condenser/dry-cooler coils with low-GWP and natural refrigerants.
2. **Demand growth to 2030**: unknown (no figure found). Qualitative signals only: Kaltra reports +250% y/y microchannel coil sales for data centers; Modine reports coil sales to data center customers as the driver of Heat Transfer growth. (No tonnes/unit forecast found. Modine 10-Q read: higher heat exchanger coil sales to data center customers. Kaltra growth figure is a search snippet (hypothesis).) [unknown] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>
3. [note kept private]
4. **Capacity**: Only Kaltra figure found: about 3 million microchannel heat exchangers/yr at main site plus second factory at nominal 800,000/yr. No global total found. (Search snippet from kaltra.com; page not opened. Units are coils of unspecified size, not comparable across makers.) [hypothesis] <https://www.kaltra.com/single-post/2024/11/29/expanding-manufacturing-facilities-for-mche>
5. **Capacity expansions**: [note kept private]
6. **Qualification and lead times**: OEM qualification of coil design (pressure, corrosion/SWAAT testing, coating, leak rate), refrigerant compatibility; coil makers often supply dry-cooler/chiller OEMs. Qualification time and furnace lead time not found.; lead time unknown [hypothesis]
7. **Substitutes**: Copper-tube aluminium-fin coils (node fin-tube-coils): High but with penalties: bigger, heavier, more refrigerant charge, exposed to copper price volatility; API Heat Transfer brochure itself cites copper price volatility. Already common for chilled water. [hypothesis]; Brazed plate heat exchangers displacing air-side coils in liquid loops: Partial, different application (liquid-to-liquid). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Modine signed a long-term capacity agreement with a strategic data center customer (March 2026); call summaries put it at more than $4B of cooling products over 2027-2029 (value from secondary summary). (2026-03) [hypothesis] <https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm>; Shortage: CRU reports fin stock for data center cooling is in focus (title only seen). (2026) [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Aluminium multi-port extruded (MPE) flat tube (component; constrained: unknown); Aluminium clad brazing sheet, fin stock, header material (material; constrained: unknown)
10. **Expansion equipment**: Controlled-atmosphere brazing furnaces and Nocolok flux (equipment; constrained: unknown); Helium leak testing and coating (e-coat) lines (equipment; constrained: no)
- Import warning: microchannel-coils.substitutes[0]: no class; treated as hypothesis
- Import warning: microchannel-coils.substitutes[1]: no class; treated as hypothesis
- Import warning: microchannel-coils.shortage_evidence[0]: class 'verified (existence); hypothesis (value)' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L2 Circulation pumps (centrifugal and canned-motor) (`pumps`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Centrifugal (end-suction, inline, vertical multistage) and canned-motor / magnetic-drive circulators, roughly 1 kW to 100+ kW for CDU skids and facility loops; wetted parts of stainless steel, bronze or cast iron compatible with water and 25-30 percent propylene glycol with corrosion inhibitors; EC or VFD-driven variable speed; mechanical-seal-free (canned or mag-drive) designs favored for leak risk; typically N+1 redundant, with duty-standby controls.
2. **Demand growth to 2030**: Unknown for pumps specifically; CDU/liquid-cooling demand is expected to grow several-fold by 2030. Market-research firms publish a dedicated 'data center CDU pumps' market, but figures were not opened. (Derived from the CDU/liquid cooling growth trend; one search snippet shows MarketsandMarkets covers a data center CDU pumps market naming Grundfos, Wilo and Xylem. Number not read.) [hypothesis] <https://www.marketsandmarkets.com/Market-Reports/data-center-cdu-pumps-market-154749129.html>
3. [note kept private]
4. **Capacity**: Unknown. Global pump industry is very large (tens of billions of USD) and the CDU-pump slice is small relative to total pump capacity. (No maker capacity figures for data-center circulators found.) [unknown]
5. **Capacity expansions**: Boyd (CDU maker, a customer of pumps); Doubling liquid cooling manufacturing in Juarez, Mexico; adds unknown; announced [hypothesis] <https://iconnect007.com/article/148862/boyd-doubles-liquid-cooling-capacity-in-mexico-for-ai-and-data-centers/148859/smt>
6. **Qualification and lead times**: Hyperscaler/OEM CDU qualification: leak and pressure testing, duty-standby control integration, fluid compatibility (PG25 with inhibitors), noise and efficiency (IE5/EC motors), NSF/UL/CE listings, reliability data (MTBF) and field-serviceability (hot swap). CDU makers qualify the pump into the CDU and NVIDIA/OCP reference designs.; lead time Standard commercial circulators are generally stock or weeks; large engineered pumps and pump packages with VFDs reported at months (map note: lead times at large pump makers; not independently verified). [hypothesis]
7. **Substitutes**: Magnetic-drive / canned-motor pumps in place of mechanical-seal pumps: High; already used in CDUs to remove seal leak risk [hypothesis]; Small automotive-style electric water pumps (e.g. from auto thermal suppliers) in rack-level CDUs: Moderate to high at low power; reported entry of automotive pump makers such as Feilong Auto into liquid cooling [hypothesis]; Pumpless/passive loops (thermosiphon, two-phase) for small loads: Low for AI racks at present [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CDU supply lags demand and CDU makers report long lead times; pumps are a named dependency but no pump-specific shortage, allocation or price increase was found. (2026) [hypothesis] <https://www.datamintelligence.com/blogs/cdu-supply-chain-automotive-thermal-suppliers-data-center-liquid-cooling>
9. **Inputs (suppliers to the makers)**: Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps (component; constrained: unknown); Cast and machined pump housings and impellers (cast iron, stainless steel, bronze) (component; constrained: no); Mechanical seals, carbon/ceramic bearings (component; constrained: no; terminal: Mature commodity components)
10. **Expansion equipment**: CNC machining centers, balancing and hydraulic test rigs (equipment; constrained: unknown)

### L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) (`quick-disconnects`)

Claims by class: verified 1, hypothesis 7, unknown 1 | priority high

1. **Product**: Dripless, blind-mate or hand-mate couplings (UQD/UQDB sizes -02 to -08 per OCP spec, NVIDIA NVQD for GB200/GB300 trays); stainless 316, brass or aluminium bodies; EPDM or FKM seals; rated to about 300 psi for water/propylene glycol at 25-45 C; rack manifolds in stainless or engineered plastic; EPDM or PTFE-lined reinforced hoses; helium-leak-tested, cleanroom-assembled.
2. **Demand growth to 2030**: Not found as a specific figure. Liquid cooling market stated at more than 20% a year through 2030; connector demand scales with liquid-cooled racks and is likely faster, since each GB200/GB300-class rack uses many couplings. (Industry forecasts cited in a web search snippet (Staubli release summary); no primary figure read. Connector count per rack is unverified.) [hypothesis] <https://www.greenvillechamber.org/news/2025/11/13/investor-added/st-ubli-expands-u.s.-manufacturing-in-duncan-sc-and-reinforces-leadership-in-liquid-cooling/>
3. [note kept private]
4. **Capacity**: Unknown. No maker discloses coupling output in units. (No capacity figures found in SEC text or search results.) [unknown]
5. **Capacity expansions**: Staubli (private, Swiss); Expanding US manufacturing in Duncan, SC for UQD; cleanroom assembly; Nov 2025; announced [hypothesis] <https://www.greenvillechamber.org/news/2025/11/13/investor-added/st-ubli-expands-u.s.-manufacturing-in-duncan-sc-and-reinforces-leadership-in-liquid-cooling/>; Danfoss Power Solutions (private); Launched UQD and UQDB coupling portfolio, four sizes; contributing to OCP V2 spec; 2025; completed [hypothesis] <https://www.danfoss.com/en/about-danfoss/news/dps/danfoss-power-solutions-completes-uqdb-coupling-portfolio-offering-high-efficiency-and-reliability-in-data-center-liquid-cooling-applications/>; NN Inc (NASDAQ:NNBR); Added liquid cooling connectors in 2026, with dedicated assets and new products, internally funded; 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/918541/000091854126000034/nnbrq126earningspresenta.htm>
6. **Qualification and lead times**: Per-GPU-platform qualification (NVIDIA NVQD/UQD for GB200/GB300 and Vera Rubin trays), OCP UQD/UQDB conformance, leak and pressure-cycle testing, fluid compatibility of seals, particulate cleanliness (cleanroom assembly), OEM/ODM approval (server builders).; lead time Unknown; qualification likely several months (hypothesis). [hypothesis] <https://www.mouser.in/new/amphenol/amphenol-uqd-uqdb-connectors/>
7. **Substitutes**: Welded or fixed brazed joints and hard-piped connections: Limited: usable inside racks but not for serviceable server trays. [hypothesis]; Alternative standards (MQD, BMQC, SHQD, ISO couplings) from other makers: Feasible for non-NVIDIA platforms; NVIDIA reference designs favour UQD/NVQD. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, price rise or allocation evidence found for quick disconnects; the map's constraint (few qualified suppliers, GB200/GB300 demand surge) is unconfirmed. [hypothesis] <https://www.greenvillechamber.org/news/2025/11/13/investor-added/st-ubli-expands-u.s.-manufacturing-in-duncan-sc-and-reinforces-leadership-in-liquid-cooling/>
9. **Inputs (suppliers to the makers)**: Precision-machined stainless steel (316L), brass and aluminium coupling bodies (component; constrained: unknown); EPDM and fluoroelastomer seals and EPDM/PTFE hose compound (material; constrained: unknown)
10. **Expansion equipment**: Helium leak testing and cleanroom assembly lines (equipment; constrained: unknown); CNC multi-axis and Swiss-type turning centers (equipment; constrained: unknown)

### L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) (`refrigerants`)

Claims by class: verified 2, hypothesis 3, unknown 2 | priority medium

1. **Product**: Refrigerant: R1234ze(E) (GWP below 1, mildly flammable A2L), R513A and R515B (HFO/HFC blends, A1), virgin fluid in cylinders or ISO tanks to AHRI-700 purity. Coolant: inhibited propylene glycol/water (typically 25-30% PG) and dielectric fluids for immersion (hydrocarbon/synthetic oils, or fluorinated two-phase fluids).
2. **Demand growth to 2030**: Unknown; no quantified source found for these fluids in data center use. Qualitative only: Chemours says its refrigerants serve chillers and data centers. (Chiller makers (Trane HSAG, Midea screw chillers) now launch data center chillers on R1234ze/R513A, which implies demand but gives no number.) [unknown] <https://www.trane.com/commercial/asia-pacific/china/en/about-us/press-releases/trane-launches-hsag-air-cooled-magnetic-bearing-chiller-to-drive.html>
3. [note kept private]
4. **Capacity**: Unknown; no global HFO-1234ze or R513A nameplate capacity found. (Not checked beyond SEC text; producers rarely disclose per-product capacity.) [unknown]
5. **Capacity expansions**: Chemours; Two-phase immersion cooling fluid production mentioned in 10-Q (Opteon two-phase immersion cooling fluid); detail not read; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1627223/000095017025064546/cc-20250331.htm>
6. **Qualification and lead times**: Chiller OEMs must design and certify each unit for a specific refrigerant (safety class A1 vs A2L, charge limits, compressor and lubricant compatibility, AHRI rating); refrigerant itself needs AHRI-700 purity and regulatory registration. Glycol needs inhibitor package compatibility with cold-plate metals. Hypothesis.; lead time Unknown [hypothesis]
7. **Substitutes**: Natural refrigerants (R600a, ammonia, CO2) and water-based/dry-cooling designs: Under development; Danfoss R600a compressor planned Q4 2027 per map. Flammability and toxicity limit large chillers. [hypothesis]; Ethylene glycol or deionized water in the technology loop instead of propylene glycol: Easy for glycol swaps; toxicity and corrosion limits apply. [hypothesis]; Older HFCs (R134a, R410A): Available but being phased down by regulation (Chemours 10-Q notes EU HFC phase-down and HFO bans in select uses). [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acid-grade fluorspar and hydrofluoric acid (raw_material; constrained: unknown; terminal: Mined raw material and basic acid)
10. **Expansion equipment**: unknown [unknown]

### L2 Valves, sensors and electronic expansion valves (`valves-controls`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Motorized/pressure-independent control valves (typically DN15-DN150, brass or stainless bodies, EPDM/PTFE seals, glycol-compatible), electronic expansion valves (stepper-driven, for refrigerant circuits of chillers and in-row/CRAC units), solenoid valves, flow/temperature/pressure sensors, and control boards, for CDUs, chillers and facility water loops.
2. **Demand growth to 2030**: Data center liquid cooling valves market estimated ~USD 0.27bn (2025) to ~USD 1.8bn (2032), ~31% CAGR; broader data center valve market ~USD 1.1bn (2025) to ~2.7bn (2032) (Industry-report snippets from MarketsandMarkets; two reports conflict on scope; not opened.) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/data-center-liquid-cooling-valves-companies.asp>
3. [note kept private]
4. **Capacity**: Unknown; no maker capacity figures found (Not found in SEC filings or search snippets; high-volume HVAC valve lines exist (Sanhua is among the largest global makers of refrigeration valves, hypothesis).) [unknown]
5. **Capacity expansions**: Danfoss; Launched smart control valves and liquid-cooling couplings/fittings for AI/HPC data centers (Nov 2026); 2026-11; completed [hypothesis] <https://www.achrnews.com/articles/166988-danfoss-introduces-liquid-cooling-products-for-data-centers>; Sanhua Intelligent Controls; Expanded product range for data center cooling (electronic ball valves, EEVs, controllers, solenoid valves, BPHE, MCHE); 2025; announced [hypothesis] <https://refindustry.com/news/new-items/sanhua-expands-product-range-for-data-center-cooling-applications/>
6. **Qualification and lead times**: Pressure rating, glycol/PG25 compatibility, leak-tightness, flow accuracy (pressure-independent control), BMS/Modbus/BACnet integration, UL/CE listings, customer (CDU/chiller OEM and hyperscaler) qualification. Hypothesis from product literature.; lead time Unknown; reportedly short for standard catalog valves (hypothesis). [hypothesis] <https://www.danfoss.com/en/about-danfoss/news/dcs/danfoss-strengthens-its-support-for-next-generation-liquid-cooling-in-data-centers/>
7. **Substitutes**: Manual balancing valves with fixed orifices (less control, more pump energy): Feasible for small or low-density sites; poor fit for dynamic AI loads [hypothesis]; Thermostatic (mechanical) expansion valves instead of electronic ones: Feasible but less efficient and less flexible at variable load [hypothesis]; Substitution between vendors: Easy; many vendors with comparable products [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Brass forgings and stainless valve bodies (component; constrained: no; terminal: Commodity metal parts); Stepper motors, actuator motors and control electronics (component; constrained: no)
10. **Expansion equipment**: Valve assembly, leak and flow test equipment (equipment; constrained: unknown)

### L2 Variable frequency drives and motor controls (`vfd`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Low-voltage (380-690 V AC) HVAC/pump/fan variable frequency drives, roughly 5-500 kW, IP20/IP54/IP55 cabinets, low-harmonic front ends (active front end or 12/18-pulse) and BACnet/Modbus/Ethernet connectivity; medium-voltage (2.3-6.6 kV) drives for large centrifugal chiller and pump motors; and chiller-compressor drives, often built into the chiller (including for magnetic-bearing compressors).
2. **Demand growth to 2030**: About 8-9% a year market growth for data center motors and drives (USD 4.3B in 2025, 9.3% CAGR to 2032 per one report); a separate April 2026 report says 8.1% a year through 2035. Cooling is the largest application. Real growth for cooling-specific VFDs likely tracks liquid-cooling and chiller build-out, faster than this. (Industry-report snippets from search results; could not open the reports.) [hypothesis] <https://www.marketsandmarkets.com/Market-Reports/data-center-motor-drives-market-72760594.html>
3. [note kept private]
4. **Capacity**: Unknown. Global VFD capacity is not published by makers; the market is large and multi-sourced (low-voltage drives are a mature multi-billion-dollar global industry). (No capacity figures found for any maker in SEC search or the single web search.) [unknown]
5. **Capacity expansions**: ABB; Launched (Sept 2025) a VFD series for HVAC and cooling in hyperscale data centers with connectivity and predictive-maintenance features. Product launch, not a capacity addition.; 2025-09; completed [hypothesis] <https://www.marketsandmarkets.com/Market-Reports/data-center-motor-drives-market-72760594.html>
6. **Qualification and lead times**: Drive must be validated with the chiller, CDU or fan OEM: UL 61800-5-1 / CE / IEC 61800 certification, harmonic limits (IEEE 519), protocol integration (BACnet, Modbus), and customer-specific approval for hyperscale vendor lists. Chiller makers often embed drives and qualify one or two drive suppliers.; lead time Not evidenced. Standard low-voltage drives are typically weeks to a few months; medium-voltage drives longer (hypothesis, own knowledge). [hypothesis]
7. **Substitutes**: EC (electronically commutated) motors/fans with built-in electronics: High for small fans and pumps (dry cooler fans, small CDU pumps); not for large compressors. [hypothesis]; Soft starters with fixed-speed motors: Low for cooling, since they lose the energy savings and flow control that cooling designs rely on. [hypothesis]; Drives integrated into the motor or pump (integrated drive-motor): High, but it still uses the same power electronics and many of the same makers. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No VFD-specific shortage, allocation or price-increase evidence found. Constraint in the cooling chain sits upstream (CDU/chiller lead times up to a year; switchgear up to 80 weeks), not in drives. Consistent with the map's note that drive supply is usually adequate. [hypothesis] <https://www.mckinsey.com/industries/industrials/our-insights/the-7-trillion-dollar-data-center-build-out-how-industrials-can-capture-their-share>
9. **Inputs (suppliers to the makers)**: Power modules (SiC MOSFET / IGBT) and DSP controllers (component; constrained: unknown); DC-link film and electrolytic capacitors and heat sinks (component; constrained: unknown)
10. **Expansion equipment**: Drive assembly, SMT and full-load test equipment (equipment; constrained: no; terminal: Generic.)

### L3 Aluminium brazing sheet, fin stock and header material (`brazing-sheet-fin`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Rolled aluminium for brazed heat exchangers: clad brazing sheet (3xxx core clad with 4xxx Al-Si filler, ~0.2-2 mm) for headers, side plates and tank plates; thin 3xxx/1xxx/8xxx fin stock strip (~0.05-0.15 mm) for louvered fins in Nocolok controlled-atmosphere brazed microchannel coils. Exact alloys and gauges were not verified from a primary source (general industry knowledge, hypothesis).
2. **Demand growth to 2030**: Kibar Americas forecasts more than 26 million lb (about 11.8 kt) of additional annual fin stock demand from announced data centers. No brazing sheet forecast found. (Single supplier conference forecast reported by CRU AMU, seen only in a search summary. 26 Mlb x 0.4536 = 11.8 kt (calculated).) [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
3. [note kept private]
4. **Capacity**: Unknown for brazing sheet and fin stock specifically. Gränges states total rolling capacity of 800 kt across Americas, Asia and Europe after a finished multi-year program. (Gränges figure is from a search snippet of its site and 2025 annual report, not opened. No product-level capacity found.) [hypothesis] <https://www.granges.com/globalassets/05.-investerare/04.-rapporter-och-presentationer/2026/02.-annual-report-2025/granges-annual-and-sustainability-report-2025.pdf>
5. **Capacity expansions**: Gränges; Multi-year investment program finalized to 800 kt capacity; no fin stock data-center specific expansion found; completed [hypothesis] <https://www.granges.com/globalassets/05.-investerare/04.-rapporter-och-presentationer/2026/02.-annual-report-2025/granges-annual-and-sustainability-report-2025.pdf>; UACJ; JPY 19.9bn hot rolling expansion at US subsidiary, +54 kt/yr from FY2029; mainly beverage can stock, not brazing sheet; adds 54 kt/yr; capex JPY 19.9bn; from FY2029; announced [hypothesis] <https://newswitch.jp/p/50700>
6. **Qualification and lead times**: Not found in this run. Expected: alloy and cladding chemistry fit with Nocolok CAB brazing, post-braze strength and corrosion (SWAAT) performance, gauge tolerance. No lead-time data found (unknown). [unknown]
7. **Substitutes**: Copper tube with aluminium fin coils (fin stock still needed): Feasible but heavier and costlier; still uses aluminium fin stock, so does not remove the dependency [hypothesis]; Brazed plate heat exchangers (stainless): Different function (liquid-to-liquid); not a drop-in for air-cooled coils [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CRU AMU headline says data center cooling puts fin stock in focus; no price, allocation or lead-time data found [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Primary aluminium, Al-Si cladding alloy and rolling slab (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Controlled-atmosphere brazing furnaces and Nocolok flux (equipment; constrained: unknown); Cladding hot-roll bonding and thin-gauge cold rolling mills (equipment; constrained: unknown)

### L3 Copper tube, copper plate and refrigeration-grade copper (`copper-tube`)

Claims by class: verified 3, hypothesis 5, unknown 1 | priority medium

1. **Product**: Seamless phosphorus-deoxidised copper tube (C12200/DHP), refrigeration/ACR grade (cleaned and dehydrated, ASTM B280 or EN 12735), straight lengths or level-wound coils, plain or inner-grooved; plus oxygen-free or tough-pitch copper plate, strip and foil for cold-plate bases.
2. **Demand growth to 2030**: No tube-specific figure found. Data-center metals (copper plus aluminium) demand forecast about 850-900 kt in 2026, roughly +25% vs 2025; a market-research page projects cooling tubes and cold plates growing about 10% a year. (Search-snippet figures from CRU and Future Market Insights pages; could not open the sources.) [hypothesis] <https://www.crugroup.com/en/communities/thought-leadership/2026/cru-expands-long-term-data-centre-metallics-forecasting/>
3. [note kept private]
4. **Capacity**: Unknown. No total or per-maker tonnage found. (No capacity figures in SEC filings found or in the single web search.) [unknown]
5. **Capacity expansions**: Mueller Industries (NYSE:MLI); Acquisition of Bison Metals Technologies LLC, copper tube maker in Shawnee, Oklahoma, for about $135.8m cash plus $3.8m net debt; capex $135.8m cash; 2026-03-30; completed [verified] <https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm>; Wieland Group (private, Ulm, Germany); Second heat-exchanger-tube/heat-exchanger plant in Delaware, Ohio for data center cooling demand, about $15m; capex $15m; 2026; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2869546-wieland-to-build-heat-exchanger-plant-in-ohio>
6. **Qualification and lead times**: Coil makers qualify tube for cleanliness (residual oil/moisture), wall tolerance, grain size and inner-groove geometry. Qualification of a new tube source is typically weeks to months; hypothesis.; lead time Not found [hypothesis]
7. **Substitutes**: Aluminium microchannel coils and aluminium tube: Already used in some air-cooled condensers and dry coolers; harder for chilled-water coils and refrigerant lines. Aluminium fin stock is also being pulled by data-center cooling (CRU) [hypothesis]; Aluminium or stainless cold plates in place of copper: Possible but copper's thermal conductivity makes it the default for direct-to-chip plates [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Mueller reported higher selling prices from rising raw material (copper) costs and bought Bison Metals (Shawnee, OK copper tube) to raise North American copper tube capacity. (2026-04-21) [verified] <https://www.sec.gov/Archives/edgar/data/89439/000008943926000014/exhibit991q12026earningsre.htm>; Pricing: Metal-price pass-through: higher selling prices stemming from the rise in raw material costs lifted Mueller's net sales to $1.19bn from $1.00bn in the quarter. (2026-04-21) [verified] <https://www.sec.gov/Archives/edgar/data/89439/000008943926000014/exhibit991q12026earningsre.htm>
9. **Inputs (suppliers to the makers)**: Refined copper cathode / billet (raw_material; constrained: unknown; terminal: Mined and refined commodity)
10. **Expansion equipment**: Tube extrusion, drawing and inner-groove forming lines (equipment; constrained: unknown)

### L3 Aluminium multi-port extruded (MPE) flat tube (`multiport-tube`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Thin-wall (about 0.2-0.5 mm webs, 1-3 mm thick, 12-50+ mm wide) multi-port (microchannel) flat tube extruded in 1xxx/3xxx alloys (e.g. 3003 modified, with a zinc arc-sprayed or Zn-flux layer for corrosion protection), supplied in coils or cut lengths to microchannel coil makers; Kaltra now offers thicker-wall tubes with sacrificial zinc layer for hydronic/data-centre water coils (search snippet, 2026). Needs porthole/multi-port dies and high-ratio extrusion presses.
2. **Demand growth to 2030**: No unit/tonnage forecast for data-centre MPE tube found. Only indirect proxies: Kaltra reports +250% y/y sales of its data-centre microchannel coils (Sep 2025) and expanded coil capacity to 3,000,000 units/yr in 2025; a market-research page puts the parallel-flow flat tube market at about USD 546 m for MPE in 2025 with about 6.4% CAGR to 2032 (generic, auto/HVAC dominated). (Search snippets only; I could not open the pages. Data-centre share of MPE tube demand is unknown.) [hypothesis] <https://www.kaltra.com/single-post/2025/09/12/microchannel-coils-data-center-sales-growth>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Hydro (Norsk Hydro ASA) (Oslo:NHY), Jiangsu Asia-Pacific Light Alloy Technology (Yatai) (SZSE:002540)
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Tube dimensional tolerance (wall, port geometry), zinc coating weight/uniformity and brazeability (CAB, Nocolok) must be proven in the coil maker's brazing line and corrosion tests (SWAAT/ASTM G85). Data-centre coil makers also need leak/burst rating for refrigerant and glycol duty. Exact customer qualification times not found.; lead time Not found (unknown). Die development and press commissioning are typically months, but not sourced. [hypothesis]
7. **Substitutes**: Copper-tube aluminium-fin (RTPF) coils (map node fin-tube-coils): Fully feasible but larger, heavier and more copper-intensive; the usual fallback if MPE tube were short. Cost and charge penalty. [hypothesis]; Round aluminium-tube / serpentine aluminium coils: Niche; lower performance. [hypothesis]; Imported tube (China/Europe) vs domestic US supply: Possible; no evidence of US tariff or trade data collected here. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: None found for MPE tube itself. Map node already noted 'no shortage evidence'. A CRU article titled 'Data centre cooling puts fin stock in focus' exists (aluminiummarketupdate.crugroup.com), indicating attention to HVAC aluminium inputs, but I could not read it and fin stock is a different node. [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
9. **Inputs (suppliers to the makers)**: Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet (material; constrained: no); Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube (process; constrained: unknown)
10. **Expansion equipment**: Multi-port (porthole) extrusion presses and precision dies (1-out-of-6 or multi-strand horizontal presses, high-ratio, thin-wall tooling) (equipment; constrained: unknown); H13 hot-work tool steel and die nitriding (material; constrained: no; terminal: Commodity tool steel and generic machining.)

### L3 Sintered NdFeB permanent magnets and rare earths (`ndfeb-magnets`)

Claims by class: verified 3, hypothesis 12, unknown 1 | priority high

1. **Product**: Sintered Nd-Fe-B rotor magnets for high-speed PM motors in oil-free chiller compressors: high-coercivity grades (H, SH, UH, EH; 120-200C operation) carrying Dy/Tb by grain-boundary diffusion or alloying, Ni-Cu-Ni or epoxy coated, with a rotor retention sleeve (carbon fibre or Inconel). Sm2Co17 SmCo is the alternative for the highest temperatures. Form: blocks or arc segments, ground to tolerance and magnetised after assembly.
2. **Demand growth to 2030**: Not found for chiller-grade magnets. Third parties forecast strong overall NdFeB growth (EV, wind, robotics); no tonnage figure was opened. (No primary source with a 2030 NdFeB tonnage forecast was read.) [unknown] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm>
3. [note kept private]
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Chiller OEMs buy magnets as part of a motor or rotor, not directly: the motor maker (e.g. Danfoss Turbocor, Johnson Controls/York, Trane, Carrier) qualifies the grade for continuous high-temperature, high-speed duty (demagnetisation margin, coating corrosion resistance, sleeve fit, balance). New ex-China makers must also show Dy/Tb traceability. No published equipment lead times found; ULVAC Japan plans up to 12 vacuum melting furnaces per year, implying furnace supply is capacity-limited.; lead time Unknown for chiller-grade; plausibly 6-18 months for a new magnet source to be approved (hypothesis, no source). [hypothesis] <https://www.bisinfotech.com/ulvac-establishes-japan-based-production-for-rare-earth-magnet-vacuum-melting-furnaces/>
7. **Substitutes**: SmCo (Sm2Co17): better thermal stability, costlier; samarium supply is also China-concentrated.: Technically proven for high-temperature rotors; cost penalty and own supply concentration limit use. [hypothesis]; Induction or reluctance motors with conventional bearings: Loses the efficiency and compactness that justify oil-free PM compressors; a redesign, not a drop-in swap. [hypothesis]; Rare-earth-free iron-nitride or other new magnet chemistries: Not at commercial scale for this duty; not researched. [hypothesis]; Lower-Dy grades via grain-boundary diffusion: Cuts heavy rare earth content per magnet but does not remove Nd/Pr or the need for Dy/Tb at high temperature. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Arnold Magnetic (Compass Diversified) net sales rose on demand for non-China sourced magnets, partly offset by material and production constraints. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm>; Shortage: Ex-China heavy rare earth prices surged: Dy oxide CIF Europe up 56% to $3,500/kg and Tb oxide $6,745/kg by September 2026, about 16x the China price. (2026-Q3) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Shortage: Polar Power says there are limited global suppliers of neodymium magnets meeting its standard. (2026-11-23) [verified] <https://www.sec.gov/Archives/edgar/data/1622345/000149315226053820/form10-q.htm>; Pricing: DoW price floor for MP's NdPr products for about ten years from Oct 1, 2025 through Dec 31, 2035. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Dysprosium and terbium oxides/metal (heavy rare earths) (material; constrained: yes); NdPr metal and strip-cast alloy (material; constrained: yes); Samarium and cobalt for SmCo (material; constrained: unknown); Rotor retention sleeves and magnet coatings (component; constrained: unknown)
10. **Expansion equipment**: Strip casters, jet mills, vacuum sintering furnaces (equipment; constrained: yes)

### L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers (`power-semis-sic-igbt`)

Claims by class: verified 2, hypothesis 14 | priority medium

1. **Product**: Industrial-grade half-bridge or six-pack IGBT or SiC MOSFET power modules, roughly 650 V to 1700 V and tens to a few hundred amps for compressor motors of about 100 to 500 kW. Standard footprints (EconoPACK, EasyPACK, 62 mm and similar) on DBC or AMB ceramic with a Cu or AlSiC baseplate. SiC is chosen where switching above about 20 kHz is needed for very high-speed motors and bearing amplifiers. Paired with 32-bit DSPs or microcontrollers (C2000, dsPIC, STM32 class) and isolated gate-driver ICs. The 650 to 1700 V figures are my estimate, not sourced.
2. **Demand growth to 2030**: Unknown for chiller drives specifically. Wider market: one report puts the IGBT and SiC module market at about US$10.5bn in 2025 rising to US$23.5bn in 2032 (about 12% a year). Reported AI data center pull on power switches (Infineon CEO reportedly expects about EUR2.5bn of AI data center revenue in FY2027). (Market-research headline (LP Information) seen as a search snippet only; the Infineon figure is from Chinese press (CLS). Neither was read at primary level. Chiller-drive volumes are small next to EV and data center power supplies.) [hypothesis] <https://www.marketresearch.com/LP-Information-Inc-v4134/Global-IGBT-SiC-Module-Growth-44924407/>
3. [note kept private]
4. **Capacity**: No total module capacity found. Concentration: top 10 IGBT module makers about 85% and top 10 SiC module makers about 87% of 2025 market (report snippet). Binding input is 8-inch silicon wafer capacity (TrendForce reportedly sees 2026 global 8-inch capacity down about 2.4%) and SiC wafer supply. (Market-report and press snippets only; no per-maker capacity found, and I could not open the sources.) [hypothesis] <https://www.gminsights.com/industry-analysis/ev-power-module-market>
5. [note kept private]
6. **Qualification and lead times**: The chiller or compressor OEM qualifies the module per drive platform: thermal cycling, short-circuit ruggedness, dv/dt and EMI, gate-driver compatibility. Standard footprints are multi-sourced, so second sourcing takes months. A custom intelligent module or a changed SiC switching frequency requires redesign of gate driver and filters. Not verified by a source.; lead time Power semiconductor lead times reported at about 30 to 52 weeks in 2026 (sources disagree); wafer fab ramp 2 to 3 years. [hypothesis] <https://www.773grp.com/blogs/news/tagged/ev>
7. **Substitutes**: Silicon IGBT instead of SiC MOSFET: High for lower-speed motors. SiC is needed only for very high switching frequency, so the bearing amplifier or very high-speed motor is the case where silicon is hard to use. [hypothesis]; Discrete MOSFETs or IGBTs in place of integrated modules: Medium; possible at lower power with more board and thermal work. [hypothesis]; GaN devices for the low-voltage bearing amplifier stage: Medium; Navitas and Power Integrations are developing GaN, but it is less proven at 400 V and above. [hypothesis]; Different compressor (oil-lubricated bearings, grid-speed drives) that removes the high-frequency inverter: Medium; this is a system change that gives up oil-free efficiency. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: 4H-SiC substrates (150/200 mm) (material; constrained: yes); 200 mm silicon wafer fab capacity for IGBT dies (service; constrained: yes); AlSiC baseplates and DBC/AMB ceramic substrates (Si3N4/AlN) (component; constrained: unknown); Isolated gate-driver ICs and DSP/microcontrollers (component; constrained: unknown)
10. **Expansion equipment**: Power module packaging equipment (silver sintering, wire/ribbon bonding, vacuum soldering, die attach) (equipment; constrained: unknown); Wafer-level and module burn-in and test systems for SiC and IGBT (equipment; constrained: unknown); SiC PVT crystal growth furnaces (induction-heated) (equipment; constrained: unknown)
- Import warning: power-semis-sic-igbt.substitutes[0]: no class; treated as hypothesis
- Import warning: power-semis-sic-igbt.substitutes[1]: no class; treated as hypothesis
- Import warning: power-semis-sic-igbt.substitutes[2]: no class; treated as hypothesis
- Import warning: power-semis-sic-igbt.substitutes[3]: no class; treated as hypothesis

### L3 High-speed impeller machining and rotor balancing equipment (`precision-machining-balancing`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: 5-axis CNC machining centres (with high-speed spindles) that cut centrifugal compressor impellers, plus dynamic rotor balancing machines (vertical for single impellers, horizontal for assembled rotors) and overspeed spin-test systems.
2. **Demand growth to 2030**: unknown; follows compressor capacity growth (Not researched. Demand is derived from chiller compressor output expansion (Danfoss Turbocor, Trane, JCI, Carrier, Daikin, etc.); no direct figure found.) [unknown]
3. [note kept private]
4. **Capacity**: unknown (No capacity data for impeller-capable 5-axis machines or balancers found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Impeller machining needs 5-axis simultaneous CNC with CAM for impeller/blisk cycles and tolerances of microns on blade profile; balancing to ISO 21940 grades (typically G2.5 or better for high-speed rotors, G1 or finer for magnetic-bearing). Machine installation and process proving takes months; buyers rarely requalify the machine, they requalify the part.; lead time unknown; large 5-axis centres typically many months (hypothesis) [hypothesis]
7. **Substitutes**: Cast or forged impellers finished on 3-axis or 4-axis machines, or contract machining shops: Contract machining is a feasible way to avoid buying machines; castings are less accurate and rarely used for high-speed compressors. [hypothesis]; Additive manufacturing of impellers: Emerging, limited for high-speed titanium or aluminium wheels. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: unknown [unknown]
- Import warning: precision-machining-balancing.substitutes[0]: no class; treated as hypothesis
- Import warning: precision-machining-balancing.substitutes[1]: no class; treated as hypothesis

### L3 High-speed rotor balancing, automatic winding and motor test equipment (`rotor-balancing-winding-equipment`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Production machinery: automatic stator winding or hairpin insertion machines, dynamic balancing machines for rotors (balance grades roughly G0.4 to G2.5, up to very high speed, often vacuum-capable), and motor end-of-line test benches (hipot, surge, back-EMF, dynamometer, vibration). Sold as single machines or integrated lines.
2. **Demand growth to 2030**: Unknown for chiller-motor use. Market-report pages claim winding-machine growth driven by EV traction motors; no primary figure found. (Search results were market-research marketing pages (sphericalinsights, markwideresearch) that I could not open. Chiller-specific volume is tiny relative to EV demand.) [hypothesis] <https://markwideresearch.com/stator-winding-machine-market>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Nittoku Co., Ltd. (TSE:6145), Aumann AG (XETRA:AAG), Duerr AG (Schenck RoTec balancing machines) (XETRA:DUE)
4. **Capacity**: Unknown. Machines are built to order by small firms; no unit-capacity data found. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer-specific: machine acceptance tests on winding quality, balance residual unbalance (ISO 21940 grade) and repeatability, then process validation on the motor line. Lead time unknown; custom winding lines typically take many months (hypothesis). [hypothesis]
7. **Substitutes**: Manual or semi-automatic winding and in-house or contract balancing: Feasible at low chiller volumes (Turbocor-type motors are low volume); poor consistency at scale. [hypothesis]; General-purpose servo-driven winding cells from automation integrators: Partly feasible. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Servo drives, controllers and precision wire-tension components (component; constrained: no); Precision spindles, bearings and machine bases for balancing machines (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings (`rotor-sleeve-sensors`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority medium

1. **Product**: Three small precision parts inside an oil-free magnetic-bearing compressor motor: (1) a thin retaining sleeve over the rotor magnets, either wound carbon-fibre composite or a shrink-fitted nickel alloy such as Inconel 718/625; (2) non-contact eddy-current or inductive radial and axial position sensors with micron resolution; (3) ceramic (silicon nitride, often hybrid ceramic-ball) touchdown/backup bearings. Exact grades and dimensions are proprietary to each compressor maker and were not verified.
2. **Demand growth to 2030**: Unknown for the part itself; proxy is oil-free/magnetic-bearing chiller compressor volume tracking data center chiller demand (No source found that sizes sleeves, sensors or touchdown bearings. Not estimated.) [unknown]
3. **Makers**: 4 makers: 1 keep_flagged, 3 not_checked; listed: AB SKF (S2M magnetic bearing unit) (Nasdaq Stockholm:SKF-B)
4. **Capacity**: Unknown (No capacity data found; parts appear captive to compressor makers.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Spin tests above operating speed, thermal and rotordynamic validation, drop-down (touchdown) cycle life tests; qualified per compressor design. Specifics not verified.; lead time Unknown [hypothesis]
7. **Substitutes**: Inconel sleeve vs carbon-fibre sleeve (design choice between the two): Both used; switching requires a rotor redesign [hypothesis]; Refrigerant-lubricated ceramic ball bearings (e.g. YORK-described alternative) or Copeland's mechanical Aero-lift bearings avoid magnetic bearings and so this whole part: Already commercial for some chiller compressors [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Carbon fibre and filament-winding resin for rotor sleeves (material; constrained: no); Inconel 718/625 bar and tube (material; constrained: unknown); Silicon nitride ceramic bearing elements (component; constrained: unknown); Eddy-current and inductive position sensors and amplifier electronics (component; constrained: unknown)
10. **Expansion equipment**: CNC filament-winding and shrink-fit presses for sleeves (equipment; constrained: unknown)

### L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors (`thin-gauge-electrical-steel`)

Claims by class: management_projection 1, hypothesis 13 | priority low

1. **Product**: Non-oriented (NO) silicon steel in thin gauges (0.05-0.20 mm; e.g. 0.10/0.15/0.20 mm high-Si, low-core-loss at 400 Hz-2 kHz+ test frequencies), plus grain-oriented ultra-thin strip (Nippon Kinzoku GT series), cobalt-iron (Hiperco type) for the very highest-speed rotors, and amorphous (Fe-based, ~25 um ribbon) or nanocrystalline (Fe-Si-B-Cu-Nb, ~18-25 um ribbon) cores. Delivered as coil/strip to lamination stampers (stamping/etching/bonding) who supply motor makers. For an oil-free chiller compressor motor (tens of thousands of rpm, electrical frequency of several hundred Hz to ~1 kHz), thin-gauge NO steel is the realistic mainstream choice; amorphous/nanocrystalline are niche because ribbon is brittle and hard to stamp.
2. **Demand growth to 2030**: Unknown for this niche (chiller compressor motors are a very small slice of thin-gauge steel demand). Only third-party segment estimate found: ultra-thin NGO electrical steel market US$383.0M in 2025 to US$797.8M by 2034 (about 8.5% CAGR, my arithmetic: (797.79/383.03)^(1/9)-1). Demand is driven mainly by EV traction motors, not data center cooling. (Single paid-market-report snippet; could not open report; not specific to chiller compressors.) [hypothesis] <https://www.theinsightpartners.com/reports/ultra-thin-non-grain-oriented-electrical-steel-ngoes-market>
3. [note kept private]
4. **Capacity**: No global thin-gauge (<=0.20 mm) capacity figure found. Maker-level data points only: Proterial Metglas India amorphous plant 30,000 t/yr planned (Oct 2026 start target); Metglas global amorphous capacity cited as 100 kMT/yr (2010 figure, company overview); ArcelorMittal Calvert AL NOES plant up to 150,000 t/yr (broad NOES, not thin-gauge specific); Cleveland-Cliffs Butler GOES +25% for ~$200M. (Mixed trade-press and company statements; only the ArcelorMittal figure was read in a primary filing and it is generic NOES.) [hypothesis] <https://rareearthexchanges.com/?p=191349>
5. [note kept private]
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

### L4 Cladding hot-roll bonding and thin-gauge cold rolling mills (`cladding-rolling-mills`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Rolling capacity and mill equipment for clad aluminium strip: hot-mill roll-bonding of a 4xxx Al-Si cladding plate (e.g. 4045, 4343) onto a 3xxx core slab (e.g. 3003 and long-life variants), then multi-pass cold rolling and strip annealing to about 0.1-2.0 mm clad brazing sheet or about 0.08-0.2 mm bare fin stock. Needs tight gauge tolerance, controlled clad ratio, O or H-type temper, and a core that does not sag in controlled-atmosphere brazing. Exact specs not verified (hypothesis).
2. **Demand growth to 2030**: Unknown. Direction up: trade press headline says data center cooling puts fin stock in focus. (Only a search-result title was seen (not opened); no quantified figure found.) [hypothesis] <https://www.aluminummarketupdate.crugroup.com/global-trade/data-center-cooling-puts-fin-stock-in-focus/>
3. [note kept private]
4. **Capacity**: Unknown globally and by maker. Not found. (No filing or release giving clad/fin stock tonnage was found; web budget (1 search) used.) [unknown]
5. **Capacity expansions**: Novelis; $11.3 million investment to meet demand for aluminium sheet at Sierre, Switzerland rolling operation (product mix not stated, not specific to brazing sheet); unknown [hypothesis] <https://www.recyclingtoday.com/news/novelis-adding-capacity-at-swiss-rolling-mill>
6. **Qualification and lead times**: Heat-exchanger OEMs and tier-1 coil makers qualify each brazing sheet supplier by alloy, clad ratio, flux/CAB brazing trials, corrosion and sag tests; mill-side qualification of a new clad line typically requires many months of trials. Equipment lead time for new rolling mills commonly 2-3 years.; lead time Mill delivery roughly 24-36 months (hypothesis) [hypothesis]
7. **Substitutes**: Bare fin stock plus brazing filler/ cladded tubes or paste; or copper-tube/aluminium-fin coils (see fin-tube-coils): Partial. Copper-tube coils avoid brazing sheet but are heavier and costlier; filler-clad tube is possible for some designs. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Primary aluminium, Al-Si cladding alloy and rolling slab (material; constrained: unknown)
10. **Expansion equipment**: Mill work rolls, roll grinders and strip annealing furnaces for aluminium (equipment; constrained: unknown)

### L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) (`cold-rolling-mills-thin-strip`)

Claims by class: verified 2, hypothesis 4, unknown 1 | priority medium

1. **Product**: Reversing 20-high (Sendzimir-type) and 6-high cold mills, tandem cold mills, and decarburising/high-temperature annealing and coating lines for 0.20-0.35 mm electrical steel strip.
2. **Demand growth to 2030**: Not quantified for the equipment; follows electrical steel capacity additions. Orders seen 2025-26 at Shagang (Fives), LY Steel and Shougang Qianan (Primetals), AM/NS Calvert (Andritz). (Inferred from web search snippets of order announcements; no forecast found.) [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/shagang-orders-new-cold-rolling-mill-from-fives-group-1390394.htm>
3. [note kept private]
4. **Capacity**: Unknown. No count of installed or buildable mills found. [unknown]
5. **Capacity expansions**: Cleveland-Cliffs; DOE award up to $75M at Butler Works for electrified slab reheat furnaces for electrical steel (reheat, not cold mill); announced [verified] <https://www.sec.gov/Archives/edgar/data/764065/000076406525000058/clf-20241231.htm>; ArcelorMittal; Calvert, Alabama NOES plant up to 150,000 t/yr; Andritz reported to supply annealing/coating line and cold mill; announced [verified] <https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm>
6. **Qualification and lead times**: Customer-specific multi-year engineering projects; steelmaker process know-how (inhibitor control, tension, flatness) is separate from the machine. Lead times not found. [hypothesis]
7. **Substitutes**: Amorphous or nanocrystalline ribbon (cast directly, no cold rolling): Partial; already used in some transformers and high-frequency motors, more costly. [hypothesis]; Retrofit existing mills: Feasible only for NOES, not for thin GOES. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Hardened work rolls and backup rolls for 20-high mills (component; constrained: unknown)
10. **Expansion equipment**: High-temperature annealing furnaces (equipment; constrained: unknown)
- Import warning: cold-rolling-mills-thin-strip.substitutes[0]: no class; treated as hypothesis
- Import warning: cold-rolling-mills-thin-strip.substitutes[1]: no class; treated as hypothesis

### L4 Dysprosium and terbium oxides/metal (heavy rare earths) (`heavy-rare-earths-dy-tb`)

Claims by class: verified 2, management_projection 3, hypothesis 9, unknown 1 | priority high

1. **Product**: Separated Dy2O3 and Tb4O7 oxide (typically 99.5%+ REO purity) and Dy/Tb metal or Dy-Fe/Tb-Fe alloy, used as additives in sintered NdFeB (via alloying or grain-boundary diffusion) to raise coercivity for high-temperature grades. Energy Fuels (10-Q 2026-11-04) states Tb and Dy are 'added to most high-end rare earth permanent magnets to increase coercivity and high-temperature performance'.
2. **Demand growth to 2030**: Not found as a quantified Dy/Tb tonnage forecast; only price and policy evidence. Demand pull is rising from US/EU/Japan defence and magnet-localisation programmes (e.g. DoW sourcing restrictions from 2027-01-01). (No primary-source Dy/Tb demand forecast through 2030 retrieved. REalloys 8-K (2026-11-13) states DoW sourcing restrictions take effect 2027-01-01 and it believes demand for non-Chinese NdPr, Dy and Tb will grow (management view). Data-center chiller share of Dy/Tb demand is unknown.) [unknown] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>
3. **Makers**: 3 makers: 3 keep_flagged; listed: Lynas Rare Earths (ASX:LYC), Energy Fuels Inc. (NYSE American:UUUU), USA Rare Earth, Inc. (incl. Serra Verde, Brazil) (Nasdaq:USAR)
4. **Capacity**: Ex-China separated Dy/Tb capacity is tiny and only now ramping. Known/planned: Energy Fuels Phase 1 expansion adds up to about 21 tpa Tb oxide and 122 tpa Dy oxide (under construction, approved Q3 2026); REalloys targets about 50 tpa Dy+Tb oxide metallization facility, commissioning Q1 2028; Lynas separating Dy/Tb in Malaysia since 2025, with heavy circuit expansion starting Dec quarter 2026 (capacity tonnage not found); MP Materials expects first separated Tb/Dy by end 2026. China held about 99% of Dy and Tb oxide output in 2025 (trade press). (Company-stated planned capacities are management projections; total world and China capacity not found in primary sources.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American: UUUU); Phase 1 White Mesa Mill expansion for heavy REE oxides: up to ~21 tpa Tb, 122 tpa Dy, 148 tpa Sm, 21 tpa Eu, 143 tpa Gd; debt to come from OSC conditional loan commitment up to USD 725m, 20-year; adds 21 tpa Tb, 122 tpa Dy (oxide); capex Not found; Construction approved Q3 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (NYSE: MP); Refining SEG+ stream; expects first separated Tb and Dy by end 2026; extending HREE refining at Mountain Pass under DoW transactions; NdPr price floor ~10 years to 2035; adds Not stated; capex Not found; Separated Tb/Dy expected end 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; REalloys (Nasdaq: ALOY); Heavy Rare Earth Metallization Facility, ~50 tpa Dy+Tb oxide; non-binding term sheet with US Army for processing facility at Tooele Army Depot; adds ~50 tpa Dy+Tb oxide; capex Not found; Commissioning Q1 2028; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>; Lynas (ASX: LYC); Heavy REE separation in Malaysia (Dy May 2025, Tb June 2025, Sm March 2026); further heavy circuit expansion to start Dec quarter 2026; agreed to acquire Meteoric Resources (Caldeira, Brazil) Oct 2026; adds Not found; capex Not found; Dec quarter 2026; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2748095-lynas-rare-earth-output-rises-in-3q>; USA Rare Earth (Nasdaq: USAR) with Serra Verde (Brazil); Serra Verde combination closed Sept 2026; Stage 1 optimisation complete; commercial shipments of MREC from Oct 2026, sales Nov 2026; Wheat Ridge CO produced Dy oxide samples from swarf; adds Not stated; capex Not found; Stage 1 Sept 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
6. **Qualification and lead times**: Magnet makers qualify oxide/metal on purity, REO ratios and traceability; ex-China demo and pilot procurement is driving price. Customers (Japanese magnet makers) need non-Chinese chain-of-custody. Lead times: new separation circuits take years (REalloys metallization 2028; Energy Fuels expansion under construction); USA Rare Earth is sending Dy oxide samples for qualification (July 2026).; lead time Roughly 2-4 years from approval to commissioning for new heavy separation/metallization capacity (inferred from announced timelines) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
7. **Substitutes**: Grain-boundary diffusion to cut Dy/Tb content per magnet: Already widely used; reduces but does not eliminate heavy REE need [hypothesis]; Heavy-REE-free or Ce/La-substituted NdFeB grades, ferrite or SmCo magnets, or induction/reluctance motor designs for chiller compressors: Possible with lower temperature margin or efficiency; SmCo has its own Sm supply issue; compressor makers need redesign and requalification [hypothesis]; Recycled Dy/Tb from magnet swarf and scrap: Early commercial-sample stage (USA Rare Earth, Energy Fuels, Evolution Metals); small volumes [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China exported no Dy or Tb oxide directly to Japan in 2026 per Chinese customs data (trade press); Japanese magnet makers drawing down stockpiles; heavy REE export controls since April 2025. (2026-11) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Shortage: IMC Rare Earths 6-K: Dy and Tb 'have been under Chinese export controls since April 2025' and are what magnet makers outside China find hardest to secure. (2026-12-03) [verified] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055156/ex99-1.htm>; Pricing: Benchmark: CIF Europe Dy oxide about 16.3x DDP China price, up from 6.8x at end Q2 2026. SMM quote 2026-11-05: Europe Dy oxide US$3,300-4,200/kg vs US$215-220/kg China. Fastmarkets CIP global assessment US$2,500-3,500/kg. (Different benchmarks; trade-press snippets, not opened.) (2026-11) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Pricing: Lynas heavy product marketed at premium to Chinese benchmarks; JARE (Japan) amended deal commits to buy 50% of Lynas heavy REE output, with NdPr floor USD 110/kg. (2026-03) [hypothesis] <https://news.metal.com/es/newscontent/103799173-Lynas-Amends-Supply-Deal-with-JARE-Securing-5000-Tons-of-NdPr-and-Heavy-Rare-Earths-Annually>
9. **Inputs (suppliers to the makers)**: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) (raw_material; constrained: yes; terminal: Mined ore/concentrate); Magnet swarf and end-of-life magnet scrap (raw_material; constrained: unknown; terminal: Scrap feedstock)
10. **Expansion equipment**: Solvent-extraction separation circuits and extractants for heavy REE (equipment; constrained: unknown); Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces (process; constrained: yes)

### L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) (`lamination-stamping-bonding-tooling`)

Claims by class: hypothesis 5, unknown 2 | priority low

1. **Product**: Stamped, interlocked or bonded, stress-relief-annealed stator and rotor lamination stacks in 0.10-0.20 mm non-oriented silicon steel (high-Si, low core loss at 400 Hz-1 kHz+). Equipment: high-speed precision progressive-die presses, die grinding / wire-EDM, laser cutters, bonding lines and controlled-atmosphere annealing furnaces.
2. **Demand growth to 2030**: Unknown for chiller-motor laminations specifically; driven mainly by EV traction motor volumes (No source found quantifying lamination demand to 2030. Public company statements show EV and industrial motor end markets.) [unknown] <https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm>
3. [note kept private]
4. **Capacity**: Unknown (no total or by-maker capacity found) (Only the Mitsui share claim and Ontario capex found; no tonnage or stack counts.) [unknown] <https://en.wikipedia.org/wiki/Mitsui_High-tec>
5. **Capacity expansions**: Mitsui High-tec (Canada); CAD 102.3M investment in motor-core production at Brantford, Ontario, 104 jobs, CAD 3.1M provincial support; 2023; announced [hypothesis] <https://www.areadevelopment.com/newsitems/7-5-2023/mitsui-high-tec-brantford-ontario-canada.shtml>
6. **Qualification and lead times**: Motor makers qualify a stamper per part: burr height, flatness, stacking factor, core-loss test after stamping/annealing, bond strength and insulation; typically PPAP-style sampling. Chiller compressor motors are low-volume, high-speed and so need tight balance and low-loss laminations.; lead time Unknown; new progressive dies typically take months to build (hypothesis, own knowledge) [hypothesis]
7. **Substitutes**: Laser or etch cutting instead of stamping (low volume, ultra-thin gauge): Feasible for prototypes and low volume; slower and costlier per part [hypothesis]; Amorphous/nanocrystalline or soft magnetic composite cores instead of stacked laminations: Niche; brittle ribbon is hard to form, SMC has higher loss [hypothesis]; Vertical integration: motor maker stamps in-house: Common among large motor makers; so stampers are not a hard bottleneck [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Thin-gauge electrical steel strip (material; constrained: unknown); Tungsten carbide and tool steel for progressive dies (material; constrained: unknown); Insulating coating and self-bonding varnish for laminations (chemical; constrained: unknown)
10. **Expansion equipment**: High-speed precision stamping presses and die-grinding/wire-EDM machines (equipment; constrained: unknown); Stress-relief annealing furnaces (equipment; constrained: unknown)

### L4 Helium leak testing, skiving and microchannel machining equipment (`leak-test-skiving`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Tracer-gas (helium, or hydrogen/forming-gas) leak detectors and leak-test stations (mass-spectrometer detectors, sniffer probes, vacuum/accumulation chambers) plus skiving (fin-cutting) and microchannel machining tools used to make cold plates and coil/heat-exchanger parts. Leak rate typically specified around 1e-6 to 1e-9 mbar l/s.
2. **Demand growth to 2030**: Unknown; no sourced figure for leak-test equipment tied to data center cooling found. Demand follows cold-plate and CDU volume growth. (INFICON markets data-center cooling leak testing as a new segment; no quantified forecast found. Generic market-research reports on leak testing were seen but are unreliable and not used.) [unknown] <https://www.inficon.com/en/leak-detection-for-data-center-cooling>
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: INFICON Holding AG (SIX Swiss Exchange:IFCN), Atlas Copco AB (Leybold, Edwards) (Nasdaq Stockholm:ATCO-A)
4. **Capacity**: Unknown (No capacity data found; equipment is built to order by several firms.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer process validation of the leak-test method and calibrated reference leaks; cold-plate and CDU makers specify leak-rate limits per part. Equipment itself is not scarce, so qualification is mainly in-plant validation.; lead time Unknown [hypothesis] <https://www.inficon.com/en/leak-detection-for-data-center-cooling>
7. **Substitutes**: Pressure-decay / air-under-water testing: High for coarse leaks, lower sensitivity; used where helium is costly (map record). [hypothesis]; Hydrogen/forming-gas sniffing (e.g. INFICON XL3000flex) to avoid helium: High; INFICON promotes it given 2026 helium price rises (web snippet). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Helium spot prices said to be rising dramatically in 2026 (affects consumable gas, not equipment supply). [hypothesis] <https://www.inficon.com/en/is-the-helium-shortage-affecting-your-leak-testing>
9. **Inputs (suppliers to the makers)**: Helium (tracer gas) (raw_material; constrained: unknown; terminal: Raw gas); Turbomolecular vacuum pumps and mass spectrometer sensors (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 Strip casters, jet mills, vacuum sintering furnaces (`magnet-furnaces-strip-caster`)

Claims by class: verified 4, hypothesis 5, unknown 1 | priority high

1. **Product**: Production-line machines for sintered NdFeB magnets: vacuum induction melting furnace plus water-cooled-wheel strip caster (alloy to 0.2-0.5 mm flakes), inert-gas jet mill (to about 3-5 micron powder), and vacuum sintering and ageing furnaces (about 1,050-1,100 C).
2. **Demand growth to 2030**: Ex-China NdFeB capacity pipeline reported at nearly 80,000 tpa targeted for 2030 (Jan 2026), possibly above 100,000 tpa in 2026; ULVAC furnace orders expected to triple (May 2026 trade piece). Equipment demand follows these additions; no equipment-unit figure found. (Web search snippets from one search; pages not opened.) [hypothesis] <https://www.skillings.net/rare-earths-supply-chain-2026-magnet-capacity-reaches-300000-tonnes/>
3. [note kept private]
4. **Capacity**: Unknown. Map record says ULVAC is capped near 12 melting furnaces a year (snippet-grade, not re-verified). No maker-level or total equipment capacity found. (No primary source found.) [unknown]
5. **Capacity expansions**: Energy Fuels; Second strip caster plus additional furnaces at Kings Mountain plant (buyer, not maker); adds 1,300 to 3,600 tpa alloy; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>; MP Materials; Added strip casting in 2025 at its Independence facility; owns strip casters and sintering furnaces (buyer); completed [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; IperionX; Additional HSPT sintering furnaces arriving (not NdFeB; titanium; excluded from maker list); under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm>
6. **Qualification and lead times**: Equipment is qualified by the magnet maker through trial runs: oxygen below a few hundred ppm in powder, grain size control, sinter density and coercivity. No third-party certification found; qualification is plant-by-plant commissioning. Lead time not found; hypothesis from build-slot constraints is 12-24 months for a furnace line.; lead time Hypothesis: 12-24 months [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
7. **Substitutes**: Buy Chinese-made strip casters, jet mills and furnaces: Cheapest and most available, and reportedly used even by some non-Chinese plants, but export-control risk and customer or government exclusion rules limit it. [hypothesis]; Alternative magnet routes (bonded magnets, hot-deformed, ferrite or rare-earth-free motors) that avoid sintering lines: Partial; lower performance, so only for some motors. [hypothesis]; Recycling routes (HPMS hydrogen processing of scrap) skipping strip casting: Early scale only; still needs jet mill and sintering furnaces. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Energy Fuels has one strip caster at its Kings Mountain plant and bought a second, now being installed, to reach 3,600 tpa alloy from 1,300 tpa; strip casters are a gating item for alloy capacity. [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>
9. **Inputs (suppliers to the makers)**: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown); Medium-frequency induction power supplies (component; constrained: unknown)
10. **Expansion equipment**: Vacuum induction, arc and electroslag furnaces (equipment; constrained: yes)

### L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet (`mpe-billet-3003`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Round direct-chill-cast aluminium logs (about 7-12 inch diameter), homogenised and sawn to billets, in 3003-type (Al-Mn, modified low Fe/Si/Cu) or 1xxx-series (1050/1070/1100) alloy, for hot extrusion into multi-port flat tube
2. **Demand growth to 2030**: No product-specific forecast found. Demand tracks microchannel coil and MPE tube volumes for data center dry coolers and chillers; data center cooling is a small but fast-growing slice of total extrusion billet demand. (No source located in this pass; inference from parent demand.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown. Billet is cast on dedicated and shared casthouse lines worldwide, with ample capacity; no total figure found. (Not checked; the single web search returned no capacity data.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Alloy chemistry (low Fe/Si/Cu, controlled Mn), homogenisation practice, grain size and surface quality, tight diameter and length tolerance, extrudability on thin-wall porthole dies, and brazing and corrosion performance after furnace brazing. Customer (tube maker, then coil maker and data center OEM) approval of each supplier's billet.; lead time Typically months for tube-maker trials; not verified. [hypothesis]
7. **Substitutes**: Direct use of 1xxx/6063 standard extrusion billet instead of modified 3003: Partial; changes brazing and corrosion behaviour, needs re-qualification. [hypothesis]; Copper tube and aluminium-fin coils instead of microchannel aluminium coils: Possible but heavier, costlier and copper-linked; avoids billet altogether. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Primary aluminium, Al-Si cladding alloy and rolling slab (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Horizontal extrusion presses (10-30 MN class, multi-strand) (equipment; constrained: unknown); DC casting tables and homogenising furnaces for billet (equipment; constrained: unknown)

### L4 Multi-port (porthole) extrusion presses and precision dies (`mpe-extrusion-presses-dies`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Horizontal direct aluminium extrusion presses (typically ~10-30 MN class, single or multi-strand, high extrusion ratio, run with porthole/bridge dies and mandrels for thin-wall flat tube) plus precision multi-port dies (H13 hot-work tool steel, wire-EDM cut, nitrided, 0.2-0.4 mm webs/walls), with ancillary coil-winding or straight-length handling, zinc-arc-spray and inline inspection. Specification details are from patents and general knowledge; no vendor spec sheet was read.
2. **Demand growth to 2030**: unknown (No source found for MPE-tube-specific press or die demand. Only a general market-research listing (aluminium extrusion press market USD 240.15M in 2025, CAGR 6.19%) surfaced in a search snippet; not opened, treat as hypothesis and not specific to MPE.) [unknown] <https://www.marketresearch.com/360iResearch-v4164/Aluminium-Extrusion-Press-Type-Hybrid-43495912>
3. [note kept private]
4. **Capacity**: unknown (No global MPE press count, press-builder output or die-shop capacity found.) [unknown]
5. **Capacity expansions**: ALCOMET AD (Bulgaria, general extrusion, not MPE); First extrusion achieved on newly installed 40 MN Presezzi press, March 2026; 2026-03; completed [hypothesis] <https://www.alcircle.com/news/tag/aluminium-extrusion/8>
6. **Qualification and lead times**: Press builders are qualified by the tube maker on press stability, billet temperature control, die-flow balance and straightness. Die shops require iterative trial extrusions to tune flow in thin-wall multi-port dies. Patent literature states that smaller multi-port tubing otherwise needs costly high-capacity presses or reduced extrusion ratio, or multi-strand runs with extra downstream equipment. Lead times for presses and dies not found.; lead time unknown [hypothesis] <https://patents.justia.com/patent/20020121120>
7. **Substitutes**: Conventional (non-porthole) or indirect presses, or folded/welded multi-port tube (e.g. brazed-insert or roll-formed tube): Folded/welded tube is used for some heat exchanger tubes but extruded MPE is the standard for microchannel coils; patents describe alternative routes such as joining two extruded halves in the die (US8191393). Feasibility for dry-cooler scale is uncertain. [hypothesis]; Fin-and-tube copper coils (separate node fin-tube-coils): Demand-side substitute for the whole microchannel coil; not a substitute for the press itself. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Premium H13 hot-work tool steel for extrusion dies (material; constrained: unknown)
10. **Expansion equipment**: Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) (component; constrained: unknown); Precision wire EDM machines for die cutting (equipment; constrained: no); Horizontal extrusion presses (10-30 MN class, multi-strand) (equipment; constrained: unknown)

### L4 NdPr metal and strip-cast alloy (`ndpr-metal-alloy`)

Claims by class: verified 3, management_projection 2, hypothesis 8, unknown 1 | priority high

1. **Product**: Neodymium-praseodymium (NdPr) metal, about 99%+ rare-earth content (typically ~75Nd/25Pr), as ingots or lumps, plus NdFeB strip-cast flake alloy (0.2-0.5 mm thick flakes with Nd/Pr/Dy/Tb, Fe, B, Co, Cu, Al, Ga) with low oxygen and carbon.
2. **Demand growth to 2030**: Hypothesis: ex-China NdPr metal and alloy demand grows several-fold from a very small base. Overall NdPr oxide demand is forecast by industry reports to keep a deficit through 2026 and to need new ex-China capacity (S&P: about 44 kt of new ex-China NdPr refining capacity by 2030, with output still only 27 kt by 2028). Data center chiller and fan motors are a small share of NdFeB demand, which is driven mainly by EVs, wind and robotics. (S&P Global market report snippets seen only through search results, not opened.) [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20NdPr%20-%2008052026.pdf>
3. [note kept private]
4. **Capacity**: Unknown in total. Ex-China metal capacity is small. Named figures: Less Common Metals about 1,500 t/yr of metal (hypothesis, search snippet). ReAlloys targets up to 1,250 t/yr NdPr metal for a Phase 2 facility (management projection, SEC 10-Q). MP Materials metallisation at Independence is not quantified in the 10-Q text I read. China holds the large majority of world capacity. (No source states a total. Company capacity figures are partial.) [unknown] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
5. **Capacity expansions**: MP Materials; Expand Independence Facility (Fort Worth) integrated metal, alloy and magnet plant, and build the 10X magnet plant in Northlake, Texas (construction began spring 2026). Magnet manufacturing began Dec 2025.; adds unknown; capex unknown; 2025-2028; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Energy Fuels (via ASM acquisition); Expanding Korean Metals Plant (NdPr, Dy, Tb metals and NdFeB alloy) and planning an American Metals Plant to convert Mill-produced oxides to metals and alloys. Eight additional furnaces installed in H1 2026.; adds unknown; capex unknown; 2026-; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; USA Rare Earth (Less Common Metals); Expand LCM UK facility and plan an LCM facility in France; plan strip-cast capacity in UK, US and France (26,000 t/yr by 2030 per search summary).; adds 26,000 t/yr strip-cast (hypothesis); capex unknown; to 2030; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; ReAlloys Inc.; Phase 2 facilities targeting up to 1,250 t/yr NdPr metal; four new NdPr metallisation units at a funded rare earth processing facility upgrade; Euclid, Ohio facility produces rare earth metals and alloys for the Defense Logistics Agency.; adds up to 1,250 t/yr NdPr metal; capex unknown; 2026-; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
6. **Qualification and lead times**: Customers (magnet makers) qualify metal and alloy by chemistry (rare-earth content, Nd/Pr ratio, oxygen, carbon, metallic impurities) and by magnet performance (remanence, coercivity) in trial sinters. Automotive and defense buyers add supplier audits and traceability. This is hypothesis from general industry knowledge.; lead time Not found. Hypothesis: typically 6-18 months to qualify a new metal or alloy source, and 2-3 years to build and ramp a new metallisation plant. [hypothesis]
7. **Substitutes**: Ferrite magnets: Possible for some fans and pumps but with a large size and efficiency penalty. Not suitable for high-efficiency magnetic-bearing compressor motors. [hypothesis]; Induction or switched-reluctance motors without magnets: Feasible for fans and pumps at lower efficiency. Magnetic-bearing chillers largely rely on PM motors. [hypothesis]; Iron-nitride or other rare-earth-free magnets (Niron and others): Early commercial stage, not at scale before 2030. [hypothesis]; Buying alloy or magnets directly from China, or using recycled magnet swarf: China supply is the incumbent route but is export-control exposed. Recycling is small (USAR reports NdPr from recycled magnets). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ex-China metallisation is described as scarce. MP's NdPr metal is sold under a long-term GM supply agreement, and ReAlloys obtained priority off-take of about 80% of forecast NdPr metal at a processing facility in return for funding its upgrade. [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Shortage: NdPr oxide price forecast to rise to $90,000/t in 2026, and NdPr metal FOB reported at $159-179/kg in April 2026 (hypothesis, trade press snippets). [hypothesis] <https://www.miningweekly.com/article/ndpr-oxide-price-forecast-to-rise-to-90-000t-this-year-report-2026-02-02>; Pricing: Metal makers outside China with government support (MP via Department of Defense transactions) can secure long-term offtake. A price floor was part of the DoW deal, per my knowledge only. Not verified here. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Separated NdPr oxide (material; constrained: yes); Dysprosium and terbium oxides/metal (heavy rare earths) (material; constrained: yes); Magnet swarf and end-of-life magnet scrap (raw_material; constrained: unknown); Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes (chemical; constrained: unknown; terminal: Commodity process consumables.)
10. **Expansion equipment**: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces (equipment; constrained: yes)

### L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon (`rapid-solidification-ribbon-casting`)

Claims by class: management_projection 2, hypothesis 4 | priority low

1. **Product**: Production lines that pour molten iron-based alloy (Fe-Si-B for amorphous; Fe-Si-B-Nb-Cu for nanocrystalline) through a slot nozzle onto a fast-spinning, internally cooled copper wheel, making continuous ribbon about 18-30 micrometres thick and roughly 25-213 mm wide. Cooling rate about a million kelvin per second. Lines are proprietary, in-house builds (hypothesis).
2. **Demand growth to 2030**: About 8% a year for amorphous ribbon (USD 517M in 2025 to 894M in 2032 per one market report); the datacenter-transformer share could grow faster. Not verified. (Third-party market-research summary seen only as a search snippet; not opened.) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Amorphous-Nanocrystalline-Ribbons-Research-41812595>
3. **Makers**: 7 makers: 2 keep_flagged, 5 not_checked; listed: Qingdao Yunlu Advanced Materials Technology Co. (Shanghai STAR:688190), Advanced Technology & Materials Co. (AT&M / Antai Technology) (Shenzhen:000969)
4. **Capacity**: Proterial/Metglas new India plant initial about 30,000 t/yr (stated plan); total world capacity unknown, not found. (Only the Metglas India plan was found; no tonnage found for Yunlu, AT&M or others.) [management_projection] <https://www.pv-magazine-india.com/press-releases/proterial-to-establish-a-production-site-for-amorphous-metal-material-metglas-in-india>
5. **Capacity expansions**: Proterial (Metglas India Pvt Ltd); New amorphous ribbon plant, Sri City, Andhra Pradesh; adds about 30,000 t/yr initially; capex USD 77-80M phase 1; further USD 155-160M; construction Jan 2026, operation Oct 2026 (planned); announced [management_projection] <https://www.pv-magazine-india.com/press-releases/proterial-to-establish-a-production-site-for-amorphous-metal-material-metglas-in-india>
6. **Qualification and lead times**: The line itself is not qualified by customers; the ribbon is: transformer and inductor makers test core loss, lamination factor, thickness uniformity, brittleness and annealed magnetic properties, typically months of sample testing. Lead time to build a new casting line and reach saleable yield is likely 1-2 years (hypothesis).; lead time about 12-24 months for a new line (hypothesis) [hypothesis]
7. **Substitutes**: Grain-oriented or thin-gauge silicon steel (0.1 mm non-oriented) for motors and transformers: Feasible; cheaper and available but higher core loss at high frequency [hypothesis]; Ferrite or powder cores for high-frequency inductors: Feasible for lower power; lower saturation flux [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Iron, ferrosilicon, ferroboron and niobium/copper alloying feedstock (raw_material; constrained: no; terminal: Raw material)
10. **Expansion equipment**: Copper-alloy chill wheels, slot nozzles and crucibles (component; constrained: unknown); Casting line builders (in-house at Metglas, Yunlu, AT&M, VAC) (equipment; constrained: unknown)

### L4 Rotor retention sleeves and magnet coatings (`rotor-sleeve`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Carbon-fibre/epoxy (tension-wound, cured) or Inconel/titanium sleeve a few mm thick, interference-fitted over surface magnets for rotor speeds of about 20,000-90,000 rpm; magnets protected by Ni-Cu-Ni plating, epoxy or Parylene coating.
2. **Demand growth to 2030**: Unknown as a stand-alone figure; tracks growth of oil-free magnetic-bearing/PM-motor centrifugal chillers and high-speed fans and pumps for AI cooling. (No sourced figure found.) [unknown]
3. **Makers**: 1 makers: 1 not_checked
4. **Capacity**: Unknown (No capacity data found; sleeves are mostly made in-house or by small shops.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Spin test to about 1.2x rated speed, stress and fatigue analysis, thermal cycling, interference-fit control; qualified inside each compressor design. Lead time unknown. [hypothesis] <https://publications.aston.ac.uk/id/eprint/28525>
7. **Substitutes**: Inconel or titanium metal sleeve instead of carbon fibre: Proven and used, but higher eddy-current loss and weight; carbon fibre preferred above roughly 100 m/s surface speed [hypothesis]; Interior-magnet (buried) rotor designs that need no surface sleeve: Feasible at lower speeds; limited at very high speed [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Sintered NdFeB permanent magnets and rare earths (material; constrained: yes); Carbon fibre and epoxy prepreg (material; constrained: unknown)
10. **Expansion equipment**: Tension-controlled filament winding machines and curing ovens (equipment; constrained: unknown)

### L4 Samarium and cobalt for SmCo (`samarium-cobalt`)

Claims by class: verified 1, management_projection 1, hypothesis 7 | priority medium

1. **Product**: Sintered samarium-cobalt magnet blocks and their feed: samarium metal (99.9%+ rare-earth purity) alloyed with cobalt (plus iron, copper, zirconium) as SmCo5 or Sm2Co17 alloy powder, pressed in a magnetic field, sintered and heat-treated. Grades roughly 20-35 MGOe, usable to 250-350 C.
2. **Demand growth to 2030**: Not quantified. Qualitatively rising on defense/aerospace, robotics and non-China sourcing mandates; data center cooling use is small. (No SmCo-specific 2030 forecast found. A search summary relays Canaccord: non-China metal/alloy capacity reaches only 38,000 t by 2030, about half what new non-China magnet plants need.) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/012726-rare-earth-supply-bottlenecks-set-to-persist-in-2026>
3. [note kept private]
4. **Capacity**: Unknown. Global SmCo output is small (order of low thousands of tonnes per year, China majority) - own knowledge. (No capacity figure found in filings or search.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm>
5. **Capacity expansions**: USA Rare Earth (Less Common Metals); Evaluating production of yttrium, samarium and gadolinium oxides for North American defense and technology markets; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
6. **Qualification and lead times**: Aerospace/defense SmCo is qualified by customer and DFARS-type source rules (no China-origin SmCo or NdFeB for US DoD procurement, per USAR 10-Q); industrial motor use needs grade, demagnetization-temperature and corrosion testing in the rotor. Typical qualification 6-18 months (hypothesis).; lead time Hypothesis: 20-40 weeks for custom SmCo blocks outside China; not verified. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Sintered NdFeB with dysprosium/terbium for temperature (the parent node): Good to about 180-200 C but needs heavy rare earths, also export-controlled; the usual chiller-rotor choice [hypothesis]; Rotor cooling or other motor types (induction, switched-reluctance, ferrite; iron-nitride early stage): Feasible but loses efficiency/power density [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Samarium is among rare earths China put under export licensing (April 2025); USAR reports higher costs, delays and limited availability of samarium metal outside China. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Samarium reportedly trades at a huge premium in North America versus China (headline up to 346x; undated, treat cautiously). [hypothesis] <https://oilprice.com/Energy/Energy-General/Why-Is-This-Rare-Earth-Metal-346-Times-More-Expensive-In-America-Than-in-China.html>; Pricing: Western SmCo maker Arnold reportedly saw earnings double year over year in the quarter to December on defense demand (unverified summary). [hypothesis] <https://oilprice.com/Metals/Commodities/Pentagon-Suppliers-Warn-US-Wont-Have-Magnet-Capacity-By-2027.amp.html>
9. **Inputs (suppliers to the makers)**: Samarium oxide and samarium metal (rare-earth separation and metallization) (material; constrained: yes); Cobalt (metal) (raw_material; constrained: unknown; terminal: Primary metal)
10. **Expansion equipment**: Strip casters, jet mills, vacuum sintering furnaces (equipment; constrained: unknown)

### L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube (`zinc-arc-spray`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Zinc arc spray: high-purity zinc wire (typically about 99.99 percent, 1.6-3.2 mm; hypothesis from general industry knowledge) and twin-wire arc-spray guns with in-line tube feed; or zinc-bearing brazing flux as the alternative route.
2. **Demand growth to 2030**: Unknown; follows MPE tube and microchannel coil demand. Not separately quantified. (No source sizing zinc-spray demand was found; zinc consumed per tube is very small.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. No capacity figures found; arc-spray hardware is not a constraint (many vendors). (Only generic equipment vendors found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Corrosion qualification of coated tube/coil (salt-spray, SWAAT-type tests), zinc loading control and braze compatibility; customer and coil-maker approval of each tube source. Lead time to qualify a new tube source is likely months to a year (hypothesis).; lead time Equipment: weeks to months (hypothesis); process qualification longer. [hypothesis] <https://www.shapesbyhydro.com/en/knowledge/zinc-arc-spray-keeps-your-aluminium-tubes-working-longer/>
7. **Substitutes**: Zinc-bearing brazing flux (Zn flux coating) applied before brazing: Established alternative used by some coil makers; slightly different corrosion profile. [hypothesis]; Zinc-free long-life alloys or post-braze e-coat/polymer coatings (e.g. coil coatings): Partial; e-coat is used on finished coils, but does not replace sacrificial protection for all uses. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity zinc wire / zinc ingot (raw_material; constrained: no; terminal: Commodity metal.)
10. **Expansion equipment**: Twin-wire arc-spray guns and in-line tube integration (equipment; constrained: no)

### L5 CAB furnace muffle, mesh belt and nitrogen supply (`cab-furnace-components`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Nickel-chromium alloy woven mesh belt, welded alloy muffle or retort, and dry high-purity nitrogen (low oxygen, dew point below about -40 C). These specifications are hypothesis from general industry knowledge, not sourced.
2. **Demand growth to 2030**: unknown (No source found. Demand follows growth in liquid-cooling cold-plate and heat-exchanger brazing volume.) [unknown]
3. **Makers**: 2 makers: 1 keep_flagged, 1 not_checked; listed: SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG)
4. **Capacity**: unknown (No maker capacity disclosed. Seco/Warwick reports over 300 CAB systems installed worldwide (search snippet, not opened), which gives an installed base only.) [unknown] <https://secowarwick.com/wp-content/uploads/2025/03/CAB_Systems.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Belt and muffle must tolerate repeated 600 C cycling in nitrogen with flux residue (fluoride) attack, without shedding scale onto parts. Furnace builders typically specify their own spares. Lead times not found. [hypothesis]
7. **Substitutes**: Vacuum brazing furnaces (no flux, no nitrogen, no belt): Feasible for some plates but slower and costlier per part. Mesh-belt CAB remains the volume route. Class hypothesis. [hypothesis]; Batch (chamber) CAB furnaces without a mesh belt: Feasible for low-volume producers. Seco/Warwick offers a Universal CAB batch furnace. Class hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Nickel-chromium heat-resistant alloy wire and plate for belts and muffles (material; constrained: unknown); Industrial nitrogen (liquid or on-site generation) (chemical; constrained: no; terminal: Commodity gas from Linde, Air Liquide, Air Products)
10. **Expansion equipment**: unknown [unknown]
- Import warning: cab-furnace-components.substitutes[0]: no class; treated as hypothesis
- Import warning: cab-furnace-components.substitutes[1]: no class; treated as hypothesis

### L5 Premium H13 hot-work tool steel for extrusion dies (`h13-die-steel`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: AISI H13 / DIN 1.2344 / JIS SKD61 hot-work tool steel, premium ESR plus vacuum-degassed, supplied as forged, annealed blocks, bars and billets. Named premium products found: Uddeholm QRO 90 Supreme (ESR), voestalpine Superior H13 ESR, Carpenter Pyrotough 78, Crucible Nu-Die ESR.
2. **Demand growth to 2030**: unknown (No source found sizing H13 demand for data center cooling. Demand is derived from aluminium extrusion die consumption for MPE tube.) [unknown]
3. [note kept private]
4. **Capacity**: unknown (No source found for global or per-maker premium H13 capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Die shops qualify steel by supplier and grade on cleanliness, isotropy, hardness uniformity and heat-treat response. Typical industry practice, not sourced.; lead time unknown; one unverified supplier blog cited multi-week delays for large billets (from the map record) [hypothesis]
7. **Substitutes**: Other hot-work grades (H11, H10, H21, 1.2367) or non-ESR H13: High for lower-duty dies; premium ESR grades give longer die life for porthole dies. Hypothesis. [hypothesis]; Coated or nitrided dies, powder-metallurgy hot-work steels: Partial; these complement rather than replace H13. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Chromium, molybdenum and vanadium ferroalloys (raw_material; constrained: unknown; terminal: Commodity raw material)
10. **Expansion equipment**: ESR and vacuum degassing furnaces and open-die forging presses (equipment; constrained: unknown)
- Import warning: h13-die-steel.substitutes[0]: no class; treated as hypothesis
- Import warning: h13-die-steel.substitutes[1]: no class; treated as hypothesis

### L5 Horizontal extrusion presses (10-30 MN class, multi-strand) (`mpe-extrusion-presses`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: Horizontal direct extrusion press, roughly 10-30 MN (1,000-3,000 tonne) class, single or multi-strand, with high-pressure container, tooling and handling for thin-wall porthole extrusion (MPE tube). Supplied as a turnkey line (press, billet heater, puller, cooling, coiler).
2. **Demand growth to 2030**: Unknown. No press-specific demand number found. Demand follows aluminium extrusion capacity additions and MPE tube growth for HVAC, EV thermal and data center heat rejection. (Only generic market-research listings were returned (marketresearch.com and giiresearch.com titles); contents could not be opened.) [unknown] <https://www.giiresearch.com/report/ires1960341-aluminium-extrusion-press-market-by-press-type.html>
3. [note kept private]
4. **Capacity**: Unknown. No global annual press output or builder capacity found. (Not found in SEC filings or the single web search.) [unknown]
5. **Capacity expansions**: Alcomet AD (customer); Commissioned a new Presezzi 40 MN extrusion press in Bulgaria; first extrusion 10 Mar 2026. This is a demand-side install and 40 MN is above the 10-30 MN class.; 2026-03; completed [hypothesis] <https://bg.linkedin.com/in/monika-peeva-b7896a39a>
6. **Qualification and lead times**: Buyer qualification means a reference list of presses at similar force and extrusion ratio, a proven die and thin-wall process, and service support. Builders are often chosen on after-sales and energy efficiency. Chinese builders are used widely domestically. Hypothesis: delivery typically 12-24 months for a new press, but not sourced.; lead time Unknown. Not found. [hypothesis] <https://bg.linkedin.com/in/monika-peeva-b7896a39a>
7. **Substitutes**: Buy MPE tube from existing extruders (Chinese and others) instead of installing presses: Feasible near term. It moves the constraint to tube suppliers and does not remove the need for presses. [hypothesis]; Used or refurbished presses: Partly feasible. Refurbished presses are widely traded, but thin-wall MPE needs modern controls and precision. [hypothesis]; Alternative heat-exchanger tube (round copper or aluminium tube-fin, or stamped or formed plates): Feasible for some designs, with a performance and cost penalty versus MPE microchannel. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-pressure hydraulic pumps, cylinders and servo valves for heavy presses (component; constrained: unknown); Large steel forgings and castings for press frames, tie rods and containers (component; constrained: unknown); H13 hot-work tool steel (container liners and tooling) (material; constrained: unknown)
10. **Expansion equipment**: Heavy machine tools (large boring mills, gantry machining) for press building (equipment; constrained: unknown)
- Import warning: mpe-extrusion-presses.substitutes[0]: no class; treated as hypothesis
- Import warning: mpe-extrusion-presses.substitutes[1]: no class; treated as hypothesis
- Import warning: mpe-extrusion-presses.substitutes[2]: no class; treated as hypothesis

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
3. [note kept private]
4. **Capacity**: unknown (No capacity disclosure by Solvay or any other maker found. Solvay pages are marketing only.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Coil makers qualify flux through braze trials and process control: particle size, flux loading (g/m2), moisture and K/Al ratio, plus furnace dew point and oxygen levels. Variants (Li, Cs) tie to specific alloys and Mg-containing brazing sheet. Switching the flux supplier needs a re-run of braze, corrosion and leak-test validation. Lead time numbers were not found.; lead time unknown [hypothesis] <https://www.solvay.com/en/product/nocolok-li-flux>
7. **Substitutes**: Vacuum brazing without flux (Mg-bearing filler alloy): Feasible for some parts such as plate heat exchangers, but slower and costlier. Not used for high-volume microchannel coils. [hypothesis]; Flux-clad or pre-fluxed brazing sheet and fluxless CAB sheet with Ni or Si-modified surfaces: Partial. Still consumes the same flux chemistry, or needs special sheet. [hypothesis]; Other makers of equivalent KAlF4 flux (China, Japan, US): Multiple suppliers appear to exist, so Solvay is not a sole source. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid (chemical; constrained: unknown; terminal: Mined ore and commodity acid); Potassium hydroxide or potassium fluoride and aluminium hydroxide (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Fluoride-resistant reactors, filtration and drying/milling lines (equipment; constrained: unknown)

### L5 Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces (`ree-metallization-reduction`)

Claims by class: verified 2, management_projection 4, hypothesis 8 | priority high

1. **Product**: Dy and Tb metal (typically 99%+ rare-earth purity, ingot or lump), Dy-Fe and Tb-Fe master alloys, and Dy/Tb fluoride or hydride for grain-boundary diffusion; strip-cast NdFeB alloy that includes Dy/Tb. Exact buyer specs not found.
2. **Demand growth to 2030**: Not found for metallization specifically. Company target: REalloys Phase 2 plans 60 t Dy metal and 25 t Tb metal per year to support ~3,000 t of magnets by 2030 (management projection). Demand grows with NdFeB magnet output outside China. (Company plan only; no independent forecast read. The S&P Global DyTb oxide Oct 2026 report was a search result I could not open.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
3. [note kept private]
4. **Capacity**: Not known in total. Ex-China is small: 'around 400 tpy' for heavy rare earths outside China (one Fastmarkets snippet, unclear whether oxide or metal). No maker capacity figure for Dy/Tb metal outside China was confirmed. Planned: REalloys 50 tpa Dy/Tb metal by Q1 2028 (per map), 60 t Dy + 25 t Tb in Phase 2. (Search snippet only; no verified maker-level tonnage found. China holds the large majority of capacity (hypothesis).) [hypothesis] <https://www.fastmarkets.com/insights/us-demand-drives-sharp-increases-in-cip-global-terbium-dysprosium-prices/>
5. **Capacity expansions**: REalloys Inc. (NASDAQ:ALOY); Build Dy/Tb metallization facility with Saskatchewan Research Council (SRC); pilot arrangement, commercial-scale facility arrangement, and upgrade of SRC's rare earth processing facility; adds Phase 2 target up to 60 t Dy and 25 t Tb metal per year (map says ~50 tpa by Q1 2028); capex not found; Oxide 2H 2027; Dy/Tb metal 1H 2028; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Energy Fuels (NYSE American/TSX:UUUU); Acquired Australian Strategic Materials on Aug 28, 2026, gaining the Korean Metals Plant (KMP) that makes NdPr, Dy and Tb metals and NdFeB alloy; adds not found; capex not found; Closed 2026-08-28; completed [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; USA Rare Earth (NASDAQ:USAR); Expand Less Common Metals (UK) and plan a new LCM facility in France; oxides to be sent to LCM for conversion to metal and strip casting; adds not found; capex not found; not found; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; MP Materials (NYSE:MP); Extend heavy rare earth refining at Mountain Pass; expand Independence (Fort Worth) metal, alloy and magnet facility; second magnet plant in Northlake, Texas; adds not found; Dy/Tb metal capacity not stated; capex not found; 10X facility construction began spring 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; LS Eco Energy (Vietnam rare earth metal plant); Rare earth metal plant being built in Vietnam; Lynas to supply oxides, priority samarium; adds not found; capex not found; not found; under_construction [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/012726-rare-earth-supply-bottlenecks-set-to-persist-in-2026.html>
6. **Qualification and lead times**: Metal must meet magnet-maker purity and oxygen/fluorine limits and be qualified per batch by the magnet maker, then the magnet by the compressor-motor maker. REalloys describes a pilot arrangement 'to evaluate and define processing parameters for dysprosium and terbium metallization'. USA Rare Earth says separated oxides go to LCM 'for qualification and conversion'. Exact lead times not found.; lead time Unknown for qualification. New build: REalloys expects metal output in the first half of 2028, about 1.5 years from its Nov 2025 arrangements. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
7. **Substitutes**: Buy Dy/Tb metal or alloy from Chinese metallizers: Works today but exposed to Chinese export controls; that exposure is why ex-China plants are being built. [hypothesis]; Use less heavy rare earth (grain-boundary diffusion with Dy/Tb fluoride) or heavy-REE-free magnet grades: Still needs Dy/Tb in fluoride or metal form, so it reduces volume but not the conversion step. [hypothesis]; Skip metal: direct reduction-diffusion or oxide routes, or recycled magnet swarf converted to alloy: Early stage. USA Rare Earth reported dysprosium from recycled magnets (July 2026 S&P headline, not opened). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: MP Materials says its export products go primarily to Asia because of the region's metallization and magnet manufacturing capabilities, i.e. ex-China metallization is thin. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Ex-China Dy/Tb oxide priced about 16x China levels in Q3 2026 (from the parent map record; Benchmark, hypothesis). Fastmarkets reports sharp CIP price increases for Tb and Dy on US demand. [hypothesis] <https://www.fastmarkets.com/insights/us-demand-drives-sharp-increases-in-cip-global-terbium-dysprosium-prices/>; Pricing: Oxide-stage price spike, not confirmed for metallization tolling or metal margin. [hypothesis] <https://www.fastmarkets.com/insights/us-demand-drives-sharp-increases-in-cip-global-terbium-dysprosium-prices/>
9. **Inputs (suppliers to the makers)**: Dysprosium and terbium oxides (material; constrained: yes); Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte (chemical; constrained: unknown)
10. **Expansion equipment**: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles (equipment; constrained: unknown); Strip casters, jet mills, vacuum sintering furnaces (equipment; constrained: unknown)

### L5 Solvent-extraction separation circuits and extractants for heavy REE (`ree-solvent-extraction-separation`)

Claims by class: verified 2, management_projection 5, hypothesis 7, unknown 1 | priority high

1. **Product**: Multi-stage liquid-liquid solvent-extraction (SX) separation circuits (banks of hundreds of mixer-settlers) with organophosphorus or naphthenic-acid extractants, producing separated Dy2O3 and Tb4O7 oxide at 99.5% to 99.99% purity from mixed heavy rare-earth concentrate.
2. **Demand growth to 2030**: Not quantified from a primary source. Qualitatively strong: ex-China heavy REE separation is near zero today and Western governments and magnet makers are building for 2028 to 2030. (Bloomberg citing McKinsey (search snippet) says ex-China will meet under one fifth of Dy/Tb demand by 2035. Not opened, so hypothesis. Energy Fuels targets 200 to 300 tpy separated Dy+Tb by 2028 to 2030 (management projection).) [unknown] <https://www.bloomberg.com/graphics/2026-us-china-heavy-rare-earth-magnets-defense/>
3. [note kept private]
4. **Capacity**: Ex-China separated Dy+Tb is tiny: Lynas produced about 8 t of combined Dy and Tb in Q1 2026 (hypothesis, Bloomberg snippet); Lynas Malaysia heavy circuit designed for up to 1,500 tpy of heavy REE (mixed compound, not separated; hypothesis). Energy Fuels has on-spec Dy and Tb oxide only at pilot scale (kg). China about 98% of heavy separation capacity (hypothesis). (Capacities taken from search snippets and company filings; no independent total available.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (White Mesa Mill, Utah); Phase 1 circuit done 2024 (850 to 1,000 tpy NdPr); Phase 2 circuit planned for up to 6,000 tpy NdPr plus 200 to 300 tpy Dy+Tb; adds 200 to 300 tpy separated Dy+Tb (target); capex OSC conditional loan up to $725M (senior secured, 20-year); Phase 2 2028 to 2029; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm>; MP Materials (Mountain Pass, CA); Has SXH circuit (bulk heavy REE separation) and is adding dedicated heavy REE separation capacity under Apple recycling agreement; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth (Stillwater, OK); SX demonstration facility with 500+ planned mixer-settlers; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>; NioCorp (Elk Creek, NE); Planned Area 700 SX unit with Cyanex 801 and Cyanex 572 to produce didymium, Tb, Dy, Sc oxides; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm>; Iluka Resources (Eneabba, Australia); A$1.65bn integrated rare earth refinery for magnetic REE incl. Dy/Tb; adds unknown; capex A$1.65bn; unknown; under_construction [hypothesis] <https://www.bloomberg.com/graphics/2026-us-china-heavy-rare-earth-magnets-defense/>
6. **Qualification and lead times**: No formal customer qualification of the circuit itself; the output (Dy/Tb oxide) is qualified by magnet makers on purity, trace impurities and consistency. Circuit needs environmental and radioactive-materials permits (monazite feed), extractant supply, trained operators and long commissioning to steady state.; lead time Years: Energy Fuels Phase 1 took 2022 to 2024; Phase 2 expected 2028 to 2029 (management projection). Hypothesis: 2 to 4 years for new heavy circuits. [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm>
7. **Substitutes**: Magnet recycling feed (swarf, end-of-life) separated through the same SX circuits or shorter hydrometallurgical routes: Partial; still needs separation of Dy/Tb, but feed is easier. USA Rare Earth and MP (Apple) pursuing. [hypothesis]; Ion exchange or chromatography and membrane/ionic-liquid separation (e.g. ReElement, Phoenix Tailings): Early commercial; unproven at multi-hundred-tonne scale. [hypothesis]; Dy/Tb-free magnet designs (grain-boundary diffusion to cut heavy REE use, ferrite or Ce-based magnets, de-rating motors): Reduces but does not remove demand; high-temperature motors still need heavy REE. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ex-China Dy and Tb oxide priced about 16x China levels in Q3 2026 (parent record, Benchmark) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Shortage: Aclara CFO: no industrial-scale heavy REE facility outside China yet; Chinese controls on extractants P204/P507/N235/C272 suspended to Nov 2026 but revivable [hypothesis] <https://www.fastmarkets.com/insights/exim-banks-investment-in-aclaras-heavy-rare-earths-processing-facility-provides-financing-path-to-address-global-supply-concerns-cfo/>; Shortage: MP Materials (Apple deal) to install heavy REE separation capacity at Mountain Pass; Energy Fuels OSC conditional loan up to $725M [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Pricing: Ex-China Dy/Tb oxide at large premium to China; separators outside China have scarcity pricing and government offtake/loan support [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
9. **Inputs (suppliers to the makers)**: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid (chemical; constrained: yes); Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) (raw_material; constrained: yes); Magnet swarf and end-of-life magnet scrap (raw_material; constrained: unknown; terminal: Scrap stream)
10. **Expansion equipment**: Mixer-settler banks, pumps and organic-phase tankage for SX (equipment; constrained: unknown)

### L5 Precision wire EDM machines for die cutting (`wire-edm-machines`)

Claims by class: hypothesis 6 | priority low

1. **Product**: CNC wire-cut EDM, low-speed (single-pass wire) type with fine wire capability, auto wire threading, taper/4-axis cutting, few-micron accuracy, capable of thick tool-steel (H13) die blocks. Specification is from general knowledge; no vendor spec sheet was read.
2. **Demand growth to 2030**: About 4-8% CAGR to 2030 for the global wire EDM market (estimates conflict: LP Information US$6.1bn in 2024 to US$9.5bn in 2030 = 7.6% CAGR; another report US$2.5-3.0bn with 4-6% CAGR). Not specific to cooling dies. (Paid market-research summaries seen only as search snippets; sizes differ by 2x.) [hypothesis] <https://marketpublishers.com/report/industry/other_industries/global-cnc-wire-edm-machine-market-growth-2024-2030.html>
3. [note kept private]
4. **Capacity**: Unknown; no unit-output data found. Industry reports say top 5 (Mitsubishi Electric, GF, Makino, Sodick, CHMER) hold about 47% of revenue; Mitsubishi Electric over 15%. (Search snippet of paid report; not opened.) [hypothesis] <https://www.marketresearch.com/QYResearch-Group-v3531/CNC-EDM-Machine-Global-Share-41094915>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Buyer qualifies by trial cuts on its own die steel to check accuracy, surface finish and wire-break rate; no formal certification. Lead time not found; typically months for high-end machines (hypothesis).; lead time unknown [hypothesis]
7. **Substitutes**: Sinker EDM, or 5-axis milling/jig grinding for part of the geometry: Poor for 0.2-0.4 mm thin webs in hardened steel; wire EDM is the standard method [hypothesis]; Chinese high-speed reciprocating wire-cut machines or Taiwanese CHMER/Excetek machines: Feasible for rough and mid-accuracy cuts; finishing precision lower [hypothesis]; Outsourcing die cutting to a die shop that already owns the machines: High [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: EDM brass and coated wire (material; constrained: unknown); Machine bases, linear guides, scales, servo and CNC controls (component; constrained: unknown; terminal: Generic machine-tool components, not decomposed here)
10. **Expansion equipment**: unknown [unknown]

### L6 Fluoride-resistant reactors, filtration and drying/milling lines (`fluoride-reactors-dryers`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Process plant for making potassium fluoroaluminate flux: reaction vessels that survive hot hydrofluoric acid and fluoride slurries (fluoropolymer-lined steel, rubber-lined steel, Hastelloy-type nickel alloy, graphite), filter presses or centrifuges, flash/spray or rotary dryers, and mills/classifiers producing a fine white powder of controlled particle size.
2. **Demand growth to 2030**: Unknown; follows flux capacity additions, which follow demand for brazed aluminium heat exchangers (No source found quantifying equipment demand.) [unknown]
3. **Makers**: 4 makers: 1 keep_flagged, 3 not_checked; listed: GMM Pfaudler Ltd (NSE:GMMPFAUDLR)
4. **Capacity**: Unknown; built to order, no meaningful installed-capacity figure (Not researched beyond one search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: HF-service design (material selection, lining integrity, safety/containment), pressure-vessel codes, and particle-size and purity control for the flux powder. Glass lining is generally unsuitable for HF (hypothesis, to verify).; lead time Unknown; custom lined or alloy vessels typically take months (hypothesis) [hypothesis] <https://www.gmmpfaudler.com/product-lines/pfaudler-1>
7. **Substitutes**: Fluoropolymer (PTFE/PFA) lined steel vessels vs Hastelloy or other nickel alloy vs graphite or rubber lining: Interchangeable by service condition and temperature; all are established practice (hypothesis) [hypothesis]; Buy flux from an existing maker instead of building plant: Not a substitute for a new flux maker [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: HF-resistant alloys and linings (Hastelloy/Monel, PTFE/PFA lining) (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks (`h13-esr-die-steel`)

Claims by class: verified 1, hypothesis 8, unknown 1 | priority low

1. **Product**: AISI H13 / DIN 1.2344 / JIS SKD61 / GB 4Cr5MoSiV1 hot-work tool steel (about 0.40C, 5.2Cr, 1.4Mo, 1.0V, 1.0Si). Premium quality: ESR or VAR remelted, or vacuum-degassed with low sulphur and oxygen, to NADCA #207 or similar cleanliness and microstructure standards. Delivered as forged, annealed (about 180-230 HB) blocks, flats or rounds, typically 200-800 mm sections for extrusion tooling.
2. **Demand growth to 2030**: Unknown for this steel specifically. A market-research page (not authoritative) gives only generic growth for hot-work die steels. Demand follows aluminium extrusion die consumption, which is mature, at about GDP-like growth. The microchannel-tube slice of AI cooling is a negligible fraction of tool-steel volume. (No primary source found. Based on my own inference and a web snippet.) [hypothesis] <https://reportsanddata.com/report-detail/hot-work-die-steels-market>
3. **Makers**: 4 makers: 1 keep, 1 keep_flagged, 2 not_checked; listed: voestalpine High Performance Metals (Böhler / Uddeholm) (Vienna:VOE), Daido Steel (Tokyo:5471)
4. **Capacity**: Unknown. No total or per-mill capacity found in primary sources. (Mills do not disclose H13 ESR tonnage. SEC full-text search returned no hits for H13, ESR or premium tool steel from relevant makers.) [unknown]
5. **Capacity expansions**: Daido Steel; Upgraded hot-work die steel grades for large aluminium casting dies (a product launch, not a capacity addition).; 2024-03; completed [hypothesis] <https://markwideresearch.com/special-steel-for-mold-market>
6. **Qualification and lead times**: Die shops and extruders specify cleanliness and isotropy (NADCA 207 / premium grade), ultrasonic testing, and heat-treat response. Switching mills typically needs trial dies and a few die-life cycles (months). Mill lead time for large ESR blocks is described only as multi-week in an unverified blog.; lead time Several weeks to a few months for large ESR billets (unverified). [hypothesis] <https://www.voestalpine.com/highperformancemetals/canada/en-ca/products/superior-h13/>
7. **Substitutes**: Standard (non-remelted) vacuum-degassed H13: High. It is common, shorter die life on thin-wall dies, and it is a fallback if premium supply is tight. [hypothesis]; Premium proprietary hot-work grades (Uddeholm Orvar Supreme, Böhler W302 ISOBLOC, Daido DHA-WORLD / DH31-EX, Proterial DAC-MAGIC): High. They are premium-H13 alternatives, mostly from the same mills. [hypothesis]; Chinese 4Cr5MoSiV1 ESR (domestic mills): High on price. Tier-1 extruders vary in acceptance. [hypothesis]; Powder-metallurgy or higher-alloy hot-work steels, coated or nitrided dies: Medium. They cost more and are used for the hardest dies. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A generic market-report claim says ESR and vacuum remelting capacity is limited in strong-demand periods and premium-grade lead times are extending. This is unverified. [hypothesis] <https://reportsanddata.com/report-detail/hot-work-die-steels-market>; Pricing: No price increase, allocation or prepayment evidence found. [verified] <https://www.voestalpine.com/highperformancemetals/en/product-category/hot-work-tool-steels/>
9. **Inputs (suppliers to the makers)**: Chromium, molybdenum and vanadium alloy additions (raw_material; constrained: unknown; terminal: Commodity ferroalloys)
10. **Expansion equipment**: ESR/VAR remelting furnaces and large open-die forging presses (equipment; constrained: unknown); 5-axis milling, wire/sinker EDM and jig grinders for micron die making (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 CRAH units, CRAC units, air handlers and fan walls `crah-fanwalls` (researched)
  - L2 Chilled-water coils (copper tube, aluminium fin) `chilled-water-coils` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (researched; constrained: unknown)
    - L3 Aluminium fin stock foil `aluminium-fin-stock` (not researched; terminal: Commodity rolled aluminium; constrained: unknown)
    - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (researched; constrained: unknown)
      - L4 Refined copper cathode / billet `copper-cathode-ofhc` (not researched; terminal: Mined and refined commodity; constrained: unknown)
      - L4 Tube extrusion, drawing and inner-groove forming lines `tube-drawing-equipment` (not researched; constrained: unknown)
    - L3 Progressive fin presses and expanders `fin-press-tooling` (not researched; constrained: unknown)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (researched; constrained: unknown)
    - L3 High-speed rotor balancing, automatic winding and motor test equipment `rotor-balancing-winding-equipment` (researched; constrained: unknown)
      - L4 Precision spindles, bearings and machine bases for balancing machines `precision-machine-castings-spindles` (not researched; constrained: unknown)
      - L4 Servo drives, controllers and precision wire-tension components `servo-motion-control-components` (not researched; constrained: no)
    - L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers `power-semis-sic-igbt` (researched; constrained: unknown)
      - L4 200 mm silicon wafer fab capacity for IGBT dies `8-inch-silicon-wafer-foundry` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 4H-SiC substrates (150/200 mm) `sic-substrates` (not researched; constrained: yes)
      - L4 AlSiC baseplates and DBC/AMB ceramic substrates (Si3N4/AlN) `alsic-baseplates-dbc-amb-substrates` (not researched; constrained: unknown)
      - L4 Isolated gate-driver ICs and DSP/microcontrollers `gate-driver-ics-dsp-controllers` (not researched; constrained: unknown)
      - L4 Power module packaging equipment (silver sintering, wire/ribbon bonding, vacuum soldering, die attach) `power-module-packaging-equipment` (not researched; constrained: unknown)
      - L4 SiC PVT crystal growth furnaces (induction-heated) `pvt-sic-growth-furnaces` (not researched; constrained: unknown)
      - L4 Wafer-level and module burn-in and test systems for SiC and IGBT `power-device-burn-in-test` (not researched; constrained: unknown)
    - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown)
      - L4 Dysprosium and terbium oxides/metal (heavy rare earths) `heavy-rare-earths-dy-tb` (researched; constrained: yes)
        - L5 Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces `ree-metallization-reduction` (researched; constrained: yes)
          - L6 Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte `hydrofluoric-acid-calcium-reductant` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L6 Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles `rare-earth-metal-vacuum-reduction-furnaces` (not researched; constrained: unknown)
        - L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) `heavy-ree-feedstock-ionic-clay-monazite` (not researched; terminal: Mined ore/concentrate; constrained: yes)
        - L5 Magnet swarf and end-of-life magnet scrap `magnet-swarf-recycling-feed` (not researched; constrained: unknown)
        - L5 Solvent-extraction separation circuits and extractants for heavy REE `ree-solvent-extraction-separation` (researched; constrained: unknown)
          - L6 Mixer-settler banks, pumps and organic-phase tankage for SX `mixer-settler-banks` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L6 Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid `rare-earth-extractants-acids` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 NdPr metal and strip-cast alloy `ndpr-metal-alloy` (researched; constrained: yes)
        - L5 Magnet swarf and end-of-life magnet scrap `magnet-swarf-recycling-feed` (not researched; constrained: unknown) (seen above)
        - L5 Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces `electrolysis-furnaces-metallization` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L5 Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes `fluoride-salts-neodymium-fluoride` (not researched; terminal: Commodity process consumables.; constrained: unknown)
        - L5 Separated NdPr oxide `ndpr-oxide` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 Rotor retention sleeves and magnet coatings `rotor-sleeve` (researched; constrained: unknown)
      - L4 Samarium and cobalt for SmCo `samarium-cobalt` (researched; constrained: unknown)
        - L5 Cobalt (metal) `cobalt` (not researched; terminal: Primary metal; constrained: unknown)
        - L5 Samarium oxide and samarium metal (rare-earth separation and metallization) `samarium-oxide-metal` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 Strip casters, jet mills, vacuum sintering furnaces `magnet-furnaces-strip-caster` (researched; constrained: yes)
        - L5 Medium-frequency induction power supplies `mf-induction-power-supplies` (not researched; constrained: unknown)
        - L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements `vacuum-furnace-hot-zones` (not researched; constrained: unknown)
        - L5 Vacuum induction, arc and electroslag furnaces `vim-var-esr-furnaces` (not researched; constrained: yes)
    - L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors `thin-gauge-electrical-steel` (researched; constrained: unknown)
      - L4 Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) `cold-rolling-mills-thin-strip` (researched; constrained: unknown)
        - L5 Hardened work rolls and backup rolls for 20-high mills `mill-work-rolls` (not researched; constrained: unknown)
        - L5 High-temperature annealing furnaces `goes-annealing-furnaces` (not researched; constrained: unknown)
      - L4 High-purity iron, ferrosilicon, boron, niobium inputs `high-silicon-feedstock-pig-iron` (not researched; terminal: Commodity alloy and ore inputs; constrained: no)
      - L4 Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon `rapid-solidification-ribbon-casting` (researched; constrained: unknown)
        - L5 Casting line builders (in-house at Metglas, Yunlu, AT&M, VAC) `ribbon-casting-line-builders` (not researched; constrained: unknown)
        - L5 Copper-alloy chill wheels, slot nozzles and crucibles `copper-chromium-casting-wheels` (not researched; constrained: unknown)
        - L5 Iron, ferrosilicon, ferroboron and niobium/copper alloying feedstock `iron-boron-ferroalloys` (not researched; terminal: Raw material; constrained: no)
      - L4 Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) `lamination-stamping-bonding-tooling` (researched; constrained: unknown)
        - L5 High-speed precision stamping presses and die-grinding/wire-EDM machines `high-speed-stamping-presses` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Insulating coating and self-bonding varnish for laminations `bonding-varnish-adhesives` (not researched; constrained: unknown)
        - L5 Stress-relief annealing furnaces `lamination-annealing-furnaces` (not researched; constrained: unknown)
        - L5 Tungsten carbide and tool steel for progressive dies `progressive-die-tool-steel-carbide` (not researched; constrained: unknown)
  - L2 Fin presses, tube expanders and brazing lines for coils `coil-fin-press-tube-expander` (not researched; constrained: unknown)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched; constrained: unknown)
    - L3 Aluminium brazing sheet, fin stock and header material `brazing-sheet-fin` (researched; constrained: unknown)
      - L4 Cladding hot-roll bonding and thin-gauge cold rolling mills `cladding-rolling-mills` (researched; constrained: unknown)
        - L5 Mill work rolls, roll grinders and strip annealing furnaces for aluminium `rolling-mill-work-rolls-and-annealing` (not researched; constrained: unknown)
      - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown)
        - L5 CAB furnace muffle, mesh belt and nitrogen supply `cab-furnace-components` (researched; constrained: unknown)
          - L6 Industrial nitrogen (liquid or on-site generation) `industrial-nitrogen-supply` (not researched; terminal: Commodity gas from Linde, Air Liquide, Air Products; constrained: no)
          - L6 Nickel-chromium heat-resistant alloy wire and plate for belts and muffles `nickel-chromium-alloy-wire` (not researched; constrained: unknown)
        - L5 Potassium fluoroaluminate brazing flux (Nocolok-type) and fluorspar-derived inputs `nocolok-flux-fluoroaluminate` (researched; constrained: unknown)
          - L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid `acid-grade-fluorspar-hf` (not researched; terminal: Mined raw material and basic acid; constrained: unknown)
          - L6 Fluoride-resistant reactors, filtration and drying/milling lines `fluoride-reactors-dryers` (researched; constrained: unknown)
            - L7 HF-resistant alloys and linings (Hastelloy/Monel, PTFE/PFA lining) `hf-resistant-alloys-linings` (not researched; constrained: unknown)
          - L6 Potassium hydroxide or potassium fluoride and aluminium hydroxide `potassium-hydroxide-fluoride` (not researched; terminal: Commodity chemical; constrained: no)
      - L4 Primary aluminium, Al-Si cladding alloy and rolling slab `aluminium-ingot-rolling-slab` (not researched; terminal: Commodity metal; constrained: no)
    - L3 Aluminium multi-port extruded (MPE) flat tube `multiport-tube` (researched; constrained: unknown)
      - L4 H13 hot-work tool steel and die nitriding `extrusion-die-steel` (not researched; terminal: Commodity tool steel and generic machining.; constrained: no)
      - L4 Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet `mpe-billet-3003` (researched; constrained: no)
        - L5 DC casting tables and homogenising furnaces for billet `casthouse-dc-casting-homogenising-furnaces` (not researched; constrained: unknown)
        - L5 Horizontal extrusion presses (10-30 MN class, multi-strand) `mpe-extrusion-presses` (researched; constrained: unknown)
          - L6 Heavy machine tools (large boring mills, gantry machining) for press building `heavy-machining-boring-capacity` (not researched; constrained: unknown)
          - L6 High-pressure hydraulic pumps, cylinders and servo valves for heavy presses `hydraulic-pumps-valves-heavy-press` (not researched; constrained: unknown)
          - L6 Large steel forgings and castings for press frames, tie rods and containers `heavy-steel-forgings-castings-press-frames` (not researched; constrained: unknown)
      - L4 Multi-port (porthole) extrusion presses and precision dies `mpe-extrusion-presses-dies` (researched; constrained: unknown)
        - L5 Horizontal extrusion presses (10-30 MN class, multi-strand) `mpe-extrusion-presses` (researched; constrained: unknown) (seen above)
        - L5 Porthole/multi-port precision dies and mandrels (H13 die steel, wire-EDM, nitriding) `mpe-precision-dies` (researched; constrained: unknown)
          - L6 Premium ESR/vacuum-degassed H13 hot-work die steel blocks `h13-esr-die-steel` (researched; constrained: unknown)
            - L7 5-axis milling, wire/sinker EDM and jig grinders for micron die making `tool-steel-edm-5axis-machines` (not researched; constrained: unknown)
            - L7 Chromium, molybdenum and vanadium alloy additions `ferroalloys-cr-mo-v` (not researched; terminal: Commodity raw material; constrained: unknown)
            - L7 ESR/VAR remelting furnaces and large open-die forging presses `esr-furnaces-forging-presses` (not researched; constrained: unknown)
          - L6 Vacuum heat treatment and gas/plasma nitriding services `nitriding-heat-treat` (not researched; terminal: Commodity heat-treatment service; constrained: no)
        - L5 Precision wire EDM machines for die cutting `wire-edm-machines` (researched; constrained: no)
          - L6 EDM brass and coated wire `edm-wire-electrode` (not researched; constrained: unknown)
          - L6 Machine bases, linear guides, scales, servo and CNC controls `precision-ceramic-granite-frames` (not researched; terminal: Generic machine-tool components, not decomposed here; constrained: unknown)
        - L5 Premium H13 hot-work tool steel for extrusion dies `h13-die-steel` (researched; constrained: unknown)
          - L6 ESR and vacuum degassing furnaces and open-die forging presses `esr-vacuum-remelting-furnaces` (not researched; constrained: unknown)
          - L7 Chromium, molybdenum and vanadium alloy additions `ferroalloys-cr-mo-v` (not researched; terminal: Commodity raw material; constrained: unknown) (seen above)
      - L4 Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube `zinc-arc-spray` (researched; constrained: unknown)
        - L5 High-purity zinc wire / zinc ingot `zinc-wire-high-purity` (not researched; terminal: Commodity metal.; constrained: no)
        - L5 Twin-wire arc-spray guns and in-line tube integration `arc-spray-guns-in-line` (not researched; constrained: no)
    - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown) (seen above)
    - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (researched; constrained: no)
      - L5 Helium (tracer gas) `helium-gas` (not researched; terminal: Raw gas; constrained: unknown)
      - L5 Turbomolecular vacuum pumps and mass spectrometer sensors `mass-spectrometer-vacuum-pumps` (not researched; constrained: unknown)
  - L2 Sheet steel, aluminium and copper tube `sheet-steel-aluminium-copper` (not researched; terminal: Raw commodities; constrained: no)
  - L2 Variable frequency drives and motor controls `vfd` (researched; constrained: unknown)
    - L3 DC-link film and electrolytic capacitors and heat sinks `drive-dc-link-capacitors` (not researched; constrained: unknown)
    - L3 Drive assembly, SMT and full-load test equipment `drive-assembly-test-equipment` (not researched; terminal: Generic.; constrained: no)
    - L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers `power-semis-sic-igbt` (researched; constrained: unknown) (seen above)
- L1 Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) `cdu` (researched)
  - L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) `bphe` (researched; constrained: unknown)
    - L3 316/304 stainless steel strip for plates `stainless-strip-316` (not researched; constrained: unknown)
    - L3 Copper and nickel brazing foil/paste `braze-filler-copper-nickel` (not researched; constrained: unknown)
    - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (researched; constrained: unknown) (seen above)
    - L3 Vacuum brazing furnaces and plate presses `vacuum-brazing-furnaces` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown) (seen above)
  - L2 Circulation pumps (centrifugal and canned-motor) `pumps` (researched; constrained: unknown)
    - L3 CNC machining centers, balancing and hydraulic test rigs `cnc-machining-and-pump-test-rigs` (not researched; constrained: unknown)
    - L3 Cast and machined pump housings and impellers (cast iron, stainless steel, bronze) `pump-castings-impellers` (not researched; constrained: no)
    - L3 Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps `pump-motors-and-drives` (not researched; constrained: unknown)
    - L3 Mechanical seals, carbon/ceramic bearings `mechanical-seals-bearings` (not researched; terminal: Mature commodity components; constrained: no)
  - L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) `quick-disconnects` (researched; constrained: unknown)
    - L3 CNC multi-axis and Swiss-type turning centers `cnc-swiss-turning-machines` (not researched; constrained: unknown)
    - L3 EPDM and fluoroelastomer seals and EPDM/PTFE hose compound `epdm-fkm-seals` (not researched; constrained: unknown)
    - L3 Helium leak testing and cleanroom assembly lines `helium-leak-test-cleanroom-assembly` (not researched; constrained: unknown)
    - L3 Precision-machined stainless steel (316L), brass and aluminium coupling bodies `stainless-brass-machined-bodies` (not researched; constrained: unknown)
    - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (researched; constrained: no) (seen above)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched; constrained: unknown) (seen above)
  - L2 Valves, sensors and electronic expansion valves `valves-controls` (researched; constrained: unknown)
    - L3 Brass forgings and stainless valve bodies `brass-stainless-valve-bodies` (not researched; terminal: Commodity metal parts; constrained: no)
    - L3 Stepper motors, actuator motors and control electronics `stepper-motors-actuator-electronics` (not researched; constrained: no)
    - L3 Valve assembly, leak and flow test equipment `valve-assembly-test-equipment` (not researched; constrained: unknown)
  - L2 Variable frequency drives and motor controls `vfd` (researched; constrained: unknown) (seen above)
- L1 Data center chillers (air-cooled and water-cooled; centrifugal incl. oil-free magnetic-bearing, screw, scroll) `chillers` (researched)
  - L2 Brazed plate heat exchangers (stainless, copper- or nickel-brazed) `bphe` (researched; constrained: unknown) (seen above)
  - L2 Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) `chiller-compressors` (researched; constrained: yes)
    - L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors `mag-bearing-motors` (researched)
      - L3 High-speed rotor balancing, automatic winding and motor test equipment `rotor-balancing-winding-equipment` (researched; constrained: unknown) (seen above)
      - L3 Power modules (SiC MOSFET / IGBT) and DSP controllers for high-frequency VFDs and bearing amplifiers `power-semis-sic-igbt` (researched; constrained: unknown) (seen above)
      - L3 Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings `rotor-sleeve-sensors` (researched; constrained: unknown)
        - L4 CNC filament-winding and shrink-fit presses for sleeves `filament-winding-machines` (not researched; constrained: unknown)
        - L4 Carbon fibre and filament-winding resin for rotor sleeves `carbon-fibre-prepreg` (not researched; constrained: no)
        - L4 Eddy-current and inductive position sensors and amplifier electronics `magnetic-position-sensor-electronics` (not researched; constrained: unknown)
        - L4 Inconel 718/625 bar and tube `superalloy-melt-stock` (not researched; constrained: unknown)
        - L4 Silicon nitride ceramic bearing elements `bearing-steels-si3n4` (not researched; constrained: unknown)
      - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown) (seen above)
      - L3 Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors `thin-gauge-electrical-steel` (researched; constrained: unknown) (seen above)
    - L3 High-speed impeller machining and rotor balancing equipment `precision-machining-balancing` (researched; constrained: unknown)
    - L3 Sintered NdFeB permanent magnets and rare earths `ndfeb-magnets` (researched; constrained: unknown) (seen above)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (researched; constrained: unknown) (seen above)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (researched; constrained: unknown) (seen above)
  - L2 Factory chiller test chambers and load banks (at rated load and ambient) `chiller-test-stands` (not researched; constrained: unknown)
  - L2 Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) `refrigerants` (researched; constrained: unknown)
    - L6 Acid-grade fluorspar (97% CaF2) and hydrofluoric acid `acid-grade-fluorspar-hf` (not researched; terminal: Mined raw material and basic acid; constrained: unknown) (seen above)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched; constrained: unknown) (seen above)
  - L2 Valves, sensors and electronic expansion valves `valves-controls` (researched; constrained: unknown) (seen above)
  - L2 Variable frequency drives and motor controls `vfd` (researched; constrained: unknown) (seen above)
- L1 Direct-to-chip cold plates and loop manifolds `cold-plates` (researched)
  - L2 Electroless nickel plating chemistry and lines `nickel-plating` (not researched; terminal: Mature surface finishing process; constrained: unknown)
  - L2 Helium and pressure-decay leak test systems `helium-leak-test-systems` (not researched; constrained: unknown)
  - L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) `quick-disconnects` (researched; constrained: unknown) (seen above)
  - L2 Skiving and CNC micro-machining centers `skiving-cnc-machines` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (researched; constrained: unknown) (seen above)
  - L4 Helium leak testing, skiving and microchannel machining equipment `leak-test-skiving` (researched; constrained: no) (seen above)
- L1 Dry coolers and adiabatic coolers (heat rejection) `dry-coolers` (researched)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (researched; constrained: unknown) (seen above)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (researched; constrained: unknown) (seen above)
  - L2 Microchannel heat exchanger coils (brazed aluminium) for dry coolers, condensers and coolant distribution units `microchannel-coils` (researched; constrained: unknown) (seen above)
  - L2 Variable frequency drives and motor controls `vfd` (researched; constrained: unknown) (seen above)
  - L3 Copper tube, copper plate and refrigeration-grade copper `copper-tube` (researched; constrained: unknown) (seen above)
  - L4 Controlled-atmosphere and vacuum brazing furnaces and nocolok flux `cab-brazing-furnaces` (researched; constrained: unknown) (seen above)
- L1 Immersion cooling tanks and dielectric fluids `immersion` (researched)
  - L2 Fluorinated two-phase fluids (HFE/fluoroketone) and fluorspar feedstock `fluorinated-two-phase-fluids` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
  - L2 GTL base oils / PAO / ester dielectric base stocks `gtl-base-oils-pao` (not researched; constrained: no)
  - L2 Stainless steel tank fabrication, pumps and plate heat exchangers `immersion-tank-fabrication` (not researched; terminal: Commodity fabrication; constrained: no)
- L1 Rear-door heat exchangers `rdhx` (researched)
  - L2 Copper-tube aluminium-fin and chilled-water coils `fin-tube-coils` (researched; constrained: unknown) (seen above)
  - L2 EC fans and motors for heat rejection and air handling `ec-fans` (researched; constrained: unknown) (seen above)
  - L2 Liquid cooling quick disconnects, manifolds and hoses (UQD/NVQD type) `quick-disconnects` (researched; constrained: unknown) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | [note kept private] | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. (new to the engine) | NYSE American (TSX: EF):UUUU | unknown (-) | moderate | heavy-rare-earths-dy-tb, ndfeb-magnets | [note kept private] | [note kept private] |
| MP Materials Corp. (new to the engine) | NYSE:MP | unknown (-) | moderate | ndfeb-magnets, heavy-rare-earths-dy-tb | Constraint: few non-China sintered magnet sources. Position: magnet revenue only began December 2025; target about 10,000 t/yr (10X commissioning from 2028); first separated Tb/Dy expected by end 2026. A DoW price floor on NdPr runs from 2025-10-01 to 2035-12-31 (research claim; verifier says no dat | [note kept private] |
| Modine Manufacturing (new to the engine) | NYSE:MOD | unknown (-) | moderate | microchannel-coils | [note kept private] | [note kept private] |
| REalloys Inc. (new to the engine) | Nasdaq:ALOY | unknown (-) | moderate | ndpr-metal-alloy, ree-metallization-reduction | Rare earth magnets need the oxide turned into metal and alloy first, and almost nobody outside China does that. REalloys is a small US company building ex-China metal capacity: it makes metals, alloys and magnet materials at Euclid, Ohio, and funded NdPr metallization units (about one third of the u | How much metal does it make today versus plan; is current Euclid output anything beyond DLA pilot volumes; Terms and counterparty of the ~80% off-take and who owns the processing facility; Dy/Tb metal |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | moderate | ndfeb-magnets, heavy-rare-earths-dy-tb | Constraint: ex-China magnet capacity. Stillwater plant 600 t/yr, first magnet sales September 2026; includes Serra Verde (Brazil) heavy rare earth supply. Verifier kept it (product confirmed). Known to the engine, so re-evaluation only. | [note kept private] |
| AirJoule Technologies Corp. | Nasdaq:AIRJ | unknown (-) | weak | dry-coolers, cdu | Dry coolers are the outdoor radiator-like units that dump heat from liquid-cooling loops without using water. AirJoule bought BitSink, which makes closed-loop dry coolers, CDUs, power distribution, and modular cooling-plus-power skids. AirJoule gave a preliminary 2027 BitSink revenue outlook of $15M | [note kept private] |
| Asia Vital Components (AVC) (new to the engine) | TWSE:3017 | unknown (-) | weak | cold-plates | Cold plates are the metal blocks with tiny channels that sit on a GPU and carry heat into the liquid. Taiwanese thermal-module firms reportedly supply most plates for Nvidia GB200/GB300 racks, and AVC is estimated at 40-50% share. If true it is a concentrated, qualification-gated supplier that is ne | [note kept private] |
| LU-VE S.p.A. (new to the engine) | Borsa Italiana (Euronext Milan):LUVE | unknown (-) | weak | microchannel-coils | [note kept private] | [note kept private] |
| Lynas Rare Earths (new to the engine) | ASX:LYC | unknown (-) | weak | heavy-rare-earths-dy-tb | Constraint: the only scaled ex-China Dy/Tb separator (Malaysia, since 2025), with a heavy circuit expansion starting the December 2026 quarter. Heavy product is marketed at a premium to Chinese benchmarks. Earnings lever: Dy/Tb is a small but growing share of revenue, and ex-China prices are far abo | [note kept private] |
| Magnetic Valley Technology (磁谷科技) (new to the engine) | Shanghai STAR Market:688448 | unknown (-) | weak | mag-bearing-motors | [note kept private] | [note kept private] |
| NN Inc. (new to the engine) | Nasdaq:NNBR | unknown (-) | weak | quick-disconnects | Quick disconnects are the leak-free couplings that let a server be unplugged from the coolant loop; every liquid-cooled rack uses dozens. NN Inc is a small precision-components maker that states in its 10-Q (2026-10-28) that its Data Center & Electric Grid end market includes liquid cooling connecto | [note kept private] |
| Neo Performance Materials (new to the engine) | TSX:NEO | unknown (-) | weak | ndfeb-magnets | Constraint: ex-China sintered NdFeB, with the Narva (Estonia) plant at 2,000 t/yr and phase 1B at 5,000 t/yr planned. A grant of up to EUR 126m from the EU Innovation Fund was reported around 2026-10-20. A grant is not a supply agreement. Earnings lever: Narva ramp against European localisation dema | [note kept private] |
| Nippon Kinzoku Co., Ltd. (new to the engine) | Tokyo Stock Exchange:5491 | unknown (-) | weak | thin-gauge-electrical-steel | [note kept private] | [note kept private] |
| SECO/WARWICK S.A. | Warsaw Stock Exchange (WSE):SWG | unknown (-) | weak | cab-brazing-furnaces | [note kept private] | [note kept private] |
| ULVAC, Inc. | TSE:6728 | unknown (-) | weak | magnet-furnaces-strip-caster | Strip casters (which turn molten magnet alloy into thin flakes) are the equipment gate that limits how fast ex-China NdPr alloy can grow. Energy Fuels says it needed a second one to go from 1,300 to 3,600 tpa. ULVAC builds vacuum induction melting furnaces, strip casters and continuous vacuum sinter | Share of ULVAC revenue from rare earth magnet equipment (likely small); Who else builds strip casters outside China (Japan: Shinko, Chuo; Germany: ALD/AMG; China: many); Order book and lead times for  |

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
- Dover (Waukesha Bearings): [note kept private]
- Advanced Technology & Materials (AT&M): Verifier dropped: amorphous/nanocrystalline strip, not electrical steel; evidence was a forum post.
- Iluka Resources: Verifier dropped: Eneabba refinery planned and not producing; evidence was an unverified industry report.
- China Northern Rare Earth: Verifier dropped (refuted): mostly light rare earths, not Dy/Tb.
- REalloys, IMC Rare Earths, NioCorp: Verifier dropped. Pre-revenue; do not make Dy/Tb today. NioCorp's Traxys agreement (2026-10-13, SEC exhibit) is signed but conditional on project financing and redacted.
- Novelis / Hindalco: Verifier dropped: no product evidence; Novelis has no stock of its own.
- Hailiang, Chalco, Stella Chemifa, Taiyuan Heavy Industry, Carpenter Technology: Verifier dropped: no primary evidence for the node.
- Sanhua, Zhejiang Yinlun, Yatai (Jiangsu Asia-Pacific Light Alloy): Not selected: no primary source for data center microchannel products (Sanhua well covered by analysts; Yinlun unsupported; Yatai over 90% automotive).
- AAON: Coils mostly captive to its own equipment; weak for the coil node.
- Norsk Hydro, Elval Halcor/Cenergy, Gränges, Constellium, UACJ, Kobe Steel, voestalpine: Large diversified aluminium or steel groups; data center cooling exposure remote or unquantified, no primary evidence. Elval Halcor entries are duplicated with the parent mislabelled (Viohalco versus Cenergy).
- SKF, Trane, Johnson Controls, Carrier: [note kept private]
- Arnold Magnetic (Compass Diversified): Product confirmed but it is one subsidiary of a diversified holding company; parent cap does not apply and earnings impact is diluted.
- Danieli: Press maker for the whole aluminium industry; no MPE-specific link; only a Hydro Suzhou press order, undated and automotive.
- Energy Fuels, MP Materials, USA Rare Earth (Less Common Metals), Lynas, Neo Performance Materials, Modine, LU-VE, SECO/WARWICK: Already on the engine's earlier shortlist for this chain.
- Trane, Carrier, JCI, Daikin, Mitsubishi Electric, Midea, Gree, Haier, Samsung, LG (chillers): [note kept private]
- Vertiv, Schneider, Eaton, Amphenol, Parker, Dover (CPC, SWEP), Flex, Super Micro, Sanmina, Delta Electronics: [note kept private]
- Capstone Energy Plus / Tecogen: Integrates dry coolers into microturbine/absorption chiller packages and sells small gas-engine chillers; not a data center chiller or dry cooler maker, and no constraint.
- Gates Industrial: Makes hoses and pumps for CDUs, not CDUs; large, and data center is a small share.
- Innventure (Accelsius), CoolIT (Ecolab), SuperX, Tecogen: Unverified product claims and no constraint evidence found in this pass; CoolIT is a private subsidiary.
- Ampco-Pittsburgh (Aerofin coils): SEC full-text search for finned-tube coil makers returned 0 hits; the company's coils are an OEM niche with no data center evidence. Fragmented, not constrained.
- [note kept private]
- Refrigerant and glycol producers (Chemours, Solstice, Arkema, Dow, LyondellBasell, Daikin): [note kept private]
- Evolution Metals & Technologies (EMAT): Magnet maker surfaced in SEC search; not a metal/alloy or cooling part in this pass.
- Chinese rare earth smelters (Northern Rare Earth, Shenghe, China Rare Earth, Xiamen Tungsten): Hold most NdPr and Dy/Tb metal supply, but no primary-source product evidence retrieved, and they are large state-linked caps and mostly not investable.

### Chain findings

- The bottleneck most clearly evidenced is at the chiller system level (Trane CEO: supplier capacity, not Trane plants, is the tighter constraint; chiller lead times set the construction calendar). Both statements are hypothesis (secondary reports). A compressor-specific shortage is NOT confirmed.
- The one verified commitment in the chain is Modine's March 2026 long-term capacity agreement with an unnamed data center customer (SEC 10-Q). The reported value (over $4B, $165M upfront) is unverified. It covers cooling products and chillers, and is not tied to microchannel coils.
- The hardest physical constraint found is upstream and far from cooling: ex-China Dy/Tb heavy rare earths (Chinese export controls since April 2025, ex-China price about 16x China). It reaches chillers only through high-temperature NdFeB rotor magnets, and the chiller-grade link is unconfirmed. Chiller demand is a tiny slice of Dy/Tb demand, so treat this as a related-chain lead, not a cooling play.
- Microchannel coil inputs show no shortage evidence: MPE tube, brazing sheet, fin stock, CAB furnaces, flux and dies all lack price, allocation or lead-time data. Only qualitative demand (Kaltra +250% y/y, Kibar's 26M lb additional fin stock forecast, both hypothesis) and a CRU headline on fin stock were found.
- Thin-gauge electrical steel and amorphous core material: no shortage found. Tightness in GOES is a transformer issue, a different node.
- Verifier corrections matter: ThermoKey is inside Vertiv, SECO/WARWICK is a furnace maker not a coil maker, Hanbell's listing is unconfirmed, Energy Fuels is NYSE American UUUU (not TSX:UUUU), and Modine is not confirmed as a microchannel maker.
- [note kept private]
- The sharpest constraint found is upstream in magnet materials, not in the cooling hardware: ex-China NdPr metal/alloy and Dy/Tb metal are scarce, with MP selling NdPr metal under a long-term GM agreement and REalloys targeting North American NdPr metal only from Q1 2027 (SEC 8-K 2026-11-13). Oil-free chiller compressors and CDU pumps use rare earth magnets, so this is an indirect risk to the cooling build-out.
- Metallization is the least-served rare earth step: MP says its exports go mainly to Asia because of Asia's metallization and magnet capability, and the Dy/Tb ex-China oxide price is reported at ~16x China levels (hypothesis from Benchmark via the map).
- Equipment is a hidden gate: Energy Fuels needed a second strip caster to go from 1,300 to 3,600 tpa alloy. ULVAC is the one confirmed vendor found; the others (ALD/AMG, SECO/WARWICK Retech) were not confirmed for NdFeB.
- [note kept private]
- [note kept private]
- Quick disconnects and cold plates look supplier-concentrated by qualification (Nvidia-spec parts) but the evidence is only the map and snippets; the Taiwanese thermal-module makers (AVC, Auras) are not covered by SEC tools and need exchange-filing work.
- [note kept private]
- Search budget: 1 of 2 web searches used; SEC searches for NN Inc, REalloys, AirJoule, dry coolers and NdPr metal were done. Items not checked: ULVAC's exchange filings, AVC/Auras filings, Envicool, Nitto Kohki, Fositek, and the 10-Q/A text of REalloys (quote extraction failed).

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| Energy Fuels | US Office of Strategic Capital (government) | 2026 | loan commitment | up to USD 725m | conditional, senior secured, 20-year tenor | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials | US Department of War | 2025-10 | price floor agreement plus offtake/investment transactions | NdPr price floor ~10 years to 2035 | Price Protection Agreement from 2025-10-01 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas | JARE (Japan) | 2026-03 | offtake with price floor | 5,000 t/yr NdPr, 50% of heavy output | USD 110/kg NdPr floor (trade press) | https://news.metal.com/es/newscontent/103799173-Lynas-Amends-Supply-Deal-with-JARE-Securing-5000-Tons-of-NdPr-and-Heavy-Rare-Earths-Annually |

## Dropped by verifiers (71)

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
- Aclara Resources (ree-solvent-extraction-separation): R&D/planned facility only, not a maker today. SEC search found no filings (Canadian filer).
- Ucore Rare Metals (ree-solvent-extraction-separation): Planned facility, evidence is a bare search listing; not a current maker.
- Gerdau (special steel segment) (h13-esr-die-steel): No evidence of premium ESR H13 die steel; generic special steel claim too weak.
- Live Ventures (Precision Marshall) (h13-esr-die-steel): Processor/distributor of purchased steel, not an ESR melter; submitter itself says so.
- Solvay (La Rochelle) and Shin-Etsu, Proterial, Sumitomo Metal Mining, TDK and others (ndpr-metal-alloy): Solvay separates oxides; magnet makers use alloy captively. No evidence any sells NdPr metal.
- Iluka Resources (ree-solvent-extraction-separation): Refinery under construction; not a maker today.
- NioCorp Developments (ree-solvent-extraction-separation): Planned only; not a maker today.
- Carpenter Technology (h13-esr-die-steel): Knowledge-only claim; drop until evidenced.
- SuperX AI Technology (cold-plates): By its own 20-F wording it is developing these products, so it is not a current maker. Drop as an R&D aspiration.
- Dana Inc (cold-plates): EV battery cold plates, a different grade and application; the agent itself flagged it as not a confirmed maker.
- Lennox International (Nortek Data Center Cooling) (crah-fanwalls): The evidence URL is Modine's 10-Q, not Lennox's. Quoting the Lennox 10-Q for data center returned nothing, and the SEC search for chillers did not surface Lennox as a data center maker. The Nortek own
- Loar Holdings (LMB Fans and Motors) (ec-fans): LMB makes tailor-made high-performance fans and motors for aerospace (confirmed by the Loar filing quote). It is a different grade from HVAC or data center EC fans.
- Franklin Electric Co. (pumps): Evidence is only a peer-list mention. Its products are groundwater and submersible pumps, not circulators.
- Pentair plc (Aurora, Myers) (pumps): Evidence is only a peer-list mention in another company's 10-K. Pentair is mainly pool and water treatment; HVAC circulation is not shown.
- Tsurumi Manufacturing (pumps): Drainage and submersible pumps; no circulation or cooling-loop evidence.
- Nanfang Pump Industry (pumps): No evidence of cooling-loop pumps; evidence is a homepage URL from memory.
- Kirloskar Brothers (pumps): No data center evidence; evidence is a homepage from memory.
- Jungwoo-Mueller (JV of Mueller Industries) (copper-tube): The Mueller 10-Q says Jungwoo-Mueller manufactures copper-based joining products (fittings), not tube. It is also an unlisted JV. If the intended maker is the parent, Mueller Industries is already a l
- Texas Instruments (power-semis-sic-igbt): Controllers and gate drivers, not power modules (the maker note says so).
- Power Integrations (power-semis-sic-igbt): Gate drivers, not IGBT or SiC modules. The maker note says so. The filing quote also shows it does not make modules.
- Luvata (Mitsubishi Materials) (fin-tube-coils): Luvata was sold by Mitsubishi Materials to a different owner; the ownership claim is unreliable. The evidence URL is the sec.gov homepage.
- Compass Diversified (Precision Strip and Foil) (lamination-stamping-bonding-tooling): Material supplier, not the stamping/tooling part. Drop from this node.
- Park-Ohio Holdings (Ajax TOCCO induction heating) (lamination-stamping-bonding-tooling): Evidence URL does not support the claim; induction heating is not lamination stamping or bonding tooling.
- Ono Sokki Co., Ltd. (rotor-balancing-winding-equipment): Different product (test and measurement).
- Hioki E.E. Corporation (rotor-balancing-winding-equipment): Test instruments, a different product.
- Meidensha Corporation (rotor-balancing-winding-equipment): Test systems, a different product.
- Chroma ATE Inc. (rotor-balancing-winding-equipment): Test equipment, not balancing or winding.
- Shimadzu Corporation (rotor-balancing-winding-equipment): Possibly discontinued; no evidence.
- Hurco Companies (precision-machining-balancing): Mid-range job-shop machines; no evidence for precision impeller machining.
- Hyundai WIA (precision-machining-balancing): No evidence tied to this part.
- Tongtai Machine & Tool (precision-machining-balancing): No evidence tied to this part.
- Jiangsu Dingsheng New Materials (cladding-rolling-mills): Speculative; no evidence.
- Constellium SE (cladding-rolling-mills): No brazing or fin stock evidence.
- Waukesha Bearings (Dover) (rotor-sleeve-sensors): Known for fluid-film bearings; no evidence tied to rotor sleeves or sensors for chillers.
- Novelis (mpe-billet-3003): Not a public company in its own right; billet is incidental. Original evidence (energy use) did not support billet.
- Toray Industries (rotor-sleeve): Fibre input supplier, not a sleeve maker; no evidence.
- Teijin (Tenax) (rotor-sleeve): Input supplier only, not a sleeve maker.
- Hexcel (rotor-sleeve): Input supplier only, not a sleeve maker.
- Carpenter Technology (rotor-sleeve): Alloy input, not a sleeve maker.
- USA Rare Earth (Less Common Metals) - samarium metal/alloy feed (samarium-cobalt): Not a SmCo magnet maker; at most a metal/alloy feed with constrained samarium supply, and a buyer of samarium. Does not make the part.
- Zinc wire suppliers (Umicore, Korea Zinc, Nyrstar) (zinc-arc-spray): Unsupported generic list; re-add a company only with a named product source.
- Amtech Systems (BTU International) (cab-furnace-components): Furnaces are for electronics and semiconductor processing, not aluminium controlled-atmosphere brazing components; SEC search for brazing furnace makers found no hits.
- Bosch Rexroth (hydraulic drives for presses) (mpe-extrusion-presses): Private and a component (drive) supplier, not a press builder, so out of scope for public makers.
- One Stop Systems (immersion): The 10-K says it engineers rugged compute with cooling designs. It is not a fluid or tank maker, so it does not supply this part.
- Dell Technologies (rdhx): System vendor that sells RDHx with racks. The only evidence is a snippet about a competitor's article. Not shown to make the part, so not listed as a maker.
- CITIC Heavy Industries (China First Heavy Industries) (mpe-extrusion-presses): No source for extrusion presses, and the listing is mixed up.
- Leonardo DRS (vfd): Naval and defense power conversion and drives. It does not sell to HVAC or data center cooling. Wrong market for this node.
- American Superconductor (AMSC) (vfd): Not a VFD maker. The filing only calls adjustable speed drives the costly alternative to its own products. Exclude, as the finder also said.
- Johnson Controls / Trane / Carrier (embedded chiller drives) (vfd): Three companies in one row with no listing. They are users of drives built into chillers. Evaluate them as chiller makers, not as makers of this part.
- Hurco Companies (leak-test-skiving): CNC milling machines, not leak-test or skiving equipment. The evidence URL is a generic EDGAR browse link. It is a machine-tool maker and not a maker of this part.
- Gates Industrial (pumps for CDUs) (cdu): Confirmation 2026-12-11: Gates makes data center pumps (and hoses/couplings) used inside CDUs, not the CDU itself. The claim already says pumps for CDUs, not CDUs, so it does not make CDUs.
- SuperX AI Technology (cdu): Confirmation 2026-12-11: The 20-F says CDUs are only under development through joint ventures, have generated no revenue and depend on JV partners. That is a plan, not production.
- Lennox International (chillers): Confirmation 2026-12-11: makes Industrial process chillers, condensing units, unit coolers and air-cooled condensers (commercial refrigeration), not this part; listed under dry-coolers instead.
- AAON (BASX) (cold-plates): Confirmation 2026-12-11: makes Coolant distribution units (CDUs) that feed server cold plates, not this part; listed under cdu instead.
- MP Materials Corp. (heavy-rare-earths-dy-tb): Confirmation 2026-12-11: MP's own filing on record says it expects to begin producing separated Tb and Dy only by end 2026, which is a forward plan, not production. Today it makes NdPr oxide, NdFeB ma
- USA Rare Earth, Inc. (ree-solvent-extraction-separation): Demo/planned, not commercial separation. Confirmation 2026-12-11: makes SX pilot and demo facility (planned 500+ mixer/settlers), plus metals and alloys through Less Common Metals, not this part; list

