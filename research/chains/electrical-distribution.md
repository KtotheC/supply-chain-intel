# AI data center electrical distribution: grid and site transformers, switchgear and the materials and parts they are built from

[note kept private]

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| US power transformer supply deficit (2025 est.) | ~30% power transformers; 6-10% distribution transformers (Wood Mackenzie, figures differ between pieces) | 2025 | https://www.woodmac.com/news/opinion/transformer-troubles-manufacturing-and-policy-constraints-hit-us-transformer-supply/ (via web search summary, not opened) |
| Average lead time, power transformers / generator step-up units | 128 weeks / 144 weeks (WoodMac Q2 2025 survey); GSU >160 weeks by Q1 2026 per one secondary report | Q2 2025 and Q1 2026 | https://www.woodmac.com/zh/news/opinion/supply-shortages-and-an-inflexible-market-give-rise-to-high-power-transformer-lead-times/ ; https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| US import dependence | ~80% of power transformers and ~50% of distribution transformers imported (estimate) | 2025-2026 | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ ; https://kitco.com/news/off-the-wire/2026-05-11/us-power-transformer-buyers-scramble-imports-factory-slots |
| Data center electrical equipment lead times (Applied Digital, AI Day deck filed with SEC) | Generator, UPS, switchgear, PDU lead times shown in weeks bands (e.g. 72-96 weeks for one item vs 8-12 in 2019); the deck chart is garbled in the extract, so item-to-number mapping is unreliable | 2019 vs 2025/26 | SEC 8-K exhibit, Applied Digital Corp. (APLD), snippet from engine full-text search, 2026 filing; URL not captured |
| New OEM capacity: Hitachi Energy Mississippi transformer plant | ~$528M (about 80bn yen), production from 2029, capacity more than doubled | 2026-2029 | https://dempa-digital.com/article/725911 (2026-09-20) via search snippet |
| New OEM capacity: Siemens Energy Charlotte transformer plant | $150M, production early 2027 | 2027 | Foley / Power Magazine via search snippet |
| Hyperscale campus transformer need example | Galaxy Helios: 6 main power transformers installed, 800 MW approved; +830 MW ERCOT approval Jan 2026 (total >1.6 GW) | 2025-2026 | Galaxy Digital 10-K/8-K, engine full-text search 2026 |
| Industry statement of GOES as constraint | Cleveland-Cliffs states it is the sole US GOES producer; GOES prices up almost 100% since Jan 2020 (WoodMac) | 2020-2026 | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm (10-Q 2026-10-20) for the proposed-rule/GOES risk language; price figure from WoodMac snippet |
| DOE distribution transformer efficiency rule | Forgent 10-K (FY ended 2026-06-30): meeting new standards will require amorphous steel instead of GOES in a portion of its transformers; amorphous steel price significantly higher than GOES | FY2026 | https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm (10-K filed 2026-09-15) |
| Not found | No primary source gives data-center-attributable transformer units, GW or $ per year through 2030. McKinsey 'transformer supercycle' and eenews '$65B US power equipment market' pieces exist (hypothesis, titles only). | to 2030 | https://www.mckinsey.com/industries/electric-power-and-natural-gas/our-insights/the-transformer-supercycle-why-demand-is-outrunning-supply |

## Tree

- **L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power)** `L0` (high, 0 makers)
  - **L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power)** `L0` (high, 0 makers) (seen above)
  - **L1 Busway, bus duct, UPS, static switches and PDUs (white-space power)** `busway-ups-pdu` (high, 14 makers)
    - **L2 Copper and aluminium busbar, bar and sheet** `copper-busbar-aluminium` (medium, 0 makers)
    - **L2 IGBT/SiC power modules and film capacitors for UPS** `power-semiconductors-drives` (high, 0 makers)
    - **L2 Low-voltage circuit breakers and tap-off switches** `lv-breakers-molded-case` (high, 0 makers)
    - **L2 Sheet-metal enclosures, laser cutting and busbar bending/plating equipment** `sheet-metal-fab-powder-coat` (medium, 0 makers)
    - **L2 UPS batteries (lithium-ion and VRLA)** `ups-batteries-lithium-vrla` (medium, 0 makers)
    - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 10 makers)
      - **L4 Continuous copper rod casting and rolling lines (Southwire SCR, Contirod type)** `rod-casting-lines` (medium, 0 makers)
      - **L4 Primary aluminum ingot (EC grade)** `aluminum-ingot-primary` (medium, 0 makers)
      - **L4 Refined copper cathode** `copper-cathode` (medium, 0 makers)
  - **L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)** `lpt` (high, 23 makers)
    - **L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials** `hv-bushings` (high, 8 makers)
      - **L3 Aluminium and copper conductor tubes and flanges** `alu-conductor-tubes` (medium, 0 makers)
      - **L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation** `ri-paper-resin-cores` (medium, 8 makers)
        - **L4 Bushing-grade epoxy resin, hardener and filler casting systems** `bushing-epoxy-system` (low, 5 makers)
          - **L5 Anhydride hardeners and silica/alumina fillers** `anhydride-hardeners-fillers` (medium, 0 makers)
          - **L5 Epichlorohydrin and bisphenol A feedstock** `epichlorohydrin-bisphenol-a` (medium, 0 makers)
        - **L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves** `vacuum-impregnation-curing-equipment` (low, 4 makers)
          - **L5 Industrial vacuum pump systems for impregnation chambers** `vacuum-pumps-for-impregnation` (medium, 0 makers)
          - **L6 Filled epoxy resin and anhydride hardener for vacuum impregnation** `epoxy-ris-resin` (low, 14 makers)
            - **L7 Anhydride hardener (hexahydrophthalic / methyl-hexahydrophthalic anhydride) and accelerator** `anhydride-hardener-mhhpa` (medium, 0 makers)
            - **L7 Silica or alumina mineral filler for casting resin** `mineral-filler-silica-alumina` (medium, 0 makers)
            - **L7 Vacuum resin mixing, degassing and impregnation plant** `vacuum-impregnation-mixing-equipment` (medium, 0 makers)
        - **L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores** `rip-core-paper-foil` (medium, 4 makers)
          - **L5 Aluminium foil for grading layers** `aluminium-grading-foil` (medium, 0 makers)
          - **L5 Creping and fine-paper machines for electrotechnical grades** `crepe-paper-machines` (low, 4 makers)
            - **L6 Yankee dryer cylinders and creping doctors** `steel-yankee-dryer-cylinder` (medium, 0 makers)
          - **L5 Low-conductivity softwood sulphate (kraft) pulp** `softwood-kraft-pulp` (medium, 0 makers)
          - **L5 Polyester nonwoven web for RIS cores** `rip-synthetic-nonwoven-web` (medium, 1 makers)
            - **L6 Filled epoxy resin and anhydride hardener for vacuum impregnation** `epoxy-ris-resin` (low, 14 makers) (seen above)
            - **L6 Polyester (PET) polymer chip** `pet-chip` (medium, 0 makers)
            - **L6 Spunbond nonwoven production lines (wide-width)** `pet-spunbond-lines` (low, 10 makers)
              - **L7 Melt pumps and extruders for polyester** `melt-pumps-extruders` (medium, 0 makers)
              - **L7 Spin packs, spinnerets and melt-distribution beams** `spin-packs-spinnerets` (medium, 0 makers)
              - **L7 Thermal calenders and winders for wide-width web** `nonwoven-calender-winder` (medium, 0 makers)
      - **L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings** `ceramic-porcelain` (low, 12 makers)
        - **L4 HTV silicone rubber compound and glass-fibre epoxy core rods/tubes** `silicone-rubber-htv-housing` (medium, 0 makers)
        - [note kept private]
          - **L5 Smelter/chemical-grade alumina and aluminium hydroxide feedstock** `bayer-alumina-hydrate-calcined` (medium, 0 makers)
        - **L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding** `ceramic-forming-sintering-equipment` (low, 10 makers)
        - **L4 Kaolin, ball clay, feldspar and quartz** `porcelain-clay-feldspar` (medium, 0 makers)
      - **L3 Porcelain and silicone-composite housings for bushings** `bushing-housings` (medium, 13 makers)
        - **L4 Glass-fibre epoxy hollow tubes** `frp-epoxy-tube` (medium, 0 makers)
        - **L4 HTV/LSR silicone rubber for insulator sheds** `silicone-rubber-htv` (medium, 0 makers)
        - [note kept private]
        - **L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding** `ceramic-forming-sintering-equipment` (low, 10 makers) (seen above)
        - **L4 Kaolin, ball clay, feldspar and quartz** `porcelain-clay-feldspar` (medium, 0 makers) (seen above)
      - **L3 UHV impulse/dielectric test and impregnation-curing equipment** `bushing-test-labs` (low, 4 makers)
        - **L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves** `vacuum-impregnation-curing-equipment` (low, 4 makers) (seen above)
        - **L4 High-voltage capacitors, resistors and measuring dividers for impulse generators** `high-voltage-capacitors-dividers` (medium, 0 makers)
    - **L2 Laminated transformer cores (cut, stacked, step-lap)** `core` (high, 10 makers)
      - **L3 Amorphous metal ribbon (iron-based, e.g. Metglas)** `amorphous` (medium, 3 makers)
        - **L4 Alloy feedstock: high-purity iron, ferroboron, silicon** `amorphous-alloy-feedstock` (medium, 0 makers)
        - **L4 Magnetic-field annealing furnaces for amorphous cores** `amorphous-annealing-furnaces` (medium, 0 makers)
        - **L4 Planar-flow melt-spinning casting lines** `rapid-solidification-ribbon-casting` (high, 0 makers)
      - **L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades** `goes` (high, 11 makers)
        - **L4 Ferrosilicon, pig iron/scrap, electricity** `goes-ferrosilicon-power` (medium, 0 makers)
        - **L4 High-purity MgO annealing separator and insulating coating chemicals** `goes-mgo-coating` (medium, 4 makers)
          - **L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines** `goes-mgo-kilns` (low, 2 makers)
            - **L6 Contamination-free fine mills and air classifiers for MgO** `fine-milling-classification` (medium, 0 makers)
            - **L6 Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces** `industrial-furnace-vendors` (medium, 0 makers)
          - **L5 Seawater/bittern magnesium hydroxide and calcined magnesite feedstock** `goes-mgo-feedstock` (medium, 0 makers)
          - **L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals** `goes-mgo-additives` (low, 16 makers)
            - **L6 Aluminium and magnesium phosphate coating solutions** `aluminium-magnesium-phosphate-solution` (medium, 0 makers)
            - **L6 Boric acid and borates** `boric-acid-borates` (medium, 0 makers)
            - **L6 Colloidal silica sol** `colloidal-silica-binders` (medium, 0 makers)
            - **L6 Fine anatase titanium dioxide** `titanium-dioxide-anatase-fine` (medium, 0 makers)
            - **L6 Rare-earth oxides (Ce, La, Y)** `rare-earth-oxides-additive` (medium, 0 makers)
            - **L6 Strontium and antimony compounds** `strontium-antimony-compounds` (medium, 0 makers)
        - **L4 High-temperature box annealing, decarburization and coating line furnaces for GOES** `goes-annealing-furnaces` (medium, 9 makers)
          - **L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry)** `goes-process-licences` (medium, 10 makers)
            - **L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control)** `goes-steelmaking-inhibitors` (medium, 0 makers)
            - **L6 High-purity, controlled-reactivity MgO annealing separator** `mgo-annealing-separator` (medium, 5 makers)
              - **L7 Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived)** `seawater-magnesium-hydroxide` (medium, 0 makers)
              - **L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO** `mgo-calcining-kilns` (medium, 12 makers)
                - **L8 Clean, low-contamination kiln lining and heat-resistant alloy tubes** `kiln-refractory-lining-high-purity` (medium, 0 makers)
                - **L8 Kiln, jet mill and classifier OEMs (see makers)** `mgo-kiln-makers-equipment` (medium, 0 makers)
                - **L8 Wear-resistant ceramic classifier wheels and jet mill liners** `jet-mill-classifier-wheels-ceramic` (medium, 0 makers)
              - **L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds)** `separator-additives` (low, 12 makers)
                - **L8 Antimony sulfate and oxychloride** `antimony-compounds` (medium, 0 makers)
                - **L8 Strontium and barium sulfates** `strontium-barium-sulfates` (medium, 0 makers)
                - **L8 Titanium dioxide, fine powder grade** `titanium-dioxide-fine-grade` (medium, 0 makers)
            - **L6 Phosphate/colloidal-silica tension insulation coating chemistry** `goes-insulation-coating` (low, 7 makers)
              - **L7 Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate)** `metal-phosphate-solutions` (medium, 0 makers)
              - **L7 Chromium-free additives (metal-compound particles, boric/molybdate compounds) and chromic anhydride** `coating-additives-chromium-free` (medium, 0 makers)
          - [note kept private]
            - **L6 FeCrAl, SiC and MoSi2 heating elements and radiant tubes** `furnace-heating-elements` (medium, 0 makers)
            - **L6 High-alumina and magnesia refractory bricks, castables and ceramic fibre** `refractory-bricks-castables-furnace` (medium, 0 makers)
            - **L6 Industrial hydrogen and nitrogen gas supply** `industrial-hydrogen-nitrogen-gas` (medium, 0 makers)
            - **L6 Turnkey GOES annealing furnace builders** `goes-annealing-furnace-builders` (medium, 0 makers)
          - **L5 Turnkey continuous decarburizing/coating lines** `turnkey-line-vendors` (medium, 5 makers)
            - **L6 Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems** `dcl-furnace-atmosphere-controls` (medium, 0 makers)
        - **L4 Laser domain-refinement (scribing) systems for Hi-B GOES** `goes-laser-scribing` (low, 4 makers)
          - **L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics** `high-power-fiber-laser` (low, 9 makers)
            - **L6 Fibre splicers and fibre-draw/preform equipment** `fibre-laser-assembly-equipment` (medium, 0 makers)
            - **L6 Galvanometer scanners, polygon scanners and f-theta lenses** `galvo-scanner-optics` (medium, 0 makers)
            - **L6 High-power fibre-coupled pump diodes (915/976 nm)** `laser-pump-diodes` (medium, 0 makers)
            - **L6 Ytterbium-doped double-clad specialty fibre** `yb-doped-fibre` (medium, 0 makers)
        - **L4 Laser/mechanical domain-refinement equipment** `goes-domain-refinement-lasers` (low, 1 makers)
          - **L7 High-power (kW class) continuous-wave fibre/CO2 lasers and scanning optics** `industrial-fiber-lasers-kw` (medium, 0 makers)
        - **L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands** `goes-inhibitor-slabs` (medium, 12 makers)
          - **L5 High-temperature slab reheat furnaces (induction or gas, >1,300 C)** `slab-induction-reheat-furnaces` (medium, 0 makers)
          - **L5 Slab casters and hot strip mills** `hot-strip-mills-casters` (medium, 0 makers)
          - **L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control)** `goes-steelmaking-inhibitors` (medium, 0 makers) (seen above)
        - **L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel** `goes-cold-rolling-mills` (medium, 7 makers)
          - **L5 Automation, gauge and shape control systems** `mill-automation-gauge-shape-control` (medium, 0 makers)
          - **L5 Heavy steel castings and forgings for mill housings** `heavy-steel-castings-forgings-mill-housings` (medium, 0 makers)
          - **L5 Work rolls and backing rolls (tungsten carbide or forged alloy) for 20-high mills** `cold-mill-work-rolls-backing-rolls` (medium, 0 makers)
      - **L4 Core cutting and stacking lines and slitting/annealing lines** `core-lines` (medium, 5 makers)
        - **L5 Precision cutting knives, servo drives and stacking robots/controls** `core-lines-precision-tooling` (medium, 0 makers)
    - [note kept private]
      - **L2 Vacuum interrupters and vacuum circuit breaker poles** `vac-interrupter` (medium, 10 makers)
        - **L3 Copper-chromium contact material and ceramic envelopes for interrupters** `cu-cr-contact` (medium, 9 makers)
          - [note kept private]
          - **L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr** `cr-powder` (medium, 3 makers)
            - **L5 Chromite ore and chromium oxide (Cr2O3) for reduction** `chromite-ore-chromium-oxide` (medium, 0 makers)
            - **L5 Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines** `cr-powder-deoxidation-equipment` (medium, 0 makers)
            - **L5 Vacuum-grade aluminothermic or electrolytic chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers)
          - **L4 Oxygen-free copper powder/billet** `cu-powder-ofhc` (medium, 0 makers)
          - **L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces** `vacuum-brazing-furnaces` (low, 8 makers)
            - **L5 Custom vacuum and hydrogen furnace builders** `custom-furnace-builders` (medium, 0 makers)
            - **L5 Graphite or molybdenum hot zones and insulation** `furnace-hot-zones-graphite-moly` (medium, 0 makers)
            - **L5 High-vacuum pumps and helium leak detectors for furnaces** `vacuum-pumps-leak-test` (medium, 0 makers)
          - **L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces** `cucr-sintering-furnaces` (low, 12 makers)
            - **L5 High-capacity vacuum pump trains** `vacuum-pumping-systems-melt` (medium, 0 makers)
            - **L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** `vacuum-furnace-hot-zones` (medium, 0 makers)
        - **L3 CuCr (copper-chromium) contact material and contact discs** `cucr-contact` (medium, 6 makers)
          - **L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr** `cr-powder` (medium, 3 makers) (seen above)
          - **L4 Oxygen-free copper powder/billet** `cu-powder-ofhc` (medium, 0 makers) (seen above)
          - **L4 Precision machining and contact-disc finishing** `cucr-machining` (medium, 0 makers)
          - **L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces** `cucr-sintering-furnaces` (low, 12 makers) (seen above)
        - **L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings** `ceramic-porcelain` (low, 12 makers) (seen above)
        - **L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization)** `metallized-alumina-envelope` (medium, 6 makers)
          - [note kept private]
          - **L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding** `ceramic-forming-sintering-equipment` (low, 10 makers) (seen above)
          - **L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals** `mo-mn-metallization-paste` (low, 13 makers)
            - **L5 Manganese powder/oxide and glass frit for metallizing** `glass-frit-manganese` (medium, 0 makers)
            - **L5 Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder)** `molybdenum-oxide-concentrate` (medium, 0 makers)
            - **L5 Nickel electroless and electrolytic plating chemicals** `ni-plating-chemicals` (medium, 0 makers)
          - **L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces** `vacuum-brazing-furnaces` (low, 8 makers) (seen above)
        - **L3 OFHC copper, stainless sheet and shield stock** `ofhc-copper` (medium, 0 makers)
        - **L3 Stainless steel welded or hydroformed metal bellows** `vi-bellows` (medium, 8 makers)
          - **L4 Edge-welding (plasma/laser/TIG) and hydroforming machines for bellows** `edge-weld-equipment` (medium, 0 makers)
          - **L4 Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm)** `stainless-316l-electropolish` (medium, 0 makers)
        - **L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems** `vi-brazing-furnace` (low, 5 makers)
          - **L4 Graphite and molybdenum hot-zone insulation and heating elements** `graphite-moly-hot-zone` (medium, 0 makers)
          - **L4 High-vacuum pumps (turbo, dry and diffusion) and helium leak detectors** `vacuum-pump-leak-test` (medium, 0 makers)
      - **L3 Copper-chromium contact material and ceramic envelopes for interrupters** `cu-cr-contact` (medium, 9 makers) (seen above)
      - **L3 Endurance, dielectric and mechanical test rigs for OLTCs** `oltc-test-equipment` (low, 5 makers)
        - **L4 High-voltage impulse and AC dielectric test sources** `hv-impulse-dielectric-test-sources` (medium, 0 makers)
        - **L4 Servo drives, heated oil tanks and data acquisition for endurance benches** `servo-drives-hot-oil-chambers` (medium, 0 makers)
      - **L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts)** `oltc-precision-machining` (medium, 7 makers)
        - **L4 Copper-tungsten and silver-plated copper contact stock** `copper-tungsten-silver-contact-material` (medium, 0 makers)
        - **L4 Glass-fibre epoxy hard-fabric laminate tubes and boards** `epoxy-glass-laminate-insulation` (medium, 0 makers)
        - **L4 Precision CNC machining and plating lines** `cnc-machining-centers` (medium, 0 makers)
    - **L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)** `tank-cooling` (medium, 5 makers)
      - **L3 Carbon steel plate and sheet for tanks and radiators** `stainless-carbon-steel-plate` (medium, 0 makers)
      - **L3 Certified welders** `certified-welders-brazers` (medium, 0 makers)
      - **L3 Plate cutting, bending and robotic welding lines; shot blasting and paint lines; stress-relief furnaces** `tank-fabrication-equipment` (medium, 0 makers)
      - **L3 Radiator panel pressing and seam-welding machines** `radiator-panel-pressing-equipment` (medium, 0 makers)
    - **L2 Transformer board, pressboard and insulation paper (cellulose)** `insulation-board` (medium, 8 makers)
      - **L3 Pressboard and board-forming machines (multi-cylinder formers, hot presses, calendars)** `pressboard-paper-machines` (medium, 0 makers)
      - **L5 Low-conductivity softwood sulphate (kraft) pulp** `softwood-kraft-pulp` (medium, 0 makers) (seen above)
    - **L2 Transformer monitoring, DGA sensors, protection relays** `gas-monitoring` (low, 7 makers)
      - **L3 Gas sensing elements (NDIR, photo-acoustic, GC columns, hydrogen sensors)** `gas-sensors` (medium, 0 makers)
      - **L3 Microcontrollers and communications modules** `embedded-electronics` (medium, 0 makers)
    - **L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)** `winding-wire` (medium, 13 makers)
      - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 10 makers) (seen above)
      - **L3 Flat wire rolling/drawing, enamelling ovens and CTC transposing machines** `wire-drawing-enamelling-ctc-machines` (medium, 0 makers)
      - **L3 High-purity copper cathode / rod** `copper-cathode-ofhc` (medium, 0 makers)
      - **L3 Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper** `enamel-varnish-kraft-paper` (medium, 0 makers)
    - **L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades** `goes` (high, 11 makers) (seen above)
    - **L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters** `insulating-fluid` (medium, 7 makers)
      - **L4 High-oleic soybean/rapeseed oil for natural ester** `vegetable-oil-ester-feed` (medium, 0 makers)
      - **L4 Hydrotreating/hydrofinishing refinery units** `hydrotreating-units` (medium, 0 makers)
      - **L4 Naphthenic base oil (special crude and hydrotreating)** `naphthenic-base-oil` (high, 0 makers)
    - **L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit)** `coil-winding-vpd` (medium, 6 makers)
      - **L5 Coil winding machines and VPD/vacuum drying autoclaves** `transformer-winding-machines` (medium, 0 makers)
      - **L5 Impulse generators and HV test equipment** `impulse-generator-hv-test-equipment` (medium, 0 makers)
    - **L4 Core cutting and stacking lines and slitting/annealing lines** `core-lines` (medium, 5 makers) (seen above)
  - **L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms** `mv-switchgear` (high, 26 makers)
    - **L2 CNC laser, punch, press-brake and powder-coat lines** `sheet-metal-fab-equipment` (medium, 0 makers)
    - **L2 Cast-resin and porcelain insulators, bus supports and cable terminations** `mv-cast-resin-insulators` (medium, 0 makers)
    - **L2 Galvannealed / aluminized sheet steel and fabricated enclosures** `switchgear-sheet-steel-enclosures` (medium, 0 makers)
    - **L2 High-power short-circuit, dielectric and arc-flash test laboratories** `switchgear-test-labs` (medium, 0 makers)
    - **L2 Transformer monitoring, DGA sensors, protection relays** `gas-monitoring` (low, 7 makers) (seen above)
    - **L2 Vacuum interrupters and vacuum circuit breaker poles** `vac-interrupter` (medium, 10 makers) (seen above)
    - **L3 Copper and aluminum conductor (bar, rod, busbar stock)** `copper-bar` (medium, 10 makers) (seen above)
    - **L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air)** `sf6-free` (medium, 4 makers)
      - **L4 Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals** `fluoronitrile-c4fn-c5fk-additives` (high, 0 makers)
      - **L4 Gas mixing, filling and leak-test equipment** `gas-handling-filling-equipment` (medium, 0 makers)
      - **L4 High-purity CO2, oxygen and dry air gases** `high-purity-co2-o2-dry-air` (medium, 0 makers)
  - [note kept private]
    - **L2 Laminated transformer cores (cut, stacked, step-lap)** `core` (high, 10 makers) (seen above)
    - [note kept private]
    - **L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)** `tank-cooling` (medium, 5 makers) (seen above)
    - **L2 Transformer board, pressboard and insulation paper (cellulose)** `insulation-board` (medium, 8 makers) (seen above)
    - **L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)** `winding-wire` (medium, 13 makers) (seen above)
    - **L3 Amorphous metal ribbon (iron-based, e.g. Metglas)** `amorphous` (medium, 3 makers) (seen above)
    - **L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades** `goes` (high, 11 makers) (seen above)
    - **L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters** `insulating-fluid` (medium, 7 makers) (seen above)
    - **L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit)** `coil-winding-vpd` (medium, 6 makers) (seen above)
    - **L4 Core cutting and stacking lines and slitting/annealing lines** `core-lines` (medium, 5 makers) (seen above)
- **L1 Busway, bus duct, UPS, static switches and PDUs (white-space power)** `busway-ups-pdu` (high, 14 makers) (seen above)
- **L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)** `lpt` (high, 23 makers) (seen above)
- **L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms** `mv-switchgear` (high, 26 makers) (seen above)
- [note kept private]
## Connections to other chains

- **Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)** (`lpt`)
  - one is made from the other: Heavy-duty frame gas turbines (F/H class, simple and combined cycle) in gas-turbines (`gt-heavy-duty`) [hypothesis, research]. Every turbine-generator island needs a generator step-up transformer; large transformers are another long-lead item on the same plant.
  - competing uses: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. GSUs are required to connect each gas turbine to the grid; turbine buildout competes with data centers for the same transformer slots. Node id is a weak anchor; no GSU node found in other chains.
  - competing uses: Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines in gas-turbines (`turbogenerator`) [hypothesis, research]. Generator step-up transformers pair with each generator, and both compete for copper, electrical steel, insulation and winding labor at overlapping makers (Hitachi, Mitsubishi Electric, Toshiba, Siemens Energy, GE Vernova, BHEL).
  - a shared input: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. Both draw on silicon electrical steel (grain-oriented for transformers, thin-gauge for motors); same producers and annealing/coating capacity.
- **Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations)** (`dist-xfmr`)
  - shared equipment: Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon in cooling (`rapid-solidification-ribbon-casting`) [hypothesis, research]. Amorphous ribbon casting lines serve transformer cores.
  - competing uses: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. Thin silicon steel / amorphous also used in high-frequency motors; competes for electrical steel capacity.
- **Medium-voltage switchgear, switchboards, e-houses and power control rooms** (`mv-switchgear`)
  - the same product: Medium-voltage switchgear for engine plants in gas-turbines (`mv-switchgear`) [hypothesis, same_id]. Both chains have a node with the same node id (mv-switchgear).
  - a shared input: Gas reciprocating engine power plants and gensets in gas-turbines (`recip-gas-gensets`) [hypothesis, research]. Engine plants need medium-voltage switchgear and e-houses
- **Busway, bus duct, UPS, static switches and PDUs (white-space power)** (`busway-ups-pdu`)
  - the same makers: Coolant distribution units (liquid-to-liquid and liquid-to-air, in-rack and row) in cooling (`cdu`) [hypothesis, research]. Vertiv, nVent, Schneider (Motivair) and AirJoule/BitSink sell both white-space power and coolant distribution units.
  - competing uses: Copper tube, copper plate and refrigeration-grade copper in cooling (`copper-tube`) [hypothesis, research]. Copper bar/tube for busway competes with cooling coils for copper semi-fabricated supply.
  - a shared input: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. UPS rectifiers/inverters use IGBT/SiC modules from Infineon, Mitsubishi Electric and Fuji Electric.
- **Laminated transformer cores (cut, stacked, step-lap)** (`core`)
  - competing uses: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, research]. Generator stator cores use non-oriented electrical steel from the same mills and the same lamination processors.
  - shared equipment: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) in cooling (`lamination-stamping-bonding-tooling`) [hypothesis, research]. Lamination cutting and annealing equipment overlaps with motor-lamination tooling.
  - competing uses: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. Thin-gauge silicon steel and amorphous ribbon for high-frequency motors compete for the same electrical-steel and Metglas ribbon supply.
- **Amorphous metal ribbon (iron-based, e.g. Metglas)** (`amorphous`)
  - the same product: Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon in cooling (`rapid-solidification-ribbon-casting`) [hypothesis, research]. Casting lines make the amorphous ribbon; same makers (Proterial/Metglas, Yunlu, AT&M).
  - shared equipment: Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon in cooling (`rapid-solidification-ribbon-casting`) [hypothesis, research]. Planar-flow melt-spinning casting lines are the same equipment class.
  - the same makers: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. The cooling chain lists amorphous and nanocrystalline core material, and Proterial and Yunlu appear in both chains.
- **Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)** (`winding-wire`)
  - a shared input: Copper conductor (stator bars, field winding) in gas-turbines (`copper-bar`) [hypothesis, research]. Generator stator bars and field windings use the same copper
  - a shared input: Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines in gas-turbines (`turbogenerator`) [hypothesis, research]. Copper conductors and insulation for windings.
  - a shared input: Copper tube, copper plate and refrigeration-grade copper in cooling (`copper-tube`) [hypothesis, research]. Competes for copper rod/cathode
  - a shared input: High-purity copper cathode / feedstock in ai-chips (`copper-cathode-ofhc`) [hypothesis, research]. High-purity copper cathode feeds rod and wire
  - competing uses: Stator winding and magnet-assembly machinery in ai-chips (`motor-winding-machines`) [hypothesis, research]. EV traction-motor flat wire (hairpin) competes for the same flat-wire drawing and enamelling capacity
- **Transformer board, pressboard and insulation paper (cellulose)** (`insulation-board`)
  - a shared input: Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines in gas-turbines (`turbogenerator`) [hypothesis, research]. Insulation material and impregnation skills overlap.
- **Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)** (`tank-cooling`)
  - competing uses: Certified welders and brazers (labor) in gas-turbines (`certified-welders-brazers`) [hypothesis, research]. Certified welders are a shared scarce labour pool across heavy fabrication.
  - a shared input: Heavy carbon and stainless steel plate in gas-turbines (`stainless-carbon-steel-plate`) [hypothesis, research]. Heavy carbon steel plate is the main input for tanks and for gas-turbine structures.
  - a shared input: Steel plate, sections and fasteners for light fabrication in gas-turbines (`structural-steel-plate`) [hypothesis, research]. Steel plate and sections for fabrication.
- **SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air)** (`sf6-free`)
  - the same makers: Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) in cooling (`refrigerants`) [hypothesis, research]. Fluorochemical makers (Chemours, Honeywell, Daikin, Arkema, SRF, Gujarat Fluorochemicals) overlap with low-GWP refrigerants and compete for fluorine chemistry capacity.
- **Copper and aluminum conductor (bar, rod, busbar stock)** (`copper-bar`)
  - the same product: Copper conductor (stator bars, field winding) in gas-turbines (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
  - a shared input: Turbogenerators (air- and hydrogen-cooled) for gas and steam turbines in gas-turbines (`turbogenerator`) [hypothesis, research]. Copper bar for stator bars and field winding.
  - the same makers: Copper tube, copper plate and refrigeration-grade copper in cooling (`copper-tube`) [hypothesis, research]. Same copper fabricators (Mueller, Wieland) and same copper cathode/billet input compete for copper supply.
  - the same makers: Low-impurity 1xxx/3xxx alloy extrusion billet (e.g. 3003 modified) incl. cast and homogenised billet in cooling (`mpe-billet-3003`) [hypothesis, research]. Hydro appears as aluminium conductor stock supplier there.
  - the same product: Copper winding wire/bar in rare-earth-magnets (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
- **High-voltage porcelain, alumina ceramic and silicone-rubber housings** (`ceramic-porcelain`)
  - the same makers: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. Alumina metallized ceramic makers (Kyocera, Maruwa) also make DBC substrates.
  - shared equipment: Isostatic presses and high-temperature sintering kilns for ceramics in gas-turbines (`cold-isostatic-presses-and-sintering-kilns`) [hypothesis, research]. Isostatic presses and sintering kilns are used for ceramic forming here too.
  - a shared input: High-purity alumina powder in gas-turbines (`high-purity-alumina-powder`) [hypothesis, research]. Interrupter envelope ceramic uses the same high-purity alumina powder.
  - a shared input: High-purity alumina, AlN, SiC and yttria powders in ai-chips (`high-purity-ceramic-powders`) [hypothesis, research]. Alumina powder competes with semiconductor ceramic parts demand.
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Kyocera, NGK and CoorsTek make both technical alumina ceramics and these parts.
- **Core cutting and stacking lines and slitting/annealing lines** (`core-lines`)
  - shared equipment: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) in cooling (`lamination-stamping-bonding-tooling`) [hypothesis, research]. Thin lamination stamping/annealing equipment overlaps in technique and possibly vendors
  - the same makers: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) in cooling (`lamination-stamping-bonding-tooling`) [hypothesis, research]. Transformer core cutting/stacking lines and motor lamination stamping share Worthington-type processors and electrical steel supply.
- **Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit)** (`coil-winding-vpd`)
  - the same product: Winding and vacuum pressure impregnation equipment in rare-earth-magnets (`coil-winding-vpd`) [hypothesis, same_id]. Both chains have a node with the same node id (coil-winding-vpd).
  - shared equipment: Direct-drive and medium-speed wind turbine generators in rare-earth-magnets (`wind-turbine-generators`) [hypothesis, research]. Vacuum pressure impregnation of coils.
- **Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation** (`ri-paper-resin-cores`)
  - a shared input: Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives in ai-chips (`abf-epoxy-resin-hardener`) [hypothesis, research]. Huntsman and other epoxy makers also supply resin to bushing and transformer insulation, sharing epichlorohydrin and bisphenol feedstock.
- **High-temperature box annealing, decarburization and coating line furnaces for GOES** (`goes-annealing-furnaces`)
  - shared equipment: Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) in cooling (`cold-rolling-mills-thin-strip`) [hypothesis, research]. High-temperature annealing and coating lines.
  - the same product: High-temperature annealing furnaces in cooling (`goes-annealing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (goes-annealing-furnaces).
  - shared equipment: Precision thin-lamination stamping, bonding and annealing equipment (progressive dies, laser/etch cutting, stress-relief annealing) in cooling (`lamination-stamping-bonding-tooling`) [hypothesis, research]. Stress-relief annealing furnaces overlap with electrical-steel annealing furnaces; Park-Ohio Ajax induction equipment appears in both.
- **Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization)** (`metallized-alumina-envelope`)
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Kyocera and CeramTec make alumina ceramics for vacuum interrupters and for chip-tool parts.
- **Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel** (`goes-cold-rolling-mills`)
  - the same makers: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. SMS group (private) also builds heavy forging presses and ring mills, so it sells into both chains.
  - the same makers: Reversing cold-rolling mills (Sendzimir) and bright-annealing lines for nickel alloy strip in gas-turbines (`sheet-cold-rolling-mills`) [hypothesis, research]. Same family of 20-high reversing mills (Sendzimir type) from SMS group, Primetals, Danieli and Fives, used for nickel alloy strip; both draw on the same few builders' capacity.
  - the same product: Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) in cooling (`cold-rolling-mills-thin-strip`) [hypothesis, research]. Same Sendzimir/SMS/Primetals mills for silicon steel.
  - shared equipment: Cold reduction and high-temperature annealing/coating lines for thin-gauge silicon steel (Sendzimir-type mills) in cooling (`cold-rolling-mills-thin-strip`) [hypothesis, research]. Same equipment class: thin-strip cold rolling mills and annealing lines for silicon steel (Sendzimir-type), from the same builders.
- **Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands** (`goes-inhibitor-slabs`)
  - competing uses: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, research]. Non-oriented electrical steel for generators competes for the same makers' melt shop and hot-strip capacity
  - the same makers: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. Same electrical-steel producers (Cliffs, Nippon, POSCO, Baosteel) and shared hot-rolling/cold-rolling capacity
- **Ferrosilicon, pig iron/scrap, electricity** (`goes-ferrosilicon-power`)
  - a shared input: Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane) in ai-chips (`polysilicon-feedstock`) [hypothesis, research]. Polysilicon and ferrosilicon both start from silicon metal and cheap electricity.
  - a shared input: Primary magnesium metal (reductant for Kroll) in aero-engines (`magnesium-metal`) [hypothesis, research]. Pidgeon magnesium consumes ferrosilicon and cheap power, same inputs as grain-oriented electrical steel.
- **Porcelain and silicone-composite housings for bushings** (`bushing-housings`)
  - shared equipment: Isostatic presses and high-temperature sintering kilns for ceramics in gas-turbines (`cold-isostatic-presses-and-sintering-kilns`) [hypothesis, research]. Isostatic presses and kilns used for ceramics.
  - a shared input: High-purity alumina powder in gas-turbines (`high-purity-alumina-powder`) [hypothesis, research]. High-alumina porcelain uses alumina powder.
- **UHV impulse/dielectric test and impregnation-curing equipment** (`bushing-test-labs`)
  - shared equipment: Rotor slot milling, large lathes, VPI tanks, balancing and overspeed spin pits in gas-turbines (`rotor-machining-and-spin-test-equipment`) [hypothesis, research]. VPI tanks for stator insulation are similar to bushing impregnation vessels.
  - shared equipment: Aerospace autoclaves and cure ovens in aero-engines (`composite-autoclaves`) [hypothesis, research]. Autoclave and cure-oven builders can build curing vessels.
- **Copper-chromium contact material and ceramic envelopes for interrupters** (`cu-cr-contact`)
  - competing uses: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. CuCr contacts compete for the same chromium metal supply.
  - a shared input: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. Low-gas chromium metal feeds CuCr as well as superalloys; same scarce Chinese/Russian supply base.
  - a shared input: High-purity alumina powder in gas-turbines (`high-purity-alumina-powder`) [hypothesis, research]. High-purity alumina powder used for envelope ceramics.
  - shared equipment: Vacuum and controlled-atmosphere brazing and DBC belt furnaces in gas-turbines (`vacuum-brazing-furnaces`) [hypothesis, research]. Vacuum/H2 brazing and metallizing furnaces.
  - a shared input: High-purity copper cathode / feedstock in ai-chips (`copper-cathode-ofhc`) [hypothesis, research]. High-purity copper feedstock.
  - a shared input: Vacuum-grade chromium metal in aero-engines (`chromium-metal-vacuum-grade`) [hypothesis, research]. Same vacuum-grade chromium metal input.
- **Bushing-grade epoxy resin, hardener and filler casting systems** (`bushing-epoxy-system`)
  - the same makers: Mica tape and VPI epoxy resin for stator bars in gas-turbines (`mica-epoxy-stator-insulation`) [hypothesis, research]. Elantas and Huntsman-type VPI epoxy resins for electrical insulation.
  - a shared input: ABF insulating film and its epoxy, silica filler and resin inputs in ai-chips (`abf-film-resin`) [hypothesis, research]. Filled epoxy systems compete for epoxy resin and hardener supply.
  - a shared input: Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts in ai-chips (`electronic-epoxy-resins-hardeners`) [hypothesis, research]. Same base epoxy resin producers (Huntsman, Olin, Westlake, Nippon Steel Chemical, DIC, Nan Ya).
  - a shared input: Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D in ai-chips (`underfill-mold-compounds`) [hypothesis, research]. Filled epoxy casting systems share epoxy resin and silica/alumina filler supply.
  - the same makers: Aerospace epoxy resins, toughening agents and curing agents in aero-engines (`aerospace-epoxy-resin-systems`) [hypothesis, research]. Huntsman Advanced Materials (Araldite) sells epoxy systems both to bushing/insulation makers and aerospace composites; same epoxy feedstock chemistry.
  - a shared input: Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners in aero-engines (`epoxy-base-resins-amine-hardeners`) [hypothesis, research]. Same epoxy base resin makers.
  - a shared input: Toughened epoxy matrix resin (RTM and prepreg grade) in aero-engines (`toughened-epoxy-rtm-resin`) [hypothesis, research]. Bushing epoxy casting systems (Huntsman Araldite) draw on the same base epoxy chemistry.
- **Condenser-core winding machines, vacuum impregnation and curing autoclaves** (`vacuum-impregnation-curing-equipment`)
  - the same makers: Capacitor winding and impregnation equipment in gas-turbines (`capacitor-winding-machines`) [hypothesis, research]. Capacitor winding and impregnation equipment is a related winding plus vacuum impregnation machine class and may share builders.
  - the same makers: Aerospace autoclaves and cure ovens in aero-engines (`composite-autoclaves`) [hypothesis, research]. Resin cure autoclaves and ovens are the same equipment class; autoclave and vacuum furnace builders could overlap.
  - shared equipment: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. Autoclaves and vacuum-impregnation or curing ovens are used in both transformer cores and aerospace composite cure. Aerospace autoclaves are far larger and tightly controlled. Weak link.
  - shared equipment: 3D weaving looms, resin transfer presses and autoclaves in aero-engines (`composite-tooling-looms`) [hypothesis, research]. Autoclaves and impregnation or cure ovens appear in both. This is a weak link.
- **High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics** (`high-power-fiber-laser`)
  - the same makers: Optical fiber and fiber preform (incl. bend-insensitive single-mode) in optical (`optical-fiber-preform`) [verified, research]. IPG Photonics draws its own preforms for fiber lasers (10-K, verified); competes for preform know-how, not telecom volume.
  - the same makers: Industrial lasers for cooling-hole drilling in gas-turbines (`laser-sources-drilling`) [hypothesis, research]. Industrial laser sources for cooling-hole drilling come from the same laser makers.
  - the same makers: EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector in ai-chips (`euv-light-source`) [hypothesis, research]. TRUMPF makes the EUV CO2 drive laser and also industrial lasers; the technology differs (CO2 vs fiber) but the maker is shared.
  - the same makers: EUV lithography (scanners, optics, light source, mask blanks, pellicles) in ai-chips (`euv-lithography`) [hypothesis, research]. TRUMPF supplies the CO2 drive laser that turns tin into EUV light and also sells industrial high-power lasers; same laser factory and optics suppliers.
  - the same makers: FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI in ai-chips (`fc-bga-substrate-equipment`) [hypothesis, research]. Laser sources and scanner optics (Coherent, MKS/Spectra-Physics class) serve substrate via drills and industrial lasers. Plausible, unconfirmed.
  - the same product: High-power fibre and diode lasers (laser cladding sources) in aero-engines (`high-power-fibre-lasers`) [hypothesis, research]. Same kW-class fibre laser sources, used there for laser cladding.
- **Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals** (`goes-mgo-additives`)
  - a shared input: Boric acid / boron oxide feedstock for B2O3 encapsulant in optical (`boron-oxide-feedstock`) [hypothesis, research]. Boric acid and borates come from the same producers (Rio Tinto/US Borax, Eti Maden).
  - the same makers: Colloidal silica and ethyl silicate shell binders in aero-engines (`colloidal-silica-binders`) [hypothesis, research]. Same colloidal silica sols from Nissan Chemical, Fuso Chemical, Ecolab/Nalco, Nouryon, Grace. Aerospace casting shells compete for the same product line, not scarce capacity.
  - a shared input: Natural and synthetic rutile and titanium slag in aero-engines (`rutile-titanium-slag`) [hypothesis, research]. TiO2 pigment makers (Tronox and others) draw on the same titanium slag and rutile feedstock.
  - a shared input: Yttria and ytterbia rare-earth oxides in aero-engines (`yttria-rare-earth-oxides`) [hypothesis, research]. Rare-earth oxides used as GOES additives come from the same Chinese separators and from Neo, Shin-Etsu and Lynas.
- **Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems** (`vi-brazing-furnace`)
  - a shared input: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. High-vacuum pump and leak-test systems for vacuum interrupter brazing.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ALD and Centorr also build vacuum brazing furnaces.
- **Stainless steel welded or hydroformed metal bellows** (`vi-bellows`)
  - a shared input: Electropolished UHP stainless steel tubing and weldments in ai-chips (`uhp-stainless-tubing`) [hypothesis, research]. Thin austenitic stainless strip and tube is a shared input.
  - the same makers: Stainless/titanium UHV chambers and high-purity getter materials in ai-chips (`ultra-high-vacuum-chamber-machining`) [hypothesis, research]. Enpro (Technetics) makes edge-welded metal bellows for semiconductor vacuum equipment as well as other uses; the same edge-welded bellows capacity and skills serve both.
- **OFHC copper, stainless sheet and shield stock** (`ofhc-copper`)
  - a shared input: Copper tube, copper plate and refrigeration-grade copper in cooling (`copper-tube`) [hypothesis, research]. OFHC copper plate/foil for cold plates shares high-purity copper input.
- **Phosphate/colloidal-silica tension insulation coating chemistry** (`goes-insulation-coating`)
  - the same makers: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, research]. Non-oriented generator-core steel carries the same class of phosphate-based insulation coating from the same mills.
  - the same makers: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. Thin-gauge silicon steel for motors is insulation-coated by the same mills (Nippon Steel, JFE, POSCO, Baosteel, Cleveland-Cliffs), so coating chemistry and coating lines are shared.
  - a shared input: Colloidal silica and ethyl silicate shell binders in aero-engines (`colloidal-silica-binders`) [hypothesis, research]. Same family of product: colloidal silica sols (Nissan Chemical Snowtex, Nalco/Ecolab, Fuso, Ludox) are the silica component of the coating liquid. Whether electrical-steel coaters buy these grades is unconfirmed.
- **High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr** (`cr-powder`)
  - the same product: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. The same high-purity chromium metal feeds CuCr vacuum-interrupter contacts. Switchgear and turbines compete for the same few producers.
  - the same makers: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. High-purity Cr is also used for sputter targets (Sirui chromium powder goes to superalloys and targets per snippet).
  - the same product: Vacuum-grade chromium metal in aero-engines (`chromium-metal-vacuum-grade`) [hypothesis, research]. Same vacuum-grade chromium metal input for jet engine superalloys.
  - one is made from the other: Oxygen-free copper and CuCrZr alloy plate, forgings and tube in aero-engines (`ofhc-copper-cucrzr`) [hypothesis, research]. Sirui sells both CuCr contacts and CrZrCu alloy, which draw on the same chromium and copper feed.
  - competing uses: Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten in aero-engines (`sx-alloy-elements`) [hypothesis, research]. High-purity chromium also goes to CuCr vacuum-interrupter contacts.
- **Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces** (`cucr-sintering-furnaces`)
  - shared equipment: Controlled-atmosphere and vacuum brazing furnaces and nocolok flux in cooling (`cab-brazing-furnaces`) [hypothesis, research]. Vacuum brazing furnaces (PVA TePla VI.Braze is marketed for vacuum interrupter assembly) come from the same builders.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Vacuum sintering furnaces are also used for sintered magnets; same builder pool (ULVAC, Shimadzu and others).
  - the same makers: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) in aero-engines (`custom-furnace-builders-cvi`) [hypothesis, research]. Custom high-temperature vacuum furnace builders such as Centorr (AMETEK) serve several chains.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Vacuum induction and vacuum arc melting furnaces are the same equipment class and have overlapping builders (ALD, Consarc, PVA TePla, SECO/WARWICK). Competes for builder capacity with superalloy and titanium melting demand.
  - the same makers: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. Vacuum arc melting furnaces for CuCr contact material come from the same small builder group.
  - shared equipment: Japanese and European vacuum furnace and jet mill builders in rare-earth-magnets (`ndfeb-ex-china-equipment-builders`) [hypothesis, research]. Sintering furnace builders also supply other powder-metal sintering uses.
- **Vacuum brazing and metallizing (H2 wet atmosphere) furnaces** (`vacuum-brazing-furnaces`)
  - shared equipment: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. AMB brazing uses vacuum/inert brazing furnaces
  - the same product: Vacuum and controlled-atmosphere brazing and DBC belt furnaces in gas-turbines (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
  - competing uses: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Gas turbine vacuum heat-treat and braze furnaces draw on the same builders' order books (SECO/WARWICK, Ipsen, ALD, TAV).
  - the same makers: Controlled-atmosphere and vacuum brazing furnaces and nocolok flux in cooling (`cab-brazing-furnaces`) [hypothesis, research]. Controlled-atmosphere and vacuum brazing furnaces for heat exchangers; SECO/WARWICK and Ipsen are common makers.
  - the same product: Vacuum brazing furnaces and plate presses in cooling (`vacuum-brazing-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-brazing-furnaces).
  - the same makers: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, research]. Vacuum and hydrogen furnaces from overlapping builders.
- **High-purity alumina powder (95% Al2O3 body grade)** (`high-purity-alumina-powder`)
  - a shared input: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. High-purity alumina powder is the main crucible raw material.
  - the same product: High-purity alumina powder in gas-turbines (`high-purity-alumina-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-alumina-powder).
  - the same product: High-purity alumina, AlN, SiC and yttria powders in ai-chips (`high-purity-ceramic-powders`) [hypothesis, research]. Same family of ceramic powders (alumina) from Sumitomo Chemical, Tokuyama, Almatis; ai-chips uses higher purity grades.
  - a shared input: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Both rely on high-purity alumina powder.
  - a shared input: Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D in ai-chips (`underfill-mold-compounds`) [hypothesis, research]. Spherical alumina is the thermally conductive filler option in high-end underfill.
  - a shared input: Ceramic cores and investment shell systems for blade casting in aero-engines (`ceramic-cores-aero`) [hypothesis, research]. Alumina powder is a core and shell filler and also an electrical ceramic input. CoorsTek is in both.
  - a shared input: Fused silica, cristobalite and alumina flours and grains in aero-engines (`fused-silica-alumina-flours`) [hypothesis, research]. Alumina powder competes for calcined alumina supply.
  - the same makers: Fused silica, cristobalite and alumina flours and grains in aero-engines (`fused-silica-alumina-flours`) [hypothesis, research]. Almatis supplies alumina to investment-casting core flours.
- **Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals** (`mo-mn-metallization-paste`)
  - the same makers: Metallised AlN/alumina ceramic plates for TEC in optical (`metallized-ceramic-plates-tec`) [hypothesis, research]. Metallised AlN/alumina plates use the same Mo-Mn or thick-film metallization pastes and makers (Kyocera, Maruwa, Xiamen Innovacera).
  - a shared input: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Mo powder used for metallizing paste
  - a shared input: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same molybdenum powder industry (Plansee/GTP, A.L.M.T., Jinduicheng, Elmet); Elmet reports molybdenum powder product demand in medical and missile end markets rising.
  - a shared input: Molybdenum oxide from concentrate (mined molybdenite) in aero-engines (`molybdenum-concentrate-roasting`) [hypothesis, research]. Molybdenum oxide from roasting is the upstream feed to hydrogen-reduced powder.
- **Isostatic/dry presses, high-temperature sintering kilns, precision grinding** (`ceramic-forming-sintering-equipment`)
  - shared equipment: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Isostatic presses, kilns and precision grinders are shared.
- **Filled epoxy resin and anhydride hardener for vacuum impregnation** (`epoxy-ris-resin`)
  - a shared input: Mica tape and VPI epoxy resin for stator bars in gas-turbines (`mica-epoxy-stator-insulation`) [hypothesis, research]. Stator bar vacuum-pressure impregnation also uses anhydride- or other epoxy resins from the same producers.
  - a shared input: ABF insulating film and its epoxy, silica filler and resin inputs in ai-chips (`abf-film-resin`) [hypothesis, research]. ABF is a silica-filled epoxy system and uses the same resin and hardener chemistry as electrical casting resins, though at tiny volume.
  - a shared input: Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts in ai-chips (`electronic-epoxy-resins-hardeners`) [hypothesis, research]. Electronic-grade epoxy and anhydride hardeners come from the same producers and the same bisphenol A and epichlorohydrin base.
  - a shared input: Epichlorohydrin, bisphenol and phenol feedstocks in ai-chips (`epichlorohydrin`) [hypothesis, research]. Same epichlorohydrin and bisphenol A feedstocks.
  - a shared input: Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D in ai-chips (`underfill-mold-compounds`) [hypothesis, research]. Both rely on electronic-grade epoxy resins and hardeners.
  - a shared input: Aerospace epoxy resins, toughening agents and curing agents in aero-engines (`aerospace-epoxy-resin-systems`) [hypothesis, research]. Bisphenol-A/epichlorohydrin liquid epoxy from Olin, Westlake, Nan Ya, Kukdo feeds both aerospace resin formulators and electrical-casting resins.
  - a shared input: Aerospace carbon fibre and epoxy prepreg in aero-engines (`carbon-fibre-prepreg`) [hypothesis, research]. Both chains consume epoxy resin and hardener from the same chemical majors (for example Huntsman).
  - a shared input: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. Epoxy resin and hardener bases overlap with aerospace prepreg and RTM resin, though the grades differ.
  - a shared input: Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners in aero-engines (`epoxy-base-resins-amine-hardeners`) [hypothesis, research]. Same base epoxy resins from the same large producers.
- **Spunbond nonwoven production lines (wide-width)** (`pet-spunbond-lines`)
  - a shared input: PET carrier and protective films (optical-grade) in ai-chips (`abf-carrier-pet-film`) [hypothesis, research]. Both use PET polymer as feedstock; PET chip grade supply competes at the margin, though volumes are very different.
- **Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived)** (`seawater-magnesium-hydroxide`)
  - a shared input: Primary magnesium metal (reductant for Kroll) in aero-engines (`magnesium-metal`) [hypothesis, research]. Seawater and brine magnesium feed is also the raw material for electrolytic magnesium.
  - competing uses: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. The Kroll process consumes magnesium metal, and the magnesium sources overlap with seawater or brine magnesium feed. Weak link.
  - a shared input: Titanium sponge (Kroll process) and TiCl4 in aero-engines (`titanium-sponge`) [hypothesis, research]. Kroll reduction consumes magnesium metal; seawater/brine magnesium sources overlap with magnesium hydroxide feedstock in the electrical steel chain.
- **Rotary kilns, calciners, jet mills and classifiers for fine MgO** (`mgo-calcining-kilns`)
  - the same makers: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, research]. Rotary kiln builders such as FLSmidth and Metso also supply mineral calciners.
  - the same makers: Calcining kilns, micronizing mills and classifiers for zircon flour in gas-turbines (`zircon-calcining-milling-equipment`) [hypothesis, research]. Rotary kilns, jet mills and classifiers for fine MgO come from the same powder-technology vendors.
  - shared equipment: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. High-purity calcining kilns with contamination control; same vendor type.
- **Separator additives (TiO2, boron, Sr, Sb and sulfur compounds)** (`separator-additives`)
  - a shared input: Boric acid / boron oxide feedstock for B2O3 encapsulant in optical (`boron-oxide-feedstock`) [hypothesis, research]. Boric acid supply is shared with the B2O3 encapsulant feed in the optical chain.
  - a shared input: Dielectric sputter targets and coating materials (Al2O3, SiO2, Ta2O5, TiO2, Si) in optical (`dielectric-coating-materials`) [hypothesis, research]. TiO2 is also a coating material input there, from separate high-purity grades.
  - a shared input: Boron oxide/boron carbide feed for BCl3 in aero-engines (`boron-oxide-chlorination-feed`) [hypothesis, research]. Boron compounds (boric acid and borates from the same few producers such as Rio Tinto, Eti Maden, ICL) feed both. The competing demand is tiny.
- **Vacuum-grade aluminothermic or electrolytic chromium metal** (`chromium-metal-vacuum-grade`)
  - the same product: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, same_id]. Both chains have a node with the same node id (chromium-metal-vacuum-grade).
  - the same product: Vacuum-grade chromium metal in aero-engines (`chromium-metal-vacuum-grade`) [hypothesis, same_id]. Both chains have a node with the same node id (chromium-metal-vacuum-grade).
- **Chromite ore and chromium oxide (Cr2O3) for reduction** (`chromite-ore-chromium-oxide`)
  - the same product: Chromium oxide (Cr2O3) from chromite ore in gas-turbines (`chromite-ore-chromium-oxide`) [hypothesis, same_id]. Both chains have a node with the same node id (chromite-ore-chromium-oxide).
- **Graphite or molybdenum hot zones and insulation** (`furnace-hot-zones-graphite-moly`)
  - the same product: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Identical node title; same hot-zone makers.
  - the same product: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. Identical node for ceramic sintering furnaces.
- **Custom vacuum and hydrogen furnace builders** (`custom-furnace-builders`)
  - the same product: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Same builders (ALD, SECO/WARWICK, Ipsen, Centorr) make vacuum and hydrogen furnaces for other chains.
  - the same makers: Hydrogen processing (HPMS) furnaces and drive disassembly machines in rare-earth-magnets (`hydrogen-processing-furnaces-hpms`) [hypothesis, research]. Same custom vacuum and hydrogen furnace builder pool.
  - the same makers: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. The same small group of custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, Centorr) serves magnet sintering and other chains.
  - the same makers: Chinese strip caster, HD furnace and field press builders (unnamed) in rare-earth-magnets (`ndfeb-equipment-chinese-builders`) [hypothesis, research]. Same custom vacuum and hydrogen furnace builders (SECO/WARWICK, Ipsen, ALD, ULVAC, Shenyang Hengjin) compete for the same build slots.
  - the same makers: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Custom vacuum furnace builders overlap.
- **Clean, low-contamination kiln lining and heat-resistant alloy tubes** (`kiln-refractory-lining-high-purity`)
  - the same product: Clean, low-contamination kiln lining and heat-resistant alloy tubes in rare-earth-magnets (`kiln-refractory-lining-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (kiln-refractory-lining-high-purity).
- **Wear-resistant ceramic classifier wheels and jet mill liners** (`jet-mill-classifier-wheels-ceramic`)
  - a shared input: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Jet mills with ceramic classifier wheels and liners are used for magnet powder and other fine powders. Hosokawa Micron is the common maker.
- **High-purity copper cathode / rod** (`copper-cathode-ofhc`)
  - the same product: Refined copper cathode / billet in cooling (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
  - the same product: High-purity copper cathode / feedstock in ai-chips (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
- **IGBT/SiC power modules and film capacitors for UPS** (`power-semiconductors-drives`)
  - the same product: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
  - the same product: IGBT/SiC power modules and microcontrollers for servo drives in rare-earth-magnets (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
- **Carbon steel plate and sheet for tanks and radiators** (`stainless-carbon-steel-plate`)
  - the same product: Heavy carbon and stainless steel plate in gas-turbines (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
  - the same product: Heavy carbon and stainless steel plate in aero-engines (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
- **Certified welders** (`certified-welders-brazers`)
  - the same product: Certified welders and brazers (labor) in gas-turbines (`certified-welders-brazers`) [hypothesis, same_id]. Both chains have a node with the same node id (certified-welders-brazers).
- **Planar-flow melt-spinning casting lines** (`rapid-solidification-ribbon-casting`)
  - the same product: Planar-flow melt-spinning casting lines for amorphous and nanocrystalline ribbon in cooling (`rapid-solidification-ribbon-casting`) [hypothesis, same_id]. Both chains have a node with the same node id (rapid-solidification-ribbon-casting).
- **Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm)** (`stainless-316l-electropolish`)
  - the same product: 316L stainless tube, bar and electropolishing in optical (`stainless-316l-electropolish`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-316l-electropolish).
- **Epichlorohydrin and bisphenol A feedstock** (`epichlorohydrin-bisphenol-a`)
  - the same product: Epichlorohydrin, bisphenol A and phenol/aniline feedstocks in aero-engines (`epichlorohydrin-bisphenol-a`) [hypothesis, same_id]. Both chains have a node with the same node id (epichlorohydrin-bisphenol-a).
- **Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** (`vacuum-furnace-hot-zones`)
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in optical (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in cooling (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
- **High-capacity vacuum pump trains** (`vacuum-pumping-systems-melt`)
  - the same product: High-capacity vacuum pump trains in gas-turbines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: Dry, oil-sealed and Roots vacuum pump trains in rare-earth-magnets (`dry-roots-vacuum-pump-trains`) [hypothesis, research]. Same pump trains.
  - the same product: High-vacuum pumps and hydrogen-safe systems in rare-earth-magnets (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
- **Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder)** (`molybdenum-oxide-concentrate`)
  - the same product: Molybdenum oxide and hydrogen-reduced Mo powder in rare-earth-magnets (`molybdenum-oxide-powder-rare-earth`) [hypothesis, research]. Molybdenum trioxide and ammonium molybdate feeding hydrogen-reduced powder.
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Molybdenum oxide feed to hydrogen-reduced Mo powder.
- **Rare-earth oxides (Ce, La, Y)** (`rare-earth-oxides-additive`)
  - a shared input: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Ce, La and Y oxide additives are co-products of the same separation plants, often lower-value.
  - the same makers: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Ce, La and Y oxides are co-products of the same separation circuits; sold to a different market.
- **Colloidal silica sol** (`colloidal-silica-binders`)
  - the same product: Colloidal silica and ethyl silicate shell binders in aero-engines (`colloidal-silica-binders`) [hypothesis, same_id]. Both chains have a node with the same node id (colloidal-silica-binders).
- **Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces** (`industrial-furnace-vendors`)
  - the same makers: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. Rotary and controlled-atmosphere furnace vendors overlap.
  - the same product: Rotary and multi-hearth calcining kilns and controlled-atmosphere furnace builders in rare-earth-magnets (`industrial-furnace-vendors`) [hypothesis, same_id]. Both chains have a node with the same node id (industrial-furnace-vendors).
- **Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate)** (`metal-phosphate-solutions`)
  - the same makers: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. ICL and Chinese phosphate chemical makers supply phosphate coating chemistry and also phosphorus chlorides; they draw on the same phosphorus feedstock.
  - competing uses: Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) in rare-earth-magnets (`yellow-phosphorus-chlorides`) [hypothesis, research]. Thermal phosphoric acid and phosphates (from yellow phosphorus) compete for the same furnace phosphorus.


## Public small and unknown-cap makers (under $2B)

| Company | Listing | [note kept private] | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | goes | keep | GOES at Butler Works (PA), the only US maker; also NOES. 10-Q lists GOES in its product offering. | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) | NYSE:PKX / KRX:005490 | unknown (-) | goes | keep | GOES at Pohang; 20-F lists POSCO-Poggenamp Electrical Steel Pvt (India). Product detail not read. | https://www.sec.gov/Archives/edgar/data/889132/000119312526480734/d166728dex991.htm |
| Huntsman Corp (epoxy for bushings) | NYSE:HUN | unknown (-) | hv-bushings | keep | Epoxy and insulating resin systems for transformers, switchgear and bushings (input supplier, not bushing maker) | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Huntsman Corporation (Advanced Materials, Araldite) | NYSE:HUN | unknown (-) | ri-paper-resin-cores | keep | Epoxy and polyurethane insulating materials; the 10-K names insulating materials for motors, generators, switchgear, dis | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Cleveland-Cliffs Inc | NYSE:CLF | unknown (-) | goes-process-licences | keep | Only US GOES source (Butler Works) | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| Forgent Power Solutions, Inc. | NYSE:FPS | unknown (-) | dist-xfmr | keep | Liquid-filled and dry-type transformers, MV switchgear, switchboards, PDUs, eHouses for data centers; vertically integra | https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm |
| American Superconductor (AMSC) | Nasdaq:AMSC | unknown (-) | dist-xfmr | keep | Oil-filled transformers up to 36 kV, dry-type, power transformers to 245 kV via Comtrafo (Brazil) and Comtrafo ownership | https://www.sec.gov/Archives/edgar/data/880807/000143774926034936/amsc20260930_10q.htm |
| Powell Industries | Nasdaq:POWL | unknown (-) | mv-switchgear | keep | Metal-clad and arc-resistant MV switchgear, MV breakers, PCRs, e-houses, bus duct | https://www.sec.gov/Archives/edgar/data/80420/000008042026000143/powl-20260930.htm |
| Forgent Power Solutions | NYSE:FPS | unknown (-) | mv-switchgear | keep | Switchgear, switchboards, e-houses, transformers, PDUs; makes MV switchgear in-house | https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm |
| Vertiv | NYSE:VRT | unknown (-) | mv-switchgear | keep | Low/medium voltage switchgear, busbar, prefabricated modular power | https://www.sec.gov/Archives/edgar/data/1674101/000162828026067893/vrt-20260930.htm |
| nVent Electric (Electrical Products Group) | NYSE:NVT | unknown (-) | mv-switchgear | keep | Switchgear, enclosures and bus systems from Avail EPG | https://www.sec.gov/Archives/edgar/data/1720635/000162828026068596/nvt-20260930.htm |
| AZZ Inc | NYSE:AZZ | unknown (-) | mv-switchgear | keep | Custom switchgear, enclosures, MV/HV bus duct (Infrastructure Solutions) | https://www.sec.gov/Archives/edgar/data/8947/000000894726000068/azz-20260228.htm |
| Hubbell Incorporated (Hipotronics / Haefely Hipotronics brand) | NYSE:HUBB | unknown (-) | bushing-test-labs | keep | AC/DC high-voltage test sets, partial-discharge systems and impulse generators (Hipotronics line). | https://www.sec.gov/Archives/edgar/data/48898/000162828026007500/hubb-20251231xex211.htm |
| Calumet, Inc. | Nasdaq:CLMT | unknown (-) | insulating-fluid | keep | Naphthenic lubricating oils including transformer oil base (Shreveport, Princeton, Cotton Valley, Louisiana, per 10-K pr | https://www.sec.gov/Archives/edgar/data/2013745/000201374526000007/clmt-20251231x10k.htm |
| Huntsman Corporation (Advanced Materials, Araldite) | NYSE:HUN | unknown (-) | bushing-epoxy-system | keep | Araldite epoxy casting and impregnation systems; states it is a leading supplier of insulating materials for switchgear, | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | goes-inhibitor-slabs | keep | Melts, casts and hot-rolls GOES slabs/hot band at Butler Works, PA (sole US GOES maker) | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| Morgan Advanced Materials | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mo-mn-metallization-paste | keep | Mo-Mn metallising of ceramics, captive | https://www.morgantechnicalceramics.com/products/metallised-ceramic-components/metallising-processes/ |
| IPG Photonics | Nasdaq:IPGP | unknown (-) | high-power-fiber-laser | keep | Yb fibre lasers 0.5 to 120 kW, fibre amplifiers, diode lasers and laser systems | https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm |
| nLIGHT | Nasdaq:LASR | unknown (-) | high-power-fiber-laser | keep | High-power semiconductor lasers and fibre lasers sold to system builders | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| Wuhan Raycus Fiber Laser Technologies | SZSE:300747 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-power-fiber-laser | keep | Pulsed and CW fibre lasers up to tens of kW; domestic Chinese leader | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| Huntsman Corporation (Advanced Materials, Araldite) | NYSE:HUN | unknown (-) | epoxy-ris-resin | keep | Basic and advanced epoxy resins and formulations, including bushing insulating materials; the existing map names Huntsma | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| ESCO Technologies (Morgan Schaffer, Doble) | NYSE:ESE | unknown (-) | gas-monitoring | keep | DGA analyzers, oil testing and data management (Morgan Schaffer); transformer test and monitoring via Doble (Utility Sol | https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm |
| Nippon Steel Corporation | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | Hi-B and domain-refined GOES; owner of US Steel, which plans a GOES line at Big River | https://newswitch.jp/p/47464 |
| JFE Steel (JFE Holdings) | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | GOES in Japan; with JSW in India, targeting 350 kt/yr | https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html |
| JSW Steel (JSW Electrical Steel JV with JFE) | JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes | keep_flagged | GOES at Vijayanagar and Nashik, jointly with JFE Steel | https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html |
| Baoshan Iron & Steel (Baosteel, China Baowu) | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | Hi-B GOES; listed by Zhiyan as a main listed GOES maker | https://www.chyxx.com/industry/1264540.html |
| Shougang Co., Ltd (Shougang Zhixin / Qian'an) | SZSE:000959 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | Hi-B and laser-refined GOES (Qian'an); named in the Zhiyan list | https://www.chyxx.com/industry/1264540.html |
| Hunan Valin Steel (Hunan Hualing) | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | [note kept private] |  |
| Stalprodukt S.A. | WSE:STP (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes | keep_flagged | Named in the node hint as a GOES maker; not confirmed by any source I read | https://www.parkiet.com/spolka/stalprodukt |
| Standex International (Grid Technologies) | NYSE:SXI | unknown (-) | hv-bushings | keep_flagged | Instrument transformers, current sensors and bushings (small grid-tech segment) | https://www.sec.gov/Archives/edgar/data/310354/000143774926027789/sxi20260630_10k.htm |
| CG Power and Industrial Solutions | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | hv-bushings | keep_flagged | RIP bushings (claims ~650% capacity increase in 12 months) | https://www.tndindia.com/cg-is-well-positioned-to-make-the-most-of-the-strong-demand-environment/ |
| Shandong/Jiangsu Huaming Power Equipment (华明装备) | SZSE:002270 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | oltc | not_checked | On-load tap changers (core business, incl. vacuum OLTCs), de-energized tap changers, transformer accessories |  |
| Hyosung Heavy Industries (tap changers) | listing not verified (research names KRX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | oltc | keep_flagged | OLTCs (mentioned as capturing regional procurement share) | https://hyosunghico.s3.us-east-2.amazonaws.com/Transformer+Catalog.pdf |
| Yash Highvoltage Ltd | BSE:544310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ri-paper-resin-cores | keep_flagged | RIP/RIS and other HV transformer bushings. It is a core consumer rather than a core maker today; it plans in-house RIP/R | https://www.tndindia.com/trial-production-at-yash-highvoltage-transformer-bushing-factory-expected-in-h1fy27/amp/ |
| CG Power and Industrial Solutions | CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | ri-paper-resin-cores | keep_flagged | RIP bushings, with capacity reportedly up about 650% in 12 months. Whether it makes its own cores is unknown. | https://www.tndindia.com/cg-is-well-positioned-to-make-the-most-of-the-strong-demand-environment/ |
| Sieyuan Electric | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ri-paper-resin-cores | keep_flagged | 420 kV RIP bushings (Greek national grid project press release); core supply chain unknown. | https://www.thailand-business-news.com/pr-news/sieyuan-electrics-420-kv-rip-bushings-successfully-applied-in-a-core-project-of-the-greek-national-grid |
| Hubbell Inc | NYSE:HUBB | unknown (-) | ri-paper-resin-cores | keep_flagged | [note kept private] | https://www.sec.gov/Archives/edgar/data/48898/000162828026007500/hubb-20251231.htm |
| GE Vernova | NYSE:GEV | unknown (-) | ri-paper-resin-cores | keep_flagged | RIP/RIS dry bushings up to 245 kV (Sesto San Giovanni) | https://transformer-technology.com/ge-vernova-expands-manufacturing-facility-in-sesto-san-giovanni-italy/ |
| Andritz (Andritz Metals) | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-annealing-furnaces | keep_flagged | Annealing/coating lines and a new furnace concept for electrical steel, mainly NGO | https://eurometal.net/andritz-sets-focus-on-electrical-steel-technology/ |
| Danieli | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-annealing-furnaces | not_checked | Electrical steel processing equipment (not confirmed for GOES in this research) | https://news.metal.com/newscontent/103855608-SMM-SteelUtva-Silosi-AD-Kovin-selects-Danieli-for-new-ERW-tube-line |
| Chugai Ro | TSE:1964 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-annealing-furnaces | not_checked | Industrial furnaces incl. annealing lines; GOES capability unconfirmed | https://www.steelorbis.com/steel-news/latest-news/japans-chugai-ro-delivers-electric-bright-annealing-line-to-romanias-otelinox-1474287.htm |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) | Nasdaq:PKOH | unknown (-) | goes-annealing-furnaces | not_checked | Induction heating/melting equipment; no evidence found of GOES annealing furnaces | https://www.sec.gov/cgi-bin/browse-edgar?company=park-ohio |
| Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) | public | unknown (-) | goes-laser-scribing | not_checked | Large steelmakers are believed to run scribing lines in-house. I did not confirm this from a source. They are named as l | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7442260 |
| IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) | public | unknown (-) | goes-laser-scribing | not_checked | Possible suppliers of high-power fibre or solid-state laser sources and scanners. No source shows any supplying scribing | https://www.coherent.com/zh/machines-systems/laser-marking-engraving/powerline-series |
| Tateho Chemical Industries Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes-mgo-coating | keep_flagged | Electrical-steel-grade MgO for annealing separators, made from bittern (seawater magnesium). Its recruitment page says i | https://jsite.mhlw.go.jp/hyogo-roudoukyoku/content/contents/002504228.pdf |
| Konoshima Chemical Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes-mgo-coating | keep_flagged | Likely MgO for annealing separators, listed from my training knowledge and not confirmed by any source here. It is one o | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11097955 |
| Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) | NYSE:MLM | unknown (-) | goes-mgo-coating | not_checked | Magnesia and magnesium hydroxide products in the US. No evidence found of electrical-steel-grade MgO. Listed only as a p | https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm |
| Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vac-interrupter | keep_flagged | [note kept private] |  |
| Meidensha Corporation | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters and vacuum circuit breakers (including 'green' SF6-free HV VCBs). Sells interrupters externally from | https://www.areadevelopment.com/newsItems/10-21-2025/meiden-america-switchgear-gray-court-south-carolina.shtml |
| Chengdu Xuguang Electronics (旭光电子) | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vac-interrupter | keep_flagged | Vacuum interrupters and ceramic parts (named in market-report vendor lists). Ticker and listing come from my own knowled | https://www.marketresearchfuture.com/reports/vacuum-interrupter-market/companies |
| Eaton Corporation plc | NYSE:ETN | unknown (-) | vac-interrupter | keep_flagged | [note kept private] | https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp |
| Siemens AG | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | vac-interrupter | keep_flagged | [note kept private] | https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp |
| ABB Ltd | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | vac-interrupter | keep_flagged | [note kept private] | https://www.abb.com/global/en/areas/electrification/medium-voltage/grid-components/core-components/vacuum-interrupters-poles |
| Mitsubishi Electric Corporation | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vac-interrupter | keep_flagged | [note kept private] | https://www.mitsubishielectric.com/eig/energysystems/products/switchgear/vi/index.html |
| JFE Holdings (JFE Steel) | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | Hi-B, domain-refined GOES and the know-how shared into the JSW JFE JV | https://aist.org/jsw-steel-and-jfe-sign-agreement-for-electrical-steel-technology |
| Nippon Steel Corp | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | Highest-grade low-loss domain-refined GOES; planned GOES line at US Steel Big River | https://newswitch.jp/p/47464 |
| POSCO Holdings (POSCO) | NYSE:PKX / KRX:005490 | unknown (-) | goes-process-licences | keep_flagged | Hi-B GOES (Pohang) | https://www.sec.gov/Archives/edgar/data/889132/000119312526480734/d166728dex991.htm |
| JSW Steel (50% of JSW JFE Electrical Steel) | JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes-process-licences | keep_flagged | GOES via 50:50 JV using JFE technology, Vijayanagar and Nashik | https://aist.org/jsw-steel-establishes-electrical-steel-jv |
| Baoshan Iron & Steel (Baosteel) | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | Hi-B GOES, ~500 kt of China's 620 kt in 2023 (snippet) | https://www.chyxx.com/industry/1264540.html |
| Hualing Steel (Valin) | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | [note kept private] |  |
| Jiuquan Iron & Steel (Jiugang) | SSE:600307 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | Trial-produced high-induction GOES (Nov 2026) | https://www.stdaily.com/web/gdxw/2026-11/19/content_615849.html |
| Aperam | Euronext Amsterdam:APAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-process-licences | keep_flagged | Electrical steel (GOES in Brazil, unconfirmed) | https://www.aperam.com/about-us/plants/timoteo/ |
| Shaanxi Sirui Advanced Materials (斯瑞新材) | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-contact | keep_flagged | CuCr and CuW medium/high-voltage contact products (contact discs) plus high-strength high-conductivity copper alloys, op | https://fxbaogao.com/detail/5383694 |
| Zhejiang Baoguang (宝光股份, Baoguang Co.) | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-contact | keep_flagged | Vacuum interrupters and vacuum switchgear, reportedly with in-house CuCr (full chain control per engine notes) |  |
| Modison Metals Limited | listing not verified (research names BSE / NSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | cucr-contact | not_checked | Copper chromium discs for MV/HV; powder metallurgy or melt-alloyed in house | https://m.indiamart.com/modison-metals/medium-high-voltage.html |
| Meidensha (Japan) | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-contact | keep_flagged | Vacuum interrupters with in-house CuCr; claim of ultra-high-purity CuCr from a vendor sales page only | https://xbrele.com/?p=2802 |
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | metallized-alumina-envelope | keep_flagged | Metallized alumina ceramic envelopes for vacuum interrupters (0.38-252 kV) alongside its own vacuum interrupters; powder |  |
| Carborundum Universal Ltd (CUMI) - Murugappa Group | NSE:CARBORUNIV (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | metallized-alumina-envelope | keep_flagged | High-purity alumina metallized ceramic cylinders for vacuum interrupters (Mo-Mn plus Ni plating); self-described world n | https://www.cumi-murugappa.com/ceramics/ic/products/metallised-cylinders-for-vaccum-interrupters/ |
| Kyocera Corp | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown (-) | metallized-alumina-envelope | keep_flagged | Ceramic insulator tubes (metallized) for vacuum interrupters, MV switchgear about 6-80 kV, with dedicated mass-productio | https://global.kyocera.com/prdct/fc/product/category/metalize/metalize009.html |
| Tateho Chemical Industries Co., Ltd. | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | mgo-annealing-separator | keep_flagged | Silicon-steel-grade MgO for annealing separators (patent filing for MgO for annealing separators and GOES, JP6472767B2 p | https://marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silicon-Steel-Grade-Magnesium-41809196 |
| ICL Group Ltd. | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown (-) | mgo-annealing-separator | not_checked | Magnesia products within specialty minerals (ICL-IP listed in a silicon-steel MgO maker report); steel-grade MgO not con | https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm |
| Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) | NYSE:MLM | unknown (-) | mgo-annealing-separator | not_checked | Magnesia-based products; no GOES separator link found. | https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm |
| Shaanxi Sirui Advanced Materials (斯瑞新材) | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cr-powder | keep_flagged | High-performance metal chromium powder (used internally for CuCr contacts, also sold for superalloy and targets), plus C |  |
| Sumitomo Chemical | TSE:4005 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-alumina-powder | keep_flagged | AKP-series high-purity fine alumina powders (4N+), also calcined alumina | https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239 |
| Nippon Light Metal Holdings | TSE:5703 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-alumina-powder | keep_flagged | Calcined and low-soda alumina powders and alumina chemicals | https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239 |
| Sasol Limited (Advanced Materials, Germany) | NYSE:SSL; also listed on JSE (symbol there not recorded) | unknown (-) | high-purity-alumina-powder | not_checked | High-purity alumina from its aluminium-alkoxide (Ziegler) route, plus boehmite/alumina hydrates; Sasol mentions high-pur | https://www.sec.gov/Archives/edgar/data/314590/000110465926104048/ssl-20260630x20f.htm |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-brazing-furnaces | keep_flagged | Vector-series vacuum furnaces including vacuum brazing (VAB chamber furnaces); group includes Retech. | https://www.directindustry.com/prod/seco-warwick/product-16223-2658404.html |
| PVA TePla AG | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-brazing-furnaces | keep_flagged | High-end vacuum brazing and sintering furnaces (named by Chinese industry portal). | https://www.chyxx.com/industry/1261677.html |
| Han's Laser Technology | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-domain-refinement-lasers | keep_flagged | General industrial laser systems; whether it sells GOES scribing machines is unconfirmed. |  |
| Oerlikon (Oerlikon Barmag / Nonwoven) | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pet-spunbond-lines | not_checked | Spunbond and meltblown equipment and components; Barmag spinning systems. Current status of nonwoven business not verifi | https://www.oerlikon.com/barmag/en/about-us/news/focus-on-the-entire-process-chain-in-nonwovens-manufacturing |
| Andritz | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pet-spunbond-lines | keep_flagged | Nonwoven lines, mainly spunlace, needlepunch and hygiene; spunbond capability not confirmed | https://www.andritz.com/newsroom-en/nonwoven-and-textile |
| Nordson (fiber/melt blown and spunbond dies, hypothesis) | Nasdaq:NDSN | unknown (-) | pet-spunbond-lines | keep_flagged | Components (dies, spin beams, filament systems) rather than whole lines; from own knowledge, not verified | https://www.nordson.com |
| Tsukishima Kikai Co. | TSE:6332 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mgo-calcining-kilns | keep_flagged | Process plants and equipment including rotary kilns, dryers and calcination equipment (from knowledge; not confirmed for | https://www.tsk-g.co.jp/ |
| Kurimoto, Ltd. | TSE:5602 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mgo-calcining-kilns | keep_flagged | Industrial machinery including rotary kilns and powder-processing equipment (from knowledge) | https://www.kurimoto.co.jp/ |
| Hosokawa Micron Corp. (including Hosokawa Alpine AG, Germany) | TSE:6277 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mgo-calcining-kilns | not_checked | Jet mills, air classifiers and powder-processing systems (Alpine jet mills, ATP classifiers). Hosokawa Alpine is a subsi | https://www.hosokawa.co.jp/ |
| FLSmidth & Co. | Nasdaq Copenhagen:FLS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists FLSMIDTH & CO. A/S (CIK 1433087); not verified as this company)) | unknown (-) | mgo-calcining-kilns | keep_flagged | [note kept private] | https://www.flsmidth.com/ |
| Metso Corporation | Nasdaq Helsinki:METSO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mgo-calcining-kilns | keep_flagged | [note kept private] | https://www.metso.com/ |
| CITIC Heavy Industries Co. | SSE:601608 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mgo-calcining-kilns | keep_flagged | Large rotary kilns and mineral-processing equipment (from knowledge, not verified) | https://www.citichmc.com/ |
| Eaton Corporation plc (Cooper Power Systems) | NYSE:ETN | unknown (-) | dist-xfmr | not_checked | Pad-mount and substation liquid-filled and dry-type transformers, unit substations | https://www.eaton.com |
| Hubbell Inc (Systems Control) | NYSE:HUBB | unknown (-) | dist-xfmr | not_checked | Distribution/power transformers via Systems Control and utility products | https://www.hubbell.com |
| GE Vernova / Prolec GE | NYSE:GEV | unknown (-) | dist-xfmr | not_checked | Power and distribution transformers via Prolec GE (acquired SPX Transformer Solutions; GE Vernova buying remaining Prole | https://www.sec.gov/Archives/edgar/data/88205/000008820525000007/spxc-20241231.htm |
| Siemens Energy | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | dist-xfmr | keep_flagged | Power and distribution transformers (Weiz, Charlotte, Richland MS) | https://www.siemens-energy.com |
| Schneider Electric | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | Dry-type and liquid-filled distribution transformers (Square D, Trihal cast resin) | https://www.se.com |
| ABB | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | dist-xfmr | not_checked | Dry-type distribution transformers (sold liquid-filled business to Hitachi); data center electrification | https://www.sec.gov/Archives/edgar/data/746598/000074659825000045/brc-20250731.htm |
| Hammond Power Solutions | TSX:HPS.A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | Dry-type transformers (Guelph, Mexico), liquid-filled via Hammond/ Southwest; data center focus | https://www.hammondpowersolutions.com |
| Sanmina Corporation | Nasdaq:SANM | unknown (-) | dist-xfmr | keep_flagged | Energy products incl. medium voltage distribution transformers, instrument transformers, switchgear (small share of reve | https://www.sec.gov/Archives/edgar/data/897723/000089772326000048/sanm-20261003.htm |
| Hyosung Heavy Industries | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | not_checked | Power and distribution transformers; Memphis plant; North America sales over 1 trillion won | https://biz.newdaily.co.kr/site/data/html/2026/02/13/2026021300166.html |
| LS Electric | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | Transformers and switchgear; Utah switchgear plant | https://news.mtn.co.kr/news-detail/2026072816332515766 |
| HD Hyundai Electric | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | Power and distribution transformers; Alabama plant | https://ceoscoredaily.com/page/view/2025111916511077265 |
| WEG S.A. | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | Distribution and power transformers (Brazil, Mexico, US via Transformers Business) | https://www.weg.net |
| Siemens Energy | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | lpt | not_checked | Large power transformers and GSUs; Charlotte NC plant from 2027 | https://www.sec.gov/Archives/edgar/data/1144879/000149315225028791/ex10-1.htm |
| GE Vernova (Prolec GE) | NYSE:GEV | unknown (-) | lpt | not_checked | Transformers across most ratings via Prolec GE, seven plants, five in the US | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm |
| Hyosung Heavy Industries | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Extra-high-voltage power transformers incl. 765 kV; Changwon, Memphis TN | https://www.koreatimes.co.kr/business/companies/20261016/hyosung-heavy-industries-doubles-export-capacity-with-changwon-factory |
| HD Hyundai Electric | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | [note kept private] |  |
| LS Electric | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | HV power transformers; large-LPT share smaller than Hyosung/HD (hypothesis) | https://www.koreatimes.co.kr/business/companies/20260507/hyosung-hd-hyundai-ls-benefit-from-ai-supercycle |
| Iljin Electric | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Mid-size power transformers, exports to US | https://www.koreatimes.co.kr/business/companies/20260507/hyosung-hd-hyundai-ls-benefit-from-ai-supercycle |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | not_checked | Large power transformers (Japan; US via MEPPI) | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Meidensha | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers up to 500 kV class | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Fuji Electric | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers to about 275 kV class | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| TBEA Co. | SSE:600089 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | UHV and EHV transformers up to 1000 kV | https://www.sec.gov/Archives/edgar/data/1611005/000117891326001842/zk2634883.htm |
| Sieyuan Electric | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | not_checked | Transformers and reactors up to 500 kV, switchgear | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| China XD Electric | SSE:601179 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | UHV transformers, switchgear | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Baoding Tianwei Baobian Electric | SSE:600550 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers up to 500 kV | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| WEG | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers up to about 400 kV, expanding in US/Mexico | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| CG Power and Industrial Solutions | NSE:CGPOWER (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | not_checked | Power transformers up to 400-765 kV class | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Transformers and Rectifiers (India) | NSE:TARIL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers up to 400 kV | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Elsewedy Electric | EGX:ELSE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | lpt | keep_flagged | Power transformers up to about 500 kV class | https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/ |
| Eaton | NYSE:ETN | unknown (-) | mv-switchgear | not_checked | MV and LV switchgear, vacuum interrupters and breakers; buying COL Group | https://www.sec.gov/Archives/edgar/data/1551182/000155118226000040/etn-20260930.htm |
| Riot Platforms (ESS Metron) | Nasdaq:RIOT | unknown (-) | mv-switchgear | keep_flagged | ESS Metron makes low and medium voltage switchgear and PDUs, mainly captive | https://www.sec.gov/Archives/edgar/data/1167419/000110465926122368/riot-ex99d2.htm |
| Regal Rexnord (Thomson Power Systems) | NYSE:RRX | unknown (-) | mv-switchgear | not_checked | Paralleling and transfer switchgear (low and medium voltage) | https://www.sec.gov/Archives/edgar/data/82811/000008281126000238/rbc-20260930.htm |
| Schneider Electric | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | MV switchgear (SM6, RM6, Premset, SF6-free), LV switchboards | https://blog.se.com/datacenter/2026/07/02/why-supply-chains-are-changing-under-rising-demand-and-complexity/ |
| Siemens AG | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | mv-switchgear | keep_flagged | MV switchgear (NXAIR, 8DJH, Blue GIS), Virginia plant with Jabil | https://pv-magazine-usa.com/2026/05/28/siemens-and-jabil-to-expand-electrical-equipment-manufacturing-in-virginia/ |
| ABB | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | mv-switchgear | not_checked | MV switchgear (UniGear, ZX, SafeGear), vacuum breakers | https://www.sec.gov/Archives/edgar/data/1035983/000110465926017530/fix-20251231x10k.htm |
| GE Vernova (incl. Prolec GE) | NYSE:GEV | unknown (-) | mv-switchgear | not_checked | Switchgear in Power Transmission and substation solutions | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV switchgear and vacuum interrupters | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf |
| Meidensha | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV switchgear and vacuum interrupters | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf |
| Fuji Electric | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV switchgear, power distribution | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf |
| LS Electric | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | MV/LV switchgear, e-houses, busway | https://news.mtn.co.kr/news-detail/2026072816332515766 |
| HD Hyundai Electric | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | MV/HV switchgear and transformers | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev3q2026form10-q.pdf |
| Hyosung Heavy Industries | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | MV/HV switchgear, GIS and transformers | https://www.sec.gov/Archives/edgar/data/887225/000119312526000000/placeholder |
| Sieyuan Electric | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV/HV switchgear, GIS |  |
| Zhejiang Chint Electrics | SSE:601877 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | LV and MV switchgear and breakers |  |
| Beijing Creative Distribution Automation (Kelin) | SZSE:002350 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | keep_flagged | MV switchgear and ring main units |  |
| CG Power and Industrial Solutions | NSE:CGPOWER (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV switchgear |  |
| Larsen & Toubro (Electrical and Automation) | NSE:LT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mv-switchgear | not_checked | MV and LV switchgear |  |
| Worthington Steel, Inc. (incl. Tempel) | NYSE:WS | unknown (-) | core | not_checked | Precision electrical steel laminations and transformer cores (Tempel), plus amorphous cores via the Canada expansion | https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm |
| HD Hyundai Electric | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core | not_checked | Captive core cutting and stacking, automated in its Ulsan plant | https://www.inews24.com/view/2004734 |
| Hyosung Heavy Industries | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core | not_checked | Captive core processing (inferred, not verified) |  |
| Ilijin Electric | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core | keep_flagged | Transformers using GOES cores, with captive core work (inferred) | https://bullstory.io/blog/변압기-관련주-완전정리-대장주부터-숨은-수혜주까지-2026년-최신 |
| Apar Industries | APARINDS (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | winding-wire | keep_flagged | CTC and transformer winding wire (conductors segment), with enamelled wire | https://powerpeakdigest.com/tag/ctc-expansion/ |
| Zhejiang Hongyuan (Hongyuan Co., 宏远股份) | Beijing Stock Exchange:920018 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | winding-wire | not_checked | Transformer magnet wire, CTC (transposed conductor), paper-insulated wire |  |
| Jinbei Electric (金杯电工) | Shenzhen:002533 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | winding-wire | not_checked | Flat magnet wire for transformers and EV motors, cables |  |
| Furukawa Electric (owner of Essex Furukawa Magnet Wire) | TSE:5801 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | winding-wire | not_checked | Magnet wire (Furukawa Magnet Wire, Essex Furukawa) incl. rectangular wire for transformers | https://www.furukawa.co.jp/ |
| Sumitomo Electric Industries | TSE:5802 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) | unknown (-) | winding-wire | not_checked | Enamelled and magnet wire (Sumitomo Electric Wintec) | https://sumitomoelectric.com/ |
| Prysmian (Essex/Encore) | Borsa Italiana:PRY (not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) | unknown (-) | winding-wire | not_checked | Magnet wire and building wire (Encore); mainly cable | https://www.prysmian.com/ |
| WEG S.A. | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | winding-wire | not_checked | Enamelled wire for own transformers and motors (captive; my knowledge) | https://www.weg.net/ |
| Ram Ratna Wires | RAMRAT (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | winding-wire | not_checked | Winding wires (my knowledge, unverified) | https://www.ramratna.com/ |
| Precision Wires India | PRECWIRE (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | winding-wire | not_checked | Winding wires and CTC (my knowledge, unverified) | https://www.precisionwires.com/ |
| Vertiv Holdings | NYSE:VRT | unknown (-) | busway-ups-pdu | not_checked | UPS, busbar and SmartRun overhead busway, PDUs, switchgear, rack PDUs, prefab power modules | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm |
| Eaton Corp plc | NYSE:ETN | unknown (-) | busway-ups-pdu | not_checked | UPS (incl. Tripp Lite), PDUs, busway (50% stake in Jiangsu YiNeng busway in China), switchgear | https://www.sec.gov/Archives/edgar/data/1551182/000155118224000006/etn-20231231.htm |
| Schneider Electric (APC, Galaxy UPS, I-Line busway, Motivair) | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | busway-ups-pdu | not_checked | UPS, busway, PDUs, switchgear | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm |
| Legrand (Starline busway, Raritan PDUs, UPS) | Euronext Paris:LR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | busway-ups-pdu | not_checked | Starline track busway, rack PDUs, UPS | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm |
| nVent Electric | NYSE:NVT | unknown (-) | busway-ups-pdu | keep_flagged | Data center power distribution, racks, enclosures | https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm |
| Forgent Power Solutions | NYSE:FPS | unknown (-) | busway-ups-pdu | not_checked | PDUs, remote power panels, switchgear, switchboards, ATS, transformers, power skids | https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm |
| Accelevation Holdings | Nasdaq:ACCV | unknown (-) | busway-ups-pdu | not_checked | Custom PDUs and remote power panels via acquisition | https://www.sec.gov/Archives/edgar/data/2141406/000162828026073820/accv-20260930.htm |
| IES Holdings (custom engineered solutions) | Nasdaq:IESC | unknown (-) | busway-ups-pdu | keep_flagged | Metal-enclosed bus duct, custom power distribution equipment (mainly a contractor; manufacturing is a segment) | https://www.sec.gov/Archives/edgar/data/1048268/000104826826000175/iesc-20260930.htm |
| Flex Ltd (Anord Mardix) | Nasdaq:FLEX | unknown (-) | busway-ups-pdu | not_checked | Prefabricated switchgear, busway, PDUs/RPPs, power pods | https://www.sec.gov/Archives/edgar/data/866374/000119312526454502/d150156dex992.htm |
| EnerSys | NYSE:ENS | unknown (-) | busway-ups-pdu | not_checked | Batteries for UPS, integrated power and enclosure systems for data centers (battery, not UPS cabinet itself) | https://www.sec.gov/Archives/edgar/data/1289308/000162828026036900/ens-20260331.htm |
| AirJoule Technologies (BitSink) | Nasdaq:AIRJ | unknown (-) | busway-ups-pdu | not_checked | UL-listed switchboards, PDUs inside modular AI blocks | https://www.sec.gov/Archives/edgar/data/1855474/000185547426000006/airj-20260930.htm |
| Riot Platforms (ESS Metron, captive) | Nasdaq:RIOT | unknown (-) | busway-ups-pdu | keep_flagged | LV/MV switchgear and PDUs, mostly for own use | https://www.sec.gov/Archives/edgar/data/1167419/000110465926122368/riot-ex99d2.htm |
| AMETEK (Electronic Instruments power: UPS systems) | NYSE:AME | unknown (-) | busway-ups-pdu | not_checked | Uninterruptible power systems (industrial) | https://www.sec.gov/Archives/edgar/data/1037868/000103786826000016/ame-20251231.htm |
| Nippon Kodoshi Corporation | TSE:3891 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | insulation-board | keep_flagged | Cellulose specialty and electrical insulating papers; transformer role unverified (own knowledge) | https://www.mckinsey.com/industries/electric-power-and-natural-gas/our-insights/the-transformer-supercycle-why-demand-is-outrunning-supply |
| DuPont (Nomex aramid paper; substitute, not cellulose) | NYSE:DD | unknown (-) | insulation-board | keep_flagged | Nomex aramid insulation paper | https://www.sec.gov/Archives/edgar/data/1666700/000166670026000060/dd-20260930.htm |
| Atlanta Electricals Ltd | ATLANTA (listings unpaired: NSE / BSE) (unverified); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | tank-cooling | keep_flagged | Transformer tanks and radiators (robotic facility) alongside power and distribution transformers; may be mainly captive | https://www.tndindia.com/?p=37880 |
| Sieyuan Electric | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | tank-cooling | keep_flagged | Transformers; tanks presumed in-house | https://www.sec.gov/Archives/edgar/data/1120370/000143774926016321/bwen20260331_10q.htm |
| Qingdao Yunlu Advanced Materials Technology Co. | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | amorphous | keep_flagged | Amorphous and nanocrystalline ribbon, strips and cores (identified from the map and the engine's known list; Yunlu's own | https://www.pv-magazine-india.com/press-releases/proterial-to-establish-a-production-site-for-amorphous-metal-material-metglas-in-india |
| Advanced Technology & Materials Co. (AT&M, Antai Technology) | Shenzhen:000969 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | amorphous | keep_flagged | Amorphous and nanocrystalline ribbon and strip; AT&M's ownership is by China Iron & Steel Research Institute (CISRI) and | https://www.pv-magazine-india.com/press-releases/proterial-to-establish-a-production-site-for-amorphous-metal-material-metglas-in-india |
| NGK Insulators | TSE:5333 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | Porcelain bushing housings and HV insulators | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| Hubbell Inc | NYSE:HUBB | unknown (-) | bushing-housings | keep_flagged | Porcelain and polymer insulators (Ohio Brass, Lapp lines) | https://www.sec.gov/Archives/edgar/data/80035/000008003526000007/plpc-20251231.htm |
| Jiangsu Shemar Electric | SSE:603530 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | Composite hollow insulators and bushing housings | https://www.wboc.com/online_features/press_releases/five-reputable-composite-insulator-enterprises-in-china-2026-upgrading-power-grid-insulation-safety-performance/article_cd878231-6290-517e-9f2a-afff469d8d7b.html |
| Dalian Insulator Group | SZSE:002606 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | Porcelain and composite insulators and hollow housings | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| China XD Electric | SSE:601179 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | UHV bushings and porcelain housings (Xi'an) | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| Pinggao Electric | SSE:600312 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | UHV bushings, porcelain housings | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| Bharat Heavy Electricals | NSE:BHEL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-housings | keep_flagged | Porcelain insulators (insulator plant, prior knowledge) | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| Siemens Energy | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | bushing-housings | keep_flagged | Bushings for own transformers (captive) | https://www.mordorintelligence.com/industry-reports/industrial-insulator-market |
| Nissin Electric Co., Ltd. (UHV test products) | TSE:6641 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-test-labs | keep_flagged | High-voltage test products (impulse and AC test equipment); also shown in the engine's aero-engines chain. | https://nissin.jp/e/product/uhv_test/ |
| Freeport-McMoRan | NYSE:FCX | unknown (-) | copper-bar | keep_flagged | Continuous cast copper rod from its own cathode (Freeport Copper Products). | https://www.sec.gov/Archives/edgar/data/831259/000083125926000012/fcx-20251231.htm |
| Southern Copper | NYSE:SCCO | unknown (-) | copper-bar | keep_flagged | Refined copper rod from a copper rod plant in Mexico; also lists copper busbar in an exhibit. | https://www.sec.gov/Archives/edgar/data/1001838/000110465926021492/scco-20251231x10k.htm |
| Steel Dynamics | Nasdaq:STLD | unknown (-) | copper-bar | keep_flagged | Operates a copper rod manufacturing facility (per management bio in 10-K; scale unknown). | https://www.sec.gov/Archives/edgar/data/1022671/000110465926021395/stld-20251231x10k.htm |
| Prysmian (incl. Encore Wire) | Borsa Italiana:PRY (not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) | unknown (-) | copper-bar | keep_flagged | Copper rod in-house for wire and cable (Encore rod mill in Texas, from knowledge). | https://cablecommunity.com/?p=25091 |
| Mueller Industries | NYSE:MLI | unknown (-) | copper-bar | keep_flagged | Copper and brass bar, rod and shapes (from knowledge; not verified in this pass). | https://www.sec.gov |
| KGHM Polska Miedz | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | copper-bar | keep_flagged | Copper wire rod (Cu-OFE and ETP) from own cathode (knowledge). | https://www.sec.gov |
| Aurubis | Xetra:NDA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | copper-bar | keep_flagged | Copper wire rod and shapes (busbar profiles), per IEA note on rod fabrication. | https://www.iea.org/commentaries/copper-prices-have-hit-record-highs-but-smelters-face-mounting-strategic-pressures |
| Shaanxi Baoguang Vacuum Electric Device (Baoguang) | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cu-cr-contact | keep_flagged | Vacuum interrupters with in-house CuCr and ceramic chain (map says it claims full-chain control) | https://sectors/datacenter/chains/electrical-distribution.json |
| Shaanxi Sirui Advanced Materials | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cu-cr-contact | keep_flagged | Copper-chromium contact material (listing unverified) | https://sectors/datacenter/chains/electrical-distribution.json |
| Chengdu Xuguang Electronics | listing not verified (research names SSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | cu-cr-contact | keep_flagged | Vacuum interrupters with in-house ceramic parts | https://sectors/datacenter/chains/electrical-distribution.json |
| Meidensha | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cu-cr-contact | keep_flagged | Vacuum interrupters (in-house contacts, likely) | https://sectors/datacenter/chains/electrical-distribution.json |
| Kyocera | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown (-) | cu-cr-contact | keep_flagged | Metallized alumina ceramic envelopes (unverified) | https://sectors/datacenter/chains/electrical-distribution.json |
| Martin Midstream Partners | Nasdaq:MMLP | unknown (-) | insulating-fluid | keep_flagged | Naphthenic lubricants from Smackover, Arkansas refinery, 7,700 bpd (Cross Oil); transformer-grade share not stated | https://www.sec.gov/Archives/edgar/data/1176334/000117633426000012/mmlp-20251231.htm |
| Shell, Idemitsu, ENEOS, Sinopec, PetroChina Kunlun, Apar Industries, Gandhar Oil, Savita Oil | public | unknown (-) | insulating-fluid | keep_flagged | [note kept private] | https://nynas.com |
| Shanghai Huaming Power Equipment (Huaming) | SZSE:002270 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | oltc-precision-machining | keep_flagged | OLTCs including components in-house (contacts, insulating cylinders, drives) | https://directindustry.com/prod/huaming-power-equipment-co-ltd/product-236850-2390053.html |
| Enpro Inc. (Technetics Group) | NYSE:NPO | unknown (-) | vi-bellows | keep_flagged | Edge-welded metal bellows (BELFAB) for semiconductor, space, aerospace and defense | https://www.sec.gov/Archives/edgar/data/1164863/000162828026009798/npo-20251231.htm |
| Senior plc (Senior Flexonics) | LSE:SNR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vi-bellows | keep_flagged | Flexible metal bellows and expansion joints (flexonics); interrupter supply unverified | https://www.sec.gov/Archives/edgar/data/1164863/000162828026009798/npo-20251231.htm |
| Nippon Pillar Packing | TSE:6490 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vi-bellows | keep_flagged | Metal bellows and expansion joints (my own knowledge, unverified) | https://mono.ipros.com/en/cg3/Welded bellows |
| SECO/WARWICK S.A. | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vi-brazing-furnace | keep_flagged | Vector UHV, a horizontal single-chamber vacuum furnace dedicated to brazing vacuum interrupters and circuit breakers. | https://www.secowarwick.com/en/brazing-vacuum-interrupters/ |
| PVA TePla AG | Frankfurt:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vi-brazing-furnace | keep_flagged | VI.Braze vacuum brazing furnace for vacuum interrupter production, and contract vacuum brazing services with 14 furnaces | https://www.pvatepla.com/products-technologies/brazing/vibraze/ |
| Olin Corporation (Epoxy) | NYSE:OLN | unknown (-) | bushing-epoxy-system | keep_flagged | Liquid and solid epoxy resins and formulated products; general epoxy supplier, not shown to supply bushing grades. | https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm |
| Westlake Corporation (incl. Hexion epoxy) | NYSE:WLK | unknown (-) | bushing-epoxy-system | keep_flagged | Epoxy resins in bulk; not shown to supply bushing grades. | https://www.sec.gov/Archives/edgar/data/1262823/000126282326000080/wlk-20260930.htm |
| Nan Ya Plastics | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bushing-epoxy-system | keep_flagged | Commodity and specialty epoxy resins (map record from another chain); no bushing link found. | https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm |
| Kobe Steel (Kobelco isostatic presses) | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-forming-sintering-equipment | keep_flagged | Hot and cold isostatic presses, including equipment for ceramics | https://www.kobelco.co.jp/english/products/machinery/ip/hip/ |
| PVA TePla AG | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-forming-sintering-equipment | keep_flagged | High-pressure and vacuum sintering furnaces | https://www.pvatepla.com/products-technologies/sintering/high-pressure-sintering/ |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-forming-sintering-equipment | keep_flagged | Vacuum furnaces; ceramic sintering furnaces not verified | https://www.pvatepla.com/products-technologies/sintering/high-pressure-sintering/ |
| Shimadzu | TSE:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown (-) | ceramic-forming-sintering-equipment | keep_flagged | Hot press furnaces for fine ceramics (small lab and production scale) | https://www.shimadzu.com/industry/products/furnace/vhp.html |
| PVA TePla AG | Xetra:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-sintering-furnaces | keep_flagged | Vacuum sintering and brazing furnaces; its VI.Braze is marketed for vacuum interrupter production | https://www.pvatepla.com/products-technologies/sintering/vacuum-sintering/ |
| ULVAC, Inc. | Tokyo Stock Exchange:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-sintering-furnaces | keep_flagged | FSC series vacuum sintering furnaces and other vacuum furnaces | https://www.ulvac.co.jp/en/products/vacuum_furnace/_fsc_series/index.html |
| Shimadzu Corporation | Tokyo Stock Exchange:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown (-) | cucr-sintering-furnaces | keep_flagged | Vacuum sintering and heat treatment furnaces (PHS and VESTA series per search snippet) | https://www.shimadzu.com/industry/products/furnace/index.html |
| SECO/WARWICK S.A. (incl. Retech) | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-sintering-furnaces | keep_flagged | Vacuum furnaces including vacuum melting (Retech) and sintering | https://www.pvatepla.com/products-technologies/sintering/ |
| Chugai Ro Co., Ltd. | Tokyo Stock Exchange:1964 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cucr-sintering-furnaces | keep_flagged | Industrial furnaces including vacuum furnaces (prior knowledge; not verified for CuCr) | https://www.jtekt.co.jp/e/products/equipment/industrial-heat-treatment-equipment/industrial-heat-treatment-equipment02.html |
| Danieli & C. | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-cold-rolling-mills | keep_flagged | Cold rolling tandem mills (6-high) for non-oriented silicon steel; also reversing mills (hypothesis) | https://www.aist.org/arcelormittal-jinxi-taps-danieli-for-tandem-mill-project |
| Andritz AG | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-cold-rolling-mills | keep_flagged | Reversing cold rolling mill and S6-high cold mill for electrical steel, plus annealing coating lines | https://www.andritz.com/newsroom-en/metals/2025-07-10-arcelormittal-group |
| Nippon Steel Corporation | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | In-house GOES slab and hot band (Hi-B GOES) | https://www.nipponsteel.com |
| JFE Holdings (JFE Steel) | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | In-house GOES slab and hot band; JV JSW JFE Electrical Steel India | https://www.jfe-steel.co.jp |
| POSCO Holdings | KRX:005490 / NYSE:PKX | unknown (-) | goes-inhibitor-slabs | keep_flagged | In-house GOES slab and hot band at Pohang | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000889132 |
| Baoshan Iron & Steel (Baosteel, China Baowu) | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | In-house GOES slab and hot band, Shanghai | https://www.baosteel.com |
| Shougang Co., Ltd (Qian'an) | SZSE:000959 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | In-house GOES slab/hot band | https://www.shougang.com.cn |
| Hunan Valin Steel (Hualing) | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | GOES chain, slab captive (unverified) | https://www.valinsteel.com |
| NLMK (VIZ-Stal, Lipetsk) | MOEX:NLMK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | GOES slab and hot band in house at Lipetsk | https://nlmk.com |
| Aperam (Timoteo, Brazil) | Euronext Amsterdam:APAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-inhibitor-slabs | keep_flagged | GOES slab/hot band at Timoteo (hypothesis) | https://www.aperam.com |
| Elmet Group Co. | Nasdaq:ELMT | unknown (-) | mo-mn-metallization-paste | keep_flagged | Molybdenum powder products (and tungsten) in its CMC division; sells to medical and defense markets, not shown to sell t | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Jinduicheng Molybdenum Group | SSE:601958 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Molybdenum oxide, powder and products (Mo powder by knowledge) | https://www.sec.gov/ |
| Xiamen Tungsten | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Tungsten and molybdenum powders and products (Mo by knowledge) | https://www.sec.gov/ |
| Noritake Co | TSE:5331 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Thick-film metallizing and electronic pastes; Mo-Mn paste not confirmed | https://www.sec.gov/ |
| Kyocera Corp | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Mo-Mn metallization made in-house for its own alumina ceramic parts (captive) | https://www.sec.gov/ |
| Maruwa Co | TSE:5344 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company)) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Metallized ceramics, captive paste (unverified) | https://www.sec.gov/ |
| Chengdu Xuguang Electronics | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mo-mn-metallization-paste | keep_flagged | Captive Mo-Mn metallization for ceramic parts (inferred) | https://www.sec.gov/ |
| CG Power and Industrial Solutions (in-house line) | CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | vacuum-impregnation-curing-equipment | keep_flagged | Operates its own automated winding, resin processing and curing line for RIP bushings (captive, not sold as equipment) | https://www.grenelpowers.ascentbw.com/assets/pdfs/rip_bushing_CG_catalogue.pdf |
| Valmet Oyj | Nasdaq Helsinki:VALMT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | crepe-paper-machines | keep_flagged | Paper and tissue machines including Yankee dryers; no evidence it supplies electrotechnical-grade lines specifically | https://www.valmet.com/tissue/machine-sections/yankeedryer/ |
| Andritz AG | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | crepe-paper-machines | keep_flagged | Tissue machines and PrimeDry Steel Yankee dryers | https://www.andritz.com/resource/blob/348816/16815155dd13f662911309720b1492d9/primedry-steelyankee-pulp-and-paper-en-data.pdf |
| Kadant Inc | NYSE:KAI | unknown (-) | crepe-paper-machines | keep_flagged | Doctoring, cleaning and filtration systems for paper machine rolls (creping doctors are a related product; creping not n | https://www.sec.gov/Archives/edgar/data/886346/000088634626000018/kai-20260103.htm |
| Nissan Chemical Corporation | TSE:4021 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Colloidal silica (Snowtex), the sol used in tension-insulation coatings. Use in GOES coating is not confirmed. | https://patents.google.com/patent/JPS62156227A/enExample |
| Fuso Chemical Co. | TSE:4368 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Colloidal silica. GOES use unconfirmed. | https://patents.google.com/patent/JPS62156227A/enExample |
| Ecolab (Nalco Water / Colloidal Technologies Group) | NYSE:ECL | unknown (-) | goes-mgo-additives | keep_flagged | Colloidal silica sols. GOES use unconfirmed. | https://patents.google.com/patent/JPS62156227A/enExample |
| Nippon Chemical Industrial Co., Ltd. | TSE:4092 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Specialty inorganic chemicals including phosphates (possible phosphate coating feed). GOES use not confirmed. | https://patents.google.com/patent/JPS62156227A/enExample |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | goes-mgo-additives | keep_flagged | TiO2 pigment, a candidate source of TiO2 additive. Whether GOES-grade anatase is sold is unconfirmed. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| Chemours | NYSE:CC | unknown (-) | goes-mgo-additives | keep_flagged | TiO2 (Ti-Pure), a candidate for the additive. GOES use unconfirmed. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| Ishihara Sangyo Kaisha | TSE:4028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Fine TiO2 (anatase and rutile) grades. Candidate for additive TiO2. GOES supply unconfirmed. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| Sakai Chemical Industry Co. | TSE:4078 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Fine TiO2 and strontium and barium compounds. Candidate for Sr and Ti additives, unconfirmed. | https://patents.google.com/patent/JPS62156227A/enExample |
| Titan Kogyo K.K. | TSE:4098 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Titanium dioxide and related fine powders. GOES use unconfirmed. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| Kronos Worldwide | NYSE:KRO | unknown (-) | goes-mgo-additives | keep_flagged | TiO2 pigment. Candidate only. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | goes-mgo-additives | keep_flagged | Rare-earth oxides and compounds, a candidate source of rare-earth additives. | https://patents.google.com/patent/JP2021123767A/en |
| Neo Performance Materials | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-mgo-additives | keep_flagged | Rare-earth separated oxides and compounds. Candidate. | https://patents.google.com/patent/JP2021123767A/en |
| Rio Tinto (US Borax) | NYSE:RIO; also listed on LSE, ASX (symbol there not recorded) | unknown (-) | goes-mgo-additives | keep_flagged | Boric acid and borates, a candidate for B-compound additive. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216 |
| ICL Group | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown (-) | goes-mgo-additives | not_checked | Phosphate chemicals. Candidate for coating phosphates. | https://patents.google.com/patent/JPS62156227A/enExample |
| Tateho Chemical Industries Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes-mgo-kilns | not_checked | High-purity MgO powders, including GOES annealing-separator grades. Whether it builds its own calcining and milling line | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5685920 |
| Konoshima Chemical Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | goes-mgo-kilns | not_checked | Magnesia and MgO powders. The engine lists it as a GOES MgO maker (ticker unverified). Whether it builds its own lines i | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5685920 |
| Coherent Corp. | NYSE:COHR | unknown (-) | high-power-fiber-laser | keep_flagged | [note kept private] | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| MKS Instruments (Spectra-Physics) | Nasdaq:MKSI | unknown (-) | high-power-fiber-laser | keep_flagged | Continuous-wave and pulsed lasers based on diode, DPSS and fibre technologies (mostly lower power / ultrafast, not kW sc | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Han's Laser Technology Industry Group | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-power-fiber-laser | keep_flagged | Laser equipment and own fibre lasers (mostly integrated systems) | https://www.sec.gov/Archives/edgar/data/1814215/000095017025061247/buru-20241231.htm |
| Minerals Technologies Inc (Minteq refractories) | NYSE:MTX | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Monolithic and pre-cast refractory products for steel; GOES furnace use not confirmed | https://www.sec.gov/Archives/edgar/data/891014/000089101425000018/form10k.htm |
| RHI Magnesita N.V. | LSE:RHIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Refractory bricks and monolithics (magnesia, alumina) incl. for industrial furnaces | https://www.sec.gov/ |
| Shinagawa Refractories | TSE:5351 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Alumina/silica-alumina refractories for steel and industrial furnaces | https://www.sec.gov/ |
| Krosaki Harima Corp. | TSE:5352 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Refractories for steel and furnaces | https://www.sec.gov/ |
| Vesuvius plc | LSE:VSVS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Refractory and flow-control products (steelmaking; annealing-furnace relevance unverified) | https://www.sec.gov/ |
| Morgan Advanced Materials | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Ceramic fibre insulation and thermal ceramics for high-temperature furnaces | https://www.sec.gov/ |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) | TSE:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Industrial hydrogen and nitrogen gases | https://www.sec.gov/ |
| SECO/WARWICK S.A. | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Furnaces including for electrical steels (builder of the furnace system) | https://www.secowarwick.com/en/tech-spotlights/furnaces-electrical-steels/ |
| Puyang Refractories Group | SZSE:002225 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Refractories, magnesia (listing and furnace relevance from knowledge only) | https://www.sec.gov/ |
| Andritz AG (Andritz Metals) | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | turnkey-line-vendors | keep_flagged | Annealing and coating lines for electrical steel (NOES shown at AM/NS Calvert; GOES DCL not confirmed) | https://www.aist.org/andritz-selected-to-supply-new-u-s-electrical-steel-facility |
| Olin Corporation (Epoxy segment) | NYSE:OLN | unknown (-) | epoxy-ris-resin | keep_flagged | Liquid and solid epoxy resins and precursors (epichlorohydrin, BPA). Base resin, not necessarily a bushing-specific form | https://www.sec.gov/Archives/edgar/data/74303/000007430326000027/oln-20251231.htm |
| Westlake Corporation (Westlake Epoxy, includes former Hexion epoxy) | NYSE:WLK | unknown (-) | epoxy-ris-resin | keep_flagged | Liquid and solid epoxy resins; closed its Pernis (Netherlands) epoxy units in 2025. | https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm |
| Nan Ya Plastics | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | keep_flagged | Epoxy resins (large Asian producer). Bushing grades not confirmed. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Kukdo Chemical | KRX:007690 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | keep_flagged | Epoxy resins and hardeners (large Korean producer). Bushing grades not confirmed. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| DIC Corporation | TSE:4631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | keep_flagged | Epoxy resins (Epiclon). Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Mitsubishi Chemical Group (Mitsubishi Chemical, jER epoxy) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | not_checked | Epoxy resins (jER). Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Nagase & Co (Nagase ChemteX, Denacol) | TSE:8012 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Nagase & Co., Ltd./ADR (CIK 2092248); not verified as this company)) | unknown (-) | epoxy-ris-resin | keep_flagged | Specialty epoxy resins (Denacol) through Nagase ChemteX. Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Daicel Corporation (Celloxide cycloaliphatic epoxy) | TSE:4202 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | keep_flagged | Cycloaliphatic epoxy resins (Celloxide). Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Atul Ltd | NSE:ATUL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | epoxy-ris-resin | keep_flagged | Epoxy resins and hardeners (India). Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Kingboard Holdings / Kingboard Chemical | HKEX:0148 | unknown (-) | epoxy-ris-resin | keep_flagged | Epoxy resin (captive, for laminates). Hypothesis. | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Nippon Steel Corporation | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-insulation-coating | not_checked | In-house tension insulation coating applied to its Hi-B/domain-refined GOES (inference from being a GOES maker; the coat | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7850792 |
| JFE Steel (JFE Holdings) | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-insulation-coating | not_checked | In-house tension insulation coating for its GOES, including the JSW JFE India JV (hypothesis). | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11981821 |
| POSCO Holdings (POSCO) | KRX:005490 / NYSE:PKX | unknown (-) | goes-insulation-coating | not_checked | In-house tension insulation coating for its GOES (hypothesis from being a GOES maker). | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12065713 |
| Cleveland-Cliffs Inc. | NYSE:CLF | unknown (-) | goes-insulation-coating | not_checked | The only US GOES producer; applies insulation coating in its own lines (hypothesis; coating not named in filings I read) | https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm |
| Baoshan Iron & Steel (Baosteel) | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | goes-insulation-coating | not_checked | In-house insulation coating on its GOES (about 500 kt of China's 620 kt per the map record snippet). | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8409370 |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | separator-additives | not_checked | TiO2 pigment (commodity titanium dioxide; additive-grade supply to separator makers not confirmed) | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm |
| Chemours Co | NYSE:CC | unknown (-) | separator-additives | not_checked | TiO2 (Ti-Pure), a commodity grade; supply to GOES separator not confirmed | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm |
| Ishihara Sangyo Kaisha | TSE:4028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | keep_flagged | TiO2 including specialty grades (hypothesis; not confirmed for this use) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926888 |
| Titan Kogyo | TSE:4098 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | keep_flagged | Fine TiO2 and titanium-based inorganic powders (hypothesis) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926888 |
| Tayca Corp | TSE:4027 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | keep_flagged | Fine TiO2 and other fine inorganic powders (hypothesis) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926888 |
| LB Group (Lomon Billions) | SZSE:002601 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | keep_flagged | TiO2 (largest Chinese producer; commodity grades) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926888 |
| Rio Tinto plc (borates) | NYSE:RIO; also listed on LSE (symbol there not recorded) | unknown (-) | separator-additives | not_checked | Boric acid and borates (Rio Tinto Borates) |  |
| SQM (Sociedad Quimica y Minera) | NYSE:SQM | unknown (-) | separator-additives | not_checked | Boric acid (produced at Salar de Atacama, though a minor line) | https://www.sec.gov/Archives/edgar/data/909037/000090903726000023/sqm-20251231.htm |
| United States Antimony Corp | NYSE:UAMY | unknown (-) | separator-additives | keep_flagged | Antimony trioxide and antimony trisulfide (not confirmed as separator additive; antimony sulfate for steel not confirmed | https://www.sec.gov/Archives/edgar/data/101538/000110465925110313/uamy-20250930xex10d1.htm |
| Hunan Gold Corp | SZSE:002155 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | keep_flagged | Antimony products (hypothesis) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10023932 |
| Nippon Chemical Industrial Co | TSE:4092 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | separator-additives | not_checked | Specialty inorganic chemicals, possibly including strontium or other metal compounds (hypothesis) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10023932 |
| GE Vernova (Kelman DGA 900 range) | NYSE:GEV | unknown (-) | gas-monitoring | keep_flagged | Kelman DGA900/DGA900PLUS, MULTITRANS, TAPTRANS online multi-gas monitors | https://www.gevernova.com/electrification/sites/default/files/resources/products/brochures/Kelman_DGA900PLUS-brochure-EN-33152-202606-LTR-R010.pdf |
| Vaisala | Nasdaq Helsinki:VAIAS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | gas-monitoring | keep_flagged | Optimus OPT100 online multi-gas DGA monitor, hydrogen and moisture sensors | https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm |
| NGK Insulators (NGK Corporation) | TSE:5333 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-porcelain | keep_flagged | Porcelain suspension, post and hollow insulators and bushing porcelain; world's largest HV porcelain maker (hypothesis) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Kyocera Corp | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown (-) | ceramic-porcelain | keep_flagged | Metallized alumina ceramic components; likely interrupter envelopes (hypothesis, from knowledge) | https://www.kyocera.com |
| Hubbell Inc | NYSE:HUBB | unknown (-) | ceramic-porcelain | keep_flagged | Porcelain and polymer insulators and bushing-related hardware via Hubbell Power Systems (from knowledge) | https://www.sec.gov/Archives/edgar/data/48898/000162828026007500/hubb-20251231.htm |
| Preformed Line Products | Nasdaq:PLPC | unknown (-) | ceramic-porcelain | keep_flagged | Polymer (composite) insulators and string hardware for utilities | https://www.sec.gov/Archives/edgar/data/80035/000008003526000007/plpc-20251231.htm |
| Pfisterer Holding SE | listing not verified (research names XETRA); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | ceramic-porcelain | keep_flagged | Composite insulators and cable accessories (from knowledge; listed in Frankfurt 2025, ticker unconfirmed) | https://www.pfisterer.com |
| Morgan Advanced Materials (Wesgo/Technical Ceramics) | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-porcelain | keep_flagged | Metallized alumina ceramic and ceramic-to-metal parts, possibly interrupter envelopes (hypothesis) | https://www.morganadvancedmaterials.com |
| Grasim Industries (Aditya Birla Insulators) | NSE:GRASIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-porcelain | keep_flagged | Porcelain and disc insulators (from knowledge) | https://www.adityabirla.com |
| GE Vernova | NYSE:GEV | unknown (-) | sf6-free | keep_flagged | SF6-free GIS using g3 (fluoronitrile/CO2/O2) gas mixture; finished switchgear, not the additive chemical | https://www.sec.gov/Archives/edgar/data/40545/000004054524000113/ge-20240331.htm |
| Siemens Energy | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown (-) | sf6-free | keep_flagged | Blue GIS (clean air, vacuum interrupter) HV switchgear; Siemens AG also dry-air MV | https://assets.new.siemens.com/siemens/assets/api/uuid:2e6249da-d4c7-4360-9678-54965f4690f4/switchinggearsfornetzero-f-gas-free.pdf |
| ABB | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | sf6-free | keep_flagged | SF6-free MV switchgear using dry air (UniSec Air, SafeRing Air) | https://www.abb.com/global/en/areas/electrification/medium-voltage/switchgear/sf6-free |
| Stalprodukt S.A. | WSE:STP (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core | not_checked | Transformer laminations and cut cores made from purchased electrical steel | https://www.parkiet.com/spolka/stalprodukt |
| ABB | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | oltc | keep_flagged | Vacuum interrupters; Mitsubishi lists interrupters for OLTC | https://www.mitsubishielectric.com/eig/energysystems/products/switchgear/vi/index.html |
| Mitsubishi Electric | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | oltc | keep_flagged | Vacuum interrupters; Mitsubishi lists interrupters for OLTC | https://www.mitsubishielectric.com/eig/energysystems/products/switchgear/vi/index.html |
| Shaanxi Baoguang | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-alumina-powder | not_checked | Prepare ceramic body powder in-house for their own envelopes (captive, per map) | https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239 |
| Iljin Electric | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | [note kept private] | https://news.mtn.co.kr/news-detail/2026070311081899237 |
| Jeryong Electric | KRX:033100 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | [note kept private] | https://news.mtn.co.kr/news-detail/2026070311081899237 |
| Kwangmyung Electric | KRX:017040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | dist-xfmr | keep_flagged | [note kept private] | https://news.mtn.co.kr/news-detail/2026070311081899237 |
| Linde plc | Nasdaq:LIN | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Industrial hydrogen and nitrogen gases and on-site supply |  |
| Air Liquide | Euronext Paris:AI (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Industrial hydrogen and nitrogen gases and on-site supply |  |
| Air Products and Chemicals | NYSE:APD | unknown (-) | hydrogen-atmosphere-and-refractories | keep_flagged | Industrial hydrogen and nitrogen gases and on-site supply |  |

## Makers by node

### L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) (`busway-ups-pdu`)

- Content per parent: Per MW of IT load; unknown.
- Constraint: Copper and aluminum busbar; lead times 24-96 weeks (APLD deck, ambiguous).
- Substitution: Cable vs busway; 800 VDC architectures and solid-state transformers (Eaton-Resilient, Exascale) could displace some LV transformer content (hypothesis).
- Qualified makers: Unknown; hyperscaler-approved vendor lists are typically a handful of global vendors (hypothesis).
- Concentration: Global top tier (Vertiv, Schneider, Eaton, ABB, Siemens, Legrand, Mitsubishi, Delta) with fragmented regional fabricators; no verified shares.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vertiv Holdings |  | NYSE:VRT | unknown | not_checked | Global leader in white-space power; combined order backlog $15.0B at Dec 2025 |  |
| Eaton Corp plc |  | NYSE:ETN | unknown | not_checked | [note kept private] |  |
| Schneider Electric (APC, Galaxy UPS, I-Line busway, Motivair) |  | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | [note kept private] |  |
| Legrand (Starline busway, Raritan PDUs, UPS) |  | Euronext Paris:LR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | [note kept private] |  |
| nVent Electric |  | NYSE:NVT | unknown | keep_flagged |  |  |
| Forgent Power Solutions |  | NYSE:FPS | unknown | not_checked |  |  |
| Accelevation Holdings |  | Nasdaq:ACCV | unknown | not_checked |  |  |
| IES Holdings (custom engineered solutions) |  | Nasdaq:IESC | unknown | keep_flagged |  |  |
| Flex Ltd (Anord Mardix) |  | Nasdaq:FLEX | unknown | not_checked |  |  |
| EnerSys |  | NYSE:ENS | unknown | not_checked |  |  |
| AirJoule Technologies (BitSink) |  | Nasdaq:AIRJ | unknown | not_checked |  |  |
| Riot Platforms (ESS Metron, captive) |  | Nasdaq:RIOT | unknown | keep_flagged |  |  |
| AMETEK (Electronic Instruments power: UPS systems) |  | NYSE:AME | unknown | not_checked |  |  |
| Hubbell, ABB, Siemens, Mitsubishi Electric (6503.T), Fuji Electric (6504.T), Delta Electronics (2308.TW), LS Electric (010120.KS), Mersen (MRN.PA), Kehua Data (002335.SZ), Shenzhen Kstar (002518.SZ), Toshiba, Socomec/Riello/Piller (private), HD Hyundai Electric |  | unknown | unknown | not_checked |  |  |
| Powell Industries |  | Nasdaq:POWL | unknown | drop |  |  |
| Pioneer Power Solutions |  | Nasdaq:PPSI | unknown | drop |  |  |

### L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) (`dist-xfmr`)

- Content per parent: Many units per campus; unknown count.
- Constraint: Deficit ~6-10% (hypothesis); GOES supply and DOE efficiency rule shift core material; labor.
- Substitution: Amorphous or dry-type cores; modular substations.
- Concentration: Fragmented across many makers; Forgent, Eaton, Hubbell, GE Vernova/Prolec, Hitachi Energy, Virginia Transformer, Hammond and Korean exporters are the main North American suppliers (not quantified).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Forgent Power Solutions, Inc. | US | NYSE:FPS | unknown | keep | Pure-play data center electrical distribution; July 2026 follow-on at $49.00/sha |  |
| Eaton Corporation plc (Cooper Power Systems) | Ireland/US | NYSE:ETN | unknown | not_checked | [note kept private] |  |
| Hubbell Inc (Systems Control) | US | NYSE:HUBB | unknown | not_checked |  |  |
| GE Vernova / Prolec GE | US/Mexico | NYSE:GEV | unknown | not_checked |  |  |
| Hitachi Energy | Switzerland/US/global | subsidiary | unknown | not_checked |  |  |
| Siemens Energy | Germany | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| Schneider Electric | France | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ABB | Switzerland | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | not_checked |  |  |
| Hammond Power Solutions | Canada | TSX:HPS.A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| American Superconductor (AMSC) | US/Brazil | Nasdaq:AMSC | unknown | keep |  |  |
| Sanmina Corporation | US | Nasdaq:SANM | unknown | keep_flagged |  |  |
| Hyosung Heavy Industries | South Korea | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| LS Electric | South Korea | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| HD Hyundai Electric | South Korea | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| WEG S.A. | Brazil | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Virginia Transformer Corp | US | private | unknown | not_checked |  |  |
| Candidates for later verification (not confirmed) |  | unknown | unknown | not_checked |  |  |
| Iljin Electric | South Korea | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Jeryong Electric | South Korea | KRX:033100 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kwangmyung Electric | South Korea | KRX:017040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Pioneer Power Solutions | US | Nasdaq:PPSI | unknown | drop |  |  |

### L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) (`lpt`)

- Content per parent: Roughly 1 or more HV transformers per campus substation (Galaxy Helios used 6 for 800 MW); hypothesis, scales with MW.
- Constraint: Lead times 128-160+ weeks, about 80% of US supply imported, few factories (hypothesis; WoodMac, Power Magazine). New plants arrive 2027-2029.
- Substitution: None at HV; buyers pre-purchase, refurbish or use smaller modular units.
- Qualified makers: Unknown; roughly six Western-qualified suppliers at 345-765 kV (hypothesis)
- Concentration: Highly concentrated in the West: five or six makers supply most 345-765 kV volume; about 80% of US supply imported (hypothesis; map record).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hitachi Energy |  | subsidiary | unknown | not_checked | Global leader |  |
| Siemens Energy |  | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | not_checked |  |  |
| GE Vernova (Prolec GE) |  | NYSE:GEV | unknown | not_checked |  |  |
| Hyosung Heavy Industries | South Korea | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| HD Hyundai Electric | South Korea | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| LS Electric | South Korea | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Iljin Electric | South Korea | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Toshiba (private) |  | private | unknown | not_checked |  |  |
| Meidensha | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Fuji Electric | Japan | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| TBEA Co. | China | SSE:600089 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Sieyuan Electric | China | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| China XD Electric | China | SSE:601179 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Baoding Tianwei Baobian Electric | China | SSE:600550 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| WEG | Brazil | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CG Power and Industrial Solutions | India | NSE:CGPOWER (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Hitachi Energy India | India | parent NSE:POWERINDIA | unknown | keep_flagged |  |  |
| Bharat Heavy Electricals | India | NSE:BHEL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Transformers and Rectifiers (India) | India | NSE:TARIL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Elsewedy Electric | Egypt | EGX:ELSE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Virginia Transformer |  | private | unknown | not_checked |  |  |
| SGB-SMIT, Efacec, Tamini (Terna), Pennsylvania Transformer, JSHP |  | private | unknown | not_checked |  |  |
| Hammond Power Solutions | Canada | TSX:HPS.A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms (`mv-switchgear`)

- Content per parent: One lineup per campus block; unknown.
- Constraint: Switchgear lead times long (Applied Digital deck; item mapping unreliable); Powell backlog $2.7B (hypothesis until 8-K opened).
- Substitution: Modular skids and e-houses speed field work but use the same breakers and gear.
- Qualified makers: Unknown
- Concentration: Eaton, Schneider, Siemens, ABB lead globally; in US data-center MV, Eaton, Powell, Forgent, Vertiv, Siemens and Schneider are main suppliers (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Powell Industries | US | Nasdaq:POWL | unknown | keep |  |  |
| Forgent Power Solutions | US | NYSE:FPS | unknown | keep |  |  |
| Eaton | Ireland/US | NYSE:ETN | unknown | not_checked |  |  |
| Vertiv | US | NYSE:VRT | unknown | keep |  |  |
| nVent Electric (Electrical Products Group) | US/UK | NYSE:NVT | unknown | keep |  |  |
| AZZ Inc | US | NYSE:AZZ | unknown | keep |  |  |
| Riot Platforms (ESS Metron) | US | Nasdaq:RIOT | unknown | keep_flagged |  |  |
| Regal Rexnord (Thomson Power Systems) | US | NYSE:RRX | unknown | not_checked |  |  |
| Schneider Electric | France | Euronext Paris:SU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Siemens AG | Germany | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| ABB | Switzerland | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | not_checked |  |  |
| Hitachi Energy (Hitachi Ltd) | Switzerland/Japan | parent TSE:6501 | unknown | not_checked |  |  |
| GE Vernova (incl. Prolec GE) | US | NYSE:GEV | unknown | not_checked |  |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Meidensha | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Fuji Electric | Japan | TSE:6504 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| LS Electric | South Korea | KRX:010120 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| HD Hyundai Electric | South Korea | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hyosung Heavy Industries | South Korea | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Sieyuan Electric | China | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Zhejiang Chint Electrics | China | SSE:601877 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Beijing Creative Distribution Automation (Kelin) | China | SZSE:002350 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CG Power and Industrial Solutions | India | NSE:CGPOWER (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Larsen & Toubro (Electrical and Automation) | India | NSE:LT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| COL Group (to be acquired by Eaton) | Italy | private | unknown | not_checked |  |  |
| Mission Critical Group; Toshiba; Ormazabal (Velatia); Lucy Electric; Alfanar; Terasaki; Tavrida |  | private | unknown | not_checked |  |  |

### L2 Laminated transformer cores (cut, stacked, step-lap) (`core`)

- Content per parent: Core steel is a large share of transformer weight and cost; exact share unknown.
- Constraint: Core supply follows GOES; Worthington Steel is ramping a Monterrey transformer core site through 2026 (Worthington investor deck, 8-K).
- Substitution: Amorphous cores; wound cores.
- Qualified makers: unknown
- Concentration: Not quantified. Independent processors (Worthington/Tempel, Mangal and others) coexist with captive shops at the large OEMs. Real concentration sits upstream in GOES.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Worthington Steel, Inc. (incl. Tempel) | US | NYSE:WS | unknown | not_checked | Largest independent processor found in SEC filings |  |
| Prolec GE (GE Vernova) |  | subsidiary | unknown | not_checked |  |  |
| HD Hyundai Electric | KR | KRX:267260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Hyosung Heavy Industries | KR | KRX:298040 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Ilijin Electric | KR | KRX:103590 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mangal Electrical Industries | IN | private | unknown | not_checked |  |  |
| Virginia Transformer | US | private | unknown | not_checked |  |  |
| PTTX | TR | unknown | unknown | not_checked |  |  |
| Zhongneng Xingong Power Technology (Wuhan) | CN | unknown | unknown | not_checked |  |  |
| Stalprodukt S.A. | Poland | WSE:STP (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | drop |  |  |
| Forgent Power Solutions | US | NYSE:FPS | unknown | drop |  |  |
| Jeryong Electric | KR | KRX:033100 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L2 Transformer monitoring, DGA sensors, protection relays (`gas-monitoring`)

- Content per parent: 1 set per large unit.
- Constraint: Moderate; sensors and electronics.
- Substitution: Offline sampling.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ESCO Technologies (Morgan Schaffer, Doble) |  | NYSE:ESE | unknown | keep |  |  |
| GE Vernova (Kelman DGA 900 range) |  | NYSE:GEV | unknown | keep_flagged |  |  |
| Vaisala | Finland | Nasdaq Helsinki:VAIAS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Megger Group | UK | private | unknown | not_checked |  |  |
| Qualitrol (Fortive; possibly now Ralliant) |  | subsidiary | unknown | not_checked |  |  |
| Hitachi Energy (Hitachi Ltd) |  | subsidiary | unknown | keep_flagged |  |  |
| Schweitzer Engineering Laboratories (SEL), Camlin, Beckwith, Basler, Siemens, ABB, Eaton, Littelfuse (relays) |  | unknown | unknown | not_checked |  |  |
| Sieyuan Electric | China | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials (`hv-bushings`)

- Content per parent: 3 to 6 or more bushings per transformer (three-phase HV plus LV and neutral); one set per unit.
- Constraint: Qualified makers are few and often owned by transformer OEMs; named by CWIEME (Mar 2026) as most often flagged schedule bottleneck after raw materials (hypothesis).
- Substitution: RIP and synthetic replace OIP but require different qualification; no substitute for the part.
- Qualified makers: Few; effectively Hitachi Energy and Trench at 420-800 kV, plus emerging Chinese and Indian makers (unverified)
- Concentration: High. Two global suppliers dominate EHV bushings; domestic entrants in India and China are still qualifying UHV classes.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hitachi Energy | Sweden/Switzerland (global) | parent TSE:6501 | unknown | keep | [note kept private] |  |
| Trench Group (incl. HSP US, Hochspannungsgeraete Porz) | Germany | private | unknown | not_checked | One of the two top global bushing suppliers; Charlotte plant opened July 2026 |  |
| Standex International (Grid Technologies) | USA | NYSE:SXI | unknown | keep_flagged |  |  |
| Huntsman Corp (epoxy for bushings) | USA | NYSE:HUN | unknown | keep |  |  |
| CG Power and Industrial Solutions | India | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Yash Highvoltage | India | unknown | unknown | not_checked |  |  |
| TARIL (Transformers and Rectifiers India) | India | unknown | unknown | not_checked |  |  |
| BHEL | India | state_owned | unknown | not_checked |  |  |
| Siemens Energy | Germany | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | drop |  |  |
| GE Vernova |  | NYSE:GEV | unknown | drop |  |  |

### L2 Transformer board, pressboard and insulation paper (cellulose) (`insulation-board`)

- Content per parent: Small by cost, critical by schedule.
- Constraint: A handful of qualified suppliers; high-density pressboard needs long qualification.
- Substitution: Aramid paper (Nomex) for dry-type.
- Qualified makers: Unknown; handful (about 5-10 qualified sources globally, hypothesis)
- Concentration: High among a few specialists (Weidmann, Hitachi Energy captive, Delfort, Cottrell, Chinese makers); hypothesis, no shares found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Weidmann Electrical Technology (Weidmann Holding AG) | Switzerland | private | unknown | not_checked | Largest independent merchant maker (hypothesis) |  |
| Hitachi Energy (in-house pressboard plants incl. Ludvika, Mysore; Ontario planned) | Japan/Switzerland | parent TSE:6501 | unknown | keep_flagged |  |  |
| Delfort Group (Pucaro legacy brand, unverified) | Austria | private | unknown | not_checked |  |  |
| Cottrell Paper Company | United States | private | unknown | not_checked |  |  |
| Ahlstrom (electrotechnical papers) | Finland | private | unknown | not_checked |  |  |
| Nippon Kodoshi Corporation | Japan | TSE:3891 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| DuPont (Nomex aramid paper; substitute, not cellulose) | United States | NYSE:DD | unknown | keep_flagged |  |  |
| Chinese pressboard makers (names unresolved) | China | unknown | unknown | not_checked |  |  |

### L2 On-load tap changers and de-energized tap changers for power transformers (`oltc`)

- Content per parent: One per regulating transformer (typically one per three-phase unit; 3 single-phase for some designs).
- Constraint: Described as an oligopoly mainly MR (Reinhausen) and Huaming (Qualitrol, CWIEME); MR claims delivery time cut to 10 weeks (vendor claim).
- Substitution: Off-circuit tap changers for non-regulating units; electronic tap changers still early.
- Qualified makers: Roughly 3 global-scale makers plus a handful of regional (Korea, India, China) makers; exact count not verified.
- Concentration: Highly concentrated: top 3 ~82.5% of revenue (Huaming prospectus per third-party snippet); MR ~50%, Huaming ~18% (broker snippet).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shandong/Jiangsu Huaming Power Equipment (华明装备) | China | SZSE:002270 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | [note kept private] |  |
| Maschinenfabrik Reinhausen GmbH (MR) | Germany | private | unknown | not_checked | Global leader |  |
| Hitachi Energy (ABB Power Grids heritage; owned by Hitachi) | Switzerland/Sweden | subsidiary | unknown | not_checked | [note kept private] |  |
| Elprom Heavy Industries | Unknown (listed by report snippets) | unknown | unknown | not_checked |  |  |
| Hyosung Heavy Industries (tap changers) | South Korea | listing not verified (research names KRX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Suzhou Silver Technology | China | unknown | unknown | not_checked |  |  |
| ABB | Switzerland | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |

### L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) (`tank-cooling`)

- Content per parent: Large by weight, moderate by cost; unknown.
- Constraint: Heavy fabrication capacity and welders; Broadwind sold or reclassified Abilene heavy fabrication.
- Substitution: Corrugated vs panel radiators.
- Qualified makers: unknown
- Concentration: Fragmented and mostly captive; OEMs make their own tanks and independents are small regional shops. No concentration data found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlanta Electricals Ltd | India | ATLANTA (listings unpaired: NSE / BSE) (unverified); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged | Mid-size Indian transformer maker; tank/radiator largely captive; listing and ti |  |
| Hi-Tech Radiators | India | unknown | unknown | not_checked | Independent radiator specialist; ownership and listing not found |  |
| Ares Group | Turkey | private | unknown | not_checked |  |  |
| Sieyuan Electric | China | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Captive OEM fabrication |  |
| Hitachi Energy / Siemens Energy / GE Vernova-Prolec / Hyosung Heavy / HD Hyundai Electric / LS Electric |  | subsidiary | unknown | keep_flagged |  |  |
| Broadwind, Inc. | US | Nasdaq:BWEN | unknown | drop | Plausible heavy-fab capacity, not a confirmed transformer-tank supplier |  |
| TechPrecision Corp (Ranor) | US | Nasdaq:TPCS | unknown | drop | Plausible adjacent heavy fabricator only |  |
| Mayville Engineering Company | US | NYSE:MEC | unknown | drop | Plausible adjacent only |  |

### L2 Vacuum interrupters and vacuum circuit breaker poles (`vac-interrupter`)

- Content per parent: Vacuum OLTC: typically 3 interrupters (one per phase) plus bypass in the diverter or selector assembly. Per-unit count not verified.
- Constraint: Copper-chromium contact material, ceramic envelopes and brazing yield; few specialist makers.
- Substitution: SF6 breakers (being phased out in the EU).
- Qualified makers: unknown (OLTC-grade interrupter qualified makers not established)
- Concentration: Top 5 vendors about 46% of global revenue in 2025 (hypothesis, one report). Big integrated groups (Eaton, ABB, Siemens, Meidensha, Mitsubishi) mostly make their own, and Baoguang leads in China. Reinhausen keeps OLTC interrupters in-house.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) | China | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | [note kept private] |  |
| Meidensha Corporation | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chengdu Xuguang Electronics (旭光电子) | China | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Eaton Corporation plc | US/Ireland | NYSE:ETN | unknown | keep_flagged |  |  |
| Siemens AG | Germany | XETRA:SIE (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| ABB Ltd | Switzerland | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | keep_flagged |  |  |
| Mitsubishi Electric Corporation | Japan | TSE:6503 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Maschinenfabrik Reinhausen (MR) | Germany | private | unknown | not_checked |  |  |
| Toshiba (private since 2023) | Japan | private | unknown | not_checked |  |  |
| Wuhan Feite | China | unknown | unknown | not_checked |  |  |
| Henan Pinggao Electric | China | SSE:600312 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) (`winding-wire`)

- Content per parent: Copper is the largest cost input after steel (hypothesis).
- Constraint: Copper prices; CTC is made by a small group of specialist drawers.
- Substitution: Aluminum windings in distribution units.
- Qualified makers: unknown
- Concentration: CTC is concentrated in a small group of specialists (Apar, Hongyuan, von Roll/Isovolta, Elektrisola and a few others); general magnet wire is far less concentrated.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Apar Industries | India | APARINDS (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged | Specialist CTC exporter, one of the largest outside China |  |
| Zhejiang Hongyuan (Hongyuan Co., 宏远股份) | China | Beijing Stock Exchange:920018 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Named a national single-champion in magnet wire for transformers; UHV supplier |  |
| Jinbei Electric (金杯电工) | China | Shenzhen:002533 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Described by brokers as the leader in transformer flat magnet wire in China |  |
| Furukawa Electric (owner of Essex Furukawa Magnet Wire) | Japan/US | TSE:5801 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Major global magnet wire group |  |
| Sumitomo Electric Industries | Japan | TSE:5802 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) | unknown | not_checked |  |  |
| Prysmian (Essex/Encore) | Italy | Borsa Italiana:PRY (not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) | unknown | not_checked |  |  |
| WEG S.A. | Brazil | B3:WEGE3 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Proterial (formerly Hitachi Metals) | Japan | private | unknown | not_checked |  |  |
| Southwire | US | private | unknown | not_checked |  |  |
| Elektrisola | Germany/Switzerland | private | unknown | not_checked |  |  |
| von Roll / Isovolta | Switzerland/Austria | private | unknown | not_checked |  |  |
| Ram Ratna Wires | India | RAMRAT (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |
| Precision Wires India | India | PRECWIRE (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |

### L3 Amorphous metal ribbon (iron-based, e.g. Metglas) (`amorphous`)

- Content per parent: Used in a portion of distribution units; unknown share.
- Constraint: Few ribbon casters; price significantly above GOES (Forgent 10-K).
- Substitution: GOES.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Proterial, Ltd. (Metglas Inc., Conway SC) | Japan | private | unknown | not_checked | Dominant ex-China producer |  |
| Qingdao Yunlu Advanced Materials Technology Co. | China | Shanghai STAR:688190 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Advanced Technology & Materials Co. (AT&M, Antai Technology) | China | Shenzhen:000969 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| LiquidMetal Technologies Inc. (Hangzhou JV) | US | OTC:LQMT | unknown | drop |  |  |

### L3 Porcelain and silicone-composite housings for bushings (`bushing-housings`)

- Constraint: Not checked. Mapped under existing node ceramic-porcelain.
- Substitution: Silicone-rubber composite housing replacing porcelain (High for new bushings up to UHV; already widely used in China and growing elsewhere.); Gas-insulated (SF6/clean-air) or cable-terminated connections avoiding air bushings (Limited to GIS-connected transformers.)
- Qualified makers: Unknown
- Concentration: Unknown; likely a handful of specialist western/Japanese makers plus a large Chinese base (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| NGK Insulators | Japan | TSE:5333 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hubbell Inc | US | NYSE:HUBB | unknown | keep_flagged |  |  |
| Jiangsu Shemar Electric | China | SSE:603530 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Dalian Insulator Group | China | SZSE:002606 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| China XD Electric | China | SSE:601179 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Pinggao Electric | China | SSE:600312 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Bharat Heavy Electricals | India | NSE:BHEL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hitachi Energy |  | subsidiary | unknown | keep_flagged |  |  |
| Siemens Energy | Germany | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| PPC Insulators | Austria/Germany | private | unknown | not_checked |  |  |
| Lapp Insulators | Germany/US | private | unknown | not_checked |  |  |
| Seves Group (Sediver) | Italy | private | unknown | not_checked |  |  |
| CoorsTek | US | private | unknown | not_checked |  |  |
| Preformed Line Products | US | Nasdaq:PLPC | unknown | drop |  |  |

### L3 UHV impulse/dielectric test and impregnation-curing equipment (`bushing-test-labs`)

- Constraint: Not researched; no sources found.
- Substitution: Rent or outsource test hall time at independent labs (KEMA/DEKRA, CESI, Chinese national labs) (Partial. Capacity is scarce for type tests and cannot replace routine production tests.); Dry (RIS/synthetic) bushing designs that avoid long oil impregnation and curing (Partial. They shorten processing but still need vacuum curing and full impulse and partial-discharge tests.)
- Concentration: Small niche with few named suppliers, hypothesis only.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hubbell Incorporated (Hipotronics / Haefely Hipotronics brand) |  | NYSE:HUBB | unknown | keep |  |  |
| Haefely Test AG |  | subsidiary | unknown | keep_flagged |  |  |
| Nissin Electric Co., Ltd. (UHV test products) |  | TSE:6641 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Huazheng Electric (Wuhan) |  | unknown | unknown | not_checked |  |  |

### L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings (`ceramic-porcelain`)

- Content per parent: Per bushing or bottle.
- Constraint: Specialist kilns, firing yield.
- Substitution: Composite (silicone) housings.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| NGK Insulators (NGK Corporation) | Japan | TSE:5333 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Global leader in porcelain insulators |  |
| Kyocera Corp | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | keep_flagged |  |  |
| Hubbell Inc | US | NYSE:HUBB | unknown | keep_flagged |  |  |
| Preformed Line Products | US | Nasdaq:PLPC | unknown | keep_flagged |  |  |
| Pfisterer Holding SE | Germany | listing not verified (research names XETRA); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Morgan Advanced Materials (Wesgo/Technical Ceramics) | UK | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Grasim Industries (Aditya Birla Insulators) | India | NSE:GRASIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Bharat Heavy Electricals (BHEL) | India | NSE:BHEL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| CoorsTek |  | private | unknown | not_checked |  |  |
| Seves Group (Sediver, Lapp-related) | Italy | private | unknown | not_checked |  |  |
| CeramTec | Germany | private | unknown | not_checked |  |  |
| Chinese porcelain makers (Pingxiang/Luxi Jiangxi, Dalian Insulator Group) | China | unknown | unknown | not_checked |  |  |
| Meidensha Corporation | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L3 Copper and aluminum conductor (bar, rod, busbar stock) (`copper-bar`)

- Content per parent: Large by weight in switchgear, busway, windings.
- Constraint: Copper tightness noted by WoodMac and CoBank (hypothesis).
- Substitution: Aluminum.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Freeport-McMoRan |  | NYSE:FCX | unknown | keep_flagged |  |  |
| Southern Copper |  | NYSE:SCCO | unknown | keep_flagged |  |  |
| Xinxu Copper Industry Technology (Anhui Xinxu) | China | not an investable equity (equity not listed (no ticker in SEC company_tickers_exchange.json; latest listing filing RW 0001213900-26-052849, 2026-05-06)) | unknown | keep |  |  |
| Steel Dynamics |  | Nasdaq:STLD | unknown | keep_flagged |  |  |
| Prysmian (incl. Encore Wire) |  | Borsa Italiana:PRY (not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) | unknown | keep_flagged |  |  |
| Mueller Industries |  | NYSE:MLI | unknown | keep_flagged |  |  |
| KGHM Polska Miedz |  | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Aurubis | Germany | Xetra:NDA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Wieland-Werke | Germany | private | unknown | not_checked |  |  |
| Southwire | US | private | unknown | not_checked |  |  |
| Norsk Hydro |  | Oslo:NHY (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L3 Copper-chromium contact material and ceramic envelopes for interrupters (`cu-cr-contact`)

- Constraint: Not researched
- Substitution: Copper-tungsten or other contact alloys (e.g. CuCr with additives such as Te, Bi for low chopping) (Niche; CuCr dominates MV vacuum switching); SF6 or air or solid-dielectric switching instead of vacuum (Possible in MV switchgear but regulation (EU F-gas phase-out) is pushing toward vacuum, not away); Glass or other envelope materials instead of alumina (Used by some older designs; ceramic is standard)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Plansee Group (Plansee Shanghai) | Austria | private | unknown | not_checked |  |  |
| Luvata (copper components for vacuum interrupters) | Finland/UK | parent TSE:5711 | unknown | keep_flagged |  |  |
| Shaanxi Baoguang Vacuum Electric Device (Baoguang) | China | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shaanxi Sirui Advanced Materials | China | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chengdu Xuguang Electronics | China | listing not verified (research names SSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Meidensha | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kyocera | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | keep_flagged |  |  |
| CeramTec | Germany | private | unknown | not_checked |  |  |
| Doduco (Germany) | Germany | unknown | unknown | not_checked |  |  |

### L3 CuCr (copper-chromium) contact material and contact discs (`cucr-contact`)

- Constraint: A few specialist makers; some interrupter makers produce it in-house (Baoguang says it controls the full chain). No lead-time or shortage data found.
- Substitution: CuW (copper-tungsten) contacts for HV and OLTC duty (Used in higher-voltage and some tap-changer contacts; Sirui makes both CuCr and CuW. Partial substitute, not for general MV VCB.); Other Cu-based (CuCrZr, CuCr with Te/Bi additives) (Niche or older; CuCr remains standard); SF6 or air interrupters (avoid vacuum) (Contradicts SF6-free trend; not a real substitute)
- Qualified makers: unknown
- Concentration: Highly concentrated in China by claim (Sirui about 50% global, unverified); other volume is in-house at integrated interrupter makers (ABB, Baoguang, Meidensha) and specialists (Plansee, Doduco). Not confirmed by primary sources.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Sirui Advanced Materials (斯瑞新材) | China | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | [note kept private] |  |
| Zhejiang Baoguang (宝光股份, Baoguang Co.) | China | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Integrated interrupter maker; self-supplies contacts |  |
| Plansee Group (Plansee SE) | Austria | private | unknown | not_checked |  |  |
| Doduco (Germany) | Germany | private | unknown | not_checked |  |  |
| Modison Metals Limited | India | listing not verified (research names BSE / NSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |
| Meidensha (Japan) | Japan | TSE:6508 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Xuguang Electronics (旭光电子) | China | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Interrupter maker, CuCr buyer or self-producer |  |
| Jiangyin Electrical Alloy (江阴电工合金) |  | listing not verified (research names Shenzhen); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | drop |  |  |
| ABB (in-house) | Switzerland | listing not verified (research names SIX: ABBN); SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company) | unknown | drop |  |  |

### L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades (`goes`)

- Content per parent: Not found. Core steel mass depends on transformer rating; no verified tonnes-per-MVA figure.
- Constraint: Very few producers worldwide; Cleveland-Cliffs the sole US maker; prices up almost 100% since 2020 (WoodMac snippet); makers curtailing; imports under Section 232 derivative tariffs.
- Substitution: Amorphous metal (higher cost; DOE rule may force it into some products per Forgent 10-K); NOES not equivalent.
- Qualified makers: Unknown; no primary source found for the number of qualified suppliers per OEM
- Concentration: Outside China only a handful of GOES producers appear to exist: Cleveland-Cliffs (sole US maker), Nippon Steel, JFE, POSCO, thyssenkrupp and JSW, plus Russia's NLMK and Chinese mills. China holds the largest capacity share (about 4.1-4.5 Mt, with more than 2 Mt more planned) and is in oversupply at the low end. Concentration figures by maker are not verified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | keep | Sole US GOES source; vertically integrated into transformers via the Weirton pla |  |
| Nippon Steel Corporation | Japan | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Technology leader in premium low-loss GOES (secondary reports) |  |
| JFE Steel (JFE Holdings) | Japan | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Large Hi-B maker, expanding in India |  |
| JSW Steel (JSW Electrical Steel JV with JFE) | India | JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged | Largest Indian GOES maker; third-party description says JFE and JSW expand to 35 |  |
| POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) | South Korea | NYSE:PKX / KRX:005490 | unknown | keep | Major Hi-B maker |  |
| Baoshan Iron & Steel (Baosteel, China Baowu) | China | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Largest Chinese maker |  |
| Shougang Co., Ltd (Shougang Zhixin / Qian'an) | China | SZSE:000959 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Chinese Hi-B maker; GOES share of revenue unknown |  |
| Hunan Valin Steel (Hunan Hualing) | China | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | New entrant (retail post, low reliability) |  |
| thyssenkrupp Electrical Steel (Gelsenkirchen, Isbergues) | Germany/France | parent XETRA:TKA | unknown | keep_flagged | European leader, curtailing output because of Asian imports |  |
| Stalprodukt S.A. | Poland | WSE:STP (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | unverified |  |
| NLMK / VIZ-Stal; Aperam South America (Timoteo); Acciai Speciali Terni; Tata Steel; Jiugang; Baotou Weifeng; Puyang |  | unknown | unknown | not_checked | Not researched |  |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) | US | Nasdaq:PKOH | unknown | drop | Possible expansion-equipment supplier (hypothesis); already in engine known list |  |
| Ansteel (Angang Steel) and Taiyuan Iron & Steel (TISCO) | China | 000898 / 000825 (listings unpaired: SZSE / SSE / HKEX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | drop | Secondary Chinese makers |  |
| Worthington Steel, Inc. | US | NYSE:WS | unknown | drop | Core lamination processor; downstream of GOES |  |
| Forgent Power Solutions, Inc. | US | NYSE:FPS | unknown | drop | Demand-side buyer |  |

### L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters (`insulating-fluid`)

- Content per parent: Thousands of litres per large unit.
- Constraint: Naphthenic base oil is concentrated; esters rely on vegetable oil feed.
- Substitution: Mineral oil vs ester; dry-type avoids fluid.
- Qualified makers: unknown
- Concentration: Naphthenic supply is concentrated in a few refiners (Ergon, Calumet, Cross Oil/Martin, Nynas); esters mainly Cargill and MIDEL (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Calumet, Inc. | US | Nasdaq:CLMT | unknown | keep |  |  |
| Martin Midstream Partners | US | Nasdaq:MMLP | unknown | keep_flagged |  |  |
| Nynas AB | Sweden | private | unknown | not_checked |  |  |
| Ergon Refining / Ergon, Inc. | US | private | unknown | not_checked |  |  |
| Cargill (FR3 natural ester) | US | private | unknown | not_checked |  |  |
| Petro-Canada Lubricants (HF Sinclair) |  | subsidiary | unknown | keep_flagged |  |  |
| Shell, Idemitsu, ENEOS, Sinopec, PetroChina Kunlun, Apar Industries, Gandhar Oil, Savita Oil |  | public | unknown | keep_flagged |  |  |
| M&I Materials (MIDEL) | UK | subsidiary | unknown | drop |  |  |

### L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (`metallized-alumina-envelope`)

- Constraint: Few specialist ceramics makers; not verified. Xuguang appears to make ceramic parts in-house.
- Substitution: Glass envelopes (Used historically and in niche products; low for modern high-current or high-voltage interrupters.); Higher-purity or other ceramics (e.g. 99% alumina) and in-house production by interrupter makers (In-house production is already the model for Baoguang and apparently Xuguang; this removes merchant supply rather than substituting the material.); Non-vacuum technology (SF6, dry air) for switchgear (Reduces envelope need only where vacuum is avoided; the SF6-free trend favors vacuum.)
- Qualified makers: Unknown; CUMI claims world no. 2 merchant position.
- Concentration: Merchant supply appears concentrated in a few specialists (Kyocera, CUMI, Baoguang, CeramTec, Innovacera); the largest interrupter makers integrate in-house. Not quantified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) | China | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | [note kept private] |  |
| Carborundum Universal Ltd (CUMI) - Murugappa Group | India | NSE:CARBORUNIV (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kyocera Corp | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | keep_flagged |  |  |
| CeramTec GmbH | Germany | private | unknown | not_checked |  |  |
| Xiamen Innovacera Advanced Materials | China | private | unknown | not_checked |  |  |
| CoorsTek | US | private | unknown | not_checked |  |  |
| Chengdu Xuguang Electronics (旭光电子) | China | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Maruwa Co (5344) | Japan | TSE:5344 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company)) | unknown | drop |  |  |

### L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) (`oltc-precision-machining`)

- Constraint: Not researched
- Substitution: Vacuum-interrupter OLTCs (copper-chromium contacts in vacuum bottles) reduce reliance on arcing contacts in oil (Already commercial from Reinhausen (VACUTAP) and Chinese makers; shifts but does not remove the need for precision parts and laminate insulation); Alternative insulating materials (moulded or composite tubes, pressboard) (Possible for lower-rated designs; high-voltage selectors stay with epoxy glass laminate)
- Qualified makers: Unknown
- Concentration: Largely captive to the OLTC oligopoly (MR, Hitachi Energy, Huaming, Hyosung HICO); merchant supplier base unverified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Maschinenfabrik Reinhausen (MR) | Germany | private | unknown | not_checked |  |  |
| Hitachi Energy | Switzerland/Japan | parent TSE:6501 | unknown | keep_flagged |  |  |
| Shanghai Huaming Power Equipment (Huaming) | China | SZSE:002270 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hyosung HICO | South Korea | parent KRX:298040 | unknown | keep_flagged |  |  |
| Weidmann Electrical Technology | Switzerland | private | unknown | not_checked |  |  |
| Doduco (Doduco Solutions) | Germany | private | unknown | not_checked |  |  |
| Wukai Electric / ZMD (Chinese OLTC makers) | China | unknown | unknown | not_checked |  |  |

### L3 Endurance, dielectric and mechanical test rigs for OLTCs (`oltc-test-equipment`)

- Constraint: Not researched; qualification needs millions-of-operation testing
- Substitution: Use accredited third-party labs (KEMA/DNV, CESI, IPH, XHVRI) instead of owning rigs (High; common practice, but lab slots and time are the cost); In-house built rigs by the OLTC maker (High; the dominant approach)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Doble Engineering (ESCO Technologies) | US | parent NYSE:ESE | unknown | keep_flagged |  |  |
| Megger Group | UK | private | unknown | not_checked |  |  |
| Omicron electronics | Austria | private | unknown | not_checked |  |  |
| Baoding Huazheng Electric (and other Chinese OLTC tester vendors) | China | private | unknown | not_checked |  |  |
| Maschinenfabrik Reinhausen (in-house rigs) | Germany | private | unknown | not_checked |  |  |
| Hubbell Inc (Haefely Test AG) | US | NYSE:HUBB | unknown | drop |  |  |

### L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (`ri-paper-resin-cores`)

- Constraint: No shortage evidence found for bushing-specific grades. Huntsman 10-K names bushing insulating materials as a product line.
- Substitution: RIS (resin-impregnated synthetic, polyester) in place of crepe paper (Already commercial (Moser Glaser, Hitachi Energy). It removes the hygroscopic paper but still needs epoxy and specialist synthetic substrate.); OIP (kraft paper plus mineral oil) instead of RIP/RIS (Established and used for the large installed base. It brings oil and fire risk, which dry types avoid, so utilities are moving to dry types.)
- Qualified makers: unknown
- Concentration: Unknown for the materials. Bushing makers appear largely vertically integrated, and Yash imports its cores. The OIP/RIP bushing market is concentrated in a few makers.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Huntsman Corporation (Advanced Materials, Araldite) | US | NYSE:HUN | unknown | keep | Resin supplier. I could not confirm that it supplies RIP/RIS impregnation resin  |  |
| Yash Highvoltage Ltd | India | BSE:544310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Bushing maker moving into cores. This is an indirect play on the core material. |  |
| CG Power and Industrial Solutions | India | CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Sieyuan Electric | China | SZSE:002028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hubbell Inc | US | NYSE:HUBB | unknown | keep_flagged |  |  |
| Hitachi Energy (ABB heritage) |  | parent TSE:6501 | unknown | keep |  |  |
| Pfiffner Group (Moser Glaser) |  | private | unknown | not_checked |  |  |
| GE Vernova |  | NYSE:GEV | unknown | keep_flagged |  |  |

### L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) (`sf6-free`)

- Content per parent: Tens of kg per GIS bay.
- Constraint: 3M exit from Novec fluids shifted supply to alternatives; EU F-gas rules drive timing (hypothesis).
- Substitution: Vacuum plus dry air.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Vernova |  | NYSE:GEV | unknown | keep_flagged |  |  |
| Hitachi Energy (AirPlus) |  | subsidiary | unknown | keep_flagged |  |  |
| Siemens Energy |  | XETRA:ENR (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) | unknown | keep_flagged |  |  |
| ABB |  | SIX:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | keep_flagged |  |  |
| 3M (Novec 4710/5110 originator, exiting PFAS) |  | NYSE:MMM | unknown | drop |  |  |
| Solvay/Syensqo |  | Euronext Brussels:SYENS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Chemours |  | NYSE:CC | unknown | drop |  |  |

### L3 Stainless steel welded or hydroformed metal bellows (`vi-bellows`)

- Constraint: Not researched.
- Substitution: Edge-welded vs hydroformed vs electrodeposited bellows (design choice within the part) (Possible, but each change requires re-qualification of cycle life and leak tightness.); Sliding seal or magnetically coupled contact drive (Not feasible for vacuum interrupters; a sliding seal cannot hold the vacuum for decades.); SF6 or solid-dielectric breakers that need no bellows (Possible for some switchgear but a different product and trending away from SF6; not a drop-in.)
- Qualified makers: unknown
- Concentration: unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Enpro Inc. (Technetics Group) |  | NYSE:NPO | unknown | keep_flagged | Large specialist bellows maker; interrupter supply unconfirmed |  |
| Senior plc (Senior Flexonics) |  | LSE:SNR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Named on map; unverified |  |
| Witzenmann GmbH |  | private | unknown | not_checked | Named on map; unverified |  |
| MW Components (Servometer, Ameriflex, BellowsTech) |  | private | unknown | not_checked | Specialist vacuum bellows maker |  |
| Metal-Flex Welded Bellows Inc |  | private | unknown | not_checked |  |  |
| MS Bellows |  | private | unknown | not_checked |  |  |
| Sigmanetics |  | private | unknown | not_checked |  |  |
| Nippon Pillar Packing |  | TSE:6490 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CECO Environmental Corp (Flexible Solutions / FSP) |  | TXSE:CECO | unknown | drop | Large industrial expansion-joint type; unlikely to supply interrupters |  |
| Eagle Industry (EKK), NOK group |  | subsidiary | unknown | drop |  |  |

### L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems (`vi-brazing-furnace`)

- Constraint: Specialist furnace makers with long lead times are plausible. No data.
- Substitution: Contract vacuum brazing services, for example PVA TePla's service sites with 14 furnaces (Partial. Contract brazing can bridge a gap in volume, but it is not a substitute at high-volume production scale (hypothesis).); Continuous-belt or atmosphere furnaces (Low. Interrupters need a high vacuum inside the bottle.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. |  | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| PVA TePla AG |  | Frankfurt:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies GmbH |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| TAV Vacuum Furnaces |  | private | unknown | not_checked |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries |  | private | unknown | drop |  |  |

### L4 Bushing-grade epoxy resin, hardener and filler casting systems (`bushing-epoxy-system`)

- Constraint: Huntsman 10-K names bushing insulating materials as a product line, and epoxy is broadly available. No shortage evidence found.
- Substitution: Oil-impregnated paper (OIP) bushings, no epoxy (Established but oil and fire risk and the market shift to dry types limit it); Switching epoxy supplier or grade (Huntsman, Elantas, others) (Feasible but needs requalification)
- Qualified makers: unknown
- Concentration: Unknown; Huntsman is the only maker confirmed in filings as supplying bushing insulating materials.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Huntsman Corporation (Advanced Materials, Araldite) |  | NYSE:HUN | unknown | keep |  |  |
| Olin Corporation (Epoxy) |  | NYSE:OLN | unknown | keep_flagged |  |  |
| Westlake Corporation (incl. Hexion epoxy) |  | NYSE:WLK | unknown | keep_flagged |  |  |
| Nan Ya Plastics |  | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material |  | subsidiary | unknown | keep_flagged |  |  |
| Elantas (Altana AG) |  | subsidiary | unknown | drop |  |  |

### L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding (`ceramic-forming-sintering-equipment`)

- Constraint: Not researched.
- Substitution: Buy tubes from merchant makers instead of expanding in-house equipment (Possible but merchant supply is itself thin (Kyocera, CeramTec).); Hot-press or spark plasma sintering instead of pressureless kilns (Technically workable, but low throughput and high cost for long tubes.); Extrusion plus pressureless sintering instead of isostatic pressing (Common for tubes; reduces need for CIP but needs extruders.)
- Qualified makers: Unknown
- Concentration: Fragmented; no concentration evidence found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kobe Steel (Kobelco isostatic presses) | Japan | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Quintus Technologies | Sweden | private | unknown | not_checked |  |  |
| American Isostatic Presses | US | private | unknown | not_checked |  |  |
| Schunk Technical Ceramics | Germany | private | unknown | not_checked |  |  |
| Shimadzu | Japan | TSE:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown | keep_flagged |  |  |
| Shanghai Chenhua Science Technology | China | private | unknown | not_checked |  |  |
| Fuji Dempa Kogyo | Japan | unknown | unknown | not_checked |  |  |
| Nabertherm | Germany | private | unknown | not_checked |  |  |
| SCI Engineered Materials | US | OTC:SCIA | unknown | drop |  |  |

### L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) (`coil-winding-vpd`)

- Content per parent: Capacity per factory.
- Constraint: Test-lab and VPD capacity gate new plants; long to build (hypothesis).
- Substitution: None.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hitachi Energy |  | subsidiary | unknown | keep_flagged |  |  |
| Maschinenfabrik Reinhausen (MR) |  | private | unknown | not_checked |  |  |
| CESI (KEMA Labs) |  | private | unknown | not_checked |  |  |
| CERDA (EDF-related lab, France) |  | unknown | unknown | not_checked |  |  |
| ACTOM Power Transformers |  | private | unknown | not_checked |  |  |
| Virginia Transformer |  | private | unknown | not_checked |  |  |
| Siemens (High-Power Testing Laboratory, Berlin) |  | subsidiary | unknown | drop |  |  |

### L4 Core cutting and stacking lines and slitting/annealing lines (`core-lines`)

- Content per parent: Capital equipment; one line serves many transformers.
- Constraint: Few machine builders; new factories and Worthington's Monterrey ramp depend on them (hypothesis).
- Substitution: Manual stacking, with lower quality and throughput.
- Qualified makers: Unknown; roughly 5 to 8 credible builders (hypothesis)
- Concentration: Few specialist private builders, mostly European; hypothesis

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Heinrich Georg Maschinenbau (GEORG) | Germany | private | unknown | not_checked |  |  |
| Tuboly-Astronic AG | Switzerland | private | unknown | not_checked |  |  |
| Soenen | Belgium | private | unknown | not_checked |  |  |
| L.A.E. | Italy | private | unknown | not_checked |  |  |
| Kuroda Precision Industries | Japan | unknown | unknown | not_checked |  |  |
| Worthington Steel (Tempel) | US | NYSE:WS | unknown | drop |  |  |
| Friedman Industries | US | Nasdaq:FRD | unknown | drop |  |  |

### L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr (`cr-powder`)

- Constraint: Chromium metal supply concentrated in China/Russia (hypothesis, not researched here); specs for gas content are tight. Not verified.
- Substitution: Vacuum-arc or induction melted CuCr, which still needs clean Cr feedstock (Partial. It changes the process but not the need for low-gas chromium.); Swap to CuW or other contact alloys (Niche (HV and OLTC); not a general replacement for CuCr in MV vacuum breakers.); In-house de-oxidation of ordinary chromium metal (hydrogen or vacuum treatment) (Feasible for integrated makers such as Sirui; this is how most supply is obtained.)
- Qualified makers: unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shaanxi Sirui Advanced Materials (斯瑞新材) | China | SSE STAR:688102 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Plansee Group (Plansee SE) | Austria | private | unknown | not_checked |  |  |
| Delachaux (Cometal) | France | private | unknown | not_checked |  |  |
| AMG Critical Materials (AMG Chrome / Delachaux are named on sister chains) | Netherlands/UK | Euronext Amsterdam:AMG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces (`cucr-sintering-furnaces`)

- Constraint: No lead-time data found. Specialist vacuum furnace builders; not researched.
- Substitution: Buy finished CuCr contacts or discs from specialists (Plansee, Doduco, Chinese makers) instead of building furnaces (High; already common); Alternate consolidation routes: hot pressing, spark plasma sintering, or cold spray / powder forging (Possible but not mainstream for CuCr contacts)
- Qualified makers: Unknown
- Concentration: Not assessed. Furnace market appears fragmented across Western, Japanese and Chinese builders (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG |  | Xetra:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ULVAC, Inc. |  | Tokyo Stock Exchange:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shimadzu Corporation |  | Tokyo Stock Exchange:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies GmbH |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Centorr Vacuum Industries |  | private | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. (incl. Retech) |  | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chugai Ro Co., Ltd. |  | Tokyo Stock Exchange:1964 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| JTEKT Thermo Systems (JTEKT Corp) |  | parent TSE:6473 | unknown | keep_flagged |  |  |
| Consarc (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| Ipsen International |  | private | unknown | not_checked |  |  |
| Nabertherm / Carbolite Gero |  | private | unknown | not_checked |  |  |
| Chinese vacuum furnace builders (e.g. Shanghai Chenhua Science Technology) |  | private | unknown | not_checked |  |  |

### L4 High-temperature box annealing, decarburization and coating line furnaces for GOES (`goes-annealing-furnaces`)

- Constraint: No source read states lead times or maker counts. Inferred from the process being specialised.
- Substitution: Amorphous metal cores (avoid GOES and its furnaces) (Partial; Forgent 10-K says new efficiency standards require amorphous in part of its transformer range, price significantly above GOES. Single-source ribbon supply.); Buying GOES from existing producers instead of building lines (Short-term, but GOES itself is the bottleneck.)
- Qualified makers: About 4-6 vendors with recent GOES line orders found (Fives, Tenova, John Cockerill, Primetals; Andritz mainly NGO); hypothesis.
- Concentration: Few vendors, mostly private or diversified; the real constraint is GOES process know-how at the producers, not furnaces.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fives Group (Fives Stein / Fives Pillard) | France | private | unknown | not_checked | Most active GOES line vendor in 2026 results |  |
| Tenova (Techint Group) | Italy | private | unknown | not_checked |  |  |
| John Cockerill (India Limited) | Belgium | private | unknown | not_checked |  |  |
| Primetals Technologies | UK/Japan/Austria | parent TSE:7011 | unknown | not_checked |  |  |
| Andritz (Andritz Metals) | Austria | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Danieli | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| SMS group | Germany | private | unknown | not_checked |  |  |
| Chugai Ro | Japan | TSE:1964 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) | USA | Nasdaq:PKOH | unknown | not_checked |  |  |

### L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel (`goes-cold-rolling-mills`)

- Constraint: Hint only.
- Substitution: Tandem (multi-stand) cold mills, 6-high, as used for non-oriented silicon steel by Danieli (Jinxi), Andritz (Calvert) and Primetals (Hebei) (Partly feasible. Used for NGO and some high-grade lines; GOES, which is harder and more brittle, mostly uses 20-high or reversing mills. Not a drop-in substitute.); Amorphous or nanocrystalline metal cores for distribution transformers (Possible for small distribution transformers, not for large power transformers. It does not need these mills but needs ribbon casting instead.); Buying second-hand mills or refurbishing existing ones (Possible and common for modernisation (automation upgrades), but limited supply.)
- Qualified makers: Unknown. At least Primetals, SMS, Fives, Andritz and Danieli have supplied silicon steel mills (hypothesis from press items).
- Concentration: A few Western and Japanese integrators (Primetals, SMS, Fives, Danieli, Andritz) plus a Chinese domestic tier. Share data not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Primetals Technologies | UK / Japan / Austria | parent TSE:7011 | unknown | keep_flagged |  |  |
| SMS group GmbH | Germany | private | unknown | not_checked |  |  |
| Fives Group (DMS 20Hi EcoMill) | France | private | unknown | not_checked |  |  |
| Danieli & C. | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Andritz AG | Austria | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Sendzimir (Sendzimir Inc., licensor of the 20-high design) | US | unknown | unknown | not_checked |  |  |
| Chinese mill makers (CERI, Taiyuan Heavy Industry SSE:600169, China First Heavy / Erzhong, others) | China | unknown | unknown | not_checked |  |  |
| Kobe Steel / IHI / Nippon Steel Engineering | Japan | TSE:5406 / TSE:7013 / TSE:5401 | unknown | drop |  |  |

### L4 Laser/mechanical domain-refinement equipment (`goes-domain-refinement-lasers`)

- Constraint: No source found.
- Substitution: Mechanical grooving or roll-based domain refinement (Exists and is used; gives heat-resistant refinement but at a different cost and loss profile. Hypothesis from patent search snippets.); Electron-beam irradiation (Named as an alternative in the patent snippet; not widely used. Hypothesis.); Skip refinement and use thicker or lower-grade GOES, or amorphous cores (Possible with higher losses or cost; see parent node.)
- Qualified makers: unknown
- Concentration: Likely captive. Steelmakers appear to build these systems themselves, though I could not confirm it.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Han's Laser Technology |  | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Steel |  | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Baoshan Iron & Steel (Baosteel) |  | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands (`goes-inhibitor-slabs`)

- Constraint: Not a standalone merchant market that I found.
- Substitution: Low-temperature slab heating routes (inhibitor formed by nitriding later) used by some makers instead of high-temperature AlN/MnS dissolution (Established alternative process within GOES, not a different product; hypothesis from general metallurgy knowledge); Buying hot band from a third party instead of making it in-house (Rare; no merchant market found)
- Qualified makers: Unknown
- Concentration: Captive step at roughly 10-15 integrated GOES makers; Japan, Korea, China and Cleveland-Cliffs dominate (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Cleveland-Cliffs Inc. | US | NYSE:CLF | unknown | keep |  |  |
| Nippon Steel Corporation | Japan | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| JFE Holdings (JFE Steel) | Japan | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| POSCO Holdings | South Korea | KRX:005490 / NYSE:PKX | unknown | keep_flagged |  |  |
| Baoshan Iron & Steel (Baosteel, China Baowu) | China | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shougang Co., Ltd (Qian'an) | China | SZSE:000959 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hunan Valin Steel (Hualing) | China | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| thyssenkrupp Electrical Steel | Germany/France | parent XETRA:TKA | unknown | keep_flagged |  |  |
| JSW JFE Electrical Steel (India JV) | India | parent NSE:JSWSTEEL | unknown | keep_flagged |  |  |
| NLMK (VIZ-Stal, Lipetsk) | Russia | MOEX:NLMK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Aperam (Timoteo, Brazil) | Brazil | Euronext Amsterdam:APAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Baotou Steel Weifeng; Acciai Speciali Terni; Wuhan iron and steel (WISCO) | China/Italy | unknown | unknown | not_checked |  |  |
| Jiuquan Iron & Steel (Jiugang) | China | SSE:600307 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Tata Steel / Cogent Power | India/UK | NSE:TATASTEEL | unknown | drop |  |  |

### L4 Laser domain-refinement (scribing) systems for Hi-B GOES (`goes-laser-scribing`)

- Constraint: Not researched; search budget used.
- Substitution: Mechanical scribing or grooving, and chemical or electrolytic etched grooves (heat-proof domain refinement, which survives stress-relief annealing) (Used for wound cores that need annealing, where laser scribing does not survive. Not a general substitute for stacked cores.); Amorphous metal ribbon cores, or thinner-gauge high-permeability GOES, which cut loss without scribing (A Forgent Power Solutions FY2026 10-K says new efficiency standards will require amorphous steel in part of its transformer products. It also says amorphous steel costs significantly more than GOES. So it is a partial, costly substitute.)
- Qualified makers: unknown. No qualified equipment vendor was identified.
- Concentration: Unknown. The route seems to be mostly captive in-house lines at steelmakers plus a few niche line builders, but that is a hypothesis with no source behind it.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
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

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tateho Chemical Industries Co., Ltd. | Japan | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged | One of the Japanese specialty MgO makers. Share unknown. |  |
| Konoshima Chemical Co., Ltd. | Japan | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Shanxi Yinsheng Technology | China | private | unknown | not_checked |  |  |
| Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) | US | NYSE:MLM | unknown | not_checked |  |  |
| Ube Material Industries, Ltd. | Japan | subsidiary | unknown | drop |  |  |

### L4 High-purity alumina powder (95% Al2O3 body grade) (`high-purity-alumina-powder`)

- Constraint: One weak-source claim that high-purity alumina adds about 35% to material cost; no shortage evidence.
- Substitution: Alumina powder from another producer or a different calcined/reactive alumina grade (High after requalification; many sources.); Glass or glass-ceramic envelope instead of alumina (Used in some older/low-voltage vacuum devices; not for high-rating interrupters.)
- Qualified makers: unknown
- Concentration: Fragmented; many alumina powder suppliers, so low concentration (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Sumitomo Chemical | Japan | TSE:4005 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Light Metal Holdings | Japan | TSE:5703 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Taimei Chemicals | Japan | private | unknown | not_checked |  |  |
| Sasol Limited (Advanced Materials, Germany) | South Africa | NYSE:SSL; also listed on JSE (symbol there not recorded) | unknown | not_checked |  |  |
| Baikowski (Polaris Capital) | France | private | unknown | not_checked |  |  |
| Almatis | Germany/US | private | unknown | not_checked |  |  |
| Sumitomo/other: Tokuyama, Tosoh, Resonac, Hindalco, Nabaltec, Alteo, Sinocera, Chalco (not verified) |  | unknown | unknown | not_checked |  |  |
| Shaanxi Baoguang | China | SSE:600379 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Chengdu Xuguang | China | unknown | unknown | not_checked |  |  |

### L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals (`mo-mn-metallization-paste`)

- Constraint: Not researched; Mo is a commodity metal but fine powder grades may be narrower.
- Substitution: Active metal brazing (Ag-Cu-Ti) directly onto ceramic, no metallization layer (Technically proven and used in some ceramic-metal joints, but costlier and less used for high-volume vacuum interrupter envelopes; partial substitute.); Thin-film or thick-film Mo-Mn variants (Mo/Mn/W, Mo/MoSi2, other glass-frit pastes, e.g. patent EP0265231 Mo powder 50-85% plus glass phase) (Same powder input; changes recipe, not the need for fine Mo.)
- Qualified makers: Unknown
- Concentration: Powder: a handful of groups (Plansee/GTP, A.L.M.T., Chinese). Paste: mostly captive at ceramic makers, plus a few thick-film paste vendors. Not verified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Plansee Group (Global Tungsten & Powders, US) |  | private | unknown | not_checked |  |  |
| Elmet Group Co. |  | Nasdaq:ELMT | unknown | keep_flagged |  |  |
| A.L.M.T. Corp. |  | parent TSE:5802 | unknown | keep_flagged |  |  |
| Jinduicheng Molybdenum Group |  | SSE:601958 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Xiamen Tungsten |  | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Noritake Co |  | TSE:5331 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kyocera Corp |  | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | keep_flagged |  |  |
| Maruwa Co |  | TSE:5344 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company)) | unknown | keep_flagged |  |  |
| Chengdu Xuguang Electronics |  | SSE:600353 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Morgan Advanced Materials |  | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep |  |  |
| Xiamen Innovacera Advanced Materials |  | private | unknown | not_checked |  |  |
| Shenzhen Great Precision Ceramic |  | private | unknown | not_checked |  |  |
| Sryeo Electronic Paste |  | private | unknown | not_checked |  |  |

### L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (`rip-core-paper-foil`)

- Constraint: Yash says RIP/RIS cores are imported, so it relies on a small set of foreign core makers. No maker of the crepe paper or synthetic web was named. The foil is a commodity.
- Substitution: Synthetic polyester nonwoven (RIS) instead of crepe paper (Already commercial (Hitachi Energy EasyDry), but only one major bushing maker confirmed; swaps one specialist web for another); Resin-impregnated fibreglass (RIF) (Proprietary, niche, one vendor); Aluminium foil (Commodity; no substitute needed)
- Qualified makers: unknown (at least 2 bushing-paper makers, Ahlstrom and Nordic Paper, plus Hitachi Energy's undisclosed nonwoven source)
- Concentration: Likely highly concentrated (two to three Western paper makers confirmed for bushing-grade paper), but share data not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ahlstrom (electrotechnical papers, ex Ahlstrom-Munksjo) | Finland/Sweden | private | unknown | not_checked |  |  |
| Nordic Paper Holding AB | Sweden | private | unknown | not_checked |  |  |
| Weidmann Electrical Technology | Switzerland | private | unknown | not_checked |  |  |
| Hitachi Energy (bushing maker, in-house RIS core winding) | Sweden/global | subsidiary | unknown | not_checked |  |  |

### L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (`vacuum-brazing-furnaces`)

- Constraint: A weak-source market report says vacuum brazing furnaces set lead times; no primary evidence. Makers not verified (ULVAC, Ipsen, Centorr are my unverified guesses).
- Substitution: Build furnaces in-house (large Chinese interrupter and ceramics makers, e.g. Xuguang, Baoguang) (Common practice; reduces dependence on outside builders.); Active-metal brazing or one-step seal-and-evacuate in vacuum furnace avoids separate bake-out stage (Already used by some interrupter makers; process change, not a replacement of furnaces.); Used or refurbished vacuum furnaces (Feasible for brazing, less so for hydrogen metallizing lines.)
- Qualified makers: unknown
- Concentration: Not quantified. High-end vacuum furnaces dominated by a few European and Japanese builders; Chinese domestic builders growing; in-house builds common.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |
| Shenyang Hengjin Vacuum Technology | China | unknown | unknown | not_checked |  |  |
| Shanghai Gehang Vacuum | China | unknown | unknown | not_checked |  |  |
| TAV Vacuum Furnaces | Italy | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries |  | private | unknown | keep_flagged |  |  |
| ULVAC Inc | Japan | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Amtech Systems (BTU International) | US | Nasdaq:ASYS | unknown | drop |  |  |
| CVD Equipment Corp | US | Nasdaq:CVV | unknown | drop |  |  |

### L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves (`vacuum-impregnation-curing-equipment`)

- Constraint: No source found. Yash's new plant implies this equipment is needed to start in-house core making. Equipment makers not identified.
- Substitution: Oil-impregnated paper (OIP) cores use a vacuum drying and oil impregnation line instead of resin; resin-impregnated synthetic (RIS) uses the same type of kit (Partial: OIP avoids epoxy curing ovens but uses similar vacuum plant; the market is shifting to dry-type RIP/RIS, so it is not a true escape from the equipment need); Buy finished cores from another bushing maker rather than own the equipment (Possible short term but shifts dependence to a competitor)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tuboly-Astronic |  | unknown | unknown | not_checked |  |  |
| CG Power and Industrial Solutions (in-house line) |  | CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Mosizolyator (Moscow insulator maker) |  | private | unknown | not_checked |  |  |
| YIBO Machinery (China) |  | private | unknown | not_checked |  |  |

### L5 Creping and fine-paper machines for electrotechnical grades (`crepe-paper-machines`)

- Constraint: Not researched; creping capability is specialist
- Substitution: Rebuild or retrofit an existing small specialty-paper machine with a creping doctor and Yankee or cylinder dryer (Plausible; creping doctor and dryer retrofits are standard for tissue suppliers); Synthetic (polyester) nonwoven cores (RIS) that need no creped paper machine (Already used by Hitachi Energy for 52-550 kV; avoids crepe paper but needs nonwoven lines instead)
- Qualified makers: unknown
- Concentration: Machine supply for creping is concentrated among a few global suppliers (Valmet, Voith/Toscotec, Andritz), but this is not verified for electrotechnical grades.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Valmet Oyj | Finland | Nasdaq Helsinki:VALMT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Voith GmbH (including Toscotec and BTG) | Germany | private | unknown | not_checked |  |  |
| Andritz AG | Austria | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kadant Inc | US | NYSE:KAI | unknown | keep_flagged |  |  |
| Albany International | US | NYSE:AIN | unknown | drop |  |  |

### L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals (`goes-mgo-additives`)

- Content per parent: Additives are a few parts per hundred of the MgO separator by weight (patent claim ranges, hypothesis). Exact coating weight per tonne of steel not verified.
- Constraint: Patents specify additives. No supplier or shortage evidence found.
- Substitution: Different additive blends (Ti vs B vs Sr vs rare earth vs Sb), where steelmakers already switch among them in patents (Moderate within a steelmaker after requalification.); Phosphate-free or chromium-free alternative insulation coatings (inorganic-organic hybrid) (Exists for some steel grades, but tension-coating grades for high-end GOES still use phosphate/silica.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nissan Chemical Corporation | Japan | TSE:4021 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Fuso Chemical Co. | Japan | TSE:4368 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Ecolab (Nalco Water / Colloidal Technologies Group) | US | NYSE:ECL | unknown | keep_flagged |  |  |
| Nippon Chemical Industrial Co., Ltd. | Japan | TSE:4092 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tronox Holdings plc | US/UK | NYSE:TROX | unknown | keep_flagged |  |  |
| Chemours | US | NYSE:CC | unknown | keep_flagged |  |  |
| Ishihara Sangyo Kaisha | Japan | TSE:4028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Sakai Chemical Industry Co. | Japan | TSE:4078 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Titan Kogyo K.K. | Japan | TSE:4098 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kronos Worldwide | US | NYSE:KRO | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | keep_flagged |  |  |
| Neo Performance Materials | Canada/Estonia | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Rio Tinto (US Borax) | UK/Australia | NYSE:RIO; also listed on LSE, ASX (symbol there not recorded) | unknown | keep_flagged |  |  |
| ICL Group | Israel | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown | not_checked |  |  |
| Innophos (American Securities) |  | private | unknown | not_checked |  |  |
| Tateho Chemical Industries |  | private | unknown | not_checked |  |  |

### L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines (`goes-mgo-kilns`)

- Constraint: No makers or lead times found.
- Substitution: Alumina or mullite-based separators (patents describe 28-50% MgO mixes) for film-free or high-permeability grades (Only for niche grades; mainstream GOES needs the MgO forsterite film. This does not remove the need for MgO lines.); Buy powder from an existing maker instead of building kilns (This is the normal route for steel mills. It moves the equipment need to the powder maker.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tateho Chemical Industries Co., Ltd. |  | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |
| Konoshima Chemical Co., Ltd. |  | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |

### L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (`goes-process-licences`)

- Constraint: Inference from JV structure; hypothesis.
- [note kept private]
- Qualified makers: Roughly 4-6 firms at premium Hi-B level; exact count not verified.
- Concentration: Hi-B, domain-refined know-how concentrated in Japan (Nippon Steel, JFE), Korea (POSCO), China (Baosteel, others catching up) and Europe (thyssenkrupp); new entrants (JSW JFE) depend on licensors. US supply relies on a single mill (Cleveland-Cliffs Butler).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JFE Holdings (JFE Steel) | Japan | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Steel Corp | Japan | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| POSCO Holdings (POSCO) | South Korea | NYSE:PKX / KRX:005490 | unknown | keep_flagged |  |  |
| JSW Steel (50% of JSW JFE Electrical Steel) | India | JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Cleveland-Cliffs Inc | United States | NYSE:CLF | unknown | keep |  |  |
| Baoshan Iron & Steel (Baosteel) | China | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hualing Steel (Valin) | China | SZSE:000932 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Jiuquan Iron & Steel (Jiugang) | China | SSE:600307 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| thyssenkrupp Electrical Steel |  | parent XETRA:TKA | unknown | keep_flagged |  |  |
| Aperam | Luxembourg/Brazil | Euronext Amsterdam:APAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |

### L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics (`high-power-fiber-laser`)

- Constraint: Not researched. A patent snippet says Yb fibre lasers absorb better than YAG and give smaller spots. Supply tightness is not evidenced.
- Substitution: CO2 or YAG/disk solid-state lasers (Feasible but less efficient; Yb fibre has largely replaced them, and the map's patent snippet notes fibre absorbs better and gives smaller spots.); Mechanical scribing or electron-beam / plasma domain refinement (Mechanical scribing gives non-heat-resistant refinement; used by some mills but laser dominates for heat-proof Hi-B grades.); Different brands of fibre laser (Raycus/Maxphotonics/IPG/nLIGHT etc.) (Readily interchangeable at the spec level; this is the main reason this node is not constrained.)
- Qualified makers: At least 5 global makers; interchangeable
- Concentration: Moderate globally (IPG, Raycus, Maxphotonics, Coherent, TRUMPF); Chinese makers about 75 percent or more of the Chinese market among top five (secondary source).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IPG Photonics | US (Germany, Russia, Italy plants) | Nasdaq:IPGP | unknown | keep | Historic global leader, losing share to Chinese makers |  |
| nLIGHT | US | Nasdaq:LASR | unknown | keep |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep_flagged |  |  |
| MKS Instruments (Spectra-Physics) | US | Nasdaq:MKSI | unknown | keep_flagged |  |  |
| Wuhan Raycus Fiber Laser Technologies | China | SZSE:300747 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep |  |  |
| Han's Laser Technology Industry Group | China | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| TRUMPF | Germany | private | unknown | not_checked |  |  |
| Maxphotonics | China | private | unknown | not_checked |  |  |
| Laserline, Lumentum, JPT, Lumibird, Jenoptik, Novanta (scanners) |  | unknown | unknown | not_checked |  |  |
| Nuburu | US | NYSE American:BURU | unknown | drop |  |  |
| Laser Photonics Corp | US | Nasdaq:LASE | unknown | drop |  |  |

### L5 Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing (`hydrogen-atmosphere-and-refractories`)

- Constraint: No source read.
- Substitution: Electric vs gas-fired heating (radiant tubes vs elements); SiC vs MoSi2 vs FeCrAl elements (Interchangeable at design stage; changes within a furnace are hard); Continuous tunnel furnace instead of batch bell furnace (reduces but does not remove need for atmosphere and refractories) (Newer, used by John Cockerill for JSW JFE)
- Qualified makers: Unknown
- Concentration: Furnace builders are concentrated (about 6-8 specialists); sub-parts are fragmented and mature.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Minerals Technologies Inc (Minteq refractories) |  | NYSE:MTX | unknown | keep_flagged | steel-industry refractory supplier; annealing-furnace grade unconfirmed |  |
| RHI Magnesita N.V. |  | LSE:RHIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shinagawa Refractories |  | TSE:5351 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Krosaki Harima Corp. |  | TSE:5352 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Vesuvius plc |  | LSE:VSVS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Morgan Advanced Materials |  | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) |  | TSE:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. |  | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tenova LOI Thermprocess (Techint Group, private) |  | private | unknown | not_checked |  |  |
| Ebner Industrieofenbau (Austria, private) |  | private | unknown | not_checked |  |  |
| Puyang Refractories Group |  | SZSE:002225 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Linde plc |  | Nasdaq:LIN | unknown | keep_flagged |  |  |
| Air Liquide | France | Euronext Paris:AI (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Air Products and Chemicals | US | NYSE:APD | unknown | keep_flagged |  |  |
| Sandvik AB (Kanthal heating elements) |  | Nasdaq Stockholm:SAND (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| John Cockerill India |  | subsidiary | unknown | drop |  |  |

### L5 Polyester nonwoven web for RIS cores (`rip-synthetic-nonwoven-web`)

- Constraint: Supplier to Hitachi Energy not identified; likely a handful of qualified nonwoven makers
- Substitution: Crepe/kraft paper cores (RIP, OIP) (High. This is the incumbent technology, but paper takes up moisture and needs drying. It is not a short-term fix if RIS designs are already qualified.); Other synthetic substrates (e.g. glass or aramid mat) (Low to medium. Not found in use for RIS cores; would need requalification.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Freudenberg Performance Materials (Freudenberg SE) | Germany | private | unknown | not_checked | Only identified supplier of RIS bushing-specific nonwoven. This is a finding fro |  |

### L5 Turnkey continuous decarburizing/coating lines (`turnkey-line-vendors`)

- Constraint: Order reports only.
- Substitution: Buy GOES instead of building capacity, or use amorphous-metal or non-oriented steel cores for some distribution transformers (Amorphous partly feasible for distribution units (Forgent 10-K says new standards will require amorphous steel in part of its transformers); not for large power transformers.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fives Group (Fives Stein) | France | private | unknown | not_checked |  |  |
| Tenova (LOI Thermprocess, Tenova Technologies Tianjin) | Italy/Germany | private | unknown | not_checked |  |  |
| SMS group | Germany | private | unknown | not_checked |  |  |
| Primetals Technologies | UK/Austria/Japan | parent TSE:7011 | unknown | keep_flagged |  |  |
| Andritz AG (Andritz Metals) | Austria | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |

### L6 Filled epoxy resin and anhydride hardener for vacuum impregnation (`epoxy-ris-resin`)

- Constraint: Not researched here. Epoxy supply is a shared upstream with RIP bushings.
- Substitution: Resin-impregnated paper (RIP) and oil-impregnated paper (OIP) ccores, which also use epoxy (RIP) or oil (OIP) (Medium. These are established alternatives, but RIP also needs epoxy and OIP changes the bushing design.); Other epoxy systems, such as anhydride-free amine or a different anhydride (Medium to low. Chemically possible, but dielectric and thermal performance and requalification are the barrier.)
- Qualified makers: Unknown. Hitachi Energy's resin supplier was not found.
- Concentration: Base epoxy resin is concentrated among a few large producers (Olin, Westlake, Huntsman, Nan Ya, Kukdo, Japanese houses). Bushing-grade share per maker is unknown.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Huntsman Corporation (Advanced Materials, Araldite) | US | NYSE:HUN | unknown | keep | Large producer of formulated epoxy systems. I did not confirm that it supplies H |  |
| Olin Corporation (Epoxy segment) | US | NYSE:OLN | unknown | keep_flagged | Largest integrated base-resin producer. Epoxy was 20% of 2025 sales. |  |
| Westlake Corporation (Westlake Epoxy, includes former Hexion epoxy) | US | NYSE:WLK | unknown | keep_flagged | Large producer, shrinking in Europe. |  |
| Nan Ya Plastics | Taiwan | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kukdo Chemical | South Korea | KRX:007690 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material (Epotohto) |  | parent TSE:5401 | unknown | keep_flagged |  |  |
| DIC Corporation | Japan | TSE:4631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group (Mitsubishi Chemical, jER epoxy) | Japan | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Nagase & Co (Nagase ChemteX, Denacol) | Japan | TSE:8012 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Nagase & Co., Ltd./ADR (CIK 2092248); not verified as this company)) | unknown | keep_flagged |  |  |
| Daicel Corporation (Celloxide cycloaliphatic epoxy) | Japan | TSE:4202 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Atul Ltd | India | NSE:ATUL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kingboard Holdings / Kingboard Chemical | China/Hong Kong | HKEX:0148 | unknown | keep_flagged |  |  |
| Hexion Inc. |  | private | unknown | not_checked |  |  |
| Polynt, Lonza, New Japan Chemical, Dixie Chemical (anhydride hardener makers) |  | private | unknown | not_checked |  |  |

### L6 Phosphate/colloidal-silica tension insulation coating chemistry (`goes-insulation-coating`)

- Constraint: Not researched; likely proprietary in-house recipes.
- Substitution: Chromate-containing phosphate coatings (legacy) versus chromium-free phosphate/silica coatings (Both exist; chromium-free is the modern direction but needs additives to restore moisture and corrosion resistance (patent statement).); Organic or inorganic-organic hybrid and other-metal-phosphate coatings (Ca, Sr, Mg, Al phosphates) (Patents list several phosphate options with aluminium phosphate preferred; formulation tweaks, not a different supply chain.); Amorphous-metal cores that need no GOES coating (Partial; amorphous costs significantly more (Forgent 10-K) and ribbon supply is narrow.)
- Qualified makers: Unknown; about 8 to 10 GOES mills worldwide each run their own coating (hypothesis).
- Concentration: Concentrated in the GOES steelmakers themselves; recipes are proprietary and in-house, and no independent specialist supplier was confirmed.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Steel Corporation | Japan | TSE:5401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | In-house; leading GOES maker |  |
| JFE Steel (JFE Holdings) | Japan | TSE:5411 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | In-house |  |
| POSCO Holdings (POSCO) | South Korea | KRX:005490 / NYSE:PKX | unknown | not_checked | In-house |  |
| Cleveland-Cliffs Inc. | United States | NYSE:CLF | unknown | not_checked | In-house |  |
| Baoshan Iron & Steel (Baosteel) | China | SSE:600019 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | In-house |  |
| Other GOES mills (Hualing/Valin 000932, Jiugang 600307, Shougang, thyssenkrupp Electrical Steel, Aperam Imphy, Tata/Cogent, JSW JFE) |  | unknown | unknown | not_checked |  |  |
| Third-party surface-treatment chemical houses (Henkel Bonderite, Chemetall/BASF-origin, Nihon Parkerizing TSE:4095, Nippon Paint Surf Chemicals) as possible coating-liquid suppliers |  | unknown | unknown | not_checked |  |  |

### L6 High-purity, controlled-reactivity MgO annealing separator (`mgo-annealing-separator`)

- Constraint: Patent filings show specialist Japanese MgO suppliers (Tateho Chemical JP6472767B2) and JFE in-house patents; no capacity or shortage data found.
- Substitution: In-house MgO production or tolling by steelmakers (JFE and others hold separator patents) (Possible for large integrated steelmakers; limited for others.); Alumina-based or MgO-free separators (for example Al2O3 coating, no forsterite film, used for some high-grade GOES) (Niche; reduces but does not remove demand. Mullite/Al(OH)3 blends still contain MgO (patent snippet).)
- Qualified makers: Unknown
- Concentration: Appears concentrated: a handful of specialist Japanese makers plus one dominant Chinese private maker (Shanxi Yinsheng) per search snippets. Not verified; no shares found outside China.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tateho Chemical Industries Co., Ltd. | Japan | listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Shanxi Yinsheng Technology | China | private | unknown | not_checked |  |  |
| ICL Group Ltd. | Israel | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown | not_checked |  |  |
| Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) | United States | NYSE:MLM | unknown | not_checked |  |  |
| Hebei Mgshen Technology (Hebei Magnesia God) | China | unknown | unknown | not_checked |  |  |
| Konoshima Chemical Co., Ltd. | Japan | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | drop |  |  |
| Ube Material Industries, Ltd. | Japan | subsidiary | unknown | drop |  |  |

### L6 Spunbond nonwoven production lines (wide-width) (`pet-spunbond-lines`)

- Constraint: No source checked on lead times or makers. Wide-width, high-uniformity lines are specialised, but I did not verify which firms build them.
- Substitution: Buy existing web from current qualified nonwoven makers (Freudenberg and others) instead of building lines (Most practical; capacity added at converters, not by new bushing-industry lines.); Use existing hygiene/medical spunbond lines retrofitted for PET with a different bonding unit (Partly feasible; most such lines run polypropylene, PET needs higher melt temperature and different spin packs.); Alternative core insulation: oil-impregnated paper (OIP), resin-impregnated paper (RIP), or RIS with other substrates (glass or aramid fleece) (OIP and RIP are mature, so bushing capacity need not rely on spunbond PET.)
- Qualified makers: Unknown
- Concentration: Low-confidence: a few Western makers (Reifenhauser leading) plus several Chinese and Indian lower-cost suppliers.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Reifenhauser Group (Reicofil) | Germany | private | unknown | not_checked | Market leader (self-described) |  |
| Oerlikon (Oerlikon Barmag / Nonwoven) | Switzerland | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Andritz | Austria | Vienna:ANDR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nordson (fiber/melt blown and spunbond dies, hypothesis) | US | Nasdaq:NDSN | unknown | keep_flagged |  |  |
| Hills, Inc. | US | private | unknown | not_checked |  |  |
| A.T.E. Enterprises | India | private | unknown | not_checked |  |  |
| CL Nonwoven | unknown | unknown | unknown | not_checked |  |  |
| Jwell Extrusion Machinery (Shanghai) | China | unknown | unknown | not_checked |  |  |
| HH Nonwovens Machinery | China | private | unknown | not_checked |  |  |
| Dakumar Machinery | China | unknown | unknown | not_checked |  |  |

### L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO (`mgo-calcining-kilns`)

- Constraint: Yinsheng uses 13 rotary-kiln lines; equipment lead times not found.
- Substitution: Other calcination equipment (fluidised-bed, multiple-hearth, tunnel or batch furnaces) or other fine-grinding methods (ball or bead mills with classifiers) for the same MgO, depending on the process route (carbonate, hydration or ammonia route). (Feasible. MgO makers use different routes and equipment. Reactivity and contamination control are the real limits.); Buy MgO from an existing maker instead of building lines. (This is how most steel mills operate. Barrier is the qualification.)
- Qualified makers: Not applicable. It is the MgO that is qualified, not the equipment.
- Concentration: Fragmented general-machinery market, with no evidence of concentration or a bottleneck.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tsukishima Kikai Co. | Japan | TSE:6332 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kurimoto, Ltd. | Japan | TSE:5602 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hosokawa Micron Corp. (including Hosokawa Alpine AG, Germany) | Japan | TSE:6277 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| FLSmidth & Co. | Denmark | Nasdaq Copenhagen:FLS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists FLSMIDTH & CO. A/S (CIK 1433087); not verified as this company)) | unknown | keep_flagged |  |  |
| Metso Corporation | Finland | Nasdaq Helsinki:METSO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| thyssenkrupp Polysius (thyssenkrupp Industrial Solutions) | Germany | subsidiary | unknown | keep_flagged |  |  |
| CITIC Heavy Industries Co. | China | SSE:601608 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nara Machinery Co. | Japan | private | unknown | not_checked |  |  |
| Nisshin Engineering | Japan | private | unknown | not_checked |  |  |
| Nippon Pneumatic Mfg. (NPK) | Japan | private | unknown | not_checked |  |  |
| Netzsch Group | Germany | private | unknown | not_checked |  |  |
| Fives Group | France | private | unknown | not_checked |  |  |

### L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) (`separator-additives`)

- Constraint: No evidence found; compounds are likely commodity or specialty chemicals.
- Substitution: Reformulated separator recipes using different additive packages (patents show Sb, Sr, Ba sulfates, Ti compounds, B, Ca, Mo, Sn as alternates) (Moderate: patents show several interchangeable additive families, but each switch needs a requalification campaign at each mill.)
- Qualified makers: Unknown. Each GOES mill runs a proprietary recipe.
- Concentration: Not assessable. Additive supply is spread across generic chemical industries; concentration lies with GOES mills that hold the recipes.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tronox Holdings plc |  | NYSE:TROX | unknown | not_checked | One of the largest global TiO2 producers |  |
| Chemours Co |  | NYSE:CC | unknown | not_checked |  |  |
| Ishihara Sangyo Kaisha | Japan | TSE:4028 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Titan Kogyo | Japan | TSE:4098 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tayca Corp | Japan | TSE:4027 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| LB Group (Lomon Billions) | China | SZSE:002601 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Rio Tinto plc (borates) |  | NYSE:RIO; also listed on LSE (symbol there not recorded) | unknown | not_checked |  |  |
| SQM (Sociedad Quimica y Minera) |  | NYSE:SQM | unknown | not_checked |  |  |
| Eti Maden | Turkey | state_owned | unknown | not_checked |  |  |
| United States Antimony Corp |  | NYSE:UAMY | unknown | keep_flagged |  |  |
| Hunan Gold Corp | China | SZSE:002155 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Chemical Industrial Co | Japan | TSE:4092 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| ICL Group Ltd |  | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) (`busway-ups-pdu`)

Claims by class: verified 4, management_projection 1, hypothesis 6, unknown 1 | priority high

1. **Product**: Low-voltage (about 400-480 V AC, rising toward 800 V DC) power distribution inside the data hall: UPS (double-conversion, 250 kW to multi-MW, lithium-ion or VRLA battery strings), static transfer switches, floor/row PDUs and remote power panels (RPP, 100-800 A branch panels with breakers), overhead busway and bus duct (800-6,000 A copper or aluminium busbar in an enclosed track with tap-off boxes), and rack PDUs.
2. **Demand growth to 2030**: Strong multi-year growth; no primary-source 2030 figure found. Vertiv order backlog rose from $7.2B (Dec 2024) to $15.0B (Dec 2025). Syndicated reports project UPS market ~USD 4.5B in 2026 (Mordor) and busway growth led by North America. (Backlog is verified (Vertiv 10-K); the market-size figures are third-party report snippets I could not open. No CAGR to 2030 verified.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm>
3. [note kept private]
4. **Capacity**: Unknown. No maker discloses UPS/busway units or MW per year; no total derived. (Not found in SEC searches or the one web search.) [unknown]
5. **Capacity expansions**: Flex (Anord Mardix); Flex Nov 2026 Innovation Day: critical-power portfolio of MV/LV switchgear, busway and databar, PDU and RPP, and modular power pods, claiming capacity online in up to half the time; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/866374/000119312526454502/d150156dex992.htm>; Accelevation Holdings (ACCV); Acquired a maker of custom PDUs and remote power panels to add data center power products; completed [verified] <https://www.sec.gov/Archives/edgar/data/2141406/000162828026073820/accv-20260930.htm>; Riot Platforms (ESS Metron); Captive switchgear/PDU maker used to de-risk its own data center build; completed [verified] <https://www.sec.gov/Archives/edgar/data/1167419/000110465926122368/riot-ex99d2.htm>
6. **Qualification and lead times**: UL 891 (switchboards), UL 1778 / IEC 62040 (UPS), UL 857 / IEC 61439-6 (busway), NRTL listing, short-circuit and arc-flash testing; hyperscaler vendor approval and factory acceptance tests; battery listing (UL 9540A for lithium-ion). Hyperscalers typically approve a short list of vendors per design.; lead time Busway reported near 27 weeks and critical components 18-36 months in industry blogs (hypothesis); map record cites 24-96 weeks (APLD deck, ambiguous). Riot calls switchgear/PDUs 'critical long lead-time components'. [hypothesis] <https://www.datamintelligence.com/blogs/ai-data-center-power-infrastructure-equipment-lead-times>
7. **Substitutes**: Cable-and-conduit feeders instead of busway: Feasible but slower to install and less flexible; still used where busway is short supply or for fixed loads. [hypothesis]; 800 VDC architectures and solid-state transformers/power shelves moving conversion into or near the rack: Emerging; would change UPS and PDU content but not before late decade at scale (hypothesis). [hypothesis]; Rotary/flywheel UPS (Piller) and battery-in-rack (BBU) designs: Niche or partial substitute for central double-conversion UPS. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CoreWeave lists lack of availability and delays of data center equipment such as power distribution units, switchboards, breakers and cables as a project risk. [verified] <https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm>; Shortage: Soluna secured long-lead medium-voltage switchgear, transformers and busway orders ahead of build. [verified] <https://www.sec.gov/Archives/edgar/data/64463/000164117225009158/ex99-1.htm>; Pricing: Vertiv backlog roughly doubled to $15.0B in a year, with orders placed ahead of its ability to fulfil; indicates supply-constrained market with pricing support. No explicit price increase found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm>
9. **Inputs (suppliers to the makers)**: Copper and aluminium busbar, bar and sheet (material; constrained: unknown); IGBT/SiC power modules and film capacitors for UPS (component; constrained: yes); Low-voltage circuit breakers and tap-off switches (component; constrained: yes); UPS batteries (lithium-ion and VRLA) (component; constrained: unknown)
10. **Expansion equipment**: Sheet-metal enclosures, laser cutting and busbar bending/plating equipment (equipment; constrained: unknown)

### L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) (`dist-xfmr`)

Claims by class: verified 3, management_projection 1, hypothesis 9 | priority high

1. **Product**: Three-phase pad-mount and substation transformers, roughly 500 kVA to 60 MVA, primary up to about 69 kV, secondary 480/415 V or MV. Liquid-filled (mineral oil or natural/synthetic ester) for outdoors; dry-type (cast resin or VPI) for indoors. Sold bare or as a data-center unit substation (transformer + MV switchgear + LV switchboard). Core is grain-oriented electrical steel (GOES) or amorphous metal; windings copper or aluminium. Must meet US DOE efficiency standards and IEEE C57 / IEC 60076.
2. **Demand growth to 2030**: Strong growth; no single reliable unit forecast found. Wood Mackenzie expects most transformer specifications to remain in marginal shortage through 2030; pad-mount three-phase shortage expected to worsen. (Search snippets of trade press (Wood Mackenzie commentary, pv-magazine, E&E News); not opened.) [hypothesis] <https://www.woodmac.com/es/news/opinion/transformer-troubles-manufacturing-and-policy-constraints-hit-us-transformer-supply/>
3. [note kept private]
4. **Capacity**: Unknown in aggregate. Only maker figure found: Forgent 2.3 million sq ft of plants after adding 1.8 million sq ft in FY2025-26 (includes switchgear, not only transformers). Trade press: about $1.8B of announced North American transformer investments. (Aggregate unit capacity not found; Forgent area is verified but is not a unit count.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
5. **Capacity expansions**: Forgent Power Solutions; 2025-2026 Capacity Expansion Plan adding 1.8M sq ft of manufacturing space; adds 1.8M sq ft; FY2025-FY2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>; LS Electric / Hyosung Heavy / HD Hyundai Electric (Korea); Expanding US plants for transformers and switchgear (LS Utah switchgear plant); details not checked; 2025-2026; announced [hypothesis] <https://ceoscoredaily.com/page/view/2025111916511077265>
6. **Qualification and lead times**: Utility approval of designs and factory audits; type and routine tests (impulse, temperature rise, short circuit); DOE efficiency compliance; for data centers, hyperscaler and UL/CSA listing of unit substations and arc-flash/fire requirements. New factories typically take 12-24 months to ramp.; lead time Distribution about 30 weeks in Q2 (down from 100+ week peak in 2023) per one report; a remanufacturer source claims 60-80 weeks; large power transformers over 3 years. [hypothesis] <https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/>
7. **Substitutes**: Amorphous-core transformers (also required in part by new DOE standard): Feasible but amorphous steel costs significantly more; few ribbon makers (Proterial/Metglas, Chinese makers). [verified]; Dry-type or cast-resin instead of liquid-filled; modular/prefab substations; solid-state transformers: Dry-type feasible indoors at higher cost; solid-state transformers are early-stage. [hypothesis]; Imports (Korea, India, Mexico, Brazil) and remanufactured units: Available but tariffs, AD/CVD duties and a Mexico GOES-product monitoring regime limit them. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Wood Mackenzie: US distribution transformer deficit of about 6-10%; large power transformers about 30%. [hypothesis] <https://www.woodmac.com/es/news/opinion/transformer-troubles-manufacturing-and-policy-constraints-hit-us-transformer-supply/>; Shortage: Utilities buying equipment years early; lead times up to four years for some transformers. [hypothesis] <https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market/>; Shortage: Contractor (SOLV Energy) 10-K: power transformer availability hurt by makers' inability to meet demand; prices and lead times may keep rising. [verified] <https://www.sec.gov/Archives/edgar/data/2065636/000119312526124117/d31834d10k.htm>; Pricing: Korean press: North American power equipment prices more than doubled in three years; Korean makers report North America over 50% of orders. [hypothesis] <https://biz.newdaily.co.kr/site/data/html/2026/02/13/2026021300166.html>; Pricing: Forgent says vertical integration (in-house MV switchgear, transformers) is an advantage when those items are in short supply. [management_projection] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm>
9. **Inputs (suppliers to the makers)**: Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades (material; constrained: yes); Amorphous metal ribbon (iron-based, e.g. Metglas) (material; constrained: yes); Laminated transformer cores (cut, stacked, step-lap) (component; constrained: unknown); Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) (component; constrained: unknown); Insulating oil: naphthenic mineral oil, natural esters and synthetic esters (material; constrained: unknown); Transformer board, pressboard and insulation paper (cellulose) (material; constrained: unknown); Tanks, radiators and heavy steel fabrication (component; constrained: unknown)
10. **Expansion equipment**: Core cutting and stacking lines and slitting/annealing lines (equipment; constrained: unknown); Coil winding and vapor-phase drying / vacuum drying ovens, test labs (equipment; constrained: unknown)

### L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) (`lpt`)

Claims by class: verified 3, management_projection 1, hypothesis 12 | priority high

1. **Product**: [note kept private]
2. **Demand growth to 2030**: Strong growth but no unit-volume CAGR to 2030 found. Rystad (2026-06) puts global grid capex above USD 650 billion in 2026 and expects a capacity-expansion wave through 2028. Hyosung raised its annual order target from 8.4 to 12 trillion won; HD Hyundai Electric from USD 4.222 to 5.185 billion. (Press and analyst figures from web search snippets, not opened.) [hypothesis] <https://www.pv-magazine.com/2026/06/06/global-grid-capex-to-surpass-650-billion-in-2026-says-rystad-energy/>
3. [note kept private]
4. **Capacity**: Global total unknown. Named expansions: Hitachi Energy Varennes Quebec nearly triples LPT output; Siemens Energy Charlotte 57 units/yr at full capacity from early 2027; Hyosung Memphis to rise more than 50% by 2028 (earlier report: 130 to 250+ units); HD Hyundai Electric Alabama plus about 50% in 2027. (Web search snippets; per-maker capacity not found in filings.) [hypothesis] <https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/>
5. [note kept private]
6. [note kept private]
7. **Substitutes**: Smaller modular or distribution-class transformers in parallel: Partial; used for lower-voltage sites, adds footprint and cost [hypothesis]; Refurbished or spare/pre-purchased units, mobile substations: Stopgap only; limited stock [hypothesis]; Solid-state transformers: Not available at 100+ MVA and 115+ kV [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Utilities and EPCs report power transformer availability constrained and prices and lead times rising [verified] <https://www.sec.gov/Archives/edgar/data/2065636/000119312526124117/d31834d10k.htm>; Shortage: Oncor securing large power transformers early for Permian plan [verified] <https://www.sec.gov/Archives/edgar/data/1193311/000119312525265880/d82988dex991.htm>; Shortage: Bitzero holds prepaid equipment for power transformers under an equipment agreement (prepayment) [verified] <https://www.sec.gov/Archives/edgar/data/2100457/000175392626001741/g085940_ex99-2.htm>; Shortage: US buyers scrambling for imports and factory slots [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-05-11/us-power-transformer-buyers-scramble-imports-factory-slots>; Pricing: Korean makers raised order targets and expect record profit; multi-year backlog (about 40 trillion won combined reported) [hypothesis] <https://en.sedaily.com/finance/2026/05/23/korean-power-equipment-trio-eyes-3-trillion-won-profit-on>
9. **Inputs (suppliers to the makers)**: Grain-oriented electrical steel (material; constrained: yes); Transposed and enamelled copper winding conductor (component; constrained: unknown); Transformer pressboard and insulation paper (material; constrained: yes); HV bushings (component; constrained: yes); On-load tap changers (component; constrained: yes); Tanks and cooling radiators (component; constrained: unknown); Transformer insulating oil / ester fluid (chemical; constrained: no)
10. **Expansion equipment**: Core cutting and stacking lines (equipment; constrained: unknown); Coil winding machines and vapor-phase drying ovens (equipment; constrained: yes)

### L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms (`mv-switchgear`)

Claims by class: verified 4, hypothesis 8, unknown 1 | priority high

1. **Product**: Metal-clad or metal-enclosed arc-resistant MV switchgear (5-38 kV, mostly 15 kV class, 1,200-4,000 A, 25-63 kA, vacuum breakers, draw-out), LV switchboards, and factory-built e-houses / power control rooms; IEEE C37.20.2/C37.20.7 or IEC 62271-200.
2. **Demand growth to 2030**: Strong multi-year growth; US data-center electrical equipment market projected about $65B by 2030 (analyst); Eaton reports record orders and backlog (Industry-report figure from a search snippet; Eaton Q3 2026 release headline) [hypothesis] <https://invezz.com/news/2026/04/29/us-data-center-electrical-equipment-market-to-reach-65b-by-2030/>
3. [note kept private]
4. **Capacity**: Unknown in aggregate; industry described as capacity constrained in many categories (No maker publishes unit capacity; only plant-level additions found (Powell yard +335,000 sq ft PCR laydown; Eaton Nebraska >$30M)) [unknown] <https://www.sec.gov/Archives/edgar/data/80420/000008042026000143/powl-20260930.htm>
5. **Capacity expansions**: Powell Industries; +335,000 sq ft power control room laydown yard (62% increase); +80,000 sq ft production; leased 50,000 sq ft Houston and 60,000 sq ft Ohio; announced [verified] <https://www.sec.gov/Archives/edgar/data/80420/000008042026000143/powl-20260930.htm>; Eaton; Over $30M for expanded US MV switchgear production, Nebraska; start first half 2027; announced [hypothesis] <https://www.renewableenergyworld.com/?p=80798137395>; Siemens / Jabil; $30M Virginia plant for MV switchgear; announced [hypothesis] <https://pv-magazine-usa.com/2026/05/28/siemens-and-jabil-to-expand-electrical-equipment-manufacturing-in-virginia/>
6. **Qualification and lead times**: Type-tested designs (short-circuit, temperature rise, internal arc to IEEE C37.20.7 / IEC 62271-200), UL/CSA or IEC listing, hyperscaler and utility vendor approval, factory witness testing; skilled assembly and test-lab slots limit entry.; lead time 15 kV class about 52-80 weeks, 38 kV up to 78-104 weeks (Terrapin, June 2026) vs about 24 weeks pre-pandemic; IREN 10-K cites switchgear 16-72 weeks [hypothesis] <https://www.industrialsage.com/switchgear-lead-times-2026/>
7. **Substitutes**: Prefabricated skids / e-houses: Speeds site work but uses the same breakers and switchgear; not a true substitute [hypothesis]; Low-voltage-only distribution or fewer MV lineups via higher-voltage (e.g. 34.5 kV) direct feeds: Low; changes the whole design and still needs breakers [hypothesis]; Solid-state breakers / solid-state transformers: Early stage, not yet at scale for MV [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Powell booked a single data center mega-order above $400M in April 2026 [hypothesis] <https://www.industrialsage.com/switchgear-lead-times-2026/>; Shortage: Forgent Q1 FY27 revenue $479M, up 69%; backlog fully covers FY27 guidance of $2.45-2.65B [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000045/exhibit991earningsrelease_.htm>; Shortage: Eaton agreed to buy COL Group (Italy, MV SF6-free switchgear) for EUR 810M ($921M) [verified] <https://www.sec.gov/Archives/edgar/data/1551182/000155118226000040/etn-20260930.htm>; Pricing: Forgent says capacity utilization gives it and competitors greater pricing power, and that being vertically integrated in MV switchgear and transformers benefits it when they are in short supply (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm>
9. **Inputs (suppliers to the makers)**: Vacuum interrupters and vacuum circuit breaker poles (component; constrained: yes); SF6-free insulating gases and clean-air switchgear (material; constrained: unknown); Copper and aluminum conductor (bar, rod, busbar stock) (material; constrained: unknown; terminal: Commodity metal); Protection relays and monitoring (component; constrained: unknown); Cast-resin and porcelain insulators, bus supports and cable terminations (component; constrained: unknown); Galvannealed / aluminized sheet steel and fabricated enclosures (material; constrained: no; terminal: Commodity steel)
10. **Expansion equipment**: High-power short-circuit, dielectric and arc-flash test laboratories (equipment; constrained: unknown); CNC laser, punch, press-brake and powder-coat lines (equipment; constrained: no)

### L2 Laminated transformer cores (cut, stacked, step-lap) (`core`)

Claims by class: verified 2, hypothesis 12, unknown 1 | priority high

1. **Product**: Stacked step-lap or wound cores built from GOES (typically 0.23-0.30 mm high-permeability, domain-refined grades) or amorphous ribbon (about 25 microns), burr-controlled, insulation-coated and annealed or flat-stacked, sized from distribution units to large power transformer limbs and yokes.
2. **Demand growth to 2030**: Not found as a core-specific figure. Demand tracks transformer output, which the map treats as in deficit. Unquantified (hypothesis: high single to low double digit % CAGR). (The only evidence found is indirect: Forgent says the DOE efficiency rule moves part of its output to amorphous cores, and several core-plant build-outs (Tempel, Prolec) point to rising core volume. No sourced core-specific growth number.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
3. [note kept private]
4. **Capacity**: Unknown. No global or maker-level capacity figure was found. (Core shops do not disclose capacity. Worthington and Tempel plants are described only by footprint. Captive shops are not reported.) [unknown] <https://www.worthingtonsteel.com/worthington-steel-expands-canada-operations>
5. **Capacity expansions**: Worthington Steel (Tempel); Canada expansion of transformer core and lamination capacity, including amorphous core production; adds unknown; capex unknown; 2026; announced [hypothesis] <https://www.worthingtonsteel.com/worthington-steel-expands-canada-operations>; Tempel Canada (Worthington Steel); New Burlington, Ontario plant for laminations and transformer cores; adds unknown; capex USD 120M (reported); opened 2026-06-29; completed [hypothesis] <https://transformer-technology.com/tempel-canada-opens-new-120m-transformer-component-plant-in-burlington/>; Prolec GE Waukesha (GE Vernova); Goldsboro, NC facility with core cutting, coil winding, assembly and testing (captive); adds unknown; capex USD 140M; groundbreaking March 2026; under_construction [hypothesis] <https://transformer-technology.com/prolec-ge-waukesha-breaks-ground-on-140m-goldsboro-expansion/>; PTTX (Turkey); Transformer core manufacturing base in Turkey for Europe, MENA and the Americas; adds unknown; capex unknown; operations expected 2026; announced [hypothesis] <https://transformers-magazine.com/tm-news/pttxs-transformer-core-manufacturing-base-in-turkey-is-set-to-commence-operations-in-2026/>; Virginia Transformer (private); New core-cutting machine installed at the VTCR plant; adds unknown; capex unknown; undated; completed [hypothesis] <https://www.vatransformer.com/new-core-cutting-machine-installed-at-vtcr/>; Zhongneng Xingong Power Technology (Wuhan, private); Core plant with 2 silicon-steel slitting lines and 8 cross-cutting lines; adds unknown; capex unknown; May 2025 report; completed [hypothesis] <https://news.metal.com/newscontent/103309149/Zhongneng-Xingong-Power-Technology-Wuhan-Expands-High-Tech-Transformer-Core-Production>
6. **Qualification and lead times**: Customer and transformer-design approval of core loss (W/kg at 1.7 T) and noise, burr height, and dimensional and flatness tolerance. Cores are built to each transformer's design drawings, and the steel mill's grade (Hi-B, domain-refined) is specified by the OEM. Large power transformer cores need heavier handling and annealed steps. Captive shops need no third-party qualification.; lead time Not found. Hypothesis: cutting and stacking is weeks to months. The long lead time sits upstream in GOES and downstream in the whole transformer (128-160+ weeks per the map). [hypothesis] <https://transformer-technology.com/tempel-canada-opens-new-120m-transformer-component-plant-in-burlington/>
7. **Substitutes**: Amorphous-metal wound cores (Metglas/Proterial and Chinese makers): Real for distribution transformers. The DOE rule pushes part of Forgent's output to amorphous. Amorphous ribbon supply is narrow, and it is hard to use in large power units. [verified]; Wound (Unicore-type) GOES cores: Used in small distribution units. Not suitable for large power transformers. [hypothesis]; Outsourcing core cutting versus captive shops: Switching between captive and outside cutters is easy for standard designs, which limits pricing power for cutters. Steel allocation remains the real limit. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Cleveland-Cliffs says the original DOE distribution transformer rule would have required amorphous metal in nearly all production, putting its GOES demand at risk. Cliffs, the sole US GOES maker, is therefore sensitive to core material choice. [verified] <https://www.sec.gov/Archives/edgar/data/764065/000076406525000058/clf-20241231.htm>; Shortage: The Korean press reports that HD Hyundai Electric added core-process automation, raising Ulsan transformer capacity from 360 to 380 units a year, and says core machining has caused no delivery delay. This suggests the core step was a bottleneck being automated, not a shortage. [hypothesis] <https://www.inews24.com/view/2004734>; Pricing: Weak. Core processing is a tolling or cut-to-length margin on steel supplied by a narrow set of GOES mills, and OEMs can run captive shops. Pricing power sits with the GOES mills. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm>
9. **Inputs (suppliers to the makers)**: Grain-oriented electrical steel (GOES), high-permeability domain-refined grades (material; constrained: yes); Amorphous metal ribbon (material; constrained: yes)
10. **Expansion equipment**: Core cutting and stacking lines and slitting/annealing lines (equipment; constrained: unknown)

### L2 Transformer monitoring, DGA sensors, protection relays (`gas-monitoring`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Online dissolved gas analysis (DGA) monitors, bushing monitors, temperature/load sensors and protection relays for power transformers and substations
2. **Demand growth to 2030**: Unknown; qualitative: grows with transformer installs and utility asset-health programs. No sourced numeric figure found. (Only a market-research listing for online DGA monitors surfaced; figures not readable.) [unknown] <https://marketpublishers.com/report/electrical_equipment/transformers/global-online-monitoring-device-4-gases-dissolved-in-transformer-oil-market-gir.html>
3. [note kept private]
4. **Capacity**: Unknown; not a capacity-limited product (No capacity figures found; instruments are assembled in low volumes.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Utility acceptance testing, IEC/IEEE (e.g. IEC 60599 / IEEE C57.104 gas interpretation) and relay standards (IEC 61850, IEEE C37), cybersecurity (NERC CIP) integration; pilot installs, then framework agreements with utilities.; lead time Unknown; instruments typically weeks to months (hypothesis) [hypothesis]
7. **Substitutes**: Periodic offline oil sampling and lab DGA: Fully feasible and widely used; online DGA is described as complement, not replacement [hypothesis]; Simpler single-gas (hydrogen) or multi-gas lower-cost monitors, or relay functions from other vendors: High [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Gas sensing elements (NDIR, photo-acoustic, GC columns, hydrogen sensors) (component; constrained: no); Microcontrollers and communications modules (component; constrained: unknown; terminal: Generic electronics)
10. **Expansion equipment**: unknown [unknown]

### L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials (`hv-bushings`)

Claims by class: management_projection 3, hypothesis 10 | priority high

1. **Product**: Condenser-type bushings for power transformers and GSUs, 52 kV to 800 kV AC and HVDC: oil-impregnated paper (OIP), resin-impregnated paper (RIP) and resin-impregnated synthetic (RIS/RIF) dry types, with porcelain or silicone-composite housings, aluminium conductor tubes and condenser foils/crepe paper cores. The bottleneck is 230-765 kV and UHV classes.
2. **Demand growth to 2030**: Not found as a bushing-specific figure. Demand follows large power transformer and GSU volumes; Trench says it will put EUR 400M into worldwide capacity by 2030, implying management expects substantial growth. (Trench EUR 400M figure comes from a search snippet; no bushing unit forecast was read in a primary source.) [hypothesis] <https://www.businesswire.com/news/home/20260730417952/en/>
3. [note kept private]
4. **Capacity**: Total world capacity unknown. HSP US Charlotte: up to 3,500 dry-type (25 kV class) bushings/yr initially. Yash Highvoltage (India): plus about 6,000 RIP/RIS bushings/yr. CG Power claims ~650% RIP capacity increase over 12 months. (All figures are company statements seen only as search snippets; no filing opened. Unknown for most makers.) [hypothesis] <https://www.energetica-india.net/news/yash-highvoltage-plans-inr-151-crore-fund-raise-to-expand-into-550-kv-transformer-bushing-market>
5. **Capacity expansions**: Hitachi Energy (Hitachi 6501.T); $106M expansion of Alamo, Tennessee transformer component plant (bushings up to 800 kV, dry bushings for HVDC/AC); capex $106M; operational by mid-2027; under_construction [management_projection] <https://www.hitachienergy.com/in/en/news-and-events/press-releases/2025/08/hitachi-energy-invests-106-million-usd-to-expand-transformer-component-manufacturing-capacity-at-facility-in-alamo-tennessee>; Hitachi Energy; $250M additional program (bushings, insulation) and about $300M in China for transformers, UHV bushings and tap changers; capex $250M + $300M; 2025-2027; announced [management_projection] <https://hitachienergy.com/news-and-events/press-releases/2025/03/hitachi-energy-invests-additional-250-million-usd-to-address-global-transformer-shortage>; Trench Group / HSP US (private); New Charlotte, NC dry-type bushing plant, >$60M, 25 kV class initially; 230 kV deliveries end 2026, 765 kV from early 2028; capex >$60M; opened July 2026, ramp through 2027; completed [management_projection] <https://www.businesswire.com/news/home/20260730417952/en/>; Yash Highvoltage (India); RIP/RIS plant adding about 6,000 bushings/yr, extension to 550 kV, INR 151 crore preferential issue; capex INR 1.51 billion fund raise; 2025-2026; announced [hypothesis] <https://mercomindia.com/yash-highvoltage-to-raise-₹1-51-billion-preferential-share-issue>; TARIL (India); INR 1,250 crore across three Gujarat plants including bushings (OIP, RIP, RIF up to 800 kV); capex INR 12.5 billion; unknown; announced [hypothesis] <https://mercomindia.com/taril-to-invest-₹12-5-billion-to-manufacture-transformer-components>
6. **Qualification and lead times**: Utility and transformer-OEM qualification: type tests (dielectric, thermal, seismic) to IEC 60137 / IEEE C57.19.00 and OEM design approvals (general industry practice, not sourced here). Each voltage class is qualified separately and UHV classes take longest. Chinese UHV dry bushings only entered project use in 2026 after import dependence.; lead time 765 kV bushing delivery more than 15-18 months (GE Vernova T&D India); Trench CEO interview mentions two-year bushing lead times (snippet only). First 765 kV deliveries from Trench Charlotte not until early 2028. [hypothesis] <https://powerpeakdigest.com/765kv-bushing-supply-delays-ge-vernova/>
7. **Substitutes**: Switch from OIP to RIP/RIS dry bushings (no oil, fire safe): Partial and under way; the dry type is the growth segment (Yash order mix 82-85% RIP) but it needs separate qualification and the same resin-paper and housing inputs. [hypothesis]; Another qualified bushing vendor: Few vendors are qualified at 420-800 kV; Hitachi Energy, Trench, and to a lesser degree Chinese and Indian makers. Low near-term feasibility. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE Vernova India cannot source 765 kV bushings domestically and imports them, with lead times beyond 15-18 months holding up 765 kV deliveries [hypothesis] <https://powerpeakdigest.com/765kv-bushing-supply-delays-ge-vernova/>; Shortage: Overall power transformer lead times of up to 4 years in the US; Wood Mackenzie 128 weeks average for power transformers and 144 weeks for GSUs (transformer, not bushing specific) [hypothesis] <https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market/>; Pricing: No bushing price increase data found. UHV bushings described as high price and long delivery in China (import dependent). [hypothesis] <https://www.stdaily.com/web/gdxw/2026-03/23/content_490574.html>
9. **Inputs (suppliers to the makers)**: Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (material; constrained: unknown); Porcelain and silicone-composite housings for bushings (component; constrained: unknown); Aluminium and copper conductor tubes and flanges (raw_material; constrained: no; terminal: Commodity metal and generic machining.)
10. **Expansion equipment**: UHV impulse/dielectric test and impregnation-curing equipment (equipment; constrained: unknown)

### L2 Transformer board, pressboard and insulation paper (cellulose) (`insulation-board`)

Claims by class: hypothesis 12, unknown 1 | priority medium

1. **Product**: High-density transformerboard (calendered/precompressed pressboard, roughly 0.5-8 mm sheets and thick laminated blocks), thin kraft insulating paper (plain and crepe) and moulded pressboard parts, made from low-conductivity unbleached sulphate (kraft) wood pulp to IEC 60641 / IEC 60554 style standards (low ash, low conductivity of water extract, controlled density and oil impregnability).
2. **Demand growth to 2030**: Roughly follows power-transformer output; strong growth likely as transformer makers announce large expansions. No reliable figure found. (Derived from transformer build-out; market-report figures not opened and not relied on.) [hypothesis] <https://www.mckinsey.com/industries/electric-power-and-natural-gas/our-insights/the-transformer-supercycle-why-demand-is-outrunning-supply>
3. [note kept private]
4. **Capacity**: Unknown. No maker publishes tonnage; global transformer board capacity not found. (SEC full-text search returned no relevant filers; no web source gave figures.) [unknown]
5. **Capacity expansions**: Hitachi Energy (TSE:6501); New transformer pressboard and laminates plant, London, Ontario, Canada (reported CAD$479m); adds unknown; capex CAD 479m (reported); completion reportedly 2028; announced [hypothesis] <https://www.credenceresearch.com/news/hitachi-energy-transformer-pressboard-plant-london-ontario>; Hitachi Energy (TSE:6501); Doubling pressboard capacity at Mysore, India, and upgrade for 765 kV; adds 2x existing (not quantified); capex unknown; announced Aug 2025; announced [hypothesis] <https://www.hitachienergy.com/news-and-events/features/2025/08/hitachi-energy-s-mysore-factory-in-india-will-expand-production-while-entering-a-new-chapter-in-sustainability>; Weidmann Electrical Technology (private); New transformerboard facility in China; adds unknown; capex over 220 m (currency unconfirmed); completion second half 2026 per search summary; under_construction [hypothesis] <https://transformer-magazine.com/news/weidmann-to-invests-over-220-m-in-new-transformerboard-facility-in-china/>; Weidmann Electrical Technology (private); Major expansion of US transformerboard production; insulation component sites in US and Mexico; adds unknown; capex unknown; unknown; announced [hypothesis] <https://www.ipwonline.de/En/News/35257>; Delfort Group (private, Austria); New pressboard machine to widen insulation portfolio for the transformer industry; adds unknown; capex unknown; unknown; announced [hypothesis] <https://delfortgroup.com/?p=54061>
6. **Qualification and lead times**: Pressboard must pass dielectric strength, ash and conductivity, density/compressibility, oil absorption and thermal ageing tests, and each transformer OEM audits the plant and runs trial builds. High-density pressboard needs long qualification (map record). Roughly 1-3 years for a new supplier at an OEM (hypothesis).; lead time Building a new pressboard line: roughly 2-3 years (Hitachi Ontario reportedly targets 2028, hypothesis). [hypothesis] <https://www.credenceresearch.com/news/hitachi-energy-transformer-pressboard-plant-london-ontario>
7. **Substitutes**: Aramid paper (DuPont Nomex, Chinese aramid paper) for dry-type and high-temperature units: Works but costs several times more per area; used in dry-type, traction and some hybrid designs, not mainstream for large oil-filled transformers. [hypothesis]; Synthetic films/laminates and glass-epoxy parts for some spacers and structural pieces: Partial, structural parts only; cellulose remains the oil-compatible default for winding insulation. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US transformer lead times reach up to four years and buyers scramble for imports and slots, pulling through insulation demand; insulation itself is not documented as the binding constraint. [hypothesis] <https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market-faces-severe-supply-constraints-as-lead-times-extend-to-four-years/>; Shortage: Hitachi Energy says high-quality insulation is scarce in India, motivating pressboard doubling at Mysore (search summary). [hypothesis] <https://www.hitachienergy.com/news-and-events/features/2025/08/hitachi-energy-s-mysore-factory-in-india-will-expand-production-while-entering-a-new-chapter-in-sustainability>; Pricing: No price increase or allocation evidence found for pressboard itself; moderate pricing power plausible given few qualified sources. [hypothesis] <https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/>
9. **Inputs (suppliers to the makers)**: Low-conductivity softwood sulphate (kraft) pulp (raw_material; constrained: unknown; terminal: Raw material)
10. **Expansion equipment**: Pressboard and board-forming machines (multi-cylinder formers, hot presses, calendars) (equipment; constrained: unknown)

### L2 On-load tap changers and de-energized tap changers for power transformers (`oltc`)

Claims by class: verified 2, hypothesis 10 | priority high

1. **Product**: Diverter-switch/selector-switch OLTCs (oil-immersed or vacuum-interrupter type; in-tank and compartment types; roughly 10-72.5 kV class up to EHV 800 kV+ transformers, rated currents to ~3,500 A), plus de-energized (off-circuit) tap switches, with motor-drive units and control; vacuum OLTCs use vacuum interrupters as the switching element.
2. **Demand growth to 2030**: Unknown in units. Market-research estimates put the OLTC equipment market at about USD 0.88bn (2025) to 0.91bn (2026); vacuum type forecast +6.2% CAGR to 2031. Demand tracks power-transformer orders, which are growing on grid and data center load. (Mordor Intelligence snippet via web search (not opened); paywalled report listings only. No primary-source unit forecast found.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/on-load-tap-changer-equipment-market>
3. [note kept private]
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Transformer OEMs type-test OLTCs together with the transformer design (IEC 60214-1 / IEEE C57.131); utilities often specify approved OLTC brands; reliability record (millions of operations, field history) favours incumbents. Typical qualification duration not found.; lead time Reinhausen claims 10-16 week OLTC delivery (company marketing, 'only 16 weeks'); third-party estimate 65-90 weeks for vacuum OLTCs in NA/EU through 2027 (single unverified source). Conflicting; unresolved. [hypothesis] <https://www.reinhausen.com/newsroom/news/ready-when-you-are-only-16-weeks-delivery-time-for-oltcs-made-by-reinhausen>
7. **Substitutes**: Off-circuit (de-energized) tap switches or fixed taps for distribution units: Partial: fine for distribution/dry-type where voltage regulation under load is not needed; not for grid power transformers and regulating GSUs. [hypothesis]; Alternative OLTC brands (Hitachi Energy, Huaming, Elprom, Hyosung, Easun, CGL etc.): Possible but each needs transformer-design integration and type testing; share is concentrated. [hypothesis]; Power-electronic/solid-state or thyristor-assisted tap changers, separate voltage regulators: Niche; not at power-transformer scale today. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Vacuum interrupters for vacuum-type OLTCs (component; constrained: unknown); Copper-chromium contact material and ceramic envelopes for interrupters (material; constrained: unknown); Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) (component; constrained: unknown)
10. **Expansion equipment**: Endurance, dielectric and mechanical test rigs for OLTCs (equipment; constrained: unknown)

### L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) (`tank-cooling`)

Claims by class: verified 1, hypothesis 11 | priority medium

1. **Product**: Welded carbon-steel transformer tank (plate typically 6-25 mm, larger units thicker, with reinforcing ribs, jacking pads and bushing turrets rated for full vacuum and overpressure), tank covers, conservators, and radiators (pressed-steel panel type, typically 1-1.5 mm sheet, or corrugated fins) with butterfly valves; shipped painted, leak-tested, sometimes with transport-gas fill.
2. **Demand growth to 2030**: Follows transformer output; industry expects a large capacity expansion wave 2026-2028. No tank-specific forecast found. (Derived from transformer capacity growth reported in press; tank/radiator volumes scale roughly one-for-one with transformer units.) [hypothesis] <https://www.pv-magazine.com/2026/02/27/global-energy-transition-hits-a-hardware-bottleneck/>
3. [note kept private]
4. **Capacity**: Unknown. Global transformer capacity about 4,700 GVA (2025, per press snippet) implies tank demand in the hundreds of thousands of tonnes of steel per year; no tank-specific total found. (Not found in SEC or web searches.) [hypothesis] <https://www.pv-magazine.com/2026/02/27/global-energy-transition-hits-a-hardware-bottleneck/>
5. **Capacity expansions**: Ares Group (private); Expanded transformer tank plant in Turkey (tank line commissioned 2025, initial 300 t/month, being expanded); second tank plant for medium and large transformers under investment in Serbia; adds 300 t/month initial (Turkey); capex unknown; 2025-2026; under_construction [hypothesis] <https://transformer-technology.com/article-hub/ares-tank-factory-transformer-fans-for-usa/>; Hi-Tech Radiators (India); Investing in capacity and capability enhancements across radiator and tank business; adds unknown; capex unknown; 2025-2026; announced [hypothesis] <https://www.tndindia.com/the-years-ahead-look-very-promising-for-hi-tech-radiators/>; Atlanta Electricals (India); Robotics-led tank and radiator facility; expansion funded from internal accruals; adds unknown; capex unknown; 2025-2026; announced [hypothesis] <https://www.tndindia.com/?p=37880>
6. **Qualification and lead times**: Customer qualification of welding procedures (WPS/PQR to ASME IX or EN ISO 15614), welder certification, vacuum-withstand and leak testing per IEEE C57/IEC 60076 drawings, painting and corrosion class audits; independents typically qualify via OEM supplier audit. Pressure/vacuum design rests with the transformer OEM.; lead time Hypothesis: weeks to a few months once drawings are released; steel plate and skilled labour set pace. Not verified. [hypothesis]
7. **Substitutes**: Corrugated-fin tanks (self-cooling, no separate radiators) for distribution transformers: Established for small units; not applicable to large power transformers [hypothesis]; Panel vs corrugated vs forced-oil/water coolers (OFAF, ODAF) and external coolers: Design choice that shifts content between radiators and fans/pumps; practical [hypothesis]; Dry-type (cast resin) transformers with no tank: Used for indoor/data-center medium-voltage units; limited at high voltage and large ratings [hypothesis]; Stainless or aluminium tanks: Niche (corrosive environments), costlier [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Utilities report transformer shortages and steel procurement difficulties (end-product, not tank-specific). [verified] <https://www.sec.gov/Archives/edgar/data/1130310/000113031026000008/cnp-20251231.htm>; Shortage: No tank- or radiator-specific price increase, allocation or prepayment evidence found. [hypothesis] <https://powermag.com/transformers-in-2026-shortage-scramble-or-self-inflicted-crisis/>
9. **Inputs (suppliers to the makers)**: Carbon steel plate and sheet for tanks and radiators (material; constrained: no; terminal: Commodity steel); Certified welders (service; constrained: yes; terminal: Labour)
10. **Expansion equipment**: Plate cutting, bending and robotic welding lines; shot blasting and paint lines; stress-relief furnaces (equipment; constrained: unknown); Radiator panel pressing and seam-welding machines (equipment; constrained: unknown; terminal: Niche equipment, no evidence found)

### L2 Vacuum interrupters and vacuum circuit breaker poles (`vac-interrupter`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Sealed vacuum interrupter bottles: metallized alumina ceramic envelope, CuCr contacts, stainless bellows, copper/steel shields, getter. OLTC-grade duty is low current (about 400 A) and high step voltage (about 1,500 V, per Reinhausen VACUTAP VI pages) but needs very high endurance (Reinhausen cites a 600,000-operation interrupter exchange module). That is a different duty from MV circuit-breaker interrupters (12-40.5 kV, 25-63 kA).
2. **Demand growth to 2030**: Unknown for OLTC-grade interrupters. Only generic vacuum interrupter market-size figures were found (about USD 3.28B in 2025 per one report). SF6-free switchgear is a second driver, and Meidensha said in 2025 that US SF6-free VCB sales are rising. (Paid market-research snippets from different publishers. No OLTC-specific unit forecast found. A top-5 vendor share of about 46% of revenue was reported (hypothesis).) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/vacuum-interrupter-market.asp>
3. **Makers**: 10 makers: 7 keep_flagged, 3 not_checked; listed: Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) (SSE:600379), Meidensha Corporation (TSE:6508), Chengdu Xuguang Electronics (旭光电子) (SSE:600353), Eaton Corporation plc (NYSE:ETN), Siemens AG (XETRA:SIE), ABB Ltd (SIX:ABBN)
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: OLTC makers (Reinhausen, Hitachi Energy, Eaton/Cooper, and others) must qualify the interrupter on electrical endurance (hundreds of thousands of operations), contact resistance and leak rate. Interrupter design is tied to each OLTC design, so this is a long qualification that tends to favour captive supply. Not verified from primary sources.; lead time Unknown [hypothesis] <https://www.reinhausen.com/productdetail/on-load-tap-changers/vacutap-vi>
7. **Substitutes**: Resistor-type or reactor-type oil-immersed diverter switches (conventional OLTC): High. This is the incumbent for most large transformers and needs no interrupter, but it needs oil maintenance and it is losing share to vacuum designs. [hypothesis]; Thyristor or hybrid solid-state OLTC: Low to medium. Niche or developmental. [hypothesis]; De-energized tap changers, or no tap-changing at the transformer: Partial. Only fits fixed-ratio applications. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No explicit vacuum interrupter shortage, allocation or price-increase evidence found. SEC full-text search returned zero hits for 'vacuum interrupter(s)' and 'tap changer(s)' in 10-K, 20-F, 10-Q, 8-K and 6-K filings over the past 3 years, so this is an unlisted, non-US market. Constraint is inferred from the few makers and from captive supply. (2026-12-04) [hypothesis] <https://www.reinhausen.com/productdetail/on-load-tap-changers/vacutap-vi>
9. **Inputs (suppliers to the makers)**: CuCr (copper-chromium) contact material and contact discs (material; constrained: unknown); Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (component; constrained: unknown); Stainless steel welded or hydroformed metal bellows (component; constrained: unknown); OFHC copper, stainless sheet and shield stock (raw_material; constrained: no; terminal: Commodity metal)
10. **Expansion equipment**: Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems (equipment; constrained: unknown)

### L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) (`winding-wire`)

Claims by class: management_projection 2, hypothesis 8 | priority medium

1. **Product**: Rectangular (flat) and round enamelled copper magnet wire, paper-insulated copper conductor (single and multi-strand) and continuously transposed conductor/cable (CTC: 5-80+ enamelled flat strands, individually insulated, transposed in a bundle and wrapped in paper or epoxy-bonded). Oxygen-free/high-conductivity copper (ETP/OFC, often 99.99%), IEC 60317/60317-xx and IEC 60137 transformer-grade, thermal class 105-200C (enamel; thermally upgraded kraft paper for oil-filled), with tight dimensional tolerance and corner radius, and for EHV units sometimes epoxy-bonded or work-hardened (higher-yield) copper for short-circuit strength.
2. **Demand growth to 2030**: Roughly tracks power-transformer and distribution-transformer output, which industry sources describe as growing at high single to low double digits per year through 2030; no wire-specific forecast found (about 1.5x-2x by 2030 is my hypothesis). (Derived from transformer-demand reporting (Hitachi Energy $6bn capacity programme, US transformer plant expansions) and Chinese brokers noting rising overseas transformer orders; CTC-specific demand not published in sources I could open.) [hypothesis] <https://www.industrialinfo.com/news/article/strong-electrical-transformer-demand-drives-us-manufacturing-projects--364208>
3. [note kept private]
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Transformer OEMs qualify wire and CTC by supplier audit, enamel and paper insulation tests (breakdown voltage, adhesion, flexibility, thermal class), dimensional and strand-transposition checks and, for EHV units, short-circuit withstand performance in finished transformers. Large utilities and OEMs (Hitachi Energy, Siemens Energy, GE Vernova/Prolec) keep approved-vendor lists. Chinese UHV makers qualify domestically first.; lead time Hypothesis: 6-24 months to be approved at a new OEM; delivery of CTC typically weeks to a few months (not found). [hypothesis]
7. **Substitutes**: Aluminium strip/foil or wire windings (common in distribution and dry-type transformers): Feasible and widely used in distribution and small units; needs larger coil volume, so limited in large power and space-constrained data-centre transformers. Cuts exposure to copper price. [hypothesis]; Aluminium CTC: Niche; some makers offer it but EHV transformer designers mostly specify copper. [hypothesis]; Plain paper-insulated or enamelled solid rectangular wire instead of CTC: Possible at lower ratings; at large-unit current levels eddy losses and hotspots rise, so not a real substitute for GSU/EHV units. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Copper conductor (bar, rod, busbar stock) (material; constrained: unknown); High-purity copper cathode / rod (raw_material; constrained: unknown; terminal: Commodity metal); Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper (chemical; constrained: unknown)
10. **Expansion equipment**: Flat wire rolling/drawing, enamelling ovens and CTC transposing machines (equipment; constrained: unknown)

### L3 Amorphous metal ribbon (iron-based, e.g. Metglas) (`amorphous`)

Claims by class: verified 3, management_projection 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: Fe-based amorphous alloy ribbon (Fe-Si-B, e.g. Metglas 2605SA1 / HB1 grades), roughly 142-213 mm wide (wider for large cores) and about 22-25 um thick, cast by planar-flow casting, supplied on reels and then wound or cut into transformer cores and annealed.
2. **Demand growth to 2030**: Unquantified. Rising distribution-transformer demand, plus the US DOE efficiency rule, which Forgent says will require amorphous steel in part of its transformer products. Only paid market reports give figures, and I did not use them. (Forgent FY2026 10-K quote; the Proterial India plant sized for about 30,000 t/yr indicates a large expansion (management plan).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: Qingdao Yunlu Advanced Materials Technology Co. (Shanghai STAR:688190), Advanced Technology & Materials Co. (AT&M, Antai Technology) (Shenzhen:000969)
4. **Capacity**: Unknown in total. Only figure found: Proterial's new Sri City, India plant is to start at about 30,000 t/yr (management plan). Maker-level capacity for existing plants was not found. (Web search snippet only; no filing or release was opened.) [unknown] <https://machinist.in/2026/03/proterial-to-establish-amorphous-electrical-steel-plant-in-andhra-pradesh/>
5. **Capacity expansions**: Proterial, Ltd. (Metglas); New amorphous ribbon plant at Sri City, Andhra Pradesh, India; adds about 30,000 t/yr at start; capex $77-80m phase 1, then $155-160m more (planned); Construction Jan 2026, operation Oct 2026 per plan; I did not confirm the start; under_construction [management_projection] <https://machinist.in/2026/03/proterial-to-establish-amorphous-electrical-steel-plant-in-andhra-pradesh/>
6. **Qualification and lead times**: Transformer makers must redesign cores and cutting and winding processes, because the ribbon is thin and brittle, and anneal the cores in a magnetic field. The core-loss grade is verified in customer type tests and efficiency compliance (US DOE 2016 rule, and the proposed tighter standard). A utility or OEM typically qualifies a ribbon supplier through test units. I did not find the published lead time.; lead time A paid market report says distribution-class transformer lead times are 12-18 weeks (hypothesis). Casters take many months to commission. [hypothesis] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
7. **Substitutes**: Grain-oriented electrical steel (Hi-B, domain-refined), the default core material: High and universal today. It carries higher no-load loss, but supply is larger and cheaper, and it is what most transformers use. [verified]; Nanocrystalline ribbon (e.g. Vacuumschmelze, Proterial Finemet), suited to high-frequency cores: Not a substitute at 50/60 Hz in volume, since it is costlier and used in small cores and electronics. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Amorphous steel is priced significantly higher than GOES, so it is a premium, constrained material (the map notes few casters). [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>; Shortage: A market report expects ribbon capacity limits to keep lead times at 12-18 weeks until expansions ease them around 2028-2030. Paid report and unverified. [hypothesis] <https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Amorphous-Metal-Ribbon-Transformer-40364538>; Pricing: Premium over GOES; Proterial is the dominant ex-China supplier (hypothesis from knowledge). [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
9. **Inputs (suppliers to the makers)**: Alloy feedstock: high-purity iron, ferroboron, silicon (raw_material; constrained: unknown; terminal: Raw materials)
10. **Expansion equipment**: Planar-flow melt-spinning casting lines (equipment; constrained: yes); Magnetic-field annealing furnaces for amorphous cores (equipment; constrained: unknown)

### L3 Porcelain and silicone-composite housings for bushings (`bushing-housings`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Hollow porcelain (electrical porcelain or high-alumina) or glass-fibre-epoxy tube with HTV/LSR silicone sheds, sized from 12 kV to 800-1100 kV bushings, creepage matched to pollution class, tested to IEC 60137, IEEE C57.19.00 and IEC 62217 (composite).
2. **Demand growth to 2030**: Not quantified; follows HV bushing and large transformer demand. A market report cites about 6.9% CAGR for composite insulators to 2031. (Industry-report snippet from a single web search; not opened.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/industrial-insulator-market>
3. **Makers**: 13 makers: 9 keep_flagged, 4 not_checked; listed: NGK Insulators (TSE:5333), Hubbell Inc (NYSE:HUBB), Jiangsu Shemar Electric (SSE:603530), Dalian Insulator Group (SZSE:002606), China XD Electric (SSE:601179), Pinggao Electric (SSE:600312)
4. **Capacity**: Unknown (No maker capacity found in SEC filings or search snippets.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Bushing makers qualify housings by type tests (dielectric, pollution, mechanical cantilever, pressure) per IEC 60137 / IEEE C57.19.00; composite adds IEC 62217 tracking/erosion and ageing tests; utilities add own approval. Lead time 6-18 months (hypothesis).; lead time Not verified; kiln scheduling for large porcelain is long. [hypothesis]
7. **Substitutes**: Silicone-rubber composite housing replacing porcelain: High for new bushings up to UHV; already widely used in China and growing elsewhere. [hypothesis]; Gas-insulated (SF6/clean-air) or cable-terminated connections avoiding air bushings: Limited to GIS-connected transformers. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity alumina powder (material; constrained: unknown); Kaolin, ball clay, feldspar and quartz (raw_material; constrained: no; terminal: Commodity minerals); HTV/LSR silicone rubber for insulator sheds (material; constrained: unknown); Glass-fibre epoxy hollow tubes (component; constrained: unknown)
10. **Expansion equipment**: Isostatic/dry presses, large tunnel and shuttle kilns (equipment; constrained: unknown)

### L3 UHV impulse/dielectric test and impregnation-curing equipment (`bushing-test-labs`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: (a) Multi-stage Marx-type impulse generators from about 1,200 kV to 3,000 kV with dividers, chopping gaps and digital measuring systems to IEC 60060 and IEC 60137. (b) AC resonant or cascade test sets with partial-discharge measurement for 400-800 kV bushings. (c) Heated vacuum impregnation vessels and curing ovens with vacuum pumps, degassing and resin-feed systems, sized for bushing cores several metres long.
2. **Demand growth to 2030**: Unknown for this equipment. It follows capex for EHV bushing and transformer capacity expansion. (No source found.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. Total supplier output and installed test-hall base not found. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Impulse systems must be calibrated to IEC 60060 with traceable dividers. Bushing test labs are often accredited (ISO 17025) or witnessed by customers. Impregnation lines are qualified through the bushing maker's own process validation. Lead time (hypothesis): about 12-18 months for a large impulse system or custom vessel.; lead time about 12-18 months (hypothesis) [hypothesis]
7. **Substitutes**: Rent or outsource test hall time at independent labs (KEMA/DEKRA, CESI, Chinese national labs): Partial. Capacity is scarce for type tests and cannot replace routine production tests. [hypothesis]; Dry (RIS/synthetic) bushing designs that avoid long oil impregnation and curing: Partial. They shorten processing but still need vacuum curing and full impulse and partial-discharge tests. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-voltage capacitors, resistors and measuring dividers for impulse generators (component; constrained: unknown)
10. **Expansion equipment**: Condenser-core winding machines, vacuum impregnation and curing autoclaves (equipment; constrained: unknown)

### L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings (`ceramic-porcelain`)

Claims by class: hypothesis 8 | priority low

1. **Product**: Insulating shells: glazed wet-process electrical porcelain (bushing and apparatus housings, post and disc insulators); 94-96% alumina metallized ceramic envelopes for vacuum interrupters; silicone-rubber sheds moulded over a glass-fibre epoxy tube or rod (composite housings).
2. **Demand growth to 2030**: Not found for this part. An industry report snippet gives about 6.4% CAGR 2025-2030 for porcelain insulators, but two reports give USD 9.87bn and 3.42bn for 2025, so the base is unreliable. (Demand follows HV transformer, bushing and switchgear volumes; no primary source read.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/porcelain-insulators-market>
3. [note kept private]
4. **Capacity**: Unknown globally and by maker. China's Luxi County, Jiangxi, reportedly had 100 electric porcelain enterprises above scale with 9.81bn yuan output in 2025. (State media figure from a search snippet; no tonnage or unit capacity found.) [hypothesis] <https://en.people.cn/n3/2026/0902/c90000-20495112.html>
5. **Capacity expansions**: NGK Insulators; Reported expansion of power transmission ceramic components capacity for Asian and Middle Eastern grid projects; March 2025 (per report); unknown [hypothesis] <https://www.mordorintelligence.com/industry-reports/porcelain-insulators-market>; Luxi County, Jiangxi makers; 5,000-mu industrial park and UHV porcelain insulator mass production begun 2025; 2025-2026; under_construction [hypothesis] <https://en.people.cn/n3/2026/0902/c90000-20495112.html>
6. **Qualification and lead times**: IEC 60137 (bushings), IEC 62217 and 61109 (composite), IEC 60672 (ceramic materials) type and routine tests; customer-specific pressure, cantilever and thermal-shock tests. Vacuum interrupter envelopes also need helium leak tightness and braze-joint qualification by the interrupter maker. Composite insulators carry a field-failure history that makes utilities cautious (hypothesis).; lead time Unknown; new supplier qualification likely 6-24 months (hypothesis) [hypothesis] <https://www.wboc.com/online_features/press_releases/five-reputable-composite-insulator-enterprises-in-china-2026-upgrading-power-grid-insulation-safety-performance/article_cd878231-6290-517e-9f2a-afff469d8d7b.html>
7. **Substitutes**: Silicone-rubber composite housings instead of porcelain for bushings and post insulators: High and already widespread for new bushings and outdoor equipment; some utilities still specify porcelain [hypothesis]; Epoxy or resin-cast bushings and solid-insulated switchgear (no ceramic shell): Medium; works at medium voltage, limited at extra-high voltage [hypothesis]; Glass or polymer-envelope vacuum interrupters: Low to medium; alumina ceramic remains the standard envelope [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity alumina powder (95% Al2O3 body grade) (material; constrained: unknown); HTV silicone rubber compound and glass-fibre epoxy core rods/tubes (material; constrained: no); Kaolin, ball clay, feldspar and quartz (raw_material; constrained: no; terminal: Mined raw minerals)
10. **Expansion equipment**: Presses, sintering kilns and precision grinding (equipment; constrained: unknown)

### L3 Copper and aluminum conductor (bar, rod, busbar stock) (`copper-bar`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Electrolytic tough pitch (C11000) or oxygen-free copper rod and bar, about 100% IACS conductivity; EC-grade aluminum (1350) rod and bar; rectangular busbar profiles, often tinned or silver plated. Typical standards (from knowledge, hypothesis): ASTM B49 rod, B187 bar and busbar, B236 aluminum bar.
2. **Demand growth to 2030**: No quantified 2030 figure verified for this product; sources describe AI/data center and grid buildout as a major copper demand driver. (Web search snippets only, not opened.) [hypothesis] <https://distributionstrategy.com/2026/06/copper-prices-stay-high-as-ai-boom-tight-supplies-reshape-market-for-distributors/>
3. [note kept private]
4. **Capacity**: Unknown; no total or by-maker rod/bar capacity found. (SEC filings give no tonnage for rod or bar for the named makers in search excerpts.) [unknown]
5. **Capacity expansions**: Prysmian (Encore Wire); Considering a second copper rod facility in Texas; announced [hypothesis] <https://cablecommunity.com/?p=25091>
6. **Qualification and lead times**: Material certificates to ASTM/IEC conductivity, purity and temper; plating specs for switchgear contacts. Customers qualify mills through supplier audits. Lead times unknown. [hypothesis]
7. **Substitutes**: Aluminum busbar and aluminum rod windings in place of copper: Established for bus duct and some transformers; needs about 1.5x cross-section, plating for joints, larger enclosures. Partial. [hypothesis]; Copper-clad aluminum: Niche, partial. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Reports of copper tightness and a possible second Prysmian copper rod plant in Texas for data center demand (snippet only). [hypothesis] <https://cablecommunity.com/?p=25091>; Pricing: Copper reached record prices in 2026 (futures about $6.6/lb in May 2026; LME record in January 2026), driven by AI and electrification; the same sources state a refined surplus exists, so shortage is contested. [hypothesis] <https://www.iea.org/commentaries/copper-prices-have-hit-record-highs-but-smelters-face-mounting-strategic-pressures>
9. **Inputs (suppliers to the makers)**: Refined copper cathode (raw_material; constrained: unknown; terminal: Commodity metal); Primary aluminum ingot (EC grade) (raw_material; constrained: unknown; terminal: Commodity metal)
10. **Expansion equipment**: Continuous copper rod casting and rolling lines (Southwire SCR, Contirod type) (equipment; constrained: unknown)
- Import warning: copper-bar.substitutes[0]: no class; treated as hypothesis
- Import warning: copper-bar.substitutes[1]: no class; treated as hypothesis

### L3 Copper-chromium contact material and ceramic envelopes for interrupters (`cu-cr-contact`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: CuCr25-CuCr50 contact discs and cups (often with spiral or axial-magnetic-field slots), vacuum-sintered, infiltrated or arc-melted, low-gas; plus 95% Al2O3 metallized ceramic tubes for brazed vacuum interrupter envelopes.
2. **Demand growth to 2030**: Vacuum interrupter market growth projected at mid-to-high single digit percent a year through 2030 (unverified) (Market-research page snippets only; figures disagree between vendors. One snippet said CuCr held about 64.8% of 2025 vacuum contact material market (USD 616.75 million). Data center MV switchgear and transformer OLTC demand is the driver. Not read from a primary source.) [hypothesis] <https://pmarketresearch.com/worldwide-copper-chromium-contact-cucr-contact-market-research>
3. [note kept private]
4. **Capacity**: Unknown (No capacity figures found for CuCr contact material or metallized ceramic envelopes; not stated by any source reached.) [unknown]
5. **Capacity expansions**: ABB; Investing USD 22 million at Nashik, India including expansion of its vacuum interrupter factory (an interrupter plant, not a CuCr producer); announced [hypothesis] <https://pmarketresearch.com/worldwide-copper-chromium-contact-cucr-contact-market-research>
6. **Qualification and lead times**: Contacts must meet interrupter makers' specs on chromium content and grain size, oxygen and gas content, porosity and conductivity; the finished interrupter must pass type tests (short-circuit, dielectric, mechanical endurance) at the switchgear or transformer maker, and ceramic lots must hold vacuum for 20+ years. A new contact or envelope supplier typically needs an interrupter redesign check and re-testing. Lead time not found.; lead time Unknown [hypothesis]
7. **Substitutes**: Copper-tungsten or other contact alloys (e.g. CuCr with additives such as Te, Bi for low chopping): Niche; CuCr dominates MV vacuum switching [hypothesis]; SF6 or air or solid-dielectric switching instead of vacuum: Possible in MV switchgear but regulation (EU F-gas phase-out) is pushing toward vacuum, not away [hypothesis]; Glass or other envelope materials instead of alumina: Used by some older designs; ceramic is standard [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr (raw_material; constrained: unknown); Oxygen-free copper powder/billet (raw_material; constrained: no; terminal: Commodity metal); Metallized alumina ceramic insulator envelopes (component; constrained: unknown); High-purity alumina powder (95% Al2O3 body grade) (raw_material; constrained: no; terminal: Commodity ceramic powder)
10. **Expansion equipment**: Vacuum sintering/infiltration and vacuum arc melting furnaces (equipment; constrained: unknown); Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (equipment; constrained: unknown)

### L3 CuCr (copper-chromium) contact material and contact discs (`cucr-contact`)

Claims by class: management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: CuCr contact discs/cups (typically Cr 25-50 wt%, e.g. CuCr25/CuCr50) for vacuum interrupters, made by powder metallurgy (sintering/infiltration) or vacuum arc/induction melting; low-gas, high-purity, controlled Cr particle size; delivered as machined discs or cup/spiral-slot contacts (1-245 kV VCBs, vacuum-type OLTC interrupters).
2. **Demand growth to 2030**: Not found as tonnes or units. Only a promotional market-report snippet: global CuCr contact market USD 1.45bn (2025) to USD 2.65bn (2034), 6.5% CAGR. Demand tracks vacuum interrupter volumes, which are rising with SF6-free MV switchgear. (Single promotional report summary seen in a search snippet; not opened, not a primary source.) [hypothesis] <https://social.cigar-cloud.com/blogs/80114/Global-Copper-Chromium-CuCr-Contact-Material-for-Medium-Voltage-Vacuum>
3. [note kept private]
4. [note kept private]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Interrupter makers qualify contact material per type via interrupting-capability, chopping-current, dielectric and life tests (IEC 62271-100). Gas content, Cr particle size and density control are critical. Full chain control (in-house CuCr) is common at ABB-type integrated makers and at Baoguang.; lead time Not found; type-test cycles typically many months (hypothesis). [hypothesis] <https://www.abb.com/global/en/areas/electrification/medium-voltage/grid-components/core-components/vacuum-interrupters-poles>
7. **Substitutes**: CuW (copper-tungsten) contacts for HV and OLTC duty: Used in higher-voltage and some tap-changer contacts; Sirui makes both CuCr and CuW. Partial substitute, not for general MV VCB. [hypothesis]; Other Cu-based (CuCrZr, CuCr with Te/Bi additives): Niche or older; CuCr remains standard [hypothesis]; SF6 or air interrupters (avoid vacuum): Contradicts SF6-free trend; not a real substitute [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr (material; constrained: unknown); Oxygen-free copper powder/billet (raw_material; constrained: no; terminal: Commodity metal covered by copper-bar node)
10. **Expansion equipment**: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces (equipment; constrained: unknown); Precision machining and contact-disc finishing (process; constrained: no; terminal: Generic machining)
- Import warning: cucr-contact.substitutes[0]: no class; treated as hypothesis
- Import warning: cucr-contact.substitutes[1]: no class; treated as hypothesis
- Import warning: cucr-contact.substitutes[2]: no class; treated as hypothesis

### L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades (`goes`)

Claims by class: verified 4, hypothesis 11 | priority high

1. **Product**: Cold-rolled silicon steel (about 3% Si) with Goss texture, coated, 0.18-0.35 mm strip. Conventional CGO, high-permeability Hi-B, and laser or mechanically domain-refined Hi-B grades for large power and distribution transformer cores. Supplied as slit coil.
2. [note kept private]
3. [note kept private]
4. **Capacity**: China: about 4.08 Mt effective capacity (Mysteel) or about 4.51 Mt (SMM and Zhiyan) at end 2025; 2025 output 3.45 Mt; 2026 forecast about 4.9 Mt, about 80% Hi-B; more than 2 Mt more awaiting commissioning 2026-2030. Rest of world total not found. JFE and JSW India target 350 kt/yr. (China figures come from industry-report snippets (SMM, Mysteel, Zhiyan) that I could not open. Non-China capacity by maker was not found in a primary source. Cleveland-Cliffs is the only US maker (secondary reports).) [hypothesis] <https://news.metal.com/newscontent/103781937-SMM-Silicon-Steel-In-Depth---Capacity-Chapter-Silicon-Steel-Landscape-Undergoes-Dramatic-Changes-High-End-Surges-Low-End>
5. [note kept private]
6. **Qualification and lead times**: Transformer OEMs and utilities qualify grade, core-loss guarantee (W17/50) and supplier by supplier. Loss guarantees tie to DOE 2027 efficiency rules in the US. Domain refinement (laser scribing) and tight thickness and coating consistency are required for the lowest-loss grades. Time to qualify a new mill's grade was not found in a primary source.; lead time Unknown. Cliffs Butler expansion completion reported as early 2028 (DOE timetable 2029); US Steel Big River GOES line mass production after 2028 (Japanese press); JFE/JSW India full output FY2027 (Vijayanagar), Nashik by FY2030. [hypothesis] <https://www.utilitydive.com/news/cleveland-cliffs-confirms-150-million-electric-transformer-weirton-plant/723363/>
7. **Substitutes**: Amorphous metal ribbon (Metglas, Hitachi Metals/Proterial, Chinese makers) for distribution transformer cores: Real but limited: Forgent 10-K says new standards will force amorphous in part of its range, at a significantly higher price and needing design and process changes. Not a substitute for large power transformers. [verified]; Non-oriented electrical steel (NOES): Poor for transformers: higher core loss. Suitable for motors and generators only. [hypothesis]; Lower grade CGO instead of Hi-B domain-refined: Possible only where efficiency rules allow. Raises losses and weight. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US transformer shortage cited in a Presidential proclamation quoted in the US Steel 10-K: transformers are in short supply and distribution transformers are critical to the grid; steel derivative tariffs were extended to certain transformers. (2025-01-31) [verified] <https://www.sec.gov/Archives/edgar/data/1163302/000116330225000018/x-20241231.htm>; Shortage: Mexico agreed to a strict monitoring regime for exports of GOES-containing products into the US (USTR), per Antero Midstream 10-K trade-policy text. (2025-02-12) [verified] <https://www.sec.gov/Archives/edgar/data/1623925/000155837025000862/am-20241231x10k.htm>; Pricing: Mixed picture. Ex-China CRGO price held firm in H1 2026 due to transformer-maker constraints (Procurement Resource, unverified). China CRGO ex-works East China about 1,548-1,608 USD/t in Sept (year unconfirmed, likely 2026), down from 1,636-1,725 two weeks earlier (Fastmarkets). Low-end Chinese grades in oversupply; high-end tight. (2026) [hypothesis] <https://www.procurementresource.com/resource-center/grain-oriented-electrical-steel-price-trends>; Pricing: EU makers lack pricing power: thyssenkrupp Electrical Steel cut production at Gelsenkirchen and Isbergues because imports from Asia surged; European Commission opened a GOES safeguard investigation. (2026-03) [hypothesis] <https://www.thyssenkrupp-steel.com/en/newsroom/press-releases/thyssenkrupp-electrical-steel-extends-production-cuts-at-its-isbergues-site-in-france.html>
9. **Inputs (suppliers to the makers)**: Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands (material; constrained: no); High-purity MgO annealing separator and insulating coating chemicals (chemical; constrained: unknown); Ferrosilicon, pig iron/scrap, electricity (raw_material; constrained: no; terminal: yes)
10. **Expansion equipment**: High-temperature box annealing, decarburization and coating line furnaces for GOES (equipment; constrained: unknown); Laser domain-refinement (scribing) systems for Hi-B GOES (equipment; constrained: unknown); Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel (equipment; constrained: unknown)

### L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters (`insulating-fluid`)

Claims by class: hypothesis 8 | priority medium

1. **Product**: Transformer-grade insulating liquid: mineral oil (IEC 60296 / ASTM D3487), natural ester (ASTM D6871), synthetic ester (IEC 61099); bulk, drum or IBC, dried and degassed.
2. **Demand growth to 2030**: Not quantified. Direction up with transformer build-out and rising ester share; no volume forecast found. (Only market-research snippets and the IEA data-center electricity projection (about 945 TWh by 2030) were found; no fluid volume forecast.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown. Calumet's Smackover refinery capacity is not stated; Martin Midstream's Smackover naphthenic lubricants refinery is 7,700 bbl/day (all products, not only transformer oil). (Martin Midstream 10-K for FY2025 states the 7,700 bpd figure for the refinery overall.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1176334/000117633426000012/mmlp-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Fluid must meet IEC/ASTM specs; transformer makers and utilities approve fluids for their designs, and esters need design checks (viscosity, aging). Lead time not found. [hypothesis]
7. **Substitutes**: Natural or synthetic ester instead of mineral oil: Proven and growing for data centers and urban sites; costlier, and relies on vegetable oil. [hypothesis]; Dry-type transformers (no fluid): Feasible at medium voltage and indoor; not at high voltage or very large ratings. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Few refineries worldwide can make specification-grade transformer oil, causing periodic shortages. [hypothesis] <https://nynas.com/en/news/newslist/safe-supply-of-transformer-fluids-at-a-time-of-insecurity/>; Pricing: Ergon and Calumet reportedly raised naphthenic prices in March 2026 and buyers increased orders at Nynas in Q2 2026 amid tight supply. (2026) [hypothesis] <https://www.futuremarketinsights.com/competitive-analysis/transformer-oil-market>
9. **Inputs (suppliers to the makers)**: Naphthenic base oil (special crude and hydrotreating) (material; constrained: yes); High-oleic soybean/rapeseed oil for natural ester (raw_material; constrained: unknown; terminal: Agricultural commodity)
10. **Expansion equipment**: Hydrotreating/hydrofinishing refinery units (equipment; constrained: unknown)
- Import warning: insulating-fluid.substitutes[0]: no class; treated as hypothesis
- Import warning: insulating-fluid.substitutes[1]: no class; treated as hypothesis

### L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) (`metallized-alumina-envelope`)

Claims by class: hypothesis 9, unknown 1 | priority medium

1. **Product**: [note kept private]
2. **Demand growth to 2030**: No unit or tonne figure found. Only a market-report figure: global vacuum interrupter market of about USD 3.18bn in 2025 growing about 4.6% CAGR to 2032 (QYResearch via newscast.jp). Ceramic envelope demand follows vacuum interrupter units, plus a shift of MV switchgear to vacuum and SF6-free designs, and OLTC vacuum designs. (Secondary market-research snippet read via search result, not the report. No envelope unit data.) [hypothesis] <https://newscast.jp/smart/news/6138853>
3. [note kept private]
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Hermetic leak rate and metallization peel strength after brazing, dimensional tolerance, withstand voltage, and outgassing control. Interrupter makers qualify each envelope supplier on their own interrupter designs. CUMI describes product approvals from 2008-09 before orders from major global interrupter makers, i.e. multi-year approval. Baoguang says 50+ years of alumina metallization know-how and a vertically integrated chain (powder, forming, sintering, metallization, vacuum brazing).; lead time Customer approval cycle of years (CUMI example, hypothesis). Equipment lead times not found. A market-report snippet of weak authority says alumina envelopes and vacuum brazing furnaces, not copper machining, set lead times. [hypothesis] <https://www.cumi-murugappa.com/ceramics/ic/products/metallised-cylinders-for-vaccum-interrupters/>
7. **Substitutes**: Glass envelopes: Used historically and in niche products; low for modern high-current or high-voltage interrupters. [hypothesis]; Higher-purity or other ceramics (e.g. 99% alumina) and in-house production by interrupter makers: In-house production is already the model for Baoguang and apparently Xuguang; this removes merchant supply rather than substituting the material. [hypothesis]; Non-vacuum technology (SF6, dry air) for switchgear: Reduces envelope need only where vacuum is avoided; the SF6-free trend favors vacuum. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary-source shortage, allocation or price-increase evidence found for ceramic envelopes. A weak-source report claims high-purity alumina adds about 35% to material cost and vacuum sealing limits supplier capacity. [hypothesis] <https://www.industryresearch.biz/zh/market-reports/ceramic-vacuum-interrupter-market-116157>
9. **Inputs (suppliers to the makers)**: High-purity alumina powder (95% Al2O3 body grade) (material; constrained: unknown); Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals (material; constrained: unknown)
10. **Expansion equipment**: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (equipment; constrained: unknown); Isostatic/dry presses, high-temperature sintering kilns, precision grinding (equipment; constrained: unknown)

### L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) (`oltc-precision-machining`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Parts inside an on-load tap changer (OLTC): (a) arcing and main switching contacts, typically copper-tungsten or silver-plated/silver-alloy copper, or copper-chromium for vacuum interrupters; (b) insulating cylinders, tubes and boards of glass-fibre-reinforced epoxy hard-fabric laminate (rated for hot transformer oil, high dielectric strength, low moisture) that carry the selector and diverter switch; (c) precision-machined drive shafts, gears, springs and the energy-storing drive mechanism. Specs are OEM-proprietary (grade, dimensional tolerance, partial-discharge-free insulation, contact wear life of hundreds of thousands of operations).
2. **Demand growth to 2030**: Not found as a standalone figure; follows OLTC and large power transformer demand, which is growing with grid and data centre build. Treat as unknown. (No source found for component-level growth. OLTC demand is addressed in parent node oltc.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. Not disclosed by any maker; no SEC or web evidence found. (Components are mostly captive to OLTC OEMs.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each OEM type-tests its OLTC to IEC 60214-1 (tap-changers) including contact wear, dielectric and mechanical endurance; changing a contact alloy or laminate supplier normally requires re-qualification by the OEM. Lead time for a new supplier is plausibly 6-18 months (hypothesis).; lead time Unknown; hypothesis 6-18 months for supplier qualification [hypothesis]
7. **Substitutes**: Vacuum-interrupter OLTCs (copper-chromium contacts in vacuum bottles) reduce reliance on arcing contacts in oil: Already commercial from Reinhausen (VACUTAP) and Chinese makers; shifts but does not remove the need for precision parts and laminate insulation [hypothesis]; Alternative insulating materials (moulded or composite tubes, pressboard): Possible for lower-rated designs; high-voltage selectors stay with epoxy glass laminate [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Glass-fibre epoxy hard-fabric laminate tubes and boards (material; constrained: unknown); Copper-tungsten and silver-plated copper contact stock (material; constrained: unknown); Oxygen-free copper (raw_material; constrained: unknown; terminal: Commodity raw material)
10. **Expansion equipment**: Precision CNC machining and plating lines (equipment; constrained: unknown; terminal: General industrial equipment)

### L3 Endurance, dielectric and mechanical test rigs for OLTCs (`oltc-test-equipment`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Hot-oil (up to about 115 C) and low-temperature endurance benches cycling the OLTC through at least 500,000 to 1,500,000 operations with drive-torque and timing monitoring, plus high-voltage impulse and power-frequency dielectric test sources and partial-discharge measurement, per IEC 60214-1 type tests.
2. **Demand growth to 2030**: Unknown; derived from OLTC demand, which follows large power transformer demand growth. No figure found for rigs. (No source on rig demand; qualification need scales with new OLTC capacity and entrants.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no rig-count or maker capacity data found (Rigs are mostly bespoke or in-house; not tracked.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Type tests to IEC 60214-1 (mechanical endurance 500k-1.5M operations, hot oil, low temperature, dielectric, short-circuit current switching). Chinese type-test record cites 1,500,000 operations plus 115 C hot-oil test. Rigs themselves need calibration traceability; labs need accreditation.; lead time Unknown; endurance test of ~1M operations takes weeks to months per sample (hypothesis). [hypothesis] <https://m.made-in-china.com/product/on-Load-Tap-Changer-Transformer-Switch-Analyzer-for-Oltc-Monitoring-2033570915.html>
7. **Substitutes**: Use accredited third-party labs (KEMA/DNV, CESI, IPH, XHVRI) instead of owning rigs: High; common practice, but lab slots and time are the cost [hypothesis]; In-house built rigs by the OLTC maker: High; the dominant approach [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Servo drives, heated oil tanks and data acquisition for endurance benches (component; constrained: no; terminal: Generic industrial components)
10. **Expansion equipment**: High-voltage impulse and AC dielectric test sources (equipment; constrained: no)
- Import warning: oltc-test-equipment.substitutes[0]: no class; treated as hypothesis
- Import warning: oltc-test-equipment.substitutes[1]: no class; treated as hypothesis

### L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation (`ri-paper-resin-cores`)

Claims by class: hypothesis 8, unknown 1 | priority medium

1. **Product**: Condenser core materials for HV bushings: (a) crepe paper (RIP) or polyester-based synthetic fabric/mat (RIS) wound with aluminium grading foils, vacuum-impregnated with epoxy; (b) kraft paper for OIP cores (oil-impregnated); (c) bushing-grade cycloaliphatic/anhydride-cured epoxy casting systems. Specification: low partial discharge, low tan delta, void-free impregnation up to 245-800 kV class.
2. **Demand growth to 2030**: Unknown for the material itself. Proxy only: RIP/RIF bushing market USD 1.21bn in 2025 to USD 2.03bn by 2034 (5.9% CAGR); Yash Highvoltage plans +6,000 RIP/RIS bushings/yr (Industry-report snippet and company statement via trade press; neither opened. No tonnage figure for crepe paper or epoxy found.) [hypothesis] <https://www.dri.co.jp/auto/report/oga/260127-rip-and-rif-bushings-market-outlook.html>
3. [note kept private]
4. **Capacity**: unknown (No tonnage or core-unit capacity for crepe paper, foil or bushing epoxy found. Bushing makers mostly make cores in-house (ABB/Hitachi Energy, Trench, Pfiffner/Moser Glaser, GE Vernova, Southwire). Yash Highvoltage currently imports RIP/RIS cores.) [unknown]
5. **Capacity expansions**: Yash Highvoltage (BSE:544310); Greenfield Vadodara bushing plant that will also make RIP/RIS cores in-house, replacing imported cores; RIP bushing range raised from 245 kV to 550 kV; adds about 6,000 RIP/RIS bushings per year; capex unknown; Trial production expected H1 FY27 (by Sept 2026); I could not confirm it started; announced [hypothesis] <https://www.tndindia.com/trial-production-at-yash-highvoltage-transformer-bushing-factory-expected-in-h1fy27/amp/>; GE Vernova; Added RIP and RIS dry bushing lines up to 245 kV at Sesto San Giovanni, Italy; adds unknown; capex unknown; reported March 2026; announced [hypothesis] <https://transformer-technology.com/ge-vernova-expands-manufacturing-facility-in-sesto-san-giovanni-italy/>; CG Power (India); RIP bushing capacity up about 650% over 12 months; adds about 6.5x; capex unknown; 2025-2026; unknown [hypothesis] <https://www.tndindia.com/tag/ris-bushings/>; Southwire (private, US); Charlotte plant makes dry bushings (RIP/RIS) 25-765 kV; adds unknown; capex unknown; 2026; completed [hypothesis] <https://www.renewableenergyworld.com/?p=80798140887>
6. **Qualification and lead times**: Material is qualified inside the bushing type test (IEC 60137 / IEEE C57.19.00: partial discharge, tan delta, thermal stability, impulse). Changing paper or resin grade means requalifying the bushing design, and utilities and transformer OEMs then re-approve it. Lead time not found.; lead time unknown [hypothesis]
7. **Substitutes**: RIS (resin-impregnated synthetic, polyester) in place of crepe paper: Already commercial (Moser Glaser, Hitachi Energy). It removes the hygroscopic paper but still needs epoxy and specialist synthetic substrate. [hypothesis]; OIP (kraft paper plus mineral oil) instead of RIP/RIS: Established and used for the large installed base. It brings oil and fire risk, which dry types avoid, so utilities are moving to dry types. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (material; constrained: unknown); Bushing-grade epoxy resin, hardener and filler casting systems (chemical; constrained: no)
10. **Expansion equipment**: Condenser-core winding machines, vacuum impregnation and curing autoclaves (equipment; constrained: unknown)

### L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) (`sf6-free`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Insulating and arc-quenching gas for switchgear in place of SF6: either a blend of CO2 and oxygen with a small share of a fluorinated additive (fluoronitrile C4-FN or fluoroketone C5-FK), or dry/clean air (nitrogen/oxygen) paired with vacuum interrupters. Electrical grade, tightly controlled moisture and mixture ratio, supplied in cylinders or bulk to switchgear makers.
2. **Demand growth to 2030**: Not quantified. Direction is strong growth as EU F-gas rules phase out SF6 in new MV switchgear and utilities adopt SF6-free GIS. (ABB states its dry-air 24 kV products meet EU 2024/573; no sourced volume forecast found.) [hypothesis] <https://www.abb.com/global/en/areas/electrification/medium-voltage/switchgear/sf6-free>
3. [note kept private]
4. **Capacity**: Unknown. No sourced capacity figures for fluoronitrile/fluoroketone gas or for SF6-free switchgear. (Not found within search budget) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Gas mixtures are qualified as part of each OEM's type-tested switchgear (IEC 62271 type tests, dielectric and arc tests, long-term leakage and by-product checks), so a new additive source needs re-qualification per product line. Dry-air designs need new type tests but no chemical supplier. Lead time: hypothesis, 1-3 years per product platform.; lead time hypothesis: 12-36 months [hypothesis]
7. **Substitutes**: Vacuum interrupters plus dry/clean air or solid insulation (no fluorinated gas): Proven and commercial at MV (up to about 24-40.5 kV); harder at high-voltage GIS (145 kV and above) [hypothesis]; Fluoroketone (C5-FK) mixes vs fluoronitrile (C4-FN) mixes: Both commercial; fluoronitrile works at lower temperatures, both are PFAS-scrutinised [hypothesis]; Continue using SF6 where still permitted: Allowed outside EU phase-outs for now; the current default [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A search result says wider fluoronitrile roll-out would require 50+ tons of PFAS insulating gas and raises supply-chain questions; cites 3M PFAS manufacturing exit (details not confirmed). [hypothesis] <https://cdn.toxicdocs.org/nk/nkrx1Br8B8jKe2LeL17dqawOR/nkrx1Br8B8jKe2LeL17dqawOR.pdf>
9. **Inputs (suppliers to the makers)**: Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals (chemical; constrained: yes); High-purity CO2, oxygen and dry air gases (material; constrained: no; terminal: Commodity industrial gas); Vacuum interrupters and vacuum circuit breaker poles (component; constrained: unknown)
10. **Expansion equipment**: Gas mixing, filling and leak-test equipment (equipment; constrained: unknown)

### L3 Stainless steel welded or hydroformed metal bellows (`vi-bellows`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Thin-wall (about 0.1-0.2 mm) austenitic stainless steel (typically 304/316L, sometimes 321 or precipitation-hardened grades) bellows, edge-welded (stacked diaphragm discs) or hydroformed/rolled convolutions, roughly 20-60 mm diameter, vacuum-tight after brazing and bake-out, rated for mechanical endurance from tens of thousands of strokes (distribution breakers) to hundreds of thousands or millions (on-load tap changer duty). Delivered as a welded assembly with end fittings that is brazed into the vacuum interrupter. Grades and cycle counts are typical industry values from my own knowledge (hypothesis), not sourced.
2. **Demand growth to 2030**: Unknown for the part. It follows medium-voltage vacuum interrupter and OLTC volumes, which rise with grid and data-center transformer and switchgear buildout; no quantified forecast found. (No sourced forecast for bellows or interrupter unit volumes found within the search budget.) [unknown]
3. **Makers**: 8 makers: 3 keep_flagged, 5 not_checked; listed: Enpro Inc. (Technetics Group) (NYSE:NPO), Senior plc (Senior Flexonics) (LSE:SNR), Nippon Pillar Packing (TSE:6490)
4. **Capacity**: Unknown. No maker publishes bellows capacity for this application. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Helium leak tightness after brazing and bake-out, cycle-life (fatigue) type tests tied to breaker or OLTC mechanical endurance classes (IEC 62271-100 M2 class is a typical reference, from my knowledge), weld integrity and cleanliness, and customer design-in with the interrupter maker. Lead time is likely months to a year or more for design-in (hypothesis).; lead time Unknown; design-in and life testing likely 6-18 months (hypothesis) [hypothesis]
7. **Substitutes**: Edge-welded vs hydroformed vs electrodeposited bellows (design choice within the part): Possible, but each change requires re-qualification of cycle life and leak tightness. [hypothesis]; Sliding seal or magnetically coupled contact drive: Not feasible for vacuum interrupters; a sliding seal cannot hold the vacuum for decades. [hypothesis]; SF6 or solid-dielectric breakers that need no bellows: Possible for some switchgear but a different product and trending away from SF6; not a drop-in. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm) (material; constrained: unknown)
10. **Expansion equipment**: Edge-welding (plasma/laser/TIG) and hydroforming machines for bellows (equipment; constrained: unknown)

### L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems (`vi-brazing-furnace`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Horizontal or front-loading cold-wall vacuum furnace, typically with a graphite or molybdenum hot zone, a temperature range up to about 1100 C, and a high-vacuum pumping train reaching about 1e-5 mbar or better. It is sold with helium leak-test equipment and sometimes an integrated bake-out and sealing station. Exact grades and specifications were not verified.
2. **Demand growth to 2030**: Not found for this equipment. Demand follows vacuum interrupter and medium-voltage switchgear capacity, which is expanding. (No source in the web search or SEC searches gave a demand figure for brazing furnaces. The 'tenth furnace' repeat-order item points to continuing demand but is not a growth rate.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. No figures for furnace output per year were found. (No source gave furnace output by maker or in total.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each furnace must be validated against the interrupter maker's process, including vacuum level, temperature uniformity, a clean hot zone and leak rate. Interrupter makers also qualify the finished bottles. Based on my knowledge (hypothesis); no specifics were found.; lead time Unknown. A Baidu encyclopedia entry says 1-4 weeks, but it refers to brazing cycles, not furnace delivery. Alibaba listings quote 25-160 days for generic furnaces. These are not authoritative. [hypothesis] <https://b2bwiki.baidu.com/en/encyclopedic/vacuum-brazing>
7. **Substitutes**: Contract vacuum brazing services, for example PVA TePla's service sites with 14 furnaces: Partial. Contract brazing can bridge a gap in volume, but it is not a substitute at high-volume production scale (hypothesis). [hypothesis]; Continuous-belt or atmosphere furnaces: Low. Interrupters need a high vacuum inside the bottle. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Graphite and molybdenum hot-zone insulation and heating elements (component; constrained: unknown)
10. **Expansion equipment**: High-vacuum pumps (turbo, dry and diffusion) and helium leak detectors (equipment; constrained: unknown)
- Import warning: vi-brazing-furnace.substitutes[0]: no class; treated as hypothesis
- Import warning: vi-brazing-furnace.substitutes[1]: no class; treated as hypothesis

### L4 Bushing-grade epoxy resin, hardener and filler casting systems (`bushing-epoxy-system`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority low

1. **Product**: Liquid epoxy systems (base resin, hardener, filler) used to vacuum-impregnate the condenser core of RIP/RIS bushings and to cast epoxy bushings. Typically bisphenol-A/F or cycloaliphatic epoxy with anhydride hardener and silica or alumina filler; low viscosity, long pot life at 80-120 C, low tan delta and low partial discharge for 72.5-800 kV class. Supplied in drums or bulk, often pre-formulated to the bushing maker's recipe.
2. **Demand growth to 2030**: Not found specifically for the resin; it follows HV transformer and bushing demand. (No source found in this pass.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown for bushing-grade systems. Global epoxy resin capacity is far larger; Olin is cutting capacity (Guaruja, Brazil closure; Freeport TX reduction). (Olin 10-Q Sep 2026 describes epoxy capacity closures, which signals ample general epoxy supply.) [unknown] <https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Bushing maker qualifies the resin system within its type tests (partial discharge, tan delta, thermal and dielectric ageing, long-term) for each voltage class; a grade change needs requalification.; lead time Unknown; likely months to a year or more per bushing type (hypothesis). [hypothesis]
7. **Substitutes**: Oil-impregnated paper (OIP) bushings, no epoxy: Established but oil and fire risk and the market shift to dry types limit it [hypothesis]; Switching epoxy supplier or grade (Huntsman, Elantas, others): Feasible but needs requalification [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Westlake reports higher epoxy resin sales prices in 2026, a general market price rise, not bushing-specific [verified] <https://www.sec.gov/Archives/edgar/data/1262823/000126282326000080/wlk-20260930.htm>
9. **Inputs (suppliers to the makers)**: Epichlorohydrin and bisphenol A feedstock (chemical; constrained: no; terminal: Commodity chemical feedstock); Anhydride hardeners and silica/alumina fillers (chemical; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding (`ceramic-forming-sintering-equipment`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Industrial ceramic-processing equipment. Cold isostatic presses (CIP, typically 100-300 MPa wet-bag or dry-bag) or uniaxial dry presses for green tubes. Electric or gas-fired sintering kilns to 1,600-1,700 C in air for 92-96% alumina. Hot isostatic presses and gas-pressure or hot-press furnaces only for premium dense grades. Cylindrical, centreless and face grinding machines with diamond wheels for tube ends and OD/ID.
2. **Demand growth to 2030**: Unknown. It follows capacity additions by vacuum interrupter and ceramic envelope makers. No equipment-specific growth figure was found. (Derived demand from the parent node metallized-alumina-envelope; not researched here.) [unknown]
3. **Makers**: 10 makers: 4 keep_flagged, 6 not_checked; listed: Kobe Steel (Kobelco isostatic presses) (TSE:5406), PVA TePla AG (XETRA:TPE), SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG), Shimadzu (TSE:7701)
4. **Capacity**: Unknown. No equipment-maker output figures found. (No source found in the search budget.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnaces need temperature uniformity and atmosphere control to hold shrinkage and flatness. Presses need uniform green density. Buyers such as Kyocera, CeramTec and Baoguang qualify equipment through their own process trials. Lead times are plausibly months to about a year for custom kilns and presses (hypothesis, no source).; lead time Unknown; hypothesis months to about 12 months for custom kilns and isostatic presses. [hypothesis]
7. **Substitutes**: Buy tubes from merchant makers instead of expanding in-house equipment: Possible but merchant supply is itself thin (Kyocera, CeramTec). [hypothesis]; Hot-press or spark plasma sintering instead of pressureless kilns: Technically workable, but low throughput and high cost for long tubes. [hypothesis]; Extrusion plus pressureless sintering instead of isostatic pressing: Common for tubes; reduces need for CIP but needs extruders. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: unknown [unknown]

### L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) (`coil-winding-vpd`)

Claims by class: verified 1, hypothesis 8, unknown 1 | priority medium

1. **Product**: Drying plant: vacuum or vapor-phase autoclaves sized for 100-500+ tonne active parts; winding machines (vertical/horizontal, with tension control) for disc, helical and foil coils; high-voltage test facilities with impulse generators (multi-MV, commonly 1.2/50 us lightning impulse), induced and applied voltage, partial-discharge measurement, and for short-circuit tests a supply of tens of kA from a dedicated generator or grid-connected lab.
2. **Demand growth to 2030**: unknown; large power transformer demand is widely reported to be growing at high single to double digits per year to 2030, and drying and test capacity must grow in line (No sourced figure found in this pass; inferred from the parent chain's transformer demand. SEC full-text search returned zero hits for the process terms.) [hypothesis] <https://energy-solutions.co/supply-chain/grid-equipment/transformer-test-bay-capacity-and-delays>
3. [note kept private]
4. **Capacity**: unknown (No count of drying ovens or test bays was found.) [unknown]
5. **Capacity expansions**: Hitachi Energy; Ludvika (Sweden) plant expansion with new ultra-high-voltage test hall, reported as due autumn 2026; adds unknown; capex unknown; 2025-2026; announced [hypothesis] <https://energy-solutions.co/supply-chain/grid-equipment/transformer-test-bay-capacity-and-delays>; CERDA (France); Extension of the 800 kV high-power test hall completed 2023; adds unknown; capex unknown; 2023; completed [hypothesis] <https://www.edf.fr/en/short-circuit-tests-on-a-power-transformer-for-kolektor-etra>; ACTOM Power Transformers (South Africa); In-house transformer test lab accredited (SANAS) 2025; adds unknown; capex unknown; 2025; completed [hypothesis] <https://engineeringnews.co.za/article/power-transformer-test-lab-achieves-africa-first-accreditation-2025-07-04>
6. **Qualification and lead times**: Impulse and short-circuit tests follow IEC 60076 (parts 3 and 5) and IEEE C57.12.00/C57.12.90; utilities and data-center buyers often require witnessed tests and a type test (short-circuit) on a design from an accredited lab such as ISO 17025 (e.g. KEMA/CESI, CERDA). New drying lines need process validation by moisture-in-paper measurements.; lead time Hypothesis: 12-24 months to commission a new VPD autoclave; 2-4 years to build a new HV hall with a multi-MV impulse generator. [hypothesis] <https://cesi.it/kemalabs/testing-labs/transformer-testing/>
7. **Substitutes**: Hot-air vacuum drying instead of vapor-phase drying (common for smaller units and used widely in China and India): High for medium units; VPD preferred for the largest, with faster, more uniform drying [hypothesis]; Short-circuit design verification by calculation and reference to a previously tested similar design instead of a physical test: Partly accepted under IEC but many utilities and hyperscaler buyers want a physical test [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Web snippet reports factory test-bay and drying capacity as a bottleneck with OEM test-hall investments 2025-2028 (not opened, unverified) [hypothesis] <https://energy-solutions.co/supply-chain/grid-equipment/transformer-test-bay-capacity-and-delays>; Shortage: SOLV Energy 10-K says power transformer availability has been hurt by manufacturers' inability to meet demand [verified] <https://www.sec.gov/Archives/edgar/data/2065636/000119312526124117/d31834d10k.htm>
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: Coil winding machines and VPD/vacuum drying autoclaves (equipment; constrained: unknown); Impulse generators and HV test equipment (equipment; constrained: unknown)

### L4 Core cutting and stacking lines and slitting/annealing lines (`core-lines`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Automatic cut-to-length / precision-cut lines for grain-oriented electrical steel (GOES) with step-lap cutting, in-line or robotic stacking, plus slitting lines and stress-relief annealing furnaces for transformer core laminations
2. **Demand growth to 2030**: Unknown; derived from transformer core and GOES capacity additions (No quantified figure found.) [unknown]
3. **Makers**: 5 makers: 5 not_checked
4. **Capacity**: Unknown; no builder publishes annual machine output (Not found.) [unknown]
5. **Capacity expansions**: Worthington Steel; Transformer core/electrical steel business (Tempel acquisition, Electrical Steel unit); long-lived assets of Electrical Steel reporting unit measured at fair value $76.8M after impairment analyses in fiscal 2026; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1968487/000196848726000036/ws-20260831.htm>
6. **Qualification and lead times**: Cut tolerance, burr height, step-lap accuracy, throughput (e.g. Tuboly CCM 450 cutting with CSEC-2500 stacker rated 40 sheets/min per trade press), handling thin domain-refined GOES without coating damage. Lead time unknown (hypothesis: many months). [hypothesis] <https://power.h5mag.com/power_technology_jul18/tuboly_astronic_ag>
7. **Substitutes**: Manual or semi-manual stacking and older shear lines: Feasible but lower quality, higher losses and lower throughput; unsuited to large power transformer cores [hypothesis]; Buy pre-cut laminations from core processors (Worthington/Tempel, Cogent, others): Feasible; moves the machine need to the processor [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Grain-oriented electrical steel (GOES) (material; constrained: yes); Precision cutting knives, servo drives and stacking robots/controls (component; constrained: unknown)
10. **Expansion equipment**: Stress-relief annealing furnaces (equipment; constrained: unknown)

### L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr (`cr-powder`)

Claims by class: hypothesis 7 | priority medium

1. **Product**: Chromium metal powder, typically 99%+ Cr, with oxygen well below 0.1 wt% (patent literature cites below 0.1 wt% before alloying), low N/H/C/S content and controlled particle size for CuCr25 to CuCr50 contacts (Plansee lists CC75 and CC90 grades). Made from aluminothermic or electrolytic chromium, then de-gassed, crushed or atomised and sieved. Exact customer specifications are not public.
2. [note kept private]
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Shaanxi Sirui Advanced Materials (斯瑞新材) (SSE STAR:688102)
4. [note kept private]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Oxygen and gas content, particle size distribution and lot consistency are checked by the contact maker and then by the interrupter maker through vacuum-life and breaking tests. Customer-specific qualification, with no public standard found.; lead time Unknown. Contact and interrupter type-testing typically takes months (hypothesis). [hypothesis] <https://www.directindustry.com/prod/plansee-se/product-5601-2841433.html>
7. **Substitutes**: Vacuum-arc or induction melted CuCr, which still needs clean Cr feedstock: Partial. It changes the process but not the need for low-gas chromium. [hypothesis]; Swap to CuW or other contact alloys: Niche (HV and OLTC); not a general replacement for CuCr in MV vacuum breakers. [hypothesis]; In-house de-oxidation of ordinary chromium metal (hydrogen or vacuum treatment): Feasible for integrated makers such as Sirui; this is how most supply is obtained. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Vacuum-grade aluminothermic or electrolytic chromium metal (raw_material; constrained: unknown); Chromite ore and chromium oxide (Cr2O3) for reduction (raw_material; constrained: unknown; terminal: Mined raw material)
10. **Expansion equipment**: Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines (equipment; constrained: unknown)

### L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces (`cucr-sintering-furnaces`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Batch or continuous vacuum furnaces, typically high-vacuum (about 10^-3 to 10^-5 mbar) with graphite or molybdenum hot zones, operating around 1000-1300 C for CuCr sintering and infiltration (copper melts at about 1085 C). Consumable-electrode vacuum arc remelting (VAR) or vacuum induction melting furnaces for cast CuCr. Not confirmed in any source read here.
2. **Demand growth to 2030**: Unknown. Furnace demand follows CuCr contact output, which follows vacuum interrupter and medium-voltage switchgear volumes. No sourced growth figure found. (Not found in SEC search or the single web search.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. No installed-base or furnace-count data found for CuCr. (No sources found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace itself is a standard capital good; qualification is of the CuCr process (gas content, Cr particle size, density) by interrupter makers. Lead times for custom vacuum furnaces are typically months, which is a hypothesis; no source found.; lead time Unknown (hypothesis: roughly 6-12 months for custom units) [hypothesis]
7. **Substitutes**: Buy finished CuCr contacts or discs from specialists (Plansee, Doduco, Chinese makers) instead of building furnaces: High; already common [hypothesis]; Alternate consolidation routes: hot pressing, spark plasma sintering, or cold spray / powder forging: Possible but not mainstream for CuCr contacts [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown); High-capacity vacuum pump trains (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 High-temperature box annealing, decarburization and coating line furnaces for GOES (`goes-annealing-furnaces`)

Claims by class: verified 3, calculated 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Process furnaces for GOES: (a) high-temperature annealing (secondary recrystallisation, c.1,150-1,200 C, hydrogen/nitrogen atmosphere) as batch box/bell furnaces or, newer, continuous tunnel furnaces; (b) continuous decarburizing/nitriding and MgO/insulation-coating lines (typically ~100 kt/yr per line); (c) annealing/pickling and flattening/coating lines. Large custom-engineered, multi-year turnkey lines.
2. **Demand growth to 2030**: Unknown in furnace units. Proxy: announced GOES line orders in 2025-26 include two 100 kt/yr decarburizing/coating lines (Sanbao, China) and JSW JFE Nashik CRGO expansion from 50 kt to 250 kt/yr (about +200 kt/yr). Each new kt of GOES needs matching annealing capacity. (Derived from trade-press order reports (search snippets, not opened); no furnace-market forecast found.) [hypothesis] <https://www.steel-technology.com/index.php/pressreleases/fives-to-supply-full-electrical-steel-lines-to-sanbao-group>
3. [note kept private]
4. **Capacity**: Unknown. Qualified GOES-furnace suppliers appear to be roughly 5-8 globally (Fives, Tenova, John Cockerill, Primetals, Andritz, SMS, Danieli, Ebner, Chugai Ro, plus in-house designs at Japanese/Chinese GOES makers); no capacity figures found. (Maker count is a hypothesis from order reports; no source states furnace output or lead time.) [unknown]
5. **Capacity expansions**: JSW JFE Electrical Steel Nashik (JSW Steel / JFE 50:50 JV); CRGO expansion 50 kt to 250 kt/yr; tunnel furnaces from John Cockerill India, three lines from Tenova; adds about 200 kt/yr (calculated from 250-50); announced [calculated] <https://johncockerill.com/en/press-and-news/news/jsw-jfe-electrical-steel-nashik-private-limited-awards-major-contract-to-john-cockerill-india-limited-for-high-temperature-tunnel-furnaces/>; Sanbao Group / Fujian Kunbao New Materials; Two decarburizing and coating lines, 100 kt/yr each, from Fives; adds 200 kt/yr; announced [hypothesis] <https://www.steel-technology.com/index.php/pressreleases/fives-to-supply-full-electrical-steel-lines-to-sanbao-group>; Shanxi Jingang New Materials; ESP line from Primetals aimed at high-value grades incl. GO and NGO electrical steel; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/chinas-shanxi-jingang-new-materials-technology-orders-esp-line-from-primetals-1412513.htm>; ArcelorMittal; Calvert, Alabama electrical steel facility, up to 150 kt/yr NOES (non-oriented, not GOES); announced [verified] <https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm>
6. **Qualification and lead times**: Process know-how is held mainly by GOES producers (Nippon Steel, JFE, POSCO, Baosteel, Cogent, ArcelorMittal, Thyssenkrupp) who often design in-house; furnace vendors need proven GOES references (atmosphere control, temperature uniformity, MgO coating handling). New entrants (JSW JFE, Sanbao, Yongfeng) buy turnkey lines from vendors, in JSW JFE's case with JFE technology licence. Not confirmed by a read primary source.; lead time Unknown; multi-year project cycle (orders 2025, plants later). Hypothesis. [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>
7. **Substitutes**: Amorphous metal cores (avoid GOES and its furnaces): Partial; Forgent 10-K says new efficiency standards require amorphous in part of its transformer range, price significantly above GOES. Single-source ribbon supply. [verified]; Buying GOES from existing producers instead of building lines: Short-term, but GOES itself is the bottleneck. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No furnace-specific shortage or lead-time evidence found. Downstream GOES tightness is covered at the GOES node. [verified] <https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm>
9. **Inputs (suppliers to the makers)**: Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing (component; constrained: unknown)
10. **Expansion equipment**: GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (process; constrained: yes); Turnkey continuous decarburizing/coating lines (equipment; constrained: unknown)

### L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel (`goes-cold-rolling-mills`)

Claims by class: hypothesis 10, unknown 1 | priority medium

1. **Product**: Reversing 20-high (Sendzimir-type) cold rolling mill, or a split-frame 20-high or 6-high reversing mill, with automatic gauge and shape control, rolling hot-band silicon steel (about 2.0-2.3 mm) to 0.18-0.35 mm strip up to about 1,000-1,300 mm wide (width not verified). Some producers also use a 6-high tandem or reversing mill for GOES, usually with two rolling passes and an intermediate anneal.
2. **Demand growth to 2030**: Not found as a mill-specific figure. Demand follows GOES capacity additions and grid investment. Known GOES additions include the JSW JFE Electrical Steel India plant to 350 kt (map record, 2025) and Chinese high-grade GOES additions (for example LY Steel). (Derived from the capacity announcements. No forecast of mill orders was found.) [hypothesis] <https://www.primetals.com/en/news/high-silicon-steel-mill-from-primetals-technologies-starts-up-at-ly-steel-in-loudi-china>
3. [note kept private]
4. **Capacity**: Unknown. Worldwide output of 20-high silicon steel mills is not published. Each new GOES line needs one or two reversing mills, so annual output is only a few units. (No source states the count. Treated as a handful of units per year, which is my estimate.) [unknown]
5. **Capacity expansions**: Primetals Technologies; 20-high silicon steel mill delivered and started up at LY Steel (Loudi, China) for high-induction grain-oriented and high-grade non-oriented steel; adds unknown; capex unknown; startup Oct 2025; completed [hypothesis] <https://www.aist.org/primetals-technologies-delivers-20-high-silicon-steel-mill-to-ly-steel>; Fives; Second DMS 20Hi EcoMill ordered by Shagang for 80,000 t/y of high-grade non-oriented electrical steel; adds 80 kt/y of steel; capex unknown; 2025; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/shagang-orders-new-cold-rolling-mill-from-fives-group-1390394.htm>; Andritz (VIE:ANDR); Electrical steel lines including a reversing cold rolling mill, three final annealing coating lines and inductors for the ArcelorMittal/China Oriental JV; also an S6-high cold mill for non-oriented steel at ArcelorMittal Calvert, US; adds unknown; capex unknown; 2025; announced [hypothesis] <https://www.andritz.com/newsroom-en/metals/2025-07-10-arcelormittal-group>; Danieli (BIT:DAN); Cold rolling tandem mill with six 6-high stands for non-oriented silicon steel at ArcelorMittal Jinxi; adds unknown; capex unknown; 2025; announced [hypothesis] <https://www.aist.org/arcelormittal-jinxi-taps-danieli-for-tandem-mill-project>; Primetals Technologies; Continuous tandem cold mill for silicon steel from a Hebei steelmaker; adds unknown; capex unknown; 2025-10; announced [hypothesis] <https://www.primetals.com/en/news/2025103515---primetals-technologies-wins-order-for-continuous-tandem-cold-mill-from-chinese-steel-producer>
6. **Qualification and lead times**: Mills are custom engineered. Buyers expect proven references with silicon steel, thickness accuracy, flatness, and automation tied to the annealing and coating lines. Lead times are not stated in any source I read. My estimate, hypothesis, is 18-30 months from order to start-up for a new mill, longer for a whole GOES line. Support for the mills at thyssenkrupp Electrical Steel (SMS mill built 1974, automation upgraded) shows very long equipment lives and strong incumbency.; lead time Not found. Hypothesis: about 2 years. [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/thyssenkrupp-modernizes-cold-rolling-mill-automation-with-sms-group-1402116.htm>
7. **Substitutes**: Tandem (multi-stand) cold mills, 6-high, as used for non-oriented silicon steel by Danieli (Jinxi), Andritz (Calvert) and Primetals (Hebei): Partly feasible. Used for NGO and some high-grade lines; GOES, which is harder and more brittle, mostly uses 20-high or reversing mills. Not a drop-in substitute. [hypothesis]; Amorphous or nanocrystalline metal cores for distribution transformers: Possible for small distribution transformers, not for large power transformers. It does not need these mills but needs ribbon casting instead. [hypothesis]; Buying second-hand mills or refurbishing existing ones: Possible and common for modernisation (automation upgrades), but limited supply. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Work rolls and backing rolls (tungsten carbide or forged alloy) for 20-high mills (component; constrained: unknown); Automation, gauge and shape control systems (component; constrained: unknown); Heavy steel castings and forgings for mill housings (component; constrained: unknown)
10. **Expansion equipment**: High-temperature box annealing and coating line furnaces for GOES (equipment; constrained: unknown)

### L4 Laser/mechanical domain-refinement equipment (`goes-domain-refinement-lasers`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Line equipment that scribes fine parallel lines across finished, coated grain-oriented electrical steel (GOES) strip at high line speed: a continuous-wave laser of about 1 kW or more per head with scanning optics (alternatives: mechanical grooving or rolls, electron beam), plus strip tension and centering control, dust and spatter extraction, and an enclosed laser room.
2. **Demand growth to 2030**: Unknown for the equipment itself; it follows demand for low-loss GOES. (No quantified source found.) [unknown]
3. **Makers**: 1 makers: 1 keep_flagged; listed: Han's Laser Technology (SZSE:002008)
4. **Capacity**: unknown (No equipment output figures found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment must run at full line speed without quality drift and cause no coating damage or spatter. Fitting and tuning is done by the steelmaker, and the scribing recipe is tied to the steel grade. Lead time not found. [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11072838>
7. **Substitutes**: Mechanical grooving or roll-based domain refinement: Exists and is used; gives heat-resistant refinement but at a different cost and loss profile. Hypothesis from patent search snippets. [hypothesis]; Electron-beam irradiation: Named as an alternative in the patent snippet; not widely used. Hypothesis. [hypothesis]; Skip refinement and use thicker or lower-grade GOES, or amorphous cores: Possible with higher losses or cost; see parent node. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-power (kW class) continuous-wave fibre/CO2 lasers and scanning optics (component; constrained: no)
10. **Expansion equipment**: unknown [unknown]

### L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands (`goes-inhibitor-slabs`)

Claims by class: verified 1, management_projection 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: Continuously cast slab of about 3% silicon, very low carbon steel with tightly controlled aluminium, nitrogen, manganese and sulfur, reheated to roughly 1,350-1,400 C to dissolve inhibitor particles, then hot-rolled to a 2-2.5 mm hot band coil that feeds GOES cold rolling. Chemistry is each maker's proprietary recipe; no public standard grade (hypothesis, general metallurgy knowledge).
2. **Demand growth to 2030**: Not found as a separate figure; moves one-to-one with GOES demand for transformer cores. No sourced 2030 GOES growth number retrieved this pass. (Captive intermediate; demand derives from GOES.) [unknown]
3. [note kept private]
4. **Capacity**: Not published separately; equals each maker's GOES melt/hot-roll capacity. Only sourced datum: Cleveland-Cliffs Butler Works GOES expansion of up to 25% volume for $200M, with four new induction slab reheat furnaces replacing two gas-fired reheat furnaces. (Web search summary of Cliffs/DOE project pages, not opened.) [hypothesis] <https://constructionreviewonline.com/cleveland-cliffs-advances-200m-butler-works-expansion-as-transformer-demand-rises/2/>
5. **Capacity expansions**: Cleveland-Cliffs (NYSE:CLF); Butler Works GOES expansion with four induction slab reheat furnaces replacing two gas-fired furnaces; up to 25% more GOES volume; capex $200M ($75M DOE award); completion early 2028 (Cliffs) / 2029 (DOE); announced [management_projection] <https://www.steelorbis.com/steel-news/latest-news/cleveland-cliffs-hosts-us-energy-officials-at-butler-works-to-showcase-goes-expansion-1482174.htm>
6. **Qualification and lead times**: Not separately qualified by customers; the slab is internal. The GOES end product is qualified by transformer makers on core loss and permeability (hypothesis). Barrier to entry is process know-how: inhibitor chemistry, slab reheat above 1,300 C and hot-band control.; lead time Unknown; building a new GOES line is multi-year (Cliffs Butler: 2026 start to 2028-29 completion per web summary). [hypothesis]
7. **Substitutes**: Low-temperature slab heating routes (inhibitor formed by nitriding later) used by some makers instead of high-temperature AlN/MnS dissolution: Established alternative process within GOES, not a different product; hypothesis from general metallurgy knowledge [hypothesis]; Buying hot band from a third party instead of making it in-house: Rare; no merchant market found [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Cliffs lists GOES among its products and slabs among its offerings, confirming slabs are made by the company; no shortage evidence specific to slabs found. [verified] <https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm>
9. **Inputs (suppliers to the makers)**: Ferrosilicon, pig iron/scrap, electricity (raw_material; constrained: no; terminal: Commodity raw materials); Clean steelmaking and inhibitor-forming inputs (N/Al/Mn/S control) (process; constrained: no)
10. **Expansion equipment**: High-temperature slab reheat furnaces (induction or gas, >1,300 C) (equipment; constrained: unknown); Slab casters and hot strip mills (equipment; constrained: unknown)

### L4 Laser domain-refinement (scribing) systems for Hi-B GOES (`goes-laser-scribing`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority low

1. **Product**: Line-integrated or standalone laser scribing stations that put periodic strain or groove lines across the width of coated, heat-flattened GOES strip, spaced 3-10 mm apart along the strip, to subdivide magnetic domains and cut core loss. They use high-power fibre (Yb) or YAG lasers, scanner or polygon optics, strip tracking, and coating-integrity and core-loss monitoring.
2. **Demand growth to 2030**: unknown (No source found that sizes the number of scribing lines. Demand follows domain-refined (laser-scribed) GOES volume, which rises with grid and data-center transformer demand. Not quantified here.) [unknown]
3. **Makers**: 4 makers: 4 not_checked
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
3. [note kept private]
4. **Capacity**: unknown (No global capacity found. Only claim found: Shanxi Yinsheng Technology (private) capacity of 15,000 t/yr heading to 20,000 t/yr, with more than 70% of the domestic China market for silicon-steel MgO.) [unknown] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The mill qualifies each MgO lot and supplier on film adhesion, magnetic loss and permeability. Patents show recipe, CAA, particle size and impurity limits tuned to each mill's inhibitor and annealing practice. A new supplier needs coil-scale trials, so qualification is probably many months to years. This is inferred and not sourced.; lead time unknown [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11168376>
7. **Substitutes**: Alumina or mullite-based annealing separators (film-free or surface-smooth GOES): Used for some special grades per patents. Not a drop-in replacement for standard high-permeability glass-film grades. [hypothesis]; Chinese domestic MgO (Shanxi Yinsheng) displacing Japanese imports: Reported to be already happening in China (per a search summary), which suggests the Japanese supplier position is not absolute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Seawater/bittern magnesium hydroxide and calcined magnesite feedstock (raw_material; constrained: unknown; terminal: Natural brine or mineral raw material.); Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals (chemical; constrained: unknown)
10. **Expansion equipment**: High-purity MgO calcining kilns, milling and classification, and slurry-coating lines (equipment; constrained: unknown)

### L4 High-purity alumina powder (95% Al2O3 body grade) (`high-purity-alumina-powder`)

Claims by class: hypothesis 7 | priority low

1. **Product**: Calcined/reactive alumina powder, roughly 99.5%+ Al2O3 base, median particle size about 0.5-3 micron, low Na2O, spray-dried or blended with sintering aids to give 92-96% Al2O3 ceramic after firing.
2. **Demand growth to 2030**: No part-specific figure found. Demand tracks medium-voltage vacuum interrupter output, which is growing with grid and data center build; the 4N HPA market is cited as growing about 10-15% a year by market-research firms (not specific to 95% body grade). (Industry-report snippets only; I could not open them. No primary source for envelope-grade powder volume.) [hypothesis] <https://www.gminsights.com/industry-analysis/high-purity-alumina-hpa-market>
3. [note kept private]
4. **Capacity**: Unknown for 92-96% body-grade powder. Calcined/reactive alumina is a multi-million-tonne global market with large spare capacity; China holds most 4N capacity. (Search snippet and own knowledge; no company capacity found for this grade.) [hypothesis] <https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239>
5. **Capacity expansions**: Alpha HPA (ASX:A4N); Gladstone, Australia plant for 4N high-purity alumina (solvent-extraction route); aimed at LED/battery/semiconductor, not body grade; adds Snippet: planned about 10,000 tpa of high-purity aluminium products; capex unknown; 2024-2026; unknown [hypothesis] <https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239>
6. **Qualification and lead times**: Customer lot qualification on particle size distribution, Na2O and Fe2O3 content, sintered density and metallisation adhesion/vacuum leak rate; powder changes can shift shrinkage and Mo-Mn metallisation behaviour, so envelope makers re-qualify.; lead time Not found; likely months for a change of powder source (hypothesis). [hypothesis]
7. **Substitutes**: Alumina powder from another producer or a different calcined/reactive alumina grade: High after requalification; many sources. [hypothesis]; Glass or glass-ceramic envelope instead of alumina: Used in some older/low-voltage vacuum devices; not for high-rating interrupters. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence for body-grade alumina powder found. The only cost claim on the map (about 35% added to material cost) is weak and unverified; market snippets say standard-grade HPA prices are under competitive pressure. [hypothesis] <https://www.alcircle.com/news/high-purity-alumina-market-by-2036-supply-shifts-price-volatility-and-future-growth-drivers-118239>
9. **Inputs (suppliers to the makers)**: Smelter/chemical-grade alumina and aluminium hydroxide feedstock (raw_material; constrained: no; terminal: Commodity raw material)
10. **Expansion equipment**: Isostatic/dry presses, high-temperature sintering kilns, precision grinding (equipment; constrained: unknown)

### L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals (`mo-mn-metallization-paste`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Fine molybdenum powder (a few micrometres, hydrogen-reduced, high purity) blended with manganese or manganese oxide and glass-forming frit in an organic screen-print vehicle (Mo-Mn paste; some recipes add W or MoSi2). Fired in wet hydrogen at about 1400-1500 C to leave a 10-30 micrometre metal layer on 92-96% alumina, then nickel plated so braze alloy wets it.
2. **Demand growth to 2030**: Unknown for the paste itself; it follows vacuum interrupter and medium-voltage switchgear volumes. No sourced figure found. (Web budget (1 search) was spent identifying makers; paste volume per interrupter is tiny so demand is tied to ceramic envelope output, not to molybdenum market size.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. No maker publishes Mo-Mn paste capacity; molybdenum is a large commodity metal and the paste uses very little of it. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Powder particle size and oxygen content, paste rheology and Mn/glass ratio must be matched to the specific alumina composition (92-96% Al2O3) and furnace dew point. Tested by metallization peel/tensile strength and helium leak tightness; vacuum interrupter customers requalify the envelope when paste or powder source changes. Ni plating thickness and adhesion are also checked.; lead time Not found; typically months of requalification (hypothesis). [hypothesis] <https://www.morgantechnicalceramics.com/products/metallised-ceramic-components/metallising-processes/>
7. **Substitutes**: Active metal brazing (Ag-Cu-Ti) directly onto ceramic, no metallization layer: Technically proven and used in some ceramic-metal joints, but costlier and less used for high-volume vacuum interrupter envelopes; partial substitute. [hypothesis]; Thin-film or thick-film Mo-Mn variants (Mo/Mn/W, Mo/MoSi2, other glass-frit pastes, e.g. patent EP0265231 Mo powder 50-85% plus glass phase): Same powder input; changes recipe, not the need for fine Mo. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder) (raw_material; constrained: no; terminal: Commodity raw material); Manganese powder/oxide and glass frit for metallizing (material; constrained: unknown; terminal: Commodity inputs); Nickel electroless and electrolytic plating chemicals (chemical; constrained: no)
10. **Expansion equipment**: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (equipment; constrained: unknown)

### L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores (`rip-core-paper-foil`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: (a) Electrotechnical kraft paper to IEC 60554 / bushing grades, plain for OIP cores and creped (stretchable) for RIP cores, made from softwood sulphate pulp, very low conductivity and ash; (b) synthetic nonwoven (polyester) web for RIS cores (Hitachi Energy EasyDry, 52-550 kV, <=5000 A); (c) aluminium foil inserts for capacitive grading. Form: slit reels wound with foil onto the conductor.
2. **Demand growth to 2030**: unknown (no tonnage found for bushing-grade paper or web) (No primary figure found. Demand follows HV transformer and bushing output (grid and data-center load growth); Ahlstrom and Nordic Paper product pages show 765 kV approval, no volume data.) [unknown]
3. **Makers**: 4 makers: 4 not_checked
4. **Capacity**: unknown for bushing/crepe grades. Nordic Paper total paper output 277 kt (2025), 285 kt (2024), all grades. (Company sustainability data page snippet, total company output only; electrotechnical share not disclosed.) [hypothesis] <https://www.nordic-paper.com/en/sustainability/reporting-and-data/sustainability-data>
5. **Capacity expansions**: Weidmann; Transformerboard plant in China, USD 220M, 38,000 m2; Middletown Ohio plant; Croatia laminated board (opened 19 Sep 2025). These are pressboard/board, not bushing crepe paper.; capex USD 220M (China); announced [hypothesis] <https://transformer-technology.com/weidmann-announces-220m-investment-in-new-transformerboard-facility-in-china-transformer-technology-news/>
6. **Qualification and lead times**: Bushing makers qualify paper grade and lot against partial-discharge, tan delta, moisture and mechanical (creping stretch) specs; ultimately type-tested at the bushing and transformer level. Ahlstrom lists dedicated bushing papers; Nordic Paper cites 5B2-2H1 and 5B2-2M3 grades and 765 kV approval.; lead time unknown; not found [hypothesis] <https://www.ahlstrom.com/products/insulation-paper/insulation-paper-for-bushing/>
7. **Substitutes**: Synthetic polyester nonwoven (RIS) instead of crepe paper: Already commercial (Hitachi Energy EasyDry), but only one major bushing maker confirmed; swaps one specialist web for another [hypothesis]; Resin-impregnated fibreglass (RIF): Proprietary, niche, one vendor [hypothesis]; Aluminium foil: Commodity; no substitute needed [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Polyester nonwoven web for RIS cores (material; constrained: unknown); Low-conductivity softwood sulphate (kraft) pulp (raw_material; constrained: no; terminal: Wood fibre raw material); Aluminium foil for grading layers (material; constrained: no; terminal: Commodity metal foil)
10. **Expansion equipment**: Creping and fine-paper machines for electrotechnical grades (equipment; constrained: unknown)

### L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces (`vacuum-brazing-furnaces`)

Claims by class: hypothesis 7 | priority low

1. **Product**: Two furnace types. (a) Wet hydrogen/nitrogen atmosphere pusher or belt furnaces, about 1,300-1,500 C with controlled dew point, to fire Mo-Mn paste onto alumina. (b) Cold-wall high-vacuum furnaces (about 1e-4 to 1e-6 mbar, 800-1,000 C, graphite or molybdenum hot zone) to braze Ag-Cu filler between metallized ceramic and Cu or stainless end caps, often combined with bake-out of finished vacuum interrupters.
2. **Demand growth to 2030**: Unknown for this equipment. Demand is derived from vacuum interrupter and medium-voltage switchgear output. Generic market-report claims of mid-single-digit CAGR for vacuum brazing furnaces were not verified. (No primary source found; only low-quality market-research snippets in search results.) [hypothesis] <https://www.sphericalinsights.com/blogs/top-15-companies-in-global-vacuum-brazing-furnaces-market-2026-2035-expert-view-by-spherical-insights>
3. [note kept private]
4. **Capacity**: Unknown. One Chinese builder (Shanghai Ruijing) markets about 10 brazing furnaces per month; unverified marketing claim. (Promotional article only.) [hypothesis] <https://m.tech.china.com/hea/articles/20260729/202607291928406.html>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment is qualified by the interrupter or ceramic maker on its own process: temperature uniformity, leak rate (helium), hydrogen dew-point control and safety certification. Hot-zone cleanliness matters for vacuum life. Specific standards not verified.; lead time Generic 9-14 months for new vacuum furnace equipment (supply-risk report, not maker-specific). [hypothesis] <https://storage.googleapis.com/unspsc_code/reports/23271501.html>
7. **Substitutes**: Build furnaces in-house (large Chinese interrupter and ceramics makers, e.g. Xuguang, Baoguang): Common practice; reduces dependence on outside builders. [hypothesis]; Active-metal brazing or one-step seal-and-evacuate in vacuum furnace avoids separate bake-out stage: Already used by some interrupter makers; process change, not a replacement of furnaces. [hypothesis]; Used or refurbished vacuum furnaces: Feasible for brazing, less so for hydrogen metallizing lines. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary evidence of shortage or pricing power for brazing furnaces serving interrupters. Only generic 9-14 month vacuum furnace lead times; Ipsen reported strong vacuum furnace bookings (Q1 2026, over $52M) per another chain's map record, unverified here. [hypothesis] <https://storage.googleapis.com/unspsc_code/reports/23271501.html>
9. **Inputs (suppliers to the makers)**: High-vacuum pumps and helium leak detectors for furnaces (component; constrained: unknown); Graphite or molybdenum hot zones and insulation (component; constrained: unknown)
10. **Expansion equipment**: Custom vacuum and hydrogen furnace builders (equipment; constrained: unknown)

### L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves (`vacuum-impregnation-curing-equipment`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Bushing condenser-core winding machine (paper or polyester fabric wound with aluminium grading foils under tension), vacuum drying and vacuum-pressure impregnation plant with resin mixing/degassing, and heated curing ovens/autoclaves, sized for cores up to roughly 245-800 kV class (cores several metres long). Specification: void-free impregnation, controlled temperature profile, low partial discharge outcome.
2. **Demand growth to 2030**: Unknown; follows HV bushing/transformer output growth, not separately sourced (No source found for equipment-specific demand. Derived demand from transformer and bushing capacity additions (see parent nodes).) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no equipment output figures found (Equipment is built to order in small numbers; no maker capacity disclosed in sources reached.) [unknown]
5. **Capacity expansions**: CG Power and Industrial Solutions; Catalogue describes an in-house RIP bushing plant at Nasik with automated winding machine, curing ovens and automated resin processing; says it is the only Indian company with end-to-end RIP bushing manufacturing; unknown [hypothesis] <https://www.grenelpowers.ascentbw.com/assets/pdfs/rip_bushing_CG_catalogue.pdf>
6. **Qualification and lead times**: Equipment must be validated by the bushing maker through type tests (IEC 60137, partial discharge and tan delta testing) on cores it produces; process requalification is needed on any change of line. Lead times unknown. [hypothesis]
7. **Substitutes**: Oil-impregnated paper (OIP) cores use a vacuum drying and oil impregnation line instead of resin; resin-impregnated synthetic (RIS) uses the same type of kit: Partial: OIP avoids epoxy curing ovens but uses similar vacuum plant; the market is shifting to dry-type RIP/RIS, so it is not a true escape from the equipment need [hypothesis]; Buy finished cores from another bushing maker rather than own the equipment: Possible short term but shifts dependence to a competitor [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Crepe paper, synthetic substrate and aluminium grading foil for condenser cores (material; constrained: unknown); Filled epoxy resin and anhydride hardener for vacuum impregnation (chemical; constrained: unknown)
10. **Expansion equipment**: Industrial vacuum pump systems for impregnation chambers (component; constrained: no)

### L5 Creping and fine-paper machines for electrotechnical grades (`crepe-paper-machines`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Paper machines (wire/forming section, press section, Yankee or cylinder dryer, creping doctor and reel) able to make low-conductivity, low-ash kraft insulating paper in plain and creped form (IEC 60554-type, bushing grade), plus small-scale lines for fine specialty papers. Typically narrow, low-speed machines, far smaller than tissue or board machines.
2. **Demand growth to 2030**: Unknown. No source found for machine demand; it derives from transformer bushing paper demand, which is itself unquantified here. (Not researched with sources within the search budget.) [unknown]
3. **Makers**: 4 makers: 3 keep_flagged, 1 not_checked; listed: Valmet Oyj (Nasdaq Helsinki:VALMT), Andritz AG (Vienna:ANDR), Kadant Inc (NYSE:KAI)
4. **Capacity**: Unknown; no public data on installed electrotechnical-grade paper machines or machine-supplier capacity for them. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: machine builder must supply a very clean white-water circuit and stainless or low-contamination wet end, a creping doctor with controlled crepe ratio, and reference installations; the paper product itself (not the machine) is qualified by the bushing makers.; lead time Hypothesis: 12-24 months for a new or rebuilt small machine line, by analogy with tissue machine delivery times; not verified. [hypothesis]
7. **Substitutes**: Rebuild or retrofit an existing small specialty-paper machine with a creping doctor and Yankee or cylinder dryer: Plausible; creping doctor and dryer retrofits are standard for tissue suppliers [hypothesis]; Synthetic (polyester) nonwoven cores (RIS) that need no creped paper machine: Already used by Hitachi Energy for 52-550 kV; avoids crepe paper but needs nonwoven lines instead [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Softwood kraft pulp (raw_material; constrained: unknown; terminal: Raw material, existing node)
10. **Expansion equipment**: Yankee dryer cylinders and creping doctors (component; constrained: unknown)

### L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals (`goes-mgo-additives`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Titanium dioxide (anatase, fine, low-impurity), boron compounds (boric acid, borates), strontium compounds (sulfate, hydroxide), antimony compounds (e.g. antimony sulfate or oxide), rare-earth (e.g. Ce, La, Y) oxides or compounds, in doses of roughly a few parts per hundred of MgO. Coating chemicals: aluminium or magnesium phosphate solution and colloidal silica (about 20-30 nm sol, alkali-stabilised). Supplied as powders or liquids to steelmakers.
2. **Demand growth to 2030**: Tracks GOES output, which is expanding (JSW JFE India to 350 kt, others). No source-backed figure for the additive volumes. Likely in line with GOES volume growth, a high-single-digit annual rate at most. (Derived from GOES expansion on the parent node. No additive-specific forecast found.) [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12104216>
3. **Makers**: 16 makers: 13 keep_flagged, 3 not_checked; listed: Nissan Chemical Corporation (TSE:4021), Fuso Chemical Co. (TSE:4368), Ecolab (Nalco Water / Colloidal Technologies Group) (NYSE:ECL), Nippon Chemical Industrial Co., Ltd. (TSE:4092), Tronox Holdings plc (NYSE:TROX), Chemours (NYSE:CC)
4. **Capacity**: Unknown. The additive volume is small, so total global chemical capacity is far above need. The binding constraint is steelmaker-qualified recipes, not tonnage. (No capacity data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each GOES maker qualifies a separator recipe (MgO grade plus additive blend and particle size) on its own annealing lines. Purity, particle size, hydration behaviour and impurity limits (Cl, S, Ca, Fe) matter. The coating is checked for adhesion, insulation resistance and core loss. For the phosphate/silica coat, a change of supplier needs a re-qualification of tension and insulation. Lead time is not found, probably months of line trials.; lead time Unknown, probably several months of plant trials (hypothesis). [hypothesis] <https://patents.google.com/patent/JPS62156227A/enExample>
7. **Substitutes**: Different additive blends (Ti vs B vs Sr vs rare earth vs Sb), where steelmakers already switch among them in patents: Moderate within a steelmaker after requalification. [hypothesis]; Phosphate-free or chromium-free alternative insulation coatings (inorganic-organic hybrid): Exists for some steel grades, but tension-coating grades for high-end GOES still use phosphate/silica. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Fine anatase titanium dioxide (chemical; constrained: no); Boric acid and borates (chemical; constrained: no; terminal: Mined raw material); Rare-earth oxides (Ce, La, Y) (chemical; constrained: unknown); Aluminium and magnesium phosphate coating solutions (chemical; constrained: no); Colloidal silica sol (chemical; constrained: no); Strontium and antimony compounds (chemical; constrained: unknown)
10. **Expansion equipment**: Slurry mixing and coating lines for MgO separator (equipment; constrained: unknown)

### L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines (`goes-mgo-kilns`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Rotary, multi-hearth or batch furnaces for controlled-temperature calcination of Mg(OH)2/MgCO3 to reactive MgO (activity measured by citric acid test), contamination-free jet or ball mills and air classifiers for tight particle-size distribution, hydration/slurry preparation tanks, and coating rolls or squeegee lines at the steel mill.
2. **Demand growth to 2030**: Unknown for this equipment. Demand follows GOES output and the MgO powder volume, which the engine's parent nodes cover. (No source found in this pass.) [unknown]
3. **Makers**: 2 makers: 2 not_checked
4. **Capacity**: Unknown. No count of kilns or lines found. (Not found in SEC filings; no web source named any maker or installed base.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The MgO powder is qualified by each steel mill, so the equipment must reproducibly hold activity (CAA), impurity (CaO, B, Cl, S) and particle-size limits. I found no source giving qualification lead times, so lead times are unknown (hypothesis: roughly 12-24 months from order to qualified output, from my own knowledge).; lead time Unknown [hypothesis]
7. **Substitutes**: Alumina or mullite-based separators (patents describe 28-50% MgO mixes) for film-free or high-permeability grades: Only for niche grades; mainstream GOES needs the MgO forsterite film. This does not remove the need for MgO lines. [hypothesis]; Buy powder from an existing maker instead of building kilns: This is the normal route for steel mills. It moves the equipment need to the powder maker. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Magnesium hydroxide or carbonate feedstock (raw_material; constrained: unknown)
10. **Expansion equipment**: Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces (equipment; constrained: unknown); Contamination-free fine mills and air classifiers for MgO (equipment; constrained: unknown)

### L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) (`goes-process-licences`)

Claims by class: verified 1, hypothesis 10 | terminal: Know-how/IP and tacit process knowledge cannot be decomposed physically; investable upstream items are MgO separator and laser/line equipment. | priority medium

1. **Product**: Proprietary process recipe and IP for high-permeability (Hi-B), domain-refined GOES: steelmaking chemistry (3% Si, AlN/MnS or Cu-based inhibitors), hot-band normalisation, cold rolling, decarburisation/nitriding, MgO annealing-separator formulation and coating, high-temperature box anneal (secondary recrystallisation, Goss texture), insulating tension-coating, and laser/mechanical/chemical domain refinement. Held as patents plus tacit plant know-how; transferred only via JV, licence or acquisition.
2. [note kept private]
3. [note kept private]
4. **Capacity**: Not a physical capacity; the scarce resource is the number of firms that can run high-permeability domain-refined recipes at scale: Nippon Steel, JFE, POSCO, Baosteel, thyssenkrupp, partly Cleveland-Cliffs. Chinese GOES capacity ~4.5 Mt/yr in 2025, mostly conventional grades. (Search snippets only.) [hypothesis] <https://news.metal.com/newscontent/103781937-smm-silicon-steel-in-depth---capacity-chapter-silicon-steel-landscape-undergoes-dramatic-changes-high-end-surges-low-end>
5. [note kept private]
6. **Qualification and lead times**: Know-how cannot be bought with equipment. Furnace/line vendors (Tenova, ordered by JSW JFE) supply lines, but grade capability depends on inhibitor control, MgO/coating chemistry and domain-refinement recipes held by the JV partner. Product then needs transformer-maker qualification (core-loss guarantees, multi-year).; lead time Years: JSW-JFE Vijayanagar announced 2023-24, full production targeted FY2027; Nashik phased FY2028-FY2030. Licence terms not disclosed. [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>
7. [note kept private]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: High-purity, controlled-reactivity MgO annealing separator (chemical; constrained: unknown); Phosphate/colloidal-silica tension insulation coating chemistry (chemical; constrained: unknown); Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control) (process; constrained: no; terminal: Commodity metallurgical inputs; the know-how itself is this node.)
10. **Expansion equipment**: Laser/mechanical domain-refinement equipment (equipment; constrained: unknown)

### L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics (`high-power-fiber-laser`)

Claims by class: verified 1, hypothesis 7 | priority low

1. **Product**: Continuous-wave (or quasi-CW) ytterbium fibre lasers, roughly 0.5 to 6 kW, 1070 nm, with delivery fibre; plus galvanometer or polygon scanner heads and f-theta focusing optics. Used in GOES scribing lines to draw lines across moving coated steel strip. Spec points: stable output over continuous 24/7 duty, beam quality good enough for a small line width, and a very fast scan speed (strip moves several m/s).
2. **Demand growth to 2030**: Unknown for this specific use. GOES scribing needs only a handful of kW lasers per line (low unit count); global industrial fibre laser market growth is single-digit % a year per market-research blurbs. (Derived from the GOES line count, not found in any filing; industrial fibre laser market CAGR figures come from low-authority market research pages.) [hypothesis] <https://faxiangongchang.com/en/reports/china-laser-equipment-2026>
3. [note kept private]
4. **Capacity**: Unknown. Industry is oversupplied: IPG, Raycus and Maxphotonics all have capacity well above current demand (no capacity numbers found). (IPG 10-K notes heavy price competition and global competitors expanding in China; no unit capacity figures located.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Light qualification: the scribing-line builder integrates a standard industrial laser; the steel mill qualifies the whole line for core-loss reduction and uptime. Lead time for a catalogue kW fibre laser is typically weeks (hypothesis).; lead time Weeks to a few months; not evidenced as constrained [hypothesis]
7. **Substitutes**: CO2 or YAG/disk solid-state lasers: Feasible but less efficient; Yb fibre has largely replaced them, and the map's patent snippet notes fibre absorbs better and gives smaller spots. [hypothesis]; Mechanical scribing or electron-beam / plasma domain refinement: Mechanical scribing gives non-heat-resistant refinement; used by some mills but laser dominates for heat-proof Hi-B grades. [hypothesis]; Different brands of fibre laser (Raycus/Maxphotonics/IPG/nLIGHT etc.): Readily interchangeable at the spec level; this is the main reason this node is not constrained. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found. Evidence points the other way: IPG reports price cuts, margin pressure and share loss to Chinese makers. [verified] <https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm>; Pricing: Weak pricing power for laser makers; Chinese makers overtook IPG in China (Raycus about 25-27% domestic share vs IPG falling; IPG 2024 revenue about USD 977m, -24%, China -31%, per secondary reports). [hypothesis] <https://faxiangongchang.com/en/reports/china-laser-equipment-2026>
9. **Inputs (suppliers to the makers)**: High-power fibre-coupled pump diodes (915/976 nm) (component; constrained: no); Ytterbium-doped double-clad specialty fibre (material; constrained: unknown); Galvanometer scanners, polygon scanners and f-theta lenses (component; constrained: unknown)
10. **Expansion equipment**: Fibre splicers and fibre-draw/preform equipment (equipment; constrained: unknown)

### L5 Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing (`hydrogen-atmosphere-and-refractories`)

Claims by class: hypothesis 5, unknown 2 | priority low

1. **Product**: Furnace-grade: (a) hydrogen/nitrogen atmosphere supply with dew-point control and gas-tight muffle/inner covers; (b) dense alumina / alumino-silicate / magnesia brick, castables and ceramic fibre rated above 1,250 C; (c) heating elements or radiant tubes (FeCrAl, SiC, MoSi2 or heat-resistant alloy) rated for sustained 1,200 C. Furnace builders seen in search: Tenova LOI Thermprocess (bell furnaces, annealing ~1,200 C), Ebner (HITT bell annealer, 1,150 C, up to 100% hydrogen), SECO/WARWICK, SMS group, Andritz, Fives, John Cockerill (tunnel furnaces for JSW JFE Nashik).
2. **Demand growth to 2030**: Unknown; derives from GOES capacity additions (new annealing lines in China, India, Europe, US). Not quantified. (No source read quantifying sub-part demand.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no capacity data for furnace-grade refractories or elements specific to GOES [unknown]
5. **Capacity expansions**: John Cockerill India / JSW JFE Electrical Steel Nashik; Contract for high-temperature tunnel furnaces for grain-oriented steel; announced [hypothesis] <https://themachinemaker.com/news/jsw-jfe-electrical-steel-nashik-awards-major-contract-to-john-cockerill-india-for-high-temperature-tunnel-furnaces/>; Fives / Sanbao Group; Electrical steel processing lines for Sanbao Group in China; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/fives-to-supply-electrical-steel-processing-lines-to-sanbao-group-in-china-1458436.htm>
6. **Qualification and lead times**: Furnace builders specify materials per design; atmosphere must be dry hydrogen-safe; refractories must be low in iron and not contaminate the MgO-coated coils. Customer line qualification is by furnace builder, not a long standalone qualification. [hypothesis]
7. **Substitutes**: Electric vs gas-fired heating (radiant tubes vs elements); SiC vs MoSi2 vs FeCrAl elements: Interchangeable at design stage; changes within a furnace are hard [hypothesis]; Continuous tunnel furnace instead of batch bell furnace (reduces but does not remove need for atmosphere and refractories): Newer, used by John Cockerill for JSW JFE [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-alumina and magnesia refractory bricks, castables and ceramic fibre (material; constrained: no); FeCrAl, SiC and MoSi2 heating elements and radiant tubes (component; constrained: unknown); Industrial hydrogen and nitrogen gas supply (chemical; constrained: no; terminal: Commodity industrial gas)
10. **Expansion equipment**: Turnkey GOES annealing furnace builders (equipment; constrained: unknown)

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

### L5 Turnkey continuous decarburizing/coating lines (`turnkey-line-vendors`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Continuous decarburizing (and nitriding) and MgO/insulation coating line for cold-rolled GOES strip, c. 80-100 kt/yr per line, wet H2/N2 furnace, delivered turnkey with automation; normally ordered with an annealing/pickling line and a flattening/coating line.
2. **Demand growth to 2030**: No aggregate forecast found; demand is lumpy order flow tied to GOES capacity additions (JSW JFE India, Chinese producers such as Sanbao/Kunbao, TISCO). (2025-2026 DCL orders seen only as search snippets.) [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>
3. [note kept private]
4. **Capacity**: Unknown: no source states vendor delivery capacity (lines per year). (Not found; no order-book figures read.) [unknown]
5. **Capacity expansions**: Fives; Two complete DCL lines (100 kt/yr each) for Fujian Kunbao New Materials (Sanbao Group), China; adds 200 kt/yr of GOES processing; order June 2026; announced [hypothesis] <https://www.steel-technology.com/index.php/pressreleases/fives-to-supply-full-electrical-steel-lines-to-sanbao-group>; Tenova; Three lines (annealing/pickling, DCL, flattening/coating) for JSW JFE Electrical Steel, India; adds JSW JFE plan to 350 kt (per map record); 2025; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/jsw-jfe-reviews-engineering-plans-for-electrical-steel-project-with-tenova-1484190.htm>; Andritz; Annealing and coating line plus cold mill for AM/NS Calvert (non-oriented, not GOES); adds NOES, adjacent not GOES; 2025; announced [hypothesis] <https://www.aist.org/andritz-selected-to-supply-new-u-s-electrical-steel-facility>
6. **Qualification and lead times**: GOES process know-how (decarburizing/nitriding atmosphere and dew-point control, MgO coating, strip tension) and prior reference lines; customer acceptance is by performance on core-loss grades. Lead time not stated in any source read.; lead time Unknown (multi-year project inferred, hypothesis) [hypothesis]
7. **Substitutes**: Buy GOES instead of building capacity, or use amorphous-metal or non-oriented steel cores for some distribution transformers: Amorphous partly feasible for distribution units (Forgent 10-K says new standards will require amorphous steel in part of its transformers); not for large power transformers. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems (component; constrained: unknown)
10. **Expansion equipment**: High-temperature box annealing, decarburization and coating line furnaces for GOES (equipment; constrained: unknown)

### L6 Filled epoxy resin and anhydride hardener for vacuum impregnation (`epoxy-ris-resin`)

Claims by class: verified 1, hypothesis 6 | priority low

1. **Product**: Two-component vacuum-impregnation system. Resin is liquid bisphenol-A or cycloaliphatic epoxy (Huntsman Araldite CY 184 / HY 1102 style) with mineral filler. Hardener is an anhydride (methyl-hexahydrophthalic or similar) with an accelerator. Low viscosity at 60-100 C for vacuum impregnation, low moisture, cured under heat. Used for 52-550 kV bushing cores. The exact grades Hitachi Energy uses are not public (hypothesis).
2. **Demand growth to 2030**: Not found for the resin itself. Proxy: RIP/RIF bushing market USD 1.21bn (2025) to USD 2.03bn (2034), about 5.9% a year. Bushing resin volume is tiny next to total epoxy demand. (Industry-report figure carried in the existing map record for ri-paper-resin-cores. I did not open it. No resin tonnage found.) [hypothesis] <https://www.dri.co.jp/auto/report/oga/260127-rip-and-rif-bushings-market-outlook.html>
3. [note kept private]
4. **Capacity**: Unknown for bushing-grade systems. The wider epoxy market is in oversupply: Westlake shut its Pernis, Netherlands epoxy units in 2025. (Westlake's 10-K states the closure. No bushing-grade capacity or tonnage figure found for any maker.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The bushing maker qualifies the resin and hardener lot against partial discharge, tan delta, glass transition, moisture and impregnation behaviour. The bushing is then type-tested at its voltage class, and the transformer maker accepts it. A change of grade means requalification (from the existing map record). Details are not public (hypothesis).; lead time Unknown. Requalification would plausibly take months, but I found no source. [hypothesis]
7. **Substitutes**: Resin-impregnated paper (RIP) and oil-impregnated paper (OIP) ccores, which also use epoxy (RIP) or oil (OIP): Medium. These are established alternatives, but RIP also needs epoxy and OIP changes the bushing design. [hypothesis]; Other epoxy systems, such as anhydride-free amine or a different anhydride: Medium to low. Chemically possible, but dielectric and thermal performance and requalification are the barrier. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found. The epoxy industry shows overcapacity and plant closures. [verified] <https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm>; Pricing: No evidence of pricing power in epoxy casting systems. A 2026 web search found no epoxy price rise. Huntsman's 2026 price notice I found was for polyurethane raw materials, not epoxy. [hypothesis] <https://huntsman.com/about/advanced-materials/news/detail/14597/huntsman-advanced-materials-price-increases-in-americas>
9. **Inputs (suppliers to the makers)**: Epichlorohydrin and bisphenol A (chemical; constrained: no; terminal: Commodity petrochemical feedstock.); Anhydride hardener (hexahydrophthalic / methyl-hexahydrophthalic anhydride) and accelerator (chemical; constrained: unknown); Silica or alumina mineral filler for casting resin (material; constrained: no; terminal: Commodity mineral.)
10. **Expansion equipment**: Vacuum resin mixing, degassing and impregnation plant (equipment; constrained: unknown)

### L6 Phosphate/colloidal-silica tension insulation coating chemistry (`goes-insulation-coating`)

Claims by class: verified 3, hypothesis 2, unknown 1 | priority low

1. **Product**: Water-based coating liquid (metal phosphate, e.g. aluminium or magnesium phosphate, plus colloidal silica, with chromium-free or chromate additives) roll-coated at a few grams per square metre per side onto glass-filmed grain-oriented electrical steel strip and baked at roughly 800 C; cures into a thin glassy film that insulates the laminations and pulls the steel into tension.
2. **Demand growth to 2030**: Moves one-for-one with GOES output; no separate forecast found (unknown). Coating mass is about 0.4% of steel mass (hypothesis calculation), so demand is tonnage-trivial. (Assumed 0.27 mm sheet, density 7.65 g/cm3 gives about 970 m2 of two-sided area per tonne; at an assumed 4 g/m2 per side the coating is about 8 kg of baked solids per tonne of steel. Inputs are my assumptions, not sourced.) [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11440846>
3. [note kept private]
4. **Capacity**: Unknown; no coating-specific capacity found. Capacity follows GOES coating lines at each mill, which are in-house. (No source states coating-liquid capacity; per-maker coating capacity equals each mill's GOES output (see goes node).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Chemistry must be matched to the mill's forsterite base film, baking line and steel grade; verified through tension, interlaminar resistance, adhesion, space-factor, corrosion and core-loss tests, then customer transformer-core acceptance (hypothesis). Chromium-free formulations need extra additives to recover moisture and corrosion resistance (per patents).; lead time Unknown; likely months for a mill trial plus transformer-maker approval (hypothesis). [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8771795>
7. **Substitutes**: Chromate-containing phosphate coatings (legacy) versus chromium-free phosphate/silica coatings: Both exist; chromium-free is the modern direction but needs additives to restore moisture and corrosion resistance (patent statement). [verified]; Organic or inorganic-organic hybrid and other-metal-phosphate coatings (Ca, Sr, Mg, Al phosphates): Patents list several phosphate options with aluminium phosphate preferred; formulation tweaks, not a different supply chain. [verified]; Amorphous-metal cores that need no GOES coating: Partial; amorphous costs significantly more (Forgent 10-K) and ribbon supply is narrow. [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Colloidal silica sols (chemical; constrained: no); Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate) (chemical; constrained: no); Chromium-free additives (metal-compound particles, boric/molybdate compounds) and chromic anhydride (chemical; constrained: unknown; terminal: Small-volume specialty chemicals; no sourcing data.)
10. **Expansion equipment**: Continuous coating and baking lines (roll coaters and ~800 C flattening/baking furnaces) (equipment; constrained: unknown)

### L6 High-purity, controlled-reactivity MgO annealing separator (`mgo-annealing-separator`)

Claims by class: hypothesis 6 | priority medium

1. **Product**: Fine silicon-steel-grade MgO powder (from calcined Mg(OH)2 or seawater/brine magnesia) applied as a water slurry to decarburized GOES strip before the coil box anneal. Key specs: high purity (low CaO, B, Cl, S, Fe), controlled citric-acid activity (reactivity) and hydration/ignition-loss behaviour, tight particle size and surface area, with additives (TiO2, Sr/Sb/B/S compounds) tuned per customer to form the forsterite glass film, retain inhibitors and set coating tension. Patent listings (search results, not opened) include US 11,097,955 and US 11,001,907 'Magnesium oxide for annealing separators, and grain-oriented magnetic steel sheet' and US 11,773,462 / 11,168,376 on separator compositions.
2. **Demand growth to 2030**: Unknown in tonnes. Demand is derived from GOES output. Announced GOES additions: JFE/JSW India JVs to 350 kt/yr combined (about JPY 120 bn); Nippon Steel Hirohata about +40% capacity (2020 plan, cumulative about JPY 104 bn). Third-party report: 2026 global high-purity MgO market $776 m (all end uses). (No source states annealing-separator tonnage or kg of MgO per tonne of GOES; none computed. Growth is inferred only from GOES expansions reported in search snippets.) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2508/07/news026.html>
3. [note kept private]
4. **Capacity**: Global total unknown. Shanxi Yinsheng (private, China): 13 rotary-kiln lines, CNY 440 m cumulative investment, about 15 kt/yr running, target 20 kt/yr, claims over 70% of China's domestic share (company-promoted, unverified). (Single Chinese press report (Science and Technology Daily, 2025-05-20) and a ThePaper corporate feature; no Japanese or other maker capacity found.) [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
5. **Capacity expansions**: Shanxi Yinsheng Technology (private); Scale-up from about 15 kt/yr toward 20 kt/yr silicon-steel MgO; adds about 5 kt/yr (target minus current); unknown [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
6. **Qualification and lead times**: Not found in primary sources. Inferred: separator chemistry is co-developed with each steelmaker (patents by JFE, Nippon Steel, POSCO, Baosteel are formulation-specific), so a new MgO source needs lot-by-lot reactivity and film-quality trials on production coils and likely 1-3 years of qualification. This is inference only.; lead time Unknown [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
7. **Substitutes**: In-house MgO production or tolling by steelmakers (JFE and others hold separator patents): Possible for large integrated steelmakers; limited for others. [hypothesis]; Alumina-based or MgO-free separators (for example Al2O3 coating, no forsterite film, used for some high-grade GOES): Niche; reduces but does not remove demand. Mullite/Al(OH)3 blends still contain MgO (patent snippet). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) (raw_material; constrained: unknown; terminal: Mineral or seawater-derived feedstock); Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) (chemical; constrained: unknown)
10. **Expansion equipment**: Rotary kilns, calciners, jet mills and classifiers for fine MgO (equipment; constrained: unknown)

### L6 Spunbond nonwoven production lines (wide-width) (`pet-spunbond-lines`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Complete spunbond (and spunbond-meltblown composite) lines able to run polyester (PET) at wide width (about 3.2 to 5 m is typical for Reicofil-class lines; the web for transformer bushing cores is quoted up to about 5000 mm), with uniform basis weight and thickness, plus a calender/thermal bonding unit and winder.
2. **Demand growth to 2030**: Unknown for bushing-grade lines. Overall spunbond machine market quoted at about USD 1.8 bn in 2025; growth rate not verified. (Single market-research snippet (MarkWide/Marketintelo); not opened. No bushing-specific line demand found.) [hypothesis] <https://markwideresearch.com/spunbond-nonwoven-machine-market>
3. [note kept private]
4. **Capacity**: Unknown. Total line-building capacity per year, and per maker, not found. (No order books or output counts found in SEC or search results.) [unknown]
5. **Capacity expansions**: Reifenhauser Reicofil; Search result mentions SINAATEC (Algeria) investing in Reicofil composite and meltblown technology; date and size not verified; unrelated to PET bushing web.; unknown [hypothesis] <https://reifenhauser.com/en/company/reifenhauser-group/reicofil>
6. **Qualification and lead times**: Equipment itself is not qualified by the transformer industry; the fabric is. Bushing makers (e.g. Hitachi Energy) must qualify the nonwoven (dielectric, resin uptake, uniform grammage and thickness, no hydrophilic additives) and any new line's output, which means a new line adds fabric trials and customer approval after commissioning. Line lead time not verified; hypothesis: roughly 12 to 24 months from order to production for a full wide-width line.; lead time Not verified (hypothesis 12-24 months). [hypothesis]
7. **Substitutes**: Buy existing web from current qualified nonwoven makers (Freudenberg and others) instead of building lines: Most practical; capacity added at converters, not by new bushing-industry lines. [hypothesis]; Use existing hygiene/medical spunbond lines retrofitted for PET with a different bonding unit: Partly feasible; most such lines run polypropylene, PET needs higher melt temperature and different spin packs. [hypothesis]; Alternative core insulation: oil-impregnated paper (OIP), resin-impregnated paper (RIP), or RIS with other substrates (glass or aramid fleece): OIP and RIP are mature, so bushing capacity need not rely on spunbond PET. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Polyester (PET) polymer chip (material; constrained: no); Spin packs, spinnerets and melt-distribution beams (component; constrained: unknown); Melt pumps and extruders for polyester (component; constrained: unknown)
10. **Expansion equipment**: Thermal calenders and winders for wide-width web (equipment; constrained: unknown)

### L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO (`mgo-calcining-kilns`)

Claims by class: hypothesis 6 | priority medium

1. **Product**: Process equipment lines that turn a magnesium precursor (magnesium hydroxide or carbonate) into silicon-steel-grade MgO powder: a rotary kiln or calciner with a controlled temperature profile and atmosphere, a hydration step, jet mills (or other fine mills) and air classifiers that set a narrow particle-size distribution, plus dust collection, a clean lining and sealed conveying.
2. [note kept private]
3. [note kept private]
4. **Capacity**: Unknown for equipment makers. Downstream reference: Shanxi Yinsheng 13 rotary-kiln lines, about 15,000 t/year, target 20,000 t/year. (Search snippet of a Chinese press report (stdaily) that could not be opened.) [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
5. **Capacity expansions**: Shanxi Yinsheng Technology; 13 rotary-kiln MgO lines built, target 20,000 t/year; adds about 15,000 t/yr reached, target 20,000 t/yr; reported May 2025; announced [hypothesis] <https://www.stdaily.com/web/gdxw/2025-05/20/content_342558.html>
6. **Qualification and lead times**: The equipment itself is not qualified by customers. The MgO it makes is qualified by electrical-steel mills (Baosteel, JFE, Nippon Steel, POSCO and others) on purity, hydration rate, reactivity (citric acid activity), particle-size distribution and impurity levels (Cl, B, S). Mill trials take many months. Kiln and mill lines need clean (non-contaminating) linings and tight temperature and atmosphere control.; lead time Not found. Hypothesis: rotary kilns and jet mill lines are typically ordered 9-18 months ahead. [hypothesis]
7. **Substitutes**: Other calcination equipment (fluidised-bed, multiple-hearth, tunnel or batch furnaces) or other fine-grinding methods (ball or bead mills with classifiers) for the same MgO, depending on the process route (carbonate, hydration or ammonia route).: Feasible. MgO makers use different routes and equipment. Reactivity and contamination control are the real limits. [hypothesis]; Buy MgO from an existing maker instead of building lines.: This is how most steel mills operate. Barrier is the qualification. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Clean, low-contamination kiln lining and heat-resistant alloy tubes (component; constrained: unknown); Wear-resistant ceramic classifier wheels and jet mill liners (component; constrained: unknown; terminal: Minor wear parts.)
10. **Expansion equipment**: Kiln, jet mill and classifier OEMs (see makers) (equipment; constrained: no; terminal: General machinery with many suppliers.)

### L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) (`separator-additives`)

Claims by class: hypothesis 3, unknown 1 | priority low

1. **Product**: Fine-powder additives blended at roughly 0.5 to 20 parts per 100 parts MgO by weight: TiO2 (typically 0.5-10 parts, per patent text), boron-bearing compounds (boron content in the MgO of about 0.05-0.20 mass% in one patent), sulfates such as antimony sulfate, strontium sulfate and barium sulfate (about 1-7.5 parts), and antimony oxychloride (about 10-20 parts in one patent embodiment). Form: dry powder, controlled purity and particle size, supplied to the MgO slurry makers or the steel mills.
2. **Demand growth to 2030**: Unknown for this additive specifically; it scales with grain-oriented electrical steel output, which is tied to transformer demand. Quantity is tiny relative to the commodity markets these chemicals serve. (No source found giving additive-specific demand. Inferred from GOES demand tracking transformer build-out. Not quantified.) [hypothesis]
3. **Makers**: 12 makers: 6 keep_flagged, 6 not_checked; listed: Tronox Holdings plc (NYSE:TROX), Chemours Co (NYSE:CC), Ishihara Sangyo Kaisha (TSE:4028), Titan Kogyo (TSE:4098), Tayca Corp (TSE:4027), LB Group (Lomon Billions) (SZSE:002601)
4. **Capacity**: Unknown. No dedicated capacity data; supplied from general TiO2, boron, antimony and strontium chemical industries, far larger than this use. (No SEC or web source found for additive volumes into annealing separators.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each GOES mill qualifies additive purity and particle size inside its own proprietary separator recipe, with trial coils through high-temperature annealing and magnetic and film testing. Mill recipes are trade secrets. Lead time not found.; lead time Unknown [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926888>
7. **Substitutes**: Reformulated separator recipes using different additive packages (patents show Sb, Sr, Ba sulfates, Ti compounds, B, Ca, Mo, Sn as alternates): Moderate: patents show several interchangeable additive families, but each switch needs a requalification campaign at each mill. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Titanium dioxide, fine powder grade (chemical; constrained: no); Boric acid and borate compounds (chemical; constrained: no); Antimony sulfate and oxychloride (chemical; constrained: unknown); Strontium and barium sulfates (chemical; constrained: unknown; terminal: Commodity salts of mined celestite and barite.)
10. **Expansion equipment**: Mixing, milling and classification equipment for additive blending (equipment; constrained: no; terminal: Generic powder handling equipment.)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power) `L0` (not researched)
  - L0 AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power) `L0` (not researched) (seen above)
  - L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) `busway-ups-pdu` (researched)
    - L2 Copper and aluminium busbar, bar and sheet `copper-busbar-aluminium` (not researched; constrained: unknown)
    - L2 IGBT/SiC power modules and film capacitors for UPS `power-semiconductors-drives` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L2 Low-voltage circuit breakers and tap-off switches `lv-breakers-molded-case` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L2 Sheet-metal enclosures, laser cutting and busbar bending/plating equipment `sheet-metal-fab-powder-coat` (not researched; constrained: unknown)
    - L2 UPS batteries (lithium-ion and VRLA) `ups-batteries-lithium-vrla` (not researched; constrained: unknown)
    - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (researched; constrained: unknown)
      - L4 Continuous copper rod casting and rolling lines (Southwire SCR, Contirod type) `rod-casting-lines` (not researched; constrained: unknown)
      - L4 Primary aluminum ingot (EC grade) `aluminum-ingot-primary` (not researched; terminal: Commodity metal; constrained: unknown)
      - L4 Refined copper cathode `copper-cathode` (not researched; terminal: Commodity metal; constrained: unknown)
  - L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) `lpt` (researched)
    - L2 High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials `hv-bushings` (researched; constrained: yes)
      - L3 Aluminium and copper conductor tubes and flanges `alu-conductor-tubes` (not researched; terminal: Commodity metal and generic machining.; constrained: no)
      - L3 Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation `ri-paper-resin-cores` (researched; constrained: unknown)
        - L4 Bushing-grade epoxy resin, hardener and filler casting systems `bushing-epoxy-system` (researched; constrained: no)
          - L5 Anhydride hardeners and silica/alumina fillers `anhydride-hardeners-fillers` (not researched; constrained: unknown)
          - L5 Epichlorohydrin and bisphenol A feedstock `epichlorohydrin-bisphenol-a` (not researched; terminal: Commodity chemical feedstock; constrained: no)
        - L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves `vacuum-impregnation-curing-equipment` (researched; constrained: unknown)
          - L5 Industrial vacuum pump systems for impregnation chambers `vacuum-pumps-for-impregnation` (not researched; constrained: no)
          - L6 Filled epoxy resin and anhydride hardener for vacuum impregnation `epoxy-ris-resin` (researched; constrained: unknown)
            - L7 Anhydride hardener (hexahydrophthalic / methyl-hexahydrophthalic anhydride) and accelerator `anhydride-hardener-mhhpa` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
            - L7 Silica or alumina mineral filler for casting resin `mineral-filler-silica-alumina` (not researched; terminal: Commodity mineral.; constrained: no)
            - L7 Vacuum resin mixing, degassing and impregnation plant `vacuum-impregnation-mixing-equipment` (not researched; constrained: unknown)
        - L4 Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores `rip-core-paper-foil` (researched; constrained: unknown)
          - L5 Aluminium foil for grading layers `aluminium-grading-foil` (not researched; terminal: Commodity metal foil; constrained: no)
          - L5 Creping and fine-paper machines for electrotechnical grades `crepe-paper-machines` (researched; constrained: unknown)
            - L6 Yankee dryer cylinders and creping doctors `steel-yankee-dryer-cylinder` (not researched; constrained: unknown)
          - L5 Low-conductivity softwood sulphate (kraft) pulp `softwood-kraft-pulp` (not researched; terminal: Raw material; constrained: unknown)
          - L5 Polyester nonwoven web for RIS cores `rip-synthetic-nonwoven-web` (researched; constrained: unknown)
            - L6 Filled epoxy resin and anhydride hardener for vacuum impregnation `epoxy-ris-resin` (researched; constrained: unknown) (seen above)
            - L6 Polyester (PET) polymer chip `pet-chip` (not researched; terminal: Commodity polymer feedstock; constrained: no)
            - L6 Spunbond nonwoven production lines (wide-width) `pet-spunbond-lines` (researched; constrained: unknown)
              - L7 Melt pumps and extruders for polyester `melt-pumps-extruders` (not researched; constrained: unknown)
              - L7 Spin packs, spinnerets and melt-distribution beams `spin-packs-spinnerets` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
              - L7 Thermal calenders and winders for wide-width web `nonwoven-calender-winder` (not researched; constrained: unknown)
      - L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings `ceramic-porcelain` (researched)
        - L4 HTV silicone rubber compound and glass-fibre epoxy core rods/tubes `silicone-rubber-htv-housing` (not researched; constrained: no)
        - L4 High-purity alumina powder (95% Al2O3 body grade) `high-purity-alumina-powder` (researched; constrained: unknown)
          - L5 Smelter/chemical-grade alumina and aluminium hydroxide feedstock `bayer-alumina-hydrate-calcined` (not researched; terminal: Commodity raw material; constrained: no)
        - L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding `ceramic-forming-sintering-equipment` (researched; constrained: unknown)
        - L4 Kaolin, ball clay, feldspar and quartz `porcelain-clay-feldspar` (not researched; terminal: Commodity minerals; constrained: no)
      - L3 Porcelain and silicone-composite housings for bushings `bushing-housings` (researched; constrained: unknown)
        - L4 Glass-fibre epoxy hollow tubes `frp-epoxy-tube` (not researched; constrained: unknown)
        - L4 HTV/LSR silicone rubber for insulator sheds `silicone-rubber-htv` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L4 High-purity alumina powder (95% Al2O3 body grade) `high-purity-alumina-powder` (researched; constrained: unknown) (seen above)
        - L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding `ceramic-forming-sintering-equipment` (researched; constrained: unknown) (seen above)
        - L4 Kaolin, ball clay, feldspar and quartz `porcelain-clay-feldspar` (not researched; terminal: Commodity minerals; constrained: no) (seen above)
      - L3 UHV impulse/dielectric test and impregnation-curing equipment `bushing-test-labs` (researched; constrained: unknown)
        - L4 Condenser-core winding machines, vacuum impregnation and curing autoclaves `vacuum-impregnation-curing-equipment` (researched; constrained: unknown) (seen above)
        - L4 High-voltage capacitors, resistors and measuring dividers for impulse generators `high-voltage-capacitors-dividers` (not researched; constrained: unknown)
    - L2 Laminated transformer cores (cut, stacked, step-lap) `core` (researched; constrained: unknown)
      - L3 Amorphous metal ribbon (iron-based, e.g. Metglas) `amorphous` (researched; constrained: yes)
        - L4 Alloy feedstock: high-purity iron, ferroboron, silicon `amorphous-alloy-feedstock` (not researched; terminal: Raw materials; constrained: unknown)
        - L4 Magnetic-field annealing furnaces for amorphous cores `amorphous-annealing-furnaces` (not researched; constrained: unknown)
        - L4 Planar-flow melt-spinning casting lines `rapid-solidification-ribbon-casting` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades `goes` (researched; constrained: yes)
        - L4 Ferrosilicon, pig iron/scrap, electricity `goes-ferrosilicon-power` (not researched; terminal: no reason given; constrained: no)
        - L4 High-purity MgO annealing separator and insulating coating chemicals `goes-mgo-coating` (researched; constrained: unknown)
          - L5 High-purity MgO calcining kilns, milling and classification, and slurry-coating lines `goes-mgo-kilns` (researched; constrained: unknown)
            - L6 Contamination-free fine mills and air classifiers for MgO `fine-milling-classification` (not researched; constrained: unknown)
            - L6 Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces `industrial-furnace-vendors` (not researched; constrained: unknown)
          - L5 Seawater/bittern magnesium hydroxide and calcined magnesite feedstock `goes-mgo-feedstock` (not researched; terminal: Natural brine or mineral raw material.; constrained: unknown)
          - L5 Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals `goes-mgo-additives` (researched; constrained: unknown)
            - L6 Aluminium and magnesium phosphate coating solutions `aluminium-magnesium-phosphate-solution` (not researched; constrained: no)
            - L6 Boric acid and borates `boric-acid-borates` (not researched; terminal: Mined raw material; constrained: no)
            - L6 Colloidal silica sol `colloidal-silica-binders` (not researched; constrained: no)
            - L6 Fine anatase titanium dioxide `titanium-dioxide-anatase-fine` (not researched; constrained: no)
            - L6 Rare-earth oxides (Ce, La, Y) `rare-earth-oxides-additive` (not researched; constrained: unknown)
            - L6 Strontium and antimony compounds `strontium-antimony-compounds` (not researched; constrained: unknown)
        - L4 High-temperature box annealing, decarburization and coating line furnaces for GOES `goes-annealing-furnaces` (researched; constrained: unknown)
          - L5 GOES process know-how (inhibitor control, domain refinement, MgO coating chemistry) `goes-process-licences` (researched; terminal: Know-how/IP and tacit process knowledge cannot be decomposed physically; investable upstream items are MgO separator and laser/line equipment.; constrained: yes)
            - L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control) `goes-steelmaking-inhibitors` (not researched; constrained: no)
            - L6 High-purity, controlled-reactivity MgO annealing separator `mgo-annealing-separator` (researched; constrained: unknown)
              - L7 Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) `seawater-magnesium-hydroxide` (not researched; terminal: Mineral or seawater-derived feedstock; constrained: unknown)
              - L7 Rotary kilns, calciners, jet mills and classifiers for fine MgO `mgo-calcining-kilns` (researched; constrained: unknown)
                - L8 Clean, low-contamination kiln lining and heat-resistant alloy tubes `kiln-refractory-lining-high-purity` (not researched; constrained: unknown)
                - L8 Kiln, jet mill and classifier OEMs (see makers) `mgo-kiln-makers-equipment` (not researched; terminal: General machinery with many suppliers.; constrained: no)
                - L8 Wear-resistant ceramic classifier wheels and jet mill liners `jet-mill-classifier-wheels-ceramic` (not researched; terminal: Minor wear parts.; constrained: unknown)
              - L7 Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) `separator-additives` (researched; constrained: unknown)
                - L8 Antimony sulfate and oxychloride `antimony-compounds` (not researched; constrained: unknown)
                - L8 Strontium and barium sulfates `strontium-barium-sulfates` (not researched; terminal: Commodity salts of mined celestite and barite.; constrained: unknown)
                - L8 Titanium dioxide, fine powder grade `titanium-dioxide-fine-grade` (not researched; constrained: no)
            - L6 Phosphate/colloidal-silica tension insulation coating chemistry `goes-insulation-coating` (researched; constrained: unknown)
              - L7 Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate) `metal-phosphate-solutions` (not researched; constrained: no)
              - L7 Chromium-free additives (metal-compound particles, boric/molybdate compounds) and chromic anhydride `coating-additives-chromium-free` (not researched; terminal: Small-volume specialty chemicals; no sourcing data.; constrained: unknown)
          - L5 Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing `hydrogen-atmosphere-and-refractories` (researched; constrained: unknown)
            - L6 FeCrAl, SiC and MoSi2 heating elements and radiant tubes `furnace-heating-elements` (not researched; constrained: unknown)
            - L6 High-alumina and magnesia refractory bricks, castables and ceramic fibre `refractory-bricks-castables-furnace` (not researched; constrained: no)
            - L6 Industrial hydrogen and nitrogen gas supply `industrial-hydrogen-nitrogen-gas` (not researched; terminal: Commodity industrial gas; constrained: no)
            - L6 Turnkey GOES annealing furnace builders `goes-annealing-furnace-builders` (not researched; constrained: unknown)
          - L5 Turnkey continuous decarburizing/coating lines `turnkey-line-vendors` (researched; constrained: unknown)
            - L6 Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems `dcl-furnace-atmosphere-controls` (not researched; constrained: unknown)
        - L4 Laser domain-refinement (scribing) systems for Hi-B GOES `goes-laser-scribing` (researched; constrained: unknown)
          - L5 High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics `high-power-fiber-laser` (researched; constrained: unknown)
            - L6 Fibre splicers and fibre-draw/preform equipment `fibre-laser-assembly-equipment` (not researched; constrained: unknown)
            - L6 Galvanometer scanners, polygon scanners and f-theta lenses `galvo-scanner-optics` (not researched; constrained: unknown)
            - L6 High-power fibre-coupled pump diodes (915/976 nm) `laser-pump-diodes` (not researched; constrained: no)
            - L6 Ytterbium-doped double-clad specialty fibre `yb-doped-fibre` (not researched; constrained: unknown)
        - L4 Laser/mechanical domain-refinement equipment `goes-domain-refinement-lasers` (researched; constrained: unknown)
          - L7 High-power (kW class) continuous-wave fibre/CO2 lasers and scanning optics `industrial-fiber-lasers-kw` (not researched; constrained: no)
        - L4 Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands `goes-inhibitor-slabs` (researched; constrained: no)
          - L5 High-temperature slab reheat furnaces (induction or gas, >1,300 C) `slab-induction-reheat-furnaces` (not researched; constrained: unknown)
          - L5 Slab casters and hot strip mills `hot-strip-mills-casters` (not researched; constrained: unknown)
          - L6 Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control) `goes-steelmaking-inhibitors` (not researched; constrained: no) (seen above)
        - L4 Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel `goes-cold-rolling-mills` (researched; constrained: unknown)
          - L5 Automation, gauge and shape control systems `mill-automation-gauge-shape-control` (not researched; constrained: unknown)
          - L5 Heavy steel castings and forgings for mill housings `heavy-steel-castings-forgings-mill-housings` (not researched; constrained: unknown)
          - L5 Work rolls and backing rolls (tungsten carbide or forged alloy) for 20-high mills `cold-mill-work-rolls-backing-rolls` (not researched; constrained: unknown)
      - L4 Core cutting and stacking lines and slitting/annealing lines `core-lines` (researched; constrained: unknown)
        - L5 Precision cutting knives, servo drives and stacking robots/controls `core-lines-precision-tooling` (not researched; constrained: unknown)
    - L2 On-load tap changers and de-energized tap changers for power transformers `oltc` (researched; constrained: yes)
      - L2 Vacuum interrupters and vacuum circuit breaker poles `vac-interrupter` (researched; constrained: yes)
        - L3 Copper-chromium contact material and ceramic envelopes for interrupters `cu-cr-contact` (researched; constrained: unknown)
          - L4 High-purity alumina powder (95% Al2O3 body grade) `high-purity-alumina-powder` (researched; constrained: unknown) (seen above)
          - L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr `cr-powder` (researched; constrained: unknown)
            - L5 Chromite ore and chromium oxide (Cr2O3) for reduction `chromite-ore-chromium-oxide` (not researched; terminal: Mined raw material; constrained: unknown)
            - L5 Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines `cr-powder-deoxidation-equipment` (not researched; constrained: unknown)
            - L5 Vacuum-grade aluminothermic or electrolytic chromium metal `chromium-metal-vacuum-grade` (not researched; constrained: unknown)
          - L4 Oxygen-free copper powder/billet `cu-powder-ofhc` (not researched; terminal: Commodity metal; constrained: no)
          - L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces `vacuum-brazing-furnaces` (researched; constrained: unknown)
            - L5 Custom vacuum and hydrogen furnace builders `custom-furnace-builders` (not researched; constrained: unknown)
            - L5 Graphite or molybdenum hot zones and insulation `furnace-hot-zones-graphite-moly` (not researched; constrained: unknown)
            - L5 High-vacuum pumps and helium leak detectors for furnaces `vacuum-pumps-leak-test` (not researched; constrained: unknown)
          - L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces `cucr-sintering-furnaces` (researched; constrained: unknown)
            - L5 High-capacity vacuum pump trains `vacuum-pumping-systems-melt` (not researched; constrained: unknown)
            - L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements `vacuum-furnace-hot-zones` (not researched; constrained: unknown)
        - L3 CuCr (copper-chromium) contact material and contact discs `cucr-contact` (researched; constrained: unknown)
          - L4 High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr `cr-powder` (researched; constrained: unknown) (seen above)
          - L4 Oxygen-free copper powder/billet `cu-powder-ofhc` (not researched; terminal: Commodity metal; constrained: no) (seen above)
          - L4 Precision machining and contact-disc finishing `cucr-machining` (not researched; terminal: Generic machining; constrained: no)
          - L4 Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces `cucr-sintering-furnaces` (researched; constrained: unknown) (seen above)
        - L3 High-voltage porcelain, alumina ceramic and silicone-rubber housings `ceramic-porcelain` (researched) (seen above)
        - L3 Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) `metallized-alumina-envelope` (researched; constrained: unknown)
          - L4 High-purity alumina powder (95% Al2O3 body grade) `high-purity-alumina-powder` (researched; constrained: unknown) (seen above)
          - L4 Isostatic/dry presses, high-temperature sintering kilns, precision grinding `ceramic-forming-sintering-equipment` (researched; constrained: unknown) (seen above)
          - L4 Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals `mo-mn-metallization-paste` (researched; constrained: unknown)
            - L5 Manganese powder/oxide and glass frit for metallizing `glass-frit-manganese` (not researched; terminal: Commodity inputs; constrained: unknown)
            - L5 Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder) `molybdenum-oxide-concentrate` (not researched; terminal: Commodity raw material; constrained: no)
            - L5 Nickel electroless and electrolytic plating chemicals `ni-plating-chemicals` (not researched; constrained: no)
          - L4 Vacuum brazing and metallizing (H2 wet atmosphere) furnaces `vacuum-brazing-furnaces` (researched; constrained: unknown) (seen above)
        - L3 OFHC copper, stainless sheet and shield stock `ofhc-copper` (not researched; terminal: Commodity metal; constrained: no)
        - L3 Stainless steel welded or hydroformed metal bellows `vi-bellows` (researched; constrained: unknown)
          - L4 Edge-welding (plasma/laser/TIG) and hydroforming machines for bellows `edge-weld-equipment` (not researched; constrained: unknown)
          - L4 Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm) `stainless-316l-electropolish` (not researched; constrained: unknown)
        - L3 Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems `vi-brazing-furnace` (researched; constrained: unknown)
          - L4 Graphite and molybdenum hot-zone insulation and heating elements `graphite-moly-hot-zone` (not researched; constrained: unknown)
          - L4 High-vacuum pumps (turbo, dry and diffusion) and helium leak detectors `vacuum-pump-leak-test` (not researched; constrained: unknown)
      - L3 Copper-chromium contact material and ceramic envelopes for interrupters `cu-cr-contact` (researched; constrained: unknown) (seen above)
      - L3 Endurance, dielectric and mechanical test rigs for OLTCs `oltc-test-equipment` (researched; constrained: unknown)
        - L4 High-voltage impulse and AC dielectric test sources `hv-impulse-dielectric-test-sources` (not researched; constrained: no)
        - L4 Servo drives, heated oil tanks and data acquisition for endurance benches `servo-drives-hot-oil-chambers` (not researched; terminal: Generic industrial components; constrained: no)
      - L3 Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts) `oltc-precision-machining` (researched; constrained: unknown)
        - L4 Copper-tungsten and silver-plated copper contact stock `copper-tungsten-silver-contact-material` (not researched; constrained: unknown)
        - L4 Glass-fibre epoxy hard-fabric laminate tubes and boards `epoxy-glass-laminate-insulation` (not researched; constrained: unknown)
        - L4 Precision CNC machining and plating lines `cnc-machining-centers` (not researched; terminal: General industrial equipment; constrained: unknown)
    - L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) `tank-cooling` (researched; constrained: unknown)
      - L3 Carbon steel plate and sheet for tanks and radiators `stainless-carbon-steel-plate` (not researched; terminal: Commodity steel; constrained: no)
      - L3 Certified welders `certified-welders-brazers` (not researched; terminal: Labour; constrained: yes)
      - L3 Plate cutting, bending and robotic welding lines; shot blasting and paint lines; stress-relief furnaces `tank-fabrication-equipment` (not researched; constrained: unknown)
      - L3 Radiator panel pressing and seam-welding machines `radiator-panel-pressing-equipment` (not researched; terminal: Niche equipment, no evidence found; constrained: unknown)
    - L2 Transformer board, pressboard and insulation paper (cellulose) `insulation-board` (researched; constrained: unknown)
      - L3 Pressboard and board-forming machines (multi-cylinder formers, hot presses, calendars) `pressboard-paper-machines` (not researched; constrained: unknown)
      - L5 Low-conductivity softwood sulphate (kraft) pulp `softwood-kraft-pulp` (not researched; terminal: Raw material; constrained: unknown) (seen above)
    - L2 Transformer monitoring, DGA sensors, protection relays `gas-monitoring` (researched; constrained: unknown)
      - L3 Gas sensing elements (NDIR, photo-acoustic, GC columns, hydrogen sensors) `gas-sensors` (not researched; constrained: no)
      - L3 Microcontrollers and communications modules `embedded-electronics` (not researched; terminal: Generic electronics; constrained: unknown)
    - L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) `winding-wire` (researched; constrained: unknown)
      - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (researched; constrained: unknown) (seen above)
      - L3 Flat wire rolling/drawing, enamelling ovens and CTC transposing machines `wire-drawing-enamelling-ctc-machines` (not researched; constrained: unknown)
      - L3 High-purity copper cathode / rod `copper-cathode-ofhc` (not researched; terminal: Commodity metal; constrained: unknown)
      - L3 Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper `enamel-varnish-kraft-paper` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades `goes` (researched; constrained: yes) (seen above)
    - L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters `insulating-fluid` (researched; constrained: unknown)
      - L4 High-oleic soybean/rapeseed oil for natural ester `vegetable-oil-ester-feed` (not researched; terminal: Agricultural commodity; constrained: unknown)
      - L4 Hydrotreating/hydrofinishing refinery units `hydrotreating-units` (not researched; constrained: unknown)
      - L4 Naphthenic base oil (special crude and hydrotreating) `naphthenic-base-oil` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) `coil-winding-vpd` (researched; constrained: unknown)
      - L5 Coil winding machines and VPD/vacuum drying autoclaves `transformer-winding-machines` (not researched; constrained: unknown)
      - L5 Impulse generators and HV test equipment `impulse-generator-hv-test-equipment` (not researched; constrained: unknown)
    - L4 Core cutting and stacking lines and slitting/annealing lines `core-lines` (researched; constrained: unknown) (seen above)
  - L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms `mv-switchgear` (researched)
    - L2 CNC laser, punch, press-brake and powder-coat lines `sheet-metal-fab-equipment` (not researched; constrained: no)
    - L2 Cast-resin and porcelain insulators, bus supports and cable terminations `mv-cast-resin-insulators` (not researched; constrained: unknown)
    - L2 Galvannealed / aluminized sheet steel and fabricated enclosures `switchgear-sheet-steel-enclosures` (not researched; terminal: Commodity steel; constrained: no)
    - L2 High-power short-circuit, dielectric and arc-flash test laboratories `switchgear-test-labs` (not researched; constrained: unknown)
    - L2 Transformer monitoring, DGA sensors, protection relays `gas-monitoring` (researched; constrained: unknown) (seen above)
    - L2 Vacuum interrupters and vacuum circuit breaker poles `vac-interrupter` (researched; constrained: yes) (seen above)
    - L3 Copper and aluminum conductor (bar, rod, busbar stock) `copper-bar` (researched; constrained: unknown) (seen above)
    - L3 SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air) `sf6-free` (researched; constrained: unknown)
      - L4 Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals `fluoronitrile-c4fn-c5fk-additives` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 Gas mixing, filling and leak-test equipment `gas-handling-filling-equipment` (not researched; constrained: unknown)
      - L4 High-purity CO2, oxygen and dry air gases `high-purity-co2-o2-dry-air` (not researched; terminal: Commodity industrial gas; constrained: no)
  - L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) `dist-xfmr` (researched)
    - L2 Laminated transformer cores (cut, stacked, step-lap) `core` (researched; constrained: unknown) (seen above)
    - L2 On-load tap changers and de-energized tap changers for power transformers `oltc` (researched; constrained: yes) (seen above)
    - L2 Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators) `tank-cooling` (researched; constrained: unknown) (seen above)
    - L2 Transformer board, pressboard and insulation paper (cellulose) `insulation-board` (researched; constrained: unknown) (seen above)
    - L2 Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) `winding-wire` (researched; constrained: unknown) (seen above)
    - L3 Amorphous metal ribbon (iron-based, e.g. Metglas) `amorphous` (researched; constrained: yes) (seen above)
    - L3 Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades `goes` (researched; constrained: yes) (seen above)
    - L3 Insulating oil: naphthenic mineral oil, natural esters and synthetic esters `insulating-fluid` (researched; constrained: unknown) (seen above)
    - L4 Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) `coil-winding-vpd` (researched; constrained: unknown) (seen above)
    - L4 Core cutting and stacking lines and slitting/annealing lines `core-lines` (researched; constrained: unknown) (seen above)
- L1 Busway, bus duct, UPS, static switches and PDUs (white-space power) `busway-ups-pdu` (researched) (seen above)
- L1 Large power transformers and generator step-up units (>=100 MVA, 115-765 kV) `lpt` (researched) (seen above)
- L1 Medium-voltage switchgear, switchboards, e-houses and power control rooms `mv-switchgear` (researched) (seen above)
- L1 Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations) `dist-xfmr` (researched) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | [note kept private] | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Forgent Power Solutions, Inc. (new to the engine) | NYSE:FPS | unknown (-) | strong | dist-xfmr, mv-switchgear, busway-ups-pdu | Forgent is a recently listed maker of the whole electrical lineup for a data center: transformers, medium-voltage switchgear, switchboards, power distribution units and e-houses. Its 10-K says it makes medium-voltage switchgear and dry-type transformers in-house, which is rare among integrators and  | [note kept private] |
| Powell Industries (new to the engine) | NASDAQ:POWL | unknown (-) | strong | mv-switchgear, busway-ups-pdu | [note kept private] | [note kept private] |
| American Superconductor (AMSC) (new to the engine) | NASDAQ:AMSC | unknown (-) | moderate | dist-xfmr, lpt | [note kept private] | [note kept private] |
| Calumet, Inc. (new to the engine) | NASDAQ:CLMT | unknown (-) | moderate | insulating-fluid | Transformers are filled with naphthenic mineral oil, which only a few refineries worldwide can make to specification. Calumet is one of them: it says it is the only North American specialty maker producing all of naphthenic, paraffinic oils, waxes, solvents, white oils and petrolatums. Transformer o | [note kept private] |
| Cleveland-Cliffs Inc. (new to the engine) | NYSE:CLF | unknown (-) | moderate | goes, goes-process-licences | It is reported as the only US source of GOES (Butler works; the sole-source claim still needs a primary 10-K properties page). Its 10-Q dated 2026-10-20 defines 'GOES' in its glossary, which is verified text. The product could matter at the margin for pricing and tariff protection: US distribution t | [note kept private] |
| Shanghai Huaming Power Equipment (华明装备) (new to the engine) | SZSE:002270 | unknown (-) | moderate | oltc | [note kept private] | [note kept private] |
| Xinxu Copper Industry Technology (new to the engine) | NASDAQ | unknown (-) | moderate | copper-bar | A tiny US-listed Chinese filer whose whole product line is the conductor stock that switchgear and busway are built from: copper busbars, copper rods, electrolytic copper and aluminum bar. Copper bar is not scarce by itself, so this is a pure copper-price and export-demand exposure, not a bottleneck | [note kept private] |
| Apar Industries (new to the engine) | NSE/BSE:APARINDS | unknown (-) | weak | winding-wire | [note kept private] | [note kept private] |
| Aperam S.A. (new to the engine) | Euronext Amsterdam:APAM | unknown (-) | weak | goes, goes-process-licences | The verifier names it the best candidate for upgrade, with small GOES capacity (about 60 kt, Timoteo, Brazil). The 2.5 Mt figure includes stainless. GOES would move earnings only if Western pricing recovers; EU makers currently lack pricing power because of Asian imports and the EU safeguard probe. | [note kept private] |
| CG Power and Industrial Solutions (new to the engine) | NSE/BSE:CGPOWER | unknown (-) | weak | hv-bushings, ri-paper-resin-cores | [note kept private] | NSE/BSE filing for the capex.; Bushing revenue.; Whether this is captive-only. |
| Carborundum Universal Ltd (CUMI) (new to the engine) | NSE (also BSE 513375):CARBORUNIV | unknown (-) | weak | metallized-alumina-envelope | It claims a world number-two merchant position in metallized ceramics (self-description, not verified). Vacuum interrupter envelopes (95% Al2O3, Mo-Mn metallization) could grow with vacuum and SF6-free switchgear and vacuum OLTCs. The product line was not confirmed by any readable result, and cerami | [note kept private] |
| Hammond Power Solutions (new to the engine) | TSX:HPS.A | unknown (-) | weak | dist-xfmr | [note kept private] | [note kept private] |
| Konoshima Chemical Co., Ltd. (dropped by a verifier) (new to the engine) | TSE (Standard):4026 | unknown (-) | weak | goes-mgo-coating, mgo-annealing-separator | [note kept private] | [note kept private] |
| Martin Midstream Partners L.P. (Cross Oil) (new to the engine) | NASDAQ:MMLP | unknown (-) | weak | insulating-fluid | [note kept private] | [note kept private] |
| Shaanxi Baoguang Vacuum Electric Device (宝光股份) (new to the engine) | SSE:600379 | unknown (-) | weak | vac-interrupter, metallized-alumina-envelope, cucr-contact | It is a vertically integrated vacuum-interrupter maker, with metallized ceramics as an emerging line above 10% of 2025 revenue and claimed in-house CuCr. Reported 2025 revenue is about RMB 1.26bn (search summary), more than 1.53m interrupters were sold, and overseas revenue is about 12%. Earnings co | [note kept private] |
| Shaanxi Sirui Advanced Materials (斯瑞新材) (new to the engine) | SSE STAR:688102 | unknown (-) | weak | cucr-contact | [note kept private] | [note kept private] |
| Standex International Corp (Grid Technologies) (new to the engine) | NYSE:SXI | unknown (-) | weak | hv-bushings | The FY2026 10-K says: 'Our grid technologies products include instrument transformers, current sensors and bushings.' It is a primary source read by me and by the verifier. The line has no voltage class, no type (OIP/RIP/resin-paper) and no volume. It is likely small low- and medium-voltage bushings | Bushing voltage class and revenue.; Grid Technologies segment size and growth.; Whether any exposure to HV transformer demand exists. |
| Yash Highvoltage Ltd (new to the engine) | BSE:544310 | unknown (-) | weak | hv-bushings, ri-paper-resin-cores | Bushings are its main business (aggregator description: high-voltage and high-current transformer bushings). It plans about 6,000 more RIP/RIS bushings per year (trade press, management_projection, unverified). Earnings would rise if Indian and export transformer makers need non-GE/non-Hitachi bushi | [note kept private] |

### Private makers to watch

- Maschinenfabrik Reinhausen (MR) (Private, Germany): Market leader in on-load tap changers per the existing shortlist note; few global makers.
- Trench Group (incl. HSP US) (Private equity owned (owner not verified)): One of the few qualified makers at 420-800 kV. It plans EUR 400M of capacity by 2030, and its first 765 kV deliveries from Charlotte are not before early 2028.
- Hitachi Energy (Hitachi Ltd (TSE:6501)): A subsidiary, not separately listed. Capex of about $106M in Tennessee (initial $97M per state release) with a mid-2027 target is management projection.
- Shanxi Yinsheng Technology (Private, China): Silicon-steel MgO separator maker. Claims over 70% of China's domestic share and about 15 kt/yr running (company-promoted, unverified).
- Tateho Chemical Industries (Unresolved: listing not found, may be unlisted): Candidate Japanese MgO separator maker; verifier could not find a securities code.
- Fives, Tenova, John Cockerill, SMS group (Private groups): GOES furnace and processing-line suppliers (about 4-6 vendors with recent GOES line orders), but no furnace-specific lead-time evidence.
- Freudenberg Performance Materials, Ahlstrom, Weidmann, Pfiffner (Freudenberg SE (family); others private): Suppliers of RIS nonwoven web and electrotechnical papers for bushing cores; no constraint evidence.
- Plansee, Doduco (Private): CuCr contact material suppliers, a competitor to Sirui.
- Nordic Paper Holding AB (Coniferous Bidco (delisted after 2025-09-23)): Bushing-grade paper maker, now private. Not investable as a listed name.
- Weidmann Electrical Technology (Switzerland) (Private/family-held): Leading maker of transformer board, pressboard and insulation; insulation demand is pulled through by transformer backlogs. Private (per map hypothesis).
- Virginia Transformer Corp (Private): Large US maker of power and distribution transformers, a main North American supplier.
- Ergon / Nynas / Cross Oil (Private): Spec-grade naphthenic transformer oil makers; Nynas and Ergon private.
- Reifenhauser, Elektrisola, von Roll/Isovolta (Private): Spunbond lines (Reifenhauser) and CTC/insulation specialists, concentrated niches.

### Rejected

- Worthington Steel (WS): Verifier: refuted. It is a buyer and processor of electrical steel, not a GOES maker.
- Forgent Power Solutions (FPS): Verifier: refuted as a maker. It is a transformer maker that consumes GOES. Its 10-K (FY2026-06-30) says new efficiency standards will require amorphous steel in a portion of its products instead of GOES, and amorphous steel costs significantly more. It is a customer and a possible downstream node, not a discovery candidate here.
- Huntsman Corp (HUN): Verified as an epoxy and insulating-resin supplier, but the 10-K does not name RIP or OIP and Advanced Materials is a small part of a large chemical group, so there is no material earnings exposure.
- Park-Ohio Holdings (Ajax Tocco/Magnethermic): Not new to the engine, and induction heating furnace link to GOES is low confidence. SEC full-text search for induction heating returned nothing useful. No constraint evidence.
- Nippon Steel, JFE Holdings, POSCO Holdings, Baosteel: [note kept private]
- JSW Steel: GOES via a JV with JFE is not yet material and its status is unverified.
- thyssenkrupp AG: GOES output is being cut because of Asian imports, the sale of the steel unit was called off in May 2026, and the electrical steel unit is immaterial to a large conglomerate.
- Ansteel / TISCO, Jiugang, Shougang Co., Hunan Valin: Ansteel/TISCO dropped by the verifier (two firms merged into one node, aggregator evidence only). Jiugang is R&D-stage. Shougang's GOES may sit in an unlisted group unit. Valin needs an exchange announcement. No primary evidence for any.
- Stalprodukt S.A.: No evidence that it makes rather than processes GOES; ticker not re-verified.
- Siemens Energy, GE Vernova, Hitachi Energy (Hitachi Ltd), Eaton, Siemens AG, ABB, Mitsubishi Electric, Kyocera, Meidensha: [note kept private]
- Hubbell (HUBB): The only verified item is a distribution-class utility bushing in a list. It is not an HV condenser bushing and has no link to the core node.
- Hyosung Heavy Industries, Henan Pinggao Electric, Sieyuan Electric: Likely users or buyers of tap changers, interrupters and bushings rather than makers. The evidence is vendor lists and syndicated press releases.
- Chengdu Xuguang Electronics (600353): [note kept private]
- Ube Material Industries, Maruwa, Jiangyin Electrical Alloy, ABB in-house CuCr: No evidence of the products; verifier dropped. Tateho Chemical has an unresolved listing and may be unlisted, so it is out of scope until verified.
- Modison Ltd: Marketplace listing only; CuCr volume unverified; ticker not checked.
- Andritz, Danieli, Chugai Ro, Primetals/MHI: Annealing-furnace equipment makers are large, diversified, and show no furnace-specific shortage or lead-time evidence.
- Eaton, Hubbell, GE Vernova, ABB, Siemens, Siemens Energy, Schneider, Hitachi, Mitsubishi Electric, Vertiv, nVent: [note kept private]
- Hyosung Heavy, HD Hyundai Electric, LS Electric, Iljin, TBEA, Sieyuan, China XD, CG Power, Hitachi Energy India, TARIL: Real transformer and switchgear makers but no primary-source evidence read in this pass (no SEC filings; web budget not used); left as unverified for a follow-up with exchange filings. CG Power is already on the shortlist.
- Riot Platforms (ESS Metron): Switchgear is captive to a bitcoin miner; not a merchant maker.
- AZZ Inc: Switchgear and bus duct in a coatings-dominated company; no constraint evidence and thesis immaterial.
- Kadant, Valmet, Andritz, Oerlikon, Nordson: Paper and nonwoven machine suppliers; creping and spunbond equipment shows no concentration or shortage; general-machinery exposure.
- SECO/WARWICK, PVA TePla, ULVAC, Shimadzu, Centorr/AMETEK: Vacuum furnace builders: fragmented, no shortage or pricing-power evidence for interrupter brazing.
- IPG Photonics, nLIGHT, Coherent, Raycus, Han's Laser: Laser sources show price cuts and share loss to Chinese makers; no shortage.
- Huntsman, Olin, Westlake, Nan Ya, Kukdo: Epoxy is in overcapacity; bushing epoxy a trivial share of revenue; Huntsman already known to the engine.
- Worthington Steel, Cleveland-Cliffs, Aperam, Standex, Baoguang, Sirui, Huaming, Konoshima, CUMI: Already on the engine's earlier shortlist or known; Worthington Steel core-cutting share unverified.
- TiO2, borate, rare-earth and colloidal silica makers (Tronox, Chemours, Rio Tinto, Nissan Chemical, etc.): GOES additive use unconfirmed; commodity suppliers where the part is immaterial.
- Copper rod makers (Freeport, Southern Copper, Steel Dynamics, Mueller, Aurubis, KGHM, Prysmian): Large miners and cable makers; conductor stock is not a bottleneck and the part is immaterial to them.
- Pioneer Power, Flex, IES, Accelevation, AirJoule, EnerSys, Sanmina: Contractors, EMS or battery firms where the white-space power part is not a constrained product or evidence is thin.

### Chain findings

- The clearest hard constraint is at the transformer level, not the materials level. A Presidential proclamation quoted in the US Steel 10-K says transformers are in short supply, and steel derivative tariffs were extended to certain transformers. Wood Mackenzie lead times (128 weeks for power transformers, 144 weeks for GSUs) are hypothesis.
- GOES is regionally tight, not globally tight. The US is the supply-constrained region (Cleveland-Cliffs Butler is the only US source; expansion finishes early 2028, DOE schedule 2029). China has surplus low-end capacity (prices near the bottom in April 2026, more than 2 Mt more awaiting commissioning 2026-2030), and thyssenkrupp cut GOES output in Europe because of Asian imports. Premium domain-refined Hi-B is held by about 4-6 firms (Nippon Steel, JFE, POSCO, Baosteel, thyssenkrupp, partly Cliffs), which is not verified.
- [note kept private]
- OLTC is the most concentrated node (top 3 about 82.5% of revenue, a broker-derived figure), and the one listed non-captive maker found is Huaming. MR is family-owned. OLTC lead times conflict (10-16 weeks marketed by MR versus 65-90 weeks for vacuum OLTCs per a single estimate), so the bottleneck is unproven.
- Upstream materials nodes (CuCr, ceramic envelopes, MgO separator, nonwoven web, crepe paper) show no shortage, allocation or price-increase evidence. Baoguang's own report cites price pressure in vacuum switches. These nodes are plausible suppliers rather than demonstrated bottlenecks. Do not treat them as constraints without new evidence.
- [note kept private]
- [note kept private]
- The binding constraints are finished-equipment capacity (large power and distribution transformers, MV switchgear), not the upstream sub-parts. For nearly every node mapped upstream (alumina powder, brazing and sintering furnaces, spunbond lines, kilns, lasers, cold-rolling mills, epoxy) the pass found no shortage evidence, and several (lasers, epoxy) show overcapacity and price pressure.
- SEC filings confirm integrated US data-center electrical makers: Forgent (10-K, FY ended June 2026) says it makes MV switchgear and dry-type transformers in-house to offer short lead times, and Powell (10-K filed 2026-11-17) lists PCRs, e-houses, arc-resistant switchgear and MV breakers; both are new to the engine and not on the earlier shortlist.
- Vertical integration is the differentiator: companies that make both transformers and switchgear in-house (Forgent) can quote shorter lead times than integrators that buy transformers, which links the dist-xfmr and mv-switchgear nodes.
- [note kept private]
- Naphthenic transformer oil is a niche inside refiners: Calumet and Martin Midstream (Smackover, 7,700 bpd) are the US-listed makers found, but transformer oil is a small part of their output and the filings do not quantify it.
- [note kept private]
- [note kept private]
- Cross-links: busbar/switchgear parts share copper and silver inputs with the vacuum interrupter chain nodes (cu-cr-contact, Baoguang), and vacuum furnace makers (PVA TePla, SECO/WARWICK, ALD/AMG) also appear in the gas-turbine and aero-engine chains' LMC furnace nodes, competing for the same furnace capacity.

## Dropped by verifiers (59)

- Ansteel (Angang Steel) and Taiyuan Iron & Steel (TISCO) (goes): Two distinct companies merged into one node; the only evidence is an aggregator listing, so defaulting to drop/unverified. Revisit if a filing is found.
- Worthington Steel, Inc. (goes): Not a GOES maker; buyer/processor. Drop from the maker list (could be a downstream node).
- Forgent Power Solutions, Inc. (goes): Consumer of GOES, not a maker. Drop from maker list.
- Ube Material Industries, Ltd. (goes-mgo-coating): Only evidence is an unverified-assignee patent and training knowledge: default to drop.
- Konoshima Chemical Co., Ltd. (mgo-annealing-separator): Contradictory to goes-mgo-coating verdict of keep_flagged: both rest on the same no-evidence basis; default drop here, but could be upgraded in the other node if a primary source on separator supply a
- Ube Material Industries, Ltd. (mgo-annealing-separator): No evidence; drop.
- Siemens Energy (hv-bushings): No evidence at all that it makes bushings. As a transformer OEM it is a buyer, so drop from the maker list; keep only as a customer.
- GE Vernova (hv-bushings): The entry itself says GEV is a buyer of HV bushings, so it is a customer, not a maker, on the hv-bushings node. The Sesto San Giovanni claim on the other node is separate (see below). The product is r
- Henan Pinggao Electric (vac-interrupter): Only evidence is a market-report vendor list; Pinggao is an HV switchgear maker and likely a consumer of interrupters.
- Xuguang Electronics (旭光电子) (cucr-contact): [note kept private]
- Jiangyin Electrical Alloy (江阴电工合金) (cucr-contact): No CuCr evidence and no ticker; filing was not opened.
- Chengdu Xuguang Electronics (旭光电子) (metallized-alumina-envelope): Do not infer interrupter envelopes from its AlN/HTCC ceramics. Dropped from this node; kept under vac-interrupter as flagged.
- ABB (in-house) (cucr-contact): [note kept private]
- Maruwa Co (5344) (metallized-alumina-envelope): No evidence of interrupter envelopes; evidence URL belongs to a different company.
- AMG Critical Materials (AMG Chrome / Delachaux are named on sister chains) (cr-powder): The entry itself says 'possible feedstock, not confirmed for CuCr powder'. Aluminothermic chromium metal is a lump/granule metal, not the fine powder this node needs, so it is a different grade. No pr
- Shaanxi Baoguang and Chengdu Xuguang (high-purity-alumina-powder): Captive in-house powder preparation for their own vacuum interrupter ceramic envelopes is not a merchant supplier of HPA powder. They are consumers of the powder. Chengdu Xuguang is not shown as liste
- ULVAC Inc (vacuum-brazing-furnaces): The entry admits it has no evidence and was a map-record guess. Its source URL is an unrelated SECO/WARWICK page. Drop until a primary ULVAC brazing furnace source is found.
- Amtech Systems (BTU International) (vacuum-brazing-furnaces): The cited 10-K says it makes controlled-atmosphere and horizontal diffusion furnaces for electronics and semiconductor. That is a different type of furnace, not vacuum brazing. The entry itself says i
- CVD Equipment Corp (vacuum-brazing-furnaces): Search showed the 10-K exists (SIC 3559) but no product quote on vacuum brazing. CVD is a CVD/material-deposition and high-temperature furnace maker; brazing is unproven. Evidence class hypothesis is 
- Nippon Steel (goes-domain-refinement-lasers): The map node is the laser equipment. Nippon Steel is a captive user of domain-refinement lasers on its own steel, not a seller of laser machines. Patent cited has no confirmed assignee. This is a buye
- Baoshan Iron & Steel (Baosteel) (goes-domain-refinement-lasers): Same: a steelmaker that uses scribing lines, not a laser machine seller. The cited Chinese search snippet mentions Baosteel as a silicon-steel maker only.
- Pioneer Power Solutions (dist-xfmr): Not a transformer maker per the proposer's own note and no hit. Drop from dist-xfmr. Whether it makes switchgear was not confirmed here either.
- Hammond Power Solutions (lpt): Drop from lpt (large power transformers). Keep for dist-xfmr.
- Jeryong Electric (core): The 'likely captive cores' claim is inference only. Drop from core.
- TechPrecision Corp (Ranor) (tank-cooling): Filing text shows heavy fabrication for defense/industrial only; SEC phrase search for transformer in the 10-Q returned nothing. No transformer-tank evidence.
- Mayville Engineering Company (tank-cooling): SEC quote search for transformer in the 10-K returned no hits; generic weldments contractor with no transformer-tank link.
- Preformed Line Products (bushing-housings): 10-K confirms polymer insulators for overhead line hardware only (verified quote), which is not a transformer bushing housing. Different product.
- Broadwind, Inc. (tank-cooling): No transformer link in filings (0 hits).
- LiquidMetal Technologies Inc. (Hangzhou JV) (amorphous): JV formed to develop an amorphous metal products facility; bulk metallic glass, not Fe-based transformer ribbon; OTC. Not a maker of this part.
- Norsk Hydro (copper-bar): Aluminum extrusion ingot/rod, not copper bar; wrong material for a copper-bar node unless the node covers aluminum bar, and no source cited.
- M&I Materials (MIDEL) (insulating-fluid): No listing; ownership guess is wrong or unverified. Keep as private maker only if separately sourced.
- Hubbell Inc (Haefely Test AG) (oltc-test-equipment): Hubbell's 10-K for FY2021 records a 2019 gain on the disposition of the Haefely business. Haefely is no longer a Hubbell subsidiary. The cited HEICO URL is irrelevant.
- CECO Environmental Corp (Flexible Solutions / FSP) (vi-bellows): Industrial duct and fabric expansion joints, metal hose; different grade from thin-wall vacuum bellows, as the finding itself says.
- Eagle Industry (EKK), NOK group (vi-bellows): Source is an Alibaba product page with no evidence; a subsidiary with no standalone listing, and the parent link is unverified.
- Centorr Vacuum Industries (vi-brazing-furnace): No evidence of interrupter brazing; a high-temperature furnace maker, inferred only. The engine known list also puts Centorr under private, so ownership is inconsistent.
- SCI Engineered Materials (ceramic-forming-sintering-equipment): The 10-Q quote says the company uses its own presses and kilns for production. It is a user of this equipment, not a maker.
- Elantas (Altana AG) (bushing-epoxy-system): Not public, so out of scope for public makers. The cited evidence is the Huntsman filing, which does not mention Elantas.
- Siemens (High-Power Testing Laboratory, Berlin) (coil-winding-vpd): A short-circuit test lab is not coil winding or vapour phase drying.
- Worthington Steel (Tempel) (core-lines): A processor and buyer of such lines, not a machine builder.
- Friedman Industries (core-lines): Operator of carbon steel lines, not a builder of electrical-steel core lines.
- Kobe Steel / IHI / Nippon Steel Engineering (goes-cold-rolling-mills): A bundled entry with no source and no silicon-steel link. It does not name a single maker and cannot be checked as written.
- Albany International (crepe-paper-machines): Consumable fabric supplier, not a machine maker; drop for this node.
- Jiuquan Iron & Steel (Jiugang) (goes-inhibitor-slabs): Not shown to make GOES; drop until a source appears.
- Tata Steel / Cogent Power (goes-inhibitor-slabs): Likely no current GOES output; drop.
- Nuburu (high-power-fiber-laser): Own FY2024 10-K refers to the business 'Prior to the Foreclosure': its laser assets were foreclosed on, and it makes blue lasers, not 1070 nm kW fibre sources. Listing status in Dec 2026 not confirmed
- Laser Photonics Corp (high-power-fiber-laser): Builds low-power fibre laser marking and cleaning systems (it buys the sources). A systems maker, not a kW fibre source maker.
- John Cockerill India (hydrogen-atmosphere-and-refractories): No public listing and no public parent (Belgian private group). Furnace-builder contract from a trade-press snippet only; cannot be a public maker.
- Sandvik AB (Kanthal heating elements) (hydrogen-atmosphere-and-refractories): Replace with Alleima AB (Tube, Strip, Kanthal divisions). Sandvik is not the maker. Confirm Alleima ownership and ticker in a primary source before use.
- Sieyuan Electric (gas-monitoring): Different product (protection relays), not online DGA monitors; drop for this node absent evidence.
- Meidensha Corporation (ceramic-porcelain): Buyer/assembler of the part, not a ceramic maker; keep as interrupter maker on another node.
- 3M (Novec 4710/5110 originator, exiting PFAS) (sf6-free): Discontinued as of end-2025 per own listed claim; historical originator only.
- Solvay/Syensqo (sf6-free): No role in switchgear gas shown; SEC search found no support.
- Chemours (sf6-free): No evidence of SF6-replacement gas supply.
- ICL Group Ltd (separator-additives): Spot check 2026-12-11: ICL's own pages and 20-F describe bromine, potash, phosphate and magnesium. I found no boric acid or borate production, and boron is mainly made by Eti Maden and Rio Tinto. The 
- Pioneer Power Solutions (busway-ups-pdu): Confirmation 2026-12-11: The FY2025 10-K lists UPS systems only as an item under power generation equipment and service. The same entry says 'UPS systems from major manufacturers', and the 10-K says i
- Powell Industries (busway-ups-pdu): Confirmation 2026-12-11: makes MV/LV switchgear, bus duct systems (480-38,000 V) and power control room substations, not this part; listed under mv-switchgear instead.
- Cleveland-Cliffs Inc. (core): Confirmation 2026-12-11: makes Grain-oriented electrical steel (GOES) and NOES, plus a planned transformer plant, not this part; listed under goes instead.
- Forgent Power Solutions (core): Confirmation 2026-12-11: makes Power transformers and switchgear that use cores bought from outside, not this part; listed under dist-xfmr instead.
- Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) (goes): Confirmation 2026-12-11: Park-Ohio makes induction heating and melting equipment, not electrical steel. The filing only names electrical steel processing as an end market. At most it might supply furn

