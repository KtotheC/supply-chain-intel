# Data quality

How well is each claim backed? Every "company X makes part Y" entry is scored by the strongest evidence behind it. Rejected (dropped) claims are not counted.

## The three confidence levels

| Level | Meaning |
|---|---|
| filing | The company's own SEC filing says it makes or supplies the part (or a verified product check rests on an SEC filing). Strongest. |
| company | The product was confirmed from a primary source with a real link (company site or release, exchange filing, patent, government), or a verifier kept it with a verified source that has a real link. |
| unconfirmed | [note kept private] |

## Makers by confidence, per chain

| Chain | Makers | filing | company | unconfirmed | Public: filing | company | unconfirmed | Conflicts |
|---|---|---|---|---|---|---|---|---|
| aero-engines | [note kept private] | 69 | 10 | [note kept private] | 68 | 9 | [note kept private] | 3 |
| ai-chips | [note kept private] | 136 | 25 | 798 | 136 | 24 | 606 | 8 |
| cooling | [note kept private] | 66 | 7 | [note kept private] | [note kept private] | 6 | 257 | 9 |
| electrical-distribution | [note kept private] | 43 | 8 | 456 | 42 | 8 | [note kept private] | 1 |
| gas-turbines | [note kept private] | 69 | 18 | [note kept private] | 68 | 15 | 495 | 6 |
| optical | [note kept private] | 75 | 14 | [note kept private] | 75 | 12 | [note kept private] | 5 |
| rare-earth-magnets | [note kept private] | 61 | 13 | [note kept private] | 61 | 13 | [note kept private] | 12 |
| **All** | [note kept private] | [note kept private] | 95 | [note kept private] | [note kept private] | 87 | [note kept private] | 44 |

Public means a listed company or a subsidiary of one. A conflict means the SEC filing suggests the company buys the part rather than making it, or the verifier found the product claim false. Companies listed in the parts dataset only as buyers (no triage) count as buyers.

## Structural checks

| Chain | Parts | Researched | Missing parents | Unreachable | Level-1 without parents | Duplicate names | Dangling cross-links | Links to unloaded chains |
|---|---|---|---|---|---|---|---|---|
| aero-engines | 244 | 82 | 0 | 0 | 0 | 0 | 0 | 1 |
| ai-chips | 292 | 94 | 0 | 0 | 0 | 0 | 0 | 14 |
| cooling | 142 | 51 | 0 | 0 | 0 | 0 | 0 | 0 |
| electrical-distribution | 172 | 59 | 0 | 0 | 0 | 0 | 0 | 0 |
| gas-turbines | 257 | 77 | 0 | 0 | 0 | 0 | 0 | 2 |
| optical | 227 | 78 | 0 | 0 | 0 | 0 | 0 | 0 |
| rare-earth-magnets | 227 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |

### Parts that point to a parent that does not exist

None.

### Parts that cannot be reached from the top of the chain

None.

### Level-1 parts with no parents

None.

### Parts with the same name

None.

### Cross-links to a part that does not exist in a loaded chain

None.

### Cross-links to chains that are not loaded (not necessarily errors)

(part -> chain/part)

- **aero-engines**: high-purity-graphite-hot-zones -> optical-interconnect/graphite-hot-zones-cvi
- **ai-chips**: deposition-precursors-targets -> nodes/cobalt; deposition-precursors-targets -> nodes/hafnium; deposition-precursors-targets -> nodes/indium-itos-scrap-recycling; deposition-precursors-targets -> nodes/mask-blank-sputter-targets-films; deposition-precursors-targets -> nodes/tantalum; deposition-precursors-targets -> nodes/tungsten; electronic-specialty-gases -> optical-interconnect/electronic-specialty-gases; euv-light-source -> optical-interconnect/high-power-fiber-laser; ion-beam-figuring-and-multilayer-coating-tools -> optical-interconnect/ion-beam-deposition-tools; rf-power-gas-delivery -> optical-interconnect/mocvd-gas-delivery-mfc; silicon-wafers-300mm -> optical interconnect/cvd-sic-coating-and-purification; silicon-wafers-300mm -> optical interconnect/high-purity-quartz-graphite-crucibles-indium; silicon-wafers-300mm -> optical interconnect/mocvd-quartzware-showerheads; silicon-wafers-300mm -> optical interconnect/photonics-soi-wafers
- **gas-turbines**: load-cells-strain-gauges -> jet-engines/strain-gauge-pressure-sensing-elements; load-cells-strain-gauges -> jet-engines/thrust-load-cells-data-acquisition
- **rare-earth-magnets**: heavy-rare-earths-dy-tb -> data-center-cooling/heavy-rare-earths-dy-tb; heavy-rare-earths-dy-tb -> data-center-cooling/rare-earth-extractants-acids; heavy-rare-earths-dy-tb -> data-center-cooling/rare-earth-metal-vacuum-reduction-furnaces; vacuum-furnace-hot-zones -> data-center-cooling/magnet-furnaces-strip-caster

### Conflicts: filing suggests the company buys the part, or verifier refuted the product

(part: company: reason)

- **aero-engines**: composite-tooling-looms: Albany International (Albany Engineered Composites / ASC): SEC filing suggests ALBANY INTERNATIONAL CORP /DE/ buys or uses this part rather than making it; fused-silica-alumina-flours: 3M (fused silica business divested June 2025): SEC filing suggests 3M CO buys or uses this part rather than making it; mod-lpt: GE Aerospace (incl. Avio Aero, Colibrium Additive/AP&C): SEC filing suggests GENERAL ELECTRIC CO buys or uses this part rather than making it
- **ai-chips**: air-bearing-stages-motion: ASML Holding: SEC filing suggests ASML HOLDING NV buys or uses this part rather than making it; bonder-vision-optics: Cognex Corporation: SEC filing suggests COGNEX CORP buys or uses this part rather than making it; cowos-advanced-packaging: Intel (Foveros / EMIB): SEC filing suggests INTEL CORP is unrelated to this part rather than making it; cowos-advanced-packaging: Intel Foundry (EMIB / EMIB-T / Foveros): SEC filing suggests INTEL CORP is unrelated to this part rather than making it; electronic-specialty-gases: Linde plc: SEC filing suggests LINDE PLC buys or uses this part rather than making it; hpq-quartz-crucibles: Ferroglobe PLC: SEC filing suggests Ferroglobe PLC buys or uses this part rather than making it; polysilicon-feedstock: Daqo New Energy Corp.: Verifier found the product claim false; silane-sizing-chemicals: Dow (DOWSIL Z-series silanes): SEC filing suggests DOW INC. buys or uses this part rather than making it
- **cooling**: fin-tube-coils: Ampco-Pittsburgh (Aerofin, Air & Liquid segment): SEC filing suggests AMPCO PITTSBURGH CORP buys or uses this part rather than making it; mag-bearing-motors: Garrett Motion Inc.: Verifier found the product claim false; ndfeb-magnets: Evolution Metals & Technologies Corp.: SEC filing suggests Evolution Metals & Technologies Corp. buys or uses this part rather than making it; ndpr-metal-alloy: ReAlloys Inc.: SEC filing suggests REALLOYS INC. buys or uses this part rather than making it; power-semis-sic-igbt: onsemi: SEC filing suggests ON SEMICONDUCTOR CORP buys or uses this part rather than making it; rdhx: Super Micro Computer: SEC filing suggests Super Micro Computer, Inc. buys or uses this part rather than making it; refrigerants: Dow Inc.: SEC filing suggests DOW INC. buys or uses this part rather than making it; samarium-cobalt: Arnold Magnetic Technologies (RECOMA SmCo): SEC filing suggests Compass Diversified Holdings buys or uses this part rather than making it; thin-gauge-electrical-steel: Worthington Steel: SEC filing suggests Worthington Steel, Inc. buys or uses this part rather than making it
- **electrical-distribution**: sf6-free: GE Vernova: SEC filing suggests GE Vernova Inc. buys or uses this part rather than making it
- **gas-turbines**: ceramic-cores-shell: Howmet Aerospace (captive cores): SEC filing suggests Howmet Aerospace Inc. buys or uses this part rather than making it; gt-industrial-midsize: Capstone Green Energy Holdings (Capstone Energy Plus): SEC filing suggests Capstone Green Energy Holdings, Inc. buys or uses this part rather than making it; inlet-exhaust-emissions: Parker-Hannifin (filtration): SEC filing suggests Parker-Hannifin Corp is unrelated to this part rather than making it; sic-substrates: onsemi: SEC filing suggests ON SEMICONDUCTOR CORP buys or uses this part rather than making it; tungsten: Blue Moon Metals Inc.: SEC filing suggests Blue Moon Metals Inc. buys or uses this part rather than making it; tungsten: Guardian Metal Resources plc: SEC filing suggests Guardian Metal Resources PLC buys or uses this part rather than making it
- **optical**: cpo-optical-engines: Himax Technologies: SEC filing suggests Himax Technologies, Inc. is unrelated to this part rather than making it; laser-submounts-ceramic-packages: Broadcom: SEC filing suggests Broadcom Inc. buys or uses this part rather than making it; laser-submounts-ceramic-packages: MACOM Technology Solutions: SEC filing suggests MACOM Technology Solutions Holdings, Inc. buys or uses this part rather than making it; mocvd-gas-delivery-mfc: CVD Equipment Corp: SEC filing suggests CVD EQUIPMENT CORP buys or uses this part rather than making it; vgf-crystal-growth-furnaces: AXT Inc / Beijing Tongmei Xtal (in-house): SEC filing suggests AXT INC buys or uses this part rather than making it
- **rare-earth-magnets**: bonded-hot-deformed-ndfeb: Evolution Metals & Technologies Corp. (Korean operating companies): SEC filing suggests Evolution Metals & Technologies Corp. buys or uses this part rather than making it; end-of-life-magnet-collection-dismantling: MP Materials Corp.: SEC filing suggests MP Materials Corp. / DE buys or uses this part rather than making it; ev-traction-motors: Allient Inc.: SEC filing suggests ALLIENT INC buys or uses this part rather than making it; heavy-rare-earths-dy-tb: Critical Metals Corp. (Tanbreez, Greenland): Verifier found the product claim false; heavy-rare-earths-dy-tb: Rare Earths Americas, Inc.: Verifier found the product claim false; ionic-clay-heavy-rare-earth-feed: Energy Fuels Inc.: SEC filing suggests ENERGY FUELS INC buys or uses this part rather than making it; magnet-recycling-alternatives: American Resources Corp (ReElement Technologies): SEC filing suggests American Resources Corp is unrelated to this part rather than making it; magnet-recycling-alternatives: USA Rare Earth, Inc.: SEC filing suggests USA Rare Earth, Inc. is unrelated to this part rather than making it; magnet-swarf-and-end-of-life-recycled-feed: USA Rare Earth, Inc.: SEC filing suggests USA Rare Earth, Inc. buys or uses this part rather than making it; ndpr-metal-alloy: REalloys Inc.: SEC filing suggests REALLOYS INC. buys or uses this part rather than making it; rare-earth-mining-concentrate: Energy Fuels Inc.: SEC filing suggests ENERGY FUELS INC buys or uses this part rather than making it; sintered-ndfeb-magnets: Evolution Metals & Technologies Corp. (KMMI sintered, NS World bonded): SEC filing suggests Evolution Metals & Technologies Corp. buys or uses this part rather than making it

## Researched parts with makers but none confirmed

These parts were researched and have listed makers, but no maker reaches the filing or company level.

- **aero-engines** (38): bearing-steels-si3n4, carbon-fibre-furnaces-oxidation-ovens, coating-equipment-aero, colloidal-silica-binders, composite-autoclaves, composite-tooling-looms, copper-crucibles-electrodes, core-injection-tooling, ct-inspection-cores, engine-test-cells, furnace-controls-software-var, fused-silica-alumina-flours, graphite-hot-zones-cvi, heavy-rare-earth-separation-yttrium, high-current-dc-power-supplies, high-purity-graphite-hot-zones, hip-and-extrusion-equipment, hip-gps-ceramic-sintering, investment-wax-binders, jacquard-loom-builders, kroll-reactors-distillation, large-fabricated-vessels-melt, mod-compressor, plasma-spray-powder-agglomeration, polycarbosilane-precursor, powder-screening-inspection, press-fabrication-heavy-castings, repair-equipment, rhenium-moly-roaster-recovery, rtm-presses-moulds, si3n4-powder, sic-fibre, sic-fibre-precursor-polycarbosilane, vacuum-pumping-systems-melt, vim-crucibles-refractories, vim-var-esr-furnaces, vim-var-furnaces-bearing, ytterbium-oxide
- **ai-chips** (29): abf-coating-lamination-equipment, abf-epoxy-resin-hardener, abf-spherical-silica-filler, arc-fusion-crucible-furnaces, bonder-heater-head-ceramics, cleanroom-test-wafers-reference-standards, cnt-pellicle-membranes, crystal-growth-wafering-equipment, ebeam-electron-detectors-scintillators, ebeam-electron-emitters, ebeam-multibeam-aperture-micro-optics, euv-co2-drive-laser, euv-collector-mirror, euv-mirror-metrology-interferometry, euv-tin-droplet-generator, film-coating-lamination-equipment, high-precision-looms, hpq-quartz-crucibles, low-cte-glass-cloth, mature-node-litho-steppers, polysilicon-feedstock, resist-clean-synthesis-plant, resist-photoacid-generators-monomers, silane-sizing-chemicals, spruce-pine-hpq-ore, synthetic-fused-silica-feed, tsv-plating-chemistry, underfill-mold-compounds, vacuum-pumps-abatement
- **cooling** (23): brazing-sheet-fin, cab-brazing-furnaces, cab-furnace-components, cladding-rolling-mills, cold-rolling-mills-thin-strip, fluoride-reactors-dryers, heavy-rare-earths-dy-tb, leak-test-skiving, mag-bearing-motors, microchannel-coils, mpe-extrusion-presses, mpe-extrusion-presses-dies, mpe-precision-dies, multiport-tube, nocolok-flux-fluoroaluminate, precision-machining-balancing, pumps, rapid-solidification-ribbon-casting, rotor-balancing-winding-equipment, rotor-sleeve, rotor-sleeve-sensors, thin-gauge-electrical-steel, zinc-arc-spray
- **electrical-distribution** (38): amorphous, bushing-housings, ceramic-forming-sintering-equipment, coil-winding-vpd, core-lines, cr-powder, cu-cr-contact, cucr-contact, cucr-sintering-furnaces, goes-annealing-furnaces, goes-cold-rolling-mills, goes-domain-refinement-lasers, goes-insulation-coating, goes-laser-scribing, goes-mgo-coating, goes-mgo-kilns, high-purity-alumina-powder, hydrogen-atmosphere-and-refractories, insulation-board, metallized-alumina-envelope, mgo-annealing-separator, mgo-calcining-kilns, oltc, oltc-precision-machining, oltc-test-equipment, pet-spunbond-lines, rip-core-paper-foil, rip-synthetic-nonwoven-web, separator-additives, sf6-free, tank-cooling, turnkey-line-vendors, vac-interrupter, vacuum-brazing-furnaces, vacuum-impregnation-curing-equipment, vi-bellows, vi-brazing-furnace, winding-wire
- **gas-turbines** (32): casings-frames, ceramic-crucibles-and-liquid-metal-bath, chromium-metal-vacuum-grade, cip-graphitization-furnaces, compressor-airfoils, core-3d-printers, core-injection-tooling, cvd-sic-coating-and-purification, delayed-coker-calciner-equipment, eb-pvd-coaters, forging-presses-ring-mills, furnace-control-software-weighing, furnace-hot-zone-graphite-heaters, fused-silica-flour-feed, generator-retaining-rings, graphite-felt-cc-composites, graphite-graphitisation-furnaces-cip-presses, graphite-heaters-insulation, high-purity-graphite-hot-zones, hip-services, hrsg, isostatic-graphite-blocks-purification, large-pressure-vessel-forgings, mcraly-bond-coats, mf-induction-power-supplies, plasma-spray-powder-agglomeration, resonant-capacitors-water-cooled, tantalum, thermal-spray-equipment, turbogenerator, water-cooled-vacuum-chambers, zircon-calcining-milling-equipment
- **optical** (32): cip-presses-graphite-forming, custom-high-temp-vacuum-furnace-builders, faraday-rotator-garnet, fiber-arrays-fau, furnace-hot-zone-graphite-insulation, furnace-vacuum-pumps-gas-scrubbing, germanium-tetrachloride, graphite-cip-presses, graphite-purification-furnaces, grating-lithography, high-pressure-vessels-controls, high-pressure-vessels-forgings, high-purity-graphite-hot-zones, high-purity-graphite-mandrels, high-purity-indium-6n-7n, high-purity-phosphorus-6n-7n, high-purity-red-phosphorus-arsenic, hot-zone-graphite-insulation, hydride-gases, indium-itos-scrap-recycling, indium-purification-equipment, inp-polycrystal-synthesis, inp-polycrystal-synthesis-furnaces, laser-submounts-ceramic-packages, mocvd-insitu-metrology, mocvd-precursors, mocvd-quartzware-showerheads, ocs-mems-mirror-arrays, pbn-cvd-furnaces, tfln-modulators, zone-refining-sublimation-equipment, zone-refining-vacuum-distillation-equipment
- **rare-earth-magnets** (51): alloy-grade-cobalt-refining, calcination-kilns-oxalate-precip, chinese-vim-sc-builders, cobalt-solvent-extraction-electrowinning-equipment, datacenter-cooling-motors-fans, dc-rectifiers-furnace-power, defense-aerospace-actuators, demagnetisation-hydrogen-processing-furnaces, end-of-life-magnet-collection-dismantling, eol-motor-wind-ev-takeback, ewaste-hdd-shredding-presorting, fluoride-salts-neodymium-fluoride, furnace-hot-zones-graphite-moly, hdd-motors, heavy-rare-earths-dy-tb, high-purity-graphite-furnace-hot-zones-magnet, high-purity-graphite-moly-hot-zones-magnet-furnaces, hydrogen-processing-hpms-equipment, hydrogen-sintering-swaging-rolling-wm, isostatic-graphite-anodes-cell-lining, jet-mill-classifier-systems, magnet-finishing-coating-machining, magnet-identification-sorting-tech, magnet-line-fabrication-capacity, magnet-swarf-and-end-of-life-recycled-feed, mining-hydrometallurgy-equipment-clay, mixer-settler-fabrication, organophosphorus-extractant-precursors, phosphine-alkylation-intermediates, pilot-demo-plants-sx, rare-earth-extractants-acids, rare-earth-metal-vacuum-reduction-furnaces, rare-earth-policy-controls, rare-earth-radioactive-residue-management, recycling-hydromet-reagents-equipment, ree-solvent-extraction-equipment-extractants, refractory-metal-crucibles-cathodes, samarium-oxide-metal, strip-caster-furnace-builders-capacity, sx-mixer-settler-equipment, sx-process-design-pilot-know-how, tantalum, thorium-uranium-licensing, vacuum-distillation-furnaces, vacuum-furnace-hot-zones, vacuum-induction-melting-furnaces, vacuum-pumps-magnet-furnaces, vim-crucibles-refractories-input, water-cooled-copper-chill-wheels, wind-turbine-generators, yellow-phosphorus-chlorides

## Audit results

Spot check dated 2026-12-11. Independent agents re-checked a stratified random sample from 7 chains (385 items: 210 maker claims, 105 links between parts, 70 SEC filing judgements) against company sites, filings and patents. For makers, 'correct' means the company makes the exact part named; 'partly' means it makes a closely related product but not the exact grade, size or part (the most common problem); 'wrong' means it does not make it. For links, 'partly' means the link is loose or indirect. For filing judgements, 'wrong' means the quoted sentence does not show what the label claims. Many 'correct' verdicts rest on the auditor's own knowledge rather than a quoted primary source (see audit-details.json).

| Kind | Group | Chain | Checked | Correct | Partly | Wrong | Cannot tell | Correct share (95% interval) |
|---|---|---|---|---|---|---|---|---|
| maker | confirmed | all | 50 | 42 | 7 | 0 | 1 | 84% (71% to 92%) |
| maker | not yet confirmed | all | 160 | 87 | 64 | 5 | 4 | 54% (47% to 62%) |
| edge | all | all | 105 | 94 | 9 | 2 | 0 | 90% (82% to 94%) |
| triage | filing match only | all | 52 | 27 | 0 | 18 | 7 | 52% (39% to 65%) |
| triage | backed by research | all | 18 | 17 | 0 | 0 | 1 | 94% (74% to 99%) |
| maker | all | aero-engines | 30 | 19 | 9 | 1 | 1 | 63% (46% to 78%) |
| maker | all | ai-chips | 30 | 20 | 10 | 0 | 0 | 67% (49% to 81%) |
| maker | all | cooling | 30 | 20 | 10 | 0 | 0 | 67% (49% to 81%) |
| maker | all | electrical-distribution | 30 | 19 | 9 | 1 | 1 | 63% (46% to 78%) |
| maker | all | gas-turbines | 30 | 18 | 11 | 0 | 1 | 60% (42% to 75%) |
| maker | all | optical | 30 | 17 | 10 | 2 | 1 | 57% (39% to 73%) |
| maker | all | rare-earth-magnets | 30 | 16 | 12 | 1 | 1 | 53% (36% to 70%) |
| edge | all | aero-engines | 15 | 14 | 1 | 0 | 0 | 93% (70% to 99%) |
| edge | all | ai-chips | 15 | 14 | 1 | 0 | 0 | 93% (70% to 99%) |
| edge | all | cooling | 15 | 13 | 2 | 0 | 0 | 87% (62% to 96%) |
| edge | all | electrical-distribution | 15 | 13 | 1 | 1 | 0 | 87% (62% to 96%) |
| edge | all | gas-turbines | 15 | 13 | 2 | 0 | 0 | 87% (62% to 96%) |
| edge | all | optical | 15 | 15 | 0 | 0 | 0 | 100% (80% to 100%) |
| edge | all | rare-earth-magnets | 15 | 12 | 2 | 1 | 0 | 80% (55% to 93%) |

In plain words:

- All chains: Of 50 company-makes-part claims (confirmed), 42 were right (84%; the true rate is probably between 71% and 92%), 7 named a closely related product rather than the exact part, 1 could not be told.
- All chains: Of 160 company-makes-part claims (not yet confirmed), 87 were right (54%; the true rate is probably between 47% and 62%), 64 named a closely related product rather than the exact part, 5 were wrong, 4 could not be told.
- All chains: Of 105 links between parts, 94 were right (90%; the true rate is probably between 82% and 94%), 9 were loose or indirect, 2 were wrong.
- All chains: Of 52 SEC filing judgements (filing match only), 27 were right (52%; the true rate is probably between 39% and 65%), 18 did not show what the label claimed, 7 could not be told.
- All chains: Of 18 SEC filing judgements (backed by research), 17 were right (94%; the true rate is probably between 74% and 99%), 1 could not be told.
- aero-engines: Of 30 company-makes-part claims, 19 were right (63%; the true rate is probably between 46% and 78%), 9 named a closely related product rather than the exact part, 1 were wrong, 1 could not be told.
- ai-chips: Of 30 company-makes-part claims, 20 were right (67%; the true rate is probably between 49% and 81%), 10 named a closely related product rather than the exact part.
- cooling: Of 30 company-makes-part claims, 20 were right (67%; the true rate is probably between 49% and 81%), 10 named a closely related product rather than the exact part.
- electrical-distribution: Of 30 company-makes-part claims, 19 were right (63%; the true rate is probably between 46% and 78%), 9 named a closely related product rather than the exact part, 1 were wrong, 1 could not be told.
- gas-turbines: Of 30 company-makes-part claims, 18 were right (60%; the true rate is probably between 42% and 75%), 11 named a closely related product rather than the exact part, 1 could not be told.
- optical: Of 30 company-makes-part claims, 17 were right (57%; the true rate is probably between 39% and 73%), 10 named a closely related product rather than the exact part, 2 were wrong, 1 could not be told.
- rare-earth-magnets: Of 30 company-makes-part claims, 16 were right (53%; the true rate is probably between 36% and 70%), 12 named a closely related product rather than the exact part, 1 were wrong, 1 could not be told.
- aero-engines: Of 15 links between parts, 14 were right (93%; the true rate is probably between 70% and 99%), 1 were loose or indirect.
- ai-chips: Of 15 links between parts, 14 were right (93%; the true rate is probably between 70% and 99%), 1 were loose or indirect.
- cooling: Of 15 links between parts, 13 were right (87%; the true rate is probably between 62% and 96%), 2 were loose or indirect.
- electrical-distribution: Of 15 links between parts, 13 were right (87%; the true rate is probably between 62% and 96%), 1 were loose or indirect, 1 were wrong.
- gas-turbines: Of 15 links between parts, 13 were right (87%; the true rate is probably between 62% and 96%), 2 were loose or indirect.
- optical: Of 15 links between parts, 15 were right (100%; the true rate is probably between 80% and 100%).
- rare-earth-magnets: Of 15 links between parts, 12 were right (80%; the true rate is probably between 55% and 93%), 2 were loose or indirect, 1 were wrong.

## Second check of SEC filing verdicts

Checked 2026-12-12. A second agent re-read the filing behind every SEC verdict that counts as a confirmation (maker or input supplier): 982 in all. Where it disagreed or was unsure, a third agent read the filing and settled it; a confirmation that two reviewers doubted no longer counts. 798 were upheld as labelled. The magnet chain was checked on 2026-12-11 and its disputes were settled on 2026-12-12. To measure how reliable this pass was, a fourth reviewer that saw no earlier label re-labelled a random 60 of these verdicts (40 that changed, 20 that were upheld). It agreed on whether the verdict counts as a confirmation for 34 of the 40 changed and 18 of the 20 upheld (52 of 60, 87%). Where the four reviewers split two against two, the verdict does not count as a confirmation.

| Chain | Checked | Upheld as labelled | Maker and input supplier swapped | No longer a confirmation | Upheld share (95% interval) |
|---|---|---|---|---|---|
| aero-engines | 138 | 111 | 5 | 22 | 80% (73% to 86%) |
| ai-chips | 233 | 191 | 6 | 36 | 82% (77% to 86%) |
| cooling | 103 | 84 | 0 | 19 | 82% (73% to 88%) |
| electrical-distribution | 75 | 61 | 1 | 13 | 81% (71% to 89%) |
| gas-turbines | 122 | 97 | 2 | 23 | 80% (71% to 86%) |
| optical | 180 | 155 | 3 | 22 | 86% (80% to 90%) |
| rare-earth-magnets | 131 | 99 | 7 | 25 | 76% (68% to 82%) |
| **All** | 982 | 798 | 24 | 160 | 81% (79% to 84%) |

The verdicts that no longer count as a confirmation now read: 4 buys it, 89 only mentions it, 19 unrelated, 48 unclear.

## How to read this

Unconfirmed is not the same as wrong. It means nobody has yet shown, from a source we trust, that the company makes the part. Many unconfirmed makers are real; they just have not been checked. A conflict is a warning to look again, not a verdict. The audit table, when present, is the only place that measures how often the entries are actually right.
