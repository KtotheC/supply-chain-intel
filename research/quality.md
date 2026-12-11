# Data quality

How well is each claim backed? Every "company X makes part Y" entry is scored by the strongest evidence behind it. Rejected (dropped) claims are not counted.

## The four confidence levels

| Level | Meaning |
|---|---|
| filing | The company's own SEC filing says it makes or supplies the part (or a verified product check rests on an SEC filing). Strongest. |
| company | The product was confirmed from a primary source with a real link (company site or release, exchange filing, patent, government), or a verifier kept it with a verified source that has a real link. |
| plausible | An adversarial verifier reviewed the claim and kept it, but no primary source confirms the product. |
| unconfirmed | Never checked, or only data-aggregator pages (stockanalysis, Wikipedia, LinkedIn and similar), or no source. |

## Makers by confidence, per chain

| Chain | Makers | filing | company | plausible | unconfirmed | Public: filing | company | plausible | unconfirmed | Conflicts |
|---|---|---|---|---|---|---|---|---|---|---|
| aero-engines | 653 | 66 | 8 | 304 | 275 | 66 | 8 | 304 | 68 | 5 |
| ai-chips | 943 | 133 | 20 | 405 | 385 | 133 | 20 | 405 | 193 | 8 |
| cooling | 454 | 60 | 4 | 196 | 194 | 60 | 4 | 196 | 67 | 10 |
| electrical-distribution | 506 | 43 | 6 | 220 | 237 | 43 | 6 | 220 | 77 | 1 |
| gas-turbines | 819 | 70 | 17 | 363 | 369 | 70 | 14 | 362 | 120 | 5 |
| optical | 677 | 76 | 12 | 370 | 219 | 76 | 12 | 368 | 52 | 4 |
| rare-earth-magnets | 242 | 25 | 15 | 105 | 97 | 25 | 15 | 105 | 23 | 4 |
| **All** | 4294 | 473 | 82 | 1963 | 1776 | 473 | 79 | 1960 | 600 | 37 |

Public means a listed company or a subsidiary of one. A conflict means the SEC filing suggests the company buys the part rather than making it, or the verifier found the product claim false. Companies listed in the parts dataset only as buyers (no triage) count as buyers.

## Structural checks

| Chain | Parts | Researched | Missing parents | Unreachable | Level-1 without parents | Duplicate names | Dangling cross-links | Links to unloaded chains |
|---|---|---|---|---|---|---|---|---|
| aero-engines | 247 | 82 | 0 | 0 | 0 | 3 | 31 | 1 |
| ai-chips | 292 | 94 | 0 | 0 | 0 | 0 | 13 | 14 |
| cooling | 142 | 51 | 0 | 0 | 0 | 0 | 2 | 0 |
| electrical-distribution | 173 | 59 | 3 | 0 | 0 | 1 | 3 | 0 |
| gas-turbines | 257 | 77 | 0 | 0 | 0 | 0 | 3 | 2 |
| optical | 227 | 78 | 0 | 0 | 0 | 0 | 6 | 0 |
| rare-earth-magnets | 113 | 28 | 0 | 0 | 0 | 0 | 12 | 3 |

### Parts that point to a parent that does not exist

(part -> missing parent)

- **electrical-distribution**: goes -> transformer-cores; hv-bushings -> power-transformers; oltc -> power-transformers

### Parts that cannot be reached from the top of the chain

None.

### Level-1 parts with no parents

None.

### Parts with the same name

(ids sharing a name)

- **aero-engines**: high-current-dc-power-supplies, high-current-dc-power-supplies-var-esr; isothermal-dies-tzm, isothermal-forging-dies; zircon-flour-aero, calcined-zircon-flour
- **electrical-distribution**: porcelain-clay-feldspar, porcelain-clay-feldspar-quartz

### Cross-links to a part that does not exist in a loaded chain

(part -> chain/part)

- **aero-engines**: bearing-steels-si3n4 -> cooling/bearings-seals; bearing-steels-si3n4 -> electrical-distribution/bearing-steels-si3n4; colloidal-silica-binders -> gas-turbines/ceramic-cores-gt; compressor-airfoils-cases -> aero-engines/hot-section-airfoils; copper-crucibles-electrodes -> gas-turbines/vim-var-furnaces-bearing; core-am-printers -> gas-turbines/core-additive-ceramic-printers; ct-inspection-cores -> ai-chips/unknown; custom-furnace-builders-cvi -> gas-turbines/ald-vacuum-technologies; custom-furnace-builders-cvi -> optical/cvd-equipment; cvi-furnaces-cmc -> ai-chips/unknown; forging-presses -> gas-turbines/rolled-rings; furnace-controls-software-var -> gas-turbines/vim-var-esr-furnaces; high-purity-graphite-hot-zones -> gas-turbines/graphite-hot-zones-cvi; induction-heating-furnaces-forging -> gas-turbines/induction-heating-furnaces-forging; investment-wax-binders -> gas-turbines/investment-wax-binders; large-fabricated-vessels-melt -> gas-turbines/vim-var-esr-furnaces; main-shaft-bearings -> cooling/bearings-seals; main-shaft-bearings -> electrical-distribution/silicon-nitride-substrates; main-shaft-bearings -> gas-turbines/ati-forgings-or-superalloy; mod-hpt -> gas-turbines/aeroderivative-gas-turbines; plasma-spray-powder-agglomeration -> gas-turbines/zinc-arc-spray; polycarbosilane-precursor -> gas-turbines/sic-fibre-precursor-polycarbosilane; powder-screening-inspection -> gas-turbines/hoganas; superalloy-master-alloy -> gas-turbines/vim-var-esr-furnaces; superalloy-melt-stock -> gas-turbines/cobalt-superalloy; superalloy-melt-stock -> gas-turbines/sx-castings; superalloy-melt-stock -> gas-turbines/vim-var-esr-furnaces; sx-turbine-blades-aero -> ai-chips/unknown; sx-turbine-blades-aero -> gas-turbines/competing_use; ticl4-chlorination-feedstock -> gas-turbines/rutile-titanium-slag; titanium-mill-products -> gas-turbines/vim-var-esr-furnaces
- **ai-chips**: abf-spherical-silica-filler -> ai-chips/fused-silica-alumina-flours; bonder-precision-motion-stages -> optical/hiwin-and-aerotech-motion; crystal-growth-wafering-equipment -> optical/pva-tepla-crystal-growth; electronic-specialty-gases -> gas-turbines/high-purity-argon-helium-atomizing-gas; euv-lithography -> optical/cvd-sic-coating-and-purification; euv-lithography -> optical/high-power-fiber-laser; euv-optics-zeiss -> optical/fused-silica-flour-feed; japanese-servo-motors-controllers -> optical/Hiwin Mikrosystem (maker overlap); polysilicon-feedstock -> ai-chips/graphite-hot-zones-cvi; precision-ceramics-esc-quartz-parts -> aero-engines/ceramic-sintering; rf-power-gas-delivery -> ai-chips/process-control-mfc-cvi; semi-grade-acids-solvents-wet-chem -> ai-chips/potassium-hydroxide-fluoride; uv-nonlinear-crystals -> optical/faraday-rotator-crystals
- **cooling**: cold-plates -> cooling/cdu-coolant-distribution; leak-test-skiving -> aero-engines/vacuum-furnaces
- **electrical-distribution**: busway-ups-pdu -> electrical-distribution/hubbell-note; goes-domain-refinement-lasers -> ai-chips/unknown; vi-brazing-furnace -> aero-engines/vacuum-furnaces
- **gas-turbines**: compressor-airfoils -> aero-engines/airfoil-machining; generator-retaining-rings -> aero-engines/large-forgings; high-temp-thermocouples-pyrometers -> aero-engines/ametek-engine-sensors
- **optical**: fiber-arrays-fau -> ai-chips/fabrinet; ito-target-makers-scrap-supply -> ai-chips/sputtering-targets; laser-submounts-ceramic-packages -> ai-chips/unknown; mo-synthesis-alkyl-feedstock -> ai-chips/mocvd-precursors; mocvd-quartzware-showerheads -> ai-chips/high-purity-quartz-sand-feed; optical-module-contract-manufacturing -> ai-chips/fabrinet
- **rare-earth-magnets**: cobalt-for-smco -> cooling/smco; magnet-field-presses-strip-casters -> electrical-distribution/vacuum-furnaces-heat-treat; ndfeb-ex-china-equipment-builders -> ai-chips/vacuum-pumps-and-exhaust-scrubbers; ndfeb-ex-china-equipment-builders -> electrical-distribution/debinding-sintering-furnaces; ndfeb-ex-china-equipment-builders -> gas-turbines/vacuum-hydrogen-furnaces; rare-earth-mining-concentrate -> aero-engines/zircon-mineral-sands; rare-earth-mining-concentrate -> cooling/datacenter-cooling-motors-fans; rare-earth-mining-concentrate -> cooling/rare-earth-magnets; samarium-oxide-metal -> aero-engines/smco-torque-motors; samarium-oxide-metal -> cooling/rare-earth-magnets; samarium-oxide-metal -> optical/isolator-magnets; vacuum-pumping-chambers-strip-caster -> aero-engines/vacuum-pumps-and-exhaust-scrubbers-cvi

### Cross-links to chains that are not loaded (not necessarily errors)

(part -> chain/part)

- **aero-engines**: high-purity-graphite-hot-zones -> optical-interconnect/graphite-hot-zones-cvi
- **ai-chips**: deposition-precursors-targets -> nodes/cobalt; deposition-precursors-targets -> nodes/hafnium; deposition-precursors-targets -> nodes/indium-itos-scrap-recycling; deposition-precursors-targets -> nodes/mask-blank-sputter-targets-films; deposition-precursors-targets -> nodes/tantalum; deposition-precursors-targets -> nodes/tungsten; electronic-specialty-gases -> optical-interconnect/electronic-specialty-gases; euv-light-source -> optical-interconnect/high-power-fiber-laser; ion-beam-figuring-and-multilayer-coating-tools -> optical-interconnect/ion-beam-deposition-tools; rf-power-gas-delivery -> optical-interconnect/mocvd-gas-delivery-mfc; silicon-wafers-300mm -> optical interconnect/cvd-sic-coating-and-purification; silicon-wafers-300mm -> optical interconnect/high-purity-quartz-graphite-crucibles-indium; silicon-wafers-300mm -> optical interconnect/mocvd-quartzware-showerheads; silicon-wafers-300mm -> optical interconnect/photonics-soi-wafers
- **gas-turbines**: load-cells-strain-gauges -> jet-engines/strain-gauge-pressure-sensing-elements; load-cells-strain-gauges -> jet-engines/thrust-load-cells-data-acquisition
- **rare-earth-magnets**: heavy-rare-earths-dy-tb -> data-center-cooling/heavy-rare-earths-dy-tb; heavy-rare-earths-dy-tb -> data-center-cooling/rare-earth-extractants-acids; heavy-rare-earths-dy-tb -> data-center-cooling/rare-earth-metal-vacuum-reduction-furnaces

### Conflicts: filing suggests the company buys the part, or verifier refuted the product

(part: company: reason)

- **aero-engines**: carbon-fibre-prepreg: Albany International (AEC, blade and case preform weaver; buyer): SEC filing suggests ALBANY INTERNATIONAL CORP /DE/ buys or uses this part rather than making it; composite-tooling-looms: Albany International (Albany Engineered Composites / ASC): SEC filing suggests ALBANY INTERNATIONAL CORP /DE/ buys or uses this part rather than making it; fused-silica-alumina-flours: 3M (fused silica business divested June 2025): SEC filing suggests 3M CO buys or uses this part rather than making it; mod-lpt: GE Aerospace (incl. Avio Aero, Colibrium Additive/AP&C): SEC filing suggests GENERAL ELECTRIC CO buys or uses this part rather than making it; titanium-mill-products: Howmet Aerospace: Verifier found the product claim false
- **ai-chips**: air-bearing-stages-motion: ASML Holding: SEC filing suggests ASML HOLDING NV buys or uses this part rather than making it; bonder-vision-optics: Cognex Corporation: SEC filing suggests COGNEX CORP buys or uses this part rather than making it; cowos-advanced-packaging: Intel Foundry (EMIB / EMIB-T / Foveros): SEC filing suggests INTEL CORP is unrelated to this part rather than making it; electronic-specialty-gases: Linde plc: SEC filing suggests LINDE PLC buys or uses this part rather than making it; euv-photoresist-chemicals: Entegris: Verifier found the product claim false; hpq-quartz-crucibles: Ferroglobe PLC: SEC filing suggests Ferroglobe PLC buys or uses this part rather than making it; polysilicon-feedstock: Daqo New Energy Corp.: Verifier found the product claim false; silane-sizing-chemicals: Dow (DOWSIL Z-series silanes): SEC filing suggests DOW INC. buys or uses this part rather than making it
- **cooling**: cold-plates: AAON (BASX): SEC filing suggests AAON, INC. buys or uses this part rather than making it; fin-tube-coils: Ampco-Pittsburgh (Aerofin, Air & Liquid segment): SEC filing suggests AMPCO PITTSBURGH CORP buys or uses this part rather than making it; mag-bearing-motors: Garrett Motion Inc.: Verifier found the product claim false; ndfeb-magnets: Evolution Metals & Technologies Corp.: SEC filing suggests Evolution Metals & Technologies Corp. buys or uses this part rather than making it; ndpr-metal-alloy: ReAlloys Inc.: SEC filing suggests REALLOYS INC. buys or uses this part rather than making it; power-semis-sic-igbt: onsemi: SEC filing suggests ON SEMICONDUCTOR CORP buys or uses this part rather than making it; rdhx: Super Micro Computer: SEC filing suggests Super Micro Computer, Inc. buys or uses this part rather than making it; refrigerants: Dow Inc.: SEC filing suggests DOW INC. buys or uses this part rather than making it; samarium-cobalt: Arnold Magnetic Technologies (RECOMA SmCo): SEC filing suggests Compass Diversified Holdings buys or uses this part rather than making it; thin-gauge-electrical-steel: Worthington Steel: SEC filing suggests Worthington Steel, Inc. buys or uses this part rather than making it
- **electrical-distribution**: sf6-free: GE Vernova: SEC filing suggests GE Vernova Inc. buys or uses this part rather than making it
- **gas-turbines**: ceramic-cores-shell: Howmet Aerospace (captive cores): SEC filing suggests Howmet Aerospace Inc. buys or uses this part rather than making it; inlet-exhaust-emissions: Parker-Hannifin (filtration): SEC filing suggests Parker-Hannifin Corp is unrelated to this part rather than making it; sic-substrates: onsemi: SEC filing suggests ON SEMICONDUCTOR CORP buys or uses this part rather than making it; tungsten: Blue Moon Metals Inc.: SEC filing suggests Blue Moon Metals Inc. buys or uses this part rather than making it; tungsten: Guardian Metal Resources plc: SEC filing suggests Guardian Metal Resources PLC buys or uses this part rather than making it
- **optical**: cpo-optical-engines: Himax Technologies: SEC filing suggests Himax Technologies, Inc. is unrelated to this part rather than making it; laser-submounts-ceramic-packages: Broadcom, MACOM (buyers only): SEC filing suggests Broadcom Inc. buys or uses this part rather than making it; mocvd-gas-delivery-mfc: CVD Equipment Corp: SEC filing suggests CVD EQUIPMENT CORP buys or uses this part rather than making it; vgf-crystal-growth-furnaces: AXT Inc / Beijing Tongmei Xtal (in-house): SEC filing suggests AXT INC buys or uses this part rather than making it
- **rare-earth-magnets**: heavy-rare-earths-dy-tb: Critical Metals Corp. (Tanbreez, Greenland): Verifier found the product claim false; heavy-rare-earths-dy-tb: IMC Rare Earths Ltd: Verifier found the product claim false; heavy-rare-earths-dy-tb: Ramaco Resources, Inc.: Verifier found the product claim false; heavy-rare-earths-dy-tb: Rare Earths Americas, Inc.: Verifier found the product claim false

## Researched parts with makers but none confirmed

These parts were researched and have listed makers, but no maker reaches the filing or company level.

- **aero-engines** (39): bearing-steels-si3n4, carbon-fibre-furnaces-oxidation-ovens, coating-equipment-aero, colloidal-silica-binders, composite-autoclaves, composite-tooling-looms, copper-crucibles-electrodes, core-am-printers, core-injection-tooling, ct-inspection-cores, engine-test-cells, furnace-controls-software-var, fused-silica-alumina-flours, graphite-hot-zones-cvi, heavy-rare-earth-separation-yttrium, high-current-dc-power-supplies, high-purity-graphite-hot-zones, hip-and-extrusion-equipment, hip-gps-ceramic-sintering, investment-wax-binders, jacquard-loom-builders, kroll-reactors-distillation, large-fabricated-vessels-melt, mod-compressor, plasma-spray-powder-agglomeration, polycarbosilane-precursor, powder-screening-inspection, press-fabrication-heavy-castings, repair-equipment, rhenium-moly-roaster-recovery, rtm-presses-moulds, si3n4-powder, sic-fibre, sic-fibre-precursor-polycarbosilane, vacuum-pumping-systems-melt, vim-crucibles-refractories, vim-var-esr-furnaces, vim-var-furnaces-bearing, ytterbium-oxide
- **ai-chips** (34): abf-coating-lamination-equipment, abf-epoxy-resin-hardener, abf-spherical-silica-filler, arc-fusion-crucible-furnaces, bonder-heater-head-ceramics, cleanroom-test-wafers-reference-standards, cnt-pellicle-membranes, crystal-growth-wafering-equipment, ebeam-electron-detectors-scintillators, ebeam-electron-emitters, ebeam-multibeam-aperture-micro-optics, euv-co2-drive-laser, euv-collector-mirror, euv-mirror-metrology-interferometry, euv-tin-droplet-generator, film-coating-lamination-equipment, glass-yarn-furnace-bushings, high-precision-looms, hpq-quartz-crucibles, low-cte-glass-cloth, mature-node-litho-steppers, polysilicon-feedstock, rdl-dielectrics-polyimide, resist-clean-synthesis-plant, resist-photoacid-generators-monomers, semi-grade-acids-solvents-wet-chem, silane-sizing-chemicals, spherical-silica-filler, spruce-pine-hpq-ore, synthetic-fused-silica-feed, tsv-plating-chemistry, underfill-mold-compounds, uv-nonlinear-crystals, vacuum-pumps-abatement
- **cooling** (24): brazing-sheet-fin, cab-brazing-furnaces, cab-furnace-components, cladding-rolling-mills, cold-rolling-mills-thin-strip, fluoride-reactors-dryers, heavy-rare-earths-dy-tb, leak-test-skiving, mag-bearing-motors, microchannel-coils, mpe-extrusion-presses, mpe-extrusion-presses-dies, mpe-precision-dies, multiport-tube, nocolok-flux-fluoroaluminate, precision-machining-balancing, pumps, rapid-solidification-ribbon-casting, rotor-balancing-winding-equipment, rotor-sleeve, rotor-sleeve-sensors, thin-gauge-electrical-steel, wire-edm-machines, zinc-arc-spray
- **electrical-distribution** (38): amorphous, bushing-housings, ceramic-forming-sintering-equipment, coil-winding-vpd, core-lines, cr-powder, cu-cr-contact, cucr-contact, cucr-sintering-furnaces, goes-annealing-furnaces, goes-cold-rolling-mills, goes-domain-refinement-lasers, goes-insulation-coating, goes-laser-scribing, goes-mgo-coating, goes-mgo-kilns, high-purity-alumina-powder, hydrogen-atmosphere-and-refractories, insulation-board, metallized-alumina-envelope, mgo-annealing-separator, mgo-calcining-kilns, oltc, oltc-precision-machining, oltc-test-equipment, pet-spunbond-lines, rip-core-paper-foil, rip-synthetic-nonwoven-web, separator-additives, sf6-free, tank-cooling, turnkey-line-vendors, vac-interrupter, vacuum-brazing-furnaces, vacuum-impregnation-curing-equipment, vi-bellows, vi-brazing-furnace, winding-wire
- **gas-turbines** (32): casings-frames, ceramic-crucibles-and-liquid-metal-bath, chromium-metal-vacuum-grade, cip-graphitization-furnaces, compressor-airfoils, core-3d-printers, core-injection-tooling, cvd-sic-coating-and-purification, delayed-coker-calciner-equipment, eb-pvd-coaters, forging-presses-ring-mills, furnace-control-software-weighing, furnace-hot-zone-graphite-heaters, fused-silica-flour-feed, generator-retaining-rings, graphite-felt-cc-composites, graphite-graphitisation-furnaces-cip-presses, graphite-heaters-insulation, high-purity-graphite-hot-zones, hip-services, hrsg, isostatic-graphite-blocks-purification, large-pressure-vessel-forgings, mcraly-bond-coats, mf-induction-power-supplies, plasma-spray-powder-agglomeration, resonant-capacitors-water-cooled, tantalum, thermal-spray-equipment, turbogenerator, water-cooled-vacuum-chambers, zircon-calcining-milling-equipment
- **optical** (30): cip-presses-graphite-forming, custom-high-temp-vacuum-furnace-builders, faraday-rotator-garnet, fiber-arrays-fau, furnace-hot-zone-graphite-insulation, furnace-vacuum-pumps-gas-scrubbing, germanium-tetrachloride, graphite-cip-presses, graphite-purification-furnaces, grating-lithography, high-pressure-vessels-controls, high-pressure-vessels-forgings, high-purity-graphite-hot-zones, high-purity-graphite-mandrels, high-purity-indium-6n-7n, high-purity-phosphorus-6n-7n, high-purity-red-phosphorus-arsenic, hot-zone-graphite-insulation, hydride-gases, indium-itos-scrap-recycling, indium-purification-equipment, inp-polycrystal-synthesis, inp-polycrystal-synthesis-furnaces, laser-submounts-ceramic-packages, mocvd-insitu-metrology, mocvd-quartzware-showerheads, ocs-mems-mirror-arrays, pbn-cvd-furnaces, zone-refining-sublimation-equipment, zone-refining-vacuum-distillation-equipment
- **rare-earth-magnets** (9): alloy-grade-cobalt-refining, end-of-life-magnet-collection-dismantling, heavy-rare-earths-dy-tb, organophosphorus-extractant-precursors, rare-earth-extractants-acids, refractory-metal-crucibles-cathodes, samarium-oxide-metal, samarium-reduction-distillation, sx-process-design-pilot-know-how

## Audit results

No audit has been recorded yet (research/quality/audit.json is missing), so no accuracy numbers are given.

## How to read this

Unconfirmed is not the same as wrong. It means nobody has yet shown, from a source we trust, that the company makes the part. Many unconfirmed makers are real; they just have not been checked. A conflict is a warning to look again, not a verdict. The audit table, when present, is the only place that measures how often the entries are actually right.
