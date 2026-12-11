# Rare-earth permanent magnets (sintered and bonded NdFeB, samarium-cobalt) from the finished magnet down to rare-earth metals and alloys, separated oxides, mining and concentrates, and their equipment, including recycling and rare-earth-free alternatives

Chain file `sectors/materials/chains/rare-earth-magnets.json`, updated 2026-12-11. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| Global rare earth oxide market (all uses) 2025, tonnes | about 252,000 t REO in 2025, growing about 6.0% a year to 2040 (Adamas Intelligence figure quoted by MP) | 2025 to 2040 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm (MP 10-K FY2025, filed 2026-02-26) |
| Global NdFeB magnet demand 2024 and growth to 2030 | about 280 kt rare earth magnets in 2024, of which about 250 kt NdFeB; about 9% a year growth to 2030; robotics and EVs each about 30% of upside. By simple compounding 250 kt x 1.09^6 = about 419 kt NdFeB in 2030. | 2024 to 2030 | https://thundersaidenergy.com/?p=71632 (search snippet, not opened) |
| NdFeB supply gap 2030 (Adamas Intelligence) | CAGR 7.5% 2023 to 2040; undersupply of about 60,000 t a year of NdFeB alloy and powder by 2030; EVs about one in four tonnes of NdFeB alloy and powder in 2030 | 2030 | https://www.mining.com/supply-of-rare-earth-magnets-wont-keep-with-demand-by-2040-report/ (search snippet, not opened) |
| Humanoid robot units 2030 and magnet tonnes | about 890,000 humanoid robots by 2030; some market participants estimate about 3,200 t NdFeB demand in 2030 (about 3.6 kg per robot, calculated 3,200,000 kg / 890,000) | 2030 | https://www.argusmedia.com/metals-platform/newsandanalysis/article/2696348-China-s-NdFeB-output-capacity-to-grow-on-strong-demand (search snippet, not opened) |
| US price floor and offtake supporting non-Chinese NdPr (MP Materials and the Department of War) | Price Protection Agreement sets a floor for NdPr products from Mountain Pass; it started 2025-10-01 and runs about ten years to 2035-12-31. 10X Facility (second US magnet plant, Northlake, Texas) construction began spring 2026 on a 120-acre site bought April 2026 for about $80 million. | 2025 to 2035 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm (MP 10-Q Q3 2026, filed 2026-11-06) |
| China export-control status | Suspension of the October 2025 expanded controls was pushed from 2026-11-10 to 2027-01-10; the April 2025 licensing for seven medium and heavy rare earths (Sm, Gd, Tb, Dy, Lu, Sc, Y) and related magnets stays in force. First streamlined licences to JL Mag, Ningbo Yunsheng and Zhong Ke San Huan reported 2026-12-02, tied to individual customers. | as of 2026-12-11 | https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027 (search result, not opened); SEC corroboration of the April 2025 seven-element list: https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm |
| Customer-side disruption evidence (backlog or lead-time data not found) | Several non-rare-earth filers say they are short of magnets: Hyliion ('limitations on the importation of high strength rare earth magnets that we previously sourced from China'), LivaNova (magnet shortages disrupted heart-lung machine production), Microchip (export controls 'led certain automotive manufacturers to temporarily suspend operations') | FY2025 to Q3 2026 | https://www.sec.gov/Archives/edgar/data/1759631/000162828026011278/hyln-20251231.htm ; https://www.sec.gov/Archives/edgar/data/1639691/000163969126000010/livn-20251231.htm ; https://www.sec.gov/Archives/edgar/data/827054/000082705426000062/mchp-20260930.htm |
| Non-China sintered magnet capacity coming online | Neo Narva (Estonia) began commercial production Sept 2026 at 2,000 t/y Phase 1A nameplate, aiming for 5,000 t/y, with a EUR 126m EU Innovation Fund grant; USA Rare Earth Stillwater (Oklahoma) 600 t/y nameplate, first commercial sales Sept 2026; MP Independence (Fort Worth) began NdFeB magnet manufacturing Dec 2025; Niron iron-nitride (rare-earth-free) Sartell plant 1,500 t/y planned for 2027 | 2025 to 2027 | https://www.miningweekly.com/article/neo-secures-126m-grant-from-eu-innovation-fund-ahead-of-permanent-magnet-scale-up-2026-10-20 ; https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm ; https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |

## Tree

- **L1 Data center cooling motors: magnetic-bearing chillers, pumps and fans** `datacenter-cooling-motors-fans` (medium, 3 makers)
  - **L2 Electrical steel laminations for stators** `thin-gauge-electrical-steel` (medium, 0 makers)
  - **L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors** `mag-bearing-motors` (medium, 0 makers)
  - **L2 High-speed rotor balancing, automatic winding and motor test equipment** `rotor-balancing-winding-equipment` (medium, 0 makers)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers)
    - **L2 Magnet machining, coating, grain-boundary diffusion and magnetising** `magnet-finishing-coating-machining` (medium, 9 makers)
      - **L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources** `heavy-rare-earths-dy-tb` (high, 11 makers)
        - **L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime)** `rare-earth-mining-concentrate` (high, 12 makers)
          - **L4 Heavy mineral sands mining (source of by-product monazite)** `mineral-sands-titanium-zircon-mining` (medium, 1 makers)
          - **L4 Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China** `ionic-clay-heavy-rare-earth-feed` (high, 11 makers)
            - **L5 Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China** `heavy-rare-earth-separation-ex-china` (high, 8 makers)
              - **L6 Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input)** `reo-metallization-furnaces` (high, 4 makers)
              - **L6 Radiological permitting and waste management for thorium/uranium-bearing streams** `thorium-uranium-radiological-permitting` (medium, 0 makers)
              - **L6 Recycled magnet swarf and end-of-life magnet oxide feed** `magnet-swarf-and-end-of-life-recycled-feed` (medium, 6 makers)
                - **L7 Sintered NdFeB manufacturing scrap (swarf, offcuts) and end-of-life magnets** `ndfeb-sintered-magnet-scrap-supply` (medium, 0 makers)
                - **L7 Solvent extraction mixer-settler banks and extractants** `rare-earth-solvent-extraction-equipment` (medium, 0 makers)
              - **L6 Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid** `ree-solvent-extraction-equipment-extractants` (high, 4 makers)
                - **L7 Hydrometallurgy and solvent-extraction plant engineering and mixer-settler fabrication** `solvent-extraction-plant-engineering` (medium, 0 makers)
                - **L7 Phosphorus and 2-ethylhexanol chemical feedstocks for extractant synthesis** `organophosphorus-feedstocks` (medium, 0 makers)
            - **L5 Mining fleet, leach pads, thickeners, filter presses and precipitation plant** `mining-hydrometallurgy-equipment-clay` (low, 2 makers)
              - **L6 Acid-resistant pumps, tanks, liners and reagents (ammonium sulfate, oxalic acid)** `acid-resistant-pumps-tanks` (medium, 0 makers)
              - **L6 Mining haul trucks and excavators** `mining-fleet-haul-trucks` (medium, 0 makers)
            - **L5 Myanmar Kachin and southern China ionic clay concentrate (incumbent feed)** `myanmar-chinese-clay-feed-supply` (medium, 0 makers)
            - **L5 Xenotime and monazite heavy mineral concentrate from mineral sands and hard rock** `heavy-ree-xenotime-sands-concentrate` (medium, 1 makers)
          - **L4 Mining, grinding and flotation equipment and reagents** `mining-flotation-reagents-equipment` (medium, 0 makers)
          - **L4 Radioactive tailings handling and licensing (thorium/uranium in monazite)** `thorium-uranium-licensing` (medium, 7 makers)
            - **L6 Radiological permitting and waste management for thorium/uranium-bearing streams** `thorium-uranium-radiological-permitting` (medium, 0 makers) (seen above)
          - **L4 Solvent extraction equipment, extractants and acids for rare earth separation** `rare-earth-solvent-extraction-reagents` (high, 6 makers)
            - **L5 Calcination kilns and oxalate precipitation and filtration units** `calcination-kilns-oxalate-precip` (low, 4 makers)
              - **L6 Clean, low-contamination kiln lining and heat-resistant alloy tubes** `kiln-refractory-lining-high-purity` (medium, 0 makers)
              - **L6 Filter presses, candle filters and centrifuges for oxalate cake** `oxalate-filter-presses-candle-filters` (medium, 0 makers)
              - **L6 Rotary and multi-hearth calcining kilns and controlled-atmosphere furnace builders** `industrial-furnace-vendors` (medium, 0 makers)
            - **L5 Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel)** `mixer-settler-fabrication` (low, 5 makers)
              - **L6 Corrosion-resistant pumps and agitators** `corrosion-resistant-pump-castings-and-rotors` (medium, 0 makers)
              - **L6 FRP resins (vinyl ester) and glass fibre for corrosion-resistant tanks** `frp-resin-glass-fibre` (medium, 0 makers)
              - **L6 Polypropylene and HDPE sheet and welding** `pp-hdpe-sheet` (medium, 0 makers)
              - **L6 Rubber and PTFE lining services for steel vessels** `rubber-ptfe-lining` (medium, 0 makers)
              - **L6 SX circuit design, pilot proving and commissioning (Ucore RapidSX, SRC, Hatch, Fluor and others)** `sx-process-design-licensing` (high, 0 makers)
            - **L5 SX process design, pilot testing and commissioning engineers** `sx-process-design-pilot-know-how` (high, 9 makers)
              - **L6 Continuous pilot and demonstration SX plants (testing facilities)** `pilot-demo-plants-sx` (medium, 11 makers)
                - **L7 Mixer-settler banks, pumps and tanks for SX** `mixer-settler-sx-equipment` (medium, 0 makers)
                - **L7 Representative mine or recycled-magnet feed for pilot campaigns** `rare-earth-pilot-feed` (medium, 0 makers)
              - **L6 Experienced rare earth separation process engineers and plant operators (labor pool)** `experienced-ree-separation-operators-talent` (medium, 0 makers)
              - **L6 Representative feed samples (concentrate, MREC, recycled oxide) for pilot runs** `feed-samples-for-pilot` (medium, 0 makers)
        - **L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides)** `rare-earth-separation` (high, 9 makers)
          - **L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime)** `rare-earth-mining-concentrate` (high, 12 makers) (seen above)
          - **L4 Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic** `rare-earth-extractants-acids` (high, 4 makers)
            - **L5 Chlor-alkali products: hydrochloric acid and caustic soda** `chlor-alkali-hcl-caustic` (medium, 0 makers)
            - **L5 Low-aromatic SX diluent (D80/Exxsol-type kerosene)** `rare-earth-diluents-kerosene` (medium, 0 makers)
            - **L5 Mixer-settler banks and SX plant engineering** `sx-mixer-settler-equipment` (low, 3 makers)
            - **L5 Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates)** `organophosphorus-extractant-precursors` (medium, 6 makers)
              - **L6 2-Ethylhexanol (oxo alcohol)** `two-ethylhexanol` (medium, 0 makers)
              - **L6 Phosphine and olefin-derived phosphinic/phosphonic intermediates** `phosphine-alkylation-intermediates` (low, 1 makers)
                - **L7 Yellow (white) phosphorus feedstock** `yellow-phosphorus-crude` (medium, 0 makers)
              - **L6 Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3)** `yellow-phosphorus-chlorides` (low, 8 makers)
                - **L7 Chlorine** `chlorine-for-pcl3` (medium, 0 makers)
                - **L7 Phosphate rock, coke and silica for the phosphorus furnace** `phosphate-rock-coke-silica-furnace-feed` (medium, 0 makers)
                - **L7 Submerged-arc electric phosphorus furnaces and condensers** `electric-phosphorus-furnaces` (medium, 0 makers)
            - **L5 Oxalic acid (oxide-precursor precipitation)** `oxalic-acid-precipitant` (medium, 0 makers)
          - **L4 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite)** `heavy-ree-feedstock-ionic-clay-monazite` (high, 5 makers)
            - **L5 Leach, thickener, filter and mixer-settler equipment for clay and monazite plants** `heavy-rare-earth-processing-equipment` (medium, 0 makers)
            - **L5 Myanmar Kachin and southern China ionic clay concentrate (incumbent feed)** `myanmar-chinese-clay-feed-supply` (medium, 0 makers) (seen above)
          - **L4 Hydrochloric acid, oxalic acid, sodium hydroxide, soda ash, ammonia** `commodity-process-chemicals-hcl-oxalic-caustic` (medium, 0 makers)
          - **L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs)** `magnet-recycling-alternatives` (medium, 14 makers)
            - **L5 High-purity iron powder and ammonia for iron nitride; iron oxide and strontium carbonate for ferrite** `iron-nitride-feedstock-iron-powder-ammonia` (medium, 0 makers)
            - **L5 Hydrogen processing (HPMS) furnaces and drive disassembly machines** `hydrogen-processing-furnaces-hpms` (low, 0 makers)
              - **L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment** `hydrogen-processing-hpms-equipment` (low, 2 makers)
                - **L7 High-purity hydrogen and argon/nitrogen gas** `high-purity-hydrogen-inert-gas` (medium, 0 makers)
                - **L7 Vacuum, hydrogen and electron-beam furnaces** `vacuum-hydrogen-furnaces` (medium, 0 makers)
              - **L6 Hydrogen, argon and nitrogen process gases** `ndfeb-process-gases` (medium, 0 makers)
              - **L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills** `vacuum-pumps-magnet-furnaces` (low, 3 makers)
                - **L8 Precision cast pump housings and rotors** `pump-rotor-housing-castings` (medium, 0 makers)
                - **L8 Vacuum pump oils and diffusion pump fluids** `vacuum-pump-fluids` (medium, 0 makers)
            - **L5 Magnet swarf and end-of-life magnet scrap (feed)** `magnet-swarf-recycling-feed` (high, 7 makers)
              - **L6 Acid leaching, solvent-extraction circuits and reagents for long-loop recycling** `recycling-hydromet-reagents-equipment` (medium, 6 makers)
                - **L7 Ion-exchange and chromatography resins for rare earth separation** `ion-exchange-resins` (medium, 0 makers)
                - **L7 Mineral acids (hydrochloric, sulfuric, nitric) for magnet leaching** `mineral-acids-leach` (medium, 0 makers)
              - **L6 Collection, dismantling and sorting of end-of-life motors and drives** `end-of-life-magnet-collection-dismantling` (high, 7 makers)
                - **L7 E-scrap and hard-drive shredding and pre-sorting networks** `ewaste-hdd-shredding-presorting` (medium, 3 makers)
                  - **L8 Certified data destruction and secure take-back logistics** `certified-data-destruction-logistics` (medium, 0 makers)
                  - **L8 Industrial shredders, drive crushers and corner-cut machines** `hdd-shredders-corner-cutters` (medium, 0 makers)
                  - **L8 Magnetic and eddy-current separators for magnet-fraction recovery** `magnetic-separation-equipment-escrap` (medium, 0 makers)
                  - **L8 Retired hard drives and data-centre decommissioning volumes (feed)** `retired-hdd-feed-datacenter-decommissioning` (medium, 0 makers)
                - **L7 EV motor and wind-generator decommissioning and take-back logistics** `eol-motor-wind-ev-takeback` (medium, 5 makers)
                  - **L8 Dismantling and de-manufacturing of EV traction motors and wind generators** `ev-motor-dismantling` (medium, 0 makers)
                  - **L8 Hydrogen decrepitation and magnet scrap processing equipment** `magnet-recycling-hydrogen-processing` (medium, 0 makers)
                - **L7 Hydrogen decrepitation and demagnetising furnaces for scrap** `demagnetisation-hydrogen-processing-furnaces` (medium, 1 makers)
                  - **L8 High-purity hydrogen gas supply and safety systems** `hydrogen-gas-supply-safety` (medium, 0 makers)
                - **L7 Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly)** `magnet-identification-sorting-tech` (low, 6 makers)
                  - **L8 High-field NdFeB magnets for separator elements** `rare-earth-drum-magnets-for-separators` (medium, 0 makers)
                  - **L8 X-ray tubes and silicon drift detectors** `x-ray-tubes-detectors-for-xrf` (medium, 0 makers)
                - **L7 Manual dismantling labour** `eol-scrap-labour-manual-dismantling` (medium, 0 makers)
              - **L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment** `hydrogen-processing-hpms-equipment` (low, 2 makers) (seen above)
              - **L6 Production swarf from magnet plants (mostly Chinese)** `chinese-magnet-plant-swarf` (medium, 0 makers)
          - **L4 Policy layer: China export controls, US offtakes and price floors, allied funding** `rare-earth-policy-controls` (high, 6 makers)
            - **L5 Benchmark NdPr and Dy/Tb price assessments (Fastmarkets, Benchmark, SMM) that floors settle against** `ndpr-price-benchmarks` (medium, 0 makers)
          - **L4 Solvent extraction equipment, extractants and acids for rare earth separation** `rare-earth-solvent-extraction-reagents` (high, 6 makers) (seen above)
          - **L4 Thorium and uranium residue handling and radioactive waste permits for monazite processing** `rare-earth-radioactive-residue-management` (medium, 2 makers)
            - **L5 Licensed tailings or residue storage cells and uranium recovery circuits** `licensed-residue-storage-cells` (medium, 0 makers)
            - **L5 Monazite concentrate (thorium and uranium bearing rare-earth feed)** `monazite-concentrate-feedstock` (medium, 0 makers)
            - **L5 Radiation monitoring and containment engineering for processing plants** `radiological-monitoring-equipment` (medium, 0 makers)
          - **L5 Magnet swarf and end-of-life magnet scrap (feed)** `magnet-swarf-recycling-feed` (high, 7 makers) (seen above)
        - **L4 Ammonium sulfate / magnesium sulfate leach, oxalic acid and precipitants for clay and xenotime processing** `ionic-clay-leaching-reagents` (medium, 0 makers)
        - **L4 Molten-salt electrolysis cells and metal-reduction furnaces** `rare-earth-metal-electrolysis-furnaces` (high, 4 makers)
          - **L5 High-current DC rectifiers and induction power supplies** `dc-rectifiers-furnace-power` (low, 6 makers)
            - **L6 High-current IGBT and SiC power modules** `sic-igbt-power-modules` (medium, 0 makers)
            - **L6 High-power load test benches and cooling-water skids** `power-supply-test-equipment` (medium, 0 makers)
            - **L6 Rectifier transformers and thyristor/diode stacks** `rectifier-transformers-thyristors` (medium, 0 makers)
            - **L6 Water-cooled medium-frequency resonant capacitors** `resonant-capacitors-water-cooled` (medium, 0 makers)
          - **L5 Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte** `fluoride-salts-ndf3-lif` (medium, 0 makers)
            - **L6 Fluorspar and anhydrous hydrofluoric acid** `fluorspar-hydrofluoric-acid` (medium, 0 makers)
            - **L6 Lithium carbonate / hydroxide (LiF feedstock)** `lithium-carbonate-hydroxide-for-lif` (medium, 0 makers)
            - **L6 Neodymium and praseodymium oxide (NdPr oxide)** `neodymium-praseodymium-oxide` (medium, 0 makers)
          - **L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes** `refractory-metal-crucibles-cathodes` (medium, 6 makers)
            - **L6 Fine-grain and extruded graphite blocks for anodes and cell linings** `isostatic-graphite-anodes-cell-lining` (low, 8 makers)
              - **L7 Premium coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (medium, 0 makers)
              - **L8 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers)
            - **L6 Hydrogen sintering furnaces, swaging and rolling lines for W and Mo** `hydrogen-sintering-swaging-rolling-wm` (low, 3 makers)
              - **L7 Dry hydrogen gas supply and safety systems** `industrial-hydrogen-gas` (medium, 0 makers)
              - **L7 Rotary swaging machines and hot rolling mills for W/Mo** `rotary-swaging-machines` (medium, 0 makers)
            - **L6 Molybdenum oxide and hydrogen-reduced Mo powder** `molybdenum-oxide-powder-rare-earth` (low, 7 makers)
              - **L7 Hydrogen reduction furnaces (pusher, rotary tube) for Mo oxide to Mo powder** `mo-powder-hydrogen-reduction-furnaces` (medium, 0 makers)
              - **L7 Molybdenite concentrate from copper-moly mines** `molybdenite-concentrate` (medium, 0 makers)
            - **L6 Tungsten APT and high-purity tungsten powder** `tungsten-apt-powder-rare-earth` (high, 6 makers)
              - **L7 APT refinery equipment (autoclaves, ion exchange, crystallizers)** `apt-refinery-equipment` (medium, 0 makers)
              - **L7 Hydrogen reduction furnaces for APT to W powder** `apt-hydrogen-reduction-furnaces` (medium, 0 makers)
              - **L7 Tungsten ore concentrate (scheelite, wolframite)** `tungsten-concentrate-scheelite-wolframite` (medium, 0 makers)
          - **L5 VIM crucible and refractory liners** `vim-crucibles-refractories-input` (low, 5 makers)
            - **L6 High-purity alumina, magnesia and spinel grains** `high-purity-alumina-magnesia-powders` (medium, 0 makers)
            - **L6 Isostatic presses and high-temperature kilns for oxide ceramics** `isostatic-presses-kilns-ceramics` (medium, 0 makers)
          - **L5 Vacuum furnace and strip caster builders** `magnet-furnace-makers-strip-caster` (high, 6 makers)
            - **L6 Chinese strip caster and vacuum sintering furnace builders** `chinese-vim-sc-builders` (medium, 2 makers)
              - **L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces** `high-purity-graphite-moly-hot-zones-magnet-furnaces` (medium, 10 makers)
                - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 0 makers)
                - **L8 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers) (seen above)
                - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers)
                - **L8 TZM and molybdenum plate and billet** `tzm-plate-billet` (medium, 0 makers)
            - **L6 Graphite hot zones and refractory crucibles for vacuum melting** `high-purity-graphite-furnace-hot-zones-magnet` (low, 6 makers)
              - **L7 Premium coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (medium, 0 makers) (seen above)
              - **L8 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers) (seen above)
              - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers) (seen above)
            - **L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters** `vacuum-pumping-chambers-strip-caster` (medium, 8 makers)
              - **L7 Dry, oil-sealed and Roots vacuum pump trains** `dry-roots-vacuum-pump-trains` (low, 6 makers)
                - **L8 Electric motors and drives for dry pumps** `pump-motors-and-drives` (medium, 0 makers)
                - **L8 Precision cast pump housings and rotors** `pump-rotor-housing-castings` (medium, 0 makers) (seen above)
                - **L8 Pump assembly and helium-leak test equipment** `pump-and-abatement-assembly-test-equipment` (medium, 0 makers)
                - **L8 Vacuum pump oils and diffusion pump fluids** `vacuum-pump-fluids` (medium, 0 makers) (seen above)
              - **L7 Fabricated stainless/carbon steel vacuum vessels, seals and valves** `vacuum-vessel-fabrication-steel` (medium, 0 makers)
              - **L7 Medium-frequency induction power supplies and crucibles for rare-earth melting** `induction-power-supplies-melt` (medium, 5 makers)
                - **L8 Complete vacuum induction melting furnaces for magnet alloy** `vacuum-induction-melting-furnace` (medium, 0 makers)
                - **L8 IGBT and SiC power semiconductor modules** `igbt-power-semiconductors` (medium, 0 makers)
                - **L8 Refractory crucible linings (alumina, magnesia, zirconia)** `refractory-crucible-linings` (medium, 0 makers)
              - **L7 Qualified rare-earth strip-casting furnace builders (delivery slots)** `strip-caster-furnace-builders-capacity` (high, 4 makers)
                - **L8 Precision water-cooled copper chill wheels** `copper-chill-wheels` (medium, 0 makers)
              - **L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels)** `water-cooled-copper-chill-wheels` (low, 2 makers)
                - **L8 Oxygen-free copper and CuCrZr alloy plate, forgings and tube** `ofhc-copper-cucrzr` (medium, 0 makers)
                - **L8 Precision machining, deep-hole drilling and brazing or welding of water channels in copper** `deep-hole-gun-drilling-copper-wheels` (medium, 0 makers)
        - **L4 Policy layer: China export controls, US offtakes and price floors, allied funding** `rare-earth-policy-controls` (high, 6 makers) (seen above)
        - **L4 Solvent extraction equipment, extractants and acids for rare earth separation** `rare-earth-solvent-extraction-reagents` (high, 6 makers) (seen above)
      - **L3 Nickel, copper plating chemistry and epoxy coating** `plating-chemicals-nickel-copper` (medium, 0 makers)
      - **L3 Sintered NdFeB blanks (the unfinished block)** `ndfeb-magnet-blanks` (medium, 0 makers)
      - **L3 Wire saws, diamond grinding, plating lines, diffusion furnaces and magnetisers** `magnet-finishing-equipment` (medium, 0 makers)
    - **L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources** `heavy-rare-earths-dy-tb` (high, 11 makers) (seen above)
    - **L3 Ferro-boron and magnet-grade iron** `ferroboron-iron-boron` (low, 0 makers)
    - **L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake)** `ndpr-metal-alloy` (high, 9 makers)
      - **L3 Ferro-boron and magnet-grade iron** `ferroboron-iron-boron` (low, 0 makers) (seen above)
      - **L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides)** `rare-earth-separation` (high, 9 makers) (seen above)
      - **L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces)** `magnet-manufacturing-equipment` (high, 8 makers)
        - **L5 Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr)** `custom-furnace-builders` (high, 9 makers)
          - **L6 Graphite and molybdenum hot zones, insulation and heating elements** `furnace-hot-zones-graphite-moly` (medium, 7 makers)
            - **L7 Molybdenum and tungsten sheet, rod and heating elements** `molybdenum-tungsten-heating-elements` (medium, 0 makers)
            - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 0 makers) (seen above)
            - **L8 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers) (seen above)
            - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers) (seen above)
          - **L6 High-vacuum pumps and hydrogen-safe systems** `vacuum-pumping-systems-melt` (low, 7 makers)
            - **L7 Precision rotors and bearings for turbomolecular pumps** `turbomolecular-pump-rotors` (medium, 0 makers)
          - **L6 Induction power supplies and furnace controls** `induction-power-supplies` (low, 6 makers)
            - **L7 IGBT/SiC power modules, resonant capacitors and rectifiers** `igbt-power-modules-inverters` (medium, 0 makers)
          - **L6 Large vacuum vessel fabrication** `large-gas-tight-vacuum-vessels` (medium, 0 makers)
        - **L5 Oxygen-free jet mills and classifiers** `jet-mill-classifier-systems` (medium, 6 makers)
          - **L6 High-purity nitrogen or argon gas supply for milling** `nitrogen-argon-inert-gas` (medium, 0 makers)
          - **L6 Wear-resistant ceramic or carbide classifier wheels and liners** `wear-resistant-classifier-wheels` (medium, 0 makers)
        - **L5 Strip casters, hydrogen decrepitation and field presses** `magnet-field-presses-strip-casters` (high, 6 makers)
          - **L6 Chinese strip caster, HD furnace and field press builders (unnamed)** `ndfeb-equipment-chinese-builders` (high, 5 makers)
            - **L7 Medium-frequency induction power supplies** `mf-induction-power-supplies` (low, 6 makers)
              - **L8 Water-cooled copper tube and coil fabrication** `copper-tube-coils` (medium, 0 makers)
            - **L7 Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK)** `ndfeb-equipment-non-chinese-vendors` (medium, 4 makers)
              - **L8 Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr)** `custom-high-temp-vacuum-furnace-builders` (medium, 0 makers)
              - **L8 High-purity graphite furnace hot zones and heating elements** `high-purity-graphite-furnace-hot-zones` (medium, 0 makers)
              - **L8 Vacuum pumps and exhaust scrubbers** `vacuum-pumps-and-exhaust-scrubbers` (medium, 0 makers)
          - **L6 High-field electromagnets and power supplies for field presses** `ndfeb-aligning-field-magnets` (low, 0 makers)
            - **L7 Copper or aluminium coil conductor and soft-iron yoke** `magnet-coil-winding-copper-iron-yoke` (medium, 0 makers)
          - **L6 Hydrogen, argon and nitrogen process gases** `ndfeb-process-gases` (medium, 0 makers) (seen above)
          - **L6 Japanese and European vacuum furnace and jet mill builders** `ndfeb-ex-china-equipment-builders` (high, 9 makers)
            - **L7 Custom vacuum chamber fabrication and engineering capacity** `magnet-line-fabrication-capacity` (medium, 7 makers)
              - **L8 Helium leak detectors and precision welding systems** `helium-leak-testing-and-welding-equipment` (medium, 0 makers)
              - **L8 Vacuum pumps, graphite or molybdenum heating elements, and chamber steel plate** `vacuum-furnace-pumps-and-heaters` (medium, 0 makers)
            - **L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills** `vacuum-pumps-magnet-furnaces` (low, 3 makers) (seen above)
            - **L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces** `high-purity-graphite-moly-hot-zones-magnet-furnaces` (medium, 10 makers) (seen above)
            - **L7 Induction power supplies, PLC controls and oxygen/dew-point sensors** `furnace-controls-power-supplies` (low, 5 makers)
              - **L8 IGBT and SiC power semiconductor modules** `igbt-power-semiconductors` (medium, 0 makers) (seen above)
              - **L8 Zirconia oxygen sensor cells and chilled-mirror/capacitive dew-point elements** `zirconia-oxygen-sensor-cells` (medium, 0 makers)
          - **L6 Vacuum pumps, copper casting wheels, crucibles and induction power supplies** `ndfeb-furnace-vacuum-pumps-copper-wheels` (low, 7 makers)
            - **L7 Dry, oil-sealed and Roots vacuum pump trains** `dry-roots-vacuum-pump-trains` (low, 6 makers) (seen above)
            - **L7 Medium-frequency induction power supplies and crucibles for rare-earth melting** `induction-power-supplies-melt` (medium, 5 makers) (seen above)
            - **L7 Vacuum induction melting and sintering furnaces (ULVAC, Consarc, ALD)** `ndfeb-vim-sintering-furnaces` (medium, 0 makers)
            - **L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels)** `water-cooled-copper-chill-wheels` (low, 2 makers) (seen above)
        - **L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** `vacuum-furnace-hot-zones` (low, 11 makers)
          - **L7 Dry, oil-sealed and Roots vacuum pump trains** `dry-roots-vacuum-pump-trains` (low, 6 makers) (seen above)
          - **L8 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 0 makers) (seen above)
          - **L8 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers) (seen above)
          - **L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers) (seen above)
          - **L8 TZM and molybdenum plate and billet** `tzm-plate-billet` (medium, 0 makers) (seen above)
      - **L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs)** `magnet-recycling-alternatives` (medium, 14 makers) (seen above)
      - **L4 Molten-salt electrolysis cells and metal-reduction furnaces** `rare-earth-metal-electrolysis-furnaces` (high, 4 makers) (seen above)
      - **L4 Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes** `fluoride-salts-neodymium-fluoride` (medium, 3 makers)
        - **L5 Anhydrous hydrofluoric acid and fluorinating agents** `hydrofluoric-acid-calcium-reductant` (medium, 0 makers)
        - **L5 Lithium fluoride (high purity)** `lithium-fluoride` (medium, 0 makers)
        - **L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes** `refractory-metal-crucibles-cathodes` (medium, 6 makers) (seen above)
        - **L6 Fine-grain and extruded graphite blocks for anodes and cell linings** `isostatic-graphite-anodes-cell-lining` (low, 8 makers) (seen above)
      - **L5 Magnet swarf and end-of-life magnet scrap (feed)** `magnet-swarf-recycling-feed` (high, 7 makers) (seen above)
    - **L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces)** `magnet-manufacturing-equipment` (high, 8 makers) (seen above)
    - **L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs)** `magnet-recycling-alternatives` (medium, 14 makers) (seen above)
    - **L4 Policy layer: China export controls, US offtakes and price floors, allied funding** `rare-earth-policy-controls` (high, 6 makers) (seen above)
- **L1 Defense and aerospace motors, actuators and guidance systems** `defense-aerospace-actuators` (high, 15 makers)
  - **L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt)** `smco-magnets` (high, 9 makers)
    - **L2 Magnet machining, coating, grain-boundary diffusion and magnetising** `magnet-finishing-coating-machining` (medium, 9 makers) (seen above)
    - **L3 Cobalt metal and samarium-cobalt alloy feed** `cobalt-for-smco` (medium, 8 makers)
      - **L4 Alloy-grade cobalt refining outside China** `alloy-grade-cobalt-refining` (medium, 7 makers)
        - **L5 Cobalt hydroxide, mixed sulfide and matte intermediates (DRC, Indonesia, Cuba, Finland)** `cobalt-hydroxide-intermediates` (medium, 0 makers)
        - **L5 SmCo vacuum induction melting and alloy making** `samarium-cobalt-alloy-melting` (medium, 7 makers)
          - **L6 Samarium metal and samarium oxide** `samarium-metal` (high, 0 makers)
        - **L5 Solvent extraction, electrowinning and hydrogen reduction plant equipment** `cobalt-solvent-extraction-electrowinning-equipment` (medium, 2 makers)
          - **L6 Cobalt hydroxide / mixed hydroxide precipitate feed** `cobalt-hydroxide-intermediate` (medium, 0 makers)
          - **L6 SX extractants (e.g. phosphinic acids), kerosene diluent, sulphuric acid** `sx-extractants-reagents` (medium, 0 makers)
      - **L4 Cobalt hydroxide and intermediates (DRC copper-cobalt mines)** `drc-cobalt-hydroxide-intermediates` (medium, 0 makers)
      - **L4 Vacuum induction melting and strip-casting furnaces for SmCo alloy** `vacuum-induction-melting-furnaces` (medium, 5 makers)
        - **L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters** `vacuum-pumping-chambers-strip-caster` (medium, 8 makers) (seen above)
        - **L7 Medium-frequency induction power supplies and crucibles for rare-earth melting** `induction-power-supplies-melt` (medium, 5 makers) (seen above)
    - **L3 Samarium oxide and samarium metal** `samarium-oxide-metal` (high, 7 makers)
      - **L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides)** `rare-earth-separation` (high, 9 makers) (seen above)
      - **L4 Metallothermic reduction and vacuum distillation of Sm metal (lanthanum or calcium reductant, tantalum crucibles)** `samarium-reduction-distillation` (high, 3 makers)
        - **L5 Lanthanum or cerium misch metal chips and distilled calcium** `lanthanum-calcium-reductant` (medium, 0 makers)
        - **L5 Tantalum (crucibles, sheet)** `tantalum` (medium, 3 makers)
          - **L6 Electron-beam and vacuum melting furnaces for refractory metals** `electron-beam-melting-furnaces` (medium, 0 makers)
          - **L6 Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction)** `tantalum-chemical-separation` (medium, 0 makers)
          - **L6 Tantalum ore concentrate (tantalite, Ta2O5 basis)** `tantalum-concentrate` (medium, 0 makers)
        - **L5 Vacuum distillation and reduction furnaces with tantalum crucibles** `rare-earth-metal-vacuum-reduction-furnaces` (medium, 5 makers)
          - **L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills** `vacuum-pumps-magnet-furnaces` (low, 3 makers) (seen above)
          - **L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces** `high-purity-graphite-moly-hot-zones-magnet-furnaces` (medium, 10 makers) (seen above)
          - **L7 Medium-frequency induction power supplies and crucibles for rare-earth melting** `induction-power-supplies-melt` (medium, 5 makers) (seen above)
      - **L4 Solvent extraction equipment, extractants and acids for rare earth separation** `rare-earth-solvent-extraction-reagents` (high, 6 makers) (seen above)
      - **L4 Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal** `vacuum-distillation-furnaces` (low, 2 makers)
        - **L5 High-vacuum pumps (diffusion, turbo, Roots)** `high-vacuum-pump-trains` (medium, 0 makers)
        - **L5 Tantalum sheet, tube and fabricated crucibles** `tantalum-metal-sheet-crucibles` (medium, 0 makers)
        - **L7 Medium-frequency induction power supplies and crucibles for rare-earth melting** `induction-power-supplies-melt` (medium, 5 makers) (seen above)
    - **L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces)** `magnet-manufacturing-equipment` (high, 8 makers) (seen above)
    - **L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs)** `magnet-recycling-alternatives` (medium, 14 makers) (seen above)
    - **L4 Molten-salt electrolysis cells and metal-reduction furnaces** `rare-earth-metal-electrolysis-furnaces` (high, 4 makers) (seen above)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers) (seen above)
  - **L2 Stator hairpin winding and magnet-insertion assembly machinery** `motor-winding-machines` (medium, 0 makers)
  - **L3 Samarium oxide and samarium metal** `samarium-oxide-metal` (high, 7 makers) (seen above)
- **L1 Direct-drive and medium-speed wind turbine generators** `wind-turbine-generators` (high, 10 makers)
  - **L2 Copper winding wire/bar** `copper-bar` (medium, 0 makers)
  - **L2 Electrical steel laminations for stator** `generator-core-electrical-steel` (medium, 0 makers)
  - **L2 Large main bearings for direct-drive generators** `large-generator-bearings` (medium, 0 makers)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers) (seen above)
  - **L2 Winding and vacuum pressure impregnation equipment** `coil-winding-vpd` (medium, 0 makers)
- **L1 EV and hybrid traction motors (permanent-magnet synchronous)** `ev-traction-motors` (high, 20 makers)
  - **L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets** `bonded-hot-deformed-ndfeb` (medium, 5 makers)
    - **L3 Hot-press and die-upset equipment** `hot-press-die-upset-equipment` (medium, 0 makers)
    - **L3 Melt-spinning (rapid solidification) equipment** `melt-spinning-furnaces` (medium, 0 makers)
    - **L3 Melt-spun NdFeB ribbon (rapidly quenched powder)** `melt-spun-ndfeb-ribbon-powder` (high, 0 makers)
    - **L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake)** `ndpr-metal-alloy` (high, 9 makers) (seen above)
  - **L2 Copper magnet wire and hairpin conductors for stators** `magnet-wire-hairpin-copper` (medium, 0 makers)
  - **L2 Non-oriented thin-gauge electrical steel for stator and rotor cores** `electrical-steel-laminations` (medium, 0 makers)
  - **L2 SiC and IGBT traction inverter power modules** `igbt-sic-power-modules-inverters` (medium, 0 makers)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers) (seen above)
  - **L2 Stator hairpin winding and magnet-insertion assembly machinery** `motor-winding-machines` (medium, 0 makers) (seen above)
  - **L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources** `heavy-rare-earths-dy-tb` (high, 11 makers) (seen above)
- **L1 Hard-disk drive voice-coil and spindle motors** `hdd-motors` (low, 5 makers)
  - **L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets** `bonded-hot-deformed-ndfeb` (medium, 5 makers) (seen above)
  - **L2 Nickel/epoxy coating of thin magnet plates** `hdd-magnet-coating` (medium, 0 makers)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers) (seen above)
- **L1 Industrial servo, robot and humanoid actuator motors** `industrial-servo-robot-motors` (high, 18 makers)
  - **L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets** `bonded-hot-deformed-ndfeb` (medium, 5 makers) (seen above)
  - **L2 Electrical steel laminations for stators** `thin-gauge-electrical-steel` (medium, 0 makers) (seen above)
  - **L2 High-resolution optical/magnetic encoders and resolvers** `precision-encoders` (medium, 0 makers)
  - **L2 IGBT/SiC power modules and microcontrollers for servo drives** `power-semiconductors-drives` (medium, 0 makers)
  - **L2 Precision reducers (strain-wave and cycloidal gears)** `strain-wave-cycloidal-reducers` (medium, 0 makers)
  - **L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt)** `smco-magnets` (high, 9 makers) (seen above)
  - **L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** `sintered-ndfeb-magnets` (high, 18 makers) (seen above)
  - **L2 Stator hairpin winding and magnet-insertion assembly machinery** `motor-winding-machines` (medium, 0 makers) (seen above)

## How it fits together

Start with what the magnets do. Rare-earth permanent magnets sit inside motors and generators and let them be small and strong. Six uses sit at the top of this chain: EV traction motors [ev-traction-motors], wind generators [wind-turbine-generators], industrial, robot and humanoid servo motors [industrial-servo-robot-motors], hard-disk motors [hdd-motors], defense and aerospace actuators [defense-aerospace-actuators] and data-center cooling motors [datacenter-cooling-motors-fans]. Two families of magnet serve them. Sintered NdFeB [sintered-ndfeb-magnets] is the strongest and is the volume product. Samarium-cobalt [smco-magnets] is weaker but works at 300 C and above, so it goes into missiles, jet-engine actuators and satellites. Bonded and hot-deformed NdFeB [bonded-hot-deformed-ndfeb] is a smaller niche.

China dominates the magnet layer. The IEA puts China at about 94 percent of sintered magnets (2024 estimate, hypothesis), and Chinese output was about 330,000 t in 2025 (SMM, hypothesis). Large Chinese makers include JL Mag, Ningbo Yunsheng and Zhong Ke San Huan. Outside China the established plants are Shin-Etsu, TDK, Proterial, VAC and Neo (Estonia). New US plants at MP Materials, USA Rare Earth and Vulcan are only starting. MP made its first NdFeB at Independence in December 2025, and USA Rare Earth's first commercial sales are reported for Q3 2026. Treat all of these as ramp-up, not proven volume. Machining, coating and diffusion [magnet-finishing-coating-machining] is a skilled step in between. Customer qualification of 1 to 3 years is my estimate and is not verified.

Below the magnet is the metal and alloy layer [ndpr-metal-alloy]. Neodymium-praseodymium oxide is electrolysed in molten fluoride salt into metal, then alloyed with iron and boron and strip-cast into flakes. China Northern Rare Earth alone is reported at about 100,000 t/yr of magnetic alloy capacity. Ex-China merchant sources are only about 4 to 6 plants. They are Less Common Metals in the UK (owned by USA Rare Earth), Energy Fuels' Korean Metals Plant (1,300 t/yr installed, 3,600 t/yr planned), MP Materials, and a few Japanese and Vietnamese lines. This is the missing middle of the Western chain. A mine or separation plant outside China cannot reach a magnet without it. The equipment [magnet-manufacturing-equipment, rare-earth-metal-electrolysis-furnaces] is a small set of custom vacuum-furnace builders. ULVAC is the only one with a confirmed order, from Evolution Metals (eight contracts, $3.8M outstanding at 30 September 2026). SECO/WARWICK's Retech and ALD are plausible but unconfirmed. ULVAC says orders are about to triple (hypothesis). The cells and the process know-how are mostly in-house.

The heaviest constraint is separation [rare-earth-separation] and the heavy elements dysprosium and terbium [heavy-rare-earths-dy-tb]. Dy and Tb are what keep a magnet strong when hot. Solvent extraction pulls the near-identical elements apart through hundreds of mixing stages. Outside China, NdPr separation is effectively Lynas plus MP Materials, with Neo's Silmet plant, Solvay and small Energy Fuels volumes. Lynas ran about 2,082 t NdPr in the September 2026 quarter (reported, not opened). Only Lynas separates Dy and Tb at commercial scale, about 23 t in that quarter (reported, hypothesis). MP and Energy Fuels are at commissioning or pilot stage. Prices have split in two. Benchmark reports Dy oxide in Europe at about 16 times the Chinese price (snippet, hypothesis). China's April 2025 licensing of seven medium and heavy elements remains in force. The October 2025 package is suspended, and the suspension was extended to 10 January 2027 (press, hypothesis). Samarium [samarium-oxide-metal] is the same story. It is a minor by-product, its metal is made by reduction and distillation rather than electrolysis, and MP has a $150m DoW loan to build samarium oxide (confirmed in the MP 10-Q).

Feed comes from mining [rare-earth-mining-concentrate]. Bastnasite comes from Mountain Pass and Bayan Obo. Monazite is a by-product of mineral sands at Tronox and Chemours. Heavy-rich ionic clays come from southern China, Myanmar's Kachin State (about 70 percent of China's heavy feed per Ramaco, hypothesis) and Serra Verde in Brazil. USA Rare Earth bought Serra Verde on 3 September 2026 and began selling heavy mixed carbonate in November 2026 under a 15-year take-or-pay with US SIIE (10-Q, verified). Most other names (Aclara, Iluka, Arafura, Ucore, Critical Metals, Ramaco) are projects, not producers. Support layers are reagents [rare-earth-solvent-extraction-reagents], where China makes most extractants; cobalt for SmCo [cobalt-for-smco]; recycling and alternatives [magnet-recycling-alternatives], which are tiny and mostly pre-commercial; and policy [rare-earth-policy-controls]. The DoW price floor runs from 1 October 2025 to 31 December 2035 and is verified in the MP 10-Q. The $110/kg figure comes from my own recollection and a press report.

### Bottlenecks

- `heavy-rare-earths-dy-tb`: Only Lynas separates Dy/Tb commercially outside China, about 23 t per quarter (reported, hypothesis). Ex-China Dy oxide is about 16 times the Chinese price (Benchmark snippet, hypothesis). China's April 2025 controls stay in force, and MP describes the resulting shortages in its 10-Q. MP only expects separated Tb/Dy by end 2026, and that is a forecast. The tightest point in the chain. [verified]
- `rare-earth-separation`: Ex-China NdPr separation is effectively Lynas plus MP, at about 6,000 to 8,000 t/yr run-rate (calculated from reported quarterly output). New plants take 3 to 5 years. USA Rare Earth says it lacks its own separation until early 2028 (10-Q, verified). Know-how and extractants are Chinese-held. [hypothesis]
- `ndpr-metal-alloy`: The missing middle outside China. Only about 4 to 6 merchant metal and alloy plants exist, against China Northern's roughly 100,000 t/yr. A strip-cast feedstock delay at LCM hurt USA Rare Earth's Stillwater output (10-Q, verified). [verified]
- `samarium-oxide-metal`: Samarium is Chinese-controlled, and ex-China metal is scarce. USA Rare Earth and Allegro both disclose supply disruption (verified). MP took a $150m DoW loan for samarium oxide (verified). No Western price series was found. [verified]
- `sintered-ndfeb-magnets`: China makes about 94 percent (IEA 2024). Ex-China plants (Neo Narva, MP Independence, USA Rare Stillwater) are in early ramp-up. Customer qualification of 1 to 3 years is my estimate. [hypothesis]
- `rare-earth-solvent-extraction-reagents`: Extractants and SX design know-how are Chinese-dominated. Reports of Chinese extractant controls are unconfirmed. Western plant costs and schedules are slipping (Ucore, Aclara, press only). [hypothesis]
- `magnet-manufacturing-equipment`: Strip casters, jet mills and sintering furnaces come from a handful of ex-China builders (ULVAC with confirmed orders). ULVAC expects orders to triple (company statement via snippet). China reportedly restricts export of magnet equipment and technology. A shortage of the equipment itself is not evidenced. [hypothesis]
- `smco-magnets`: Low-volume, qualification-heavy supply with only about 3 Western defense-qualified makers (Arnold, VAC, Electron Energy) and Chinese-controlled samarium. DFARS rules from 1 January 2027 push buyers toward non-Chinese material. [hypothesis]

## Connections to other chains

- **EV and hybrid traction motors (permanent-magnet synchronous)** (`ev-traction-motors`)
  - the same makers: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [hypothesis, research]. High-speed permanent-magnet motor makers (Nidec, Allient-type motor firms) overlap with EV traction motor makers.
  - competing uses: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Magnetic-bearing chiller compressors and EV motors compete for the same high-grade sintered magnets.
  - shared equipment: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Rotor balancing and automatic winding equipment is shared.
  - shared equipment: Stator winding and magnet-assembly machinery in ai-chips (`motor-winding-machines`) [hypothesis, research]. Stator winding and magnet-assembly machinery is the same equipment family used to scale EV motor lines.
  - a shared input: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, research]. IGBT/SiC modules for drives.
  - a shared input: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo motors for chip tools and EV traction motors draw on the same sintered NdFeB magnet capacity.
  - a shared input: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, research]. Traction inverters use SiC/IGBT power modules, the same part family.
- **Direct-drive and medium-speed wind turbine generators** (`wind-turbine-generators`)
  - a shared input: Copper conductor (stator bars, field winding) in gas-turbines (`copper-bar`) [hypothesis, research]. Copper windings.
  - a shared input: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, research]. Stator laminations use electrical steel.
  - shared equipment: Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) in electrical-distribution (`coil-winding-vpd`) [hypothesis, research]. Vacuum pressure impregnation of coils.
  - the same product: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Same NdFeB magnet input, competing for the same capacity.
  - competing uses: Main shaft bearings (aerospace bearing steels, ceramic rolling elements) in aero-engines (`main-shaft-bearings`) [hypothesis, research]. Large precision bearings; weak link, hypothesis.
- **Industrial servo, robot and humanoid actuator motors** (`industrial-servo-robot-motors`)
  - the same product: Linear and planar motors with rare-earth magnets in ai-chips (`linear-planar-motors-magnets`) [hypothesis, research]. Linear and planar motors in lithography and wafer-handling tools are specialised servo motors using the same NdFeB (and sometimes SmCo). They compete with EV, robot and wind demand for high-grade magnet capacity and Dy/Tb.
- **Hard-disk drive voice-coil and spindle motors** (`hdd-motors`)
  - the same makers: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. Nidec (TSE:6594) is the dominant spindle-motor maker and also appears in cooling and AI-chips chains; node id is a guess.
- **Defense and aerospace motors, actuators and guidance systems** (`defense-aerospace-actuators`)
  - shared equipment: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Stator winding equipment used for actuator and fan motors.
  - a shared input: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Same samarium and SmCo supply feeds defense actuators and data-center high-temperature motors.
  - competing uses: Precision servo motors and encoders (Japanese) for scanners and tools in ai-chips (`precision-servo-motors-encoders`) [hypothesis, research]. Precision servo motors compete for the same SmCo/NdFeB supply and for motor-winding capacity.
  - the same product: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. Defense and engine actuators share the same SmCo supply base and the same qualification demands.
- **Data center cooling motors: magnetic-bearing chillers, pumps and fans** (`datacenter-cooling-motors-fans`)
  - one is made from the other: Compressors for data center chillers (centrifugal including oil-free magnetic-bearing, screw and scroll) in cooling (`chiller-compressors`) [hypothesis, research]. Oil-free magnetic-bearing centrifugal compressors contain the PM motor.
  - the same product: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. EC fan motors with PM rotors for heat rejection.
  - the same product: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [hypothesis, research]. Magnetic-bearing chiller motors and fan motors in cooling are the downstream users of this chain's sintered magnets.
  - the same product: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [verified, research]. This chain's deep node sintered-ndfeb-magnets is the same product as the cooling chain's shallow ndfeb-magnets.
  - the same product: Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps in cooling (`pump-motors-and-drives`) [hypothesis, research]. PM/EC circulator pump motors.
  - a shared input: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, research]. High-frequency motor cores need thin-gauge electrical steel.
  - the same makers: Electric motors and drives for dry pumps in ai-chips (`pump-motors-and-drives`) [hypothesis, research]. Motors for dry pumps in fabs, same motor type.
- **Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors** (`sintered-ndfeb-magnets`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Terbium oxide is consumed both in magnet diffusion and optical Faraday materials.
  - one is made from the other: Miniature magnets and polarisers (calcite, glass polarisers) for isolators in optical (`isolator-magnets-polarizers`) [hypothesis, research]. Miniature isolator magnets are cut from the same sintered NdFeB or SmCo blocks.
  - a shared input: Miniature magnets and polarisers (calcite, glass polarisers) for isolators in optical (`isolator-magnets-polarizers`) [hypothesis, research]. Miniature isolator magnets are NdFeB or SmCo cut from the same sintered blocks.
  - a shared input: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [verified, research]. Dy and Tb for high-coercivity grades and diffusion; same oxide and metal supply.
  - one is made from the other: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [verified, research]. High-speed permanent-magnet motors for magnetic-bearing chillers are a downstream user of this node.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Strip casters, jet mills and vacuum sintering furnaces are the same equipment set.
  - a shared input: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. Magnet swarf and end-of-life scrap are recycled into new alloy.
  - the same product: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [verified, research]. The cooling chain's shallow NdFeB node is the same sintered magnet. The same makers apply (JL Mag, Shin-Etsu, TDK, MP, USA Rare Earth). Cooling's chiller compressor, pump and fan motors draw on it.
  - a shared input: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [verified, research]. NdPr metal and strip-cast alloy is the direct raw material of every sintered magnet.
  - competing uses: Linear and planar motors with rare-earth magnets in ai-chips (`linear-planar-motors-magnets`) [hypothesis, research]. Semiconductor tool motors compete with EV, robot and wind for the same high-grade magnet capacity and Dy/Tb.
  - the same product: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo-motor magnets for chip tools are the same sintered NdFeB, from Shin-Etsu, Proterial, TDK and JL Mag, per the research agents. Makers named are not confirmed from primary sources.
  - competing uses: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. SmCo is the high-temperature alternative; shares Arnold and heavy rare earth separation capacity, and samarium is under the same Chinese licensing regime.
- **Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets** (`bonded-hot-deformed-ndfeb`)
  - a shared input: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. Cooling fan and pump motors may use bonded magnets (e.g. Arnold bonded magnets in commercial refrigeration motors). The node id was not checked in the index file.
  - a shared input: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Uses the same NdPr metal and alloy as sintered magnets.
- **Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt)** (`smco-magnets`)
  - competing uses: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Cobalt for SmCo (about 30% of alloy by mass) competes with superalloy cobalt for turbine parts for the same limited non-Chinese cobalt supply.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Vacuum induction melting, jet mills, magnetic-field presses and sintering furnaces are the same equipment used for NdFeB (strip casters apply less to SmCo).
  - a shared input: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. SmCo swarf from grinding is a recyclable source of samarium and cobalt, like NdFeB swarf.
  - the same product: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [verified, research]. The same SmCo magnets. Arnold (NYSE:CODI) is confirmed in its parent's 10-K. VAC and Electron Energy are also makers.
  - a shared input: Samarium oxide and samarium metal (rare-earth separation and metallization) in cooling (`samarium-oxide-metal`) [hypothesis, research]. Samarium oxide and metal feed both chains; supply is mostly Chinese and controlled.
  - the same makers: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo motor magnets for chip tools are mostly NdFeB, but Shin-Etsu, TDK and Proterial also make SmCo; the same magnet plants and furnaces serve both.
  - competing uses: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, research]. Aerospace superalloy cobalt and SmCo cobalt draw on the same refined cobalt market.
  - the same product: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [verified, research]. Torque motors and actuators in jet engines use the same SmCo magnets as defense actuators. Both depend on Chinese-controlled samarium.
- **Magnet machining, coating, grain-boundary diffusion and magnetising** (`magnet-finishing-coating-machining`)
  - the same makers: Miniature magnets and polarisers (calcite, glass polarisers) for isolators in optical (`isolator-magnets-polarizers`) [hypothesis, research]. Miniature isolator magnets are machined and coated by magnet finishers.
  - the same product: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Cooling chain's NdFeB magnets are finished by this step.
  - the same makers: Rotor retention sleeves and magnet coatings in cooling (`rotor-sleeve`) [hypothesis, research]. Magnet coatings and rotor sleeves are applied by the same magnet finishers for chiller motors.
  - the same product: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo-motor magnets need the same finishing.
  - a shared input: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. SmCo parts also need precision grinding; SmCo cannot be plated the same way and is often left bare or coated.
- **NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake)** (`ndpr-metal-alloy`)
  - a shared input: Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes in cooling (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Fluoride salts and graphite used in the molten-salt electrolysis bath.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [verified, research]. Strip casters and sintering furnaces gate alloy and magnet capacity; EMAT bought furnaces from ULVAC Korea.
  - competing uses: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. Recycled feed competes for the same small ex-China alloy capacity.
  - one is made from the other: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. This alloy is the feedstock for the sintered NdFeB magnets in chiller compressor and fan motors.
  - the same product: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [verified, research]. The same NdPr metal and strip-cast alloy node. Makers are LCM/USA Rare Earth, Energy Fuels' Korean plant and MP Materials, all confirmed in SEC filings.
  - shared equipment: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Same vacuum induction and reduction furnaces.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo, linear and planar motor magnets in lithography and wafer handling depend on this alloy.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Graphite anodes and cell linings come from isostatic or extruded graphite, the same material family as furnace graphite.
  - a shared input: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Mo/W worked parts for cells come from the same powder and sintering capacity (Plansee, Elmet). The cell use is an inference.
  - competing uses: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. Different alloy (SmCo) but shares ex-China metallization and vacuum melting know-how and defense funding.
  - a shared input: Tungsten (APT, metal powder) in aero-engines (`tungsten`) [hypothesis, research]. Electrolysis cells use tungsten cathodes and molybdenum crucibles (my inference from general knowledge, not tied to any maker in a source). Tungsten is Chinese-licensed, and aero and defense demand competes for it.
- **Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources** (`heavy-rare-earths-dy-tb`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Terbium for Faraday-rotator isolators draws on the same small ex-China heavy supply as magnet diffusion. Magnets will outbid on volume (inference).
  - the same product: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [verified, research]. The same Dy and Tb oxide and metal supply. This chain adds ex-China producers (Lynas, Energy Fuels, MP) and prices.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo, linear and planar motors in lithography and wafer tools use NdFeB magnets with Dy/Tb diffusion.
  - a shared input: Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite) in aero-engines (`heavy-rare-earth-ore-concentrate`) [hypothesis, research]. Ionic clay, xenotime and monazite concentrate feeds both Dy/Tb for magnets and yttrium for engine coatings.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. The same heavy-rare-earth separators (Chinese separators, Shin-Etsu, USA Rare Earth, Neo Silmet) make yttrium oxide for engine coatings and Dy/Tb for magnets, and compete for solvent-extraction stages and feed.
- **Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides)** (`rare-earth-separation`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Terbium oxide for Faraday-rotator isolators competes with terbium for magnets for the same small ex-China heavy supply.
  - competing uses: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttria for gas-turbine coatings comes out of the same separation plants.
  - the same product: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same separation step (heavy rare earth separation) in the gas-turbine coating chain.
  - a shared input: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [hypothesis, research]. Same extractants (P507, D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic.
  - a shared input: Rare-earth oxides (Ce, La, Y) in electrical-distribution (`rare-earth-oxides-additive`) [hypothesis, research]. Ce, La and Y oxide additives are co-products of the same separation plants, often lower-value.
  - the same makers: Rare-earth oxides (Ce, La, Y) in electrical-distribution (`rare-earth-oxides-additive`) [hypothesis, research]. Ce, La and Y oxides are co-products of the same separation circuits; sold to a different market.
  - one is made from the other: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Dy and Tb oxide are outputs of this separation step.
  - a shared input: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. Recycled swarf is an alternative feed to this separation step (MP recycling at Mountain Pass).
  - the same product: Separated NdPr oxide in cooling (`ndpr-oxide`) [verified, research]. Separated NdPr oxide is the main output.
  - a shared input: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, research]. Same extractant and acid supply.
  - the same product: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [verified, research]. The same solvent-extraction separation circuits. Separators are Lynas, MP, Energy Fuels and Neo. Energy Fuels' 10-Q confirms commercial NdPr and pilot-scale Dy/Tb.
  - one is made from the other: Samarium oxide and samarium metal (rare-earth separation and metallization) in cooling (`samarium-oxide-metal`) [hypothesis, research]. Sm oxide is made in this step and then reduced to metal.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Wafer-stage and lithography motors use NdFeB magnets built from this oxide.
  - competing uses: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium oxide for thermal-barrier coatings is separated in the same heavy circuits as Dy and Tb. The two uses compete for stages and feed.
  - shared equipment: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Yttrium separation runs on the same solvent-extraction lines and competes for them.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Heavy rare earth separation plants that make Dy and Tb are the same plants that would make yttrium oxide; capacity competes for the same circuits and heavy feedstock.
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same heavy-rare-earth-bearing feedstock (MREC, xenotime, monazite) feeds both yttria and Dy and Tb separation.
  - shared equipment: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same mixer-settler banks, extractants and calcination kilns are needed for yttrium separation for thermal barrier coatings; the same Chinese-controlled know-how.
  - one is made from the other: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. Samarium oxide from separation becomes samarium metal and SmCo magnets for aircraft torque motors; MP and Energy Fuels both split out Sm-rich concentrates.
- **Samarium oxide and samarium metal** (`samarium-oxide-metal`)
  - a shared input: Miniature magnets and polarisers (calcite, glass polarisers) for isolators in optical (`isolator-magnets-polarizers`) [hypothesis, research]. Optical isolator magnets may use SmCo or NdFeB; shares the same China-controlled rare-earth metal supply (node id not verified in index).
  - competing uses: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Cooling chain's rare-earth magnet constraint (Chinese metal/alloy makers, Shenghe, China Northern) shares the same Chinese separators and export licensing; node id not verified in index.
  - the same product: Samarium oxide and samarium metal (rare-earth separation and metallization) in cooling (`samarium-oxide-metal`) [verified, research]. The same samarium oxide and metal. USA Rare Earth's 10-Q confirms limited samarium metal for LCM. MP's $150m DoW samarium loan is confirmed in the MP 10-Q.
  - one is made from the other: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. Jet-engine chain depends on samarium-cobalt torque motors and actuators; this node supplies the samarium in that magnet (node id not verified in index, check all_nodes.json for the exact SmCo node).
- **Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime)** (`rare-earth-mining-concentrate`)
  - a shared input: Zircon-bearing heavy mineral sands concentrate and primary zircon in gas-turbines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, research]. The same mineral-sands concentrate is the source of zircon in the gas-turbine chain.
  - competing uses: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. Chiller compressor and pump motors in the cooling chain depend on the same NdPr and Dy/Tb mined supply that EV, wind and defense demand also draw on.
  - the same product: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Earlier chains already list MP, Lynas, Neo, USA Rare Earth and China Northern Rare Earth as rare earth makers; this node is their upstream mining layer (node id is a best guess).
  - a shared input: Zircon-bearing heavy mineral sands concentrate and primary zircon in aero-engines (`heavy-mineral-sands-zircon-concentrate`) [verified, research]. Monazite is a by-product of the titanium and zircon mineral-sands operations (Tronox, Chemours) that also feed zircon for investment casting. Tronox and Chemours text confirms monazite as a minor co-product.
  - the same product: Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite) in aero-engines (`heavy-rare-earth-ore-concentrate`) [verified, research]. Same product.
- **Cobalt metal and samarium-cobalt alloy feed** (`cobalt-for-smco`)
  - competing uses: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Turbine superalloy cobalt competes with SmCo for non-Chinese alloy-grade metal.
  - the same makers: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Gas-turbines chain lists CMOC, Vale Base Metals, Sherritt and Jinchuan as cobalt makers. Exact node id not verified.
  - the same product: Cobalt (metal) in cooling (`cobalt`) [hypothesis, research]. The cooling chain lists cobalt metal for SmCo as well.
  - one is made from the other: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Cooling chain lists Arnold SmCo (RECOMA) and Electron Energy; they consume the cobalt. Exact node id not verified.
  - a shared input: High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal in ai-chips (`ruthenium-molybdenum-refined-metal`) [hypothesis, research]. High-purity cobalt metal for deposition targets draws on the same refiners (Umicore, Sumitomo Metal Mining).
  - competing uses: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, research]. SmCo magnets and jet-engine superalloys both draw on refined cobalt. Vale's non-Chinese metal is only about 3.2 kt in 2025 (verified), so the pool is small.
- **Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces)** (`magnet-manufacturing-equipment`)
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Centorr, PVA TePla and ALD also build optical-crystal and graphite vacuum furnaces.
  - the same makers: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. ALD and Consarc vacuum induction furnaces serve turbine castings and magnet alloy.
  - the same makers: Custom vacuum and hydrogen furnace builders in electrical-distribution (`custom-furnace-builders`) [hypothesis, research]. The same small group of custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, Centorr) serves magnet sintering and other chains.
  - a shared input: Wear-resistant ceramic classifier wheels and jet mill liners in electrical-distribution (`jet-mill-classifier-wheels-ceramic`) [hypothesis, research]. Jet mills with ceramic classifier wheels and liners are used for magnet powder and other fine powders. Hosokawa Micron is the common maker.
  - shared equipment: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [hypothesis, research]. Strip-casting and vacuum induction melting furnaces are used both to make NdFeB alloy flake and, upstream, metal from electrolysis.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [verified, research]. The cooling chain already maps strip casters, jet mills and sintering furnaces. ULVAC's order from Evolution Metals is confirmed in an SEC 10-Q.
  - shared equipment: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Vacuum melting and reduction furnaces come from the same suppliers.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [verified, research]. The magnets from these machines go into lithography and wafer-handling motors.
  - competing uses: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Semiconductor fabs are the largest buyer of dry vacuum pumps (ULVAC, Ebara, Edwards), so chip demand sets vendor priorities.
  - shared equipment: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Sintering furnaces need graphite or molybdenum hot zones, pumps and heaters like the vacuum furnaces in jet engine and other chains; the same builders and hot-zone suppliers compete for them.
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Graphite or molybdenum hot zones, pumps and heaters for magnet sintering furnaces come from the same suppliers.
  - competing uses: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Large vacuum pump trains for strip casters and sintering compete with melt furnaces for the same pump vendors.
- **Solvent extraction equipment, extractants and acids for rare earth separation** (`rare-earth-solvent-extraction-reagents`)
  - a shared input: High-purity chlorine and hydrochloric acid in optical (`chlorine-hydrochloric-acid`) [hypothesis, research]. Chlor-alkali HCl is upstream of both. Optical needs high purity, magnets need technical grade.
  - the same product: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [verified, research]. The same extractant node feeding yttria separation.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same SX equipment for yttrium and heavy rare earth separation for thermal barrier coatings.
  - the same product: Mixer-settler banks, pumps and organic-phase tankage for SX in cooling (`mixer-settler-banks`) [hypothesis, research]. The same mixer-settler banks and organic tankage.
  - the same product: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [verified, research]. The same extractants (P507/PC88A, D2EHPA, Cyanex) and acids. USA Rare Earth's 10-Q confirms difficulty obtaining reagents and equipment. Maker attribution (Syensqo, Daihachi) is unverified.
  - the same makers: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Separators (Energy Fuels, MP, USAR, Neo, Lynas) are the customers of this equipment.
  - a shared input: Caustic soda in ai-chips (`caustic-soda`) [hypothesis, research]. Caustic soda is the same commodity. MP is recommissioning its own chlor-alkali plant (planned, 10-K).
  - a shared input: Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination in ai-chips (`hcl-hf-chlorine-leach-chemicals`) [hypothesis, research]. Hydrochloric acid is the same chlor-alkali commodity.
  - the same makers: Optical sorters, magnetic separators, flotation cells in ai-chips (`sorting-and-magnetic-separators`) [hypothesis, research]. Metso also makes mineral processing equipment used upstream of separation.
  - shared equipment: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) in aero-engines (`hafnium-zirconium-separation`) [hypothesis, research]. Zr/Hf separation also uses multi-stage solvent extraction and similar designers.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. The same mixer-settler banks, extractants and calcination kilns. They compete for the same few designers.
- **Molten-salt electrolysis cells and metal-reduction furnaces** (`rare-earth-metal-electrolysis-furnaces`)
  - the same product: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [verified, research]. Molten-salt electrolysis cells and vacuum induction melting furnaces are the same equipment set.
  - the same makers: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Cooling chain already lists strip casters, jet mills and sintering furnaces from ULVAC, SECO/WARWICK, ALD and Consarc; same makers and same ULVAC order books.
  - the same product: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [verified, research]. The cooling chain's NdPr metal and alloy node is the product these cells make; same makers (LCM/USAR, Energy Fuels KMP, MP Materials).
  - the same product: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [verified, research]. Calcium-reduction and vacuum furnaces for Dy, Tb and Sm metal.
  - a shared input: Gas purification, high-purity cylinders, valves and fluorine electrolysis cells in ai-chips (`gas-purifiers-cylinders-valves`) [hypothesis, research]. Fluorine/fluoride electrolysis cells and handling overlap in know-how (weak link).
  - a shared input: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. VIM crucible and refractory liners are a shared input.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. The same vacuum induction furnace builders (ULVAC, ALD, Consarc, SECO/WARWICK-Retech) serve superalloy melting. Rare-earth lines compete for their build slots (inference).
- **Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs)** (`magnet-recycling-alternatives`)
  - competing uses: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Scrap is a near-term non-Chinese Dy/Tb source, and reduced-Dy designs lower demand for it.
  - a shared input: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Carester and MP use recycled magnets as feed for Dy/Tb separation; reduced-Dy designs lower demand for the same scarce material.
  - the same product: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [verified, research]. The same swarf and end-of-life scrap feed. MP and USA Rare Earth confirm recycling plans in their filings.
  - one is made from the other: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Recycled alloy and oxide re-enter sintered NdFeB production used in magnetic-bearing chiller motors.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo and linear motors in lithography and wafer-handling tools use NdFeB; recycled or reduced-Dy magnets are a possible cushion but qualification is slow.
  - competing uses: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. SmCo is not replaced by iron nitride or ferrite at high temperature; no evidence found of SmCo recycling at scale.
- **Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic** (`rare-earth-extractants-acids`)
  - a shared input: High-purity chlorine and hydrochloric acid in optical (`chlorine-hydrochloric-acid`) [hypothesis, research]. Chlor-alkali HCl is the same upstream chemistry. Optical needs high purity and magnets need technical grade.
  - the same product: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [verified, research]. The gas-turbine chain has the same extractants and acids node, feeding yttria separation.
  - the same product: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [verified, research]. The cooling chain already maps the same extractants and acids, and names Syensqo Cyanex, Daihachi PC88A and Chinese P507 producers.
  - a shared input: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [verified, research]. This node is the consumable input to the SX separation circuits (Lynas, MP, Energy Fuels, Neo, USAR).
  - a shared input: Caustic soda in ai-chips (`caustic-soda`) [hypothesis, research]. Caustic soda is the same commodity as in the AI-chip chain.
  - a shared input: Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination in ai-chips (`hcl-hf-chlorine-leach-chemicals`) [hypothesis, research]. Hydrochloric acid and chlorine chemistry is the same commodity.
  - a shared input: Chlorine in aero-engines (`chlorine`) [hypothesis, research]. Chlorine and chlor-alkali supply underlies HCl and caustic.
  - competing uses: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium and heavy-rare-earth separation uses the same SX extractants (naphthenic acid, P507, Cyanex) as Dy and Tb.
  - shared equipment: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Mixer-settler banks and extractants are one system. Yttria for thermal-barrier coatings competes for the same SX circuits and extractants.
- **Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China** (`ionic-clay-heavy-rare-earth-feed`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Terbium and yttrium for Faraday rotator garnets compete with magnet use for the same scarce Tb and Y supply.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in gas-turbines (`heavy-ree-feedstock-ionic-clay-monazite`) [verified, research]. The same feed is the upstream of yttria for turbine thermal-barrier coatings.
  - one is made from the other: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [verified, research]. Dy/Tb oxide and metal derive from this feed after separation.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [verified, research]. The identical heavy-REE feedstock (ionic clay mixed carbonate, xenotime, monazite). Serra Verde, now owned by USA Rare Earth, is the one operating ex-China ionic-clay source (10-Q).
  - competing uses: Yttria and yttrium-oxyfluoride coating materials in ai-chips (`yttria-coating-materials`) [hypothesis, research]. Yttria for etch-chamber coatings uses yttrium co-produced in the same heavy clays and xenotime.
  - the same product: Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite) in aero-engines (`heavy-rare-earth-ore-concentrate`) [verified, research]. Heavy rare earth concentrate also feeds yttria/ytterbia for TBC and EBC powders; yttrium co-occurs in the same clays and xenotime.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [verified, research]. The same heavy-REE feedstock node already exists in the aero-engines chain.
- **Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr)** (`custom-furnace-builders`)
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Centorr, PVA TePla and ALD also build optical-crystal furnaces.
  - the same makers: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Vacuum induction melting furnaces from ALD and Consarc serve turbine castings and magnet alloy.
  - the same product: Custom vacuum and hydrogen furnace builders in electrical-distribution (`custom-furnace-builders`) [hypothesis, research]. Same builders (ALD, SECO/WARWICK, Ipsen, Centorr) make vacuum and hydrogen furnaces for other chains.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Cooling chain already lists strip casters, jet mills and vacuum sintering furnaces for magnets.
  - the same makers: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Metal reduction and VIM furnaces are built by the same vendors.
  - competing uses: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) in aero-engines (`custom-furnace-builders-cvi`) [hypothesis, research]. Aero-engine casting, VAR and CVI furnace orders compete for the same small group of engineering teams (ALD, Consarc, Centorr, SECO/WARWICK).
- **Strip casters, hydrogen decrepitation and field presses** (`magnet-field-presses-strip-casters`)
  - one is made from the other: Miniature magnets and polarisers (calcite, glass polarisers) for isolators in optical (`isolator-magnets-polarizers`) [hypothesis, research]. Isolator magnets come from the same rare earth magnet process.
  - shared equipment: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [verified, research]. That node lists vacuum induction melting and strip-casting furnaces for rare earth metal and alloy making.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [verified, research]. Cooling chain already lists strip casters, jet mills and vacuum sintering furnaces as magnet equipment.
  - one is made from the other: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [verified, research]. Sintered NdFeB magnets are the output of this equipment.
  - one is made from the other: Linear and planar motors with rare-earth magnets in ai-chips (`linear-planar-motors-magnets`) [hypothesis, research]. Wafer-stage motors use NdFeB magnets made on this equipment.
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Strip casters are vacuum induction melting furnaces; the same builders (ALD/AMETEK, Retech/SECO-WARWICK, PVA TePla, Consarc) compete for vacuum furnace engineering capacity.
- **Magnet swarf and end-of-life magnet scrap (feed)** (`magnet-swarf-recycling-feed`)
  - a shared input: Extractants (P507/D2EHPA, Cyanex), hydrochloric acid, oxalic acid and caustic in gas-turbines (`rare-earth-extractants-acids`) [hypothesis, research]. Long-loop recycling uses the same acids and extractants as primary rare-earth separation.
  - competing uses: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Swarf is the main non-Chinese near-term source of Dy and Tb, so recyclers compete with every magnet maker for the same scarce heavy rare earths.
  - the same product: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [verified, research]. The cooling chain already maps this same node as feed to NdPr metal and heavy rare earths; the product is identical.
  - one is made from the other: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Recycled alloy and oxide feed back into sintered NdFeB magnets for chiller compressors, magnetic-bearing motors and EC fans.
  - one is made from the other: Neodymium-iron-boron permanent magnets for servo motors in ai-chips (`rare-earth-magnets-ndfeb`) [hypothesis, research]. Servo-motor NdFeB magnets for chip tools draw on the same Dy and Tb supply that scrap recycling aims to supplement.
- **Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes** (`refractory-metal-crucibles-cathodes`)
  - competing uses: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Semiconductor and furnace graphite compete for the same fine-grain graphite capacity.
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same capacity node in a second chain.
  - the same product: Molybdenum and tungsten heating elements, shields in gas-turbines (`molybdenum-tungsten-heating-elements`) [hypothesis, research]. Mo/W worked parts from the same shops.
  - a shared input: Tungsten ore concentrate (scheelite, wolframite) in gas-turbines (`tungsten-concentrate-scheelite-wolframite`) [hypothesis, research]. Same scheelite/wolframite concentrate feeds W cathodes.
  - a shared input: Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder) in electrical-distribution (`molybdenum-oxide-concentrate`) [hypothesis, research]. Molybdenum oxide feed to hydrogen-reduced Mo powder.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Graphite anodes and linings come from isostatic or extruded graphite; same graphite makers and coke/pitch feed.
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Mo/W powder, sintering and rolling capacity is the same process that makes cathodes and crucibles.
  - a shared input: Molybdenite concentrate from copper-moly mines in aero-engines (`molybdenite-concentrate`) [hypothesis, research]. Molybdenum for crucibles comes from molybdenite concentrate and roasted oxide.
  - a shared input: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, research]. Needle/petroleum coke and pitch are the raw base for graphite.
  - a shared input: Tungsten (APT, metal powder) in aero-engines (`tungsten`) [hypothesis, research]. Same tungsten (APT/powder) supply, controlled by China; defense and aero demand competes for it.
  - the same makers: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Mo/W and graphite hot-zone makers (Plansee, Mersen) also make cell parts.
- **Vacuum furnace and strip caster builders** (`magnet-furnace-makers-strip-caster`)
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. PVA TePla, SECO/WARWICK, ALD and Centorr appear as custom vacuum furnace builders there too.
  - the same makers: Vacuum induction, arc and electroslag furnaces in cooling (`vim-var-esr-furnaces`) [hypothesis, research]. The cooling chain already lists ULVAC, ALD, Consarc and Retech for vacuum melting. This is the same builder set, now needed for rare-earth alloy.
  - a shared input: Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers) in aero-engines (`high-purity-graphite-furnace-hot-zones`) [hypothesis, research]. Graphite insulation and heating hot zones for vacuum furnaces come from the same graphite suppliers (SGL Carbon, Tokai Carbon).
  - a shared input: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Strip casters need large vacuum pumping systems from Leybold/Edwards/Pfeiffer, Ebara and ULVAC. These are the same pump makers as in melt furnaces for superalloys.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. The same builders (ULVAC, ALD, Consarc, Retech/SECO/WARWICK) make vacuum induction melting furnaces for superalloys. Rare-earth ex-China build-outs and aero-engine melt capacity draw on the same small furnace-builder pool.
  - competing uses: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. Vacuum melting engineering, build slots and vacuum components are shared between magnet alloy lines and aerospace or bearing-steel melting furnaces.
- **Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates)** (`organophosphorus-extractant-precursors`)
  - a shared input: MOCVD-grade phosphine and arsine in optical (`hydride-gases`) [hypothesis, research]. Phosphine gas is both a semiconductor hydride gas and the starting point for phosphinic-acid extractants of the Cyanex type.
  - competing uses: Yellow phosphorus and high-purity arsenic metal in optical (`yellow-phosphorus-arsenic-feedstock`) [hypothesis, research]. Yellow phosphorus is the root input of PCl3/POCl3 and also of semiconductor-grade phosphorus and phosphine; both draw on the same Chinese-dominated elemental phosphorus supply (Hubei Xingfa, ICL).
  - the same makers: Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate) in electrical-distribution (`metal-phosphate-solutions`) [hypothesis, research]. ICL and Chinese phosphate chemical makers supply phosphate coating chemistry and also phosphorus chlorides; they draw on the same phosphorus feedstock.
  - the same product: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, research]. This node is the upstream chemistry of the extractants node already mapped in the cooling chain (P507/PC88A, D2EHPA, Cyanex, with Syensqo, Daihachi and Chinese P507 producers as makers).
  - a shared input: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. The same extractants feed every solvent-extraction rare earth separation circuit (MP, Lynas, Energy Fuels, USA Rare Earth, Neo, Solvay).
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Duplicate node for rare-earth extractant and SX hardware in aero-engines and gas-turbines chains.
  - the same makers: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [hypothesis, research]. Syensqo Cyanex extractants also appear in rhenium/hafnium solvent extraction, so Cyanex precursor capacity serves more than one chain.
- **Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China** (`heavy-rare-earth-separation-ex-china`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Optical isolators (Faraday rotators) use Tb and Gd oxide drawn from the same small separated heavy pool as magnets. Magnets will outbid them on volume.
  - the same makers: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same heavy rare earth separation plants, here for yttria for gas-turbine thermal barrier coatings.
  - one is made from the other: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Output of this node (separated Dy and Tb oxide) is the input to the cooling chain's Dy/Tb oxide and metal node.
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Takes MREC and xenotime feed as input, the same feedstock node as in cooling, aero-engines and gas-turbines.
  - the same product: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. The cooling chain already maps heavy rare earth SX circuits, which is this same process, so the node can be merged.
  - the same makers: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. The same solvent extraction circuits that separate Dy and Tb also separate yttrium (and Yb) for thermal barrier coatings. Yttrium is the largest-volume heavy rare earth, so the two uses compete for the same SX stages at Lynas, Energy Fuels, Neo Silmet and Solvay.
  - shared equipment: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. The same mixer-settler banks, extractants and calcination kilns are needed in the aero-engines and gas-turbines chains.
- **Alloy-grade cobalt refining outside China** (`alloy-grade-cobalt-refining`)
  - competing uses: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Superalloy cobalt for turbine blades and combustor alloys competes with SmCo for non-Chinese alloy-grade metal.
  - a shared input: Cobalt hydroxide / mixed sulfide intermediates (DRC, Indonesia HPAL) in gas-turbines (`copper-nickel-ore-cobalt-byproduct`) [hypothesis, research]. Hydroxide and sulfide intermediates from DRC and Indonesia are the feed for the refiners here.
  - the same product: Cobalt (metal) in cooling (`cobalt`) [hypothesis, research]. Cooling chain lists cobalt metal for SmCo in chiller and motor magnets.
  - one is made from the other: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. SmCo magnet makers (Arnold, VAC, EEC) are the buyers of this cobalt.
  - a shared input: High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal in ai-chips (`ruthenium-molybdenum-refined-metal`) [hypothesis, research]. High-purity cobalt metal for interconnect and deposition targets draws on the same refiners (Umicore, Sumitomo Metal Mining).
  - a shared input: Cobalt (superalloy grade) in aero-engines (`cobalt`) [hypothesis, research]. Same refined cobalt metal feeds superalloys for jet engines and SmCo magnets; both draw on the same small non-Chinese metal supply.
  - one is made from the other: Samarium-cobalt magnets for torque motors and resolvers in aero-engines (`smco-magnets-torque-motors`) [hypothesis, research]. SmCo magnets made from this cobalt go into jet-engine torque motors and actuators.
- **Chinese strip caster, HD furnace and field press builders (unnamed)** (`ndfeb-equipment-chinese-builders`)
  - competing uses: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Same VIM furnace builders serve turbine castings.
  - the same makers: Custom vacuum and hydrogen furnace builders in electrical-distribution (`custom-furnace-builders`) [hypothesis, research]. Same custom vacuum and hydrogen furnace builders (SECO/WARWICK, Ipsen, ALD, ULVAC, Shenyang Hengjin) compete for the same build slots.
  - shared equipment: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [hypothesis, research]. Vacuum induction melting and strip-casting furnaces are shared with rare-earth metal and alloy production.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [calculated, research]. Same equipment set (strip casters, jet mills, sintering furnaces) mapped from the cooling chain; known makers there are ULVAC, SECO/WARWICK, ALD, Hosokawa and Shenyang Guangtai Vacuum.
  - competing uses: Vacuum induction melting furnaces in aero-engines (`vim-furnaces`) [hypothesis, research]. Vacuum induction melting furnaces for superalloys and for rare-earth alloy strip casting draw on the same few builders.
- **Japanese and European vacuum furnace and jet mill builders** (`ndfeb-ex-china-equipment-builders`)
  - shared equipment: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Sintering furnace builders also supply other powder-metal sintering uses.
  - competing uses: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Vacuum pumps are demanded by semiconductor tools and by furnaces alike (ULVAC and others make both).
  - the same makers: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) in aero-engines (`custom-furnace-builders-cvi`) [hypothesis, research]. Same small group of custom high-temperature vacuum furnace builders (SECO/WARWICK-Retech, ALD, PVA TePla, Ipsen) serve both; their engineering capacity is shared. Chain key guessed from earlier known-company entries.
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Graphite or molybdenum hot zones, pumps and heating elements are inputs to magnet sintering furnaces as well.
- **Large vacuum pumps, vessels and chill-wheel assemblies for strip casters** (`vacuum-pumping-chambers-strip-caster`)
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. The data center cooling chain already carries a strip caster / jet mill / sintering furnace node; this node is a sub-component of it.
  - a shared input: Dry vacuum pumps and gate valves in ai-chips (`high-vacuum-pumps-valves`) [hypothesis, research]. Dry pumps and valves for fab tools use the same vendors.
  - competing uses: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Semiconductor fabs are the largest buyer of dry pumps; chip-fab demand sets the pump vendors' priorities and capacity, though magnet casters need only a small share.
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. High-capacity Roots/dry/oil pump trains for melting furnaces are the same product class as those used on superalloy VIM/VAR furnaces; same vendors (Edwards, Leybold, Busch, Ebara).
  - a shared input: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same pump vendors serve CVI furnaces for ceramic composites.
  - the same makers: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. VIM furnace builders (ALD, Consarc, SECO/WARWICK, PVA TePla) also build NdFeB strip-cast furnaces, so the two chains compete for the same builders' engineering and delivery slots.
- **Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes** (`fluoride-salts-neodymium-fluoride`)
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Same graphite supply
  - the same product: Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes in cooling (`fluoride-salts-neodymium-fluoride`) [verified, research]. Same node mapped in data center cooling chain (magnet supply for pumps and fans)
  - a shared input: Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte in cooling (`hydrofluoric-acid-calcium-reductant`) [hypothesis, research]. Anhydrous HF is the fluorination reagent
  - a shared input: Acid-grade fluorspar and anhydrous HF in ai-chips (`acid-grade-fluorspar-hf`) [hypothesis, research]. Acid-grade fluorspar and HF also feed semiconductor fluorine chemicals; competing use for HF
  - a shared input: Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) in ai-chips (`fluorspar-hydrofluoric-acid`) [hypothesis, research]. Same fluorspar/HF supply
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Fine-grain graphite for anodes competes with isostatic graphite for furnace parts
- **Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite)** (`heavy-ree-feedstock-ionic-clay-monazite`)
  - one is made from the other: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Downstream oxides (Gd, Tb, Y) come from this feed and compete for the same separation capacity.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in gas-turbines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock, used for yttrium separation.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock, used for Dy and Tb in motors.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock node, different end use.
- **Thorium and uranium residue handling and radioactive waste permits for monazite processing** (`rare-earth-radioactive-residue-management`)
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Monazite and xenotime feedstock is the source of the radioactive residue; same Energy Fuels and Lynas feed streams.
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in aero-engines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Yttrium and heavy-rare-earth separation for aerospace coatings also depends on licensed monazite and xenotime processing.
- **Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** (`vacuum-furnace-hot-zones`)
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in optical (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in electrical-distribution (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in cooling (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - competing uses: High-purity isostatic graphite blocks (for moulds) in ai-chips (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Semiconductor graphite parts compete for the same isostatic graphite and purification capacity.
  - a shared input: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, research]. Graphite felt insulation for hot zones.
  - the same makers: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite heaters and insulation from Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden serve both chains.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Isostatic graphite blocks are the raw input to graphite hot zones in both chains.
  - a shared input: TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy) in aero-engines (`tzm-plate-billet`) [hypothesis, research]. Molybdenum and TZM plate is the input to all-metal hot zones; Elmet and Plansee supply both.
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. The aero-engine chain has a node with the identical name; same hot-zone supply base.
- **Oxygen-free jet mills and classifiers** (`jet-mill-classifier-systems`)
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [calculated, research]. The cooling chain lists strip casters, jet mills and vacuum sintering furnaces as one equipment node; same jet mills.
  - the same makers: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Gas-turbine chain node for flame furnaces, classifiers and jet mills lists the same powder-equipment makers (Hosokawa Micron TSE:6277). Node id is approximate; I saw only the truncated text 'roidizing-furnaces'.
- **Hydrogen processing (HPMS) furnaces and drive disassembly machines** (`hydrogen-processing-furnaces-hpms`)
  - the same makers: Custom vacuum and hydrogen furnace builders in electrical-distribution (`custom-furnace-builders`) [hypothesis, research]. Same custom vacuum and hydrogen furnace builder pool.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Cooling chain maps strip casters, jet mills and vacuum sintering furnaces, the same builders as hydrogen decrepitation furnaces.
- **VIM crucible and refractory liners** (`vim-crucibles-refractories-input`)
  - competing uses: High-purity quartz sand and fused-quartz crucibles for crystal growth in ai-chips (`hpq-quartz-crucibles`) [hypothesis, research]. Different material (fused quartz) but shared crucible-making skills; not a direct substitute.
  - the same product: Melt crucibles, tundish and nozzle ceramics in aero-engines (`induction-melting-crucibles-refractories`) [hypothesis, research]. Melt-path ceramics for atomizers; same refractory houses.
  - shared equipment: Isostatic presses and high-temperature kilns for oxide ceramics in aero-engines (`isostatic-presses-kilns-ceramics`) [hypothesis, research]. Same presses and kilns make high-purity oxide crucibles.
  - the same product: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [verified, research]. Same VIM ceramic liner product, researched in the aero-engines chain with maker hypotheses (Vesuvius, Morgan, Saint-Gobain, Almath, Japanese houses).
- **Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte** (`fluoride-salts-ndf3-lif`)
  - competing uses: Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) in gas-turbines (`tantalum-chemical-separation`) [hypothesis, research]. Hydrofluoric-acid solvent-extraction and reduction plants for K2TaF7 draw on the same HF supply and fluoride chemistry handling.
  - a shared input: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid in cooling (`acid-grade-fluorspar-hf`) [hypothesis, research]. Acid-grade fluorspar and HF also feed refrigerants and fluoroaluminate flux, so they compete for the same HF capacity.
  - the same product: Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte in cooling (`hydrofluoric-acid-calcium-reductant`) [hypothesis, research]. The cooling chain maps anhydrous HF, fluorinating agents and molten-salt electrolyte as a node for the same class of fluoride salts used in rare-earth metal reduction.
  - a shared input: Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) in ai-chips (`fluorspar-hydrofluoric-acid`) [hypothesis, research]. Fluorspar-derived anhydrous HF is the fluorine source for these salts and also feeds NF3 and WF6 for chips, so the two chains draw on the same HF supply.
- **High-current DC rectifiers and induction power supplies** (`dc-rectifiers-furnace-power`)
  - the same makers: High-current power supplies and induction heating systems for graphitization in optical (`graphite-furnace-power-supplies`) [hypothesis, research]. High-current supplies for graphitization from the same rectifier vendors.
  - the same product: Electrodes and DC rectifiers for electrowinning cells in optical (`titanium-graphite-electrodes-rectifiers`) [hypothesis, research]. DC rectifiers for electrowinning cells (indium).
  - the same product: High-power medium-frequency induction power supplies (IGBT/SiC inverters) in gas-turbines (`mf-induction-power-supplies`) [hypothesis, research]. Same IGBT/SiC medium-frequency induction supply.
  - the same product: Medium-frequency induction power supplies in cooling (`mf-induction-power-supplies`) [hypothesis, research]. Same product in the magnet-furnace branch of the cooling chain.
  - the same makers: Plating lines: tanks, rectifiers, conveyors in ai-chips (`plating-line-hardware`) [hypothesis, research]. Plating rectifiers come from the same DC power vendors.
  - the same product: High-current DC power supplies and controls for VAR/ESR arcs in aero-engines (`high-current-dc-power-supplies`) [hypothesis, research]. High-current DC supplies for VAR/ESR arcs use the same rectifier families and vendors.
  - the same product: Rectifier/induction power supply expertise (shared) in aero-engines (`mf-induction-power-supplies`) [hypothesis, research]. Medium-frequency induction supplies for VIM are the same product.
- **Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel)** (`mixer-settler-fabrication`)
  - the same product: Mixer-settler banks, pumps and organic-phase tankage for SX in cooling (`mixer-settler-banks`) [verified, research]. Same product: mixer-settler banks, pumps and organic-phase tankage for SX, with the same known makers (Metso, Chinese turnkey vendors).
  - a shared input: Corrosion-resistant coated or Ni-alloy pump rotors and housings in aero-engines (`corrosion-resistant-pump-castings-and-rotors`) [hypothesis, research]. Corrosion-resistant pumps are an input to SX banks.
  - shared equipment: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) in aero-engines (`hafnium-zirconium-separation`) [hypothesis, research]. Zr/Hf separation also uses SX banks.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same SX equipment for rare-earth separation (also gas-turbines chain).
- **Calcination kilns and oxalate precipitation and filtration units** (`calcination-kilns-oxalate-precip`)
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same product grouping, mixer-settlers plus calcination kilns.
  - shared equipment: Rotary kiln calciners and coolers in gas-turbines (`rotary-calciner-kilns`) [hypothesis, research]. Rotary kiln calciners built by the same thermal-processing vendors; may compete for kiln-builder capacity.
  - the same makers: Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces in electrical-distribution (`industrial-furnace-vendors`) [hypothesis, research]. Rotary and controlled-atmosphere furnace vendors overlap.
  - shared equipment: Rotary kilns, calciners, jet mills and classifiers for fine MgO in electrical-distribution (`mgo-calcining-kilns`) [hypothesis, research]. High-purity calcining kilns with contamination control; same vendor type.
  - a shared input: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, research]. Oxalic acid is the precipitant here and is listed in the extractants and acids node.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Aero-engines chain names the same kilns together with mixer-settlers for rare earth separation.
- **Mixer-settler banks and SX plant engineering** (`sx-mixer-settler-equipment`)
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same SX equipment node.
  - the same product: Mixer-settler banks, pumps and organic-phase tankage for SX in cooling (`mixer-settler-banks`) [hypothesis, research]. Same mixer-settler banks and organic tankage for SX.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same SX equipment node.
  - the same makers: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners in aero-engines (`rhenium-hafnium-refining-equipment`) [hypothesis, research]. Metso hydrometallurgy and SX plants are named there too.
- **Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal** (`vacuum-distillation-furnaces`)
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Other chains already name vacuum-furnace builders (ALD/AMG, Centorr/AMETEK, PVA TePla, Consarc, Nabertherm, SECO/WARWICK) and tantalum processors (Global Advanced Metals, Taniobis/JX, Ningxia Orient). Node id in the other chain is not verified; match by furnace-builder names. Same builders could in principle supply vacuum furnaces, but it is not confirmed that they sell Sm distillation units.
- **Vacuum induction melting and strip-casting furnaces for SmCo alloy** (`vacuum-induction-melting-furnaces`)
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. This is a guess from the engine's known list. The same ALD, Consarc and Retech/SECO-WARWICK builders serve superalloy VIM in aero-engine and gas-turbine chains. The exact node id in those chains was not verified.
- **Graphite and molybdenum hot zones, insulation and heating elements** (`furnace-hot-zones-graphite-moly`)
  - competing uses: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Optical CVD furnaces compete for the same high-purity isostatic graphite and halogen purification capacity.
  - the same makers: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Gas-turbine DS/SX furnaces use the same graphite hot-zone makers.
  - the same product: Graphite or molybdenum hot zones and insulation in electrical-distribution (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Identical node title; same hot-zone makers.
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in cooling (`vacuum-furnace-hot-zones`) [hypothesis, research]. Same product mapped in the cooling chain.
  - competing uses: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Semiconductor graphite parts draw on the same isostatic graphite supply.
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Same vacuum-furnace hot-zone product; same graphite and molybdenum supplier pool.
- **High-vacuum pumps and hydrogen-safe systems** (`vacuum-pumping-systems-melt`)
  - the same product: High-capacity vacuum pump trains in gas-turbines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: High-capacity vacuum pump trains in electrical-distribution (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: Dry vacuum pumps and gate valves in ai-chips (`high-vacuum-pumps-valves`) [hypothesis, research]. Semiconductor fabs use the same Edwards, Ebara, Pfeiffer, ULVAC, Shimadzu and Osaka Vacuum pump families. The node id is a guess; the engine index was only grepped for names, not confirmed. Check the index before using it.
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
- **Induction power supplies and furnace controls** (`induction-power-supplies`)
  - the same product: High-power medium-frequency induction power supplies (IGBT/SiC inverters) in gas-turbines (`mf-induction-power-supplies`) [hypothesis, research]. Same medium-frequency induction power supplies, used for vacuum induction melting of superalloys.
  - the same product: Medium-frequency induction power supplies in cooling (`mf-induction-power-supplies`) [hypothesis, research]. Same product used in rare-earth metal melting and strip casting upstream of cooling-related magnets.
  - a shared input: Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors) in aero-engines (`igbt-power-modules-inverters`) [hypothesis, research]. Both use IGBT/SiC power modules and capacitors; these compete for the same power-semiconductor capacity.
  - the same product: Rectifier/induction power supply expertise (shared) in aero-engines (`mf-induction-power-supplies`) [hypothesis, research]. Same product used in vacuum induction melting for jet-engine alloys.
- **Large vacuum vessel fabrication** (`large-gas-tight-vacuum-vessels`)
  - the same product: Large gas-tight stainless and graphite-lined vacuum vessels and graphite hot zones in aero-engines (`large-gas-tight-vacuum-vessels`) [hypothesis, same_id]. Both chains have a node with the same node id (large-gas-tight-vacuum-vessels).
- **Vacuum pumps, copper casting wheels, crucibles and induction power supplies** (`ndfeb-furnace-vacuum-pumps-copper-wheels`)
  - shared equipment: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same vacuum induction melting furnace technology and induction power supplies used for superalloy melting; Consarc/Inductotherm and ALD compete for the same builders' capacity.
- **Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment** (`hydrogen-processing-hpms-equipment`)
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, research]. Vacuum furnace hot zones and pumps are also inputs here.
  - the same makers: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, research]. Same class of vacuum/hydrogen furnace builders; Centorr Vacuum Industries (AMETEK) appears in both chains.
- **Acid leaching, solvent-extraction circuits and reagents for long-loop recycling** (`recycling-hydromet-reagents-equipment`)
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same product class: solvent extraction banks, extractants and kilns for rare earth separation.
  - a shared input: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, research]. Recycling circuits use the same extractants (P507, PC88A, Cyanex) and HCl/oxalic acid.
  - shared equipment: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Same mixer-settler separation circuits used for primary heavy rare earths; recyclers compete for the same engineering firms and extractants.
  - a shared input: Strong-base ion-exchange resins in aero-engines (`ion-exchange-resins`) [hypothesis, research]. Ion-exchange or chromatographic separation (ReElement's route) uses specialty resins from Purolite, LANXESS, DuPont.
  - shared equipment: Hydrometallurgy and solvent-extraction plant engineering in aero-engines (`solvent-extraction-plant-engineering`) [hypothesis, research]. Hydrometallurgy and SX plant engineers (e.g. Metso) serve both rhenium and rare-earth circuits.
- **Tungsten APT and high-purity tungsten powder** (`tungsten-apt-powder-rare-earth`)
  - the same product: Ammonium paratungstate (APT) in gas-turbines (`ammonium-paratungstate`) [hypothesis, research]. Same APT product; same makers (Almonty, GTP, Elmet, Xiamen Tungsten) and the same Chinese export licensing.
  - the same makers: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same W powder sintering makers compete for capacity.
  - shared equipment: Rare-earth fluorides and LiF/NdF3 electrolyte salts, graphite anodes and tungsten or molybdenum cathodes in cooling (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. W cathodes used in the same electrolysis cells.
  - competing uses: High-purity tungsten metal powder for WF6 in ai-chips (`high-purity-tungsten-metal`) [hypothesis, research]. High-purity W powder for WF6 competes for the same Chinese-controlled APT.
  - the same product: Tungsten (APT, metal powder) in aero-engines (`tungsten`) [hypothesis, research]. Tungsten APT and powder for superalloy and forging dies.
- **Fine-grain and extruded graphite blocks for anodes and cell linings** (`isostatic-graphite-anodes-cell-lining`)
  - shared equipment: Graphitisation furnaces, large cold isostatic presses and graphite machining in aero-engines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same graphitisation furnaces and cold isostatic presses.
  - competing uses: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Furnace hot zones draw on the same fine-grain graphite capacity.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Same isostatic graphite blocks and the same makers (Toyo Tanso, Tokai, Mersen, SGL, POCO, Fangda), at coarser purity.
  - a shared input: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, research]. Same coke and binder pitch inputs.
- **Molybdenum oxide and hydrogen-reduced Mo powder** (`molybdenum-oxide-powder-rare-earth`)
  - the same product: Molybdenum trioxide and ammonium molybdate (feed to hydrogen-reduced powder) in electrical-distribution (`molybdenum-oxide-concentrate`) [hypothesis, research]. Molybdenum trioxide and ammonium molybdate feeding hydrogen-reduced powder.
  - competing uses: High-purity molybdenum and silicon sputtering targets in ai-chips (`sputtering-targets-mo-si`) [hypothesis, research]. Semiconductor moly targets compete for high-purity Mo powder.
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same Mo/W powder and sintering step, with the same makers (Plansee, Elmet, Jinduicheng).
  - the same product: Molybdenum oxide from concentrate (mined molybdenite) in aero-engines (`molybdenum-concentrate-roasting`) [hypothesis, research]. Roasting concentrate to molybdenum oxide is the upstream step for this part.
  - competing uses: TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy) in aero-engines (`tzm-plate-billet`) [hypothesis, research]. TZM and Mo plate and billet draw on the same Mo powder capacity.
- **Hydrogen sintering furnaces, swaging and rolling lines for W and Mo** (`hydrogen-sintering-swaging-rolling-wm`)
  - shared equipment: Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder in gas-turbines (`apt-hydrogen-reduction-furnaces`) [hypothesis, research]. Hydrogen furnaces for APT to W powder are the upstream sibling of the sintering furnaces.
  - the same product: Hydrogen reduction furnaces, high-temperature sintering furnaces, rolling and forging mills in gas-turbines (`hydrogen-reduction-and-sintering-furnaces`) [hypothesis, research]. Same family of hydrogen reduction and high-temperature sintering furnaces and rolling and forging mills for W/Mo; the same furnace vendors serve both.
  - competing uses: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. TZM Mo dies are made on the same sintering, swaging and rolling lines.
  - the same makers: Molybdenum and tungsten powder, sintering and rolling capacity in aero-engines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same W/Mo powder, sintering and rolling capacity at Plansee, Elmet and GTP competes for the same lines as magnet-chain cathodes.
- **Graphite hot zones and refractory crucibles for vacuum melting** (`high-purity-graphite-furnace-hot-zones-magnet`)
  - the same makers: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Graphite hot zones for high-temperature furnaces.
  - the same makers: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite specialists (Toyo Tanso, Tokai Carbon, SGL, Mersen, Entegris/POCO, Schunk) supply vacuum furnace hot zones; competes for same isostatic graphite capacity.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Same isostatic graphite blocks input.
  - the same product: VIM crucible and ceramic refractory liners in aero-engines (`vim-crucibles-refractories`) [hypothesis, research]. VIM crucibles and refractories for melts; same product family.
- **Chinese strip caster and vacuum sintering furnace builders** (`chinese-vim-sc-builders`)
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Vacuum induction melting furnaces compete for the same vacuum furnace builders' capacity.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Same strip caster and vacuum sintering furnace product in the data center cooling chain.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Chinese vacuum metallurgy furnace builders (Shenyang and Xi'an) and ALD/Consarc build VIM furnaces for superalloys as well as magnet alloy.
- **Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3)** (`yellow-phosphorus-chlorides`)
  - a shared input: Yellow phosphorus and high-purity arsenic metal in optical (`yellow-phosphorus-arsenic-feedstock`) [hypothesis, research]. Yellow phosphorus is the common upstream for 6N-7N phosphorus and phosphine.
  - the same product: Yellow (white) phosphorus feedstock and electric-furnace phosphorus in optical (`yellow-phosphorus-crude`) [hypothesis, research]. Same furnace-made elemental phosphorus feeds both the optical (InP, high-purity phosphorus) and rare-earth extractant chains.
  - competing uses: Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate) in electrical-distribution (`metal-phosphate-solutions`) [hypothesis, research]. Thermal phosphoric acid and phosphates (from yellow phosphorus) compete for the same furnace phosphorus.
  - a shared input: Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks in ai-chips (`silicon-metal-ammonia-hydrogen-feedstocks`) [hypothesis, research]. That node lists phosphorus feedstock for chip dopants and compounds.
- **Phosphine and olefin-derived phosphinic/phosphonic intermediates** (`phosphine-alkylation-intermediates`)
  - the same product: MOCVD-grade phosphine and arsine in optical (`hydride-gases`) [hypothesis, research]. MOCVD-grade phosphine gas is the same molecule; semiconductor-grade supply (Entegris, Nata, Linde, Air Liquide, Nippon Sanso) shares phosphine production capacity with any extractant-grade need.
  - a shared input: Yellow (white) phosphorus feedstock and electric-furnace phosphorus in optical (`yellow-phosphorus-crude`) [hypothesis, research]. Yellow phosphorus is the feedstock for phosphine.
- **Vacuum distillation and reduction furnaces with tantalum crucibles** (`rare-earth-metal-vacuum-reduction-furnaces`)
  - competing uses: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Turbine blade casting furnaces draw on the same builders' capacity; gas-turbine notes cite strong ALD and Retech orders.
  - the same makers: Custom vacuum and hydrogen furnace builders in electrical-distribution (`custom-furnace-builders`) [hypothesis, research]. Custom vacuum furnace builders overlap.
  - the same makers: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Strip casters, jet mills and sintering furnaces come from the same builders.
  - the same product: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Same node id in the data center cooling chain (vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles) with the same four builders.
  - shared equipment: Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells in aero-engines (`kroll-reactors-distillation`) [hypothesis, research]. Vacuum distillation furnaces (ALD) are the same technology class as titanium Kroll distillation.
  - competing uses: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Jet engine VIM/VAR furnaces compete for the same builders' engineering and build slots (ALD, Retech, Consarc, ULVAC).
- **Tantalum (crucibles, sheet)** (`tantalum`)
  - the same product: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. Same metal and processors, but superalloy grade rather than sheet; tantalum is already mapped as constrained there.
  - shared equipment: Vacuum reduction and induction melting furnaces, tantalum/tungsten crucibles in cooling (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Cooling chain maps the same furnaces with tantalum or tungsten crucibles.
  - competing uses: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Tantalum sputter targets compete for the same refined tantalum; JX Advanced Metals and Plansee are on both.
  - the same product: Tantalum metal (superalloy grade) in aero-engines (`tantalum`) [hypothesis, research]. Superalloy-grade tantalum metal from the same processors.
- **Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid** (`ree-solvent-extraction-equipment-extractants`)
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same mixer-settler banks and extractants.
  - the same product: Rare earth extractants (P507/PC88A, D2EHPA, Cyanex 572/801, naphthenic acid) plus HCl and oxalic acid in cooling (`rare-earth-extractants-acids`) [hypothesis, research]. Same extractants plus HCl/oxalic acid input.
  - the same product: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. SX circuits and extractants for heavy REE.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, research]. Same mixer-settler banks and extractants.
  - the same makers: Hydrometallurgy and solvent-extraction plant engineering in aero-engines (`solvent-extraction-plant-engineering`) [hypothesis, research]. SX plant engineers (Metso etc.) serve hafnium/rhenium and could serve REE (hypothesis).
- **Recycled magnet swarf and end-of-life magnet oxide feed** (`magnet-swarf-and-end-of-life-recycled-feed`)
  - one is made from the other: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Recycled oxide competes with and supplements primary Dy/Tb
  - the same product: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [verified, research]. Same scrap feed: magnet swarf and end-of-life magnets
  - shared equipment: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Recycling oxide route uses the same solvent-extraction separation
  - shared equipment: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [verified, research]. USAR Wheat Ridge also produced yttrium oxide samples (Oct 2026) on the same separation circuit
- **Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input)** (`reo-metallization-furnaces`)
  - competing uses: Gadolinium, terbium, yttrium and other rare-earth oxides in optical (`heavy-rare-earth-oxides-gd-tb-y`) [hypothesis, research]. Terbium oxide is also used in optical products and competes for the same scarce Tb oxide feed.
  - shared equipment: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [hypothesis, research]. Same family of vacuum and molten-salt furnaces used for rare-earth metal making in the cooling chain.
  - the same makers: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [verified, research]. Same makers (Less Common Metals, Energy Fuels KMP, REalloys) also make NdPr metal and alloy.
  - a shared input: Tantalum metal (superalloy grade) in aero-engines (`tantalum`) [hypothesis, research]. Tantalum crucibles used in reduction and distillation compete with superalloy-grade tantalum use.
- **SmCo vacuum induction melting and alloy making** (`samarium-cobalt-alloy-melting`)
  - the same makers: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Arnold RECOMA SmCo is already listed under the cooling chain's magnet nodes (node id not verified; matched by maker name in the index file)
- **E-scrap and hard-drive shredding and pre-sorting networks** (`ewaste-hdd-shredding-presorting`)
  - the same product: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. Cooling chain already lists magnet recycled feed; data-centre fan/pump motor magnets and retired data-centre drives share the same decommissioning flow.
- **Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly)** (`magnet-identification-sorting-tech`)
  - a shared input: Magnet swarf and end-of-life magnet scrap in cooling (`magnet-swarf-recycling-feed`) [hypothesis, research]. Same scrap magnet feed that this equipment helps sort.
  - the same product: Optical sorters, magnetic separators, flotation cells in ai-chips (`sorting-and-magnetic-separators`) [hypothesis, research]. Optical sorters and magnetic separators from the same vendors (Steinert, Eriez, Sesotec, Redwave, Tomra, Metso).
- **Hydrogen decrepitation and demagnetising furnaces for scrap** (`demagnetisation-hydrogen-processing-furnaces`)
  - the same makers: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, research]. Vacuum and hydrogen furnace builders (SECO/WARWICK, ALD/AMG, Centorr, Ipsen, Nabertherm) are the same class of builder that could supply HD vessels.
- **Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK)** (`ndfeb-equipment-non-chinese-vendors`)
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Centorr Vacuum Industries (AMETEK) appears in the optical chain as a furnace builder.
  - the same makers: Vacuum chambers, electron guns and high-power supplies in aero-engines (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Same small group of vacuum furnace builders (ALD, SECO/WARWICK Retech, PVA TePla, Ipsen, Centorr) also serves jet-engine casting and melting furnaces, so magnet orders compete for their capacity.
  - competing uses: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) in aero-engines (`vim-var-furnaces-bearing`) [hypothesis, research]. Vacuum induction melting furnaces for aerospace alloys compete with magnet-line melting furnaces for the same builders.
- **Medium-frequency induction power supplies** (`mf-induction-power-supplies`)
  - the same product: High-power medium-frequency induction power supplies (IGBT/SiC inverters) in gas-turbines (`mf-induction-power-supplies`) [verified, research]. Same product (high-power medium-frequency induction supplies for vacuum induction melting) mapped in the gas-turbine chain with makers Park-Ohio, Inductotherm, TRUMPF Huettinger, Pillar, Ultraflex.
  - a shared input: Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads in gas-turbines (`resonant-capacitors-water-cooled`) [hypothesis, research]. Water-cooled resonant capacitor banks are an input to the supply.
  - a shared input: High-current IGBT and SiC MOSFET power modules (1200V and above) in gas-turbines (`sic-igbt-power-modules`) [hypothesis, research]. The IGBT / SiC modules inside the inverter are the same part as in the gas-turbine chain.
  - the same product: Medium-frequency induction power supplies in cooling (`mf-induction-power-supplies`) [hypothesis, research]. Same node name mapped in the data center cooling chain (rare-earth metal melting).
  - the same makers: Induction and resistance heating systems for billets and dies in aero-engines (`induction-heating-furnaces-forging`) [hypothesis, research]. Same induction equipment makers (Park-Ohio Ajax Tocco, inTEST Ambrell, Neturen, Inductotherm).
  - the same product: Rectifier/induction power supply expertise (shared) in aero-engines (`mf-induction-power-supplies`) [hypothesis, research]. Same product mapped in the jet engine chain (superalloy vacuum induction melting).
  - competing uses: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Same vacuum induction furnace builders (ULVAC, Consarc, ALD, SECO/WARWICK) also use induction supplies for superalloy melting.
- **Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces** (`high-purity-graphite-moly-hot-zones-magnet-furnaces`)
  - the same product: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. High-purity graphite hot zones, heaters and insulation for crystal-growth furnaces; same makers and competes for isostatic graphite.
  - the same makers: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same isostatic graphite suppliers for gas-turbine casting furnace hot zones.
  - the same product: Graphite or molybdenum hot zones and insulation in electrical-distribution (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Identical node for ceramic sintering furnaces.
  - the same product: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same product for semiconductor furnaces; semiconductor and SiC customers are larger buyers of isostatic graphite.
  - the same makers: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen) supply hot zones for CVI and DS/SX furnaces.
  - the same makers: Isothermal forging dies (TZM molybdenum and nickel alloy) in aero-engines (`isothermal-dies-tzm`) [hypothesis, research]. TZM/molybdenum makers (Plansee, Elmet) also make hot-zone moly parts.
- **Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills** (`vacuum-pumps-magnet-furnaces`)
  - the same product: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Same pump families.
  - competing uses: Dry vacuum pumps and gate valves in ai-chips (`high-vacuum-pumps-valves`) [hypothesis, research]. Semiconductor fab demand for dry pumps competes for the same makers' capacity.
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Same Roots/dry pump trains for melting furnaces; same makers.
- **Induction power supplies, PLC controls and oxygen/dew-point sensors** (`furnace-controls-power-supplies`)
  - the same makers: Induction and resistance heating systems for billets and dies in aero-engines (`induction-heating-furnaces-forging`) [hypothesis, research]. Park-Ohio (NASDAQ:PKOH, Ajax Tocco) is already in the engine under the electrical-distribution chain. The node id is a guess and was not verified against the index file.
- **Custom vacuum chamber fabrication and engineering capacity** (`magnet-line-fabrication-capacity`)
  - the same makers: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, research]. ALD Vacuum Technologies (AMG), Ipsen and Centorr also build vacuum furnaces for aerospace heat treatment and melting. Node id not checked in the index file, so I could not confirm it exists. Class: hypothesis.
- **Qualified rare-earth strip-casting furnace builders (delivery slots)** (`strip-caster-furnace-builders-capacity`)
  - the same makers: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Same vacuum melting furnace builders serve turbine blade casting.
  - the same makers: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Consarc and others build VIM furnaces for several chains.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. ULVAC is also a major semiconductor vacuum equipment maker; its engineering and plant capacity serves both.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. Consarc, ALD (AMG) and Retech (SECO/WARWICK) build vacuum induction furnaces for superalloy melting and compete for the same engineering and fabrication capacity.
- **Water-cooled copper chill wheels (precision copper alloy forgings with internal channels)** (`water-cooled-copper-chill-wheels`)
  - shared equipment: Molten-salt electrolysis furnaces and vacuum induction melting / strip-casting furnaces in cooling (`electrolysis-furnaces-metallization`) [hypothesis, research]. The cooling chain maps vacuum induction melting and strip-casting furnaces as a node. This part is a component of the same strip-casting machine.
  - a shared input: Oxygen-free copper and CuCrZr alloy plate, forgings and tube in aero-engines (`ofhc-copper-cucrzr`) [hypothesis, research]. The aero-engines chain maps oxygen-free copper and CuCrZr forgings. Chill wheels probably use a similar copper alloy, but this is unconfirmed.
  - the same makers: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces in aero-engines (`vim-var-esr-furnaces`) [hypothesis, research]. ALD Vacuum Technologies (AMG) and similar vacuum furnace builders are named as furnace makers in both chains. Whether they make the wheels themselves is not confirmed.
- **Dry, oil-sealed and Roots vacuum pump trains** (`dry-roots-vacuum-pump-trains`)
  - the same product: High-capacity vacuum pump trains in gas-turbines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Same pump trains for VIM/VAR furnaces.
  - the same product: High-capacity vacuum pump trains in electrical-distribution (`vacuum-pumping-systems-melt`) [hypothesis, research]. Same pump trains.
  - competing uses: Dry vacuum pumps and gate valves in ai-chips (`high-vacuum-pumps-valves`) [hypothesis, research]. Fab tools use the same dry pumps in far larger volume (Edwards, Ebara, ULVAC, Busch); fab demand cycle sets pump makers' capacity.
  - a shared input: Precision cast and machined pump rotors and housings in ai-chips (`vacuum-pump-castings-rotors`) [hypothesis, research]. Pump rotors and housings castings.
  - the same product: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Same high-capacity Roots and dry/oil pump trains for melting furnaces; same makers (Atlas Copco, Busch, Ebara, ULVAC).
- **Anhydrous hydrofluoric acid and fluorinating agents** (`hydrofluoric-acid-calcium-reductant`)
  - the same product: Anhydrous HF/fluorinating agents, high-purity calcium reductant and molten-salt electrolyte in cooling (`hydrofluoric-acid-calcium-reductant`) [hypothesis, same_id]. Both chains have a node with the same node id (hydrofluoric-acid-calcium-reductant).
- **Corrosion-resistant pumps and agitators** (`corrosion-resistant-pump-castings-and-rotors`)
  - the same product: Corrosion-resistant coated or Ni-alloy pump rotors and housings in aero-engines (`corrosion-resistant-pump-castings-and-rotors`) [hypothesis, same_id]. Both chains have a node with the same node id (corrosion-resistant-pump-castings-and-rotors).
- **Tungsten ore concentrate (scheelite, wolframite)** (`tungsten-concentrate-scheelite-wolframite`)
  - the same product: Tungsten ore concentrate (scheelite, wolframite) in gas-turbines (`tungsten-concentrate-scheelite-wolframite`) [hypothesis, same_id]. Both chains have a node with the same node id (tungsten-concentrate-scheelite-wolframite).
- **Hydrogen reduction furnaces for APT to W powder** (`apt-hydrogen-reduction-furnaces`)
  - the same product: Hydrogen reduction furnaces (pusher, rotary tube) for APT to W powder in gas-turbines (`apt-hydrogen-reduction-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (apt-hydrogen-reduction-furnaces).
- **APT refinery equipment (autoclaves, ion exchange, crystallizers)** (`apt-refinery-equipment`)
  - the same product: APT refinery equipment (autoclaves, ion exchange, crystallizers) in gas-turbines (`apt-refinery-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (apt-refinery-equipment).
- **Chlorine** (`chlorine-for-pcl3`)
  - the same product: Chlorine in aero-engines (`chlorine`) [hypothesis, same_name]. Both chains have a node with the same name (chlorine).
- **Hydrometallurgy and solvent-extraction plant engineering and mixer-settler fabrication** (`solvent-extraction-plant-engineering`)
  - the same product: Hydrometallurgy and solvent-extraction plant engineering in aero-engines (`solvent-extraction-plant-engineering`) [hypothesis, same_id]. Both chains have a node with the same node id (solvent-extraction-plant-engineering).
- **High-purity graphite furnace hot zones and heating elements** (`high-purity-graphite-furnace-hot-zones`)
  - the same product: Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers) in aero-engines (`high-purity-graphite-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-furnace-hot-zones).
- **Vacuum pumps and exhaust scrubbers** (`vacuum-pumps-and-exhaust-scrubbers`)
  - the same product: Vacuum pumps and halogen exhaust scrubbers in optical (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
  - the same product: Vacuum pumps and chlorosilane exhaust scrubbing in aero-engines (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
- **Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr)** (`custom-high-temp-vacuum-furnace-builders`)
  - the same product: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
  - the same product: Vacuum chambers, electron guns and high-power supplies in aero-engines (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
- **Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** (`isostatic-graphite-blocks-purification`)
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: High-purity isostatic graphite blocks (for moulds) in ai-chips (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
- **Graphite felt insulation and carbon-carbon composite baffles** (`graphite-felt-cc-composites`)
  - the same product: Graphite felt insulation and carbon-carbon composites in optical (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
- **TZM and molybdenum plate and billet** (`tzm-plate-billet`)
  - the same product: TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy) in aero-engines (`tzm-plate-billet`) [hypothesis, same_id]. Both chains have a node with the same node id (tzm-plate-billet).
- **Graphitisation furnaces and cold isostatic presses** (`graphite-graphitisation-furnaces-cip-presses`)
  - the same product: Graphitisation furnaces and cold isostatic presses in optical (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces, large cold isostatic presses and graphite machining in aero-engines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
- **Stator hairpin winding and magnet-insertion assembly machinery** (`motor-winding-machines`)
  - the same product: Stator winding and magnet-assembly machinery in ai-chips (`motor-winding-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (motor-winding-machines).
- **Electrical steel laminations for stator** (`generator-core-electrical-steel`)
  - the same product: Non-oriented electrical steel for stator cores in gas-turbines (`generator-core-electrical-steel`) [hypothesis, same_id]. Both chains have a node with the same node id (generator-core-electrical-steel).
- **Copper winding wire/bar** (`copper-bar`)
  - the same product: Copper conductor (stator bars, field winding) in gas-turbines (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
  - the same product: Copper and aluminum conductor (bar, rod, busbar stock) in electrical-distribution (`copper-bar`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-bar).
- **Winding and vacuum pressure impregnation equipment** (`coil-winding-vpd`)
  - the same product: Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit) in electrical-distribution (`coil-winding-vpd`) [hypothesis, same_id]. Both chains have a node with the same node id (coil-winding-vpd).
- **High-resolution optical/magnetic encoders and resolvers** (`precision-encoders`)
  - the same product: High-resolution optical/magnetic encoders and resolvers in ai-chips (`precision-encoders`) [hypothesis, same_id]. Both chains have a node with the same node id (precision-encoders).
- **IGBT/SiC power modules and microcontrollers for servo drives** (`power-semiconductors-drives`)
  - the same product: IGBT/SiC power modules and film capacitors for UPS in electrical-distribution (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
  - the same product: IGBT/SiC power modules and microcontrollers for servo drives in ai-chips (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
- **Electrical steel laminations for stators** (`thin-gauge-electrical-steel`)
  - the same product: Thin-gauge silicon steel / amorphous or nanocrystalline core material for high-frequency motors in cooling (`thin-gauge-electrical-steel`) [hypothesis, same_id]. Both chains have a node with the same node id (thin-gauge-electrical-steel).
- **High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors** (`mag-bearing-motors`)
  - the same product: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [hypothesis, same_id]. Both chains have a node with the same node id (mag-bearing-motors).
- **High-speed rotor balancing, automatic winding and motor test equipment** (`rotor-balancing-winding-equipment`)
  - the same product: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rotor-balancing-winding-equipment).
- **Isostatic presses and high-temperature kilns for oxide ceramics** (`isostatic-presses-kilns-ceramics`)
  - the same product: Isostatic presses and high-temperature kilns for oxide ceramics in aero-engines (`isostatic-presses-kilns-ceramics`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-presses-kilns-ceramics).
- **Fluorspar and anhydrous hydrofluoric acid** (`fluorspar-hydrofluoric-acid`)
  - the same product: Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) in ai-chips (`fluorspar-hydrofluoric-acid`) [hypothesis, same_id]. Both chains have a node with the same node id (fluorspar-hydrofluoric-acid).
- **High-current IGBT and SiC power modules** (`sic-igbt-power-modules`)
  - the same product: High-current IGBT and SiC MOSFET power modules (1200V and above) in gas-turbines (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
  - the same product: High-current IGBT and SiC MOSFET power modules in aero-engines (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
- **Water-cooled medium-frequency resonant capacitors** (`resonant-capacitors-water-cooled`)
  - the same product: Water-cooled medium-frequency resonant (tank) capacitors and busbar/coil leads in gas-turbines (`resonant-capacitors-water-cooled`) [hypothesis, same_id]. Both chains have a node with the same node id (resonant-capacitors-water-cooled).
- **High-power load test benches and cooling-water skids** (`power-supply-test-equipment`)
  - the same product: High-power load test benches and cooling-water skids for power supply production in gas-turbines (`power-supply-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (power-supply-test-equipment).
- **Clean, low-contamination kiln lining and heat-resistant alloy tubes** (`kiln-refractory-lining-high-purity`)
  - the same product: Clean, low-contamination kiln lining and heat-resistant alloy tubes in electrical-distribution (`kiln-refractory-lining-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (kiln-refractory-lining-high-purity).
- **Rotary and multi-hearth calcining kilns and controlled-atmosphere furnace builders** (`industrial-furnace-vendors`)
  - the same product: Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces in electrical-distribution (`industrial-furnace-vendors`) [hypothesis, same_id]. Both chains have a node with the same node id (industrial-furnace-vendors).
- **Molybdenum and tungsten sheet, rod and heating elements** (`molybdenum-tungsten-heating-elements`)
  - the same product: Molybdenum and tungsten heating elements, shields in gas-turbines (`molybdenum-tungsten-heating-elements`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenum-tungsten-heating-elements).
- **IGBT/SiC power modules, resonant capacitors and rectifiers** (`igbt-power-modules-inverters`)
  - the same product: Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors) in aero-engines (`igbt-power-modules-inverters`) [hypothesis, same_id]. Both chains have a node with the same node id (igbt-power-modules-inverters).
- **Vacuum, hydrogen and electron-beam furnaces** (`vacuum-hydrogen-furnaces`)
  - the same product: Vacuum, hydrogen and electron-beam furnaces in aero-engines (`vacuum-hydrogen-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-hydrogen-furnaces).
- **Ion-exchange and chromatography resins for rare earth separation** (`ion-exchange-resins`)
  - the same product: Strong-base ion-exchange resins in aero-engines (`ion-exchange-resins`) [hypothesis, same_id]. Both chains have a node with the same node id (ion-exchange-resins).
- **Premium coke and binder pitch for isostatic graphite** (`needle-coke-pitch-isographite`)
  - the same product: Premium coke and binder pitch for isostatic graphite in optical (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - the same product: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite in gas-turbines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - the same product: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
- **Molybdenite concentrate from copper-moly mines** (`molybdenite-concentrate`)
  - the same product: Molybdenite concentrate from copper-moly mines in gas-turbines (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
  - the same product: Molybdenite concentrate from copper-moly mines in aero-engines (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
- **Yellow (white) phosphorus feedstock** (`yellow-phosphorus-crude`)
  - the same product: Yellow (white) phosphorus feedstock and electric-furnace phosphorus in optical (`yellow-phosphorus-crude`) [hypothesis, same_id]. Both chains have a node with the same node id (yellow-phosphorus-crude).
- **Tantalum ore concentrate (tantalite, Ta2O5 basis)** (`tantalum-concentrate`)
  - the same product: Tantalum ore concentrate (tantalite, Ta2O5 basis) in gas-turbines (`tantalum-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (tantalum-concentrate).
- **Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction)** (`tantalum-chemical-separation`)
  - the same product: Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) in gas-turbines (`tantalum-chemical-separation`) [hypothesis, same_id]. Both chains have a node with the same node id (tantalum-chemical-separation).
- **Electron-beam and vacuum melting furnaces for refractory metals** (`electron-beam-melting-furnaces`)
  - the same product: Electron-beam and vacuum melting furnaces for refractory metals in gas-turbines (`electron-beam-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (electron-beam-melting-furnaces).
- **Solvent extraction mixer-settler banks and extractants** (`rare-earth-solvent-extraction-equipment`)
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in aero-engines (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
- **Water-cooled copper tube and coil fabrication** (`copper-tube-coils`)
  - the same product: Water-cooled copper tube and coil fabrication in aero-engines (`copper-tube-coils`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-tube-coils).
- **Precision cast pump housings and rotors** (`pump-rotor-housing-castings`)
  - the same product: Precision cast pump housings and rotors in gas-turbines (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
  - the same product: Precision cast iron housings and machined lobe rotors for Roots and screw pumps in aero-engines (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
- **Vacuum pump oils and diffusion pump fluids** (`vacuum-pump-fluids`)
  - the same product: Vacuum pump oils and diffusion pump fluids in gas-turbines (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
  - the same product: Vacuum pump oils and PFPE fluids in aero-engines (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
- **Oxygen-free copper and CuCrZr alloy plate, forgings and tube** (`ofhc-copper-cucrzr`)
  - the same product: Oxygen-free copper and CuCrZr alloy plate, forgings and tube in aero-engines (`ofhc-copper-cucrzr`) [hypothesis, same_id]. Both chains have a node with the same node id (ofhc-copper-cucrzr).
- **Electric motors and drives for dry pumps** (`pump-motors-and-drives`)
  - the same product: Electric motors and drives for dry pumps in optical (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps in cooling (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors and drives for dry pumps in ai-chips (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
- **Pump assembly and helium-leak test equipment** (`pump-and-abatement-assembly-test-equipment`)
  - the same product: Pump assembly and helium-leak test equipment in optical (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).
  - the same product: Pump assembly and helium-leak test equipment in aero-engines (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).


## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| JL Mag Rare-Earth Co., Ltd. | SZSE and HKEX:300748 / 6680 | unknown (-) | sintered-ndfeb-magnets | keep | Sintered NdFeB magnet blanks and finished parts for EV, wind, industrial, robot and consumer; largest independent magnet | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| Ningbo Yunsheng Co., Ltd. | SSE:600366 | unknown (-) | sintered-ndfeb-magnets | keep | Sintered NdFeB magnets with in-house alloy | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| Beijing Zhong Ke San Huan High-Tech Co. | SZSE:000970 | unknown (-) | sintered-ndfeb-magnets | keep | Sintered NdFeB magnets (Sanhuan), major Chinese supplier | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | sintered-ndfeb-magnets | keep | Sintered NdFeB at Independence (trial and early commercial) plus metal and alloy; GM magnetic precursor sales; 10X plant | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | sintered-ndfeb-magnets | keep | Sintered NdFeB at Stillwater, OK (first commercial sales Q3 2026); owns Less Common Metals (UK) metals and alloys | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | ndpr-metal-alloy | keep | NdPr metal and NdFeB alloy flake at Independence, Fort Worth; sells NdPr metal to GM; magnets since Dec 2025 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) | NYSE American / TSX:UUUU | unknown (-) | ndpr-metal-alloy | keep | NdPr, Dy and Tb metals and NdFeB alloy at KMP; 12 furnaces, 1 strip caster | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| USA Rare Earth, Inc. (Less Common Metals, Cheshire UK) | NASDAQ:USAR | unknown (-) | ndpr-metal-alloy | keep | Rare earth metals and cast and strip-cast alloys at LCM (about 1,500 t/yr metal per press); France plant planned | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | rare-earth-separation | keep | Separated NdPr oxide and metal at Mountain Pass, California; mixed heavy product (Sm, Eu, Gd) sold; heavy rare earth (Dy | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | rare-earth-separation | keep | Separated NdPr oxide at commercial scale, Dy and Tb oxide on-spec at pilot scale, Sm-plus concentrate; since 28 Aug 2026 | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | rare-earth-mining-concentrate | keep | Bastnasite concentrate at Mountain Pass, California; now mostly consumed in house for NdPr oxide (917 t in Q1 2026); hea | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | rare-earth-mining-concentrate | keep | Monazite sand mining/processing (Georgia, Florida, Kwale, Donald, Vara Mada, Bahia) and separation at White Mesa, up to  | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | rare-earth-mining-concentrate | keep | Monazite as co-product of titanium mineral sands, supplied to customers worldwide. | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm |
| Chemours Co | NYSE:CC | unknown (-) | rare-earth-mining-concentrate | keep | Monazite from Florida/Georgia titanium sands mining; states it is the only domestic monazite producer. | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| ULVAC, Inc. | TSE:6728 | unknown (-) | magnet-manufacturing-equipment | keep | Vacuum furnaces and vacuum sintering furnaces (magnet sintering is a known application; not confirmed by a source I read | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | magnet-recycling-alternatives | keep | Magnet recycling at Mountain Pass plus magnets at Independence (Fort Worth) from recycled feed for Apple | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| ULVAC, Inc. (ULVAC Korea) | TSE:6728 | unknown (-) | rare-earth-metal-electrolysis-furnaces | keep | Vacuum induction melting furnaces and continuous vacuum sintering furnaces; strip casters for magnet lines | https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm |
| USA Rare Earth, Inc. (Serra Verde Pela Ema mine) | Nasdaq:USAR | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep | Heavy and light MREC from ionic clay at Pela Ema, Goias; only scaled non-Asian producer of Nd, Pr, Dy and Tb per its own | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Vale Base Metals (Vale S.A.) | NYSE:VALE | unknown (-) | cobalt-for-smco | keep | Refined cobalt metal (rounds) at Port Colborne and Long Harbour, Canada | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| ULVAC, Inc. (with ULVAC Korea and ULVAC China subsidiaries) | TSE:6728 | unknown (-) | custom-furnace-builders | keep | Complete magnet lines: vacuum melting and strip-casting, hydrogen decrepitation, jet mill, vacuum sintering furnaces | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| ULVAC Inc | TSE:6728 | unknown (-) | magnet-field-presses-strip-casters | keep | Vacuum furnaces; believed to supply magnet sintering and melting furnaces (not verified for this node). | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| USA Rare Earth, Inc. | NASDAQ:USAR | unknown (-) | magnet-swarf-recycling-feed | keep | Swarf recycling at the Wheat Ridge hydromet demo plant, using swarf from its Stillwater, Oklahoma magnet plant, producin | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| ULVAC, Inc. | Tokyo:6728 | unknown (-) | magnet-furnace-makers-strip-caster | keep | Magcaster/FMI continuous vacuum melting and strip casting furnaces for NdFeB alloy, plus vacuum sintering furnaces. Buil | https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | heavy-rare-earth-separation-ex-china | keep | Commercial NdPr separation at White Mesa Mill, Utah. Dy and Tb oxide at pilot scale (about 30 kg high-purity Dy oxide).  | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| ULVAC, Inc. | TSE:6728 | unknown (-) | ndfeb-ex-china-equipment-builders | keep | Complete sintered NdFeB production lines: vacuum induction melting, strip casting, hydrogen decrepitation, jet milling,  | https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm |
| ULVAC, Inc. (rare-earth magnet vacuum melting/strip casting furnaces; ULVAC Korea, ULVAC China subsidiaries) | TSE:6728 | unknown (-) | vacuum-pumping-chambers-strip-caster | keep | Complete strip-casting/vacuum melting furnaces (vessel, pumping, wheel) plus vacuum sintering, hydrogen decrepitation an | https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm |
| ULVAC, Inc. | TSE:6728 | unknown (-) | ndfeb-equipment-non-chinese-vendors | keep | Full magnet line equipment: continuous vacuum melting furnaces, strip casting, hydrogen decrepitation, jet milling, cont | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| BorgWarner Inc. | NYSE:BWA | unknown (-) | ev-traction-motors | keep | eMotors, generators and integrated drive modules (inverter, eMotor, gear reducer) | https://www.sec.gov/Archives/edgar/data/908255/000090825526000011/bwa-20251231.htm |
| Tesla, Inc. | NASDAQ:TSLA | unknown (-) | ev-traction-motors | keep | In-house drive units at its Gigafactories (captive, not sold) | https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm |
| Lucid Group | NASDAQ:LCID | unknown (-) | ev-traction-motors | keep | In-house integrated drive units (captive) | https://www.sec.gov/Archives/edgar/data/1811210/000162828026011053/lcid-20251231.htm |
| Dauch Corp (formerly American Axle and Manufacturing) | NYSE:AXL | unknown (-) | ev-traction-motors | keep | Electric drive units and e-axles (3-in-1 for Xpeng awarded) | https://www.sec.gov/Archives/edgar/data/1062231/000106223126000020/dch-20251231.htm |
| ULVAC Inc. | TSE:6728 | unknown (-) | vacuum-pumping-systems-melt | keep | Dry, oil-sealed and cryogenic vacuum pumps, plus furnaces that use them | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Park-Ohio Holdings Corp (Ajax TOCCO Magnethermic) | NASDAQ:PKOH | unknown (-) | induction-power-supplies | keep | Induction heating and melting systems and power supplies, transformers and inverters. Ajax TOCCO is a subsidiary listed  | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| inTEST Corp (Ambrell) | NYSE American:INTT | unknown (-) | induction-power-supplies | keep | Ambrell induction heating systems and power supplies, in the Process Technologies segment. Its induction products serve  | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm |
| ULVAC Inc. | Tokyo Stock Exchange:6728 | unknown (-) | ndfeb-furnace-vacuum-pumps-copper-wheels | keep | Vacuum pumps and VIM/vacuum sintering furnaces (the furnace builder, with pumps in-house); ULVAC Korea contracted to sup | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| REalloys Inc. (PMTCM, Euclid, Ohio) | Nasdaq:ALOY | unknown (-) | reo-metallization-furnaces | keep | Rare earth metals, alloys and magnet materials at Euclid; Dy/Tb metallization is only at pilot-planning stage with SRC | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) | NASDAQ:PKOH | unknown (-) | induction-power-supplies-melt | keep | Induction heating and melting systems, power supplies, transformers, inverters. Rare-earth use not confirmed. | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Yantai Zhenghai Magnetic Material Co. | SZSE:300224 (unverified) | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB, major supplier to auto and wind | https://szse.io/releases/300224-yantai-zhenghai-magnetic-material-co-ltd/1225060092-2025-annual-audit-report |
| Chengdu Galaxy Magnets Co. | SZSE:300127 | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB and ferrite magnets | https://news.metal.com/newscontent/103696189-2025-ndfeb-market-cost-pressures-and-export-policy-shiftssmm-analysis |
| Anhui Earth-Panda Advanced Magnetic Material Co. | public | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB | https://www.skillings.net/?p=101182 |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB magnets (rare earth division), automotive and industrial, with Dy/Tb diffusion | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| TDK Corporation | TSE:6762 | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB for HDD voice coil, auto and industrial | https://rareearthexchanges.com/news/neo-performance-materials-estonia-ndfeb-magnets/ |
| Neo Performance Materials Inc. | TSX:NEO | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered NdFeB at Narva; separated oxides at Silmet | https://news.metal.com/newscontent/103541038-neo-performance-opens-europe%E2%80%99s-first-rare-earth-magnet-plant |
| Evolution Metals & Technologies Corp. (KMMI sintered, NS World bonded) | Nasdaq:EMAT | unknown (-) | sintered-ndfeb-magnets | keep_flagged | Sintered magnets from NdPr alloy (KMMI), bonded (NS World), oxides and metals (KCM) | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | ndpr-metal-alloy | keep_flagged | NdPr metal and NdFeB magnetic alloy; about 100,000 t/yr alloy capacity going to 150,000 | https://news.metal.com/en/newscontent/103867901-china-northern-rare-earth-major-product-production-hit-record-highs-net-profit-in-2025-up-12417-yoy |
| REalloys Inc. | NASDAQ:ALOY | unknown (-) | ndpr-metal-alloy | keep_flagged | Metals, alloys and magnet materials at Euclid, Ohio (PMTCM) for DLA; funds NdPr metallization units at Saskatchewan Rese | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| Other Chinese makers: Shenghe Resources, China Rare Earth Resources, Xiamen Tungsten, Ganzhou smelters, magnet makers with in-house alloy (JL Mag, Zhong Ke San Huan, Ningbo Yunsheng) | public | unknown (-) | ndpr-metal-alloy | keep_flagged | NdPr metal and alloy, much of it captive | https://news.metal.com/newscontent/103696189/2025-ndfeb-market-cost-pressures-and-export-policy-shiftssmm-analysis |
| Lynas Rare Earths | ASX:LYC | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Separated Dy oxide (first May 2025) and Tb oxide at Lynas Malaysia (Kuantan); heavy feed from Mt Weld and third-party co | https://www.miningweekly.com/article/lynas-begins-first-heavy-rare-earth-output-outside-china-2025-05-16 |
| Iluka Resources | ASX:ILU | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Eneabba rare earth refinery (Western Australia) planned to separate Dy and Tb from monazite and xenotime | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Separated rare earth oxides and metals, mostly light (Baotou); some heavy via purchases | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| China Rare Earth Resources and Technology (China Rare Earth Group) | SZSE:000831 | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Heavy rare earth separation from southern ionic clays (Jiangxi, Guangdong, Fujian) and imported Myanmar feed | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Xiamen Tungsten (Jinlong Rare Earth) | SSE:600549 | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Separated Dy/Tb and rare earth oxides, metals and alloys (my knowledge) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm |
| Shenghe Resources Holding | SSE:600392 | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Rare earth separation and trading; stakes in ex-China deposits (my knowledge) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Separated rare earth oxides including heavy at Silmet (my knowledge) | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Rare Earths Americas, Inc. | REA | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Alpha Project ionic clay deposit (Bahia): inferred 202 Mt at 1,520 ppm TREO; no production | https://www.sec.gov/Archives/edgar/data/2095743/000119312526455611/rea-20260930.htm |
| Critical Metals Corp. (Tanbreez, Greenland) | Nasdaq:CRML | unknown (-) | heavy-rare-earths-dy-tb | keep_flagged | Tanbreez heavy-rare-earth-rich concentrate (development; definitive feasibility study targeted Q4 2027) | https://www.sec.gov/Archives/edgar/data/1951089/000121390026120580/ea031222801ex99-1.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | rare-earth-separation | keep_flagged | Separated NdPr oxide (about 2,082 t in Sep-2026 quarter), Dy and Tb oxide (23 t combined Sep-2026 quarter), SEG-plus and | https://announcements.asx.com.au/asxpdf/20261029/pdf/075xzndxqk7000.pdf |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO | unknown (-) | rare-earth-separation | keep_flagged | Separated light and heavy rare earth oxides from Silmet, Sillamae; takes MREC from Energy Fuels and others | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Chinese separators (China Northern Rare Earth SSE:600111, Shenghe Resources SSE:600392, China Rare Earth Group, Xiamen Tungsten SSE:600549, Guangsheng and others) | SSE / SZSE:600111 / 600392 / 600549 | unknown (-) | rare-earth-separation | keep_flagged | Majority of world separated rare earth oxides including all large-scale Dy and Tb | https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027 |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | rare-earth-mining-concentrate | keep_flagged | Bayan Obo bastnasite/monazite concentrate (mixed light rare earth) and downstream; world's largest light rare earth mine | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | rare-earth-mining-concentrate | keep_flagged | Mount Weld (Western Australia) monazite-type high-grade concentrate; processed in Kuantan Malaysia and Kalgoorlie; first | https://news.metal.com/newscontent/104021087-lynas-reports-8-increase-in-rare-earth-production-despite-pr-nd-decline-sales-revenue-up-70-yoy |
| Iluka Resources | ASX:ILU | unknown (-) | rare-earth-mining-concentrate | keep_flagged | Monazite-bearing mineral sands concentrate stockpile feeding the Eneabba refinery. | https://www.nasdaq.com/articles/rare-earths-stocks-5-biggest-asx-companies |
| IperionX Ltd | Nasdaq / ASX:IPX | unknown (-) | rare-earth-mining-concentrate | keep_flagged | Titan project (Tennessee) heavy mineral sands with monazite by-product; main business is titanium metal, so monazite is  | https://www.sec.gov/Archives/edgar/data/1898601/000114036126041117/ef20084556_ex99-1.htm |
| Arafura Rare Earths | ASX:ARU | unknown (-) | rare-earth-mining-concentrate | keep_flagged | Nolans (NT) apatite-hosted rare earth project; FID May 2026; first production mid-2029. | https://www.kitco.com/news/off-the-wire/2026-05-21/arafura-approves-16-billion-rare-earth-project |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | smco-magnets | keep_flagged | Rare-earth magnets including SmCo as well as NdFeB (own knowledge). | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| TDK Corporation | TSE:6762 | unknown (-) | smco-magnets | keep_flagged | SmCo and NdFeB magnets (own knowledge). | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Daido Steel (Daido Electronics) | TSE:5471 | unknown (-) | smco-magnets | keep_flagged | Hot-deformed NdFeB and some SmCo (own knowledge). | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Chinese SmCo makers (Zhong Ke San Huan SZSE:000970, Ningbo Yunsheng SSE:600366, Yantai Zhenghai SZSE:300224, Chengdu Galaxy SZSE:300127, Hunan Hengchuang and others) | public | unknown (-) | smco-magnets | not_checked | Sintered SmCo magnets; China holds most of world SmCo volume (own knowledge). | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Samarium-Cobalt-Magnet-Research-41808431 |
| Hosokawa Micron Corp (Hosokawa Alpine jet mills) | TSE:6277 | unknown (-) | magnet-manufacturing-equipment | keep_flagged | Jet mills and classifiers for fine powders including magnet powder (hypothesis) | https://hosokawa-alpine.com/powder-particle-processing/industries/minerals-metals/rare-earths |
| SECO/WARWICK S.A. | Warsaw:SWG | unknown (-) | magnet-manufacturing-equipment | keep_flagged | Vacuum heat-treatment and sintering furnaces (magnet use unconfirmed) | https://www.secowarwick.com/en/?p=193583 |
| Chugai Ro Co. | TSE:1964 | unknown (-) | magnet-manufacturing-equipment | keep_flagged | Industrial and vacuum furnaces (magnet use unconfirmed) | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | magnet-recycling-alternatives | keep_flagged | Magnets (Stillwater OK), LCM metals and alloys; about 13.6% stake in Carester | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| REalloys Inc. | Nasdaq:ALOY | unknown (-) | magnet-recycling-alternatives | keep_flagged | NdPr, Dy, Tb metallization with SRC; feed may include recycled magnets | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| American Resources Corp (ReElement Technologies) | Nasdaq:AREC | unknown (-) | magnet-recycling-alternatives | keep_flagged | ReElement chromatography separating rare earths from ore, recycled magnets and black mass | https://www.sec.gov/Archives/edgar/data/1590715/000147793225008433/arec_434b3.htm |
| Daido Steel (Daido Electronics) | TSE:5471 | unknown (-) | magnet-recycling-alternatives | keep_flagged | Heavy-rare-earth-free hot-deformed NdFeB magnets for hybrid traction motors | https://www.mext.go.jp/elements-strategy/en/digest/p25 |
| In-house builders: Less Common Metals (USA Rare Earth), Korean Metals Plant (Energy Fuels), MP Materials Independence, Chinese metal makers (Baotou, Ganzhou) | public | unknown (-) | rare-earth-metal-electrolysis-furnaces | keep_flagged | Own-design electrolysis cells and metallization units; USAR says LCM operates molten-salt electrolysis cells, metallothe | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm |
| Ucore Rare Metals (RapidSX) | TSXV (also OTCQX: UURAF):UCU | unknown (-) | rare-earth-solvent-extraction-reagents | keep_flagged | RapidSX compact solvent extraction technology and machines; also building its own Louisiana separation plant | https://www.sec.gov/Archives/edgar/data/1071236/000107123626000062/rrbi2q26investorpresenta.htm |
| Neo Performance Materials | TSX:NEO | unknown (-) | rare-earth-solvent-extraction-reagents | keep_flagged | Operates SX in Estonia; to provide technical support and design input for Rainbow Rare Earths' Phalaborwa SX circuit | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Syensqo (Cyanex phosphinic and phosphonic extractants) | Euronext Brussels:SYENS | unknown (-) | rare-earth-extractants-acids | keep_flagged | Cyanex 572 and 801, and other Cyanex organophosphorus extractants used in Western rare-earth SX circuits. The ownership  | https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm |
| Chlor-alkali majors: Olin, OxyChem, Westlake, Dow (HCl and caustic) | NYSE:OLN / WLK / DOW | unknown (-) | rare-earth-extractants-acids | keep_flagged | Bulk hydrochloric acid and caustic soda. Commodity supply, not scarce. | https://www.sec.gov/Archives/edgar/data/74303/000007430324000205/exhibit992-investorprese.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Separated Dy and Tb oxide from Mt Weld concentrate at Gebeng; small volumes (8 t Dy+Tb in one quarter); heavy plant phas | https://www.miningweekly.com/article/lynas-posts-67-higher-rare-earth-oxide-output-in-q3-2026-04-21 |
| Aclara Resources Inc. | TSX:ARA | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Planned ionic clay heavy REE concentrate (Carina, Goias) and Louisiana separation (Project Dynamo); pre-production | https://www.mining.com/?p=1160517 |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Monazite (and xenotime) concentrate processed at White Mesa Mill; heavy REE oxide expansion; Donald, Vara Mada, Bahia fe | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Heavy rare earth stream (SEG+) from Mountain Pass; expects separated Tb and Dy by end 2026; US$31.6m bill-and-hold mixed | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Critical Metals Corp. (Tanbreez, Greenland) | Nasdaq:CRML | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Eudialyte-hosted REE deposit, 44.9 Mt at 0.38% TREO with about 27% heavy REO; not producing | https://www.sec.gov/Archives/edgar/data/1951089/000121390026100366/ea030552301ex99-1.htm |
| Ramaco Resources (Brook Mine, Wyoming) | Nasdaq:METC | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Prospective coal-hosted REE with monazite and xenotime (Brook Mine) | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Meteoric Resources (Caldeira, Brazil) | ASX:MEI | unknown (-) | ionic-clay-heavy-rare-earth-feed | keep_flagged | Caldeira ionic clay project, Pocos de Caldas; agreed to be acquired by Lynas (press) | https://www.miningweekly.com/article/australias-lynas-rare-earths-to-buy-meteoric-resources-for-672m-2026-10-01 |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | samarium-oxide-metal | keep_flagged | Separated rare-earth oxides including samarium oxide and rare-earth metals from Bayan Obo bastnasite/monazite; state-con | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Shenghe Resources Holding | SSE:600392 | unknown (-) | samarium-oxide-metal | keep_flagged | Rare-earth concentrates and oxides including medium/heavy; owns stakes outside China (e.g. Peak Rare Earths, Vital Metal | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | samarium-oxide-metal | keep_flagged | First commercial non-Chinese samarium oxide (March 2026) at Kuantan, Malaysia, alongside Dy and Tb. | https://www.miningweekly.com/article/lynas-expands-heavy-rare-earths-suite-with-first-samarium-production-2026-03-19 |
| USA Rare Earth (incl. Less Common Metals Ltd, UK) | Nasdaq:USAR | unknown (-) | samarium-oxide-metal | keep_flagged | Less Common Metals produces rare-earth metals and alloys including samarium metal; Sm metal feed is limited per 10-Q. | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Neo Performance Materials | TSX:NEO | unknown (-) | samarium-oxide-metal | keep_flagged | Rare-earth separation at Silmet (Estonia), metals and magnet powders; listed as known maker in engine, Sm output not ver | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Glencore | LSE:GLEN | unknown (-) | cobalt-for-smco | keep_flagged | Cobalt metal; holds DLA stockpile cobalt contract up to $900M | https://www.argusmedia.com/en/news-and-insights/latest-market-news/2903231-us-aims-to-grow-mineral-stockpile |
| CMOC Group | HKEX/SSE:3993.HK | unknown (-) | cobalt-for-smco | keep_flagged | Largest DRC cobalt miner and refiner (known to engine) | https://www.spglobal.com/energy/en/news-research/latest-news/metals/123125-congos-export-quotas-squeeze-cobalt-supply-as-indonesias-ramps-up |
| Umicore | Euronext Brussels:UMI | unknown (-) | cobalt-for-smco | keep_flagged | Cobalt refining and recycling (known to engine) |  |
| Sumitomo Metal Mining | TSE:5713 | unknown (-) | cobalt-for-smco | keep_flagged | Cobalt refining (known to engine) |  |
| Zhejiang Huayou Cobalt | SSE:603799 | unknown (-) | cobalt-for-smco | keep_flagged | Refined cobalt (known to engine) |  |
| Sherritt International | TSX:S | unknown (-) | cobalt-for-smco | keep_flagged | Refined cobalt metal in Fort Saskatchewan from Cuban mixed sulfides (hypothesis) |  |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG | unknown (-) | custom-furnace-builders | keep_flagged | Vacuum furnaces, including Retech melting systems | https://www.heattreattoday.com/?p=68831 |
| Hosokawa Micron Corp | TSE:6277 | unknown (-) | magnet-field-presses-strip-casters | keep_flagged | Jet mills and powder processing (Hosokawa Alpine in Germany); believed to supply NdFeB jet mills. | https://hosokawa-alpine.com/powder-particle-processing/industries/minerals-metals/rare-earths |
| SECO/WARWICK S.A. | WSE:SWG | unknown (-) | magnet-field-presses-strip-casters | keep_flagged | Vacuum furnaces; magnet role unverified. | https://www.secowarwick.com/en/?p=193583 |
| PVA TePla AG | XETRA:TPE | unknown (-) | magnet-field-presses-strip-casters | keep_flagged | Vacuum and high-temperature furnaces; magnet role unverified. | https://rareearthexchanges.com/?p=178593 |
| MP Materials Corp. | NYSE:MP | unknown (-) | magnet-swarf-recycling-feed | keep_flagged | Processes post-industrial and end-of-life magnet scrap into NdPr and heavy rare-earth oxide at Mountain Pass, and makes  | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm |
| Mkango Magnetic Materials (HyProMag, Maginito, Remloy) | AIM and TSX-V:MKA | unknown (-) | magnet-swarf-recycling-feed | keep_flagged | Short-loop (hydrogen) recycling of sintered magnet scrap in the UK and Germany, medium-loop NdFeB alloy powder at Bitter | https://www.sec.gov/Archives/edgar/data/1827899/000121390026116595/ea031120301ex99-1.htm |
| Ionic Rare Earths | ASX:IXR | unknown (-) | magnet-swarf-recycling-feed | keep_flagged | Magnet recycling and refining (Belfast demo). Ticker and exchange are from my knowledge, not verified | https://www.miningweekly.com/article/ionic-to-raise-8m-for-belfast-demo-and-commercial-rare-earths-recycling-2026-08-05 |
| Elmet Group Co. | US exchange (SEC filer, exchange not confirmed):ELMT | unknown (-) | refractory-metal-crucibles-cathodes | keep_flagged | Tungsten and molybdenum powder, wire, rod and components; says it is the only US-owned vertically integrated tungsten an | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Xiamen Tungsten Co. | SSE:600549 | unknown (-) | refractory-metal-crucibles-cathodes | keep_flagged | Tungsten and molybdenum powders and products; also a rare-earth maker, so it is both supplier and user. | https://www.sec.gov |
| China Tungsten and Hightech Materials / Chongyi Zhangyuan Tungsten | SZSE:002378 | unknown (-) | refractory-metal-crucibles-cathodes | keep_flagged | Tungsten products; supplier to Chinese cell users (not confirmed). | https://www.sec.gov |
| Jinduicheng Molybdenum Group | SSE:601958 | unknown (-) | refractory-metal-crucibles-cathodes | keep_flagged | Molybdenum products including metal and plate; cell-crucible supply unconfirmed. | https://www.sec.gov |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | refractory-metal-crucibles-cathodes | keep_flagged | High-purity graphite parts; candidate for anodes and linings outside China. | https://www.sec.gov |
| SECO/WARWICK S.A. (Retech division) | Warsaw Stock Exchange:SWG | unknown (-) | magnet-furnace-makers-strip-caster | keep_flagged | Vacuum furnaces; Retech has supplied strip casting equipment for rare-earth magnetic materials. | https://www.heattreattoday.com/?p=68831 |
| ICL Group | NYSE/TASE:ICL | unknown (-) | organophosphorus-extractant-precursors | keep_flagged | Phosphorus trichloride and phosphorus derivatives (market-report listing of PCl3 supplier, plants in Europe, US, China,  | https://www.marketsandmarkets.com/ResearchInsight/phosphorus-trichloride-companies.asp |
| LANXESS | XETRA:LXS | unknown (-) | organophosphorus-extractant-precursors | keep_flagged | Phosphorus chemicals including PCl3 and POCl3 (German export figures show Germany as top PCl3 and POCl3 exporter; attrib | https://www.marketsandmarkets.com/ResearchInsight/phosphorus-trichloride-companies.asp |
| Syensqo (Cyanex extractants; former Cytec/Solvay) | Euronext Brussels:SYENS | unknown (-) | organophosphorus-extractant-precursors | keep_flagged | Finished Cyanex phosphinic/phosphonic extractants (272, 572, 801); own sourcing of phosphine and precursors not verified | https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm |
| Ucore Rare Metals | TSXV:UCU | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | Its own RapidSX solvent-extraction process and the Louisiana separation plant design; also technology developer | https://www.nasdaq.com/press-release/ucore-engineering-report-drives-optimized-commercial-deployment-plan-louisiana |
| Aclara Resources | TSX:ARA | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | In-house SX flowsheet and demo plant at Virginia Tech; Project Dynamo | https://www.engineeringnews.co.za/article/aclara-expands-demo-facility-to-separate-more-types-of-rare-earths-2026-10-07 |
| Neo Performance Materials | TSX:NEO | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | Owns separation technology and runs Silmet separation plant | https://www.engineeringnews.co.za/article/aclara-expands-demo-facility-to-separate-more-types-of-rare-earths-2026-10-07 |
| Lynas Rare Earths | ASX:LYC | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | Operating know-how from Kalgoorlie and Gebeng; heavy RE separation expanding, first samarium oxide reported | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials | NYSE:MP | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | Operating separation know-how at Mountain Pass | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Solvay (Syensqo rare earth unit) | Euronext Brussels:SOLB | unknown (-) | sx-process-design-pilot-know-how | keep_flagged | La Rochelle separation plant know-how (press) | https://www.nasdaq.com/articles/why-rare-earth-processing-remains-chinas-strongest-leverage-point |
| Chinese rare-earth metal makers (for example China Northern Rare Earth, Shenghe Resources, Ganzhou and Baotou metal smelters) | public | unknown (-) | samarium-reduction-distillation | not_checked | Sm oxide and Sm metal; China is the dominant source (domain knowledge; the engine's samarium-oxide-metal node lists thes | https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm |
| Japanese niche metal makers (for example Santoku, Shin-Etsu Chemical, Daido Steel group) | public | unknown (-) | samarium-reduction-distillation | not_checked | Rare-earth metals and SmCo alloy/magnet for in-house use. Specifics unverified. | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | heavy-rare-earth-separation-ex-china | keep_flagged | Separated Dy and Tb oxide at the Malaysia plant (first output May and June 2025). Also samarium (from March 2026) and Nd | https://www.miningweekly.com/article/lynas-begins-first-heavy-rare-earth-output-outside-china-2025-05-16 |
| Neo Performance Materials (Silmet) | TSX:NEO | unknown (-) | heavy-rare-earth-separation-ex-china | not_checked | Small separation line producing separated Dy and Tb oxides from MREC, plus other light and heavy separated oxides. | https://www.mining.com/?p=1203504 |
| Solvay (La Rochelle) | Euronext Brussels:SOLB | unknown (-) | heavy-rare-earth-separation-ex-china | not_checked | Rare earth separation at La Rochelle, mainly Ce, La and light and mixed products. Heavy rare earth output not verified. | https://www.bloomberg.com/graphics/2026-us-china-heavy-rare-earth-magnets-defense/ |
| Iluka Resources | ASX:ILU | unknown (-) | heavy-rare-earth-separation-ex-china | not_checked | Eneabba refinery under construction (monazite and xenotime to separated oxides including heavy). Not yet producing. | https://www.australianmining.com.au/top-five-rare-earths-projects-to-watch-in-2026/ |
| Aclara Resources | TSX:ARA | unknown (-) | heavy-rare-earth-separation-ex-china | not_checked | Planned Louisiana heavy rare earth separation plant for ionic clay MREC. Pilot plant in Virginia. | https://www.spglobal.com/energy/en/news-research/latest-news/metals/102826-interview-aclara-bets-on-ionic-clay-feed-ai-to-accelerate-rare-earth-supply-chain |
| Ucore Rare Metals (Louisiana SMC) | TSXV:UCU | unknown (-) | heavy-rare-earth-separation-ex-china | not_checked | Planned RapidSX heavy and light rare earth separation in Louisiana. Not checked in this pass. | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Vale Base Metals (Vale S.A.) | NYSE:VALE | unknown (-) | alloy-grade-cobalt-refining | not_checked | Refined cobalt metal as cobalt rounds at Port Colborne (Ontario) and Long Harbour (Newfoundland), as nickel by-product;  | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| Sherritt International | TSX:S | unknown (-) | alloy-grade-cobalt-refining | not_checked | Refined cobalt metal (briquettes/rounds) from Moa nickel-cobalt mixed sulfides refined at Fort Saskatchewan. Not verifie | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| Umicore | Euronext Brussels:UMI | unknown (-) | alloy-grade-cobalt-refining | not_checked | Cobalt refining/specialty cobalt products (mainly battery and chemical; metal status not verified). | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| Sumitomo Metal Mining | TSE:5713 | unknown (-) | alloy-grade-cobalt-refining | not_checked | Electrolytic cobalt from nickel refining (Niihama); also 12.8% owner of Vale Base Metals. Not verified this run. | https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm |
| Glencore (Nikkelverk Norway; Kokkola Finland) | LSE:GLEN | unknown (-) | alloy-grade-cobalt-refining | not_checked | Refined cobalt metal; also main hydroxide feed to Electra through 2031. Not verified from a primary source. | https://www.engineeringnews.co.za/article/electra-battery-materials-secures-glencore-feedstock-for-new-canadian-cobalt-refinery-2026-08-21 |
| Electra Battery Materials | NASDAQ / TSX-V:ELBM | unknown (-) | alloy-grade-cobalt-refining | not_checked | Not yet producing; will make cobalt sulfate (battery grade), not alloy metal, from Q4 2027. | https://www.sec.gov/Archives/edgar/data/1907184/000117184326007252/exh_993.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | end-of-life-magnet-collection-dismantling | keep_flagged | Magnet recycling capability at Independence and planned scaled recycling at Mountain Pass for Apple (post-industrial and | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Hosokawa Micron (Hosokawa Alpine jet mills) | TSE:6277 | unknown (-) | ndfeb-equipment-chinese-builders | keep_flagged | Jet mills (Alpine) and classifiers; Hosokawa Micron has a rare-earth magnet powder application page. | https://hosokawamicron.co.jp/en/applications/1017 |
| Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) | TSE:6277 | unknown (-) | ndfeb-ex-china-equipment-builders | keep_flagged | Jet mills, classifiers and powder processing for NdFeB (Alpine). | https://hosokawa-alpine.com/powder-particle-processing/industries/minerals-metals/rare-earths |
| SECO/WARWICK S.A. (Retech division) | WSE (Warsaw):SWG | unknown (-) | ndfeb-ex-china-equipment-builders | keep_flagged | Vacuum furnaces; Retech reportedly supplies strip casting equipment for a US rare-earth magnet project. | https://www.heattreattoday.com/?p=68831 |
| PVA TePla AG | XETRA:TPE | unknown (-) | ndfeb-ex-china-equipment-builders | keep_flagged | Vacuum furnaces; magnet use not verified. | https://rareearthexchanges.com/?p=178593 |
| Atlas Copco (Edwards Vacuum, Leybold) | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown (-) | vacuum-pumping-chambers-strip-caster | keep_flagged | Dry, oil-sealed and Roots pump trains used on melting and casting furnaces | https://www.ulvac.co.jp/en/news/20260507a/ |
| Ebara Corporation | TSE:6361 | unknown (-) | vacuum-pumping-chambers-strip-caster | keep_flagged | Dry vacuum pumps (also via Osaka Vacuum) | https://www.ulvac.co.jp/en/news/20260507a/ |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG | unknown (-) | vacuum-pumping-chambers-strip-caster | keep_flagged | Vacuum induction melting furnaces (possible strip casters) | https://www.ulvac.co.jp/en/news/20260507a/ |
| USA Rare Earth, Inc. (incl. Serra Verde, Less Common Metals, Carester stake) | Nasdaq:USAR | unknown (-) | ionic-clay-heavy-rare-earth-feed | not_checked | Heavy mixed rare earth carbonate (MREC) from Serra Verde ionic clay; separate metallization via LCM (unconfirmed for Dy/ | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Hosokawa Micron Corp | TSE:6277 | unknown (-) | jet-mill-classifier-systems | not_checked | NdFeB jet mills (AFG-R fluidized-bed counter jet mill) | https://hosokawa-alpine.com/powder-particle-processing/industries/minerals-metals/rare-earths |
| PVA TePla AG | XETRA:TPE | unknown (-) | custom-furnace-builders | not_checked | Vacuum and high-temperature furnaces (general) | https://www.pvatepla.com/ |
| CoTec Holdings Corp. | TSX-V:CTH | unknown (-) | magnet-recycling-alternatives | not_checked | Equity interest in magnet recycling (HPMS) businesses, which consume scrap | https://www.sec.gov/Archives/edgar/data/1827899/000121390026116595/ea031120301ex99-1.htm |
| Ionic Rare Earths | ASX:IXR | unknown (-) | magnet-recycling-alternatives | not_checked | Recycled and refined rare earth oxides from magnet scrap (demo scale) | https://fastmarkets.com/?p=49190 |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 | unknown (-) | rare-earth-separation | not_checked | Separation and smelting of purchased Bayan Obo concentrate into oxides, metals and materials | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Iluka Resources | ASX:ILU | unknown (-) | heavy-ree-xenotime-sands-concentrate | not_checked | Mineral sands mining; stockpiled monazite/xenotime heavy mineral concentrate for a refinery under development | https://www.nasdaq.com/articles/rare-earths-stocks-5-biggest-asx-companies |
| IperionX Ltd | Nasdaq / ASX:IPX | unknown (-) | mineral-sands-titanium-zircon-mining | not_checked | Titanium metal/powder; planned heavy mineral sands by-products incl. monazite | https://www.sec.gov/Archives/edgar/data/1898601/000114036124008601/ef20021564_20fa.htm |
| USA Rare Earth (Stillwater magnet plant, Less Common Metals) | Nasdaq:USAR | unknown (-) | samarium-oxide-metal | not_checked | Rare-earth metals and alloys (LCM, uses samarium metal) and NdFeB magnets (Stillwater, ramping); no SmCo magnet producti | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Aclara Resources | TSX:ARA | unknown (-) | pilot-demo-plants-sx | keep_flagged | Own demonstration/pilot SX plant and in-house flowsheet for its Project Dynamo | https://www.engineeringnews.co.za/article/aclara-expands-demo-facility-to-separate-more-types-of-rare-earths-2026-10-07 |
| Solvay (Syensqo rare earth unit) | Euronext Brussels:SOLB | unknown (-) | rare-earth-separation | not_checked | Operating rare earth separation and refining at La Rochelle | https://www.nasdaq.com/articles/why-rare-earth-processing-remains-chinas-strongest-leverage-point |
| Ucore Rare Metals | TSXV:UCU | unknown (-) | pilot-demo-plants-sx | keep_flagged | Proprietary RapidSX technology, demonstration plant, and a planned Louisiana separation plant (not yet in production) | https://www.nasdaq.com/press-release/ucore-engineering-report-drives-optimized-commercial-deployment-plan-louisiana |
| MP Materials Corp. | NYSE:MP | unknown (-) | fluoride-salts-neodymium-fluoride | keep_flagged | Sold rare earth fluoride from stockpile (2022: $8.5M); 10-K lists rare earth fluoride within other revenue. Current prod | https://www.sec.gov/Archives/edgar/data/1801368/000180136825000009/mp-20241231.htm |
| Chinese integrated separators and metal makers (China Northern Rare Earth SSE:600111; Shenghe SSE:600392; China Rare Earth Resources SZSE:000831) | public | unknown (-) | fluoride-salts-neodymium-fluoride | not_checked | Fluoride made in-house for metal electrolysis is plausible but not confirmed by any source I read | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Technip Energies (Krebs mixer-settlers) | Euronext Paris:TE | unknown (-) | mixer-settler-fabrication | keep_flagged | Krebs mixer-settlers for solvent extraction; the vendor flysheet says they are used in SX plants globally for 40 years,  | https://www.technipenergies.com/sites/energies/files/2024-03/Krebs_Mixer_Settlers_Flysheet.pdf |
| Metso (VSF X solvent extraction plant) | Nasdaq Helsinki:METSO | unknown (-) | mixer-settler-fabrication | keep_flagged | VSF X solvent extraction plant units (mixer-settlers) for hydrometallurgy. Metso is listed as known maker in the engine; | https://www.metso.com/portfolio/vsf-x-solvent-extraction-plant/ |
| Elmet Group Co. | US (listing venue not confirmed in filing quotes):ELMT | unknown (-) | tungsten-apt-powder-rare-earth | keep_flagged | Tungsten and molybdenum powder, sintered components; currently plans 5x powder expansion. APT production only planned vi | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Xiamen Tungsten Co. | SSE:600549 | unknown (-) | tungsten-apt-powder-rare-earth | keep_flagged | APT, tungsten powder, carbide; engine record, not verified here | https://www.fastmarkets.com/insights/tungsten-2026-geopolitics-sets-global-tone |
| China Tungsten and Hightech Materials (Chongyi Zhangyuan Tungsten) | SZSE:000657 (parent) / 002378 (Zhangyuan) | unknown (-) | tungsten-apt-powder-rare-earth | keep_flagged | APT and powder; unverified | https://www.fastmarkets.com/insights/tungsten-2026-geopolitics-sets-global-tone |
| Masan High-Tech Materials (H.C. Starck Solutions) | HOSE/UPCoM Vietnam:MSR | unknown (-) | tungsten-apt-powder-rare-earth | keep_flagged | Tungsten chemicals/blue oxide, concentrate (Nui Phao); Elmet bought [withheld] for [withheld] at VND [withheld]/share, i | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| ICL Group Ltd | NYSE and TASE:ICL | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Industrial Products segment uses elemental phosphorus to produce phosphorus compounds (mainly flame retardants). Own PCl | https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm |
| Hubei Xingfa Chemicals Group | SSE:600141 | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Integrated mine to yellow phosphorus, phosphorus chemicals, glyphosate; believed to make PCl3/POCl3 (not confirmed by a  | https://www.chinabaogao.com/market/202607/805338.html |
| Yunnan Yuntianhua Co | SSE:600096 | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Phosphate chemicals and yellow phosphorus (believed; unconfirmed); named as beneficiary in a research report. | https://www.chinabaogao.com/market/202607/805338.html |
| Sichuan Chuanheng Phosphorus Chemical (Chuanheng Co) | SZSE:002895 | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Phosphate chemicals; yellow phosphorus unconfirmed | https://www.chinabaogao.com/market/202607/805338.html |
| Zhejiang Xin'an Chemical Industrial Group | SSE:600596 | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Described as a PCl3 and POCl3 producer in a market-report search result; ticker is from my knowledge (hypothesis). | https://www.marketsandmarkets.com/ResearchInsight/phosphorus-trichloride-companies.asp |
| LANXESS | XETRA:LXS | unknown (-) | yellow-phosphorus-chlorides | keep_flagged | Previously listed by the map as a PCl3/POCl3 maker (Germany); not confirmed in this pass. | https://www.marketsandmarkets.com/ResearchInsight/phosphorus-trichloride-companies.asp |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | pilot-demo-plants-sx | keep_flagged | Pilot-scale Tb and Dy oxide and Gd oxide runs at its White Mesa Mill, alongside commercial-scale NdPr | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | pilot-demo-plants-sx | keep_flagged | Hydrometallurgical demonstration facility with multi-stage SX in Wheat Ridge, Colorado; Oklahoma pilot plant expected | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Rare Element Resources Ltd | OTC:REEMF | unknown (-) | pilot-demo-plants-sx | keep_flagged | DoE-consortium Demonstration Plant for Bear Lodge ore (Wyoming); operating status in 2026 not confirmed | https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm |
| Neo Performance Materials Inc. | TSX:NEO | unknown (-) | pilot-demo-plants-sx | keep_flagged | New SX line at Silmet, Estonia producing Tb and Dy oxides (commercial plant, not a pilot; listed for context) | https://www.miningweekly.com/article/neo-successfully-produces-first-heavy-rare-earths-in-estonia-2026-04-10 |
| Rainbow Rare Earths Ltd | LSE (AIM):RBW | unknown (-) | pilot-demo-plants-sx | keep_flagged | Phalaborwa pilot plant, South Africa (final phase launched Jan 2026); SX testwork off-site | https://www.miningweekly.com/article/rainbow-rare-earths-launches-final-phase-pilot-plant-at-phalaborwa-2026-01-13 |
| ULVAC, Inc. | TSE:6728 | unknown (-) | rare-earth-metal-vacuum-reduction-furnaces | keep_flagged | Vacuum induction melting, strip-casting and continuous vacuum sintering furnaces for rare earth metal and magnet product | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| SECO/WARWICK S.A. (incl. Retech Systems) | Warsaw Stock Exchange:SWG | unknown (2026-11-07) | rare-earth-metal-vacuum-reduction-furnaces | keep_flagged | Vacuum furnaces and Retech melting/casting systems; rare-earth Sm distillation furnace unconfirmed. | https://quartr.com/events/seco-warwick-sa-swg-q3-2026_FViRJwfl |
| Syensqo (Cyanex extractants, ex Cytec/Solvay) | Euronext Brussels:SYENS | unknown (-) | ree-solvent-extraction-equipment-extractants | keep_flagged | Cyanex phosphinic/phosphonic extractants (272, 572, 801) used in REE and cobalt SX. Not confirmed as a current product l | https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm |
| Iron Mountain Inc (Asset Lifecycle Management) | NYSE:IRM | unknown (-) | ewaste-hdd-shredding-presorting | not_checked | ITAD / data destruction and recycling of IT assets; magnet recovery not confirmed. | https://www.sec.gov/Archives/edgar/data/1020569/000102056926000013/irm-20251231.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | eol-motor-wind-ev-takeback | keep_flagged | Magnet recycling capability at Mountain Pass, planned scaled line for post-industrial and end-of-life magnets (Apple dea | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm |
| Mkango Resources Ltd (HyProMag) | AIM/TSXV (hypothesis):MKA | unknown (-) | eol-motor-wind-ev-takeback | keep_flagged | Hydrogen-based recycling of end-of-life and scrap magnets via HyProMag UK (Tyseley), HyProMag GmbH (Pforzheim) and HyPro | https://www.accessnewswire.com/newsroom/en/metals-and-mining/hypromag-usa-to-establish-early-magnet-finishing-capability-as-part-of-phased-tex-1196596 |
| American Resources Corp (ReElement Technologies) | Nasdaq:AREC | unknown (-) | eol-motor-wind-ev-takeback | keep_flagged | Rare-earth refining that includes recycled feed; end-of-life collection not confirmed. | https://www.sec.gov/Archives/edgar/data/1590715/000147793226007323/arec_10ka.htm |
| SECO/WARWICK S.A. | WSE:SWG | unknown (-) | ndfeb-equipment-non-chinese-vendors | keep_flagged | Vacuum furnaces; reported strip-casting system for rare earth magnets in the US (not confirmed by a primary document) | https://quartr.com/events/seco-warwick-sa-swg-investor-presentation_FViRvhGB |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Isostatic graphite and machined graphite parts, including furnace parts and heaters (confirmed for graphite generally; m | https://www2.jpx.co.jp/disc/53100/140120260807514273.pdf |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Isostatic graphite and fine carbon parts for furnaces (from engine map; not confirmed for magnet hot zones). | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| SGL Carbon SE | XETRA:SGL | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Isostatic graphite, graphite felt and C/C composites for furnaces. | https://www.sglcarbon.com/en/newsroom/news/press-report/expected-lower-sales-but-ebitda-margin-improved-forecast-confirmed/ |
| Mersen S.A. (includes Calcarb felt) | Euronext Paris:MRN | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Graphite furnace parts and Calcarb insulation (from engine map; unconfirmed). | https://www.sglcarbon.com/company/investor-relations/Hauptversammlung/SGL_Carbon_Annual_Report_2025_EN_s.pdf |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | POCO fine-grain graphite and machined parts. | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-12312025xex211.htm |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Isotropic graphite (engine map; unconfirmed). | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Fangda Carbon New Material Co. | SSE:600516 | unknown (-) | high-purity-graphite-moly-hot-zones-magnet-furnaces | keep_flagged | Isostatic graphite (engine map; unconfirmed for furnace parts). | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| ULVAC, Inc. | TSE:6728 | unknown (-) | strip-caster-furnace-builders-capacity | keep_flagged | Magcaster/FMI vacuum melting and strip-casting furnaces for rare-earth magnet alloy, plus continuous sintering and other | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120828/ea031249601ex99-1.htm |
| SECO/WARWICK S.A. (Retech unit) | Warsaw (WSE):SWG | unknown (-) | strip-caster-furnace-builders-capacity | keep_flagged | Vacuum furnaces; a strip casting system for rare-earth magnets in the US is named as a major contract in an investor pre | https://quartr.com/events/seco-warwick-sa-swg-investor-presentation_FViRvhGB |
| Magna International (Magna Powertrain eDrive) | NYSE/TSX:MGA | unknown (-) | ev-traction-motors | keep_flagged | E-drive systems and e-motors (could not read the quote; SEC search hit on 'e-motor' in the 40-F exhibit) | https://www.sec.gov/Archives/edgar/data/749098/000119312526128771/d20215dex9911.pdf |
| Allient Inc. | NASDAQ:ALNT | unknown (-) | ev-traction-motors | keep_flagged | Permanent-magnet motors for vehicle, industrial, medical and A&D markets; traction-class volume not confirmed | https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm |
| Sona BLW Precision Forgings (Sona Comstar) | NSE:SONACOMS | unknown (-) | ev-traction-motors | keep_flagged | Traction motors and motor controllers for electric two-, three-wheelers and light commercial vehicles, using light rare  | https://www.autocarpro.in/news/sona-comstar-pivots-deeper-into-evs-with-%e2%82%b9237-billion-orderbook-132338 |
| BYD Company (FinDreams Powertrain) | SZSE/HKEX:002594 / 1211 | unknown (-) | ev-traction-motors | keep_flagged | Largest China drive-motor maker, 25.6% of China passenger installs in 2025 (captive) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Shenzhen Inovance Technology (Inovance Automotive) | SZSE:300124 | unknown (-) | ev-traction-motors | keep_flagged | Independent EV drive motors and controllers, about 7-8% of China installs in 2026 periods | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Nidec Corporation | TSE:6594 | unknown (-) | ev-traction-motors | keep_flagged | E-Axle traction motor and inverter units (Trac-Motor) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Hyundai Mobis | KRX:012330 | unknown (-) | ev-traction-motors | keep_flagged | Drive motors and integrated e-axle for Hyundai/Kia (E-GMP) | https://www.sec.gov/Archives/edgar/data/1062231/000106223126000020/dch-20251231.htm |
| Hyundai Wia | KRX:011210 | unknown (-) | ev-traction-motors | keep_flagged | Traction motors and e-axle (from knowledge) | https://www.sec.gov/Archives/edgar/data/1062231/000106223126000020/dch-20251231.htm |
| Aisin Corporation | TSE:7259 | unknown (-) | ev-traction-motors | keep_flagged | Electric drive units and hybrid motors (from knowledge) | https://www.sec.gov/Archives/edgar/data/715153/000119312525142316/d877523d20f.htm |
| Denso Corporation | TSE:6902 | unknown (-) | ev-traction-motors | keep_flagged | Hybrid and EV motors, inverters (from knowledge) | https://www.sec.gov/Archives/edgar/data/715153/000119312525142316/d877523d20f.htm |
| Schaeffler AG (incl. Vitesco) | XETRA:SHA | unknown (-) | ev-traction-motors | keep_flagged | E-axles and e-motors (from knowledge) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Valeo SE | Euronext Paris:FR | unknown (-) | ev-traction-motors | keep_flagged | Electric motors and e-powertrain (from knowledge) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Jing-Jin Electric Technologies | SSE STAR:688280 | unknown (-) | ev-traction-motors | keep_flagged | EV drive motors and controllers (from knowledge, listing unconfirmed) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Zhongshan Broad-Ocean Motor | SZSE:002249 | unknown (-) | ev-traction-motors | keep_flagged | EV drive motors (from knowledge, unconfirmed) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Meidensha Corporation | TSE:6508 | unknown (-) | ev-traction-motors | keep_flagged | EV motors and dynamometers (from knowledge, unconfirmed) | https://autonews.gasgoo.com/articles/market-industry/2057335012096139265 |
| Goldwind (Xinjiang Goldwind Science & Technology) | SZSE / HKEX:002202 / HKEX:2208 | unknown (-) | wind-turbine-generators | keep_flagged | Direct-drive PM turbines with in-house PMSG generators (company known as the direct-drive leader) | https://finance.eastmoney.com/a/202602133650612823.html |
| Mingyang Smart Energy | SSE:601615 | unknown (-) | wind-turbine-generators | keep_flagged | Medium-speed PM turbines, offshore semi-direct-drive generators (in-house) | https://finance.eastmoney.com/a/202602133650612823.html |
| Windey Energy (Zhejiang Windey / Yunda) | SZSE:300772 | unknown (-) | wind-turbine-generators | keep_flagged | PM wind turbines incl. in-house generators (hypothesis); known maker of PM semi-direct-drive | https://finance.ifeng.com/c/8rRchNsuDI4 |
| Sany Renewable Energy | SSE STAR:688349 | unknown (-) | wind-turbine-generators | keep_flagged | Wind turbines; generator in-house vs bought unconfirmed | https://finance.ifeng.com/c/8rRchNsuDI4 |
| Shanghai Electric Wind Power (Dianqi Fengdian) | SSE STAR:688660 | unknown (-) | wind-turbine-generators | keep_flagged | Turbines; Siemens-licensed history, PM generators unconfirmed | https://stock.10jqka.com.cn/20260311/c675225187.shtml |
| Vestas Wind Systems | Nasdaq Copenhagen:VWS | unknown (-) | wind-turbine-generators | keep_flagged | Medium-speed turbines (offshore V236 uses PM generator, from knowledge); generator production in-house/at suppliers unco | https://www.rttnews.com/3712919/vestas-wind-systems-q3-profit-rises-orders-down-narrows-fy26-outlook.aspx |
| GE Vernova (wind segment) | NYSE:GEV | unknown (-) | wind-turbine-generators | not_checked | Onshore (geared) and offshore Haliade-X (direct-drive PM) turbines; sec filing states wind segment includes onshore and  | https://www.sec.gov/Archives/edgar/data/1996810/000199681025000011/gev-20241231.htm |
| Dongfang Electric / Harbin Electric / XEMC | 600875 / HKEX:1072 / HKEX:1133 | unknown (-) | wind-turbine-generators | not_checked | Chinese state-linked turbine and generator makers; PM wind generators unverified in this pass | https://www.sec.gov/Archives/edgar/data/1978867/000197886726000077/a6-kxcadelerxtakesdeliveryo.htm |
| Yaskawa Electric | TSE:6506 | unknown (-) | industrial-servo-robot-motors | not_checked | AC servo motors (Sigma series), robot motors | https://www.sec.gov/ |
| Fanuc | TSE:6954 | unknown (-) | industrial-servo-robot-motors | not_checked | Servo motors (alpha/beta i series) for CNC and robots | https://www.sec.gov/ |
| Nidec Corporation | TSE:6594 | unknown (-) | industrial-servo-robot-motors | not_checked | Servo/robot motors among broad motor lines | https://www.sec.gov/ |
| Regal Rexnord (Kollmorgen and Altra brands) | NYSE:RRX | unknown (-) | industrial-servo-robot-motors | not_checked | Servo and frameless torque motors (Kollmorgen) plus industrial motors; key magnet-dependent products | https://www.sec.gov/ |
| Allient Inc | Nasdaq:ALNT | unknown (-) | industrial-servo-robot-motors | not_checked | Brushless servo, frameless and precision motors and drives (Allied Motion heritage); revenue share of servo/motors not e | https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm |
| Harmonic Drive Systems | TSE:6324 | unknown (-) | industrial-servo-robot-motors | keep_flagged | Strain-wave reducers and integrated actuators (motor + reducer + encoder) for robots; not a bare servo motor maker. Incl | https://finimize.com/content/harmonic-drives-latest-earnings-offer-justification-to-the-faithful |
| Mitsubishi Electric | TSE:6503 | unknown (-) | industrial-servo-robot-motors | not_checked | MELSERVO AC servo motors | https://www.sec.gov/ |
| Panasonic Holdings (Industry/Motor) | TSE:6752 | unknown (-) | industrial-servo-robot-motors | keep_flagged | MINAS servo motors | https://www.sec.gov/ |
| Sanyo Denki | TSE:6516 | unknown (-) | industrial-servo-robot-motors | keep_flagged | SANMOTION servo motors | https://www.sec.gov/ |
| Omron (servo motors) | TSE:6645 | unknown (-) | industrial-servo-robot-motors | keep_flagged | Servo motors and drives (OEM-sourced in part) | https://www.sec.gov/ |
| MinebeaMitsumi | TSE:6479 | unknown (-) | industrial-servo-robot-motors | not_checked | Precision and actuator motors | https://www.sec.gov/ |
| Shenzhen Inovance Technology | SZSE:300124 | unknown (-) | industrial-servo-robot-motors | keep_flagged | Servo motors and drives, largest Chinese servo supplier | https://www.sec.gov/ |
| Estun Automation | SZSE:002747 | unknown (-) | industrial-servo-robot-motors | not_checked | Servo motors, drives and industrial robots | https://www.sec.gov/ |
| Shenzhen Leadshine Technology | SZSE:002979 | unknown (-) | industrial-servo-robot-motors | keep_flagged | Stepper and servo motors and drives | https://www.sec.gov/ |
| Hiwin Technologies | TWSE:2049 | unknown (-) | industrial-servo-robot-motors | not_checked | Servo and linear/torque motors, linear guides | https://www.sec.gov/ |
| Delta Electronics | TWSE:2308 | unknown (-) | industrial-servo-robot-motors | not_checked | ASDA servo motors and drives | https://www.sec.gov/ |
| Siemens, Bosch Rexroth, Rockwell, Schneider, ABB, Parker Hannifin, Moog | public | unknown (-) | industrial-servo-robot-motors | not_checked | Servo motors in premium or niche ranges (Parker NYSE:PH and Moog NYSE:MOG.A are in the engine; others not checked) | https://www.sec.gov/ |
| Moog Inc. | NYSE:MOG-A / MOG-B | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace and defense actuators, servo-controls and motion systems (missile and flight-control actuation); product line  | https://www.sec.gov/Archives/edgar/data/67887/000162828026075202/mog-20261003.htm |
| Allient Inc (formerly Allied Motion) | Nasdaq:ALNT | unknown (-) | defense-aerospace-actuators | not_checked | Brushless, torque and frameless motors and motion systems incl. aerospace and defense; buys rare earth magnets | https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm |
| Curtiss-Wright Corp | NYSE:CW | unknown (-) | defense-aerospace-actuators | not_checked | Actuation products (aerospace and defense, ground defense), motors and controls | https://www.sec.gov/Archives/edgar/data/26324/000162828026070951/cw-20260930.htm |
| Woodward, Inc. | NYSE/Nasdaq:WWD | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace actuation and fuel and engine controls incl. THSA (trimmable horizontal stabilizer actuator, acquired from Saf | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| Parker-Hannifin Corp | NYSE:PH | unknown (-) | defense-aerospace-actuators | not_checked | Electromechanical actuators, hydraulic actuators and valves, electric power (Aerospace Systems) | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| TransDigm Group | NYSE:TDG | unknown (-) | defense-aerospace-actuators | not_checked | Mechanical/electromechanical actuators and controls; specialised AC/DC motors and generators | https://www.sec.gov/Archives/edgar/data/1260221/000126022126000077/tdg-20260930.htm |
| Eaton Corp plc | NYSE:ETN | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace electromechanical actuators, flap and slat systems, nose wheel steering | https://www.sec.gov/Archives/edgar/data/1551182/000155118226000040/etn-20260930.htm |
| Regal Rexnord Corp (Kollmorgen frameless and servo motors) | NYSE:RRX | unknown (-) | defense-aerospace-actuators | not_checked | Servo motors and motion products; filing says its products contain rare earth magnets. Defense and gimbal use (Kollmorge | https://www.sec.gov/Archives/edgar/data/82811/ |
| Astronics Corp | Nasdaq:ATRO | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace power, lighting and electronics; matched on 'actuators' in SEC search, but I could not confirm it makes actuat | https://www.sec.gov/Archives/edgar/data/8063/000162828026073081/atro-20261003.htm |
| Ducommun Inc | NYSE:DCO | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace and defense structures and electronics; not confirmed as a motor or actuator maker | https://www.sec.gov/Archives/edgar/data/30305/000162828026070487/dco-20261003.htm |
| Nabtesco Corp | TSE:6268 | unknown (-) | defense-aerospace-actuators | keep_flagged | Aircraft flight-control actuators (Aerospace and Defense within TRS segment); from my knowledge, only the backlog is in  | https://quartr.com/events/nabtesco-corporation-6268-q3-2026_F9b29nF2 |
| Minebea Mitsumi Inc | TSE:6479 | unknown (-) | defense-aerospace-actuators | keep_flagged | Precision motors and aircraft bearings; defense actuator output not confirmed | https://www.minebeamitsumi.com/english/corp/investors/disclosure/financial/p2026/summary04/ |
| Honeywell, RTX (Collins), Safran | NASDAQ/NYSE/Euronext Paris:HON / RTX / SAF | unknown (-) | defense-aerospace-actuators | not_checked | Aerospace actuators, motors and guidance systems (map record names them); large caps, one line, not verified this pass | https://github.com/ |
| Nidec Corporation | TSE:6594 | unknown (-) | hdd-motors | keep_flagged | Spindle motors for hard disk drives (historically dominant world supplier; current share not confirmed) | https://www.sec.gov/Archives/edgar/data/1137789/000113778925000157/stx-20250627.htm |
| TDK Corporation | TSE:6762 | unknown (-) | hdd-motors | keep_flagged | Sintered NdFeB magnets (historically HDD VCM magnets); HDD supply today unconfirmed | https://www.globalsources.com/knowledge/alternatives-sought-as-china-doubles-down-on-ndfeb/ |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | hdd-motors | keep_flagged | Sintered NdFeB magnets (map lists it; HDD supply unconfirmed) | internal:map-record |
| Ningbo Yunsheng | SSE:600366 | unknown (-) | hdd-motors | keep_flagged | Sintered NdFeB magnets, a large Chinese producer; HDD voice-coil business unconfirmed | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm |
| Carrier, Johnson Controls, Daikin, Mitsubishi Heavy, Hitachi, Hanbell Precise Machinery (TWSE:8478), Magnetic Valley Technology (SSE STAR:688448), Delta Electronics (TWSE:2308), Nidec (TSE:6594), Sanyo Denki (TSE:6516), Regal Rexnord (NYSE:RRX), Franklin Electric (NASDAQ:FELE), Xylem (NYSE:XYL), SKF | public | unknown (-) | datacenter-cooling-motors-fans | not_checked | Listed candidates in chillers, magnetic-bearing compressors/motors, EC fans, or pump motors, as named in the engine's co | https://www.sec.gov/Archives/edgar/data/82811/000008281126000238/rbc-20260930.htm |
| Neo Performance Materials (Magnequench) | TSX:NEO | unknown (-) | bonded-hot-deformed-ndfeb | keep_flagged | Melt-spun NdFeB powder (MQP) and bonded magnets; the largest powder source. Confirmed only by the Q3 2026 news snippet ( | https://investornews.com/member_news/neo-performance-materials-reports-third-quarter-2026-results/ |
| Daido Steel / Daido Electronics | TSE:5471 | unknown (-) | bonded-hot-deformed-ndfeb | keep_flagged | Hot-deformed NdFeB magnets (with Honda) and bonded magnets. Not confirmed this pass; taken from the map record. | internal:map-record |
| Evolution Metals & Technologies Corp. (Korean operating companies) | Nasdaq:EMAT | unknown (-) | bonded-hot-deformed-ndfeb | keep_flagged | Bonded NdFeB magnets (since 2007) and sintered magnets (since 2025) in Pohang, Korea; alloy and powder at Gunsan | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120828/ea031249601ex99-1.htm |
| JL Mag Rare-Earth Co., Ltd. | SZSE / HKEX:300748 / 6680 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Sintered NdFeB magnets finished in-house, including grain-boundary diffusion, coating and machining; described by third  | https://news.metal.com/newscontent/103884658-JL-MAG-Rare-Earth-Q1-2026-Revenue-Up-161-YoY-Net-Profit-Surges-201-Cash-Flow-Doubles |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Sintered NdFeB magnets with GBD, finished in-house (per map record). Large cap. | internal:map-record |
| TDK Corporation | TSE:6762 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Sintered NdFeB magnets finished in-house (map record). Large cap. | internal:map-record |
| Ningbo Yunsheng Co. | SSE:600366 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Sintered NdFeB and SmCo magnets, finished in-house (map record and engine known list). | internal:known.txt |
| Beijing Zhong Ke San Huan High-Tech | SZSE:000970 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Sintered NdFeB and SmCo magnets finished in-house. | internal:known.txt |
| Chengdu Galaxy Magnets | SZSE:300127 | unknown (-) | magnet-finishing-coating-machining | keep_flagged | SmCo and NdFeB magnets, in-house finishing presumed. | internal:known.txt |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | magnet-finishing-coating-machining | keep_flagged | Finishing line at Stillwater OK (per map record); GBD still in development, so GBD is not confirmed as producing. | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | heavy-ree-feedstock-ionic-clay-monazite | keep_flagged | Separated light REE oxides (NdPr) from monazite at White Mesa today; consumes monazite feed. Its own heavy-feed projects | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials | NYSE:MP | unknown (-) | heavy-ree-feedstock-ionic-clay-monazite | keep_flagged | Mixed heavy rare earth product (Sm, Eu, Gd and others) as a by-product stream from Mountain Pass bastnasite; $31.6M sale | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | heavy-ree-feedstock-ionic-clay-monazite | keep_flagged | Mt Weld monazite-type concentrate feeding its own Malaysian separation, including heavy rare earths. Per the chain map,  | https://github.com/ |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | rare-earth-radioactive-residue-management | keep_flagged | Licensed White Mesa Mill, Utah: processes monazite for REE and uranium, and accepts alternate feed and byproduct disposa | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | rare-earth-radioactive-residue-management | keep_flagged | Operates separation at Gebeng, Malaysia, which processes monazite-type feed and must hold Malaysian radioactive residue  | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Energy Fuels Inc. | NYSE American / TSX:UUUU | unknown (-) | thorium-uranium-licensing | keep_flagged | Holds the Utah radioactive materials licence at White Mesa Mill and processes monazite-derived REE feed, including thori | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | thorium-uranium-licensing | keep_flagged | Co-produces and supplies monazite concentrate from titanium mineral sands mining; says it removes uranium and thorium be | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm |
| Lynas Rare Earths | ASX:LYC | unknown (-) | thorium-uranium-licensing | keep_flagged | Understood to hold the Malaysian licence for cracking and leaching of thorium-bearing concentrate at its Kuantan/LAMP pl | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Iluka Resources | ASX:ILU | unknown (-) | thorium-uranium-licensing | keep_flagged | Monazite-bearing mineral-sands stockpile and the Eneabba refinery project (under construction, not producing). Could not | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Kenmare Resources plc | LSE / Euronext Dublin:KMR | unknown (-) | thorium-uranium-licensing | keep_flagged | Mineral sands miner with monazite in its streams, from engine records. Could not confirm thorium licensing or a monazite | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Elmet Group Co. (Elmet Technologies) | US exchange (listing venue not confirmed in the filing text I read):ELMT | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Molybdenum and tungsten components (including TZM, HCT and lanthanated molybdenum), with its filing naming heat treatmen | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Toyo Tanso Co., Ltd. | Tokyo Stock Exchange:5310 | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Isostatic graphite and graphite furnace parts (heaters, insulation) per the engine's aero-engine chain record; magnet-fu | engine:aero-engines/high-purity-graphite-hot-zones |
| Tokai Carbon Co., Ltd. | Tokyo Stock Exchange:5301 | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Isostatic graphite and fine carbon products; hot-zone parts per engine records, unverified for magnet furnaces. | engine:aero-engines/high-purity-graphite-hot-zones |
| SGL Carbon SE | XETRA:SGL | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Graphite and carbon-fibre felt furnace insulation and graphite parts; unverified for magnet furnaces. | engine:aero-engines/high-purity-graphite-hot-zones |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Graphite parts and rigid/soft graphite felt insulation (Calcarb); unverified for magnet furnaces. | engine:gas-turbines/mersen-calcarb |
| Ibiden Co., Ltd. | Tokyo Stock Exchange:4062 | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Isostatic graphite (engine record); magnet use not verified. | engine:aero-engines/graphite-hot-zones-cvi |
| ULVAC, Inc. | Tokyo Stock Exchange:6728 | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Vacuum sintering furnaces and vacuum pumps, per the data-center-cooling chain's magnet-furnaces node; hot-zone supply in | engine:cooling/magnet-furnaces-strip-caster |
| AMG Critical Materials (ALD Vacuum Technologies) | Euronext Amsterdam:AMG | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Vacuum furnaces (ALD); hot-zone content unverified. | engine:cooling/magnet-furnaces-strip-caster |
| SECO/WARWICK S.A. (Retech) | Warsaw Stock Exchange:SWG | unknown (-) | vacuum-furnace-hot-zones | keep_flagged | Vacuum furnaces; hot-zone content unverified. | engine:cooling/magnet-furnaces-strip-caster |
| Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) | TSE:6277 | unknown (-) | jet-mill-classifier-systems | keep_flagged | Alpine-brand jet mills and classifiers (e.g. fluidized-bed opposed jet mills); the Alpine AFG fluidized-bed jet mill was | https://www.sec.gov/Archives/edgar/data/1966983/000119312525002534/d909276dex961.htm |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | vim-crucibles-refractories-input | keep_flagged | Advanced ceramic and carbon crucibles including VIM-grade; rare-earth magnet use unconfirmed | https://www.sec.gov/ |
| Vesuvius plc | LSE:VSVS | unknown (-) | vim-crucibles-refractories-input | keep_flagged | Refractory and crucible products for foundry and steel; rare-earth melting use unconfirmed | https://www.sec.gov/ |
| Krosaki Harima Corp. | TSE:5352 | unknown (-) | vim-crucibles-refractories-input | keep_flagged | Refractories; fine-ceramic crucibles unconfirmed | https://www.sec.gov/ |
| Nippon Crucible Co. | TSE:5355 | unknown (-) | vim-crucibles-refractories-input | keep_flagged | Graphite and ceramic crucibles; rare-earth use unconfirmed | https://www.sec.gov/ |
| Park-Ohio Holdings (Ajax TOCCO Magnethermic, Ajax Tocco de Mexico) | Nasdaq:PKOH | unknown (-) | dc-rectifiers-furnace-power | keep_flagged | Induction heating and melting systems with their power supplies (Ajax TOCCO Magnethermic), mainly forging and melting, n | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| Fuji Electric | TSE:6504 | unknown (-) | dc-rectifiers-furnace-power | keep_flagged | Industrial rectifiers and power electronics (hypothesis; electrolysis rectifier use not confirmed). | none |
| Daihen Corp | TSE:6622 | unknown (-) | dc-rectifiers-furnace-power | keep_flagged | Power supplies and high-frequency power sources (hypothesis for furnace use). | none |
| Neturen Co., Ltd. | TSE:5976 | unknown (-) | dc-rectifiers-furnace-power | keep_flagged | Induction heating equipment and power supplies (hypothesis; unconfirmed for rare-earth melting). | none |
| Metso (Outotec) | Nasdaq Helsinki:METSO | unknown (-) | calcination-kilns-oxalate-precip | keep_flagged | Rotary kilns, thermal processing and Larox filter presses for mineral and chemical plants; not confirmed for rare-earth  | https://www.sec.gov/Archives/edgar/data/1001838/000110465726000053/scco-20251231x10k.htm |
| FLSmidth | Nasdaq Copenhagen:FLS | unknown (-) | calcination-kilns-oxalate-precip | keep_flagged | Kilns, calciners and filtration equipment for minerals; rare-earth use unconfirmed | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm |
| Andritz | Vienna:ANDR | unknown (-) | calcination-kilns-oxalate-precip | keep_flagged | Filter presses, centrifuges and thermal processing equipment; rare-earth use unconfirmed | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm |
| Alfa Laval | Nasdaq Stockholm:ALFA | unknown (-) | calcination-kilns-oxalate-precip | keep_flagged | Industrial decanter centrifuges for solid-liquid separation; rare-earth use unconfirmed | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm |
| Metso Corporation (Metso Outotec) | Nasdaq Helsinki:METSO | unknown (-) | sx-mixer-settler-equipment | keep_flagged | Hydrometallurgy and SX plant engineering and equipment (Outotec heritage). Rare-earth mixer-settler supply specifically  | https://www.sec.gov/Archives/edgar/data/1670061/000149315226011503/ex99-1.htm |
| Metso Corporation (Metso Outotec) | Nasdaq Helsinki:METSO | unknown (-) | mining-hydrometallurgy-equipment-clay | keep_flagged | Crushers, grinding mills, thickeners, filters, hydrometallurgy and precipitation plants. Metso:Outotec is named for proc | https://www.sec.gov/Archives/edgar/data/1468642/000117184326002147/exh_964.htm |
| FLSmidth & Co | Nasdaq Copenhagen:FLS | unknown (-) | mining-hydrometallurgy-equipment-clay | keep_flagged | Thickeners, filters, grinding and processing plant (hypothesis, from my knowledge). No filing quote opened. | https://www.sec.gov/Archives/edgar/data/1001838/000110465926021492/scco-20251231x10k.htm |
| AMG Critical Materials (ALD Vacuum Technologies) | Euronext Amsterdam:AMG | unknown (-) | vacuum-distillation-furnaces | keep_flagged | Vacuum induction and melting furnaces (ALD); not confirmed to supply Sm distillation furnaces. | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| SECO/WARWICK (incl. Retech) | Warsaw Stock Exchange:SWG | unknown (-) | vacuum-induction-melting-furnaces | keep_flagged | Vacuum furnaces and Retech melting systems. Magnet-alloy VIM supply is not confirmed. No backlog figure was found in thi | internal:known.txt |
| ULVAC, Inc. (and ULVAC Korea) | Tokyo Stock Exchange:6728 | unknown (-) | vacuum-induction-melting-furnaces | keep_flagged | Complete vacuum furnace lines for magnet making. ULVAC Korea has supplied equipment to Evolution Metals. SmCo VIM specif | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | furnace-hot-zones-graphite-moly | keep_flagged | Isostatic graphite blocks and machined graphite parts including furnace heaters and insulation (hypothesis from knowledg | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Mersen SA | Euronext Paris:MRN | unknown (-) | furnace-hot-zones-graphite-moly | keep_flagged | Graphite parts and graphite felt insulation for furnaces (hypothesis; its Entegris competitor mention is for other graph | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| SGL Carbon SE | XETRA:SGL | unknown (-) | furnace-hot-zones-graphite-moly | keep_flagged | Isostatic and extruded graphite and furnace graphite parts (hypothesis). | https://www.sec.gov/Archives/edgar/data/1315257/000095017024052678/kop-20240331.htm |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | furnace-hot-zones-graphite-moly | keep_flagged | Isostatic graphite and graphite products (hypothesis); furnace hot-zone supply not confirmed. | https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | furnace-hot-zones-graphite-moly | keep_flagged | POCO premium graphite for EDM electrodes, glass forming and aerospace/optical uses; hot-zone supply for magnet furnaces  | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Atlas Copco AB (Edwards Vacuum, Leybold) | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Dry and oil-sealed rough pumps, turbomolecular and other high-vacuum pumps, Roots boosters; Edwards and Leybold brands | https://www.sec.gov/Archives/edgar/data/933974/000162828026075072/azta-20260930.htm |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) | NYSE:IR | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Vacuum pumps (liquid ring, claw, screw, turbo, rotary vane) for industrial use | https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm |
| Agilent Technologies (Varian vacuum) | NYSE:A | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Diffusion, turbomolecular and ion getter high-vacuum pumps, plus rotary vane and dry scroll primary pumps | https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm |
| Ebara Corporation (incl. Osaka Vacuum) | TSE:6361 | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Dry vacuum pumps (semiconductor-focused), turbomolecular pumps via Osaka Vacuum | https://www.ebara.com/en/ |
| Shimadzu Corporation | TSE:7701 | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Turbomolecular pumps | https://www.shimadzu.com/ |
| Neturen Co., Ltd. | Tokyo Stock Exchange:5976 | unknown (-) | induction-power-supplies | keep_flagged | Induction heating equipment, Japan. It is in the engine's list, but I could not confirm that it makes magnet-melting pow | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Electrotherm (India) Ltd | NSE:ELECTHERM | unknown (-) | induction-power-supplies | keep_flagged | Induction furnaces for foundries and steel in India, my knowledge. It is not confirmed as a maker for rare-earth melting | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Atlas Copco (Edwards Vacuum, Leybold) | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown (-) | ndfeb-furnace-vacuum-pumps-copper-wheels | keep_flagged | Dry and Roots vacuum pumps (Edwards, Leybold) used on furnaces | https://www.sec.gov/Archives/edgar/data/933974/000162828026075072/azta-20260930.htm |
| Ingersoll Rand Inc. | NYSE:IR | unknown (-) | ndfeb-furnace-vacuum-pumps-copper-wheels | keep_flagged | Vacuum pumps and compressors (Gardner Denver and Nash lines), general industrial; use in rare-earth furnaces not confirm | https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | ndfeb-furnace-vacuum-pumps-copper-wheels | keep_flagged | Induction heating and melting equipment and power supplies (Ajax Tocco, Ajax Magnethermic) | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Ebara Corporation | Tokyo Stock Exchange:6361 | unknown (-) | ndfeb-furnace-vacuum-pumps-copper-wheels | keep_flagged | Dry vacuum pumps (mainly semiconductor) | https://www.ebara.com/en/ |
| MP Materials Corp. | NYSE:MP | unknown (-) | recycling-hydromet-reagents-equipment | keep_flagged | Operates primary rare-earth separation at Mountain Pass; states its operations incorporate magnet recycling capabilities | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Ionic Rare Earths | ASX:IXR | unknown (-) | recycling-hydromet-reagents-equipment | keep_flagged | Magnet recycling (Belfast, via Ionic Technologies); output and status not verified in this pass. | https://www.sec.gov/Archives/edgar/data/1472326/000119312526119937/gro-20251231.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Isostatic fine-grain graphite blocks and machined parts (largest Japanese isostatic maker by common industry account) | https://www.toyotanso.com |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Isostatic and fine-grain graphite (plus electrodes, carbon black) | https://www.tokai-carbon.com |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Fine-grain isostatic graphite (a minor business within a larger electronics/ceramics group) | https://www.ibiden.com |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Isostatic and extruded graphite grades and machined graphite | https://www.mersen.com |
| SGL Carbon SE | XETRA:SGL | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Isostatic and extruded specialty graphite | https://www.sglcarbon.com |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | POCO fine-grain graphite, aimed at semiconductor and EDM | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Fangda Carbon New Material Co., Ltd. | SSE:600516 | unknown (-) | isostatic-graphite-anodes-cell-lining | keep_flagged | Graphite electrodes and isostatic/specialty graphite; most likely local supplier type for Chinese rare-earth cells | engine known.txt |
| Elmet Group Co. | US (SEC filer; exchange not confirmed):ELMT | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | Molybdenum powder products and precision components in its CMC division (stated as manufacturer in 10-Q). Whether it red | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Centerra Gold Inc. (Langeloth Metallurgical Facility, Molybdenum Business Unit) | TSX/NYSE (per its 40-F, exchange not independently checked):CGAU | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | Molybdenum oxide, pure molybdenum trioxide powder, ferromolybdenum and rhenium at Langeloth, PA. This is oxide only, not | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| Jinduicheng Molybdenum Group | SSE:601958 | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | China's large primary moly producer (mine, oxide, powder); on the map as a known maker. Not confirmed from a source in t | engine map |
| Molymet (Molibdenos y Metales) | Santiago:MOLYMET | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | World's largest independent moly roaster (technical oxide, ammonium molybdate); from knowledge, not confirmed this pass. | engine known list |
| CMOC Group | HKEX/SSE:3993.HK / 603993.SS | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | Molybdenum oxide from its mining operations; unconfirmed this pass. | engine known list |
| Freeport-McMoRan | NYSE:FCX | unknown (-) | molybdenum-oxide-powder-rare-earth | keep_flagged | By-product molybdenum concentrate and oxide from copper mines (large cap; oxide, not powder). Reported as molybdenum min | https://www.sec.gov/Archives/edgar/data/831259/000083125926000051/fcx-20260930.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | high-purity-graphite-furnace-hot-zones-magnet | keep_flagged | Isostatic graphite and machined graphite furnace parts (heaters, crucibles) - not confirmed for rare-earth magnet furnac | engine known.txt |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | high-purity-graphite-furnace-hot-zones-magnet | keep_flagged | Fine-grain graphite for industrial furnaces/semiconductor; not confirmed for magnet furnaces | engine known.txt |
| SGL Carbon SE | XETRA:SGL | unknown (-) | high-purity-graphite-furnace-hot-zones-magnet | keep_flagged | Isostatic graphite and carbon-carbon furnace parts; not confirmed for magnets | engine known.txt |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | high-purity-graphite-furnace-hot-zones-magnet | keep_flagged | Graphite furnace hot zones and felt (Calcarb); not confirmed for magnets | engine known.txt |
| Syensqo (Cyanex extractants, ex-Cytec/Solvay) | Euronext Brussels:SYENS | unknown (-) | phosphine-alkylation-intermediates | keep_flagged | Cyanex phosphinic-acid extractants, which requires phosphine/olefin intermediates. Whether it makes the intermediate in- | https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm |
| Ningxia Orient Tantalum Industry | SZSE:000962 | unknown (-) | tantalum | keep_flagged | Tantalum and niobium products including sheet. Not confirmed from a primary source here. | https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | magnet-swarf-and-end-of-life-recycled-feed | keep_flagged | Dy oxide and NdPr oxide from recycled magnet swarf at Wheat Ridge, Colorado; samples only so far (July 2026), plus yttri | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| MP Materials Corp. | NYSE:MP | unknown (-) | magnet-swarf-and-end-of-life-recycled-feed | keep_flagged | Says its operations incorporate magnet recycling capabilities; scaled recycling line at Mountain Pass is planned (Apple  | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) | NYSE American / TSX:UUUU | unknown (-) | reo-metallization-furnaces | not_checked | NdPr, Dy and Tb metals and NdFeB alloy at the Korean Metals Plant | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Chinese metal smelters (China Northern Rare Earth SSE:600111, Shenghe SSE:600392, Xiamen Tungsten SSE:600549, China Rare Earth Resources SZSE:000831, Ganzhou and Baotou smelters) | public | unknown (-) | reo-metallization-furnaces | keep_flagged | Dy/Tb metals and alloys; not verified from a primary source in this pass | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Beijing Zhong Ke San Huan High-Tech | SZSE:000970 | unknown (-) | samarium-cobalt-alloy-melting | keep_flagged | Sintered NdFeB and SmCo magnets; likely in-house alloy (hypothesis; not confirmed this pass). | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Ningbo Yunsheng | SSE:600366 | unknown (-) | samarium-cobalt-alloy-melting | keep_flagged | Magnets including SmCo; alloy melting unconfirmed. | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Yantai Zhenghai Magnetic Material | SZSE:300224 | unknown (-) | samarium-cobalt-alloy-melting | keep_flagged | Magnets including SmCo; unconfirmed. | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Chengdu Galaxy Magnets | SZSE:300127 | unknown (-) | samarium-cobalt-alloy-melting | keep_flagged | Magnets incl. SmCo (map record); unconfirmed. | https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm |
| Metso (Metso Outotec) | Helsinki:METSO | unknown (-) | cobalt-solvent-extraction-electrowinning-equipment | keep_flagged | Designed and manufactures the solvent extraction plant for Electra's cobalt refinery (contract awarded Oct 2021). | https://www.sec.gov/Archives/edgar/data/1907184/000117184325002468/elbm20241231_20f.htm |
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | mf-induction-power-supplies | keep_flagged | Induction heating and melting systems, power supplies, transformers and inverters (Ajax Tocco Magnethermic, Engineered P | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| inTEST Corporation (Ambrell precision induction heating) | NYSE American:INTT | unknown (-) | mf-induction-power-supplies | keep_flagged | Ambrell EKOHEAT and EASYHEAT induction heating systems (solid-state power supplies, typically lower power than caster me | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm |
| Neturen Co., Ltd. | Tokyo:5976 | unknown (-) | mf-induction-power-supplies | keep_flagged | Induction heating equipment (Japanese induction specialist); supply for rare-earth casters not confirmed. | https://www.sec.gov/ |
| ULVAC Inc | TSE:6728 | unknown (-) | vacuum-pumps-magnet-furnaces | keep_flagged | Dry and oil-sealed vacuum pumps and vacuum furnaces; named on the map as maker | https://www.sec.gov/ |
| Atlas Copco AB (Edwards Vacuum, Leybold) | Nasdaq Stockholm:ATCO-A | unknown (-) | vacuum-pumps-magnet-furnaces | keep_flagged | Dry and oil-sealed vacuum pumps, Roots blowers, diffusion pumps | https://www.sec.gov/ |
| inTEST Corp (Ambrell induction heating division) | NYSE American:INTT | unknown (-) | furnace-controls-power-supplies | keep_flagged | Ambrell EKOHEAT and EASYHEAT precision induction heating systems, which include the power supplies. Their application is | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) | NASDAQ:PKOH | unknown (-) | furnace-controls-power-supplies | keep_flagged | Induction heating and melting equipment and power supplies (Ajax Tocco, Ajax Magnethermic). Supply to magnet-making line | https://www.sec.gov/Archives/edgar/data/76282/000007628226000035/pkoh-20260930.htm |
| Neturen Co., Ltd. | TSE:5976 | unknown (-) | furnace-controls-power-supplies | keep_flagged | Induction heating equipment and power supplies (from my knowledge, not verified in this pass) | https://www.sec.gov/ |
| ULVAC, Inc. | TSE:6728 | unknown (-) | magnet-line-fabrication-capacity | keep_flagged | Vacuum furnaces and full magnet lines (melting, strip casting, hydrogen decrepitation, jet milling, sintering), per the  | internal: map record |
| SECO/WARWICK S.A. (incl. Retech) | WSE (Warsaw):SWG | unknown (-) | magnet-line-fabrication-capacity | keep_flagged | Vacuum melting and strip-casting furnaces (Retech) and vacuum heat-treatment and sintering furnaces. | internal: map record |
| PVA TePla AG | XETRA:TPE | unknown (-) | magnet-line-fabrication-capacity | keep_flagged | Industrial vacuum furnaces, plus crystal growing and plasma systems. Magnet use unconfirmed. | internal: map record |
| ULVAC Inc | TSE:6728 | unknown (-) | water-cooled-copper-chill-wheels | keep_flagged | Builds vacuum furnaces and strip casters. Whether it makes its own chill wheels is NOT confirmed. | internal:rare-earth-magnets.json vacuum-pumping-chambers-strip-caster |
| Atlas Copco AB (Edwards Vacuum, Leybold) | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown (-) | dry-roots-vacuum-pump-trains | keep_flagged | Dry, oil-sealed and Roots vacuum pumps (Edwards, Leybold brands) | https://www.sec.gov/Archives/edgar/data/933974/000162828026075072/azta-20260930.htm |
| Ebara Corporation | TSE:6361 | unknown (-) | dry-roots-vacuum-pump-trains | keep_flagged | Dry vacuum pumps (semiconductor), Roots-type; magnet-furnace use not confirmed | https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm |
| ULVAC Inc | TSE:6728 | unknown (-) | dry-roots-vacuum-pump-trains | keep_flagged | Dry, oil rotary and Roots pumps; also builds vacuum furnaces for magnets | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) | NYSE:IR | unknown (-) | dry-roots-vacuum-pump-trains | keep_flagged | Vacuum pumps and compressors for industrial uses (rotary vane, liquid ring, claw, Roots-type blowers); magnet-furnace se | https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm |
| inTEST Corp (Ambrell) | NYSE American:INTT | unknown (-) | induction-power-supplies-melt | keep_flagged | Precision induction heating systems (EKOHEAT, EASYHEAT); small-scale, wafer-sector focus. Not confirmed for rare-earth m | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm |

## Makers by node

### L1 Data center cooling motors: magnetic-bearing chillers, pumps and fans (`datacenter-cooling-motors-fans`)

- Content per parent: Unknown; hypothesis that a large chiller uses tens of kg of NdFeB.
- Constraint: Competes with EV and wind for the same high-grade magnets as AI data center builds scale.
- Substitution: Induction motors with conventional bearings (less efficient, more maintenance).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danfoss Turbocor (Danfoss A/S) |  | private | unknown | not_checked |  |  |
| ebm-papst; Ziehl-Abegg; Greenheck; Rosenberg; Grundfos; Wilo |  | private | unknown | not_checked |  |  |
| Carrier, Johnson Controls, Daikin, Mitsubishi Heavy, Hitachi, Hanbell Precise Machinery (TWSE:8478), Magnetic Valley Technology (SSE STAR:688448), Delta Electronics (TWSE:2308), Nidec (TSE:6594), Sanyo Denki (TSE:6516), Regal Rexnord (NYSE:RRX), Franklin Electric (NASDAQ:FELE), Xylem (NYSE:XYL), SKF |  | public | unknown | not_checked |  |  |
| Garrett Motion Inc. |  | Nasdaq:GTX | unknown | drop | Entrant; revenue today is turbochargers, so cooling motors are immaterial to rev |  |
| Trane Technologies plc (Trane, Thermo King) |  | NYSE:TT | unknown | drop |  | order backlog customers 2026-10-29 |
| Modine Manufacturing Co (Airedale by Modine) |  | NYSE:MOD | unknown | drop | Chiller builder, motor/magnet content bought in |  |
| Tecogen Inc. |  | OTC:TGEN | unknown | drop |  | marketing and sales partnership (data center chillers) Vertiv Holdings 2025-02-28 |

### L1 Defense and aerospace motors, actuators and guidance systems (`defense-aerospace-actuators`)

- Content per parent: From grams (fin actuators) to hundreds of kg of magnets in large naval motors (hypothesis).
- Constraint: Procurement rules are moving to ban Chinese-origin magnets: USA Rare Earth's 10-Q says restrictions are 'expected to prohibit the Department of War from procuring samarium-cobalt and NdFeB permanent magnets mined, refined, separated, melted, or produced in China or other covered countries'. Samarium is on China's April 2025 licence list.
- Substitution: Limited. Alnico or ferrite for non-critical uses; otherwise SmCo or NdFeB are required.
- Qualified makers: Unknown; at least 5 confirmed listed makers in SEC filings (Moog, Curtiss-Wright, Woodward, Parker, TransDigm, Eaton, Allient).
- Concentration: Not quantified. Actuator and motor supply is spread across a handful of diversified controls groups; magnet input is concentrated (Arnold, VAC, EEC outside China).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Moog Inc. |  | NYSE:MOG-A / MOG-B | unknown | not_checked | large mid-cap aerospace controls leader |  |
| Allient Inc (formerly Allied Motion) |  | Nasdaq:ALNT | unknown | not_checked | small-cap specialist motor maker (best watch-list candidate: small, magnet-depen |  |
| Curtiss-Wright Corp |  | NYSE:CW | unknown | not_checked | mid/large-cap defense systems |  |
| Woodward, Inc. |  | NYSE/Nasdaq:WWD | unknown | not_checked | mid-cap aerospace controls |  |
| Parker-Hannifin Corp |  | NYSE:PH | unknown | not_checked | large cap |  |
| TransDigm Group |  | NYSE:TDG | unknown | not_checked | large cap; one line |  |
| Eaton Corp plc |  | NYSE:ETN | unknown | not_checked | large cap; one line |  |
| Regal Rexnord Corp (Kollmorgen frameless and servo motors) |  | NYSE:RRX | unknown | not_checked | large/mid cap; defense share of revenue small |  |
| Astronics Corp |  | Nasdaq:ATRO | unknown | not_checked | small/mid cap; maker status NOT confirmed (included for its backlog only) |  |
| Ducommun Inc |  | NYSE:DCO | unknown | not_checked | small-cap; maker status NOT confirmed |  |
| Servotronics Inc |  | SVT | unknown | not_checked | micro-cap; status unknown |  |
| Nabtesco Corp | Japan | TSE:6268 | unknown | keep_flagged | mid/large-cap Japan |  |
| Minebea Mitsumi Inc | Japan | TSE:6479 | unknown | keep_flagged | large Japan component maker; not primarily a defense actuator maker |  |
| Honeywell, RTX (Collins), Safran |  | NASDAQ/NYSE/Euronext Paris:HON / RTX / SAF | unknown | not_checked | large cap |  |
| Electron Energy Corporation |  | private | unknown | not_checked | magnet supplier, listed as child not maker |  |

### L1 EV and hybrid traction motors (permanent-magnet synchronous) (`ev-traction-motors`)

- Content per parent: Roughly 1 to 3 kg of sintered NdFeB per vehicle, with dysprosium or terbium added or diffused in for heat resistance (hypothesis: industry rule of thumb, not sourced here).
- Constraint: The motor needs high-coercivity (heat-resistant) magnets, which need Dy or Tb; those are the scarcest rare earths and nearly all separated in China. Microchip's 10-K says export controls 'led certain automotive manufacturers to temporarily suspend operations'.
- Substitution: Induction or wound-rotor motors (no magnets, lower efficiency or more copper), ferrite-magnet motors, reduced-Dy magnets, iron nitride (Niron, 2027 plan). Each costs efficiency, size or range.
- Qualified makers: Unknown
- Concentration: Not quantified globally. In China, FinDreams (BYD) alone was 25.6% of 2025 passenger installs (web snippet), automaker in-house motors are most of the top ranks, and independent public suppliers such as Inovance hold single digits.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| BorgWarner Inc. |  | NYSE:BWA | unknown | keep | Tier-1 supplier |  |
| Tesla, Inc. |  | NASDAQ:TSLA | unknown | keep |  |  |
| Lucid Group |  | NASDAQ:LCID | unknown | keep |  |  |
| Dauch Corp (formerly American Axle and Manufacturing) |  | NYSE:AXL | unknown | keep |  |  |
| Magna International (Magna Powertrain eDrive) |  | NYSE/TSX:MGA | unknown | keep_flagged |  |  |
| Allient Inc. |  | NASDAQ:ALNT | unknown | keep_flagged |  |  |
| Sona BLW Precision Forgings (Sona Comstar) |  | NSE:SONACOMS | unknown | keep_flagged |  | order book / contract EV OEMs (two-wheeler programmes, unnamed) 2026-09 Rs 1,250 crore traction motor contract; Rs 380 crore motor controller order (Oct 2026 re |
| BYD Company (FinDreams Powertrain) |  | SZSE/HKEX:002594 / 1211 | unknown | keep_flagged |  |  |
| Shenzhen Inovance Technology (Inovance Automotive) |  | SZSE:300124 | unknown | keep_flagged |  |  |
| Nidec Corporation |  | TSE:6594 | unknown | keep_flagged |  |  |
| Hyundai Mobis |  | KRX:012330 | unknown | keep_flagged |  |  |
| Hyundai Wia |  | KRX:011210 | unknown | keep_flagged |  |  |
| Aisin Corporation |  | TSE:7259 | unknown | keep_flagged |  |  |
| Denso Corporation |  | TSE:6902 | unknown | keep_flagged |  |  |
| Schaeffler AG (incl. Vitesco) |  | XETRA:SHA | unknown | keep_flagged |  |  |
| Valeo SE |  | Euronext Paris:FR | unknown | keep_flagged |  |  |
| Jing-Jin Electric Technologies |  | SSE STAR:688280 | unknown | keep_flagged |  |  |
| Zhongshan Broad-Ocean Motor |  | SZSE:002249 | unknown | keep_flagged |  |  |
| Meidensha Corporation |  | TSE:6508 | unknown | keep_flagged |  |  |
| Robert Bosch GmbH; ZF Friedrichshafen |  | private | unknown | not_checked |  |  |
| Garrett Motion Inc. |  | NASDAQ:GTX | unknown | drop |  |  |
| Nexteer Automotive |  | HKEX:1316 | unknown | drop |  |  |

### L1 Hard-disk drive voice-coil and spindle motors (`hdd-motors`)

- Content per parent: Roughly 10 to 20 g of NdFeB per drive (hypothesis, from general knowledge).
- Constraint: Tiny per unit but very high volume; drive makers depend on a few Japanese and Chinese magnet suppliers and on thin-coated, tight-tolerance parts.
- Substitution: SSD flash replaces some HDDs but costs more per terabyte for bulk storage.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nidec Corporation | Japan | TSE:6594 | unknown | keep_flagged |  |  |
| Proterial, Ltd. (ex-Hitachi Metals) | Japan | private | unknown | not_checked |  |  |
| TDK Corporation | Japan | TSE:6762 | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Ningbo Yunsheng | China | SSE:600366 | unknown | keep_flagged |  |  |

### L1 Industrial servo, robot and humanoid actuator motors (`industrial-servo-robot-motors`)

- Content per parent: Grams to a few kg of NdFeB per motor; an industry estimate puts a humanoid at about 3.6 kg (calculated from 3,200 t / 890,000 robots, hypothesis).
- Constraint: Needs high-grade magnets with precise tolerances; maker base (Japan, China) is concentrated. Regal Rexnord says 'Many of the products we produce contain key materials such as ... rare earth magnets' and that China placed export controls on certain magnets.
- Substitution: Ferrite or induction motors for low-end drives; no good substitute for compact high-torque joints.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yaskawa Electric |  | TSE:6506 | unknown | not_checked |  |  |
| Fanuc |  | TSE:6954 | unknown | not_checked |  |  |
| Nidec Corporation |  | TSE:6594 | unknown | not_checked |  |  |
| Regal Rexnord (Kollmorgen and Altra brands) |  | NYSE:RRX | unknown | not_checked |  |  |
| Allient Inc |  | Nasdaq:ALNT | unknown | not_checked |  | backlog customer order book 2026-09-30 $351.5M backlog, +52% vs $231.0M comparative; bookings YTD $577.4M, +42% |
| Harmonic Drive Systems |  | TSE:6324 | unknown | keep_flagged |  | backlog order book 2026-06-30 about JPY 29.46B, +45.6% (secondary source, conflicting) |
| Mitsubishi Electric |  | TSE:6503 | unknown | not_checked |  |  |
| Panasonic Holdings (Industry/Motor) |  | TSE:6752 | unknown | keep_flagged |  |  |
| Sanyo Denki |  | TSE:6516 | unknown | keep_flagged |  |  |
| Omron (servo motors) |  | TSE:6645 | unknown | keep_flagged |  |  |
| MinebeaMitsumi |  | TSE:6479 | unknown | not_checked |  |  |
| Shenzhen Inovance Technology |  | SZSE:300124 | unknown | keep_flagged |  |  |
| Estun Automation |  | SZSE:002747 | unknown | not_checked |  |  |
| Shenzhen Leadshine Technology |  | SZSE:002979 | unknown | keep_flagged |  |  |
| Hiwin Technologies |  | TWSE:2049 | unknown | not_checked |  |  |
| Delta Electronics |  | TWSE:2308 | unknown | not_checked |  |  |
| Siemens, Bosch Rexroth, Rockwell, Schneider, ABB, Parker Hannifin, Moog |  | public | unknown | not_checked |  |  |
| Unitree, UBTech (HK:9880), Tesla Optimus |  | unknown | unknown | not_checked |  |  |

### L1 Direct-drive and medium-speed wind turbine generators (`wind-turbine-generators`)

- Content per parent: Roughly several hundred kg of NdFeB per MW for direct-drive designs, less for medium-speed (hypothesis, general industry estimate, not sourced here).
- Constraint: Large magnet blocks need steady supply of NdPr and Dy; offshore projects commit magnets years ahead. Europe is projected to produce about half of global magnet scrap from wind by 2030 (IEA via snippet), which makes it a future recycling feedstock.
- Substitution: Geared turbines with induction or doubly-fed generators use almost no rare earths; superconducting generators are still developmental.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Goldwind (Xinjiang Goldwind Science & Technology) | China | SZSE / HKEX:002202 / HKEX:2208 | unknown | keep_flagged |  |  |
| Mingyang Smart Energy | China | SSE:601615 | unknown | keep_flagged |  |  |
| Windey Energy (Zhejiang Windey / Yunda) | China | SZSE:300772 | unknown | keep_flagged |  |  |
| Sany Renewable Energy | China | SSE STAR:688349 | unknown | keep_flagged |  |  |
| Shanghai Electric Wind Power (Dianqi Fengdian) | China | SSE STAR:688660 | unknown | keep_flagged |  |  |
| Siemens Gamesa Renewable Energy | Spain/Germany/Denmark | subsidiary | unknown | keep_flagged |  |  |
| Vestas Wind Systems | Denmark | Nasdaq Copenhagen:VWS | unknown | keep_flagged |  |  |
| GE Vernova (wind segment) | US | NYSE:GEV | unknown | not_checked |  |  |
| Envision Energy |  | private | unknown | not_checked |  |  |
| Dongfang Electric / Harbin Electric / XEMC |  | 600875 / HKEX:1072 / HKEX:1133 | unknown | not_checked |  |  |
| Nordex | Germany | XETRA:NDX1 | unknown | drop |  |  |

### L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets (`bonded-hot-deformed-ndfeb`)

- Content per parent: Small motors, sensors and spindle motors; exact grams unknown.
- Constraint: The key feedstock is melt-spun NdFeB powder with a tight patent and maker base (Neo Performance's Magnequench in Asia; Daido/Honda for hot-deformed).
- Substitution: Ferrite bonded magnets; sintered NdFeB where space allows.
- Concentration: Powder supply concentrated in Neo (Magnequench) and Daido; fuller picture unconfirmed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Neo Performance Materials (Magnequench) |  | TSX:NEO | unknown | keep_flagged |  |  |
| Daido Steel / Daido Electronics |  | TSE:5471 | unknown | keep_flagged |  |  |
| Evolution Metals & Technologies Corp. (Korean operating companies) |  | Nasdaq:EMAT | unknown | keep_flagged |  |  |
| Arnold Magnetic Technologies |  | subsidiary | unknown | keep |  |  |
| Aichi Steel, Minebea Mitsumi, Chinese bonded makers (for example Zhong Ke San Huan, Ningbo Yunsheng) |  | unknown | unknown | not_checked |  |  |

### L2 Magnet machining, coating, grain-boundary diffusion and magnetising (`magnet-finishing-coating-machining`)

- Content per parent: Not applicable (process step).
- Constraint: USAR has installed its first finishing line at Stillwater and expects a second by end of 2026; diffusion know-how is mainly Japanese (Shin-Etsu, TDK, Proterial) and Chinese.
- Substitution: None; magnets without coating corrode.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JL Mag Rare-Earth Co., Ltd. | China | SZSE / HKEX:300748 / 6680 | unknown | keep_flagged | integrated, finishing in-house |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| TDK Corporation | Japan | TSE:6762 | unknown | keep_flagged |  |  |
| Proterial (ex-Hitachi Metals) | Japan | private | unknown | not_checked |  |  |
| Ningbo Yunsheng Co. | China | SSE:600366 | unknown | keep_flagged |  |  |
| Beijing Zhong Ke San Huan High-Tech | China | SZSE:000970 | unknown | keep_flagged |  |  |
| Chengdu Galaxy Magnets | China | SZSE:300127 | unknown | keep_flagged |  |  |
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | keep_flagged |  |  |
| Arnold Magnetic Technologies (Compass Diversified) | US | subsidiary | unknown | keep_flagged |  |  |
| MP Materials | US | NYSE:MP | unknown | drop |  |  |

### L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors (`sintered-ndfeb-magnets`)

- Content per parent: About 1 to 3 kg per EV, hundreds of kg per MW in direct-drive wind, 10 to 20 g per HDD (hypotheses). Magnet is about 30% rare earths by weight (general knowledge).
- Constraint: China makes the large majority of the world's sintered NdFeB (about 250 kt demand in 2024, snippet). Outside China, only small plants exist: MP Independence (began Dec 2025), USA Rare Earth Stillwater (600 t/y nameplate, first sales Sept 2026), Neo Narva (2,000 t/y, Sept 2026), VAC/eVAC, Japanese makers. Ramp-up risk is high: USAR says its Stillwater plant has 'limited operating history'. China's licences cover magnets themselves.
- Substitution: Hot-deformed or bonded NdFeB (weaker), SmCo (costlier, heat-resistant), ferrite (much weaker, cheap), iron nitride (Niron, planned 2027). Reduced-Dy designs via grain-boundary diffusion.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JL Mag Rare-Earth Co., Ltd. | China | SZSE and HKEX:300748 / 6680 | unknown | keep | Largest listed independent Chinese magnet maker |  |
| Ningbo Yunsheng Co., Ltd. | China | SSE:600366 | unknown | keep |  |  |
| Beijing Zhong Ke San Huan High-Tech Co. | China | SZSE:000970 | unknown | keep |  |  |
| Yantai Zhenghai Magnetic Material Co. | China | SZSE:300224 (unverified) | unknown | keep_flagged |  |  |
| Chengdu Galaxy Magnets Co. | China | SZSE:300127 | unknown | keep_flagged |  |  |
| Anhui Earth-Panda Advanced Magnetic Material Co. | China | public | unknown | keep_flagged |  |  |
| Northern Zhaobao Magnetic (China Northern Rare Earth JV) | China | subsidiary | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Proterial, Ltd. (ex-Hitachi Metals) | Japan | private | unknown | not_checked |  |  |
| TDK Corporation | Japan | TSE:6762 | unknown | keep_flagged |  |  |
| Vacuumschmelze (VAC), incl. eVAC Sumter SC | Germany | private | unknown | not_checked |  |  |
| Neo Performance Materials Inc. | Estonia (Narva) and Canada | TSX:NEO | unknown | keep_flagged |  |  |
| MP Materials Corp. | USA | NYSE:MP | unknown | keep |  | supply_agreement US Department of War 2025-07; supply_agreement General Motors |
| USA Rare Earth, Inc. | USA | Nasdaq:USAR | unknown | keep |  | award US Department of Commerce 2026-06-03 |
| Evolution Metals & Technologies Corp. (KMMI sintered, NS World bonded) | South Korea operations, US holding | Nasdaq:EMAT | unknown | keep_flagged | Small cap; 10-K states non-affiliate public float about $7.05M at 30 Sep 2025 (n |  |
| Vulcan Elements | USA | private | unknown | not_checked |  |  |
| Noveon Magnetics | USA | private | unknown | not_checked |  |  |
| Star Group Industrial | South Korea | unknown | unknown | not_checked |  |  |
| Daido Steel (Daido Electronics) | Japan | TSE:5471 | unknown | drop |  |  |

### L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) (`smco-magnets`)

- Content per parent: Grams to kg per actuator or motor (hypothesis).
- Constraint: Samarium is on China's April 2025 licence list; cobalt supply is from DRC (hypothesis). Few non-Chinese makers: Arnold (Marengo, Illinois and Lupfig, Switzerland JV with a Chinese rare earth producer), VAC, Electron Energy, TDK, Shin-Etsu. Lynas first produced samarium oxide in March 2026 and MP shipped a mixed Sm-Eu-Gd product (a $31.6 million bill-and-hold sale).
- Substitution: Alnico, ferrite for low-temperature uses; NdFeB with Dy for up to about 200 degC.
- Qualified makers: At least 3 Western defense-qualified suppliers (Arnold, VAC, EEC); exact count unknown.
- Concentration: High. Samarium and cobalt are Chinese-controlled, and most SmCo volume is Chinese. Western qualified supply rests on Arnold, VAC (Energy Fuels pending), Electron Energy Corp and Japanese firms.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Arnold Magnetic Technologies (RECOMA SmCo) | United States (also Switzerland, Thailand, China JV) | NYSE:CODI | unknown | keep | Leading Western SmCo supplier to aerospace and defense. |  |
| Vacuumschmelze (VAC), owned by Ara Partners, being acquired by Energy Fuels | Germany (plants also Finland, Slovakia, US, China) | NYSE American / TSX:UUUU (buyer) | unknown | not_checked | Largest European magnet maker; major non-Chinese SmCo source. | other Ara Partners 2026-06 about [withheld] ([withheld] cash plus [withheld] Energy Fuels shares at [withheld]); earn-out up to [withheld] preferred if share pr |
| Electron Energy Corporation (EEC) | United States | private | unknown | not_checked | One of few US-origin SmCo producers; part of Western defense supply. |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged | Large Japanese magnet maker with its own separated rare earths; SmCo is a small  |  |
| TDK Corporation | Japan | TSE:6762 | unknown | keep_flagged | Large diversified; SmCo minor. |  |
| Proterial (ex-Hitachi Metals) | Japan | private | unknown | not_checked | Large Japanese magnet maker. |  |
| Daido Steel (Daido Electronics) | Japan | TSE:5471 | unknown | keep_flagged | Niche; SmCo small. |  |
| Chinese SmCo makers (Zhong Ke San Huan SZSE:000970, Ningbo Yunsheng SSE:600366, Yantai Zhenghai SZSE:300224, Chengdu Galaxy SZSE:300127, Hunan Hengchuang and others) | China | public | unknown | not_checked | Dominant by volume; affected by Western procurement bans. |  |
| Mulberry Industries (US) | United States | private | unknown | not_checked | Emerging US supplier. | mou Ramaco Resources (METC) 2025-12-23 |
| USA Rare Earth (Stillwater magnet plant, Less Common Metals) | United States / UK | Nasdaq:USAR | unknown | drop | Developing; samarium metal supply limited. |  |

### L3 Cobalt metal and samarium-cobalt alloy feed (`cobalt-for-smco`)

- Content per parent: About 50-66% of SmCo magnet mass is cobalt (hypothesis; the engine's earlier note says about 30%, which looks low for SmCo5 and Sm2Co17).
- Constraint: Cobalt price swings and DRC export quotas (hypothesis; not checked this run).
- Substitution: None inside SmCo; NdFeB avoids cobalt.
- Qualified makers: unknown
- Concentration: Cobalt: DRC mines dominate mined supply and China dominates refining (hypothesis, not verified in a primary source here). Alloy-grade metal outside China comes from a handful of refiners.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vale Base Metals (Vale S.A.) | Brazil/Canada | NYSE:VALE | unknown | keep |  |  |
| Glencore |  | LSE:GLEN | unknown | keep_flagged |  | supply_agreement US Defense Logistics Agency 2026-05 up to $900M |
| CMOC Group |  | HKEX/SSE:3993.HK | unknown | keep_flagged |  |  |
| Umicore |  | Euronext Brussels:UMI | unknown | keep_flagged |  |  |
| Sumitomo Metal Mining |  | TSE:5713 | unknown | keep_flagged |  |  |
| Zhejiang Huayou Cobalt |  | SSE:603799 | unknown | keep_flagged |  |  |
| Sherritt International |  | TSX:S | unknown | keep_flagged |  |  |
| Jervois Global |  | private | unknown | not_checked |  |  |
| Electra Battery Materials Corp | Canada | NASDAQ/TSX:ELBM | unknown | drop |  |  |
| Lifezone Metals | Tanzania/Isle of Man | NYSE:LZM | unknown | drop |  |  |
| Chilean Cobalt Corp | US/Chile | COBA | unknown | drop |  |  |

### L3 Ferro-boron and magnet-grade iron (`ferroboron-iron-boron`)

- Content per parent: About 1 wt% boron, about 65% iron (general knowledge).
- Constraint: Commodity inputs.
- Substitution: None.

### L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources (`heavy-rare-earths-dy-tb`)

- Content per parent: Typically about 1 to 8% Dy or Tb by weight in high-grade sintered magnets, much less with diffusion (hypothesis).
- Constraint: China licenses Dy and Tb exports (April 2025, still in force). Non-China separation is only starting: MP expects 'to begin producing separated terbium and dysprosium by the end of 2026'; Energy Fuels' Mill can produce on-spec Dy and Tb oxide 'at pilot scale'; Lynas Malaysia produced about 26 t of Dy and Tb in one quarter (snippet, date unclear) and its heavy-rare-earth expansion cost rose to $294 million from $180 million; USA Rare Earth's Serra Verde (Brazil clay) is called 'the only scaled producer outside Asia of all four key rare earths' (company claim).
- Substitution: Grain-boundary diffusion cuts use by half or more; cerium or lanthanum substitutions; Dy-free hot-deformed magnets; SmCo and iron nitride avoid Dy.
- Qualified makers: Not found.
- Concentration: Chinese separators handle nearly all Dy/Tb; Myanmar Kachin supplies about 70% of Chinese heavy feed. Outside China only Lynas produces separated Dy/Tb oxide at scale.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lynas Rare Earths | Australia / Malaysia | ASX:LYC | unknown | keep_flagged | Only non-China producer of separated Dy/Tb oxide at meaningful scale; expansion  |  |
| Iluka Resources | Australia | ASX:ILU | unknown | keep_flagged | Government-backed non-China refinery under construction (not verified in this ru |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | keep_flagged | Largest Chinese rare earth group |  |
| China Rare Earth Resources and Technology (China Rare Earth Group) | China | SZSE:000831 | unknown | keep_flagged | Main state heavy rare earth platform (my knowledge) |  |
| Xiamen Tungsten (Jinlong Rare Earth) | China | SSE:600549 | unknown | keep_flagged | Chinese heavy separator |  |
| Shenghe Resources Holding | China | SSE:600392 | unknown | keep_flagged | Chinese integrated separator and international feed buyer |  |
| Neo Performance Materials (Silmet, Estonia) | Estonia / Canada | TSX:NEO | unknown | keep_flagged | Europe's only large legacy separator |  |
| Solvay (La Rochelle) and Carester (Caremag, Lacq) |  | unknown | unknown | not_checked | European Dy/Tb start-ups |  |
| Rare Earths Americas, Inc. | Brazil | REA | unknown | keep_flagged | Early-stage feed |  |
| Critical Metals Corp. (Tanbreez, Greenland) | Greenland | Nasdaq:CRML | unknown | keep_flagged | Feed developer |  |
| Myanmar Kachin ionic clay miners (Kachin Independence Army-controlled and local operators) | Myanmar | private | unknown | not_checked | Dominant feed source for China; supply disrupted by conflict |  |
| Energy Fuels Inc. | US (Utah) with Australia, Madagascar, Brazil projects | NYSE American / TSX:UUUU | unknown | drop | Leading US candidate for Dy/Tb oxide; build approved Q3 2026 | customer_investment US Department of War Office of Strategic Capital 2026-11-04 USD 725m |
| MP Materials Corp. | US | NYSE:MP | unknown | drop | Planned non-China Dy/Tb source; feedstock limited to Mountain Pass heavy fractio |  |
| USA Rare Earth, Inc. (incl. Serra Verde, Less Common Metals, Carester stake) | US / Brazil / UK / France | Nasdaq:USAR | unknown | drop | Integrating ionic clay mine with metals and magnets; Dy/Tb oxide separation capa |  |
| REalloys Inc. | US / Canada | Nasdaq:ALOY | unknown | drop | Early stage; commissioning Q1 2028 targeted | supply_agreement Critical Metals Corp. 2026-11-16; other US Department of the Army 2026-11 |
| IMC Rare Earths Ltd | Brazil | Nasdaq/ASX (listing unconfirmed):IMC | unknown | drop | Early-stage Dy/Tb feed source |  |
| Ramaco Resources, Inc. | US | Nasdaq:METC | unknown | drop | Feed developer; mainly a coal company today |  |
| IperionX Ltd | US | Nasdaq/ASX:IPX | unknown | drop | Prospective feed |  |
| Aclara Resources / Ucore Rare Metals / Arafura / Meteoric / Lindian / Mkango (via Crown PropTech SPAC) |  | public | unknown | drop | Development stage; no Dy/Tb output |  |

### L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) (`ndpr-metal-alloy`)

- Content per parent: A sintered magnet is about 30% rare earth metal by weight; about 0.3 kg alloy-grade rare earth per kg of magnet (hypothesis).
- Constraint: Outside China only a few metal plants exist: MP Independence (metal, alloy and magnets in one plant; strip casting added 2025), Less Common Metals UK (owned by USA Rare Earth, with a 3,750 t/y plant planned in France), Energy Fuels via the former ASM Korean Metals Plant (per existing index entry), Neo, Vulcan Elements, ReAlloys (Ohio, Euclid facility). Chinese makers (China Northern Rare Earth, JL Mag in-house) dominate.
- Substitution: None for NdFeB; recycled swarf can be turned into alloy directly (Noveon and others).
- Qualified makers: Few; ex-China merchant sources are roughly 4-6 plants.
- Concentration: China holds the great majority of metal and alloy output; Northern Rare Earth alone about 100,000 t/yr. Ex-China, a handful of plants (LCM, KMP, MP, Japanese in-house) hold a few thousand tonnes each at most.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | keep_flagged | Largest single maker |  |
| MP Materials Corp. | US | NYSE:MP | unknown | keep |  | supply_agreement US Department of War; supply_agreement General Motors; prepayment Apple |
| Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) | South Korea (plant); US (parent) | NYSE American / TSX:UUUU | unknown | keep |  | mou Vulcan Elements |
| USA Rare Earth, Inc. (Less Common Metals, Cheshire UK) | UK / US | NASDAQ:USAR | unknown | keep |  |  |
| REalloys Inc. | US / Canada | NASDAQ:ALOY | unknown | keep_flagged |  |  |
| SRE Vietnam (subsidiary of Tokai Trading Co., Ltd.) | Vietnam | subsidiary | unknown | keep_flagged |  |  |
| Vulcan Elements (with ReElement Technologies, a subsidiary of American Resources Corp NASDAQ:AREC) | US | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical, Proterial, Santoku, Neo Performance Materials |  | unknown | unknown | not_checked |  |  |
| Other Chinese makers: Shenghe Resources, China Rare Earth Resources, Xiamen Tungsten, Ganzhou smelters, magnet makers with in-house alloy (JL Mag, Zhong Ke San Huan, Ningbo Yunsheng) |  | public | unknown | keep_flagged |  |  |
| Evolution Metals & Technologies Corp. | US | NASDAQ:EMAT | unknown | drop |  |  |

### L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) (`rare-earth-mining-concentrate`)

- Content per parent: About 15.7% of Mountain Pass concentrate by TREO is NdPr; 1.8% is SEG+; most is cerium and lanthanum (MP 10-K).
- Constraint: Heavy rare earth feed is the binding constraint: ionic clays in Myanmar and China. MP produced over 50,000 t REO in concentrate (record). Serra Verde (Brazil) began optimised Phase 1 production in Sept 2026 and shipped MREC (mixed rare earth carbonate) from October. Energy Fuels' own feedstock plans: Donald (Australia, JV with Astron), Vara Mada (Madagascar), Bahia (Brazil). Others: Tronox, Iluka, Ramaco (Brook Mine), Critical Metals (Greenland), Rare Element Resources, NioCorp.
- Substitution: Recycling reduces but cannot replace mining before 2030.
- Qualified makers: No customer qualification at mine level; separation plants need feed-specific flowsheets. Only about 2 ex-China mines produce at scale; about 3-4 more feeds in construction or early production.
- Concentration: China holds roughly 60-70% of world mine output and the large majority of heavy rare earth (Dy, Tb) ionic clay supply (hypothesis, USGS-style figures from memory). Ex-China, two producers (MP Materials and Lynas) are the bulk of volume; heavy rare earths outside China are measured in tens of tonnes per quarter.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | keep_flagged | Dominant light rare earth source in China |  |
| China Rare Earth Group / China Rare Earth Resources and Technology | China | SZSE:000831 | unknown | not_checked |  |  |
| MP Materials Corp. | US | NYSE:MP | unknown | keep | Largest Western hemisphere producer | customer_investment US Department of War (DoW) 2025-07 |
| Lynas Rare Earths | Australia | ASX:LYC | unknown | keep_flagged | Largest producer outside China | supply_agreement JARE (Japan) 2026-03 |
| Iluka Resources | Australia | ASX:ILU | unknown | keep_flagged |  |  |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | keep |  |  |
| Tronox Holdings plc | UK/US/South Africa | NYSE:TROX | unknown | keep |  |  |
| Chemours Co | US | NYSE:CC | unknown | keep |  |  |
| IperionX Ltd | US/Australia | Nasdaq / ASX:IPX | unknown | keep_flagged |  |  |
| Arafura Rare Earths | Australia | ASX:ARU | unknown | keep_flagged |  |  |
| Mkango Rare Earths (via Crown PropTech SPAC, pending) | Malawi/UK | private | unknown | not_checked |  |  |
| Myanmar ionic clay producers (Kachin, informal) | Myanmar | unknown | unknown | not_checked |  |  |
| Critical Metals Corp. | Greenland (Tanbreez) | Nasdaq:CRML | unknown | drop |  |  |
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | drop |  |  |
| Ramaco Resources, Inc. | US | Nasdaq:METC | unknown | drop |  |  |
| IMC Rare Earths Ltd | Brazil | unknown:IMC | unknown | drop |  |  |
| Idaho Strategic Resources, Inc. | US | NYSE American:IDR | unknown | drop |  |  |

### L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) (`rare-earth-separation`)

- Content per parent: About 1.2 to 1.3 kg of NdPr oxide per kg of NdPr metal (stoichiometry, hypothesis).
- Constraint: Non-China plants actually producing today: MP Mountain Pass (NdPr oxide; SEG+ mixed heavy stream), Lynas Kalgoorlie cracking and Malaysia separation (NdPr, heavy), Neo Silmet (Estonia), Solvay La Rochelle (France), Energy Fuels White Mesa (Phase 1 design: 8,000 to 10,000 t of monazite a year yielding 850 to 1,000 t of NdPr oxide). Planned: Iluka Eneabba (over 50% complete June 2026, 2027 target per press), Arafura Nolans (FID announced, funding finalisation pending), Lynas Texas, Ucore Louisiana, Aclara, Vulcan/ReElement. Only the planned count is large; real heavy rare earth separation outside China is tiny.
- Substitution: None; recycling can bypass mining but not separation. Ionic-liquid and membrane methods are still pilot-stage (hypothesis).
- Qualified makers: At least 4 to 5 ex-China producers with product on the market (Lynas, MP, Neo Silmet, Solvay, Energy Fuels small); only 1 with commercial separated Dy and Tb
- Concentration: Highly concentrated in China for all grades and nearly entirely for Dy and Tb. Ex-China NdPr separation is effectively Lynas plus MP Materials, with Neo Silmet, Solvay and small Energy Fuels volumes; ex-China heavy separation is Lynas alone at roughly 23 t per quarter of Dy plus Tb, with MP and Energy Fuels still commissioning or pilot.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lynas Rare Earths | Australia (separation in Malaysia) | ASX:LYC | unknown | keep_flagged | Largest ex-China separator; only ex-China producer of separated Dy and Tb at com | supply_agreement Japanese partner (unnamed in summary) 2026-04-21 |
| MP Materials Corp. | United States | NYSE:MP | unknown | keep | Largest ex-China rare earth miner; second ex-China NdPr separator | supply_agreement US Department of War (Defense) 2025-07; supply_agreement Apple 2025-07 |
| Energy Fuels Inc. | United States (White Mesa Mill, Utah; Korean Metals Plant via ASM) | NYSE American / TSX:UUUU | unknown | keep | Small-scale ex-China separator integrating toward metal; monazite feed from Dona | supply_agreement Neo Performance Materials 2026-02-26 |
| Neo Performance Materials (Silmet, Estonia) | Canada (plant in Estonia) | TSX:NEO | unknown | keep_flagged | Only European commercial separator at scale; also runs a Chinese magnet and sepa |  |
| Solvay rare earths, La Rochelle | France | subsidiary | unknown | keep_flagged | European legacy separator; expanded to NdPr and heavy lines per company statemen |  |
| Chinese separators (China Northern Rare Earth SSE:600111, Shenghe Resources SSE:600392, China Rare Earth Group, Xiamen Tungsten SSE:600549, Guangsheng and others) | China | SSE / SZSE:600111 / 600392 / 600549 | unknown | keep_flagged | Dominant globally; share not quantified from a primary source in this pass |  |
| IREL (India) and Vietnam / Japan separators (Shin-Etsu Chemical, Santoku) | India / Japan | n/a:n/a | unknown | not_checked | Niche |  |
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | not_checked |  |  |
| Solvay (Syensqo rare earth unit) | France | Euronext Brussels:SOLB | unknown | not_checked |  |  |
| USA Rare Earth, Inc. (with Less Common Metals, UK) | United States / UK | NASDAQ:USAR | unknown | drop | Developing integrator; relies on third-party separation until 2028 | supply_agreement Pela Ema mine (Serra Verde, Brazil) via US SIIE 2026-11-12 |
| Iluka Resources (Eneabba refinery) | Australia | ASX:ILU | unknown | drop | Government-funded ex-China separator project; Australian government loan of A$1. |  |
| Arafura Rare Earths | Australia | ASX:ARU | unknown | drop | Developer |  |
| Aclara Resources | Canada / Chile / Brazil / US | TSX:ARA | unknown | drop | Developer |  |
| Ucore Rapid Metals (Louisiana SMC) | Canada / US | TSXV:UCU | unknown | drop | Developer; US DoD-funded (hypothesis) |  |
| Mkango Rare Earths (Maginito) / Crown PropTech SPAC | Malawi / Poland / UK | NASDAQ (SPAC Crown PropTech Acquisitions, CPTKW) and pending Mkango listing:CPTKW / MKAR (proposed) | unknown | drop | Development-stage; combination amended 2 Sep 2026 |  |
| REalloys Inc. (ALOY, formerly Blackboxstocks) | United States / Canada | NASDAQ:ALOY | unknown | drop | Aggregator; no own separation | supply_agreement Saskatchewan Research Council 2026-11-13 |
| Rare Element Resources | United States | OTC (and TSX peers); US filer:REEMF | unknown | drop | Pilot only |  |
| NioCorp Developments | United States | NASDAQ:NB | unknown | drop | Developer |  |

### L3 Samarium oxide and samarium metal (`samarium-oxide-metal`)

- Content per parent: About 20 to 25% samarium by weight in SmCo (hypothesis).
- Constraint: China licenses Sm exports; Lynas first produced samarium oxide in March 2026 (snippet); MP and Energy Fuels make mixed Sm-bearing products ('heavy samarium-plus RE concentrate').
- Substitution: None for SmCo.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 | unknown | keep_flagged | Dominant global separator of light and medium rare earths (hypothesis). |  |
| Shenghe Resources Holding | China | SSE:600392 | unknown | keep_flagged |  |  |
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC | unknown | keep_flagged | Only commercial heavy rare earth separator outside China (per trade press). |  |
| USA Rare Earth (incl. Less Common Metals Ltd, UK) | US/UK | Nasdaq:USAR | unknown | keep_flagged |  |  |
| Neo Performance Materials | Canada/Estonia/China | TSX:NEO | unknown | keep_flagged |  |  |
| ReElement Technologies | US | private | unknown | not_checked |  |  |
| USA Rare Earth (Stillwater magnet plant, Less Common Metals) | United States / UK | Nasdaq:USAR | unknown | not_checked |  |  |
| MP Materials | US | NYSE:MP | unknown | drop |  | customer_investment US Department of War 2025-08 USD 150.0m |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | drop |  |  |
| REalloys Inc. | US/Canada | Nasdaq:ALOY | unknown | drop |  |  |
| Ramaco Resources (Brook Mine) | US | Nasdaq:METC | unknown | drop |  |  |
| NioCorp Developments | US | Nasdaq/TSX:NB | unknown | drop |  |  |

### L4 Alloy-grade cobalt refining outside China (`alloy-grade-cobalt-refining`)

- Constraint: Few non-Chinese metal refiners; US has no active refined cobalt production (Argus snippet); DLA stockpile buys compete.
- Substitution: Cobalt-free magnets: sintered or bonded NdFeB, ferrite, iron nitride (Partial. NdFeB cannot match SmCo above about 200-250 C or in corrosion- and radiation-sensitive uses, so defense and aerospace high-temperature motors keep SmCo. NdFeB is itself Chinese-dominated.); Chinese-refined cobalt metal (cheaper, plentiful) (Technically perfect substitute but barred for US defense programs from 2027 (DFARS 225.7018), and Chinese export-control and DRC-quota risk applies.); Recycled cobalt from superalloy scrap and SmCo swarf (Possible for part of demand; requires remelting and chemistry control. No volume data found.)
- Qualified makers: unknown
- Concentration: Non-Chinese refined cobalt metal is a small, by-product-driven set of refiners; Vale alone is about 3.2 kt in 2025. Totals for others not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Vale Base Metals (Vale S.A.) | Canada / Brazil | NYSE:VALE | unknown | not_checked | Largest evidenced non-Chinese cobalt metal producer in the sources read |  |
| Sherritt International | Canada (Cuba feed) | TSX:S | unknown | not_checked |  |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | not_checked |  |  |
| Sumitomo Metal Mining | Japan | TSE:5713 | unknown | not_checked |  |  |
| Glencore (Nikkelverk Norway; Kokkola Finland) | Norway / Finland | LSE:GLEN | unknown | not_checked |  |  |
| Electra Battery Materials | Canada | NASDAQ / TSX-V:ELBM | unknown | not_checked |  | supply_agreement Glencore 2026-08-21; supply_agreement LG Energy Solution |
| Jervois Global | US (Idaho) / Finland (Kokkola) / Brazil | private | unknown | not_checked |  |  |

### L4 Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes (`fluoride-salts-neodymium-fluoride`)

- Constraint: USAR notes dependence on fluorination capacity and reagents; non-China suppliers not identified.
- Substitution: Oxide-feed with in-situ fluorination or HF-free routes (REalloys claim) (Early; company-reported lab results only); Calciothermic reduction of fluorides or oxides (used for Dy/Tb) (Used for heavy rare earths, not a drop-in for NdPr bulk); Recycled magnet alloy and rare-earth-free magnets (Partial, small volumes)
- Qualified makers: Unknown; no non-Chinese qualified NdF3 supplier identified
- Concentration: China overwhelmingly dominant; ex-China fluorination capacity described as very limited by USA Rare Earth

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. |  | NYSE:MP | unknown | keep_flagged | Historic stockpile seller; not confirmed as current NdF3 maker for electrolysis |  |
| Sichuan Wonaixi New Materials (Leshan Wonaixi Electronic Materials) | China | private | unknown | not_checked |  |  |
| Chinese integrated separators and metal makers (China Northern Rare Earth SSE:600111; Shenghe SSE:600392; China Rare Earth Resources SZSE:000831) |  | public | unknown | not_checked |  |  |
| REalloys Inc. |  | NASDAQ:ALOY | unknown | drop |  |  |

### L4 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) (`heavy-ree-feedstock-ionic-clay-monazite`)

- Constraint: Dy and Tb exist at tiny concentration in a few deposits; China controls access in Myanmar and Laos and exports Dy and Tb are controlled.
- Substitution: Recycled magnet and swarf feed, which gives heavy REE without mining (Small volume today; MP Materials and REalloys describe recycling feedstock plans (verified only as plans)); Reduced-heavy-REE magnets through grain-boundary diffusion, or Dy and Tb-free magnet designs (Cuts Dy and Tb use per magnet but does not remove it for high-temperature grades); Other sources: hard-rock heavy REE deposits (Round Top, Tanbreez, Tennessee heavy concentrate) and Africa clays (All development stage in the filings found, none producing)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Serra Verde Group (Pela Ema, Goias, Brazil) |  | Nasdaq:USAR | unknown | keep_flagged |  | offtake with price floors NdPr 110, Dy 575, Tb 2,050 US$/kg, 15 years Offtake counterparty (US-backed, per Apr 2026 report) 2026-04 |
| Energy Fuels Inc. |  | NYSE American / TSX:UUUU | unknown | keep_flagged |  | Donald Project JV (development stage) Astron Limited 2026-11-04 |
| MP Materials |  | NYSE:MP | unknown | keep_flagged |  |  |
| Lynas Rare Earths |  | ASX:LYC | unknown | keep_flagged |  |  |
| China Rare Earth Group and China Northern Rare Earth (SSE:600111), China Rare Earth Resources and Technology (SZSE:000831), Shenghe Resources (SSE:600392) |  | state_owned | unknown | not_checked |  |  |
| Iluka Resources |  | ASX:ILU | unknown | drop |  |  |

### L4 Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China (`ionic-clay-heavy-rare-earth-feed`)

- Content per parent: Dy and Tb are a small share of a sintered magnet (a few percent by weight in high-coercivity grades, less with grain-boundary diffusion); from general knowledge, unverified.
- Constraint: China controls export licences on Dy, Tb since April 2025; IMC Itarantim, Aclara, Lynas Malaysian clays are not yet at scale.
- Substitution: Chinese and Myanmar clay-derived Dy/Tb oxide (the incumbent, export-licensed) (Cheaper in China but restricted for export since April 2025; ex-China prices far above domestic (Rotterdam Dy oxide reported US$3,400-4,200/kg vs about RMB1,580/kg in China).); Other non-clay heavy sources: Energy Fuels monazite (Donald, Vara Mada, Bahia), Iluka Eneabba, Tanbreez eudialyte, Round Top, Atlas-Titan, Ramaco Brook Mine, Kipawa (Mostly pre-production; monazite is Nd/Pr rich with little Dy/Tb per tonne.); Magnet recycling (swarf, end-of-life) recovering Dy/Tb (Growing but small relative to need; limited by collection volumes.); Reduced- or zero-Dy magnet designs (grain-boundary diffusion, ferrite, Ce-substituted) (Cuts Dy/Tb per magnet for many EV and industrial uses but not for high-temperature defense and aerospace magnets.)
- Qualified makers: 1 operating non-China ionic clay MREC producer (Serra Verde); Lynas Malaysia separating small Dy/Tb volumes
- Concentration: Outside China one operating ionic clay producer (Serra Verde / USA Rare Earth); everything else is resource or construction stage. Globally China plus Myanmar clays dominate Dy/Tb feed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| USA Rare Earth, Inc. (Serra Verde Pela Ema mine) | US / Brazil | Nasdaq:USAR | unknown | keep | Operating, Phase 1; sole scaled non-China ionic clay producer | supply_agreement US SIIE, LLC (US government-backed) 2026-04 (floors); sales began 2026-11 Press: US$750m DoD MREC offtake |
| Lynas Rare Earths | Australia / Malaysia | ASX:LYC | unknown | keep_flagged | Largest ex-China separator; heavy rare earths early stage |  |
| Aclara Resources Inc. | Canada / Brazil / Chile / US | TSX:ARA | unknown | keep_flagged | Pre-production; targets 2027 |  |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | keep_flagged | Early producer; heavy REE circuit under construction | customer_investment US Office of Strategic Capital  US$725m |
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | Large cap; heavy REE very early |  |
| Critical Metals Corp. (Tanbreez, Greenland) | Greenland / Australia | Nasdaq:CRML | unknown | keep_flagged | Development, heavy-rich hard rock |  |
| Ramaco Resources (Brook Mine, Wyoming) | US | Nasdaq:METC | unknown | keep_flagged | Development, small |  |
| Meteoric Resources (Caldeira, Brazil) | Australia / Brazil | ASX:MEI | unknown | keep_flagged | Development, being absorbed by Lynas |  |
| China Rare Earth Group / China Northern Rare Earth (southern ionic clay and Myanmar-sourced feed) | China | state_owned | unknown | not_checked | Incumbent; controls export licences |  |
| Unverified leads: Iluka Resources (ASX:ILU, Eneabba), Northern Minerals (ASX:NTU, Browns Range xenotime), Arafura, Mkango, Lindian, Pensana, REalloys (ALOY), Texas Mineral Resources (TMRC), USAR Round Top |  | unknown | unknown | not_checked |  |  |
| USA Rare Earth, Inc. (incl. Serra Verde, Less Common Metals, Carester stake) | US / Brazil / UK / France | Nasdaq:USAR | unknown | not_checked |  |  |
| IMC Rare Earths Ltd | Brazil | NYSE American:IMC | unknown | drop | Resource stage; large resource but low Dy/Tb ppm |  |
| IperionX Ltd (Atlas-Titan, Tennessee) | US / Australia | Nasdaq:IPX | unknown | drop | Study stage |  |
| Atlas Critical Minerals Corp (Ipora, Brazil) | Brazil | unverified:ATCX / JUPGF | unknown | drop | Exploration |  |
| Chilwa Minerals Ltd (Malawi) | Malawi / Australia | ASX / Nasdaq:CHW / CHWM | unknown | drop | Exploration |  |

### L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) (`magnet-manufacturing-equipment`)

- Content per parent: A 600 t/y line needs a few dozen major machines (hypothesis).
- Constraint: Lead times of months to years and a small maker base. USAR's Stillwater plant uses a complete line of HD, coarse grinding, jet milling, wet pressing, sintering. Chinese equipment exports of magnet-making technology are being restricted (hypothesis; the October 2025 controls covered some processing technology).
- Substitution: None; the process is fixed.
- Qualified makers: Unknown
- Concentration: Believed concentrated in Chinese vendors for strip casters, HD and field presses; furnaces and jet mills have Japanese and European alternatives. Unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep | Established vacuum furnace maker; magnet-furnace share unknown |  |
| ALD Vacuum Technologies GmbH (owned by AMG Critical Materials) | Germany | Euronext Amsterdam:AMG | unknown | keep_flagged | Western vacuum melting and furnace specialist |  |
| Hosokawa Micron Corp (Hosokawa Alpine jet mills) | Japan | TSE:6277 | unknown | keep_flagged | Leading non-Chinese jet-mill maker |  |
| SECO/WARWICK S.A. | Poland | Warsaw:SWG | unknown | keep_flagged |  |  |
| Chugai Ro Co. | Japan | TSE:1964 | unknown | keep_flagged |  |  |
| Fuji Dempa Kogyo | Japan | private | unknown | not_checked |  |  |
| Ipsen; Netzsch; Nabertherm; Centorr Vacuum (AMETEK) | Europe/US | private | unknown | not_checked |  |  |
| Chinese magnet-equipment makers (strip casters, HD vessels, jet mills, field presses, sintering furnaces; names not verified) | China | unknown | unknown | not_checked | Believed dominant by volume (hypothesis) |  |

### L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) (`magnet-recycling-alternatives`)

- Content per parent: Not quantified; swarf loss share is general knowledge (hypothesis).
- Constraint: Recycling volumes stay small until 2030 and the process needs a separation line. USAR's Wheat Ridge facility made commercial-grade Dy oxide and NdPr oxide from Stillwater swarf in July 2026. Niron's Sartell plant, 1,500 t/y, is planned for 2027 with a $150 million loan (Aug 2026) and a planned Dothan, Alabama campus of up to 10,000 t/y from 2028 (snippets).
- Substitution: Itself a substitute.
- Qualified makers: Unknown; Apple/MP is the only recycled-content customer agreement found.
- Concentration: Recycling and rare-earth-free supply are tiny and mostly pre-commercial; all capacities are company design figures. Western capacity is held by a few private startups plus MP Materials; Chinese magnet makers handle swarf in-house.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | United States | NYSE:MP | unknown | keep | Largest US integrated rare earth producer; recycling is an add-on | supply_agreement Apple 2025-07-15 $500 million partnership |
| Mkango Rare Earths Ltd (HyProMag owner; combining with Crown PropTech Acquisitions) | United Kingdom | Nasdaq proposed via SPAC (F-4 effective Nov 4, 2026):MKAR proposed | unknown | not_checked | Leading Western magnet-to-magnet recycler by announced plants |  |
| REEcycle Holdings, Inc. (via Hall Chadwick Acquisition Corp, Nasdaq:HCAC) | United States | Nasdaq (merger approved Dec 10, 2026):HCAC | unknown | not_checked | Early-stage, pre-revenue |  |
| USA Rare Earth, Inc. | United States | Nasdaq:USAR | unknown | keep_flagged | Emerging US magnet maker | customer_investment Carester SAS 2026-07-23 |
| Carester SAS (Caremag) | France | private | unknown | not_checked | Integrated European recycler/heavy separator |  |
| REalloys Inc. | United States / Canada | Nasdaq:ALOY | unknown | keep_flagged | Small, pre-scale; feed not yet secured per own filing |  |
| American Resources Corp (ReElement Technologies) | United States | Nasdaq:AREC | unknown | keep_flagged | Small cap with affiliate technology |  |
| Cyclic Materials | Canada / United States / Germany | private | unknown | not_checked | Leading chemical recycler by announced scale |  |
| Niron Magnetics | United States | private | unknown | not_checked | Only identified iron nitride maker |  |
| Daido Steel (Daido Electronics) | Japan | TSE:5471 | unknown | keep_flagged | Established reduced-Dy producer |  |
| Noveon, Heraeus Remloy, Vacuumschmelze, JL Mag and other Chinese magnet makers |  | unknown | unknown | not_checked | Not researched (search budget used) |  |
| CoTec Holdings Corp. | Canada | TSX-V:CTH | unknown | not_checked |  |  |
| Heraeus Remloy (owned by Mkango's German subsidiary) | Germany | subsidiary | unknown | not_checked |  |  |
| Ionic Rare Earths | UK, Belgium, Australia | ASX:IXR | unknown | not_checked |  |  |

### L4 Heavy mineral sands mining (source of by-product monazite) (`mineral-sands-titanium-zircon-mining`)

- Constraint: Supply plentiful in aggregate but monazite recovery needs separate circuits and licences.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IperionX Ltd | US/Australia | Nasdaq / ASX:IPX | unknown | not_checked |  |  |

### L4 Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic (`rare-earth-extractants-acids`)

- Constraint: Phosphonic extractants such as P507 are made mainly in China; ex-China alternatives (Cyanex from Solvay and Syensqo, Lanxess-type amines) are fewer. Not verified in a filing in this pass.
- Substitution: Swap between acidic extractants (P507, PC88A, D2EHPA, Cyanex 572/801) (Chemically possible, but it needs re-piloting and a flowsheet redesign. Ex-China Cyanex 572/801 are already used in Western designs, so this is the practical hedge.); Ion-exchange or chromatographic separation, and ligand or membrane processes (ReElement, Phoenix Tailings) (Early commercial. Does not yet replace SX at scale.); In-house chlor-alkali for HCl and caustic (MP Materials) (Under way: MP is committed to recommissioning the Mountain Pass plant.); Oxalic acid and carbonate precipitation alternatives (Easy. Oxalic acid is made by several non-Chinese producers and carbonate precipitation is an alternative.)
- Qualified makers: Unknown. At least NioCorp's Elk Creek design specifies Cyanex 572 and 801.
- Concentration: Chinese producers dominate extractants. Ex-China supply is thin: Syensqo (Cyanex) and Daihachi (PC88A) are probable. Bulk acids and caustic are unconcentrated.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Syensqo (Cyanex phosphinic and phosphonic extractants) | Belgium / France | Euronext Brussels:SYENS | unknown | keep_flagged | Main non-Chinese supplier of rare-earth extractants, specified in NioCorp's Elk  |  |
| Daihachi Chemical Industry (PC88A) | Japan | private | unknown | not_checked | Non-Chinese alternative to P507. |  |
| Chinese P507, P204 and N235 extractant producers (names unverified) | China | unknown | unknown | not_checked | Dominant. China is said to consume over 80% of extractants. Extractants were rep |  |
| Chlor-alkali majors: Olin, OxyChem, Westlake, Dow (HCl and caustic) | US | NYSE:OLN / WLK / DOW | unknown | keep_flagged | Commodity, plentiful. |  |
| MP Materials (in-house chlor-alkali, HCl and NaOH) | US | NYSE:MP | unknown | drop | Only ex-China separator integrating backward into acids and caustic. |  |
| UBE Corporation (oxalic acid) | Japan | TSE:4208 | unknown | drop | Non-Chinese oxalic acid source. Chinese makers dominate the volume. |  |

### L4 Molten-salt electrolysis cells and metal-reduction furnaces (`rare-earth-metal-electrolysis-furnaces`)

- Content per parent: Not quantified.
- Constraint: Specialised tungsten, graphite and tantalum parts; few Western designers.
- Substitution: None.
- Concentration: Cells are in-house at nearly all producers; furnaces come from a handful of vacuum-furnace builders. Only ULVAC Korea orders confirmed (EMAT, 2026).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. (ULVAC Korea) | Japan | TSE:6728 | unknown | keep | Named supplier of VIM furnaces to EMAT and previously to the Korean Metals Plant | purchase_order Evolution Metals & Technologies 2026-05-13 |
| Consarc (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| Shenyang Guangtai Vacuum Technology | China | private | unknown | not_checked |  |  |
| In-house builders: Less Common Metals (USA Rare Earth), Korean Metals Plant (Energy Fuels), MP Materials Independence, Chinese metal makers (Baotou, Ganzhou) |  | public | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | drop | Western VIM builder, also serves superalloys |  |
| SECO/WARWICK S.A. (Retech) | Poland | Warsaw:SWG | unknown | drop |  |  |

### L4 Policy layer: China export controls, US offtakes and price floors, allied funding (`rare-earth-policy-controls`)

- Content per parent: Not applicable.
- Constraint: China's controls on seven heavy elements stay in force (S&P, Nov 2026); suspension of other measures extended to 10 Jan 2027; MP price floor through 2035 (10-Q).
- Substitution: None; policy is the lever.
- Concentration: Policy-backed deals are concentrated in few names: MP Materials has the only confirmed price floor and magnet offtake with a stated backlog-like figure (RPO USD 179.5M at 30 Sep 2026); USAR and Vulcan/ReElement hold funding but no floor.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Ministry of Commerce (MOFCOM) and General Administration of Customs | China | state_owned | unknown | not_checked |  |  |
| US Department of War (formerly Defense) | United States | state_owned | unknown | not_checked |  | price floor plus magnet offtake plus preferred equity MP Materials (NYSE:MP) 2025-07-09 |
| US Department of Commerce (CHIPS program) | United States | state_owned | unknown | not_checked |  | CHIPS grant and loan guarantee for shares and warrants USA Rare Earth (Nasdaq:USAR) 2026-06-03 |
| US Office of Strategic Capital (DoW) | United States | state_owned | unknown | not_checked |  | government loan Vulcan Elements (private) and ReElement (subsidiary of American Resources, Nasdaq:AREC) |
| Australian Government (Critical Minerals Strategic Reserve, A$1.2B; Export Finance Australia) | Australia | state_owned | unknown | not_checked |  |  |
| JOGMEC (Japan) and Canadian export credit / Canada Growth Fund | Japan; Canada | state_owned | unknown | not_checked |  |  |

### L4 Thorium and uranium residue handling and radioactive waste permits for monazite processing (`rare-earth-radioactive-residue-management`)

- Constraint: Lynas's Malaysian operation was licence-dependent and monazite plants everywhere face waste permits; no figure verified here.
- Substitution: Process bastnaesite or ionic-clay feed that has little thorium (Mountain Pass, Serra Verde, Aclara) (Partial. Avoids most residue permitting but limits feedstock choice; monazite has the best magnet-metal mix (NdPr, Sm, Tb, Dy).); Pre-remove thorium at the mine (Ucore-style or concentrate cleaning) so separators receive low-radioactivity feed (Low to medium; shifts the permitting burden to the cracking step rather than removing it.)
- Qualified makers: 1 confirmed (Energy Fuels White Mesa); Lynas medium, Iluka planned only
- Concentration: Very concentrated: one confirmed US licensed site outside the producers' own plants

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. |  | NYSE American / TSX:UUUU | unknown | keep_flagged | Only confirmed US licensed monazite processor with residue route; REE segment is | monazite offtake (open-market arrangement) Chemours 2026-11-04; conditional loan US Office of Strategic Capital 2026-06-18 up to $725 million, 20-year; long-ter |
| Lynas Rare Earths |  | ASX:LYC | unknown | keep_flagged |  |  |
| Iluka Resources |  | ASX:ILU | unknown | drop |  |  |

### L4 Solvent extraction equipment, extractants and acids for rare earth separation (`rare-earth-solvent-extraction-reagents`)

- Content per parent: Not quantified.
- Constraint: Chinese suppliers dominate extractants and mixer-settler fabrication; new plants take 2 to 3 years to qualify.
- Substitution: Other extractants (Cyanex) at higher cost; ion-exchange chromatography for small volumes.
- Qualified makers: Unknown.
- Concentration: Know-how is held by Chinese institutes and a few ex-China operators; no equipment vendor holds a visible market share.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ucore Rare Metals (RapidSX) | Canada | TSXV (also OTCQX: UURAF):UCU | unknown | keep_flagged |  | award US Department of Defense  $18.4M additional (snippet); supply_agreement ABx Group, Meteoric Resources, Cyclic Materials |
| Saskatchewan Research Council (Rare Earth Processing Facility, Saskatoon) | Canada | state_owned | unknown | not_checked |  |  |
| Hatch | Canada | private | unknown | not_checked |  |  |
| Orbital Engineering | US | private | unknown | not_checked |  |  |
| Neo Performance Materials | Canada (Silmet, Estonia) | TSX:NEO | unknown | keep_flagged |  |  |
| Baotou Research Institute of Rare Earths and GRINM (China) | China | state_owned | unknown | not_checked |  |  |
| Metso (Metso Outotec) | Finland | Nasdaq Helsinki:METSO | unknown | drop |  |  |
| Fluor Corporation | US | NYSE:FLR | unknown | drop |  |  |
| Tetra Tech (Tetra Tech Coffey) | Australia/US | Nasdaq:TTEK | unknown | drop |  |  |

### L4 Metallothermic reduction and vacuum distillation of Sm metal (lanthanum or calcium reductant, tantalum crucibles) (`samarium-reduction-distillation`)

- Constraint: Sm cannot be electrolysed like NdPr; few non-Chinese plants (Less Common Metals, Japanese niche makers); USAR 10-Q says Sm metal availability is limited.
- Substitution: Sm-Co magnet alloy made by calciothermic reduction-diffusion directly from Sm oxide and Co powder, skipping separate Sm metal (Established route for some SmCo powder (mainly bonded or Sm2Co17 powder). Not suited to all sintered grades. Still needs Sm oxide.); NdFeB magnets with Dy/Tb diffusion, or Alnico, for lower-temperature uses (Partial. SmCo is used where 250 to 350 C stability, corrosion resistance and radiation tolerance matter, so NdFeB is a poor fit for jet-engine and missile uses.); Electrolysis of Sm (Not practical because Sm has a low-valent, volatile character (domain knowledge).)
- Qualified makers: unknown
- Concentration: China dominates Sm oxide and metal. Outside China, supply is a handful of small plants and unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Less Common Metals Ltd | UK | Nasdaq:USAR | unknown | keep_flagged | One of very few non-China metal and alloy makers |  |
| Chinese rare-earth metal makers (for example China Northern Rare Earth, Shenghe Resources, Ganzhou and Baotou metal smelters) | China | public | unknown | not_checked |  |  |
| Japanese niche metal makers (for example Santoku, Shin-Etsu Chemical, Daido Steel group) | Japan | public | unknown | not_checked |  |  |
| Energy Fuels Inc. (Korean Metals Plant via ASM, pending) | US / South Korea | NYSE American / TSX:UUUU | unknown | drop |  |  |

### L4 Radioactive tailings handling and licensing (thorium/uranium in monazite) (`thorium-uranium-licensing`)

- Constraint: Not researched in depth; regulatory rather than physical.
- Substitution: Avoid thorium-rich feed: use bastnasite (MP Materials), ionic clays (Serra Verde, Aclara) or eudialyte (Critical Metals states it carries low uranium and thorium). (Partly feasible but limited by feed supply. Heavy rare earths are concentrated in clays and monazite or xenotime, so avoiding thorium cuts feed options.); Ship monazite to a licensed site, or to China, instead of licensing at home. (Feasible commercially, but it defeats the aim of non-Chinese supply.); Pre-remove thorium at the mine site (as Tronox says it does with its separation and beneficiation technology). (Partial. It still leaves a licensed radioactive stream.)
- Qualified makers: At least 1 confirmed licensed processor (Energy Fuels, White Mesa). Others unconfirmed.
- Concentration: Outside China, concentrated in very few licensed sites. Energy Fuels is the only one confirmed here.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | keep_flagged | Only confirmed licensed US monazite processor found | monazite offtake (current arrangement) Chemours (NYSE:CC) |
| Tronox Holdings plc | UK/US | NYSE:TROX | unknown | keep_flagged | Monazite co-product supplier |  |
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC | unknown | keep_flagged |  |  |
| Iluka Resources | Australia | ASX:ILU | unknown | keep_flagged |  |  |
| Kenmare Resources plc | Ireland/Mozambique | LSE / Euronext Dublin:KMR | unknown | keep_flagged |  |  |
| IREL (India) Ltd | India | state_owned | unknown | not_checked |  |  |
| China Northern Rare Earth and China Rare Earth Group (Bayan Obo, Sichuan, Guangdong) | China | state_owned | unknown | not_checked |  |  |
| Chemours Co | US | NYSE:CC | unknown | drop | Minor monazite supplier |  |

### L4 Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal (`vacuum-distillation-furnaces`)

- Constraint: Hypothesis from process knowledge; no maker or lead time found.
- Substitution: Metallothermic reduction followed by vacuum distillation in molybdenum or tungsten vessels instead of tantalum (Plausible for some vessels, but tantalum is the preferred liner; hypothesis only); Reduction-diffusion (calcium) routes making SmCo powder directly without Sm metal (Used industrially for some SmCo5 powders (hypothesis), so partly avoids the distillation furnace)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AMG Critical Materials (ALD Vacuum Technologies) |  | Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Chinese vacuum-metallurgy furnace builders (names not verified) | China | unknown | unknown | not_checked |  |  |
| Materion Corp |  | NYSE:MTRN | unknown | drop |  |  |

### L4 Vacuum induction melting and strip-casting furnaces for SmCo alloy (`vacuum-induction-melting-furnaces`)

- Constraint: Not researched; makers not identified.
- Substitution: Induction skull or arc melting, or vacuum induction with static mould casting instead of strip casting (Works for SmCo today, since SmCo ingot is often cast and then crushed. Strip casting mainly helps NdFeB. Hypothesis from process knowledge.); Used or refurbished furnaces, or Chinese-built furnaces (Chinese builders are cheaper, but Western defense customers may be unable to buy them. Hypothesis.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Consarc Corporation (Inductotherm Group) | US | private | unknown | not_checked |  |  |
| SECO/WARWICK (incl. Retech) | Poland | Warsaw Stock Exchange:SWG | unknown | keep_flagged |  |  |
| ULVAC, Inc. (and ULVAC Korea) | Japan | Tokyo Stock Exchange:6728 | unknown | keep_flagged |  | equipment supply contracts (eight) Evolution Metals & Technologies Corp. (customer) 2026-05-13 $3.8M still committed at 2026-09-30 |
| Shenyang and Xi'an vacuum metallurgy furnace builders (e.g. Shenyang Guangtai) | China | unknown | unknown | not_checked |  |  |

### L5 Calcination kilns and oxalate precipitation and filtration units (`calcination-kilns-oxalate-precip`)

- Constraint: No source found on lead times.
- Substitution: Carbonate precipitation (soda ash or ammonium bicarbonate) then calcination, as MP does for lanthanum (Technically proven; carbonate is used where product spec allows, but oxalate gives a purer, easier-to-filter cake for NdPr. Still needs a kiln.); Chinese-made kilns and filter presses in place of Western vendors (Likely feasible and cheaper; China supplies much of this hardware (unconfirmed).)
- Qualified makers: 0 confirmed equipment suppliers
- Concentration: Not concentrated: generic kiln and filter vendors; no single dominant maker identified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Metso (Outotec) |  | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |
| FLSmidth |  | Nasdaq Copenhagen:FLS | unknown | keep_flagged |  |  |
| Andritz |  | Vienna:ANDR | unknown | keep_flagged |  |  |
| Alfa Laval |  | Nasdaq Stockholm:ALFA | unknown | keep_flagged |  |  |

### L5 Solvent extraction, electrowinning and hydrogen reduction plant equipment (`cobalt-solvent-extraction-electrowinning-equipment`)

- Constraint: Not researched.
- Substitution: Ion exchange instead of SX for purification (Used at smaller scale. Hypothesis: it does not replace SX for large refineries.); Hydrogen reduction instead of electrowinning for the metal step (A different equipment type for the same stage, so a design choice and not a true substitute.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Metso (Metso Outotec) |  | Helsinki:METSO | unknown | keep_flagged |  |  |
| Hatch |  | private | unknown | not_checked |  |  |

### L5 Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) (`custom-furnace-builders`)

- Substitution: Chinese-built furnaces (Shenyang and other domestic builders) (Used inside China at lower cost; Western government-backed buyers avoid them. Shenyang Guangtai Vacuum (BSE application 874200) cites foreign makers dominating the high end.); Buy a ULVAC turnkey line instead of mixing vendors (Common route, as the EM&T contracts show, but concentrates supply on one builder.)
- Qualified makers: unknown
- Concentration: Few Western builders; ULVAC leads complete lines.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. (with ULVAC Korea and ULVAC China subsidiaries) | Japan | TSE:6728 | unknown | keep | Leading supplier of turnkey magnet furnace lines; builds in Korea, China and now | supply_agreement Evolution Metals & Technologies Corp. (EMAT) 2026-05-13 |
| ALD Vacuum Technologies GmbH | Germany | subsidiary | unknown | keep_flagged | Western builder with a 2026 rare-earth processing brochure |  |
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG | unknown | keep_flagged | Western builder; magnet-specific orders not found |  |
| Consarc (Inductotherm Group) | United States | private | unknown | not_checked | Supplier listing says commissioned at Vulcan Elements, Durham NC |  |
| Centorr Vacuum Industries | United States | subsidiary | unknown | keep_flagged | Named as magnet-furnace competitor |  |
| Ipsen International | Germany/US | private | unknown | not_checked | Listed in node; no magnet order found |  |
| TAV Vacuum Furnaces | Italy | private | unknown | not_checked | Named as niche magnet-furnace competitor |  |
| Shenyang Guangtai Vacuum Technology | China | private | unknown | not_checked | BSE 874200 listing application stage; says foreign makers dominate high end |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | not_checked |  |  |

### L5 High-current DC rectifiers and induction power supplies (`dc-rectifiers-furnace-power`)

- Substitution: Switch-mode high-frequency rectifiers instead of thyristor rectifiers (High: both are used industrially); Furnace builder's in-house power supply versus third-party supply (High: interchangeable if load-matched)
- Qualified makers: Unknown
- Concentration: Fragmented, broad global supplier base; no evidence of concentration or scarcity.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings (Ajax TOCCO Magnethermic, Ajax Tocco de Mexico) |  | Nasdaq:PKOH | unknown | keep_flagged | Furnace-plus-power-supply integrator |  |
| Consarc / Inductotherm Group (incl. Pillar, Inductoheat) |  | private | unknown | not_checked |  |  |
| Fuji Electric |  | TSE:6504 | unknown | keep_flagged |  |  |
| Daihen Corp |  | TSE:6622 | unknown | keep_flagged |  |  |
| Neturen Co., Ltd. |  | TSE:5976 | unknown | keep_flagged |  |  |
| SMS group (SMS elotherm) |  | private | unknown | not_checked |  |  |
| American Superconductor Corp (AMSC) |  | Nasdaq:AMSC | unknown | drop | Peripheral, unproven for this application |  |
| ABB / Hitachi Energy |  | SIX:ABBN | unknown | drop |  |  |

### L5 Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China (`heavy-rare-earth-separation-ex-china`)

- Constraint: Only Lynas Malaysia (8 t Dy+Tb per quarter) operates; Energy Fuels, MP and Aclara Louisiana are under construction or planned; Serra Verde MREC needs a separator.
- Substitution: Recycled magnet swarf and end-of-life magnets give Dy/Tb oxide through a shorter hydrometallurgical route. Examples: USA Rare Earth at Wheat Ridge, MP Materials with Apple, and REalloys with the Saskatchewan Research Council. (Real but small. USAR made commercial-grade Dy oxide from swarf in July 2026, and the volume is limited by scrap availability. It still needs separation circuits.); Lower-Dy and Dy-free magnet designs: grain-boundary diffusion, Ce-substituted or ferrite motors, and induction or wound-rotor motors. (Cuts Dy/Tb per magnet. It does not remove demand for high-temperature defense, wind and EV grades.); Buying Dy/Tb from Chinese processors under export licences. (Available but subject to Chinese licensing and the January 2027 US sourcing rule.)
- Qualified makers: One commercial source (Lynas). Neo Silmet is ramping. No other non-Chinese source is qualified for magnet makers at scale.
- Concentration: Outside China only Lynas operates commercially (about 8 t of Dy+Tb per quarter, unverified), so there is effectively one source. Energy Fuels, Neo Silmet and USAR's recycling plant hold pilot or small lines. Everything else is a 2027-2028 project.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lynas Rare Earths | Australia (plant: Kuantan, Malaysia) | ASX:LYC | unknown | keep_flagged | Only confirmed commercial Dy/Tb separator outside China. |  |
| Energy Fuels Inc. | USA | NYSE American / TSX:UUUU | unknown | keep | Leading US heavy separation project. It has feed from Donald and the Base Resour | customer_investment US Office of Strategic Capital 2026-11-04 up to $725M |
| Carester SAS (Caremag) | France (Lacq) | private | unknown | not_checked | The largest planned ex-China Dy/Tb capacity on paper, with a 13.6% stake held by |  |
| Neo Performance Materials (Silmet) | Canada (plant: Sillamae, Estonia) | TSX:NEO | unknown | not_checked | Only European operating Dy/Tb separation line, small. |  |
| Solvay (La Rochelle) | France | Euronext Brussels:SOLB | unknown | not_checked | Established European separator with no confirmed heavy rare earth tonnage. |  |
| Iluka Resources | Australia | ASX:ILU | unknown | not_checked | A planned large non-Chinese integrated separator. |  |
| Aclara Resources | Canada (projects in Brazil, Chile, Louisiana) | TSX:ARA | unknown | not_checked | Developer, no commercial output yet. |  |
| Ucore Rare Metals (Louisiana SMC) | Canada (plant: Louisiana) | TSXV:UCU | unknown | not_checked | Small-cap developer. |  |
| MP Materials Corp. | USA | NYSE:MP | unknown | drop | Largest US separator, with a Department of War equity, price-floor and offtake p | customer_investment US Department of War 2026-11-06; supply_agreement Apple 2026-11-06 |
| USA Rare Earth, Inc. | USA | NASDAQ:USAR | unknown | drop | Integrating feed (Serra Verde), separation (planned and via Carester), metal and | supply_agreement US SIIE, LLC (US-backed buyer) 2026-04-20; other Carester SAS 2026-07-23 EUR 40M (~$45.3M) |
| REalloys Inc. | USA | NASDAQ:ALOY | unknown | drop | Early-stage US small cap. About [withheld] cash at quarter-end. | mou US Department of the Army 2026-11-13 |

### L5 Xenotime and monazite heavy mineral concentrate from mineral sands and hard rock (`heavy-ree-xenotime-sands-concentrate`)

- Constraint: Few producers; Iluka Eneabba, Northern Minerals Browns Range, Energy Fuels Donald/Toliara/Bahia not yet at scale (Donald planned 9,000 tpa concentrate).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Iluka Resources | Australia | ASX:ILU | unknown | not_checked |  |  |

### L5 Oxygen-free jet mills and classifiers (`jet-mill-classifier-systems`)

- Substitution: Ball or attritor milling in solvent (wet milling), used for some grades and bonded or SmCo powders (Lower throughput and more oxygen/contamination for sintered NdFeB; niche (hypothesis)); Hydrogen-based processes that skip fine milling (HPMS, hot-deformed routes) (Not mainstream; limited (hypothesis))

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hosokawa Micron Corp | Japan | TSE:6277 | unknown | not_checked |  |  |
| Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) |  | TSE:6277 | unknown | keep_flagged |  |  |
| Netzsch (Netzsch-Feinmahltechnik) |  | private | unknown | not_checked |  |  |
| Nippon Pneumatic Mfg. (NPK) |  | private | unknown | not_checked |  |  |
| Nisshin Engineering Inc |  | private | unknown | not_checked |  |  |
| Chinese magnet-equipment makers (names unverified) |  | unknown | unknown | not_checked |  |  |

### L5 Strip casters, hydrogen decrepitation and field presses (`magnet-field-presses-strip-casters`)

- Substitution: Buy Japanese or European equivalents (jet mills from Netzsch, Hosokawa; vacuum furnaces from ULVAC, Ipsen, SECO/WARWICK, PVA TePla) (Feasible but costlier and slower; ex-China strip casters and HD furnaces for NdFeB are poorly documented in my sources.); Outsource alloy flake and powder to an ex-China alloy maker (Less Common Metals, Energy Fuels, Evolution Metals) (Partial. USA Rare Earth says Less Common Metals strip cast feedstock is delayed, which hurt Stillwater production.); Bonded or hot-deformed magnets, which avoid the field-press sintering route (Lower performance; limited use in high-grade motors.)
- Qualified makers: Unknown.
- Concentration: Believed concentrated in Chinese builders; unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| NETZSCH (Netzsch-Feinmahltechnik) | Germany | private | unknown | not_checked |  |  |
| Suzhou Torin Drive | China | private | unknown | not_checked |  |  |
| ULVAC Inc | Japan | TSE:6728 | unknown | keep |  |  |
| Hosokawa Micron Corp | Japan | TSE:6277 | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | Poland | WSE:SWG | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged |  |  |
| USA Rare Earth, Inc. |  | NASDAQ:USAR | unknown | drop | Buyer, not a maker |  |
| Evolution Metals & Technologies Corp. |  | EMAT | unknown | drop | Buyer |  |

### L5 Vacuum furnace and strip caster builders (`magnet-furnace-makers-strip-caster`)

- Constraint: Only ULVAC order found; others unconfirmed (hypothesis).
- Substitution: Melt and ingot book-mould casting instead of strip casting (Lower magnet quality (alpha-iron, coarse grains). It is a legacy route and only acceptable for lower grades. Not feasible for high-grade magnets.); Melt-spinning (rapid quench ribbon) for bonded magnet powder (Different product (bonded or hot-deformed magnets). It uses similar vacuum melt-spin equipment but is not a drop-in alternative.); Buy alloy flake from China (Possible on price, but it removes the point of ex-China supply and is exposed to export controls.)
- Qualified makers: unknown
- Concentration: Few ex-China builders (ULVAC, Consarc, ALD, SECO/WARWICK-Retech, plus niche TAV and Centorr). Chinese builders are unnamed. Share data not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | Tokyo:6728 | unknown | keep | Named supplier in the search and the only builder with a stated 2026 order surge | purchase_order Energy Fuels (Korean Metals Plant) 2026-11-04 |
| Consarc Engineering (Inductotherm Group) | United States | private | unknown | not_checked | US builder; a VIM-SC unit was commissioned at Vulcan Elements' NC facility (trad | purchase_order Vulcan Elements 2025 |
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | unknown | keep_flagged | Named by the May 2026 industry analysis as a competitor. |  |
| SECO/WARWICK S.A. (Retech division) | Poland | Warsaw Stock Exchange:SWG | unknown | keep_flagged | Small listed vacuum-furnace maker with a rare-earth link, flagged as relevant fo |  |
| TAV Vacuum Furnaces | Italy | private | unknown | not_checked | Niche; likely sintering furnaces rather than strip casters. |  |
| Chinese VIM-SC builders (names not verified) | China | unknown | unknown | not_checked | Probably the largest volume, since China makes about 94% of magnets (IEA figure  |  |
| Centorr Vacuum Industries (AMETEK) | United States | NYSE:AME | unknown | drop | Niche. |  |

### L5 Magnet swarf and end-of-life magnet scrap (feed) (`magnet-swarf-recycling-feed`)

- Constraint: Small volumes today.
- Substitution: Primary mined and separated NdPr, Dy and Tb oxides (virgin feed) (Fully substitutable but it is exactly what recycling is meant to reduce. Outside China virgin supply is also constrained, so scrap is a complement, not a replacement.); Chinese-sourced recycled oxide or alloy bought on the open market (Available but exposed to the same export controls and not accepted for customers who need non-Chinese content.); Fewer rare earths per motor (less Dy or Tb, ferrite, induction or wound-rotor motors) (Cuts demand for scrap-derived metal too. Works for EVs where designers have shifted, but not for high-temperature defense and robot motors.)
- Qualified makers: At least 4 non-China public groups (MP Materials, USA Rare Earth, Mkango/Maginito and CoTec) and 3 private (Cyclic, Noveon, Ionic) are building or have started recycling. Only MP and USAR are confirmed from primary sources.
- Concentration: Scrap is concentrated in China, where most swarf arises and recycling capacity sits (86% in three provinces, per Argus). Outside China, the few recyclers and magnet makers with captive swarf are well placed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | Integrated miner, refiner and magnet maker, with its own scrap stream and a $500 | customer_investment Apple 2025-07-15 $500 million |
| USA Rare Earth, Inc. | US (also UK via Less Common Metals) | NASDAQ:USAR | unknown | keep | Magnet maker with captive swarf |  |
| Mkango Magnetic Materials (HyProMag, Maginito, Remloy) | UK, Germany, Canada | AIM and TSX-V:MKA | unknown | keep_flagged |  |  |
| Cyclic Materials | Canada, US | private | unknown | not_checked |  | supply_agreement Vacuumschmelze (VAC) |
| Noveon Magnetics | US (Texas) | private | unknown | not_checked |  |  |
| Chinese recyclers (Jiangxi, Jiangsu, Shandong) and magnet makers' recycling subsidiaries | China | unknown | unknown | not_checked |  |  |
| Ionic Rare Earths | UK, Belgium, Australia | ASX:IXR | unknown | keep_flagged |  |  |
| CoTec Holdings Corp. | Canada | TSX-V:CTH | unknown | drop |  |  |
| Heraeus Remloy (owned by Mkango's German subsidiary) | Germany | subsidiary | unknown | drop |  |  |

### L5 Mining fleet, leach pads, thickeners, filter presses and precipitation plant (`mining-hydrometallurgy-equipment-clay`)

- Constraint: Standard mineral processing equipment; permitting more limiting than equipment.
- Substitution: In-situ leaching (injecting solution into the clay without digging) cuts the need for trucks and heaps (Used for ionic clay in some places. Depends on the deposit geology and permits.); Alternative solid-liquid separation (centrifuges, belt filters) in place of filter presses (Feasible and widely used. Gives some flexibility between vendors.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Metso Corporation (Metso Outotec) | Finland | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |
| FLSmidth & Co | Denmark | Nasdaq Copenhagen:FLS | unknown | keep_flagged |  |  |
| Caterpillar Inc. | US | NYSE:CAT | unknown | drop | Large cap, one line only. |  |
| Kadant Inc. | US | NYSE:KAI | unknown | drop |  |  |
| Weir Group, Sandvik, Epiroc, Komatsu, Andritz |  | public | unknown | drop |  |  |

### L5 Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) (`mixer-settler-fabrication`)

- Constraint: Generic hydromet fabrication exists but specialist shops serving rare earth are not identified.
- Substitution: Pulsed-column or centrifugal contactors in place of mixer-settlers (Possible. Cameco piloted pulsed-column SX contactors as a mixer-settler replacement for uranium and kept mixer-settlers (6-K 2026-11-04). Ucore's RapidSX uses column-style stages. Both still need corrosion-resistant fabrication, so they replace the equipment type, not the fabrication skill.); Ion-exchange or chromatographic separation (e.g. membrane or resin) (Not proven at commercial rare-earth scale in sources reviewed.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Technip Energies (Krebs mixer-settlers) |  | Euronext Paris:TE | unknown | keep_flagged | Technology vendor. Not confirmed as a maker for a specific rare-earth plant. |  |
| Metso (VSF X solvent extraction plant) |  | Nasdaq Helsinki:METSO | unknown | keep_flagged | Large cap, one line. |  |
| De Dietrich Process Systems |  | private | unknown | not_checked |  |  |
| Chinese SX turnkey and equipment vendors (unnamed) | China | unknown | unknown | not_checked |  |  |
| Small Indian fabricators (e.g. Plastochem Fabrication India Pvt Ltd, Mumbai) | India | private | unknown | not_checked |  |  |
| Tenova (Techint group) |  | subsidiary | unknown | drop |  |  |

### L5 Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) (`organophosphorus-extractant-precursors`)

- Constraint: Hypothesis: extractant synthesis relies on Chinese phosphorus chemistry. No filing found.
- Substitution: Alternative extractants (Cyanex 572 or 801 instead of P507; D2EHPA; ionic-liquid or resin separation) (Possible at the extractant level but still organophosphorus, so the same precursor family applies. Switching changes circuit design.); Non-phosphorus extractants (naphthenic acid, amines such as N235, chelating resins, ion exchange/chromatography) (Naphthenic acid is a long-used older extractant for light rare earths; amines and resins are niche for heavy RE or low volume. Low feasibility for full-scale NdPr/Dy/Tb separation near term.); Precursor routes: POCl3 versus PCl3 versus P2O5 phosphorylation (Chemists have several routes to the same acidic esters, so precursor substitution is feasible; the practical limit is qualification, not chemistry.)
- Qualified makers: unknown
- Concentration: Finished extractants are concentrated in China (P507/D2EHPA; Rare Earth Exchanges estimates 50-90%, class hypothesis) with Syensqo (Cyanex) and Daihachi (PC88A) as the non-Chinese options. The upstream phosphorus chlorides and 2-ethylhexanol are broadly produced in Germany, the US, India, Japan, Israel as well as China, so the true chokepoint is the finished extractant, not these precursors.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ICL Group | Israel | NYSE/TASE:ICL | unknown | keep_flagged |  |  |
| LANXESS | Germany | XETRA:LXS | unknown | keep_flagged |  |  |
| Syensqo (Cyanex extractants; former Cytec/Solvay) | Belgium | Euronext Brussels:SYENS | unknown | keep_flagged |  |  |
| Italmatch Chemicals | Italy | private | unknown | not_checked |  |  |
| Chinese phosphorus chemical makers (Jiangsu Tianyuan Chemical, Henan Qingshuiwuan Technology, others) | China | unknown | unknown | not_checked |  |  |
| Daihachi Chemical Industry | Japan | unknown | unknown | not_checked |  |  |
| Perimeter Solutions, Inc. | United States | NYSE:PRM | unknown | drop |  |  |

### L5 Vacuum distillation and reduction furnaces with tantalum crucibles (`rare-earth-metal-vacuum-reduction-furnaces`)

- Constraint: Few suppliers and long lead times (hypothesis); same furnace makers serve magnet sintering lines.
- Substitution: Chinese-built furnaces (Shenyang and Xi'an vacuum metallurgy builders) (Used inside China; Western buyers rarely use them for defence-grade supply (hypothesis).); In-house built retorts at the metal makers (Plausible: the engine's map notes metal makers (LCM, Japanese niche makers) often build their own; unconfirmed.); Avoid Sm metal: Sm-Co made by calcium reduction-diffusion directly from oxide, or switch to NdFeB or ferrite magnets (Reduction-diffusion exists but is less common; NdFeB does not match Sm-Co above about 200 C.)
- Qualified makers: Unknown
- Concentration: Few builders (ULVAC, ALD/AMG, SECO/WARWICK Retech, Consarc, PVA TePla, Chinese builders); share unknown.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. |  | TSE:6728 | unknown | keep_flagged | Leading Japanese vacuum builder; Sm distillation specifically unconfirmed. |  |
| ALD Vacuum Technologies (AMG Engineering segment) |  | Euronext Amsterdam:AMG | unknown | keep_flagged |  | order backlog customers (unnamed) 2026-11 |
| SECO/WARWICK S.A. (incl. Retech Systems) |  | Warsaw Stock Exchange:SWG | unknown | keep_flagged |  | order backlog customers (unnamed) 2026-11 |
| Consarc Corporation (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| Shenyang Guangtai Vacuum Technology and other Chinese builders |  | unknown | unknown | not_checked |  |  |
| PVA TePla AG |  | Xetra:TPE | unknown | drop |  |  |

### L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes (`refractory-metal-crucibles-cathodes`)

- Content per parent: Unknown. Wear-part consumption per tonne of NdPr metal was not found.
- Substitution: Molybdenum for tungsten crucible/cathode (cheaper, lower melting point; Mo also Chinese-dominated) (Already used in some cell designs; sources describe Mo collecting crucibles to avoid carbon pickup.); Graphite crucible (used in Chinese cell designs), accepting more carbon in metal (Feasible for lower-grade metal; carbon contamination matters for magnet grade.); Consumable iron/nickel/cobalt cathode rods for alloy production (NdFe directly) (Proven in older processes for alloys; avoids W cathode for NdFe but not for pure metal.); Calciothermic reduction (no electrolysis cell) for Dy/Tb and some Nd (Already used for heavy REE metals; uses Ta/Mo crucibles instead.)
- Qualified makers: Unknown; no formal qualification regime found.
- Concentration: China dominates tungsten ore and powder and the cells themselves; Western W/Mo part makers are few (Plansee/GTP, Elmet). Graphite is more diversified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. | US | US exchange (SEC filer, exchange not confirmed):ELMT | unknown | keep_flagged | Main Western US-owned W/Mo powder-to-part maker; capacity expanding five-fold in | customer_investment US Department of War (DoW) 2026-11-09; supply_agreement Defense Logistics Agency 2026-11-09; other Masan High-Tech Materials 2026-09-23 |
| Plansee Group (Plansee SE; includes Global Tungsten & Powders, Towanda PA) | Austria / US | private | unknown | not_checked |  |  |
| Xiamen Tungsten Co. | China | SSE:600549 | unknown | keep_flagged |  |  |
| China Tungsten and Hightech Materials / Chongyi Zhangyuan Tungsten | China | SZSE:002378 | unknown | keep_flagged |  |  |
| Jinduicheng Molybdenum Group | China | SSE:601958 | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Masan High-Tech Materials (H.C. Starck Solutions) | Vietnam | public | unknown | drop |  |  |
| Almonty Industries | Canada/Korea/Spain | NASDAQ:ALM | unknown | drop |  |  |

### L5 SmCo vacuum induction melting and alloy making (`samarium-cobalt-alloy-melting`)

- Constraint: Not researched; equipment is vacuum induction melting and jet-mill furnaces.
- Substitution: NdFeB with dysprosium or terbium for high temperature (Partial. Works to about 200 C, but needs heavy rare earths, which are also China-controlled.); Alnico (aluminum-nickel-cobalt) (Works at high temperature but with much lower strength; Arnold makes it too.); Iron nitride or other rare-earth-free magnets (Not commercial at scale for 300 C+ uses.)
- Qualified makers: Unknown. One maker (Arnold) confirmed making SmCo magnets, none confirmed for in-house alloy melting.
- Concentration: Probably China-dominated on volume (hypothesis); outside China only a handful of makers (Arnold, VAC, EEC).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Arnold Magnetic Technologies (RECOMA SmCo) | US | NYSE:CODI | unknown | keep_flagged | Confirmed SmCo magnet maker; in-house alloy melting NOT confirmed. |  |
| Vacuumschmelze (VAC) | Germany | private | unknown | not_checked |  |  |
| Electron Energy Corporation | US | private | unknown | not_checked |  |  |
| Beijing Zhong Ke San Huan High-Tech | China | SZSE:000970 | unknown | keep_flagged |  |  |
| Ningbo Yunsheng | China | SSE:600366 | unknown | keep_flagged |  |  |
| Yantai Zhenghai Magnetic Material | China | SZSE:300224 | unknown | keep_flagged |  |  |
| Chengdu Galaxy Magnets | China | SZSE:300127 | unknown | keep_flagged |  |  |
| Daido Steel (Daido Electronics) | Japan | TSE:5471 | unknown | drop |  |  |

### L5 Mixer-settler banks and SX plant engineering (`sx-mixer-settler-equipment`)

- Constraint: Chinese engineering firms dominate SX plant know-how. Western supply is thin (hypothesis). The same node already exists in the aero-engines and gas-turbines chains.
- Substitution: Ion-exchange or chromatography separation (e.g. Ucore RapidSX uses column-style SX, SRC and others pilot variants) (Partial. Reduces footprint but is still SX/IX engineering; not proven at large heavy-rare-earth scale.); Reuse or conversion of existing copper/uranium SX plants (Energy Fuels reworked its existing uranium-mill SX circuits for NdPr) (Feasible where a mill exists; Energy Fuels states it commissioned modifications to existing SX circuits in 2024.)
- Qualified makers: Unknown

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Metso Corporation (Metso Outotec) |  | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |
| Hatch Ltd |  | private | unknown | not_checked |  |  |
| Chinese SX engineering firms and institutes (Baotou Research Institute of Rare Earths, GRINM, turnkey vendors; names unverified) |  | unknown | unknown | not_checked |  |  |

### L5 SX process design, pilot testing and commissioning engineers (`sx-process-design-pilot-know-how`)

- Constraint: Ex-China experience is thin and China restricts export of separation technology; Ucore and Aclara costs rose sharply during design.
- Substitution: Buy a licensed or turnkey process from an existing separator (e.g. Neo says it owns its own separation technology; Lynas or Solvay tolling) (Low to medium: tolling exists (USAR says it will rely on third parties until its own plant), but licensing from operators is limited and not independently confirmed.); Chinese process licensors and EPC contractors (Low and falling: China restricted export of separation technology (reported 2023); Western offtakers and DoD funding discourage it.); Alternative separation chemistries (ion exchange, chromatography, membrane, ionic-liquid, e.g. SRC, Ucore RapidSX, Phoenix Tailings)  (Medium: could shrink plant size but each still needs the same pilot-proving and trained staff; unproven at commercial scale.)
- Qualified makers: Unknown; about 3 to 4 operating ex-China separators plus a handful of engineering and pilot providers.
- Concentration: Few: SRC, Hatch, Orbital, in-house teams at Lynas, Solvay, Neo, MP. Qualitative only.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Saskatchewan Research Council (SRC) | Canada | state_owned | unknown | not_checked | Leading non-Chinese pilot and process-development lab; capacity unknown | other REalloys Inc. |
| Hatch Ltd | Canada | private | unknown | not_checked | Global employee-owned engineering firm; rare earths a small part of its work (no | other Ramaco Resources (NASDAQ:METC) |
| Orbital Engineering | United States | private | unknown | not_checked |  |  |
| Ucore Rare Metals | Canada | TSXV:UCU | unknown | keep_flagged | Developer, not a vendor of design services at scale |  |
| Aclara Resources | Canada | TSX:ARA | unknown | keep_flagged | Developer (in-house know-how) |  |
| Neo Performance Materials | Canada / Estonia (Silmet) | TSX:NEO | unknown | keep_flagged |  |  |
| Lynas Rare Earths | Australia / Malaysia | ASX:LYC | unknown | keep_flagged |  |  |
| MP Materials | United States | NYSE:MP | unknown | keep_flagged |  |  |
| Solvay (Syensqo rare earth unit) | France | Euronext Brussels:SOLB | unknown | keep_flagged |  |  |

### L5 Tantalum (crucibles, sheet) (`tantalum`)

- Constraint: Tantalum is already mapped as constrained in the jet-engine and gas-turbine chains; crucibles are consumables.
- Substitution: Tungsten, molybdenum or graphite/ceramic-lined crucibles (Partial. Graphite or oxide ceramics can contaminate rare-earth melts, and tungsten and molybdenum are harder to fabricate. Unconfirmed; this is from my knowledge only.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Global Advanced Metals (GAM) |  | private | unknown | not_checked |  |  |
| Taniobis GmbH (JX Advanced Metals) |  | TSE:5016 | unknown | keep_flagged |  |  |
| Ningxia Orient Tantalum Industry |  | SZSE:000962 | unknown | keep_flagged |  |  |

### L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (`vacuum-furnace-hot-zones`)

- Substitution: Switch between all-metal (molybdenum) and graphite hot zones (Feasible per furnace at design time but not a drop-in swap in an existing furnace; carbon pickup is a risk for some magnet grades.); Different heating method (induction or microwave sintering, or strip-cast plus rapid sintering routes) (Not commercial for NdFeB mass production; low feasibility to 2030.); Chinese-built furnaces and hot zones in place of Japanese or Western ones (Already dominant inside China; it matters for non-Chinese plants that want non-Chinese equipment.)
- Qualified makers: Unknown
- Concentration: Unknown; hot-zone parts are made by a few specialist graphite and refractory-metal firms (Japan, Germany, France, US, Austria), with furnace builders in Japan, Germany, Poland, the US and China. Unconfirmed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. (Elmet Technologies) |  | US exchange (listing venue not confirmed in the filing text I read):ELMT | unknown | keep_flagged | US-owned refractory-metal fabricator; supplier of molybdenum parts, not a furnac | offtake (tungsten) US Defense Logistics Agency 2026 2.0 billion USD |
| Toyo Tanso Co., Ltd. |  | Tokyo Stock Exchange:5310 | unknown | keep_flagged | Large isostatic graphite maker |  |
| Tokai Carbon Co., Ltd. |  | Tokyo Stock Exchange:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE |  | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. |  | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. |  | Tokyo Stock Exchange:4062 | unknown | keep_flagged |  |  |
| ULVAC, Inc. |  | Tokyo Stock Exchange:6728 | unknown | keep_flagged |  |  |
| AMG Critical Materials (ALD Vacuum Technologies) |  | Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. (Retech) |  | Warsaw Stock Exchange:SWG | unknown | keep_flagged |  |  |
| Plansee Group |  | private | unknown | not_checked |  |  |
| Schunk Carbon Technology / Schunk Xycarb |  | private | unknown | not_checked |  |  |

### L5 VIM crucible and refractory liners (`vim-crucibles-refractories-input`)

- Substitution: Different oxide (magnesia, spinel, zirconia, yttria-coated) or graphite/refractory-metal liners (Already how the market works; choice is set by alloy chemistry, so there is no wholesale substitute.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Morgan Advanced Materials |  | LSE:MGAM | unknown | keep_flagged |  |  |
| Vesuvius plc |  | LSE:VSVS | unknown | keep_flagged |  |  |
| Krosaki Harima Corp. |  | TSE:5352 | unknown | keep_flagged |  |  |
| Nippon Crucible Co. |  | TSE:5355 | unknown | keep_flagged |  |  |
| Almath Crucibles |  | private | unknown | not_checked |  |  |
| Minerals Technologies |  | NYSE:MTX | unknown | drop |  |  |
| AXT Inc (pBN crucibles) |  | NASDAQ:AXTI | unknown | drop |  |  |

### L6 Chinese strip caster and vacuum sintering furnace builders (`chinese-vim-sc-builders`)

- Constraint: Names not found in two searches.
- Substitution: Japanese, Korean and European furnace builders (ULVAC, ALD, SECO/WARWICK, Consarc, Ipsen, PVA TePla) (Proven. EMAT's 10-Q shows an ULVAC Korea purchase of VIM and continuous vacuum sintering furnaces. Costlier (press: Chinese about one third of Western price, unverified) and with longer lead times.)
- Qualified makers: Unknown
- Concentration: Unknown for Chinese builders; non-Chinese supply is a small pool (ULVAC, ALD, SECO/WARWICK, Consarc).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shenyang Guangtai Vacuum Technology (Guangtai Vacuum) | China | private | unknown | not_checked |  |  |
| Shenyang Weitai Technology | China | private | unknown | not_checked |  |  |
| ULVAC Korea (ULVAC Inc, TSE:6728) | Korea | subsidiary | unknown | drop |  | purchase agreement Evolution Metals & Technologies (EMAT) 2026-11-16 |

### L6 Collection, dismantling and sorting of end-of-life motors and drives (`end-of-life-magnet-collection-dismantling`)

- Constraint: The node's basis says collection is the Western bottleneck. Scrap is spread across many motors, and extracting and sorting magnets is labour-heavy. Not independently verified.
- Substitution: In-house magnet-factory swarf (grinding sludge and off-spec scrap), which avoids collection altogether (High but limited to a small share of magnet output (not quantified here); used by USA Rare Earth at Stillwater to feed Wheat Ridge.); Imported scrap or pre-processed magnet concentrate from Asia (Possible but exposed to export curbs; EU reportedly preparing to restrict magnet scrap exports.); Primary mined and separated rare earths in place of recycled feed (Feasible but this is what recycling aims to reduce; heavy rare earth supply outside China is thin.); Design-for-disassembly and product passports so magnets are labelled and removable (Early; EU policy proposal, not yet in force at scale.)
- Qualified makers: unknown
- Concentration: Fragmented and mostly unproven: collection sits with e-scrap recyclers such as ERI, while processors (Cyclic, HyProMag, MP, USA Rare Earth) are new and small relative to demand.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Cyclic Materials | Canada (Mesa, Arizona plant) | private | unknown | not_checked | Largest announced Western end-of-life magnet recovery operation by processing ca | supply_agreement ERI (Electronic Recyclers International) 2026-07 |
| HyProMag (JV of Mkango Rare Earths, CoTec Holdings, Maginito; Univ. of Birmingham technology) | UK (Birmingham); also Germany and US plans | private | unknown | not_checked | Hydrogen route needs magnet-rich feed, so depends on dismantled scrap |  |
| MP Materials Corp. |  | NYSE:MP | unknown | keep_flagged | Large cap; recycling is a small side line to mining and oxide revenue | supply_agreement Apple 2025 |
| Heraeus Remloy (Heraeus Group) | Germany (Bitterfeld) | private | unknown | not_checked |  |  |
| Ionic Technologies (subsidiary of Ionic Rare Earths) | UK (Belfast) | subsidiary | unknown | keep_flagged |  |  |
| ERI (Electronic Recyclers International) | USA | private | unknown | not_checked |  |  |
| Noveon Magnetics | USA (Texas) | private | unknown | not_checked |  |  |
| USA Rare Earth, Inc. |  | Nasdaq:USAR | unknown | drop | Own-swarf only |  |
| Evolution Metals & Technologies Corp. |  | Nasdaq:EMAT | unknown | drop | Prospective buyer, not a collector |  |
| REalloys Inc. |  | Nasdaq:ALOY | unknown | drop | Feed buyer |  |

### L6 Graphite and molybdenum hot zones, insulation and heating elements (`furnace-hot-zones-graphite-moly`)

- Substitution: All-metal (molybdenum or tungsten) hot zone instead of graphite, or the reverse (Technically established for both; the choice is set by the furnace design and cleanliness needs, so it is a design-time switch rather than a drop-in swap. Graphite is cheaper; all-metal is cleaner. Class: hypothesis.); Chinese isostatic graphite blocks instead of Japanese/European grades (Used widely inside China; acceptance for ex-China magnet plants unconfirmed. Class: hypothesis.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Mersen SA | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | United States | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Schunk Carbon Technology |  | private | unknown | not_checked |  |  |
| Plansee Group |  | private | unknown | not_checked |  |  |
| Fangda Carbon New Material Co. | China | SSE:600516 | unknown | drop |  |  |

### L6 Graphite hot zones and refractory crucibles for vacuum melting (`high-purity-graphite-furnace-hot-zones-magnet`)

- Constraint: Not checked; hypothesis only.
- Substitution: Ceramic crucibles (alumina, zirconia, yttria) or coated graphite; molybdenum or tungsten hot zones in all-metal furnaces (Partial; metal hot zones used for some sintering but costly; graphite remains standard (hypothesis))

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. |  | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. |  | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE |  | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. |  | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Schunk Carbon Technology / Xycarb |  | private | unknown | not_checked |  |  |
| Chinese isostatic graphite makers (e.g. Fangda Carbon 600516.SS, others) |  | unknown | unknown | not_checked |  |  |
| Entegris (POCO Graphite) |  | NASDAQ:ENTG | unknown | drop |  |  |

### L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment (`hydrogen-processing-hpms-equipment`)

- Constraint: Specialised, with few makers, but I found no lead-time data.
- Substitution: Long-loop recycling: acid dissolution and solvent-extraction separation of scrap to oxides (Feasible and used (e.g. by Cyclic Materials and others) but costlier and slower; HPMS keeps the magnet alloy intact.); Mechanical crushing and melting of scrap into alloy (Possible but loses the alloy quality, adds oxidation.)
- Qualified makers: 0 confirmed merchant equipment makers
- Concentration: Unknown; likely in-house builds by process owners plus a few bespoke furnace builders

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| HyProMag (Mkango/Maginito JV, Birmingham University technology) |  | private | unknown | not_checked |  |  |
| Noveon Magnetics |  | private | unknown | not_checked |  |  |
| USA Rare Earth, Inc. |  | NASDAQ:USAR | unknown | drop |  |  |
| MP Materials Corp. |  | NYSE:MP | unknown | drop |  |  |
| Centorr Vacuum Industries |  | subsidiary | unknown | drop |  |  |

### L6 Hydrogen sintering furnaces, swaging and rolling lines for W and Mo (`hydrogen-sintering-swaging-rolling-wm`)

- Constraint: Not researched; Elmet's five-fold powder expansion suggests demand for it.
- Substitution: Buy finished W/Mo cathodes and crucibles from existing producers (Plansee, GTP, Chinese makers) instead of building a line (High for new non-China rare-earth metal makers; this removes the need for the equipment node.); Hot isostatic pressing or vacuum sintering of W/Mo instead of hydrogen sintering (Possible for some shapes but not the standard route for long rod; hypothesis.); Non-tungsten cathodes (e.g. molybdenum, or graphite in some cell designs) (Partly feasible; tungsten is standard for NdPr cells per the parent record.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Plansee Group (in-house lines) |  | private | unknown | not_checked |  |  |
| Elmet Group (in-house lines) |  | private | unknown | not_checked |  |  |
| Chinese W/Mo furnace builders (names unconfirmed; e.g. Hunan and Luoyang specialists) | China | unknown | unknown | not_checked |  |  |
| SECO/WARWICK | Poland | Warsaw Stock Exchange:SWG | unknown | drop |  |  |
| Chugai Ro Co. | Japan | Tokyo Stock Exchange:1964 | unknown | drop |  |  |

### L6 Induction power supplies and furnace controls (`induction-power-supplies`)

- Substitution: Resistance or graphite heating (cannot melt and stir reactive alloys in a crucible as well) (Low for melting. Resistance heating is used in sintering and diffusion furnaces, not in strip-cast melting.)
- Qualified makers: 0 confirmed for rare-earth magnet melting
- Concentration: Unknown. I could not size shares.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings Corp (Ajax TOCCO Magnethermic) |  | NASDAQ:PKOH | unknown | keep |  |  |
| inTEST Corp (Ambrell) |  | NYSE American:INTT | unknown | keep |  |  |
| Inductotherm Group (incl. Consarc, ABP Induction, Inductoheat) |  | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | keep_flagged |  |  |
| Neturen Co., Ltd. |  | Tokyo Stock Exchange:5976 | unknown | keep_flagged |  |  |
| Electrotherm (India) Ltd |  | NSE:ELECTHERM | unknown | keep_flagged |  |  |

### L6 Fine-grain and extruded graphite blocks for anodes and cell linings (`isostatic-graphite-anodes-cell-lining`)

- Constraint: Graphite is already mapped in four chains and competes with semiconductor use; no rare-earth-specific constraint found.
- Substitution: Tungsten or molybdenum anodes or crucibles instead of graphite (Used only where graphite carbon contamination is unacceptable; far costlier and tungsten supply is Chinese-controlled (see parent).); Inert (oxygen-evolving) anodes in place of consumed graphite (Research stage for rare-earth cells; not confirmed in production.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | United States | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co., Ltd. | China | SSE:600516 | unknown | keep_flagged |  |  |
| Schunk Carbon Technology |  | private | unknown | not_checked |  |  |
| GrafTech International |  | NYSE:EAF | unknown | drop |  |  |

### L6 Recycled magnet swarf and end-of-life magnet oxide feed (`magnet-swarf-and-end-of-life-recycled-feed`)

- Constraint: Volumes are limited by scrap availability, not quantified.
- Substitution: Primary mined and separated Dy/Tb (ionic clay, Lynas Malaysia, Chinese supply) (Main alternative but scarce ex-China; recycling is a complement, not replacement); Grain-boundary diffusion and Dy/Tb-free magnet grades, ferrite or Ce-substituted magnets (Reduces heavy REE need per magnet; partial)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | keep_flagged | Sample-scale producer, qualification stage; plant not confirmed producing at com | strategic investment and IP access (separation, recycling) Carester 2026-07-23 |
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | Large cap; recycling is small and early | magnet supply plus recycling build-out Apple 2026-11-06 |
| Carester SAS (Caremag) | France | private | unknown | not_checked |  |  |
| Mkango Rare Earths (HyProMag, Remloy) via Crown PropTech Acquisitions merger | UK/Germany | private | unknown | not_checked |  |  |
| REEcycle / Hall Chadwick Acquisition Corp | US | Nasdaq (SPAC):HCAC | unknown | not_checked |  |  |
| Cyclic Materials | Canada | private | unknown | not_checked |  |  |
| REalloys Inc. / Saskatchewan Research Council | US/Canada | Nasdaq:ALOY | unknown | drop |  |  |
| Evolution Metals & Technologies Corp. | US | Nasdaq:EMAT | unknown | drop |  |  |

### L6 Molybdenum oxide and hydrogen-reduced Mo powder (`molybdenum-oxide-powder-rare-earth`)

- Constraint: China restricted some molybdenum exports in 2025 (cited in filings), but supply is broader than tungsten.
- Substitution: Tungsten crucibles and cups (already used in many cells) (Technically feasible and common, but tungsten supply and price are more constrained by China than moly.); Graphite or tantalum-lined crucibles (Graphite adds carbon to the metal; tantalum is costly. Partial substitutes only.)
- Qualified makers: Unknown
- Concentration: Not quantified. Oxide roasting is broad; high-purity powder is narrower (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. |  | US (SEC filer; exchange not confirmed):ELMT | unknown | keep_flagged | Powder and refractory-metal component maker, growing fast on defense and medical |  |
| Centerra Gold Inc. (Langeloth Metallurgical Facility, Molybdenum Business Unit) |  | TSX/NYSE (per its 40-F, exchange not independently checked):CGAU | unknown | keep_flagged | Oxide and pure MoO3 upgrader; Mo unit is a minor part of a gold-copper miner. |  |
| Jinduicheng Molybdenum Group |  | SSE:601958 | unknown | keep_flagged |  |  |
| Plansee Group |  | private | unknown | not_checked |  |  |
| Molymet (Molibdenos y Metales) |  | Santiago:MOLYMET | unknown | keep_flagged |  |  |
| CMOC Group |  | HKEX/SSE:3993.HK / 603993.SS | unknown | keep_flagged |  |  |
| Freeport-McMoRan |  | NYSE:FCX | unknown | keep_flagged |  |  |

### L6 Chinese strip caster, HD furnace and field press builders (unnamed) (`ndfeb-equipment-chinese-builders`)

- Constraint: Believed Chinese dominance plus MOFCOM export-control listing; not verified by named makers.
- Substitution: Japanese, Korean and European vendors: ULVAC (VIM, strip-casting, continuous sintering), Hosokawa Alpine and Netzsch (jet mills), ALD Vacuum and SECO/WARWICK (vacuum furnaces). (Proven and already used ex-China (ULVAC Korea contracts at Evolution Metals), but costlier. Capacity of these vendors to serve many new lines at once is unknown.); Buying second-hand or licensed Chinese lines before restrictions bite. (Possible but dependent on licences; status of the Chinese machinery restrictions as of December 2026 not confirmed.); Different processes (hot-deformed or bonded magnets, rare-earth-free magnets) (Use different equipment; limited volume and performance.)
- Qualified makers: Not found
- Concentration: Unverified. Hypothesis: Chinese vendors dominate by number of lines; ex-China only a few vendors (ULVAC, Hosokawa, Netzsch, ALD, SECO/WARWICK) are evidenced.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Suzhou Torin Drive | China | unknown | unknown | not_checked |  |  |
| ULVAC Korea (subsidiary of ULVAC, Inc.) | Korea | TSE:6728 | unknown | keep | Confirmed ex-China supplier of magnet lines to a US startup. | supply_agreement Evolution Metals & Technologies Corp. (EMAT) 2026-05-13 $3.8M outstanding at 2026-09-30 |
| Hosokawa Micron (Hosokawa Alpine jet mills) | Japan | TSE:6277 | unknown | keep_flagged |  |  |
| Netzsch (Netzsch Grinding and Dispersing) | Germany | private | unknown | not_checked |  |  |
| Shenyang Guangtai Vacuum Technology | China | unknown | unknown | not_checked |  |  |

### L6 Japanese and European vacuum furnace and jet mill builders (`ndfeb-ex-china-equipment-builders`)

- Constraint: Capacity and magnet-specific experience not verified.
- Substitution: Chinese-built equipment (Shenyang Guangtai Vacuum, others) (Technically proven and cheaper, with 1,000+ sets reportedly supplied globally, but excluded for plants that want China-free supply or face export or policy limits.); Retrofitting generic European vacuum heat-treatment or sintering furnaces for magnet use (Possible for sintering and diffusion steps; jet milling and low-oxygen handling are more specialised.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep | Described as leading maker of sintered magnet production machinery (customer pre | purchase_order Evolution Metals & Technologies (via ULVAC Korea) 2026-05-13 not disclosed; $3.8M commitment outstanding at 2026-09-30 |
| Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) | Japan/Germany | TSE:6277 | unknown | keep_flagged |  |  |
| NETZSCH Group (Netzsch-Feinmahltechnik) | Germany | private | unknown | not_checked |  |  |
| SECO/WARWICK S.A. (Retech division) | Poland/US | WSE (Warsaw):SWG | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Ipsen | Germany/US | private | unknown | not_checked |  |  |
| Consarc (Inductotherm) | US | private | unknown | not_checked |  |  |
| Shenyang Guangtai Vacuum Technology | China | private | unknown | not_checked |  |  |

### L6 Vacuum pumps, copper casting wheels, crucibles and induction power supplies (`ndfeb-furnace-vacuum-pumps-copper-wheels`)

- Constraint: Generic vacuum and induction components, shared with other chains.
- Substitution: Different pump brands or technologies (dry screw vs oil-sealed Roots) are interchangeable by design; alternative melting route (arc or non-strip-cast ingot casting) exists but gives lower magnet performance (High for pumps/power supplies; copper wheel has no practical substitute in strip casting)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco (Edwards Vacuum, Leybold) | Sweden | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown | keep_flagged | Large cap; vacuum is a division, magnet furnaces a tiny share of revenue |  |
| Ingersoll Rand Inc. | US | NYSE:IR | unknown | keep_flagged | Large cap; pump maker but no evidence it supplies magnet furnaces |  |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) | US | NASDAQ:PKOH | unknown | keep_flagged | Small-mid cap; induction is part of Engineered Products segment; rare-earth melt |  |
| ULVAC Inc. | Japan | Tokyo Stock Exchange:6728 | unknown | keep | Mid cap; furnace-level supplier, component split unknown. ULVAC order backlog no |  |
| Ebara Corporation | Japan | Tokyo Stock Exchange:6361 | unknown | keep_flagged |  |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) |  | private | unknown | not_checked |  |  |
| Inductotherm Group (incl. Consarc) |  | private | unknown | not_checked |  |  |
| inTEST Corp (Ambrell induction heating) | US | NYSE American:INTT | unknown | drop | Small cap; backlog growing but not attributable to magnet-furnace demand; market |  |

### L6 Phosphine and olefin-derived phosphinic/phosphonic intermediates (`phosphine-alkylation-intermediates`)

- Constraint: Cyanex-type routes depend on phosphine handling and hazardous synthesis; makers not confirmed.
- Substitution: Phosphorus-chloride/alcohol route extractants (P507, PC88A, D2EHPA) that avoid phosphine (Established, used mainly in China. Circuit redesign needed to switch; separation performance differs for heavy rare earths.); Amine, naphthenic acid or ion-exchange separations (Partial; weaker for heavy rare earths.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Syensqo (Cyanex extractants, ex-Cytec/Solvay) |  | Euronext Brussels:SYENS | unknown | keep_flagged |  |  |
| Jiangsu Nata Opto-electronic Material |  | SZSE ChiNext:300346 | unknown | drop |  |  |
| Entegris |  | Nasdaq:ENTG | unknown | drop |  |  |

### L6 Continuous pilot and demonstration SX plants (testing facilities) (`pilot-demo-plants-sx`)

- Constraint: SRC Saskatoon, Aclara Virginia Tech demo, Hatch-designed Ramaco pilot; no capacity data found
- Substitution: Bench-scale batch testing plus toll testing at an existing plant (SRC, Lynas, Neo Silmet, MP Materials) (Partial. Cheaper and faster but lenders usually want continuous runs; REalloys uses SRC arrangements.); Skip the pilot and copy an operating plant flowsheet (Low for new ore types; feed impurities differ.)
- Qualified makers: At least 5-6 operating or planned in the US and Canada (hypothesis).
- Concentration: Highly fragmented and project-specific; each developer runs its own pilot. The gate is process know-how concentrated in SRC, Hatch, Orbital and a few operators.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aclara Resources | Canada | TSX:ARA | unknown | keep_flagged |  |  |
| Ucore Rare Metals | Canada | TSXV:UCU | unknown | keep_flagged |  | funding agreement US Department of War (DoD) 2026-05 |
| Energy Fuels Inc. |  | NYSE American / TSX:UUUU | unknown | keep_flagged |  |  |
| USA Rare Earth, Inc. |  | Nasdaq:USAR | unknown | keep_flagged |  |  |
| Rare Element Resources Ltd |  | OTC:REEMF | unknown | keep_flagged |  |  |
| Neo Performance Materials Inc. |  | TSX:NEO | unknown | keep_flagged |  |  |
| Saskatchewan Research Council (Rare Earth Processing Facility, Saskatoon) |  | state_owned | unknown | not_checked |  |  |
| Hatch Ltd |  | private | unknown | not_checked |  |  |
| Orbital Engineering, Inc. |  | private | unknown | not_checked |  |  |
| Momentum Technologies |  | private | unknown | not_checked |  |  |
| Rainbow Rare Earths Ltd |  | LSE (AIM):RBW | unknown | keep_flagged |  |  |
| Ramaco Resources, Inc. |  | Nasdaq:METC | unknown | drop |  |  |

### L6 Acid leaching, solvent-extraction circuits and reagents for long-loop recycling (`recycling-hydromet-reagents-equipment`)

- Constraint: Shares equipment and reagents with primary rare-earth separation, which the engine already maps as constrained
- Substitution: Short-loop recycling (hydrogen decrepitation of magnets to reusable alloy powder, e.g. HyProMag/Mkango) (Feasible for clean, known-composition scrap and cheaper; cannot handle mixed or oxidised swarf, so long-loop is still needed for the rest.); Sending scrap to existing primary separators (MP Materials, Lynas, Solvay, Neo Silmet, Chinese separators) (Feasible and already how some scrap is processed; this is the same equipment, so it is a use of existing capacity rather than a substitute.); Chromatographic/ion-exchange separation (ReElement) instead of solvent extraction (Claimed to need smaller footprint; commercial-scale evidence not verified.)
- Qualified makers: 0 confirmed producing ex-China at commercial scale; 3 under construction or demonstration (Carester, REEcycle, MP Materials line)
- Concentration: Unknown. Outside China essentially no verified commercial-scale producers yet; China likely holds nearly all operating capacity (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. | US | NYSE:MP | unknown | keep_flagged | Large cap, one line only; recycling is planned/early, not yet a producing line | development, manufacture and supply of magnets plus scaled recycling at Mountain Pass Apple 2026-11-06 |
| Carester SAS (Caremag) | France | private | unknown | not_checked | Planned, not producing | right to purchase a portion of Caremag oxide output; Carester access to USAR feed from Serra Verde and Round Top USA Rare Earth / LCM Europe 2026-07-23 |
| REEcycle (merging with Hall Chadwick Acquisition Corp) | US | Nasdaq:HCAC | unknown | not_checked | Pre-commercial |  |
| Mkango Rare Earths (HyProMag, Maginito, Heraeus Remloy) | UK/Germany/Poland | private | unknown | not_checked | Planned/short-loop; not confirmed maker of this part |  |
| Cyclic Materials | Canada | private | unknown | not_checked | Unverified |  |
| Ionic Rare Earths | UK/Australia | ASX:IXR | unknown | keep_flagged | Unverified |  |
| Energy Fuels Inc. | US | NYSE American / TSX:UUUU | unknown | drop | Primary separator; recycling of magnets not confirmed |  |
| American Resources Corp (ReElement Technologies) | US | Nasdaq:AREC | unknown | drop | Minority interest; maker status unconfirmed |  |

### L6 Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid (`ree-solvent-extraction-equipment-extractants`)

- Constraint: Hypothesis from my own knowledge, not sourced in this pass. Same input appears as a constrained node in the cooling, aero-engines and gas-turbines chains.
- Substitution: Ucore RapidSX (compact high-speed SX) instead of conventional mixer-settlers (Early: first commercial-scale module not yet commissioned (reported H1-2027).); Ion-exchange, chromatographic or membrane separation (Pilot scale only; not confirmed in this pass.); Alternative extractants (P507 vs Cyanex 572/801 vs D2EHPA) (Possible per feed but needs re-engineering of stages.)
- Qualified makers: Unknown
- Concentration: Unconfirmed; China believed dominant (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Syensqo (Cyanex extractants, ex Cytec/Solvay) |  | Euronext Brussels:SYENS | unknown | keep_flagged |  |  |
| Daihachi Chemical Industry (PC88A) | Japan | private | unknown | not_checked |  |  |
| Luoyang Zhongda Chemical | China | unknown | unknown | not_checked |  |  |
| Chinese extractant producers and mixer-settler fabricators (GRINM, Baotou Research Institute and others) | China | unknown | unknown | not_checked |  |  |
| Ucore Rare Metals (RapidSX technology) | Canada | TSXV:UCU | unknown | drop |  | funding agreement US Army Contracting Command-Orlando (DoD)  US$22.4M modified plus US$18.4M Phase 2 |

### L6 Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) (`reo-metallization-furnaces`)

- Constraint: Not researched in this pass.
- Substitution: Buy Dy/Tb metal or Dy/Tb-bearing alloy from Chinese smelters under export licences (Available today but subject to Chinese licensing and the January 2027 US sourcing rule (per the parent map record).); Use oxide or fluoride directly in grain-boundary diffusion or in-house reduction (Some magnet makers do this in-house, notably Chinese ones; this reduces dependence on merchant metal.); Lower-Dy and Dy-free magnet designs (Cuts but does not remove Dy/Tb demand for high-temperature grades.)
- Qualified makers: Unknown. One non-Chinese producer of Dy/Tb metal confirmed today (Energy Fuels' Korean Metals Plant).
- Concentration: China dominates by hypothesis; ex-China, one confirmed Dy/Tb metal maker.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) | South Korea (plant); US (parent) | NYSE American / TSX:UUUU | unknown | not_checked | Only non-Chinese Dy/Tb metal maker confirmed producing today |  |
| REalloys Inc. (PMTCM, Euclid, Ohio) | US | Nasdaq:ALOY | unknown | keep | Small producer; Dy/Tb metal not confirmed | supply contract Defense Logistics Agency 2026-03-02; right of first offer on facility output U.S. Army; processing arrangement (Dy/Tb metallization pilot, comme |
| Less Common Metals Ltd (UK) | United Kingdom | Nasdaq:USAR | unknown | keep_flagged | Established merchant metal and alloy maker |  |
| Chinese metal smelters (China Northern Rare Earth SSE:600111, Shenghe SSE:600392, Xiamen Tungsten SSE:600549, China Rare Earth Resources SZSE:000831, Ganzhou and Baotou smelters) | China | public | unknown | keep_flagged |  |  |
| Neo Performance Materials |  | TSX:NEO | unknown | drop |  |  |

### L6 Tungsten APT and high-purity tungsten powder (`tungsten-apt-powder-rare-earth`)

- Constraint: China export licensing since Feb 2025, 15 licensed exporters 2026-27; Rotterdam APT reported about 3.7x Chinese price in Oct 2026 (trade press, hypothesis).
- Substitution: Molybdenum crucibles/cathodes (Already used in some cell designs; Mo is also Chinese-dominated); Graphite crucible (Feasible for lower grade metal, carbon pickup); Tungsten scrap/recycled carbide as feed (Kennametal uses scrap carbide and ore to make oxide (verified in 10-K); partial)
- Qualified makers: unknown
- Concentration: China about 80% of tungsten supply (Almonty MD&A)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. |  | US (listing venue not confirmed in filing quotes):ELMT | unknown | keep_flagged | Only US-owned vertically integrated W/Mo products maker (company claim) | equity investment, concentrate supply, prepayment facility, Springer APT JV Blue Moon Metals 2026-09-11; 4.99% share purchase plus offtake of concentrate and bl |
| Global Tungsten & Powders (Plansee Group) |  | private | unknown | not_checked |  |  |
| Xiamen Tungsten Co. |  | SSE:600549 | unknown | keep_flagged |  |  |
| China Tungsten and Hightech Materials (Chongyi Zhangyuan Tungsten) |  | SZSE:000657 (parent) / 002378 (Zhangyuan) | unknown | keep_flagged |  |  |
| A.L.M.T. Corp. |  | subsidiary | unknown | keep_flagged |  |  |
| Masan High-Tech Materials (H.C. Starck Solutions) |  | HOSE/UPCoM Vietnam:MSR | unknown | keep_flagged |  |  |
| Kennametal Inc. |  | NYSE:KMT | unknown | drop |  |  |
| Almonty Industries Inc. |  | NASDAQ (engine record):ALM | unknown | drop |  | offtake, 90% of Sangdong Phase I Global Tungsten & Powders 2026-07-15 4,410,000 MTU total, min 210,000 MTU/yr, about 490M USD per year at current APT price |
| Blue Moon Metals / Guardian Metal Resources |  | public | unknown | drop |  |  |

### L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters (`vacuum-pumping-chambers-strip-caster`)

- Constraint: No evidence of shortage found. Hypothesis: shared with aero-engine melt furnaces.
- Substitution: Melt spinning (rapid quench) or atomisation to make powder instead of strip casting for sintered magnets (Low for sintered NdFeB: strip casting is the standard route; melt-spun powder is used for bonded magnets and is also vacuum or inert-gas based, so it does not avoid vacuum vessels. Hypothesis.); Reduction-diffusion or other direct powder routes (HyProMag-style hydrogen processing of scrap, or direct alloying) (Niche; recycling routes bypass strip casting for part of the feed. Hypothesis.); Substituting pump brands (any of Atlas Copco/Leybold/Edwards, Busch/Pfeiffer, Ebara, ULVAC, Chinese makers) (High. Pump trains are largely interchangeable between vendors; furnace builders qualify more than one.)
- Qualified makers: Unknown for pumps; a handful (4-5) of non-Chinese strip-caster builders appear qualified by magnet makers (hypothesis).
- Concentration: Integrated strip-caster supply outside China appears concentrated in four or five builders (ULVAC, Consarc, ALD, SECO/WARWICK) with Chinese builders supplying domestic makers. Pumps are not concentrated in the same way: a global oligopoly of Atlas Copco, Busch/Pfeiffer, Ebara, ULVAC and Chinese makers, all interchangeable. Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. (rare-earth magnet vacuum melting/strip casting furnaces; ULVAC Korea, ULVAC China subsidiaries) | Japan | TSE:6728 | unknown | keep | Leading supplier of integrated rare-earth magnet production lines outside China, | purchase_order Evolution Metals & Technologies Corp. (Nasdaq: EMAT) 2026-05-14 unknown |
| Atlas Copco (Edwards Vacuum, Leybold) | Sweden | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown | keep_flagged | One of the top global vacuum pump groups (hypothesis) |  |
| Pfeiffer Vacuum Technology (Busch Group) | Germany | private | unknown | not_checked |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged |  |  |
| Consarc Corporation (Inductotherm Group) | United States | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG | unknown | keep_flagged |  |  |
| Shenyang Guangtai Vacuum Technology | China | unknown | unknown | not_checked |  |  |

### L6 High-vacuum pumps and hydrogen-safe systems (`vacuum-pumping-systems-melt`)

- Substitution: Oil-sealed rotary vane plus diffusion pumps instead of dry pumps (Works and is cheaper, but risks oil contamination of rare-earth powder and is a hydrogen fire risk. Still used in some Chinese furnaces.); Chinese-made pumps (e.g. Kyky, Beijing Zhongke Keyi and similar, unverified) (Used in China. Western government-backed buyers may avoid them. Not verified in this pass.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco AB (Edwards Vacuum, Leybold) |  | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown | keep_flagged | Largest Western vacuum supplier. Magnet-grade product is not separately confirme |  |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) |  | NYSE:IR | unknown | keep_flagged | General industrial vacuum. High-vacuum or hydrogen-safe magnet use is not confir |  |
| Agilent Technologies (Varian vacuum) |  | NYSE:A | unknown | keep_flagged | Small part of Agilent. Use in magnet furnaces is not confirmed. |  |
| ULVAC Inc. |  | TSE:6728 | unknown | keep | Both pump maker and furnace builder. Backlog not found. |  |
| Ebara Corporation (incl. Osaka Vacuum) |  | TSE:6361 | unknown | keep_flagged | Magnet use is not confirmed. |  |
| Shimadzu Corporation |  | TSE:7701 | unknown | keep_flagged | Small part of Shimadzu. Magnet use is not confirmed. |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) |  | private | unknown | not_checked | Private, so no backlog to check. Pfeiffer may still have a minority listing in F |  |
| IDEX Corp (Gast) |  | NYSE:IEX | unknown | drop | Probably not a relevant maker for furnaces. |  |

### L6 Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) (`yellow-phosphorus-chlorides`)

- Constraint: Elemental phosphorus is Chinese-dominated (hypothesis) but non-Chinese PCl3/POCl3 trade exists (OEC 2023 snippet: Germany, US, Japan, India, Poland). No shortage evidence.
- Substitution: Phosphorylation via P2O5 or phosphoric acid (thermal or purified wet-process) instead of PCl3/POCl3 (Possible for some esters (D2EHPA is classically made from P2O5), but P2O5 itself comes from yellow phosphorus; so substitution does not escape the phosphorus root.); Wet-process phosphoric acid based routes (Limited; purity is insufficient for most organophosphorus intermediates without extra purification.); Non-phosphorus extractants (naphthenic acid, amines) or ion exchange (Low near term for full-scale NdPr/Dy/Tb separation.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ICL Group Ltd | Israel | NYSE and TASE:ICL | unknown | keep_flagged | Large cap; converter of P4, product-level makes of chlorides unconfirmed |  |
| Hubei Xingfa Chemicals Group | China | SSE:600141 | unknown | keep_flagged |  |  |
| Yunnan Yuntianhua Co | China | SSE:600096 | unknown | keep_flagged |  |  |
| Sichuan Chuanheng Phosphorus Chemical (Chuanheng Co) | China | SZSE:002895 | unknown | keep_flagged |  |  |
| Zhejiang Xin'an Chemical Industrial Group | China | SSE:600596 | unknown | keep_flagged |  |  |
| LANXESS | Germany | XETRA:LXS | unknown | keep_flagged |  |  |
| Italmatch Chemicals |  | private | unknown | not_checked |  |  |
| Taixing Shenlong Chemical and Fu Tong Chemical (China) | China | unknown | unknown | not_checked |  |  |

### L7 Hydrogen decrepitation and demagnetising furnaces for scrap (`demagnetisation-hydrogen-processing-furnaces`)

- Constraint: Same equipment class as magnet-making hydrogen furnaces; no lead-time evidence found.
- Substitution: Chemical or hydrometallurgical recycling that dissolves magnets in acid (e.g. Cyclic Materials, Solvay, others), skipping HD (Feasible and commercial in places, but gives oxides rather than ready-to-sinter powder; different cost and product.); Mechanical crushing/milling of demagnetised magnets under inert gas (Possible but needs fully demagnetised pieces and gives oxidation-prone powder; HD is the preferred route for sintered magnets.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| HyProMag (Mkango Rare Earths / CoTec JV; HPMS process from Univ. of Birmingham) |  | private | unknown | not_checked |  |  |
| MP Materials Corp. |  | NYSE:MP | unknown | drop |  |  |
| USA Rare Earth, Inc. |  | Nasdaq:USAR | unknown | drop |  |  |

### L7 Dry, oil-sealed and Roots vacuum pump trains (`dry-roots-vacuum-pump-trains`)

- Constraint: No shortage evidence found; multiple interchangeable vendors; fab demand is larger and cyclical. Hypothesis.
- Substitution: Oil-sealed rotary-vane instead of dry pumps, or liquid-ring and diffusion pumps for sintering (High: interchangeable among vendors and technologies for most duties; dry pumps preferred for cleanliness and powder contamination.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco AB (Edwards Vacuum, Leybold) | Sweden | Nasdaq Stockholm:ATCO-A / ATCO-B | unknown | keep_flagged |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged |  |  |
| ULVAC Inc | Japan | TSE:6728 | unknown | keep_flagged |  |  |
| Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) | US | NYSE:IR | unknown | keep_flagged | Large cap, one line only; no backlog figure retrieved. |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) | Germany | private | unknown | not_checked |  |  |
| Kashiyama Industries | Japan | private | unknown | not_checked |  |  |
| Agilent Technologies (Varian vacuum) | US | NYSE:A | unknown | drop |  |  |
| IDEX Corp (Gast) | US | NYSE:IEX | unknown | drop | Not a maker of this product at furnace scale. |  |
| Hanbell Precise Machinery | Taiwan | TWSE:8478 | unknown | drop |  |  |

### L7 EV motor and wind-generator decommissioning and take-back logistics (`eol-motor-wind-ev-takeback`)

- Constraint: Large streams arrive late (EU projections to 2030); not yet an organised supply. Hypothesis.
- Substitution: Mine-derived primary NdPr oxide and metal (Primary supply is far larger today; recycling is a complement, not a replacement, until the 2030s); Post-industrial swarf and production scrap (already available, cleaner) (High; this is where early recyclers actually get feed, e.g. the 10-year Cyclic and Vacuumschmelze deal for magnet production byproducts)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MP Materials Corp. |  | NYSE:MP | unknown | keep_flagged | Large cap, one line; no backlog figure found in the 10-K or 10-Q text searched. |  |
| Mkango Resources Ltd (HyProMag) |  | AIM/TSXV (hypothesis):MKA | unknown | keep_flagged |  | feedstock pre-processing spoke sites SC and NV Intelligent Lifecycle Solutions (ILS) |
| American Resources Corp (ReElement Technologies) |  | Nasdaq:AREC | unknown | keep_flagged |  |  |
| Cyclic Materials |  | private | unknown | not_checked |  | 10-year recycling of magnet production byproducts (Sumter, SC) Vacuumschmelze (VAC) |
| Intelligent Lifecycle Solutions (ILS) |  | private | unknown | not_checked |  |  |
| Evolution Metals & Technologies Corp. |  | Nasdaq:EMAT | unknown | drop |  |  |

### L7 E-scrap and hard-drive shredding and pre-sorting networks (`ewaste-hdd-shredding-presorting`)

- Constraint: Processors (EMAT 10-K) and Cyclic (ERI deal) depend on third-party e-scrap recyclers; collection described as bottleneck in trade press (hypothesis).
- Substitution: Direct take-back or dismantling by magnet recyclers (HyProMag/Cyclic's own sourcing, manual or robotic hard-drive disassembly) (Partly feasible; Cyclic sources drives, motors, robots and drones directly, but still partners with ERI for volume.); Swarf from magnet factories instead of end-of-life scrap (Feasible and larger near term, but separate feed (see magnet-swarf-recycling-feed).)
- Qualified makers: 0 confirmed with verified evidence; 2 (ERI, Sims SLS) medium via press/web snippets; 3 listed filers low-confidence (ITAD/e-scrap confirmed, magnet stream not)
- Concentration: ITAD market led by a few operators (ERI, Sims, Iron Mountain, Ingram Micro, Sage per HPE 10-K); share data not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ERI (Electronic Recyclers International) | US | private | unknown | not_checked | Largest US ITAD/e-scrap network with a named rare-earth partnership; magnet tonn | supply/processing partnership plus ERI investment Cyclic Materials 2026-07-21 |
| Sims Lifecycle Services (division of Sims Limited) | Australia/US | ASX:SGM | unknown | not_checked | Listed ITAD operator with the clearest listed link to hard-drive magnet pre-sort |  |
| Iron Mountain Inc (Asset Lifecycle Management) | US | NYSE:IRM | unknown | not_checked | Large cap, one line; hard-drive magnet stream not confirmed. |  |
| Envela Corp (ECHG / DGSE, commercial segment) | US | NYSE American:ELA | unknown | drop | Small US listed e-scrap processor; no evidence it pre-sorts magnet fractions. Li |  |
| Sibanye-Stillwater (Reldan e-scrap recycling) | South Africa/US | NYSE ADR / JSE:SBSW | unknown | drop | Excluded in practice as maker of magnet fraction; precious-metals e-scrap only. |  |

### L7 Induction power supplies, PLC controls and oxygen/dew-point sensors (`furnace-controls-power-supplies`)

- Constraint: Not researched.
- Substitution: Furnace builders make their own induction supplies. Any major PLC brand can be swapped in. (High. The parts are standardised and multi-sourced, so substitution is mostly an engineering and requalification effort.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| inTEST Corp (Ambrell induction heating division) |  | NYSE American:INTT | unknown | keep_flagged | Small-cap induction heating specialist. Not confirmed as a supplier to magnet pl |  |
| Park-Ohio Holdings (Ajax Tocco Magnethermic) |  | NASDAQ:PKOH | unknown | keep_flagged | Mid-size diversified industrial; induction is a part of its business. |  |
| Neturen Co., Ltd. |  | TSE:5976 | unknown | keep_flagged |  |  |
| Inductotherm Group / Consarc |  | private | unknown | not_checked |  |  |
| Ultraflex Power Technologies |  | private | unknown | not_checked |  |  |
| Rockwell Automation |  | NYSE:ROK | unknown | drop | Large cap; one line only. Supply to magnet lines is not confirmed. |  |
| Tungray Technologies | Singapore | Nasdaq:TRSG | unknown | drop | Micro-cap. It is a weak candidate and not a confirmed maker of this part. No mar |  |
| Vaisala |  | Nasdaq Helsinki:VAIAS | unknown | drop |  |  |

### L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces (`high-purity-graphite-moly-hot-zones-magnet-furnaces`)

- Constraint: Shared with other vacuum furnace chains; no magnet-specific shortage evidence found.
- Substitution: Graphite versus molybdenum hot zone (Both used today; moly is cleaner and costlier, graphite cheaper and more common. Choice is set by the furnace design, so one can substitute for the other only by changing the furnace.); Chinese-made graphite and moly parts (Technically workable and cheaper, but excluded where plants require China-free supply.)
- Qualified makers: Unknown
- Concentration: Unknown for magnet hot zones; isostatic graphite is concentrated among Japanese, German, US and Chinese makers (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged | Leading isostatic graphite maker. | supply order (nuclear graphite) X Energy  [withheld] order cited by aggregator |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged | Major special-graphite maker. |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. (includes Calcarb felt) | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co. | China | SSE:600516 | unknown | keep_flagged |  |  |
| Plansee Group (incl. Global Tungsten & Powders) | Austria | private | unknown | not_checked |  |  |
| Elmet Group Co. | US | ELMT | unknown | not_checked |  |  |
| Schunk Carbon Technology | Germany | private | unknown | not_checked |  |  |
| A.L.M.T. Corp. | Japan | subsidiary | unknown | drop |  |  |

### L7 Medium-frequency induction power supplies and crucibles for rare-earth melting (`induction-power-supplies-melt`)

- Constraint: Not researched; shared with superalloy VIM furnaces (Inductotherm/Consarc, Ajax Tocco, others) as hypothesis.
- Substitution: Other melting routes (arc or resistance melting) or buying finished alloy from Chinese alloy makers (Low for new Western plants that want their own alloy; buying alloy is the practical route.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC Korea, Ltd. (ULVAC Inc.) |  | TSE:6728 | unknown | keep |  | equipment supply, 8 contracts Evolution Metals & Technologies Corp (EMAT) 2026-05-13 |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) |  | NASDAQ:PKOH | unknown | keep |  |  |
| inTEST Corp (Ambrell) |  | NYSE American:INTT | unknown | keep_flagged |  |  |
| Inductotherm Group / Consarc |  | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | keep_flagged |  |  |

### L7 Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) (`magnet-identification-sorting-tech`)

- Constraint: Magnets are unlabelled and mix of alloys unknown; separator makers are established and diversified.
- Substitution: Manual dismantling and hand sorting (Works today and is the current default for end-of-life magnets, but labour-heavy and slow.); Skip sorting: whole-scrap hydrogen processing (HPMS) or shredding with downstream chemical separation (Feasible for swarf and some mixed feed, lowers need for alloy ID but gives mixed-grade output.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hitachi High-Tech (Hitachi analytical XRF; also Hitachi magnet-extraction machines) | Japan | subsidiary | unknown | not_checked |  |  |
| Steinert GmbH | Germany | private | unknown | not_checked |  |  |
| Eriez Manufacturing | US | private | unknown | not_checked |  |  |
| Bunting Magnetics | US | private | unknown | not_checked |  |  |
| Sesotec / Redwave / Pellenc ST | Germany/Austria/France | private | unknown | not_checked |  |  |
| Cyclic Materials; HyProMag (Mkango-linked); AMP Robotics | Canada/UK/US | private | unknown | not_checked |  |  |
| Tomra Systems ASA (Tomra Recycling/Mining) | Norway | Euronext Oslo:TOM | unknown | drop |  |  |
| Metso Corporation | Finland | Nasdaq Helsinki:METSO | unknown | drop |  |  |
| Thermo Fisher Scientific | US | NYSE:TMO | unknown | drop |  |  |
| Bruker Corporation | US | NASDAQ:BRKR | unknown | drop |  |  |
| Rigaku Holdings | Japan | TSE:268A | unknown | drop |  |  |

### L7 Custom vacuum chamber fabrication and engineering capacity (`magnet-line-fabrication-capacity`)

- Constraint: Furnace builders are few and custom-build; capacity not published.
- Substitution: Buy furnaces from Chinese builders such as Shenyang Guangtai (Technically feasible but conflicts with the goal of a non-China supply chain, and export or sanction exposure applies. Class: hypothesis, per trade-press note on the map record.); Use another furnace maker with adjacent experience (for example Centorr, Solar Manufacturing, TAV, or in-house builds) (Possible for sintering; magnet-specific process experience is thinner. Hypothesis.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep_flagged | Likely the main non-China full-line supplier. Not confirmed by a primary source  |  |
| SECO/WARWICK S.A. (incl. Retech) | Poland | WSE (Warsaw):SWG | unknown | keep_flagged | Listed in Warsaw, small or mid-size, probably overlooked by US investors. Backlo |  |
| ALD Vacuum Technologies GmbH | Germany | Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged |  |  |
| Ipsen International | Germany/US | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | subsidiary | unknown | keep_flagged |  |  |
| Shenyang Guangtai Vacuum Technology | China | private | unknown | not_checked |  |  |

### L7 Medium-frequency induction power supplies (`mf-induction-power-supplies`)

- Constraint: Mapped in cooling and gas-turbine chains; not checked here.
- Substitution: Resistance or graphite heating instead of induction (Poor for strip casting: induction gives stirring and fast melting of large charges. Hypothesis, not sourced.); Another vendor's induction supply, including Chinese supplies (Likely feasible given many makers (Chinese casters already use domestic units). Hypothesis.)
- Qualified makers: Unknown. No qualified-supplier list for rare-earth casters found.
- Concentration: Not quantified. Qualitatively fragmented: several Western and Japanese makers plus many Chinese ones. Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | US | NASDAQ:PKOH | unknown | keep_flagged |  |  |
| inTEST Corporation (Ambrell precision induction heating) | US | NYSE American:INTT | unknown | keep_flagged |  |  |
| Inductotherm Group (Inductotherm, Inductoheat, Pillar, Radyne, Consarc) | US | private | unknown | not_checked |  |  |
| Neturen Co., Ltd. | Japan | Tokyo:5976 | unknown | keep_flagged |  |  |
| TRUMPF Huettinger (TruHeat MF) | Germany | private | unknown | not_checked |  |  |
| Ultraflex Power Technologies; Pillar Induction; Chinese induction power supply builders (unnamed) |  | unknown | unknown | not_checked |  |  |

### L7 Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) (`ndfeb-equipment-non-chinese-vendors`)

- Constraint: Only fallback to Chinese equipment; ULVAC order lead time about 6 months in filings; no capacity data.
- Substitution: Chinese-built strip casters, HD furnaces, presses and sintering furnaces (Technically the main alternative and cheaper (reportedly about one third of Western prices, press report), but subject to Chinese export controls on magnet-making technology; whether controls resumed after the 10 Nov 2026 suspension end is not confirmed.); Other Western furnace builders (PVA TePla, Ipsen, Centorr/AMETEK, Nabertherm) for sintering or melting (Plausible for standard vacuum furnaces; magnet-specific experience is unconfirmed.)
- Qualified makers: 1 confirmed non-Chinese full-line vendor (ULVAC) with a named customer; others unconfirmed
- Concentration: High: a few vendors, with ULVAC the only one confirmed on a current magnet order in SEC filings.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep | Only vendor of a full magnet line with documented current customers; conglomerat | equipment supply contracts via ULVAC Korea, 8 contracts 13 May 2026 for vacuum induction melting and continuous vacuum sintering furnaces; 13 further machines o |
| ULVAC Korea, Ltd. | South Korea | subsidiary | unknown | keep |  |  |
| SECO/WARWICK S.A. | Poland | WSE:SWG | unknown | keep_flagged | Small-cap, backlog about [withheld] is a growing-order-book candidate for the ba |  |
| NETZSCH (Netzsch-Feinmahltechnik) | Germany | private | unknown | not_checked |  |  |
| Hosokawa Micron Corp (Hosokawa Alpine jet mills) | Japan | TSE:6277 | unknown | drop | Jet mill maker; not confirmed as a current NdFeB supplier; backlog not found. |  |
| ALD Vacuum Technologies GmbH | Germany | subsidiary | unknown | drop |  |  |
| PVA TePla AG | Germany | Xetra:TPE | unknown | drop |  |  |

### L7 Qualified rare-earth strip-casting furnace builders (delivery slots) (`strip-caster-furnace-builders-capacity`)

- Constraint: Hypothesis: few non-Chinese builders (ULVAC, Consarc, ALD, SECO/WARWICK); ULVAC reports ~3x order intake and is adding Japan capacity; EM&T had to place a rush order for 13 machines. Not a pump shortage.
- Substitution: Buying alloy flake from Chinese or other existing casters instead of building one (Available now, but defeats the purpose of ex-China supply and faces export controls and China tolling restrictions.); Chinese-built strip casters (Technically proven and probably cheaper, but non-Chinese buyers face qualification, support and political limits (unconfirmed).); Book-mold casting (older route) (Gives coarser grains and lower-grade magnets; not an option for high-performance sintered NdFeB.); Melt-spinning or atomised powder for bonded magnets (Different product (bonded magnets); not a substitute for sintered.)
- Qualified makers: 1 confirmed non-Chinese builder (ULVAC); SECO/WARWICK partially confirmed; ALD and Consarc unconfirmed
- Concentration: High: ULVAC claims over 70% share in its continuous magnet furnace lines (company claim); Chinese builders serve China.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep_flagged | Dominant ex-China builder; claims more than 70% share in continuous magnet-proce | equipment purchase Evolution Metals & Technologies (EMAT) 2026-05-14 unknown |
| SECO/WARWICK S.A. (Retech unit) | Poland | Warsaw (WSE):SWG | unknown | keep_flagged | Western challenger; first rare-earth strip caster order is recent | strip casting system order Undisclosed US customer 2026 unknown |
| Consarc (Inductotherm Group) | United States | private | unknown | not_checked | Unconfirmed |  |
| Shenyang Guangtai Vacuum Technology | China | private | unknown | not_checked | Supplies Chinese magnet makers (hypothesis) |  |
| ALD Vacuum Technologies GmbH | Germany | subsidiary | unknown | drop | Unconfirmed |  |

### L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills (`vacuum-pumps-magnet-furnaces`)

- Constraint: Shared with semiconductor tools; not verified for magnets.
- Substitution: Oil-sealed rotary vane plus Roots pumps in place of dry pumps (High: widely used in sintering furnaces, with more maintenance and backstreaming risk)
- Qualified makers: Unknown
- Concentration: Concentrated in a few global vacuum-pump groups; not verified for magnet use.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC Inc |  | TSE:6728 | unknown | keep_flagged | Backlog not checked; ULVAC reports order backlog in Japanese results releases (u |  |
| Atlas Copco AB (Edwards Vacuum, Leybold) |  | Nasdaq Stockholm:ATCO-A | unknown | keep_flagged |  |  |
| Busch Group (incl. Pfeiffer Vacuum) |  | private | unknown | not_checked |  |  |
| Ingersoll Rand Inc. |  | NYSE:IR | unknown | drop | Makes vacuum pumps; magnet-furnace use unconfirmed. Backlog figure not extracted |  |
| Ebara Corporation |  | TSE:6361 | unknown | drop |  |  |
| Agilent Technologies (Varian vacuum) |  | NYSE:A | unknown | drop |  |  |

### L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) (`water-cooled-copper-chill-wheels`)

- Constraint: No data found; wheels are made in-house or by specialist machine shops by the furnace builders (hypothesis).
- Substitution: Melt spinning or gas atomisation instead of strip casting (Low for sintered magnets. Melt spinning also uses a cooled wheel, and the parent record rates the substitution as low. Hypothesis.); Other cooled metal wheel materials, such as steel or molybdenum rims on a copper body (Unknown. Not researched.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies (AMG Critical Materials) |  | subsidiary | unknown | keep_flagged |  |  |
| ULVAC Inc |  | TSE:6728 | unknown | keep_flagged |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Data center cooling motors: magnetic-bearing chillers, pumps and fans (`datacenter-cooling-motors-fans`)

Claims by class: management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Permanent-magnet synchronous motors (typically 3-400 kW compressor motors at 15,000-40,000 rpm with active magnetic bearings; EC fan motors of 0.1-10 kW; PM/EC pump motors) using sintered NdFeB rotor magnets, often N-series or higher-temperature M/H/SH grades, built into oil-free centrifugal chiller compressors, EC fans and variable-speed pumps. Grade and exact magnet mass per unit not confirmed.
2. **Demand growth to 2030**: Unknown for the magnet-bearing motors themselves. Direction is strongly up: Trane reported total backlog of about $12.5B, up about 73% year on year, with data centers named as a key driver. (Backlog figure comes from search-result summaries of Trane's Q3 2026 release; sources conflicted on bookings and revenue, so I did not treat any figure as verified. No 2030 unit forecast for PM chiller motors, EC fans or pump motors was found.) [hypothesis] <https://www.zacks.com/stock/news/3018796/trane-technologies'-q3-earnings-beat-on-strong-commercial-hvac-demand>
3. **Makers**: 3 makers: 3 not_checked; listed: Carrier, Johnson Controls, Daikin, Mitsubishi Heavy, Hitachi, Hanbell Precise Machinery (TWSE:8478), Magnetic Valley Technology (SSE STAR:688448), Delta Electronics (TWSE:2308), Nidec (TSE:6594), Sanyo Denki (TSE:6516), Regal Rexnord (NYSE:RRX), Franklin Electric (NASDAQ:FELE), Xylem (NYSE:XYL), SKF (public)
4. **Capacity**: Unknown. No total or by-maker capacity for magnetic-bearing chiller compressors, EC fans or PM pump motors was found. (No filing or release giving unit capacity was found in the single web search and the SEC searches I ran.) [unknown]
5. **Capacity expansions**: Garrett Motion (Nasdaq:GTX); New oil-free E-Cooling compressor for industrial HVAC and data center cooling; in development and testing, not producing. Award(s) secured from HVAC customers.; adds Unknown; capex Unknown; Production start targeted per Q3 2026 10-Q (date not stated in the quote I read); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1735707/000173570726000034/gtx-20260930.htm>
6. **Qualification and lead times**: Chillers must be tested at rated load in factory test stands and meet efficiency and reliability requirements of data center operators; magnetic-bearing compressors need rotor-dynamics validation, bearing-controller software and magnet temperature margins. Garrett says its oil-free E-Cooling compressor is still in development and testing ahead of production, with awards from HVAC customers. Formal lead times not found.; lead time Unknown; the Garrett statement implies multi-year development for a new entrant. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1735707/000173570726000034/gtx-20260930.htm>
7. **Substitutes**: Induction motors with conventional oil-lubricated or ceramic bearings: Fully feasible today, at lower efficiency and higher maintenance; this is the stated fallback. [hypothesis]; Ferrite or other rare-earth-free PM motors, synchronous reluctance motors: Feasible for fans and pumps; harder for very high-speed compressors. Not confirmed in sources I read. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No magnet-specific shortage, allocation or price increase for cooling motors was found. Demand strength (backlog up about 73% at Trane) shows the end market is tight, but that is for whole chillers. [hypothesis] <https://www.zacks.com/stock/news/3018796/trane-technologies'-q3-earnings-beat-on-strong-commercial-hvac-demand>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-bound (component; constrained: yes); High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors (component; constrained: unknown); Thin-gauge silicon steel / amorphous or nanocrystalline core material (material; constrained: unknown)
10. **Expansion equipment**: High-speed rotor balancing, automatic winding and motor test equipment (equipment; constrained: unknown; terminal: Specialised capital equipment, already mapped in cooling chain.)

### L1 Defense and aerospace motors, actuators and guidance systems (`defense-aerospace-actuators`)

Claims by class: verified 2, hypothesis 9, unknown 1 | priority high

1. **Product**: Brushless DC, torque, frameless and linear motors and electromechanical or electrohydraulic actuators using SmCo (typically 2:17 grades, 250-350 C capable) or high-temperature NdFeB (with Dy/Tb) rotor magnets, qualified to MIL-STD and DFARS 225.7018 origin rules; supplied as motors, actuators, gimbals, fin-actuation systems and guidance units.
2. **Demand growth to 2030**: Not quantified. Direction is up: munitions and interceptor replenishment (CSIS says Tomahawk, Patriot and THAAD stockpiles could take at least 3 years to replenish) and reported listed-company backlog growth of 14-20% year on year. I found no sourced 2030 CAGR for actuators or SmCo. (Trade-press search snippet (CSIS via press) plus filing backlogs; no forecast document read.) [hypothesis] <https://wtop.com/national/2026/08/us-faces-new-pressure-to-build-weapons-without-chinas-rare-earth-magnets/>
3. **Makers**: 15 makers: 2 keep_flagged, 13 not_checked; listed: Moog Inc. (NYSE:MOG-A / MOG-B), Allient Inc (formerly Allied Motion) (Nasdaq:ALNT), Curtiss-Wright Corp (NYSE:CW), Woodward, Inc. (NYSE/Nasdaq:WWD), Parker-Hannifin Corp (NYSE:PH), TransDigm Group (NYSE:TDG)
4. **Capacity**: Unknown. No source states actuator or motor capacity in units. Demand-side backlog is recorded per maker. (Makers report backlog, not capacity. Constraint is upstream SmCo magnet and samarium supply, not motor assembly.) [unknown]
5. **Capacity expansions**: MP Materials; $150 million loan to expand processing for samarium (upstream of this part); announced [hypothesis] <https://www.barchart.com/story/news/639430/pentagon-moves-to-secure-rare-earth-metals-for-next-gen-weapons>; REalloys (Terves); Defense Logistics Agency contract for metallothermal samarium and gadolinium production; announced [hypothesis] <https://finance.yahoo.com/sectors/technology/articles/3-defense-stocks-replenish-america-010000101.html>
6. **Qualification and lead times**: Programme-level qualification to customer and military standards, then DFARS specialty-metals rules; from 2027 procurement rules are reported to bar covered-country (China) magnets in US defense systems. Changing magnet source normally means requalifying the motor.; lead time Not sourced; typically multi-year for new aerospace and defense programmes (my knowledge). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Alnico or ferrite magnets for non-critical uses: Low for missile fins and gimbals (weaker, bulkier). [hypothesis]; NdFeB with heavy rare earth diffusion instead of SmCo: Medium below about 150-200 C; still Chinese-linked supply and needs requalification. [hypothesis]; Induction or switched-reluctance motors, or hydraulic actuation (no magnets): Low to medium; weight, size and bandwidth penalties. Aura Systems (AUSI) states it is pursuing an alternative to PM motors. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China supplies nearly all samarium; April 2025 export controls squeezed SmCo supply. Arnold stockpiled over a year of samarium; a French stockpile processed via Solvay and Less Common Metals is a stopgap of 'more than a year'. (2026-08) [hypothesis] <https://www.realcleardefense.com/critical-minerals/articles/us-faces-new-pressure-to-build-weapons-without-chinas-rare-earth-magnets-2026-08-04>; Shortage: Woodward 10-K: certain rare earth metals and components containing them may be subject to greater supply constraints. (2026-11-19) [verified] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>; Shortage: Allient lists rare earth magnets as a raw material it purchases (sole-source language in filing). (2026-11) [verified] <https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm>; Pricing: Magnets are a small share of weapon cost, so defense primes can absorb higher magnet prices; pricing power sits mostly with the magnet and samarium suppliers, not the motor makers. (2026-08-04) [hypothesis] <https://www.realcleardefense.com/critical-minerals/articles/us-faces-new-pressure-to-build-weapons-without-chinas-rare-earth-magnets-2026-08-04>
9. **Inputs (suppliers to the makers)**: Samarium-cobalt magnets (component; constrained: yes); Sintered NdFeB magnets (component; constrained: yes); Samarium oxide and metal (material; constrained: yes)
10. **Expansion equipment**: Motor stator winding and rotor assembly equipment (equipment; constrained: unknown)

### L1 EV and hybrid traction motors (permanent-magnet synchronous) (`ev-traction-motors`)

Claims by class: verified 1, management_projection 1, hypothesis 8 | priority high

1. **Product**: Permanent-magnet synchronous traction motor, roughly 60 to 300+ kW per passenger-car motor, using sintered NdFeB high-coercivity (heat-resistant) grades with Dy/Tb grain-boundary diffusion, delivered as stator, rotor and housing or integrated with inverter and gearbox as an electric drive unit. Magnet mass per motor of about 1 to 3 kg is my estimate (hypothesis).
2. **Demand growth to 2030**: Not quantified from a primary source. Direction is up: MP Materials 10-K names traction motors in passenger and commercial xEVs as the first listed rare-earth end market. China passenger-car drive-motor installs by FinDreams were 3.81M sets in 2025 (25.6% share) per Gasgoo; FinDreams share fell to about 20% in Jan-Aug 2026 as the market fragments. No 2030 unit forecast found. (Directional only. A 2030 volume figure was not found in SEC filings or in the two web searches. Hybrid and EV growth outside China, and a shift to rare-earth-free or reduced-magnet motors, are the two swing factors.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>
3. **Makers**: 20 makers: 4 keep, 15 keep_flagged, 1 not_checked; listed: BorgWarner Inc. (NYSE:BWA), Tesla, Inc. (NASDAQ:TSLA), Lucid Group (NASDAQ:LCID), Dauch Corp (formerly American Axle and Manufacturing) (NYSE:AXL), Magna International (Magna Powertrain eDrive) (NYSE/TSX:MGA), Allient Inc. (NASDAQ:ALNT)
4. **Capacity**: Global capacity not found. China passenger-car installs: FinDreams 3.81M motor sets in 2025 (25.6% share). Allient reports $232.9M total motor-business backlog at 2025 year-end (all end markets, not traction only). (No filing states a global traction-motor capacity. Automaker in-house makers dominate China volume; supplier capacity is mostly undisclosed.) [hypothesis] <https://autonews.gasgoo.com/articles/market-industry/2057335012096139265>
5. **Capacity expansions**: Sona Comstar (NSE:SONACOMS); EV capex raised to Rs 1,200 crore (secondary report); Rs 1,250 crore traction motor contract for two electric two-wheeler programmes (Oct 2026 report); announced [hypothesis] <https://www.autocarpro.in/news/sona-comstar-raises-capex-to-rs-1200-crore-for-ev-biz-116802?amp=1>
6. **Qualification and lead times**: Automotive process and product validation (IATF 16949, PPAP), 2-3 year program sourcing, then magnet and winding qualification for temperature, demagnetisation and NVH. Magnet supplier is locked per program, so changing grade or source needs revalidation (my knowledge, hypothesis).; lead time Program award to start of production about 2-3 years; new motor plant 12-24 months (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1062231/000106223126000020/dch-20251231.htm>
7. **Substitutes**: Wound-rotor or induction motors (no magnets): Proven (induction in Tesla early models, wound-rotor in Renault/BMW) but lower efficiency or more copper and size; used where magnet supply is a worry. [hypothesis]; Ferrite-assisted synchronous reluctance (light or no rare earth): Commercial in lower-power vehicles; Sona Comstar's two- and three-wheeler motors are described as light-rare-earth or rare-earth-free (web snippet). [hypothesis]; Reduced-dysprosium magnets (grain-boundary diffusion, Dy-free grades): Already widespread; lowers but does not remove need for Dy/Tb. [hypothesis]; Iron nitride magnets (Niron, planned 2027): Not in volume; plan only (map record). [management_projection]
8. **Shortage and pricing evidence**: Shortage: GM disclosed in its Q3 2026 10-Q that a supplier of an EV traction motor component began arbitration in July 2026 seeking damages after GM terminated a strategic sourcing agreement. This signals demand cancellation, not shortage. [verified] <https://www.sec.gov/Archives/edgar/data/1467858/000146785826000059/gm-20260930.htm>; Shortage: Map record cites Microchip 10-K that China export controls led some automakers to temporarily suspend operations (magnet constraint, not motor capacity). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB magnets, including high-grade Dy/Tb diffused grades (component; constrained: yes); Non-oriented thin-gauge electrical steel for stator and rotor cores (material; constrained: unknown); Copper magnet wire and hairpin conductors for stators (material; constrained: no; terminal: Commodity); SiC and IGBT traction inverter power modules (component; constrained: unknown); Dysprosium and terbium oxides and metals (material; constrained: yes)
10. **Expansion equipment**: Stator hairpin winding and magnet-insertion assembly machinery (equipment; constrained: unknown)

### L1 Hard-disk drive voice-coil and spindle motors (`hdd-motors`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority low

1. **Product**: Sintered NdFeB magnet pieces (thin, nickel- or epoxy-coated, tight-tolerance, typically high-grade N-series/SH-type) forming the voice-coil-motor (VCM) magnet stack that swings the read-write arm, plus the spindle motor (ring or segment magnet rotor, bonded or sintered NdFeB) that spins the platters. Form: small precision plates/arcs, coated, magnetised in the drive maker's assembly.
2. **Demand growth to 2030**: Unit-volume roughly flat to low growth; exabyte demand from data centers growing strongly, but per-drive magnet content stays about constant (higher-capacity drives add platters, modestly raising spindle/VCM content). Not quantified. (Only a paid market-research snippet (rare earth magnet for HDD market ~USD 0.9bn; VCM about 80%) was found; not opened, so not relied on.) [hypothesis] <https://pmarketresearch.com/worldwide-rare-earth-magnet-for-hdd-market-research>
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: Nidec Corporation (TSE:6594), TDK Corporation (TSE:6762), Shin-Etsu Chemical (TSE:4063), Ningbo Yunsheng (SSE:600366)
4. **Capacity**: Unknown. No source found stating HDD-specific magnet capacity. (Not found in SEC filings or the one web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Drive makers (Seagate, Western Digital, Toshiba) qualify magnet and motor suppliers for dimensional tolerance, coating cleanliness (no particle shedding or outgassing in a sealed helium or air drive), corrosion resistance and thermal stability. Specific lead times not found.; lead time Unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1137789/000113778925000157/stx-20250627.htm>
7. **Substitutes**: Flash SSDs replace HDDs for some workloads: Partial: costs more per terabyte for bulk and cold storage, so data center HDD demand persists [hypothesis]; Rare-earth-free (ferrite) magnets in spindle motors: Low for VCM (needs high flux in tiny volume); some spindle designs could use lower-grade magnets with larger size and torque penalty [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Seagate states rare earth supply has at times been constrained and is China-concentrated; no HDD-specific price increase or allocation found. (2025-08-01) [verified] <https://www.sec.gov/Archives/edgar/data/1137789/000113778925000157/stx-20250627.htm>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB magnets (component; constrained: yes); Nickel/epoxy coating of thin magnet plates (process; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L1 Industrial servo, robot and humanoid actuator motors (`industrial-servo-robot-motors`)

Claims by class: hypothesis 5, unknown 1 | priority high

1. **Product**: Permanent-magnet synchronous (brushless) servo motors, frameless torque motors and integrated joint actuators (motor + reducer + encoder + drive), roughly 50 W to 7 kW, with sintered NdFeB rotor magnets (typically N42SH to N48UH class, Dy/Tb-diffused for 120-180 C operation); SmCo in high-temperature or aerospace versions.
2. **Demand growth to 2030**: Not established. Industrial servo is a mature market (mid single-digit growth is a typical industry-report range, unverified). Humanoid actuators are option value: AI-robotics orders were only about 5% of Harmonic Drive's orders in Apr-Jun 2026 per a secondary blog source. (No primary growth forecast was found. Search snippet from a blog quoting Harmonic Drive's Q1 FY3/2027 release.) [hypothesis] <https://finimize.com/content/harmonic-drives-latest-earnings-offer-justification-to-the-faithful>
3. **Makers**: 18 makers: 6 keep_flagged, 12 not_checked; listed: Yaskawa Electric (TSE:6506), Fanuc (TSE:6954), Nidec Corporation (TSE:6594), Regal Rexnord (Kollmorgen and Altra brands) (NYSE:RRX), Allient Inc (Nasdaq:ALNT), Harmonic Drive Systems (TSE:6324)
4. **Capacity**: Unknown. No total or by-maker servo motor or humanoid-actuator capacity figure was found. (Not searched beyond SEC phrases; no primary source read.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer qualification of motor plus drive plus encoder as a system: torque ripple, thermal derating and demagnetization margin (magnet grade/Dy content), IP rating, [withheld] month design-in for OEM robots; automotive and machine-tool customers typically require multi-year qualification. Humanoid actuators are still in prototype/pilot qualification.; lead time Not found; typical 6-18 months to qualify a new motor supplier (own knowledge). [hypothesis]
7. **Substitutes**: Induction or ferrite/reluctance motors for low-end drives: Feasible for low-performance or cost-driven drives; poor for compact high-torque robot joints (larger, heavier, less efficient). [hypothesis]; Heavy-rare-earth-free or reduced-Dy NdFeB (grain-boundary diffusion), SmCo, or magnet-free synchronous reluctance and wound-rotor designs: Reduced-Dy is in production; magnet-free options are research or early commercial and cost torque density. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Regal Rexnord states many of its products contain key materials such as rare earth magnets and that China placed export controls on certain magnets (from the map record; not re-read in this pass). [hypothesis] <https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&company=regal+rexnord>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB permanent magnets (servo grades) (component; constrained: yes); High-resolution optical/magnetic encoders and resolvers (component; constrained: unknown); IGBT/SiC power modules and microcontrollers for servo drives (component; constrained: unknown); Precision reducers (strain-wave and cycloidal gears) (component; constrained: unknown); Electrical steel laminations for stators (material; constrained: no; terminal: Commodity material.)
10. **Expansion equipment**: Stator winding and magnet-assembly machinery (equipment; constrained: unknown)

### L1 Direct-drive and medium-speed wind turbine generators (`wind-turbine-generators`)

Claims by class: hypothesis 7, unknown 1 | priority high

1. **Product**: Permanent-magnet synchronous generator (PMSG) for a wind turbine nacelle: direct-drive (low speed, 6-20+ MW offshore, roughly 3-6 t NdFeB per MW class varies by design; figure not verified) or medium-speed with a single-stage gearbox (higher speed, smaller magnet mass). Rotor carries arrays of sintered NdFeB magnet poles (typically N40-N48 class with Dy/Tb-lean or Dy-free grades, coated, glued or bolted in modules), stator of laminated electrical steel with copper windings (vacuum pressure impregnated), and bearings. Medium voltage output.
2. **Demand growth to 2030**: Not quantified from a verified source. Direction: Chinese tender volumes were 120.9 GW for 10 OEMs in 9M2026 (-5.2% y/y), so near-term demand is flat-to-down in China; offshore and export are the PM-intensive growth pockets. Map notes IEA expects Europe to hold about half of global wind magnet scrap by 2030. (Chinese press summary of 9M2026 bid awards; no primary 2030 forecast read in this pass.) [hypothesis] <https://news.10jqka.com.cn/20261209/c682674563.shtml>
3. **Makers**: 10 makers: 7 keep_flagged, 3 not_checked; listed: Goldwind (Xinjiang Goldwind Science & Technology) (SZSE / HKEX:002202 / HKEX:2208), Mingyang Smart Energy (SSE:601615), Windey Energy (Zhejiang Windey / Yunda) (SZSE:300772), Sany Renewable Energy (SSE STAR:688349), Shanghai Electric Wind Power (Dianqi Fengdian) (SSE STAR:688660), Siemens Gamesa Renewable Energy (subsidiary)
4. **Capacity**: Unknown. Generator capacity is not reported separately; it is bounded by turbine OEM nacelle output. Magnet demand for wind is the relevant constraint, not generator assembly. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Generator is type-certified together with the turbine (IEC 61400, DNV/GL type certification); an offshore platform takes multiple years of prototype and field testing. Magnet suppliers need to qualify grade, coating and corrosion tests with the OEM. Lead time for new generator supplier: years (hypothesis).; lead time Years for offshore; exact figure not found [hypothesis]
7. **Substitutes**: Geared turbines with doubly-fed induction or induction generators (almost no rare earth): High; this is the Vestas/GE onshore mainstream; lower efficiency and gearbox reliability issues; cannot match direct-drive in the largest offshore sizes easily. [hypothesis]; Electrically excited synchronous generators / wound-rotor (rare-earth-free): Medium; heavier and costlier, being developed by several OEMs [hypothesis]; Superconducting generators: Developmental [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Siemens Gamesa/Envision/Goldwind magnet-dependency: China export licensing of magnets creates supply risk for PM wind generators (map constraint). No wind-specific allocation or price rise found in this pass. [hypothesis] <https://finance.ifeng.com/c/8rRchNsuDI4>; Pricing: Chinese press (Dec 2026) says turbine prices have stopped falling and the industry has shifted from price competition to delivery competition; not generator-specific. [hypothesis] <https://news.10jqka.com.cn/20261209/c682674563.shtml>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB magnets (component; constrained: yes); Electrical steel laminations for stator (material; constrained: unknown); Copper winding wire/bar (material; constrained: unknown; terminal: Commodity); Large main bearings for direct-drive generators (component; constrained: unknown)
10. **Expansion equipment**: Winding and vacuum pressure impregnation equipment (equipment; constrained: unknown)

### L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets (`bonded-hot-deformed-ndfeb`)

Claims by class: verified 1, management_projection 2, hypothesis 7 | priority medium

1. **Product**: Melt-spun (rapidly quenched) isotropic NdFeB powder; compression- or injection-bonded magnets in polymer binder; hot-pressed and die-upset (hot-deformed) fully dense anisotropic magnets in ring or arc form. Exact grades not confirmed.
2. **Demand growth to 2030**: Unknown for this niche. Neo says Magnequench revenue rose 42% year over year in Q3 2026 on record bonded magnet volumes. EM&T cites about +50% ex-China magnet demand growth by 2035 (all magnet types). (Search snippet of Neo release (not opened) and EM&T presentation quoting IEA. No bonded-specific 2030 forecast found.) [hypothesis] <https://investornews.com/member_news/neo-performance-materials-reports-third-quarter-2026-results/>
3. **Makers**: 5 makers: 1 keep, 3 keep_flagged, 1 not_checked; listed: Neo Performance Materials (Magnequench) (TSX:NEO), Daido Steel / Daido Electronics (TSE:5471), Evolution Metals & Technologies Corp. (Korean operating companies) (Nasdaq:EMAT), Arnold Magnetic Technologies (subsidiary)
4. **Capacity**: Unknown in total. Only confirmed figure: EM&T [withheld] t/y of magnet capacity operating in Korea (bonded and sintered combined), with a [withheld] t/y target for [withheld]6E and a [withheld] t/y target 2028-30E. (EM&T management presentation; no Neo, Daido or Chinese bonded capacity figure found.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120828/ea031249601ex99-1.htm>
5. **Capacity expansions**: Neo Performance Materials (TSX:NEO); Begins commercial production in Europe (Magnequench); European Integrated Magnet Project selected for EUR 126M grant; unknown [hypothesis] <https://investornews.com/member_news/neo-performance-materials-reports-third-quarter-2026-results/>; Evolution Metals & Technologies (Nasdaq:EMAT); Korea expansion to 10,000 t/y using 13 ULVAC lines (mostly sintered); 55,000 t/y planned US campus; adds 9,000 t/y Korea 2026E target; 55,000 t/y US; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120828/ea031249601ex99-1.htm>; Remloy (recycled alloy powder, Bitterfeld, Germany); Melting-based recycling plant producing NdFeB alloy powders for the bonded and hot-deformed markets; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026116595/ea031120301ex99-1.htm>
6. **Qualification and lead times**: Automotive, appliance and industrial motor customers require multi-year part qualification; melt-spun powder grades are tied to patents and process know-how. Specific lead times not found.; lead time Unknown; typically 1-3 years (hypothesis, from the sintered-magnet node on the map) [hypothesis]
7. **Substitutes**: Ferrite bonded magnets: Cheap but much weaker; needs larger motors [hypothesis]; Sintered NdFeB: Stronger but needs more Dy/Tb, tooling and machining; unsuitable for complex shapes [hypothesis]; SmCo or iron nitride: Costly or not yet commercial [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Neo guidance raised to $180-185M adjusted EBITDA for 2026 from $140-150M, with Magnequench revenue +42% YoY. This is a sign of strong demand, not a documented shortage. No backlog, order book or book-to-bill figure was found. [hypothesis] <https://investornews.com/member_news/neo-performance-materials-reports-third-quarter-2026-results/>
9. **Inputs (suppliers to the makers)**: Melt-spun NdFeB ribbon (rapidly quenched powder) (material; constrained: yes); NdPr metal and NdFeB alloy (material; constrained: unknown)
10. **Expansion equipment**: Melt-spinning (rapid solidification) equipment (equipment; constrained: unknown); Hot-press and die-upset equipment (equipment; constrained: unknown)

### L2 Magnet machining, coating, grain-boundary diffusion and magnetising (`magnet-finishing-coating-machining`)

Claims by class: verified 2, hypothesis 5, unknown 1 | priority medium

1. **Product**: Finished NdFeB or SmCo magnet parts: ground to drawing tolerance, coated (Ni-Cu-Ni, epoxy, Al or Zn), optionally Dy/Tb-diffused, magnetised or supplied unmagnetised. Specs: dimensional tolerance, coating thickness and salt-spray/PCT corrosion hours, coercivity (Hcj) grades such as 42SH to 48UH, and batch traceability.
2. **Demand growth to 2030**: Not found as a separate figure. It follows magnet demand; the engine's map record cites about 250 kt of NdFeB demand in 2024, and finishing demand tracks that. No 2030 growth figure was confirmed in this pass. (Not quantified for this step; refer to the sintered-ndfeb-magnets node. GBD share of high-grade magnets is rising (hypothesis).) [unknown]
3. **Makers**: 9 makers: 8 keep_flagged, 1 not_checked; listed: JL Mag Rare-Earth Co., Ltd. (SZSE / HKEX:300748 / 6680), Shin-Etsu Chemical (TSE:4063), TDK Corporation (TSE:6762), Ningbo Yunsheng Co. (SSE:600366), Beijing Zhong Ke San Huan High-Tech (SZSE:000970), Chengdu Galaxy Magnets (SZSE:300127)
4. **Capacity**: Unknown for finishing as a stand-alone step. Finishing is bundled with magnet capacity. JL Mag has about 40,000 t/y magnet capacity at end-2025 with a 20,000 t Baotou plant under construction (web snippet, unverified). (One web search plus SEC full-text. No filing was opened that states finishing or GBD capacity. USA Rare Earth's installed Stillwater finishing lines come from the map record, not from a document I read.) [hypothesis] <https://news.metal.com/newscontent/103884658-JL-MAG-Rare-Earth-Q1-2026-Revenue-Up-161-YoY-Net-Profit-Surges-201-Cash-Flow-Doubles>
5. **Capacity expansions**: JL Mag Rare-Earth; Baotou green manufacturing facility of 20,000 t/y, under construction; company targets 60,000 t by 2027; under_construction [hypothesis] <https://news.metal.com/newscontent/103884658-JL-MAG-Rare-Earth-Q1-2026-Revenue-Up-161-YoY-Net-Profit-Surges-201-Cash-Flow-Doubles>; USA Rare Earth (Nasdaq:USAR); First finishing line installed at Stillwater, second expected by end of 2026 (from map record; not re-verified here); unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
6. **Qualification and lead times**: Automotive (IATF 16949 and PPAP), defense (traceability, domestic content) and wind customers audit the finishing line: coating adhesion, corrosion testing (salt spray, pressure-cooker), Hcj uniformity after GBD, dimensional capability. Typical lead time about 1 to 3 years, taken from the map record for magnets.; lead time 1-3 years (map record) [hypothesis]
7. **Substitutes**: Bonded or hot-deformed magnets that need little machining (near net shape): Partial; lower strength. [hypothesis]; Heavy-rare-earth-free or low-Dy designs instead of GBD: Partial; USAR says it is developing both and is not assured of success. [verified]
8. **Shortage and pricing evidence**: Shortage: USA Rare Earth says it has been adversely affected by trade restrictions on imported equipment used in metal-making, magnet making and magnet finishing, and that it is still developing grain boundary diffusion techniques with no assurance of success. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB blanks (the unfinished block) (component; constrained: yes); Dysprosium and terbium (diffusion sources) (material; constrained: yes); Nickel, copper plating chemistry and epoxy coating (chemical; constrained: no; terminal: Commodity chemicals.)
10. **Expansion equipment**: Wire saws, diamond grinding, plating lines, diffusion furnaces and magnetisers (equipment; constrained: unknown)

### L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors (`sintered-ndfeb-magnets`)

Claims by class: verified 3, management_projection 5, hypothesis 9 | priority high

1. **Product**: Sintered NdFeB magnet blanks and finished parts, grades N to 54, M, H, SH, UH, EH and AH (intrinsic coercivity 12 to 35 kOe, operating to 80 to 230 C), Dy/Tb-lean via grain-boundary diffusion, Ni-Cu-Ni or epoxy coated, arcs, blocks and rings, magnetised or not; roughly 28 to 32 wt% rare earth (Nd, Pr, 0 to 10% Dy/Tb), about 1% boron, balance iron.
2. **Demand growth to 2030**: Not found in a primary source. Hypothesis: global NdFeB magnet demand growing at roughly 8 to 10 percent a year from about 200 to 250 kt in 2025 toward 300 to 400 kt by 2030, with robotics named as the fastest-growing driver. Chinese output alone was about 330 kt in 2025 (SMM). (China production estimate 330,000 t in 2025 (SMM) is trade-press. IperionX's 20-F says oxide demand for NdFeB is forecast to grow strongly through 2040 with robotics the largest driver by 2040 (company-cited forecast). No 2030 tonnage located.) [hypothesis] <https://news.metal.com/newscontent/103696189-2025-ndfeb-market-cost-pressures-and-export-policy-shiftssmm-analysis>
3. **Makers**: 18 makers: 5 keep, 8 keep_flagged, 5 not_checked; listed: JL Mag Rare-Earth Co., Ltd. (SZSE and HKEX:300748 / 6680), Ningbo Yunsheng Co., Ltd. (SSE:600366), Beijing Zhong Ke San Huan High-Tech Co. (SZSE:000970), Yantai Zhenghai Magnetic Material Co. (SZSE:300224 (unverified)), Chengdu Galaxy Magnets Co. (SZSE:300127), Anhui Earth-Panda Advanced Magnetic Material Co. (public)
4. **Capacity**: China: installed sintered capacity estimates range 380,000 t (Skillings) to 600,000 t (Asian Metal); output about 330,000 t in 2025 (SMM) or 340-350 kt (other). Ex-China is a small fraction: Neo Narva 2,000 t/y initial (5,000 t planned phase 1), VAC Hanau (not found), Japanese makers (not found), MP Independence (early commercial, 1,000 t/y design) and USA Rare Stillwater (first commercial sales Q3 2026). (Chinese totals vary by blank vs finished and nameplate vs operating; all from trade press snippets I could not open.) [hypothesis] <https://www.skillings.net/rare-earths-supply-chain-2026-magnet-capacity-reaches-300000-tonnes/>
5. **Capacity expansions**: MP Materials (NYSE:MP); Independence (Fort Worth TX) metal, alloy and magnet plant commissioning; 10X facility in Northlake, Texas, under construction since spring 2026; heavy rare earth refining extension; $150M samarium project loan from DoW (Aug 2025); GM magnetic precursor sales begun; adds 10X: stated target 10,000 t/y of magnets (company statements, not read in the 10-Q excerpt); Independence 1,000 t/y design; capex not found in text read; 10X construction began spring 2026; Independence on industrial-scale equipment; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth (Nasdaq:USAR); Stillwater, Oklahoma magnet plant achieved first commercial magnet sales (Q3 2026); broke ground on metals and magnets facility in Blacksburg, South Carolina; owns Less Common Metals (UK) with planned LCM plant in France; CHIPS Act award agreements June 2026; January 2026 plan reported at 10,000 t/y NdFeB magnets backed by $1.6bn; adds 10,000 t/y NdFeB magnets (reported plan); capex $1.6bn funding package (press); Stillwater commercial sales 2026; Blacksburg groundbreaking 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Neo Performance Materials (TSX:NEO); Narva, Estonia NdFeB plant opened Sept 2025; shipping qualified sintered magnets to a Tier 1 EV traction customer; phase 1 nameplate 2,000 t/y to expand to 5,000 t/y; possible phase 2 5 to 15 kt/y with no committed site; Silmet Dy and Tb oxide line commissioned; adds 2,000 t/y initial, 5,000 t/y phase 1; capex not found; opened 19 Sept 2025; completed [management_projection] <https://projectblue.com/blue/news-analysis/1321/neo-performance-materials-opens-narva-ndfeb-magnet-production-facility>; JL Mag Rare-Earth (SZSE:300748); Expansion from 40,000 t/y high-performance magnet capacity (2025) to 60,000 t/y by end of 2027; adds 20,000 t/y; capex not found; end 2027; announced [management_projection] <https://www.asianmetal.com/news/2306079/JL-MAG-posts-record-rare-earth-magnet-sales-in-2025>; Northern Zhaobao (China Northern Rare Earth JV); Sintered NdFeB trial production completed Oct 2025, target 3,000 t/y; adds 3,000 t/y; capex not found; 2025; under_construction [management_projection] <https://rareearthexchanges.com/?p=14300>
6. **Qualification and lead times**: Automotive and wind customers qualify the magnet grade, coating, dimensional tolerance, Dy/Tb content and traceability; PPAP-style qualification plus motor validation. Defense needs DFARS-compliant, non-Chinese-origin material through the oxide level. MP Materials reports delivering magnets for customer qualification and regulatory testing in 2026 and began trial production of automotive-grade sintered NdFeB at Independence.; lead time Hypothesis: 12 to 36 months for automotive and wind; vacuum sintering and jet-mill equipment lead times of 9 to 18 months (not verified). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000047/mpmcq22026er.htm>
7. **Substitutes**: Samarium-cobalt (SmCo): higher temperature, corrosion-resistant, used in aerospace and defense: Real but costly (cobalt, samarium); samarium itself is subject to China's April 2025 controls. Not a volume substitute. [hypothesis]; Heavy-rare-earth-free NdFeB (grain refinement, Ce/La substitution, grain-boundary diffusion) and Dy/Tb-lean designs: Already commercial and growing; reduces Dy/Tb 50 to 80 percent for many grades but still needs NdPr. [hypothesis]; Ferrite magnets and wound-rotor or induction motors (no magnets): Proven in some EVs (Tesla/BMW/Renault) at cost of size, weight and efficiency; not for robots or chillers that need compactness. [hypothesis]; Iron nitride (Niron Magnetics), Mn-Al-C and other rare-earth-free magnets: Early commercial scale-up only; far from replacing NdFeB by 2030. [hypothesis]; Bonded and hot-deformed NdFeB (Magnequench/Neo, Daido): Weaker and complementary; still depends on NdPr. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China's April 2025 licensing of seven medium and heavy rare earths (Sm, Gd, Tb, Dy, Lu, Sc, Y) and related magnets stays in force. The expanded October 2025 controls were suspended, and on 9 Nov 2026 the suspension was extended to 10 January 2027. Hyliion states it faces limits on importing high-strength rare earth magnets from China. (2026-11-09) [hypothesis] <https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/november-9th/china-extends-rare-earth-export-controls-2027>; Shortage: Company filing: Hyliion experiences limitations on importation of high-strength rare earth magnets previously sourced from China. (2026-02-25) [verified] <https://www.sec.gov/Archives/edgar/data/1759631/000162828026011278/hyln-20251231.htm>; Shortage: LivaNova: supplier shortages of rare earth magnets used in heart-lung machines have caused disruptions. (2026-02-25) [verified] <https://www.sec.gov/Archives/edgar/data/1639691/000163969126000010/livn-20251231.htm>; Pricing: DoD price floor: $110 per kg NdPr (MP Materials PPA income paid by the Department of War for the difference to the benchmark price), a policy backstop that shows ex-China magnet feedstock is priced above the Chinese market. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Dysprosium and terbium oxides and metals (material; constrained: yes); NdPr metal and strip-cast NdFeB alloy (material; constrained: yes); Magnet machining, coating, diffusion and magnetising (process; constrained: no; terminal: yes); Ferro-boron and magnet-grade iron (material; constrained: no; terminal: yes); Magnet swarf and end-of-life recycling feed (raw_material; constrained: unknown)
10. **Expansion equipment**: Strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and diffusion furnaces (equipment; constrained: unknown)

### L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) (`smco-magnets`)

Claims by class: verified 6, hypothesis 11 | priority high

1. **Product**: Sintered samarium-cobalt permanent magnets, mainly Sm2Co17 (2:17, energy product about 24-33 MGOe, maximum use temperature 300-350 C; high-temperature variants to about 500 C) and SmCo5 (1:5, about 16-24 MGOe), delivered as machined, coated, magnetised blocks, rings, arcs and discs or as magnet assemblies; feed is samarium metal (99.5%+), cobalt metal and iron, copper and zirconium additions.
2. **Demand growth to 2030**: Industry-report estimates of the SmCo market: about 4% a year to 2030 (USD 436m in 2023 to USD 575m in 2030); defense, drone and humanoid-robot demand is not captured and could grow faster. (Paid market-research snippets seen through web search only; figures were not opened and capacity-side numbers are missing. China also export-controls samarium, so supply, not demand, may set volumes.) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Samarium-Cobalt-Magnet-Research-41808431>
3. **Makers**: 9 makers: 1 keep, 3 keep_flagged, 5 not_checked; listed: Arnold Magnetic Technologies (RECOMA SmCo) (NYSE:CODI), Shin-Etsu Chemical (TSE:4063), TDK Corporation (TSE:6762), Daido Steel (Daido Electronics) (TSE:5471), Chinese SmCo makers (Zhong Ke San Huan SZSE:000970, Ningbo Yunsheng SSE:600366, Yantai Zhenghai SZSE:300224, Chengdu Galaxy SZSE:300127, Hunan Hengchuang and others) (public)
4. **Capacity**: Unknown. Global SmCo output is likely in the low thousands of tonnes a year, mostly Chinese (my estimate, not sourced). Non-Chinese capacity is a few hundred tonnes at most. (No source found with producer-level tonnage. Search budget exhausted; none of the SEC filings state SmCo tonnage.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm>
5. **Capacity expansions**: Energy Fuels (acquiring Vacuumschmelze, VAC); Agreement to buy VAC (VACOMAX SmCo and VACODYM NdFeB magnets, plants in Germany, Finland, Slovakia, US, China, India distribution) from Ara Partners for about USD 1.9bn (USD 718m cash plus 65.853m new shares at USD 16.12). Completion targeted early 2027 (press report); 8-K of 13 Oct 2026 says closing conditions remain.; adds None; ownership change giving a mine-to-magnet chain; capex USD 1.9bn deal value (press); USD 250m Goldman Sachs term loan commitment (press); announced June 2026, close targeted early 2027; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>; MP Materials; Samarium oxide production build-out funded by a USD 150m Department of War loan (Samarium Project Loan, August 2025); SmCo magnets would be a downstream use.; adds unknown; capex USD 150m loan; unknown; announced [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000047/mpmcq22026er.htm>; USA Rare Earth; Stillwater, Oklahoma magnet plant (main NdFeB, company says it addresses SmCo defense procurement rules) plus acquired Less Common Metals (UK metals and alloys, samarium metal used but supply-limited) and a planned LCM France facility.; adds unknown; capex unknown; unknown; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Ramaco Resources; MOU to supply customised oxide blends including samarium to Mulberry Industries, a US maker of NdFeB, SmCo and AlNiCo magnets.; adds unknown; capex unknown; unknown; announced [verified] <https://www.sec.gov/Archives/edgar/data/1687187/000121390025124900/ea027076501ex99-1_ramaco.htm>
6. **Qualification and lead times**: Defense and aerospace parts need customer and prime-contractor qualification of the exact magnet grade, process route and plant (aerospace quality systems, material traceability, magnetic-property and temperature-stability testing, often drawings that fix the supplier). US Department of War procurement rules are moving to bar SmCo and NdFeB magnets mined, refined, separated, melted or produced in China or other covered countries, so origin of samarium and cobalt must be documented.; lead time Typically 6-24 months to qualify a new source for defense or aerospace programs; new furnaces and presses take 12-24 months to commission (hypothesis, own knowledge). SmCo heat treatment alone takes days per batch. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026100190/ea030552601ex99-1.htm>
7. **Substitutes**: Sintered NdFeB with dysprosium or terbium (up to about 200-220 C grades): Partial. Works in many motors up to about 200 C but loses strength above that and needs the heavy rare earths China also controls; cannot replace SmCo in 250-350 C or high-reliability uses. [hypothesis]; Alnico (aluminium-nickel-cobalt) magnets: Partial. Very good temperature stability but much lower coercivity and strength; also cobalt-dependent; used in some sensors and instruments. [hypothesis]; Ferrite or iron-nitride (for example Niron) magnets: Low for defense uses today; weaker and larger. Iron-nitride is early in commercial production. [hypothesis]; Redesign to induction or wound-field motors, or electromagnets: Possible in some motors at a cost in size, weight and efficiency; unlikely for missile and flight-control actuators. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China added samarium to its export-control list (April 2025); controls were suspended for a year in November 2025 and market participants were watching 10 November 2026 for reintroduction. Current status after that date not confirmed. [hypothesis] <https://www.fastmarkets.com/insights/chinas-looming-november-export-controls-test-rare-earth-refining-recycling-ambitions/>; Shortage: Samarium prices outside China have decoupled: Platts-type North American CIF prices around USD 800/kg (August) against low single-digit USD per kg in China historically; a promotional article claims a 346x premium (low reliability). [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/090926-factbox-chinas-export-controls-weigh-on-global-critical-minerals-supply>; Shortage: Western magnet makers report raw-material shortages: USA Rare Earth says participants face higher costs, delays and difficulty obtaining dysprosium, samarium and gadolinium, and that samarium metal availability for its UK subsidiary Less Common Metals has been limited. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Allegro Microsystems says Chinese export restrictions including samarium have disrupted its ability to reliably source materials for magnetic sensors. [verified] <https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm>; Shortage: Arnold advises SmCo and NdFeB users to plan for continued disruption through 2026 and says it has secured non-Chinese samarium and cobalt, with SmCo made in Switzerland and Thailand. [hypothesis] <https://www.arnoldmagnetics.com/blog/chinas-rare-earth-export-delays-2025-2026-magnet-supply-chain-outlook/>; Pricing: Non-Chinese samarium sellers can charge large premiums; MP Materials was lent USD 150m by the Department of War specifically to build samarium oxide production, a signal that the government treats samarium as a gap. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Samarium oxide and samarium metal (material; constrained: yes); Cobalt metal and samarium-cobalt alloy feed (raw_material; constrained: yes); SmCo swarf recycling and alternatives (process; constrained: unknown)
10. **Expansion equipment**: Samarium metal reduction and distillation furnaces and vacuum induction melting for SmCo alloy (equipment; constrained: unknown); Magnet manufacturing equipment for SmCo (jet mills, magnetic field presses, vacuum sintering and heat-treat furnaces) (equipment; constrained: unknown); SmCo grinding, coating, plating and magnetising (process; constrained: no; terminal: Generic machining and finishing)
- Import warning: smco-magnets.maker Vacuumschmelze (VAC), owned by Ara Partners, being acquired by Energy Fuels.agreements[0]: class 'acquisition' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L3 Cobalt metal and samarium-cobalt alloy feed (`cobalt-for-smco`)

Claims by class: verified 1, management_projection 1, hypothesis 7 | priority medium

1. **Product**: Refined cobalt metal, about 99.8% Co minimum (alloy-grade or electrolytic cathode, rounds, briquettes, cut pieces), low sulfur, carbon and trace impurities; used to make Sm-Co master alloy or ingot. Content is about 50-66% cobalt by mass of the magnet (hypothesis).
2. **Demand growth to 2030**: Cobalt overall: DRC quotas cap 2026 and 2027 exports at 96,600 t per year, about half of 2024 exports; SmCo cobalt demand growth is unknown (small share of total) (Search snippet only; no SmCo-specific cobalt tonnage found. DLA stockpile buying up to $900M of alloy-grade cobalt from Glencore adds a defense-driven demand.) [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2903231-us-aims-to-grow-mineral-stockpile>
3. **Makers**: 8 makers: 1 keep, 6 keep_flagged, 1 not_checked; listed: Vale Base Metals (Vale S.A.) (NYSE:VALE), Glencore (LSE:GLEN), CMOC Group (HKEX/SSE:3993.HK), Umicore (Euronext Brussels:UMI), Sumitomo Metal Mining (TSE:5713), Zhejiang Huayou Cobalt (SSE:603799)
4. **Capacity**: Unknown for alloy-grade cobalt specifically. Vale refined 973 t cobalt metal at Port Colborne and 2,266 t cobalt rounds at Long Harbour in 2025. (Vale 20-F for 2025. Other makers' capacity not retrieved.) [verified] <https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm>
5. **Capacity expansions**: Electra Battery Materials; Cobalt refinery in Ontario, battery-grade cobalt sulfate; amended cooperation with Positive pCAM facility (Nov 2026); unknown [management_projection] <https://www.sec.gov/Archives/edgar/data/1907184/000117184326007502/exh_991.htm>; Glencore (DLA); US Defense Logistics Agency stockpile cobalt contract up to $900M over five years; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2903231-us-aims-to-grow-mineral-stockpile>
6. **Qualification and lead times**: Defense SmCo buyers need traceable non-Chinese material; magnet makers qualify a cobalt source by chemistry and lot certification. Specific lead times not found.; lead time unknown [hypothesis]
7. **Substitutes**: Cobalt-free permanent magnets (NdFeB, ferrite) for lower temperatures: Not a substitute at above 150-200 C; SmCo is chosen for temperature stability [hypothesis]; Recycled cobalt from SmCo swarf and superalloy scrap: Partly feasible; unquantified [hypothesis]
8. **Shortage and pricing evidence**: Shortage: DRC quotas cap exports at 96,600 t per year for 2026-2027, about half of 2024 exports; shipment delays reported in Q1 2026 [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/011326-trade-review-asian-cobalt-market-to-stay-supported-in-q1-on-drc-congo-shipment-delays>; Pricing: Cobalt metal reached about $53,000 per tonne at end of 2025 after DRC export limits; analysts expected easing as quotas normalize; Nov 2026 headline says DRC suspended exports amid a price drop [hypothesis] <https://www.nasdaq.com/articles/cobalt-market-2025-year-end-review>
9. **Inputs (suppliers to the makers)**: Cobalt hydroxide and intermediates (DRC copper-cobalt mines) (raw_material; constrained: yes; terminal: Mined by-product); Alloy-grade cobalt refining outside China (process; constrained: yes)
10. **Expansion equipment**: Vacuum induction melting and strip-casting furnaces for SmCo alloy (equipment; constrained: unknown)

### L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources (`heavy-rare-earths-dy-tb`)

Claims by class: verified 3, management_projection 5, hypothesis 12 | priority high

1. **Product**: Dysprosium oxide (Dy2O3) and terbium oxide (Tb4O7), 99.5% to 99.99% purity, as separated oxide for magnet-alloy makers; plus Dy and Tb metal (and Dy-Fe / Tb-Fe alloy, DyF3/TbF3 for diffusion) at 99.5%+ with low oxygen, calcium and tantalum for grain-boundary diffusion and alloying.
2. **Demand growth to 2030**: Approx. 8.8% a year growth in Dy+Tb demand (McKinsey, per S&P Global), faster than NdPr; Adamas: ex-China magnet capacity pipeline about 70,000 t/yr by 2030 would need about 1,650 t/yr of Dy oxide; Adamas undersupply of 1,800 t Dy oxide and 450 t Tb oxide a year by 2040; CRU deficit of 2,920 t Dy+Tb oxide by 2035. No clean 2030 global tonnage found. (All figures come from search snippets of third-party reports (not opened) and are mixed in year and scope. I found no stated 2030 world Dy/Tb tonnage.) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/040126-rare-earths-series-govt-policy-economic-resilience-drive-growth-of-new-mine-to-magnet-supply-chains>
3. **Makers**: 11 makers: 9 keep_flagged, 2 not_checked; listed: Lynas Rare Earths (ASX:LYC), Iluka Resources (ASX:ILU), China Northern Rare Earth (Group) High-Tech (SSE:600111), China Rare Earth Resources and Technology (China Rare Earth Group) (SZSE:000831), Xiamen Tungsten (Jinlong Rare Earth) (SSE:600549), Shenghe Resources Holding (SSE:600392)
4. **Capacity**: Not found as a world total. Outside China: Lynas Malaysia Dy/Tb circuits can separate up to 1,500 t/yr of heavy rare earth feed; the A$180m expansion is projected at about 114 t/yr Dy oxide and 25 t/yr Tb oxide; Energy Fuels Phase 1 expansion adds up to about 21 t/yr Tb oxide and 122 t/yr Dy oxide; REalloys targets about 50 t/yr Dy+Tb oxide (2028). China holds nearly all current capacity. (Company statements; Energy Fuels figure from its 10-Q (approved for construction in Q3 2026, not yet built). Lynas figures from search snippets. Current actual non-China output not found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American/TSX: UUUU); Phase 1 expansion of White Mesa Mill REE separation for heavy rare earth oxides; adds up to about 21 tpa Tb, 122 tpa Dy, 148 tpa Sm, 21 tpa Eu, 143 tpa Gd oxides; capex Not found in the passage read; a Department of War Office of Strategic Capital conditional loan of up to USD 725m (20-year) is mentioned; Approved Q3 2026; start-up date not found; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (NYSE: MP); Heavy rare earth refining at Mountain Pass, agreed with the Department of War; separated Tb and Dy expected by end 2026 from SEG+ stream; adds not stated; capex not found; End 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Lynas Rare Earths (ASX: LYC); A$180m heavy rare earths separation expansion in Malaysia (announced Oct 2025); first Dy oxide May 2025 and first Sm oxide March 2026; adds about 114 t/yr Dy oxide and 25 t/yr Tb oxide (project figures); existing circuits up to 1,500 t/yr heavy feed; capex A$180m; 2025-2026; under_construction [hypothesis] <https://www.miningweekly.com/article/lynas-announces-a180m-new-malaysia-heavy-rare-earths-facility-2025-10-29>; REalloys (Nasdaq: ALOY); Heavy Rare Earth Metallization Facility; Army term sheet for a heavy rare earth processing facility at Tooele Army Depot, Utah; adds about 50 t/yr Dy and Tb oxide; Dy/Tb metal in H1 2028; capex USD 116.2m cash at quarter end; project capex not found; Commissioning Q1 2028 targeted; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>; Energy Fuels; Donald project (Australia) Phase 1 produces about 9,000 tpa REE concentrate with monazite and xenotime, to be processed at the Mill into NdPr, Tb and Dy oxides; adds concentrate feed, not Dy/Tb tonnes; capex not found; not found; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Ramaco Resources (Nasdaq: METC); Brook Mine (Wyoming) critical mineral deposit initial assessment, with 97% Dy+Tb recovery in tests; adds not found; capex not found; not found; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1687187/000110465926121974/metc-ex99d1.htm>
6. **Qualification and lead times**: Magnet makers qualify Dy/Tb oxide or metal by purity (rare-earth and non-rare-earth impurities, oxygen, moisture), particle size and lot consistency; defense and automotive customers add traceability (non-China origin for DFARS-type rules) and a magnet re-test of coercivity at temperature, which can add 6-18 months. This is my estimate. Feed-to-oxide plants need months of circuit tuning: MP says it began refining its SEG+ stream in Q3 2026 and expects separated Tb/Dy by end 2026.; lead time New separation circuits: roughly 1-3 years from approval to output (Energy Fuels approved Q3 2026; Lynas Dy May 2025 after circuits built in early 2025). Mine-to-metal chain 5-10 years (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
7. **Substitutes**: Grain-boundary diffusion of Dy/Tb (uses far less than alloying): Already standard; cuts Dy use per magnet by 50-80% but keeps demand [hypothesis]; Dy-free or Tb-free NdFeB designs: finer grains, Ce/La substitution, cobalt-free hot-deformed magnets: Works for medium-temperature motors; high-temperature and defense grades still need Dy/Tb [hypothesis]; Samarium-cobalt magnets: Heat tolerant without Dy/Tb but depends on samarium and cobalt, costs more, and is weaker per unit mass [hypothesis]; Ferrite magnets, induction or wound-field motors (e.g. EV makers dropping magnets): Feasible for some EVs and appliances at a size, efficiency or cost penalty; unsuited to defense and compact high-torque uses [hypothesis]; Recycling of end-of-life magnets and swarf: Small volumes today; scale depends on collection and on separation capacity outside China [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China's export licensing of Dy, Tb and other heavy rare earths since April 2025 (widened Oct 2025, then partly suspended after the US-China deal) is described by MP Materials as having led and continuing to lead to supply disruptions, shortages and price volatility. Current status after the November 2026 expiry date was not confirmed; search results conflict. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: MP booked a USD 31.6m bill-and-hold sale of mixed heavy rare earths to a US aerospace and defense customer, showing demand for non-China heavy rare earth product. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Iperionx says global Dy and Tb supply was dominated by Myanmar in 2024; Ramaco says Kachin conflict makes supply volatile. (2026-09-29) [verified] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm>; Pricing: Ex-China Dy and Tb oxide trade at a large premium to Chinese domestic prices: Dy oxide CIF Europe about USD 3,500/kg (up 56% in Q3 2026), Tb oxide about USD 6,745/kg, Dy about 16.3 times the DDP China price (up from 6.8 times at end Q2). (2026-09) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Pricing: Fastmarkets Rotterdam assessment on 27 Aug 2026: Tb oxide 99.99% USD 4,200-5,000/kg versus USD 1,180-1,270/kg fob China. (2026-08-27) [hypothesis] <https://www.fastmarkets.com/insights/us-demand-drives-sharp-increases-in-cip-global-terbium-dysprosium-prices/>; Pricing: MP Materials' technical report says Dy and Tb prices have performed strongly since 2020 and that closure of ionic clay operations in Myanmar or China may cause pronounced deficits. (2026-02-26) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm>
9. **Inputs (suppliers to the makers)**: Heavy rare earth feed: ionic clay mixed carbonate, xenotime and heavy monazite concentrate (raw_material; constrained: yes); Heavy rare earth solvent-extraction separation (Dy, Tb, Y oxides at 99.5-99.99%) (process; constrained: yes); China export licensing of Dy, Tb and related materials and technology, plus US/allied price floors and loans (service; constrained: yes); Ammonium sulfate / magnesium sulfate leach, oxalic acid and precipitants for clay and xenotime processing (chemical; constrained: no; terminal: yes)
10. **Expansion equipment**: Dy/Tb metal reduction: fluorides, calcium and vacuum reduction furnaces with tantalum or tungsten crucibles (equipment; constrained: yes); Solvent extraction equipment, extractants (P507, PC88A, Cyanex) and acids (chemical; constrained: unknown)

### L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) (`ndpr-metal-alloy`)

Claims by class: verified 4, management_projection 5, hypothesis 9 | priority high

1. **Product**: (a) NdPr metal: ingot or lump, Nd+Pr about 99.5% or better, Pr/Nd ratio matched to the magnet grade, low oxygen, carbon and fluorine, made from 99.5%+ NdPr oxide. Dy and Tb metals separately. (b) NdFeB strip-cast alloy flake: roughly 29-32 wt% rare earth (Nd, Pr, with Dy/Tb for high-coercivity grades), about 1% boron, balance iron, 0.2-0.5 mm flakes with columnar grains (ranges are hypothesis from general industry knowledge). Rapidly quenched powder for bonded magnets is a separate melt-spun product.
2. **Demand growth to 2030**: Ex-China NdPr oxide demand projected about 52 kt/yr by 2028 versus about 27 kt/yr ex-China production; global NdFeB output about 330,000 t in 2025 (China) and rising with EVs, wind, robots and defense. Metal and alloy demand scales roughly 1:1 with magnet tonnage. (S&P Global and SMM figures seen only as search snippets; alloy tonnage assumed to track magnet tonnage (my inference).) [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20NdPr%20oxide%20-%20Oct26.pdf>
3. **Makers**: 9 makers: 3 keep, 4 keep_flagged, 2 not_checked; listed: China Northern Rare Earth (Group) High-Tech (SSE:600111), MP Materials Corp. (NYSE:MP), Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) (NYSE American / TSX:UUUU), USA Rare Earth, Inc. (Less Common Metals, Cheshire UK) (NASDAQ:USAR), REalloys Inc. (NASDAQ:ALOY), SRE Vietnam (subsidiary of Tokai Trading Co., Ltd.) (subsidiary)
4. **Capacity**: China Northern Rare Earth alone about 100,000 t/yr magnetic alloy capacity in 2025, rising to about 150,000 t/yr with a 50,000 t strip-cast expansion at Baotou. Ex-China: Energy Fuels Korean Metals Plant 1,300 tpa installed alloy (3,600 tpa target); Less Common Metals about 1,500 t/yr metal; MP Independence capacity not found. (Chinese and LCM figures are trade-press snippets; KMP installed figure is from a 10-Q; 3,600 tpa is a company target. Global total not found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (ex-ASM Korean Metals Plant); Phase 2 alloy expansion from 1,300 to 3,600 tpa with more furnaces and a second strip caster; eight furnaces added H1 2026; planned US Advanced Materials Plant; adds +2,300 tpa alloy; capex unknown; 2026 onward; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; China Northern Rare Earth; 50,000 t/yr strip-cast alloy expansion at Baotou, in trial production; adds +50,000 t/yr; capex unknown; 2026; under_construction [hypothesis] <https://news.metal.com/en/newscontent/103867901-china-northern-rare-earth-major-product-production-hit-record-highs-net-profit-in-2025-up-12417-yoy>; USA Rare Earth; Acquired Less Common Metals Nov 2025; expansion of UK LCM and a planned LCM facility in France; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; MP Materials; Added strip casting for NdFeB alloy flake in 2025; Independence integrated metal, alloy and magnet plant; magnets started Dec 2025; 10X Facility planned; adds unknown; capex unknown; 2025; completed [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Evolution Metals & Technologies; Bought vacuum induction melting and continuous vacuum sintering furnaces from ULVAC Korea; NdPr metal from SRE Vietnam via Senri; adds unknown; capex unknown; 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; REalloys; Euclid, Ohio plant supplies metals and alloys to US DLA; four new NdPr metallization units at SRC facility; about 80% offtake of forecast NdPr metal and Dy/Tb oxide for funding; adds unknown; capex unknown; 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Vulcan Elements / ReElement Technologies; Office of Strategic Capital loans of $620M to Vulcan and $80M to ReElement for a domestic magnet chain; adds unknown; capex $700M government loans; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1590715/000147793225008406/arec_10qa.htm>
6. **Qualification and lead times**: Magnet makers qualify each alloy source on composition tolerance, oxygen, carbon and nitrogen, free alpha-iron, grain structure and lot consistency by running sample magnets through sintering, diffusion and demagnetisation tests. Automotive, defense and wind customers add audits. USAR says oxides sent to LCM need qualification before conversion to metal and strip casting.; lead time Not found in sources; my estimate is 6-18 months to qualify a new alloy source and 12-24 months to order, install and commission strip casters and furnaces. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
7. **Substitutes**: Recycled magnet swarf and end-of-life magnets re-melted or processed into metal and alloy: Real but small, limited by feedstock volume; adds an alternate route into the alloy step, not out of it. [hypothesis]; Rare-earth-free magnets (ferrite, iron nitride) or reluctance and wound-field motors: Removes need for NdPr metal but with lower performance or redesign; not a 2030 drop-in for high-performance motors. [hypothesis]; Imported metal from Vietnam or elsewhere (SRE Vietnam via Senri to Evolution Metals): Available now, but feed origin not established, so it may not remove China dependence. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: DoW price floor $110/kg NdPr products from Mountain Pass through 2035; MP recognized price-protection income through Q3 2026, meaning the market benchmark was below $110. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Aug 2026 North American NdPr oxide offers $115-120/kg CIF with some sales below a $110 support level; Platts FOB China about $112/kg in July. No Dec 2026 price found. [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/081826-rare-earths-ndpr-oxide-sales-heard-below-support-levels-of-110kg-cif-north-america>; Shortage: China extended suspension of some rare earth export controls to Jan 10 2027; April 2025 controls on Sm, Gd, Tb, Dy etc remain. [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027>; Shortage: Apple prepayments and GM long-term supply of NdPr metal at MP. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Pricing: Government-backed floor and offtakes (DoW at MP; DLA at REalloys Euclid) show buyers pay above-market for ex-China supply; the premium over Chinese prices is not quantified in my sources. [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
9. **Inputs (suppliers to the makers)**: Separated NdPr, Dy and Tb oxide (99.5%+) (material; constrained: yes); Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes (chemical; constrained: unknown); Magnet swarf and end-of-life magnets (raw_material; constrained: unknown); Ferro-boron and magnet-grade iron (material; constrained: no; terminal: Commodity metals)
10. **Expansion equipment**: Molten-salt electrolysis cells and vacuum induction melting furnaces (equipment; constrained: yes); Strip casters (equipment; constrained: yes)

### L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) (`rare-earth-mining-concentrate`)

Claims by class: verified 3, management_projection 1, hypothesis 12 | priority high

1. **Product**: Mixed rare earth concentrate or intermediate: bastnasite flotation concentrate (about 50-60% REO), monazite/xenotime heavy-mineral concentrate (about 55-60% REO, thorium bearing), or ionic-clay mixed carbonate/oxalate (about 90%+ REO equivalent, low thorium, heavy-rare-earth rich). For magnets the key quality points are the NdPr share of total oxide and, for heavy-rich feeds, the Dy+Tb share, plus low thorium/uranium for licensing.
2. **Demand growth to 2030**: Magnet rare earth oxide (NdPr) demand commonly forecast to roughly double between 2024 and 2030 (about 80-100 kt NdPr oxide by 2030 vs about 50-60 kt now); not confirmed in this research. (Industry-wide forecasts from memory (Adamas, Benchmark-style); I did not open a source in this session. Direction is supported by the primary filings that MP is adding Independence magnet capacity and a 10X facility, and Lynas/Iluka/Arafura are expanding.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
3. **Makers**: 12 makers: 4 keep, 5 keep_flagged, 3 not_checked; listed: China Northern Rare Earth (Group) High-Tech (SSE:600111), MP Materials Corp. (NYSE:MP), Lynas Rare Earths (ASX:LYC), Iluka Resources (ASX:ILU), Energy Fuels Inc. (NYSE American / TSX:UUUU), Tronox Holdings plc (NYSE:TROX)
4. **Capacity**: World mine production about 390 kt REO in 2024 (USGS, from memory), China about 270 kt; ex-China mines mainly Mountain Pass (about 45 kt REO concentrate), Mount Weld (Lynas, up to 12 ktpa NdPr oxide-equivalent plan), Myanmar (about 30-40 kt, unstable), plus mineral-sand monazite in India, Brazil, Vietnam, Madagascar. (USGS Mineral Commodity Summaries figures recalled from knowledge; not opened. Search snippet: S&P-cited projection that China's share falls to about 63% by 2030. Ionic-clay heavy rare earth output outside China is small: Lynas 8 t Dy+Tb in Q1 2026 and 19 t in Apr-Jun 2026, first commercial production.) [hypothesis] <https://news.metal.com/newscontent/104021087-lynas-reports-8-increase-in-rare-earth-production-despite-pr-nd-decline-sales-revenue-up-70-yoy>
5. **Capacity expansions**: Arafura Rare Earths (ASX:ARU); Nolans NdPr project, Northern Territory: FID May 2026, 4,440 t/yr NdPr oxide, construction from Sept 2026, first production mid-2029; adds 4,440 t NdPr oxide per year; capex US$1.6bn (reported); mid-2029; announced [management_projection] <https://www.kitco.com/news/off-the-wire/2026-05-21/arafura-approves-16-billion-rare-earth-project>; Iluka Resources (ASX:ILU); Eneabba refinery in Western Australia, processing monazite and other feeds into separated oxides; four-year 1,200 t magnet oxide supply deal June 2026; adds about 5,500 t/yr NdPr (reported); capex unknown here (A$1.7bn government loan from earlier public statements, from memory); unknown here; under_construction [hypothesis] <https://www.nasdaq.com/articles/rare-earths-stocks-5-biggest-asx-companies>; Lynas Rare Earths (ASX:LYC); Heavy rare earth (Dy, Tb) production started in Malaysia; A$750M placement to expand resource and move to metals and magnets; adds Dy+Tb 19 t in Apr-Jun 2026 quarter; capex A$750M raised (reported); 2025-2026; completed [hypothesis] <https://news.metal.com/newscontent/104021087-lynas-reports-8-increase-in-rare-earth-production-despite-pr-nd-decline-sales-revenue-up-70-yoy>; MP Materials (NYSE:MP); Heavy rare earth separation at Mountain Pass extended; 917 t NdPr oxide in Q1 2026 (+63% y/y); 10X magnet plant in Texas under construction; adds Dy+Tb target over 200 t/yr (reported); capex unknown here; 2026-2028; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Energy Fuels (NYSE American/TSX:UUUU); White Mesa Mill separation circuit up to 10,000 t monazite; mineral sands feed (Donald, Vara Mada, Bahia, Kwale) and Australian Strategic Materials acquisition; adds up to 10,000 t monazite processing; capex unknown here; 2025-2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm>
6. **Qualification and lead times**: No customer qualification at the mine level; the concentrate is sold to a separation plant under offtake, with specs on REO grade, thorium/uranium content, impurities (Fe, P, Ca, F) and the Nd/Pr/Dy/Tb distribution. Real gating items are environmental, radioactive-materials (thorium) licences and the separation plant being built and optimised for that specific feed. Feed-specific separation flowsheets are tuned per ore.; lead time Greenfield mine to first concentrate typically 7-15 years including permitting; Arafura Nolans: FID May 2026, construction from Sept 2026, first production targeted mid-2029 (about 3 years from FID). Brownfield by-product (monazite from existing mineral sands) can be faster. [hypothesis] <https://www.miningweekly.com/article/australias-arafura-approves-16-billion-rare-earths-project-2026-05-21>
7. **Substitutes**: Recycled magnet swarf and end-of-life magnets as feed (REEcycle, USA Rare Earth, others): Real but small before 2030; limited by collection volume (EV and wind magnets still in service) and only returns NdPr/Dy already in circulation. [hypothesis]; Rare-earth-free or reduced-heavy-rare-earth magnets (ferrite, iron nitride, grain-boundary diffusion to cut Dy/Tb, Ce/La substitution, wound-rotor and induction motors): Works for many EV and industrial motors with efficiency/size penalty; poor fit for high-temperature defense and aerospace and for compact servo motors. Does not remove NdPr demand. [hypothesis]; Alternative ore sources: Greenland eudialyte (Tanbreez), Brazil/Malaysia ionic clay, coal-related materials (Ramaco Brook Mine), Mkango Songwe, phosphate/tailings: All pre-production or early; none yet significant against China's ionic clay heavy rare earth supply. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: MP Materials ended concentrate sales to China in July 2025 to align with DoW agreements and now has a 10-year NdPr price floor from Oct 1 2025 to Dec 31 2035 on NdPr products including concentrate, oxide and metal. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Western heavy rare earth scarcity is leading to bill-and-hold sales of mixed heavy products to defense: MP booked $31.6M of a mixed heavy rare earth product (Sm, Eu, Gd and others) sold to a US aerospace and defense customer. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Lynas-JARE long-term deal (March 2026) gives JARE rights to at least 50% of Lynas heavy rare earth output with floor price and profit sharing; China imposed export controls on MP and USA Rare Earth; unverified source claims Dy and Tb prices outside China rose several-fold. (2026-03) [hypothesis] <https://news.metal.com/newscontent/103808279-lynas-and-jare-sign-long-term-rare-earth-supply-deal-with-floor-price-and-profit-sharing-mechanismssmm-analysis>; Shortage: Iluka signed a four-year supply deal (June 2026) for 1,200 t of magnet rare earth oxides from its Eneabba refinery; Energy Fuels will buy 100% of Donald project concentrate under a life-of-mine offtake. (2026-06) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm>; Pricing: Western producers have government-set floors (MP NdPr floor to 2035; Lynas-JARE floor) which shows prices outside China are administered above the Chinese domestic level; exact $/kg floor not confirmed here (MP's floor was $110/kg NdPr in the 2025 announcement, from memory). (2026) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Separation plants able to process each concentrate type (heavy rare earth capable) (process; constrained: yes); Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China (raw_material; constrained: yes); Radioactive tailings handling and licensing (thorium/uranium in monazite) (service; constrained: unknown); Heavy mineral sands mining (source of by-product monazite) (raw_material; constrained: no; terminal: Mined ore; monazite is a by-product of titanium and zircon mining.)
10. **Expansion equipment**: Mining, grinding and flotation equipment and reagents (equipment; constrained: no; terminal: Generic mining and mineral processing equipment (mills, flotation cells, magnetic separators) with many suppliers.)

### L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) (`rare-earth-separation`)

Claims by class: verified 4, calculated 1, management_projection 7, hypothesis 10, unknown 1 | priority high

1. **Product**: Separated rare-earth oxides at 99.5% to 99.99% purity as powder: NdPr oxide (Nd2O3 plus Pr6O11, usually 99.5% min, with low Fe, Ca, Cl and radioactive content) for magnet metal and alloy; Dy2O3 and Tb4O7 (99.5% to 99.9%) for grain-boundary diffusion and alloying; Sm2O3 (99.9%) for samarium metal. Input is mixed rare-earth carbonate (MREC), monazite or bastnaesite concentrate, or xenotime and ionic-clay carbonate.
2. **Demand growth to 2030**: Not found in a primary source in this pass. Direction: demand for NdPr oxide and heavy rare earths outside China is being pulled by government-backed magnet plants (MP 10X, USA Rare Earth Stillwater, Vulcan Elements) and by price-floor offtakes. Energy Fuels and Lynas planned volumes of roughly 6,000 and 10,800 tonnes per year of NdPr each by about 2029 imply an ex-China NdPr supply target of tens of thousands of tonnes, but no demand forecast was verified. (No market-size source was opened; the figures quoted are company supply plans, not demand forecasts. Needs an IEA, Adamas or Benchmark figure.) [unknown]
3. **Makers**: 9 makers: 2 keep, 4 keep_flagged, 3 not_checked; listed: Lynas Rare Earths (ASX:LYC), MP Materials Corp. (NYSE:MP), Energy Fuels Inc. (NYSE American / TSX:UUUU), Neo Performance Materials (Silmet, Estonia) (TSX:NEO), Solvay rare earths, La Rochelle (subsidiary), Chinese separators (China Northern Rare Earth SSE:600111, Shenghe Resources SSE:600392, China Rare Earth Group, Xiamen Tungsten SSE:600549, Guangsheng and others) (SSE / SZSE:600111 / 600392 / 600549)
4. **Capacity**: Ex-China separated NdPr oxide, order of 6,000 to 8,000 tonnes per year run-rate in H2 2026: Lynas 2,082 t NdPr in the September 2026 quarter (about 8,300 t/yr annualised); MP Materials 840 to 917 t per quarter in H1 2026 (about 3,400 to 3,700 t/yr); Energy Fuels Phase 1 design 850 to 1,000 t/yr. Neo Silmet adds a smaller amount. Heavy rare earths ex-China: Lynas 23 t Dy plus Tb in the September 2026 quarter; MP and Energy Fuels at commissioning or pilot scale. (2,082 t x 4 = 8,328 t/yr (Lynas); MP 840 to 917 t x 4 = 3,360 to 3,668 t/yr. Lynas and MP are summed only as an upper-bound order of magnitude and overlap in no way. Lynas figures come from a web search summary (hypothesis-grade), MP's from its release as summarised by search; Energy Fuels from its 10-Q (verified). China's separation capacity not quantified here.) [calculated] <https://www.engineeringnews.co.za/article/lynas-posts-67-higher-rare-earth-oxide-output-in-q3-2026-04-21>
5. **Capacity expansions**: MP Materials; Heavy rare earth separation circuit at Mountain Pass (Dy, Tb); commissioning said to begin in Q2 2026; also magnet recycling with Apple plus 10X magnet plant in Northlake, Texas (construction started spring 2026); 2026 capex guidance $500 to 600 million; adds unknown; capex $500 to 600 million total 2026 capex guidance (web summary); HREE commissioning 2026 (status of Dy and Tb output unconfirmed); under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Energy Fuels; Phase 2 separation circuit at White Mesa Mill to reach about 6,000 t/yr separated NdPr and 200 to 300 t/yr Tb plus Dy in total, using Vara Mada, Bahia and Donald monazite; acquired Australian Strategic Materials (completed 28 Aug 2026) adding the Korean Metals Plant for NdPr, Dy and Tb metals and NdFeB alloy; adds about 5,000 t/yr NdPr above Phase 1 (6,000 minus about 1,000); capex unknown; Phase 2 2029; feed projects 2028 to 2030; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; USA Rare Earth; Consolidated rare earth separation plant (own), plus Less Common Metals (UK, acquired), France LCM plant, Stillwater OK magnet plant, Blacksburg SC facility; adds unknown; capex unknown; early 2028; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Lynas Rare Earths; Expansion of heavy rare earth separation circuit in Malaysia announced 29 Oct 2025; target 900 t per month NdPr nameplate; Texas plans not verified; adds 900 t/month NdPr target equals 10,800 t/yr (calculated); capex unknown; unknown; under_construction [management_projection] <https://announcements.asx.com.au/asxpdf/20260421/pdf/06ypfwgh3p6xmg.pdf>; Mkango Rare Earths (Maginito) via SPAC Crown PropTech; Pulawy, Poland rare earth separation plant to make NdPr oxide, described as in early stages of development and not constructed; business combination agreement amended 2 Sep 2026; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026123708/ea031332301ex99-1.htm>; REalloys; Contracted about 80% of the output of the Saskatchewan Research Council's rare earth processing facility (REPF) on a cost-plus basis; NdPr metallisation capability from Q1 2027; adds unknown; capex unknown; Q1 2027; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Rare Element Resources; Demonstration plant to produce up to 10 tons of NdPr oxide; adds 10 t NdPr oxide demonstration; capex unknown; unknown; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000018/reemf-20260930x10q.htm>; Aclara Resources; Heavy rare earth separation facility at Port of Vinton, Louisiana, reported at $277 million investment (local-government statement in an unrelated 8-K); not independently verified; adds unknown; capex $277 million (as stated in snippet); unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1849867/000184986726000005/clst-20260407xex99d2.htm>
6. **Qualification and lead times**: Customers (magnet makers, metal makers) qualify each oxide source on chemical purity (Nd plus Pr content, impurities Fe, Ca, Si, Cl, F, thorium and uranium), particle size and lot-to-lot consistency, then make test alloys and magnets and test magnet properties and traceability. US defence customers add origin rules (no Chinese-origin material in defence supply). Heavy oxides for grain-boundary diffusion are qualified in the same way. Heavy rare earth separation needs further pilot-scale proof.; lead time Typically 12 to 24 months of customer sampling for a new oxide source (hypothesis). New separation plants take 3 to 5 years from financing to nameplate: Energy Fuels' Phase 1 circuit needed modifications in 2024 and Phase 2 is planned for 2029; USA Rare Earth does not expect its consolidated separation plant before early 2028; Lynas Malaysia has been ramping toward 900 t/month NdPr for years. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Buy separated oxide from China (current default): Cheapest and largest, but Chinese export controls on Dy and Tb and separation technology remain in force; the suspension of other measures was extended to 10 January 2027. Ex-China buyers face a large price premium (see shortage evidence). [hypothesis]; Recycle magnet swarf and end-of-life magnets (MP-Apple Mountain Pass recycling, Noveon, Cyclic, HyProMag type) so less new separation is needed: Real but small before 2030; recycled feed still needs separation or direct alloy re-melt. MP says its recycling will have dedicated NdPr and heavy separation capacity. [hypothesis]; Use less or no Dy and Tb (grain-boundary diffusion, cerium or lanthanum substitution, ferrite or iron-nitride or induction motors): Reduces heavy-rare-earth need per magnet but not NdPr need; rare-earth-free motors lose power density, so partial substitute for EV, none for defence. [hypothesis]; Direct processing of ionic-clay or monazite by non-solvent-extraction routes (ion exchange, chromatography, membrane): Pilot scale (Ucore RapidSX, Aclara and others); unproven at tonnage. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ex-China heavy rare earth prices have decoupled from China: Benchmark reports dysprosium oxide CIF Europe about 16.3 times China's delivered price at the end of Q3 2026 and the September average at about $3,500 per kg Dy and $6,745 per kg Tb (web summary, not opened). [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Shortage: China pushed back the end of its suspension of some export controls from 10 November 2026 to 10 January 2027; controls on seven heavy elements including Dy and Tb stay in force. [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027>; Shortage: US government price floor on MP's NdPr products from 1 October 2025 to 31 December 2035; upfront asset $221.1 million, net $176.8 million at 30 Sep 2026. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: MP booked a $31.6 million bill-and-hold sale of mixed heavy rare earth product (Sm, Eu, Gd and others) to a US aerospace and defence customer, with a gadolinium supply agreement. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: USA Rare Earth Pela Ema offtake pays contractual floor prices for payable rare earths with upside above market index; separated oxide purchase price = floor price times delivered quantity. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Lynas disclosed a firm offtake of 5,000 t per year of NdPr with a US$110 per kg floor with a Japanese partner (April 2026 quarterly), per web summary. [hypothesis] <https://announcements.asx.com.au/asxpdf/20260421/pdf/06ypfwgh3p6xmg.pdf>; Pricing: Ex-China heavy rare earth oxide prices are an order of magnitude above Chinese domestic prices (Dy about 16 times); ex-China separators with heavy capacity have pricing power until China relaxes controls. (2026-10) [hypothesis] <https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review>; Pricing: Government price floors turn ex-China NdPr into a guaranteed-price product for the producers who have them (MP through 2035; USA Rare Earth offtake floors; Lynas Japanese offtake floor). (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Rare earth mining and concentrate (bastnasite, monazite, ionic clays, xenotime, MREC) (raw_material; constrained: yes); Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) (raw_material; constrained: yes); Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic (chemical; constrained: yes); Thorium and uranium residue handling and radioactive waste permits for monazite processing (service; constrained: yes); Magnet swarf and end-of-life magnet scrap as separation feed (raw_material; constrained: unknown); Policy layer: China export controls, US price floors and offtakes, allied funding (service; constrained: yes); Hydrochloric acid, oxalic acid, sodium hydroxide, soda ash, ammonia (chemical; constrained: no; terminal: Commodity chemicals)
10. **Expansion equipment**: Solvent extraction equipment (mixer-settlers, columns), calcination kilns and engineering (equipment; constrained: yes)

### L3 Samarium oxide and samarium metal (`samarium-oxide-metal`)

Claims by class: verified 4, management_projection 1, hypothesis 10, unknown 2 | priority high

1. **Product**: Samarium oxide (Sm2O3) at 99.5 to 99.9 percent (3N to 3N5) purity, low in other rare earths such as Nd, Gd and Eu, as powder; and samarium metal ingot or distilled lump at 99.5 percent or higher rare-earth purity, with controlled oxygen, calcium and tantalum contamination, supplied to SmCo alloy casters and powder makers. Alloy-ready Sm-Co master alloy is a separate node (cobalt-for-smco).
2. **Demand growth to 2030**: Unknown in tonnes. SmCo is a niche (a few thousand tonnes of magnets per year, hypothesis), so Sm demand is of order low thousands of tonnes oxide; defense procurement rules (no China-origin SmCo for DoW) and humanoid/drone/aerospace actuators are the stated growth drivers. No sourced 2030 figure found. (No source found in this pass giving samarium tonnage or 2030 forecast; USAR 10-Q (2026-11-12) says future US restrictions are expected to prohibit DoW buying SmCo/NdFeB magnets mined, refined or produced in China, which creates non-Chinese demand but is not quantified.) [unknown] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: China Northern Rare Earth (Group) High-Tech (SSE:600111), Shenghe Resources Holding (SSE:600392), Lynas Rare Earths (ASX:LYC), USA Rare Earth (incl. Less Common Metals Ltd, UK) (Nasdaq:USAR), Neo Performance Materials (TSX:NEO), USA Rare Earth (Stillwater magnet plant, Less Common Metals) (Nasdaq:USAR)
4. **Capacity**: Unknown. Global Sm oxide capacity is overwhelmingly Chinese (not quantified here). Outside China: Lynas has begun commercial Sm oxide at Kuantan, Malaysia (rate not found); MP Materials is building Sm oxide separation at Mountain Pass; ReElement reports 99.9 percent Sm oxide; Less Common Metals (UK) makes Sm metal but USAR says its Sm metal feed is limited. (No tonnage figure found for any maker in this pass.) [unknown] <https://news.metal.com/en/newscontent/103817505-Lynas-Produces-Samarium-Oxide-in-Malaysia-Expanding-Rare-Earth-Production-Beyond-China>
5. **Capacity expansions**: MP Materials (NYSE:MP); Extend heavy-rare-earth refining at Mountain Pass to include samarium oxide separation, funded by a USD 150.0m, 12-year, 5.38 percent unsecured promissory note to the Department of War (Samarium Project Loan, issued August 2025, maturing 2037); also recommission chlor-alkali facilities.; adds Not stated; capex USD 150.0m loan; Loan Aug 2025; project status in progress as of 10-Q Q3 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Lynas Rare Earths (ASX:LYC); First on-spec samarium oxide at Lynas Malaysia heavy rare earths separation facility, part of the October 2025 phased heavy-RE expansion.; adds Not found; capex Not found; March 2026; completed [hypothesis] <https://www.miningweekly.com/article/lynas-expands-heavy-rare-earths-suite-with-first-samarium-production-2026-03-19>; ReElement Technologies (private); Announced high-purity (over 99.9 percent) samarium oxide from recycled material and ore to feed SmCo magnet materials.; adds Not found; capex Not found; 2026; unknown [hypothesis] <https://news.metal.com/newscontent/103739107-reelement-achieves-high-purity-samarium-oxide-production-expands-rare-earth-magnet-ventures>; REalloys Inc. (Nasdaq:ALOY); Evaluating opportunities to produce yttrium, samarium and gadolinium oxides for defense and technology markets.; adds Not stated; capex Not stated; Evaluation stage per 10-Q Q3 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; USA Rare Earth (Nasdaq:USAR); Heavy rare earth hydrometallurgy plant in Colorado targeting oxide production in Q3 2026 (headline only; Sm not confirmed); Less Common Metals expansion in UK and planned LCM facility in France.; adds Not found; capex Not found; 2026; unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
6. **Qualification and lead times**: Aerospace and defense SmCo makers qualify the Sm metal lot by lot (rare-earth purity, oxygen and calcium, absence of Nd/Gd/Eu) and, for DoW customers, need non-Chinese origin traceability (DFARS 252.225-7052 style rules; stated by USAR as expected restrictions). Magnet alloys must be re-qualified when the metal source changes. Specific lead times not found.; lead time Unknown; hypothesis: 6 to 18 months for a new Sm metal source at a defense magnet maker. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Neodymium-iron-boron magnets with dysprosium/terbium for high temperature: Partial. Works to about 200 C but not the 300 to 350 C and corrosion/vacuum conditions where SmCo is used; also depends on China for Dy/Tb. [hypothesis]; Alnico (aluminium-nickel-cobalt) magnets: Old technology, high temperature capable but much weaker; redesign needed. Still uses cobalt. [hypothesis]; Recycled samarium from SmCo swarf and scrap magnets: Feasible and under development (ReElement reports Sm oxide from recycled feed per trade press) but volumes small. [hypothesis]; Iron nitride or other rare-earth-free magnets: Not commercial for high-temperature defense motors yet. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Non-Chinese samarium metal feedstock is limited and USAR faces higher costs, delays and competition for dysprosium, samarium and gadolinium outside China. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Allegro Microsystems says Chinese export restrictions including samarium have disrupted its ability to reliably source materials for magnetic sensors. [verified] <https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm>; Shortage: S&P Global (Oct 2026) says China's controls have effectively halted exports of Sm and Gd products to US and Japan; structural cost of Sm oxide estimated USD 3-4/kg by 2028 (cost, not price). Western prices reported far above Chinese (per engine lead); no price quote found. [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20SEG%20-%20Oct26.pdf>; Shortage: US government funding as a price/supply signal: USD 150m DoW loan to MP specifically for samarium oxide separation. [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Pricing: Non-Chinese suppliers have pricing power only in the sense that Western Sm prices are a multiple of Chinese domestic prices; no figure verified. (2026-12) [hypothesis] <https://news.metal.com/en/newscontent/103817739-In-the-Market-Although-Rare-Earth-Prices-Outside-China-Fell-Premiums-Remained-Significant-Industrially-Lynas-Aggressivel>
9. **Inputs (suppliers to the makers)**: Rare earth separation and refining (solvent extraction to Sm oxide) (process; constrained: yes); Metallothermic reduction and vacuum distillation of Sm metal (lanthanum or calcium reductant, tantalum crucibles) (process; constrained: yes); Sm-bearing concentrate (monazite, ionic clays, bastnasite, SEG carbonate) (raw_material; constrained: unknown; terminal: Mined ore.)
10. **Expansion equipment**: Extractants, acids, chlor-alkali (HCl, NaOH) and mixer-settler equipment for Sm separation (equipment; constrained: unknown); Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal (equipment; constrained: unknown)
- Import warning: samarium-oxide-metal.maker MP Materials.agreements[0]: class 'loan' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L4 Alloy-grade cobalt refining outside China (`alloy-grade-cobalt-refining`)

Claims by class: verified 2, hypothesis 7, unknown 1 | priority medium

1. **Product**: Refined cobalt metal, about 99.8% Co minimum (cathode, rounds, briquettes or crushed cathode), low in S, C, Si and Fe-group impurities, for vacuum induction melting into SmCo alloy (Sm2Co17 and SmCo5 compositions)
2. **Demand growth to 2030**: Unknown for this node. SmCo magnet demand is small (low thousands of tonnes per year worldwide) so its cobalt need is a small fraction of the roughly 220-300 kt global refined cobalt market. The relevant driver is defense and aerospace demand plus DFARS-compliant sourcing from 2027, which shifts demand to non-Chinese metal. No quantified figure found. (No source found giving SmCo cobalt demand growth. USA Rare Earth 10-K says DFARS 225.7018 bars covered SmCo and NdFeB magnets and materials from China from 1 January 2027.) [unknown] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
3. **Makers**: 7 makers: 7 not_checked; listed: Vale Base Metals (Vale S.A.) (NYSE:VALE), Sherritt International (TSX:S), Umicore (Euronext Brussels:UMI), Sumitomo Metal Mining (TSE:5713), Glencore (Nikkelverk Norway; Kokkola Finland) (LSE:GLEN), Electra Battery Materials (NASDAQ / TSX-V:ELBM)
4. **Capacity**: Vale produced 973 t refined cobalt metal (rounds) at Port Colborne and 2,266 t at Long Harbour in 2025 (about 3.2 kt). Vale Base Metals cobalt finished production was 2,650 t in 9M26. No total for other non-Chinese metal refiners (Sherritt, Umicore, Sumitomo Metal Mining, Glencore Nikkelverk, Jervois, others) found; alloy-grade share unknown. (Vale figures read from its 20-F and 6-K; other capacities not found, and rest-of-world total is not computed.) [verified] <https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm>
5. **Capacity expansions**: Electra Battery Materials (NASDAQ/TSX-V: ELBM); Temiskaming Shores, Ontario cobalt sulfate refinery (battery-grade, not alloy metal); design about 5,120 t/y contained cobalt, crystalliser up to 6,500 t/y. Feed: Glencore hydroxide supply through 2031, ERG 3,000 t/y hydroxide for three years from 2026. LG Energy Solution takes 60% of output to 2029. C$20 million federal funding May 2026.; adds about 5,120 t/y contained cobalt as sulfate; capex Fully funded Oct 2025 (amount not verified); partial commissioning Q4 2026, commercial production Q4 2027; under_construction [hypothesis] <https://www.miningweekly.com/article/cobalt-sulphate-refinery-canada-update-2026-09-04>
6. **Qualification and lead times**: SmCo magnet makers qualify cobalt lots by chemistry certificates and melt trials; aerospace and defense programs (AS9100, DFARS specialty-metals and magnet rules, material traceability) require known origin. No specific qualification time found; estimate is hypothesis.; lead time Unknown; magnet-maker qualification of a new cobalt source plausibly 6-18 months (hypothesis). New refinery build 3-5 years (Electra: construction restarted 2025, commercial production targeted Q4 2027). [hypothesis] <https://news.metal.com/newscontent/LDRMFRM2X3QTC4YN5RXMNHHFY74OR3TLTRDQ45Q-electra-advances-ontario-cobalt-refinery-toward-commissioning-targets-commercial-production-in-q4-2027>
7. **Substitutes**: Cobalt-free magnets: sintered or bonded NdFeB, ferrite, iron nitride: Partial. NdFeB cannot match SmCo above about 200-250 C or in corrosion- and radiation-sensitive uses, so defense and aerospace high-temperature motors keep SmCo. NdFeB is itself Chinese-dominated. [hypothesis]; Chinese-refined cobalt metal (cheaper, plentiful): Technically perfect substitute but barred for US defense programs from 2027 (DFARS 225.7018), and Chinese export-control and DRC-quota risk applies. [verified]; Recycled cobalt from superalloy scrap and SmCo swarf: Possible for part of demand; requires remelting and chemistry control. No volume data found. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: DRC replaced its export ban with annual export quotas on 16 Oct 2025, capped at 96,600 t for 2026 and 2027 (about half of 2024 exports); cobalt metal price reached about US$53,005/t by end of 2025 from near nine-year lows at the start of 2025. Later 2026 items describe weak downstream demand limiting upside, and quotas not used in H1 2026 forfeited into a strategic pool. (2026-07) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/071426-trade-review-lackluster-demand-to-cap-asian-cobalt-prices-in-q3-despite-dr-congo-supply-risks>; Shortage: Cobalt shortages driven by Congo curbs seen lasting through 2030 (headline). (2026) [hypothesis] <https://www.mining.com/web/cobalt-shortages-driven-by-congo-curbs-seen-lasting-through-2030>; Pricing: Cobalt metal price roughly quintupled-plus from 2025 low to about US$53,005/t by Dec 2025 after DRC curbs; non-Chinese metal refiners are by-product producers that benefit from price but do not control it. (2025-12-31) [hypothesis] <https://www.nasdaq.com/articles/cobalt-market-2025-year-end-review>
9. **Inputs (suppliers to the makers)**: Cobalt hydroxide, mixed sulfide and matte intermediates (DRC, Indonesia, Cuba, Finland) (raw_material; constrained: yes; terminal: Mined by-product intermediate; further decomposition is mining.)
10. **Expansion equipment**: SmCo vacuum induction melting and alloy making (process; constrained: unknown); Solvent extraction, electrowinning and hydrogen reduction plant equipment (equipment; constrained: unknown)

### L4 Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes (`fluoride-salts-neodymium-fluoride`)

Claims by class: verified 1, management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Neodymium fluoride / PrNd fluoride as dry low-oxygen powder (oxygen below about 1 wt% is the commonly cited metallization requirement; REalloys claims 0.34 wt% for its HF-free route, company claim), total rare earth oxide near 82-84%, matched Pr/Nd ratio, low Fe/Ca/moisture; high-purity LiF; fine-grain graphite anodes; W/Mo cathodes (separate nodes).
2. **Demand growth to 2030**: No standalone figure found. It tracks ex-China NdPr metal demand. S&P Global projects announced ex-China NdPr oxide capacity of 58 kt by 2028 but output of about 27 kt, about 25 kt below ex-China demand. (Search snippet of S&P Global NdPr market report (May 2026); not opened.) [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20NdPr%20-%2008052026.pdf>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: MP Materials Corp. (NYSE:MP), Chinese integrated separators and metal makers (China Northern Rare Earth SSE:600111; Shenghe SSE:600392; China Rare Earth Resources SZSE:000831) (public)
4. **Capacity**: Unknown. No ex-China NdF3 capacity figure found; China capacity not published in sources found. (Web search (Chinese and English) and SEC full-text found no tonnage.) [unknown]
5. **Capacity expansions**: REalloys Inc. (NASDAQ:ALOY); HF-free process producing metallization-grade rare earth fluoride; planned heavy rare earth metallization facility (Euclid, Ohio); announced [management_projection] <https://oilprice.com/Energy/Energy-General/New-Chemistry-Breakthrough-Could-Challenge-Chinas-Rare-Earth-Dominance.amp.html>
6. **Qualification and lead times**: Metal makers need low oxygen, low moisture and low Fe/Ca fluoride because impurities carry into alloy flake; HF handling and environmental permits; customer qualification of metal and alloy. Lead time not found; analysts say building fluorochemical capacity takes years (permitting, qualification).; lead time Years (analyst view, unquantified) [hypothesis] <https://rareearthexchanges.com/?p=188651>
7. **Substitutes**: Oxide-feed with in-situ fluorination or HF-free routes (REalloys claim): Early; company-reported lab results only [hypothesis]; Calciothermic reduction of fluorides or oxides (used for Dy/Tb): Used for heavy rare earths, not a drop-in for NdPr bulk [hypothesis]; Recycled magnet alloy and rare-earth-free magnets: Partial, small volumes [hypothesis]
8. **Shortage and pricing evidence**: Shortage: USA Rare Earth: limited fluorination capacity outside China has constrained Less Common Metals production and its feedstock for the Stillwater magnet plant; dependent on third parties for fluorination with few non-China providers. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Anhydrous hydrofluoric acid and fluorinating agents (chemical; constrained: unknown); Fine-grain and extruded graphite anodes and cell lining (material; constrained: unknown); Tungsten and molybdenum cathodes and crucibles (component; constrained: unknown); Lithium fluoride (high purity) (chemical; constrained: unknown; terminal: Commodity salt)
10. **Expansion equipment**: Rare-earth metal electrolysis cells (equipment; constrained: unknown)

### L4 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) (`heavy-ree-feedstock-ionic-clay-monazite`)

Claims by class: verified 3, management_projection 4, hypothesis 6 | priority high

1. **Product**: Heavy-REE-rich intermediate: mixed rare earth carbonate (MREC, roughly 40 to 70 percent TREO, with a heavy fraction), xenotime or monazite heavy mineral concentrate (typically 40 to 60 percent TREO), or ionic clay leach precipitate. Sold by TREO content, the Dy and Tb share of TREO, and low thorium and uranium.
2. **Demand growth to 2030**: Not found for the feedstock itself. Dy and Tb oxide demand is tied to NdFeB magnet growth, commonly cited by industry at high single to low double digit percent per year. This is a hypothesis and not verified in this pass. (The web search budget ran out before I could source a feedstock-level forecast. A related SEC filing, IMC Rare Earths' 2026 resource update, shows price assumptions and not volume demand.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055154/ex96-1.htm>
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: Serra Verde Group (Pela Ema, Goias, Brazil) (Nasdaq:USAR), Energy Fuels Inc. (NYSE American / TSX:UUUU), MP Materials (NYSE:MP), Lynas Rare Earths (ASX:LYC)
4. **Capacity**: Non-China heavy-REE feedstock volume is not confirmed in this pass. Energy Fuels states that its Phase 1 circuit is designed for 8,000 to 10,000 t/yr of monazite and that a Q3 2026 expansion would add up to about 21 tpa Tb, 122 tpa Dy, 148 tpa Sm oxide (separation capacity, not feed). Planned Donald project output is about 9,000 tpa of monazite-xenotime concentrate (plan, not producing). (Company statements in its 10-Q. Feedstock tonnages for Serra Verde, Lynas and Iluka were not confirmed, so they stay unknown.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American/TSX:UUUU); Phase 1 separation expansion for heavy REE oxides at the White Mesa mill; Donald JV with Astron (fully permitted, development stage); Vara Mada (Madagascar) and Bahia (Brazil) as monazite feed projects; pending acquisition of Vacuumschmelze; adds Up to about 21 tpa Tb, 122 tpa Dy oxide (separation); Completion as early as Q1 (year cut off in the quote; probably 2027); under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; IperionX (ASX/Nasdaq:IPX); Tennessee study: heavy rare earth concentrate plus titanium minerals and zircon; adds About 5,287 tpa heavy rare earth concentrate in Phase 2 (study); 14-year staged development; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1898601/000114036126041117/ef20084556_ex99-1.htm>; IMC Rare Earths (IMC); Brazil ionic clay project; mixed carbonate samples, in-situ recovery trials, scoping study; adds unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055156/ex99-1.htm>
6. **Qualification and lead times**: Feedstock must be accepted by a particular separation plant: TREO grade, heavy fraction, impurities (Th, U, Fe, Al, Mn, sulphate), and a radioactive-material import and handling licence for monazite. Offtake terms and price floors are set by contract. In practice a new feed needs sample trials, pilot test work and plant tuning. Lead times were not sourced here and are probably 1 to 3 years (hypothesis).; lead time unknown, probably 1 to 3 years (hypothesis) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
7. **Substitutes**: Recycled magnet and swarf feed, which gives heavy REE without mining: Small volume today; MP Materials and REalloys describe recycling feedstock plans (verified only as plans) [hypothesis]; Reduced-heavy-REE magnets through grain-boundary diffusion, or Dy and Tb-free magnet designs: Cuts Dy and Tb use per magnet but does not remove it for high-temperature grades [hypothesis]; Other sources: hard-rock heavy REE deposits (Round Top, Tanbreez, Tennessee heavy concentrate) and Africa clays: All development stage in the filings found, none producing [verified]
8. **Shortage and pricing evidence**: Shortage: A 15-year price floor of US$575/kg Dy and US$2,050/kg Tb sits under the US-backed offtake for the Serra Verde ionic clay project (Apr 2026), alongside a US$110/kg NdPr floor. Floors are far above the 2025 assumptions (Dy US$229, Tb US$1,032) used by IMC. This points to pricing power and government support in heavy REE, but it is a second-hand report in a third party's filing. (2026-12-03) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055154/ex96-1.htm>; Shortage: MP Materials booked a US$31.6M bill-and-hold sale of a mixed heavy rare earth product (Sm, Eu, Gd and others) to a US customer in 2026. This shows heavy material is saleable at scale. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: The USAR filing says the Serra Verde offtake counterparty could fail to finalise debt financing and that the counterparty may have an option to buy the equity of the subsidiary that holds the Pela Ema mine. This is a contract risk, not a stated backlog. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Pricing: A 15-year Dy and Tb price floor under the Serra Verde offtake, as above (second-hand). [hypothesis] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055154/ex96-1.htm>
9. **Inputs (suppliers to the makers)**: Rare earth separation and refining outside China (process; constrained: yes); Ammonium sulfate / magnesium sulfate leach, oxalic acid and precipitants (chemical; constrained: no; terminal: Commodity chemicals); Radioactive tailings handling and licensing (Th, U in monazite) (service; constrained: unknown; terminal: Regulatory process); Heavy mineral sands mining (by-product monazite) (process; constrained: unknown); Myanmar Kachin and southern China ionic clay concentrate (raw_material; constrained: yes; terminal: Mined raw material controlled by China)
10. **Expansion equipment**: Leach, thickener, filter and mixer-settler equipment for clay and monazite plants (equipment; constrained: unknown)

### L4 Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China (`ionic-clay-heavy-rare-earth-feed`)

Claims by class: verified 3, management_projection 2, hypothesis 13, unknown 1 | priority high

1. **Product**: Heavy-rare-earth-bearing concentrate for separation: (a) mixed rare earth carbonate (MREC) from ion-adsorption clay leaching, typically 35-50% TREO carbonate containing Nd, Pr, Dy, Tb, Y; (b) xenotime (YPO4) or monazite-xenotime heavy mineral concentrate (about 30-60% TREO) from mineral sands or weathered granite. Key spec is Dy+Tb share of TREO and low uranium/thorium. Delivered to a separation plant.
2. **Demand growth to 2030**: Not found as a single sourced figure for Dy/Tb. A Nov 2026 investor deck cites about 447,000 t of global magnet rare earth oxide demand (year basis unconfirmed). Treat Dy/Tb growth as unknown. (No primary-source Dy/Tb 2030 demand figure retrieved. Directional: price floors of US$575/kg Dy and US$2,050/kg Tb in the Serra Verde offtake imply government expectation of sustained non-China demand.) [unknown] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026123708/ea031332301ex99-1.htm>
3. **Makers**: 11 makers: 1 keep, 7 keep_flagged, 3 not_checked; listed: USA Rare Earth, Inc. (Serra Verde Pela Ema mine) (Nasdaq:USAR), Lynas Rare Earths (ASX:LYC), Aclara Resources Inc. (TSX:ARA), Energy Fuels Inc. (NYSE American / TSX:UUUU), MP Materials Corp. (NYSE:MP), Critical Metals Corp. (Tanbreez, Greenland) (Nasdaq:CRML)
4. **Capacity**: Non-China ionic-clay MREC: only Serra Verde (Brazil) operating, Phase 1; press reports about 100 t/y oxides now, expanding toward 6,400 t/y TREO with roughly a third heavy. Lynas Malaysia separated only 8 t of Dy plus Tb in the quarter reported April 2026. Planned: Aclara Carina 191 t/y Dy+Tb, Lynas Malaysia about 114 t/y Dy oxide and 25 t/y Tb oxide, Energy Fuels Phase 1 expansion up to 122 t/y Dy and 21 t/y Tb oxide separation. (Press figures and company plans; no filed non-China Dy/Tb production total found. USGS MCS 2026 says no non-Chinese heavy rare earth operation had reached sustained commercial-scale output as of 2025.) [hypothesis] <https://www.mining.com/web/serra-verde-to-boost-output-of-scarce-rare-earths-amid-us-deal/>
5. **Capacity expansions**: USA Rare Earth (Serra Verde); Acquired Serra Verde (Pela Ema, Goias, Brazil) on 3 Sep 2026; Phase 1 heavy MREC sales to US SIIE began Nov 2026; expansion toward about 6,400 t/y TREO per press; adds Press: expansion toward 6,400 t/y oxides; capex Purchase price US$2,573.9m (US$300m cash, US$2,264.3m equity, US$9.6m rollover RSUs); Acquisition closed 2026-09-03; sales from Nov 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Lynas Rare Earths; Heavy rare earth separation plant at Gebeng, Malaysia, phased; first Dy oxide May 2025, Tb and Sm oxide in 2026; agreed to acquire Meteoric Resources (Caldeira ionic clay, Brazil); adds 5,000 t/y feed; about 114 t/y Dy oxide and 25 t/y Tb oxide at full output (press); capex unknown; initial suite within about two years of Oct 2025; under_construction [hypothesis] <https://news.metal.com/newscontent/103596663/Lynas-to-Build-Heavy-Rare-Earth-Plant-in-Malaysia-for-Supply-Chain-Diversification>; Aclara Resources (TSX:ARA); Carina ionic clay, Goias, Brazil, plus Project Dynamo heavy rare earth separation plant at Port of Vinton, Louisiana; about 200 t Dy and 30 t Tb planned; adds 191 t/y Dy+Tb at Carina (press); capex US$277m reported (Louisiana state release in Catalyst Bancorp 8-K exhibit); production target 2027; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1849867/000184986726000005/clst-20260407xex99d2.htm>; IMC Rare Earths (NYSE American: IMC); Itarantim and Mandim ionic clay, Brazil: resource upgrade to 1.93bn t, first indicated 125.8 Mt; 2.15 Mt REO in place; adds none (resource stage); capex unknown; resource Dec 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055156/ex99-1.htm>; Energy Fuels (NYSE American/TSX: UUUU); Approved Q3 2026 expansion of Phase 1 White Mesa heavy REE oxide separation; Donald (Australia JV) to deliver about 9,000 tpa monazite-xenotime concentrate; OSC conditional loan up to US$725m; adds up to approx 21 tpa Tb, 122 tpa Dy oxide; capex OSC loan up to US$725m, 20-year; construction approved Q3 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (NYSE: MP); Refining SEG+ stream at Mountain Pass; expects separated Tb and Dy by end 2026; adds unknown; capex unknown; end 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
6. **Qualification and lead times**: Concentrate must be accepted by a specific separation plant's flowsheet: Dy/Tb grade, impurity limits (U, Th, Fe, Al, Mn), consistent composition; metallurgical test work and pilot runs needed. Downstream, magnet makers and defense buyers qualify the separated oxide/metal and require non-Chinese origin and traceability. Feed to separation is typically locked by offtake contract before financing.; lead time Ionic clay project from discovery to production roughly 6-10 years (hypothesis); Aclara targets 2027; Serra Verde commercial MREC sales began Nov 2026. Separation plant build 2-4 years (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Chinese and Myanmar clay-derived Dy/Tb oxide (the incumbent, export-licensed): Cheaper in China but restricted for export since April 2025; ex-China prices far above domestic (Rotterdam Dy oxide reported US$3,400-4,200/kg vs about RMB1,580/kg in China). [hypothesis]; Other non-clay heavy sources: Energy Fuels monazite (Donald, Vara Mada, Bahia), Iluka Eneabba, Tanbreez eudialyte, Round Top, Atlas-Titan, Ramaco Brook Mine, Kipawa: Mostly pre-production; monazite is Nd/Pr rich with little Dy/Tb per tonne. [hypothesis]; Magnet recycling (swarf, end-of-life) recovering Dy/Tb: Growing but small relative to need; limited by collection volumes. [hypothesis]; Reduced- or zero-Dy magnet designs (grain-boundary diffusion, ferrite, Ce-substituted): Cuts Dy/Tb per magnet for many EV and industrial uses but not for high-temperature defense and aerospace magnets. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ex-China heavy rare earth prices far above Chinese domestic prices; Dy oxide about US$3,250/kg CIP North America in Sept 2026; Rotterdam reports US$3,400-4,200/kg (2026-09-18) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/091826-rare-earths-higher-priced-dysprosium-terbium-oxide-trade-the-focus-in-sept-cif-north-america-rees>; Shortage: Chinese Dy and Tb exports in January 2026 were 83% lower than January 2025 after April 2025 controls (2026) [hypothesis] <https://www.crugroup.com/en/communities/thought-leadership/2026/rare-earths-prices-reach-an-inflection-point-as-the-market-heats-up/>; Shortage: Heavy REE rarely commercial outside ionic clays in southern China and Myanmar; Myanmar Kachin supplies about 70% of China's HREE feedstock (2026-07-24) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm>; Shortage: US-backed floors NdPr US$110/kg, Dy US$575/kg, Tb US$2,050/kg (Serra Verde offtake, April 2026) versus 2025 price assumption Dy US$229/kg, Tb US$1,032/kg (2026-12-03) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2098395/000149315226055156/ex99-1.htm>; Shortage: 15-year 100% take-or-pay offtake of Serra Verde Phase 1 heavy MREC by US SIIE with price floors and upside sharing; counterparty equity option on Pela Ema holder on trigger events (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Pricing: Non-China Dy/Tb producers have pricing power: government floors set Dy at US$575/kg and Tb at US$2,050/kg and ex-China prices run multiples of Chinese domestic prices (2026) [hypothesis] <https://news.metal.com/newscontent/L47HKC3YQH4CK2WJLBCRTPTPKQQSUPQ6JPE74IQ-rare-earth-oxide-prices-surge-abroad-exceeding-domestic-chinese-levels-by-five-timessmm-analysis>
9. **Inputs (suppliers to the makers)**: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China (process; constrained: yes); Xenotime and monazite heavy mineral concentrate from mineral sands and hard rock (raw_material; constrained: yes; terminal: Mined ore); Myanmar Kachin and southern China ionic clay concentrate (incumbent feed) (raw_material; constrained: yes; terminal: Mined ore; policy-driven); Leaching salts and precipitants (ammonium or magnesium sulfate, sodium chloride, oxalic acid or soda ash) (chemical; constrained: no; terminal: Commodity chemicals)
10. **Expansion equipment**: Mining fleet, leach pads, thickeners, filter presses and precipitation plant (equipment; constrained: unknown)
- Import warning: ionic-clay-heavy-rare-earth-feed.maker USA Rare Earth, Inc. (Serra Verde Pela Ema mine).agreements[0]: class 'offtake' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) (`magnet-manufacturing-equipment`)

Claims by class: verified 2, hypothesis 9 | priority high

1. **Product**: Complete sintered NdFeB production line: strip-casting furnace (vacuum or argon induction melt, water-cooled copper wheel, flake 0.2-0.5 mm, hypothesis on spec), hydrogen decrepitation vessel, oxygen-free jet mill with classifier (D50 about 3-5 micrometres), inert-atmosphere field press (isostatic or die, 1.5-2 T aligning field), vacuum sintering furnaces (about 1,000-1,100 C, graphite or molybdenum hot zone) and post-sinter annealing and grain-boundary diffusion furnaces. Specifications are hypothesis from industry knowledge, not verified in a source I read.
2. **Demand growth to 2030**: Equipment demand follows magnet capacity: Chinese sintered NdFeB capacity about 380,000 t in 2025 rising toward 450,000 t by 2027 (analyst estimate); ex-China builds (MP Materials, USA Rare Earth, Noveon, Vulcan, eVAC, HyProMag, Neo Performance) add tens of thousands of tonnes by 2030. A 2030 equipment figure was not found. (Press snippet from a web search; not opened. IDTechEx cited in the same search says capacity will outstrip demand, utilisation falling to 59% by 2037, which means Chinese equipment orders may slow after the current build-out.) [hypothesis] <https://www.skillings.net/rare-earths-supply-chain-2026-magnet-capacity-reaches-300000-tonnes/>
3. **Makers**: 8 makers: 1 keep, 4 keep_flagged, 3 not_checked; listed: ULVAC, Inc. (TSE:6728), ALD Vacuum Technologies GmbH (owned by AMG Critical Materials) (Euronext Amsterdam:AMG), Hosokawa Micron Corp (Hosokawa Alpine jet mills) (TSE:6277), SECO/WARWICK S.A. (Warsaw:SWG), Chugai Ro Co. (TSE:1964)
4. **Capacity**: Equipment-maker output not found. Magnet capacity it serves: China about 380,000 t (2025, estimate); ex-China small (eVAC about 2,000 t/yr nameplate, MP Independence and USAR Stillwater ramping). (Equipment vendor shipment data is not public; no vendor capacity or backlog found in SEC filings or search.) [hypothesis] <https://www.skillings.net/rare-earths-supply-chain-2026-magnet-capacity-reaches-300000-tonnes/>
5. **Capacity expansions**: MP Materials (NYSE:MP); Independence (Fort Worth) magnet plant started NdFeB magnet manufacturing Dec 2025 and is being expanded; second 10X magnet plant at Northlake, Texas under construction since spring 2026. Machinery and equipment plus assets under construction rose to about $1.43B gross from $1.06B at Dec 2025; 9-month 2026 capex $471.8M (company-wide, not only magnet equipment).; adds 10X targets ~10,000 t/yr (company statement, not read here); capex $471.8M PP&E additions, 9M 2026 (company-wide); 10X construction began spring 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth (NASDAQ:USAR); Stillwater, OK sintered NdFeB line installed; Phase 1b equipment being procured; customer orders expected from Q2 2026; also Less Common Metals strip-casting lines and a planned 3,750 t/yr metal-making plant at Lacq, France (announced Jan 2026).; adds Lacq metal plant 3,750 t/yr; Stillwater magnet capacity not extracted; capex unknown; 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>; Jinlong Rare Earth (China, Baotou); Phase II to reach 10,000 t magnets by Dec 2026 using automated equipment systems; adds 10,000 t total; capex unknown; Dec 2026; unknown [hypothesis] <https://rareearthexchanges.com/news/china-tightens-its-grip-new-10000-ton-magnet-hub-signals-deeper-control-of-the-global-tech-supply-chain/>; Dongci subsidiary, Tianhe Magnetics, HyProMag USA, eVAC; Chinese NdFeB expansions (Dongci RMB 424M, Tianhe RMB 850M project) and ex-China projects (HyProMag USA Texas hub procuring long-lead equipment; eVAC about 2,000 t/yr running since 2025); adds unknown; capex RMB 424M; RMB 850M; 2025-2026; unknown [hypothesis] <https://news.metal.com/newscontent/103400744/The-subsidiary-of-Dongci-expands-production-capacity-of-NdFeB-with-an-investment-of-424-million>
6. **Qualification and lead times**: The equipment itself is generic-industrial but process-critical: oxygen below roughly 1,000-2,000 ppm in the powder path, tight particle size distribution, uniform temperature in sintering. Magnet customers (automotive, defense) qualify the magnet and process, not the machine, so a new line needs months of process tuning and PPAP/IATF 16949 or defense (DFARS) qualification before volume sales. USAR states it is still installing and qualifying lines and expects first customer orders in Q2 2026.; lead time Not found for equipment; MP Materials reports Independence made first NdFeB in Dec 2025 and 10X construction began spring 2026. Furnace and mill lead times estimated 9-18 months (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
7. **Substitutes**: Buy Chinese-made lines (cheapest, most experienced vendors, but subject to Chinese technology and equipment export controls): Already how most ex-China plants were equipped; a press report says Western plants mostly already took delivery, but follow-on lines are exposed to licensing. [hypothesis]; Japanese or European furnaces and jet mills (ULVAC, Ipsen, SECO/WARWICK, ALD, Hosokawa Alpine, Netzsch) integrated by in-house process engineering: Feasible for furnaces and mills; strip casters, HD and field presses are niche, with few non-Chinese vendors (hypothesis). [hypothesis]; Alternative routes: bonded NdFeB, hot-deformed magnets, ferrite, or recycling by hydrogen processing (HPMS) reuse HD and jet-milling steps: Different equipment; bonded and hot-deformed need little of this line; recycling reuses the HD and mill stages. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No direct evidence of an equipment shortage or price increase found. Indirect: China's controls on magnet technology and equipment (Dec 2023, widened Oct 2025) restrict outsiders from copying or buying know-how; press says Western plants already took delivery of most needed equipment. [hypothesis] <https://www.csis.org/analysis/chinas-new-rare-earth-and-magnet-restrictions-threaten-us-defense-supply-chains>
9. **Inputs (suppliers to the makers)**: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown)
10. **Expansion equipment**: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) (equipment; constrained: unknown); Oxygen-free jet mills and classifiers (equipment; constrained: unknown); Strip casters, hydrogen decrepitation and field presses (equipment; constrained: yes)

### L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) (`magnet-recycling-alternatives`)

Claims by class: verified 3, management_projection 4, hypothesis 10 | priority medium

1. **Product**: Recycled NdFeB feed: (a) alloy powder from hydrogen processing of swarf and end-of-life magnets, and (b) separated NdPr/Dy/Tb oxides or mixed rare earth oxide from chemical recovery. Alternatives: Sr/Ba ferrite magnets; iron nitride (alpha-double-prime Fe16N2) magnets; low- or zero-dysprosium NdFeB (hot-deformed, grain-boundary-diffused, La/Ce-substituted grades).
2. **Demand growth to 2030**: No consolidated demand figure found. Announced recycling capacity is in the low thousands of tonnes per year by 2030 (HyProMag scenario about 4,192 t/yr of finished magnets by 2034); Niron targets 1,500 t/yr iron nitride from early 2027 and up to 10,000 t/yr from a later Alabama campus. Share of total NdFeB demand unknown. (Company targets reported in trade press; no independent market study read.) [management_projection] <https://www.engineeringnews.co.za/article/scrap-recycler-hypromag-outlines-three-plant-scenario-to-increase-rare-earth-magnet-output-four-fold-2026-10-27>
3. **Makers**: 14 makers: 1 keep, 4 keep_flagged, 9 not_checked; listed: MP Materials Corp. (NYSE:MP), USA Rare Earth, Inc. (Nasdaq:USAR), REalloys Inc. (Nasdaq:ALOY), American Resources Corp (ReElement Technologies) (Nasdaq:AREC), Daido Steel (Daido Electronics) (TSE:5471), CoTec Holdings Corp. (TSX-V:CTH)
4. **Capacity**: Design or permitted, not proven output: HyProMag Pforzheim Germany up to 750 t/yr (commercial ops from April 2026 per one source); HyProMag UK Tyseley 300 t/yr; HyProMag USA Texas about 750 t/yr, 1H 2027; Cyclic Materials South Carolina 600 t/yr mixed oxide scaling to 1,800 (another source says 6,000 t, conflicting); Carester Caremag Lacq 800 t NdPr, 500 t Dy, 100 t Tb oxide per year fully ramped, commissioning Q4 2026. Iron nitride: Niron pilot over 5 t/yr; Sartell 1,500 t/yr from early 2027. One analysis puts Cyclic recovery at 41% and Europe magnet recycling below 1% of supply. (Trade press and snippets; only Carester capacity appears in an SEC filing (company statement).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>
5. **Capacity expansions**: MP Materials (NYSE:MP); Scaled magnet recycling at Mountain Pass with dedicated NdPr and heavy rare earth separation; recycled-feed magnets from Independence for Apple; capex Part of $500 million Apple partnership (headline value); announced July 2025; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; HyProMag / Mkango; Pforzheim DE up to 750 t/yr; Tyseley UK 300 t/yr; Texas 750 t/yr; scenario about 4,192 t/yr by 2034; capex unknown; Germany 2026, USA 1H 2027; under_construction [hypothesis] <https://www.engineeringnews.co.za/article/scrap-recycler-hypromag-outlines-three-plant-scenario-to-increase-rare-earth-magnet-output-four-fold-2026-10-27>; Cyclic Materials (private); South Carolina 600 to 1,800 t/yr mixed oxide; Schkopau Germany plant planned; capex unknown; unknown; announced [hypothesis] <https://www.fastmarkets.com/insights/cyclic-materials-picks-germany-for-first-european-rare-earth-magnet-recycling-facility/>; Carester (private, France); Caremag Lacq: recycling plus heavy rare earth separation, 800 t NdPr / 500 t Dy / 100 t Tb oxide per year; capex unknown; commissioning Q4 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>; REEcycle (to list via Nasdaq HCAC); Duncan, Oklahoma demonstration plant; 160 tpa mixed rare earth oxide sized plant; Drive Disassembly Machine; capex unknown; demo plant late 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/2079013/000182912626010706/hallchadwickacq_ex99-1.htm>; Niron Magnetics (private); Sartell MN 1,500 t/yr iron nitride early 2027; Alabama campus up to 10,000 t/yr; capex about $1.8 billion Alabama (press); $150 million loan for Sartell reported by Argus, lender unclear; Sartell early 2027; under_construction [hypothesis] <https://www.axios.com/local/twin-cities/2026/10/22/niron-magnetics-plant-selection-state>
6. **Qualification and lead times**: Recycled alloy or oxide must meet the same oxygen, carbon and composition specs as virgin material; magnets are then re-qualified by each motor maker (automotive and defense traceability; typically 12-24 months, hypothesis). Apple has contracted 100% recycled-content magnets. Iron nitride needs full motor redesign and qualification because its energy product is lower than NdFeB.; lead time Recycling plants announced 2024-2025 reach commissioning only in 2026-2027 (about 2-3 years). Niron: groundbreaking Sept 2025, operation early 2027. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000119312525159093/d904727dex991.htm>
7. **Substitutes**: Ferrite magnets: Mature and cheap but roughly one-eighth the strength; motors get larger and heavier. Fine for many fans and small motors, not compact high-power uses. [hypothesis]; Iron nitride (Niron): Between ferrite and NdFeB in strength; first plant 1,500 t/yr from 2027, tiny against NdFeB demand through 2030. [hypothesis]; Heavy-rare-earth-free NdFeB (Daido hot-deformed; Toyota La/Ce substitution; grain-boundary diffusion): Already in mass production for hybrid traction motors per Daido; cuts Dy/Tb need strongly but still needs Nd and Pr. Toyota claimed up to 50% Nd reduction in 2018. [hypothesis]; Magnet-free motor designs (wound-rotor, induction, switched reluctance): Used by some EV makers; lower efficiency or power density; not researched here. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Apple committed to US-made magnets from 100% recycled feedstock; MP to install scaled recycling at Mountain Pass; $500 million partnership. (2025-07-15) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000119312525159093/d904727dex991.htm>; Shortage: USA Rare Earth signed definitive agreements for about 13.6% minority stakes each in Carester, whose Caremag plant recycles magnets and separates heavy rare earths. (2026-07-23) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>; Shortage: Capital is flowing to recyclers via SPAC listings (REEcycle with HCAC approved Dec 2026; Mkango/HyProMag with Crown PropTech, F-4 effective Nov 2026); this shows interest, not shortage pricing. (2026-12-10) [verified] <https://www.sec.gov/Archives/edgar/data/2079013/000182912626013364/hallchadwick_ex99-1.htm>; Pricing: No recycler pricing power evidenced; recycled output is a price-taker against NdPr oxide, with value coming from offtakes (Apple) and government support. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Magnet swarf and end-of-life magnet scrap (feed) (raw_material; constrained: yes); Solvent extraction and chromatography for recycled mixed oxide separation (process; constrained: unknown); High-purity iron powder and ammonia for iron nitride; iron oxide and strontium carbonate for ferrite (raw_material; constrained: no; terminal: Commodity raw materials.)
10. **Expansion equipment**: Hydrogen processing (HPMS) furnaces and drive disassembly machines (equipment; constrained: unknown)

### L4 Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic (`rare-earth-extractants-acids`)

Claims by class: verified 2, management_projection 2, hypothesis 8, unknown 1 | priority high

1. **Product**: Organic extractants for rare-earth SX. Acidic organophosphorus types: P507 (EHEHPA, PC88A equivalent), D2EHPA (P204) and Cyanex 572 and 801. Naphthenic or carboxylic acid for yttrium and heavy-rare-earth work. Needs high purity and low-impurity grade, supplied in drums or totes and diluted in kerosene. Also the commodity reagents, namely 31-33% HCl, 50% NaOH or ammonia, and battery or oxide-precursor-grade oxalic acid.
2. **Demand growth to 2030**: Unknown in tonnes. Extractant demand scales with ex-China separated oxide output. Announced ex-China NdPr and heavy-rare-earth separation additions imply several-fold growth from a small base. Reagent demand is a small fraction of oxide value. (No source found giving extractant tonnage. Inference from separation expansions: MP's 10X facility, heavy-rare-earth refining, and Lynas, Energy Fuels, Neo and USA Rare Earth plans. MP's 10-K says it will recommission its chlor-alkali plant to make raw materials for separations.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: Syensqo (Cyanex phosphinic and phosphonic extractants) (Euronext Brussels:SYENS), Chlor-alkali majors: Olin, OxyChem, Westlake, Dow (HCl and caustic) (NYSE:OLN / WLK / DOW)
4. **Capacity**: Unknown. No ex-China extractant capacity figure found. Cyanex capacity at Syensqo is not disclosed. The one market figure found is that China consumes over 80% of extractants (web summary). (No filing quantifies extractant production. A market-report snippet states China's share.) [unknown] <https://www.meticulousresearch.com/meticulous-next/rare-earth-separation-chemicals-outlook-2026-2034>
5. **Capacity expansions**: MP Materials; Recommission the idle Mountain Pass chlor-alkali plant to make HCl, NaOH and sodium hypochlorite for separations. This is a covenant in the DoW partnership financing.; adds Not found; capex Not found; Not stated; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>; Energy Fuels; Its Donald project study (Oct 2026 8-K) includes a chlor-alkali plant in the oxide-processing circuit.; adds Not found; capex Not found; Not found; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>
6. **Qualification and lead times**: Each SX circuit is designed and piloted around a specific extractant, with its isotherms, stage counts and saponification. A switch means re-piloting and re-balancing the whole bank (hypothesis). Product-grade oxide qualification by magnet makers comes on top. NioCorp's Elk Creek design shows a Western circuit built on Cyanex 801 and Cyanex 572 at 35 vol% in D80 kerosene.; lead time Unknown. Re-piloting a circuit is estimated at many months (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm>
7. **Substitutes**: Swap between acidic extractants (P507, PC88A, D2EHPA, Cyanex 572/801): Chemically possible, but it needs re-piloting and a flowsheet redesign. Ex-China Cyanex 572/801 are already used in Western designs, so this is the practical hedge. [hypothesis]; Ion-exchange or chromatographic separation, and ligand or membrane processes (ReElement, Phoenix Tailings): Early commercial. Does not yet replace SX at scale. [hypothesis]; In-house chlor-alkali for HCl and caustic (MP Materials): Under way: MP is committed to recommissioning the Mountain Pass plant. [verified]; Oxalic acid and carbonate precipitation alternatives: Easy. Oxalic acid is made by several non-Chinese producers and carbonate precipitation is an alternative. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China's October 2025 export-control package reportedly named extractants (P507, P204, N235, C272 and others). The suspension was extended from 10 Nov 2026 to 10 Jan 2027, while the April 2025 licensing of seven medium and heavy rare earths was not suspended. I could not confirm that extractants are covered by the extension. (2026-11) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027>; Shortage: USA Rare Earth's 10-Q says its conversion of mined material to oxides depends on separation, fluorination and metallization capacity and on certain reagents. REalloys says its equipment, reagents and feedstock are sourced internationally, some from China. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Shortage: No ex-China extractant price increase, allocation or prepayment found in this pass. Pricing power is a hypothesis. (2026-12-11) [hypothesis] <https://rareearthexchanges.com/news/rare-earth-refinings-chemical-choke-points-can-the-west-break-free/>; Pricing: Specialty Western extractants such as Cyanex probably have pricing power given the few makers, but no price data was found. (2026-12-11) [hypothesis] <https://rareearthexchanges.com/news/rare-earth-separation-is-the-real-chokepoint/>
9. **Inputs (suppliers to the makers)**: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) (chemical; constrained: unknown); Low-aromatic SX diluent (D80/Exxsol-type kerosene) (chemical; constrained: no; terminal: Commodity petroleum fraction); Chlor-alkali products: hydrochloric acid and caustic soda (chemical; constrained: no; terminal: Commodity chemical); Oxalic acid (oxide-precursor precipitation) (chemical; constrained: unknown; terminal: Commodity chemical)
10. **Expansion equipment**: Mixer-settler banks and SX plant engineering (equipment; constrained: unknown)

### L4 Molten-salt electrolysis cells and metal-reduction furnaces (`rare-earth-metal-electrolysis-furnaces`)

Claims by class: verified 4, management_projection 2, hypothesis 5, unknown 1 | priority high

1. **Product**: 1) Oxide-fluoride electrolysis cells: graphite-lined, tungsten or molybdenum cathode and crucible, DC rectifier (Chinese practice cited at ~3 kA cells), off-gas scrubbing. 2) Calcium-reduction (metallothermic) furnaces for Dy, Tb, Sm metal. 3) Vacuum induction melting and casting furnaces for NdFeB and custom alloys. 4) Strip casters for alloy flake.
2. **Demand growth to 2030**: Not found as a number for equipment. Proxy: announced ex-China metal/alloy capacity rising from ~2,500 tpa (LCM) plus Korean Metals Plant 1,300 tpa nameplate toward 3,600 tpa, plus 3,750 tpa planned at Lacq, 525 tpa NdPr metal planned at SRC, and Aclara and EMAT lines. (Sum of company-stated targets; not an equipment market forecast.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
3. **Makers**: 4 makers: 1 keep, 1 keep_flagged, 2 not_checked; listed: ULVAC, Inc. (ULVAC Korea) (TSE:6728), In-house builders: Less Common Metals (USA Rare Earth), Korean Metals Plant (Energy Fuels), MP Materials Independence, Chinese metal makers (Baotou, Ganzhou) (public)
4. **Capacity**: Unknown for equipment builders. Ex-China metal and alloy output built on this equipment is small (low thousands of tpa) next to China's dominant share. (No source states furnace or cell builder capacity or order books.) [unknown]
5. **Capacity expansions**: Energy Fuels (Korean Metals Plant, ex-ASM); Eight additional furnaces installed H1 2026; Phase 2 to 3,600 tpa NdFeB alloy with a second strip caster; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; USA Rare Earth (Less Common Metals); Current ~2,500 tpa metal and alloy; 3,750 tpa Lacq, France plan; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>; REalloys (with SRC, Saskatchewan); Four new NdPr metallization units; target 525 tpa NdPr metal; DLA contract; announced [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Evolution Metals & Technologies; Eight ULVAC Korea contracts for VIM and sintering furnaces; target ~10,000 tpa magnets; announced [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; Aclara Metals (Chile); Demo molten-salt electrolysis plant up to 175 kg/day; 767 kg NdPr metal cumulative, targeting >1 t in December; completed [hypothesis] <https://www.mining-technology.com/news/aclara-metals-neodymium-praseodymium-demo-plant/>
6. **Qualification and lead times**: Equipment itself is not customer-qualified; the metal and alloy it produces must pass magnet-maker qualification (oxygen, carbon, Ca, Fe, Mo/W impurities). Cell and furnace commissioning plus process tuning is the real gate, with fluoride off-gas permits.; lead time Unknown; EMAT signed eight ULVAC Korea contracts in May 2026, but delivery dates were not found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
7. **Substitutes**: Metallothermic (calcium) reduction or co-reduction of oxide directly to alloy (used for heavy rare earths and some Sm): Works for Dy, Tb, Sm; not cost-competitive at scale for NdPr. [hypothesis]; Chloride molten-salt electrolysis (Colorado School of Mines/Case Western research; 99.4 wt.% NdPr reported): Research stage; avoids HF use and PFC emissions. [hypothesis]; Buy NdPr metal from third parties (e.g. EMAT buys from SRE Vietnam via Senri): Avoids owning cells but moves the dependency to a few metal makers. [verified]
8. **Shortage and pricing evidence**: Shortage: No direct shortage of cells or VIM furnaces evidenced; the constraint is process know-how. Many ex-China entrants are buying or building at once, which should lengthen furnace lead times (inference). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
9. **Inputs (suppliers to the makers)**: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes (component; constrained: unknown); VIM crucible and refractory liners (component; constrained: unknown); Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte (chemical; constrained: unknown); High-current DC rectifiers and induction power supplies (component; constrained: no)
10. **Expansion equipment**: Vacuum furnace and strip caster builders (equipment; constrained: yes)

### L4 Policy layer: China export controls, US offtakes and price floors, allied funding (`rare-earth-policy-controls`)

Claims by class: verified 2, management_projection 1, hypothesis 5 | priority high

1. **Product**: Government instruments, not a physical product: export-licence regimes, NdPr price-protection agreements, magnet offtakes with EBITDA guarantees, equity or warrant-linked grants and loans, strategic reserves.
2. **Demand growth to 2030**: Not a volume. Direction is expanding (Australian reserve due to operate from H2 2026 per press; DoW 10X offtake from 2028 commissioning). Total policy-backed volume beyond MP, USAR, Vulcan and ReElement is unconfirmed. (Press snippet plus MP 10-Q; no source quantifies total policy-supported demand.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
3. **Makers**: 6 makers: 6 not_checked
4. **Capacity**: Not applicable (no physical capacity). Policy-backed magnet capacity targets: MP 10,000 t/y by about 2028-29 (Independence 3,000 plus 10X 7,000); Vulcan with ReElement 10,000 t/y target. (Company statements in filings; none is yet producing at those rates.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Not a product. Practical gates: Chinese export licences per shipment for the seven controlled elements (all destinations); US instruments require definitive agreements, domestic production and DoW or Commerce approval; Australian reserve terms are not final.; lead time China licence processing time not confirmed. US deals took months from announcement (DoW-MP agreed 9 Jul 2025; USAR-Commerce agreements signed 3 Jun 2026). [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027>
7. **Substitutes**: Rare-earth-free or low-heavy-rare-earth magnets and motors (ferrite, iron nitride, grain-boundary diffusion, recycling): Reduces exposure over years but not a substitute for policy; policy is the lever. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: MP bill-and-hold revenue rose to USD 82.8M in Q3 2026 (USD 177.4M nine months) from USD 21.9M (USD 47.0M) a year earlier; MP remaining performance obligations USD 179.5M at 30 Sep 2026, recognised over 2 to 8 years (long-term fixed-price supply). (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Shortage: Heavy rare earth licensing still in force; North American oxide prices rose significantly in recent months. (2026-11-09) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027>; Pricing: NdPr floor of USD 110/kg: DoW pays MP the shortfall between USD 110 and the benchmark quarterly VWAP; after 10X reaches full capacity MP pays DoW 30 percent of the excess above USD 110. Runs from 1 Oct 2025 through 31 Dec 2035. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Pricing: Western prices sit well above Chinese domestic: Ramaco's report cites Fastmarkets western NdPr at USD 124/kg. (2026-07-24) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm>
9. **Inputs (suppliers to the makers)**: Benchmark NdPr and Dy/Tb price assessments (Fastmarkets, Benchmark, SMM) that floors settle against (service; constrained: unknown; terminal: Index publishers, not a manufactured part); Rare earth separation outside China (process; constrained: yes); Sintered NdFeB magnets (component; constrained: yes)
10. **Expansion equipment**: unknown [unknown]

### L4 Thorium and uranium residue handling and radioactive waste permits for monazite processing (`rare-earth-radioactive-residue-management`)

Claims by class: verified 1, management_projection 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: A radioactive materials licence (US: Utah Division of Waste Management and Radiation Control under NRC Agreement State rules; Malaysia: AELB; Australia: state regulators) covering receipt and processing of monazite and storage or disposal of thorium and uranium residues, plus the physical licensed tailings or residue storage and a uranium recovery or disposal route.
2. **Demand growth to 2030**: Not quantified. Demand follows the amount of monazite-based separation planned outside China (Energy Fuels Phase 1 and Phase 2, Iluka Eneabba, Lynas expansions). No sourced tonnage figure found. (Qualitative: Energy Fuels 10-Q states monazite feedstock is planned from Donald, Vara Mada, Bahia and Chemours offtake; each adds residue to be licensed.) [hypothesis]
3. **Makers**: 2 makers: 2 keep_flagged; listed: Energy Fuels Inc. (NYSE American / TSX:UUUU), Lynas Rare Earths (ASX:LYC)
4. **Capacity**: Unknown as a residue-disposal figure. Only verified related number: White Mesa Phase 1 circuit design capacity of about 8,000 to 10,000 t monazite per year (4,000 to 6,000 t TREO, 850 to 1,000 t NdPr oxide). Residue licence limits not found. (No licensed residue tonnage located in SEC text searched.) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American:UUUU); Expansion of the White Mesa Phase 1 circuit and planned Phase 2 circuit for large-scale light and heavy REE oxides, which increase licensed monazite throughput; conditional OSC loan of up to $725 million (June 18, 2026); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
6. **Qualification and lead times**: Radioactive materials licence or amendment from the state or national regulator, groundwater discharge permit, air permit, approved residue storage or disposal cell, financial assurance for closure, and often public hearings. Alternate-feed amendments can be appealed (Ute Mountain Ute Tribe appealed Amendment 7 in 2014).; lead time Multi-year; White Mesa licence was renewed for ten years in 2018 and will need renewal again (hypothesis on timing: about 2028). [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
7. **Substitutes**: Process bastnaesite or ionic-clay feed that has little thorium (Mountain Pass, Serra Verde, Aclara): Partial. Avoids most residue permitting but limits feedstock choice; monazite has the best magnet-metal mix (NdPr, Sm, Tb, Dy). [hypothesis]; Pre-remove thorium at the mine (Ucore-style or concentrate cleaning) so separators receive low-radioactivity feed: Low to medium; shifts the permitting burden to the cracking step rather than removing it. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No price, allocation or lead-time evidence for residue handling found. Welsbach Technology Metals 8-K says Chinese state rare-earth companies enjoy faster, cheaper permitting for monazite; a promoter's claim, hypothesis only. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390025045569/ea024280701ex99-1_welsbach.htm>
9. **Inputs (suppliers to the makers)**: Monazite concentrate (thorium and uranium bearing rare-earth feed) (raw_material; constrained: unknown; terminal: Raw mined material); Licensed tailings or residue storage cells and uranium recovery circuits (service; constrained: unknown)
10. **Expansion equipment**: Radiation monitoring and containment engineering for processing plants (equipment; constrained: unknown; terminal: Generic engineering service, not researched)

### L4 Solvent extraction equipment, extractants and acids for rare earth separation (`rare-earth-solvent-extraction-reagents`)

Claims by class: verified 1, management_projection 2, hypothesis 9, unknown 1 | priority high

1. **Product**: Multi-stage countercurrent SX circuits: mixer-settler banks (a few hundred stages for a full NdPr/Dy/Tb/Sm split), compact alternatives such as RapidSX columns, organic tankage, pumps, acid and caustic handling, crud treatment, oxalate precipitation and filtration, and calcination kilns producing 99.5-99.999% oxide. Includes pilot testing and process-control engineering.
2. **Demand growth to 2030**: Not quantified in primary sources. Ex-China projects seen: Ucore Louisiana about 9,600 t/y TREO planned; Aclara Louisiana separation facility ($494M, basic engineering done Oct 2026); Energy Fuels planned Phase 2 circuit; MP heavy rare earth separation and recycling at Mountain Pass; Ramaco Brook Mine design with mixer-settlers; Mkango Pulawy plant. (Demand for SX equipment follows ex-China separation capacity plans. Plans are listed from press and company documents; no aggregate figure was found.) [hypothesis] <https://www.miningweekly.com/article/project-dynamo-heavy-rare-earths-separation-facility-us-2026-11-06>
3. **Makers**: 6 makers: 2 keep_flagged, 4 not_checked; listed: Ucore Rare Metals (RapidSX) (TSXV (also OTCQX: UURAF):UCU), Neo Performance Materials (TSX:NEO)
4. **Capacity**: Unknown. No source states equipment-maker output. Installed ex-China separation is concentrated in a few plants (Lynas Malaysia, MP Mountain Pass, Neo Silmet, Solvay La Rochelle), each with in-house circuits. (Equipment is built per project, not sold as a catalogue item, so capacity is not measurable. Design and commissioning talent is the real limit.) [unknown]
5. **Capacity expansions**: Ucore Rare Metals; Louisiana Strategic Metals Complex, Alexandria: RapidSX Machine A (600 t/y TREO) plus up to three production lines (about 9,600 t/y total); capex About $135M for Machine A and line 1 (engineering consortium estimate); No firm commissioning dates for lines 1-3; under_construction [hypothesis] <https://www.engineeringnews.co.za/print-version/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>; Ucore (via Red River Bank presentation); First commercial-scale RapidSX module; $75M project; groundbreaking May 28, 2025; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1071236/000107123626000062/rrbi2q26investorpresenta.htm>; Energy Fuels; Planned stand-alone Phase 2 SX circuit to expand NdPr, Tb and Dy production, subject to approvals, financing and engineering; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Aclara Resources; Louisiana heavy rare earth separation facility (Project Dynamo), basic engineering completed Oct 2026, with Hatch tagged on the project; capex About $494M (up from $277M); announced [hypothesis] <https://www.miningweekly.com/article/project-dynamo-heavy-rare-earths-separation-facility-us-2026-11-06>; USA Rare Earth; Round Top: Fluor and WSP selected as EPCM partners (Jan 2026); announced [hypothesis] <https://im-mining.com/2026/01/23/fluor-and-wsp-on-board-usa-rare-earth-incs-round-top-rare-earth-project/>; Mkango Rare Earths / Crown PropTech SPAC; Pulawy (Poland) rare earth separation plant, early development, not constructed; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026123708/ea031332301ex99-1.htm>
6. **Qualification and lead times**: A new circuit needs bench tests, a continuous pilot plant (MP ran glass mixer-settler pilots), then commercial design with the specific feed composition. Solids carry-over causes crud and organic losses, so each design is feed-specific.; lead time Typically 2-4 years from pilot to commissioning; Ucore's Louisiana plant has no firm commissioning dates after cost and design changes. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm>
7. **Substitutes**: Compact SX (Ucore RapidSX, centrifugal contactors, columns) replaces mixer-settler banks with fewer, smaller units: Partly proven. Ucore's first commercial machine is still under construction. [hypothesis]; Ion exchange or chromatographic separation (ReElement, Aclara, Phoenix Tailings type): Early commercial scale. Aclara has expanded its demo facility. [hypothesis]; Buy Chinese turnkey SX plants or know-how: Works elsewhere in Asia and Africa but is export-restricted from China and politically excluded for US-funded projects. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ucore's Louisiana plant capital rose to about $135M for Machine A and line 1, with firm commissioning dates for lines 1-3 not given; Aclara's Louisiana facility cost rose from about $277M to $494M. Cost and schedule slippage show how scarce engineering is. [hypothesis] <https://www.engineeringnews.co.za/print-version/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>
9. **Inputs (suppliers to the makers)**: Rare earth extractants (PC88A, P507, D2EHPA, Cyanex), hydrochloric acid, oxalic acid (chemical; constrained: yes)
10. **Expansion equipment**: SX process design, pilot testing and commissioning engineers (service; constrained: yes); Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) (equipment; constrained: unknown); Calcination kilns and oxalate precipitation and filtration units (equipment; constrained: unknown)

### L4 Metallothermic reduction and vacuum distillation of Sm metal (lanthanum or calcium reductant, tantalum crucibles) (`samarium-reduction-distillation`)

Claims by class: verified 4, management_projection 1, hypothesis 7, unknown 2 | priority high

1. **Product**: Samarium metal, typically 99 to 99.9 percent rare-earth purity, as distilled ingots, lumps or chunks (low oxygen, low calcium and lanthanum), sold for SmCo alloy melting. Also Sm-Co master alloy. Input: Sm2O3 at 99.5 to 99.9 percent purity.
2. **Demand growth to 2030**: Unknown for Sm metal alone. Demand follows SmCo magnets (small, defense and aerospace-driven, a few thousand tonnes a year of magnets). No sourced forecast found. (USA Rare Earth 10-Q says a coming US ban on Department of War procurement of Chinese-origin SmCo and NdFeB magnets is expected but may not raise demand for its products. Demand growth is policy-driven and no figure was found.) [unknown] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Less Common Metals Ltd (Nasdaq:USAR), Chinese rare-earth metal makers (for example China Northern Rare Earth, Shenghe Resources, Ganzhou and Baotou metal smelters) (public), Japanese niche metal makers (for example Santoku, Shin-Etsu Chemical, Daido Steel group) (public)
4. **Capacity**: Unknown. No source found for non-Chinese samarium metal capacity. The only upstream capacity figure found is Energy Fuels' planned 140 t/yr of samarium oxide at White Mesa, targeted late 2028 or early 2029. (No operator discloses Sm metal tonnage. Lynas Sm oxide started March 2026 with no tonnage in the snippets.) [unknown] <https://www.miningweekly.com/article/lynas-expands-heavy-rare-earths-suite-with-first-samarium-production-2026-03-19>
5. **Capacity expansions**: Less Common Metals (USA Rare Earth); Expansion of the UK LCM facility and a planned LCM facility in France (metals and alloys). Samarium is not named in the text I read.; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; MP Materials; $150M unsecured Department of War loan (Samarium Project Loan, 12-year, 5.38 percent) to build samarium oxide production. Oxide, not metal. MP also booked a $31.6M bill-and-hold sale of a mixed heavy rare earth product containing samarium, europium and gadolinium.; capex $150M loan; unknown; announced [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Energy Fuels; White Mesa heavy rare earth expansion with up to about 140 t/yr samarium oxide; Korean Metals Plant (via ASM acquisition, pending) makes metals and alloys but no Sm metal found. Planned Vacuumschmelze (VAC) acquisition would add SmCo magnets.; Sm infrastructure late 2028 or early 2029; announced [hypothesis] <https://www.energyfuels.com/australian-strategic-materials-limited-asm/>; Lynas Rare Earths; First samarium oxide produced in Malaysia, March 2026, ahead of April target; oxide only.; 2026-03; completed [hypothesis] <https://www.miningweekly.com/article/lynas-expands-heavy-rare-earths-suite-with-first-samarium-production-2026-03-19>
6. **Qualification and lead times**: Defense and aerospace SmCo customers need controlled oxygen, calcium and other rare-earth impurities in the metal, plus traceable non-Chinese origin for DFARS-type rules. Qualification happens at magnet and alloy level, so a new Sm metal source needs alloy and magnet trials before use. Sm metal is also sensitive to oxidation and must be packed under argon or oil.; lead time Unknown. Typical defense and aerospace magnet requalification is likely 12 to 36 months (my estimate). Vacuum distillation furnaces and tantalum crucibles also have lead times (hypothesis). [hypothesis]
7. **Substitutes**: Sm-Co magnet alloy made by calciothermic reduction-diffusion directly from Sm oxide and Co powder, skipping separate Sm metal: Established route for some SmCo powder (mainly bonded or Sm2Co17 powder). Not suited to all sintered grades. Still needs Sm oxide. [hypothesis]; NdFeB magnets with Dy/Tb diffusion, or Alnico, for lower-temperature uses: Partial. SmCo is used where 250 to 350 C stability, corrosion resistance and radiation tolerance matter, so NdFeB is a poor fit for jet-engine and missile uses. [hypothesis]; Electrolysis of Sm: Not practical because Sm has a low-valent, volatile character (domain knowledge). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: USA Rare Earth says the availability of raw materials used by Less Common Metals, including samarium metal, has been limited. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Industry participants face higher costs, delays and difficulty getting dysprosium, samarium and gadolinium, plus reagents and equipment, with greater competition for the limited non-China supply. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: China's April 2025 controls cover samarium, gadolinium, terbium, dysprosium, lutetium, scandium and yttrium, plus related compounds, metals and magnets. (2026-03-12) [verified] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm>; Pricing: No Sm metal price series found. Non-China supply is thin, so a premium to Chinese prices is plausible but unverified. (2026-11-12) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Samarium oxide feed (material; constrained: yes); Tantalum (crucibles, sheet) (raw_material; constrained: yes); Lanthanum or cerium misch metal chips and distilled calcium (material; constrained: no; terminal: Commodity metals.)
10. **Expansion equipment**: Vacuum distillation and reduction furnaces with tantalum crucibles (equipment; constrained: yes)

### L4 Radioactive tailings handling and licensing (thorium/uranium in monazite) (`thorium-uranium-licensing`)

Claims by class: verified 1, management_projection 4, hypothesis 4, unknown 1 | priority medium

1. **Product**: A government radioactive-materials or naturally-occurring-radioactive-material (NORM) licence, plus licensed residue storage or disposal capacity, for thorium- and uranium-bearing monazite concentrate and its cracking residue (not a physical grade).
2. **Demand growth to 2030**: Unknown as a number. It follows non-Chinese monazite processing, which Energy Fuels and Tronox both say they plan to grow (Energy Fuels plans monazite feed from Donald, Vara Mada and Bahia). (No sourced forecast for licensing capacity. Direction inferred from company statements of planned monazite feedstock.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Energy Fuels Inc. (NYSE American / TSX:UUUU), Tronox Holdings plc (NYSE:TROX), Lynas Rare Earths (ASX:LYC), Iluka Resources (ASX:ILU), Kenmare Resources plc (LSE / Euronext Dublin:KMR)
4. **Capacity**: Unknown. No licensed monazite-processing capacity figure was found. The only confirmed licensed US facility is Energy Fuels' White Mesa Mill in Utah. (Not found in filings read. No backlog, order book or book-to-bill figure was found for any maker.) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American/TSX:UUUU); Plans monazite supply from Vara Mada (Madagascar), Bahia (Brazil) and a right to earn up to 49% of the Donald JV (Australia), all to be processed at licensed White Mesa. These are plans, not producing plants.; Upon successful completion of project development, per the 10-Q; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Tronox (NYSE:TROX); States a strategy to become a supplier of rare-earth oxides from monazite in its existing mining operations and tailing piles in South Africa and Australia.; Unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm>
6. **Qualification and lead times**: A radioactive materials licence from the state or national regulator (for White Mesa, the Utah Division of Radiation Control, with licence amendments for each alternate feed). Also needed: an approved residue and tailings plan, environmental approval and financial assurance. Lead time is years: the Ute Mountain Ute Tribe appealed the 2014 amendment for alternate feed at White Mesa, showing how long licences can be contested. Lead times for new greenfield licences are my estimate (hypothesis): 3 to 7 years.; lead time Several years (hypothesis) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
7. **Substitutes**: Avoid thorium-rich feed: use bastnasite (MP Materials), ionic clays (Serra Verde, Aclara) or eudialyte (Critical Metals states it carries low uranium and thorium).: Partly feasible but limited by feed supply. Heavy rare earths are concentrated in clays and monazite or xenotime, so avoiding thorium cuts feed options. [hypothesis]; Ship monazite to a licensed site, or to China, instead of licensing at home.: Feasible commercially, but it defeats the aim of non-Chinese supply. [hypothesis]; Pre-remove thorium at the mine site (as Tronox says it does with its separation and beneficiation technology).: Partial. It still leaves a licensed radioactive stream. [management_projection]
8. **Shortage and pricing evidence**: Shortage: Tronox says monazite is concentrated and processed to remove uranium and thorium before being sold to rare-earth processors, so licensing and clean-up sit between the mineral and the oxide. [verified] <https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm>; Shortage: No price increases, allocation, prepayments or long-term agreements specific to licensing were found. The engine's constraint note is that this is regulatory, not physical. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
9. **Inputs (suppliers to the makers)**: Thorium and uranium residue handling and radioactive waste permits for monazite processing (service; constrained: unknown); Heavy mineral sands mining (source of by-product monazite) (process; constrained: unknown); Radiological permitting and waste management for thorium/uranium-bearing streams (service; constrained: unknown; terminal: Regulatory permit, cannot be decomposed physically.)
10. **Expansion equipment**: unknown [unknown]

### L4 Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal (`vacuum-distillation-furnaces`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority low

1. **Product**: High-vacuum (below about 1e-2 Pa) induction- or resistance-heated reduction/distillation furnace, working temperature roughly 1,200-1,600 C, with tantalum (or Mo/W) crucible, condenser and liners, sized for batch loads of tens to hundreds of kg of Sm metal. Specification is not confirmed by a source.
2. **Demand growth to 2030**: Unknown. Derived from Sm-Co magnet and Sm metal demand, which is not quantified here; no source read. (No source found for furnace demand; the web search budget was used up.) [unknown]
3. **Makers**: 2 makers: 1 keep_flagged, 1 not_checked; listed: AMG Critical Materials (ALD Vacuum Technologies) (Euronext Amsterdam:AMG)
4. **Capacity**: Unknown. No count of installed Sm distillation furnaces or annual furnace output found. (No source.) [unknown]
5. **Capacity expansions**: Materion Corp (NYSE:MTRN); Acquired tantalum solutions manufacturing assets in Dangjin, South Korea from Konasol Co., Ltd. (semiconductor-oriented tantalum fabrication; relevant as a possible crucible source but not confirmed to make Sm-metal crucibles); 2025-07-09; completed [verified] <https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm>
6. **Qualification and lead times**: Hypothesis: vacuum leak tightness, temperature uniformity, no contamination of the Sm metal by crucible material, and approval by the metal producer's own process; customers of Sm metal (SmCo magnet makers) qualify the metal, not the furnace. Lead time not found.; lead time Unknown; custom vacuum furnaces typically take many months (hypothesis). [hypothesis]
7. **Substitutes**: Metallothermic reduction followed by vacuum distillation in molybdenum or tungsten vessels instead of tantalum: Plausible for some vessels, but tantalum is the preferred liner; hypothesis only [hypothesis]; Reduction-diffusion (calcium) routes making SmCo powder directly without Sm metal: Used industrially for some SmCo5 powders (hypothesis), so partly avoids the distillation furnace [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Tantalum sheet, tube and fabricated crucibles (material; constrained: unknown)
10. **Expansion equipment**: High-vacuum pumps (diffusion, turbo, Roots) (component; constrained: unknown); Medium-frequency induction power supplies (equipment; constrained: unknown)

### L4 Vacuum induction melting and strip-casting furnaces for SmCo alloy (`vacuum-induction-melting-furnaces`)

Claims by class: verified 1, management_projection 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Medium-frequency induction vacuum or argon melting furnace, typically about 10 to 500 kg per melt for magnet alloy, with a tilting crucible and tundish. It needs a pumping train, water-cooled copper wheel (if strip casting), and oxygen and leak control. Pour is into cooled moulds or onto a wheel. Exact specifications per builder were not found.
2. **Demand growth to 2030**: Unknown for SmCo-specific furnaces. Demand for the wider magnet-alloy furnace class is rising with non-China NdFeB and SmCo plant builds. No quantified growth figure found. (No source with a number was found. The qualitative claim in the engine's own map (ULVAC about 3x order intake) is unverified and was not re-checked.) [unknown]
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), SECO/WARWICK (incl. Retech) (Warsaw Stock Exchange:SWG), ULVAC, Inc. (and ULVAC Korea) (Tokyo Stock Exchange:6728)
4. **Capacity**: Unknown. Furnace-builder output and delivery slots could not be quantified. Web search budget was exhausted, and no SEC filing gives builder capacity. (No source found) [unknown]
5. **Capacity expansions**: Energy Fuels (customer, for context); Its alloy line has 12 furnaces and one strip caster (about 1,300 tpa NdFeB alloy), ramping toward 3,600 tpa with more furnaces and a second strip caster. This is NdFeB, not SmCo. It shows buyer demand for strip casters.; adds about 2,300 tpa NdFeB alloy more (3,600 less 1,300); Phase 2 ramping, as of Nov 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
6. **Qualification and lead times**: The buyer qualifies the furnace by trial melts: oxygen pickup, composition and flake or ingot structure must hit magnet-grade targets. For defense SmCo, the buyer's own customer qualifies the process. Lead times were not confirmed.; lead time Unknown. Custom vacuum furnaces typically take about 12 to 24 months from order to delivery (hypothesis, own knowledge, not sourced). [hypothesis]
7. **Substitutes**: Induction skull or arc melting, or vacuum induction with static mould casting instead of strip casting: Works for SmCo today, since SmCo ingot is often cast and then crushed. Strip casting mainly helps NdFeB. Hypothesis from process knowledge. [hypothesis]; Used or refurbished furnaces, or Chinese-built furnaces: Chinese builders are cheaper, but Western defense customers may be unable to buy them. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Evolution Metals & Technologies has contracted eight equipment supply contracts with ULVAC Korea (May 2026), with $3.8M still committed as of 30 Sep 2026. This shows non-China magnet builders ordering ULVAC equipment, but it is not a shortage or price signal. (2026-11-16) [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
9. **Inputs (suppliers to the makers)**: Samarium oxide and samarium metal (material; constrained: yes); Medium-frequency induction power supplies and crucibles (component; constrained: no)
10. **Expansion equipment**: Large vacuum pumps, vessels and chill-wheel assemblies (component; constrained: unknown)

### L5 Calcination kilns and oxalate precipitation and filtration units (`calcination-kilns-oxalate-precip`)

Claims by class: verified 4, hypothesis 3, unknown 1 | priority low

1. **Product**: Equipment line: acid-resistant agitated oxalate precipitation tanks, solid-liquid separation (filter presses, candle or belt filters, centrifuges) and a calcination kiln (indirect-fired or electrically heated rotary kiln, or pusher, tunnel or roller-hearth kiln) running about 900-1,000 C with low-contamination linings, producing magnet-grade oxide (typically 99.5% REO or better for NdPr).
2. **Demand growth to 2030**: Unknown for the equipment itself. It follows ex-China separated-oxide capacity additions, which grow from a very small base. (Inferred from announced oxide projects; no equipment-order data found.) [hypothesis]
3. **Makers**: 4 makers: 4 keep_flagged; listed: Metso (Outotec) (Nasdaq Helsinki:METSO), FLSmidth (Nasdaq Copenhagen:FLS), Andritz (Vienna:ANDR), Alfa Laval (Nasdaq Stockholm:ALFA)
4. **Capacity**: Unknown. No source found stating global kiln or filter-unit manufacturing capacity. (SEC full-text search for kiln, calciner and oxalate phrases returned only plant operators, not equipment makers. Web search budget was used up.) [unknown]
5. **Capacity expansions**: Energy Fuels (White Mesa Mill); Phase 1 separation circuit installed 2023, completed early 2024; produced NdPr oxalate in 2024, reported as oxide equivalent assuming calcination; 2024; completed [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm>; Rare Element Resources; Demonstration plant commissioning: first oxalates produced and calcined to oxide; 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000018/reemf-20260930x10q.htm>; NioCorp; Planned NdPr oxalate precipitation, candle filter dewatering and rotary calciner circuit at Elk Creek (design stage); not stated; announced [verified] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm>
6. **Qualification and lead times**: Process proof in a pilot or demonstration plant (feed-specific precipitation and calcining tests), contamination-free linings and heating, and oxide that meets the buyer's specification. Evidence of the process being proven in pilots: Rare Element Resources demonstration plant produced rare earth oxalates and calcined them to oxide (10-Q filed 2026-11-04); MP Materials tested drying and calcining in its pilot plant before sizing equipment (S-K 1300 report).; lead time Unknown; the map record says no source found on lead times. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000018/reemf-20260930x10q.htm>
7. **Substitutes**: Carbonate precipitation (soda ash or ammonium bicarbonate) then calcination, as MP does for lanthanum: Technically proven; carbonate is used where product spec allows, but oxalate gives a purer, easier-to-filter cake for NdPr. Still needs a kiln. [verified]; Chinese-made kilns and filter presses in place of Western vendors: Likely feasible and cheaper; China supplies much of this hardware (unconfirmed). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Oxalic acid (oxide-precursor precipitation) (chemical; constrained: unknown); Clean, low-contamination kiln lining and heat-resistant alloy tubes (component; constrained: unknown)
10. **Expansion equipment**: Rotary and multi-hearth calcining kilns and controlled-atmosphere furnace builders (equipment; constrained: unknown); Filter presses, candle filters and centrifuges for oxalate cake (equipment; constrained: no)

### L5 Solvent extraction, electrowinning and hydrogen reduction plant equipment (`cobalt-solvent-extraction-electrowinning-equipment`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority medium

1. **Product**: Turnkey hydrometallurgical circuits for cobalt refining: SX mixer-settlers (leach, extraction, scrubbing, stripping), cobalt crystallizer or electrowinning tankhouse with cells and rectifiers, and hydrogen reduction autoclaves. Materials are corrosion-resistant (FRP, stainless, titanium, lined steel).
2. **Demand growth to 2030**: Unknown. Demand follows non-China cobalt refinery builds (for example Electra, Jervois, Western-backed refineries), which are few. No sourced figure was found. [unknown]
3. **Makers**: 2 makers: 1 keep_flagged, 1 not_checked; listed: Metso (Metso Outotec) (Helsinki:METSO)
4. **Capacity**: Unknown. Equipment is project-engineered, so there is no unit capacity to measure. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Process guarantees from pilot-plant testwork, vendor design based on the owner's chemistry, and corrosion-resistant materials. Hatch's Electra study states its design criteria use 'bench and pilot test work, vendor data and modelling'.; lead time Not stated in the sources read. Electra's SX contract was awarded Oct 2021 and the equipment was still in manufacture in 2025 (a multi-year interval). [verified] <https://www.sec.gov/Archives/edgar/data/1907184/000117184325002468/elbm20241231_20f.htm>
7. **Substitutes**: Ion exchange instead of SX for purification: Used at smaller scale. Hypothesis: it does not replace SX for large refineries. [hypothesis]; Hydrogen reduction instead of electrowinning for the metal step: A different equipment type for the same stage, so a design choice and not a true substitute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Cobalt hydroxide / mixed hydroxide precipitate feed (raw_material; constrained: unknown; terminal: Mine intermediate, handled in the parent cobalt node); SX extractants (e.g. phosphinic acids), kerosene diluent, sulphuric acid (chemical; constrained: unknown; terminal: Consumable chemicals)
10. **Expansion equipment**: unknown [unknown]

### L5 Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) (`custom-furnace-builders`)

Claims by class: verified 1, hypothesis 7 | priority high

1. **Product**: Vacuum induction melting and strip-casting furnaces, hydrogen decrepitation vessels, batch or continuous vacuum sintering and ageing furnaces, and grain-boundary diffusion furnaces, built to order: high vacuum, hydrogen or argon atmosphere, oxygen-free powder handling, graphite or molybdenum hot zones to about 1,100-1,500 C, tight temperature uniformity.
2. **Demand growth to 2030**: ULVAC expects orders for its magnet vacuum melting furnaces to roughly triple year on year, mainly from European and US magnet makers. No furnace-count forecast to 2030 found. (Search-result summary of ULVAC May 2026 news; page not opened. Demand follows announced Western magnet capacity.) [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>
3. **Makers**: 9 makers: 1 keep, 3 keep_flagged, 5 not_checked; listed: ULVAC, Inc. (with ULVAC Korea and ULVAC China subsidiaries) (TSE:6728), ALD Vacuum Technologies GmbH (subsidiary), SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG), Centorr Vacuum Industries (subsidiary), PVA TePla AG (XETRA:TPE)
4. **Capacity**: ULVAC: up to 12 magnet vacuum melting furnaces per year from Japan production starting September 2026 (previously built at its China subsidiary). Other builders: unknown. (ULVAC plan as summarised in search results; not opened.) [hypothesis] <https://www.japanindustrynews.com/2026/05/ulvac-expands-vacuum-furnace-production-to-meet-rare-earth-magnet-demand/>
5. **Capacity expansions**: ULVAC; Japan production line for magnet vacuum melting furnaces, up to 12 per year; adds up to 12 units per year; operations planned September 2026; announced [hypothesis] <https://www.jcnnewswire.com/english/pressrelease/106683/3/ULVAC-Establishes-Japan-Based-Production-for-Rare-Earth-Magnet-Vacuum-Melting-Furnaces>
6. **Qualification and lead times**: Magnet makers qualify furnaces on temperature uniformity, vacuum level, oxygen pickup and resulting magnet properties (Br, Hcj) over trial runs. Western makers often buy from vendors with prior magnet references.; lead time Not found. Furnace-specific lead times and backlogs are unpublished; treat as many months (hypothesis). [hypothesis]
7. **Substitutes**: Chinese-built furnaces (Shenyang and other domestic builders): Used inside China at lower cost; Western government-backed buyers avoid them. Shenyang Guangtai Vacuum (BSE application 874200) cites foreign makers dominating the high end. [hypothesis]; Buy a ULVAC turnkey line instead of mixing vendors: Common route, as the EM&T contracts show, but concentrates supply on one builder. [verified]
8. **Shortage and pricing evidence**: Shortage: ULVAC expects magnet-furnace orders to roughly triple year on year (2026-05) [hypothesis] <https://www.japanindustrynews.com/2026/05/ulvac-expands-vacuum-furnace-production-to-meet-rare-earth-magnet-demand/>; Pricing: No price increases found; builders are sold out of capacity only by inference. [hypothesis] <https://rareearthexchanges.com/?p=178593>
9. **Inputs (suppliers to the makers)**: Graphite and molybdenum hot zones, insulation and heating elements (component; constrained: unknown); High-vacuum pumps and hydrogen-safe systems (component; constrained: unknown); Induction power supplies and furnace controls (component; constrained: unknown); Large vacuum vessel fabrication (component; constrained: unknown; terminal: Generic heavy fabrication)
10. **Expansion equipment**: unknown [unknown]

### L5 High-current DC rectifiers and induction power supplies (`dc-rectifiers-furnace-power`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Electrolysis rectifier: thyristor/diode or switch-mode, roughly 5-30 kA DC per cell at about 8-15 V with current regulation. Induction supply for VIM and strip-casting melt furnaces: IGBT or SiC medium-frequency inverter, about 100 kW to several MW per furnace, water-cooled, with resonant capacitor bank and PLC control. Delivered as cabinets plus transformer, installed with the furnace. Ranges are typical industrial figures, not sourced (hypothesis).
2. **Demand growth to 2030**: Not found for this part. It scales with the number of new rare-earth metal cells and VIM/strip-cast furnaces built outside China; ex-China magnet and metal plans are many-fold from a small base, but a quantified figure for this component was not found. (No source read.) [unknown]
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Park-Ohio Holdings (Ajax TOCCO Magnethermic, Ajax Tocco de Mexico) (Nasdaq:PKOH), Fuji Electric (TSE:6504), Daihen Corp (TSE:6622), Neturen Co., Ltd. (TSE:5976)
4. **Capacity**: Unknown. Global rectifier and induction-supply capacity is large and spread over many vendors; no total found. (No filing or release states output of these supplies for rare-earth use.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Electrical safety and grid-harmonic compliance, current stability and ripple spec set by the cell designer, water-cooling integration, factory acceptance test on load bench, plus furnace-builder integration. Typical lead time several months to about a year for large units (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: Switch-mode high-frequency rectifiers instead of thyristor rectifiers: High: both are used industrially [hypothesis]; Furnace builder's in-house power supply versus third-party supply: High: interchangeable if load-matched [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current IGBT and SiC power modules (component; constrained: unknown); Water-cooled medium-frequency resonant capacitors (component; constrained: unknown); Rectifier transformers and thyristor/diode stacks (component; constrained: unknown)
10. **Expansion equipment**: High-power load test benches and cooling-water skids (equipment; constrained: no)
- Import warning: dc-rectifiers-furnace-power.substitutes[0]: no class; treated as hypothesis
- Import warning: dc-rectifiers-furnace-power.substitutes[1]: no class; treated as hypothesis

### L5 Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte (`fluoride-salts-ndf3-lif`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Anhydrous, low-moisture, low-oxygen NdF3 (or PrF3 / Pr-Nd fluoride) powder, plus battery- or technical-grade LiF, blended into an electrolyte for rare-earth oxide electrolysis cells. Specific purity grades and typical water and oxygen limits are not confirmed from a primary source.
2. **Demand growth to 2030**: Unknown. Consumption of fluoride salt is small and tied to rare-earth metal output, not to magnet output directly. Any growth would follow ex-China Nd/Pr metal build-outs (Energy Fuels/Korean Metals Plant, MP Materials Independence, Less Common Metals, Solvay/Carester), but I found no sourced demand figure for the salt itself. (No source found for salt demand. The web search budget was already used up and the SEC full-text searches returned no hits for this product.) [unknown]
3. **Makers**: unknown [unknown]
4. **Capacity**: Unknown. No maker or capacity figure was found. (SEC search phrasings ('neodymium fluoride', 'rare earth fluoride electrolyte', 'fluoride molten salt electrolysis neodymium metal', 'rare earth metal electrolysis') gave 0 document hits for make, supply or buy cues. The web search budget was exhausted before it could be used.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Metal makers qualify the salt on purity, moisture and oxygen content, and on trace impurities such as Fe, Si, Ca, Al, C and S, because these pass into the metal and then into the magnet. Specific limits and lead times were not found. Hypothesis: qualification runs through a few trial cell campaigns lasting weeks to months.; lead time Unknown. Hypothesis: months for supplier qualification at a metal plant, not sourced. [hypothesis]
7. **Substitutes**: Oxide-fluoride baths with different additives (for example BaF2 or CaF2, or chloride-based systems): Lab and pilot only. Some novel electrolysis and chloride-route work exists, but I found no evidence of production use. The industrial standard is NdF3-LiF-Nd2O3. [hypothesis]; Metallothermic (calcium) reduction of rare-earth fluoride or oxide, used for heavy rare earths and SmCo: Established for Dy and Tb and some alloys. It also uses fluorides, so it does not remove the need for them. [hypothesis]; Recycled magnet alloy fed straight back to magnet makers, bypassing metal electrolysis: Limited by the supply of scrap and by purity, so it only partly displaces fresh metal. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Neodymium and praseodymium oxide (NdPr oxide) (material; constrained: unknown); Fluorspar and anhydrous hydrofluoric acid (chemical; constrained: unknown); Lithium carbonate / hydroxide (LiF feedstock) (raw_material; constrained: unknown; terminal: A commodity raw material with its own market, not worth decomposing for this chain.)
10. **Expansion equipment**: unknown [unknown]

### L5 Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China (`heavy-rare-earth-separation-ex-china`)

Claims by class: verified 4, hypothesis 16 | priority high

1. **Product**: Separated dysprosium oxide (Dy2O3) and terbium oxide (Tb4O7), typically 99.5-99.99% purity with low other-rare-earth and non-rare-earth impurities. Magnet makers then reduce them to metal or fluoride for grain-boundary diffusion or alloying. Feed is mixed rare earth carbonate (MREC), a heavy-rare-earth carbonate or concentrate, or recycled magnet oxide. The process is multi-stage solvent extraction followed by oxalate precipitation and calcination.
2. **Demand growth to 2030**: Not quantified from primary sources. Qualitative direction is strongly up: US Department of War sourcing restrictions on Chinese-origin rare earth magnets take effect 1 January 2027, and Western Dy oxide prices are reported up over 90% in 2026. A Bloomberg graphic citing McKinsey says non-China supply will meet under a fifth of Dy/Tb demand by 2035 (unverified snippet). (No 2030 Dy/Tb tonnage forecast was found in the sources read. Demand scales with sintered NdFeB output for EV, wind, robot and defense motors, with typical Dy+Tb loadings of roughly 0-8% by weight of the magnet. This loading range is my own knowledge, not sourced.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>
3. **Makers**: 8 makers: 1 keep, 1 keep_flagged, 6 not_checked; listed: Lynas Rare Earths (ASX:LYC), Energy Fuels Inc. (NYSE American / TSX:UUUU), Neo Performance Materials (Silmet) (TSX:NEO), Solvay (La Rochelle) (Euronext Brussels:SOLB), Iluka Resources (ASX:ILU), Aclara Resources (TSX:ARA)
4. **Capacity**: Outside China, only Lynas is confirmed at commercial scale: about 8 t Dy+Tb oxide per quarter, roughly 32 t/yr. Other plants are pilot-scale or under construction. Planned capacity: Energy Fuels Phase 1 expansion adds up to about 122 tpa Dy oxide and 21 tpa Tb oxide. Carester/Caremag design is 600 t/yr of Dy+Tb (design target). REalloys targets about 50 t/yr of Dy+Tb oxide from Q1 2028 at Tooele. Lynas has stated a 250 t Dy and 50 t Tb per year ambition with no timeline. (The Lynas actual (8 t per quarter in Q1 2026) comes from a search-result summary, so it is a hypothesis. The Energy Fuels figures come from the 10-Q and are plans. Capacity actually running outside China is therefore tens of tonnes a year, against a heavy-rare-earth market of low thousands of tonnes (my own knowledge, unsourced).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American/TSX: UUUU); Phase 1 expansion at White Mesa Mill, Utah, for large-scale heavy rare earth oxide separation: up to about 21 tpa Tb, 122 tpa Dy, 148 tpa Sm, 21 tpa Eu, 143 tpa Gd. Pilot production of about 30 kg of high-purity Dy oxide has been completed.; adds about 21 tpa Tb and 122 tpa Dy oxide; capex Debt planned under a conditional loan commitment of up to $725 million (20-year senior secured, US Office of Strategic Capital); that commitment covers more than this expansion. The expansion capex was not extracted.; Construction approved Q3 2026. Completion date not found.; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (NYSE: MP); Committed under the Department of War transactions to extend heavy rare earth refining at Mountain Pass, including samarium oxide separation and recommissioning chlor-alkali. Also plans heavy separation capacity with Apple-linked recycling. Q3 2026 sold $31.6M of SEG+ product.; adds unknown; capex unknown; unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth (NASDAQ: USAR); Consolidated rare earth separation plant, expected to operate early 2028. Also a 13.6% stake in Carester SAS (parent of Caremag) for EUR 40M (about $45.3M), signed 23 July 2026. Wheat Ridge swarf recycling made Dy oxide samples in July 2026.; adds unknown; capex EUR 40M for the Carester stake; early 2028 for the plant; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; REalloys (NASDAQ: ALOY); Heavy rare earth metallization facility and a heavy rare earth processing facility at Tooele Army Depot (non-binding term sheet), targeting about 50 t/yr Dy+Tb oxide from Q1 2028. Also processing trials with the Saskatchewan Research Council.; adds about 50 t/yr Dy+Tb oxide; capex unknown; commissioning Q1 2028; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1567900/000118518526005348/realloysex99-1.htm>; Lynas Rare Earths (ASX: LYC); Heavy rare earth circuit in Malaysia producing Dy (May 2025), Tb (June 2025) and samarium (March 2026). The ambition is 250 t/yr Dy and 50 t/yr Tb. A Texas plant is not confirmed.; adds about 8 t/quarter running. Target 250 t Dy plus 50 t Tb a year.; capex unknown; Expansion timing not given.; completed [hypothesis] <https://www.miningweekly.com/article/lynas-begins-first-heavy-rare-earth-output-outside-china-2025-05-16>; Carester SAS / Caremag (France, private); Caremag recycling and separation plant at Lacq with a design of 600 t/yr of Dy+Tb oxides, with late-2026 start-up targeted. Current status unverified.; adds 600 t/yr Dy+Tb (design); capex unknown; late 2026 target; unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000034/exhibit991-earningsrelease.htm>; Neo Performance Materials (TSX: NEO); Silmet (Estonia) commissioned a small line making separated Tb and Dy oxides from MREC, ramping to stable purity before routine production.; adds unknown; capex unknown; 2025-2026; completed [hypothesis] <https://www.mining.com/?p=1203504>; Iluka Resources (ASX: ILU); Eneabba refinery in Western Australia, under construction, to separate monazite and xenotime feed including heavy rare earths. Government loan funded (loan figure not verified). Commissioning is thought to be 2027, which is unverified.; adds unknown; capex unknown; 2027 (reported); under_construction [hypothesis] <https://www.australianmining.com.au/top-five-rare-earths-projects-to-watch-in-2026/>; Aclara Resources (TSX: ARA); Pilot plant in Virginia and a planned commercial separation plant in Louisiana for ionic clay MREC from Brazil and Chile. Commissioning is thought to be Q2 2028 (from a search summary).; adds unknown; capex unknown; 2028 (reported); announced [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/102826-interview-aclara-bets-on-ionic-clay-feed-ai-to-accelerate-rare-earth-supply-chain>
6. **Qualification and lead times**: Magnet makers and defense primes qualify each oxide source by purity, rare-earth and non-rare-earth impurity limits, and batch consistency, then pass it through magnet trials. Non-Chinese provenance now matters too, because US defense rules (DFARS, effective 1 January 2027) exclude Chinese-origin material. Plants need environmental and radiological permits, since thorium and uranium carry through the monazite and xenotime streams. The 2027-2028 start dates given by projects imply about 1-2 years from first oxide to qualified commercial supply.; lead time Pilot to commercial plant is about 2-4 years. Examples: Energy Fuels' White Mesa Phase 1 NdPr circuit was commissioned in 2024, and the Dy/Tb expansion was only approved in Q3 2026. USA Rare Earth expects its consolidated plant in early 2028. REalloys targets Q1 2028. Carester targeted late 2026 (single secondary source). Mixer-settler fabrication and extractant supply add 12-24 months (my estimate, hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Recycled magnet swarf and end-of-life magnets give Dy/Tb oxide through a shorter hydrometallurgical route. Examples: USA Rare Earth at Wheat Ridge, MP Materials with Apple, and REalloys with the Saskatchewan Research Council.: Real but small. USAR made commercial-grade Dy oxide from swarf in July 2026, and the volume is limited by scrap availability. It still needs separation circuits. [verified]; Lower-Dy and Dy-free magnet designs: grain-boundary diffusion, Ce-substituted or ferrite motors, and induction or wound-rotor motors.: Cuts Dy/Tb per magnet. It does not remove demand for high-temperature defense, wind and EV grades. [hypothesis]; Buying Dy/Tb from Chinese processors under export licences.: Available but subject to Chinese licensing and the January 2027 US sourcing rule. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: USA Rare Earth states that commercial-scale rare earth separation capacity is limited outside China and that it must rely on third parties until its own plant runs in early 2028. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: Serra Verde, the largest ex-China ionic clay producer, makes MREC. It signed an offtake for 100% of Phase 1 production of separated Nd, Pr, Dy and Tb with a US-backed buyer, so separation capacity is the binding step downstream of mining. (2026-04-20) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/exhibit991-svreholdingsxq1.htm>; Pricing: Western dysprosium oxide prices are reported up over 90% in 2026, indicating a large ex-China premium. (2026-11-12) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Pricing: MP Materials sold $31.6M of mixed heavy rare earth product (SEG+) in a bill-and-hold sale to a US aerospace and defense customer in Q3 2026, showing buyers pay in advance for non-Chinese heavy output. (2026-11-06) [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Pricing: A search snippet put Dy oxide in Rotterdam at about $900/kg against $255/kg in China, roughly 3.5x (unverified). (2026) [hypothesis] <https://www.bloomberg.com/graphics/2026-us-china-heavy-rare-earth-magnets-defense/>
9. **Inputs (suppliers to the makers)**: Heavy-REE feedstock (ionic clay MREC, xenotime, monazite, heavy carbonates) (raw_material; constrained: yes); Recycled magnet swarf and end-of-life magnet oxide feed (material; constrained: unknown); Radiological permitting and waste management for thorium/uranium-bearing streams (service; constrained: yes; terminal: Regulatory and service step, not a manufactured product.)
10. **Expansion equipment**: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid (equipment; constrained: yes); Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) (process; constrained: unknown)
- Import warning: heavy-rare-earth-separation-ex-china.maker Energy Fuels Inc..agreements[0]: class 'government' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: heavy-rare-earth-separation-ex-china.maker MP Materials Corp..agreements[0]: class 'government' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: heavy-rare-earth-separation-ex-china.maker MP Materials Corp..agreements[1]: class 'company' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: heavy-rare-earth-separation-ex-china.maker USA Rare Earth, Inc..agreements[0]: class 'company' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: heavy-rare-earth-separation-ex-china.maker USA Rare Earth, Inc..agreements[1]: class 'company' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: heavy-rare-earth-separation-ex-china.maker REalloys Inc..agreements[0]: class 'government' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L5 Hydrogen processing (HPMS) furnaces and drive disassembly machines (`hydrogen-processing-furnaces-hpms`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Batch or continuous hydrogen-rated vessel/furnace (rotary or agitated drum, hydrogen and inert-gas handling, powder discharge under inert atmosphere) for NdFeB scrap, plus mechanical HDD shredding/disassembly and magnet-extraction lines. Grade and throughput specs not found.
2. **Demand growth to 2030**: Unknown. Context only: Mkango/HyProMag plans plants in the UK, Germany and USA, so equipment demand is a handful of units, not a market. (Investor presentation describes HyProMag interests in the UK, Germany and USA; no equipment demand figure found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026123708/ea031332301ex99-1.htm>
3. **Makers**: unknown [unknown]
4. **Capacity**: Unknown. No equipment-maker output or installed-base figure found. (Web search budget exhausted; SEC full-text search returned no equipment-maker hits.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hydrogen safety certification (pressure vessel, explosion protection) and proof of consistent powder quality and oxygen control for automotive and defense magnet customers. Specifics not sourced.; lead time Not found. [hypothesis]
7. **Substitutes**: Acid dissolution and rare-earth separation of scrap (chemical recycling): Works and is used, but costlier and reprocesses all the way to oxide; HPMS is the lower-step alternative. [hypothesis]; Mechanical crushing and re-sintering, or in-house hydrogen decrepitation furnaces at magnet plants: Chinese magnet makers recycle swarf in-house with standard HD equipment. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Hydrogen, argon and nitrogen process gases (material; constrained: no; terminal: Commodity gas); Vacuum pumps and gas handling for furnaces (component; constrained: unknown)
10. **Expansion equipment**: Custom vacuum and hydrogen furnace builders (equipment; constrained: unknown); HPMS furnaces and powder-handling equipment (equipment; constrained: unknown)

### L5 Oxygen-free jet mills and classifiers (`jet-mill-classifier-systems`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Closed-loop nitrogen or argon (oxygen below roughly 50 to 100 ppm, hypothesis) fluidised-bed or opposed-jet mills with dynamic classifier wheels, producing roughly 3 to 5 micron median NdFeB powder with narrow size distribution; throughput roughly tens to hundreds of kg per hour per mill (hypothesis); includes inert-gas recirculation, cyclone and powder collection to a glove-box or sealed handling line.
2. **Demand growth to 2030**: Unknown for this equipment. Demand tracks ex-China sintered magnet plant builds; roughly a few thousand to tens of thousands of tonnes per year of new announced ex-China magnet capacity by 2030 (hypothesis, not quantified here). (No source found. Derived loosely from the parent node's list of new ex-China plants (MP, USA Rare Earth, Neo Narva, VAC). Not verified.) [hypothesis]
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Hosokawa Micron Corp (TSE:6277), Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) (TSE:6277)
4. **Capacity**: Unknown. No maker capacity figure found. (Equipment makers do not publish capacity; no source located.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Magnet makers qualify a mill by test magnets: oxygen content, particle size distribution, coercivity and remanence after sintering, plus safety (explosion protection) approval. Lead time unknown; likely months for delivery and further months for process tuning (hypothesis). Chinese-built mills reportedly dominate within China. [hypothesis]
7. **Substitutes**: Ball or attritor milling in solvent (wet milling), used for some grades and bonded or SmCo powders: Lower throughput and more oxygen/contamination for sintered NdFeB; niche (hypothesis) [hypothesis]; Hydrogen-based processes that skip fine milling (HPMS, hot-deformed routes): Not mainstream; limited (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity nitrogen or argon gas supply for milling (material; constrained: no; terminal: Commodity industrial gas.); Wear-resistant ceramic or carbide classifier wheels and liners (component; constrained: unknown)
10. **Expansion equipment**: Magnet manufacturing equipment (parent) (equipment; constrained: unknown)

### L5 Strip casters, hydrogen decrepitation and field presses (`magnet-field-presses-strip-casters`)

Claims by class: verified 4, management_projection 2, hypothesis 6, unknown 1 | priority high

1. **Product**: Vacuum induction strip-casting furnaces (copper wheel, argon atmosphere, alloy flake about 0.2-0.4 mm), hydrogen decrepitation furnaces (hydrogen absorption then vacuum dehydrogenation), inert-gas jet mills, and magnetic-field presses (oxygen-controlled, aligning field of order 1.5-2 T). Specifications are general industry knowledge, not sourced.
2. **Demand growth to 2030**: Unknown as a number. Demand follows ex-China magnet and alloy capacity. Example plans: Energy Fuels alloy 1,300 tpa rising to 3,600 tpa with a second strip caster; Inner Mongolia NRE 50,000 tpa alloy and 10,000 tpa HD capacity planned. (Inferred from announced capacity, not a sourced equipment-market forecast.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 6 makers: 1 keep, 3 keep_flagged, 2 not_checked; listed: ULVAC Inc (TSE:6728), Hosokawa Micron Corp (TSE:6277), SECO/WARWICK S.A. (WSE:SWG), PVA TePla AG (XETRA:TPE)
4. **Capacity**: Unknown. No source found for equipment production capacity by maker or country. (Not found within the search budget. Chinese dominance is believed, not measured.) [unknown]
5. **Capacity expansions**: Evolution Metals & Technologies (EMAT); Scaling with new strip cast alloy equipment and sintering vacuum furnace lines for customers, primarily in Japan, needing non-China intermediate magnet materials.; 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026113580/ea031009601ex99-1.htm>; Energy Fuels; Alloy: one strip caster and twelve furnaces (1,300 tpa); Phase 2 to 3,600 tpa with a second strip caster.; adds +2,300 tpa alloy; ramping; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; USA Rare Earth; Stillwater has a full sintered NdFeB line (HD, jet milling, pressing, sintering); Phase 1b and 2a line expansions with non-cancelable capital equipment orders.; 2026-2027; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>; Inner Mongolia NRE Magnetic Materials (Northern Rare Earth); Strip-cast alloy project, 50,000 tpa alloy and 10,000 tpa hydrogen decrepitation.; construction began about April, year not confirmed; under_construction [hypothesis] <https://www.argusmedia.com/metals-platform/newsandanalysis/article/2696348-China-s-NdFeB-output-capacity-to-grow-on-strong-demand>
6. **Qualification and lead times**: Equipment is qualified by the magnet maker's own trials, then the magnet is qualified by the customer. USA Rare Earth reports delays and issues procuring, installing and maintaining equipment and tooling that affected commissioning and production, and capital equipment orders are generally non-cancelable with long-lead items beyond one year.; lead time Generally within one year, with some long-lead items beyond one year (USA Rare Earth 10-Q). [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
7. **Substitutes**: Buy Japanese or European equivalents (jet mills from Netzsch, Hosokawa; vacuum furnaces from ULVAC, Ipsen, SECO/WARWICK, PVA TePla): Feasible but costlier and slower; ex-China strip casters and HD furnaces for NdFeB are poorly documented in my sources. [hypothesis]; Outsource alloy flake and powder to an ex-China alloy maker (Less Common Metals, Energy Fuels, Evolution Metals): Partial. USA Rare Earth says Less Common Metals strip cast feedstock is delayed, which hurt Stillwater production. [verified]; Bonded or hot-deformed magnets, which avoid the field-press sintering route: Lower performance; limited use in high-grade motors. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Strip cast feedstock delay from Less Common Metals impacted production at USA Rare Earth's Stillwater facility. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Shortage: China lists strip-casting and HD furnaces for export licensing (MOFCOM Announcement 56, 2025); one law-firm summary says suspended 7 Nov 2025 to 10 Nov 2026; current status not confirmed. (2025-11) [hypothesis] <https://www.pillsburylaw.com/a/web/oTMwFMStqGaqYLVRdkHW3g/china-suspends-export-controls.pdf>; Shortage: Fastmarkets reports China prohibited export of rare earth magnet production technology and machinery; Chinese equipment reportedly costs about one third of Western alternatives. (2025) [hypothesis] <https://www.fastmarkets.com/insights/china-adds-technology-machinery-for-rare-earth-magnet-production-to-prohibited-export-list/>
9. **Inputs (suppliers to the makers)**: High-field electromagnets and power supplies for field presses (component; constrained: unknown); Vacuum pumps, copper casting wheels, crucibles and induction power supplies (component; constrained: no); Hydrogen, argon and nitrogen process gases (material; constrained: no; terminal: Commodity gases)
10. **Expansion equipment**: Chinese strip caster, HD furnace and field press builders (unnamed) (equipment; constrained: yes); Japanese and European vacuum furnace and jet mill builders (equipment; constrained: unknown)

### L5 Vacuum furnace and strip caster builders (`magnet-furnace-makers-strip-caster`)

Claims by class: verified 2, management_projection 4, hypothesis 5 | priority high

1. **Product**: Vacuum induction melting plus strip casting (VIM-SC) furnace for NdFeB alloy flake. Typical batch size is a few hundred kg to about 1 t, with a water-cooled copper chill wheel, tundish, argon or vacuum chamber, and vacuum pumping. Related equipment is the continuous vacuum melting furnace (ULVAC Magcaster/FMI) and vacuum sintering and heat-treatment furnaces. Output is flake of about 0.2-0.5 mm.
2. **Demand growth to 2030**: Strong but unquantified for the whole market. ULVAC expects 2026 orders of its continuous vacuum melting furnaces for rare-earth magnets to be about 3x the prior year. No tonnage or unit forecast to 2030 was found. (ULVAC statement relayed via search snippet. The demand driver is the ex-China NdFeB alloy and magnet build-out: Energy Fuels 3,600 tpa alloy target, MP Materials, Vulcan Elements, USA Rare Earth. Not read in full.) [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>
3. **Makers**: 6 makers: 1 keep, 2 keep_flagged, 3 not_checked; listed: ULVAC, Inc. (Tokyo:6728), ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), SECO/WARWICK S.A. (Retech division) (Warsaw Stock Exchange:SWG)
4. **Capacity**: Planned ULVAC Japan capacity is up to 12 units per year from September 2026, in addition to its existing China production. No figures found for Consarc, ALD, SECO/WARWICK or Chinese builders. (Search snippet of the ULVAC release. The page was not opened.) [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>
5. **Capacity expansions**: ULVAC; New Japan production for continuous vacuum melting (strip casting) furnaces, up to 12 units per year, alongside China plant; adds Up to 12 units per year; capex unknown; Start September 2026; announced [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>; Energy Fuels (customer); Second strip caster purchased and being installed at Korean Metals Plant; adds +2,300 tpa alloy (1,300 to 3,600) in total, per Energy Fuels; capex unknown; Phase 2 ramp-up, 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>
6. **Qualification and lead times**: Buyers qualify the whole line. The furnace must give consistent alloy flake thickness and composition (low oxygen, no alpha-iron), and the output must be proven in the customer's sintering and magnet lines. Supplier support during start-up matters, and ULVAC says it is moving toward full mass-production line start-up support.; lead time Not found for strip casters. Hypothesis: 9-18 months from order to commissioning for custom VIM-SC lines. [hypothesis] <https://www.heattreattoday.com/?p=63994>
7. **Substitutes**: Melt and ingot book-mould casting instead of strip casting: Lower magnet quality (alpha-iron, coarse grains). It is a legacy route and only acceptable for lower grades. Not feasible for high-grade magnets. [hypothesis]; Melt-spinning (rapid quench ribbon) for bonded magnet powder: Different product (bonded or hot-deformed magnets). It uses similar vacuum melt-spin equipment but is not a drop-in alternative. [hypothesis]; Buy alloy flake from China: Possible on price, but it removes the point of ex-China supply and is exposed to export controls. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Energy Fuels bought a second strip caster, now being installed at its Korean Metals Plant, to lift alloy capacity from 1,300 to 3,600 tpa. This shows equipment-limited ramp-up but not a shortage. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Shortage: ULVAC order growth of about 3x year on year points to a queue for builders. (2026-05-07) [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>; Pricing: Furnace makers are described as shaping the rare-earth supply outcome, and ULVAC says orders are tripling. No price rises or allocation were found. (2026-05) [hypothesis] <https://rareearthexchanges.com/?p=178593>
9. **Inputs (suppliers to the makers)**: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters (component; constrained: unknown); Graphite hot zones and refractory crucibles for vacuum melting (component; constrained: unknown)
10. **Expansion equipment**: Chinese strip caster and vacuum sintering furnace builders (equipment; constrained: unknown)

### L5 Magnet swarf and end-of-life magnet scrap (feed) (`magnet-swarf-recycling-feed`)

Claims by class: verified 3, management_projection 1, hypothesis 9 | priority high

1. **Product**: Sintered NdFeB swarf (sludge or dried powder, with Nd, Pr, Dy, Tb content and oxidation level specified), rejected or off-spec sintered magnets, and dismantled end-of-life magnets or magnet-bearing parts from EV traction motors, wind generators, HDDs and industrial motors. Also SmCo scrap, which is smaller and more valuable per tonne. Buyers want known composition, low oxidation and low contamination, with traceability for brand customers such as Apple.
2. **Demand growth to 2030**: Not found as a single figure. Scrap arisings are driven by magnet output growth (production swarf) and by retirements of EV and wind motors, which are mostly after 2030. One academic forecast found via search (China, 2029): about 9,000 t of scrap NdFeB from end-of-life new-energy vehicles and 6,200 t from wind turbines. Recycler plans total tens of thousands of t/yr of feed capacity, which is far above the feed these recyclers are known to be collecting today. (Search snippet of an academic paper (not opened). Recycler capacity numbers are management projections from trade press.) [hypothesis] <https://castjournals.cast.org.cn/joweb/sfyj/CN/PDF/10.13355/j.cnki.sfyj.2024.06.003>
3. **Makers**: 7 makers: 1 keep, 3 keep_flagged, 3 not_checked; listed: MP Materials Corp. (NYSE:MP), USA Rare Earth, Inc. (NASDAQ:USAR), Mkango Magnetic Materials (HyProMag, Maginito, Remloy) (AIM and TSX-V:MKA), Ionic Rare Earths (ASX:IXR)
4. **Capacity**: Scrap feed collected is not published. Plant feed capacities (the demand side) are: Cyclic Materials Mesa, Arizona, up to 25,000 t/yr of magnet-bearing input (opened Sept 2026); HyProMag UK 100 t/yr of sintered blocks on one shift (above 300 t/yr multi-shift); Heraeus Remloy, Bitterfeld, about 600 t/yr. HyProMag's first revenue came from 4.1 t of recycled powder in Q1 2026, which shows how far real feed trails nameplate capacity. One SMM analysis puts global rare-earth recycling below 1% of supply. Argus data relayed by search: Jiangxi, Jiangsu and Shandong hold 86% of China's recycling capacity. (All from trade press and search summaries; none read in full. Feed capacity is not output.) [hypothesis] <https://www.metaltechnews.com/story/2026/09/16/tech-metals/cyclic-opens-first-us-magnet-recycling-plant/2948.html>
5. **Capacity expansions**: MP Materials (NYSE: MP); Apple partnership: $500 million, with a dedicated recycling line at Mountain Pass to process post-industrial and end-of-life magnet feed into NdPr and heavy rare-earth oxide, and recycled-content magnets from Independence, Fort Worth; capex $500 million Apple commitment (announced figure); announced July 2025; 10-K filed Feb 2026 says it is 'incorporating' and 'constructing' a commercial-scale line; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>; USA Rare Earth (NASDAQ: USAR); Wheat Ridge, Colorado hydromet demonstration plant started June 2026. In July 2026 it made commercial-grade Dy oxide and NdPr oxide samples from swarf from its own Stillwater, Oklahoma magnet plant; capex unknown; June to July 2026 (demo); under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Mkango Magnetic Materials (AIM and TSXV: MKA) via Maginito / HyProMag / Remloy; Short-loop recycling (UK, Germany, and a US joint venture with CoTec), medium-loop at Bitterfeld, long-loop chemical route in the UK. HyProMag Germany (Pforzheim) began commercial operation in April 2026 per trade press; capex unknown; 2026; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026116595/ea031120301ex99-1.htm>; Cyclic Materials (private); Mesa, Arizona commercial facility opened September 2026 (up to 25,000 t/yr input); planned South Carolina campus; first European site in Germany (25,000 t/yr potential, subject to final investment decision); 10-year recycling deal with VAC; capex unknown; Sept 2026 (Arizona); completed [hypothesis] <https://www.mining.com/cyclic-materials-vac-sign-10-year-rare-earth-magnet-recycling-deal/>
6. **Qualification and lead times**: Recycled feed must have known chemistry (Nd, Pr, Dy, Tb, B, Co), a known oxidation level, no coating or adhesive contamination, and traceability. Apple's definition of 100% recycled magnets and MP Materials' pilots took nearly five years. Recycled sintered magnets must pass the same grade, coercivity and temperature tests as virgin ones. Long-term scrap offtakes (for example Cyclic and VAC's 10-year deal) are used to secure feed.; lead time Customer qualification of recycled material took about five years in the Apple and MP pilot. New recycling plants take 1-3 years from announcement to first commercial output (Cyclic Arizona and HyProMag Germany opened in 2026). [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000119312525159093/d904727dex991.htm>
7. **Substitutes**: Primary mined and separated NdPr, Dy and Tb oxides (virgin feed): Fully substitutable but it is exactly what recycling is meant to reduce. Outside China virgin supply is also constrained, so scrap is a complement, not a replacement. [hypothesis]; Chinese-sourced recycled oxide or alloy bought on the open market: Available but exposed to the same export controls and not accepted for customers who need non-Chinese content. [hypothesis]; Fewer rare earths per motor (less Dy or Tb, ferrite, induction or wound-rotor motors): Cuts demand for scrap-derived metal too. Works for EVs where designers have shifted, but not for high-temperature defense and robot motors. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Feed is the bottleneck. HyProMag first commercial revenue was from 4.1 t of powder in Q1 2026 against 100-300 t/yr plant rating. The node's own premise is that European recycling is under 1% of supply. [hypothesis] <https://rare-earth-mining.com/top-10-rare-earth-magnet-recycling-companies/>; Shortage: Captive loop: USA Rare Earth feeds its recycling demo plant with swarf from its own Stillwater magnet plant, and MP uses its own Independence output, so the integrated players secure feed first [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Pricing: Scrap holders (Chinese magnet plants, Chinese refiners) have the leverage. Swarf is bought and sold at a discount to oxide value, so a Western recycler's margin depends on getting feed at the right price. Mkango's own risk factors list competition for scrap supply. No scrap price or allocation figure found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026116595/ea031120301ex99-1.htm>
9. **Inputs (suppliers to the makers)**: Collection, dismantling and sorting of end-of-life motors and drives (service; constrained: yes); Production swarf from magnet plants (mostly Chinese) (raw_material; constrained: yes; terminal: A by-product of machining, not decomposable)
10. **Expansion equipment**: Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment (equipment; constrained: unknown); Acid leaching, solvent-extraction circuits and reagents for long-loop recycling (equipment; constrained: unknown)

### L5 Mining fleet, leach pads, thickeners, filter presses and precipitation plant (`mining-hydrometallurgy-equipment-clay`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Ionic-clay mine and MREC plant equipment: haul trucks and excavators, heap or in-situ leach systems, acid-resistant pumps and tanks, high-rate thickeners, plate-and-frame or membrane filter presses, and oxalate or carbonate precipitation reactors. Acid-resistant (lined or stainless) construction. Sized to each project's tonnage.
2. **Demand growth to 2030**: Unknown for this equipment. Demand follows non-China rare-earth mine and plant builds, of which ionic-clay is a small share. (No source found that sizes ionic-clay equipment demand. General mining equipment demand is driven mainly by copper, gold and lithium.) [unknown]
3. **Makers**: 2 makers: 2 keep_flagged; listed: Metso Corporation (Metso Outotec) (Nasdaq Helsinki:METSO), FLSmidth & Co (Nasdaq Copenhagen:FLS)
4. **Capacity**: Unknown. General-purpose equipment made in large volumes for all mining; no rare-earth-specific capacity figure found. (Not researched in depth; the map record itself says the equipment is standard and permitting is the tighter limit.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Standard mining and mineral-processing equipment. Vendors must offer acid-resistant materials and process guarantees from test work. Metso:Outotec is cited in SEC technical reports as giving process guarantees from lab tests. No rare-earth-specific qualification found.; lead time Unknown. Large thickeners, filter presses and haul fleets typically take many months to deliver (hypothesis). [hypothesis]
7. **Substitutes**: In-situ leaching (injecting solution into the clay without digging) cuts the need for trucks and heaps: Used for ionic clay in some places. Depends on the deposit geology and permits. [hypothesis]; Alternative solid-liquid separation (centrifuges, belt filters) in place of filter presses: Feasible and widely used. Gives some flexibility between vendors. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acid-resistant pumps, tanks, liners and reagents (ammonium sulfate, oxalic acid) (component; constrained: no; terminal: Commodity chemical and standard fabricated parts)
10. **Expansion equipment**: Mining haul trucks and excavators (equipment; constrained: unknown; terminal: Standard equipment)

### L5 Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) (`mixer-settler-fabrication`)

Claims by class: verified 1, management_projection 1, hypothesis 4, unknown 1 | priority low

1. **Product**: Multi-stage counter-current liquid-liquid contactor banks: mixer and settler tanks of FRP, PP/HDPE, rubber/PTFE-lined carbon steel or stainless steel, with agitators and interstage or air-lift pumps, organic and aqueous tankage, and acid-resistant pipework. Rare-earth plants use hundreds of stages. Energy Fuels' Nd/Pr and heavy-rare-earth lines run 4-stage extract/strip banks in pilot design (verified, 8-K 2026-02-26). USA Rare Earth plans 500+ mixer/settlers at its SX demo facility (management projection).
2. **Demand growth to 2030**: Not quantified. Demand scales with ex-China rare-earth separation build-out (MP Materials, Lynas, Energy Fuels, USA Rare Earth, Ucore, Aclara, Iluka, Neo and others), but no equipment-market figure was found. (Inferred from announced ex-China separation projects. USA Rare Earth's 10-K for 2025 says its SX demo facility is planned with 500+ mixer/settlers.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Technip Energies (Krebs mixer-settlers) (Euronext Paris:TE), Metso (VSF X solvent extraction plant) (Nasdaq Helsinki:METSO)
4. **Capacity**: Unknown. No fabrication-capacity figure by maker or in total was found. (Not checked beyond one web search and SEC full-text search. No source states shop capacity for SX equipment.) [unknown]
5. **Capacity expansions**: USA Rare Earth (Nasdaq:USAR); SX demo facility with 500+ planned mixer/settlers (buyer of equipment, not a maker); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>; Ucore Rare Metals (TSXV:UCU); Louisiana commercial RapidSX module, $75.0 million project, ground-breaking 2025-05-28 (buyer/technology owner); under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1071236/000107123626000062/rrbi2q26investorpresenta.htm>
6. **Qualification and lead times**: Materials compatibility with HCl/HNO3 and the organic diluent (flammable kerosene-type), tight leak control, and flow and phase-disengagement design proven in a pilot plant before scale-up. Energy Fuels and MP Materials describe pilot-to-commercial scale-up and note that small low-residence-time mixer-settlers behave differently from full-scale ones (MP technical report summary). Lead time is not stated in any source found.; lead time Unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm>
7. **Substitutes**: Pulsed-column or centrifugal contactors in place of mixer-settlers: Possible. Cameco piloted pulsed-column SX contactors as a mixer-settler replacement for uranium and kept mixer-settlers (6-K 2026-11-04). Ucore's RapidSX uses column-style stages. Both still need corrosion-resistant fabrication, so they replace the equipment type, not the fabrication skill. [hypothesis]; Ion-exchange or chromatographic separation (e.g. membrane or resin): Not proven at commercial rare-earth scale in sources reviewed. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Solvent extraction extractants and acids for rare earth separation (chemical; constrained: unknown); FRP resins (vinyl ester) and glass fibre for corrosion-resistant tanks (material; constrained: no; terminal: Commodity material); Polypropylene and HDPE sheet and welding (material; constrained: no; terminal: Commodity material); Corrosion-resistant pumps and agitators (component; constrained: unknown)
10. **Expansion equipment**: SX circuit design, pilot proving and commissioning (Ucore RapidSX, SRC, Hatch, Fluor and others) (service; constrained: yes); Rubber and PTFE lining services for steel vessels (service; constrained: unknown; terminal: Generic lining shops; not researched.)

### L5 Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) (`organophosphorus-extractant-precursors`)

Claims by class: hypothesis 6, unknown 2 | priority medium

1. **Product**: Phosphorus trichloride and oxychloride (technical grade, 98-99%+), 2-ethylhexanol (oxo-alcohol, >99%), phosphine and alkyl phosphonic/phosphinic intermediates used to synthesise acidic organophosphorus extractants at roughly 95%+ purity.
2. **Demand growth to 2030**: unknown (No source found that sizes demand for extractant precursors. Demand follows rare-earth separation capacity outside China (MP Materials, Lynas, Energy Fuels, Iluka, Neo, Solvay, USA Rare Earth, NioCorp) and Ni/Co solvent extraction. Extractant volumes are small next to total phosphorus chemistry. Market-report CAGR figures were not opened.) [unknown]
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: ICL Group (NYSE/TASE:ICL), LANXESS (XETRA:LXS), Syensqo (Cyanex extractants; former Cytec/Solvay) (Euronext Brussels:SYENS)
4. **Capacity**: unknown (No capacity figure found for extractant-grade precursors. Trade data in a search snippet gave 2023 top PCl3 exporters as Germany $21.6M, China $18M, India $7M, Poland $3.87M, Italy $1.53M, and top POCl3 exporters as Germany $15.3M, China $13.1M, US $5.86M, Japan $4.93M, Poland $2.85M (OEC). This shows non-Chinese POCl3 and PCl3 trade is real and comparable in value to China's, but is not capacity.) [unknown] <https://oec.world/profile/hs/phosphorus-oxychloride>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Rare-earth operators qualify an extractant on separation factor, loading, stripping acidity, phase disengagement, entrainment and degradation in the specific circuit. Precursor changes (different phosphorus or alcohol source) alter impurity profiles (mono/di ester ratio, residual acid), so extractant makers must re-qualify the product with each plant. Pilot plant campaigns are typical. NioCorp's technical report specifies Cyanex 572 at 35 vol% in D80 kerosene, showing circuits are designed around named branded extractants.; lead time unknown; hypothesis: months of pilot testing for a new extractant, longer for a new synthesis route. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm>
7. **Substitutes**: Alternative extractants (Cyanex 572 or 801 instead of P507; D2EHPA; ionic-liquid or resin separation): Possible at the extractant level but still organophosphorus, so the same precursor family applies. Switching changes circuit design. [hypothesis]; Non-phosphorus extractants (naphthenic acid, amines such as N235, chelating resins, ion exchange/chromatography): Naphthenic acid is a long-used older extractant for light rare earths; amines and resins are niche for heavy RE or low volume. Low feasibility for full-scale NdPr/Dy/Tb separation near term. [hypothesis]; Precursor routes: POCl3 versus PCl3 versus P2O5 phosphorylation: Chemists have several routes to the same acidic esters, so precursor substitution is feasible; the practical limit is qualification, not chemistry. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A June 2026 Rare Earth Exchanges article reports China placed export controls on five key rare earth extractants (P204, P507, N235, C272), with implementation suspended until November 2026 and reactivatable at any time, and says Western separation plants cannot run without them. Status after 10 Nov 2026 not confirmed. Constraint is on finished extractants rather than on phosphorus precursors. (2026-06) [hypothesis] <https://rareearthexchanges.com/?p=187908>; Shortage: Rare Earth Exchanges estimates (without firm public data) China makes about 50-70% of D2EHPA and 70-90% of P507-type extractants. (2025-2026) [hypothesis] <https://rareearthexchanges.com/rare-earth-separation-is-the-real-chokepoint/>
9. **Inputs (suppliers to the makers)**: Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) (chemical; constrained: unknown); Phosphine and olefin-derived phosphinic/phosphonic intermediates (chemical; constrained: unknown); 2-Ethylhexanol (oxo alcohol) (chemical; constrained: no; terminal: Commodity oxo chemical with broad supply)
10. **Expansion equipment**: unknown [unknown]

### L5 Vacuum distillation and reduction furnaces with tantalum crucibles (`rare-earth-metal-vacuum-reduction-furnaces`)

Claims by class: verified 1, hypothesis 7, unknown 1 | priority medium

1. **Product**: Batch vacuum furnaces that heat samarium oxide with a reductant (calcium or lanthanum) in a tantalum crucible and distil pure samarium metal out under high vacuum. Hot zone roughly 1,300 to 1,600 C, high-vacuum pump train, tantalum (or tungsten/molybdenum) crucible and condenser, water-cooled vacuum shell, induction or resistance heating, PLC controls. Custom-built per order (hypothesis on parameters; no source read gives a specification).
2. **Demand growth to 2030**: Unknown as a number. Direction is up: USA Rare Earth plans 10,000 tpa of US sintered NdFeB by 2029 and has Less Common Metals running reduction furnaces and Sm metal production; Evolution Metals is buying vacuum induction melting and sintering furnaces. Samarium-specific furnace demand is small (a handful of units worldwide). (Inferred from company expansion plans; no market-size figure found for this equipment.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: ULVAC, Inc. (TSE:6728), ALD Vacuum Technologies (AMG Engineering segment) (Euronext Amsterdam:AMG), SECO/WARWICK S.A. (incl. Retech Systems) (Warsaw Stock Exchange:SWG)
4. **Capacity**: Unknown. No source gives annual furnace output or installed base of Sm distillation furnaces. Builder order books are large (see makers) but cover all vacuum furnace types. (Not found.) [unknown]
5. **Capacity expansions**: AMG Engineering (ALD); Site selection for a US expansion of AMG Engineering (furnace manufacturing); 2026; announced [hypothesis] <https://quartr.com/events/amg-critical-materials-n-v-amg-q3-2026_3gG9wchz>
6. **Qualification and lead times**: Metal makers qualify a furnace by purity of Sm metal produced (low O, Ca, La), vacuum leak rate, crucible compatibility and repeatability. Builders must show vacuum-metallurgy references. Lead time and qualification length not confirmed by any source; vacuum furnace lead times commonly 9 to 18 months (hypothesis).; lead time Unknown; 9 to 18 months typical for custom vacuum furnaces (hypothesis) [hypothesis]
7. **Substitutes**: Chinese-built furnaces (Shenyang and Xi'an vacuum metallurgy builders): Used inside China; Western buyers rarely use them for defence-grade supply (hypothesis). [hypothesis]; In-house built retorts at the metal makers: Plausible: the engine's map notes metal makers (LCM, Japanese niche makers) often build their own; unconfirmed. [hypothesis]; Avoid Sm metal: Sm-Co made by calcium reduction-diffusion directly from oxide, or switch to NdFeB or ferrite magnets: Reduction-diffusion exists but is less common; NdFeB does not match Sm-Co above about 200 C. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Demand signal: Evolution Metals (EMAT) contracted ULVAC Korea for vacuum induction melting furnaces and continuous vacuum sintering furnaces for its rare earth metal and magnet operations; it cites new strip cast and sintering vacuum furnace lines scaling in production. This shows order flow to a named builder, not a shortage. (2026-11-16) [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; Shortage: No allocation, price increase or lead-time extension for this equipment found. The map's 'few suppliers, long lead times' is unconfirmed. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
9. **Inputs (suppliers to the makers)**: Tantalum (crucibles, sheet) (material; constrained: unknown); Dry and diffusion vacuum pumps and gas handling (component; constrained: unknown); Induction power supplies and controls (component; constrained: unknown); Graphite and molybdenum hot zones and insulation (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes (`refractory-metal-crucibles-cathodes`)

Claims by class: verified 1, management_projection 1, hypothesis 9, unknown 1 | priority medium

1. **Product**: Cell consumables for NdPr / Nd / Pr / Dy-Fe molten-salt electrolysis: (a) tungsten rod/cathode (high-purity, typically 99.95% W, sintered and swaged or machined, tens of mm diameter, 0.5-1.5 m long); (b) tungsten or molybdenum collecting crucible/cup (99.95% Mo or W, sintered/rolled and welded or machined); (c) graphite anode cylinders/plates and graphite pot or lining (fine-grain or extruded high-density graphite, low ash).
2. **Demand growth to 2030**: Unknown directly. Tracks NdPr metal output; indirect proxy: magnet-grade NdPr oxide demand roughly doubling by 2030 per industry forecasts (not verified here). No consumption figure per tonne of metal found. (Wear-part volume scales with metal tonnage; no source with cell-level consumable counts found within budget.) [hypothesis]
3. **Makers**: 6 makers: 5 keep_flagged, 1 not_checked; listed: Elmet Group Co. (US exchange (SEC filer, exchange not confirmed):ELMT), Xiamen Tungsten Co. (SSE:600549), China Tungsten and Hightech Materials / Chongyi Zhangyuan Tungsten (SZSE:002378), Jinduicheng Molybdenum Group (SSE:601958), Mersen S.A. (Euronext Paris:MRN)
4. **Capacity**: Not found. No public capacity figure for cell-grade W/Mo cathodes or crucibles. Elmet says it expects a five-fold increase in its US tungsten powder capacity (funded by >US$165m DoW transactions), implying current Western powder capacity is small. (Elmet 10-Q quote; no total market figure.) [unknown] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
5. **Capacity expansions**: Elmet Group Co. (NASDAQ/NYSE: ELMT); Five-fold increase in tungsten powder capacity; >$165m across Lewiston ME, Coldwater MI, Euclid OH; also OSRAM acquisition, Elmet Refining & Trading, Blue Moon equity subscription (C$35.0m), and a 4.99% stake in Masan High-Tech Materials (about $124.7m); capex > $165 million; announced 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
6. **Qualification and lead times**: Mostly purity and dimensional/density specs, not formal qualification: W/Mo purity, density, no cracking in thermal cycling, graphite ash and porosity. Cell operators trial parts over one or more campaigns. Western operators building new cells have no local qualified supplier base.; lead time Unknown. Custom sintered W/Mo shapes typically take weeks to months; not sourced. [hypothesis]
7. **Substitutes**: Molybdenum for tungsten crucible/cathode (cheaper, lower melting point; Mo also Chinese-dominated): Already used in some cell designs; sources describe Mo collecting crucibles to avoid carbon pickup. [hypothesis]; Graphite crucible (used in Chinese cell designs), accepting more carbon in metal: Feasible for lower-grade metal; carbon contamination matters for magnet grade. [hypothesis]; Consumable iron/nickel/cobalt cathode rods for alloy production (NdFe directly): Proven in older processes for alloys; avoids W cathode for NdFe but not for pure metal. [hypothesis]; Calciothermic reduction (no electrolysis cell) for Dy/Tb and some Nd: Already used for heavy REE metals; uses Ta/Mo crucibles instead. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Tungsten APT price up more than 200% in 2025 and again in 2026; China licensed only 15 firms to export tungsten in 2026-27; Rotterdam APT about 3.7x the Chinese domestic price in October 2026 (reported); Chinese APT exports reported at zero in October customs data. Figures conflict across sources. (2026-10) [hypothesis] <https://www.canadianminingjournal.com/news/western-tungsten-prices-nearly-quadruple-chinas-report/>; Shortage: China export licensing on tungsten from February 2025; 15-firm export list for 2026-2027. (2026-01-29) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-01-29/tungsten-price-rises-record-highs-export-curbs-turn-supply-heat>; Shortage: Elmet describes global tungsten production as highly concentrated in China. (2026-11-09) [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Pricing: Western W/Mo processors gain from the price split: Western tungsten pricing far above China's, plus US government capital (DoW) and a DLA offtake for Elmet. (2026-11-09) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
9. **Inputs (suppliers to the makers)**: Tungsten APT and high-purity tungsten powder (material; constrained: yes); Fine-grain and extruded graphite blocks for anodes and cell linings (material; constrained: unknown); Molybdenum oxide and hydrogen-reduced Mo powder (material; constrained: unknown)
10. **Expansion equipment**: Hydrogen sintering furnaces, swaging and rolling lines for W and Mo (equipment; constrained: unknown)

### L5 SmCo vacuum induction melting and alloy making (`samarium-cobalt-alloy-melting`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Sm2Co17 and SmCo5 master alloy (about 99.5%+ pure constituents, ingot or strip-cast flake, samarium content controlled to about +/-0.2 wt%, low oxygen, typically under 0.1 wt%), made from cobalt of at least 99.8% and samarium metal of 99.5%+. Unverified specification; hypothesis from industry knowledge.
2. **Demand growth to 2030**: Not determined. SmCo is a small niche (order of a few thousand tonnes per year versus about 200,000+ tonnes NdFeB; hypothesis). Defense and aerospace demand is rising and US defense procurement rules are expected to bar China-origin SmCo and NdFeB magnets. (The USAR 10-Q says future restrictions are expected to prohibit the Department of War from procuring SmCo and NdFeB magnets produced in China or other covered countries. This is a verified statement of expected regulation, not a demand figure. No quantified 2030 growth was found; web search budget was exhausted.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Arnold Magnetic Technologies (RECOMA SmCo) (NYSE:CODI), Beijing Zhong Ke San Huan High-Tech (SZSE:000970), Ningbo Yunsheng (SSE:600366), Yantai Zhenghai Magnetic Material (SZSE:300224), Chengdu Galaxy Magnets (SZSE:300127)
4. **Capacity**: Unknown. No capacity figure for SmCo alloy melting was found for any maker. (No source read states tonnes per year. Web search budget was used up before capacity could be searched.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Aerospace and defense customers qualify the magnet maker (AS9100, ITAR, DFARS specialty-metals and sourcing rules) rather than the alloy alone; changing alloy source usually requires re-qualifying magnet lots for coercivity, temperature coefficient and stability. Unconfirmed from filings; hypothesis.; lead time Unknown; expected 12-24 months to qualify a new melt source for defense programs (hypothesis). [hypothesis]
7. **Substitutes**: NdFeB with dysprosium or terbium for high temperature: Partial. Works to about 200 C, but needs heavy rare earths, which are also China-controlled. [hypothesis]; Alnico (aluminum-nickel-cobalt): Works at high temperature but with much lower strength; Arnold makes it too. [hypothesis]; Iron nitride or other rare-earth-free magnets: Not commercial at scale for 300 C+ uses. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: USA Rare Earth, which owns Less Common Metals, says availability of raw materials including samarium metal has been limited, and that industry participants face higher costs and delays obtaining dysprosium, samarium and gadolinium. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Alloy-grade cobalt refining outside China (material; constrained: unknown); Samarium metal and samarium oxide (raw_material; constrained: yes)
10. **Expansion equipment**: Vacuum induction melting furnaces for rare-earth alloys (equipment; constrained: unknown)

### L5 Mixer-settler banks and SX plant engineering (`sx-mixer-settler-equipment`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority low

1. **Product**: Mixer-settler stages (FRP, HDPE or lined carbon-steel tanks, impellers, interstage pumps), organic tankage and full SX plant packages (design, piping, fire protection, controls) for rare-earth separation, from glass pilot units to commercial banks of hundreds of stages.
2. **Demand growth to 2030**: Unknown, not quantified. Demand follows non-China rare-earth separation builds (MP Materials, Energy Fuels, Lynas, USA Rare Earth, Neo/Silmet and others in the parent nodes). (No source found for equipment demand; qualitative inference only.) [unknown]
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Metso Corporation (Metso Outotec) (Nasdaq Helsinki:METSO)
4. **Capacity**: Unknown. No data on annual mixer-settler or SX plant supply outside China. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: No formal qualification. Buyers need process guarantees from the circuit designer (stage count, recovery, purity), materials compatible with HCl and flammable organics, and fire-code compliance. Lead time unknown. [hypothesis]
7. **Substitutes**: Ion-exchange or chromatography separation (e.g. Ucore RapidSX uses column-style SX, SRC and others pilot variants): Partial. Reduces footprint but is still SX/IX engineering; not proven at large heavy-rare-earth scale. [hypothesis]; Reuse or conversion of existing copper/uranium SX plants (Energy Fuels reworked its existing uranium-mill SX circuits for NdPr): Feasible where a mill exists; Energy Fuels states it commissioned modifications to existing SX circuits in 2024. [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) (component; constrained: unknown); Extractants and acids for rare earth SX (chemical; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 SX process design, pilot testing and commissioning engineers (`sx-process-design-pilot-know-how`)

Claims by class: verified 1, hypothesis 10 | priority high

1. **Product**: Engineering service package, not a physical product: feed-specific flowsheet development (bench and continuous pilot or demonstration SX circuits, typically mixer-settlers, running on real feed), basic and detailed engineering, procurement support, commissioning and operator training for plants making separated NdPr, Dy, Tb, Sm, Y oxides at 99%+ (often 99.5-99.99%) purity.
2. **Demand growth to 2030**: Unknown as a number. Ex-China separation plants announced but not yet operating include Ucore Louisiana (about 9,000 tpa TREO, three lines), Aclara Project Dynamo (Louisiana), USA Rare Earth (planned plant early 2028), Ramaco Brook Mine (Hatch retained), Iluka Eneabba, Energy Fuels, REalloys. Each needs a pilot-proven design. (Demand for this service scales with the count of new ex-China refineries; no source found quantifying engineer or pilot-plant demand.) [hypothesis] <https://www.engineeringnews.co.za/article/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>
3. **Makers**: 9 makers: 6 keep_flagged, 3 not_checked; listed: Ucore Rare Metals (TSXV:UCU), Aclara Resources (TSX:ARA), Neo Performance Materials (TSX:NEO), Lynas Rare Earths (ASX:LYC), MP Materials (NYSE:MP), Solvay (Syensqo rare earth unit) (Euronext Brussels:SOLB)
4. **Capacity**: Unknown. Qualitative: reportedly only dozens of people with deep hands-on large-scale separation experience across the US, Europe and Japan; only about three major separators ex-China (Lynas, Solvay, MP, with Neo Silmet smaller). (Press statement in a search summary; no primary source read.) [hypothesis] <https://investornews.com/critical-minerals-rare-earths/china-to-seal-its-rare-earth-brain-trust-as-the-west-scrambles-for-expertise/?print=print>
5. **Capacity expansions**: Aclara Resources; Demonstration plant footprint doubled; adds Y, Gd, Sm circuits; Project Dynamo basic engineering done, construction targeted end-2026 subject to financing; capex US$494M (reported); commercial production 2028; announced [hypothesis] <https://www.engineeringnews.co.za/article/aclara-expands-demo-facility-to-separate-more-types-of-rare-earths-2026-10-07>; Ucore Rare Metals; Louisiana Strategic Metals Complex, Orbital-engineered, Machine A first; capex US$135M for Machine A and first line (reported); Machine A commissioning H1-2027; announced [hypothesis] <https://www.nasdaq.com/press-release/ucore-engineering-report-drives-optimized-commercial-deployment-plan-louisiana>
6. **Qualification and lead times**: Flowsheet must be proven on the actual feed (monazite, bastnasite, ionic-clay MREC, xenotime, recycled magnet oxide) in a continuous pilot or demonstration run before financing and final design; heavy-REE (Dy/Tb/Y/Sm) circuits need extra stages. Lenders and offtakers (DoD, automakers, magnet makers) require product-grade oxide samples.; lead time Hypothesis: pilot plus basic engineering about 12-24 months; Aclara's demo plant at Virginia Tech has been expanded to add yttrium, gadolinium and samarium circuits (press); Ucore Machine A commissioning planned H1-2027 after design change (press). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231x10ka.htm>
7. **Substitutes**: Buy a licensed or turnkey process from an existing separator (e.g. Neo says it owns its own separation technology; Lynas or Solvay tolling): Low to medium: tolling exists (USAR says it will rely on third parties until its own plant), but licensing from operators is limited and not independently confirmed. [hypothesis]; Chinese process licensors and EPC contractors: Low and falling: China restricted export of separation technology (reported 2023); Western offtakers and DoD funding discourage it. [hypothesis]; Alternative separation chemistries (ion exchange, chromatography, membrane, ionic-liquid, e.g. SRC, Ucore RapidSX, Phoenix Tailings) : Medium: could shrink plant size but each still needs the same pilot-proving and trained staff; unproven at commercial scale. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Cost escalation during design: Ucore's engineered estimate for Machine A plus first line was reported at US$135M cumulative after moving to a more robust three-line design; Aclara capex reported rising from $354M (2025 conceptual) to $494M after basic engineering, with mixer-settlers up from about 340 to 478. [hypothesis] <https://www.engineeringnews.co.za/print-version/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>; Shortage: Customers pay up-front for engineering capacity: REalloys discloses advance payments and project deposits to Saskatchewan Research Council. [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; Shortage: Scarcity of experienced separation staff and Chinese restriction of technology and personnel. [hypothesis] <https://www.mining.com/web/china-bans-export-of-rare-earth-processing-tech-over-national-security/>
9. **Inputs (suppliers to the makers)**: Experienced rare earth separation process engineers and plant operators (labor pool) (service; constrained: yes; terminal: Human expertise; cannot be decomposed physically); Representative feed samples (concentrate, MREC, recycled oxide) for pilot runs (raw_material; constrained: unknown; terminal: Mined or recycled material)
10. **Expansion equipment**: Continuous pilot and demonstration SX plants (testing facilities) (equipment; constrained: unknown); Mixer-settler and SX plant fabrication (several hundred stages per plant) (equipment; constrained: unknown)
- Import warning: sx-process-design-pilot-know-how.maker Saskatchewan Research Council (SRC).agreements[0]: class 'customer prepayment' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: sx-process-design-pilot-know-how.maker Hatch Ltd.agreements[0]: class 'engineering services' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L5 Tantalum (crucibles, sheet) (`tantalum`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority medium

1. **Product**: Tantalum sheet/plate (typically 99.95%+ pure, electron-beam melted, ASTM B708/B521), deep-drawn or welded into crucibles and liners, plus rod and foil for furnace heating elements and shields.
2. **Demand growth to 2030**: Unknown. Samarium-cobalt magnet demand is small; tantalum demand is driven mainly by capacitors, superalloys and sputtering targets. No sourced figure for crucible demand. (No source found within the search limits.) [unknown]
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: Taniobis GmbH (JX Advanced Metals) (TSE:5016), Ningxia Orient Tantalum Industry (SZSE:000962)
4. **Capacity**: Unknown for crucible-grade sheet. Only an unsourced industry estimate exists for total tantalum supply; none found for sheet. (Web budget exhausted before any capacity source could be retrieved; SEC searches return only conflict-minerals boilerplate.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: high-purity, electron-beam-melted sheet with low oxygen, low carbon, and low iron/niobium; weld and vacuum-leak integrity. Certification to ASTM B708 and customer purity limits. Lead times not found. [hypothesis]
7. **Substitutes**: Tungsten, molybdenum or graphite/ceramic-lined crucibles: Partial. Graphite or oxide ceramics can contaminate rare-earth melts, and tungsten and molybdenum are harder to fabricate. Unconfirmed; this is from my knowledge only. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Vishay's 10-K states few suppliers process tantalum ore into capacitor-grade tantalum powder, which points to a concentrated upstream processor base. [verified] <https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm>
9. **Inputs (suppliers to the makers)**: Tantalum ore concentrate (tantalite, Ta2O5 basis) (raw_material; constrained: unknown; terminal: Mined raw material); Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) (process; constrained: unknown)
10. **Expansion equipment**: Electron-beam and vacuum melting furnaces for refractory metals (equipment; constrained: unknown)

### L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (`vacuum-furnace-hot-zones`)

Claims by class: verified 1, hypothesis 4, unknown 2 | priority low

1. **Product**: Furnace hot zones for vacuum sintering and diffusion furnaces: graphite (isostatic graphite, purified, often CVD-coated) or all-metal (molybdenum or TZM sheet and rod; lanthanated or HCT-doped molybdenum for strength) heating elements, heat shields and graphite felt or rigid-felt insulation; operating range roughly 1,000 to 1,150 C for NdFeB sintering and about 1,300 C for SmCo; vacuum around 1e-2 to 1e-3 Pa; pumping with rotary-vane or dry backing pumps plus Roots boosters and diffusion or turbomolecular pumps; custom machined to each furnace builder's drawings.
2. **Demand growth to 2030**: Unknown for this component. It follows installation of new sintering and diffusion furnaces and wear replacement, so it scales with magnet capacity additions outside China (stated plant plans exist in the chain's magnet nodes) plus Chinese capacity growth. No sourced figure was found. (No source found in the SEC tools; web search budget exhausted before any industry report could be checked.) [unknown]
3. **Makers**: 11 makers: 9 keep_flagged, 2 not_checked; listed: Elmet Group Co. (Elmet Technologies) (US exchange (listing venue not confirmed in the filing text I read):ELMT), Toyo Tanso Co., Ltd. (Tokyo Stock Exchange:5310), Tokai Carbon Co., Ltd. (Tokyo Stock Exchange:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Ibiden Co., Ltd. (Tokyo Stock Exchange:4062)
4. **Capacity**: Unknown. No source states hot-zone or furnace-builder capacity for magnet-grade furnaces. Elmet's filing states it controls molybdenum powder production, pressing, sintering, forming and milling in the US, but gives no capacity numbers. (No capacity figure found in any filing searched.) [unknown] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Qualified at the furnace builder and magnet-plant level rather than by formal standards: purity and outgassing (carbon, sulphur, oxygen pickup), temperature uniformity across the load, vacuum leak rate and heater life. Grade of graphite (isostatic, ash below a few tens of ppm after halogen purification) matters. A new hot-zone supplier typically needs trial furnace runs and magnet property checks (remanence, coercivity, oxygen content).; lead time Unknown; custom machined graphite sets commonly quoted at months, not confirmed here. [hypothesis]
7. **Substitutes**: Switch between all-metal (molybdenum) and graphite hot zones: Feasible per furnace at design time but not a drop-in swap in an existing furnace; carbon pickup is a risk for some magnet grades. [hypothesis]; Different heating method (induction or microwave sintering, or strip-cast plus rapid sintering routes): Not commercial for NdFeB mass production; low feasibility to 2030. [hypothesis]; Chinese-built furnaces and hot zones in place of Japanese or Western ones: Already dominant inside China; it matters for non-Chinese plants that want non-Chinese equipment. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Elmet reports a total company backlog up 297.8 percent year on year to October 2, 2026 (up 260.1 million USD), driven by aerospace, defense and government, including a 2.0 billion USD tungsten offtake with 161.9 million USD funded. This is company-wide and mostly tungsten and defense, not magnet-furnace hot zones. (2026-11-09) [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); TZM and molybdenum plate and billet (material; constrained: unknown); Graphite felt insulation and carbon-carbon composites (component; constrained: unknown); Dry, oil-sealed and Roots vacuum pump trains (component; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces and large cold isostatic presses (equipment; constrained: unknown)

### L5 VIM crucible and refractory liners (`vim-crucibles-refractories-input`)

Claims by class: hypothesis 3, unknown 1 | priority low

1. **Product**: Pre-fired or rammed crucible and liner for vacuum induction melting and rare-earth reduction, about 10 kg to several tonnes: high-purity alumina, magnesia, MgAl2O4 spinel or stabilised zirconia (98 to 99.9% purity, low SiO2/Fe, low porosity), plus tungsten, molybdenum or graphite crucibles for electrolysis cells. Made to the furnace drawing.
2. **Demand growth to 2030**: Unknown as a separate figure; consumption scales with VIM and strip-cast alloy tonnage. Hypothesis: grows roughly with magnet output, single to low-double-digit percent a year. (Derived from parent-chain magnet expansion; no crucible-specific source found.) [hypothesis]
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: Morgan Advanced Materials (LSE:MGAM), Vesuvius plc (LSE:VSVS), Krosaki Harima Corp. (TSE:5352), Nippon Crucible Co. (TSE:5355)
4. **Capacity**: Unknown. No public capacity or backlog figures found for VIM or rare-earth-grade crucibles. (SEC full-text searches ('vacuum induction melting crucible', 'ceramic crucibles refractory', 'strip casting crucible', 'neodymium crucible') returned no filer that makes this part. Web search budget was exhausted, so no backlog or order-book figures for Vesuvius, Morgan, Shinagawa, Krosaki Harima, TYK or Nippon Crucible were checked.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Magnet alloy makers trial liner chemistry in test heats and check oxygen and inclusion levels; a change of liner or supplier needs repeat trials. Rare-earth metal producers tune cells for specific tungsten, molybdenum or graphite parts.; lead time Hypothesis: weeks to a few months for a standard crucible; 3 to 12 months to qualify a new supplier. [hypothesis]
7. **Substitutes**: Different oxide (magnesia, spinel, zirconia, yttria-coated) or graphite/refractory-metal liners: Already how the market works; choice is set by alloy chemistry, so there is no wholesale substitute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity alumina, magnesia and spinel grains (raw_material; constrained: unknown; terminal: Commodity-grade mineral powders)
10. **Expansion equipment**: Isostatic presses and high-temperature kilns for oxide ceramics (equipment; constrained: unknown)

### L6 Chinese strip caster and vacuum sintering furnace builders (`chinese-vim-sc-builders`)

Claims by class: verified 1, hypothesis 2, unknown 1 | priority medium

1. **Product**: Vacuum induction melting and strip-casting furnace (alloy flake 0.2-0.5 mm, oxygen-controlled vacuum or argon) and batch or continuous vacuum sintering furnace (about 1000-1100 C, high vacuum, graphite or molybdenum hot zone) for sintered NdFeB lines. Per-unit capacities not found.
2. **Demand growth to 2030**: Unknown for this equipment. Chinese domestic demand looks soft near term (2025 NdFeB plant utilisation reported below 70 percent, web snippet). Ex-China magnet plant build-out (EMAT, USAR, MP, Korea, Europe) adds demand, but it is largely served by ULVAC, ALD, SECO/WARWICK, not Chinese builders. (Search snippet on Guangtai Vacuum's IPO coverage; no quantified forecast found.) [hypothesis] <https://www.donews.com/news/detail/1/6337434.html>
3. **Makers**: 2 makers: 2 not_checked
4. **Capacity**: Unknown. No unit output or installed-base figures found for any Chinese builder. (Not found in two web searches or SEC full-text search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnaces must hold ppm-level oxygen control, high-vacuum leak tightness, hydrogen safety and temperature uniformity. Magnet makers qualify a furnace through trial lots that meet coercivity and density specs. Not quantified.; lead time Unknown for Chinese builders. Not found; the sibling map record says months to years for non-Chinese units. [hypothesis]
7. **Substitutes**: Japanese, Korean and European furnace builders (ULVAC, ALD, SECO/WARWICK, Consarc, Ipsen, PVA TePla): Proven. EMAT's 10-Q shows an ULVAC Korea purchase of VIM and continuous vacuum sintering furnaces. Costlier (press: Chinese about one third of Western price, unverified) and with longer lead times. [verified]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Graphite and molybdenum hot zones, heating elements and insulation (component; constrained: unknown); Large vacuum pumps, vessels and chill-wheel assemblies (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L6 Collection, dismantling and sorting of end-of-life motors and drives (`end-of-life-magnet-collection-dismantling`)

Claims by class: verified 3, management_projection 1, hypothesis 12 | priority high

1. **Product**: Magnet-bearing end-of-life scrap in sorted, processable form: whole or shredded hard drives, voice-coil and servo motors, EV traction rotors and wind-generator magnets, delivered either as dismantled magnet pieces or as magnet-rich fractions (steel-separated, demagnetised or hydrogen-treated) with a known alloy mix (NdFeB, SmCo, ferrite). Includes the logistics: take-back, shredding, sorting, and data or alloy identification.
2. **Demand growth to 2030**: Not quantified for this node. Qualitative: Europe is projected to generate about half of global end-of-life magnet scrap from wind turbines and a quarter from EV motors by 2030; Western recyclers have announced capacity far above current scrap volumes (Cyclic Mesa 25,000 t/yr of magnet-bearing product). (REEPRODUCE policy paper via search snippet; no tonnage of collectable scrap found.) [hypothesis] <https://circulareconomy.europa.eu/platform/sites/default/files/2026-07/REEPRODUCE%20policy%20paper_0726.pdf>
3. **Makers**: 7 makers: 2 keep_flagged, 5 not_checked; listed: MP Materials Corp. (NYSE:MP), Ionic Technologies (subsidiary of Ionic Rare Earths) (subsidiary)
4. **Capacity**: No measured collection capacity found. Processing capacity announced: Cyclic Materials Mesa AZ up to 25,000 t/yr magnet-bearing product (one headline says 27,500); Heraeus Remloy about 600 t/yr; Ionic Technologies Belfast demo 30 t/yr; HyProMag Birmingham targets 600 t/yr recycled mixed rare-earth oxide. (Trade press and search snippets; the SEC document opened for HyProMag did not show figures.) [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/>
5. **Capacity expansions**: Cyclic Materials; Mesa, Arizona commercial magnet recovery plant (mechanical separation to Mag-Xtract magnet concentrate); adds up to 25,000 t/yr magnet-bearing end-of-life product; capex over $20 million; opened Sept 2026; first US shipments expected after; completed [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/>; Cyclic Materials; McBee, South Carolina second site with magnet recovery and rare-earth refining; adds unknown; capex over $82 million; scheduled 2028; announced [hypothesis] <https://electrek.co/2026/09/10/a-new-arizona-plant-is-going-after-the-rare-earth-supply-crunch>; HyProMag (Mkango, CoTec, Maginito, Birmingham Univ.); Birmingham UK magnet recycling and manufacturing facility using hydrogen process (HPMS); adds 600 t/yr recycled mixed rare-earth oxide target; capex unknown; inaugurated 15 Jan 2026; completed [hypothesis] <https://www.spacedaily.com/reports/UK_facility_scales_hydrogen_recycling_of_rare_earth_magnets_999.html>; MP Materials; Scaled magnet recycling at Mountain Pass with NdPr and heavy rare-earth separation, tied to Apple supply agreement; adds unknown; capex unknown; in development (10-Q Q3 2026); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; USA Rare Earth; Wheat Ridge CO swarf recycling: first commercial-grade Dy oxide and NdPr oxide from Stillwater swarf; adds samples only; capex unknown; announced 14 Jul 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
6. **Qualification and lead times**: Feed must be identified by alloy (NdFeB vs SmCo vs ferrite), free of heavy contamination (coatings, adhesive, steel) and delivered at consistent volume. The downstream recycler (hydrogen, hydrometallurgical or Mountain Pass-type separation) qualifies the feed. Magnet makers and OEMs (for example Apple with MP Materials) require traceable recycled content. Hazard handling for demagnetising and fine powder, and Li-ion batteries in EV drives.; lead time Unknown; collection networks are described as taking years to build (S&P Global: logistics and feedstock networks are the current issue). [hypothesis] <https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/4/rare-earths-fledgling-rare-earths-recycling-sector-offers-non-china-supply-100009207>
7. **Substitutes**: In-house magnet-factory swarf (grinding sludge and off-spec scrap), which avoids collection altogether: High but limited to a small share of magnet output (not quantified here); used by USA Rare Earth at Stillwater to feed Wheat Ridge. [verified]; Imported scrap or pre-processed magnet concentrate from Asia: Possible but exposed to export curbs; EU reportedly preparing to restrict magnet scrap exports. [hypothesis]; Primary mined and separated rare earths in place of recycled feed: Feasible but this is what recycling aims to reduce; heavy rare earth supply outside China is thin. [hypothesis]; Design-for-disassembly and product passports so magnets are labelled and removable: Early; EU policy proposal, not yet in force at scale. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Feedstock is described as the major recycling bottleneck: dismantling hard drives and MRI machines is labour-intensive and magnets are unlabelled. (2026-04) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/040726-rare-earths-series-fledgling-rare-earths-recycling-sector-offers-critical-supply-outside-china>; Shortage: Evolution Metals & Technologies states it has no formal collection or dismantling infrastructure and will rely entirely on third-party suppliers for e-scrap, which is evidence that collection sits with e-scrap recyclers rather than processors. (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026018858/ea0275540-10k_evolution.htm>; Shortage: Cyclic Materials secured a sourcing deal with e-scrap recycler ERI (July 2026) to sort and pre-process magnet-bearing electronics, and cites about 155,000 t of regional feedstock in the Southwest. (2026-09) [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/>; Shortage: No evidence of prices or allocation for scrap found; pricing power of collectors not established. (2026) [hypothesis] <https://physicstoday.aip.org/news/rare-earth-recycling-efforts-multiply>
9. **Inputs (suppliers to the makers)**: E-scrap and hard-drive shredding and pre-sorting networks (service; constrained: yes); EV motor and wind-generator decommissioning and take-back logistics (service; constrained: yes); Manual dismantling labour (process; constrained: unknown; terminal: Generic labour and machining that cannot be decomposed further)
10. **Expansion equipment**: Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) (equipment; constrained: unknown); Hydrogen decrepitation and demagnetising furnaces for scrap (equipment; constrained: unknown)

### L6 Graphite and molybdenum hot zones, insulation and heating elements (`furnace-hot-zones-graphite-moly`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Vacuum-furnace hot zones for magnet sintering, ageing and melting: heaters and structures machined from high-purity fine-grain isostatic graphite, rigid or soft graphite felt insulation, carbon-carbon fasteners and shields, or all-metal molybdenum/tungsten heating elements and multi-layer heat shields, sized to the furnace and rated to about 1,200 C or more under vacuum or argon/hydrogen. Specific purity and ash grades were not confirmed.
2. **Demand growth to 2030**: Unknown. Demand follows magnet-furnace builds (rare-earth magnet capacity additions outside China) plus replacement of worn hot zones in existing furnaces; no sourced figure found. (No SEC or other source quantified hot-zone demand. The only related evidence is that Evolution Metals & Technologies (EMAT) disclosed purchases of vacuum induction melting and continuous vacuum sintering furnaces from ULVAC Korea, which implies hot-zone demand but gives no number.) [unknown] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Mersen SA (Euronext Paris:MRN), SGL Carbon SE (XETRA:SGL), Tokai Carbon Co., Ltd. (TSE:5301), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG)
4. **Capacity**: Unknown. No global or by-maker capacity for graphite or molybdenum hot-zone parts was found. (Web search budget was exhausted before any capacity source could be found; SEC full-text search returned no relevant hits for hot zone, isostatic graphite or molybdenum heating element phrases.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: furnace builders and magnet makers qualify a hot zone by temperature uniformity, ultimate vacuum, outgassing and carbon/ash contamination of the magnets, and lifetime; graphite grade and purification level matter most. Lead times and formal qualification periods were not confirmed.; lead time Unknown (not confirmed) [hypothesis]
7. **Substitutes**: All-metal (molybdenum or tungsten) hot zone instead of graphite, or the reverse: Technically established for both; the choice is set by the furnace design and cleanliness needs, so it is a design-time switch rather than a drop-in swap. Graphite is cheaper; all-metal is cleaner. Class: hypothesis. [hypothesis]; Chinese isostatic graphite blocks instead of Japanese/European grades: Used widely inside China; acceptance for ex-China magnet plants unconfirmed. Class: hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (material; constrained: unknown); Molybdenum and tungsten sheet, rod and heating elements (component; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces and cold isostatic presses (equipment; constrained: unknown)

### L6 Graphite hot zones and refractory crucibles for vacuum melting (`high-purity-graphite-furnace-hot-zones-magnet`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: High-purity fine-grain isostatic graphite (ash typically under 20 to 50 ppm, purified grades under 5 ppm), machined into crucibles, heater elements, insulation boards/felt, sintering trays and boxes; also alumina, magnesia, zirconia or yttria-type refractory crucibles and tundish/nozzle parts for rare-earth melts. Exact magnet-industry specs not confirmed.
2. **Demand growth to 2030**: Unknown; scales with magnet output (industry projections of roughly high-single to low-double-digit CAGR for NdFeB demand) but no sourced figure found for this part (No source read in this pass. Part is a consumable tied to magnet furnace throughput.) [unknown]
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN)
4. **Capacity**: Unknown (No filing or release stating isostatic graphite capacity for magnet-furnace grades was found; SEC phrase searches for isostatic graphite, graphite crucibles, POCO graphite returned no maker filings.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: purity (ash, boron, sulphur), density/grain size, thermal-shock and rare-earth corrosion resistance; magnet makers typically trial parts over repeated heats. Lead time not found. [hypothesis]
7. **Substitutes**: Ceramic crucibles (alumina, zirconia, yttria) or coated graphite; molybdenum or tungsten hot zones in all-metal furnaces: Partial; metal hot zones used for some sintering but costly; graphite remains standard (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Premium coke and binder pitch for isostatic graphite (raw_material; constrained: unknown; terminal: Raw material)
10. **Expansion equipment**: Graphitisation furnaces, large cold isostatic presses and graphite machining (equipment; constrained: unknown)

### L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment (`hydrogen-processing-hpms-equipment`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Hydrogen decrepitation vessel or furnace (batch or rotary), with hydrogen and inert-gas supply and safety interlocks, oxygen-free powder transfer, jet milling and sieving for NdFeB scrap powder. Detailed specification not found.
2. **Demand growth to 2030**: unknown; no quantified forecast found (Demand follows the build-out of Western magnet-recycling plants, but no equipment-market figure was found.) [unknown]
3. **Makers**: 2 makers: 2 not_checked
4. **Capacity**: unknown (No capacity data for equipment makers found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Not found. Likely hydrogen pressure-vessel and explosion-safety certification and process proving on real scrap. [hypothesis]
7. **Substitutes**: Long-loop recycling: acid dissolution and solvent-extraction separation of scrap to oxides: Feasible and used (e.g. by Cyclic Materials and others) but costlier and slower; HPMS keeps the magnet alloy intact. [hypothesis]; Mechanical crushing and melting of scrap into alloy: Possible but loses the alloy quality, adds oxidation. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Magnet swarf and end-of-life magnet scrap (feed) (raw_material; constrained: yes; terminal: Raw scrap feed); High-purity hydrogen and argon/nitrogen gas (chemical; constrained: no; terminal: Commodity gas)
10. **Expansion equipment**: Vacuum, hydrogen and electron-beam furnaces (equipment; constrained: unknown)

### L6 Hydrogen sintering furnaces, swaging and rolling lines for W and Mo (`hydrogen-sintering-swaging-rolling-wm`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Pusher or batch hydrogen-atmosphere sintering furnaces (typically 1,800-2,500 C, dry hydrogen, W or Mo heating elements and shields), rotary swaging machines for W and Mo rod, and hot/warm rolling mills for Mo and W plate and sheet. Output is 99.95% (3N5) W or Mo rod, plate and sheet.
2. **Demand growth to 2030**: Unknown for this equipment. Indirect driver: non-China NdPr metal and magnet build-outs (several announced plants) each need W cathodes and Mo/W crucibles, a small consumable volume; no figure found. (No sourced forecast for hydrogen sintering or swaging line demand. Not searched further because the web budget was used up.) [unknown]
3. **Makers**: 3 makers: 3 not_checked
4. **Capacity**: Unknown. No global installed base or annual equipment output found. (Equipment is built to order by small firms; no public output data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace must hold dry hydrogen (dew point about -40 C or lower), a controlled temperature profile above 2,000 C, and sintered density of about 92-96% of theoretical (hypothesis, general industry practice). Buyers are the metal makers, who validate by product purity and density. No sourced qualification standards found.; lead time Unknown; custom high-temperature furnaces commonly quoted at 6-18 months (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: Buy finished W/Mo cathodes and crucibles from existing producers (Plansee, GTP, Chinese makers) instead of building a line: High for new non-China rare-earth metal makers; this removes the need for the equipment node. [hypothesis]; Hot isostatic pressing or vacuum sintering of W/Mo instead of hydrogen sintering: Possible for some shapes but not the standard route for long rod; hypothesis. [hypothesis]; Non-tungsten cathodes (e.g. molybdenum, or graphite in some cell designs): Partly feasible; tungsten is standard for NdPr cells per the parent record. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Tungsten APT and high-purity tungsten powder (material; constrained: unknown); Molybdenum oxide and hydrogen-reduced Mo powder (material; constrained: unknown); Graphite and molybdenum hot zones, insulation and heating elements (component; constrained: unknown); Dry hydrogen gas supply and safety systems (material; constrained: no; terminal: Commodity gas)
10. **Expansion equipment**: Rotary swaging machines and hot rolling mills for W/Mo (equipment; constrained: unknown)

### L6 Induction power supplies and furnace controls (`induction-power-supplies`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Medium-frequency (about 0.5-10 kHz) IGBT/SiC induction power supplies, about 50 kW to 2 MW, with matched resonant capacitor banks, water-cooled coil leads and PLC/SCADA furnace controls for vacuum or argon melting. These figures are typical specifications from my own knowledge (hypothesis), not sourced.
2. **Demand growth to 2030**: Unknown. Demand follows new magnet-line furnaces, which is a derived demand. No sourced figure was found for induction supplies. (Not found in SEC search. Magnet capacity growth outside China is the driver (see the parent furnace builders). Any number would be my inference.) [unknown]
3. **Makers**: 6 makers: 2 keep, 3 keep_flagged, 1 not_checked; listed: Park-Ohio Holdings Corp (Ajax TOCCO Magnethermic) (NASDAQ:PKOH), inTEST Corp (Ambrell) (NYSE American:INTT), ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), Neturen Co., Ltd. (Tokyo Stock Exchange:5976), Electrotherm (India) Ltd (NSE:ELECTHERM)
4. **Capacity**: Unknown. No public capacity figure for rare-earth-grade induction supplies. Supply is a general industrial product made by many firms. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Compatibility with the vacuum furnace and coil, tolerance to rare-earth melt and crucible contamination, and low oxygen pickup. Customers qualify the whole furnace, not the supply alone. Lead time is unknown (hypothesis: months, tied to furnace build). [hypothesis]
7. **Substitutes**: Resistance or graphite heating (cannot melt and stir reactive alloys in a crucible as well): Low for melting. Resistance heating is used in sintering and diffusion furnaces, not in strip-cast melting. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: IGBT/SiC power modules, resonant capacitors and rectifiers (component; constrained: unknown)
10. **Expansion equipment**: Vacuum furnace builders that integrate the supply (equipment; constrained: unknown)

### L6 Fine-grain and extruded graphite blocks for anodes and cell linings (`isostatic-graphite-anodes-cell-lining`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Graphite blocks or machined anode rods/plates and pot-lining pieces: bulk density about 1.7-1.85 g/cc, fine to medium grain, low ash (standard grade under about 0.1-0.5 percent ash; high-purity grades under 20 ppm for semiconductor use are not required for rare-earth cells). Extruded or moulded grades are usually adequate for Chinese 3-10 kA cells. Specific rare-earth-cell grade specifications were not found (hypothesis).
2. **Demand growth to 2030**: Unknown. Demand follows non-Chinese and Chinese NdPr metal output; no sourced figure for graphite consumed per tonne of metal was found. (No source found; web search budget exhausted and SEC full-text returned zero hits for isostatic or fine-grain graphite.) [unknown]
3. **Makers**: 8 makers: 7 keep_flagged, 1 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), Ibiden Co., Ltd. (TSE:4062), Mersen S.A. (Euronext Paris:MRN), SGL Carbon SE (XETRA:SGL), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG)
4. **Capacity**: Unknown for this use. No sourced global isostatic graphite capacity figure was found. (Industry reports commonly cite Chinese output as the majority of global isostatic graphite capacity and Toyo Tanso as the largest Japanese maker, but I did not read any source (hypothesis only).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: For rare-earth electrolysis cells: purity (ash, sulphur, metal impurities) and resistance to fluoride-salt attack and oxidation; qualification is by plant trial over a campaign, typically weeks to months (hypothesis, not sourced). Much lighter than semiconductor-grade qualification.; lead time Not found; graphitisation and impregnation cycles make block lead times typically several months (hypothesis). [hypothesis]
7. **Substitutes**: Tungsten or molybdenum anodes or crucibles instead of graphite: Used only where graphite carbon contamination is unacceptable; far costlier and tungsten supply is Chinese-controlled (see parent). [hypothesis]; Inert (oxygen-evolving) anodes in place of consumed graphite: Research stage for rare-earth cells; not confirmed in production. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Premium coke and binder pitch for isostatic graphite (raw_material; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces, large cold isostatic presses and machining (equipment; constrained: unknown)

### L6 Recycled magnet swarf and end-of-life magnet oxide feed (`magnet-swarf-and-end-of-life-recycled-feed`)

Claims by class: verified 2, management_projection 5, hypothesis 3 | priority medium

1. **Product**: Magnet-grade recycled NdPr, Dy and Tb oxide (typically 99.5%+) or recycled NdFeB alloy, made from sintered NdFeB swarf and end-of-life magnets
2. **Demand growth to 2030**: Unquantified. Supply is scrap-limited: USA Rare Earth projects swarf could support up to 30% of its future magnetic rare earth oxide feedstock needs (company projection). No independent market-size figure was found. (Company statement; no independent forecast read) [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
3. **Makers**: 6 makers: 2 keep_flagged, 4 not_checked; listed: USA Rare Earth, Inc. (Nasdaq:USAR), MP Materials Corp. (NYSE:MP)
4. **Capacity**: No confirmed commercial-scale production outside China. Announced: Carester Caremag (Lacq, France) 800 tpa NdPr oxide, 500 tpa Dy oxide, 100 tpa Tb oxide at full ramp, commissioning planned late 2026 (not yet confirmed producing). USAR Wheat Ridge produced samples only. Total capacity not computed. (Company statements; sample-scale production only) [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>
5. **Capacity expansions**: Carester (private; USA Rare Earth strategic investment); Caremag magnet recycling and heavy REE separation plant, Lacq, France; adds 800 tpa NdPr oxide, 500 tpa Dy oxide, 100 tpa Tb oxide at full ramp; commissioning scheduled late 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>; MP Materials (NASDAQ:MP); Commercial-scale recycling line at Mountain Pass for post-industrial and end-of-life magnets; not stated in text read; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>; REEcycle (to merge with Hall Chadwick Acquisition Corp, NASDAQ:HCAC); Demonstration plant, then 160 tpa MREO-sized plant; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2079013/000182912626010706/hallchadwickacq_ex99-1.htm>
6. **Qualification and lead times**: Oxide must meet magnet-maker purity and impurity specs (no oil, carbon, oxygen or light-REE contamination in Dy/Tb) and be qualified by the magnet maker, then by the motor customer. USAR describes its samples as 'for qualification'. Lead time not found (hypothesis: 6-18 months).; lead time Not found; hypothesis 6-18 months per customer [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>
7. **Substitutes**: Primary mined and separated Dy/Tb (ionic clay, Lynas Malaysia, Chinese supply): Main alternative but scarce ex-China; recycling is a complement, not replacement [hypothesis]; Grain-boundary diffusion and Dy/Tb-free magnet grades, ferrite or Ce-substituted magnets: Reduces heavy REE need per magnet; partial [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Feedstock scarcity: EM&T says it is in dialogue with sellers of feedstock and end-of-life magnets across US, Japan, India, West Africa, Malaysia, Indonesia, Thailand, showing scrap sourcing is still being built. [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026113580/ea031009601ex99-1.htm>; Pricing: MP Materials agreed with Apple to install scaled magnet recycling capabilities at Mountain Pass (supply-security driven, customer-backed). [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
9. **Inputs (suppliers to the makers)**: Sintered NdFeB manufacturing scrap (swarf, offcuts) and end-of-life magnets (raw_material; constrained: yes; terminal: Raw feed arising from magnet manufacturing)
10. **Expansion equipment**: Solvent extraction mixer-settler banks and extractants (equipment; constrained: unknown)

### L6 Molybdenum oxide and hydrogen-reduced Mo powder (`molybdenum-oxide-powder-rare-earth`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority low

1. **Product**: Technical-grade molybdenum trioxide (MoO3, roasted from molybdenite concentrate; pure MoO3 sublimed or ammonium-molybdate-derived for powder) and hydrogen-reduced molybdenum metal powder (typically 99.95%+ Mo, controlled Fisher particle size of a few microns) that is pressed, sintered and rolled or machined into the Mo crucibles/cups of rare-earth electrolysis cells and into Mo furnace hot zones.
2. **Demand growth to 2030**: Unknown for this specific input. Tied to NdPr metal cell consumable replacement; not quantified in any source read. (No source found. Web search budget was exhausted, so no industry-report figure was obtained.) [unknown]
3. **Makers**: 7 makers: 6 keep_flagged, 1 not_checked; listed: Elmet Group Co. (US (SEC filer; exchange not confirmed):ELMT), Centerra Gold Inc. (Langeloth Metallurgical Facility, Molybdenum Business Unit) (TSX/NYSE (per its 40-F, exchange not independently checked):CGAU), Jinduicheng Molybdenum Group (SSE:601958), Molymet (Molibdenos y Metales) (Santiago:MOLYMET), CMOC Group (HKEX/SSE:3993.HK / 603993.SS), Freeport-McMoRan (NYSE:FCX)
4. **Capacity**: Unknown. Global Mo output is mostly mine and by-product tonnage (not read from a source here); the share going to high-purity powder for crucibles is small and unquantified. (No capacity source obtained.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Purity (about 99.95% Mo for crucibles), low oxygen and carbon, controlled particle size and density after sintering; compatibility with molten fluoride salt and rare-earth metal. Qualification by electrolysis cell operators is by campaign trials (hypothesis, not sourced).; lead time Unknown [hypothesis]
7. **Substitutes**: Tungsten crucibles and cups (already used in many cells): Technically feasible and common, but tungsten supply and price are more constrained by China than moly. [hypothesis]; Graphite or tantalum-lined crucibles: Graphite adds carbon to the metal; tantalum is costly. Partial substitutes only. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Elmet's CMC division revenue rose 64.7% year on year in its quarter to Oct 2, 2026, driven partly by molybdenum powder products (medical end market), defense programs and favourable pricing on tungsten products. This shows strong demand for Mo powder from other end uses competing for the same producers, not a shortage by itself. [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>
9. **Inputs (suppliers to the makers)**: Molybdenite concentrate from copper-moly mines (raw_material; constrained: no; terminal: Mined raw material)
10. **Expansion equipment**: Hydrogen reduction furnaces (pusher, rotary tube) for Mo oxide to Mo powder (equipment; constrained: unknown)

### L6 High-field electromagnets and power supplies for field presses (`ndfeb-aligning-field-magnets`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Resistive (copper or aluminium coil, iron yoke) electromagnets with a pole gap of roughly 50 to 150 mm, giving about 1.5 to 2 T in the die cavity with good uniformity. Some presses use pulsed-field coils. Each comes with a regulated high-current DC supply, typically hundreds of amps, with water cooling. Specifications are general knowledge (hypothesis) and unsourced.
2. **Demand growth to 2030**: Unknown. It follows sintered NdFeB press installations, which are driven by magnet demand for EVs, wind and robotics, but I found no sourced figure. (No source found; web search budget exhausted.) [unknown]
3. **Makers**: unknown [unknown]
4. **Capacity**: Unknown. No capacity data found. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Field strength and uniformity across the die, repeatable current regulation, thermal stability under water cooling, and integration with the press and its oxygen-free atmosphere. Lead times unknown. Not sourced (hypothesis). [hypothesis]
7. **Substitutes**: Permanent-magnet or superconducting aligning fields, or pulsed-field coils: Possible but not confirmed. Superconducting and pulsed coils are used for higher fields. I did not verify how common they are in magnet plants. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current DC rectifiers and induction power supplies (component; constrained: unknown); Copper or aluminium coil conductor and soft-iron yoke (material; constrained: no; terminal: Commodity materials)
10. **Expansion equipment**: unknown [unknown]

### L6 Chinese strip caster, HD furnace and field press builders (unnamed) (`ndfeb-equipment-chinese-builders`)

Claims by class: verified 5, hypothesis 6, unknown 1 | priority high

1. **Product**: Complete NdFeB process line for sintered magnets: strip-casting furnace (vacuum induction melt, water-cooled copper wheel, 0.2-0.4 mm flake, about 100s of kg to 1+ t per batch), HD vessels, nitrogen-atmosphere jet mills with classifier, press with 1.5-2 T aligning field (transverse or isostatic, oxygen-controlled), continuous or batch vacuum sintering and ageing furnaces, and grain-boundary-diffusion furnaces. Not verified by named Chinese builders.
2. **Demand growth to 2030**: Unknown for equipment. Ex-China magnet capacity plans imply new lines: MP Materials targets 10,000 tpa of magnets by 2028 and Energy Fuels' Korean alloy plant is going from 1,300 to 3,600 tpa alloy. Equipment demand follows these. (Derived from stated ex-China magnet and alloy capacity plans; no equipment-market figure found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 5 makers: 1 keep, 1 keep_flagged, 3 not_checked; listed: ULVAC Korea (subsidiary of ULVAC, Inc.) (TSE:6728), Hosokawa Micron (Hosokawa Alpine jet mills) (TSE:6277)
4. **Capacity**: Unknown. No source states the number of lines or builder capacity. (Not found. Hypothesis from general knowledge: Chinese vendors dominate by line count, and China makes roughly 90 percent of sintered NdFeB magnets.) [unknown]
5. **Capacity expansions**: Energy Fuels (KMP, Korea); Second strip caster bought and being installed, raising strip-cast alloy capacity from 1,300 to 3,600 tpa; vendor not named in the quote.; adds +2,300 tpa alloy; 2026-2027; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; MP Materials (Independence, Texas); Final stages of commissioning magnet manufacturing equipment, including strip casters and sintering furnaces.; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Evolution Metals & Technologies (EMAT); Eight contracts with ULVAC Korea for vacuum induction melting and continuous vacuum sintering furnaces; $3.8M outstanding as of 30 Sep 2026; delivery planned Nov 2026.; capex $3.8M outstanding commitment; delivery Nov 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; USA Rare Earth (Stillwater, Oklahoma); Complete sintered NdFeB line: HD, jet milling, press and alignment, sintering.; completed [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm>
6. **Qualification and lead times**: Customer qualification is of the magnet line, not the machine: a new line is run, magnet batches are tested for remanence, coercivity and consistency, then customer approval (automotive often 12-24 months). Oxygen content and powder handling drive results. Lead times for vacuum furnaces and strip casters are typically many months (hypothesis, not sourced). In filings, ULVAC machinery ordered in May 2026 for Evolution Metals was set for delivery and installation in November 2026, about six months.; lead time About 6 months for ULVAC lines per EMAT filings; Chinese lines unknown [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026094170/ea030312601ex99-1.htm>
7. **Substitutes**: Japanese, Korean and European vendors: ULVAC (VIM, strip-casting, continuous sintering), Hosokawa Alpine and Netzsch (jet mills), ALD Vacuum and SECO/WARWICK (vacuum furnaces).: Proven and already used ex-China (ULVAC Korea contracts at Evolution Metals), but costlier. Capacity of these vendors to serve many new lines at once is unknown. [hypothesis]; Buying second-hand or licensed Chinese lines before restrictions bite.: Possible but dependent on licences; status of the Chinese machinery restrictions as of December 2026 not confirmed. [hypothesis]; Different processes (hot-deformed or bonded magnets, rare-earth-free magnets): Use different equipment; limited volume and performance. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China reportedly placed rare-earth magnet production technology and machinery on its prohibited and restricted export list, constraining ex-China startups. [hypothesis] <https://www.fastmarkets.com/insights/china-adds-technology-machinery-for-rare-earth-magnet-production-to-prohibited-export-list/>; Shortage: A weaker source says processing equipment such as VIM furnaces, hydrogen furnaces and jet mills is mostly made in China; an unconfirmed claim of a ban effective 1 Aug 2026. [hypothesis] <https://energy-solutions.co/supply-chain/risk-index/critical-mineral-processing-technology-export-controls-china-rare-earth-magnet-ban>
9. **Inputs (suppliers to the makers)**: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown); Medium-frequency induction power supplies (component; constrained: unknown)
10. **Expansion equipment**: Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) (equipment; constrained: unknown)

### L6 Japanese and European vacuum furnace and jet mill builders (`ndfeb-ex-china-equipment-builders`)

Claims by class: verified 3, management_projection 2, hypothesis 4, unknown 1 | priority high

1. **Product**: Vacuum induction melting/strip-casting furnaces, hydrogen decrepitation vessels, nitrogen or argon jet mills with classifiers and low-oxygen powder handling, and continuous or batch vacuum sintering and diffusion furnaces (roughly 1000-1100 C, below 1e-2 Pa, graphite or molybdenum hot zones) sized for NdFeB magnet lines; delivered as turnkey lines or single machines.
2. **Demand growth to 2030**: Unknown as a number. Non-Chinese sintered magnet capacity is being built from a very small base (EM&T alone targets 6,000 t/y sintered via 13 ULVAC systems), so equipment orders from outside China are expected to multiply; trade press says ULVAC expects rare-earth furnace orders to roughly triple. (Inferred from announced Western magnet plants (EM&T, USA Rare Earth, MP Materials, others) and a single trade-press statement; no filing quantifies equipment market growth.) [hypothesis] <https://rareearthexchanges.com/?p=178593>
3. **Makers**: 9 makers: 1 keep, 4 keep_flagged, 4 not_checked; listed: ULVAC, Inc. (TSE:6728), Hosokawa Micron Corporation (Hosokawa Alpine AG, Germany) (TSE:6277), SECO/WARWICK S.A. (Retech division) (WSE (Warsaw):SWG), PVA TePla AG (XETRA:TPE), ALD Vacuum Technologies (AMG Critical Materials) (subsidiary)
4. **Capacity**: Unknown. No source found stating annual machine output for ULVAC, Hosokawa Alpine, SECO/WARWICK, PVA TePla or Ipsen for magnet lines. (Not found in the one web search and SEC searches used.) [unknown]
5. **Capacity expansions**: Evolution Metals & Technologies (customer of ULVAC Korea); Eight equipment supply contracts (May 13, 2026) for vacuum induction melting and continuous vacuum sintering furnaces; press release says thirteen sintered magnet machines; adds Customer target 10,000 t/y total magnets incl. 6,000 t sintered (management_projection); capex Not stated; $3.8M commitment outstanding at 30 Sep 2026; Delivery and installation by November 2026 (target); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; MP Materials (customer, strip casting); Added strip casting capability in 2025 for NdFeB alloy flake; equipment vendor not stated in what I read; completed [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; Hosokawa Alpine; Promoting precision grinding and classification for sintered NdFeB at The Magnetics Show Europe (Feb 2026); no capacity expansion found; unknown [hypothesis] <https://rareearthexchanges.com/?p=91074>
6. **Qualification and lead times**: Buyer needs magnet-specific process experience: oxygen below a few hundred ppm through the powder line, jet mill particle size control, press and sintering uniformity. ULVAC is described by EM&T as the world's leading maker of sintered magnet production machinery. Customers usually commission a line and tune it over months.; lead time EM&T press release (May 2026) cites expedited delivery and installation of 13 ULVAC machines by November 2026, about 6 months, described as expedited; normal lead time not stated. [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm>
7. **Substitutes**: Chinese-built equipment (Shenyang Guangtai Vacuum, others): Technically proven and cheaper, with 1,000+ sets reportedly supplied globally, but excluded for plants that want China-free supply or face export or policy limits. [hypothesis]; Retrofitting generic European vacuum heat-treatment or sintering furnaces for magnet use: Possible for sintering and diffusion steps; jet milling and low-oxygen handling are more specialised. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A Western magnet maker is making a binding purchase of 13 machines from ULVAC Korea with delivery pushed to a fast schedule, showing demand for non-Chinese equipment. Outstanding commitment at 30 Sep 2026 was only $3.8M, suggesting most of the price was already paid or the contract value is small relative to the headline; price not disclosed. (2026-11-16) [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>; Shortage: USA Rare Earth reports delays at Less Common Metals supplying strip cast feedstock, hurting Stillwater output, showing the strip-cast step is a bottleneck (not directly equipment). (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces (component; constrained: unknown); Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills (component; constrained: unknown); Induction power supplies, PLC controls and oxygen/dew-point sensors (component; constrained: unknown)
10. **Expansion equipment**: Custom vacuum chamber fabrication and engineering capacity (service; constrained: unknown)

### L6 Vacuum pumps, copper casting wheels, crucibles and induction power supplies (`ndfeb-furnace-vacuum-pumps-copper-wheels`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority low

1. **Product**: Dry/oil-sealed and Roots vacuum pump trains reaching roughly 1e-2 to 1e-3 Pa for strip-casting and sintering furnaces; oxygen-free copper or CuCrZr/CuBe alloy water-cooled wheels (typically several hundred mm in diameter, internal channels); alumina/magnesia/zirconia crucibles; medium-frequency (about 1-10 kHz) induction power supplies of roughly 100 kW to 1 MW+. Specifications are general industry knowledge (hypothesis); no source read for exact values.
2. **Demand growth to 2030**: Unknown for this part specifically. Derives from magnet-making furnace additions; ex-China magnet capacity plans (USAR, MP, Vulcan, Noveon, EMAT) imply a small absolute number of new furnace lines, but no verified sizing found. (No source read quantifying component demand. Qualitative: USA Rare Earth 10-K lists strip-casting lines and vacuum induction melting systems for its build-out; EMAT signed eight ULVAC Korea contracts in May 2026.) [unknown] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
3. **Makers**: 7 makers: 1 keep, 4 keep_flagged, 2 not_checked; listed: Atlas Copco (Edwards Vacuum, Leybold) (Nasdaq Stockholm:ATCO-A / ATCO-B), Ingersoll Rand Inc. (NYSE:IR), Park-Ohio Holdings (Ajax Tocco Magnethermic) (NASDAQ:PKOH), ULVAC Inc. (Tokyo Stock Exchange:6728), Ebara Corporation (Tokyo Stock Exchange:6361)
4. **Capacity**: Unknown. No global production capacity figure for these components found. (Components are general industrial products; no source quantifies rare-earth-furnace-specific capacity.) [unknown]
5. **Capacity expansions**: Evolution Metals & Technologies (NASDAQ:EMAT); Ordered vacuum induction melting and continuous vacuum sintering furnaces from ULVAC Korea (buyer-side demand for furnace subcomponents); capex $3.8M outstanding commitment at 30 Sep 2026; contracts May 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
6. **Qualification and lead times**: Furnace builders qualify pumps and power supplies as part of the furnace design; magnet makers qualify the whole furnace by alloy oxygen content and flake microstructure, not each component. Lead times not found (unknown).; lead time unknown [hypothesis]
7. **Substitutes**: Different pump brands or technologies (dry screw vs oil-sealed Roots) are interchangeable by design; alternative melting route (arc or non-strip-cast ingot casting) exists but gives lower magnet performance: High for pumps/power supplies; copper wheel has no practical substitute in strip casting [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Dry, oil-sealed and Roots vacuum pump trains (component; constrained: no); Medium-frequency induction power supplies and crucibles (component; constrained: no); Water-cooled copper chill wheels (component; constrained: unknown)
10. **Expansion equipment**: Vacuum induction melting and sintering furnaces (ULVAC, Consarc, ALD) (equipment; constrained: unknown)

### L6 Phosphine and olefin-derived phosphinic/phosphonic intermediates (`phosphine-alkylation-intermediates`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Phosphine gas (PH3, electronic or technical grade) and alkylated phosphine/phosphinic intermediates (e.g. dialkylphosphinic acids with branched C8 groups) at roughly 90-95%+ purity, used captively to make Cyanex 272/572/801-type extractants.
2. **Demand growth to 2030**: Unknown for this intermediate. Demand follows rare-earth separation capacity outside China, which is expanding. (No source found. Downstream signal: NioCorp's 10-K exhibit describes a planned Cyanex 801/572 separation circuit (a plan, not output).) [unknown]
3. **Makers**: 1 makers: 1 keep_flagged; listed: Syensqo (Cyanex extractants, ex-Cytec/Solvay) (Euronext Brussels:SYENS)
4. **Capacity**: Unknown. No public capacity for phosphinic intermediates found. (Not disclosed in filings searched; web search unavailable.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customers qualify the finished extractant (separation factor, purity, stability in circuit), not the intermediate. Producer needs permits and safety systems for phosphine. Lead time unknown. [hypothesis]
7. **Substitutes**: Phosphorus-chloride/alcohol route extractants (P507, PC88A, D2EHPA) that avoid phosphine: Established, used mainly in China. Circuit redesign needed to switch; separation performance differs for heavy rare earths. [hypothesis]; Amine, naphthenic acid or ion-exchange separations: Partial; weaker for heavy rare earths. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Yellow phosphorus and phosphorus chlorides (chemical; constrained: unknown); Yellow (white) phosphorus feedstock (raw_material; constrained: unknown; terminal: Elemental phosphorus from phosphate rock.)
10. **Expansion equipment**: unknown [unknown]

### L6 Continuous pilot and demonstration SX plants (testing facilities) (`pilot-demo-plants-sx`)

Claims by class: verified 3, management_projection 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Small continuous solvent-extraction (SX) circuits (mixer-settler banks, roughly kg/day to a few t/yr of oxide) run for weeks on real mine or recycled feed to prove a flowsheet and make qualification samples before a commercial separation plant is financed.
2. **Demand growth to 2030**: Not measurable as a volume. The count of ex-China pilot or demo SX circuits is rising (Energy Fuels, USA Rare Earth, Rare Element, Ramaco, Aclara, Ucore, Neo, Rainbow all announced or operate one). No 2030 figure found. (Inferred from the announcements found, not a measured demand series.) [hypothesis]
3. **Makers**: 11 makers: 7 keep_flagged, 4 not_checked; listed: Aclara Resources (TSX:ARA), Ucore Rare Metals (TSXV:UCU), Energy Fuels Inc. (NYSE American / TSX:UUUU), USA Rare Earth, Inc. (Nasdaq:USAR), Rare Element Resources Ltd (OTC:REEMF), Neo Performance Materials Inc. (TSX:NEO)
4. **Capacity**: Unknown. No source gives pilot throughput in a comparable unit. Ucore commercial Machine A is 600 t/yr TREO (not a pilot). Energy Fuels produced a first 1 kg of 99.9% Tb oxide at pilot scale (March 2026). (Pilot capacity is not reported in a comparable way; kg-scale to low t/yr is typical (hypothesis).) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Ramaco Resources (NASDAQ:METC); Oxide pilot plant at Brook Mine, Wyoming, plus pre-feasibility study; USD 25-30 million planned, completion 2027.; capex USD 25-30 million (pilot plant plus PFS); 2027; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1687187/000121390026126102/ea031430201ex99-1.htm>; USA Rare Earth (NASDAQ:USAR); Wheat Ridge, Colorado demonstration facility with multi-stage SX, commissioned June 2026 (press), heavy REO targeted Q3 2026; DoE grant up to USD 19.3 million for pilot-scale separations; Oklahoma pilot plant expected.; June 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>; Aclara Resources (TSX:ARA); Blacksburg, Virginia SX pilot; light REO targeted May 2026, heavy REO August 2026; actual output unconfirmed.; 2026; under_construction [hypothesis] <https://news.metal.com/dvds_studio.html/newscontent/103822825-Aclara-Resources-Rare-Earth-Separation-Plant-in-Virginia-Begins-Operations-Targets-2026-Production>; Rare Element Resources (OTC:REEMF); DoE-funded Demonstration Plant for Bear Lodge process (Wyoming).; unknown; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm>; Ucore Rare Metals (TSXV:UCU); Louisiana SMC RapidSX Machine A, 600 t/yr TREO, commercial scale; DoW USD 18.4 million funding; H1 2027.; H1 2027; under_construction [management_projection] <https://www.engineeringnews.co.za/article/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>
6. **Qualification and lead times**: Run on the project's actual feed for weeks with stable continuous operation, reach target oxide purity (about 99.5-99.9% for NdPr, Dy, Tb), produce a mass balance and reagent consumption data for lenders, and give sample oxides to magnet makers or the US DoE/DoD for customer qualification. Needs experienced SX operators and a testing partner (SRC, Hatch, Orbital).; lead time Typically 6-18 months from decision to first oxide at the pilot (Aclara and USA Rare Earth examples), then weeks to months of campaigns. Ucore commercial Machine A slipped to H1 2027. [hypothesis] <https://www.engineeringnews.co.za/article/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>
7. **Substitutes**: Bench-scale batch testing plus toll testing at an existing plant (SRC, Lynas, Neo Silmet, MP Materials): Partial. Cheaper and faster but lenders usually want continuous runs; REalloys uses SRC arrangements. [hypothesis]; Skip the pilot and copy an operating plant flowsheet: Low for new ore types; feed impurities differ. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ucore commercial Machine A schedule slipped to H1 2027 (higher cost, long-lead equipment); a sign engineering and equipment slots are tight. (2026-05-29) [hypothesis] <https://www.engineeringnews.co.za/article/ucore-estimates-higher-cost-louisiana-rare-earths-plant-but-markedly-improved-long-term-configuration-2026-05-29>; Shortage: REalloys has paid SRC advance payments of USD 13.3 million as its near-term source of separated oxides, showing SRC capacity is being pre-purchased. (2026-11-13) [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
9. **Inputs (suppliers to the makers)**: SX extractants, solvents and acids (chemical; constrained: unknown); SX process design and pilot operators (service; constrained: yes); Representative mine or recycled-magnet feed for pilot campaigns (raw_material; constrained: unknown; terminal: Developer's own ore or concentrate)
10. **Expansion equipment**: Mixer-settler banks, pumps and tanks for SX (equipment; constrained: unknown)

### L6 Acid leaching, solvent-extraction circuits and reagents for long-loop recycling (`recycling-hydromet-reagents-equipment`)

Claims by class: management_projection 6, hypothesis 5 | priority medium

1. **Product**: Hydrometallurgical plant that dissolves scrap NdFeB or SmCo magnet material (swarf, rejects, end-of-life magnets) in acid, removes iron and boron, and separates and precipitates rare earths as oxides (NdPr, Dy, Tb) at 99%+ purity (typically 99.5-99.99% REO) suitable for metal-making. Form: oxide powder after oxalate precipitation and calcination; also mixed rare-earth carbonate or oxalate as an intermediate.
2. **Demand growth to 2030**: Unknown as a number. Direction: demand is policy-driven (Apple-MP Materials recycling commitment, EU and US critical-raw-materials recycling targets). Feed pool is limited: swarf is roughly 20-30% of sintered-magnet production, while end-of-life magnets only start to arrive in volume in the 2030s. (No primary source quantifying 2030 recycling demand was found. MP Materials 10-Q (2026-11-06) states it will install scaled magnet recycling at Mountain Pass for Apple, which is a management plan, not a volume. The swarf share is my industry knowledge.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
3. **Makers**: 6 makers: 2 keep_flagged, 4 not_checked; listed: MP Materials Corp. (NYSE:MP), Ionic Rare Earths (ASX:IXR)
4. **Capacity**: Unknown in total. Announced or planned: Carester Caremag (Lacq, France) 800 tpa NdPr oxide, 500 tpa Dy oxide, 100 tpa Tb oxide when fully ramped, commissioning targeted late 2026 (not yet producing as of the source); REEcycle 160 tpa magnet-oxide plant planned after a demonstration plant; no verified operating capacity outside China found. (Company-stated targets only. China's operating swarf-recycling capacity not quantified; could not search the web (budget used up).) [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>
5. **Capacity expansions**: MP Materials (NYSE:MP); Dedicated commercial-scale magnet recycling line at Mountain Pass with NdPr and heavy rare earth separation capacity, under the Apple agreement; adds not stated; capex not stated; not stated in the text read; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm>; Carester SAS (private; USA Rare Earth Nasdaq:USAR holds about 13.6% stake); Caremag magnet recycling and heavy rare earth separation facility, Lacq, France; adds 800 tpa NdPr oxide, 500 tpa Dy oxide, 100 tpa Tb oxide at full ramp; capex not stated in the text read; commissioning late 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000121390026080645/ea029900101ex99-1.htm>; REEcycle (merging with Hall Chadwick Acquisition Corp, Nasdaq:HCAC); Demonstration plant using University of Houston-licensed hydrometallurgical process, then a 160 tpa MREO plant; adds 160 tpa (stated as MREO-sized plant); capex closing needs at least $40.0M minimum cash; demonstration plant described as imminent (Oct-Nov 2026); announced [management_projection] <https://www.sec.gov/Archives/edgar/data/2079013/000182912626012633/hallchadwick_ex99-1.htm>; Mkango Rare Earths (proposed Nasdaq:MKAR via Crown PropTech SPAC); Pulawy (Poland) separation plant to produce NdPr oxide and other oxides; HyProMag recycling is a hydrogen route, not hydromet; adds not stated; capex not stated; not stated; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1827899/000121390026123708/ea031332301ex99-1.htm>
6. **Qualification and lead times**: Output must meet magnet-maker oxide specs (purity, low Fe/Ca/Si/Cl, particle and oxygen limits); brand customers (Apple) require traceable recycled-content certification; feed contract with magnet makers for swarf. Environmental permits for acid and solvent circuits and radiation-free waste handling.; lead time Plant construction and commissioning typically 2-4 years from demonstration; product qualification with magnet makers 6-18 months (hypothesis). [hypothesis]
7. **Substitutes**: Short-loop recycling (hydrogen decrepitation of magnets to reusable alloy powder, e.g. HyProMag/Mkango): Feasible for clean, known-composition scrap and cheaper; cannot handle mixed or oxidised swarf, so long-loop is still needed for the rest. [hypothesis]; Sending scrap to existing primary separators (MP Materials, Lynas, Solvay, Neo Silmet, Chinese separators): Feasible and already how some scrap is processed; this is the same equipment, so it is a use of existing capacity rather than a substitute. [hypothesis]; Chromatographic/ion-exchange separation (ReElement) instead of solvent extraction: Claimed to need smaller footprint; commercial-scale evidence not verified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence specific to recycling circuits found. Related signal: Evolution Metals states it holds about 520 kg of dysprosium metal and has 1.5 t per month of heavy rare earth committed from February 2027, indicating tight heavy rare earth feed. [management_projection] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026113580/ea031009601ex99-1.htm>
9. **Inputs (suppliers to the makers)**: Rare earth extractants (P507, PC88A, D2EHPA, Cyanex), plus HCl, oxalic acid, caustic (chemical; constrained: unknown); Ion-exchange and chromatography resins for rare earth separation (material; constrained: unknown); Mineral acids (hydrochloric, sulfuric, nitric) for magnet leaching (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Solvent extraction mixer-settler banks and plant engineering for rare earth circuits (equipment; constrained: unknown)
- Import warning: recycling-hydromet-reagents-equipment.maker MP Materials Corp..agreements[0]: class 'agreement' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: recycling-hydromet-reagents-equipment.maker Carester SAS (Caremag).agreements[0]: class 'commercial framework' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L6 Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid (`ree-solvent-extraction-equipment-extractants`)

Claims by class: verified 1, hypothesis 6, unknown 2 | priority high

1. **Product**: Mixer-settler banks: rows of tanks, each with an agitated mixing chamber and a settling chamber, in acid-resistant plastics or steel, hundreds of stages in series per heavy-REE circuit, plus pumps, piping and controls. Extractants: acidic organophosphorus liquids, mainly P507/PC88A (2-ethylhexyl phosphonic acid mono-2-ethylhexyl ester), D2EHPA/P204 and Cyanex 272/572/801, diluted in kerosene. Plus hydrochloric and oxalic acid. Exact purity specs not found.
2. **Demand growth to 2030**: Unknown. Non-China separation is being built (Lynas, Energy Fuels, MP, Ucore, Aclara, NioCorp), each needing new banks and extractant, but no sourced demand figure. (No source found within the search budget.) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 4 makers: 1 keep_flagged, 3 not_checked; listed: Syensqo (Cyanex extractants, ex Cytec/Solvay) (Euronext Brussels:SYENS)
4. **Capacity**: Unknown. No sourced global capacity for non-China extractants or mixer-settler fabrication. (Not found.) [unknown]
5. **Capacity expansions**: Ucore Rare Metals (TSXV:UCU); Louisiana Strategic Metals Complex with RapidSX; DoD-funded long-lead equipment arriving; adds 2,000 tpa initial, to 5,000, potentially 7,500 tpa oxide (company statements); capex US$75M project per a bank investor deck; DoD US$22.4M plus US$18.4M Phase 2; Machine #1 commissioning reported H1-2027 (earlier statements said 2026); under_construction [hypothesis] <https://www.mining.com/ucore-gets-additional-18-4m-pentagon-funding-for-louisiana-rare-earth-plant/>; NioCorp Developments (NB); Area 700 multi-circuit REE SX unit with Cyanex 801 and 572 in mixer-settlers, in feasibility design, not built; announced [verified] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-ex96_1.htm>
6. **Qualification and lead times**: A new heavy-REE circuit needs a pilot plant proving the flowsheet, then commissioning to steady state. Extractant is qualified per feed by testwork; switching grade means re-optimising stages.; lead time 2-3 years for a new plant (map record, unsourced) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm>
7. **Substitutes**: Ucore RapidSX (compact high-speed SX) instead of conventional mixer-settlers: Early: first commercial-scale module not yet commissioned (reported H1-2027). [hypothesis]; Ion-exchange, chromatographic or membrane separation: Pilot scale only; not confirmed in this pass. [hypothesis]; Alternative extractants (P507 vs Cyanex 572/801 vs D2EHPA): Possible per feed but needs re-engineering of stages. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Chinese dominance of extractants and mixer-settler fabrication is asserted in the map record. No price, allocation or lead-time evidence found. [hypothesis] <https://rareearthexchanges.com/news/chemicals-the-hidden-backbone-of-rare-earth-refining/>
9. **Inputs (suppliers to the makers)**: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), HCl, oxalic acid, caustic (chemical; constrained: unknown); Phosphorus and 2-ethylhexanol chemical feedstocks for extractant synthesis (raw_material; constrained: unknown; terminal: Commodity chemicals, not decomposed in this pass.)
10. **Expansion equipment**: Hydrometallurgy and solvent-extraction plant engineering and mixer-settler fabrication (service; constrained: unknown)

### L6 Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) (`reo-metallization-furnaces`)

Claims by class: verified 1, management_projection 1, hypothesis 7, unknown 1 | priority high

1. **Product**: Dysprosium and terbium metal (ingot or lump, high purity) and NdFeB or Dy/Tb-bearing alloys, made from separated Dy2O3 and Tb4O7 (or their fluorides). Used as alloy additions or as feed for grain-boundary diffusion in sintered NdFeB magnets. Exact purity and oxygen/carbon specs were not found in a primary source in this pass.
2. **Demand growth to 2030**: Unknown. No sourced market forecast found. REalloys' own plan targets up to 60 t/yr Dy metal and 25 t/yr Tb metal to support about 3,000 t/yr of magnets by 2030. (Company plan, not a market forecast.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>
3. **Makers**: 4 makers: 1 keep, 2 keep_flagged, 1 not_checked; listed: Energy Fuels Inc. (Korean Metals Plant, ex-Australian Strategic Materials) (NYSE American / TSX:UUUU), REalloys Inc. (PMTCM, Euclid, Ohio) (Nasdaq:ALOY), Less Common Metals Ltd (UK) (Nasdaq:USAR), Chinese metal smelters (China Northern Rare Earth SSE:600111, Shenghe SSE:600392, Xiamen Tungsten SSE:600549, China Rare Earth Resources SZSE:000831, Ganzhou and Baotou smelters) (public)
4. **Capacity**: Unknown. No total or by-maker nameplate for Dy/Tb metal was found. Energy Fuels says it is expanding KMP metal and alloy capacity but no figure was found. (Web search budget was exhausted before KMP capacity could be checked. Any KMP tonnage from memory is unverified and not recorded.) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: Energy Fuels (NYSE American/TSX:UUUU); Expanding Korean Metals Plant metal and alloy capacity; planned American Metals Plant to convert Mill-produced oxides to metals and alloys; adds Unknown; capex Unknown; Unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; REalloys (Nasdaq:ALOY); Dy/Tb metallization pilot and commercial-scale metallization facility with Saskatchewan Research Council; Phase 2 target of 60 t/yr Dy metal and 25 t/yr Tb metal; adds 60 t/yr Dy, 25 t/yr Tb (target); capex Unknown; No later than 2030; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm>; USA Rare Earth (Nasdaq:USAR); Expansion of Less Common Metals UK facility and a planned Less Common Metals facility in France; adds Unknown; capex Unknown; Unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
6. **Qualification and lead times**: Magnet makers must qualify metal for oxygen, carbon and impurity limits and for melting behavior; the U.S. defense and January 2027 sourcing rules add provenance limits. Lead time not found.; lead time Unknown [hypothesis]
7. **Substitutes**: Buy Dy/Tb metal or Dy/Tb-bearing alloy from Chinese smelters under export licences: Available today but subject to Chinese licensing and the January 2027 US sourcing rule (per the parent map record). [hypothesis]; Use oxide or fluoride directly in grain-boundary diffusion or in-house reduction: Some magnet makers do this in-house, notably Chinese ones; this reduces dependence on merchant metal. [hypothesis]; Lower-Dy and Dy-free magnet designs: Cuts but does not remove Dy/Tb demand for high-temperature grades. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: USAR plans to send its Dy oxide to Less Common Metals for qualification and conversion into metal, showing that non-Chinese metallization is a needed link. [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm>
9. **Inputs (suppliers to the makers)**: Separated Dy and Tb oxide (material; constrained: yes); Rare earth fluorides and fluoride salts (chemical; constrained: unknown); Distilled calcium reductant (raw_material; constrained: unknown; terminal: Commodity metal); Tantalum crucibles and sheet (material; constrained: unknown; terminal: Raw material)
10. **Expansion equipment**: Vacuum reduction and distillation furnaces (equipment; constrained: unknown)

### L6 Tungsten APT and high-purity tungsten powder (`tungsten-apt-powder-rare-earth`)

Claims by class: verified 2, hypothesis 8, unknown 2 | priority high

1. **Product**: Ammonium paratungstate (APT, about 88-89% WO3, 99.9%+ purity crystalline salt) and hydrogen-reduced tungsten metal powder (99.95%+ W, controlled particle size) pressed and sintered into 99.95% W cathode rods and W/Mo crucibles for NdPr molten-salt electrolysis cells.
2. **Demand growth to 2030**: Not quantified. Demand pull is defense, cutting tools and semiconductors; the cathode use in rare-earth metal cells is a very small share. Elmet plans a five-fold tungsten powder capacity increase (management_projection). (No sourced 2030 demand forecast was found within the search budget.) [unknown]
3. **Makers**: 6 makers: 5 keep_flagged, 1 not_checked; listed: Elmet Group Co. (US (listing venue not confirmed in filing quotes):ELMT), Xiamen Tungsten Co. (SSE:600549), China Tungsten and Hightech Materials (Chongyi Zhangyuan Tungsten) (SZSE:000657 (parent) / 002378 (Zhangyuan)), A.L.M.T. Corp. (subsidiary), Masan High-Tech Materials (H.C. Starck Solutions) (HOSE/UPCoM Vietnam:MSR)
4. **Capacity**: Global total unknown (not found). Known: Almonty Sangdong GTP offtake minimum 210,000 MTU/yr concentrate after ramp-up; Elmet plans 5x powder capacity. (No source gave world APT or powder capacity; per-maker figures are partial.) [unknown] <https://www.barchart.com/story/news/3270367/almonty-expands-sangdong-tungsten-offtake-agreement-with-global-tungsten-powders-to-us490-million-in-contracted-annual-revenue-at-current-apt-pricing>
5. **Capacity expansions**: Elmet Group; Five-fold tungsten powder capacity at Lewiston ME, Coldwater MI, Euclid OH (over 165M USD); adds 5x current powder capacity; capex 165M USD; 2026 plan; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Elmet / Blue Moon JV; Restart Springer (Nevada) APT plant; binding letter agreement 2026-09-11, definitive agreements expected within 12 months; adds unknown; capex about 75M USD from DoW funds; definitive agreements by Sep 2027; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Almonty Industries; Sangdong mine (Korea) processing started July 2026, ramping to Phase I; planned downstream tungsten oxide plant; ramp 2026; under_construction [hypothesis] <https://www.mining-technology.com/news/almonty-processing-operations-sangdong-mine/>
6. **Qualification and lead times**: Cathode-grade W is about 99.95% purity with low Fe, Mo, K, O and controlled grain size; each cell operator qualifies parts by campaign life and metal carbon/impurity pickup. Specific lead times not found.; lead time Unknown. A Chinese export licence reportedly takes months (Fastmarkets snippet, hypothesis). [hypothesis] <https://www.fastmarkets.com/insights/tungsten-markets-fragmenting-as-domestic-chinese-apt-market-diverges-from-exports/>
7. **Substitutes**: Molybdenum crucibles/cathodes: Already used in some cell designs; Mo is also Chinese-dominated [hypothesis]; Graphite crucible: Feasible for lower grade metal, carbon pickup [hypothesis]; Tungsten scrap/recycled carbide as feed: Kennametal uses scrap carbide and ore to make oxide (verified in 10-K); partial [verified]
8. **Shortage and pricing evidence**: Shortage: China licensed only 15 exporters for 2026-27; Western tungsten prices nearly quadruple China's (2026-10) [hypothesis] <https://www.canadianminingjournal.com/news/western-tungsten-prices-nearly-quadruple-chinas-report/>; Shortage: US Department of War committed 450.0M USD of capital to Elmet, including a tungsten prepayment facility for Blue Moon concentrate and 75M USD to a JV restarting the Springer APT plant (2026-11-09) [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm>; Pricing: Rotterdam APT rose from about 900-940 USD/mtu in Jan 2026 to 1,650-1,900 by mid-Feb and about 3,050 in late April; China ex-works fell 58% Mar-Sep while Rotterdam rose 39% (2026) [hypothesis] <https://fastmarkets.com/insights/tungsten-2026-geopolitics-sets-global-tone>
9. **Inputs (suppliers to the makers)**: Tungsten ore concentrate (scheelite, wolframite) (raw_material; constrained: yes; terminal: Mined raw material)
10. **Expansion equipment**: Hydrogen reduction furnaces for APT to W powder (equipment; constrained: unknown); APT refinery equipment (autoclaves, ion exchange, crystallizers) (equipment; constrained: unknown)
- Import warning: tungsten-apt-powder-rare-earth.maker Elmet Group Co..agreements[0]: class 'binding letter agreement; definitive terms pending' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters (`vacuum-pumping-chambers-strip-caster`)

Claims by class: verified 1, management_projection 1, hypothesis 9 | priority medium

1. **Product**: Complete vacuum melt-and-cast chamber for NdFeB strip casting: stainless or carbon steel water-cooled vessel rated for roughly 10^-2 to 10^-3 mbar plus argon backfill; pumping train (backing dry or oil-sealed rotary-vane pumps plus Roots boosters, sized by the furnace builder for batches typically of hundreds of kg to about 1 tonne); water-cooled copper or copper-alloy chill wheel (typically hundreds of mm to about 1 m diameter) with surface speed set to produce 0.2-0.4 mm flake; tundish and flake collection. Sizing and wheel specification are my own knowledge, not sourced here.
2. **Demand growth to 2030**: Not found as a number for the pump/vessel/wheel sub-component. Proxy: strip-cast alloy capacity is being added at multiple sites (China Northern Rare Earth 50,000 tpa project; Korea Metals Plant 1,300 to 3,600 tpa; USA Rare Earth and Vulcan Elements US capacity), each needing a caster plus pumping. ULVAC says it expects rare-earth-magnet vacuum melting furnace orders of about 3x the prior year. (Inference from caster count growth; the 3x order figure is a search-result snippet (not read in full) citing ULVAC's own statement. Energy Fuels Phase 2 doubles its strip casters from 1 to 2 (read in 10-Q).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 8 makers: 1 keep, 4 keep_flagged, 3 not_checked; listed: ULVAC, Inc. (rare-earth magnet vacuum melting/strip casting furnaces; ULVAC Korea, ULVAC China subsidiaries) (TSE:6728), Atlas Copco (Edwards Vacuum, Leybold) (Nasdaq Stockholm:ATCO-A / ATCO-B), Ebara Corporation (TSE:6361), ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG)
4. **Capacity**: Unknown for pumps, vessels and wheels as a standalone category. ULVAC new Japan furnace plant: up to 12 units a year from about Sept 2026 (snippet). One caster at Korea Metals Plant supports roughly 1,800 tpa per caster (3,600 tpa with two casters, calculated). (3,600 tpa / 2 casters = 1,800 tpa per caster is arithmetic on a filing statement; ULVAC capacity is from an unopened search snippet.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
5. **Capacity expansions**: ULVAC; New Japan production of rare-earth-magnet vacuum melting furnaces, up to 12 units per year, in addition to China subsidiary production; adds up to 12 furnaces per year; capex unknown; operation from about September 2026; announced [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>; Consarc (Inductotherm Group); Vacuum induction strip-casting furnace (VIM-SC) commissioned with Vulcan Elements in North Carolina; adds unknown; capex unknown; 2026 (date not confirmed); completed [hypothesis] <https://www.heattreattoday.com/?p=63994>; Energy Fuels (Korea Metals Plant, buyer of caster); Second strip caster purchased and being installed; adds to 3,600 tpa NdFeB alloy total; capex unknown; Phase 2, 2026-2027; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
6. **Qualification and lead times**: Furnace builders must prove oxygen pick-up control, flake thickness uniformity and microstructure (alpha-Fe-free flake), batch size and wheel life. The magnet or alloy maker then qualifies the flake through its own sintering trials and customer magnet approval. Pump trains need compatibility with rare-earth metal fume and dust (filters, oil management). Specifics are my own knowledge.; lead time Not found for pumps. ULVAC and EM&T purchase orders (May 2026) call for delivery and installation of 13 sintered-magnet machines by Nov 2026, about 6 months, described as 'expedited'. Typical furnace lead times of 12-18 months are my own estimate. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026056264/ea029072001ex99-1.htm>
7. **Substitutes**: Melt spinning (rapid quench) or atomisation to make powder instead of strip casting for sintered magnets: Low for sintered NdFeB: strip casting is the standard route; melt-spun powder is used for bonded magnets and is also vacuum or inert-gas based, so it does not avoid vacuum vessels. Hypothesis. [hypothesis]; Reduction-diffusion or other direct powder routes (HyProMag-style hydrogen processing of scrap, or direct alloying): Niche; recycling routes bypass strip casting for part of the feed. Hypothesis. [hypothesis]; Substituting pump brands (any of Atlas Copco/Leybold/Edwards, Busch/Pfeiffer, Ebara, ULVAC, Chinese makers): High. Pump trains are largely interchangeable between vendors; furnace builders qualify more than one. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence of a pump, vessel or wheel shortage. Evidence points to a furnace-builder bottleneck instead: ULVAC reports order intake ~3x and is adding Japan capacity of up to 12 units a year; Energy Fuels' caster expansion and EM&T's 13-machine rush order show equipment as a gating item. (2026-05-07) [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>; Pricing: No price increase or allocation evidence found for pumps. Furnace builders appear to have order-book strength, but no price data found. (2026-12-11) [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>
9. **Inputs (suppliers to the makers)**: Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) (component; constrained: unknown); Dry, oil-sealed and Roots vacuum pump trains (component; constrained: no); Medium-frequency induction power supplies and crucibles for rare-earth melting (component; constrained: unknown); Fabricated stainless/carbon steel vacuum vessels, seals and valves (component; constrained: no; terminal: Generic welded steel fabrication)
10. **Expansion equipment**: Qualified rare-earth strip-casting furnace builders (delivery slots) (equipment; constrained: yes)
- Import warning: vacuum-pumping-chambers-strip-caster.maker ULVAC, Inc. (rare-earth magnet vacuum melting/strip casting furnaces; ULVAC Korea, ULVAC China subsidiaries).agreements[0]: class 'purchase order' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L6 High-vacuum pumps and hydrogen-safe systems (`vacuum-pumping-systems-melt`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Dry (oil-free) rough pumps and Roots boosters sized for 1-10 m3 furnaces, plus turbomolecular, diffusion or cryo pumps reaching about 1e-3 to 1e-5 Pa. Hydrogen service versions need oil-free or inert-purged design, ATEX or equivalent certification, and leak rates better than about 1e-9 mbar l/s. Delivered as pumping skids with valves, gauges and controls.
2. **Demand growth to 2030**: Unknown for this part. It tracks furnace and magnet-line additions outside China and is not separately reported. Hypothesis: low double-digit percent a year from a small base, while the wider vacuum pump market grows mid single digits a year. (No source found for a growth figure for magnet-line pumping. Web search budget was used up, so no industry report could be checked.) [hypothesis]
3. **Makers**: 7 makers: 1 keep, 5 keep_flagged, 1 not_checked; listed: Atlas Copco AB (Edwards Vacuum, Leybold) (Nasdaq Stockholm:ATCO-A / ATCO-B), Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) (NYSE:IR), Agilent Technologies (Varian vacuum) (NYSE:A), ULVAC Inc. (TSE:6728), Ebara Corporation (incl. Osaka Vacuum) (TSE:6361), Shimadzu Corporation (TSE:7701)
4. **Capacity**: Unknown. No maker publishes capacity for magnet-grade vacuum pumps. Not constrained at the industry level by anything found. (No capacity figure found in SEC filings. Not checked outside SEC.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace builders (ULVAC, ALD, SECO/WARWICK) design in a pump set and the magnet maker accepts it with the furnace. Hydrogen service needs explosion-safety certification and tests on ultimate pressure, pump-down time and leak rate. Lead time for standard dry pumps is typically weeks to a few months (hypothesis).; lead time Hypothesis: 2-6 months for dry pump skids. Not verified. [hypothesis]
7. **Substitutes**: Oil-sealed rotary vane plus diffusion pumps instead of dry pumps: Works and is cheaper, but risks oil contamination of rare-earth powder and is a hydrogen fire risk. Still used in some Chinese furnaces. [hypothesis]; Chinese-made pumps (e.g. Kyky, Beijing Zhongke Keyi and similar, unverified): Used in China. Western government-backed buyers may avoid them. Not verified in this pass. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision rotors and bearings for turbomolecular pumps (component; constrained: unknown)
10. **Expansion equipment**: Vacuum furnace builders (equipment; constrained: unknown)
- Import warning: vacuum-pumping-systems-melt.substitutes[0]: no class; treated as hypothesis
- Import warning: vacuum-pumping-systems-melt.substitutes[1]: no class; treated as hypothesis

### L6 Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) (`yellow-phosphorus-chlorides`)

Claims by class: hypothesis 9 | priority low

1. **Product**: Elemental (white/yellow) phosphorus P4, technical grade, shipped as solid under water; phosphorus trichloride (PCl3) and phosphorus oxychloride (POCl3) as fuming liquids of roughly 98-99%+ purity in lined isotanks or drums. Standard industrial grade is enough for extractant synthesis; low arsenic and iron matter for ester purity (hypothesis).
2. **Demand growth to 2030**: Not found for the extractant use, which is tiny next to glyphosate and flame retardants. Market-report PCl3 forecasts (USD 2.2bn 2025 to 4.0bn 2033) are unverified. (Search snippets of paid market reports; not opened. No filing states growth.) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/phosphorus-trichloride-companies.asp>
3. **Makers**: 8 makers: 6 keep_flagged, 2 not_checked; listed: ICL Group Ltd (NYSE and TASE:ICL), Hubei Xingfa Chemicals Group (SSE:600141), Yunnan Yuntianhua Co (SSE:600096), Sichuan Chuanheng Phosphorus Chemical (Chuanheng Co) (SZSE:002895), Zhejiang Xin'an Chemical Industrial Group (SSE:600596), LANXESS (XETRA:LXS)
4. **Capacity**: Global industrial-grade PCl3 capacity about 1.33 million t in 2025 (one report); China yellow phosphorus output about 953,000 t in 2025 (+15.5% y/y). Neither figure is verified from a primary source. No per-maker capacity found. (Web snippets only) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Phosphorus-Trichloride-Competitive-Landscape-39438837>
5. **Capacity expansions**: Unnamed Korean producer; PCl3 facility of 20,000 t/yr aimed at localising battery material supply chains; adds 20,000 t/yr PCl3; unknown; unknown [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Phosphorus-Trichloride-Competitive-Landscape-39438837>
6. **Qualification and lead times**: Commodity chemical: purity and impurity specs on a certificate of analysis, a supplier audit, and trial lots at the extractant maker. Handling needs dangerous-goods transport licences. In China, yellow phosphorus producers need provincial licences and are restricted by pollution and power-use controls. Lead time not found.; lead time Unknown; likely weeks to months for supplier approval (hypothesis) [hypothesis] <https://www.chinabaogao.com/market/202607/805338.html>
7. **Substitutes**: Phosphorylation via P2O5 or phosphoric acid (thermal or purified wet-process) instead of PCl3/POCl3: Possible for some esters (D2EHPA is classically made from P2O5), but P2O5 itself comes from yellow phosphorus; so substitution does not escape the phosphorus root. [hypothesis]; Wet-process phosphoric acid based routes: Limited; purity is insufficient for most organophosphorus intermediates without extra purification. [hypothesis]; Non-phosphorus extractants (naphthenic acid, amines) or ion exchange: Low near term for full-scale NdPr/Dy/Tb separation. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage found for rare-earth use. Yellow phosphorus price rose 3.8% in January 2026 and PCl3 raw-material cost pressure was reported in H1 2026 as sulphur-driven wet-acid costs shifted demand to thermal phosphorus; 2025 average price was slightly down on new capacity. 2026 began with a PCl3 surplus. (2026) [hypothesis] <https://www.chemanalyst.com/NewsAndDeals/NewsDetails/china-yellow-phosphorous-prices-rise-3-8-in-january-2026-amidst-41211>; Pricing: No evidence of pricing power for this part. POCl3 quoted about 4,600-4,800 yuan/t in Shandong on 2026-02-24 (single-day sample, unopened snippet). ICL states its Industrial Products segment keeps no significant order backlog, so no backlog signal is available. (2026-02-24) [hypothesis] <https://caifuhao.eastmoney.com/news/20260225083702658175160>
9. **Inputs (suppliers to the makers)**: Phosphate rock, coke and silica for the phosphorus furnace (raw_material; constrained: unknown; terminal: Mined raw material); Chlorine (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Submerged-arc electric phosphorus furnaces and condensers (equipment; constrained: unknown)

### L7 Hydrogen decrepitation and demagnetising furnaces for scrap (`demagnetisation-hydrogen-processing-furnaces`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Sealed, hydrogen-rated vacuum/inert vessel with heating (about 100-500 C range for demagnetising and HD) and cooling, for batch processing of whole NdFeB magnets or magnet-bearing scrap into coarse powder; rotating-drum or tank form; typically 50-500 kg batches (unverified).
2. **Demand growth to 2030**: Unknown as a number. Qualitative: the Western magnet-recycling projects announced (HyProMag UK/US/Germany, MP Materials, Cyclic Materials, USA Rare Earth) imply new furnace purchases, but no equipment-unit forecast was found. (Inferred from company recycling plans; no equipment-market source found.) [hypothesis]
3. **Makers**: 1 makers: 1 not_checked
4. **Capacity**: Unknown. No count of installed scrap-processing HD furnaces or builder output found. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hydrogen pressure/explosion safety certification (ATEX/PED in the EU, equivalent elsewhere), oxygen-free handling of pyrophoric powder, process validation by the recycler. Lead time: unknown; the map record states no lead-time evidence was found.; lead time unknown [hypothesis]
7. **Substitutes**: Chemical or hydrometallurgical recycling that dissolves magnets in acid (e.g. Cyclic Materials, Solvay, others), skipping HD: Feasible and commercial in places, but gives oxides rather than ready-to-sinter powder; different cost and product. [hypothesis]; Mechanical crushing/milling of demagnetised magnets under inert gas: Possible but needs fully demagnetised pieces and gives oxidation-prone powder; HD is the preferred route for sintered magnets. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity hydrogen gas supply and safety systems (material; constrained: no; terminal: Commodity industrial gas)
10. **Expansion equipment**: Vacuum, hydrogen and electron-beam furnaces (equipment; constrained: unknown)

### L7 Dry, oil-sealed and Roots vacuum pump trains (`dry-roots-vacuum-pump-trains`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Backing pumps (dry screw or oil-sealed rotary vane) plus Roots boosters, sized for melt chambers of hundreds of kg to about 1 tonne, base pressure around 10^-2 to 10^-3 mbar before argon backfill; for sintering furnaces, dry or oil pumps with diffusion or Roots stages to about 10^-3 to 10^-4 mbar; hydrogen-decrepitation lines need hydrogen-safe, ATEX-rated trains. Delivered as skid-mounted packages with controls. Specification is my own knowledge (hypothesis).
2. **Demand growth to 2030**: Unknown for this part specifically. It follows ex-China magnet plant build-out (a handful of new strip casters and sintering lines) and is small against semiconductor fab demand for the same pumps. (No source found that sizes pump demand for magnet plants. Not searched beyond SEC full text (web budget exhausted).) [unknown]
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Atlas Copco AB (Edwards Vacuum, Leybold) (Nasdaq Stockholm:ATCO-A / ATCO-B), Ebara Corporation (TSE:6361), ULVAC Inc (TSE:6728), Ingersoll Rand Inc. (Gardner Denver, Nash, Elmo Rietschle) (NYSE:IR)
4. **Capacity**: Unknown. Not found in any filing; pump makers do not disclose capacity. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The furnace builder specifies the pump; magnet makers qualify the whole furnace. Pumps need to tolerate argon, hydrogen (decrepitation) and fine rare-earth dust, with leak-tightness and ATEX/explosion safety for hydrogen. Lead times not found; standard dry pumps are catalogue products, so I expect weeks to a few months (hypothesis).; lead time Unknown (not found) [hypothesis]
7. **Substitutes**: Oil-sealed rotary-vane instead of dry pumps, or liquid-ring and diffusion pumps for sintering: High: interchangeable among vendors and technologies for most duties; dry pumps preferred for cleanliness and powder contamination. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision cast iron housings and machined lobe rotors for Roots and screw pumps (component; constrained: no); Vacuum pump oils and PFPE fluids (material; constrained: no; terminal: Commodity lubricants.); Electric motors and drives for dry pumps (component; constrained: no)
10. **Expansion equipment**: Pump assembly and helium-leak test equipment (equipment; constrained: unknown)

### L7 EV motor and wind-generator decommissioning and take-back logistics (`eol-motor-wind-ev-takeback`)

Claims by class: verified 1, hypothesis 9 | priority medium

1. **Product**: Collected end-of-life permanent-magnet motors, generators and magnet-bearing assemblies (EV traction motors, wind generator rotors), delivered sorted to a magnet-recovery plant. No standard grade or form; recycler capacity is quoted in tonnes per year of magnet-bearing material.
2. **Demand growth to 2030**: Not quantified. Announced recycler capacity goes from near zero in 2025 to tens of thousands of tonnes per year of magnet-bearing scrap by 2026-2028. The map record says large EU end-of-life streams arrive late in the decade. (Search snippets on plant announcements plus the map record; no primary source read.) [hypothesis]
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: MP Materials Corp. (NYSE:MP), Mkango Resources Ltd (HyProMag) (AIM/TSXV (hypothesis):MKA), American Resources Corp (ReElement Technologies) (Nasdaq:AREC)
4. **Capacity**: Unknown for take-back logistics itself. Processing capacity announced: Cyclic Materials Mesa, Arizona up to 25,000 t/yr of magnet-bearing products (opened 2026-09-09, per trade press); Cyclic Germany plan 25,000 t/yr (not yet a final investment decision); HyProMag UK Tyseley up to 300 t/yr of magnet blocks; HyProMag USA Texas about 1,048 to 1,526 t/yr (not built, finishing H1 2027, recycling Q2 2028). (Web search snippets only; not opened.) [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/>
5. **Capacity expansions**: Cyclic Materials; Mesa, Arizona plant opened; adds up to 25,000 t/yr magnet-bearing products; 2026-09; completed [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/>; Cyclic Materials; Germany and McBee, South Carolina campus (over $82m); announced [hypothesis] <https://finance.yahoo.com/news/cyclic-materials-invests-82m-rare-110314291.html>; HyProMag GmbH (Mkango/CoTec JV); Pforzheim, Germany commercial plant started operations; 2026-04; completed [hypothesis] <https://source.benchmarkminerals.com/article/site-visit-hypromag-opens-uks-first-rare-earth-magnet-recycling-facility>; HyProMag USA (Mkango); Texas hub, Northlake: finishing then recycling; spoke pre-processing sites at ILS in South Carolina and Nevada; finishing H1 2027, recycling Q2 2028; announced [hypothesis] <https://www.accessnewswire.com/newsroom/en/metals-and-mining/hypromag-usa-to-establish-early-magnet-finishing-capability-as-part-of-phased-tex-1196596>; MP Materials; Scaled magnet recycling at Mountain Pass for Apple, including post-consumer feed; announced [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>
6. **Qualification and lead times**: Not found. Likely: safe dismantling of high-voltage EV batteries and motors, and a plant able to recover magnets. Recovered feed must also be requalified by magnet makers. Hypothesis.; lead time Unknown; Cyclic reports about 17 months from announcement to opening of Mesa plant (hypothesis) [hypothesis]
7. **Substitutes**: Mine-derived primary NdPr oxide and metal: Primary supply is far larger today; recycling is a complement, not a replacement, until the 2030s [hypothesis]; Post-industrial swarf and production scrap (already available, cleaner): High; this is where early recyclers actually get feed, e.g. the 10-year Cyclic and Vacuumschmelze deal for magnet production byproducts [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Dismantling and de-manufacturing of EV traction motors and wind generators (service; constrained: unknown)
10. **Expansion equipment**: Hydrogen decrepitation and magnet scrap processing equipment (equipment; constrained: unknown)

### L7 E-scrap and hard-drive shredding and pre-sorting networks (`ewaste-hdd-shredding-presorting`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Magnet-rich hard-drive fraction (whole drives, shredded drives, or cut-out magnet corners/voice-coil assemblies) with data destroyed or wiped and steel/aluminium/PCB removed; delivered in tonne lots to a rare-earth processor with known NdFeB content.
2. **Demand growth to 2030**: Unknown for this service. Demand follows Western recycled-magnet processors' feed needs (Cyclic Materials, a South Carolina campus planned for 2028 per trade press). Hard-drive supply: Seagate states hard drives support the majority of exabytes shipped into data centres, so retired-drive volumes should rise with data-centre decommissioning, but no tonnage forecast found. (No sourced forecast of recoverable magnet tonnage; direction inferred from data-centre buildout and Sims' reported 77% FY26 SLS revenue growth.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1137789/000113778926000159/stx-20260703.htm>
3. **Makers**: 3 makers: 3 not_checked; listed: Sims Lifecycle Services (division of Sims Limited) (ASX:SGM), Iron Mountain Inc (Asset Lifecycle Management) (NYSE:IRM)
4. **Capacity**: Unknown. ERI states eight US recycling facilities for the Cyclic partnership; no tonnes of magnet-bearing drives per year found for any operator. (No filing or release stating pre-sorted magnet-fraction tonnage.) [unknown] <https://resource-recycling.com/e-scrap/2026/07/21/eri-cyclic-materials-team-up-on-e-scrap/>
5. **Capacity expansions**: ERI (Electronic Recyclers International, private); Partnership to pre-process magnet-bearing electronics at eight US facilities and route to Cyclic Materials; ERI also made an investment in Cyclic (Sept 2026), reported as first recycler investment in a rare-earth downstream partner.; adds Unknown; capex Investment amount not found; Partnership July 2026; Cyclic South Carolina campus 2028; announced [hypothesis] <https://resource-recycling.com/e-scrap/2026/09/29/eri-investment-to-help-fund-cyclic-materials-expansion/>; Sims Lifecycle Services (Sims Limited, ASX:SGM); Corner-cut hard-drive separation process that isolates the magnet-bearing corner, aggregated and sent to a downstream chemical processor; hyperscale decommissioning growth.; adds Unknown; capex Unknown; Process described on company site, 2025-2026; unknown [hypothesis] <https://www.simslifecycle.com/?p=13956>
6. **Qualification and lead times**: Certified data destruction (NAID/R2/e-Stewards-type certification, customer audits), chain of custody, hazmat and environmental permits, and for brand customers traceability of the recovered material. Magnet-fraction buyers also want known NdFeB content and low contamination. Exact specifications not found.; lead time Unknown; new e-scrap facility permitting typically months (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1645590/000164559025000130/hpe-20251031.htm>
7. **Substitutes**: Direct take-back or dismantling by magnet recyclers (HyProMag/Cyclic's own sourcing, manual or robotic hard-drive disassembly): Partly feasible; Cyclic sources drives, motors, robots and drones directly, but still partners with ERI for volume. [hypothesis]; Swarf from magnet factories instead of end-of-life scrap: Feasible and larger near term, but separate feed (see magnet-swarf-recycling-feed). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Collection and pre-sorting is described as the Western bottleneck; the engine's map cites EMAT's 10-K that processors rely on third-party e-scrap recyclers. I did not independently verify shortage, pricing power or allocation for this service. (2026-12-11) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
9. **Inputs (suppliers to the makers)**: Retired hard drives and data-centre decommissioning volumes (feed) (raw_material; constrained: unknown; terminal: Raw feed generated by customers.); Certified data destruction and secure take-back logistics (service; constrained: unknown; terminal: Compliance service, not decomposable.)
10. **Expansion equipment**: Industrial shredders, drive crushers and corner-cut machines (equipment; constrained: no); Magnetic and eddy-current separators for magnet-fraction recovery (equipment; constrained: no)

### L7 Induction power supplies, PLC controls and oxygen/dew-point sensors (`furnace-controls-power-supplies`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Medium-frequency (about 0.5-10 kHz) solid-state induction power supplies, typically 50 kW to several MW, tuned to vacuum induction melting and strip-casting coils. Industrial PLC/HMI control systems for the line. Zirconia (lambda) oxygen analysers reading ppm-level oxygen, and chilled-mirror or capacitive dew-point sensors down to about -60 C. Grades and specifications are hypotheses from general knowledge, not read from a source.
2. **Demand growth to 2030**: Unknown. It follows capex for ex-China NdFeB lines, which is a derived estimate and not a figure I found. (No source read. This part is a small share of the cost of the furnaces and mills it goes into, so its demand is set by the furnace and jet-mill builders in the parent node.) [unknown]
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: inTEST Corp (Ambrell induction heating division) (NYSE American:INTT), Park-Ohio Holdings (Ajax Tocco Magnethermic) (NASDAQ:PKOH), Neturen Co., Ltd. (TSE:5976)
4. **Capacity**: Unknown. No capacity figure was found for induction supplies, PLCs or sensors dedicated to magnet lines. (These are general industrial products made in volume elsewhere; no magnet-specific capacity data exists in what I searched.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The parts are integrated and qualified by the furnace or mill builder. Atmosphere sensors need calibration to ppm oxygen and low dew point. Power supplies must match coil impedance and vacuum-safe water cooling. Lead time is unknown, and this is a hypothesis. [hypothesis]
7. **Substitutes**: Furnace builders make their own induction supplies. Any major PLC brand can be swapped in.: High. The parts are standardised and multi-sourced, so substitution is mostly an engineering and requalification effort. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: IGBT and SiC power semiconductor modules (component; constrained: unknown); Zirconia oxygen sensor cells and chilled-mirror/capacitive dew-point elements (component; constrained: unknown; terminal: A small commodity sensing element, not worth decomposing further.)
10. **Expansion equipment**: Japanese and European vacuum furnace and jet mill builders (equipment; constrained: unknown)

### L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces (`high-purity-graphite-moly-hot-zones-magnet-furnaces`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Machined isostatic graphite heaters, posts, trays and boxes (high-purity, fine-grain, ash typically below 20 ppm for clean service, often halogen-purified); rigid or soft graphite felt and carbon-carbon (C/C) baffles; or molybdenum/TZM sheet, rod and mesh heating elements with Mo and stainless reflector packs, sized for batch or continuous NdFeB sintering furnaces (about 1,000-1,100 C, below 1e-2 Pa). Specific ash and density grades for magnet furnaces were not verified.
2. **Demand growth to 2030**: Not quantified for this part. Demand follows ex-China sintering furnace additions (MP Materials, Vacuumschmelze, Niron-adjacent and Japanese/Korean/Indian magnet plants) plus replacement of worn hot zones. Likely a small fraction of total special-graphite demand, which is driven by semiconductors, SiC and solar. (No source found that quantifies hot-zone demand for magnet furnaces. Inference from the chain map only.) [hypothesis]
3. **Makers**: 10 makers: 7 keep_flagged, 3 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (includes Calcarb felt) (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Ibiden Co., Ltd. (TSE:4062)
4. **Capacity**: Unknown. No maker states isostatic graphite capacity relevant to magnet hot zones; industry commentary says a large share of isostatic graphite capacity is in China and that ramp-ups are slow. (Not confirmed from a primary source; one third-party report (snippet only) says lead times for new graphite capacity are around 18 months.) [unknown] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
5. **Capacity expansions**: Toyo Tanso / SGL Carbon; Expansion for nuclear (X-energy reactor) graphite, not magnet furnaces. Relevant only as competing use of isostatic graphite capacity.; announced [hypothesis] <https://www.nasdaq.com/articles/sgl-carbon-q2-earnings-call-highlights>
6. **Qualification and lead times**: Magnet makers qualify hot-zone suppliers mainly through the furnace builder. Needs: low ash and low outgassing, no contamination of 1,000 C sintering (carbon and oxygen pickup in NdFeB degrades coercivity), dimensional stability across cycles. Formal qualification times not found.; lead time Not verified. Graphite block production takes months; a third-party report cites about 18 months for new capacity to ramp. [hypothesis]
7. **Substitutes**: Graphite versus molybdenum hot zone: Both used today; moly is cleaner and costlier, graphite cheaper and more common. Choice is set by the furnace design, so one can substitute for the other only by changing the furnace. [hypothesis]; Chinese-made graphite and moly parts: Technically workable and cheaper, but excluded where plants require China-free supply. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No magnet-specific shortage found. Graphite suppliers report weak industrial demand, which is the opposite of allocation. [hypothesis] <https://www.sglcarbon.com/en/newsroom/news/press-report/expected-lower-sales-but-ebitda-margin-improved-forecast-confirmed/>; Pricing: Toyo Tanso said it would raise prices on orders from October 2026 because of rising manufacturing costs. This is one price rise in a weak market, not a shortage signal. [hypothesis] <https://www2.jpx.co.jp/disc/53100/140120260807514273.pdf>
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (material; constrained: unknown); TZM and molybdenum plate and billet (material; constrained: unknown); Molybdenum oxide and hydrogen-reduced Mo powder (material; constrained: unknown; terminal: Commodity metal.)
10. **Expansion equipment**: Graphitisation furnaces and cold isostatic presses (equipment; constrained: unknown)

### L7 Medium-frequency induction power supplies and crucibles for rare-earth melting (`induction-power-supplies-melt`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority medium

1. **Product**: Medium-frequency inverter power supply, water-cooled copper coil and refractory crucible inside a vacuum/argon furnace. Magnet-alloy VIM batch sizes evidenced: 50 kg and 600 kg (ULVAC FVI-50-SC, Magcaster-600C).
2. **Demand growth to 2030**: Unknown for the component. It follows new alloy melting and strip-casting capacity, for example Energy Fuels' 1,300 tpa installed alloy capacity with a 3,600 tpa target, and EMAT's order of 8 ULVAC furnaces. (No market forecast found for this component.) [unknown] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>
3. **Makers**: 5 makers: 2 keep, 2 keep_flagged, 1 not_checked; listed: ULVAC Korea, Ltd. (ULVAC Inc.) (TSE:6728), Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) (NASDAQ:PKOH), inTEST Corp (Ambrell) (NYSE American:INTT), ALD Vacuum Technologies (AMG Critical Materials) (subsidiary)
4. **Capacity**: Unknown; no builder output figures found. [unknown]
5. **Capacity expansions**: Evolution Metals & Technologies (EMAT); Ordered 8 ULVAC Korea VIM and sintering furnaces for rare-earth metal and magnet production in Korea; delivery by 2026-11-30; announced [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
6. **Qualification and lead times**: Furnace must hold vacuum or argon, hold low oxygen, and be sized for 50-600 kg melts. The buyer qualifies it through its own magnet-alloy trials. ULVAC contracts require delivery before full installation and commissioning. Lead time is unconfirmed beyond the dated contract.; lead time EMAT contract signed 2026-05-13, delivery due by 2026-11-30 (about 6.5 months), management_projection. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
7. **Substitutes**: Other melting routes (arc or resistance melting) or buying finished alloy from Chinese alloy makers: Low for new Western plants that want their own alloy; buying alloy is the practical route. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Refractory crucible linings (alumina, magnesia, zirconia) (material; constrained: unknown; terminal: Commodity ceramic consumable; makers not identified.); IGBT or thyristor power semiconductors for the inverter (component; constrained: unknown; terminal: Generic power electronics, not specific to this part.)
10. **Expansion equipment**: Complete vacuum induction melting furnaces for magnet alloy (equipment; constrained: unknown)

### L7 Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) (`magnet-identification-sorting-tech`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Magnetic separators (rare-earth drum/roll types, overband), handheld and inline XRF/LIBS alloy analysers, X-ray/NIR/AI-vision sorters, robotic disassembly cells for HDDs, compressors and EV motors.
2. **Demand growth to 2030**: Unknown. Demand follows magnet recycling build-out (Cyclic Materials, HyProMag, Noveon, Evolution Metals-type platforms) and general scrap-sorting growth; no sourced figure found. (No sizing source found; SEC search returned only an Evolution Metals 8-K stating a planned end-of-life magnet recovery platform (management plan).) [unknown] <https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001866226>
3. **Makers**: 6 makers: 6 not_checked; listed: Hitachi High-Tech (Hitachi analytical XRF; also Hitachi magnet-extraction machines) (subsidiary)
4. **Capacity**: Unknown. Not a capacity-constrained product; general sorter and separator capacity is ample and diversified. (No data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer-side validation on its own scrap mix: detection accuracy for NdFeB vs SmCo vs ferrite, throughput, purity of recovered magnets. No formal certification found; hypothesis.; lead time Unknown; standard separators typically weeks to months (hypothesis). [hypothesis]
7. **Substitutes**: Manual dismantling and hand sorting: Works today and is the current default for end-of-life magnets, but labour-heavy and slow. [hypothesis]; Skip sorting: whole-scrap hydrogen processing (HPMS) or shredding with downstream chemical separation: Feasible for swarf and some mixed feed, lowers need for alloy ID but gives mixed-grade output. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-field NdFeB magnets for separator elements (component; constrained: unknown); X-ray tubes and silicon drift detectors (component; constrained: unknown)
10. **Expansion equipment**: Hydrogen processing furnaces and disassembly machines (equipment; constrained: unknown)

### L7 Custom vacuum chamber fabrication and engineering capacity (`magnet-line-fabrication-capacity`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Custom-built vacuum melting, strip-casting and sintering furnace chambers (welded stainless or carbon-steel pressure vessels, water-cooled, leak-tight to helium-test standards) with heating, pumping and controls, for NdFeB and SmCo production lines.
2. **Demand growth to 2030**: Unknown. Non-China magnet capacity plans (US, Europe, Japan, Korea, India) imply many new furnace lines, but I found no quantified furnace demand figure. (No source read. SEC search found only customer-side mentions (EMAT 8-K 2026-10-29 on new strip-cast and sintering furnace lines).) [unknown]
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: ULVAC, Inc. (TSE:6728), SECO/WARWICK S.A. (incl. Retech) (WSE (Warsaw):SWG), ALD Vacuum Technologies GmbH (Euronext Amsterdam:AMG), PVA TePla AG (XETRA:TPE), Centorr Vacuum Industries (subsidiary)
4. **Capacity**: Not published by any builder; unknown. (Map record says capacity is not published. I found nothing to contradict this.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: proven magnet-specific experience (low-oxygen, inert-gas handling, hydrogen decrepitation and sintering profiles), pressure-vessel codes (ASME/PED), helium leak testing and temperature-uniformity acceptance runs at the customer's site. Not verified.; lead time Unknown. Custom furnaces typically take many months; no source read. [hypothesis]
7. **Substitutes**: Buy furnaces from Chinese builders such as Shenyang Guangtai: Technically feasible but conflicts with the goal of a non-China supply chain, and export or sanction exposure applies. Class: hypothesis, per trade-press note on the map record. [hypothesis]; Use another furnace maker with adjacent experience (for example Centorr, Solar Manufacturing, TAV, or in-house builds): Possible for sintering; magnet-specific process experience is thinner. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Vacuum pumps, graphite or molybdenum heating elements, and chamber steel plate (component; constrained: unknown)
10. **Expansion equipment**: Helium leak detectors and precision welding systems (equipment; constrained: unknown; terminal: General industrial equipment.)
- Import warning: magnet-line-fabrication-capacity.substitutes[0]: no class; treated as hypothesis
- Import warning: magnet-line-fabrication-capacity.substitutes[1]: no class; treated as hypothesis

### L7 Medium-frequency induction power supplies (`mf-induction-power-supplies`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Water-cooled medium-frequency (roughly 0.5-10 kHz) solid-state inverter power supplies, typically 100 kW to several MW, with matched capacitor banks and water-cooled coils, used to induction-melt NdFeB and rare-earth alloy charges inside vacuum induction melting and strip-casting furnaces.
2. **Demand growth to 2030**: Unknown. Demand follows new strip-caster / vacuum induction furnace installs for magnet and rare-earth alloy plants outside China. Evidence that such plants are being ordered: Evolution Metals & Technologies has contracted ULVAC Korea for vacuum induction melting and continuous sintering furnaces (10-Q filed 2026-11-16); Energy Fuels cites vacuum induction furnaces at its Hanau (Germany) plant. No source gives a growth figure for the power supplies themselves. (No quantified forecast found. The qualitative signal comes from filings that mention furnace purchases, not from supply-side data.) [unknown] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) (NASDAQ:PKOH), inTEST Corporation (Ambrell precision induction heating) (NYSE American:INTT), Neturen Co., Ltd. (Tokyo:5976)
4. **Capacity**: Unknown. No industry capacity figure for MF induction supplies serving rare-earth melting was found. (Not researched beyond SEC full-text search; no filing states capacity. The product is a standard industrial one built to order by many firms.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace builders qualify the supply to the furnace (power rating, frequency, coil and crucible match, control integration) and the magnet maker qualifies the whole caster. A drop-in swap of the supply is possible in principle but is not documented in any source I found. Not confirmed for this part.; lead time Unknown; no source found. [hypothesis]
7. **Substitutes**: Resistance or graphite heating instead of induction: Poor for strip casting: induction gives stirring and fast melting of large charges. Hypothesis, not sourced. [hypothesis]; Another vendor's induction supply, including Chinese supplies: Likely feasible given many makers (Chinese casters already use domestic units). Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current IGBT and SiC MOSFET power modules (1200V and above) (component; constrained: unknown); Water-cooled medium-frequency resonant capacitors (component; constrained: unknown); Water-cooled copper tube and coil fabrication (component; constrained: no; terminal: Copper tube winding is not a meaningful bottleneck.)
10. **Expansion equipment**: High-power load test benches and cooling-water skids (equipment; constrained: unknown)

### L7 Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) (`ndfeb-equipment-non-chinese-vendors`)

Claims by class: verified 2, hypothesis 7 | priority medium

1. **Product**: Vacuum induction melting / strip-casting furnaces, hydrogen decrepitation furnaces, nitrogen jet mills, magnetic-field presses, continuous vacuum sintering and grain-boundary-diffusion furnaces; oxygen-controlled (ppm-level) and hydrogen-safe, delivered as a turnkey line or by module.
2. **Demand growth to 2030**: Not quantified. Ex-China sintered magnet plants (MP Materials, USA Rare Earth, Evolution Metals, Energy Fuels alloy and others) are all ordering lines; ULVAC says continuous vacuum melting furnace orders for rare-earth magnets will be about 3x year over year, mainly from European and US magnet makers. (ULVAC forecast comes from a search snippet of its May 2026 notice that I could not open; no total market figure found.) [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>
3. **Makers**: 4 makers: 2 keep, 1 keep_flagged, 1 not_checked; listed: ULVAC, Inc. (TSE:6728), ULVAC Korea, Ltd. (subsidiary), SECO/WARWICK S.A. (WSE:SWG)
4. **Capacity**: Unknown in total. Only ULVAC melting furnace capacity of up to 12 units a year (Japan, from Sept 2026) was seen, via a search snippet. (No vendor discloses magnet-line capacity; not confirmed in a primary document.) [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>
5. **Capacity expansions**: ULVAC; Japan production of continuous vacuum melting furnaces for rare-earth magnets, up to 12 units a year; adds up to 12 units/yr; capex unknown; from Sept 2026; announced [hypothesis] <https://www.ulvac.co.jp/en/news/20260507a/>
6. **Qualification and lead times**: Equipment must hold ppm-level oxygen and moisture control, safe hydrogen handling, and be proven on NdFeB (grain size, alignment, sintered density). Buyers usually want a vendor with magnet-line references. Korean delivery contracts carry performance guarantee insurance (ULVAC Korea).; lead time ULVAC lead time about 6 months (map record, from filings); Evolution Metals ordered 13 more ULVAC machines on an 'accelerated schedule' (Oct 2026). [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026113120/ea030993701ex99-1.htm>
7. **Substitutes**: Chinese-built strip casters, HD furnaces, presses and sintering furnaces: Technically the main alternative and cheaper (reportedly about one third of Western prices, press report), but subject to Chinese export controls on magnet-making technology; whether controls resumed after the 10 Nov 2026 suspension end is not confirmed. [hypothesis]; Other Western furnace builders (PVA TePla, Ipsen, Centorr/AMETEK, Nabertherm) for sintering or melting: Plausible for standard vacuum furnaces; magnet-specific experience is unconfirmed. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Customer is paying for acceleration: Evolution Metals ordered 13 more ULVAC machines on an accelerated schedule within six months of the first eight contracts. [verified] <https://www.sec.gov/Archives/edgar/data/1866226/000121390026113120/ea030993701ex99-1.htm>; Shortage: Vendor backlogs are high, which suggests long queues. SECO/WARWICK group backlog about PLN 713.8m at end Q1 2026, new orders +56% y/y to PLN 206m. [hypothesis] <https://quartr.com/events/seco-warwick-sa-swg-q1-2026_FViRJwfi>; Pricing: ULVAC reports record company-wide orders (nine-month orders up 44.1% year over year to JPY 236.1bn; full-year order forecast raised to JPY 310bn). Not specific to magnets. [hypothesis] <https://www.gyokaidigest.com/companies/ulvac/report/2026-Q3>
9. **Inputs (suppliers to the makers)**: High-purity graphite furnace hot zones and heating elements (component; constrained: unknown); Vacuum pumps and exhaust scrubbers (component; constrained: unknown)
10. **Expansion equipment**: Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr) (equipment; constrained: unknown)
- Import warning: ndfeb-equipment-non-chinese-vendors.maker ULVAC, Inc..agreements[0]: class 'order backlog' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L7 Qualified rare-earth strip-casting furnace builders (delivery slots) (`strip-caster-furnace-builders-capacity`)

Claims by class: verified 1, management_projection 2, hypothesis 9 | priority high

1. **Product**: Vacuum induction melting plus strip-casting (VIM-SC) furnace producing 0.2-0.5 mm NdFeB alloy flake: water-cooled copper chill wheel, tundish, induction crucible, vacuum or argon vessel, typically batch sizes of hundreds of kg to ~1 t per heat (batch size not confirmed).
2. **Demand growth to 2030**: ULVAC expects its rare-earth magnet furnace orders to roughly triple in 2026 versus 2025, mainly from Europe and North America. No 2030 figure found. (Company statement relayed by press; no multi-year forecast found.) [management_projection] <https://www.ulvac.co.jp/en/news/20260507a/>
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: ULVAC, Inc. (TSE:6728), SECO/WARWICK S.A. (Retech unit) (Warsaw (WSE):SWG)
4. **Capacity**: ULVAC Japan line: up to 12 continuous vacuum melting furnace units per year, operations planned from September 2026, in addition to its existing China facility. Global builder capacity is not known. (Trade summaries of ULVAC's 1 May 2026 release (BIS Infotech, Washinmura); I did not open the primary release. Whether these are all strip casters or include other continuous furnaces is not confirmed.) [hypothesis] <https://www.bisinfotech.com/ulvac-establishes-japan-based-production-for-rareearth-magnet-vacuum-melting-furnaces/>
5. **Capacity expansions**: ULVAC; New Japan production line for rare-earth magnet vacuum melting furnaces, dual-site with China; adds Up to 12 units per year; capex unknown; Operations planned September 2026; announced [management_projection] <https://www.jcnnewswire.com/pressrelease/106683/3/>
6. **Qualification and lead times**: Furnace must hold vacuum or argon with very low oxygen, give controlled wheel speed and flake thickness, and be accepted by the magnet maker on alloy quality. Builders need magnet-process references. ULVAC claims over 70% share in each of its continuous furnace lines for the main magnet processes (per its release, as summarised in the search result).; lead time About one year normal. A 2026-10-02 Nikkan Kogyo article reported 2-3 month delays at ULVAC's Chigasaki plant (unconfirmed which products). Company expects normalisation within 6-12 months. [hypothesis] <https://newswitch.jp/p/50431>
7. **Substitutes**: Buying alloy flake from Chinese or other existing casters instead of building one: Available now, but defeats the purpose of ex-China supply and faces export controls and China tolling restrictions. [hypothesis]; Chinese-built strip casters: Technically proven and probably cheaper, but non-Chinese buyers face qualification, support and political limits (unconfirmed). [hypothesis]; Book-mold casting (older route): Gives coarser grains and lower-grade magnets; not an option for high-performance sintered NdFeB. [hypothesis]; Melt-spinning or atomised powder for bonded magnets: Different product (bonded magnets); not a substitute for sintered. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: EM&T placed binding purchase orders with ULVAC Korea for 13 sintered-magnet machines, delivery November 2026. Buyer's own promotional release. (2026-05-14) [hypothesis] <https://www.wboc.com/online_features/press_releases/evolution-metals-technologies-enters-into-strategic-equipment-purchase-agreements-with-ulvac-to-scale-annual-rare/article_219d6144-1e43-5869-9776-677ec596fb32.html>; Shortage: SECO/WARWICK backlog stable at PLN 714m with new orders PLN 206m (Q1 2026); a US rare-earth strip casting system named as a major contract; vacuum segment sales +52% y/y. (2026-09-10) [hypothesis] <https://quartr.com/events/seco-warwick-sa-swg-investor-presentation_FViRvhGB>; Shortage: Energy Fuels' Korean plant has one strip caster installed and Phase 2 adds a second to reach 3,600 tpa alloy; MP Materials added strip casting in 2025. Both are customers for the same builder pool. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm>; Pricing: No equipment price increases found. Delivery slots, not price, appear to be the lever: ULVAC doubling-to-tripling orders and adding a Japan line. (2026-05) [hypothesis] <https://www.japanindustrynews.com/2026/05/ulvac-expands-vacuum-furnace-production-to-meet-rare-earth-magnet-demand/>
9. **Inputs (suppliers to the makers)**: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters (component; constrained: no); Medium-frequency induction power supplies and crucibles (component; constrained: unknown); Precision water-cooled copper chill wheels (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]
- Import warning: strip-caster-furnace-builders-capacity.substitutes[0]: no class; treated as hypothesis
- Import warning: strip-caster-furnace-builders-capacity.substitutes[1]: no class; treated as hypothesis
- Import warning: strip-caster-furnace-builders-capacity.substitutes[2]: no class; treated as hypothesis
- Import warning: strip-caster-furnace-builders-capacity.substitutes[3]: no class; treated as hypothesis

### L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills (`vacuum-pumps-magnet-furnaces`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Roots plus dry (screw/claw) rough pump trains reaching about 1e-2 Pa or better for sintering; diffusion or turbomolecular pumps for high vacuum; hydrogen-compatible, ATEX-rated systems for decrepitation; inert-gas circulation, filtration and oxygen-control hardware for jet mills.
2. **Demand growth to 2030**: Unknown; derived from magnet-line build-out outside China, not quantified (No source found. Vacuum pump demand is dominated by semiconductor fabs; magnet furnaces are a small slice.) [unknown]
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: ULVAC Inc (TSE:6728), Atlas Copco AB (Edwards Vacuum, Leybold) (Nasdaq Stockholm:ATCO-A)
4. **Capacity**: Unknown (No maker capacity found; general vacuum pump supply is broad and not reported by magnet use.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hydrogen-safe design (explosion-rated), dust tolerance, clean oil-free operation. Furnace builders typically specify pumps from catalogue suppliers. Lead times not found. [hypothesis]
7. **Substitutes**: Oil-sealed rotary vane plus Roots pumps in place of dry pumps: High: widely used in sintering furnaces, with more maintenance and backstreaming risk [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision cast pump housings and rotors (component; constrained: unknown); Vacuum pump oils and diffusion pump fluids (material; constrained: no; terminal: Commodity consumable)
10. **Expansion equipment**: unknown [unknown]

### L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) (`water-cooled-copper-chill-wheels`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Forged copper-alloy wheel, typically hundreds of mm to about 1 m in diameter, with internal water cooling channels and a precision-ground rim. Alloy grade, rim roughness and dimensional tolerances are not sourced; the CuCrZr-type alloy is my hypothesis.
2. **Demand growth to 2030**: Unknown. Demand follows installed strip casters, so it follows sintered NdFeB capacity growth. No wheel-specific figure was found. (Not researched. Web search budget was exhausted. Wheels are a wear part, so demand has a replacement component on top of new casters.) [unknown]
3. **Makers**: 2 makers: 2 keep_flagged; listed: ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), ULVAC Inc (TSE:6728)
4. **Capacity**: Unknown. No wheel production capacity found for any maker. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Not found. Hypothesis: the furnace builder qualifies the wheel alloy and surface for flake thickness and microstructure, and the magnet maker re-qualifies the flake and magnet properties after a wheel change.; lead time Unknown [hypothesis]
7. **Substitutes**: Melt spinning or gas atomisation instead of strip casting: Low for sintered magnets. Melt spinning also uses a cooled wheel, and the parent record rates the substitution as low. Hypothesis. [hypothesis]; Other cooled metal wheel materials, such as steel or molybdenum rims on a copper body: Unknown. Not researched. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Oxygen-free copper and CuCrZr alloy plate, forgings and tube (material; constrained: unknown)
10. **Expansion equipment**: Precision machining, deep-hole drilling and brazing or welding of water channels in copper (process; constrained: unknown; terminal: A general machining process with no specific maker identified.)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 Data center cooling motors: magnetic-bearing chillers, pumps and fans `datacenter-cooling-motors-fans` (researched)
  - L2 Electrical steel laminations for stators `thin-gauge-electrical-steel` (not researched; constrained: unknown)
  - L2 High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors `mag-bearing-motors` (not researched; constrained: unknown)
  - L2 High-speed rotor balancing, automatic winding and motor test equipment `rotor-balancing-winding-equipment` (not researched; terminal: Specialised capital equipment, already mapped in cooling chain.; constrained: unknown)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes)
    - L2 Magnet machining, coating, grain-boundary diffusion and magnetising `magnet-finishing-coating-machining` (researched)
      - L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources `heavy-rare-earths-dy-tb` (researched; constrained: yes)
        - L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) `rare-earth-mining-concentrate` (researched)
          - L4 Heavy mineral sands mining (source of by-product monazite) `mineral-sands-titanium-zircon-mining` (not researched; terminal: Mined ore; monazite is a by-product of titanium and zircon mining.; constrained: no)
          - L4 Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China `ionic-clay-heavy-rare-earth-feed` (researched; constrained: yes)
            - L5 Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China `heavy-rare-earth-separation-ex-china` (researched; constrained: yes)
              - L6 Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) `reo-metallization-furnaces` (researched; constrained: unknown)
              - L6 Radiological permitting and waste management for thorium/uranium-bearing streams `thorium-uranium-radiological-permitting` (not researched; terminal: Regulatory permit, cannot be decomposed physically.; constrained: unknown)
              - L6 Recycled magnet swarf and end-of-life magnet oxide feed `magnet-swarf-and-end-of-life-recycled-feed` (researched; constrained: unknown)
                - L7 Sintered NdFeB manufacturing scrap (swarf, offcuts) and end-of-life magnets `ndfeb-sintered-magnet-scrap-supply` (not researched; terminal: Raw feed arising from magnet manufacturing; constrained: yes)
                - L7 Solvent extraction mixer-settler banks and extractants `rare-earth-solvent-extraction-equipment` (not researched; constrained: unknown)
              - L6 Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid `ree-solvent-extraction-equipment-extractants` (researched; constrained: yes)
                - L7 Hydrometallurgy and solvent-extraction plant engineering and mixer-settler fabrication `solvent-extraction-plant-engineering` (not researched; constrained: unknown)
                - L7 Phosphorus and 2-ethylhexanol chemical feedstocks for extractant synthesis `organophosphorus-feedstocks` (not researched; terminal: Commodity chemicals, not decomposed in this pass.; constrained: unknown)
            - L5 Mining fleet, leach pads, thickeners, filter presses and precipitation plant `mining-hydrometallurgy-equipment-clay` (researched; constrained: unknown)
              - L6 Acid-resistant pumps, tanks, liners and reagents (ammonium sulfate, oxalic acid) `acid-resistant-pumps-tanks` (not researched; terminal: Commodity chemical and standard fabricated parts; constrained: no)
              - L6 Mining haul trucks and excavators `mining-fleet-haul-trucks` (not researched; terminal: Standard equipment; constrained: unknown)
            - L5 Myanmar Kachin and southern China ionic clay concentrate (incumbent feed) `myanmar-chinese-clay-feed-supply` (not researched; terminal: Mined raw material controlled by China; constrained: yes)
            - L5 Xenotime and monazite heavy mineral concentrate from mineral sands and hard rock `heavy-ree-xenotime-sands-concentrate` (not researched; terminal: Mined ore; constrained: yes)
          - L4 Mining, grinding and flotation equipment and reagents `mining-flotation-reagents-equipment` (not researched; terminal: Generic mining and mineral processing equipment (mills, flotation cells, magnetic separators) with many suppliers.; constrained: no)
          - L4 Radioactive tailings handling and licensing (thorium/uranium in monazite) `thorium-uranium-licensing` (researched; constrained: unknown)
            - L6 Radiological permitting and waste management for thorium/uranium-bearing streams `thorium-uranium-radiological-permitting` (not researched; terminal: Regulatory permit, cannot be decomposed physically.; constrained: unknown) (seen above)
          - L4 Solvent extraction equipment, extractants and acids for rare earth separation `rare-earth-solvent-extraction-reagents` (researched; constrained: unknown)
            - L5 Calcination kilns and oxalate precipitation and filtration units `calcination-kilns-oxalate-precip` (researched; constrained: unknown)
              - L6 Clean, low-contamination kiln lining and heat-resistant alloy tubes `kiln-refractory-lining-high-purity` (not researched; constrained: unknown)
              - L6 Filter presses, candle filters and centrifuges for oxalate cake `oxalate-filter-presses-candle-filters` (not researched; constrained: no)
              - L6 Rotary and multi-hearth calcining kilns and controlled-atmosphere furnace builders `industrial-furnace-vendors` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
            - L5 Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) `mixer-settler-fabrication` (researched; constrained: unknown)
              - L6 Corrosion-resistant pumps and agitators `corrosion-resistant-pump-castings-and-rotors` (not researched; constrained: unknown)
              - L6 FRP resins (vinyl ester) and glass fibre for corrosion-resistant tanks `frp-resin-glass-fibre` (not researched; terminal: Commodity material; constrained: no)
              - L6 Polypropylene and HDPE sheet and welding `pp-hdpe-sheet` (not researched; terminal: Commodity material; constrained: no)
              - L6 Rubber and PTFE lining services for steel vessels `rubber-ptfe-lining` (not researched; terminal: Generic lining shops; not researched.; constrained: unknown)
              - L6 SX circuit design, pilot proving and commissioning (Ucore RapidSX, SRC, Hatch, Fluor and others) `sx-process-design-licensing` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
            - L5 SX process design, pilot testing and commissioning engineers `sx-process-design-pilot-know-how` (researched; constrained: yes)
              - L6 Continuous pilot and demonstration SX plants (testing facilities) `pilot-demo-plants-sx` (researched; constrained: unknown)
                - L7 Mixer-settler banks, pumps and tanks for SX `mixer-settler-sx-equipment` (not researched; constrained: unknown)
                - L7 Representative mine or recycled-magnet feed for pilot campaigns `rare-earth-pilot-feed` (not researched; terminal: Developer's own ore or concentrate; constrained: unknown)
              - L6 Experienced rare earth separation process engineers and plant operators (labor pool) `experienced-ree-separation-operators-talent` (not researched; terminal: Human expertise; cannot be decomposed physically; constrained: yes)
              - L6 Representative feed samples (concentrate, MREC, recycled oxide) for pilot runs `feed-samples-for-pilot` (not researched; terminal: Mined or recycled material; constrained: unknown)
        - L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) `rare-earth-separation` (researched)
          - L3 Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) `rare-earth-mining-concentrate` (researched) (seen above)
          - L4 Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic `rare-earth-extractants-acids` (researched; constrained: yes)
            - L5 Chlor-alkali products: hydrochloric acid and caustic soda `chlor-alkali-hcl-caustic` (not researched; terminal: Commodity chemical; constrained: no)
            - L5 Low-aromatic SX diluent (D80/Exxsol-type kerosene) `rare-earth-diluents-kerosene` (not researched; terminal: Commodity petroleum fraction; constrained: no)
            - L5 Mixer-settler banks and SX plant engineering `sx-mixer-settler-equipment` (researched; constrained: unknown)
            - L5 Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) `organophosphorus-extractant-precursors` (researched; constrained: unknown)
              - L6 2-Ethylhexanol (oxo alcohol) `two-ethylhexanol` (not researched; terminal: Commodity oxo chemical with broad supply; constrained: no)
              - L6 Phosphine and olefin-derived phosphinic/phosphonic intermediates `phosphine-alkylation-intermediates` (researched; constrained: unknown)
                - L7 Yellow (white) phosphorus feedstock `yellow-phosphorus-crude` (not researched; terminal: Elemental phosphorus from phosphate rock.; constrained: unknown)
              - L6 Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) `yellow-phosphorus-chlorides` (researched; constrained: unknown)
                - L7 Chlorine `chlorine-for-pcl3` (not researched; terminal: Commodity chemical; constrained: no)
                - L7 Phosphate rock, coke and silica for the phosphorus furnace `phosphate-rock-coke-silica-furnace-feed` (not researched; terminal: Mined raw material; constrained: unknown)
                - L7 Submerged-arc electric phosphorus furnaces and condensers `electric-phosphorus-furnaces` (not researched; constrained: unknown)
            - L5 Oxalic acid (oxide-precursor precipitation) `oxalic-acid-precipitant` (not researched; terminal: Commodity chemical; constrained: unknown)
          - L4 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) `heavy-ree-feedstock-ionic-clay-monazite` (researched; constrained: yes)
            - L5 Leach, thickener, filter and mixer-settler equipment for clay and monazite plants `heavy-rare-earth-processing-equipment` (not researched; constrained: unknown)
            - L5 Myanmar Kachin and southern China ionic clay concentrate (incumbent feed) `myanmar-chinese-clay-feed-supply` (not researched; terminal: Mined raw material controlled by China; constrained: yes) (seen above)
          - L4 Hydrochloric acid, oxalic acid, sodium hydroxide, soda ash, ammonia `commodity-process-chemicals-hcl-oxalic-caustic` (not researched; terminal: Commodity chemicals; constrained: no)
          - L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) `magnet-recycling-alternatives` (researched; constrained: unknown)
            - L5 High-purity iron powder and ammonia for iron nitride; iron oxide and strontium carbonate for ferrite `iron-nitride-feedstock-iron-powder-ammonia` (not researched; terminal: Commodity raw materials.; constrained: no)
            - L5 Hydrogen processing (HPMS) furnaces and drive disassembly machines `hydrogen-processing-furnaces-hpms` (researched; constrained: unknown)
              - L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment `hydrogen-processing-hpms-equipment` (researched; constrained: unknown)
                - L7 High-purity hydrogen and argon/nitrogen gas `high-purity-hydrogen-inert-gas` (not researched; terminal: Commodity gas; constrained: no)
                - L7 Vacuum, hydrogen and electron-beam furnaces `vacuum-hydrogen-furnaces` (not researched; constrained: unknown)
              - L6 Hydrogen, argon and nitrogen process gases `ndfeb-process-gases` (not researched; terminal: Commodity gas; constrained: no)
              - L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills `vacuum-pumps-magnet-furnaces` (researched; constrained: unknown)
                - L8 Precision cast pump housings and rotors `pump-rotor-housing-castings` (not researched; constrained: no)
                - L8 Vacuum pump oils and diffusion pump fluids `vacuum-pump-fluids` (not researched; terminal: Commodity lubricants.; constrained: no)
            - L5 Magnet swarf and end-of-life magnet scrap (feed) `magnet-swarf-recycling-feed` (researched; constrained: unknown)
              - L6 Acid leaching, solvent-extraction circuits and reagents for long-loop recycling `recycling-hydromet-reagents-equipment` (researched; constrained: unknown)
                - L7 Ion-exchange and chromatography resins for rare earth separation `ion-exchange-resins` (not researched; constrained: unknown)
                - L7 Mineral acids (hydrochloric, sulfuric, nitric) for magnet leaching `mineral-acids-leach` (not researched; terminal: Commodity chemical; constrained: no)
              - L6 Collection, dismantling and sorting of end-of-life motors and drives `end-of-life-magnet-collection-dismantling` (researched; constrained: yes)
                - L7 E-scrap and hard-drive shredding and pre-sorting networks `ewaste-hdd-shredding-presorting` (researched; constrained: yes)
                  - L8 Certified data destruction and secure take-back logistics `certified-data-destruction-logistics` (not researched; terminal: Compliance service, not decomposable.; constrained: unknown)
                  - L8 Industrial shredders, drive crushers and corner-cut machines `hdd-shredders-corner-cutters` (not researched; constrained: no)
                  - L8 Magnetic and eddy-current separators for magnet-fraction recovery `magnetic-separation-equipment-escrap` (not researched; constrained: no)
                  - L8 Retired hard drives and data-centre decommissioning volumes (feed) `retired-hdd-feed-datacenter-decommissioning` (not researched; terminal: Raw feed generated by customers.; constrained: unknown)
                - L7 EV motor and wind-generator decommissioning and take-back logistics `eol-motor-wind-ev-takeback` (researched; constrained: yes)
                  - L8 Dismantling and de-manufacturing of EV traction motors and wind generators `ev-motor-dismantling` (not researched; constrained: unknown)
                  - L8 Hydrogen decrepitation and magnet scrap processing equipment `magnet-recycling-hydrogen-processing` (not researched; constrained: unknown)
                - L7 Hydrogen decrepitation and demagnetising furnaces for scrap `demagnetisation-hydrogen-processing-furnaces` (researched; constrained: unknown)
                  - L8 High-purity hydrogen gas supply and safety systems `hydrogen-gas-supply-safety` (not researched; terminal: Commodity industrial gas; constrained: no)
                - L7 Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) `magnet-identification-sorting-tech` (researched; constrained: unknown)
                  - L8 High-field NdFeB magnets for separator elements `rare-earth-drum-magnets-for-separators` (not researched; constrained: unknown)
                  - L8 X-ray tubes and silicon drift detectors `x-ray-tubes-detectors-for-xrf` (not researched; constrained: unknown)
                - L7 Manual dismantling labour `eol-scrap-labour-manual-dismantling` (not researched; terminal: Generic labour and machining that cannot be decomposed further; constrained: unknown)
              - L6 Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment `hydrogen-processing-hpms-equipment` (researched; constrained: unknown) (seen above)
              - L6 Production swarf from magnet plants (mostly Chinese) `chinese-magnet-plant-swarf` (not researched; terminal: A by-product of machining, not decomposable; constrained: yes)
          - L4 Policy layer: China export controls, US offtakes and price floors, allied funding `rare-earth-policy-controls` (researched; constrained: yes)
            - L5 Benchmark NdPr and Dy/Tb price assessments (Fastmarkets, Benchmark, SMM) that floors settle against `ndpr-price-benchmarks` (not researched; terminal: Index publishers, not a manufactured part; constrained: unknown)
          - L4 Solvent extraction equipment, extractants and acids for rare earth separation `rare-earth-solvent-extraction-reagents` (researched; constrained: unknown) (seen above)
          - L4 Thorium and uranium residue handling and radioactive waste permits for monazite processing `rare-earth-radioactive-residue-management` (researched; constrained: yes)
            - L5 Licensed tailings or residue storage cells and uranium recovery circuits `licensed-residue-storage-cells` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
            - L5 Monazite concentrate (thorium and uranium bearing rare-earth feed) `monazite-concentrate-feedstock` (not researched; terminal: Raw mined material; constrained: unknown)
            - L5 Radiation monitoring and containment engineering for processing plants `radiological-monitoring-equipment` (not researched; terminal: Generic engineering service, not researched; constrained: unknown)
          - L5 Magnet swarf and end-of-life magnet scrap (feed) `magnet-swarf-recycling-feed` (researched; constrained: unknown) (seen above)
        - L4 Ammonium sulfate / magnesium sulfate leach, oxalic acid and precipitants for clay and xenotime processing `ionic-clay-leaching-reagents` (not researched; terminal: no reason given; constrained: no)
        - L4 Molten-salt electrolysis cells and metal-reduction furnaces `rare-earth-metal-electrolysis-furnaces` (researched; constrained: yes)
          - L5 High-current DC rectifiers and induction power supplies `dc-rectifiers-furnace-power` (researched; constrained: no)
            - L6 High-current IGBT and SiC power modules `sic-igbt-power-modules` (not researched; constrained: unknown)
            - L6 High-power load test benches and cooling-water skids `power-supply-test-equipment` (not researched; constrained: no)
            - L6 Rectifier transformers and thyristor/diode stacks `rectifier-transformers-thyristors` (not researched; constrained: unknown)
            - L6 Water-cooled medium-frequency resonant capacitors `resonant-capacitors-water-cooled` (not researched; constrained: unknown)
          - L5 Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte `fluoride-salts-ndf3-lif` (researched; constrained: unknown)
            - L6 Fluorspar and anhydrous hydrofluoric acid `fluorspar-hydrofluoric-acid` (not researched; constrained: unknown)
            - L6 Lithium carbonate / hydroxide (LiF feedstock) `lithium-carbonate-hydroxide-for-lif` (not researched; terminal: A commodity raw material with its own market, not worth decomposing for this chain.; constrained: unknown)
            - L6 Neodymium and praseodymium oxide (NdPr oxide) `neodymium-praseodymium-oxide` (not researched; constrained: unknown)
          - L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes `refractory-metal-crucibles-cathodes` (researched; constrained: unknown)
            - L6 Fine-grain and extruded graphite blocks for anodes and cell linings `isostatic-graphite-anodes-cell-lining` (researched; constrained: unknown)
              - L7 Premium coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (not researched; terminal: Raw material; constrained: unknown)
              - L8 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown)
            - L6 Hydrogen sintering furnaces, swaging and rolling lines for W and Mo `hydrogen-sintering-swaging-rolling-wm` (researched; constrained: unknown)
              - L7 Dry hydrogen gas supply and safety systems `industrial-hydrogen-gas` (not researched; terminal: Commodity gas; constrained: no)
              - L7 Rotary swaging machines and hot rolling mills for W/Mo `rotary-swaging-machines` (not researched; constrained: unknown)
            - L6 Molybdenum oxide and hydrogen-reduced Mo powder `molybdenum-oxide-powder-rare-earth` (researched; constrained: unknown)
              - L7 Hydrogen reduction furnaces (pusher, rotary tube) for Mo oxide to Mo powder `mo-powder-hydrogen-reduction-furnaces` (not researched; constrained: unknown)
              - L7 Molybdenite concentrate from copper-moly mines `molybdenite-concentrate` (not researched; terminal: Mined raw material; constrained: no)
            - L6 Tungsten APT and high-purity tungsten powder `tungsten-apt-powder-rare-earth` (researched; constrained: yes)
              - L7 APT refinery equipment (autoclaves, ion exchange, crystallizers) `apt-refinery-equipment` (not researched; constrained: unknown)
              - L7 Hydrogen reduction furnaces for APT to W powder `apt-hydrogen-reduction-furnaces` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
              - L7 Tungsten ore concentrate (scheelite, wolframite) `tungsten-concentrate-scheelite-wolframite` (not researched; terminal: Mined raw material; constrained: yes)
          - L5 VIM crucible and refractory liners `vim-crucibles-refractories-input` (researched; constrained: unknown)
            - L6 High-purity alumina, magnesia and spinel grains `high-purity-alumina-magnesia-powders` (not researched; terminal: Commodity-grade mineral powders; constrained: unknown)
            - L6 Isostatic presses and high-temperature kilns for oxide ceramics `isostatic-presses-kilns-ceramics` (not researched; constrained: unknown)
          - L5 Vacuum furnace and strip caster builders `magnet-furnace-makers-strip-caster` (researched; constrained: yes)
            - L6 Chinese strip caster and vacuum sintering furnace builders `chinese-vim-sc-builders` (researched; constrained: unknown)
              - L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces `high-purity-graphite-moly-hot-zones-magnet-furnaces` (researched; constrained: unknown)
                - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (not researched; constrained: unknown)
                - L8 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown) (seen above)
                - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
                - L8 TZM and molybdenum plate and billet `tzm-plate-billet` (not researched; constrained: unknown)
            - L6 Graphite hot zones and refractory crucibles for vacuum melting `high-purity-graphite-furnace-hot-zones-magnet` (researched; constrained: unknown)
              - L7 Premium coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (not researched; terminal: Raw material; constrained: unknown) (seen above)
              - L8 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown) (seen above)
              - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass) (seen above)
            - L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters `vacuum-pumping-chambers-strip-caster` (researched; constrained: unknown)
              - L7 Dry, oil-sealed and Roots vacuum pump trains `dry-roots-vacuum-pump-trains` (researched; constrained: no)
                - L8 Electric motors and drives for dry pumps `pump-motors-and-drives` (not researched; constrained: no)
                - L8 Precision cast pump housings and rotors `pump-rotor-housing-castings` (not researched; constrained: no) (seen above)
                - L8 Pump assembly and helium-leak test equipment `pump-and-abatement-assembly-test-equipment` (not researched; constrained: unknown)
                - L8 Vacuum pump oils and diffusion pump fluids `vacuum-pump-fluids` (not researched; terminal: Commodity lubricants.; constrained: no) (seen above)
              - L7 Fabricated stainless/carbon steel vacuum vessels, seals and valves `vacuum-vessel-fabrication-steel` (not researched; terminal: Generic welded steel fabrication; constrained: no)
              - L7 Medium-frequency induction power supplies and crucibles for rare-earth melting `induction-power-supplies-melt` (researched; constrained: unknown)
                - L8 Complete vacuum induction melting furnaces for magnet alloy `vacuum-induction-melting-furnace` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
                - L8 IGBT and SiC power semiconductor modules `igbt-power-semiconductors` (not researched; terminal: Generic power electronics, not specific to this part.; constrained: unknown)
                - L8 Refractory crucible linings (alumina, magnesia, zirconia) `refractory-crucible-linings` (not researched; terminal: Commodity ceramic consumable; makers not identified.; constrained: unknown)
              - L7 Qualified rare-earth strip-casting furnace builders (delivery slots) `strip-caster-furnace-builders-capacity` (researched; constrained: yes)
                - L8 Precision water-cooled copper chill wheels `copper-chill-wheels` (not researched; constrained: unknown)
              - L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) `water-cooled-copper-chill-wheels` (researched; constrained: unknown)
                - L8 Oxygen-free copper and CuCrZr alloy plate, forgings and tube `ofhc-copper-cucrzr` (not researched; constrained: unknown)
                - L8 Precision machining, deep-hole drilling and brazing or welding of water channels in copper `deep-hole-gun-drilling-copper-wheels` (not researched; terminal: A general machining process with no specific maker identified.; constrained: unknown)
        - L4 Policy layer: China export controls, US offtakes and price floors, allied funding `rare-earth-policy-controls` (researched; constrained: yes) (seen above)
        - L4 Solvent extraction equipment, extractants and acids for rare earth separation `rare-earth-solvent-extraction-reagents` (researched; constrained: unknown) (seen above)
      - L3 Nickel, copper plating chemistry and epoxy coating `plating-chemicals-nickel-copper` (not researched; terminal: Commodity chemicals.; constrained: no)
      - L3 Sintered NdFeB blanks (the unfinished block) `ndfeb-magnet-blanks` (not researched; constrained: yes)
      - L3 Wire saws, diamond grinding, plating lines, diffusion furnaces and magnetisers `magnet-finishing-equipment` (not researched; constrained: unknown)
    - L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources `heavy-rare-earths-dy-tb` (researched; constrained: yes) (seen above)
    - L3 Ferro-boron and magnet-grade iron `ferroboron-iron-boron` (not researched; terminal: no reason given; constrained: no)
    - L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) `ndpr-metal-alloy` (researched; constrained: yes)
      - L3 Ferro-boron and magnet-grade iron `ferroboron-iron-boron` (not researched; terminal: no reason given; constrained: no) (seen above)
      - L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) `rare-earth-separation` (researched) (seen above)
      - L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) `magnet-manufacturing-equipment` (researched; constrained: unknown)
        - L5 Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) `custom-furnace-builders` (researched; constrained: unknown)
          - L6 Graphite and molybdenum hot zones, insulation and heating elements `furnace-hot-zones-graphite-moly` (researched; constrained: unknown)
            - L7 Molybdenum and tungsten sheet, rod and heating elements `molybdenum-tungsten-heating-elements` (not researched; constrained: unknown)
            - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (not researched; constrained: unknown) (seen above)
            - L8 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown) (seen above)
            - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass) (seen above)
          - L6 High-vacuum pumps and hydrogen-safe systems `vacuum-pumping-systems-melt` (researched; constrained: unknown)
            - L7 Precision rotors and bearings for turbomolecular pumps `turbomolecular-pump-rotors` (not researched; constrained: unknown)
          - L6 Induction power supplies and furnace controls `induction-power-supplies` (researched; constrained: unknown)
            - L7 IGBT/SiC power modules, resonant capacitors and rectifiers `igbt-power-modules-inverters` (not researched; constrained: unknown)
          - L6 Large vacuum vessel fabrication `large-gas-tight-vacuum-vessels` (not researched; terminal: Generic heavy fabrication; constrained: unknown)
        - L5 Oxygen-free jet mills and classifiers `jet-mill-classifier-systems` (researched; constrained: unknown)
          - L6 High-purity nitrogen or argon gas supply for milling `nitrogen-argon-inert-gas` (not researched; terminal: Commodity industrial gas.; constrained: no)
          - L6 Wear-resistant ceramic or carbide classifier wheels and liners `wear-resistant-classifier-wheels` (not researched; constrained: unknown)
        - L5 Strip casters, hydrogen decrepitation and field presses `magnet-field-presses-strip-casters` (researched; constrained: yes)
          - L6 Chinese strip caster, HD furnace and field press builders (unnamed) `ndfeb-equipment-chinese-builders` (researched; constrained: yes)
            - L7 Medium-frequency induction power supplies `mf-induction-power-supplies` (researched; constrained: unknown)
              - L8 Water-cooled copper tube and coil fabrication `copper-tube-coils` (not researched; terminal: Copper tube winding is not a meaningful bottleneck.; constrained: no)
            - L7 Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) `ndfeb-equipment-non-chinese-vendors` (researched; constrained: unknown)
              - L8 Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr) `custom-high-temp-vacuum-furnace-builders` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
              - L8 High-purity graphite furnace hot zones and heating elements `high-purity-graphite-furnace-hot-zones` (not researched; constrained: unknown)
              - L8 Vacuum pumps and exhaust scrubbers `vacuum-pumps-and-exhaust-scrubbers` (not researched; constrained: unknown)
          - L6 High-field electromagnets and power supplies for field presses `ndfeb-aligning-field-magnets` (researched; constrained: unknown)
            - L7 Copper or aluminium coil conductor and soft-iron yoke `magnet-coil-winding-copper-iron-yoke` (not researched; terminal: Commodity materials; constrained: no)
          - L6 Hydrogen, argon and nitrogen process gases `ndfeb-process-gases` (not researched; terminal: Commodity gas; constrained: no) (seen above)
          - L6 Japanese and European vacuum furnace and jet mill builders `ndfeb-ex-china-equipment-builders` (researched; constrained: unknown)
            - L7 Custom vacuum chamber fabrication and engineering capacity `magnet-line-fabrication-capacity` (researched; constrained: unknown)
              - L8 Helium leak detectors and precision welding systems `helium-leak-testing-and-welding-equipment` (not researched; terminal: General industrial equipment.; constrained: unknown)
              - L8 Vacuum pumps, graphite or molybdenum heating elements, and chamber steel plate `vacuum-furnace-pumps-and-heaters` (not researched; constrained: unknown)
            - L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills `vacuum-pumps-magnet-furnaces` (researched; constrained: unknown) (seen above)
            - L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces `high-purity-graphite-moly-hot-zones-magnet-furnaces` (researched; constrained: unknown) (seen above)
            - L7 Induction power supplies, PLC controls and oxygen/dew-point sensors `furnace-controls-power-supplies` (researched; constrained: unknown)
              - L8 IGBT and SiC power semiconductor modules `igbt-power-semiconductors` (not researched; terminal: Generic power electronics, not specific to this part.; constrained: unknown) (seen above)
              - L8 Zirconia oxygen sensor cells and chilled-mirror/capacitive dew-point elements `zirconia-oxygen-sensor-cells` (not researched; terminal: A small commodity sensing element, not worth decomposing further.; constrained: unknown)
          - L6 Vacuum pumps, copper casting wheels, crucibles and induction power supplies `ndfeb-furnace-vacuum-pumps-copper-wheels` (researched; constrained: no)
            - L7 Dry, oil-sealed and Roots vacuum pump trains `dry-roots-vacuum-pump-trains` (researched; constrained: no) (seen above)
            - L7 Medium-frequency induction power supplies and crucibles for rare-earth melting `induction-power-supplies-melt` (researched; constrained: unknown) (seen above)
            - L7 Vacuum induction melting and sintering furnaces (ULVAC, Consarc, ALD) `ndfeb-vim-sintering-furnaces` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
            - L7 Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) `water-cooled-copper-chill-wheels` (researched; constrained: unknown) (seen above)
        - L5 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements `vacuum-furnace-hot-zones` (researched; constrained: unknown)
          - L7 Dry, oil-sealed and Roots vacuum pump trains `dry-roots-vacuum-pump-trains` (researched; constrained: no) (seen above)
          - L8 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (not researched; constrained: unknown) (seen above)
          - L8 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown) (seen above)
          - L8 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass) (seen above)
          - L8 TZM and molybdenum plate and billet `tzm-plate-billet` (not researched; constrained: unknown) (seen above)
      - L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) `magnet-recycling-alternatives` (researched; constrained: unknown) (seen above)
      - L4 Molten-salt electrolysis cells and metal-reduction furnaces `rare-earth-metal-electrolysis-furnaces` (researched; constrained: yes) (seen above)
      - L4 Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes `fluoride-salts-neodymium-fluoride` (researched; constrained: unknown)
        - L5 Anhydrous hydrofluoric acid and fluorinating agents `hydrofluoric-acid-calcium-reductant` (not researched; constrained: unknown)
        - L5 Lithium fluoride (high purity) `lithium-fluoride` (not researched; terminal: Commodity salt; constrained: unknown)
        - L5 Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes `refractory-metal-crucibles-cathodes` (researched; constrained: unknown) (seen above)
        - L6 Fine-grain and extruded graphite blocks for anodes and cell linings `isostatic-graphite-anodes-cell-lining` (researched; constrained: unknown) (seen above)
      - L5 Magnet swarf and end-of-life magnet scrap (feed) `magnet-swarf-recycling-feed` (researched; constrained: unknown) (seen above)
    - L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) `magnet-manufacturing-equipment` (researched; constrained: unknown) (seen above)
    - L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) `magnet-recycling-alternatives` (researched; constrained: unknown) (seen above)
    - L4 Policy layer: China export controls, US offtakes and price floors, allied funding `rare-earth-policy-controls` (researched; constrained: yes) (seen above)
- L1 Defense and aerospace motors, actuators and guidance systems `defense-aerospace-actuators` (researched)
  - L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) `smco-magnets` (researched; constrained: yes)
    - L2 Magnet machining, coating, grain-boundary diffusion and magnetising `magnet-finishing-coating-machining` (researched) (seen above)
    - L3 Cobalt metal and samarium-cobalt alloy feed `cobalt-for-smco` (researched; constrained: yes)
      - L4 Alloy-grade cobalt refining outside China `alloy-grade-cobalt-refining` (researched; constrained: yes)
        - L5 Cobalt hydroxide, mixed sulfide and matte intermediates (DRC, Indonesia, Cuba, Finland) `cobalt-hydroxide-intermediates` (not researched; terminal: Mined by-product intermediate; further decomposition is mining.; constrained: yes)
        - L5 SmCo vacuum induction melting and alloy making `samarium-cobalt-alloy-melting` (researched; constrained: unknown)
          - L6 Samarium metal and samarium oxide `samarium-metal` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L5 Solvent extraction, electrowinning and hydrogen reduction plant equipment `cobalt-solvent-extraction-electrowinning-equipment` (researched; constrained: unknown)
          - L6 Cobalt hydroxide / mixed hydroxide precipitate feed `cobalt-hydroxide-intermediate` (not researched; terminal: Mine intermediate, handled in the parent cobalt node; constrained: unknown)
          - L6 SX extractants (e.g. phosphinic acids), kerosene diluent, sulphuric acid `sx-extractants-reagents` (not researched; terminal: Consumable chemicals; constrained: unknown)
      - L4 Cobalt hydroxide and intermediates (DRC copper-cobalt mines) `drc-cobalt-hydroxide-intermediates` (not researched; terminal: Mined by-product; constrained: yes)
      - L4 Vacuum induction melting and strip-casting furnaces for SmCo alloy `vacuum-induction-melting-furnaces` (researched; constrained: unknown)
        - L6 Large vacuum pumps, vessels and chill-wheel assemblies for strip casters `vacuum-pumping-chambers-strip-caster` (researched; constrained: unknown) (seen above)
        - L7 Medium-frequency induction power supplies and crucibles for rare-earth melting `induction-power-supplies-melt` (researched; constrained: unknown) (seen above)
    - L3 Samarium oxide and samarium metal `samarium-oxide-metal` (researched; constrained: yes)
      - L3 Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) `rare-earth-separation` (researched) (seen above)
      - L4 Metallothermic reduction and vacuum distillation of Sm metal (lanthanum or calcium reductant, tantalum crucibles) `samarium-reduction-distillation` (researched; constrained: yes)
        - L5 Lanthanum or cerium misch metal chips and distilled calcium `lanthanum-calcium-reductant` (not researched; terminal: Commodity metals.; constrained: no)
        - L5 Tantalum (crucibles, sheet) `tantalum` (researched; constrained: yes)
          - L6 Electron-beam and vacuum melting furnaces for refractory metals `electron-beam-melting-furnaces` (not researched; constrained: unknown)
          - L6 Hydrofluoric-acid solvent-extraction and reduction plants (K2TaF7, sodium reduction) `tantalum-chemical-separation` (not researched; constrained: unknown)
          - L6 Tantalum ore concentrate (tantalite, Ta2O5 basis) `tantalum-concentrate` (not researched; terminal: Mined raw material; constrained: unknown)
        - L5 Vacuum distillation and reduction furnaces with tantalum crucibles `rare-earth-metal-vacuum-reduction-furnaces` (researched; constrained: yes)
          - L7 Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills `vacuum-pumps-magnet-furnaces` (researched; constrained: unknown) (seen above)
          - L7 Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces `high-purity-graphite-moly-hot-zones-magnet-furnaces` (researched; constrained: unknown) (seen above)
          - L7 Medium-frequency induction power supplies and crucibles for rare-earth melting `induction-power-supplies-melt` (researched; constrained: unknown) (seen above)
      - L4 Solvent extraction equipment, extractants and acids for rare earth separation `rare-earth-solvent-extraction-reagents` (researched; constrained: unknown) (seen above)
      - L4 Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal `vacuum-distillation-furnaces` (researched; constrained: unknown)
        - L5 High-vacuum pumps (diffusion, turbo, Roots) `high-vacuum-pump-trains` (not researched; constrained: unknown)
        - L5 Tantalum sheet, tube and fabricated crucibles `tantalum-metal-sheet-crucibles` (not researched; constrained: unknown)
        - L7 Medium-frequency induction power supplies and crucibles for rare-earth melting `induction-power-supplies-melt` (researched; constrained: unknown) (seen above)
    - L4 Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) `magnet-manufacturing-equipment` (researched; constrained: unknown) (seen above)
    - L4 Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) `magnet-recycling-alternatives` (researched; constrained: unknown) (seen above)
    - L4 Molten-salt electrolysis cells and metal-reduction furnaces `rare-earth-metal-electrolysis-furnaces` (researched; constrained: yes) (seen above)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes) (seen above)
  - L2 Stator hairpin winding and magnet-insertion assembly machinery `motor-winding-machines` (not researched; constrained: unknown)
  - L3 Samarium oxide and samarium metal `samarium-oxide-metal` (researched; constrained: yes) (seen above)
- L1 Direct-drive and medium-speed wind turbine generators `wind-turbine-generators` (researched)
  - L2 Copper winding wire/bar `copper-bar` (not researched; terminal: Commodity; constrained: unknown)
  - L2 Electrical steel laminations for stator `generator-core-electrical-steel` (not researched; constrained: unknown)
  - L2 Large main bearings for direct-drive generators `large-generator-bearings` (not researched; constrained: unknown)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes) (seen above)
  - L2 Winding and vacuum pressure impregnation equipment `coil-winding-vpd` (not researched; constrained: unknown)
- L1 EV and hybrid traction motors (permanent-magnet synchronous) `ev-traction-motors` (researched)
  - L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets `bonded-hot-deformed-ndfeb` (researched)
    - L3 Hot-press and die-upset equipment `hot-press-die-upset-equipment` (not researched; constrained: unknown)
    - L3 Melt-spinning (rapid solidification) equipment `melt-spinning-furnaces` (not researched; constrained: unknown)
    - L3 Melt-spun NdFeB ribbon (rapidly quenched powder) `melt-spun-ndfeb-ribbon-powder` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L3 NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) `ndpr-metal-alloy` (researched; constrained: yes) (seen above)
  - L2 Copper magnet wire and hairpin conductors for stators `magnet-wire-hairpin-copper` (not researched; terminal: Commodity; constrained: no)
  - L2 Non-oriented thin-gauge electrical steel for stator and rotor cores `electrical-steel-laminations` (not researched; constrained: unknown)
  - L2 SiC and IGBT traction inverter power modules `igbt-sic-power-modules-inverters` (not researched; constrained: unknown)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes) (seen above)
  - L2 Stator hairpin winding and magnet-insertion assembly machinery `motor-winding-machines` (not researched; constrained: unknown) (seen above)
  - L3 Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources `heavy-rare-earths-dy-tb` (researched; constrained: yes) (seen above)
- L1 Hard-disk drive voice-coil and spindle motors `hdd-motors` (researched)
  - L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets `bonded-hot-deformed-ndfeb` (researched) (seen above)
  - L2 Nickel/epoxy coating of thin magnet plates `hdd-magnet-coating` (not researched; constrained: unknown)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes) (seen above)
- L1 Industrial servo, robot and humanoid actuator motors `industrial-servo-robot-motors` (researched)
  - L2 Bonded NdFeB (rapidly quenched powder) and hot-deformed NdFeB magnets `bonded-hot-deformed-ndfeb` (researched) (seen above)
  - L2 Electrical steel laminations for stators `thin-gauge-electrical-steel` (not researched; constrained: unknown) (seen above)
  - L2 High-resolution optical/magnetic encoders and resolvers `precision-encoders` (not researched; constrained: unknown)
  - L2 IGBT/SiC power modules and microcontrollers for servo drives `power-semiconductors-drives` (not researched; constrained: unknown)
  - L2 Precision reducers (strain-wave and cycloidal gears) `strain-wave-cycloidal-reducers` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) `smco-magnets` (researched; constrained: yes) (seen above)
  - L2 Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors `sintered-ndfeb-magnets` (researched; constrained: yes) (seen above)
  - L2 Stator hairpin winding and magnet-insertion assembly machinery `motor-winding-machines` (not researched; constrained: unknown) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Energy Fuels Inc. (dropped by a verifier) | NYSE American / TSX:UUUU | unknown (-) | strong | ndpr-metal-alloy, rare-earth-separation, heavy-rare-earths-dy-tb, smco-magnets | Energy Fuels is the broadest non-China rare-earth chain on a small base. At White Mesa (Utah) it separates NdPr oxide at commercial scale and makes Dy and Tb oxide only at pilot scale. It bought the Korean Metals Plant (via Australian Strategic Materials, closed 28 Aug 2026), which turns oxide into  | Market cap not found. [withheld] shares outstanding at [withheld] Oct 2026 per the 10-Q cover, but no price or stated market cap was read.; How is the VAC acquisition financed, and what are the closin |
| Compass Diversified Holdings (Arnold Magnetic Technologies) | NYSE:CODI | unknown (-) | moderate | smco-magnets, bonded-hot-deformed-ndfeb, sintered-ndfeb-magnets | Arnold (RECOMA SmCo) is one of the few Western SmCo makers qualified for defense and aerospace work. It makes SmCo in Switzerland and Thailand and says it has secured non-Chinese samarium and cobalt. The listed parent is a diversified holding company, so Arnold is only one subsidiary and does not by | Arnold revenue and operating profit share inside CODI, and any magnet price increases or backlog.; Capacity at the Swiss and Thai SmCo plants.; Parent leverage and governance issues that may swamp the |
| Elmet Group Co. | US listing (venue not confirmed in the filing text):ELMT | unknown (-) | moderate | tungsten-apt-powder-rare-earth, molybdenum-oxide-powder-rare-earth, vacuum-furnace-hot-zones | Elmet makes tungsten and molybdenum powder and machined parts. In rare-earth magnet plants these metals are used for the electrolysis cathodes and the heating parts of vacuum furnaces. Outside China the supply chain for tungsten powder is thin, because China is about 80% of tungsten supply and licen | Market cap not found. A stated market capitalisation and the exchange are needed.; What share of the backlog is rare-earth or magnet related? Probably very little; defence dominates.; Absolute backlog |
| Evolution Metals & Technologies Corp. (dropped by a verifier) | Nasdaq:EMAT | unknown (-) | moderate | sintered-ndfeb-magnets, ndpr-metal-alloy, magnet-manufacturing-equipment | EMAT owns a Korean sintered NdFeB maker (KMMI) and a bonded magnet maker (NS World). It signed binding supply contracts with ULVAC Korea for vacuum induction melting and sintering furnaces (8 contracts dated 13 May 2026; the release says 13 machines, delivery targeted Nov 2026; USD 3.8m commitment o | Revenue by magnet line and capacity at KMMI.; Whether the furnaces were delivered and commissioned, and the total contract value.; Financing terms and dilution (Yorkville debenture).; Origin of SRE Vi |
| ULVAC, Inc. | TSE:6728 | unknown (-) | moderate | magnet-manufacturing-equipment, rare-earth-metal-electrolysis-furnaces | ULVAC is the best-evidenced non-Chinese supplier of complete rare-earth magnet lines (vacuum induction melting and strip casting, hydrogen, sintering and diffusion furnaces). Binding contracts with Evolution Metals via ULVAC Korea are confirmed. The company says orders of its continuous vacuum melti | Magnet furnaces as share of ULVAC revenue and order backlog.; Whether ULVAC itself confirms the 3x order figure (ULVAC release not opened).; Market cap not found. |
| Hosokawa Micron Corp (Hosokawa Alpine jet mills) | TSE:6277 | unknown (-) | weak | magnet-manufacturing-equipment | The jet mill that grinds NdFeB flakes to a few microns is a distinct step. Search results show a Hosokawa Alpine rare-earths page and an AFG-R mill for NdFeB, and an IDTechEx line that Alpine supplies most of the world's NdFeB jet mills (analyst claim, not opened). Small-cap exposure to a niche step | Share of revenue from magnet powder mills, order trends, and whether it supplies new Western plants (USAR Stillwater, MP, Neo).; Market cap not found. |
| Mkango Resources Ltd (HyProMag) (new to the engine) | AIM / TSXV (hypothesis, not verified):MKA | unknown (-) | weak | eol-motor-wind-ev-takeback, magnet-swarf-and-end-of-life-recycled-feed | Mkango holds a stake in HyProMag, which recycles end-of-life and scrap magnets with hydrogen (a process that crumbles sintered magnets back to powder so they can be re-made). Listed pure plays on non-Chinese magnet recycling are few, and recycled feed is the source EM&T and USA Rare Earth both say i | Is the Tyseley or Pforzheim plant producing recycled magnet alloy today, and at what tonnage?; Mkango's actual ownership share of HyProMag and where the shares trade.; Any binding customer offtake or  |
| Neo Performance Materials Inc. | TSX:NEO | unknown (-) | weak | bonded-hot-deformed-ndfeb, pilot-demo-plants-sx | Neo owns Magnequench, the main source of the rapidly-quenched NdFeB powder used in bonded magnets, and it runs the Silmet separation plant in Estonia that makes Tb and Dy oxides. Few makers exist outside China for either step, and the task's pass says powder supply is concentrated in Neo (Magnequenc | Read Neo's Q3 2026 release or filings for the guidance, segment revenue and any order book or offtake.; Market share of Magnequench powder globally and who else makes it (Daido, Chinese makers).; Owne |
| REalloys Inc. (dropped by a verifier) | Nasdaq:ALOY | unknown (-) | weak | ndpr-metal-alloy, heavy-rare-earths-dy-tb, rare-earth-separation | REalloys aims to be a US metal and alloy maker (Euclid, Ohio) tied to rare-earth processing at the Saskatchewan Research Council (SRC). The 10-Q says it holds rights to about 80% of the SRC rare-earth processing facility output on a cost-plus basis (the verifier could not re-read the 80% figure). It | Euclid actual output, product mix (NdPr metal vs other alloys) and customers.; Market cap and dilution: it moved from Blackboxstocks to Nasdaq in Feb 2026.; Will the SRC supply arrangement actually de |
| SECO/WARWICK S.A. | Warsaw Stock Exchange:SWG | unknown (-) | weak | strip-caster-furnace-builders-capacity, ndfeb-equipment-non-chinese-vendors, rare-earth-metal-vacuum-reduction-furnaces, vacuum-induction-melting-furnaces | SECO/WARWICK builds vacuum furnaces and, through Retech, melting and casting systems. The task reports a group order book of about PLN 713.8M at end of Q1 2026 with new orders up 56% year on year to PLN 206M, vacuum segment sales up 52%, and a US rare-earth strip-casting system named as a major cont | Open the Q1-Q3 2026 results and confirm the backlog date, total and the rare-earth contract value and customer.; Is the US rare-earth strip caster delivered, producing, or only ordered?; Share of the  |

### Private makers to watch

- Vacuumschmelze (VAC) incl. eVAC Sumter SC (Ara Partners (being acquired by Energy Fuels, closing pending)): Main Western NdFeB and SmCo maker; the Energy Fuels deal makes it a listed exposure on closing.
- Proterial (ex-Hitachi Metals) (Bain Capital-led owners): One of the three large Japanese NdFeB makers with diffusion know-how.
- Electron Energy Corporation (private (Landisville, Pennsylvania)): US defense-qualified SmCo maker.
- Vulcan Elements (private; ReElement partner): US magnet and alloy start-up; non-binding MOU with Energy Fuels (verified in 10-K); Consarc purchase order unverified.
- Noveon Magnetics (private): US sintered magnet and recycler.
- Carester SAS (Caremag, Lacq) (private; USA Rare Earth holds about 13.6% under a definitive agreement): French heavy-rare-earth separation and recycling plant (800 t NdPr, 500 t Dy, 100 t Tb oxide a year design), commissioning Q4 2026 (single press source).
- Cyclic Materials (private): Magnet recycler with an Arizona plant, an ERI feed deal and a VAC agreement (unverified).
- Niron Magnetics (private): Leading iron-nitride rare-earth-free magnet; Sartell plant planned 2027 with a USD 150m loan (snippet).
- Saskatchewan Research Council (Province of Saskatchewan): Operates the rare-earth processing facility whose output REalloys has rights to; deposits of USD 13.3m paid (verified).
- ReElement Technologies (American Resources Corp (AREC), listed): Claims 99.9% Sm oxide and works with Vulcan; AREC evidence is over a year old and unconfirmed.
- Netzsch (jet mills) (family-owned): Alternative NdFeB jet mill maker.
- Consarc (Inductotherm Group): Vacuum melt and strip-caster builder; appears in several chains.
- Daihachi Chemical (PC88A) (private): Non-Chinese extractant maker.
- Myanmar Kachin clay miners (informal; Kachin Independence Army-controlled areas): Supply about 70% of China's heavy rare-earth feed (Ramaco report); conflict risk.
- HyProMag (UK/Germany/USA) (Mkango Resources, CoTec Holdings, Maginito): Hydrogen-based magnet recycling; partly held by listed Mkango, see candidate.
- Saskatchewan Research Council (SRC) (Government of Saskatchewan): Rare-earth processing and metal pilot; REalloys has paid it USD 13.3M advance payments, showing capacity being pre-purchased.
- Vulcan Elements / ReElement Technologies (Private (ReElement formerly under American Resources)): US-funded magnet and refining projects; funding but no stated price floor.
- Ara Partners / Vacuumschmelze (VAC) (Ara Partners (Energy Fuels has agreed to acquire it)): Western SmCo and NdFeB maker; closing pending, so exposure comes through Energy Fuels.
- Daido Electronics / Honda-linked hot-deformed magnet makers (Daido Steel): One of few sources of hot-deformed and bonded NdFeB powder besides Neo.
- Serra Verde (Brazil) (Subject to a pending merger with USA Rare Earth): Ionic-clay heavy rare-earth feed with a reported US-backed floor price.

### Rejected

- MP Materials (NYSE:MP): Well known, large cap, already mapped in other chains. Facts are strong (DoW price floor [withheld]/kg NdPr to 2035, Apple, GM, 10X plant) but it is no discovery. Dy/Tb separation is only a forecast for end 2026. Not selected as a new small-cap candidate.
- USA Rare Earth (Nasdaq:USAR): Already in engine and mid or large cap. It does not own separation capacity (10-Q: relies on third parties until about early 2028). Stillwater is just starting (600 t/y nameplate). Serra Verde is the real asset, but it is not a newly discovered idea here; flagged as a key name to check next.
- Lynas Rare Earths (ASX:LYC): Large cap and already known. Only commercial ex-China Dy/Tb source, but evidence here is trade press and its own ASX filings were not read. Meteoric takeover is a binding scheme not yet completed.
- Neo Performance Materials (TSX:NEO): Known to the engine. Ownership-change risk was not resolved, its filings are not on SEC, and Narva volume and the Schaeffler and Bosch deals are unverified press.
- Daido Steel: Verifier dropped it from the sintered node: it makes hot-deformed Dy-free magnets, a different grade.
- Iluka, Arafura, Aclara, Ucore, Mkango/Crown PropTech, NioCorp, Rare Element, Ramaco, IMC Rare Earths, Rare Earths Americas, IperionX, Idaho Strategic: Planned, exploration or demo scale. They produce no separated product or concentrate today. Verifier dropped or refuted them as makers.
- Critical Metals Corp (CRML): Tanbreez has no production before late 2028, so it is not a maker. Market cap was not stated.
- Elmet Group (ELMT): A real tungsten and molybdenum maker, but no source ties it to rare-earth electrolysis cells. Exchange and market cap are unconfirmed; it is a tungsten story, not a magnet one.
- ALD/AMG, SECO/WARWICK, PVA TePla, Centorr/AMETEK, Atlas Copco, Ebara, Chugai Ro: No primary evidence of a rare-earth order. SECO/WARWICK's Retech strip-casting for US magnet plants is trade press with no customer named, so it is the only one worth a later look. Pumps are not a bottleneck.
- Fluor, Tetra Tech, Metso, UBE, Perimeter Solutions, Almonty, Masan, Lifezone, Chilean Cobalt, Electra: Verifier refuted or dropped them: contractors, commodity chemicals, miners or developers, not makers of the node products. Perimeter's [withheld] figure was not a stated market cap.
- Chinese makers (China Northern Rare Earth, JL Mag, Ningbo Yunsheng, Zhong Ke San Huan, Shenghe, Xiamen Tungsten, China Rare Earth Resources, Galaxy, Zhenghai): They dominate the chain, but evidence is a knowledge-based hypothesis, SEC tools cannot reach their filings, and no primary source was read. JL Mag has the best support (dual SZSE and HKEX listing, trade-press capacity figures). Needs the cninfo and HKEX annual reports. Not for this pass.
- Shin-Etsu, TDK, Proterial: Large diversified or private. Magnets are not material to Shin-Etsu or TDK earnings, and the diffusion and SmCo claims are unverified.
- Cobalt refiners (Vale, Glencore, Umicore, Sumitomo Metal Mining, Sherritt, CMOC, Huayou): SmCo is a tiny share of cobalt demand, and it is a by-product so it cannot move their earnings. The constraint is DRC quotas, a different story.
- ULVAC, Inc. (TSE:6728): Already on the earlier shortlist for this chain. Magnet furnaces are also a small part of a semiconductor-equipment group.
- Evolution Metals & Technologies, REalloys, Compass Diversified (Arnold), Hosokawa Micron, Energy Fuels: All already on the earlier shortlist for this chain. Note: the Compass Diversified 10-Q of 4 Nov 2026 says Arnold's backlog continued to grow but export-control delays triggered an impairment test; no Arnold backlog figure is stated.
- Park-Ohio Holdings (Ajax Tocco), inTEST (Ambrell), Neturen, Electrotherm: Induction power supplies are a generic, fragmented market and no evidence they supply rare-earth melting. Park-Ohio's industrial equipment is about 22 percent of revenue and includes non-induction products. inTEST discloses a backlog but its induction products serve silicon-carbide and wafer uses.
- Technip Energies, Metso, FLSmidth, Andritz, Alfa Laval: Large caps in which solvent extraction, filtration or kilns are immaterial, and no rare-earth plant reference confirmed.
- Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden, Entegris, Fangda Carbon: Graphite suppliers: no magnet-furnace use confirmed and the task itself reports weak industrial graphite demand, the opposite of a constraint. Mostly large or diversified.
- Atlas Copco, Ingersoll Rand, Ebara, Shimadzu, Agilent: Vacuum pumps are broad, not scarce, and magnet use is a tiny share of group sales.
- Masan High-Tech Materials: The [withheld] value is my derived implication from Elmet's purchase price, not a stated market cap, so recorded as null. Tungsten concentrate and chemicals, not APT or powder for magnets, and Vietnamese listing.
- Chinese motor, wind and magnet makers (BYD, Inovance, Goldwind, Mingyang, JL Mag, Yunsheng, Zhong Ke San Huan, Galaxy, Zhenghai, Estun, Leadshine, etc.): Not checked with primary sources and no SEC-searchable evidence or backlog data in this pass; large and in several cases captive.
- Ucore Rare Metals (TSXV:UCU): Already in the engine for this chain but not producing: the commercial machine is a plan slipped to H1 2027. Evidence is a plan, so it fails the maker test for now.
- Rainbow Rare Earths (AIM:RBW): Pilot plant only, no production confirmed, and no backlog; only evidence is a search snippet.
- Servo and motor makers (Yaskawa, Fanuc, Nidec, Regal Rexnord, Moog, Woodward, Curtiss-Wright, TransDigm, Eaton, Parker) and EV motor makers (BorgWarner, Magna, Aisin, Denso, Valeo, Hyundai Mobis): Buyers of magnets, not makers of the constrained part; large caps where the part is immaterial.
- Allient Inc. (ALNT): Makes permanent-magnet motors but is a magnet buyer; traction or servo share not confirmed and no backlog figure was read.
- Sims, Iron Mountain, Envela, Sibanye-Stillwater (Reldan): E-scrap and drive-recycling businesses where magnet recovery is not confirmed and immaterial to revenue.
- Yellow phosphorus and PCl3 makers (ICL, Hubei Xingfa, Yuntianhua, Xin'an, LANXESS): The task found no shortage, a PCl3 surplus in early 2026, and no confirmation that they supply rare-earth extractants.
- Tronox, Iluka, Kenmare, Lynas (for residue licensing): Feed suppliers or licence holders where the part is not confirmed; Lynas is a large cap and Iluka's refinery is under construction.
- Taniobis (JX Advanced Metals), Ningxia Orient Tantalum: Tantalum is a minor input (crucibles) with no shortage evidence.

### Chain findings

- The real bottleneck is the middle of the chain, not the mines or furnaces: heavy rare earths (Dy, Tb, Sm) separation outside China, and the metal and alloy step between oxide and magnet. Ex-China Dy and Tb output is tiny (Lynas about 23 t Dy+Tb in the Sep 2026 quarter per press, 19 t in June; Energy Fuels pilot scale; MP forecast only). Prices have split in two: Dy oxide in Europe about USD 3,500/kg versus a Chinese price roughly 16 times lower (Benchmark, snippet, unverified). Government floors in the US set NdPr at 110 USD/kg, Dy 575 and Tb 2,050 on Serra Verde offtake (press, unverified).
- Policy is the price setter. China's April 2025 licensing of Sm, Gd, Tb, Dy, Lu, Sc and Y stays in force. The October 2025 package is only suspended until 10 Jan 2027 (extended 9 Nov 2026). The US DoW price floor on MP NdPr runs from 1 Oct 2025 to 31 Dec 2035 (verified, MP 10-Q). US defense bans on Chinese-origin SmCo and NdFeB procurement bite from 1 Jan 2027. A re-tightening on 10 Jan 2027 is the biggest near-term swing factor for every name here.
- Single points of failure ex-China: heavy separation (Lynas only at commercial scale), samarium (Lynas first oxide March 2026; MP has a USD 150m DoW loan note, 12 years, 5.38% fixed, verified), and strip-cast alloy. USAR's Stillwater plant was delayed by strip-cast feedstock from Less Common Metals (verified 10-Q). Samarium metal supply for LCM is limited (verified 10-Q), and Allegro Microsystems says Chinese controls disrupted its sourcing.
- Ex-China magnet plants are all in ramp-up. MP Independence made first NdFeB in Dec 2025; USAR Stillwater (600 t/y nameplate) had first sales Sept 2026 with 'limited operating history'; Neo Narva (2,000 t/y) is press-only. China makes about 90 to 94% of sintered magnets. So the ex-China magnet shortage is real, but the volume that has actually shipped is small.
- Equipment is a second-order constraint, not the main bottleneck. Evidence is indirect: ULVAC says orders about 3x and ex-China builders are all buying at once. China bars export of magnet-making technology (December 2023, widened October 2025, status after the suspension unconfirmed). No price increase or allocation found. Pumps, chambers and graphite parts are not scarce. The equipment maker base is the same as in aero-engine and electrical chains (ULVAC, ALD, SECO/WARWICK Retech, Consarc, Centorr), so build slots compete.
- Not a bottleneck: ferro-boron and iron, commodity HCl and caustic, and cobalt for SmCo (DRC quota to 96,600 t/y in 2026-27 raises price but SmCo is a small share of cobalt demand). Recycling is below 1% of supply and feed is the limit: HyProMag's first revenue was 4.1 t of powder against 100 to 300 t/y plant ratings. Rare-earth-free alternatives (Niron, 1,500 t/y from 2027) are pre-commercial.
- Extractants (P507, P204, N235, C272) were reported in China's controls; Western circuits are qualified around Chinese-made reagents. Status after the suspension and Syensqo Cyanex and Daihachi PC88A capacity are unconfirmed, so this is a watch item, not proven.
- Cross-chain: the same heavy-rare-earth separation plants make yttrium for jet-engine and gas-turbine thermal-barrier coatings, and terbium for optical isolators. Samarium-cobalt competes with superalloy for cobalt. Strip casters and vacuum melt furnaces share builders with superalloy melting. The nodes record these as cross_links (mostly hypothesis class), with same_product links to the cooling chain.
- Evidence gaps: no web search was used in this pass and no market caps were found. Most Dy/Tb prices, Lynas volumes and the ULVAC order trend are press or snippets, so they stay hypothesis. Next checks: the Lynas Sep 2026 quarterly ASX release, USAR 10-Q business section on Serra Verde, MP 10-Q on the Dec 2026 Dy/Tb start, and Chinese annual reports for JL Mag.
- Backlog evidence is thin across the whole pass. Only MP Materials (remaining performance obligations USD 179.5M at 30 Sep 2026) and Elmet (backlog up USD 260.1M, 297.8%, to 2 Oct 2026, including a USD 2.0B DLA tungsten offtake with USD 161.9M funded) state order-book figures from primary sources. Neo, SECO/WARWICK, Arnold and the Chinese names state none I could verify; Compass says only that Arnold's backlog 'continued to grow'.
- Elmet is the best backlog find: a small tungsten and molybdenum powder maker whose order book is mostly government-driven (defence, DLA offtake, Department of War capital). Magnets are a minor link, so it is a tungsten-security-of-supply story that touches this chain at the electrolysis cathodes and furnace hot zones, not a magnet story.
- Furnace and equipment makers are the real queue: EM&T ordered 13 more ULVAC machines on an accelerated schedule within six months of the first 8, and SECO/WARWICK reports group backlog of about PLN 714M with a US rare-earth strip caster named. But no price rise, allocation or lead-time extension was found, so 'few builders' is a concentration fact and not a documented shortage.
- The most clearly constrained inputs are heavy rare earths and the metal/fluoride steps: ex-China fluorination is described as very limited (USA Rare Earth), Dy/Tb metallisation has one confirmed ex-China maker, and a US-backed offtake floor of USD 575/kg Dy and USD 2,050/kg Tb was reported for Serra Verde. That floor is second-hand from a third party's filing, so it is a hypothesis.
- Generic suppliers are not constrained: vacuum pumps, induction power supplies, calciners, mixer-settler tanks, graphite hot zones and yellow phosphorus all show weak demand, surpluses or broad supplier bases. Do not spend research time on them.
- Motor makers (EV, wind, servo, defence actuators) are magnet buyers exposed to the constraint, not beneficiaries; GM's arbitration with a traction-motor component supplier signals cancelled demand, not shortage.
- Many 'public makers' in the input are tagged keep_flagged or not_checked and rest on the map record or the model's own knowledge. Only ULVAC Korea, EM&T, REalloys and Arnold have confirmed product evidence, and all but Arnold's SmCo melting are on the earlier shortlist. Arnold's 10-K does not say it melts its own SmCo alloy.
- Market caps are unknown for almost every candidate. No stated market-cap figure was found, so all are null; the Masan [withheld] value is a derived implication, not a stated figure.

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| MP Materials | Apple |  | prepayment |  | Prepayments under long-term supply agreement; recycling at Mountain Pass | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| MP Materials | US Department of War |  | price floor and offtake |  | $110/kg NdPr floor through 2035; 30% upside share once 10X is at full capacity | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Vulcan Elements and ReElement | US Office of Strategic Capital |  | loans |  | $620 million and $80 million | https://www.sec.gov/Archives/edgar/data/1590715/000147793225008406/arec_10qa.htm |
| Saskatchewan Research Council metallization | REalloys |  | funding for offtake |  | Funds upgrade for about 80% of forecast NdPr metal and Dy/Tb oxide | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| Energy Fuels | US Department of War Office of Strategic Capital | 2026-11-04 | conditional loan commitment | up to USD 725m, 20-year senior secured | Conditional; listed in forward-looking statements for the Mill expansion | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| MP Materials | US Department of War | 2026-11-06 | equity, price floor and magnet offtake (2025 DoW Transactions) | not stated in passage read | MP agreed to expand Independence, build the 10X facility in Northlake, Texas and extend HREE refining at Mountain Pass | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| MP Materials | US Department of War (Defense) | 2025-07 | NdPr price floor protection agreement (plus equity, loan and magnet offtake per the DoW transactions) | $221.1 million upfront asset (verified); other DoW components not extracted | Price floor Oct 2025 to Dec 2035; PPA upfront asset $221.1 million | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| MP Materials | Apple | 2025-07 | Recycling and magnet supply agreement | unknown in this pass | Mountain Pass recycling with dedicated NdPr and heavy separation capacity | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Pela Ema (Serra Verde) | US SIIE (USA Rare Earth side) | 2026-11 | Offtake with floor prices | unknown | Floor price times delivered oxide, upside above index | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Saskatchewan Research Council (REPF) | REalloys | 2026-11 | Upgrade funding for 80% of output on cost-plus basis | unknown | About 80% of output; amounts paid under the REPF Upgrade not recognised as property | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| MP Materials | US Department of War (DoW) | 2025-07 | equity, NdPr price floor and magnet offtake | unknown here | 10-year price floor Oct 2025 to Dec 2035; 10X magnet facility commitment | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| Lynas Rare Earths | JARE (Japan Australia Rare Earths) | 2026-03 | long-term supply agreement with floor price and profit share | unknown | JARE right to at least 50% of heavy rare earth output | https://news.metal.com/newscontent/103808279-lynas-and-jare-sign-long-term-rare-earth-supply-deal-with-floor-price-and-profit-sharing-mechanismssmm-analysis |
| Serra Verde (USA Rare Earth) | US government via US SIIE, LLC | 2026-04 | 15-year 100% take-or-pay offtake with price floors; press reports US$750m MREC offtake | US$750m (press) | Floors NdPr US$110/kg, Dy US$575/kg, Tb US$2,050/kg; equity purchase option on Pela Ema holder on trigger events | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Energy Fuels | US Office of Strategic Capital | 2026 | Conditional senior-secured loan commitment | up to US$725m | 20-year tenor | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Aclara Resources | US Export-Import Bank (investment interest) | 2026 | Financing interest in heavy REE separation plant | unknown | unknown | https://www.fastmarkets.com/insights/exim-banks-investment-in-aclaras-heavy-rare-earths-processing-facility-provides-financing-path-to-address-global-supply-concerns-cfo/ |
| MP Materials | US Department of War | 2025-08 | unsecured promissory note (loan) | USD 150.0m | 12-year, 5.38 percent fixed, maturing 1 Aug 2037, for samarium oxide separation and chlor-alkali recommissioning | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| MP Materials | Apple | 2025-07-15 | Long-term supply agreement with $500 million commitment for recycling and magnet production | $500 million | Magnets made from 100% recycled material at Independence; recycling line at Mountain Pass | https://www.sec.gov/Archives/edgar/data/1801368/000119312525159093/d904727dex991.htm |
| Cyclic Materials | Vacuumschmelze (VAC) | 2025-2026 | 10-year recycling and supply agreement (title only; terms not read) | unknown | unknown | https://www.mining.com/cyclic-materials-vac-sign-10-year-rare-earth-magnet-recycling-deal/ |
| Elmet Group Co. | US Department of War | 2026 | DoW Transactions (growth capital) | more than $165 million of capacity investment |  | https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm |
| Saskatchewan Research Council | REalloys Inc. (NASDAQ:ALOY) | 2026-11-13 | advance payments / project deposits | not read | Prepaid expenses and project deposits include advance payments to SRC | https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm |
| Energy Fuels | US Office of Strategic Capital (government) | 2026-11-04 | conditional loan commitment | up to $725M | Up to $725M senior secured debt, 20-year tenor, for the heavy and light REE expansions at the White Mesa Mill | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Serra Verde (USA Rare Earth) | US SIIE, LLC (US-backed special purpose vehicle) | 2026-04-20 | offtake agreement | not stated | 100% of Phase 1 separated Nd, Pr, Dy and Tb, up to 20 years | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/exhibit991-svreholdingsxq1.htm |
| Carester SAS | USA Rare Earth | 2026-07-23 | equity stake | EUR 40M (~$45.3M) | 13.6% for EUR 40M (EUR 28.3M cash plus EUR 11.7M shares) | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |
| Cyclic Materials | ERI | 2026-07 | supply agreement; investment unconfirmed |  | headline mentions ERI investment; details not confirmed | https://resource-recycling.com/e-scrap/2026/09/09/cyclic-materials-arizona-mineral-facility-opens/ |
| MP Materials (NYSE:MP) | US Department of War | 2025-07-09 | Series A convertible preferred (400,000 shares) plus warrant |  | Liquidation preference USD 435.6M at 30 Sep 2026 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm |
| USA Rare Earth (Nasdaq:USAR) | US Department of Commerce | 2026-06-03 | CHIPS funding for 16.1M shares plus warrants over 17.6M shares |  | Dollar amount not read | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000072/usar-20260930.htm |

## Dropped by verifiers (132)

- Daido Steel (Daido Electronics) (sintered-ndfeb-magnets): The submission itself says Daido's product is hot-deformed Dy-free NdFeB, which is a different grade from sintered NdFeB with Dy/Tb diffusion. Move it to a hot-deformed or Dy-free magnet node, not thi
- ALD Vacuum Technologies (AMG Critical Materials) (rare-earth-metal-electrolysis-furnaces): Drop for this node: no rare-earth order found and the cited source does not support it. Revisit under the strip-caster node only if a primary source turns up.
- SECO/WARWICK S.A. (Retech) (rare-earth-metal-electrolysis-furnaces): Drop for the electrolysis-furnace node: no evidence. It is a vacuum furnace maker, not shown to make molten-salt cells.
- Masan High-Tech Materials (H.C. Starck Solutions) (refractory-metal-crucibles-cathodes): Drop from this node: no cell-part evidence. Masan may belong on a tungsten node. 4.99% is an Elmet stake, not a supply link.
- Almonty Industries (refractory-metal-crucibles-cathodes): Drop: it is a miner of concentrate, not a maker of crucibles or cathodes.
- Centorr Vacuum Industries (AMETEK) (magnet-furnace-makers-strip-caster): Drop: only an aggregator mention, and no strip-casting or rare-earth evidence.
- Aclara Resources / Ucore Rare Metals / Arafura / Meteoric / Lindian / Mkango (via Crown PropTech SPAC) (heavy-rare-earths-dy-tb): Bundled row of six companies sourced only to a SPAC investor presentation peer table (enterprise values, not market caps). No primary source per company for a Dy/Tb product. Split and re-research indi
- IperionX Ltd (heavy-rare-earths-dy-tb): Titanium metal and heavy mineral sands developer. The release says Atlas-Titan has mineralization containing monazite and xenotime that gives exposure to Dy, Tb and Y, and that it has potential to add
- Mkango Rare Earths (Maginito) / Crown PropTech SPAC (rare-earth-separation): The company's own investor deck says the Pulawy separation plant is 'in early stages of development and has not been constructed'. It makes nothing today. Songwe Hill is also only at development stage
- NioCorp Developments (rare-earth-separation): Not producing; Elk Creek is a development project. The filing is an offtake agreement between Elk Creek Resources Corp (seller, a NioCorp subsidiary) and a buyer I could not identify from the text I r
- Fluor Corporation (rare-earth-solvent-extraction-reagents): An EPCM contractor is not a maker of SX reagents or equipment. The only evidence is a trade-press headline. Project-engineering parent link at most.
- Tetra Tech (Tetra Tech Coffey) (rare-earth-solvent-extraction-reagents): A consulting engineer on a feasibility study, not a maker. The only source is a search snippet.
- UBE Corporation (oxalic acid) (rare-earth-extractants-acids): The evidence cited is a Rare Element Resources patent statement that never names UBE. No source ties UBE to rare-earth oxalic acid supply. Oxalic acid is also a commodity chemical.
- Perimeter Solutions, Inc. (organophosphorus-extractant-precursors): Phosphorus Derivatives makes P2S5 for lubricant additives; the filing does not link it to rare-earth extractants. The [withheld] market cap comes from a third party's press-release exhibit ('about a [
- USA Rare Earth, Inc. (with Less Common Metals, UK) (rare-earth-separation): Its 10-Q says it does not own or operate commercial-scale separation capacity. For this node it is a buyer, not a maker. The agreement entry is wrong: the filing shows USAR acquired Serra Verde on 3 S
- Iluka Resources (Eneabba refinery) (rare-earth-separation): Refinery is under construction, not producing. Search results (Australian Industry Dept and press) say about 50% complete in June 2026, commissioning 2027, capital estimate A$1.7-1.8B, and a governmen
- Arafura Rare Earths (rare-earth-separation): Not producing. Search results report final investment decision on Nolans on 21 May 2026 with government equity and debt support, first production early to mid 2029. I did not confirm that construction
- Aclara Resources (rare-earth-separation): The cited line is a Louisiana economic-development statement quoted in an unrelated filing exhibit saying Aclara 'invested $277 million to build' a heavy rare earth facility at Port of Vinton. It read
- Ucore Rapid Metals (Louisiana SMC) (rare-earth-separation): Planned Louisiana plant; no producing separation shown. The cited exhibit is unrelated and says nothing about Ucore.
- REalloys Inc. (ALOY, formerly Blackboxstocks) (rare-earth-separation): REalloys itself does not separate. The 10-Q shows advance payments to the Saskatchewan Research Council (SRC) of $13.3M at 30 Sep 2026 under 'SRC arrangements', and the cited text says it holds rights
- Metso (Metso Outotec) (rare-earth-solvent-extraction-reagents): The cited Energy Fuels 10-Q mentions mixer-settlers but no vendor. No evidence ties Metso to rare-earth SX.
- Idaho Strategic Resources, Inc. (rare-earth-mining-concentrate): Gold miner with a rare earth and thorium exploration property. No SEC hits for Lemhi Pass in the last year. The 2024 10-K says only that the mineralization is primarily monazite, which is a geology st
- Lifezone Metals (cobalt-for-smco): Pre-production developer. No refined cobalt metal today, and by-product cobalt is not an SmCo-grade alloy input.
- Chilean Cobalt Corp (cobalt-for-smco): Exploration/development company with no cobalt production. The ticker is given without an exchange, so the listing is unverified. The January 2026 NeoRe SpA earn-in and option agreement is described a
- Energy Fuels Inc. (samarium-oxide-metal): The 8-K's magnet description is of VAC, not Energy Fuels. The acquisition is pending, so Energy Fuels does not make SmCo magnets today. Dropped as an Sm oxide maker; a pending-acquirer note could go o
- REalloys Inc. (samarium-oxide-metal): An aspiration only; it does not make Sm oxide.
- Ramaco Resources (Brook Mine) (samarium-oxide-metal): Not a samarium oxide or metal maker.
- NioCorp Developments (samarium-oxide-metal): No production. SEG carbonate is a mixed intermediate, not Sm oxide or metal.
- Electra Battery Materials Corp (cobalt-for-smco): Not a cobalt metal maker. Wrong product form for SmCo.
- Energy Fuels Inc. (Korean Metals Plant via ASM, pending) (samarium-reduction-distillation): The row itself says no Sm metal was found; it is not an Sm metal maker. The KMP and ASM link was not verified here.
- Evolution Metals & Technologies Corp. (magnet-field-presses-strip-casters): EMAT is a magnet maker and equipment BUYER (ULVAC Korea contracts, strip cast and sintering furnace lines), not a maker of strip casters, presses or furnaces. It belongs as a customer or downstream no
- USA Rare Earth, Inc. (magnet-field-presses-strip-casters): Finder already says it is not an equipment seller; it is a magnet maker and buyer. Drop from the equipment supplier list; keep as customer.
- USA Rare Earth, Inc. (end-of-life-magnet-collection-dismantling): Does not do collection or dismantling; belongs on the swarf node, not this one.
- Evolution Metals & Technologies Corp. (end-of-life-magnet-collection-dismantling): Company itself says it does not do this; drop from the collection node.
- REalloys Inc. (end-of-life-magnet-collection-dismantling): A buyer-of-feed aspiration, not a collector.
- MP Materials Corp. (heavy-rare-earth-separation-ex-china): Heavy separation is not at scale. The agreements dated 2026-11-06 are the filing date, not the agreement date, and Apple and DoW terms were not confirmed here. The DoD agreement dates from July 2025. 
- REalloys Inc. (heavy-rare-earth-separation-ex-china): The Army agreement is wrongly marked as an MOU: the Q3 2026 release calls it a non-binding term sheet for negotiating an Enhanced Use Lease at Tooele Army Depot, about 200 acres. The facility targets 
- USA Rare Earth, Inc. (heavy-rare-earth-separation-ex-china): Confirmation 2026-12-11: makes Rare earth metals/alloys (Less Common Metals) and sample-scale Dy oxide from recycling; no commercial solvent-extraction separation, not this part; listed under ndpr-met
- Energy Fuels Inc. (heavy-rare-earths-dy-tb): Not yet a Dy/Tb producer. The 10-Q says the Phase 1 expansion was approved in Q3 2026 to add capacity of up to about 21 tpa Tb, 122 tpa Dy oxide (plan, management_projection). Light REE oxides are sep
- IMC Rare Earths Ltd (heavy-rare-earths-dy-tb): Does not make Dy/Tb: exploration-stage resource only (first indicated 125.8 Mt; 1.93 Bt total; higher-grade core 225 Mt). Keep only as an undeveloped feed source, not a maker. Confirmation 2026-12-11:
- MP Materials Corp. (heavy-rare-earths-dy-tb): Does not yet produce separated Dy/Tb: the 10-Q says it began further refining of the SEG+ stream in Q3 2026 and expects to begin producing separated Tb and Dy by end of 2026. That is a forecast (manag
- REalloys Inc. (heavy-rare-earths-dy-tb): Does not make Dy/Tb today: the metallization facility targets commissioning Q1 2028 at about 50 t/yr Dy and Tb oxide (a plan). Keep as planned/aspirant, not producer. Tooele Army term sheet is explici
- Ramaco Resources, Inc. (heavy-rare-earths-dy-tb): Ramaco is a coal producer with an undeveloped Brook Mine rare earth deposit; it does not make Dy/Tb. The '97% recovery' is a test result, and I could not find that phrase in the cited document (quote 
- USA Rare Earth, Inc. (incl. Serra Verde, Less Common Metals, Carester stake) (heavy-rare-earths-dy-tb): Wording in the 10-Q ('integration of Serra Verde's operations', 'LCM Acquisition', 'transactions with Carester SAS and Texas Mineral Resources Corp.') suggests Serra Verde was acquired or is being acq
- Atlas Critical Minerals Corp (Ipora, Brazil) (ionic-clay-heavy-rare-earth-feed): Exploration stage. The Nov 2026 6-K covers the Malacacheta project technical report summary, not Ipora. The Oct 2025 Ipora regolith statement is a technical report, not production. The name overlaps w
- Chilwa Minerals Ltd (Malawi) (ionic-clay-heavy-rare-earth-feed): Early-stage programme. The company's main focus is niobium and yttrium, per the node. Nothing is produced. Confirmation 2026-12-11: This is an early-stage exploration programme targeting leachable REE
- IMC Rare Earths Ltd (ionic-clay-heavy-rare-earth-feed): Same company as the entry above. Resource only; Dy2O3 22 ppm and Tb4O7 4 ppm are low grades in the resource statement. Confirmation 2026-12-11: Evidence on file is a resource upgrade only (Itarantim, 
- IperionX Ltd (Atlas-Titan, Tennessee) (ionic-clay-heavy-rare-earth-feed): Not producing and not an ionic clay. Heavy rare earths here would be xenotime or monazite in mineral sands, so the 'ionic clay' node label does not fit. Atlas-Titan is a plan. Confirmation 2026-12-11:
- CoTec Holdings Corp. (magnet-swarf-recycling-feed): Confirmation 2026-12-11: makes Equity interest in magnet recycling (HPMS) businesses, which consume scrap, not this part; listed under magnet-recycling-alternatives instead.
- Heraeus Remloy (owned by Mkango's German subsidiary) (magnet-swarf-recycling-feed): Confirmation 2026-12-11: makes Recycled NdFeB alloy powder for bonded and hot-deformed magnets (from end-of-life magnets, by melting), not this part; listed under magnet-recycling-alternatives instead
- Evolution Metals & Technologies Corp. (ndpr-metal-alloy): Not a maker today on the evidence found. It is a buyer and a planned producer, so keep_flagged and list it as a customer of SRE Vietnam rather than a producer. Confirmation 2026-12-11: The 10-Q I open
- MP Materials (in-house chlor-alkali, HCl and NaOH) (rare-earth-extractants-acids): The filing says the idle chlor-alkali plant is to be recommissioned and ties it to a DoW financing covenant. It is a plan, not current production. The 2026-02-26 FY2025 10-K is the cited source and wa
- Critical Metals Corp. (rare-earth-mining-concentrate): Pre-production: owns Tanbreez but no concentrate is made today, so it is a project, not a producer. The Nov 2026 release says shares outstanding are [withheld] and warns that data providers may show a
- IMC Rare Earths Ltd (rare-earth-mining-concentrate): Resource-stage only (1.93 bn t, first indicated resource 125.8 Mt, 2026-12-03). It produces nothing. The listing field 'unknown' should stay unknown, and the other node's 'NYSE American:IMC' is not co
- Ramaco Resources, Inc. (rare-earth-mining-concentrate): Primarily a metallurgical coal producer. The Brook Mine rare earth project is pre-commercial: the 10-Q only says it is identifying extraction processes and pilot facilities. It does not make a concent
- USA Rare Earth, Inc. (rare-earth-mining-concentrate): Round Top is a development project in Texas and no concentrate is made there. Its real current feed is the Serra Verde Pela Ema ionic clay mine in Brazil (see the next entry). The node's claim that it
- Rare Element Resources (rare-earth-separation): Only a DOE-funded demonstration plant with General Atomics, built to prove processing and separation. It is not commercial supply. The 10-Q forward-looking list covers 'ability to successfully operate
- MP Materials (samarium-oxide-metal): The agreement is a binding loan note. The counterparty is the Department of War (DoW). The 'customer_investment' label is wrong: it is a loan, not an equity or customer investment. No Sm oxide product
- USA Rare Earth (Stillwater magnet plant, Less Common Metals) (smco-magnets): Stillwater is an NdFeB project. No evidence found that USAR makes SmCo magnets today. Confirmation 2026-12-11: makes Rare-earth metals and alloys (LCM, uses samarium metal) and NdFeB magnets (Stillwat
- Tenova (Techint group) (mixer-settler-fabrication): Private subsidiary, so it is not a public maker. The boron SX page is a snippet and is not rare-earth specific. Drop from the public-makers list and keep it only as a private-maker note.
- REalloys Inc. (fluoride-salts-neodymium-fluoride): The cited 10-Q/A contains no fluoride or backlog text, and the stated make is a development plan, not a product today. Drop as a maker. The evidence cited does not support the claim.
- Kennametal Inc. (tungsten-apt-powder-rare-earth): The filing says it makes tungsten oxide and carbide for its own tools, with no merchant sale of APT or powder. It is an internal user, not a maker of this part for the market. Drop.
- Almonty Industries Inc. (tungsten-apt-powder-rare-earth): It produces concentrate, not APT or powder. It is an input supplier. Drop from this part. The offtake with Global Tungsten & Powders is a supply agreement, so it is not shown as an agreement here.
- Blue Moon Metals / Guardian Metal Resources (tungsten-apt-powder-rare-earth): The brief already says they are development-stage and not makers, and the Guardian filing supports that it supplies concentrate only. Drop.
- ULVAC Korea (ULVAC Inc, TSE:6728) (chinese-vim-sc-builders): It is not a Chinese builder, as the brief itself says. The EMAT purchase agreement is an actual purchase agreement, but its value was not seen and it is not relevant to this node. Drop from the Chines
- Ramaco Resources, Inc. (pilot-demo-plants-sx): The oxide pilot plant is not built (planned for 2027). A plan is not a maker today. Drop from the producing list and keep it as an announced pilot.
- Envela Corp (ECHG / DGSE, commercial segment) (ewaste-hdd-shredding-presorting): The cited 10-Q describes generic electronics de-manufacturing; my full-text check of that 10-Q for 'magnet' returned nothing. No hard-drive or magnet recovery evidence. Drop as a maker for this node.
- Iron Mountain Inc (ALM) (ewaste-hdd-shredding-presorting): Evidence is an award mention only; no HDD shredding or magnet separation evidence. ITAD provider, not a confirmed magnet pre-sorter.
- PVA TePla AG (rare-earth-metal-vacuum-reduction-furnaces): The cited source (EMAT 10-Q) does not mention PVA; no evidence of rare-earth reduction furnaces. Semiconductor and crystal-growth focus. Drop for this node.
- Ucore Rare Metals (RapidSX technology) (ree-solvent-extraction-equipment-extractants): By the record's own description, Ucore builds RapidSX for its own refinery and has no operating commercial module (commissioning H1-2027, a management projection). It is not a current maker of equipme
- Sibanye-Stillwater (Reldan e-scrap recycling) (ewaste-hdd-shredding-presorting): The 20-F says Reldan revenue is mainly precious metals; no magnet or HDD pre-sorting. Not a maker for this node. Note: the JSE ticker is SSW, not SBSW.
- Evolution Metals & Technologies Corp. (eol-motor-wind-ev-takeback): By its own 10-K it is a purchaser of recycled feedstock, i.e. a buyer, not a take-back maker.
- Hosokawa Micron Corp (Hosokawa Alpine jet mills) (ndfeb-equipment-non-chinese-vendors): The cited MP 10-K does not name the mill vendor, so it is not evidence for Hosokawa. A SEC full-text search for 'Hosokawa Alpine jet mill' returned 0 hits. Drop until a primary source ties Hosokawa je
- ALD Vacuum Technologies GmbH (ndfeb-equipment-non-chinese-vendors): The cited source is not about ALD. Duplicate of the AMG engineering entry; magnet-line use unconfirmed.
- PVA TePla AG (ndfeb-equipment-non-chinese-vendors): The only evidence cited is an unrelated board biography. No magnet-equipment evidence.
- A.L.M.T. Corp. (high-purity-graphite-moly-hot-zones-magnet-furnaces): No source for molybdenum or tungsten hot-zone supply; drop until a primary source is found.
- Nexteer Automotive (ev-traction-motors): It is a steering maker, with no evidence of traction motors.
- Nordex (wind-turbine-generators): Drop it from the PM-generator node: the platform is largely geared, and Nordex is a likely buyer of generators. A Nordex backlog may still be worth recording on the turbine-maker map.
- ALD Vacuum Technologies GmbH (strip-caster-furnace-builders-capacity): No evidence of rare-earth strip casters, and no ALD-specific source. It could be re-added with a product page.
- Garrett Motion Inc. (ev-traction-motors): It is not a traction motor maker, and the finder itself says it was listed for completeness. Keep only as an adjacent PM high-speed motor user in a different node.
- Garrett Motion Inc. (datacenter-cooling-motors-fans): Not a current maker of this part: product is pre-production, per the submitter's own quote. Keep as a watch item only (announced, not producing).
- Trane Technologies plc (Trane, Thermo King) (datacenter-cooling-motors-fans): Trane is a buyer or system integrator of compressors and motors, not shown as a maker of this part. Drop from the maker list. If used as a backlog lead, the dollar figure and date must be pulled from 
- Modine Manufacturing Co (Airedale by Modine) (datacenter-cooling-motors-fans): Systems maker that buys compressors and motors; not shown to make this part. Drop for this node.
- Tecogen Inc. (datacenter-cooling-motors-fans): Engine-driven chillers and cogeneration, not shown to use magnetic-bearing PM motors. Not a maker of this part; the small-cap backlog is a valid backlog data point for the user's separate backlog scre
- Carrier, Johnson Controls, Daikin, Mitsubishi Heavy, Hitachi, Hanbell Precise Machinery, Magnetic Valley Technology, Delta Electronics, Nidec, Sanyo Denki, Regal Rexnord, Franklin Electric, Xylem, SKF (datacenter-cooling-motors-fans): A list of 14 companies with no per-company evidence is not usable. Resubmit one company per row with its own source. Hanbell and Magnetic Valley are the only plausible lead names and remain unverified
- MP Materials (magnet-finishing-coating-machining): No evidence that MP finishes (coats/machines) magnets today. Drop for this node; MP remains a candidate on the sintered-magnet node only, pending its filing.
- Iluka Resources (heavy-ree-feedstock-ionic-clay-monazite): By the submitter's own account not producing. Move to the announced-not-producing list. Monazite or xenotime by-product feed not shown.
- Iluka Resources (rare-earth-radioactive-residue-management): Not producing; drop as a current maker, keep as a plan.
- Minerals Technologies (vim-crucibles-refractories-input): The 10-K quote covers steel-industry monolithic refractories only. An SEC full-text search for VIM crucibles found nothing, and no rare-earth or vacuum-melt liner is shown. Not a maker of this part.
- Chemours Co (thorium-uranium-licensing): Monazite is a minor co-product (under 5% of Titanium Technologies sales). Chemours is a feed seller with no thorium licensing role. Drop for this node.
- AXT Inc (pBN crucibles) (vim-crucibles-refractories-input): The 10-K says AXT's subsidiary makes pBN crucibles for single-crystal ingot growth. That is a different part from VIM or rare-earth melting crucibles. Drop for this node.
- Kadant Inc. (mining-hydrometallurgy-equipment-clay): Industrial Processing is paper, recycling and coal-related equipment. The backlog ($288.2M at Jan 3, 2026) is a verified filing figure but is not a rare-earth or clay-mining hydrometallurgy backlog. D
- American Superconductor Corp (AMSC) (dc-rectifiers-furnace-power): The quote is a marketing line about rectifiers for 'factories of the future'. It does not show rectifiers for rare-earth electrolysis cells or magnet-alloy furnaces. Drop unless a rare-earth use is fo
- ABB / Hitachi Energy (dc-rectifiers-furnace-power): The entry merges two separate companies and the listing is wrong for Hitachi Energy. No evidence for either. Re-submit separately with a source if wanted.
- Caterpillar Inc. (mining-hydrometallurgy-equipment-clay): Mining trucks and loaders are not hydrometallurgy equipment. The $51.2B backlog (Dec 31, 2025) is verified but growth was mostly Power & Energy, so it is not a signal for this part.
- Weir Group, Sandvik, Epiroc, Komatsu, Andritz (mining-hydrometallurgy-equipment-clay): Five companies in one record with no source. Slurry pumps, drills and trucks are not the part. Split and source individually (Andritz thickeners and filters is the only plausible one) before keeping.
- Materion Corp (vacuum-distillation-furnaces): Tantalum asset purchase (July 9, 2025, Konasol) is a fact, but no source says Materion makes crucibles or furnaces for samarium metal distillation. Not a furnace maker.
- Fangda Carbon New Material Co. (furnace-hot-zones-graphite-moly): Drop until a source shows furnace graphite parts; no evidence at all in this pass.
- IDEX Corp (Gast) (vacuum-pumping-systems-melt): Makes small vacuum pumps but the record itself says too small and low-vacuum for magnet furnaces; drop for this node.
- inTEST Corp (Ambrell induction heating) (ndfeb-furnace-vacuum-pumps-copper-wheels): Drop from this node: wrong product. Backlog is not specific to rare-earth.
- USA Rare Earth, Inc. (hydrogen-processing-hpms-equipment): Buyer/user of the equipment, not a maker. Drop from the equipment node (keep elsewhere as a magnet maker).
- MP Materials Corp. (hydrogen-processing-hpms-equipment): User, not equipment maker. Drop from the equipment node.
- Centorr Vacuum Industries (hydrogen-processing-hpms-equipment): No HPMS link found; drop unless a source appears.
- SECO/WARWICK (hydrogen-sintering-swaging-rolling-wm): No evidence of this part; no backlog figure found. Remove as maker.
- Chugai Ro Co. (hydrogen-sintering-swaging-rolling-wm): No evidence of this part. Remove as maker.
- Energy Fuels Inc. (recycling-hydromet-reagents-equipment): Primary-feed separator, not a confirmed magnet-recycling hydromet maker. Drop from this node.
- American Resources Corp (ReElement Technologies) (recycling-hydromet-reagents-equipment): Listed parent no longer consolidates the unit; no commercial magnet-scrap evidence.
- GrafTech International (isostatic-graphite-anodes-cell-lining): Different product (electrodes). Drop.
- Entegris (POCO Graphite) (high-purity-graphite-furnace-hot-zones-magnet): No evidence for furnace hot zones.
- Jiangsu Nata Opto-electronic Material (phosphine-alkylation-intermediates): Different grade and market.
- Entegris (phosphine-alkylation-intermediates): Not a maker of the intermediate.
- Thermo Fisher Scientific (magnet-identification-sorting-tech): Niton XRF is a generic alloy analyser. No evidence it identifies or sorts magnets, and XRF is weak for light elements. Not a maker of this part.
- Rigaku Holdings (magnet-identification-sorting-tech): No evidence of a magnet-specific product. Ticker and listing were not verified.
- REalloys Inc. / Saskatchewan Research Council (magnet-swarf-and-end-of-life-recycled-feed): No filing text confirms recycled-oxide production. SRC is a government research council and is not listed. Drop from this node. REalloys stays elsewhere as a metals maker.
- Evolution Metals & Technologies Corp. (magnet-swarf-and-end-of-life-recycled-feed): The evidence says it is in dialogue with feedstock sellers, so it is a buyer, not a recycler. Drop it from this node.
- Neo Performance Materials (reo-metallization-furnaces): The upstream agent's own evidence found no metal production. Neo makes magnets in China and Thailand and separates in Estonia. Drop it from this node unless a source shows metals output.
- Daido Steel (Daido Electronics) (samarium-cobalt-alloy-melting): The upstream entry itself says SmCo and alloy melting are not confirmed, and it is known for hot-deformed NdFeB. Drop it from this SmCo node.
- Tomra Systems ASA (Tomra Recycling/Mining) (magnet-identification-sorting-tech): General scrap sorters, with no evidence of magnet identification. Not a maker of this part.
- Metso Corporation (magnet-identification-sorting-tech): General metal recycling and magnetic separation equipment, not magnet identification. Not magnet-specific.
- Bruker Corporation (magnet-identification-sorting-tech): Handheld XRF is generic alloy analysis. No magnet-specific evidence. Also, my SEC searches for XRF with magnet sorting returned zero hits.
- Hitachi High-Tech (parent TSE:6501) (magnet-identification-sorting-tech): The magnet-extraction machines date from about 2010 and are not shown to be current. The XRF lines are generic.
- Tungray Technologies (furnace-controls-power-supplies): 20-F quote read: makes customised industrial solutions, direct-drive motors and induction welding equipment. Induction welding is not melting-furnace power supply. No rare-earth link.
- MP Materials Corp. (demagnetisation-hydrogen-processing-furnaces): User of HD, not an equipment maker; does not belong as maker of furnaces. Keep only as a user/buyer in the chain.
- USA Rare Earth, Inc. (demagnetisation-hydrogen-processing-furnaces): Operates an HD step; buyer/user of the equipment, not a maker.
- Ingersoll Rand Inc. (vacuum-pumps-magnet-furnaces): Generic industrial vacuum pumps; no evidence for magnet furnaces. Its 10-K mentions backlog only as an intangible asset, no order backlog figure found in the filing text I read.
- Ebara Corporation (vacuum-pumps-magnet-furnaces): Mainly semiconductor dry pumps; no magnet link. Drop to avoid padding.
- Agilent Technologies (Varian vacuum) (vacuum-pumps-magnet-furnaces): Turbo and diffusion pumps are for analytical and lab use; no magnet-furnace link and none read.
- Rockwell Automation (furnace-controls-power-supplies): General PLC vendor; the cited sentence is about PLCs as operational-technology risk, not a furnace-control product. Not a maker for this part.
- Vaisala (furnace-controls-power-supplies): Humidity sensor maker; no evidence of furnace controls for magnets.
- IDEX Corp (Gast) (dry-roots-vacuum-pump-trains): Gast makes fractional-horsepower (<1 hp) vacuum pumps (10-K FY2025 confirms). Too small for sintering/melt furnace pump trains; not a maker of this part. Drop.
- Agilent Technologies (Varian vacuum) (dry-roots-vacuum-pump-trains): Agilent makes rotary vane/dry scroll primary pumps and high-vacuum pumps for lab/analytical use; these are small and not Roots-type furnace trains. Different product class. Drop.
- Hanbell Precise Machinery (dry-roots-vacuum-pump-trains): No source of any kind for vacuum pumps (cited ASML URL irrelevant; evidence is own knowledge, primarily screw compressors). Default to unverified; drop until a primary source shows Roots/screw vacuum 

