# Large commercial jet engines (GE90 and GE9X on the Boeing 777 and 777X, with the CF6-80 and CFM LEAP for context) from the engine down to superalloys, titanium, carbon fibre, ceramics, coatings and their equipment, including the aftermarket (overhauls and life-limited parts)

[note kept private]

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| GE Aerospace commercial engine unit sales, first nine months 2026 | 1,989 units vs 1,592 in 9M 2025 (+25%); Q3 2026 690 vs 641. LEAP subset 1,565 vs 1,240 (+26%); Q3 535 vs 511. | 9M 2026 | https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm (GE 10-Q filed 2026-10-20) |
| GE Aerospace services revenue (aftermarket: shop visits, spare parts) | $26,739M in 9M 2026 vs $21,798M in 9M 2025 (+22.7% calculated); Q3 2026 $9,361M vs $8,143M. Internal shop visit revenue +23% in 9M 2026, 'heavier workscopes, higher spare parts volume and pricing'. | 9M 2026 | https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm (10-Q 2026-10-20) |
| GE installed base and aftermarket share | About 50,000 commercial and 30,000 military engines installed; aftermarket services about 70% of GE Aerospace revenue. | FY2025 | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm (10-K filed 2026-01-29) |
| Boeing 777X first delivery slipped to 2027 | First 777X delivery expected 2027 (was 2026); Boeing took a $4.9B charge in Q3 2025; over 20 built airframes in storage; roughly 565-620 firm orders (sources differ; Emirates 205, Qatar 124 cited). | 2025-2027 | https://www.aol.com/articles/boeing-pushes-777x-jet-deliveries-191822995.html and https://onemileatatime.com/news/boeing-777x-delay/ (news, Oct-Nov 2025) |
| GE9X deliveries and certification status | GE delivered GE9X engines with an upgraded midseal in Q3 2026; revenue is recognised only after FAA certification of the seal. GE targets certification by end 2026 (search summary of GE 3Q26 release). | Q3 2026 | https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm (verified for delivery and revenue-timing text); https://www.geaerospace.com/news/investor-relations/ir-updates/ge-aerospace-releases-its-3q26-results (not opened, end-2026 target from snippet) |
| CFM LEAP deliveries 2026 outlook | Safran: 1,565 LEAP delivered in 9M 2026 (+26%); full-year expected above 2,100 and 'high teens' growth in the outlook; Safran CEO says demand continues to exceed supply. | FY2026 | https://www.safran-group.com/pressroom/safran-reports-its-third-quarter-2026-revenue-2026-10-23 and https://quartr.com/events/safran-sa-saf-q3-2026-tu_33fIdG24 (search snippets) |
| Widebody and legacy engine shop visit shortfall | Bain: cumulative shop visit demand through 2030 exceeds supply by almost 17%; OEM spare parts demand outpacing supply by 10-20%. GE says third-party MRO shops handle about 15% of LEAP shop visits (10% in 2024), heading to 30% by 2030. | 2026-2030 | https://www.bain.com/it/insights/get-a-step-ahead-of-the-engine-maintenance-capacity-crunch/ ; https://leehamnews.com/2026/07/16/q2-2026-earnings-ge-aerospace-keeps-the-beat-despite-a-few-missed-notes/ |
| GE90 fleet second-overhaul wave | About 70% of the GE90 fleet has not yet had its second shop visit (GE May 2026 investor update as reported); second visit is larger because it includes compressor work. Repo file lists 2,600+ GE90 engines installed (about 1,300 aircraft), unverified. | 2026-2030 | https://leehamnews.com/2026/07/16/q2-2026-earnings-ge-aerospace-keeps-the-beat-despite-a-few-missed-notes/ ; /home/user/supply-chain-intel/research/hypotheses/ge90-aftermarket.md |
| GE agreement to buy Consolidated Precision Products (castings) | Purchase price $11.75B, signed Q3 2026; CPP described as maker of highly engineered castings and sub-assemblies for commercial aerospace and defense. | Q3 2026 | https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm |
| ATI backlog of confirmed orders | $3.7B total at 28 Dec 2025 (vs $3.9B a year earlier); High Performance Materials and Components segment $3.1B (vs $3.3B). About 68% of ATI sales are aerospace and defense; HPMC about 68% commercial jet engines. | FY2025 | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm (10-K filed 2026-02-20) |
| Casting supplier order books | DPC Holdings (Doncasters): customer order backlogs 'currently extend well into the 2030s'. Howmet: capacity expansion capex in Engine Products raised depreciation 29% in Q3 2026 vs Q3 2025. | 2026-2030s | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm ; https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| Albany International sales to Safran (LEAP composite fan blades and cases) | $155.9M in 9M 2026 vs $130.2M in 9M 2025 (+19.7% calculated); about 15% of Albany's 2025 net revenue. | 9M 2026 | https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm |

## Tree

- **L1 Combustor module (liner, fuel nozzles, dome)** `mod-combustor` (medium, 8 makers)
  - **L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre** `cmc-components` (high, 7 makers)
    - **L3 High-purity graphite heaters, insulation and tooling for CVI furnaces** `high-purity-graphite-hot-zones` (medium, 13 makers)
      - **L4 Cold isostatic presses and Acheson or LWG graphitisation furnaces** `isostatic-graphite-presses-graphitisation-furnaces` (medium, 0 makers)
      - **L4 Halogen purification furnaces** `graphite-purification-halogen` (medium, 0 makers)
      - **L4 Petroleum and pitch coke, binder pitch** `petroleum-needle-coke` (medium, 0 makers)
    - **L3 Methyltrichlorosilane (MTS) and process gases for SiC matrix by CVI** `mts-methyltrichlorosilane-precursor` (medium, 0 makers)
    - **L3 Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre** `sic-fibre-precursor-polycarbosilane` (medium, 5 makers)
      - **L4 Dimethyldichlorosilane and chlorosilane feedstock** `dimethyldichlorosilane-chlorosilanes` (medium, 0 makers)
      - **L4 High-pressure/inert autoclave reactors for PCS rearrangement** `pcs-pressure-reactors` (medium, 0 makers)
      - **L4 Sodium metal (Wurtz coupling) and inert solvents** `sodium-lithium-coupling-metals` (medium, 0 makers)
    - **L3 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface** `sic-fibre` (high, 7 makers)
      - **L4 Boron halide (BCl3) and ammonia precursors for BN interface** `bcl3-boron-halide-nh3-gases` (medium, 0 makers)
      - **L4 CVI/CVD furnaces for CMC and fibre coating** `cvi-furnaces-cmc` (medium, 3 makers)
        - **L5 Custom high-temperature vacuum furnace builders (engineering and fabrication capacity)** `custom-furnace-builders-cvi` (medium, 6 makers)
          - **L6 Graphite and C/C heating elements and insulation** `graphite-heating-elements` (medium, 0 makers)
          - **L6 Large gas-tight stainless and graphite-lined vacuum vessels and graphite hot zones** `large-gas-tight-vacuum-vessels` (medium, 0 makers)
          - **L6 Large-vessel fabrication, welding and machining capacity** `large-vessel-welding-and-machining` (medium, 0 makers)
          - **L6 Methyltrichlorosilane (MTS) precursor gas supply** `methyltrichlorosilane-mts` (medium, 0 makers)
          - **L6 Vacuum pumps and chlorosilane exhaust scrubbing** `vacuum-pumps-and-exhaust-scrubbers` (medium, 0 makers)
        - **L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling)** `graphite-hot-zones-cvi` (medium, 11 makers)
          - **L6 Graphite felt insulation and carbon-carbon composite baffles** `graphite-felt-cc-composites` (medium, 0 makers)
          - **L6 Graphitisation furnaces, large cold isostatic presses and graphite machining** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers)
          - **L6 Halogen purification and CVD SiC coating for graphite** `cvd-sic-coating-and-purification` (medium, 0 makers)
          - **L6 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers)
          - **L6 Premium coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (medium, 0 makers)
        - **L5 Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3)** `cvi-precursor-gases` (low, 18 makers)
          - **L6 Boron oxide/boron carbide feed for BCl3** `boron-oxide-chlorination-feed` (medium, 0 makers)
          - **L6 Electronic-grade ammonia and hydrogen** `hydrogen-carrier-ammonia` (medium, 0 makers)
          - **L6 Silicon metal and chloromethane for the Direct Process** `direct-process-silicon-metal` (medium, 0 makers)
        - **L5 Process control, mass flow controllers and furnace control software** `process-control-mfc-cvi` (low, 8 makers)
          - **L6 MFC sensors, piezo or solenoid valves and precision flow bodies** `mfc-thermal-sensors-valves` (medium, 0 makers)
        - **L5 Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane)** `vacuum-pumps-exhaust-scrubbers-cvi` (low, 11 makers)
          - **L6 Corrosion-resistant coated or Ni-alloy pump rotors and housings** `corrosion-resistant-pump-castings-and-rotors` (medium, 0 makers)
          - **L6 Perfluoropolyether (PFPE) pump oils and greases for corrosive-service pumps** `pfpe-vacuum-pump-lubricants` (medium, 0 makers)
          - **L6 Pump assembly and helium-leak test equipment** `pump-and-abatement-assembly-test-equipment` (medium, 0 makers)
      - **L4 Electron-beam curing and inert high-temperature firing lines for fibre** `electron-beam-curing-sic` (medium, 5 makers)
        - **L5 Continuous inert-atmosphere pyrolysis furnaces for fibre (1,200-1,800 C)** `inert-continuous-pyrolysis-furnaces` (medium, 0 makers)
        - **L5 Helium, nitrogen and argon inert gas supply** `inert-process-gases-helium-nitrogen` (medium, 0 makers)
        - **L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling)** `graphite-hot-zones-cvi` (medium, 11 makers) (seen above)
        - **L5 Industrial electron-beam accelerators (1-3 MeV class)** `electron-beam-accelerators` (medium, 0 makers)
      - **L4 Polycarbosilane preceramic polymer and chlorosilane feedstock** `polycarbosilane-precursor` (medium, 7 makers)
        - **L5 Chlorosilanes (dimethyldichlorosilane, methylchlorosilanes) for polysilane synthesis** `chlorosilanes-dimethyldichlorosilane` (medium, 0 makers)
        - **L5 High-pressure autoclave reactors and inert-atmosphere polymerisation equipment** `polymer-synthesis-reactors` (medium, 0 makers)
        - **L5 Sodium metal and reagents for Wurtz-type dechlorination** `sodium-dispersion-dechlorination` (medium, 0 makers)
    - **L3 Thermal barrier, bond and environmental barrier coatings** `tbc-bond-coatings-aero` (high, 9 makers)
      - **L4 EB-PVD and thermal spray coating equipment** `coating-equipment-aero` (medium, 6 makers)
        - **L5 Vacuum chambers, electron guns and high-power supplies** `custom-high-temp-vacuum-furnace-builders` (medium, 0 makers)
        - **L5 YSZ ingots and powder** `yttria-ysz-powder` (medium, 0 makers)
      - **L4 MCrAlY bond coat powders and platinum-aluminide coatings** `mcraly-bond-coats` (medium, 11 makers)
        - **L5 Platinum (electroplating salts and anodes)** `platinum-metal` (medium, 0 makers)
        - **L5 Yttrium (metal for MCrAlY)** `yttrium-oxide-separation` (medium, 1 makers)
      - **L4 Spray-drying and plasma densification equipment for YSZ and EBC powder** `plasma-spray-powder-agglomeration` (low, 4 makers)
        - **L5 Yttria and ytterbia rare-earth oxides** `yttria-rare-earth-oxides` (medium, 0 makers)
      - [note kept private]
        - **L5 Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite)** `heavy-rare-earth-ore-concentrate` (medium, 0 makers)
        - **L5 High-purity silica powder for silicate synthesis** `silica-high-purity-powder` (medium, 0 makers)
      - [note kept private]
        - **L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** `heavy-ree-feedstock-ionic-clay-monazite` (medium, 0 makers)
        - **L5 Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation** `rare-earth-solvent-extraction-equipment` (medium, 0 makers)
      - **L4 Zirconia and zircon feedstock** `zirconia-zircon-feedstock` (medium, 0 makers)
    - **L4 CVI/CVD furnaces for CMC and fibre coating** `cvi-furnaces-cmc` (medium, 3 makers) (seen above)
  - **L2 Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles** `metal-am-powder-bed-machines` (medium, 0 makers)
  - **L2 Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263)** `combustor-sheet-alloys` (medium, 0 makers)
  - **L4 CVI/CVD furnaces for CMC and fibre coating** `cvi-furnaces-cmc` (medium, 3 makers) (seen above)
- [note kept private]
  - **L2 5-axis and linear-friction/milling and electrochemical machining equipment for blisks** `five-axis-blisk-machining` (medium, 0 makers)
  - **L2 Compressor blades, vanes, blisks and cases (titanium and nickel)** `compressor-airfoils-cases` (medium, 18 makers)
    - **L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts** `titanium-mill-products` (high, 8 makers)
      - **L4 Heavy closed-die, isothermal presses and ring mills** `forging-presses` (high, 5 makers)
        - **L5 Heavy forged/cast press frames, cylinders and large hydraulics** `press-fabrication-heavy-castings` (medium, 10 makers)
          - **L6 High-pressure hydraulic pumps, valves and accumulators** `high-pressure-hydraulic-pumps-valves` (medium, 0 makers)
          - **L6 Very large steel ingots, castings and forgings (100+ tonne pieces)** `large-steel-castings-forgings-heavy` (medium, 0 makers)
          - **L6 Very large vertical lathes, boring mills and heat-treat furnaces** `heavy-machining-boring-mills` (medium, 0 makers)
        - **L5 Induction and resistance heating systems for billets and dies** `induction-heating-furnaces-forging` (medium, 10 makers)
          - **L5 Isothermal forging dies (TZM molybdenum and nickel alloy)** `isothermal-dies-tzm` (medium, 3 makers)
            - **L6 Molybdenum and tungsten powder, sintering and rolling capacity** `mo-w-powder-sintering-capacity` (high, 0 makers)
            - **L6 Molybdenum oxide from concentrate (mined molybdenite)** `molybdenum-concentrate-roasting` (medium, 0 makers)
            - **L6 TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy)** `tzm-plate-billet` (medium, 0 makers)
          - **L6 Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors)** `igbt-power-modules-inverters` (medium, 0 makers)
          - **L6 Water-cooled copper tube and coil fabrication** `copper-tube-coils` (medium, 0 makers)
        - **L5 Isothermal forging dies (TZM molybdenum and nickel alloy)** `isothermal-dies-tzm` (medium, 3 makers) (seen above)
      - **L4 Magnesium metal and chlorine for the Kroll process** `magnesium-ti-reduction` (medium, 0 makers)
      - **L4 Rutile and high-grade titanium slag** `titanium-feedstock-rutile-slag` (medium, 0 makers)
      - **L4 Titanium sponge (Kroll process) and TiCl4** `titanium-sponge` (high, 7 makers)
        - **L5 Chlorine** `chlorine` (medium, 0 makers)
        - **L5 Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells** `kroll-reactors-distillation` (medium, 2 makers)
          - **L6 Stainless/alloy steel plate for retorts and liners** `kroll-vessel-alloy-steel` (medium, 0 makers)
        - **L5 Metal-grade TiCl4 (chlorination of rutile or slag, purification)** `ticl4-chlorination-feedstock` (medium, 6 makers)
          - **L6 Chlorine and calcined petroleum coke** `chlorine-petroleum-coke` (medium, 0 makers)
          - **L6 Fluidised-bed chlorinators and corrosion-resistant distillation/scrubber equipment** `fluidised-bed-chlorinators` (medium, 0 makers)
        - **L5 Natural and synthetic rutile and titanium slag** `rutile-titanium-slag` (medium, 0 makers)
        - **L5 Primary magnesium metal (reductant for Kroll)** `magnesium-metal` (medium, 7 makers)
          - **L6 Calcined dolomite** `calcined-dolomite` (medium, 0 makers)
          - **L6 Carnallite or MgCl2 brine** `magnesium-chloride-brine` (medium, 0 makers)
          - **L6 Ferrosilicon 75%** `ferrosilicon` (medium, 0 makers)
          - **L6 Pidgeon retorts and electrolytic cells** `pidgeon-retort-furnaces` (medium, 0 makers)
      - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers)
        - **L5 Arc control and process-monitoring software (drip-short, melt-rate control)** `furnace-controls-software-var` (low, 4 makers)
          - **L5 High-current DC power supplies and controls for VAR/ESR arcs** `high-current-dc-power-supplies` (low, 6 makers)
            - **L6 High-current IGBT and SiC MOSFET power modules** `sic-igbt-power-modules` (medium, 0 makers)
            - **L6 Rectifier/induction power supply expertise (shared)** `mf-induction-power-supplies` (medium, 0 makers)
        - **L5 Heavy fabricated chambers and cranes for 20 t ingot furnaces** `large-fabricated-vessels-melt` (low, 5 makers)
          - **L6 Heavy carbon and stainless steel plate** `stainless-carbon-steel-plate` (medium, 0 makers)
          - **L6 Heavy overhead cranes (50 t+) for ingot handling** `heavy-overhead-cranes` (medium, 0 makers)
          - **L6 Heavy plate pressure-vessel fabrication and leak-tight welding** `heavy-plate-vessel-fabrication` (medium, 0 makers)
        - **L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces** `vacuum-pumping-systems-melt` (low, 4 makers)
          - **L6 Precision cast iron housings and machined lobe rotors for Roots and screw pumps** `pump-rotor-housing-castings` (medium, 0 makers)
          - **L6 Precision rotor profile grinding and balancing machines** `rotor-grinding-machines` (medium, 0 makers)
          - **L6 Vacuum pump oils and PFPE fluids** `vacuum-pump-fluids` (medium, 0 makers)
        - **L5 High-current DC power supplies and controls for VAR/ESR arcs** `high-current-dc-power-supplies` (low, 6 makers) (seen above)
        - **L5 Water-cooled copper crucibles, stingers and electron guns** `copper-crucibles-electrodes` (low, 6 makers)
          - **L6 High-voltage power supplies and electron-gun cathodes** `high-voltage-power-supplies-eb` (medium, 0 makers)
          - **L6 Oxygen-free copper and CuCrZr alloy plate, forgings and tube** `ofhc-copper-cucrzr` (medium, 0 makers)
    - **L3 Five-axis blisk milling, ECM and inspection equipment** `five-axis-machining-blisk` (medium, 0 makers)
    - **L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy)** `superalloy-melt-stock` (high, 10 makers)
      - **L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten** `sx-alloy-elements` (high, 10 makers)
        - **L4 Cobalt (superalloy grade)** `cobalt` (medium, 0 makers)
        - **L4 Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction)** `hafnium-zirconium-separation` (high, 6 makers)
          - **L5 Nuclear-grade zirconium (Zr/Hf separation volume driver)** `zirconium-nuclear-cladding-demand` (high, 0 makers)
          - **L5 Zircon sand / zirconium oxychloride feedstock** `zircon-sand` (medium, 0 makers)
        - **L4 Nickel class 1 (pellet, briquette, rounds)** `nickel-class1` (medium, 0 makers)
        - **L4 Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners** `rhenium-hafnium-refining-equipment` (low, 10 makers)
          - **L5 Hydrometallurgy and solvent-extraction plant engineering** `solvent-extraction-plant-engineering` (medium, 0 makers)
          - **L5 Molybdenite concentrate roaster off-gas (rhenium feedstock)** `molybdenite-concentrate-roaster-gas` (medium, 0 makers)
          - **L5 Nuclear-grade zirconium feed (hafnium source)** `zirconium-hafnium-nuclear-zirconium-feed` (medium, 0 makers)
          - **L5 Strong-base ion-exchange resins** `ion-exchange-resins` (medium, 0 makers)
          - **L5 Vacuum, hydrogen and electron-beam furnaces** `vacuum-hydrogen-furnaces` (medium, 0 makers)
        - **L4 Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate)** `rhenium-moly-roaster-recovery` (high, 6 makers)
          - **L5 Ion-exchange resins and scrubbing equipment for rhenium capture** `rhenium-recovery-ion-exchange-resin` (medium, 0 makers)
          - **L5 Molybdenite concentrate from copper-moly mines** `molybdenite-concentrate` (medium, 0 makers)
        - **L4 Tantalum metal (superalloy grade)** `tantalum` (medium, 0 makers)
        - **L4 Tungsten (APT, metal powder)** `tungsten` (medium, 0 makers)
        - **L4 Vacuum-grade chromium metal** `chromium-metal-vacuum-grade` (medium, 0 makers)
      - **L4 Cobalt, tantalum, tungsten and Class 1 nickel (superalloy grade)** `cobalt-superalloy` (medium, 0 makers)
      - **L4 Hafnium** `hafnium` (medium, 0 makers)
      - **L4 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (medium, 1 makers)
      - **L4 Superalloy revert and scrap (returned foundry scrap, machining turnings)** `superalloy-scrap-revert` (medium, 7 makers)
        - **L5 Nickel, cobalt, rhenium primary metals** `nickel-cobalt-feed` (medium, 0 makers)
        - **L5 Vacuum induction melting furnaces** `vim-furnaces` (medium, 0 makers)
      - **L4 VIM crucible and ceramic refractory liners** `vim-crucibles-refractories` (medium, 16 makers)
        - **L5 Isostatic presses and high-temperature kilns for oxide ceramics** `isostatic-presses-kilns-ceramics` (medium, 0 makers)
      - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers) (seen above)
    - **L4 Heavy closed-die, isothermal presses and ring mills** `forging-presses` (high, 5 makers) (seen above)
    - **L5 Isothermal forging dies (TZM molybdenum and nickel alloy)** `isothermal-dies-tzm` (medium, 3 makers) (seen above)
  - **L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements)** `main-shaft-bearings` (medium, 7 makers)
    - **L3 Vacuum-melted bearing steels and silicon nitride balls** `bearing-steels-si3n4` (medium, 8 makers)
      - **L4 High-purity silicon nitride powder** `si3n4-powder` (medium, 5 makers)
        - **L5 High-purity silicon metal powder** `silicon-metal-powder` (medium, 0 makers)
        - **L5 High-temperature nitriding and milling equipment** `nitriding-furnaces` (medium, 0 makers)
        - **L5 Silicon tetrachloride and ammonia** `sicl4-ammonia` (medium, 0 makers)
      - **L4 Hot isostatic presses and gas-pressure sintering furnaces for ceramics** `hip-gps-ceramic-sintering` (low, 5 makers)
        - **L5 Graphite heaters, insulation and high-pressure vessel steel forgings** `graphite-heating-elements-insulation` (medium, 0 makers)
        - **L5 High-pressure argon and nitrogen compressors** `high-pressure-gas-compressors` (medium, 0 makers)
      - **L4 Molybdenum, vanadium, chromium and nickel alloying elements** `bearing-steel-alloying` (medium, 0 makers)
      - **L4 Vacuum induction and vacuum arc remelt furnaces (shared with superalloys)** `vim-var-furnaces-bearing` (medium, 8 makers)
        - **L5 Graphite hot-zone parts** `furnace-hot-zone-graphite-heaters` (medium, 0 makers)
        - **L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace controls** `large-vacuum-chambers-controls` (medium, 0 makers)
    - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers) (seen above)
  - **L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** `rotating-disks-llp` (high, 7 makers)
    - **L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts** `titanium-mill-products` (high, 8 makers) (seen above)
    - **L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy)** `superalloy-melt-stock` (high, 10 makers) (seen above)
    - **L3 Powder-metal superalloy (gas-atomized nickel powder for disks)** `pm-superalloy-powder` (high, 9 makers)
      - **L4 Heavy closed-die, isothermal presses and ring mills** `forging-presses` (high, 5 makers) (seen above)
      - **L4 High-purity argon (and helium) atomizing gas** `argon-high-purity` (medium, 0 makers)
      - **L4 Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder** `hip-and-extrusion-equipment` (medium, 6 makers)
        - **L5 HIP toll processing services (Bodycote, Wallwork, Kittyhawk, ITS, OWL)** `hip-services` (medium, 0 makers)
        - **L5 Heavy extrusion and forging presses** `forging-presses-ring-mills` (medium, 1 makers)
        - **L5 Large pressure-vessel forgings and wire winding for HIP vessels** `high-pressure-vessels-forgings` (medium, 0 makers)
        - **L5 Molybdenum or graphite hot zones, argon compressors and controls for HIP** `hip-furnace-heating-elements` (medium, 0 makers)
      - **L4 Powder sieving, classification and inclusion-detection (clean-room handling, X-ray, electron-beam sampling)** `powder-screening-inspection` (medium, 4 makers)
        - **L5 Electron-beam button melting and metallography labs and SEM analysis** `electron-beam-melting-sampling` (medium, 0 makers)
        - **L5 Industrial X-ray and CT inspection systems for powder, cans and billet** `powder-ct-xray-inspection` (medium, 0 makers)
        - **L5 Industrial ultrasonic and vibratory sieving machines (Russell Finex, Retsch, Sweco, Haver, Kason)** `ultrasonic-sieving-machines` (medium, 0 makers)
      - **L4 VIM remelt feedstock and master alloy for atomization** `superalloy-master-alloy` (medium, 0 makers)
      - **L4 Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers** `vigaeiga-atomizers` (high, 7 makers)
        - **L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces** `vacuum-pumping-systems-melt` (low, 4 makers) (seen above)
        - **L5 High-purity argon gas** `argon-gas` (medium, 0 makers)
        - **L5 Melt crucibles, tundish and nozzle ceramics** `induction-melting-crucibles-refractories` (medium, 0 makers)
    - **L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten** `sx-alloy-elements` (high, 10 makers) (seen above)
    - **L4 Heavy closed-die, isothermal presses and ring mills** `forging-presses` (high, 5 makers) (seen above)
    - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers) (seen above)
- **L1 Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts** `engine-aftermarket-mro` (high, 6 makers)
  - **L2 Large-engine test cells (GE90-rated, over 100,000 lbf)** `engine-test-cells` (low, 3 makers)
    - **L3 Acoustic silencers and inlet/exhaust ducting for engine test cells** `acoustic-silencers-test-cell` (medium, 0 makers)
    - **L3 Thrust measurement load cells and engine data acquisition systems** `thrust-load-cells-data-acquisition` (medium, 0 makers)
  - **L2 Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection** `repair-equipment` (low, 21 makers)
    - **L3 High-power fibre and diode lasers (laser cladding sources)** `high-power-fibre-lasers` (medium, 0 makers)
    - **L3 Industrial robots and 5-axis CNC for repair cells** `industrial-robots-cnc` (medium, 0 makers)
    - **L3 Repair-cell integrators and OEM-approved process licences (Liburdi, Chromalloy, Sulzer)** `repair-cell-integrators` (medium, 0 makers)
    - **L3 Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys)** `thermal-spray-powders` (medium, 0 makers)
    - **L3 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** `vacuum-furnace-hot-zones` (medium, 0 makers)
    - **L3 X-ray tubes and flat-panel detectors for industrial CT** `industrial-ct-xray-sources` (medium, 0 makers)
  - **L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings)** `sx-turbine-blades-aero` (high, 11 makers)
    - **L3 Ceramic cores and investment shell systems for blade casting** `ceramic-cores-aero` (high, 9 makers)
      - **L4 CT and optical inspection of cores and castings** `ct-inspection-cores` (low, 5 makers)
        - **L5 Industrial X-ray tubes and flat-panel detectors** `xray-tubes-detectors` (medium, 0 makers)
      - **L4 Calcined zircon flour and sand for shells and cores** `zircon-flour-aero` (low, 9 makers)
        - **L5 Calcining kilns, micronizing mills and classifiers for zircon flour** `zircon-calcining-milling-equipment` (medium, 0 makers)
        - **L5 Zircon-bearing heavy mineral sands concentrate and primary zircon** `heavy-mineral-sands-zircon-concentrate` (medium, 0 makers)
      - **L4 Ceramic stereolithography and additive core printers** `core-am-printers` (low, 6 makers)
        - **L4 Calcined zircon flour and sand for shells and cores** `zircon-flour-aero` (low, 9 makers) (seen above)
        - **L5 Debinding and high-temperature sintering furnaces** `debinding-sintering-furnaces` (medium, 0 makers)
        - **L5 Photocurable ceramic slurry (silica/alumina/zircon in resin)** `photocurable-ceramic-slurry` (medium, 0 makers)
      - [note kept private]
        - **L5 Ion-exchange and ultrafiltration concentration equipment** `silica-sol-reactors-ultrafiltration` (medium, 0 makers)
        - **L5 Silicon tetrachloride or silicon metal with ethanol for ethyl silicate** `ethanol-tetraethyl-silicate` (medium, 0 makers)
        - **L5 Sodium silicate (water glass) and silica sand** `sodium-silicate` (medium, 0 makers)
      - **L4 Fused silica, cristobalite and alumina flours and grains** `fused-silica-alumina-flours` (low, 3 makers)
        - **L5 Electric arc fusion furnaces, mills and classifiers** `fused-silica-melting-furnaces` (medium, 0 makers)
        - **L5 High-purity quartz sand and lump** `high-purity-quartz-sand` (medium, 0 makers)
      - **L4 Investment casting waxes and core binders** `investment-wax-binders` (low, 8 makers)
        - **L5 Paraffin, microcrystalline and Fischer-Tropsch wax base stocks** `paraffin-microcrystalline-wax` (medium, 0 makers)
        - **L5 Wax fillers and resins (polystyrene, terephthalic acid, hydrocarbon resins, carnauba)** `wax-fillers-resins` (medium, 0 makers)
        - **L5 Wax injection presses and pattern-assembly equipment** `wax-injection-presses` (medium, 0 makers)
      - **L4 Precision ceramic core injection dies, presses and firing/leach equipment** `core-injection-tooling` (low, 9 makers)
        - **L5 5-axis milling, wire/sinker EDM and jig grinders for micron die making** `tool-steel-edm-5axis-machines` (medium, 0 makers)
        - **L5 High-temperature firing kilns and caustic leach autoclaves** `core-firing-kilns-autoclaves` (medium, 0 makers)
        - **L5 Hot-work tool steel blocks for dies** `tool-steel-h13` (medium, 0 makers)
    - **L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy)** `superalloy-melt-stock` (high, 10 makers) (seen above)
    - **L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten** `sx-alloy-elements` (high, 10 makers) (seen above)
    - **L3 Thermal barrier, bond and environmental barrier coatings** `tbc-bond-coatings-aero` (high, 9 makers) (seen above)
    - **L4 EB-PVD and thermal spray coating equipment** `coating-equipment-aero` (medium, 6 makers) (seen above)
    - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers) (seen above)
  - **L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** `rotating-disks-llp` (high, 7 makers) (seen above)
  - **L3 Thermal barrier, bond and environmental barrier coatings** `tbc-bond-coatings-aero` (high, 9 makers) (seen above)
- **L1 Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators)** `mod-controls-fuel` (medium, 17 makers)
  - **L2 Environmental test chambers and automated test equipment for FADEC/valves** `avionics-test-equipment` (medium, 0 makers)
  - **L2 Fuel pumps, metering units, actuators and engine sensors** `fuel-control-sensors` (medium, 11 makers)
    - **L3 Precision grinding, lapping and honing machines and flow test benches** `precision-grinding-lapping-machines` (medium, 0 makers)
    - **L3 Precision machined hardened steel and aluminium pump and valve bodies, spools and sleeves** `precision-machined-steel-alloy-housings` (medium, 0 makers)
    - **L3 Silicon and strain-gauge sensing elements, thermocouples and RTDs** `strain-gauge-pressure-sensing-elements` (medium, 0 makers)
  - **L2 High-reliability engine-control electronics (microcontrollers, ASICs, PCBs, connectors)** `hirel-electronics-controls` (medium, 0 makers)
  - **L2 Precision grinding, honing and lapping machines and coordinate measuring machines** `precision-grinding-lapping-equipment` (medium, 0 makers)
  - **L2 Precision-ground pump and servo-valve parts (hardened steel, bearings, tungsten carbide)** `precision-gear-pump-servo-parts` (medium, 0 makers)
  - **L2 Samarium-cobalt magnets for torque motors and resolvers** `smco-magnets-torque-motors` (medium, 0 makers)
  - **L2 Thermocouple alloys and silicon/SOI pressure sensing elements** `sensor-alloys-sensing-elements` (medium, 0 makers)
- **L1 Fan module (fan blades, fan case, fan frame)** `mod-fan` (medium, 4 makers)
  - **L2 Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges)** `composite-fan-blades` (high, 9 makers)
    - **L3 Aerospace carbon fibre and epoxy prepreg** `carbon-fibre-prepreg` (high, 10 makers)
      - **L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile)** `pan-acrylonitrile-precursor` (medium, 5 makers)
        - **L4 Acrylonitrile monomer (from propylene and ammonia)** `acrylonitrile-monomer` (medium, 0 makers)
      - **L4 Aerospace epoxy resins, toughening agents and curing agents** `aerospace-epoxy-resin-systems` (medium, 15 makers)
        - **L5 Aromatic amine hardeners (DDS, DDM-type) and thermoplastic/core-shell tougheners** `aromatic-amine-curing-agents` (medium, 0 makers)
        - **L5 Batch reactors, hot-melt filming and prepreg impregnation lines** `epoxy-resin-reactors-hot-melt-film-lines` (medium, 0 makers)
        - **L5 Epichlorohydrin, bisphenol A and phenol/aniline feedstocks** `epichlorohydrin-bisphenol-a` (medium, 0 makers)
      - **L4 Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines** `carbon-fibre-furnaces-oxidation-ovens` (medium, 5 makers)
        - **L5 Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers)** `high-purity-graphite-furnace-hot-zones` (medium, 0 makers)
      - **L4 PAN precursor fibre and acrylonitrile (from propylene and ammonia)** `pan-precursor-acrylonitrile` (medium, 15 makers)
        - **L5 Spinning solvents (DMSO, DMAc, DMF, zinc chloride, sodium thiocyanate), comonomers (itaconic acid, methyl acrylate) and spin finish** `pan-spinning-solvents-comonomers` (medium, 0 makers)
      - **L4 Propylene and ammonia** `propylene-ammonia-feedstock` (medium, 0 makers)
    - **L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts** `titanium-mill-products` (high, 8 makers) (seen above)
    - **L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile)** `pan-acrylonitrile-precursor` (medium, 5 makers) (seen above)
    - **L3 Toughened epoxy matrix resin (RTM and prepreg grade)** `toughened-epoxy-rtm-resin` (medium, 7 makers)
      - **L4 Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners** `epoxy-base-resins-amine-hardeners` (medium, 0 makers)
      - **L4 Toughening modifiers (core-shell rubber, thermoplastic particles)** `resin-tougheners` (medium, 0 makers)
      - **L5 Aerospace autoclaves and cure ovens** `composite-autoclaves` (low, 9 makers)
        - **L6 Autoclave controls, PLCs, thermocouples and vacuum pumps** `autoclave-controls-instrumentation` (medium, 0 makers)
        - **L6 Large pressure-vessel welding and ASME code fabrication shops** `pressure-vessel-fabrication` (medium, 0 makers)
        - **L6 Pressure-vessel steel plate, forgings and heads** `pressure-vessel-steel-plate` (medium, 0 makers)
      - **L5 Resin injection presses and precision steel moulds** `rtm-presses-moulds` (low, 9 makers)
        - **L6 Invar 36 and tool steel plate/bar for precision moulds** `invar-36-tooling-alloy` (medium, 0 makers)
        - **L6 Large 5-axis gantry machining centres for mould cutting** `large-5-axis-machining-centres` (medium, 0 makers)
    - **L4 3D weaving looms, resin transfer presses and autoclaves** `composite-tooling-looms` (low, 2 makers)
      - **L5 Aerospace autoclaves and cure ovens** `composite-autoclaves` (low, 9 makers) (seen above)
      - **L5 Jacquard heads and heavy-duty weaving loom builders** `jacquard-loom-builders` (low, 4 makers)
        - **L6 Custom machine shops and controls for building bespoke looms** `cnc-machine-shops-looms` (medium, 0 makers)
      - **L5 Resin injection presses and precision steel moulds** `rtm-presses-moulds` (low, 9 makers) (seen above)
  - **L2 Compressor blades, vanes, blisks and cases (titanium and nickel)** `compressor-airfoils-cases` (medium, 18 makers) (seen above)
  - **L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements)** `main-shaft-bearings` (medium, 7 makers) (seen above)
  - **L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** `rotating-disks-llp` (high, 7 makers) (seen above)
  - **L3 Aerospace carbon fibre and epoxy prepreg** `carbon-fibre-prepreg` (high, 10 makers) (seen above)
  - **L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts** `titanium-mill-products` (high, 8 makers) (seen above)
  - **L3 Toughened epoxy matrix resin (RTM and prepreg grade)** `toughened-epoxy-rtm-resin` (medium, 7 makers) (seen above)
  - **L4 3D weaving looms, resin transfer presses and autoclaves** `composite-tooling-looms` (low, 2 makers) (seen above)
- [note kept private]
  - **L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre** `cmc-components` (high, 7 makers) (seen above)
  - **L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements)** `main-shaft-bearings` (medium, 7 makers) (seen above)
  - **L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings)** `sx-turbine-blades-aero` (high, 11 makers) (seen above)
  - **L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** `rotating-disks-llp` (high, 7 makers) (seen above)
  - **L3 Ceramic cores and investment shell systems for blade casting** `ceramic-cores-aero` (high, 9 makers) (seen above)
  - **L3 Thermal barrier, bond and environmental barrier coatings** `tbc-bond-coatings-aero` (high, 9 makers) (seen above)
  - **L4 Ceramic stereolithography and additive core printers** `core-am-printers` (low, 6 makers) (seen above)
  - **L4 EB-PVD and thermal spray coating equipment** `coating-equipment-aero` (medium, 6 makers) (seen above)
  - **L4 Rhenium (metal pellets, ammonium perrhenate)** `rhenium` (medium, 1 makers) (seen above)
  - **L4 VIM remelt feedstock and master alloy for atomization** `superalloy-master-alloy` (medium, 0 makers) (seen above)
  - **L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** `vim-var-esr-furnaces` (high, 7 makers) (seen above)
- **L1 Low-pressure turbine module** `mod-lpt` (medium, 8 makers)
  - **L2 Electron beam melting (EBM) printers** `ebm-printers-tial` (medium, 0 makers)
  - **L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements)** `main-shaft-bearings` (medium, 7 makers) (seen above)
  - **L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings)** `sx-turbine-blades-aero` (high, 11 makers) (seen above)
  - **L2 Titanium aluminide (TiAl) powder and billet** `titanium-aluminide-powder-billet` (medium, 0 makers)
  - **L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** `rotating-disks-llp` (high, 7 makers) (seen above)
  - **L4 Heavy closed-die, isothermal presses and ring mills** `forging-presses` (high, 5 makers) (seen above)

## How it fits together

[note kept private]

### Bottlenecks

- `sx-turbine-blades-aero`: This is the tightest layer. Casters are few (Howmet, PCC, Doncasters, CPP, Chromalloy), and each part needs engine-maker qualification. Doncasters' Q3 2026 revenue is up 39% (reported from its 10-Q). GE agreed to buy CPP, which suggests casting capacity is scarce. Howmet's claim that 2031 industrial capacity is sold out comes from trade press, so most of this is unverified. [hypothesis]
- `sx-alloy-elements`: Rhenium and hafnium are tens of tonnes a year as by-products of copper-moly and nuclear zirconium, so supply cannot follow jet-engine or power-turbine demand. RTX, Berkshire/PCC and GE Vernova say in their 10-Ks that these inputs come from few or foreign sources (verified), but the price spikes come from secondary sources. [hypothesis]
- `superalloy-melt-stock`: Aerospace-approved vacuum melt capacity lags demand. ATI's fifth VIM furnace (second half of 2027) and Carpenter's added ~9,000 t (about early fiscal 2028) are company plans, with ATI's new capacity said to be about 80% contracted before start-up. Approvals add 1 to 3 years on top. [management_projection]
- `sic-fibre`: Aerospace SiC fibre has only two known qualified sources, NGS Advanced Fibers in Japan and GE's Huntsville plant, and the polymer recipe is closely held. No shortage statement was found. The concern is a single-point dependency as CMC use grows. [hypothesis]
- `tbc-bond-coatings-aero`: Yttrium and ytterbium for thermal barrier and environmental barrier coatings depend on Chinese separation under export licensing. SEC filings confirm the controls (verified). Reports that coating buyers paused production for lack of yttrium come from Reuters via the research and are unverified. [hypothesis]
- [note kept private]
- `titanium-sponge`: Howmet's and ATI's 10-Ks state dependence on limited or sole-source titanium sponge, sourced from Japan, Kazakhstan, Saudi Arabia and China. The US has had no sponge since 2020 (per IperionX's 20-F). Near-term prices have softened, so the constraint is qualification time rather than a current shortage. [verified]
- `composite-fan-blades`: Albany is the sole LEAP fan blade and case supplier under a cost-plus-fee contract, per its 10-Q. Supply is single-sourced at the part level. Hexcel is restarting idle fibre lines for 2027 rate increases (hypothesis). [verified]
- `cvi-furnaces-cmc`: Production CVI furnaces are custom and slow, and one small listed vendor, CVD Equipment, is the only confirmed seller. Its 10-K shows at least five systems ordered by one unnamed aerospace customer in 2022 to 2024. Its backlog fell to about $6.6M, so the constraint is process know-how rather than furnace orders today. [verified]

## Connections to other chains

- **Fan module (fan blades, fan case, fan frame)** (`mod-fan`)
  - a shared input: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Fan disks and cases draw on titanium and superalloy forging and ring-rolling capacity also used for power turbine rings.
- **Compressor module (booster and high-pressure compressor)** (`mod-compressor`)
  - the same product: Compressor blades and vanes in gas-turbines (`compressor-airfoils`) [hypothesis, research]. LM6000 uses the CF6-80C2 compressor design; same blade/vane and blisk machining base.
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Jet-engine discs, rings and compressor parts use the same presses and ring mills; the same forgemasters serve both and compete for press time.
  - one is made from the other: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. The CF6-80C2 compressor family became the LM6000 core.
- **Combustor module (liner, fuel nozzles, dome)** (`mod-combustor`)
  - the same product: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Aero-engine combustor module (liner, nozzles, dome) is the same kind of part and uses the same sheet alloys and brazing; aeroderivative turbines share this supply base.
  - a shared input: Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) in gas-turbines (`combustor-sheet-alloys`) [hypothesis, research]. Hastelloy X, Haynes 230 and similar sheet feed both combustor types.
- **High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds)** (`mod-hpt`)
  - a shared input: Ceramic cores and investment shell systems in gas-turbines (`ceramic-cores-shell`) [hypothesis, research]. Ceramic cores and shells for blades are shared.
  - one is made from the other: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. LM6000 is built on the CF6-80C2 core and LM9000 on the GE90 (task brief). Core, turbine design and supply base carry over.
  - competing uses: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [verified, research]. Jet engine and power turbine blades and vanes are cast in the same foundries (Howmet, PCC, Doncasters), so data center turbine demand and engine demand draw on the same furnaces and cores.
  - the same product: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. Same castings, same foundries (Howmet, PCC, DPC, CPP, Chromalloy) serve jet engines and power turbines; they compete for scarce casting capacity.
  - a shared input: Load gearboxes and high-speed precision reduction gearing in gas-turbines (`precision-gearing`) [hypothesis, research]. Aero engine gearboxes and turbine gear sets draw on the same carburizing-grade forged gear steel and precision grinding capacity; weak link, hypothesis.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Rhenium alloying for SX blades is shared.
  - shared equipment: Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) in gas-turbines (`thermal-spray-equipment`) [hypothesis, research]. Aero-engine HPT blades and vanes are coated on the same APS/LPPS/EB-PVD lines and by the same shops (Chromalloy, Curtiss-Wright, Howmet, Praxair).
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. DS/SX casting furnaces by ALD, Retech, Consarc, Centorr serve both.
- **Low-pressure turbine module** (`mod-lpt`)
  - the same makers: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. LM6000/LM9000 aeroderivatives share CF6/GE90 core and LPT designs; Howmet/PCC/Doncasters/Azad make airfoils for both.
  - competing uses: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Land-based turbine disks and rotor forgings compete for superalloy melt and forge capacity.
  - shared equipment: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Vacuum investment-casting furnaces and core tooling are shared across aero LPT and industrial castings.
- **Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators)** (`mod-controls-fuel`)
  - the same makers: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Woodward supplies fuel systems to both jet engines and gas turbines.
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Weak link: heavy/rare-earth supply tightness (Sm, Dy) affects high-temperature magnets in actuators and sensors.
  - a shared input: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Torque motors, resolvers and speed sensors use rare-earth magnets (mainly samarium-cobalt for high temperature) competing for the same magnet supply chain.
  - the same makers: Valves, sensors and electronic expansion valves in cooling (`valves-controls`) [hypothesis, research]. Precision valves, pressure/temperature sensors and electronic controls overlap with data center cooling valves and sensors (Parker, Crane, AMETEK type makers); hypothesis.
- **Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts** (`engine-aftermarket-mro`)
  - competing uses: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. Used CF6/CFM56 engines and shop capacity are being diverted into power conversions (ProEnergy, FTAI Power)
  - the same makers: Hot-gas-path repair, refurbishment and rotor life extension shops in gas-turbines (`hot-gas-path-repair`) [hypothesis, research]. Chromalloy and OEM shops repair hot parts for jet and power turbines with the same coating and brazing processes.
  - competing uses: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Replacement life-limited disks compete with new-engine and power-turbine rotor forgings for the same forge and ring-mill capacity.
  - competing uses: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Spare and repair blades draw on the same casting capacity as new engines and power turbines.
  - a shared input: Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings in gas-turbines (`tbc-specialty-coatings`) [hypothesis, research]. Re-coating at overhaul uses the same thermal barrier and bond coat materials and applicators as power turbines.
- **Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings)** (`sx-turbine-blades-aero`)
  - competing uses: Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling in gas-turbines (`airfoil-machining`) [hypothesis, research]. Jet-engine single-crystal blades compete for the same EDM and laser drilling cells and operators at Howmet and PCC.
  - shared equipment: Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling in gas-turbines (`airfoil-machining`) [hypothesis, research]. Cooling-hole drilling and creep-feed grinding capacity is the same for aero and power airfoils (inference).
  - a shared input: Ceramic cores and investment shell systems in gas-turbines (`ceramic-cores-shell`) [hypothesis, research]. Ceramic cores and shells, largely captive to casters, plus Morgan/Certech and CoorsTek.
  - competing uses: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. Aeroderivative cores compete with commercial jet engines (LEAP, CF6, CFM56) for the same single-crystal blade and coating capacity
  - the same makers: Heavy-duty frame gas turbines (F/H class, simple and combined cycle) in gas-turbines (`gt-heavy-duty`) [hypothesis, research]. Howmet, PCC and Doncasters cast SX blades for both jet engines and frame turbines, so the two markets compete for foundry capacity.
  - a shared input: Hafnium in gas-turbines (`hafnium`) [hypothesis, research]. Hafnium alloying addition.
  - competing uses: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [verified, research]. Finished blades and vanes for IGT and aero share casting, coating and machining capacity.
  - the same product: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [verified, research]. Same casting process, same foundries (Howmet, PCC, Doncasters, CPP, Chromalloy) and same furnaces. Jet and IGT blades compete for the same scarce capacity.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Rhenium for 2nd/3rd-gen SX alloys is the same scarce by-product metal used in gas turbine blades.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [verified, research]. Both use VIM nickel superalloy remelt stock from Cannon-Muskegon, ATI, Doncasters, Carpenter, PTC.
  - competing uses: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Same single-crystal and directionally solidified nickel castings from the same foundries (Howmet, PCC, Doncasters). Jet and data-center turbine orders draw on the same furnaces and cores. Howmet's sold-out 2031 industrial capacity is a CEO statement relayed by trade press.
  - the same product: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [verified, research]. The same foundries cast jet-engine and industrial SX/DS blades; aero engines compete for Howmet, PCC and CPP furnace time.
  - a shared input: Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings in gas-turbines (`tbc-specialty-coatings`) [hypothesis, research]. Same bond and thermal barrier coatings and coating service shops (Praxair Surface/Linde AMT, Oerlikon Metco, Chromalloy, Sulzer).
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. SX casting furnaces are the same equipment for aero and power blades.
- **Ceramic matrix composite (CMC) hot-section parts and SiC fibre** (`cmc-components`)
  - shared equipment: CVD SiC coating furnaces and graphite purification/graphitization furnaces in optical (`cvd-sic-coating-furnaces`) [hypothesis, research]. CVI is a close relative of CVD. High-temperature graphite vacuum CVD/CVI furnaces and their builders (for example CVD Equipment Corp) serve both CMC and CVD-SiC coating or pBN deposition.
  - a shared input: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. CVI furnaces use high-purity graphite heaters, insulation and tooling, which compete with the same graphite supply used in CVD furnaces for other markets.
  - a shared input: Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor in optical (`methyltrichlorosilane-mts`) [hypothesis, research]. Methyltrichlorosilane is the precursor for SiC deposition, and could also be used for CVI SiC matrix. Whether current CMC makers use it is unconfirmed.
  - the same product: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. Same CMC parts; aero-engine programmes take the capacity first.
  - one is made from the other: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. CMC is the substitute for metal airfoils in the hottest stages.
  - a shared input: Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings in gas-turbines (`tbc-specialty-coatings`) [hypothesis, research]. CMC parts need an environmental barrier coating, a ceramic coating related to thermal barrier coating, and use the same coating houses and plasma-spray equipment.
  - a shared input: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. Rare-earth oxides (yttrium, ytterbium) are used in barrier coatings for CMC and in YSZ thermal barrier coatings on metal blades.
- **Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings** (`rotating-disks-llp`)
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Same heavy press and ring mill vendors and capacity.
  - competing uses: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. Core discs and shafts are the same powder-metal and wrought superalloy forgings used in jet engines
  - the same makers: Heavy-duty frame gas turbines (F/H class, simple and combined cycle) in gas-turbines (`gt-heavy-duty`) [hypothesis, research]. Large disc and rotor forgings come from the same forgemasters that serve jet engines.
  - shared equipment: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. HIP is used to consolidate powder-metal disk preforms.
  - competing uses: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Disk and rotor forgings compete for the same melt, press and ring-mill capacity.
  - the same makers: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Same forgemasters (ATI, PCC Wyman-Gordon, Aubert & Duval, JSW, Howmet) serve jet-engine discs and compete for the same ingot and press time.
  - competing uses: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [verified, research]. Power turbine discs and wheels come from the same forges (ATI, PCC Wyman-Gordon, Aubert & Duval, JSW).
  - the same product: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. Land-based gas turbine rotor wheels, discs and shafts are the same class of forgings from the same forgers.
  - the same makers: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. Jet-engine disc forgings come from the same houses (PCC Wyman-Gordon, ATI, Howmet, Aubert & Duval, JSW, SIFCO) and compete for the same ingot and press capacity.
  - shared equipment: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [verified, research]. Same ring mills (Howmet, Carlton).
  - the same makers: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Same superalloy forging houses (Howmet, PCC, ATI, Hangyu) and ring mills serve jet-engine disks and cases. Gas turbines compete for the same capacity.
  - competing uses: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Jet engine disc forgings consume the same wrought VIM/VAR ingot capacity.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Same VIM remelt ingot supply feeds disks and power turbine parts.
- **Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges)** (`composite-fan-blades`)
  - a shared input: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Carbon-fibre carbonisation and graphitisation furnaces rely on high-purity graphite and carbon-felt parts, so fibre makers draw on the same graphite suppliers (Toyo Tanso, SGL Carbon, Mersen) as semiconductor crystal and CVD furnaces. This is inferred, not sourced.
  - the same makers: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. GE Aerospace and Safran develop both composite fan parts and ceramic-matrix-composite hot-section parts, and compete for the same composites engineering base and OEM qualification staff. GE Vernova's aeroderivatives (LM6000 from CF6-80, LM9000 from GE90) run on the same engine families but use no composite fan.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Epoxy resin and hardener bases overlap with aerospace prepreg and RTM resin, though the grades differ.
  - shared equipment: Condenser-core winding machines, vacuum impregnation and curing autoclaves in electrical-distribution (`vacuum-impregnation-curing-equipment`) [hypothesis, research]. Autoclaves and vacuum-impregnation or curing ovens are used in both transformer cores and aerospace composite cure. Aerospace autoclaves are far larger and tightly controlled. Weak link.
  - competing uses: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Carbon-fibre rotor sleeves for high-speed motors use the same fibre industry, at tiny volume next to aerospace.
  - a shared input: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. High-speed motor rotor sleeves for oil-free chillers also use carbon fibre; the same aerospace-grade fibre makers compete for it.
- **Main shaft bearings (aerospace bearing steels, ceramic rolling elements)** (`main-shaft-bearings`)
  - the same makers: Hydrodynamic bearings and sealing systems in gas-turbines (`bearings-seals`) [hypothesis, research]. Jet engines use rolling-element bearings, not hydrodynamic, so this is not the same product. Aeroderivative turbines and jet engines share brush and abradable seal makers such as Technetics and Chromalloy. Smiths Group and Schaeffler are also in the aero chain.
  - the same makers: High-speed permanent-magnet motors, magnetic bearings and drives for oil-free compressors in cooling (`mag-bearing-motors`) [hypothesis, research]. SKF is in magnetic bearings for chillers and is also an aerospace bearing maker (SKF is listed in the cooling chain).
  - the same makers: Mechanical seals, carbon/ceramic bearings in cooling (`mechanical-seals-bearings`) [hypothesis, research]. SKF (AB SKF) appears in the data center cooling chain; the same company is a major aerospace bearing maker. Bearing steel and ceramic ball makers compete with industrial and EV bearing demand.
  - competing uses: Direct-drive and medium-speed wind turbine generators in rare-earth-magnets (`wind-turbine-generators`) [hypothesis, research]. Large precision bearings; weak link, hypothesis.
- **Compressor blades, vanes, blisks and cases (titanium and nickel)** (`compressor-airfoils-cases`)
  - the same product: Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling in gas-turbines (`airfoil-machining`) [hypothesis, research]. Jet-engine compressor airfoils need the same milling/ECM finishing.
  - shared equipment: Casings, exhaust frames and structural rings in gas-turbines (`casings-frames`) [verified, research]. Rolled rings and casings use the same ring mills.
  - the same product: Compressor blades and vanes in gas-turbines (`compressor-airfoils`) [hypothesis, research]. Same forged compressor airfoils in jet engines; shared makers include Azad, Doncasters and PCC.
  - shared equipment: Compressor blades and vanes in gas-turbines (`compressor-airfoils`) [hypothesis, research]. Airfoil finish machining capacity is shared with the jet engine chain.
  - the same makers: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Titanium and nickel compressor cases and rings are made by the same ring rollers.
- **Fuel pumps, metering units, actuators and engine sensors** (`fuel-control-sensors`)
  - the same makers: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Woodward makes fuel metering and nozzles for both aero and industrial turbines.
  - the same makers: High-temperature thermocouples (W-Re, B/S-type) and pyrometers for mold and melt temperature in gas-turbines (`high-temp-thermocouples-pyrometers`) [hypothesis, research]. AMETEK appears in the jet engine chain as an engine-sensor maker and owns Land Instruments (pyrometers); node id not confirmed, so treat as maker-level link.
  - the same makers: Valves, sensors and electronic expansion valves in cooling (`valves-controls`) [hypothesis, research]. Parker Hannifin, Honeywell and Woodward make valves/sensors in both, different product lines.
- **Aerospace titanium: sponge, ingot and billet for fan and compressor parts** (`titanium-mill-products`)
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Heavy presses and ring mills are capacity that titanium aero parts and gas turbine wheels compete for.
  - competing uses: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Titanium and nickel forgings share the same forgers (ATI, PCC, Howmet) and presses. ATI's and Howmet's 10-Ks confirm sponge and sole-source dependence.
  - the same makers: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Same forging houses (ATI, PCC Wyman-Gordon, Aubert & Duval, Saarschmiede) press titanium engine disks and nickel/steel power-turbine rotors on the same heavy presses.
  - a shared input: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Titanium billet for titanium rings.
  - competing uses: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Titanium and superalloy remelt both draw on scarce vacuum arc remelt and forging capacity at ATI, PCC and Carpenter.
  - the same product: Titanium billet in gas-turbines (`titanium-mill-products`) [hypothesis, same_id]. Both chains have a node with the same node id (titanium-mill-products).
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Titanium VAR and cold-hearth furnaces come from the same few builders (Consarc, Retech, ALD, INTECO).
  - shared equipment: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. VAR furnaces (Consarc, Retech/SECO-WARWICK, INTECO) melt titanium, nickel and steel; the same few furnace makers serve all.
- **Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy)** (`superalloy-melt-stock`)
  - a shared input: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Superalloy-grade cobalt, tantalum and tungsten are shared elements between both chains.
  - a shared input: Hafnium in gas-turbines (`hafnium`) [hypothesis, research]. Hafnium is an alloying element in DS/SX castings; ATI also makes hafnium.
  - a shared input: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. Same VIM master alloy and revert stock.
  - a shared input: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Alloy 718/706 VIM/ESR/VAR ingots.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Rhenium goes into second and third generation single-crystal alloys for both jet and power turbine blades.
  - a shared input: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. Alloy 718/706 VIM/VAR/ESR ingot is the same stock jet engines need.
  - a shared input: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Rings are rolled from VIM/VAR/ESR superalloy billet, the same scarce feedstock.
  - the same product: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [verified, research]. The same VIM remelt ingot feeds jet engine and industrial gas turbine blade castings; one set of vacuum furnaces serves both.
  - the same product: Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) in gas-turbines (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
  - competing uses: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Data center gas turbine demand (GE Vernova LM6000/LM9000 and heavy frames) and jet engine ramp compete for the same aerospace-approved melt capacity, cast shops and trace-controlled stock.
  - a shared input: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Same master alloy and remelt stock.
  - shared equipment: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. Same vacuum induction, arc and electroslag furnace makers (Consarc/Inductotherm, ALD, Retech/SECO-WARWICK, Centorr) supply melters for both chains.
  - shared equipment: Premium ESR/vacuum-degassed H13 hot-work die steel blocks in cooling (`h13-esr-die-steel`) [hypothesis, research]. ESR/VAR remelting furnaces and Carpenter are shared with die steel.
  - a shared input: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Inconel sleeve stock comes from the nickel superalloy supply chain.
  - the same product: Inconel 718/625 bar and tube in cooling (`superalloy-melt-stock`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-melt-stock).
- **Powder-metal superalloy (gas-atomized nickel powder for disks)** (`pm-superalloy-powder`)
  - a shared input: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Cobalt and other alloying elements for disk alloys also feed turbine superalloys.
  - competing uses: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Isothermal and heavy closed-die forging presses and ring mills used for powder disks are the same scarce equipment base that aeroderivative and heavy-duty turbine wheels and shafts need.
  - shared equipment: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Hot isostatic pressing consolidates powder-metal disk preforms.
  - the same makers: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Land-based gas turbine rotor wheels and discs come from the same forging houses (PCC Wyman-Gordon, ATI, Aubert & Duval) that consume disk powder and VIM ingot.
  - one is made from the other: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Powder disc alloy is atomized from clean VIM melts using the same furnace time.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Powder is atomized from the same VIM-melted superalloy master-alloy/remelt stock that land-based turbines use for cast and wrought parts, so both draw on nickel, cobalt, tantalum and tungsten supply.
  - a shared input: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. Tantalum and tungsten go into disk and blade superalloys in both aero and land turbines.
- **Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten** (`sx-alloy-elements`)
  - competing uses: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. Aerospace superalloys draw on the same limited Western supply of chromium metal.
  - the same product: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. Same vacuum-grade chromium.
  - the same product: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Same superalloy-grade cobalt.
  - competing uses: Hafnium in gas-turbines (`hafnium`) [verified, research]. Hafnium for blade alloys competes with nuclear control rods and chip precursors; GE Vernova 10-K names hafnium as a few-source input.
  - the same product: Hafnium in gas-turbines (`hafnium`) [verified, research]. Same hafnium. GE Vernova's 10-K names cobalt and hafnium as single or few-supplier inputs.
  - a shared input: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. The same rhenium, hafnium, cobalt, tantalum and tungsten feed superalloy for both.
  - the same product: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Same rhenium for single-crystal blades in jet and power turbines, competing for a few tens of tonnes a year. Price rises come from secondary sources.
  - one is made from the other: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. These elements are melted into master alloy by the same melters (ATI, PCC, Carpenter, Haynes).
  - one is made from the other: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Single-crystal and DS castings for turbines use the same alloys.
  - the same product: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. Same tantalum.
  - a shared input: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [verified, research]. Tantalum is one of the superalloy elements listed there.
  - the same product: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, research]. Same tungsten.
  - competing uses: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr in electrical-distribution (`cr-powder`) [hypothesis, research]. High-purity chromium also goes to CuCr vacuum-interrupter contacts.
  - competing uses: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. SmCo magnets and superalloys both consume cobalt, and DRC export quotas affect both.
- **Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface** (`sic-fibre`)
  - a shared input: Electronic-grade BCl3 and NH3 precursors in optical (`bcl3-boron-halide-nh3-gases`) [hypothesis, research]. The boron nitride fibre interface layer is deposited from boron halide plus ammonia, as for pBN crucibles.
  - shared equipment: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. CVD and CVI furnace builders (CVD Equipment, Centorr, Acme-type) serve both CMC and pBN/SiC coating.
  - competing uses: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Fibre firing and CVI furnaces need isostatic graphite hot zones, a supply also used for crystal growth and CVD furnaces.
  - a shared input: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. High-temperature fibre firing and CVI furnaces need isostatic graphite hot zones; graphite makers (Toyo Tanso, Mersen, SGL) compete across chains.
  - a shared input: Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor in optical (`methyltrichlorosilane-mts`) [hypothesis, research]. CVI SiC matrix is probably grown from methyltrichlorosilane-type precursors, the same family used for CVD SiC coating. Whether current CMC makers use MTS is unconfirmed.
  - competing uses: pBN crucibles and B2O3 encapsulant in optical (`pbn-crucibles-b2o3`) [hypothesis, research]. BN CVD capacity and boron precursors are shared in principle with BN interface coating; no evidence of tightness.
  - the same product: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. Same SiC/SiC CMC family; fibre also feeds power-turbine CMC (LM9000 and GE Vernova hot-section parts) so aero and data-center turbines draw on one fibre base.
  - a shared input: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. SiC fibre and BN interface are the key scarce input.
  - the same product: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in gas-turbines (`sic-fibre`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-fibre).
- **Aerospace carbon fibre and epoxy prepreg** (`carbon-fibre-prepreg`)
  - a shared input: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. Carbon fibre carbonising and graphitising furnaces draw on high-purity graphite and carbon felt. SGL Carbon is in both. Weak link.
  - the same makers: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. SGL Carbon makes carbon-fibre-derived products and appears in gas-turbine graphite nodes; it is a separate product from aerospace prepreg.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Both chains consume epoxy resin and hardener from the same chemical majors (for example Huntsman).
  - the same product: Carbon fibre and filament-winding resin for rotor sleeves in cooling (`carbon-fibre-prepreg`) [hypothesis, same_id]. Both chains have a node with the same node id (carbon-fibre-prepreg).
  - a shared input: Rotor retention sleeves and magnet coatings in cooling (`rotor-sleeve`) [hypothesis, research]. Same carbon fibre and epoxy prepreg producers (Toray, Teijin, Hexcel) supply the sleeve fibre
  - a shared input: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Carbon fibre for sleeves is the same family of fibre (Toray, Teijin, Mitsubishi Chemical, Hexcel) used in aerospace; sleeve volumes are tiny vs aerospace.
- **Ceramic cores and investment shell systems for blade casting** (`ceramic-cores-aero`)
  - a shared input: Zircon sand/flour and fused silica flour in gas-turbines (`calcined-zircon-flour`) [hypothesis, research]. Zircon and fused silica flour feed shells and cores for all single-crystal casting.
  - the same product: Ceramic cores and investment shell systems in gas-turbines (`ceramic-cores-shell`) [hypothesis, research]. Same cores and shells for jet and power blades. Most are made inside the casters. Morgan's Certech is a merchant supplier, per a company-site snippet.
  - the same makers: Ceramic additive printers and slurries in gas-turbines (`core-3d-printers`) [hypothesis, research]. Same casters and core makers consume the printers
  - shared equipment: Precision core injection dies and presses in gas-turbines (`core-injection-tooling`) [hypothesis, research]. Precision core injection dies and presses serve both markets.
  - shared equipment: Ceramic core injection tooling and additive core printers in gas-turbines (`core-tooling-am`) [hypothesis, research]. Core injection dies and ceramic 3D printers are the same equipment.
  - a shared input: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Fused silica grain is the main core filler.
  - a shared input: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. Hollow cooling passages are formed by ceramic cores made in the same captive core plants.
  - competing uses: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Aeroderivative and heavy-duty turbine blade orders compete with jet engine blades for the same casting and core lines at Howmet, PCC and CPP.
  - a shared input: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Same ceramic cores and shell systems.
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. SX casting furnaces consume the shells and cores, so casting furnace lead times and core supply set blade output together.
  - the same makers: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. Some cores use yttria-based or alumina refractories for reactive alloys; not confirmed for SX jet blades, shown only as a possible overlap.
  - a shared input: Zircon / zirconium oxychloride and zirconia powder in gas-turbines (`zirconia-zircon-feedstock`) [verified, research]. Zircon flour is a shell and core filler. Chemours' 10-K says its calcined zircon targets investment casting, and that zircon is under 5% of its Titanium Technologies sales.
  - a shared input: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Alumina powder is a core and shell filler and also an electrical ceramic input. CoorsTek is in both.
- **Thermal barrier, bond and environmental barrier coatings** (`tbc-bond-coatings-aero`)
  - the same product: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. EBC is the essential protective coating for the CMC parts in the gas-turbines chain; same CVI/CVD furnace makers such as CVD Equipment.
  - a shared input: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. Environmental barrier coatings protect CMCs.
  - competing uses: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. Aero blade coating uses the same coaters and YSZ ingot supply.
  - shared equipment: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. EB-PVD coaters used for GE90/GE9X blades come from the same few equipment makers (ALD/AMG, VON ARDENNE).
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium separation, dominated by China, is the upstream chokepoint for both.
  - the same product: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [hypothesis, research]. Same bond coat and TBC processes and same coating shops serve jet-engine blades
  - a shared input: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [verified, research]. Same powders and aluminide process.
  - the same product: Thermal barrier, bond and environmental barrier coatings in gas-turbines (`tbc-bond-coatings-aero`) [hypothesis, same_id]. Both chains have a node with the same node id (tbc-bond-coatings-aero).
  - the same product: Specialty coatings for hot-section parts: thermal barrier coatings, MCrAlY and platinum-aluminide bond coats, environmental barrier coatings in gas-turbines (`tbc-specialty-coatings`) [verified, research]. Same coatings for aeroderivative and heavy-duty gas turbine hot sections; jet engines and power turbines draw on the same coaters and powder.
  - shared equipment: Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) in gas-turbines (`thermal-spray-equipment`) [hypothesis, research]. Plasma and HVOF spray systems for EBC and TBC.
  - competing uses: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. Jet and power-turbine thermal barrier coatings compete for China-dependent yttrium oxide. SEC filings confirm China's yttrium and ytterbium controls and that MKS is affected. Coating-shop stoppages come from Reuters via the research and are unverified.
  - a shared input: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [verified, research]. Same yttria zirconia.
  - a shared input: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. The same Chinese heavy rare earth export-licensing regime covers magnet metals for cooling motors and yttrium and ytterbium for coatings.
- **Vacuum-melted bearing steels and silicon nitride balls** (`bearing-steels-si3n4`)
  - a shared input: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. Silicon nitride powder and sintering capacity (CoorsTek, Kyocera) also serve silicon nitride AMB power-module substrates. This replaces the agent's electrical-distribution id, which does not exist.
  - competing uses: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Bearing steel is melted VIM-VAR on furnaces also used for superalloy (Carpenter, ATI, Aubert & Duval).
  - the same makers: Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) in gas-turbines (`superalloy-melt-stock`) [hypothesis, research]. Carpenter, ATI and Aubert & Duval run the same VIM and VAR furnaces for turbine superalloys and aerospace bearing steel, so bearing steel competes with superalloy for remelt furnace time.
  - the same product: Silicon nitride ceramic bearing elements in cooling (`bearing-steels-si3n4`) [hypothesis, same_id]. Both chains have a node with the same node id (bearing-steels-si3n4).
  - the same makers: Mechanical seals, carbon/ceramic bearings in cooling (`mechanical-seals-bearings`) [hypothesis, research]. SKF appears in the data center cooling chain (bearings). It is also a main-shaft bearing and aero-qualified steel producer (Ovako). The cross-link node id is a best guess, so check the index.
  - a shared input: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Silicon nitride bearing balls/rings for touchdown bearings use the same Si3N4 ceramic bearing material as aero main-shaft bearings.
- **Titanium sponge (Kroll process) and TiCl4** (`titanium-sponge`)
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Titanium billet from sponge is forged and ring-rolled on the same heavy presses and ring mills used for power turbine rotor forgings.
  - a shared input: Zircon-bearing heavy mineral sands concentrate and primary zircon in gas-turbines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, research]. Rutile for TiCl4 and zircon come from the same heavy mineral sands operators. Tronox supplies TiCl4 to ATTM by pipeline per its 10-Q.
  - the same makers: Zircon-bearing heavy mineral sands concentrate and primary zircon in gas-turbines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, research]. Rutile for TiCl4 and zircon come from the same heavy mineral sands miners and chloride-process operators.
  - competing uses: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Aero titanium and nickel forgings and gas-turbine large forgings draw on the same forging shops, so aero demand and AI-driven power turbine demand compete for forging and melt slots.
  - competing uses: Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) in electrical-distribution (`seawater-magnesium-hydroxide`) [hypothesis, research]. The Kroll process consumes magnesium metal, and the magnesium sources overlap with seawater or brine magnesium feed. Weak link.
  - a shared input: Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) in electrical-distribution (`seawater-magnesium-hydroxide`) [hypothesis, research]. Kroll reduction consumes magnesium metal; seawater/brine magnesium sources overlap with magnesium hydroxide feedstock in the electrical steel chain.
- **Heavy closed-die, isothermal presses and ring mills** (`forging-presses`)
  - shared equipment: Compressor blades and vanes in gas-turbines (`compressor-airfoils`) [hypothesis, research]. Forging presses are shared inputs.
  - the same product: Forging presses and ring mills in gas-turbines (`forging-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (forging-presses).
  - the same product: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [verified, research]. Same presses.
  - shared equipment: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. Same heavy presses and ring mills.
  - the same makers: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Howmet rolled rings and ATI Ladish forged products, plus Park-Ohio (Ajax/Erie Press), appear in the gas-turbine chain; aeroderivative and industrial turbines compete with jet engines for the same press and ring-mill time (node id unverified, check index).
- **Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces** (`vim-var-esr-furnaces`)
  - shared equipment: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. Same VIM/DS furnace builders (ALD, Retech, Consarc, Centorr) specify and consume the crucibles and build LMC systems.
  - the same makers: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. ALD also builds EB-PVD coating systems for engine and turbine blades.
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Same VIM/VAR furnaces buy these pumps.
  - shared equipment: Hot-section turbine blades (buckets) and vanes (nozzles), finished in gas-turbines (`hot-section-airfoils`) [hypothesis, research]. The same vacuum casting and SX furnaces are needed to expand.
  - the same makers: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. ATI and PCC supply ingot and forgings to both aero and power-turbine rotors.
  - competing uses: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Superalloy ingot makers (ATI, PCC, Carpenter, Haynes) compete with titanium melters for VIM/VAR/ESR furnace deliveries and for the vendors' engineering time.
  - shared equipment: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Same furnace builders with full order books.
  - shared equipment: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Same VIM/DS/SX furnace makers.
  - the same makers: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. ALD, SECO/WARWICK (Retech), PVA TePla and Consarc also build melting and SX casting furnaces; same engineering teams and hot-zone suppliers.
  - the same product: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [verified, research]. Same VIM/VAR/ESR and SX casting furnaces and same builders (ALD, Retech, Consarc, Centorr, INTECO); engines and power turbines draw on the same few furnace vendors.
  - the same product: Large water-cooled stainless vacuum chambers and pumping in gas-turbines (`water-cooled-vacuum-chambers`) [hypothesis, research]. Same furnace builders and the chamber is a sub-assembly of these furnaces
  - shared equipment: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Vacuum induction and vacuum arc melting furnaces are the same equipment class and have overlapping builders (ALD, Consarc, PVA TePla, SECO/WARWICK). Competes for builder capacity with superalloy and titanium melting demand.
  - the same makers: Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems in electrical-distribution (`vi-brazing-furnace`) [hypothesis, research]. ALD and Centorr also build vacuum brazing furnaces.
  - the same makers: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Same vacuum induction melting furnace builders (ULVAC, Retech/SECO-WARWICK, Consarc, ALD) compete for build slots with superalloy melting demand.
  - the same product: Vacuum induction, arc and electroslag furnaces in cooling (`vim-var-esr-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vim-var-esr-furnaces).
  - the same makers: Chinese strip caster and vacuum sintering furnace builders in rare-earth-magnets (`chinese-vim-sc-builders`) [hypothesis, research]. Chinese vacuum metallurgy furnace builders (Shenyang and Xi'an) and ALD/Consarc build VIM furnaces for superalloys as well as magnet alloy.
  - shared equipment: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [hypothesis, research]. Strip casters are vacuum induction melting furnaces; the same builders (ALD/AMETEK, Retech/SECO-WARWICK, PVA TePla, Consarc) compete for vacuum furnace engineering capacity.
  - the same makers: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. The same builders (ULVAC, ALD, Consarc, Retech/SECO/WARWICK) make vacuum induction melting furnaces for superalloys. Rare-earth ex-China build-outs and aero-engine melt capacity draw on the same small furnace-builder pool.
  - competing uses: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. Same vacuum induction furnace builders (ULVAC, Consarc, ALD, SECO/WARWICK) also use induction supplies for superalloy melting.
  - shared equipment: Vacuum pumps, copper casting wheels, crucibles and induction power supplies in rare-earth-magnets (`ndfeb-furnace-vacuum-pumps-copper-wheels`) [hypothesis, research]. Same vacuum induction melting furnace technology and induction power supplies used for superalloy melting; Consarc/Inductotherm and ALD compete for the same builders' capacity.
  - shared equipment: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [hypothesis, research]. The same vacuum induction furnace builders (ULVAC, ALD, Consarc, SECO/WARWICK-Retech) serve superalloy melting. Rare-earth lines compete for their build slots (inference).
  - competing uses: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Jet engine VIM/VAR furnaces compete for the same builders' engineering and build slots (ALD, Retech, Consarc, ULVAC).
  - the same makers: Qualified rare-earth strip-casting furnace builders (delivery slots) in rare-earth-magnets (`strip-caster-furnace-builders-capacity`) [hypothesis, research]. Consarc, ALD (AMG) and Retech (SECO/WARWICK) build vacuum induction furnaces for superalloy melting and compete for the same engineering and fabrication capacity.
  - the same makers: Vacuum induction/distillation furnaces and tantalum crucibles for Sm metal in rare-earth-magnets (`vacuum-distillation-furnaces`) [hypothesis, research]. Other chains already name vacuum-furnace builders (ALD/AMG, Centorr/AMETEK, PVA TePla, Consarc, Nabertherm, SECO/WARWICK) and tantalum processors (Global Advanced Metals, Taniobis/JX, Ningxia Orient). Node id in the other chain is not verified; match by furnace-builder names. Same builders could in principle supply vacuum furnaces, but it is not confirmed that they sell Sm distillation units.
  - the same makers: Vacuum induction melting and strip-casting furnaces for SmCo alloy in rare-earth-magnets (`vacuum-induction-melting-furnaces`) [hypothesis, research]. This is a guess from the engine's known list. The same ALD, Consarc and Retech/SECO-WARWICK builders serve superalloy VIM in aero-engine and gas-turbine chains. The exact node id in those chains was not verified.
  - the same makers: Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) in rare-earth-magnets (`water-cooled-copper-chill-wheels`) [hypothesis, research]. ALD Vacuum Technologies (AMG) and similar vacuum furnace builders are named as furnace makers in both chains. Whether they make the wheels themselves is not confirmed.
- **EB-PVD and thermal spray coating equipment** (`coating-equipment-aero`)
  - the same product: Plasma spray / HVOF / CVD coating equipment in gas-turbines (`coating-equipment-aero`) [hypothesis, same_id]. Both chains have a node with the same node id (coating-equipment-aero).
  - the same product: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. Same EB-PVD and thermal spray coating equipment and builders; jet and gas-turbine programs compete for the same few machine builds.
  - shared equipment: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [hypothesis, research]. Same coating equipment (plasma spray guns, CVD/pack furnaces)
  - the same product: Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) in gas-turbines (`thermal-spray-equipment`) [hypothesis, research]. Same plasma and HVOF spray systems.
  - the same makers: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Vacuum furnace builders (ALD, ULVAC, SECO/WARWICK) overlap with coater builders.
- **CVI/CVD furnaces for CMC and fibre coating** (`cvi-furnaces-cmc`)
  - competing uses: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [verified, research]. CVD Equipment states CVI system orders from an aerospace company in 2022-2024, competing for the same small builder capacity.
  - shared equipment: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Same builders.
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Same small pool of custom high-temperature vacuum furnace builders.
  - shared equipment: CVD SiC coating furnaces and graphite purification/graphitization furnaces in optical (`cvd-sic-coating-furnaces`) [hypothesis, research]. CVI is a close relative of CVD. Hot-wall SiC and graphite-hot-zone furnaces come from the same builders. CVD Equipment is listed in the optical chain.
  - the same product: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [verified, research]. The gas-turbines chain already lists CMC components, with CVD Equipment (CVV) as a CVI furnace maker ('GT link unverified'). This filing text now verifies the jet-engine CMC link: CVV sells production CVI systems for gas turbine jet engine CMCs. The same CMC technology goes into aeroderivative and heavy-duty turbine hot sections.
  - shared equipment: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [verified, research]. CVD Equipment's FY2025 10-K says it sells production CVI systems for gas-turbine jet-engine CMCs. At least five were ordered by one unnamed aerospace customer in 2022 to 2024.
  - shared equipment: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. CVD SiC coating on graphite uses the same type of high-temperature CVD reactor and the same halogen-silane chemistry as CVI of SiC matrix.
  - the same product: CVI/CVD furnaces for CMC and fibre coating in gas-turbines (`cvi-furnaces-cmc`) [hypothesis, same_id]. Both chains have a node with the same node id (cvi-furnaces-cmc).
  - a shared input: High-purity graphite heaters, insulation and baffles for DS/SX hot zones in gas-turbines (`furnace-hot-zone-graphite-heaters`) [hypothesis, research]. CVI furnaces use graphite heaters and insulation like DS/SX casting furnaces.
  - the same makers: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Vacuum furnace builders (SECO/WARWICK, Ipsen, PVA TePla) could build CVI-type furnaces. No CMC order from them was verified.
- **3D weaving looms, resin transfer presses and autoclaves** (`composite-tooling-looms`)
  - competing uses: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Heavy presses are a separate class from RTM presses, but Schuler (Andritz) appears in the gas-turbine chain and also makes composite presses; weak link only.
  - shared equipment: Condenser-core winding machines, vacuum impregnation and curing autoclaves in electrical-distribution (`vacuum-impregnation-curing-equipment`) [hypothesis, research]. Autoclaves and impregnation or cure ovens appear in both. This is a weak link.
  - the same makers: Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines in ai-chips (`high-precision-looms`) [hypothesis, research]. 3D weaving looms for composite preforms come from the same small textile-machinery industry.
- **Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre** (`sic-fibre-precursor-polycarbosilane`)
  - one is made from the other: Ceramic matrix composites (SiC/SiC) for hot-section parts in gas-turbines (`cmc-components`) [hypothesis, research]. Same SiC/SiC CMC fibre supplies power gas turbine hot parts.
  - a shared input: Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane) in ai-chips (`polysilicon-feedstock`) [hypothesis, research]. Both depend on chlorosilane chemistry (Shin-Etsu, Wacker, Tokuyama, Hemlock).
- **Methyltrichlorosilane (MTS) and process gases for SiC matrix by CVI** (`mts-methyltrichlorosilane-precursor`)
  - the same product: Methyltrichlorosilane (MTS) and process gases for CVD SiC in optical (`mts-methyltrichlorosilane-precursor`) [hypothesis, same_id]. Both chains have a node with the same node id (mts-methyltrichlorosilane-precursor).
- **High-purity graphite heaters, insulation and tooling for CVI furnaces** (`high-purity-graphite-hot-zones`)
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, research]. Same graphite hot-zone makers and products
  - competing uses: Halogen purification and graphitization furnaces in optical (`graphite-purification-furnaces`) [hypothesis, research]. Same high-purity graphite supply and purification furnace hours feed furnace hot zones.
  - a shared input: Pressure vessels, multi-zone power and temperature controls in optical (`high-pressure-vessels-controls`) [hypothesis, research]. Graphite heaters and insulation are inside the same kind of hot zone.
  - the same product: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same class of isostatic graphite heaters and insulation for CVI furnaces
  - the same product: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. High-purity graphite heaters, insulation and tooling for CVI furnaces; same makers and grades.
  - the same product: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - the same makers: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. The gas-turbine chain lists Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden and Fangda as graphite makers, and Entegris (POCO).
  - a shared input: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Graphite hot zones and felt insulation are consumed by both furnace types.
  - the same product: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - the same makers: Graphite hot zones and refractory crucibles for vacuum melting in rare-earth-magnets (`high-purity-graphite-furnace-hot-zones-magnet`) [hypothesis, research]. Same graphite specialists (Toyo Tanso, Tokai Carbon, SGL, Mersen, Entegris/POCO, Schunk) supply vacuum furnace hot zones; competes for same isostatic graphite capacity.
  - the same makers: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. Same graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen) supply hot zones for CVI and DS/SX furnaces.
  - the same makers: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. Graphite heaters and insulation from Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden serve both chains.
- **Toughened epoxy matrix resin (RTM and prepreg grade)** (`toughened-epoxy-rtm-resin`)
  - a shared input: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Bushing epoxy casting systems (Huntsman Araldite) draw on the same base epoxy chemistry.
  - a shared input: Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts in ai-chips (`electronic-epoxy-resins-hardeners`) [hypothesis, research]. Both use bisphenol/novolac epoxy and amine hardeners from the same base-chemical producers (Huntsman, Westlake, Nan Ya, Kukdo-type houses).
- **Large-engine test cells (GE90-rated, over 100,000 lbf)** (`engine-test-cells`)
  - the same product: Engine and package test cells in gas-turbines (`engine-test-cells`) [hypothesis, same_id]. Both chains have a node with the same node id (engine-test-cells).
  - shared equipment: Aeroderivative gas turbines (on-site / behind-the-meter power) in gas-turbines (`gt-aeroderivative`) [hypothesis, research]. Aero cores and converted packages require engine test cells
- **Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection** (`repair-equipment`)
  - the same product: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Brazing furnaces for repair are the same equipment class.
  - shared equipment: Controlled-atmosphere and vacuum brazing furnaces and nocolok flux in cooling (`cab-brazing-furnaces`) [hypothesis, research]. Vacuum and controlled-atmosphere brazing furnaces: the same makers and constrained furnace capacity serve data center cold plates and heat exchangers.
- **Precision ceramic core injection dies, presses and firing/leach equipment** (`core-injection-tooling`)
  - the same product: Precision core injection dies and presses in gas-turbines (`core-injection-tooling`) [verified, research]. Same dies and presses serve industrial and aeroderivative turbine blade cores; already researched there.
  - the same product: Ceramic core injection tooling and additive core printers in gas-turbines (`core-tooling-am`) [hypothesis, research]. Same core injection dies and presses used for aero blades; shares die shops and 5-axis machines.
- **Calcined zircon flour and sand for shells and cores** (`zircon-flour-aero`)
  - the same product: Zircon sand/flour and fused silica flour in gas-turbines (`calcined-zircon-flour`) [hypothesis, research]. Same calcined zircon flour used in shells for industrial gas turbine blade castings; shared maker Chemours and shared mine suppliers.
  - a shared input: Zircon-bearing heavy mineral sands concentrate and primary zircon in gas-turbines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, research]. Upstream zircon concentrate from heavy mineral sands feeds this node.
  - shared equipment: Calcining kilns, micronizing mills and classifiers for zircon flour in gas-turbines (`zircon-calcining-milling-equipment`) [hypothesis, research]. Calcining kilns and mills for zircon flour.
  - a shared input: Zircon / zirconium oxychloride and zirconia powder in gas-turbines (`zirconia-zircon-feedstock`) [hypothesis, research]. Zircon is also the feedstock for zirconia and zirconium chemicals used in YSZ coatings.
- **Fused silica, cristobalite and alumina flours and grains** (`fused-silica-alumina-flours`)
  - the same makers: Zircon sand/flour and fused silica flour in gas-turbines (`calcined-zircon-flour`) [hypothesis, research]. Zircon and fused silica flour are sold to the same core and shell makers.
  - the same product: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Same fused silica, cristobalite and alumina flours used for jet engine blade shells and cores.
  - a shared input: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Alumina powder competes for calcined alumina supply.
  - the same makers: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Almatis supplies alumina to investment-casting core flours.
  - a shared input: Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC in ai-chips (`spherical-silica-filler`) [hypothesis, research]. Both use fused silica and alumina powders, but the grades differ a lot (investment casting flours are coarse and not low-alpha). The link is the shared fused-silica feedstock.
- **Colloidal silica and ethyl silicate shell binders** (`colloidal-silica-binders`)
  - a shared input: Ceramic cores and investment shell systems in gas-turbines (`ceramic-cores-shell`) [hypothesis, research]. Land-based gas-turbine blade casting uses the same shell binders; node id unverified, check index.
  - the same product: Colloidal silica sol in electrical-distribution (`colloidal-silica-binders`) [hypothesis, same_id]. Both chains have a node with the same node id (colloidal-silica-binders).
  - a shared input: Phosphate/colloidal-silica tension insulation coating chemistry in electrical-distribution (`goes-insulation-coating`) [hypothesis, research]. Same family of product: colloidal silica sols (Nissan Chemical Snowtex, Nalco/Ecolab, Fuso, Ludox) are the silica component of the coating liquid. Whether electrical-steel coaters buy these grades is unconfirmed.
  - the same makers: Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals in electrical-distribution (`goes-mgo-additives`) [hypothesis, research]. Same colloidal silica sols from Nissan Chemical, Fuso Chemical, Ecolab/Nalco, Nouryon, Grace. Aerospace casting shells compete for the same product line, not scarce capacity.
- **Ceramic stereolithography and additive core printers** (`core-am-printers`)
  - the same product: Ceramic additive printers and slurries in gas-turbines (`core-3d-printers`) [hypothesis, research]. Same ceramic stereolithography core printers, used for jet engine blades
  - the same product: Ceramic core injection tooling and additive core printers in gas-turbines (`core-tooling-am`) [hypothesis, research]. Same ceramic stereolithography printers and makers (Lithoz, 3DCeram Sinto, Prodways, Tethon).
- **CT and optical inspection of cores and castings** (`ct-inspection-cores`)
  - the same product: NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection in gas-turbines (`ndt-ct-inspection`) [hypothesis, research]. CT inspection of cores and castings is the same technique and equipment.
- **Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction)** (`hafnium-zirconium-separation`)
  - the same product: Hafnium in gas-turbines (`hafnium`) [verified, research]. Land-based and aeroderivative gas turbine blade alloys use the same hafnium supply; GE Vernova flags hafnium as concentrated-supply input.
  - a shared input: Hafnium in gas-turbines (`hafnium`) [calculated, research]. Zr/Hf separation at nuclear zirconium refiners is the sole source of hafnium.
  - competing uses: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [verified, research]. Hafnium chloride and oxide for high-k gate precursors and sputter targets draw on the same scarce hafnium; Entegris lists hafnium precursors.
  - shared equipment: Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) in rare-earth-magnets (`mixer-settler-fabrication`) [hypothesis, research]. Zr/Hf separation also uses SX banks.
  - shared equipment: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Zr/Hf separation also uses multi-stage solvent extraction and similar designers.
- **Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate)** (`rhenium-moly-roaster-recovery`)
  - the same product: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Same rhenium feeds single-crystal blades in GE Vernova and other land-based turbines for data centers.
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Roaster off-gas recovery is the only primary source.
- **Cobalt (superalloy grade)** (`cobalt`)
  - the same product: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - the same product: Cobalt (metal) in cooling (`cobalt`) [hypothesis, same_id]. Both chains have a node with the same node id (cobalt).
  - a shared input: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Cobalt metal is the main input by weight.
  - a shared input: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. Same refined cobalt metal feeds superalloys for jet engines and SmCo magnets; both draw on the same small non-Chinese metal supply.
  - competing uses: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. SmCo magnets and jet-engine superalloys both draw on refined cobalt. Vale's non-Chinese metal is only about 3.2 kt in 2025 (verified), so the pool is small.
  - competing uses: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. Aerospace superalloy cobalt and SmCo cobalt draw on the same refined cobalt market.
- **Tantalum metal (superalloy grade)** (`tantalum`)
  - the same product: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [verified, research]. Same superalloy-grade tantalum feeds jet-engine SX blade alloys, competing for the same refiners.
  - a shared input: Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) in rare-earth-magnets (`reo-metallization-furnaces`) [hypothesis, research]. Tantalum crucibles used in reduction and distillation compete with superalloy-grade tantalum use.
  - the same product: Tantalum (crucibles, sheet) in rare-earth-magnets (`tantalum`) [hypothesis, research]. Superalloy-grade tantalum metal from the same processors.
- **Tungsten (APT, metal powder)** (`tungsten`)
  - a shared input: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Tungsten APT is the feedstock for W powder
  - the same product: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, same_id]. Both chains have a node with the same node id (tungsten).
  - a shared input: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Electrolysis cells use tungsten cathodes and molybdenum crucibles (my inference from general knowledge, not tied to any maker in a source). Tungsten is Chinese-licensed, and aero and defense demand competes for it.
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Same tungsten (APT/powder) supply, controlled by China; defense and aero demand competes for it.
  - the same product: Tungsten APT and high-purity tungsten powder in rare-earth-magnets (`tungsten-apt-powder-rare-earth`) [hypothesis, research]. Tungsten APT and powder for superalloy and forging dies.
- **Nickel class 1 (pellet, briquette, rounds)** (`nickel-class1`)
  - the same product: Nickel class 1 (pellet, briquette, rounds) in gas-turbines (`nickel-class1`) [hypothesis, same_id]. Both chains have a node with the same node id (nickel-class1).
- **Vacuum-grade chromium metal** (`chromium-metal-vacuum-grade`)
  - the same product: High-purity (vacuum-grade aluminothermic or electrolytic) chromium metal in gas-turbines (`chromium-metal-vacuum-grade`) [hypothesis, research]. The jet-engine chain maps the same product.
  - the same product: Vacuum-grade aluminothermic or electrolytic chromium metal in electrical-distribution (`chromium-metal-vacuum-grade`) [hypothesis, same_id]. Both chains have a node with the same node id (chromium-metal-vacuum-grade).
  - the same product: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr in electrical-distribution (`cr-powder`) [hypothesis, research]. Same vacuum-grade chromium metal input for jet engine superalloys.
  - a shared input: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. Same vacuum-grade chromium metal input.
- **Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners** (`rhenium-hafnium-refining-equipment`)
  - a shared input: Hafnium in gas-turbines (`hafnium`) [verified, research]. Hafnium and rhenium feed single-crystal blades in both jet engines and GE Vernova aeroderivative/heavy-duty turbines (GE Vernova 10-K names hafnium as single-source-risk material).
  - shared equipment: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Hydrogen reduction furnaces and ion exchange plants.
  - the same product: Rhenium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces in gas-turbines (`rhenium-hafnium-refining-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rhenium-hafnium-refining-equipment).
  - a shared input: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Cyanex extractants (Syensqo) and Lewatit resins used in both.
  - the same makers: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. Syensqo Cyanex extractants also appear in rhenium/hafnium solvent extraction, so Cyanex precursor capacity serves more than one chain.
  - the same makers: Mixer-settler banks and SX plant engineering in rare-earth-magnets (`sx-mixer-settler-equipment`) [hypothesis, research]. Metso hydrometallurgy and SX plants are named there too.
- **Rhenium (metal pellets, ammonium perrhenate)** (`rhenium`)
  - a shared input: Heavy-duty frame gas turbines (F/H class, simple and combined cycle) in gas-turbines (`gt-heavy-duty`) [hypothesis, research]. Rhenium for 2nd/3rd generation SX alloys is shared with jet engines.
  - the same product: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [verified, research]. Same rhenium pellets feed jet engine single-crystal blades, competing for fixed by-product supply.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Rhenium for single-crystal alloys comes from the same scarce supply.
  - competing uses: Single-crystal, directionally solidified and equiaxed nickel superalloy investment castings in gas-turbines (`sx-ds-eq-castings`) [hypothesis, research]. Jet-engine SX blades draw on the same small rhenium supply.
- **Hafnium** (`hafnium`)
  - the same product: Hafnium in gas-turbines (`hafnium`) [verified, research]. Same metal feeds jet-engine single-crystal blade alloys and gas-turbine DS/EQ alloys; competes for the same 70-75 t/yr.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Hafnium input is shared.
- **Superalloy revert and scrap (returned foundry scrap, machining turnings)** (`superalloy-scrap-revert`)
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Revert scrap is recycled into melts in both chains.
  - a shared input: Superalloy ingot and billet (VIM/VAR/ESR cast-and-wrought) in gas-turbines (`superalloy-melt-stock`) [hypothesis, research]. Power-turbine castings and aero castings draw on the same melters and revert loops; id guessed from the aero node, not checked in the index file.
  - the same product: Superalloy revert and scrap in gas-turbines (`superalloy-scrap-revert`) [hypothesis, same_id]. Both chains have a node with the same node id (superalloy-scrap-revert).
- **Cobalt, tantalum, tungsten and Class 1 nickel (superalloy grade)** (`cobalt-superalloy`)
  - a shared input: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. Co/Ta/W superalloy-grade feed group.
- **VIM crucible and ceramic refractory liners** (`vim-crucibles-refractories`)
  - the same product: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. VIM crucible and ceramic refractory liner node already maps Morgan, Vesuvius, RHI Magnesita, Shinagawa, TYK, Nippon Crucible, Saint-Gobain, Kyocera, Puyang, Lier and Chosun as makers.
  - the same makers: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. Same oxide crucible makers and zirconia/alumina grains serve power-turbine casting melts.
  - the same product: Graphite heaters, insulation and ceramic crucibles in gas-turbines (`graphite-heaters-insulation`) [hypothesis, research]. VIM crucible and ceramic liners for superalloy melting
  - the same product: VIM crucible and ceramic refractory liners in gas-turbines (`vim-crucibles-refractories`) [hypothesis, same_id]. Both chains have a node with the same node id (vim-crucibles-refractories).
  - a shared input: Zircon / zirconium oxychloride and zirconia powder in gas-turbines (`zirconia-zircon-feedstock`) [hypothesis, research]. Same zirconia raw material.
  - the same product: Graphite hot zones and refractory crucibles for vacuum melting in rare-earth-magnets (`high-purity-graphite-furnace-hot-zones-magnet`) [hypothesis, research]. VIM crucibles and refractories for melts; same product family.
  - a shared input: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [hypothesis, research]. VIM crucible and refractory liners are a shared input.
  - the same product: VIM crucible and refractory liners in rare-earth-magnets (`vim-crucibles-refractories-input`) [verified, research]. Same VIM ceramic liner product, researched in the aero-engines chain with maker hypotheses (Vesuvius, Morgan, Saint-Gobain, Almath, Japanese houses).
- **Polycarbosilane preceramic polymer and chlorosilane feedstock** (`polycarbosilane-precursor`)
  - the same product: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in gas-turbines (`sic-fibre`) [calculated, research]. Same polymer and silane feedstock feeds SiC fibre for GE Vernova turbine CMC parts.
- **Boron halide (BCl3) and ammonia precursors for BN interface** (`bcl3-boron-halide-nh3-gases`)
  - the same product: Electronic-grade BCl3 and NH3 precursors in optical (`bcl3-boron-halide-nh3-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (bcl3-boron-halide-nh3-gases).
  - a shared input: pBN crucibles and B2O3 encapsulant in optical (`pbn-crucibles-b2o3`) [hypothesis, research]. BCl3 and ammonia are used for CVD BN in both pBN crucibles and SiC-fibre BN interface coatings.
- **High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling)** (`graphite-hot-zones-cvi`)
  - the same product: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Same hot-zone graphite and insulation for CVD furnaces.
  - competing uses: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) in optical (`semiconductor-grade-isostatic-graphite`) [hypothesis, research]. Semiconductor and SiC crystal furnaces compete for the same high-purity isostatic graphite capacity.
  - the same product: High-purity graphite heaters, insulation and baffles for DS/SX hot zones in gas-turbines (`furnace-hot-zone-graphite-heaters`) [hypothesis, research]. Same graphite heaters, insulation and baffles; the gas-turbine DS/SX casting furnace hot zones draw on the same isostatic graphite makers.
  - a shared input: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. Same graphite felt insulation and C/C baffles.
  - the same makers: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. CVI furnaces use the same felt and C/C hot-zone parts from the same makers
  - the same product: Graphite heaters, insulation and ceramic crucibles in gas-turbines (`graphite-heaters-insulation`) [hypothesis, research]. Same high-purity graphite heaters, felt and C/C hot-zone parts from the same makers, used in CVI furnaces for jet engines
  - the same product: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same product family: isostatic graphite and refractory-metal hot-zone parts.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Source blocks for the hot zones.
  - competing uses: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, research]. Graphite moulds and electrodes draw on the same isostatic graphite.
  - the same makers: Graphite hot zones and refractory crucibles for vacuum melting in rare-earth-magnets (`high-purity-graphite-furnace-hot-zones-magnet`) [hypothesis, research]. Graphite hot zones for high-temperature furnaces.
  - competing uses: Fine-grain and extruded graphite blocks for anodes and cell linings in rare-earth-magnets (`isostatic-graphite-anodes-cell-lining`) [hypothesis, research]. Furnace hot zones draw on the same fine-grain graphite capacity.
- **Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane)** (`vacuum-pumps-exhaust-scrubbers-cvi`)
  - the same product: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, research]. Same pumps and chlorosilane/HCl exhaust abatement for CVI/CVD furnaces.
  - the same product: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. Corrosive-exhaust dry pumps and scrubbers for CVI furnaces from the same vendors.
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Same vacuum pump vendors (Pfeiffer, Edwards, Leybold).
  - a shared input: Vacuum heat-treatment, solutioning and brazing furnaces in gas-turbines (`vacuum-heat-treat-braze`) [hypothesis, research]. Same vacuum pump suppliers.
  - the same makers: Large water-cooled stainless vacuum chambers and pumping in gas-turbines (`water-cooled-vacuum-chambers`) [hypothesis, research]. Same pump makers
  - the same makers: Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies in ai-chips (`ebeam-uhv-vacuum-and-hv-supplies`) [hypothesis, research]. Same pump makers (Pfeiffer/Busch, Edwards, ULVAC) sell vacuum pump trains to other industries. Different pump class, though.
  - the same product: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Same dry pumps and halogen/silane abatement used in fab CVD and epitaxy.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Pumps and corrosive-exhaust abatement for CVI are the same product family.
  - a shared input: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. Same pump vendors serve CVI furnaces for ceramic composites.
- **Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3)** (`cvi-precursor-gases`)
  - the same product: Electronic-grade BCl3 and NH3 precursors in optical (`bcl3-boron-halide-nh3-gases`) [verified, research]. Same electronic-grade BCl3 and NH3.
  - the same product: Methyltrichlorosilane (MTS) and process gases for CVD SiC in optical (`mts-methyltrichlorosilane-precursor`) [verified, research]. Same MTS used for CVD SiC in the optical chain.
  - the same product: Methyltrichlorosilane and other silane precursors in gas-turbines (`cvi-precursor-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (cvi-precursor-gases).
- **Process control, mass flow controllers and furnace control software** (`process-control-mfc-cvi`)
  - the same product: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. The same gas-delivery components are used in MOCVD.
  - the same makers: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. Horiba/MKS/Brooks MFCs also used in CVI furnaces.
  - a shared input: Furnace process control software, thermal control and precision weighing/load cells in gas-turbines (`furnace-control-software-weighing`) [hypothesis, research]. Both are furnace process control. The same PLC, SCADA and thermal-control vendors apply.
  - the same product: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, research]. The same MFCs, valves and gas panels are made by Horiba, MKS, Fujikin and Ichor, and CVI buys from the semiconductor-driven supply base.
- **Custom high-temperature vacuum furnace builders (engineering and fabrication capacity)** (`custom-furnace-builders-cvi`)
  - the same makers: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Same pool of CVD/CVI and vacuum furnace builders (CVD Equipment, Centorr, ALD, SECO/WARWICK, Ipsen, PVA TePla) also serves CMC jet-engine parts.
  - the same makers: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Custom high-temperature vacuum furnace builders such as Centorr (AMETEK) serve several chains.
  - shared equipment: Brazed plate heat exchangers (stainless, copper- or nickel-brazed) in cooling (`bphe`) [hypothesis, research]. Vacuum brazing furnaces come from the same custom vacuum furnace builders (SECO/WARWICK, Ipsen, ALD) that compete for furnace capacity.
  - competing uses: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Aero-engine casting, VAR and CVI furnace orders compete for the same small group of engineering teams (ALD, Consarc, Centorr, SECO/WARWICK).
  - the same makers: Japanese and European vacuum furnace and jet mill builders in rare-earth-magnets (`ndfeb-ex-china-equipment-builders`) [hypothesis, research]. Same small group of custom high-temperature vacuum furnace builders (SECO/WARWICK-Retech, ALD, PVA TePla, Ipsen) serve both; their engineering capacity is shared. Chain key guessed from earlier known-company entries.
- **Yttrium oxide separation (99.9%+) and yttria powder** (`heavy-rare-earth-separation-yttrium`)
  - a shared input: Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) in optical (`faraday-rotator-garnet`) [hypothesis, research]. Yttrium/heavy rare-earth separation capacity in China supplies garnet films too.
  - the same product: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Same yttrium oxide separation feeds jet-engine TBC.
  - a shared input: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [hypothesis, research]. Yttrium content of MCrAlY and yttria for TBC compete for the same yttrium supply
  - one is made from the other: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. YSZ powder made from this oxide
  - the same makers: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Yttrium is co-separated with Dy and Tb from the same heavy-REE feed, so those separators compete for the same capacity
  - a shared input: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock
  - the same makers: Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces in cooling (`ree-metallization-reduction`) [hypothesis, research]. Same ex-China rare earth separators and metal makers (USAR/LCM, Energy Fuels, Neo) also serve yttrium, which also competes for processing capacity.
  - the same makers: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Yttrium oxide separation uses the same heavy-REE SX capacity; Energy Fuels, USAR, Neo Silmet, Chinese separators overlap.
  - shared equipment: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Same solvent-extraction separation plants that produce samarium oxide.
  - competing uses: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Yttria-coated chamber parts in chip fabs use the same yttrium oxide
  - the same makers: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. The same solvent extraction circuits that separate Dy and Tb also separate yttrium (and Yb) for thermal barrier coatings. Yttrium is the largest-volume heavy rare earth, so the two uses compete for the same SX stages at Lynas, Energy Fuels, Neo Silmet and Solvay.
  - the same makers: Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources in rare-earth-magnets (`heavy-rare-earths-dy-tb`) [hypothesis, research]. The same heavy-rare-earth separators (Chinese separators, Shin-Etsu, USA Rare Earth, Neo Silmet) make yttrium oxide for engine coatings and Dy/Tb for magnets, and compete for solvent-extraction stages and feed.
  - shared equipment: Recycled magnet swarf and end-of-life magnet oxide feed in rare-earth-magnets (`magnet-swarf-and-end-of-life-recycled-feed`) [verified, research]. USAR Wheat Ridge also produced yttrium oxide samples (Oct 2026) on the same separation circuit
  - competing uses: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Yttrium and heavy-rare-earth separation uses the same SX extractants (naphthenic acid, P507, Cyanex) as Dy and Tb.
  - competing uses: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Yttrium oxide for thermal-barrier coatings is separated in the same heavy circuits as Dy and Tb. The two uses compete for stages and feed.
  - shared equipment: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [verified, research]. Yttrium separation runs on the same solvent-extraction lines and competes for them.
  - the same makers: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Heavy rare earth separation plants that make Dy and Tb are the same plants that would make yttrium oxide; capacity competes for the same circuits and heavy feedstock.
- **Ytterbium oxide and rare-earth disilicate EBC powders** (`ytterbium-oxide`)
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Same separation capacity
  - the same makers: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Heavy REE separators also make ytterbia for EBC powders.
  - a shared input: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, research]. Gas turbine TBC and CMC hot sections draw on the same Chinese-dependent heavy rare earth and spray-powder supply
  - competing uses: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Non-China heavy REE separation is being built mainly for Dy/Tb magnets and competes for the same capacity
  - a shared input: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Yttria and rare-earth oxide coatings also used in semiconductor chamber parts
- **MCrAlY bond coat powders and platinum-aluminide coatings** (`mcraly-bond-coats`)
  - the same product: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [hypothesis, same_id]. Both chains have a node with the same node id (mcraly-bond-coats).
  - a shared input: Thermal barrier, bond and environmental barrier coatings in gas-turbines (`tbc-bond-coatings-aero`) [hypothesis, research]. Same MCrAlY powders and coating shops serve industrial/aeroderivative turbine blades and vanes (Sulzer publishes MCrAlY note for gas turbines); node id in the gas-turbines chain should be confirmed against all_nodes.json.
- **Spray-drying and plasma densification equipment for YSZ and EBC powder** (`plasma-spray-powder-agglomeration`)
  - the same product: Spray-drying, sintering and plasma densification equipment for YSZ powder in gas-turbines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. Same equipment for YSZ and EBC powder in the jet engine chain.
  - shared equipment: Thermal spray coating equipment and coating services (APS, HVOF, LPPS/VPS) in gas-turbines (`thermal-spray-equipment`) [hypothesis, research]. Thermal spray coating shared with power turbines; same coating shops and powder makers serve both. Loose link, not verified.
- **Zirconia and zircon feedstock** (`zirconia-zircon-feedstock`)
  - a shared input: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. Zirconia powder input.
  - the same product: Zircon / zirconium oxychloride and zirconia powder in gas-turbines (`zirconia-zircon-feedstock`) [hypothesis, same_id]. Both chains have a node with the same node id (zirconia-zircon-feedstock).
- **PAN precursor fibre and acrylonitrile (from propylene and ammonia)** (`pan-precursor-acrylonitrile`)
  - competing uses: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Carbon-fibre rotor containment sleeves draw on the same carbon fibre and precursor capacity (hypothesis).
- **Aerospace epoxy resins, toughening agents and curing agents** (`aerospace-epoxy-resin-systems`)
  - the same makers: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Huntsman Advanced Materials (Araldite) sells epoxy systems both to bushing/insulation makers and aerospace composites; same epoxy feedstock chemistry.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Bisphenol-A/epichlorohydrin liquid epoxy from Olin, Westlake, Nan Ya, Kukdo feeds both aerospace resin formulators and electrical-casting resins.
  - a shared input: Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts in ai-chips (`electronic-epoxy-resins-hardeners`) [hypothesis, research]. Specialty epoxies (novolac, multifunctional) from Nippon Steel Chemical & Material, DIC, Nippon Kayaku, Nan Ya, Kukdo compete for the same epoxy production lines as electronics grades.
- **Jacquard heads and heavy-duty weaving loom builders** (`jacquard-loom-builders`)
  - the same makers: Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines in ai-chips (`high-precision-looms`) [hypothesis, research]. Loom builders such as Picanol, Dornier and Toyota overlap with makers of heavy-duty and jacquard looms; same industrial weaving machinery sector.
- **Aerospace autoclaves and cure ovens** (`composite-autoclaves`)
  - shared equipment: UHV impulse/dielectric test and impregnation-curing equipment in electrical-distribution (`bushing-test-labs`) [hypothesis, research]. Autoclave and cure-oven builders can build curing vessels.
  - the same makers: Condenser-core winding machines, vacuum impregnation and curing autoclaves in electrical-distribution (`vacuum-impregnation-curing-equipment`) [hypothesis, research]. Resin cure autoclaves and ovens are the same equipment class; autoclave and vacuum furnace builders could overlap.
- **Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder** (`hip-and-extrusion-equipment`)
  - the same makers: Large cold isostatic presses (CIP) in optical (`graphite-cip-presses`) [hypothesis, research]. Quintus and Kobe Steel also make HIP presses.
  - shared equipment: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Same HIP vessel builders (Quintus, Kobe Steel, AIP, EPSI) supply presses for powder consolidation.
  - shared equipment: Large high-pressure vessel forgings and wire-winding for CIP frames in gas-turbines (`large-pressure-vessel-forgings`) [hypothesis, research]. Quintus HIP and CIP presses use the same wire-wound forged vessels; Kobe Steel makes both.
  - a shared input: Large high-pressure vessel forgings and wire-winding for CIP frames in gas-turbines (`large-pressure-vessel-forgings`) [hypothesis, research]. HIP vessels need very large pressure-vessel forgings and wire-winding.
  - shared equipment: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. Powder-metal disc route for aeroderivatives uses HIP and extrusion.
  - shared equipment: Horizontal extrusion presses (10-30 MN class, multi-strand) in cooling (`mpe-extrusion-presses`) [hypothesis, research]. The aero chain maps extrusion presses for powder and titanium billet; the same press-builder base and heavy hydraulic content.
- **Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers** (`vigaeiga-atomizers`)
  - the same product: Gas atomisers (VIGA/EIGA) for powder in gas-turbines (`vigaeiga-atomizers`) [hypothesis, same_id]. Both chains have a node with the same node id (vigaeiga-atomizers).
- **VIM remelt feedstock and master alloy for atomization** (`superalloy-master-alloy`)
  - a shared input: Cobalt (superalloy grade) in gas-turbines (`cobalt`) [hypothesis, research]. Cobalt feeds both.
  - a shared input: Heavy-duty frame gas turbines (F/H class, simple and combined cycle) in gas-turbines (`gt-heavy-duty`) [hypothesis, research]. VIM master alloy and remelt stock is shared with jet engines.
  - the same product: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. Aero chain lists VIM remelt feedstock and master alloy for atomization; same furnaces.
  - shared equipment: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. Same VIM furnace builders.
- **Isothermal forging dies (TZM molybdenum and nickel alloy)** (`isothermal-dies-tzm`)
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Gas turbine disk forging uses the same press class and tooling.
  - a shared input: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Molybdenum hot-zone parts draw on the same refractory metal makers.
  - one is made from the other: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. TZM dies are made from the same Mo powder and mill capacity
  - a shared input: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Same molybdenum powder, sintering and rolling capacity feeds TZM plate.
  - competing uses: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, research]. Elmet, a maker of jet-engine isothermal dies, is also the main US powder expander, so defense and aero demand compete for the same non-Chinese tungsten.
  - the same makers: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. TZM/molybdenum makers (Plansee, Elmet) also make hot-zone moly parts.
  - competing uses: Hydrogen sintering furnaces, swaging and rolling lines for W and Mo in rare-earth-magnets (`hydrogen-sintering-swaging-rolling-wm`) [hypothesis, research]. TZM Mo dies are made on the same sintering, swaging and rolling lines.
- **Heavy forged/cast press frames, cylinders and large hydraulics** (`press-fabrication-heavy-castings`)
  - shared equipment: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, research]. Heavy forging presses for power-turbine disks and rotors need the same frames, cylinders and builders (Siempelkamp, Schuler, Lasco, JSW).
  - the same makers: Horizontal extrusion presses (10-30 MN class, multi-strand) in cooling (`mpe-extrusion-presses`) [hypothesis, research]. Extrusion presses use similar heavy frames and cylinders; Danieli is named in both.
- **Induction and resistance heating systems for billets and dies** (`induction-heating-furnaces-forging`)
  - shared equipment: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Land-based turbine disks and rotors and aero-engine disks are forged on the same presses fed by the same induction billet heaters.
  - the same makers: Induction power supplies, PLC controls and oxygen/dew-point sensors in rare-earth-magnets (`furnace-controls-power-supplies`) [hypothesis, research]. Park-Ohio (NASDAQ:PKOH, Ajax Tocco) is already in the engine under the electrical-distribution chain. The node id is a guess and was not verified against the index file.
  - the same makers: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. Same induction equipment makers (Park-Ohio Ajax Tocco, inTEST Ambrell, Neturen, Inductotherm).
- **Primary magnesium metal (reductant for Kroll)** (`magnesium-metal`)
  - a shared input: Ferrosilicon, pig iron/scrap, electricity in electrical-distribution (`goes-ferrosilicon-power`) [hypothesis, research]. Pidgeon magnesium consumes ferrosilicon and cheap power, same inputs as grain-oriented electrical steel.
  - a shared input: Low-impurity magnesium hydroxide or magnesia feed (seawater/brine/brucite derived) in electrical-distribution (`seawater-magnesium-hydroxide`) [hypothesis, research]. Seawater and brine magnesium feed is also the raw material for electrolytic magnesium.
- **Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells** (`kroll-reactors-distillation`)
  - shared equipment: Vacuum distillation and reduction furnaces with tantalum crucibles in rare-earth-magnets (`rare-earth-metal-vacuum-reduction-furnaces`) [hypothesis, research]. Vacuum distillation furnaces (ALD) are the same technology class as titanium Kroll distillation.
- **Natural and synthetic rutile and titanium slag** (`rutile-titanium-slag`)
  - a shared input: Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals in electrical-distribution (`goes-mgo-additives`) [hypothesis, research]. TiO2 pigment makers (Tronox and others) draw on the same titanium slag and rutile feedstock.
- **Chlorine** (`chlorine`)
  - the same product: Chlorine in rare-earth-magnets (`chlorine-for-pcl3`) [hypothesis, same_name]. Both chains have a node with the same name (chlorine).
  - a shared input: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Chlorine and chlor-alkali supply underlies HCl and caustic.
- **High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces** (`vacuum-pumping-systems-melt`)
  - the same product: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Melting-furnace vacuum pump trains for jet-engine superalloys use the same pumps.
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Overlapping vacuum pump vendors.
  - shared equipment: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Same superalloy melt and casting furnaces need these pump trains.
  - the same product: High-capacity vacuum pump trains in gas-turbines (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: Large water-cooled stainless vacuum chambers and pumping in gas-turbines (`water-cooled-vacuum-chambers`) [hypothesis, research]. Vacuum pump trains for melting furnaces; same pump makers
  - the same product: High-capacity vacuum pump trains in electrical-distribution (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same makers: Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies in ai-chips (`ebeam-uhv-vacuum-and-hv-supplies`) [hypothesis, research]. Pfeiffer (Busch) also supplies melting-furnace vacuum pumping.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Pfeiffer/Busch and Edwards-class pump makers also supply vacuum pump trains for melting furnaces.
  - the same product: Dry, oil-sealed and Roots vacuum pump trains in rare-earth-magnets (`dry-roots-vacuum-pump-trains`) [hypothesis, research]. Same high-capacity Roots and dry/oil pump trains for melting furnaces; same makers (Atlas Copco, Busch, Ebara, ULVAC).
  - a shared input: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. Strip casters need large vacuum pumping systems from Leybold/Edwards/Pfeiffer, Ebara and ULVAC. These are the same pump makers as in melt furnaces for superalloys.
  - competing uses: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Large vacuum pump trains for strip casters and sintering compete with melt furnaces for the same pump vendors.
  - the same product: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. High-capacity Roots/dry/oil pump trains for melting furnaces are the same product class as those used on superalloy VIM/VAR furnaces; same vendors (Edwards, Leybold, Busch, Ebara).
  - the same product: High-vacuum pumps and hydrogen-safe systems in rare-earth-magnets (`vacuum-pumping-systems-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumping-systems-melt).
  - the same product: Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills in rare-earth-magnets (`vacuum-pumps-magnet-furnaces`) [hypothesis, research]. Same Roots/dry pump trains for melting furnaces; same makers.
- **High-current DC power supplies and controls for VAR/ESR arcs** (`high-current-dc-power-supplies`)
  - the same product: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. High-current DC supplies for VAR/ESR arcs use the same rectifier families and vendors.
- **Water-cooled copper crucibles, stingers and electron guns** (`copper-crucibles-electrodes`)
  - the same makers: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. Same furnace builders (ALD, Consarc, Retech) and same wear parts serve disk-grade superalloy and titanium remelting for power turbines
- **Arc control and process-monitoring software (drip-short, melt-rate control)** (`furnace-controls-software-var`)
  - the same product: Furnace controls, thermocouples and process software in gas-turbines (`furnace-controls-software-var`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-controls-software-var).
  - shared equipment: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. Same remelt furnaces and controls serve land-based turbine disks and blades. Node id is a hypothesis; check the gas-turbines chain index.
- **Heavy fabricated chambers and cranes for 20 t ingot furnaces** (`large-fabricated-vessels-melt`)
  - competing uses: Pressure vessels, multi-zone power and temperature controls in optical (`high-pressure-vessels-controls`) [hypothesis, research]. Heavy certified vessel fabrication shops and forgings serve both vacuum melting furnaces and high-pressure crystal growth furnaces; PVA TePla group (via ALD/AMETEK mentions in other nodes) overlaps.
  - the same product: Heavy fabricated chambers in gas-turbines (`large-fabricated-vessels-melt`) [hypothesis, same_id]. Both chains have a node with the same node id (large-fabricated-vessels-melt).
  - shared equipment: Vacuum arc and electroslag remelting furnaces (VAR/ESR) in gas-turbines (`vacuum-remelt-furnaces`) [hypothesis, research]. Same furnace families (ALD, Consarc) serve gas-turbine disk and casting alloys; node id name inferred from this chain, verify in the index.
  - the same product: Large water-cooled stainless vacuum chambers and pumping in gas-turbines (`water-cooled-vacuum-chambers`) [hypothesis, research]. Heavy fabricated vacuum chambers for melting furnaces
- **Vacuum induction and vacuum arc remelt furnaces (shared with superalloys)** (`vim-var-furnaces-bearing`)
  - shared equipment: Rotor wheels, discs, spacers and shafts (finished) in gas-turbines (`rotor-wheels-discs-shafts`) [hypothesis, research]. VIM/VAR/ESR furnaces (ALD, Consarc, Retech, ULVAC) used for disc ingot.
  - a shared input: Superalloy master alloy / VIM remelt ingot (cast and wrought grades) in gas-turbines (`superalloy-master-alloy`) [hypothesis, research]. VIM remelt feedstock for atomisation competes for the same furnaces.
  - the same product: Vacuum induction melting, DS/SX investment casting, VAR and ESR furnaces in gas-turbines (`vacuum-melting-casting-furnaces`) [hypothesis, research]. Same VIM, VAR and ESR furnaces and builders (ALD, Consarc, Retech, INTECO) serve superalloy melters for turbine disks and blades.
  - the same makers: Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces in electrical-distribution (`cucr-sintering-furnaces`) [hypothesis, research]. Vacuum arc melting furnaces for CuCr contact material come from the same small builder group.
  - competing uses: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. Vacuum melting engineering, build slots and vacuum components are shared between magnet alloy lines and aerospace or bearing-steel melting furnaces.
  - competing uses: Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) in rare-earth-magnets (`ndfeb-equipment-non-chinese-vendors`) [hypothesis, research]. Vacuum induction melting furnaces for aerospace alloys compete with magnet-line melting furnaces for the same builders.
  - the same makers: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. VIM furnace builders (ALD, Consarc, SECO/WARWICK, PVA TePla) also build NdFeB strip-cast furnaces, so the two chains compete for the same builders' engineering and delivery slots.
- **High-purity silicon nitride powder** (`si3n4-powder`)
  - a shared input: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. AMB depends on high-purity silicon nitride powder
  - the same product: High-purity silicon nitride powder in gas-turbines (`si3n4-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (si3n4-powder).
  - a shared input: Rotor containment sleeves (carbon fibre or Inconel), position sensors and ceramic touchdown bearings in cooling (`rotor-sleeve-sensors`) [hypothesis, research]. Si3N4 powder feeds ceramic bearing elements.
- **Hot isostatic presses and gas-pressure sintering furnaces for ceramics** (`hip-gps-ceramic-sintering`)
  - the same makers: Pressure vessels, multi-zone power and temperature controls in optical (`high-pressure-vessels-controls`) [hypothesis, research]. Kobe Steel (Kobelco) makes high-pressure isostatic presses and vessels for HIP; the same pressure-vessel know-how and heavy forging capacity underlies both.
  - shared equipment: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. Silicon nitride AMB substrates for power electronics are sintered in the same type of GPS furnace.
  - the same makers: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Quintus and similar isostatic press builders also make HIP.
  - the same makers: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Quintus and Kobe Steel build the HIP vessels used by HIP service shops for turbine castings and powder parts.
  - shared equipment: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Same hot-pressing and sintering equipment and technical-ceramics makers (CoorsTek, Morgan, CeramTec, Saint-Gobain).
- **Helium, nitrogen and argon inert gas supply** (`inert-process-gases-helium-nitrogen`)
  - a shared input: CAB furnace muffle, mesh belt and nitrogen supply in cooling (`cab-furnace-components`) [hypothesis, research]. Same industrial nitrogen supply base.
- **Zircon sand / zirconium oxychloride feedstock** (`zircon-sand`)
  - the same product: Zircon sand / zirconium oxychloride feedstock in gas-turbines (`zircon-sand`) [hypothesis, same_id]. Both chains have a node with the same node id (zircon-sand).
- **Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates)** (`heavy-ree-feedstock-ionic-clay-monazite`)
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Same heavy REE feedstock.
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in gas-turbines (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) in cooling (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-ree-feedstock-ionic-clay-monazite).
  - the same product: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) in rare-earth-magnets (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Same feedstock node, different end use.
  - the same product: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [verified, research]. The same heavy-REE feedstock node already exists in the aero-engines chain.
  - a shared input: Thorium and uranium residue handling and radioactive waste permits for monazite processing in rare-earth-magnets (`rare-earth-radioactive-residue-management`) [hypothesis, research]. Yttrium and heavy-rare-earth separation for aerospace coatings also depends on licensed monazite and xenotime processing.
  - a shared input: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Same heavy-rare-earth-bearing feedstock (MREC, xenotime, monazite) feeds both yttria and Dy and Tb separation.
- **Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation** (`rare-earth-solvent-extraction-equipment`)
  - shared equipment: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [verified, research]. Same solvent extraction banks needed to expand.
  - the same product: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation in gas-turbines (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
  - the same product: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Same mixer-settler banks, extractants and kilns for rare earth separation.
  - the same product: Calcination kilns and oxalate precipitation and filtration units in rare-earth-magnets (`calcination-kilns-oxalate-precip`) [hypothesis, research]. Aero-engines chain names the same kilns together with mixer-settlers for rare earth separation.
  - shared equipment: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. The same mixer-settler banks, extractants and calcination kilns are needed in the aero-engines and gas-turbines chains.
  - the same product: Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) in rare-earth-magnets (`mixer-settler-fabrication`) [hypothesis, research]. Same SX equipment for rare-earth separation (also gas-turbines chain).
  - the same product: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. Duplicate node for rare-earth extractant and SX hardware in aero-engines and gas-turbines chains.
  - shared equipment: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Mixer-settler banks and extractants are one system. Yttria for thermal-barrier coatings competes for the same SX circuits and extractants.
  - shared equipment: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Same mixer-settler banks, extractants and calcination kilns are needed for yttrium separation for thermal barrier coatings; the same Chinese-controlled know-how.
  - the same product: Solvent extraction mixer-settler banks and extractants in rare-earth-magnets (`rare-earth-solvent-extraction-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (rare-earth-solvent-extraction-equipment).
  - the same product: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. The same mixer-settler banks, extractants and calcination kilns. They compete for the same few designers.
  - the same product: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid in rare-earth-magnets (`ree-solvent-extraction-equipment-extractants`) [hypothesis, research]. Same mixer-settler banks and extractants.
  - the same product: Mixer-settler banks and SX plant engineering in rare-earth-magnets (`sx-mixer-settler-equipment`) [hypothesis, research]. Same SX equipment node.
- **Molybdenite concentrate from copper-moly mines** (`molybdenite-concentrate`)
  - the same product: Molybdenite concentrate from copper-moly mines in gas-turbines (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
  - a shared input: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Feedstock for rhenium recovery.
  - the same product: Molybdenite concentrate from copper-moly mines in rare-earth-magnets (`molybdenite-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate).
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Molybdenum for crucibles comes from molybdenite concentrate and roasted oxide.
- **Ion-exchange resins and scrubbing equipment for rhenium capture** (`rhenium-recovery-ion-exchange-resin`)
  - shared equipment: Rhenium (metal pellets, ammonium perrhenate) in gas-turbines (`rhenium`) [hypothesis, research]. Ion exchange resin and scrubbers capture rhenium.
  - the same product: Ion-exchange resins and scrubbing equipment for rhenium capture in gas-turbines (`rhenium-recovery-ion-exchange-resin`) [hypothesis, same_id]. Both chains have a node with the same node id (rhenium-recovery-ion-exchange-resin).
- **Melt crucibles, tundish and nozzle ceramics** (`induction-melting-crucibles-refractories`)
  - the same product: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. Melt crucible, tundish and nozzle ceramics (unpopulated).
  - the same product: VIM crucible and refractory liners in rare-earth-magnets (`vim-crucibles-refractories-input`) [hypothesis, research]. Melt-path ceramics for atomizers; same refractory houses.
- **High-purity argon gas** (`argon-gas`)
  - the same product: High-purity argon in gas-turbines (`argon-gas`) [hypothesis, same_id]. Both chains have a node with the same node id (argon-gas).
- **Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite)** (`heavy-rare-earth-ore-concentrate`)
  - a shared input: Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources in rare-earth-magnets (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Ionic clay, xenotime and monazite concentrate feeds both Dy/Tb for magnets and yttrium for engine coatings.
  - the same product: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [verified, research]. Heavy rare earth concentrate also feeds yttria/ytterbia for TBC and EBC powders; yttrium co-occurs in the same clays and xenotime.
  - the same product: Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) in rare-earth-magnets (`rare-earth-mining-concentrate`) [verified, research]. Same product.
- **Large gas-tight stainless and graphite-lined vacuum vessels and graphite hot zones** (`large-gas-tight-vacuum-vessels`)
  - the same product: Large vacuum vessel fabrication in rare-earth-magnets (`large-gas-tight-vacuum-vessels`) [hypothesis, same_id]. Both chains have a node with the same node id (large-gas-tight-vacuum-vessels).
- **Methyltrichlorosilane (MTS) precursor gas supply** (`methyltrichlorosilane-mts`)
  - the same product: Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor in optical (`methyltrichlorosilane-mts`) [hypothesis, same_id]. Both chains have a node with the same node id (methyltrichlorosilane-mts).
- **Vacuum pumps and chlorosilane exhaust scrubbing** (`vacuum-pumps-and-exhaust-scrubbers`)
  - the same product: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, research]. Chlorosilane exhaust scrubbing with vacuum pumps.
  - the same product: Vacuum pumps and halogen exhaust scrubbers in optical (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
  - the same product: Vacuum pumps and exhaust scrubbers in rare-earth-magnets (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
- **Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers)** (`high-purity-graphite-furnace-hot-zones`)
  - the same product: High-purity graphite furnace hot zones and heating elements in rare-earth-magnets (`high-purity-graphite-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-furnace-hot-zones).
  - a shared input: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. Graphite insulation and heating hot zones for vacuum furnaces come from the same graphite suppliers (SGL Carbon, Tokai Carbon).
- **YSZ ingots and powder** (`yttria-ysz-powder`)
  - the same product: Yttrium oxide and yttria-stabilized zirconia (YSZ) thermal barrier coating powder and ingot in gas-turbines (`yttria-ysz-powder`) [hypothesis, same_id]. Both chains have a node with the same node id (yttria-ysz-powder).
- **Vacuum chambers, electron guns and high-power supplies** (`custom-high-temp-vacuum-furnace-builders`)
  - the same product: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers in optical (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
  - the same makers: Halogen purification and graphitization furnaces in optical (`graphite-purification-furnaces`) [hypothesis, research]. Vacuum high-temperature furnace builders (ALD/AMG, Centorr, Nabertherm, Ipsen, SECO/WARWICK) overlap with graphite furnace vendors.
  - the same product: Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr) in rare-earth-magnets (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
  - the same makers: Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) in rare-earth-magnets (`ndfeb-equipment-non-chinese-vendors`) [hypothesis, research]. Same small group of vacuum furnace builders (ALD, SECO/WARWICK Retech, PVA TePla, Ipsen, Centorr) also serves jet-engine casting and melting furnaces, so magnet orders compete for their capacity.
- **5-axis milling, wire/sinker EDM and jig grinders for micron die making** (`tool-steel-edm-5axis-machines`)
  - shared equipment: Airfoil machining: creep-feed grinding, cooling-hole EDM/laser drilling, ECM, 5-axis blade milling in gas-turbines (`airfoil-machining`) [hypothesis, research]. Same classes of 5-axis mills, wire/sinker EDM and grinders; the same builders (Makino, Sodick, GF, Mitsubishi Electric) serve both chains and compete for the same capacity.
  - the same product: High-precision 5-axis milling, EDM and jig-grinding machines for die cutting in gas-turbines (`core-die-machining-equipment`) [hypothesis, research]. Same die-cutting machines for ceramic core tooling in jet engines
  - shared equipment: Premium ESR/vacuum-degassed H13 hot-work die steel blocks in cooling (`h13-esr-die-steel`) [hypothesis, research]. Die shops machine H13 blocks with EDM and 5-axis machines. This is the same kit the die-making step in both chains needs.
  - the same product: 5-axis milling, wire/sinker EDM and jig grinders for micron die making in cooling (`tool-steel-edm-5axis-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (tool-steel-edm-5axis-machines).
  - the same product: Precision wire EDM machines for die cutting in cooling (`wire-edm-machines`) [hypothesis, research]. Same wire/sinker EDM machine category used for micron die making
- **Hot-work tool steel blocks for dies** (`tool-steel-h13`)
  - the same product: Premium H13 hot-work tool steel for extrusion dies in cooling (`h13-die-steel`) [hypothesis, research]. Same H13 die steel blocks, used for aerospace forging and extrusion dies.
  - the same product: Premium ESR/vacuum-degassed H13 hot-work die steel blocks in cooling (`h13-esr-die-steel`) [hypothesis, research]. Same hot-work tool-steel blocks, used for forging dies in aero-engines.
- **Large pressure-vessel forgings and wire winding for HIP vessels** (`high-pressure-vessels-forgings`)
  - a shared input: Large cold isostatic presses (CIP) in optical (`graphite-cip-presses`) [hypothesis, research]. Large forged pressure-vessel steel is shared with HIP vessels.
  - the same product: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, research]. Same heavy pressure-vessel forging capability as HIP vessels (different size and use).
  - the same product: Large pressure-vessel forgings and wire winding for HIP vessels in gas-turbines (`high-pressure-vessels-forgings`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-vessels-forgings).
  - a shared input: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Large pressure-vessel forgings and wire winding are inputs to HIP vessels.
- **HIP toll processing services (Bodycote, Wallwork, Kittyhawk, ITS, OWL)** (`hip-services`)
  - the same product: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Same toll HIP service (Bodycote, Wallwork, Kittyhawk) serves jet-engine castings and IGT castings from the same vessels.
- **Molybdenum or graphite hot zones, argon compressors and controls for HIP** (`hip-furnace-heating-elements`)
  - the same product: Molybdenum or graphite hot zones, argon compressors and controls for HIP in gas-turbines (`hip-furnace-heating-elements`) [hypothesis, same_id]. Both chains have a node with the same node id (hip-furnace-heating-elements).
  - a shared input: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. Molybdenum or graphite hot zones and argon compressors for HIP.
- **Heavy extrusion and forging presses** (`forging-presses-ring-mills`)
  - the same product: Heavy forging presses, manipulators, ring-rolling mills and remelt-to-forge lines in gas-turbines (`forging-presses-ring-mills`) [hypothesis, same_id]. Both chains have a node with the same node id (forging-presses-ring-mills).
  - shared equipment: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Same heavy presses and manipulators.
  - shared equipment: Seamless rolled rings (superalloy, titanium, steel) in gas-turbines (`seamless-rolled-rings`) [hypothesis, research]. Same heavy presses and ring mills.
  - the same makers: Horizontal extrusion presses (10-30 MN class, multi-strand) in cooling (`mpe-extrusion-presses`) [hypothesis, research]. Heavy extrusion and forging presses come from the same few builders (Danieli, SMS group, CITIC Heavy, Schuler, Siempelkamp).
- **Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** (`isostatic-graphite-blocks-purification`)
  - a shared input: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same isostatic graphite blocks compete for the same pressing and graphitization capacity
  - the same product: High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD in optical (`high-purity-graphite-mandrels`) [hypothesis, research]. Same purified isostatic graphite blocks used for DS/SX and CVI furnace hot zones.
  - competing uses: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Isostatic blocks are the feedstock for machined heaters and shields; they compete for the same CIP and purification capacity.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - competing uses: PBN crucibles and high-purity graphite hot-zone parts in optical (`pbn-crucibles-graphite`) [hypothesis, research]. CVI/vacuum furnace hot zones use same blocks and purification capacity.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [verified, research]. Same blocks feeding CVI and furnace hot zones for jet engine parts.
  - the same product: High-purity isostatic graphite blocks (for moulds) in ai-chips (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - a shared input: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Fine-grain graphite for anodes competes with isostatic graphite for furnace parts
  - a shared input: Graphite hot zones and refractory crucibles for vacuum melting in rare-earth-magnets (`high-purity-graphite-furnace-hot-zones-magnet`) [hypothesis, research]. Same isostatic graphite blocks input.
  - the same product: Fine-grain and extruded graphite blocks for anodes and cell linings in rare-earth-magnets (`isostatic-graphite-anodes-cell-lining`) [hypothesis, research]. Same isostatic graphite blocks and the same makers (Toyo Tanso, Tokai, Mersen, SGL, POCO, Fangda), at coarser purity.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in rare-earth-magnets (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - a shared input: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Graphite anodes and cell linings come from isostatic or extruded graphite, the same material family as furnace graphite.
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Graphite anodes and linings come from isostatic or extruded graphite; same graphite makers and coke/pitch feed.
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. Isostatic graphite blocks are the raw input to graphite hot zones in both chains.
- **Graphite felt insulation and carbon-carbon composite baffles** (`graphite-felt-cc-composites`)
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in optical (`furnace-hot-zone-graphite-insulation`) [hypothesis, research]. Carbon felt and C/C composites share makers
  - the same product: Graphite felt insulation and carbon-carbon composites in optical (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - a shared input: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Graphite felt and C/C baffles are the insulation half of this part.
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. Same product mapped in the jet engine chain
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in rare-earth-magnets (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. Graphite felt insulation for hot zones.
- **Premium coke and binder pitch for isostatic graphite** (`needle-coke-pitch-isographite`)
  - the same product: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Premium coke and binder pitch for isostatic graphite
  - a shared input: High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD in optical (`high-purity-graphite-mandrels`) [hypothesis, research]. Same coke and pitch feedstock.
  - the same product: Premium coke and binder pitch for isostatic graphite in optical (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - shared equipment: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, research]. Same coker and calciner equipment base for isostatic graphite coke.
  - the same product: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite in gas-turbines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - a shared input: Fine-grain and extruded graphite blocks for anodes and cell linings in rare-earth-magnets (`isostatic-graphite-anodes-cell-lining`) [hypothesis, research]. Same coke and binder pitch inputs.
  - the same product: Premium coke and binder pitch for isostatic graphite in rare-earth-magnets (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - a shared input: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Needle/petroleum coke and pitch are the raw base for graphite.
- **Graphitisation furnaces, large cold isostatic presses and graphite machining** (`graphite-graphitisation-furnaces-cip-presses`)
  - the same product: Graphitisation furnaces and cold isostatic presses in optical (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same equipment node mapped in the jet engine chain; same graphite makers.
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces and cold isostatic presses in rare-earth-magnets (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - shared equipment: Fine-grain and extruded graphite blocks for anodes and cell linings in rare-earth-magnets (`isostatic-graphite-anodes-cell-lining`) [hypothesis, research]. Same graphitisation furnaces and cold isostatic presses.
- **Halogen purification and CVD SiC coating for graphite** (`cvd-sic-coating-and-purification`)
  - the same product: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. Same process node mapped for jet engines (CVI furnace hot zones).
- **TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy)** (`tzm-plate-billet`)
  - competing uses: Molybdenum oxide and hydrogen-reduced Mo powder in rare-earth-magnets (`molybdenum-oxide-powder-rare-earth`) [hypothesis, research]. TZM and Mo plate and billet draw on the same Mo powder capacity.
  - the same product: TZM and molybdenum plate and billet in rare-earth-magnets (`tzm-plate-billet`) [hypothesis, same_id]. Both chains have a node with the same node id (tzm-plate-billet).
  - a shared input: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. Molybdenum and TZM plate is the input to all-metal hot zones; Elmet and Plansee supply both.
- **Molybdenum and tungsten powder, sintering and rolling capacity** (`mo-w-powder-sintering-capacity`)
  - the same product: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Identical node mapped in the jet-engine chain
  - the same product: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, research]. Mo/W powder and sintering capacity in the jet-engine chain draws on the same APT, powder makers and China dependence.
  - a shared input: Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals in electrical-distribution (`mo-mn-metallization-paste`) [hypothesis, research]. Same molybdenum powder industry (Plansee/GTP, A.L.M.T., Jinduicheng, Elmet); Elmet reports molybdenum powder product demand in medical and missile end markets rising.
  - the same makers: Hydrogen sintering furnaces, swaging and rolling lines for W and Mo in rare-earth-magnets (`hydrogen-sintering-swaging-rolling-wm`) [hypothesis, research]. Same W/Mo powder, sintering and rolling capacity at Plansee, Elmet and GTP competes for the same lines as magnet-chain cathodes.
  - the same product: Molybdenum oxide and hydrogen-reduced Mo powder in rare-earth-magnets (`molybdenum-oxide-powder-rare-earth`) [hypothesis, research]. Same Mo/W powder and sintering step, with the same makers (Plansee, Elmet, Jinduicheng).
  - a shared input: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Mo/W worked parts for cells come from the same powder and sintering capacity (Plansee, Elmet). The cell use is an inference.
  - the same product: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Mo/W powder, sintering and rolling capacity is the same process that makes cathodes and crucibles.
- **Molybdenum oxide from concentrate (mined molybdenite)** (`molybdenum-concentrate-roasting`)
  - a shared input: Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals in electrical-distribution (`mo-mn-metallization-paste`) [hypothesis, research]. Molybdenum oxide from roasting is the upstream feed to hydrogen-reduced powder.
  - the same product: Molybdenum oxide and hydrogen-reduced Mo powder in rare-earth-magnets (`molybdenum-oxide-powder-rare-earth`) [hypothesis, research]. Roasting concentrate to molybdenum oxide is the upstream step for this part.
- **Precision cast iron housings and machined lobe rotors for Roots and screw pumps** (`pump-rotor-housing-castings`)
  - the same product: Precision cast pump housings and rotors in gas-turbines (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
  - the same product: Precision cast pump housings and rotors in rare-earth-magnets (`pump-rotor-housing-castings`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-rotor-housing-castings).
- **Vacuum pump oils and PFPE fluids** (`vacuum-pump-fluids`)
  - the same product: Vacuum pump oils and diffusion pump fluids in gas-turbines (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
  - the same product: Vacuum pump oils and diffusion pump fluids in rare-earth-magnets (`vacuum-pump-fluids`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-fluids).
- **Precision rotor profile grinding and balancing machines** (`rotor-grinding-machines`)
  - shared equipment: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Rotor balancing machines are shared.
- **Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263)** (`combustor-sheet-alloys`)
  - a shared input: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Same Hastelloy X / Haynes 230 / Nimonic 263 sheet competes for mill capacity with jet engine combustors.
  - the same product: Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) in gas-turbines (`combustor-sheet-alloys`) [verified, research]. Same Hastelloy X/Haynes 230/Nimonic 263 sheet used in jet-engine combustors; aero and industrial turbines compete for the same mill capacity.
- **Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles** (`metal-am-powder-bed-machines`)
  - shared equipment: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Additively made fuel nozzles use the same powder-bed machines and cobalt-chrome/nickel powders.
  - the same product: Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles in gas-turbines (`metal-am-powder-bed-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (metal-am-powder-bed-machines).
- **5-axis and linear-friction/milling and electrochemical machining equipment for blisks** (`five-axis-blisk-machining`)
  - shared equipment: Compressor blades and vanes in gas-turbines (`compressor-airfoils`) [hypothesis, research]. 5-axis machining capacity competes with jet engine blisk machining.
  - the same product: 5-axis machining centres in gas-turbines (`five-axis-blisk-machining`) [hypothesis, same_id]. Both chains have a node with the same node id (five-axis-blisk-machining).
- **Samarium-cobalt magnets for torque motors and resolvers** (`smco-magnets-torque-motors`)
  - the same product: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. SmCo magnets for aerospace torque motors compete for the same scarce non-China SmCo capacity.
  - one is made from the other: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. SmCo magnets made from this cobalt go into jet-engine torque motors and actuators.
  - the same product: Defense and aerospace motors, actuators and guidance systems in rare-earth-magnets (`defense-aerospace-actuators`) [hypothesis, research]. Defense and engine actuators share the same SmCo supply base and the same qualification demands.
  - a shared input: Magnet machining, coating, grain-boundary diffusion and magnetising in rare-earth-magnets (`magnet-finishing-coating-machining`) [hypothesis, research]. SmCo parts also need precision grinding; SmCo cannot be plated the same way and is often left bare or coated.
  - competing uses: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [hypothesis, research]. SmCo is not replaced by iron nitride or ferrite at high temperature; no evidence found of SmCo recycling at scale.
  - competing uses: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Different alloy (SmCo) but shares ex-China metallization and vacuum melting know-how and defense funding.
  - one is made from the other: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Samarium oxide from separation becomes samarium metal and SmCo magnets for aircraft torque motors; MP and Energy Fuels both split out Sm-rich concentrates.
  - one is made from the other: Samarium oxide and samarium metal in rare-earth-magnets (`samarium-oxide-metal`) [hypothesis, research]. Jet-engine chain depends on samarium-cobalt torque motors and actuators; this node supplies the samarium in that magnet (node id not verified in index, check all_nodes.json for the exact SmCo node).
  - competing uses: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. SmCo is the high-temperature alternative; shares Arnold and heavy rare earth separation capacity, and samarium is under the same Chinese licensing regime.
  - the same product: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [verified, research]. Torque motors and actuators in jet engines use the same SmCo magnets as defense actuators. Both depend on Chinese-controlled samarium.
- **Five-axis blisk milling, ECM and inspection equipment** (`five-axis-machining-blisk`)
  - the same makers: High-speed impeller machining and rotor balancing equipment in cooling (`precision-machining-balancing`) [hypothesis, research]. Same class of 5-axis machine for blisks and impellers; Starrag and DMG Mori named there.
- **Acoustic silencers and inlet/exhaust ducting for engine test cells** (`acoustic-silencers-test-cell`)
  - the same makers: Inlet filtration, exhaust systems, silencers and SCR/CO emissions control in gas-turbines (`inlet-exhaust-emissions`) [hypothesis, research]. Same product family (silencers and ducting) and overlapping fabricators such as Donaldson, Camfil.
- **High-power fibre and diode lasers (laser cladding sources)** (`high-power-fibre-lasers`)
  - the same product: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [hypothesis, research]. Same kW-class fibre laser sources, used there for laser cladding.
- **Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys)** (`thermal-spray-powders`)
  - a shared input: MCrAlY bond coat powders and diffusion aluminide / platinum-aluminide coatings in gas-turbines (`mcraly-bond-coats`) [hypothesis, research]. MCrAlY powders are thermal spray powders from the same atomisers
  - the same makers: Zinc wire/flux and in-line zinc arc-spray (or Zn flux coating) systems for MPE tube in cooling (`zinc-arc-spray`) [hypothesis, research]. Thermal-spray equipment makers (Oerlikon Metco, Sulzer, Linde AMT) also supply arc-spray hardware; different product, same industrial base.
- **Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** (`vacuum-furnace-hot-zones`)
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in optical (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - one is made from the other: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Hot-zone parts are made from this powder and mill product
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in electrical-distribution (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in cooling (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Same vacuum-furnace hot-zone product; same graphite and molybdenum supplier pool.
  - a shared input: Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment in rare-earth-magnets (`hydrogen-processing-hpms-equipment`) [hypothesis, research]. Vacuum furnace hot zones and pumps are also inputs here.
  - shared equipment: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Sintering furnaces need graphite or molybdenum hot zones, pumps and heaters like the vacuum furnaces in jet engine and other chains; the same builders and hot-zone suppliers compete for them.
  - a shared input: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Graphite or molybdenum hot zones, pumps and heaters for magnet sintering furnaces come from the same suppliers.
  - a shared input: Japanese and European vacuum furnace and jet mill builders in rare-earth-magnets (`ndfeb-ex-china-equipment-builders`) [hypothesis, research]. Graphite or molybdenum hot zones, pumps and heating elements are inputs to magnet sintering furnaces as well.
  - the same makers: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Mo/W and graphite hot-zone makers (Plansee, Mersen) also make cell parts.
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. The aero-engine chain has a node with the identical name; same hot-zone supply base.
- **X-ray tubes and flat-panel detectors for industrial CT** (`industrial-ct-xray-sources`)
  - a shared input: NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection in gas-turbines (`ndt-ct-inspection`) [hypothesis, research]. X-ray tubes and flat-panel detectors feed CT systems.
- **Repair-cell integrators and OEM-approved process licences (Liburdi, Chromalloy, Sulzer)** (`repair-cell-integrators`)
  - the same makers: Combustion hardware: liners, transition pieces, fuel nozzles (DLN) in gas-turbines (`combustion-hardware`) [hypothesis, research]. Chromalloy, Sulzer and Liburdi repair combustion hardware for both fleets.
- **Petroleum and pitch coke, binder pitch** (`petroleum-needle-coke`)
  - the same product: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Petroleum and pitch coke, binder pitch for graphite
  - the same product: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, research]. Same premium coke whose capacity this equipment adds.
- **Cold isostatic presses and Acheson or LWG graphitisation furnaces** (`isostatic-graphite-presses-graphitisation-furnaces`)
  - the same product: Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite in optical (`cip-presses-graphite-forming`) [hypothesis, research]. Same equipment mapped in aero-engines chain.
  - the same product: Large cold isostatic presses (CIP) in optical (`graphite-cip-presses`) [hypothesis, research]. Same CIP equipment.
  - the same product: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Cold isostatic presses and Acheson graphitisation furnaces.
- **Halogen purification furnaces** (`graphite-purification-halogen`)
  - shared equipment: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. Halogen purification furnaces.
  - the same product: Halogen purification furnaces in gas-turbines (`graphite-purification-halogen`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-purification-halogen).
- **Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners** (`epoxy-base-resins-amine-hardeners`)
  - a shared input: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Same epoxy base resin makers.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Same base epoxy resins from the same large producers.
- **Epichlorohydrin, bisphenol A and phenol/aniline feedstocks** (`epichlorohydrin-bisphenol-a`)
  - the same product: Epichlorohydrin and bisphenol A feedstock in electrical-distribution (`epichlorohydrin-bisphenol-a`) [hypothesis, same_id]. Both chains have a node with the same node id (epichlorohydrin-bisphenol-a).
- **Photocurable ceramic slurry (silica/alumina/zircon in resin)** (`photocurable-ceramic-slurry`)
  - the same product: Ceramic additive printers and slurries in gas-turbines (`core-3d-printers`) [hypothesis, research]. Same photocurable ceramic slurry
  - a shared input: Ceramic core injection tooling and additive core printers in gas-turbines (`core-tooling-am`) [hypothesis, research]. Printed cores need photocurable ceramic slurry.
  - the same product: Photocurable ceramic slurry (silica/alumina/zircon in resin) in gas-turbines (`photocurable-ceramic-slurry`) [hypothesis, same_id]. Both chains have a node with the same node id (photocurable-ceramic-slurry).
- **Debinding and high-temperature sintering furnaces** (`debinding-sintering-furnaces`)
  - the same product: High-temperature sintering furnaces in gas-turbines (`debinding-sintering-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (debinding-sintering-furnaces).
  - shared equipment: Spray-drying, sintering and plasma densification equipment for YSZ powder in gas-turbines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. High-temperature sintering furnaces are the same class of equipment.
  - shared equipment: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. High-temperature vacuum sintering furnaces overlap.
- **Industrial X-ray tubes and flat-panel detectors** (`xray-tubes-detectors`)
  - a shared input: NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection in gas-turbines (`ndt-ct-inspection`) [hypothesis, research]. Same tubes and detectors.
  - the same product: Industrial X-ray tubes and flat-panel detectors in gas-turbines (`xray-tubes-detectors`) [hypothesis, same_id]. Both chains have a node with the same node id (xray-tubes-detectors).
- **High-purity quartz sand and lump** (`high-purity-quartz-sand`)
  - a shared input: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. High-purity quartz sand is the feed.
  - the same product: High-purity quartz sand and lump in gas-turbines (`high-purity-quartz-sand`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-quartz-sand).
- **Electric arc fusion furnaces, mills and classifiers** (`fused-silica-melting-furnaces`)
  - the same product: Quartz fusion furnaces and glass-working lathes in optical (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
  - shared equipment: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Arc fusion furnaces, mills and classifiers are the same equipment.
  - the same product: Electric arc fusion furnaces, mills and classifiers in gas-turbines (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
- **Graphite heaters, insulation and high-pressure vessel steel forgings** (`graphite-heating-elements-insulation`)
  - the same product: Large high-pressure vessel forgings and wire-winding for CIP frames in gas-turbines (`large-pressure-vessel-forgings`) [hypothesis, research]. Names high-pressure vessel steel forgings as an input.
- **Yttria and ytterbia rare-earth oxides** (`yttria-rare-earth-oxides`)
  - a shared input: Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals in electrical-distribution (`goes-mgo-additives`) [hypothesis, research]. Rare-earth oxides used as GOES additives come from the same Chinese separators and from Neo, Shin-Etsu and Lynas.
- **Industrial X-ray and CT inspection systems for powder, cans and billet** (`powder-ct-xray-inspection`)
  - shared equipment: NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection in gas-turbines (`ndt-ct-inspection`) [hypothesis, research]. Same family of X-ray and CT systems used for powder, cans and billet.
- **Molybdenite concentrate roaster off-gas (rhenium feedstock)** (`molybdenite-concentrate-roaster-gas`)
  - the same product: Molybdenite concentrate roaster off-gas (rhenium feedstock) in gas-turbines (`molybdenite-concentrate-roaster-gas`) [hypothesis, same_id]. Both chains have a node with the same node id (molybdenite-concentrate-roaster-gas).
- **Nuclear-grade zirconium feed (hafnium source)** (`zirconium-hafnium-nuclear-zirconium-feed`)
  - the same product: Nuclear-grade zirconium feed (hafnium source) in gas-turbines (`zirconium-hafnium-nuclear-zirconium-feed`) [hypothesis, same_id]. Both chains have a node with the same node id (zirconium-hafnium-nuclear-zirconium-feed).
- **Strong-base ion-exchange resins** (`ion-exchange-resins`)
  - the same product: Ion-exchange and chromatography resins for rare earth separation in rare-earth-magnets (`ion-exchange-resins`) [hypothesis, same_id]. Both chains have a node with the same node id (ion-exchange-resins).
  - a shared input: Acid leaching, solvent-extraction circuits and reagents for long-loop recycling in rare-earth-magnets (`recycling-hydromet-reagents-equipment`) [hypothesis, research]. Ion-exchange or chromatographic separation (ReElement's route) uses specialty resins from Purolite, LANXESS, DuPont.
- **Vacuum, hydrogen and electron-beam furnaces** (`vacuum-hydrogen-furnaces`)
  - the same makers: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. ALD also builds vacuum and electron-beam furnaces.
  - the same makers: Vacuum brazing and metallizing (H2 wet atmosphere) furnaces in electrical-distribution (`vacuum-brazing-furnaces`) [hypothesis, research]. Vacuum and hydrogen furnaces from overlapping builders.
  - the same makers: Hydrogen decrepitation and demagnetising furnaces for scrap in rare-earth-magnets (`demagnetisation-hydrogen-processing-furnaces`) [hypothesis, research]. Vacuum and hydrogen furnace builders (SECO/WARWICK, ALD/AMG, Centorr, Ipsen, Nabertherm) are the same class of builder that could supply HD vessels.
  - the same makers: Hydrogen processing of magnet scrap (HPMS) furnaces and powder-handling equipment in rare-earth-magnets (`hydrogen-processing-hpms-equipment`) [hypothesis, research]. Same class of vacuum/hydrogen furnace builders; Centorr Vacuum Industries (AMETEK) appears in both chains.
  - the same makers: Custom vacuum chamber fabrication and engineering capacity in rare-earth-magnets (`magnet-line-fabrication-capacity`) [hypothesis, research]. ALD Vacuum Technologies (AMG), Ipsen and Centorr also build vacuum furnaces for aerospace heat treatment and melting. Node id not checked in the index file, so I could not confirm it exists. Class: hypothesis.
  - the same product: Vacuum, hydrogen and electron-beam furnaces in rare-earth-magnets (`vacuum-hydrogen-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-hydrogen-furnaces).
- **Hydrometallurgy and solvent-extraction plant engineering** (`solvent-extraction-plant-engineering`)
  - shared equipment: Electrolysis and acid-leach refining lines for indium reclaim in optical (`indium-electrolytic-refining-equipment`) [hypothesis, research]. Generic solvent-extraction hydromet plant engineers could also build indium reclaim lines.
  - shared equipment: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. SX plant engineering (Metso) serves REE circuits.
  - shared equipment: Acid leaching, solvent-extraction circuits and reagents for long-loop recycling in rare-earth-magnets (`recycling-hydromet-reagents-equipment`) [hypothesis, research]. Hydrometallurgy and SX plant engineers (e.g. Metso) serve both rhenium and rare-earth circuits.
  - the same makers: Solvent extraction mixer-settler banks, extractants (P507/PC88A, Cyanex) and HCl/oxalic acid in rare-earth-magnets (`ree-solvent-extraction-equipment-extractants`) [hypothesis, research]. SX plant engineers (Metso etc.) serve hafnium/rhenium and could serve REE (hypothesis).
  - the same product: Hydrometallurgy and solvent-extraction plant engineering and mixer-settler fabrication in rare-earth-magnets (`solvent-extraction-plant-engineering`) [hypothesis, same_id]. Both chains have a node with the same node id (solvent-extraction-plant-engineering).
- **Nickel, cobalt, rhenium primary metals** (`nickel-cobalt-feed`)
  - a shared input: Solid-solution nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230/282, Nimonic 263) in gas-turbines (`combustor-sheet-alloys`) [hypothesis, research]. Nickel, cobalt, chromium, molybdenum feed.
  - the same product: Nickel, cobalt, chromium, molybdenum and tungsten raw metals in gas-turbines (`nickel-cobalt-feed`) [hypothesis, same_id]. Both chains have a node with the same node id (nickel-cobalt-feed).
- **Vacuum induction melting furnaces** (`vim-furnaces`)
  - competing uses: Chinese strip caster, HD furnace and field press builders (unnamed) in rare-earth-magnets (`ndfeb-equipment-chinese-builders`) [hypothesis, research]. Vacuum induction melting furnaces for superalloys and for rare-earth alloy strip casting draw on the same few builders.
- **Isostatic presses and high-temperature kilns for oxide ceramics** (`isostatic-presses-kilns-ceramics`)
  - the same product: Isostatic presses and high-temperature kilns for oxide ceramics in rare-earth-magnets (`isostatic-presses-kilns-ceramics`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-presses-kilns-ceramics).
  - shared equipment: VIM crucible and refractory liners in rare-earth-magnets (`vim-crucibles-refractories-input`) [hypothesis, research]. Same presses and kilns make high-purity oxide crucibles.
- **Large water-cooled vacuum chambers, high-power induction power supplies and furnace controls** (`large-vacuum-chambers-controls`)
  - the same product: Large water-cooled vacuum chambers, high-power induction power supplies and furnace control software in gas-turbines (`large-vacuum-chambers-controls`) [hypothesis, same_id]. Both chains have a node with the same node id (large-vacuum-chambers-controls).
- **Graphite hot-zone parts** (`furnace-hot-zone-graphite-heaters`)
  - the same product: High-purity graphite heaters, insulation and baffles for DS/SX hot zones in gas-turbines (`furnace-hot-zone-graphite-heaters`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-hot-zone-graphite-heaters).
- **Zircon-bearing heavy mineral sands concentrate and primary zircon** (`heavy-mineral-sands-zircon-concentrate`)
  - the same product: Zircon-bearing heavy mineral sands concentrate and primary zircon in gas-turbines (`heavy-mineral-sands-zircon-concentrate`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-mineral-sands-zircon-concentrate).
  - a shared input: Rare earth mining and concentrate (bastnasite, monazite from mineral sands, ionic clays, xenotime) in rare-earth-magnets (`rare-earth-mining-concentrate`) [verified, research]. Monazite is a by-product of the titanium and zircon mineral-sands operations (Tronox, Chemours) that also feed zircon for investment casting. Tronox and Chemours text confirms monazite as a minor co-product.
- **Calcining kilns, micronizing mills and classifiers for zircon flour** (`zircon-calcining-milling-equipment`)
  - the same product: Calcining kilns, micronizing mills and classifiers for zircon flour in gas-turbines (`zircon-calcining-milling-equipment`) [verified, research]. Identical node in the aero-engines chain, serving the same calcined zircon flour for blade-casting shells.
- **Pressure-vessel steel plate, forgings and heads** (`pressure-vessel-steel-plate`)
  - a shared input: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, research]. Both need pressure-vessel steel plate and forgings.
  - the same product: Pressure-vessel steel plate and forgings in optical (`pressure-vessel-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (pressure-vessel-steel-plate).
- **Large pressure-vessel welding and ASME code fabrication shops** (`pressure-vessel-fabrication`)
  - the same product: Heavy vessel fabrication and machining shops in optical (`pressure-vessel-fabrication`) [hypothesis, same_id]. Both chains have a node with the same node id (pressure-vessel-fabrication).
- **Oxygen-free copper and CuCrZr alloy plate, forgings and tube** (`ofhc-copper-cucrzr`)
  - one is made from the other: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr in electrical-distribution (`cr-powder`) [hypothesis, research]. Sirui sells both CuCr contacts and CrZrCu alloy, which draw on the same chromium and copper feed.
  - a shared input: Direct-to-chip cold plates and loop manifolds in cooling (`cold-plates`) [hypothesis, research]. Oxygen-free copper plate competes for the same OFHC copper supply base.
  - the same product: Oxygen-free copper and CuCrZr alloy plate, forgings and tube in rare-earth-magnets (`ofhc-copper-cucrzr`) [hypothesis, same_id]. Both chains have a node with the same node id (ofhc-copper-cucrzr).
  - a shared input: Water-cooled copper chill wheels (precision copper alloy forgings with internal channels) in rare-earth-magnets (`water-cooled-copper-chill-wheels`) [hypothesis, research]. The aero-engines chain maps oxygen-free copper and CuCrZr forgings. Chill wheels probably use a similar copper alloy, but this is unconfirmed.
- **Boron oxide/boron carbide feed for BCl3** (`boron-oxide-chlorination-feed`)
  - a shared input: Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) in electrical-distribution (`separator-additives`) [hypothesis, research]. Boron compounds (boric acid and borates from the same few producers such as Rio Tinto, Eti Maden, ICL) feed both. The competing demand is tiny.
- **High-current IGBT and SiC MOSFET power modules** (`sic-igbt-power-modules`)
  - the same product: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, research]. Same power-module node appears in the jet-engine chain.
  - the same product: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) in gas-turbines (`module-packaging-equipment`) [hypothesis, research]. Duplicate parent node in jet-engine chain.
  - the same product: High-current IGBT and SiC MOSFET power modules (1200V and above) in gas-turbines (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
  - the same product: 4H-SiC substrates (150/200 mm) in gas-turbines (`sic-substrates`) [hypothesis, research]. Same SiC power module parent, same substrate input.
  - a shared input: Variable frequency drives and motor controls in cooling (`vfd`) [hypothesis, research]. Same IGBT/SiC power module product.
  - a shared input: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. Traction inverters use SiC/IGBT power modules, the same part family.
  - the same product: High-current IGBT and SiC power modules in rare-earth-magnets (`sic-igbt-power-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (sic-igbt-power-modules).
- **Rectifier/induction power supply expertise (shared)** (`mf-induction-power-supplies`)
  - the same product: High-power medium-frequency induction power supplies (IGBT/SiC inverters) in gas-turbines (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: Medium-frequency induction power supplies in cooling (`mf-induction-power-supplies`) [hypothesis, same_id]. Both chains have a node with the same node id (mf-induction-power-supplies).
  - the same product: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. Medium-frequency induction supplies for VIM are the same product.
  - the same product: Induction power supplies and furnace controls in rare-earth-magnets (`induction-power-supplies`) [hypothesis, research]. Same product used in vacuum induction melting for jet-engine alloys.
  - the same product: Medium-frequency induction power supplies in rare-earth-magnets (`mf-induction-power-supplies`) [hypothesis, research]. Same product mapped in the jet engine chain (superalloy vacuum induction melting).
- **Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors)** (`igbt-power-modules-inverters`)
  - the same product: IGBT/SiC power modules, resonant capacitors and rectifiers in rare-earth-magnets (`igbt-power-modules-inverters`) [hypothesis, same_id]. Both chains have a node with the same node id (igbt-power-modules-inverters).
  - a shared input: Induction power supplies and furnace controls in rare-earth-magnets (`induction-power-supplies`) [hypothesis, research]. Both use IGBT/SiC power modules and capacitors; these compete for the same power-semiconductor capacity.
- **Water-cooled copper tube and coil fabrication** (`copper-tube-coils`)
  - the same product: Water-cooled copper tube and coil fabrication in rare-earth-magnets (`copper-tube-coils`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-tube-coils).
- **Heavy carbon and stainless steel plate** (`stainless-carbon-steel-plate`)
  - a shared input: Inlet filtration, exhaust systems, silencers and SCR/CO emissions control in gas-turbines (`inlet-exhaust-emissions`) [hypothesis, research]. Heavy carbon and stainless plate is the main fabrication input.
  - the same product: Heavy carbon and stainless steel plate in gas-turbines (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
  - the same product: Carbon steel plate and sheet for tanks and radiators in electrical-distribution (`stainless-carbon-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-carbon-steel-plate).
- **Very large steel ingots, castings and forgings (100+ tonne pieces)** (`large-steel-castings-forgings-heavy`)
  - competing uses: Casings, exhaust frames and structural rings in gas-turbines (`casings-frames`) [hypothesis, research]. Very large steel castings and forgings (Japan Steel Works, Kobe Steel, China First Heavy, China National Erzhong) are the same scarce heavy-foundry pool.
  - competing uses: Generator retaining rings (18Mn18Cr non-magnetic steel) and generator rotor forgings in gas-turbines (`generator-retaining-rings`) [hypothesis, research]. Large forgemasters (Saarschmiede, JSW, Aubert & Duval) also serve aerospace; check exact node id in index file.
  - the same makers: Large superalloy and alloy-steel rotor forgings (wheels, discs, shafts, generator rotors) in gas-turbines (`large-forgings`) [hypothesis, research]. Very large steel ingots and forgings use the same heavy presses.
  - the same product: Very large steel ingots, castings and forgings (100+ tonne pieces) in gas-turbines (`large-steel-castings-forgings-heavy`) [hypothesis, same_id]. Both chains have a node with the same node id (large-steel-castings-forgings-heavy).
- **High-pressure hydraulic pumps, valves and accumulators** (`high-pressure-hydraulic-pumps-valves`)
  - the same product: High-pressure pumps, intensifiers and valves in optical (`high-pressure-hydraulic-pumps-valves`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-hydraulic-pumps-valves).
- **Very large vertical lathes, boring mills and heat-treat furnaces** (`heavy-machining-boring-mills`)
  - shared equipment: Casings, exhaust frames and structural rings in gas-turbines (`casings-frames`) [hypothesis, research]. Casings need very large vertical lathes and boring mills.
  - the same product: Very large vertical lathes, boring mills and heat-treat furnaces in gas-turbines (`heavy-machining-boring-mills`) [hypothesis, same_id]. Both chains have a node with the same node id (heavy-machining-boring-mills).
- **Large 5-axis gantry machining centres for mould cutting** (`large-5-axis-machining-centres`)
  - the same makers: High-precision 5-axis milling, EDM and jig-grinding machines for die cutting in gas-turbines (`core-die-machining-equipment`) [hypothesis, research]. 5-axis machining centres from the same builders
  - competing uses: High-speed impeller machining and rotor balancing equipment in cooling (`precision-machining-balancing`) [hypothesis, research]. Aero engine makers compete for the same 5-axis machine capacity.
- **Chlorine and calcined petroleum coke** (`chlorine-petroleum-coke`)
  - competing uses: Fine calcined coke filler and coal-tar/petroleum pitch binder in optical (`graphite-calcined-coke-pitch-binder`) [hypothesis, research]. Calcined coke also used in chlor/TiO2 and aluminum anodes, competing for coke
- **Perfluoropolyether (PFPE) pump oils and greases for corrosive-service pumps** (`pfpe-vacuum-pump-lubricants`)
  - the same product: PFPE pump oils and greases for corrosive service in optical (`pfpe-vacuum-pump-lubricants`) [hypothesis, same_id]. Both chains have a node with the same node id (pfpe-vacuum-pump-lubricants).
- **Corrosion-resistant coated or Ni-alloy pump rotors and housings** (`corrosion-resistant-pump-castings-and-rotors`)
  - the same product: Corrosion-resistant pumps and agitators in rare-earth-magnets (`corrosion-resistant-pump-castings-and-rotors`) [hypothesis, same_id]. Both chains have a node with the same node id (corrosion-resistant-pump-castings-and-rotors).
  - a shared input: Mixer-settler tanks, pumps and corrosion-resistant fabrication (FRP, HDPE, lined steel) in rare-earth-magnets (`mixer-settler-fabrication`) [hypothesis, research]. Corrosion-resistant pumps are an input to SX banks.
- **Pump assembly and helium-leak test equipment** (`pump-and-abatement-assembly-test-equipment`)
  - the same product: Pump assembly and helium-leak test equipment in optical (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).
  - the same product: Pump assembly and helium-leak test equipment in rare-earth-magnets (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).


## Public small and unknown-cap makers (under $2B)

| Company | Listing | [note kept private] | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | sx-turbine-blades-aero | keep | Investment-cast superalloy turbine airfoils (SX/DS/equiaxed blades and vanes), captive ceramic cores and coatings for ai | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | sx-turbine-blades-aero | keep | Turbine airfoils and structural castings for aerospace and IGT; in-house superalloy melting; sells superalloy externally | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | rotating-disks-llp | keep | Seamless rolled rings and forged jet engine parts including rotating components | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| ATI Inc. (Allvac, ATI Forged Products incl. former Ladish) | NYSE:ATI | unknown (-) | rotating-disks-llp | keep | VIM/VAR superalloy ingot, powder alloys and precision forgings (disks, shafts) for jet engines | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Albany International (Albany Engineered Composites / Albany Safran Composites, LLC) | NYSE:AIN | unknown (-) | composite-fan-blades | keep | 3D-woven composite fan blades and fan cases for CFM LEAP (exclusive supplier); 3D-woven fan case for GE9X. Safran owns 1 | https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | titanium-mill-products | keep | Melts and converts titanium (VAR ingot, forged billet and bar, mill products) from purchased sponge; also nickel superal | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | titanium-mill-products | keep | Buyer of titanium sponge and alloys for forged engine products; states sole-source dependence. | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| GE Aerospace (GE Engine Services) | NYSE:GE | unknown (-) | engine-aftermarket-mro | keep | GE90 shop visits, new LLPs and spare parts under OEM control; GE90/GE9X IP owner | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| HEICO Corporation (Flight Support Group) | NYSE:HEI / NYSE:HEI-A | unknown (-) | engine-aftermarket-mro | keep | [note kept private] | https://www.sec.gov/Archives/edgar/data/46619/000004661925000082/hei-20251031.htm |
| Chemours (calcined zircon for investment casting) | NYSE:CC | unknown (-) | ceramic-cores-aero | keep | Calcined zircon for precision investment casting (shell and core filler). | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | sx-alloy-elements | keep | Hafnium (and zirconium, niobium) produced by the AA&S segment | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | superalloy-melt-stock | keep | Nickel-base superalloy VIM/VAR/ESR ingot and billet and cast-and-wrought stock; melt shops at Monroe/Bakers NC, Richland | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | superalloy-melt-stock | keep | In-house superalloy production for its own precision castings; greenfield Auburn AL superalloy plant under construction. | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | cvi-furnaces-cmc | keep | Production CVI systems and tow- and preform-coating CVD systems for SiC/SiC CMCs for gas turbine jet engines; also CVD,  | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Howmet Aerospace (in-house coatings) | NYSE:HWM | unknown (-) | tbc-bond-coatings-aero | keep | Captive TBC, aluminide and bond coating of its cast turbine blades and vanes | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | tbc-bond-coatings-aero | keep | CVD and CVI equipment, including a silicon bond coat environmental barrier depositing system, for CMC and coating custom | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Hexcel Corporation | NYSE:HXL | unknown (-) | carbon-fibre-prepreg | keep | PAN carbon fibre (Salt Lake City, plus Decatur, Alabama per general knowledge), HexPly epoxy prepreg, resin systems, RTM | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Park Aerospace Corp. | NYSE:PKE | unknown (-) | carbon-fibre-prepreg | keep | Epoxy and other prepreg and composite materials (uses PAN carbon fibre bought in); aerospace secondary and primary struc | https://www.sec.gov/Archives/edgar/data/76267/000143774926018900/pke20260301_10k.htm |
| ATI Inc (ATI Powder Alloys, Oakdale PA) | NYSE:ATI | unknown (-) | pm-superalloy-powder | keep | Gas-atomized nickel-base superalloy powder for jet engine disks and additive manufacturing; also makes the forged disks  | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | titanium-sponge | keep | Metal-grade TiCl4 by pipeline to ATTM (feedstock supplier, not sponge) | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm |
| Nippon Carbon Co., Ltd. (in-house e-beam and firing lines, Hi-Nicalon) | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | electron-beam-curing-sic | keep | Operates its own electron-beam curing and inert firing lines for Nicalon-family fibre (inventor of the e-beam route). Ca | https://www.jst.go.jp/pr/jrdc_report/jrdc664/details.html |
| ATI Inc. (Wah Chang, Albany, Oregon) | NYSE:ATI | unknown (-) | hafnium-zirconium-separation | keep | Zirconium and hafnium sponge, ingot and mill products from nuclear-grade zirconium refining at Albany, OR (Hf location p | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | custom-furnace-builders-cvi | keep | CVI3500 and CVI200 chemical vapor infiltration systems, tow-coating CVD systems, and SiC CVI systems for nuclear fuel cl | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| PVA TePla AG | Xetra:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | custom-furnace-builders-cvi | keep | Chemical vapor infiltration systems for C/SiC and SiC/SiC CMCs with BN interphase, plus vacuum furnaces and crystal grow | https://www.pvatepla.com/products-technologies/chemical-vapor-deposition-and-infiltration/chemical-vapor-infiltration/ |
| Hexcel Corporation | NYSE:HXL | unknown (-) | pan-precursor-acrylonitrile | keep | Makes its own PAN precursor from acrylonitrile and spins it into carbon fibre for aerospace prepreg (in-house, not merch | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| ICL Group (Dead Sea Magnesium Ltd, DSM) | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown (-) | magnesium-metal | keep | Electrolytic magnesium metal from Dead Sea carnallite; chlorine as byproduct | https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mod-hpt | keep | Single-crystal and equiaxed turbine blades and vanes (investment castings including airfoils), seamless rolled rings for | https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm |
| DPC Holdings PLC (Doncasters) | NYSE:DPC | unknown (-) | mod-hpt | keep | Turbine airfoils (blades and vanes) and structural castings for aerospace and IGT, VIM superalloys | https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm |
| GE Aerospace | NYSE:GE | unknown (-) | mod-combustor | keep | Captive: additive fuel nozzles, CMC and metal combustor liners, combustor assembly for GE9X, GE90, CF6, LEAP (via CFM). | https://www.geaerospace.com/news/articles/manufacturing/linking-ge9x-supply-chain |
| Woodward, Inc. | Nasdaq:WWD | unknown (-) | mod-combustor | keep | Fuel nozzles and fuel systems for turbine engines (10-K says products include fuel nozzles for turbine engines). | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| GE Aerospace | NYSE:GE | unknown (-) | mod-fan | keep | GE90 and GE9X engine and fan module owner; blade design and assembly | https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm |
| Albany International (Albany Engineered Composites) | NYSE:AIN | unknown (-) | mod-fan | keep | 3D-woven composite fan cases for GE9X; LEAP fan blades and cases via Albany Safran Composites | https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm |
| GE Aerospace (incl. Avio Aero, Colibrium Additive/AP&C) | NYSE:GE | unknown (-) | mod-lpt | keep | Designs and builds the LPT module for GE90, GE9X, GEnx, CF6-80; Avio Aero (Italy) 3D-prints TiAl LPT blades and makes LP | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Crane Company | NYSE:CR | unknown (-) | fuel-control-sensors | keep | Pressure sensors for aircraft engine control (Crane Aerospace & Electronics). Whether it supplies the GE90 is not confir | https://www.sec.gov/Archives/edgar/data/1944013/000194401326000095/cr-20251231.htm |
| Hexcel Corporation | NYSE:HXL | unknown (-) | pan-acrylonitrile-precursor | keep | PAN precursor in-house for carbon fibre | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Hexcel Corporation | NYSE:HXL | unknown (-) | toughened-epoxy-rtm-resin | keep | HexFlow RTM6/RTM6-2 180C RTM and infusion epoxy; epoxy prepreg matrices (in-house, sold as resin and as prepreg) | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Huntsman Corporation | NYSE:HUN | unknown (-) | aerospace-epoxy-resin-systems | keep | Araldite multifunctional and specialty epoxy resins and amine hardeners (Advanced Materials) for aerospace adhesives and | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| TAT Technologies Ltd (Turbochrome) | Nasdaq:TATT; also listed on TASE (symbol there not recorded) | unknown (-) | mcraly-bond-coats | keep | Coating powders for pack-cementation aluminide coatings and masking materials for aviation use; also performs coatings/r | https://www.sec.gov/Archives/edgar/data/808439/000117891326001363/zk2634525.htm |
| Howmet Aerospace Inc. | NYSE:HWM | unknown (-) | superalloy-scrap-revert | keep | Largest generator of superalloy casting scrap; runs customer revert return programs (titanium revert cited in filing). | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Chemours | NYSE:CC | unknown (-) | zircon-flour-aero | keep | Calcined zircon for precision investment casting, foundry, specialty and ceramics; zircon is a mining co-product (under  | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | Nasdaq:PKOH | unknown (-) | induction-heating-furnaces-forging | keep | Induction heating and melting systems incl. billet heaters for forging via Ajax Tocco Magnethermic (subsidiaries in US,  | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh-20251231.htm |
| MKS Inc | Nasdaq:MKSI | unknown (-) | process-control-mfc-cvi | keep | Mass flow controllers, pressure controllers and vacuum valves (MKS and Brooks-class). It names Horiba, Hitachi, Brooks I | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Tronox Holdings plc | NYSE:TROX | unknown (-) | ticl4-chlorination-feedstock | keep | Chloride-process TiCl4 (pigment grade at scale) and pipeline supply of TiCl4 to ATTM sponge plant, Yanbu, Saudi Arabia | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm |
| GE Aerospace (in-house, Avio Aero) | NYSE:GE | unknown (-) | mod-hpt | keep | Captive HPT components; CPP (private) makes castings and sub-assemblies, GE signed to buy for $11.75B | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Anhui Yingliu Electromechanical | SSE:603308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sx-turbine-blades-aero | keep_flagged | Superalloy investment castings, incl. gas turbine parts. | https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| PTC Industries / Aerolloy | NSE:PTCIL | unknown (-) | sx-turbine-blades-aero | keep_flagged | VIM superalloy investment castings, titanium; aero and IGT. | https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394 |
| GE Aerospace (GE Vernova is separate) | NYSE:GE | unknown (-) | cmc-components | keep_flagged | CMC parts (LEAP HPT shrouds in Asheville NC; GE9X CMC combustor liners and nozzles), CMC tape at Huntsville AL, and SiC  | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Nippon Carbon Co., Ltd. | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cmc-components | keep_flagged | Inventor and maker of Nicalon SiC fibre, through the 50%-owned NGS Advanced Fibers; also carbon and graphite products. | https://geaerospace.com/news/press-releases/joint-ventures/nippon-carbon-company-ge-and-safran-establish-silicon-carbide |
| Safran (Safran Ceramics, Safran Aircraft Engines) | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cmc-components | keep_flagged | CMC parts and development for the LEAP and next-generation engines, and part owner of NGS fibre; co-owns CFM with GE. | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Rolls-Royce plc | LSE:RR. (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cmc-components | keep_flagged | CMC for its own engines (my knowledge, not found in a source this run). | https://www.geaerospace.com/news/tags/investment |
| SIFCO Industries | NYSE American:SIF | unknown (-) | rotating-disks-llp | keep_flagged | Forgings and machined components for aerospace; small closed-die forger, rotating part role unverified | https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm |
| Hexcel Corporation | NYSE:HXL | unknown (-) | composite-fan-blades | keep_flagged | PAN-based aerospace carbon fibre, prepreg, woven reinforcements and resin systems; names GE, Safran, CFAN, GKN and Alban | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| GE Aerospace (captive composite fan blade and case operations, Batesville MS) | NYSE:GE | unknown (-) | composite-fan-blades | keep_flagged | GE90/GEnx/GE9X composite fan blades and fan cases made in-house (blades with bonded titanium leading edges) | https://compositesworld.com/articles/ge-aviation-batesville-ms-us |
| Toray Industries (incl. Toray Advanced Composites and Toray Composite Materials America) | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | composite-fan-blades | keep_flagged | World-leading aerospace carbon fibre and prepreg (mostly Boeing 787 and others); engine fan blade use not confirmed | https://www.chemeurope.com/en/news/61798/toray-to-boost-capacity-of-carbon-fiber-production-by-total-of-4-000-tons-in-japan-u-s-and-france.html |
| Mitsubishi Chemical Group (carbon fibre, Tokai and Sacramento) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | composite-fan-blades | keep_flagged | High-end carbon fibre and prepreg; aerospace among target markets | https://www.chemanalyst.com/NewsAndDeals/NewsDetails/mitsubishi-chemical-corporation-to-expand-carbon-fiber-capacity-in-japan-40416 |
| Teijin (Teijin Carbon America / Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | composite-fan-blades | keep_flagged | Tenax aerospace carbon fibre and rapid-cure prepreg | https://www.compositesworld.com/products/aerospace--and-defense-grade-carbon-fiber-composites-are-engineered-for-high-rate |
| Syensqo (Cytec Solvay Group heritage) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | composite-fan-blades | keep_flagged | Aerospace carbon fibre and prepreg (Cytec heritage); listed as a customer of Hexcel in its 10-K; fan-blade role not conf | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Osaka Titanium Technologies Co., Ltd. | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | titanium-mill-products | keep_flagged | Aerospace-grade titanium sponge, ingot; exclusive marketing via Sumitomo Corporation. | https://news.metal.com/newscontent/103706466 |
| RBC Bearings Incorporated | NYSE:RBC | unknown (-) | main-shaft-bearings | keep_flagged | Aerospace bearings and engineered components for commercial, private and military aircraft and aircraft engines. Which G | https://www.sec.gov/Archives/edgar/data/1324948/000121390026057626/ea0288814-10k_rbcbear.htm |
| The Timken Company | NYSE:TKR | unknown (-) | main-shaft-bearings | keep_flagged | Precision aerospace cylindrical roller and ball bearings, including turbine engine main shaft bearings and ceramic hybri | https://www.timken.com/products/timken-aerospace-cylindrical-roller-bearings/ |
| Schaeffler AG (FAG aerospace bearings) | XETRA:SHA (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Schaeffler AG/ADR (CIK 1713675); not verified as this company)) | unknown (-) | main-shaft-bearings | keep_flagged | Aerospace main shaft and engine bearings (named as a key player by a low-quality market report; not verified from primar | https://markwideresearch.com/global-aerospace-bearings-market |
| AB SKF | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | main-shaft-bearings | keep_flagged | Aerospace bearings and hybrid silicon nitride bearings (SKF publication cites silicon nitride balls established in jet e | https://cdn.skfmediahub.skf.com/api/public/0901d1968018642e/pdf_preview_medium/0901d1968018642e_pdf_preview_medium.pdf |
| 3M (Ceradyne silicon nitride bearing components) | NYSE:MMM | unknown (-) | main-shaft-bearings | keep_flagged | Silicon nitride ball bearing components for hybrid and ceramic bearings. | https://3m.com/3M/en_US/p/d/b49000180 |
| Carpenter Technology (bearing steels; includes Latrobe) | NYSE:CRS | unknown (-) | main-shaft-bearings | keep_flagged | Vacuum-melted specialty bearing steels (M50 and Pyrowear-type) - supplier of the rings' raw material; it is a steel make | https://carpentertechnology.com/alloy-finder/cbs-50-nil |
| MTU Aero Engines (MTU Maintenance) | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | engine-aftermarket-mro | keep_flagged | Independent GE90-110B/-115B overhaul (Fort Worth and elsewhere) | https://asdnews.com/news/aerospace/2026/10/26/mtu-maintenance-signs-ge90-engine-mro-contract-with-garuda-indonesia |
| Howmet Aerospace | NYSE:HWM | unknown (-) | ceramic-cores-aero | keep_flagged | Ceramic cores and shells made captive for its own jet engine and IGT airfoil castings; cores added/expanded at Whitehall | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Morgan Advanced Materials (Certech / Technical Ceramics) | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ceramic-cores-aero | keep_flagged | Merchant injection-moulded ceramic cores (proprietary P-52 material) and wax patterns for aero and IGT blades, made in N | https://www.morgantechnicalceramics.com/products/ceramic-cores/ |
| Ecolab (Colloidal Technologies Group, Nalco) | NYSE:ECL | unknown (-) | ceramic-cores-aero | keep_flagged | Colloidal silica binder for investment casting slurries, used in turbine blade shells. | https://www.sec.gov/Archives/edgar/data/31462/000155837024001581/ecl-20231231x10k.htm |
| Molymet (Molibdenos y Metales) | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sx-alloy-elements | keep_flagged | Rhenium (ammonium perrhenate, metal pellets) recovered from molybdenum roasting; largest primary rhenium producer | https://www.argusmedia.com/metals-platform/newsandanalysis/article/2588964-Rhenium-jumps-as-rising-demand-squeezes-supply-base |
| Centerra Gold (Langeloth Metallurgical Facility) | TSX:CG / NYSE:CGAU | unknown (-) | sx-alloy-elements | keep_flagged | Ability to produce ammonium perrhenate and rhenium metal pellets as by-product of molybdenum disulfide processing | https://www.sec.gov/Archives/edgar/data/1854640/000110465726033394/tm261243d1_ex99-1.htm |
| KGHM Polska Miedz | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sx-alloy-elements | keep_flagged | Rhenium from copper concentrate (index entry) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf |
| Glencore / CMOC / Umicore / Sumitomo Metal Mining / Huayou (cobalt) | public | unknown (-) | sx-alloy-elements | keep_flagged | Cobalt metal and intermediates (index entries) | https://www.spglobal.com/energy/en/news-research/latest-news/metals/112426-drc-cobalt-export-ban-may-lift-prices-but-tests-long-term-market-stability |
| Carpenter Technology Corp. | NYSE:CRS | unknown (-) | superalloy-melt-stock | keep_flagged | VIM and remelt specialty alloys including nickel superalloys; 7 VIM furnaces; Athens AL expansion adds a new VIM furnace | https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm |
| Howmet Aerospace (captive melting; main buyer) | NYSE:HWM | unknown (-) | superalloy-melt-stock | keep_flagged | Mostly buys remelt stock for its own castings; is the leading customer, with a $70M Wichita Falls foundry expansion. | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| Nippon Carbon Co., Ltd. | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sic-fibre | keep_flagged | SiC fibre (Nicalon family) via NGS Advanced Fibers and own production; also carbon and graphite products and SiC product | https://geaerospace.com/news/press-releases/joint-ventures/nippon-carbon-company-ge-and-safran-establish-silicon-carbide |
| GE Aerospace (Advanced Silicon Carbide Fiber, Huntsville) | NYSE:GE | unknown (-) | sic-fibre | keep_flagged | SiC fibre in Huntsville, Alabama, mainly for captive CMC | https://www.geaerospace.com/news/press-releases/other-news-information/ge-aviation-build-unique-materials-factories |
| UBE Corporation | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sic-fibre | keep_flagged | Tyranno SiC fibre (Si-Ti-C-O and Zr-containing grades); chemicals, machinery | https://ube.com/ube/en/contents/chemical/continuous_inorganic_fiber |
| Oerlikon (Oerlikon Metco, Surface Solutions) | SIX Swiss Exchange:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | tbc-bond-coatings-aero | keep_flagged | Thermal spray powders (YSZ, MCrAlY, rare-earth silicate), thermal spray equipment, and Nadcap-accredited coating service | https://www.oerlikon.com/metco/en/media-resources/press-releases/oerlikon-establishes-advanced-coating-technology-center-elevating-aerospace-and-gas-turbine-industries/ |
| GE Aerospace (captive, incl. CMC EBC) | NYSE:GE | unknown (-) | tbc-bond-coatings-aero | keep_flagged | Captive coatings including EBC for its own CMC parts | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Curtiss-Wright (Surface Technologies) | NYSE:CW | unknown (-) | tbc-bond-coatings-aero | keep_flagged | Specialty coatings and surface treatment (shot and laser peening, engineered coatings) on turbine engine fan blades and  | https://www.sec.gov/Archives/edgar/data/26324/000162828026007587/cw-20251231.htm |
| Saint-Gobain (Coating Solutions) | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | tbc-bond-coatings-aero | keep_flagged | YSZ and ceramic thermal spray powders | https://www.oerlikon.com/en/portfolio/all-products/ |
| Sandvik (Osprey powders) | Nasdaq Stockholm:SAND (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | tbc-bond-coatings-aero | keep_flagged | Gas-atomised MCrAlY and superalloy powders for thermal spray | https://www.oerlikon.com/en/portfolio/all-products/ |
| Toray Industries | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-prepreg | keep_flagged | TORAYCA PAN carbon fibre (T300, T800, T1100) and prepreg; Toray Composite Materials America (Tacoma, Washington); Toray  | https://www.compositesworld.com:443/news/toray-composite-materials-america-and-syensqo-sign-long-term-aerospace-carbon-fiber-supply-agreement |
| Teijin Limited (Toho Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-prepreg | keep_flagged | Tenax carbon fibre and prepreg (Toho Tenax, Greenwood SC, Germany, Japan); Greenwood SC plant reportedly temporarily shu | https://www.mordorintelligence.com/industry-reports/aerospace-carbon-fiber-market |
| Mitsubishi Chemical Group (Grafil, Mitsubishi Chemical Carbon Fiber and Composites) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-prepreg | keep_flagged | Pyrofil PAN carbon fibre and prepreg, Grafil (Sacramento, California) | https://www.fibre2fashion.com/news/aerospace-textiles-news/japan-s-mitsubishi-chemical-expands-high-end-carbon-fibre-output-307233-newsdetails.htm |
| Syensqo (ex-Solvay Cytec composite materials) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | carbon-fibre-prepreg | keep_flagged | Cytec/Syensqo aerospace epoxy prepreg and resins; buys fibre from Toray under a 5-year deal | https://www.compositesworld.com:443/news/toray-composite-materials-america-and-syensqo-sign-long-term-aerospace-carbon-fiber-supply-agreement |
| Albany International (Albany Engineered Composites / ASC) | NYSE:AIN | unknown (-) | composite-tooling-looms | not_checked | Runs its own 3D weaving looms, RTM presses and cure equipment to make LEAP fan blades and cases and GE9X fan cases (user | https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm |
| Carpenter Technology Corp (Carpenter Additive / Powder Products) | NYSE:CRS | unknown (-) | pm-superalloy-powder | keep_flagged | Gas-atomized specialty alloy powders including nickel superalloys; Carpenter says it produces certain metal powders and  | https://www.sec.gov/Archives/edgar/data/17843/000001784326000045/crs-20260930.htm |
| Gaona Aero Material Co (CISRI / Beijing Gaona) | SZSE:300034 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pm-superalloy-powder | keep_flagged | Superalloy and PM superalloy materials for Chinese aero-engines (knowledge-based). | https://www.metal-am.com/?p=3333 |
| Park-Ohio Holdings (Erie Press Systems, Ajax/CECO/Erie Press, Ajax Tocco Magnethermic) | Nasdaq:PKOH | unknown (-) | forging-presses | keep_flagged | Large hydraulic and forging presses (Erie Press, Ajax-CECO) and induction heating systems for forging | https://www.sec.gov/Archives/edgar/data/76282/000007628226000007/pkoh20251231-ex211.htm |
| Danieli (Danieli Breda) | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | forging-presses | keep_flagged | Heavy forging lines and presses (supplied a new forging line to SMP) | https://www.aist.org/danieli-to-supply-new-forging-line-for-smp |
| Elmet Group Co. (CMC division, isothermal forging dies) | Nasdaq:ELMT | unknown (-) | forging-presses | keep_flagged | Molybdenum-alloy isothermal forging dies and tungsten/moly products | https://www.sec.gov/Archives/edgar/data/2101698/000162828026056460/elmt-20260703.htm |
| Japan Steel Works | TSE:5631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | forging-presses | keep_flagged | Very large forging presses and heavy forgings (hypothesis) | https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm |
| Osaka Titanium Technologies Co., Ltd. | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | titanium-sponge | keep_flagged | Aerospace-grade Kroll titanium sponge (Amagasaki), also ingot and polysilicon | https://www.osaka-ti.co.jp/e/e_ir/pdf/e-ir202605_01.pdf |
| Toho Titanium Co., Ltd. | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | titanium-sponge | keep_flagged | Aerospace-grade titanium sponge (Wakamatsu, Chigasaki), TiCl4, nickel powder; 50% partner in ATTM Saudi JV | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm |
| SECO/WARWICK S.A. (Retech Systems) | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-var-esr-furnaces | keep_flagged | VAR consumable casters (titanium), EB and VIM furnaces; Castings Technology second VAR-CC (July 2026), two VIM casting s | https://www.secowarwick.com/en/?p=196717 |
| ULVAC Inc. | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-var-esr-furnaces | keep_flagged | Vacuum arc and electron-beam melting furnaces, vacuum induction furnaces; Japan titanium sponge producers' furnace suppl | https://www.sec.gov/Archives/edgar/data/1866226/000121390026120641/ea0312043-10q_evolution.htm |
| Carpenter Technology Corporation | NYSE:CRS | unknown (-) | bearing-steels-si3n4 | keep_flagged | CBS-50 NiL and other VIM-VAR aerospace bearing steels (company alloy page); M50-class grades also sold in the sector. | https://carpentertechnology.com/alloy-finder/cbs-50-nil |
| Daido Steel | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | bearing-steels-si3n4 | keep_flagged | M50NiL for aero-engine bearings (company journal listing) and special-melted steels; added VAR furnaces in 2024-25. | https://www.daido.co.jp/common/pdf/pages/technology/journal/backno/2015/86_1/12_products.pdf |
| 3M (Ceradyne) silicon nitride ball bearing component | NYSE:MMM | unknown (-) | bearing-steels-si3n4 | keep_flagged | Silicon nitride ball bearing components. | https://www.3m.com/3M/en_US/p/d/b49000180 |
| UBE Corporation (Tyranno fibre lines) | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | electron-beam-curing-sic | keep_flagged | Captive curing/firing lines for Tyranno SiC fibre; whether it uses e-beam is unverified. | https://www.jstage.jst.go.jp/article/jcersj/114/1330/114_1330_455/_article |
| Nissin Electric Co., Ltd. (electron-beam accelerators via its NHV business) | TSE:6641 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | electron-beam-curing-sic | not_checked | Industrial electron-beam accelerators and irradiation systems (supplier class; sale to SiC fibre makers not confirmed).  | https://developer.nissin.jp/technical/technicalreport/pdf/2009-133/2009-133-03.pdf |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Mixed rare-earth separation incl. yttrium oxide (Baotou; mostly light-REE ore so yttrium is a smaller share) | https://rare-earth-mining.com/yttrium-producers/ |
| China Rare Earth Resources and Technology (subsidiary of China Rare Earth Group) | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Southern ionic-clay heavy rare earth separation, the main Chinese yttrium source (knowledge, not verified) | https://rare-earth-mining.com/yttrium-producers/ |
| Shenghe Resources Holding | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Rare-earth separation and trading with ex-China feed assets. Yttrium oxide among products (hypothesis). | https://rare-earth-mining.com/yttrium-producers/ |
| Xiamen Tungsten (rare earth division) | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Rare-earth oxides and magnets alongside tungsten. Yttrium share unknown. | https://rare-earth-mining.com/yttrium-producers/ |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Yttrium oxide and other separated rare earths, best-known non-Chinese separator | https://rare-earth-mining.com/yttrium-producers/ |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | First yttrium oxide samples Oct 2026 at Wheat Ridge CO. Subsidiary Less Common Metals makes yttrium metal. Serra Verde s | https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | heavy-rare-earth-separation-yttrium | keep_flagged | Silmet separation plant makes individual rare-earth oxides incl. yttrium (my knowledge) | https://rare-earth-mining.com/yttrium-producers/ |
| Nippon Carbon Co., Ltd. | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | polycarbosilane-precursor | keep_flagged | Polycarbosilane made in-house for Nicalon, Hi-Nicalon and Hi-Nicalon Type S SiC fibre (captive). | https://www.mordorintelligence.com/industry-reports/silicon-carbide-fiber-market |
| UBE Corporation | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | polycarbosilane-precursor | keep_flagged | Polytitanocarbosilane / polyaluminocarbosilane precursor for Tyranno fibre, in-house. | https://www.mordorintelligence.com/industry-reports/silicon-carbide-fiber-market |
| Molymet (Molibdenos y Metales) | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium-moly-roaster-recovery | keep_flagged | Rhenium as APR and metal pellets from its own moly roasters; world's largest primary producer | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf |
| Centerra Gold (Langeloth Metallurgical Facility, Pennsylvania) | TSX:CG / NYSE:CGAU | unknown (-) | rhenium-moly-roaster-recovery | keep_flagged | Ammonium perrhenate and rhenium pellets as by-product of molybdenum roasting; says it has the ability to produce and sel | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| KGHM Polska Miedz | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium-moly-roaster-recovery | keep_flagged | Rhenium as by-product (Poland is a named US import source in USGS) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf |
| China Northern Rare Earth (Group) High-Tech | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Separated rare-earth oxides; Yb2O3 probable, not confirmed | https://chemicalbook.com/Manufacturers/Ytterbium-III-oxide.htm |
| China Rare Earth Resources and Technology | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Southern ionic-clay heavy rare earth separation, probable Yb2O3 source | https://chemicalbook.com/Manufacturers/YTTERBIUM.htm |
| Xiamen Tungsten | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Rare earth oxides incl. heavies (hypothesis) | https://m.made-in-china.com/product/Ytterbium-Oxide-Powder-Yb2o3-854742685.html |
| Shenghe Resources Holding | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Rare earth separation and trading with overseas heavy-RE sources (hypothesis) | https://chemicalbook.com/Manufacturers/Ytterbium-III-oxide.htm |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | ytterbium-oxide | keep_flagged | In-house rare earth separation for magnets; Yb2O3 sales unconfirmed | https://www.chemicalbook.com/Manufacturers/YTTERBIUM.htm |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Rare earth separation at Silmet incl. heavy/medium REs (hypothesis for Yb) | https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm |
| Saint-Gobain Coating Solutions | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Thermal-spray ceramic powders (EBC hypothesis) | https://www.coatingsolutions.saint-gobain.com |
| Daiichi Kigenso Kagaku Kogyo | TSE:4082 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Zirconium and rare-earth-doped zirconia powders; rare-earth silicate unconfirmed | https://www.dkkk.co.jp |
| Fujimi Incorporated | TSE:5384 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ytterbium-oxide | keep_flagged | Thermal-spray ceramic powders (rare-earth silicate hypothesis) | https://www.fujimiinc.co.jp |
| ULVAC, Inc. | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | custom-furnace-builders-cvi | keep_flagged | Vacuum furnaces and vacuum equipment; CVI not confirmed | https://www.ulvac.co.jp |
| Toray Industries | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-furnaces-oxidation-ovens | keep_flagged | Designs and builds its own carbon fibre lines in house (Toray Engineering is a group equipment arm) | https://compositesworld.com:443/news/toray-celebrates-commissioning-of-expanded-torayca-t1100-production-line |
| Sodick | TSE:6143 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core-injection-tooling | keep_flagged | Wire and sinker EDM machines and injection presses used for die making (hypothesis; not confirmed for core dies) | https://www.sec.gov/cgi-bin/srch-edgar |
| Prodways Group | Euronext Paris:PWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core-injection-tooling | not_checked | Ceramic additive route (printers/materials) that can replace dies at low volume; listing and ceramic role not verified | https://www.sec.gov/cgi-bin/srch-edgar |
| Kobe Steel (Kobelco isostatic presses) | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hip-and-extrusion-equipment | keep_flagged | HIP and CIP equipment (Dr. HIP series) | https://www.kobelco.co.jp/ |
| Toray Industries | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Largest carbon fibre maker; PAN precursor in-house (hypothesis). | https://www.toray.com/ |
| Teijin Limited (Toho Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Tenax carbon fibre with in-house PAN precursor (hypothesis). | https://www.teijin.com/ |
| Mitsubishi Chemical Group (Grafil / Pyrofil) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Carbon fibre with in-house PAN precursor (hypothesis). | https://www.mcgc.com/ |
| Syensqo (ex Cytec/Solvay) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Thornel carbon fibre; precursor in-house (hypothesis). | https://www.syensqo.com/ |
| HS Hyosung Advanced Materials | KRX:298050 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Tansome carbon fibre; PAN precursor in-house for industrial grades; invested in Trillium for bio-acrylonitrile and made  | https://www.inews24.com/view/1540471 |
| Jilin Chemical Fibre | SZSE:000420 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Largest Chinese PAN precursor (about 120,000 t) and carbon fibre (about 70,000 t) producer, mainly industrial grades. Ti | https://faxiangongchang.com/en/reports/china-carbon-fiber-2026 |
| Asahi Kasei Corporation | TSE:3407 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Acrylonitrile (own catalyst process) and Cashmilon acrylic fibre (hypothesis, own knowledge). | https://www.asahi-kasei.com/ |
| Formosa Plastics Corp | TWSE:1301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Acrylonitrile and acrylic fibre (hypothesis, own knowledge, unverified). | https://www.fpc.com.tw/ |
| Aksa Akrilik (Dowaksa JV with Dow) | Borsa Istanbul:AKSA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-precursor-acrylonitrile | keep_flagged | Largest acrylic fibre maker; Dowaksa JV makes industrial carbon fibre (hypothesis, own knowledge, unverified). | https://www.aksa.com/ |
| UBE Corporation | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | si3n4-powder | keep_flagged | Imide-route Si3N4 powder (Ube, Japan) | https://ube-ind.co.jp/ube/en/news/2023/20230713_01.html |
| Denka Co., Ltd. | TSE:4061 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | si3n4-powder | keep_flagged | Si3N4 powder (named by market reports) and Si3N4 substrates | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Ceramic-Grade-Silicon-Nitride-41055153 |
| AlzChem Group AG | Xetra:ACT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | si3n4-powder | keep_flagged | Si3N4 powder (named by market reports) | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silicon-Nitride-Powder-Research-41809163 |
| Toyo Tanso Co., Ltd. | TSE:5310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic graphite (grades), C/C composites (CFC), carbon felt, SiC/TaC-coated graphite, machined furnace parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Tokai Carbon Co., Ltd. | TSE:5301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Ultra-high-purity isostatic graphite for semiconductor and furnace use | https://markwideresearch.com/graphite-crucibles-market |
| Mersen S.A. | Euronext Paris:MRN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic graphite (Columbia TN plant), graphite felt and rigid insulation, C/C composites, machined hot-zone parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| SGL Carbon SE | XETRA:SGL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic graphite, graphite and carbon felt insulation, C/C composites for furnaces | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Ibiden Co., Ltd. | TSE:4062 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic fine-grain graphite and machined parts (ceramics/graphite business) | https://www.gii.tw/report/ires1928305-edm-isostatic-graphite-market-by-form-factor.html |
| Entegris, Inc. (POCO Graphite) | Nasdaq:ENTG | unknown (-) | graphite-hot-zones-cvi | keep_flagged | POCO fine-grain graphite and SiC-coated graphite parts | https://www.gii.tw/report/ires1928305-edm-isostatic-graphite-market-by-form-factor.html |
| Fangda Carbon New Material Co., Ltd. | SSE:600516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic graphite incl. 6N-grade; C/C composites via Chengdu Fangda Carbon-Carbon subsidiary |  |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Isostatic ultra-fine graphite, 10,000 t/yr line | https://www.chyxx.com/industry/1224709.html |
| Jinbo (Hunan Jinbo / 金博股份) | SSE STAR Market:688598 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | C/C composite thermal-field parts (crucibles, heaters, guide tubes, insulation) for crystal-growth and furnace use | https://www.qianzhan.com/analyst/detail/220/250303-a75046ba.html |
| Hunan Boyun New Materials (博云新材) | SZSE:002297 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | graphite-hot-zones-cvi | keep_flagged | Carbon/carbon composites (aircraft brake discs; thermal field parts) - not verified for furnace hot zones | https://www.chyxx.com/industry/1216812.html |
| Elmet Group Co. (The Elmet Group Co., Elmet Technologies) | Nasdaq:ELMT | unknown (-) | isothermal-dies-tzm | not_checked | Isothermal forging dies of molybdenum and TZM for aerospace jet-engine disk presses, plus TZM plate, molybdenum and tung | https://www.sec.gov/Archives/edgar/data/2101698/000162828026056460/elmt-20260703.htm |
| Baowu Magnesium Technology (formerly Yunhai Metals) | SZSE:002182 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | magnesium-metal | not_checked | Primary magnesium by Pidgeon process (integrated from dolomite to alloy) |  |
| Atlas Copco (Leybold, Edwards) | Nasdaq Stockholm:ATCO-A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Leybold RUVAC Roots pumps and DRYVAC screw pumps for VIM/VAR; Edwards GXS dry screw pumps and vapour boosters for vacuum | https://www.leybold.com/en/applications-and-industries/vacuum-metallurgy/special-metallurgy |
| ULVAC Inc. | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumping-systems-melt | keep_flagged | Oil rotary, mechanical booster and dry pumps; also builds its own vacuum melting furnaces, so pumps are captive | https://www.leybold.com/en/applications-and-industries/vacuum-metallurgy/special-metallurgy |
| SIFCO Industries | NYSE American:SIF | unknown (-) | mod-hpt | keep_flagged | Forged turbine engine components (rotating parts), turbine blades for steam; not HPT airfoil castings; peripheral maker  | https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/sif-20260930.htm |
| Safran | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | Captive HPT blades (CFM partner on CF6/LEAP; GE90 risk-sharing partner) | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| MTU Aero Engines | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | Engine-module partner; HPT airfoil role for GE90/GE9X unverified; MTU Maintenance repairs blades | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| IHI Corporation | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown (-) | mod-hpt | keep_flagged | GE90/GE9X risk-sharing partner (parts include turbine components, hypothesis); captive foundry | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Mitsubishi Heavy Industries | TSE:7011 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | GE90/GE9X risk-sharing partner (engine components, hypothesis); MHI in-house IGT blades | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Azad Engineering | NSE:AZAD (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | Rotating and static airfoils, hot-section nozzle vane segments for MHI/GE-class IGT; aero HPT link unverified | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| PTC Industries / Aerolloy | NSE:PTCIL | unknown (-) | mod-hpt | keep_flagged | Titanium and superalloy investment castings (Aerolloy), aerospace; HPT blades unverified | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Anhui Yingliu Electromechanical | SSE:603308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | Single-crystal/DS blades for gas turbines (Siemens Energy F/H-class); aero not confirmed |  |
| Wanze Co (Wanze Shares) / 万泽股份 | SZSE:000534 | unknown (-) | mod-hpt | keep_flagged | High-temperature alloys and precision-cast blades (Chinese secondary listing, from search snippet) |  |
| Yingliu Shares (Anhui Yingliu) - Ying Liu / Yingliu see above; Yingliu Shares 应流股份 (same as 603308) | SSE:603308 | unknown (-) | mod-hpt | keep_flagged | Gas turbine and aero engine blades, per Cailian snippet |  |
| Tunan Co (图南股份) | SZSE:300855 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-hpt | keep_flagged | Superalloy materials (mainly wrought) and castings for aero engines and gas turbines |  |
| TransDigm Group | NYSE:TDG | unknown (-) | mod-combustor | keep_flagged | Some aerospace products for aircraft engine fuel nozzles (10-K application statement); exact parts not identified. | https://www.sec.gov/Archives/edgar/data/1260221/000126022126000077/tdg-20260930.htm |
| Parker-Hannifin (Parker Aerospace) | NYSE:PH | unknown (-) | mod-combustor | keep_flagged | Fuel nozzles; formed Advanced Atomization Technologies JV with GE (2012) for additive fuel nozzles incl. GE9X. | https://www.ge.com/additive/sites/default/files/2020-08/GE9X%20Additive%20parts.pdf |
| Doncasters (DPC Holdings) | NYSE:DPC | unknown (-) | mod-combustor | not_checked | Fabricated combustion hardware for gas turbines and aero engines (from map record, not re-verified). | https://www.sec.gov/ |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mod-combustor | not_checked | Engine components; combustor hardware not confirmed. | https://www.sec.gov/ |
| Hanwha Aerospace (PSM) | KRX:012450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-combustor | keep_flagged | Combustion hardware for GE/Siemens gas turbines and some aero engines (from map record; own knowledge). | https://www.sec.gov/ |
| GE Aerospace | NYSE:GE | unknown (-) | mod-compressor | not_checked | Designs and assembles the compressor module; makes compressor airfoils in-house (Bromont, Rutland); HPC/booster for CF6- | https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm |
| Safran (Safran Aero Boosters, Safran Aircraft Engines) | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-compressor | not_checked | Booster/low-pressure compressor and fan disk for GE9X (Safran Aero Boosters, Belgium); CFM LEAP compressor via CFM. | https://www.geaerospace.com/press-release/ge9x-engine-family/forging-global-links-ge9x-supply-chain |
| MTU Aero Engines AG | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-compressor | not_checked | GE9X/GEnx risk-sharing partner; HPC components (exact scope not confirmed in sources; MTU is known for GE90 and GEnx HP  | https://www.geaerospace.com/press-release/ge9x-engine-family/forging-global-links-ge9x-supply-chain |
| IHI Corporation | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown (-) | mod-compressor | not_checked | GE90/GEnx/GE9X partner; compressor and fan-related rotating parts and cases (exact HPC scope unconfirmed). | https://www.geaerospace.com/press-release/ge9x-engine-family/forging-global-links-ge9x-supply-chain |
| Woodward, Inc. | Nasdaq:WWD | unknown (-) | mod-controls-fuel | not_checked | Fuel systems (pumps, metering units, servo valves, actuation) via Convergence Fuel Systems JV with GE for GE engines abo | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| GE Aerospace | NYSE:GE | unknown (-) | mod-controls-fuel | not_checked | JV partner in Convergence Fuel Systems and FADEC Alliance; designs engine control software | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| BAE Systems plc (FADEC International partner) | LSE:BA. (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists BAE SYSTEMS PLC /FI/ (CIK 895564); not verified as this company)) | unknown (-) | mod-controls-fuel | keep_flagged | Engine control electronics for FADEC Alliance (co-owner of FADEC International) | https://www.baesystems.com/en/article/fadec-international-signs-joint-venture-with-ge |
| Safran Electronics & Defense / Safran Aircraft Engines | Euronext Paris:SAF | unknown (-) | mod-controls-fuel | not_checked | FADEC (GE9X, LEAP) via FADEC International; CFM JV partner | https://www.safran-group.com/products-services/fadec-ge9x-full-authority-digital-engine-control-ge9x-engine |
| Parker-Hannifin | NYSE:PH | unknown (-) | mod-controls-fuel | not_checked | Fuel systems and components, hydraulic valves and actuators, electromechanical actuators (incl. Meggitt engine sensors,  | https://www.sec.gov/Archives/edgar/data/76334/000007633426000105/ph-20260630.htm |
| Crane Co | NYSE:CR | unknown (-) | mod-controls-fuel | keep_flagged | Pressure sensors for aircraft engine control (Crane Aerospace & Electronics, incl. Crane Electronics) | https://www.sec.gov/Archives/edgar/data/1944013/000194401326000095/cr-20251231.htm |
| AMETEK (Engineered Interconnect/Electronic Instruments aerospace: Rosemount Aerospace, engine sensors) | NYSE:AME | unknown (-) | mod-controls-fuel | not_checked | Aircraft and engine sensors, fuel and fluid measurement systems | https://www.sec.gov/Archives/edgar/data/1037868/ |
| Honeywell International | Nasdaq:HON | unknown (-) | mod-controls-fuel | not_checked | Engine controls and sensors (mainly APU/business jet; not GE90 primary) | https://www.sec.gov/ |
| Moog Inc. | NYSE:MOG-A / NYSE:MOG-B | unknown (-) | mod-controls-fuel | keep_flagged | Servo valves and actuation (engine actuators); GE90 content unknown | https://www.sec.gov/ |
| Curtiss-Wright Corporation | NYSE:CW | unknown (-) | mod-controls-fuel | not_checked | Actuation and sensors for aerospace (engine content unconfirmed) | https://www.sec.gov/ |
| Senior plc (candidate) | LSE:SNR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-controls-fuel | keep_flagged | Engine flexible/precision fluid and sensor components (candidate) | https://www.sec.gov/ |
| Smiths Group (candidate) | LSE:SMIN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-controls-fuel | keep_flagged | Aerospace sensors/connectors (engine content unconfirmed) | https://www.sec.gov/ |
| Safran (Safran Aircraft Engines) | EPA:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-fan | keep_flagged | CFM LEAP fan module partner via CFAN and Albany Safran Composites | https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm |
| Safran (Safran Aircraft Engines) | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-lpt | keep_flagged | LPT module of the CFM LEAP and (hypothesis) CFM56; CFM is a 50/50 GE-Safran venture | https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck |
| MTU Aero Engines | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-lpt | keep_flagged | Risk-sharing partner in GE90/GEnx/CF6 programs; makes turbine components, repairs LPT parts (hypothesis, exact LPT share | https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck |
| IHI Corporation | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown (-) | mod-lpt | keep_flagged | Japanese partner on GE90/GEnx/CF6; LPT shaft/case and parts (hypothesis) | https://newswitch.jp/p/5471 |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mod-lpt | keep_flagged | Cast nickel LPT blades, vanes and cases (hypothesis); TiAl role not confirmed | https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck |
| ATI Inc. | NYSE:ATI | unknown (-) | mod-lpt | keep_flagged | TiAl billet to Avio and GE for LPT blades (Farnborough-era report) and nickel forgings for disks/shafts (hypothesis) | https://www.machinery.co.uk/machinery-news/additive-manufacturing-3d-printing-arcam-ge-avio-titanium-aluminide |
| DPC Holdings (Doncasters) | NYSE:DPC | unknown (-) | mod-lpt | keep_flagged | Cast turbine airfoils and cases (hypothesis) | https://www.sec.gov/Archives/edgar/data/2107018/000110465926077968/tm269965-19_424b4.htm |
| Howmet Aerospace | NYSE:HWM | unknown (-) | compressor-airfoils-cases | keep_flagged | Titanium ingot, forgings (Firth Rixson), rolled rings and extrusions for aero-engine components, and airfoils; the large | https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm |
| ATI Inc. | NYSE:ATI | unknown (-) | compressor-airfoils-cases | keep_flagged | Titanium and nickel mill products and Ladish forgings for compressor disks, cases and rings. | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&company=ATI+Inc |
| SIFCO Industries | NYSE American:SIF | unknown (-) | compressor-airfoils-cases | keep_flagged | [note kept private] | https://www.sec.gov/Archives/edgar/data/90168/000162828026078033/ex107shultz_sifcoxofferxle.htm |
| Azad Engineering | AZAD (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | compressor-airfoils-cases | not_checked | Rotating and static airfoils and precision forged/machined engine parts for GE, Siemens Energy and Mitsubishi Power. | https://www.azadindia.com |
| MTU Aero Engines | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | compressor-airfoils-cases | not_checked | Designs and makes compressor blades, blisks, and cases in-house (GE90/GEnx partner share). | https://www.mtu.de |
| Safran Aircraft Engines | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | compressor-airfoils-cases | not_checked | In-house compressor parts for CFM and GE90/GEnx share. | https://www.safran-group.com |
| IHI Corporation | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown (-) | compressor-airfoils-cases | keep_flagged | Compressor and fan parts for GE90, GEnx and LEAP as risk-sharing partner. | https://newswitch.jp/p/5471 |
| Kawasaki Heavy Industries | TSE:7012 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | compressor-airfoils-cases | keep_flagged | Engine cases and compressor parts on GE90/GEnx/CF6 programmes (hypothesis). | https://global.kawasaki.com |
| Rolls-Royce Holdings | LSE:RR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | compressor-airfoils-cases | not_checked | In-house compressor blisks and cases for Trent (context). | https://www.rolls-royce.com |
| DPC Holdings (Doncasters) | NYSE:DPC | unknown (-) | compressor-airfoils-cases | not_checked | Machined and fabricated engine airfoils, vanes and casings (hypothesis). | https://www.doncasters.com |
| Bharat Forge | 500493 (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | compressor-airfoils-cases | not_checked | Forged and machined aerospace engine components via aerospace division (hypothesis). | https://www.bharatforge.com |
| Hanwha Aerospace | KRX:012450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | compressor-airfoils-cases | keep_flagged | Engine parts for GE and Pratt programmes (hypothesis). | https://www.hanwha.com |
| GE Aerospace (with Avio Aero) | NYSE:GE | unknown (-) | compressor-airfoils-cases | not_checked | In-house compressor parts; Avio Aero makes parts in Italy/Poland. | https://www.geaerospace.com |
| Woodward, Inc. | Nasdaq:WWD | unknown (-) | fuel-control-sensors | not_checked | Hydromechanical fuel metering units, fuel pumps, actuators, air valves, fuel nozzles and thrust reverser actuation for t | https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm |
| Eaton Corporation plc (Argo-Tech, aerospace fuel pumps) | NYSE:ETN | unknown (-) | fuel-control-sensors | not_checked | Gear-type main fuel pump assemblies for the GE90, listed under Argo-Tech. Eaton acquired Argo-Tech in 2008 from my own k | https://www.geaerospace.com/sites/default/files/g90cmm.pdf |
| Parker Hannifin Corp | NYSE:PH | unknown (-) | fuel-control-sensors | not_checked | Fuel nozzle assemblies on the GE90, and fuel system components. | https://www.geaerospace.com/sites/default/files/g90cmm.pdf |
| Curtiss-Wright Corp | NYSE:CW | unknown (-) | fuel-control-sensors | not_checked | Electromechanical actuation and high-temperature sensors for the hot section of the engine, which it is pursuing as an o | https://www.sec.gov/Archives/edgar/data/26324/ |
| AMETEK Inc | NYSE:AME | unknown (-) | fuel-control-sensors | not_checked | Engine temperature probes and pressure and temperature sensors (Rosemount Aerospace and others). | https://www.sec.gov/Archives/edgar/data/1037868/ |
| RTX Corp (Collins Aerospace) | NYSE:RTX | unknown (-) | fuel-control-sensors | not_checked | Engine control systems, engine components and sensors. Not confirmed on the GE90. | https://www.sec.gov/Archives/edgar/data/101829/ |
| BAE Systems plc (FADEC Alliance, FADEC electronics) | LSE:BA. (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists BAE SYSTEMS PLC /FI/ (CIK 895564); not verified as this company)) | unknown (-) | fuel-control-sensors | keep_flagged | Electronic engine controller for the GE9X through FADEC Alliance, a joint venture of GE with FADEC International (BAE Sy | https://www.baesystems.com/en-us/article/fadc-alliance-chosen-to-provide-engine-controls-for-777x-ge9x-engine |
| HEICO Corp (overhaul of fuel pumps, fuel controls and actuators; a repairer rather than OEM) | NYSE:HEI / NYSE:HEI-A | unknown (-) | fuel-control-sensors | not_checked | It overhauls fuel pumps and fuel controls and is not an OEM maker. It is shown as a substitute path. | https://www.sec.gov/Archives/edgar/data/46619/000004661925000082/hei-20251031.htm |
| Oerlikon (Oerlikon Metco) | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | not_checked | Thermal spray guns, HVOF and plasma systems, powders and coating services | https://www.sec.gov/Archives/edgar/data/0/known |
| SECO/WARWICK | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | not_checked | Vacuum and controlled-atmosphere brazing and heat-treatment furnaces | https://aviationweek.com/mro |
| PVA TePla | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | not_checked | Vacuum high-temperature furnaces (brazing, sintering); aero repair use unverified | https://aviationweek.com/mro |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | repair-equipment | not_checked | Thermal-spray and CVD equipment; its 10-K says it sold plasma spray equipment and granted a licence, so it may have exit | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| IPG Photonics | Nasdaq:IPGP | unknown (-) | repair-equipment | not_checked | High-power fibre lasers used in laser cladding and laser metal deposition (the laser source, not the repair cell) | https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | repair-equipment | not_checked | Industrial lasers usable for cladding; aero repair share unknown | https://aviationweek.com/mro |
| Han's Laser Technology | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | not_checked | Industrial lasers; listed in known list as a generic supplier; cladding for aero not verified | https://aviationweek.com/mro |
| Nikon Corporation (Nikon Advanced Manufacturing, Lasermeister directed-energy deposition, Nikon Metrology CT) | TSE:7731 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | not_checked | Directed-energy-deposition laser machines and industrial CT and metrology | https://www.laserfocusworld.com/surface-treatment/article/16484892/laser-repairing-gas-turbine-engine-components |
| DMG Mori Co. | TSE:6141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | keep_flagged | Lasertec DED hybrid machine tools that clad and machine in one setup | https://www.laserfocusworld.com/surface-treatment/article/16484892/laser-repairing-gas-turbine-engine-components |
| Lincoln Electric Holdings | Nasdaq:LECO | unknown (-) | repair-equipment | keep_flagged | Welding and some laser cladding and additive cells; aero repair share unknown | https://www.laserfocusworld.com/surface-treatment/article/16484892/laser-repairing-gas-turbine-engine-components |
| Baker Hughes (Waygate Technologies) | Nasdaq:BKR | unknown (-) | repair-equipment | not_checked | Industrial CT, X-ray, ultrasonic, eddy-current and borescope inspection | https://aviationweek.com/mro |
| Hexagon AB | Nasdaq Stockholm:HEXA B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | keep_flagged | CMMs, 3D scanners, CT metrology | https://aviationweek.com/mro |
| Renishaw | LSE:RSW (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Renishaw plc/ADR (CIK 1584392); not verified as this company)) | unknown (-) | repair-equipment | keep_flagged | Probes and CMM metrology | https://aviationweek.com/mro |
| Comet Holding (Yxlon) | SIX:COTN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | keep_flagged | Industrial X-ray and CT inspection systems | https://aviationweek.com/mro |
| ULVAC | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | keep_flagged | Vacuum furnaces, including brazing; aero repair use unverified | https://aviationweek.com/mro |
| Chugai Ro | TSE:6505 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | repair-equipment | keep_flagged | Industrial and vacuum heat-treat and brazing furnaces | https://aviationweek.com/mro |
| Toyo Tanso Co., Ltd. | TSE:5310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isotropic graphite blocks, machined furnace parts, SiC and TaC coated graphite | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Semiconductor-Isotropic-Graphite-Outlook-41356992 |
| Tokai Carbon Co., Ltd. | TSE:5301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Fine-grain isotropic graphite and carbon products | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| SGL Carbon SE | XETRA:SGL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite, graphite and carbon felt insulation, C/C composite parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Mersen S.A. | Euronext Paris:MRN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic and extruded graphite, rigid and soft felt insulation, furnace hot zones | https://www.mordorintelligence.com/industry-reports/special-graphite-market |
| Entegris, Inc. (POCO Graphite) | Nasdaq:ENTG | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | POCO premium fine-grain graphite for EDM, glass, aerospace and optical uses | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000010/entg-20251231.htm |
| Ibiden Co., Ltd. | TSE:4062 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isotropic graphite for furnaces and semiconductor use | https://www.sec.gov |
| Fangda Carbon New Material Co. | SSE:600516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Graphite products including isostatic graphite, mostly electrodes and carbon materials | https://www.sec.gov |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic and special graphite | https://www.sec.gov |
| Kureha Corporation | TSE:4023 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Carbon-fibre felt insulation for high-temperature furnaces (Kreca series) | https://www.sec.gov |
| Morgan Advanced Materials | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Thermal ceramics and carbon products including Calcarb-type insulation (hypothesis) | https://www.sec.gov |
| Nippon Carbon Co., Ltd. | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Graphite and carbon products. Also the in-house hot-zone user for SiC fibre (NGS JV). | https://www.sec.gov |
| Toray Industries | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-acrylonitrile-precursor | keep_flagged | PAN precursor in-house | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Teijin (Toho Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-acrylonitrile-precursor | keep_flagged | PAN precursor in-house | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Mitsubishi Chemical Group | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | pan-acrylonitrile-precursor | keep_flagged | PAN precursor in-house | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Hyosung Advanced Materials | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | pan-acrylonitrile-precursor | keep_flagged | PAN carbon fibre and precursor (Jeonju, Korea); precursor not confirmed | https://compositesworld.com/news/hyosung-advanced-materials-increases-pan-carbon-fiber-production-for-fuel-tank-cylinders |
| Nippon Carbon Co., Ltd. | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sic-fibre-precursor-polycarbosilane | keep_flagged | Polycarbosilane made in house for Nicalon/Hi-Nicalon SiC fibre (inference from fibre process; PCS sales not disclosed) | https://link.springer.com/article/10.1007/s40145-015-0165-x |
| UBE Corporation (UBE Industries) | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sic-fibre-precursor-polycarbosilane | keep_flagged | Polytitanocarbosilane precursor for Tyranno SiC fibre, in house; Ube has made SiC fibre from PCS since 1983 per research | https://scite.ai/authors/ryutaro-usukawa-3MJDV2 |
| Syensqo (Cytec Engineered Materials) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Toughened epoxy prepreg matrices and RTM/infusion resins (PRISM, CYCOM, Cycom infusion grades) in Composite Materials bu | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Toray Industries (incl. Toray Advanced Composites, Toray Composite Materials America) | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Toughened epoxy prepreg matrices and RTM resins (3900-series, cyanate ester) in-house | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Huntsman Corporation (Advanced Materials, Araldite) | NYSE:HUN | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Aerospace-grade epoxy base resins and formulated epoxy systems (Araldite, Tactix); more a base-chemistry and formulated- | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm |
| Park Aerospace Corp. | NYSE:PKE | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Aerospace epoxy prepreg and film adhesives (resin formulation in-house) for aircraft structures; not confirmed on GE/CFA | https://www.sec.gov/Archives/edgar/data/76267/000143774926018900/pke20260301_10k.htm |
| Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Epoxy prepreg and resin systems with its carbon fibre; aerospace share unknown | https://example.invalid/hypothesis |
| Teijin Limited (Toho Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | toughened-epoxy-rtm-resin | keep_flagged | Epoxy prepreg matrices alongside Tenax fibre; aerospace resin unconfirmed | https://example.invalid/hypothesis |
| Hexcel Corporation | NYSE:HXL | unknown (-) | aerospace-epoxy-resin-systems | not_checked | In-house toughened epoxy, BMI, cyanate ester and polyimide resin matrices for its own HexPly prepregs (GE and CFAN custo | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Syensqo (ex-Cytec Solvay composite materials) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | In-house CYCOM/MTM toughened epoxy and BMI prepreg resins and film adhesives; spun out of Solvay | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Toray Industries | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | In-house epoxy resin (3900/2510 series, toughened with interleaf particles) for Torayca prepreg incl. Toray Advanced Com | https://www.toray.com |
| Teijin Limited (Toho Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | In-house epoxy and phenolic prepreg resins (Tenax) for aerospace | https://www.teijin.com |
| Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | keep_flagged | Epoxy prepreg resins for carbon-fibre prepreg; also bisphenol-A epoxy (jER) in its own chemicals unit, though jER epoxy  | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Mitsui Chemicals | TSE:4183 (not registered for SEC periodic reports (F-6 POS 0001104659-26-002351 2026-01-09); no verified US equity line) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | Epoxy curing agents and epoxy resins (Mitsui epoxy materials); aerospace share small | https://www.mitsuichemicals.com |
| DIC Corporation | TSE:4631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | Epiclon epoxy resins and curing agents, mainly electronics | https://www.dic-global.com |
| Kukdo Chemical | KRX:078520 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | keep_flagged | Bisphenol-A, novolac and specialty epoxy resins and hardeners | https://www.kukdo.com |
| Nan Ya Plastics | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | not_checked | General and electronic epoxy resin; aerospace not confirmed | https://www.npc.com.tw |
| Evonik Industries (curing agents and toughening additives) | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown (-) | aerospace-epoxy-resin-systems | keep_flagged | Amine curing agents and epoxy additives (Ancamine/Vestamin family, ex-Air Products Epoxy Additives) | https://www.evonik.com |
| Kaneka Corporation | TSE:4118 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | aerospace-epoxy-resin-systems | keep_flagged | Kane Ace MX core-shell rubber tougheners dispersed in epoxy for aerospace and other composites | https://www.kaneka.co.jp |
| Park Aerospace Corp | NYSE:PKE | unknown (-) | aerospace-epoxy-resin-systems | keep_flagged | Hot-melt epoxy and other resin-based prepreg and film adhesives for aerospace (formulates own resin as part of its prepr | https://www.sec.gov/Archives/edgar/data/76267/000143774926018900/pke20260301_10k.htm |
| Ecolab (Nalco Water / Colloidal Technologies Group) | NYSE:ECL | unknown (-) | colloidal-silica-binders | not_checked | Nalco colloidal silica binders and Engineered Shell Program for investment casting; says it holds the original colloidal | https://www.ecolab.com/nalco-water/about/industries-we-serve/primary-metals/investment-casting |
| Nissan Chemical Corporation (Snowtex) | TSE:4021 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | colloidal-silica-binders | not_checked | Snowtex colloidal silica, a world leader in silica sol; investment-casting use from own knowledge, not confirmed this pa | https://www.nissanchem.co.jp/eng/ |
| Fuso Chemical Co. | TSE:4368 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | colloidal-silica-binders | keep_flagged | Quartron/PL colloidal silica; investment casting use is from own knowledge only, unverified | https://www.fusokk.co.jp |
| Prodways Group | Euronext Paris:PWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | core-am-printers | keep_flagged | Industrial 3D printers and ceramic and resin materials. Its ceramic offering is plausible. The engine's known-company fi | https://www.sec.gov/Archives/edgar/data/1269026/000149315224011546/form10-k.htm |
| Nano Dimension Ltd. | Nasdaq:NNDM | unknown (-) | core-am-printers | keep_flagged | Describes itself as a supplier of polymer, metal and ceramic additive manufacturing. Ceramic printing came via its Admat | https://www.sec.gov/Archives/edgar/data/1643303/000121390024100360/ea022185902ex99-1_nano.htm |
| Nikon Corporation (Nikon Metrology) | TSE:7731 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ct-inspection-cores | keep_flagged | XT H 450 and related X-ray CT systems for turbine blades and castings | https://www.machinery.co.uk/content/product-launches/nikon-xth-450-for-inspecting-large-and-dense-parts |
| Comet Holding (Yxlon) | SIX Swiss Exchange:COTN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ct-inspection-cores | keep_flagged | Yxlon X-ray and CT systems for metal casting, including turbine blade CT | https://www.yxlon.comet.tech/en/industries/metal-casting |
| Shimadzu Corporation | TSE:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown (-) | ct-inspection-cores | keep_flagged | Industrial X-ray CT (inspeXio), from own knowledge, not confirmed | https://www.nikon.com/about/technology/stories/1812_xrayct/ |
| 3M (fused silica business divested June 2025) | NYSE:MMM | unknown (-) | fused-silica-alumina-flours | not_checked | Fused silica flours and grains for investment casting; business sold June 2025 to an unnamed buyer, so 3M is no longer a | https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm |
| Kobe Steel (Kobelco Machinery, isostatic pressing) | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hip-gps-ceramic-sintering | not_checked | Large HIP and isostatic presses (map record; engine already lists it) | https://www.sec.gov/Archives/edgar/data/1269026/000149315226011924/form10-k.htm |
| PVA TePla AG | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | hip-gps-ceramic-sintering | keep_flagged | Ceramic.Sint high-pressure sintering system for silicon nitride AMB substrates, up to 2,100 C and 60 bar | https://www.pvatepla.com/products-technologies/sintering/high-pressure-sintering/ |
| Solstice Advanced Materials Inc. (Honeywell A-C waxes) | Nasdaq:SOLS | unknown (-) | investment-wax-binders | keep_flagged | Specialty waxes and additives (inside Research and Performance Chemicals); investment-casting grade not confirmed | https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm |
| Sasol Limited | NYSE:SSL; also listed on JSE (symbol there not recorded) | unknown (-) | investment-wax-binders | keep_flagged | Fischer-Tropsch and paraffin waxes used as blend components in specialty waxes | https://web.investmentcasting.org/suppliers/Services/WESTECH-WAX-PRODUCTS-INC-778 |
| Sulzer | SIX:SUN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mcraly-bond-coats | keep_flagged | MCrAlY coatings for gas turbine blades, vanes, shrouds (service/coating, not powder) | https://www.sulzer.com/-/media/files/services/rotating-equipment-services/gas-turbine-services/product-information/h11_mcraly_oxidation_and_corrosion_resistant_coatings_e10706.pdf |
| Bodycote | LSE:BOY (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mcraly-bond-coats | keep_flagged | Thermal spray and aluminide coating services | https://www.hoganas.com/en/powder-technologies/surface-coating/products/vps-lpps/mcraiy/ |
| Tocalo Co | TSE:3433 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mcraly-bond-coats | keep_flagged | Thermal spray coatings (coater, possibly powders) | https://www.hoganas.com/en/powder-technologies/surface-coating/products/vps-lpps/mcraiy/ |
| Howmet Aerospace | NYSE:HWM | unknown (-) | mcraly-bond-coats | keep_flagged | In-house Pt-aluminide and EB-PVD coatings on its own blades | https://www.hoganas.com/en/powder-technologies/surface-coating/products/vps-lpps/mcraiy/ |
| Oerlikon Metco (Oerlikon Surface Solutions) | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | plasma-spray-powder-agglomeration | keep_flagged | Agglomerated-and-sintered and HOSP YSZ powders (e.g. 204NS, 233A); makes its own spray-dry and plasma-densify lines (pio | https://www.oerlikon.com/metco/en/products-services/materials/oxide-ceramics/ceramic-powders/ |
| ATI Inc (ATI Powder Alloys / HPMC) | NYSE:ATI | unknown (-) | powder-screening-inspection | keep_flagged | Runs its own in-house sieving and cleanliness control for gas-atomized superalloy powder for disks. Captive process, not | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| AMETEK (specialty metal powders; also instruments) | NYSE:AME | unknown (-) | powder-screening-inspection | keep_flagged | Specialty metal powder maker for aerospace; in-house powder classification. Not a confirmed superalloy disk powder scree | https://www.sec.gov/Archives/edgar/data/1037868/000103786826000016/ame-20251231.htm |
| Carpenter Technology (Carpenter Powder Products) | NYSE:CRS | unknown (-) | powder-screening-inspection | keep_flagged | Captive in-house powder screening for superalloy powder (hypothesis). | https://www.sec.gov/Archives/edgar/data/17843/000001784326000034/crs-20260630.htm |
| Molymet (in-house rhenium recovery) | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Designs and operates its own roaster-gas scrubbing, ion-exchange and ammonium perrhenate / rhenium plants (captive, not  | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| Centerra Gold (Langeloth Metallurgical Facility) | TSX:CG / NYSE:CGAU | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Operates captive facility that recovers ammonium perrhenate and rhenium metal pellets from molybdenum disulfide processi | https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm |
| ATI Inc (hafnium sponge and metal processing) | NYSE:ATI | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Zirconium and hafnium specialty metal production in its AA&S segment (captive refining, not equipment sales) | https://www.sec.gov/Archives/edgar/data/1018963/000162828026068145/ati-20260927.htm |
| SECO/WARWICK (Retech Systems) | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Vacuum and atmosphere furnaces, including vacuum melting and hydrogen/atmosphere heat treatment; plausible supplier of r | https://www.secowarwick.com |
| Metso (Outotec heritage) hydrometallurgy and SX plants | Nasdaq Helsinki:METSO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Engineering and equipment for solvent-extraction, ion-exchange and roaster off-gas plants; plausible supplier of moly ro | https://www.metso.com |
| LANXESS (Lewatit ion-exchange resins) | XETRA:LXS (not registered for SEC periodic reports (F-6EF 0001193805-25-000850 2025-06-10); no verified US equity line) | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Strong-base ion-exchange resins used as the consumable in rhenium recovery columns (a consumable, not a plant) | https://lanxess.com |
| Ecolab (Purolite ion-exchange resins) | NYSE:ECL | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Ion-exchange resins (Purolite) usable for perrhenate recovery; consumable | https://www.purolite.com |
| Syensqo (Cyanex extractants) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | rhenium-hafnium-refining-equipment | keep_flagged | Organophosphorus solvent-extraction reagents (Cyanex) used in metal separations; plausible for Zr/Hf, unconfirmed | https://www.syensqo.com |
| ATI Inc. | NYSE:ATI | unknown (-) | superalloy-scrap-revert | keep_flagged | Specialty materials melter that uses nickel-bearing scrap and revert in its own melts; revert is mostly internal, not so | https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm |
| Carpenter Technology Corp | NYSE:CRS | unknown (-) | superalloy-scrap-revert | keep_flagged | Melter that uses scrap containing nickel, cobalt, titanium alloys as raw material; revert loop internal. | https://www.sec.gov/Archives/edgar/data/17843/000001784326000034/crs-20260630.htm |
| Daido Steel | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | superalloy-scrap-revert | keep_flagged | Japanese specialty melter; revert loop presumed internal, unverified. | https://www.tms.org/Superalloys/10.7449/1988/Superalloys_1988_367_376.pdf |
| Morgan Advanced Materials | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Alumina and technical-ceramic crucibles and thermal ceramics (Thermal Ceramics, Certech) | https://www.globalspec.com/industrial-directory/Refractory_crucible |
| Vesuvius plc | LSE:VSVS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Crucibles, refractories and ceramics for foundry, including metal-contact refractories; VIM-specific grade unverified | https://www.vesuvius.com/en/our-solutions/international/foundry/non-ferrous-foundry/crucibles-refractories-and-ceramics.html |
| RHI Magnesita N.V. | LSE:RHIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Magnesia and spinel refractories including specialty/non-ferrous and vacuum furnace linings (VIM-specific unverified) | https://www.rhimagnesita.com |
| Shinagawa Refractories Co. | TSE:5351 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Refractories; specialty ceramics; possible VIM-grade MgO/spinel linings (unverified) | https://www.shinagawa.co.jp |
| TYK Corporation | TSE:5363 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Refractories and fine ceramics incl. crucibles for special melting (unverified) | https://www.tyk.co.jp |
| Nippon Crucible Co. | TSE:5355 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Crucibles (graphite, ceramic) and refractories; VIM suitability unverified | https://www.nipponcrucible.co.jp |
| Saint-Gobain | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Fused and sintered zirconia/alumina ceramics (ZIRPRO, Coating Solutions); VIM crucibles unverified | https://www.saint-gobain.com |
| Kyocera Corp | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown (-) | vim-crucibles-refractories | keep_flagged | Alumina and zirconia fine-ceramic parts; crucibles for melting (unverified) | https://www.kyocera.com |
| Puyang Refractories Group | SZSE:002225 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Refractories incl. special-melting linings (unverified) | https://www.pyrf.com |
| Beijing Lier High-temperature Materials | SZSE:002392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Refractories (steel, special melting; unverified) | https://www.lier.com.cn |
| Chosun Refractories | KRX:000480 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-crucibles-refractories | keep_flagged | Refractories; VIM crucible relevance unverified | https://www.chosunref.co.kr |
| Danieli & C. Officine Meccaniche | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-var-furnaces-bearing | keep_flagged | VIM and ESR furnaces for special-steel mills | https://www.steelorbis.com/steel-news/latest-news/italys-galperti-special-alloys-awards-danieli-contract-for-new-furnaces-1451725.htm |
| ULVAC Inc. | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vim-var-furnaces-bearing | keep_flagged | Vacuum melting and arc/EB furnaces (specialty; Japan) | https://www.sec.gov/ |
| Tronox Holdings | NYSE:TROX | unknown (-) | zircon-flour-aero | keep_flagged | Zircon sand from mineral sands mining (Namakwa, KZN Sands, Cooljarloo); feedstock for calcining/milling; sells zircon to | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm |
| Rio Tinto (Richards Bay Minerals, QMM zirsil) | NYSE:RIO; also listed on LSE, ASX (symbol there not recorded) | unknown (-) | zircon-flour-aero | keep_flagged | Zircon (RBM) and zirsil (zircon-rich product, QMM Madagascar) | https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm |
| Iluka Resources | ASX:ILU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | zircon-flour-aero | keep_flagged | Zircon sand and concentrate (Jacinth-Ambrosia, Cataby, Eucla); the largest zircon producer by most accounts; sells large | https://www.chemanalyst.com/NewsAndDeals/NewsDetails/will-zircon-sand-prices-continue-to-rise-amid-tightening-supply-43929 |
| Kenmare Resources | KMR (listings unpaired: LSE / Euronext Dublin); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | zircon-flour-aero | keep_flagged | Zircon co-product from Moma mine, Mozambique, with ilmenite | https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/sbsw-20251231.htm |
| Energy Fuels (incl. former Base Resources assets) | NYSE American:UUUU | unknown (-) | zircon-flour-aero | keep_flagged | Heavy mineral sands products including zircon (ilmenite, rutile, zircon) from Kwale (Kenya) and development projects | https://www.sec.gov/Archives/edgar/data/1385849/000138584926000037/efr-20260930.htm |
| Imerys | Euronext Paris:NK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | zircon-flour-aero | keep_flagged | Fused minerals and investment casting materials; zircon sourcing unverified | https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm |
| Wacker Chemie | XETRA:WCH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Chlorosilanes and silicone monomers by the Direct Process; MTS is a co-product (hypothesis). | https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm |
| Shin-Etsu Chemical | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomers and chlorosilanes; MTS co-product (hypothesis). | https://gelest.com/?p=12048 |
| Dow | NYSE:DOW | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomers; MTS co-product. Dow stopped polysiloxane operations at Barry, Wales in May 2026. | https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm |
| Elkem ASA (Elkem Silicones) | OSE:ELK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomers and chlorosilanes (hypothesis). | https://gelest.com/?p=12048 |
| Evonik Industries | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown (-) | cvi-precursor-gases | keep_flagged | Chlorosilanes (own knowledge; unconfirmed MTS). | https://gelest.com/?p=12048 |
| Hoshine Silicon Industry | SSE:603260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Chinese silicone monomer (DMC) producer; MTS co-product is plausible (hypothesis). | https://gelest.com/?p=12048 |
| Dongyue Group | HKEX:189 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomer producer in China (hypothesis). | https://gelest.com/?p=12048 |
| Zhejiang Xinan Chemical Industrial Group | SSE:600596 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomer producer in China (hypothesis). | https://gelest.com/?p=12048 |
| Hubei Xingfa Chemicals | SSE:600141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Silicone monomer producer in China (hypothesis). | https://gelest.com/?p=12048 |
| Merck KGaA (Sigma-Aldrich) | XETRA:MRK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Sells deposition-grade MTS (99.99% metals basis); likely reseller or repackager. | https://sigmaaldrich.com/PG/en/product/aldrich/679208 |
| Linde | Nasdaq:LIN | unknown (-) | cvi-precursor-gases | keep_flagged | Electronic-grade BCl3 and NH3 (hypothesis). | https://gelest.com/?p=12048 |
| Air Liquide | Euronext Paris:AI (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Specialty gases incl. BCl3, NH3 (hypothesis). | https://gelest.com/?p=12048 |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) | TSE:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Specialty gases incl. BCl3 (hypothesis). | https://gelest.com/?p=12048 |
| Kanto Denka Kogyo | TSE:4047 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Fluorine and chlorine specialty gases; BCl3 is plausible (hypothesis). | https://gelest.com/?p=12048 |
| Resonac Holdings | TSE:4004 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Electronic specialty gases incl. NH3 and BCl3 (hypothesis). | https://gelest.com/?p=12048 |
| Jiangsu Nata Opto-electronic Material | SZSE:300346 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | cvi-precursor-gases | keep_flagged | Electronic specialty gases; BCl3 unconfirmed. | https://gelest.com/?p=12048 |
| SECO/WARWICK (Retech) | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | high-current-dc-power-supplies | keep_flagged | VAR furnaces with a DC power supply and drip-short control | https://www.secowarwick.com/wp-content/uploads/2021/03/VACUUM-ARC-REMELTING-VAR-FURNACES.pdf |
| ABB (high-power rectifiers) | SIX Swiss Exchange:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown (-) | high-current-dc-power-supplies | keep_flagged | High-current rectifiers for DC arc furnaces (not specifically for VAR) | https://new.abb.com/power-electronics/high-power-rectifiers/high-current-rectifiers/applications/dc-electric-arc-furnaces |
| inTEST Corp (Ambrell) | NYSE American:INTT | unknown (-) | induction-heating-furnaces-forging | keep_flagged | Ambrell precision induction heating systems (EKOHEAT, EASYHEAT); precision-focused, forging billet use not evidenced. | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm |
| Neturen Co., Ltd. | TSE:5976 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | induction-heating-furnaces-forging | keep_flagged | Induction heating equipment and induction hardening/heat treatment services. | https://www.neturen.co.jp |
| Danieli & C. (Rotelec induction) | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | induction-heating-furnaces-forging | keep_flagged | Steel-plant equipment incl. induction heating (own knowledge); forging billet role unchecked. | https://www.danieli.com |
| SECO/WARWICK (Retech) | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | large-fabricated-vessels-melt | keep_flagged | Vacuum arc remelting chamber furnaces and large vacuum furnaces | https://directindustry.com/prod/seco-warwick-sa/product-16223-2073193.html |
| Danieli | listing not verified (research names Borsa Italiana); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown (-) | large-fabricated-vessels-melt | keep_flagged | VIM and ESR furnaces (8 t VIM, 10 t ESR for Galperti, 2026); ticker not verified (DAN/DANR) | https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces |
| Japan Steel Works | TSE:5631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Heavy forgings, large steel castings, forging/extrusion presses and hydraulic equipment (own heavy-steel works). | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Forging-Presses-Research-Competitive-41782052 |
| Danieli | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Forging and extrusion presses (Danieli Breda), with in-house heavy fabrication. | https://www.sms-group.com/open-die-forging-plants-new62fccd95ae36b031111719/download |
| Hitachi Zosen (Kanadevia) | TSE:7004 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Large presses and heavy fabrication; ticker/name post-rename to Kanadevia unverified. | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Forging-Presses-Research-Competitive-41782052 |
| Kurimoto | TSE:5602 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Hot forging press vendor per list; also heavy castings. | https://marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Hot-Forging-Press-Competitive-39398409 |
| China First Heavy Industries (CFHI) | SSE:601106 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Heavy forging presses and heavy castings/forgings; builds large presses (Erzhong/CFHI named in vendor lists). | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Forging-Presses-Research-Competitive-41782052 |
| Kobe Steel | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | press-fabrication-heavy-castings | keep_flagged | Heavy forgings and castings; map-record maker. | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Forging-Presses-Research-Competitive-41782052 |
| Horiba Ltd (STEC mass flow controllers) | TSE:6856 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Horiba, Ltd./ADR (CIK 2088827); not verified as this company)) | unknown (-) | process-control-mfc-cvi | keep_flagged | Semiconductor MFCs. A market report calls it the largest, at about 61 percent of the semiconductor MFC market. | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Azbil Corp | TSE:6845 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Azbil Corporation/ADR (CIK 2108185); not verified as this company)) | unknown (-) | process-control-mfc-cvi | keep_flagged | Mass flow controllers and process control (hypothesis from knowledge and search lists) | https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Semiconductor-Mass-Flow-Controller-39419675 |
| Ichor Holdings | Nasdaq:ICHR | unknown (-) | process-control-mfc-cvi | keep_flagged | Gas delivery systems with MFCs. Ichor makes its own Advanced Flow Controller, patented, and also integrates bought-in MF | https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm |
| Graco Inc | NYSE:GGG | unknown (-) | rtm-presses-moulds | keep_flagged | Resin transfer molding dispense/injection systems (injection side only, not presses or moulds) | https://www.sec.gov/Archives/edgar/data/42888/000004288825000011/ggg-20241227.htm |
| Albany International (Albany Engineered Composites) | NYSE:AIN | unknown (-) | rtm-presses-moulds | keep_flagged | In-house RTM moulds and processes for LEAP/GE9X cases and blades (user and in-house toolmaker, not a seller) | https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm |
| Hexcel Corp | NYSE:HXL | unknown (-) | rtm-presses-moulds | keep_flagged | HexTool carbon prepreg for composite tooling (tooling material, not presses/moulds) | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Core Natural Resources (Touchstone Advanced Composites) | NYSE:CNR | unknown (-) | rtm-presses-moulds | keep_flagged | Aerospace composite tooling using CFOAM carbon foam (acquired 2023); not steel RTM moulds | https://www.sec.gov/Archives/edgar/data/1710366/000171036626000007/cnr-20251231.htm |
| Stratasys | Nasdaq:SSYS | unknown (-) | rtm-presses-moulds | keep_flagged | 3D-printing systems/materials usable for composite and injection-mould tooling (substitute route) | https://www.sec.gov/Archives/edgar/data/1517396/000162828026015079/ssys-20251231.htm |
| Toho Titanium Co., Ltd. | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ticl4-chlorination-feedstock | keep_flagged | In-house TiCl4 for its own Kroll sponge (Chigasaki and Wakamatsu sites); co-owner of ATTM | https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm |
| Osaka Titanium Technologies Co., Ltd. | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | ticl4-chlorination-feedstock | keep_flagged | In-house TiCl4 for own sponge (Amagasaki, Japan) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium.pdf |
| The Chemours Company | NYSE:CC | unknown (-) | ticl4-chlorination-feedstock | keep_flagged | Chloride-process TiCl4 for pigment; historically sold merchant TiCl4. Not confirmed as metal-grade supplier | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium.pdf |
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | Nasdaq Stockholm:ATCO-A / Nasdaq Stockholm:ATCO-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | not_checked | Edwards: semiconductor dry pumps, boosters and gas abatement. Leybold: dry and oil-sealed pumps. CS Clean Solutions: aba | https://www.sec.gov/Archives/edgar/data/933974/000162828026075072/azta-20260930.htm |
| Ebara Corporation | Tokyo:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Semiconductor dry vacuum pumps and point-of-use abatement; named leader in abatement. Products are used in chip fabs, an | https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm |
| ULVAC, Inc. | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Dry pumps, rotary and Roots pumps and vacuum furnaces; in the engine's index already. | https://www.gminsights.com/de/industry-analysis/dry-vacuum-pumps-market |
| Global Standard Technology (GST) | KOSDAQ:083450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Semiconductor point-of-use abatement (scrubbers) and chillers; named among top-five abatement firms. Ticker from memory, | https://m.giikorea.co.kr/report/qyr1873669-semiconductor-abatement-systems-global-market.html |
| Hanbell Precise Machinery Co. | TWSE:8478 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Screw compressors and dry vacuum pumps (reported to supply semiconductor dry pumps). | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Semiconductor-Dry-Vacuum-Pump-41775872 |
| Ingersoll Rand Inc. | NYSE:IR | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Gardner Denver vacuum pumps and blowers; broad industrial, not chlorosilane-specific. | https://www.gminsights.com/de/industry-analysis/dry-vacuum-pumps-market |
| Nippon Sanso Holdings (via Japan Pionics, scrubbers) | Tokyo:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Dry-type exhaust gas scrubbers for halogen and hydride gases via subsidiary Japan Pionics (ownership from memory, unveri | https://www.edwardsvacuum.com/en-ca/sys/site-map |
| CECO Environmental Corp. | TXSE:CECO | unknown (-) | vacuum-pumps-exhaust-scrubbers-cvi | keep_flagged | Industrial wet scrubbers for acid gas (HCl); a generic alternative for large central abatement, not a vacuum-pump maker. | https://www.sec.gov/Archives/edgar/data/1173420/000117184326000374/ex_909308.htm |
| Albany International (AEC, blade and case preform weaver; buyer) | NYSE:AIN | unknown (-) | composite-fan-blades | not_checked | 3D-woven carbon fibre preforms and resin-transfer-moulded composite components (fan blades and cases) | https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm |
| Mitsubishi Chemical Group (carbon fibre, Tokai and Sacramento) | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-prepreg | not_checked | Aerospace-grade carbon fibre and prepreg (an upstream input), with capacity expansion planned. It does not make fan blad | https://www.chemanalyst.com/NewsAndDeals/NewsDetails/mitsubishi-chemical-corporation-to-expand-carbon-fiber-capacity-in-japan-40416 |
| Syensqo (Cytec Solvay Group heritage) | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | carbon-fibre-prepreg | not_checked | Aerospace carbon fibre and epoxy prepreg and resin systems (Cytec heritage). It does not make fan blades or fan cases, a | https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm |
| Teijin (Teijin Carbon America / Tenax) | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | carbon-fibre-prepreg | not_checked | Tenax aerospace carbon fibre and prepreg, including prepreg adopted for the Airbus UltraFan nacelle. No evidence of fan  | https://compositesworld.com/news/teijin-tenax-carbon-fiber-prepreg-adopted-for-ultrafan-aeroengine-nacelle |
| Danieli (Danieli Breda) | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | forging-presses-ring-mills | not_checked | Open-die/fast-forging hydraulic press line (about 70 MN) for superalloys and a radial-axial ring-rolling mill revamp, no | https://www.aist.org/danieli-to-supply-new-forging-line-for-smp |
| Park-Ohio Holdings (Erie Press Systems, Ajax/CECO/Erie Press, Ajax Tocco Magnethermic) | Nasdaq:PKOH | unknown (-) | induction-heating-furnaces-forging | not_checked | Erie hydraulic closed/open-die forging and ring-rolling presses, Ajax-CECO mechanical and hammer presses, and Ajax Tocco | https://www.manufacturingtomorrow.com/news/2019/06/17/erie-press-systems-merges-with-ajax-ceco-to-become-the-largest-forging-equipment-supplier-in-north-america/13561 |
| USA Rare Earth, Inc. | Nasdaq:USAR | unknown (-) | yttrium-oxide-separation | not_checked | Demonstration-scale yttrium oxide samples; yttrium metal from Less Common Metals | https://investors.usare.com/news-releases/news-release-details/usa-rare-earth-delivers-first-yttrium-oxide-samples-wheat-ridge |
| Azad Engineering | NSE:AZAD (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | sx-turbine-blades-aero | not_checked | Rotating and stationary airfoils for industrial gas turbines; some aero engine blades and vanes | https://powerline.net.in/2025/01/20/azad-engineering-signs-supply-agreement-with-ge-vernova-international-for-112-million/ |
| Tunan Co (图南股份) | SZSE:300855 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | superalloy-melt-stock | not_checked | Wrought and cast superalloy materials and large precision-cast engine casings |  |
| Wanze Co (Wanze Shares) / 万泽股份 | SZSE:000534 | unknown (-) | sx-turbine-blades-aero | not_checked | Equiaxed, DS and single-crystal turbine blades (about 60k/yr) and small powder-disk capacity | https://m.gelonghui.com/news/5259247 |
| Yingliu Shares (Anhui Yingliu) - Ying Liu / Yingliu see above; Yingliu Shares 应流股份 (same as 603308) | SSE:603308 | unknown (-) | sx-turbine-blades-aero | not_checked | Superalloy turbine blades (including single-crystal for overseas engines) and casings for aero engines and gas turbines |  |
| KGHM Polska Miedz | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | rhenium | not_checked | APR (min 69.4% Re) and rhenium metal from copper smelter gas scrubbing | https://kghm.com/en/node/16792 |
| Rolls-Royce | LSE:RR. (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | mod-compressor | not_checked | Own compressors for competing engines; not GE90/GE9X; RTX disclosed HPC part retirements. | https://www.sec.gov/Archives/edgar/data/101829/000010182926000006/rtx-20251231.htm |
| Evonik | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown (-) | colloidal-silica-binders | not_checked | [note kept private] | https://www.grace.com |
| Merck KGaA | XETRA:MRK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | colloidal-silica-binders | not_checked | [note kept private] | https://www.grace.com |
| Wacker Chemie | XETRA:WCH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown (-) | colloidal-silica-binders | not_checked | [note kept private] | https://www.grace.com |
| Solvay | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown (-) | ytterbium-oxide | keep_flagged | Rare earth oxides and formulations; Yb2O3 unconfirmed | https://www.chemicalbook.com/Manufacturers/YTTERBIUM.htm |
| Syensqo | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | ytterbium-oxide | keep_flagged | Rare earth oxides and formulations; Yb2O3 unconfirmed | https://www.chemicalbook.com/Manufacturers/YTTERBIUM.htm |
| Solvay | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown (-) | heavy-rare-earth-separation-yttrium | not_checked | Rare-earth separation and formulations at La Rochelle. Yttrium oxide possible. | https://rare-earth-mining.com/yttrium-producers/ |
| Syensqo | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown (-) | heavy-rare-earth-separation-yttrium | not_checked | Rare-earth separation and formulations at La Rochelle. Yttrium oxide possible. | https://rare-earth-mining.com/yttrium-producers/ |

## Makers by node

### L1 Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts (`engine-aftermarket-mro`)

- Content per parent: One shop visit per engine every 5-10 years; GE90 second visit is heavier (compressor work).
- Constraint: Spare part supply (castings, forgings), repair slots, tooling and engineers. GE says shops are oversubscribed and parts demand exceeds supply; Bain sees a 10-20% parts gap. OEM approval and data rights limit third parties.
- Substitution: Buy used serviceable material or a lease engine; use PMA or DER repairs where approved. Parking aircraft is the only real substitute.
- Qualified makers: unknown
- Concentration: GE holds the IP, new parts and long-term contracts for the GE90. Independents (MTU, Lufthansa Technik, AFI KLM, Emirates, HAECO) do GE90 overhaul under licence or agreement. HEICO leads in PMA parts. Share figures not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace (GE Engine Services) |  | NYSE:GE | unknown | keep | Dominant; holds IP and long-term contracts | supply_agreement LATAM Airlines 2021-06-18 |
| HEICO Corporation (Flight Support Group) |  | NYSE:HEI / NYSE:HEI-A | unknown | keep | Leading independent PMA source |  |
| MTU Aero Engines (MTU Maintenance) | Germany | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Major independent GE90 MRO |  |
| Chromalloy |  | private | unknown | not_checked | Repair and coating specialist |  |
| Lufthansa Technik | Germany | parent XETRA:LHA | unknown | keep_flagged |  |  |
| Emirates Engineering (Emirates Group) | UAE | state_owned | unknown | not_checked |  |  |
| TAT Technologies |  | Nasdaq:TATT; also listed on TASE (symbol there not recorded) | unknown | drop |  |  |
| SIFCO Industries |  | NYSE American:SIF | unknown | drop |  |  |
| FTAI Aviation |  | Nasdaq:FTAI | unknown | drop |  |  |

### L1 Combustor module (liner, fuel nozzles, dome) (`mod-combustor`)

- Content per parent: 1 combustor per engine; GE9X has CMC liners (hypothesis from GE public material).
- Constraint: CMC liners need SiC fibre and CVI capacity; nozzles and liners need Hastelloy X/Haynes-type sheet.
- Substitution: Metal liners with thermal barrier coating (GE90) instead of CMC at a fuel-burn penalty.
- Qualified makers: unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace |  | NYSE:GE | unknown | keep |  |  |
| Woodward, Inc. |  | Nasdaq:WWD | unknown | keep |  |  |
| TransDigm Group |  | NYSE:TDG | unknown | keep_flagged |  |  |
| Parker-Hannifin (Parker Aerospace) |  | NYSE:PH | unknown | keep_flagged |  |  |
| Doncasters (DPC Holdings) |  | NYSE:DPC | unknown | not_checked |  |  |
| Howmet Aerospace |  | NYSE:HWM | unknown | not_checked |  |  |
| Hanwha Aerospace (PSM) |  | KRX:012450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chromalloy |  | private | unknown | not_checked |  |  |
| IHI Corporation |  | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown | drop |  |  |

### L1 Compressor module (booster and high-pressure compressor) (`mod-compressor`)

- Content per parent: 1 booster plus 1 HPC per engine (10 HPC stages on GE90, 11 on GE9X, GE public data, hypothesis).
- Constraint: Rotors contain life-limited disks and drums; blisks and nickel rear stages need forged and machined superalloy.
- Substitution: None practical; stage count and alloys are fixed at certification.
- Qualified makers: Unknown; GE9X compressor is single-OEM controlled with 4 named partners.
- Concentration: Highly concentrated: GE designs and assembles, makes airfoils in-house, with Safran, MTU and IHI as partners.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace |  | NYSE:GE | unknown | not_checked |  |  |
| Safran (Safran Aero Boosters, Safran Aircraft Engines) |  | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| MTU Aero Engines AG |  | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| IHI Corporation | Japan | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown | not_checked |  |  |
| Avio Aero |  | subsidiary | unknown | not_checked |  |  |
| Rolls-Royce | UK | LSE:RR. (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Pratt & Whitney (RTX) | US | parent NYSE:RTX | unknown | not_checked |  |  |

### L1 Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) (`mod-controls-fuel`)

- Content per parent: 1 FADEC, 1 hydromechanical fuel control and several dozen sensors per engine.
- Constraint: Electronics, sensors and precision valves; repo notes shortage part numbers for GE90 ECU and fuel control.
- Substitution: None; part numbers are certified. PMA copies possible for some parts.
- Qualified makers: Effectively sole-source per engine programme: Woodward/Convergence for fuel systems, FADEC Alliance for FADEC on GE9X; sensors have a few qualified makers (Crane, AMETEK, Kulite)
- Concentration: Very high for GE large engines: fuel system via Woodward-GE JV, FADEC via BAE/Safran-GE alliance; sensors and actuators more fragmented.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Woodward, Inc. | US | Nasdaq:WWD | unknown | not_checked | Dominant fuel-system supplier for GE large engines | Joint venture (Convergence Fuel Systems LLC), amended LLC agreement 2016-01-04 General Electric / GE Aerospace |
| GE Aerospace | US | NYSE:GE | unknown | not_checked |  |  |
| FADEC Alliance (FADEC International LLC + GE) |  | private | unknown | not_checked | Exclusive FADEC supplier for GE9X |  |
| BAE Systems plc (FADEC International partner) | UK | LSE:BA. (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists BAE SYSTEMS PLC /FI/ (CIK 895564); not verified as this company)) | unknown | keep_flagged |  |  |
| Safran Electronics & Defense / Safran Aircraft Engines | France | Euronext Paris:SAF | unknown | not_checked |  |  |
| Collins Aerospace (RTX Corp) | US | parent NYSE:RTX | unknown | not_checked |  |  |
| Parker-Hannifin | US | NYSE:PH | unknown | not_checked |  |  |
| Crane Co | US | NYSE:CR | unknown | keep_flagged |  |  |
| AMETEK (Engineered Interconnect/Electronic Instruments aerospace: Rosemount Aerospace, engine sensors) | US | NYSE:AME | unknown | not_checked |  |  |
| Triumph Group (Triumph Integrated Systems / Aerospace Systems) | US | private | unknown | not_checked |  |  |
| Honeywell International | US | Nasdaq:HON | unknown | not_checked |  |  |
| Moog Inc. | US | NYSE:MOG-A / NYSE:MOG-B | unknown | keep_flagged |  |  |
| Curtiss-Wright Corporation | US | NYSE:CW | unknown | not_checked |  |  |
| Kulite Semiconductor Products | US | private | unknown | not_checked |  |  |
| Liebherr-Aerospace | Switzerland/Germany | private | unknown | not_checked |  |  |
| Senior plc (candidate) | UK | LSE:SNR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Smiths Group (candidate) | UK | LSE:SMIN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Servotronics, Inc. (acquired by TransDigm July 2025) | US | not an investable equity (equity delisted 2025-07-01, 25-NSE 0001143313-25-000040; reporting terminated 2025-07-11, 15-12G 0001193125-25-157860); parent NYSE:TDG | unknown | drop |  |  |
| Nabtesco Corp (candidate) | Japan | TSE:6268 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L1 Fan module (fan blades, fan case, fan frame) (`mod-fan`)

- Content per parent: One fan module per engine: 22 blades on GE90, 16 on GE9X (GE public data, hypothesis); one case; one disk.
- Constraint: Composite blades take 3D layup, resin injection and long curing; only GE-Safran's CFAN and Safran make them in volume. Fan disk is a titanium life-limited part.
- Substitution: Metal (titanium) hollow blades are possible (Rolls-Royce, Pratt) but heavier and costlier; GE has used composites since GE90 so switching is a redesign.
- Qualified makers: Unknown; GE9X blades from CFAN, cases from Albany; LEAP exclusive to Albany/CFAN
- Concentration: Very high on the GE composite fan: CFAN for blades, Albany for GE9X and LEAP cases. Hollow-titanium route is captive to Rolls-Royce and Pratt.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace |  | NYSE:GE | unknown | keep |  |  |
| CFAN (GE-Safran JV, San Marcos TX) |  | private | unknown | not_checked |  |  |
| Albany International (Albany Engineered Composites) |  | NYSE:AIN | unknown | keep |  |  |
| Safran (Safran Aircraft Engines) |  | EPA:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Rolls-Royce plc |  | LSE:RR. (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Pratt & Whitney (RTX) |  | subsidiary | unknown | drop |  |  |

### L1 High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) (`mod-hpt`)

- Content per parent: 1 HPT per engine; roughly 60-90 blades and a similar count of vanes across two stages (hypothesis).
- Constraint: Single-crystal casting yield, ceramic core supply, rhenium and hafnium supply and coating capacity. Blades wear out and are replaced at every shop visit.
- Substitution: CMC shrouds and nozzles (GE9X) reduce cooling air but need their own supply chain. No substitute for metal blades in stage 1 today.
- Qualified makers: Few (about 5 independent casters plus OEM captives); hypothesis
- Concentration: Howmet plus PCC reportedly about 80% of critical casting capacity (hypothesis, trade commentary); GE moving to own CPP.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace | US | NYSE:HWM | unknown | keep |  |  |
| Precision Castparts (PCC Airfoils) |  | parent NYSE:BRK-B / NYSE:BRK-A | unknown | keep |  |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep |  |  |
| Chromalloy |  | private | unknown | not_checked |  |  |
| SIFCO Industries | US | NYSE American:SIF | unknown | keep_flagged |  |  |
| Safran | France | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| MTU Aero Engines | Germany | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| IHI Corporation | Japan | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown | keep_flagged |  |  |
| Mitsubishi Heavy Industries | Japan | TSE:7011 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Azad Engineering | India | NSE:AZAD (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| PTC Industries / Aerolloy | India | NSE:PTCIL | unknown | keep_flagged |  |  |
| Anhui Yingliu Electromechanical | China | SSE:603308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Wanze Co (Wanze Shares) / 万泽股份 | China | SZSE:000534 | unknown | keep_flagged |  |  |
| Yingliu Shares (Anhui Yingliu) - Ying Liu / Yingliu see above; Yingliu Shares 应流股份 (same as 603308) | China | SSE:603308 | unknown | keep_flagged |  |  |
| Tunan Co (图南股份) | China | SZSE:300855 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| AECC Aero Science & Technology / AECC Aviation Power (Chinese state aero-engine group) |  | state_owned | unknown | not_checked |  |  |
| SpaceX (Bastrop foundry, entrant) |  | private | unknown | not_checked |  |  |
| GE Aerospace (in-house, Avio Aero) | US | NYSE:GE | unknown | keep |  |  |
| Consolidated Precision Products (acquisition pending) | US | private | unknown | keep |  |  |
| Kawasaki Heavy Industries | Japan | TSE:7012 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L1 Low-pressure turbine module (`mod-lpt`)

- Content per parent: 1 LPT per engine, 6 stages on GE9X (hypothesis).
- Constraint: TiAl casting and machining is a niche; large shaft and case forgings.
- Substitution: Nickel-alloy blades (heavier) replace TiAl.
- Qualified makers: unknown; GE and Safran design authorities control approvals
- Concentration: High: GE/Avio Aero dominates GE-family LPT blades; Safran does CFM LEAP.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace (incl. Avio Aero, Colibrium Additive/AP&C) |  | NYSE:GE | unknown | keep |  |  |
| Safran (Safran Aircraft Engines) |  | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| MTU Aero Engines |  | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| IHI Corporation |  | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown | keep_flagged |  |  |
| Howmet Aerospace |  | NYSE:HWM | unknown | keep_flagged |  |  |
| PCC (Wyman-Gordon, Airfoils) / Berkshire Hathaway |  | subsidiary | unknown | keep_flagged |  |  |
| ATI Inc. |  | NYSE:ATI | unknown | keep_flagged |  |  |
| DPC Holdings (Doncasters) |  | NYSE:DPC | unknown | keep_flagged |  |  |

### L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre (`cmc-components`)

- Content per parent: GE9X: CMC combustor liner plus HPT stage 1 shroud and nozzle (hypothesis); a few kilograms of fibre per engine.
- Constraint: Fibre capacity (NGS Japan, GE Huntsville plant targeted 10 t/yr fibre and 20 t/yr CMC material per GE 2015-18 plans), slow furnace cycles (weeks), tooling. Almost captive to GE and Safran.
- Substitution: Metal parts with thermal barrier coating and more cooling air (efficiency loss). Oxide CMC for cooler parts.
- Qualified makers: Fibre: roughly 2 sources qualified for LEAP (NGS and GE Huntsville). Parts: GE principally; PCC and Safran developing or supplying.
- Concentration: Very high. Aerospace SiC fibre comes from essentially two sources: NGS Advanced Fibers (Toyama, JV of Nippon Carbon, GE and Safran) and GE's Huntsville plant. CMC parts come mostly from GE (Asheville) with minor others. Based on snippets and 10-K statements; shares unknown.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| GE Aerospace (GE Vernova is separate) | US | NYSE:GE | unknown | keep_flagged | The dominant maker; it designs, certifies and builds most of the world's engine  | other Safran (CFM International) |
| NGS Advanced Fibers Co., Ltd. (Toyama, Japan) | Japan | private | unknown | not_checked | Main merchant-qualified aerospace SiC fibre outside GE's Huntsville plant. Proba |  |
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Listed way to own the Nicalon fibre. It is the only listed pure-ish fibre play f |  |
| Safran (Safran Ceramics, Safran Aircraft Engines) | France | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Second CMC developer of note. Details are from my knowledge, not verified. |  |
| Precision Castparts (PCC), subsidiary of Berkshire Hathaway | US | parent NYSE:BRK-B / NYSE:BRK-A | unknown | keep | A second US CMC part maker, with PCC's breadth in engine castings. Customers are |  |
| Rolls-Royce plc | UK | LSE:RR. (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Developer, not a merchant supplier. |  |
| Free Form Fibers; COI Ceramics; Specialty Materials; Starfire Systems; IHI; Suzhou Saifei (China) |  | unknown | unknown | not_checked | Candidates to check, especially the China SiC fibre developers and IHI (TSE:7013 |  |
| Ube Corporation | Japan | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Alternative fibre source. Not shown to be qualified on LEAP. |  |
| CVD Equipment Corporation | US | Nasdaq:CVV | unknown | drop | [note kept private] |  |

### L2 Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) (`composite-fan-blades`)

- Content per parent: Each engine has one set of fan blades (GE90: 22 blades; GE9X: 16 blades, per a GE Aerospace web summary, hypothesis) plus one fan case. LEAP-1A and LEAP-1B each carry 18 woven carbon blades (my knowledge, hypothesis).
- Constraint: Carbon fibre (aerospace grade intermediate-modulus) from Hexcel and Toray; autoclave capacity; 3D weaving looms; titanium leading-edge forming. Albany is exclusive LEAP supplier so a single plant disruption halts the engine.
- Substitution: Titanium wide-chord hollow blades (heavier, costlier); GE90 composite design cannot switch without re-certification.
- Qualified makers: At least 2 fan blade and case makers verified (Albany ASC for LEAP and the GE9X fan case, GE in-house for GE90/GE9X blades, plus CFAN as a likely JV); 5 aerospace carbon-fibre makers, only Hexcel confirmed as supplying engine OEMs.
- Concentration: Very high. LEAP blades and cases are single-sourced to Albany Safran Composites. GE9X blades are largely GE in-house. The fibre comes from about five qualified sources, with Hexcel the one confirmed on engine programmes.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Albany International (Albany Engineered Composites / Albany Safran Composites, LLC) | US (plants in US, France, Mexico, Germany) | NYSE:AIN | unknown | keep | Sole supplier of LEAP composite fan blades and cases; GE9X fan case supplier | supply_agreement Safran (CFM LEAP programme) |
| Hexcel Corporation | US (carbon fibre at Salt Lake City, Utah; prepreg and textiles in France, Spain, UK and elsewhere) | NYSE:HXL | unknown | keep_flagged | One of the few aerospace-grade carbon-fibre sources, with a large installed base |  |
| GE Aerospace (captive composite fan blade and case operations, Batesville MS) | US | NYSE:GE | unknown | keep_flagged | OEM and largest in-house maker of GE90/GE9X blades; the Batesville plant has mad |  |
| CFAN (GE-Safran joint venture) | US (San Marcos, Texas) | private | unknown | not_checked | Fan-blade maker and Hexcel customer. Its current product mix was not verified. |  |
| Toray Industries (incl. Toray Advanced Composites and Toray Composite Materials America) | Japan (also US, France) | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Largest carbon-fibre maker; potential alternative fibre source, not shown here a |  |
| Mitsubishi Chemical Group (carbon fibre, Tokai and Sacramento) | Japan / US | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Alternative fibre source, expanding |  |
| Teijin (Teijin Carbon America / Tenax) | Japan / US / Germany | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Alternative fibre source; no fan-blade role confirmed |  |
| Syensqo (Cytec Solvay Group heritage) | Belgium / US | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged | One of the few aerospace fibre and prepreg makers |  |
| Albany International (AEC, blade and case preform weaver; buyer) | US | NYSE:AIN | unknown | not_checked |  |  |
| Park Aerospace Corp. | US (Newton, Kansas) | NYSE:PKE | unknown | drop | Small niche prepreg maker. No fan blade role confirmed. |  |
| StandardAero (EB Airfoils) | US | NYSE:SARO | unknown | drop | Aftermarket repair provider |  |

### L2 Compressor blades, vanes, blisks and cases (titanium and nickel) (`compressor-airfoils-cases`)

- Content per parent: Hundreds of airfoils per engine; cases a few rings (hypothesis).
- Constraint: Titanium billet and forging capacity; five-axis machining and inspection; GE and partners buy from a limited set.
- Substitution: Hybrid; none quickly.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace |  | NYSE:HWM | unknown | keep_flagged |  |  |
| ATI Inc. |  | NYSE:ATI | unknown | keep_flagged |  |  |
| SIFCO Industries |  | NYSE American:SIF | unknown | keep_flagged |  |  |
| Azad Engineering | India | AZAD (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |
| MTU Aero Engines | Germany | XETRA:MTX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Safran Aircraft Engines | France | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| IHI Corporation | Japan | TSE:7013 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IHI Corporation/ADR (CIK 1567526); not verified as this company)) | unknown | keep_flagged |  |  |
| Kawasaki Heavy Industries | Japan | TSE:7012 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Rolls-Royce Holdings | UK | LSE:RR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Pratt & Whitney (RTX) |  | subsidiary | unknown | not_checked |  |  |
| PCC (Wyman-Gordon, Carlton Forge, PCC Airfoils) |  | subsidiary | unknown | not_checked |  |  |
| DPC Holdings (Doncasters) | UK | NYSE:DPC | unknown | not_checked |  |  |
| Bharat Forge | India | 500493 (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | not_checked |  |  |
| Hanwha Aerospace | South Korea | KRX:012450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Otto Fuchs |  | private | unknown | not_checked |  |  |
| Aubert & Duval |  | private | unknown | not_checked |  |  |
| Leistritz |  | private | unknown | not_checked |  |  |
| GE Aerospace (with Avio Aero) |  | NYSE:GE | unknown | not_checked |  |  |
| Mitsubishi Heavy Industries | Japan | TSE:7011 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Hindustan Aeronautics | India | NSE:HAL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| AECC Aviation Power | China | SZSE:000738 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L2 Large-engine test cells (GE90-rated, over 100,000 lbf) (`engine-test-cells`)

- Constraint: Not researched; makers from own knowledge (hypothesis).
- Substitution: Use OEM-owned cells (GE Evendale/Peebles) or another MRO's cell and ship the engine (Feasible short term but adds days and shipping cost; slows turnaround.); Test cells rated for smaller engines (CFM LEAP, CF6) (Not for GE90/GE9X thrust.)
- Qualified makers: Unknown
- Concentration: Very concentrated, few specialist builders; unverified

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aero Systems Engineering |  | private | unknown | not_checked |  |  |
| Advanced Test Systems |  | private | unknown | not_checked |  |  |
| Calspan |  | private | unknown | not_checked |  |  |

### L2 Fuel pumps, metering units, actuators and engine sensors (`fuel-control-sensors`)

- Content per parent: 1 pump/metering set and 10-30 sensors per engine (hypothesis).
- Constraint: Low volume precision machining and electronics, OEM-only part numbers; PMA possibilities.
- Substitution: Used serviceable units; PMA where approved.
- Qualified makers: At least 3 named GE90 fuel-system suppliers: Woodward for the HMU, Argo-Tech (Eaton) for the pump and Parker for nozzles. The GE9X FADEC is from FADEC Alliance.
- Concentration: Single-named OEM supplier per part number on the GE90, according to the GE CMM index snippet. Woodward dominates metering.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Woodward, Inc. | US | Nasdaq:WWD | unknown | not_checked | Dominant independent fuel control maker |  |
| Eaton Corporation plc (Argo-Tech, aerospace fuel pumps) | Ireland | NYSE:ETN | unknown | not_checked |  |  |
| Parker Hannifin Corp | US | NYSE:PH | unknown | not_checked |  |  |
| Crane Company | US | NYSE:CR | unknown | keep |  |  |
| Curtiss-Wright Corp | US | NYSE:CW | unknown | not_checked |  |  |
| AMETEK Inc | US | NYSE:AME | unknown | not_checked |  |  |
| RTX Corp (Collins Aerospace) | US | NYSE:RTX | unknown | not_checked |  |  |
| BAE Systems plc (FADEC Alliance, FADEC electronics) | UK | LSE:BA. (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists BAE SYSTEMS PLC /FI/ (CIK 895564); not verified as this company)) | unknown | keep_flagged |  |  |
| Safran Electronics & Defense | France | parent Euronext Paris:SAF | unknown | not_checked |  |  |
| Kulite Semiconductor |  | private | unknown | not_checked |  |  |
| HEICO Corp (overhaul of fuel pumps, fuel controls and actuators; a repairer rather than OEM) | US | NYSE:HEI / NYSE:HEI-A | unknown | not_checked |  |  |
| Pall Aerospace (Danaher Corp, NYSE:DHR) | US | subsidiary | unknown | drop |  |  |
| Servotronics Inc | US | not an investable equity (equity delisted 2025-07-01, 25-NSE 0001143313-25-000040; reporting terminated 2025-07-11, 15-12G 0001193125-25-157860); parent NYSE:TDG | unknown | drop |  |  |

### L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) (`main-shaft-bearings`)

- Content per parent: About 5-8 main shaft bearings per engine (hypothesis).
- Constraint: Bearing steel from few vacuum melters, tight grinding tolerances, inspection and qualification by the engine maker; bearings are replaced in shop visits.
- Substitution: Hybrid ceramic balls improve life but need re-qualification; no cross-supplier substitution without testing.
- Qualified makers: Unknown. Likely fewer than ten engine-qualified main shaft bearing makers worldwide (hypothesis).
- Concentration: Concentrated: a few OEM-qualified bearing makers (Timken, RBC, Schaeffler, SKF, Japanese makers) hold engine positions for the life of the program. Hypothesis, not verified by primary data.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| RBC Bearings Incorporated | US | NYSE:RBC | unknown | keep_flagged | Qualified engine bearing and component supplier; sole source on some application |  |
| The Timken Company | US | NYSE:TKR | unknown | keep_flagged | Leading US main shaft bearing maker (per its own product pages) |  |
| Schaeffler AG (FAG aerospace bearings) | Germany | XETRA:SHA (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Schaeffler AG/ADR (CIK 1713675); not verified as this company)) | unknown | keep_flagged |  |  |
| AB SKF | Sweden | Nasdaq Stockholm:SKF-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CoorsTek (Cerbec) | US | private | unknown | not_checked |  |  |
| 3M (Ceradyne silicon nitride bearing components) | US | NYSE:MMM | unknown | keep_flagged |  |  |
| Carpenter Technology (bearing steels; includes Latrobe) | US | NYSE:CRS | unknown | keep_flagged |  |  |
| Metallus Inc. (formerly TimkenSteel) | US | NYSE:MTUS | unknown | drop |  |  |
| Kyocera | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | drop |  |  |
| JTEKT (Koyo), NSK, NTN, Nachi-Fujikoshi, Minebea | Japan | public | unknown | drop |  |  |

### L2 Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection (`repair-equipment`)

- Constraint: Makers not researched.
- Substitution: Arc and TIG manual welding in place of laser cladding (Feasible and still common, but more heat input and distortion; shops replacing it with laser cladding report better quality (Laser Focus World snippet).); Replacement with new OEM or PMA parts instead of repairing (Always possible and the OEM preference; costs more, but removes the need for repair equipment.); Outsourcing repairs to a specialist (Chromalloy, Liburdi, StandardAero, Sulzer, Praxair Surface Technologies) (Easy; most operators do this rather than buying equipment.); Plasma or cold-spray in place of HVOF (Feasible for some coatings; HVOF is preferred for dense carbide coatings.)
- Qualified makers: Not determined
- Concentration: Fragmented. No single maker dominates across the four families; each family has a few leaders (lasers: IPG, Trumpf, Coherent; spray: Oerlikon Metco, Linde; furnaces: ALD, Ipsen, SECO/WARWICK; CT and metrology: Zeiss, Baker Hughes, Hexagon, Nikon). Hypothesis.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon (Oerlikon Metco) | Switzerland | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Linde Advanced Material Technologies (Praxair Surface Technologies) |  | parent Nasdaq:LIN | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | parent Euronext Amsterdam:AMG | unknown | not_checked |  |  |
| SECO/WARWICK | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| PVA TePla | Germany | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| CVD Equipment Corp | US | Nasdaq:CVV | unknown | not_checked |  |  |
| IPG Photonics | US | Nasdaq:IPGP | unknown | not_checked |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | not_checked |  |  |
| Han's Laser Technology | China | SZSE:002008 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Nikon Corporation (Nikon Advanced Manufacturing, Lasermeister directed-energy deposition, Nikon Metrology CT) | Japan | TSE:7731 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| DMG Mori Co. | Japan | TSE:6141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Lincoln Electric Holdings | US | Nasdaq:LECO | unknown | keep_flagged |  |  |
| Baker Hughes (Waygate Technologies) | US | Nasdaq:BKR | unknown | not_checked |  |  |
| Hexagon AB | Sweden | Nasdaq Stockholm:HEXA B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Renishaw | UK | LSE:RSW (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Renishaw plc/ADR (CIK 1584392); not verified as this company)) | unknown | keep_flagged |  |  |
| Comet Holding (Yxlon) | Switzerland | SIX:COTN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ULVAC | Japan | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chugai Ro | Japan | TSE:6505 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Carl Zeiss (Industrial Metrology) |  | private | unknown | not_checked |  |  |
| Ipsen |  | private | unknown | not_checked |  |  |
| Trumpf, Laserline, Optomec, Precitec, Progressive Surface, Thermico, Flame Spray Technologies, Kermetico, Castolin Eutectic (Messer), Mitutoyo, Eddyfi, Evident |  | private | unknown | not_checked |  |  |
| Bystronic | Switzerland | SIX:BYS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Keyence | Japan | TSE:6861 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Cognex | US | Nasdaq:CGNX | unknown | drop |  |  |
| Olympus Corporation (Evident, borescopes and NDT) | Japan | TSE:7733 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Fujimi Incorporated | Japan | TSE:5384 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Tocalo Co. | Japan | TSE:3433 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings (`rotating-disks-llp`)

- Content per parent: About 10-20 disks and 3-4 main shafts per widebody engine; each life-limited disk replaced at its cycle limit (hypothesis).
- Constraint: Very few forges can do disk-quality superalloy: Wyman-Gordon (PCC), ATI/Ladish, Howmet, Aubert & Duval, Carlton, Firth Rixson (Howmet), Japan Steel Works, VSMPO-Tirus. Heavy and isothermal presses are scarce. Each part type is qualified by the engine maker, so there is no quick second source. Disks drive GE90 shop visit costs because they are replaced at limits.
- Substitution: None quick; changing alloy or forger needs re-certification. Life extension by tighter inspection is limited.
- Qualified makers: unknown
- Concentration: Concentrated in a handful of forgers (Howmet, ATI, PCC) plus OEM in-house; hypothesis, no share data found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace |  | NYSE:HWM | unknown | keep |  |  |
| ATI Inc. (Allvac, ATI Forged Products incl. former Ladish) |  | NYSE:ATI | unknown | keep |  |  |
| PCC Wyman-Gordon / Carlton Forge Works / Special Metals |  | subsidiary | unknown | keep |  |  |
| SIFCO Industries |  | NYSE American:SIF | unknown | keep_flagged |  |  |
| Pratt & Whitney (RTX) in-house forging, Columbus GA |  | subsidiary | unknown | keep_flagged |  |  |
| Aubert & Duval |  | private | unknown | not_checked |  |  |
| Otto Fuchs / Weber Metals; Saarschmiede (Saarstahl group); Doncasters (NYSE:DPC); Consolidated Precision Products; Japan Steel Works (TSE:5631); Kobe Steel (TSE:5406); Guizhou Hangyu (SSE STAR:688239); Gaona Aero (SZ:300034); MIDHANI (India); Bharat Forge (BSE:500493) |  | unknown | unknown | not_checked |  |  |
| Carpenter Technology |  | NYSE:CRS | unknown | drop |  |  |

### L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) (`sx-turbine-blades-aero`)

- Content per parent: About 60-90 blades and vanes in an HPT stage set (hypothesis); each shop visit replaces or repairs a large fraction.
- Constraint: Few qualified foundries (Howmet, PCC, CPP, Doncasters, Chromalloy, GE/Avio in-house). Yield losses in casting, ceramic core supply, rhenium/hafnium alloy elements and vacuum furnaces. GE paying $11.75B for CPP and Howmet raising capex show the limit is castings. Qualification of a new foundry takes years.
- Substitution: CMC for shrouds and nozzles, not for rotating HPT blades yet. Directionally solidified blades for less hot stages. Repair-by-recoat extends life.
- Qualified makers: unknown
- Concentration: High: Howmet and PCC dominate; DPC, CPP (soon GE-owned) and Chromalloy follow; engine OEMs hold captive capacity. Share figures not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace Inc. | US | NYSE:HWM | unknown | keep | Largest independent airfoil caster; Engine Products is its biggest segment. |  |
| PCC Airfoils / Precision Castparts (Berkshire Hathaway) | US | subsidiary | unknown | keep |  |  |
| DPC Holdings PLC (Doncasters) | UK/Jersey | NYSE:DPC | unknown | keep | Third-tier independent; IPO June 2026; vertically integrated; Q3 2026 revenue $3 | customer_investment Strategic customer partnerships (fifth signed) |
| Consolidated Precision Products (CPP) | US | private | unknown | not_checked |  |  |
| Chromalloy (Veritas Capital) | US | private | unknown | not_checked |  |  |
| Anhui Yingliu Electromechanical | China | SSE:603308 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| PTC Industries / Aerolloy | India | NSE:PTCIL | unknown | keep_flagged |  |  |
| Safran / Rolls-Royce / IHI / Kawasaki / MTU captive foundries |  | unknown | unknown | not_checked |  |  |
| Azad Engineering | India | NSE:AZAD (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Wanze Co (Wanze Shares) / 万泽股份 | China | SZSE:000534 | unknown | not_checked |  |  |
| Yingliu Shares (Anhui Yingliu) - Ying Liu / Yingliu see above; Yingliu Shares 应流股份 (same as 603308) | China | SSE:603308 | unknown | not_checked |  |  |

### L3 Vacuum-melted bearing steels and silicon nitride balls (`bearing-steels-si3n4`)

- Content per parent: Kilograms per bearing.
- Constraint: Few melters; qualification; silicon nitride ball makers are few.
- Substitution: Hybrid ceramic; steel grades interchangeable only after test.
- Qualified makers: unknown; likely a handful of qualified melters per engine maker (hypothesis)
- Concentration: Hypothesis: the steel side is concentrated in a few vacuum melters (Carpenter, Timken, ATI, Aubert & Duval, Daido, Ovako/SKF) and the ceramic ball side in a few specialists (CoorsTek, 3M/Ceradyne, Toshiba, Tsubaki Nakashima, Kyocera, CeramTec). No primary-source market shares found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Carpenter Technology Corporation | US | NYSE:CRS | unknown | keep_flagged | Major US premium-alloy producer |  |
| Aubert & Duval (Eramet group) | France | parent Euronext Paris:ERA | unknown | keep_flagged |  |  |
| Daido Steel | Japan | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| voestalpine BÖHLER Edelstahl (voestalpine High Performance Metals) | Austria | parent Vienna:VOE | unknown | keep_flagged |  |  |
| Ellwood Quality Steels (private, US) | US | private | unknown | not_checked |  |  |
| CoorsTek (private) | US | private | unknown | not_checked |  |  |
| 3M (Ceradyne) silicon nitride ball bearing component | US | NYSE:MMM | unknown | keep_flagged |  |  |
| Toshiba Materials / Tsubaki Nakashima | Japan | unknown | unknown | not_checked |  |  |
| ATI Inc. | US | NYSE:ATI | unknown | drop |  |  |
| Timken Company (steel segment) | US | NYSE:TKR | unknown | drop |  |  |
| Kyocera Corp | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | drop |  |  |
| SINTX Technologies | US | Nasdaq:SINT | unknown | drop |  |  |
| RBC Bearings | US | NYSE:RBC | unknown | drop |  |  |

### L3 Aerospace carbon fibre and epoxy prepreg (`carbon-fibre-prepreg`)

- Content per parent: unknown
- Constraint: Aerospace PAN fibre qualification; Hexcel 2025 commercial aerospace sales fell 4%, so no current shortage signal.
- Substitution: Toray/Hexcel/Syensqo substitutable only after re-qualification.
- Qualified makers: About 5 qualified aerospace fibre or prepreg sources; typically 1 per engine programme (hypothesis).
- Concentration: Western aerospace-grade fibre and prepreg is concentrated in Hexcel, Toray and a few Japanese and European firms; engine programmes are typically single-source by qualification.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hexcel Corporation | US | NYSE:HXL | unknown | keep | Dominant Western aerospace fibre and prepreg maker |  |
| Toray Industries | Japan | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | World's largest carbon-fibre maker; aerospace fibre supplier to Boeing and Airbu | supply_agreement Syensqo 2026 |
| Teijin Limited (Toho Tenax) | Japan | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Qualified aerospace fibre source with idle capacity |  |
| Mitsubishi Chemical Group (Grafil, Mitsubishi Chemical Carbon Fiber and Composites) | Japan | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Expanding Japan and US carbon fibre capacity 2025-2027 |  |
| Syensqo (ex-Solvay Cytec composite materials) | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged | Prepreg and resin maker, buyer of fibre |  |
| Park Aerospace Corp. | US | NYSE:PKE | unknown | keep | Small independent prepreg maker, buys fibre |  |
| CNBM / Zhongfu Shenying, Jilin Chemical Fibre and other Chinese makers | China | unknown | unknown | not_checked | China holds about 52.5% of global operating capacity (snippet) |  |
| Mitsubishi Chemical Group (carbon fibre, Tokai and Sacramento) | Japan / US | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Syensqo (Cytec Solvay Group heritage) | Belgium / US | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | not_checked |  |  |
| Teijin (Teijin Carbon America / Tenax) | Japan / US / Germany | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Albany International (AEC, blade and case preform weaver; buyer) | US | NYSE:AIN | unknown | drop | Customer of fibre makers; proof of qualification lock-in |  |

### L3 Ceramic cores and investment shell systems for blade casting (`ceramic-cores-aero`)

- Content per parent: 1 core assembly per blade.
- Constraint: Mostly captive at foundries; few independent makers; core yield and 3D-printed cores under development.
- Substitution: Printed ceramic cores or refractory metal cores.
- Qualified makers: Unknown. Merchant core suppliers with OEM-qualified aero programmes appear to number only a handful (Certech, plus some private specialists).
- Concentration: Captive: Howmet, PCC and CPP, Doncasters, Chromalloy produce most cores in-house; merchant makers such as Morgan Certech are a minority. Unverified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Howmet Aerospace | US | NYSE:HWM | unknown | keep_flagged | Largest SX/DS blade caster; core supply is captive and not sold. |  |
| Precision Castparts Corp. (PCC Airfoils) | US | parent NYSE:BRK-B / NYSE:BRK-A | unknown | keep_flagged | Second large caster; main GE and others' supplier. |  |
| Consolidated Precision Products (CPP) | US | private | unknown | not_checked | Third-tier caster supplying about a quarter of GE's requirement per press. |  |
| Morgan Advanced Materials (Certech / Technical Ceramics) | UK | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Leading merchant core supplier; Certech claims about 45 years experience. |  |
| CoorsTek | US | private | unknown | not_checked | Possible merchant core maker. |  |
| Lithoz | Austria | private | unknown | not_checked | Equipment and material supplier; engine index also lists Lithoz/Prodways/Tethon  |  |
| Chemours (calcined zircon for investment casting) | US | NYSE:CC | unknown | keep | Major North American supplier of calcined zircon to investment casters. |  |
| Ecolab (Colloidal Technologies Group, Nalco) | US | NYSE:ECL | unknown | keep_flagged | Self-described one of the leading global colloidal silica suppliers. |  |
| Remet / Ransom & Randolph / Paramelt / Blayson / Blasch / Chromalloy | US/Netherlands/UK | private | unknown | not_checked | Shell system and consumables suppliers to casters. |  |
| DPC Holdings (Doncasters) | UK | NYSE:DPC | unknown | drop | Mid-size caster. |  |

### L3 High-purity graphite heaters, insulation and tooling for CVI furnaces (`high-purity-graphite-hot-zones`)

- Constraint: Shared with other CVD furnace users, see optical chain.
- Substitution: Carbon/carbon composite heaters and fixtures (in place of monolithic graphite) (Feasible and already used for fixtures. It costs more and needs the same carbon makers.); Refractory metal hot zones (molybdenum, tungsten) or SiC and MoSi2 heaters (Poor for chlorosilane CVI, because the gas corrodes the metals. Graphite is the standard in this chemistry.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | US | Nasdaq:ENTG | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co. | China | SSE:600516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kureha Corporation | Japan | TSE:4023 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Morgan Advanced Materials | UK | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Schunk Carbon Technology / Schunk Xycarb |  | private | unknown | not_checked |  |  |
| Bay Carbon / Americarb / Calcarb (private makers of hot zones and felt) |  | private | unknown | not_checked |  |  |

### L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile) (`pan-acrylonitrile-precursor`)

- Constraint: Hexcel makes its own PAN precursor, so the first step is vertically integrated at the makers. No shortage evidence found. Acrylonitrile is a commodity chemical.
- Substitution: Pitch-based or rayon-based carbon fibre precursors (Not feasible for structural aerospace fibre; PAN dominates.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hexcel Corporation |  | NYSE:HXL | unknown | keep |  |  |
| Toray Industries |  | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Teijin (Toho Tenax) |  | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group |  | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hyosung Advanced Materials |  | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |

### L3 Powder-metal superalloy (gas-atomized nickel powder for disks) (`pm-superalloy-powder`)

- Content per parent: Disk billet mass per disk hundreds of kg (hypothesis).
- Constraint: Atomizers, powder cleanliness (ceramic inclusions kill life), extrusion and isothermal forging presses.
- Substitution: Cast-and-wrought alloys such as 718 and Waspaloy at lower temperature limits.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc (ATI Powder Alloys, Oakdale PA) | US | NYSE:ATI | unknown | keep | One of the largest merchant US producers; vertically integrated into forging (HP |  |
| Carpenter Technology Corp (Carpenter Additive / Powder Products) | US | NYSE:CRS | unknown | keep_flagged | Mid-size US powder maker; powder is a small part of a mainly melt-and-bar busine |  |
| Linde Advanced Material Technologies (formerly Praxair Surface Technologies) | US | parent Nasdaq:LIN | unknown | keep_flagged | Long-standing merchant atomizer; powder is immaterial to Linde's revenue. |  |
| Sandvik Osprey (Neath, UK) | UK/Sweden | parent Nasdaq Stockholm:SAND | unknown | keep_flagged | Known powder maker, mainly additive/MIM and HIP grades; disk-grade qualification |  |
| Special Metals / Cannon-Muskegon (PCC) | US | parent NYSE:BRK-B | unknown | keep_flagged | [note kept private] |  |
| Aubert & Duval | France | private | unknown | not_checked | Key European supplier of powder metallurgy disks; not a public company. |  |
| Proterial Ltd (formerly Hitachi Metals) | Japan | private | unknown | not_checked | Japanese disk/powder supplier to IHI and others; not verified. |  |
| Gaona Aero Material Co (CISRI / Beijing Gaona) | China | SZSE:300034 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Chinese state-linked supplier to domestic engines; not a Western engine supplier |  |
| Powder Alloy Corporation | US | private | unknown | not_checked | Smaller specialty maker; mostly additive and rocket-engine alloys, not confirmed |  |
| Erasteel (Eramet group) | France/Sweden | parent Euronext Paris:ERA | unknown | drop | Small European powder atomizer; disk qualification not verified. |  |
| Amaero International (ASX:3DA) | Australia/US | ASX:3DA / Nasdaq:AMRO | unknown | drop | Peripheral for this node. |  |

### L3 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface (`sic-fibre`)

- Content per parent: A few kg of fibre per engine (hypothesis).
- Constraint: Only NGS (Nippon Carbon/GE/Safran JV) and GE Huntsville produce engine-grade fibre; Ube Industries (Tyranno) is the other known maker. GE 2015-18 plan: 10 t/yr in Huntsville. Current actual output unknown.
- Substitution: None for SiC/SiC CMC; oxide fibres for cooler parts.
- Qualified makers: 2 confirmed (NGS Advanced Fibers; GE Huntsville); Ube unconfirmed
- Concentration: Near-monopoly: NGS Advanced Fibers (Japan) plus GE's Huntsville plant on licensed NGS technology supply every known qualified aerospace Hi-Nicalon-class fibre; Ube Tyranno, Free Form Fibers and General Atomics are not confirmed in engines.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| NGS Advanced Fibers Co., Ltd. | Japan | private | unknown | not_checked | Qualified aerospace fibre source for GE and Safran |  |
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | [note kept private] |  |
| GE Aerospace (Advanced Silicon Carbide Fiber, Huntsville) |  | NYSE:GE | unknown | keep_flagged |  |  |
| UBE Corporation | Japan | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Second Japanese fibre maker; aerospace qualification unconfirmed |  |
| General Atomics | US | private | unknown | not_checked |  |  |
| Free Form Fibers | US | private | unknown | not_checked |  |  |
| Chinese SiC fibre makers (for example Suzhou Saifei, Xiamen University spin-offs) | China | unknown | unknown | not_checked |  |  |
| CVD Equipment Corp |  | Nasdaq:CVV | unknown | drop |  |  |

### L3 Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre (`sic-fibre-precursor-polycarbosilane`)

- Constraint: Specialty polymer made by the fibre makers themselves or a few specialists; not studied.
- Substitution: Other SiC-fibre routes not needing PCS: CVD SiC monofilament (Specialty Materials/3M, SCS-Ultra), or polysilazane-based precursors (Different product; monofilament is not a drop-in for woven tow CMC. Low feasibility short term.); Oxide/oxide CMC (alumina fibre) for cooler parts (Works for some structures, not for 1300C+ turbine parts.)
- Qualified makers: Two engine-grade PCS-based fibre lines known (Nippon Carbon Nicalon family, UBE Tyranno), both Japanese; hypothesis.
- Concentration: Effectively captive: Nippon Carbon and UBE (Japan) make PCS for their own fibres; merchant supply is small specialists. Hypothesis.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| UBE Corporation (UBE Industries) | Japan | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Starfire Systems (Kion/Hexion-related specialty SiC polymers) | United States | private | unknown | not_checked |  |  |
| Advanced SiC Fiber / NGS Advanced Fibers (Nippon Carbon, GE, Safran JV) | Japan | private | unknown | not_checked |  |  |
| Chinese SiC fibre developers (Suzhou Saifei, National University of Defense Technology spin-offs, Xiamen Innovacera not confirmed) | China | unknown | unknown | not_checked |  |  |
| Gelest (Mitsubishi Chemical Group subsidiary) | United States | subsidiary | unknown | drop |  |  |

### L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) (`superalloy-melt-stock`)

- Content per parent: Blade yield is low, so several kg of alloy are consumed per kg of finished blade (hypothesis).
- Constraint: Few melt shops qualified for engine rotating grades; furnace and remelt capacity, scrap revert loops, qualification. ATI adding furnaces; Doncasters building its own.
- Substitution: None; alloys are certified by grade and melter.
- Qualified makers: unknown; no source states the number of OEM-approved aerospace VIM melters (roughly under 15 worldwide is a hypothesis)
- Concentration: Concentrated: a handful of vacuum melters (ATI, Carpenter, PCC Special Metals/Cannon-Muskegon, Haynes/VDM, Aubert & Duval, Doncasters captive, Universal Stainless) plus Japanese and Chinese suppliers. Share figures not found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | US | NYSE:ATI | unknown | keep | Largest independent merchant melter for jet engine alloys; adding a 5th VIM furn | supply_agreement Major aerospace OEMs |
| Carpenter Technology Corp. | US | NYSE:CRS | unknown | keep_flagged | Second large independent US melter; also powder (Carpenter Additive). |  |
| PCC Special Metals / Cannon-Muskegon | US/UK | parent NYSE:BRK-A | unknown | keep_flagged | Dominant merchant supplier of SX alloy stock (CMSX family) and also a captive su |  |
| DPC Holdings PLC (Doncasters) | UK | NYSE:DPC | unknown | keep | Mostly captive; adds supply for IGT and aerospace casting. |  |
| Haynes International / VDM Metals (owned by Acerinox) | US/Germany | parent BME:ACX | unknown | keep_flagged | Specialist in sheet, plate and combustor alloys rather than SX stock. |  |
| Universal Stainless & Alloy Products | US | not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated 2025-02-03, 15-12G 0001193125-25-018936); parent Euronext Amsterdam:APAM | unknown | keep | Small merchant melter, now part of a European stainless group. |  |
| Howmet Aerospace (captive melting; main buyer) | US | NYSE:HWM | unknown | keep_flagged | Buyer |  |
| Aubert & Duval | France | private | unknown | not_checked | European melter and forger |  |
| Tunan Co (图南股份) | China | SZSE:300855 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Special Metals / Cannon-Muskegon (PCC) | US | parent NYSE:BRK-B | unknown | not_checked |  |  |
| PTC Industries (Aerolloy) | India | NSE:PTCIL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Small Indian caster with VIM; relevant to Rolls-Royce and Pratt programmes (hypo |  |
| Gaona Aero Material (SZ:300034) and Western Superconducting (SHA:688122) | China | SZSE:300034 / SSE:688122 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Japanese melters (Daido Steel, Proterial) | Japan | listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | drop |  |  |

### L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten (`sx-alloy-elements`)

- Content per parent: Hypothesis: Rene N5 about 3 wt% Re, 6-7% Ta, 0.15% Hf, 7.5% Co; Rene N6 about 5.4% Re; CMSX-4 about 3% Re, 6.5% Ta; CMSX-10 about 6% Re. A GE90 or GE9X HPT stage-1 blade set is a few tens of kg of rhenium-bearing alloy per engine (not verified).
- Constraint: Rhenium output about 40 t/yr nameplate at largest producer; hafnium tied to nuclear zirconium; cobalt from DRC and Chinese refining, and cobalt export controls; ATI cites volatile nickel, hafnium, cobalt prices.
- Substitution: Rhenium-free alloys exist at performance penalty; recycled revert.
- Qualified makers: Unknown; OEM approved-source lists are not public.
- Concentration: Rhenium and hafnium are each a few tens of tonnes per year from a handful of producers (Molymet, Freeport, Centerra/Langeloth, KGHM for rhenium; Framatome, ATI, Westinghouse, Chepetsky, China for hafnium). Cobalt is DRC-dominated (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Molymet (Molibdenos y Metales) | Chile | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | dominant primary rhenium producer |  |
| Centerra Gold (Langeloth Metallurgical Facility) | Canada/US | TSX:CG / NYSE:CGAU | unknown | keep_flagged |  |  |
| KGHM Polska Miedz | Poland | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ATI Inc. | US | NYSE:ATI | unknown | keep |  |  |
| Framatome (EDF group) | France | parent EPA:EDF | unknown | keep_flagged |  |  |
| Westinghouse (Western Zirconium) | US | private | unknown | not_checked |  |  |
| Chepetsky Mechanical Plant (Rosatom) | Russia | state_owned | unknown | not_checked |  |  |
| Rhenium Alloys Inc. | US | private | unknown | not_checked |  |  |
| Glencore / CMOC / Umicore / Sumitomo Metal Mining / Huayou (cobalt) | multi | public | unknown | keep_flagged |  |  |
| Global Advanced Metals / Taniobis (JX) / Ningxia Orient Tantalum / AMG (tantalum) | multi | unknown | unknown | not_checked |  |  |
| Freeport-McMoRan | US | NYSE:FCX | unknown | drop |  |  |

### L3 Thermal barrier, bond and environmental barrier coatings (`tbc-bond-coatings-aero`)

- Content per parent: Applied to each HPT blade/vane.
- Constraint: Yttria supply (China), coating equipment, qualified coaters (Howmet, Chromalloy, Praxair/Linde, OEM).
- Substitution: Different ceramics (gadolinia zirconate) under development.
- Qualified makers: Unknown. At least Oerlikon, Linde AMT, Chromalloy, Howmet (captive) and GE (captive) hold approved processes; EBC set not found.
- Concentration: Highly concentrated: a handful of OEM-approved coaters and powder makers, with the core raw material (yttrium, ytterbium) dependent on Chinese separation.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon (Oerlikon Metco, Surface Solutions) | Switzerland | SIX Swiss Exchange:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Leading merchant supplier of thermal spray powders and equipment; coating servic |  |
| Linde Advanced Material Technologies (formerly Praxair Surface Technologies) | United States | parent Nasdaq:LIN | unknown | keep_flagged | Major merchant coater and powder maker for aero and power turbines |  |
| Howmet Aerospace (in-house coatings) | United States | NYSE:HWM | unknown | keep | Largest captive coater of airfoils |  |
| GE Aerospace (captive, incl. CMC EBC) | United States | NYSE:GE | unknown | keep_flagged | Developer of CMC and EBC |  |
| Chromalloy (Wesco Aircraft / Sequa; private) | United States | private | unknown | not_checked | Large independent coater and engine repair |  |
| Curtiss-Wright (Surface Technologies) | United States | NYSE:CW | unknown | keep_flagged | Coating services, mostly wear and anti-fretting rather than TBC |  |
| Saint-Gobain (Coating Solutions) | France | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Powder supplier |  |
| Sandvik (Osprey powders) | Sweden | Nasdaq Stockholm:SAND (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Bond coat powder |  |
| CVD Equipment Corp | United States | Nasdaq:CVV | unknown | keep | [note kept private] |  |

### L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts (`titanium-mill-products`)

- Content per parent: Large disks and cases use hundreds of kg of billet each, with 5-10x buy-to-fly waste (hypothesis).
- Constraint: Aerospace-grade sponge only from approved plants in Japan (Toho, Osaka), Kazakhstan (UKTMP), Saudi Arabia (ATTM) and Russia (VSMPO); Chinese sponge not yet qualified (1-5 years to qualify). Howmet 10-K names titanium sponge as sole or limited source. Toho expects a deficit by 2028.
- Substitution: Nickel alloys (heavier, costlier), composites; none for fan disks.
- Qualified makers: About 4 qualified rotor-grade sponge sources outside Russia/China: Toho, Osaka Titanium, UKTMP, ATTM (Argus snippet, hypothesis)
- Concentration: Sponge is concentrated in Japan, Kazakhstan, Saudi Arabia and China; melt/forge converted by ATI and PCC/Timet in the US plus European and Japanese forgers. US has no domestic sponge since 2020 (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Osaka Titanium Technologies Co., Ltd. | Japan | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Largest Japanese sponge maker, actively expanding. |  |
| Kazakhstan UKTMP (Ust-Kamenogorsk Titanium and Magnesium Plant) | Kazakhstan | state_owned | unknown | not_checked |  |  |
| Advanced Titanium (ATTM), Yanbu, Saudi Arabia | Saudi Arabia | private | unknown | not_checked |  |  |
| ATI Inc. | United States | NYSE:ATI | unknown | keep | [note kept private] |  |
| Timet (Titanium Metals Corp) / PCC | United States | subsidiary | unknown | keep_flagged |  |  |
| Howmet Aerospace | United States | NYSE:HWM | unknown | keep |  |  |
| Chaoyang Jinda Titanium / Western Metal Materials (Western Superconducting) / Baoti and other Chinese producers | China | unknown | unknown | not_checked |  |  |
| VSMPO-AVISMA | Russia | private | unknown | not_checked |  |  |
| Toho Titanium Co., Ltd. | Japan | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | One of the few qualified rotor-grade sponge makers outside China/Russia. |  |
| IperionX Ltd | United States/Australia | Nasdaq:IPX; also listed on ASX (symbol there not recorded) | unknown | drop |  |  |

### L3 Toughened epoxy matrix resin (RTM and prepreg grade) (`toughened-epoxy-rtm-resin`)

- Constraint: Not researched; resin is often supplied by the fibre maker or specified by the OEM.
- Substitution: Bismaleimide or polyimide resins for hotter parts (Not for fan blades; fan sections run cool so epoxy is the right choice; BMI costs more.); Thermoplastic matrices (PEEK, PEKK) (Emerging for brackets and small parts; not qualified for large fan blades/cases in this window.); Titanium or aluminium fan blades (Technically possible (older engines) but heavier; would be a redesign.)
- Qualified makers: Unknown. Hexcel, Syensqo and Toray are the main qualified aerospace resin houses (hypothesis).
- Concentration: Aerospace RTM and prepreg epoxy is concentrated in Hexcel, Syensqo and Toray, with fibre makers supplying in-house resin; Huntsman is upstream chemistry. Hypothesis, not quantified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hexcel Corporation | US | NYSE:HXL | unknown | keep | Aerospace industry-standard RTM resin per its own site; makes in Europe and US |  |
| Syensqo (Cytec Engineered Materials) | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged | Major aerospace composite resin and prepreg supplier; Hexcel's own filing lists  |  |
| Toray Industries (incl. Toray Advanced Composites, Toray Composite Materials America) | Japan | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Largest carbon-fibre maker with in-house resin |  |
| Huntsman Corporation (Advanced Materials, Araldite) | US | NYSE:HUN | unknown | keep_flagged | Supplier of epoxy chemistry; aerospace share not stated |  |
| Park Aerospace Corp. | US | NYSE:PKE | unknown | keep_flagged | Small US prepreg/resin-film maker |  |
| Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) | Japan | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Teijin Limited (Toho Tenax) | Japan | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Gurit Holding AG | Switzerland | SIX Swiss Exchange:GUR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Aerospace epoxy resins, toughening agents and curing agents (`aerospace-epoxy-resin-systems`)

- Content per parent: Resin is typically 30-40% of prepreg weight (hypothesis, industry norm).
- Constraint: Resin chemistry is OEM-specified; Hexcel and Syensqo make their own, rest from Huntsman, Olin, Hexion-type suppliers (hypothesis).
- Substitution: Bismaleimide, cyanate ester or polyimide matrices for hotter parts (Already used where temperatures exceed epoxy limits (Hexcel 10-K lists them); not a substitute on cool fan blades and cases and far more costly.); Thermoplastic matrices (PEEK, PEKK, PPS) (Used on some airframe parts; for engine fan blades and cases not qualified, multi-year effort.); Different epoxy raw-material supplier for the same chemistry (Chemically easy (commodity molecules) but requires requalification, so practical in 1-3 years.)
- Qualified makers: Roughly 3-5 qualified aerospace prepreg-resin sources globally (Hexcel, Syensqo, Toray, Teijin, Mitsubishi); hypothesis
- Concentration: Aerospace engine resin is captive to Hexcel, Syensqo and Toray; merchant epoxy feedstock is spread across many producers (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Huntsman Corporation | US | NYSE:HUN | unknown | keep | Merchant supplier to prepreg formulators and OEMs |  |
| Hexcel Corporation | US | NYSE:HXL | unknown | not_checked | Dominant engine prepreg and resin maker |  |
| Syensqo (ex-Cytec Solvay composite materials) | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | not_checked | Second Western aerospace composite resin source |  |
| Toray Industries | Japan | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Major vertically integrated resin and prepreg maker |  |
| Teijin Limited (Toho Tenax) | Japan | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Integrated maker |  |
| Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) | Japan | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Integrated minor aerospace supplier |  |
| Nippon Steel Chemical & Material (epoxy: Epotohto, Phenotohto) | Japan | parent TSE:5401 | unknown | keep_flagged | Key Japanese specialty epoxy supplier |  |
| Mitsui Chemicals | Japan | TSE:4183 (not registered for SEC periodic reports (F-6 POS 0001104659-26-002351 2026-01-09); no verified US equity line) | unknown | not_checked | Merchant, small aerospace |  |
| DIC Corporation | Japan | TSE:4631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Merchant epoxy |  |
| Kukdo Chemical | South Korea | KRX:078520 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Asia's major epoxy maker; aerospace role unconfirmed |  |
| Nan Ya Plastics | Taiwan | TWSE:1303 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Merchant epoxy |  |
| Evonik Industries (curing agents and toughening additives) | Germany | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown | keep_flagged | Specialty hardener supplier |  |
| Kaneka Corporation | Japan | TSE:4118 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Leading toughening-agent supplier |  |
| Park Aerospace Corp | US | NYSE:PKE | unknown | keep_flagged | Small independent prepreg maker |  |
| Hexion Inc. |  | private | unknown | not_checked | Residual |  |
| Olin Corporation | US | NYSE:OLN | unknown | drop | Upstream epoxy feedstock (world's largest epoxy producer by capacity) |  |
| Westlake Corporation (Westlake Epoxy, incl. ex-Hexion epoxy) | US | NYSE:WLK | unknown | drop | Upstream epoxy feedstock |  |
| Gurit Holding | Switzerland | SIX:GUR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Not an engine-qualified supplier |  |
| Guangwei Composites (Weihai Guangwei) | China | SZSE:300699 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Chinese domestic |  |

### L4 Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines (`carbon-fibre-furnaces-oxidation-ovens`)

- Constraint: Makers not identified in this pass; Hexcel is restarting idle lines instead of buying new ones, which suggests new-line lead times are long.
- Substitution: Restart idle existing lines instead of buying new equipment (Hexcel's approach) (Feasible near term but capped by existing line count); Buy fibre from another qualified maker (Toray, Teijin, Mitsubishi Chemical, Syensqo) (Requires re-qualification at the engine maker; slow)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Harper International | US | unknown | unknown | not_checked | Leading Western line supplier |  |
| Despatch Industries | US | unknown | unknown | not_checked |  |  |
| C.A. Litzler Co. | US | private | unknown | not_checked |  |  |
| Eisenmann | Germany | private | unknown | not_checked | Insolvent 2019 per my knowledge; current status unverified |  |
| Toray Industries |  | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CVD Equipment Corp |  | Nasdaq:CVV | unknown | drop |  |  |

### L4 EB-PVD and thermal spray coating equipment (`coating-equipment-aero`)

- Content per parent: Per coating line.
- Constraint: Few makers (ALD/AMG, VON ARDENNE for EB-PVD; Oerlikon Metco, Linde AMT for spray); lead times not found.
- Substitution: Plasma spray.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies | Germany | parent Euronext Amsterdam:AMG | unknown | keep_flagged | Leading EB-PVD coater builder (hypothesis) |  |
| VON ARDENNE | Germany | private | unknown | not_checked |  |  |
| Oerlikon Metco (Oerlikon Group) | Switzerland | parent SIX:OERL | unknown | keep_flagged |  |  |
| Linde AMT (ex Praxair Surface Technologies, TAFA) | US | parent Nasdaq:LIN | unknown | keep_flagged |  |  |
| Metallisation Ltd | UK | private | unknown | not_checked |  |  |
| GTV Verschleissschutz / Lincotek / United Coatings / Thermion / Flame Spray |  | private | unknown | not_checked |  |  |
| CVD Equipment Corp | US | Nasdaq:CVV | unknown | drop | Adjacent: EBC and CMC deposition tools, small |  |
| ULVAC Inc. | Japan | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Colloidal silica and ethyl silicate shell binders (`colloidal-silica-binders`)

- Constraint: Multiple makers; no shortage evidence.
- Substitution: Ethyl silicate (alcohol-based) binders, and hybrid colloidal silica plus ethyl silicate shells (Already in use; interchangeable by process change, not drop-in); Alumina or zirconia sol binders for reactive alloys (Niche; used for titanium aluminide and special alloys)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ecolab (Nalco Water / Colloidal Technologies Group) |  | NYSE:ECL | unknown | not_checked |  |  |
| Nouryon (Levasil) |  | private | unknown | not_checked |  |  |
| W.R. Grace (LUDOX) |  | private | unknown | not_checked |  |  |
| Remet (REAMSOL) |  | private | unknown | not_checked |  |  |
| Nissan Chemical Corporation (Snowtex) |  | TSE:4021 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Nyacol Nano Technologies |  | private | unknown | not_checked |  |  |
| Fuso Chemical Co. |  | TSE:4368 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Evonik | Germany | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown | not_checked |  |  |
| Merck KGaA | Germany | XETRA:MRK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Wacker Chemie | Germany | XETRA:WCH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| JGC Catalysts and Chemicals (Cataloid) | Japan | parent TSE:1963 | unknown | keep_flagged |  |  |

### L4 3D weaving looms, resin transfer presses and autoclaves (`composite-tooling-looms`)

- Content per parent: Per blade line.
- Constraint: Albany designs its own looms.
- Substitution: None.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Albany International (Albany Engineered Composites / ASC) | USA | NYSE:AIN | unknown | not_checked | Exclusive LEAP fan blade and case supplier; uses in-house 3D weaving expertise. |  |
| Autoclave builders (e.g. Thermal Equipment Corp, Taricco, ASC Process Systems, Scholz) |  | unknown | unknown | not_checked |  |  |
| Safran (Safran Aircraft Engines / Safran Aerosystems composites) | France | Euronext Paris:SAF (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Ceramic stereolithography and additive core printers (`core-am-printers`)

- Constraint: Emerging; scale-up limited by anisotropy.
- Substitution: Conventional injection-moulded ceramic cores (die route) (The incumbent route and far cheaper at volume. Printing wins only for prototypes, short runs and geometries a die cannot make.); Refractory-metal or other core materials (Niche. Used for specific features, not a general substitute.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lithoz GmbH | Austria | private | unknown | not_checked |  |  |
| 3DCeram Sinto | France | parent TSE:6339 | unknown | keep_flagged |  |  |
| Prodways Group | France | Euronext Paris:PWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nano Dimension Ltd. | Israel | Nasdaq:NNDM | unknown | keep_flagged |  |  |
| Tethon 3D | US | private | unknown | not_checked |  |  |
| XJet Ltd. | Israel | private | unknown | not_checked |  |  |
| Sintx Technologies, Inc. | US | Nasdaq:SINT | unknown | drop |  |  |
| Desktop Metal, Inc. | US | not an investable equity (equity delisted 2025-04-02, 25-NSE 0000876661-25-000253; reporting terminated 2025-04-14, 15-12G 0001213900-25-031294); parent Nasdaq:NNDM | unknown | drop |  |  |

### L4 Precision ceramic core injection dies, presses and firing/leach equipment (`core-injection-tooling`)

- Constraint: Hypothesis only; already mapped in gas-turbines chain.
- Substitution: Ceramic stereolithography or additive printing of cores (Lithoz, 3DCeram/Sinto) removes the die for prototypes and complex cores (Used for prototypes and low volume; not shown at production volume for turbine blades. Chinese literature is active on 3D-printed ceramic cores.); Additively made die inserts with conformal thermal control to speed die iteration (Already used; shortens die development but does not remove the die)
- Qualified makers: unknown
- Concentration: Highly captive: most dies are built in tool rooms at the casters; merchant supply is fragmented and undisclosed.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Captive tool rooms at Howmet, PCC, Doncasters, Chromalloy and engine-maker foundries |  | unknown | unknown | not_checked |  |  |
| Sodick |  | TSE:6143 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| GF Machining Solutions (Georg Fischer) |  | parent SIX:GF | unknown | not_checked |  |  |
| Prodways Group |  | Euronext Paris:PWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| 3DCeram Sinto |  | parent TSE:6339 | unknown | not_checked |  |  |
| Laxminarayan Technologies (Kolhapur, India) |  | private | unknown | not_checked |  |  |
| FUGE (China) |  | unknown | unknown | not_checked |  |  |
| Xianyang Boli Mould Manufacturing (Shaanxi, China) |  | private | unknown | not_checked |  |  |
| Lithoz |  | private | unknown | not_checked |  |  |
| Morgan Advanced Materials (Certech) |  | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Makino Milling Machine |  | TSE:6135 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Fanuc |  | TSE:6954 (not registered for SEC periodic reports (F-6EF 0001104659-26-117241 2026-10-20); no verified US equity line) | unknown | drop |  |  |
| DMG Mori |  | TSE:6141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Hermle |  | XETRA:MUX (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 CT and optical inspection of cores and castings (`ct-inspection-cores`)

- Constraint: Not researched.
- Substitution: 2D digital X-ray plus destructive sectioning, ultrasonic wall-thickness gauging (Already used. 2D X-ray shows leftover core but not full 3D wall thickness; ultrasound cannot measure all internal passages. Partial substitutes only.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Waygate Technologies (Baker Hughes) |  | parent Nasdaq:BKR | unknown | keep_flagged |  |  |
| Nikon Corporation (Nikon Metrology) | Japan | TSE:7731 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Comet Holding (Yxlon) | Switzerland | SIX Swiss Exchange:COTN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Carl Zeiss AG (Industrial Metrology, Metrotom) |  | private | unknown | not_checked |  |  |
| Shimadzu Corporation | Japan | TSE:7701 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) | unknown | keep_flagged |  |  |
| Hexagon AB | Sweden | Nasdaq Stockholm:HEXA B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Nordson Corp (Matrix/Dage X-ray) |  | Nasdaq:NDSN | unknown | drop |  |  |
| Varex Imaging |  | Nasdaq:VREX | unknown | drop |  |  |

### L4 CVI/CVD furnaces for CMC and fibre coating (`cvi-furnaces-cmc`)

- Content per parent: Not found. Each CMC part spends days to weeks in a CVI cycle, so furnace-hours per part, not furnace count alone, is the real limit. Per-part figures are unknown.
- Constraint: Cycle times of days to weeks.
- Substitution: Melt infiltration.
- Qualified makers: 1 vendor confirmed (CVD Equipment) for jet-engine CMC CVI systems; others unverified.
- Concentration: Very concentrated: one confirmed listed vendor, one apparent anchor customer for its CVI systems, and GE's process knowledge is the real gate.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| CVD Equipment Corp | US (Central Islip, NY) | Nasdaq:CVV | unknown | keep | Only listed pure-play CVI furnace vendor found. Delivered or ordered at least 5  | purchase_order Unnamed aerospace company  not disclosed |
| GE Aerospace in-house equipment design and build (Huntsville AL and Asheville NC CMC plants) |  | unknown | unknown | not_checked | End user and probable process owner. Announced CMC expansions of $22M and $55M a |  |
| Vacuum furnace builders that could make CVI-type furnaces: SECO/WARWICK, Ipsen, PVA TePla, Centorr Vacuum Industries |  | unknown | unknown | not_checked | Plausible, not confirmed. |  |

### L4 Electron-beam curing and inert high-temperature firing lines for fibre (`electron-beam-curing-sic`)

- Constraint: Hi-Nicalon uses electron-beam crosslinking in place of air curing to keep oxygen low; few vendors, tool lead times unknown.
- Substitution: Air oxidation cure (original Nicalon route) (Works but leaves ~12 wt% oxygen; fibre loses strength above ~1,200 C, not acceptable for GE-class CMC.); Chemical (non-irradiation) curing, e.g. in reactive gas or catalytic cross-linking (UBE Tyranno / polysilazane approaches) (Used commercially in other fibres and researched for polysilazane precursors (US patent 9587331); partial substitute that avoids accelerators, but low-oxygen Type S-grade qualification not shown.)
- Qualified makers: Unknown; fibre lines at about 3-4 captive sites worldwide (NGS/Nippon Carbon, UBE, GE Huntsville).
- Concentration: Process know-how concentrated in Nippon Carbon/NGS, UBE and GE Huntsville; accelerator hardware itself is multi-vendor.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Carbon Co., Ltd. (in-house e-beam and firing lines, Hi-Nicalon) | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep |  |  |
| UBE Corporation (Tyranno fibre lines) | Japan | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nissin Electric Co., Ltd. (electron-beam accelerators via its NHV business) | Japan | TSE:6641 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Possible accelerator supplier |  |
| Advanced SiC Fiber Huntsville (GE Aerospace, NYSE:GE; 50% GE) in-house lines | US | subsidiary | unknown | keep_flagged |  |  |
| Energy Sciences Inc.; Wasik Associates; NHV-type e-beam vendors; Motoyama; Nabertherm; Thermal Technology |  | private | unknown | not_checked |  |  |
| Iwasaki Electric Co., Ltd. (Eye Graphics group) | Japan | TSE:6924 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Ushio Inc. | Japan | TSE:6925 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| IBA (Ion Beam Applications) | Belgium | Euronext Brussels:IBAB (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Noritake Co., Limited (continuous inert furnaces) | Japan | TSE:5331 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Heavy closed-die, isothermal presses and ring mills (`forging-presses`)

- Content per parent: 1 press line per forger.
- Constraint: Machines take years to build; few vendors (SMS, Siempelkamp, Schuler).
- Substitution: None.
- Concentration: Very concentrated: a few press builders (Erie Press, Schuler, Danieli, SMS, Japan Steel Works, Chinese heavy-machinery firms) and a handful of isothermal press owners (Pratt and Whitney, ATI/Ladish, Howmet/Firth Rixson, Wyman-Gordon/PCC, Aubert and Duval). Hypothesis; no census found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings (Erie Press Systems, Ajax/CECO/Erie Press, Ajax Tocco Magnethermic) | US | Nasdaq:PKOH | unknown | keep_flagged |  |  |
| Schuler (Andritz) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Danieli (Danieli Breda) | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Elmet Group Co. (CMC division, isothermal forging dies) | US | Nasdaq:ELMT | unknown | keep_flagged |  |  |
| Japan Steel Works | Japan | TSE:5631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Pratt and Whitney (RTX) | US | listing not verified; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists RTX Corp (CIK 101829); not verified as this company) | unknown | drop |  |  |

### L4 Fused silica, cristobalite and alumina flours and grains (`fused-silica-alumina-flours`)

- Constraint: No shortage evidence found; index lists 3M and Chinese processors for fused silica.
- Substitution: Zircon flour, zirconia or yttria-based cores for the most demanding alloys, and alumina in place of silica for reactive alloys (Partial. Silica cores remain standard for most blades; substitution needs requalification.)
- Qualified makers: unknown
- Concentration: Unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| 3M (fused silica business divested June 2025) |  | NYSE:MMM | unknown | not_checked |  |  |
| Lianyungang Chemsize | China | unknown | unknown | not_checked |  |  |
| Almatis (alumina) |  | private | unknown | not_checked |  |  |

### L4 Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) (`hafnium-zirconium-separation`)

- Constraint: Four producing countries; hafnium is a by-product of nuclear zirconium; China export licensing; prices multiplied since 2022 (SMM/Argus, hypothesis)
- Substitution: Alloy redesign with lower-Hf or Hf-free single-crystal alloys (e.g. earlier CMSX-4 style compositions) (Low-to-medium near term: re-qualification of flight-critical blade alloys takes years and costs performance/durability); Recycled hafnium from superalloy revert/scrap and sputter-target scrap (Partial: already used by melters; cannot cover growth)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. (Wah Chang, Albany, Oregon) | US | NYSE:ATI | unknown | keep | Largest US hafnium producer by my knowledge; capacity unstated |  |
| Westinghouse Electric Co. (Western Zirconium, Ogden, Utah) |  | private | unknown | not_checked | Second US producer; indirect public exposure via Cameco (NYSE:CCJ, TSX:CCO) and  |  |
| Framatome (Jarrie, France) | France | subsidiary | unknown | keep_flagged |  |  |
| Chepetsky Mechanical Plant (Glazov, Russia) | Russia | state_owned | unknown | not_checked |  |  |
| CNNC Jinghuan Zirconium / other Chinese nuclear-zirconium refiners | China | state_owned | unknown | not_checked | Specific plant names are from my knowledge; no listed maker identified |  |
| Nuclear Fuel Complex (Hyderabad, India) | India | state_owned | unknown | not_checked |  |  |

### L4 Yttrium oxide separation (99.9%+) and yttria powder (`heavy-rare-earth-separation-yttrium`)

- Constraint: China export licensing since April 2025; US yttrium imports from China fell from 333 t to 17 t (Reuters-sourced, hypothesis); coaters paused or rationed; SEC filings (MKS, Rare Element) confirm controls.
- Substitution: Gadolinium zirconate or other rare-earth zirconate TBCs, and ytterbia or gadolinia co-doped YSZ (Partial. They are used or developed for hotter engines but still use rare earths, some of them also heavy and Chinese-dominated. They are not drop-in for qualified parts.); Recycling of yttria from coating overspray and stripped parts (Oerlikon states it recycles yttrium) (Small volume that cannot cover demand, but it is the fastest non-Chinese source.); Magnesia, ceria or calcia stabilised zirconia (Poor. These are lower temperature or phase-unstable, and none is qualified for modern blades.)
- Qualified makers: Unknown; a few non-Chinese oxide sources, none confirmed qualified for engine coating powder.
- Concentration: China holds most separation capacity. Ex-China commercial supply is a handful of players with undisclosed tonnage.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| China Rare Earth Resources and Technology (subsidiary of China Rare Earth Group) | China | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shenghe Resources Holding | China | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Xiamen Tungsten (rare earth division) | China | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | keep_flagged |  |  |
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | keep_flagged |  |  |
| Neo Performance Materials (Silmet, Estonia) | Canada/Estonia | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Yttrium Co. | Japan | private | unknown | not_checked |  |  |
| Treibacher Industrie AG | Austria | private | unknown | not_checked |  |  |
| IREL (India) Ltd | India | state_owned | unknown | not_checked |  |  |
| ReElement Technologies | US | private | unknown | not_checked |  |  |
| Solvay | Belgium | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown | not_checked |  |  |
| Syensqo | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | not_checked |  |  |
| Energy Fuels Inc. | US | NYSE American:UUUU | unknown | drop |  |  |
| Lynas Rare Earths | Australia/Malaysia | ASX:LYC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Iluka Resources | Australia | ASX:ILU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder (`hip-and-extrusion-equipment`)

- Constraint: Few HIP vendors (Quintus, Kobe Steel, Avure heritage); no lead-time data found. Hypothesis.
- Substitution: Hot extrusion of canned powder (no HIP) - already the standard route for many disk alloys (High; used in parallel); Cast-and-wrought superalloy disks (no powder, no HIP) (Medium; lower temperature capability, only for some disks); Spark plasma / field-assisted sintering (Low for large billets)
- Concentration: Highly concentrated: Quintus, Kobe and CISRI-HIPEX likely the main production-HIP vendors (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quintus Technologies | Sweden | private | unknown | not_checked |  |  |
| Kobe Steel (Kobelco isostatic presses) | Japan | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CISRI-HIPEX (China Iron & Steel Research Institute Group) | China | state_owned | unknown | not_checked |  |  |
| AVIC Chuanxi Machine (Sichuan) | China | state_owned | unknown | not_checked |  |  |
| SMS group / Danieli (Borsa Italiana:DAN) / Schuler (Andritz, Vienna:ANDR) | Germany/Italy/Austria | unknown | unknown | not_checked |  |  |
| American Isostatic Presses, Pressure Technology Inc., EPSI (Belgium), Hiperbaric (Spain) |  | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG) | Germany | subsidiary | unknown | drop |  |  |

### L4 Hot isostatic presses and gas-pressure sintering furnaces for ceramics (`hip-gps-ceramic-sintering`)

- Constraint: Not checked.
- Substitution: Hot pressing or spark plasma sintering for small lots (Low to medium for balls. Shape and throughput are limited.); Sinter-HIP (combined vacuum sinter and HIP cycle) in place of separate GPS (High. It is a variant, not a true substitute, and uses the same equipment makers.)
- Qualified makers: Unknown
- Concentration: Few large-HIP builders (Quintus, Kobe Steel); GPS furnaces from Japanese, German and many Chinese vendors. Unverified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kobe Steel (Kobelco Machinery, isostatic pressing) |  | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Quintus Technologies |  | private | unknown | not_checked |  |  |
| PVA TePla AG | Germany | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Fuji Dempa Kogyo | Japan | unknown | unknown | not_checked |  |  |
| Chinese GPS furnace vendors (Haoyue, Ruideer and others) | China | unknown | unknown | not_checked |  |  |
| Carbolite Gero (Verder Group) |  | subsidiary | unknown | drop |  |  |
| SECO/WARWICK S.A. |  | WSE:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Investment casting waxes and core binders (`investment-wax-binders`)

- Constraint: Commodity-like, multiple makers.
- Substitution: Additively manufactured (stereolithography or 3D-printed) patterns in resin/wax-like materials; direct ceramic-shell 3D printing (Used for prototypes and low volume; Stratasys 20-F cites SLA investment-casting patterns; not displacing injected wax in high-volume blade production (hypothesis)); Alternative core binders (ethyl-silicate, thermoplastic vs. thermoset systems) and reclaimed/recycled wax (Reclaim is standard practice and reduces purchase volume; binder choice is tied to core process)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Paramelt B.V. | Netherlands | private | unknown | not_checked |  |  |
| Blayson Olefins | United Kingdom | private | unknown | not_checked |  |  |
| Remet Corporation | United States | private | unknown | not_checked |  |  |
| Westech Wax Products Inc | United States | private | unknown | not_checked |  |  |
| Strahl & Pitsch | United States | private | unknown | not_checked |  |  |
| Indian and Chinese pattern wax makers (e.g. Rajkot/Gujarat suppliers; Qingdao Keruide) | India/China | private | unknown | not_checked |  |  |
| Solstice Advanced Materials Inc. (Honeywell A-C waxes) | United States | Nasdaq:SOLS | unknown | keep_flagged |  |  |
| Sasol Limited | South Africa | NYSE:SSL; also listed on JSE (symbol there not recorded) | unknown | keep_flagged |  |  |
| Calumet, Inc. | United States | Nasdaq:CLMT | unknown | drop |  |  |
| Envista Holdings (Kerr) | United States | NYSE:NVST | unknown | drop |  |  |

### L4 MCrAlY bond coat powders and platinum-aluminide coatings (`mcraly-bond-coats`)

- Constraint: Few approved powder makers; platinum price exposure; no shortage evidence found.
- Substitution: MCrAlY versus Pt-aluminide are partial substitutes for each other depending on part and TBC method (Only per part and with OEM re-qualification); Palladium, ruthenium or Pt-free aluminide (Ni-aluminide) bond coats (Exist in the literature and some repair use; requalification needed)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TAT Technologies Ltd (Turbochrome) | Israel | Nasdaq:TATT; also listed on TASE (symbol there not recorded) | unknown | keep |  |  |
| Oerlikon Metco (Oerlikon Surface Solutions) |  | subsidiary | unknown | keep_flagged |  |  |
| Linde Advanced Material Technologies |  | parent Nasdaq:LIN | unknown | keep_flagged |  |  |
| Hoganas |  | private | unknown | not_checked |  |  |
| Sulzer | Switzerland | SIX:SUN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Sandvik Osprey |  | subsidiary | unknown | keep_flagged |  |  |
| Curtiss-Wright Surface Technologies |  | parent NYSE:CW | unknown | keep_flagged |  |  |
| Bodycote |  | LSE:BOY (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tocalo Co | Japan | TSE:3433 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Howmet Aerospace |  | NYSE:HWM | unknown | keep_flagged |  |  |
| Chromalloy |  | private | unknown | not_checked |  |  |
| Fujimi Incorporated | Japan | TSE:5384 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Carpenter Technology |  | NYSE:CRS | unknown | drop |  |  |
| Johnson Matthey (platinum plating salts, Pt-aluminide co-developer with Rolls-Royce) |  | LSE:JMAT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 PAN precursor fibre and acrylonitrile (from propylene and ammonia) (`pan-precursor-acrylonitrile`)

- Constraint: Hexcel makes its own PAN from acrylonitrile and hedges propylene (10-Q); precursor spinning know-how is closely held. Acrylonitrile makers (Ineos, Asahi Kasei, Sinopec) not verified.
- Substitution: Pitch- or rayon-based carbon fibre precursors (Low for engine blades; PAN is about 90% of carbon fibre and has the best tensile strength (hypothesis).); Bio-based acrylonitrile (Trillium, backed by HS Hyosung Advanced Materials) (Same molecule so a drop-in feedstock in principle, but fibre requalification still needed; early stage (Korean press, 2025).); Titanium or other non-composite fan blades (Only by redesigning the engine; heavier and costlier.)
- Qualified makers: Aerospace-qualified PAN precursor is effectively captive to the 4-5 integrated carbon fibre makers (Hexcel, Toray, Teijin, Mitsubishi Chemical, Syensqo); Hyosung and Chinese makers are industrial grade (hypothesis)
- Concentration: Aerospace precursor: captive and concentrated in US and Japan. Industrial precursor: Chinese producers hold over half of global capacity (single report). Acrylonitrile feedstock: fragmented across a dozen petrochemical groups.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hexcel Corporation | US | NYSE:HXL | unknown | keep |  |  |
| Toray Industries | Japan | TSE:3402 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Teijin Limited (Toho Tenax) | Japan | TSE:3401 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group (Grafil / Pyrofil) | Japan | TSE:4188 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Syensqo (ex Cytec/Solvay) | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged |  |  |
| HS Hyosung Advanced Materials | South Korea | KRX:298050 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Jilin Chemical Fibre | China | SZSE:000420 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Zhongfu Shenying Carbon Fiber | China | parent SSE STAR:688295 | unknown | keep_flagged |  |  |
| Sinopec Shanghai Petrochemical | China | SSE:600688 / HKEX:0338 (no current SEC reports (SEC reporting terminated 2024-03-15, 15F-12B 0001193125-24-069155); US ADR delisted 2022-08-26, Form 25 0001193125-22-231294) | unknown | keep_flagged |  |  |
| Jiangsu Hengshen | China | unknown | unknown | not_checked |  |  |
| Asahi Kasei Corporation | Japan | TSE:3407 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Formosa Plastics Corp | Taiwan | TWSE:1301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Aksa Akrilik (Dowaksa JV with Dow) | Turkey | Borsa Istanbul:AKSA (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Ineos (Ineos Nitriles) | UK | private | unknown | not_checked |  |  |
| Ascend Performance Materials | US | private | unknown | not_checked |  |  |
| Taekwang Industrial | South Korea | KRX:003240 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Spray-drying and plasma densification equipment for YSZ and EBC powder (`plasma-spray-powder-agglomeration`)

- Constraint: Makers not identified.
- Substitution: Buy finished powder from Oerlikon Metco, Saint-Gobain or Hoganas instead of building lines (High for coaters; the powder makers already own the equipment); Suspension or solution-precursor plasma spray (SPS/SPPS), which skips agglomerated powder (Low to medium; still developmental for engine hardware)
- Qualified makers: At least 3 powder makers (hypothesis)
- Concentration: Powder supply concentrated in Oerlikon Metco, Saint-Gobain and Hoganas; machines are generic and not a bottleneck (hypothesis)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oerlikon Metco (Oerlikon Surface Solutions) | Switzerland | SIX:OERL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Saint-Gobain Coating Solutions | France | subsidiary | unknown | keep_flagged |  |  |
| Hoganas (Amperit) | Sweden | private | unknown | not_checked |  |  |
| Linde Advanced Material Technologies |  | parent Nasdaq:LIN | unknown | keep_flagged |  |  |
| SCI Engineered Materials | US | OTC:SCIA | unknown | drop |  |  |

### L4 Polycarbosilane preceramic polymer and chlorosilane feedstock (`polycarbosilane-precursor`)

- Constraint: Recipe is proprietary to Nippon Carbon and Ube; fibre makers make it in-house from chlorosilanes. Judgment from structure, not a stated shortage.
- Substitution: Alternative SiC fibre routes with no polymer step: CVD SiC monofilament (Specialty Materials / Textron), or fibre from other polymers (Tyranno polytitanocarbosilane, Chinese KD/Zerafiber polymers); all still rely on a preceramic polymer except CVD fibres (CVD monofilament is thick and unsuitable for woven CMC plies in GE's designs; practically low near-term substitutability.); Oxide-oxide CMC fibres (Nextel alumina-silica, 3M) for cooler parts (Works for exhaust and nozzle parts only, not turbine hot-section shrouds and blades.)
- Qualified makers: Unknown; precursor is captive to a handful of fibre makers (Nippon Carbon, UBE, NGS, GE Huntsville, Chinese entrants)
- Concentration: Very concentrated: two Japanese public companies (Nippon Carbon, UBE) plus the NGS JV supply essentially all aerospace-grade polymer, all captive.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| UBE Corporation | Japan | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| NGS Advanced Fibers Co., Ltd. | Japan | private | unknown | not_checked |  |  |
| Suzhou Saifei Group | China | private | unknown | not_checked |  |  |
| Hunan Zerafiber (Zhongchao) | China | unknown | unknown | not_checked |  |  |
| BJS Ceramics GmbH | Germany | private | unknown | not_checked |  |  |
| Starfire Systems | US | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | drop |  |  |
| Wacker Chemie | Germany | XETRA:WCH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Powder sieving, classification and inclusion-detection (clean-room handling, X-ray, electron-beam sampling) (`powder-screening-inspection`)

- Constraint: Not researched; the 2023 GTF recall shows inspection quality matters.
- Substitution: Gas-flow density separation of oxide contaminants from superalloy powder (patent US 12703008), electromagnetic separation, CT of loose powder (Complement rather than replacement; emerging, not yet confirmed as qualified in production.); Cast-and-wrought or spray-formed disk alloys (avoid powder entirely) (Used for cooler disks, but hottest-section disks need powder strength; not a drop-in substitute.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc (ATI Powder Alloys / HPMC) |  | NYSE:ATI | unknown | keep_flagged |  |  |
| AMETEK (specialty metal powders; also instruments) |  | NYSE:AME | unknown | keep_flagged |  |  |
| Carpenter Technology (Carpenter Powder Products) |  | NYSE:CRS | unknown | keep_flagged |  |  |
| Sandvik Osprey |  | parent Nasdaq Stockholm:SAND | unknown | keep_flagged |  |  |
| Amaero Inc. |  | Nasdaq:AMRO / ASX:3DA | unknown | drop |  |  |

### L4 Rhenium (metal pellets, ammonium perrhenate) (`rhenium`)

- Constraint: By-product of molybdenum roasting; few producers (map)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| KGHM Polska Miedz | Poland | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |

### L4 Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners (`rhenium-hafnium-refining-equipment`)

- Constraint: Not researched; real constraint is feedstock, not equipment
- Substitution: Buy rhenium/hafnium from existing producers instead of building recovery (Default route; no equipment needed but no new supply either); Recycle rhenium from scrap superalloy and catalyst (re-processing plants, e.g. Rhenium Alloys, Molymet, Centerra) (Already significant; uses similar ion-exchange and hydrogen reduction equipment); Low-rhenium or rhenium-free superalloys (e.g. CMSX-4 Plus alternatives, René N500) for blades (Possible over years; needs engine requalification)
- Concentration: Captive plants at a few producers dominate; no merchant equipment market identified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Molymet (in-house rhenium recovery) | Chile | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Centerra Gold (Langeloth Metallurgical Facility) | Canada / US | TSX:CG / NYSE:CGAU | unknown | keep_flagged |  |  |
| ATI Inc (hafnium sponge and metal processing) | US | NYSE:ATI | unknown | keep_flagged |  |  |
| SECO/WARWICK (Retech Systems) | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Metso (Outotec heritage) hydrometallurgy and SX plants | Finland | Nasdaq Helsinki:METSO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| LANXESS (Lewatit ion-exchange resins) | Germany | XETRA:LXS (not registered for SEC periodic reports (F-6EF 0001193805-25-000850 2025-06-10); no verified US equity line) | unknown | keep_flagged |  |  |
| Ecolab (Purolite ion-exchange resins) | US | NYSE:ECL | unknown | keep_flagged |  |  |
| Syensqo (Cyanex extractants) | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged |  |  |
| Centorr Vacuum Industries; ALD Vacuum Technologies (AMG); Carbolite Gero (Verder); Nabertherm; Ipsen | US/Germany/UK | private | unknown | not_checked |  |  |
| Framatome, Westinghouse, Chepetsky Mechanical Plant, Chinese Zr/Hf producers (in-house SX) | France/US/Russia/China | state_owned | unknown | not_checked |  |  |

### L4 Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) (`rhenium-moly-roaster-recovery`)

- Constraint: Rhenium follows copper-moly mine output; price +90% in 2025 (USGS snippet)
- Substitution: Lower-rhenium or rhenium-free single-crystal alloys (for example CMSX-4 Plus variants, ruthenium-bearing alloys, first-generation SX grades) (Partial. Engine makers have cut rhenium content, but the highest-temperature blades need it, and qualified engine alloys cannot be changed quickly.); Recycled rhenium from superalloy scrap and spent Pt-Re catalysts (Molymet and Maritime House MOU reported by Argus) (Already a significant secondary source. Limited by scrap volumes and engine overhaul cycles.)
- Concentration: Highly concentrated: Molymet about half of world supply; remainder from a few by-product recoverers in Kazakhstan, Poland, North America, Armenia, Uzbekistan, China (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Molymet (Molibdenos y Metales) | Chile | Santiago:MOLYMET (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Centerra Gold (Langeloth Metallurgical Facility, Pennsylvania) | Canada/US | TSX:CG / NYSE:CGAU | unknown | keep_flagged |  |  |
| KGHM Polska Miedz | Poland | WSE:KGH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kazakhmys / Zhezkazganredmet (Kazakhstan) | Kazakhstan | unknown | unknown | not_checked |  |  |
| Chinese producers (Jinduicheng Molybdenum SSE:601958, Luoyang-area moly roasters, others) | China | unknown | unknown | not_checked |  |  |
| Rhenium Alloys Inc. (Ohio) | US | private | unknown | not_checked |  |  |
| Freeport-McMoRan | US | NYSE:FCX | unknown | drop |  |  |

### L4 High-purity silicon nitride powder (`si3n4-powder`)

- Constraint: Unverified claim of 70-80% China share from a vendor blog; no primary source.
- Substitution: Steel balls (all-steel hybrid-free bearings) (Feasible but loses speed and weight benefits); Chinese direct-nitridation powder replacing Japanese imide powder (Plausible for lower grades, unproven for aero)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| UBE Corporation |  | TSE:4208 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Denka Co., Ltd. |  | TSE:4061 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| AlzChem Group AG | Germany | Xetra:ACT (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| H.C. Starck Solutions (Masan High-Tech Materials) |  | private | unknown | not_checked |  |  |
| Yantai Tomley Hi-tech Advanced Materials | China | private | unknown | not_checked |  |  |
| Sintx Technologies |  | Nasdaq:SINT | unknown | drop |  |  |

### L4 Superalloy revert and scrap (returned foundry scrap, machining turnings) (`superalloy-scrap-revert`)

- Constraint: Large share of melt charge; availability depends on foundry yields and OEM revert limits; no data found.
- Substitution: Virgin nickel, cobalt and master alloys (Fully feasible technically but costlier and exposed to nickel/cobalt/rhenium price and supply; revert cannot be fully replaced without raising melt cost.); Powder-route recycling (e.g. Continuum Powders, 6K turning scrap into powders) (Emerging; serves additive manufacturing rather than cast ingot feed.)
- Qualified makers: unknown
- Concentration: Not quantified; revert is largely internal to melters, foundries and a few approved processors.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ATI Inc. | US | NYSE:ATI | unknown | keep_flagged | Melter and consumer of revert |  |
| Carpenter Technology Corp | US | NYSE:CRS | unknown | keep_flagged | Melter and consumer of revert |  |
| Howmet Aerospace Inc. | US | NYSE:HWM | unknown | keep | Scrap generator and revert manager |  |
| Haynes International / VDM Metals |  | parent BME:ACX | unknown | keep_flagged |  |  |
| Daido Steel | Japan | TSE:5471 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Caledonian Alloys Inc | US | private | unknown | not_checked |  |  |
| Continuum Powders | US | private | unknown | not_checked |  |  |
| Metallus Inc. | US | NYSE:MTUS | unknown | drop | Adjacent, probably not superalloy |  |

### L4 Titanium sponge (Kroll process) and TiCl4 (`titanium-sponge`)

- Content per parent: About 1.2-1.5 kg sponge per kg ingot (hypothesis).
- Constraint: Aerospace-qualified plants are few; chinese sponge awaiting qualification.
- Substitution: Scrap revert limits use for rotating grades.
- Qualified makers: About four approved rotor-grade sources (brief; unverified): Toho, Osaka, UKTMP, ATTM, with VSMPO historically.
- Concentration: Rotor-grade supply is concentrated in Japan (Toho, Osaka), Kazakhstan (UKTMP) and now Saudi Arabia (ATTM, with Toho). Russia (VSMPO) is being phased out by Western buyers. China is large but largely unqualified for rotating parts. No US sponge.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Osaka Titanium Technologies Co., Ltd. | Japan | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | One of the few Western-approved rotor-grade sponge sources |  |
| Toho Titanium Co., Ltd. | Japan | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Major Western rotor-grade sponge source; now inside JX Advanced Metals |  |
| ATTM (AMIC and Toho Titanium JV) | Saudi Arabia | private | unknown | not_checked |  |  |
| Ust-Kamenogorsk Titanium and Magnesium Plant (UKTMP) | Kazakhstan | state_owned | unknown | not_checked |  |  |
| VSMPO-AVISMA | Russia | state_owned | unknown | not_checked |  |  |
| Chinese sponge makers (Zunyi Titanium, Pangang titanium, Chaoyang Jinda, Luoyang Shuangrui, Fushun and others) | China | unknown | unknown | not_checked |  |  |
| Tronox Holdings plc | UK/US (Saudi plant) | NYSE:TROX | unknown | keep |  |  |
| IperionX Ltd | US/Australia | Nasdaq:IPX; also listed on ASX (symbol there not recorded) | unknown | drop |  |  |

### L4 Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers (`vigaeiga-atomizers`)

- Constraint: Handful of vendors; atomizers must be qualified per disk program; 12-24 month builds (hypothesis).
- Substitution: Plasma rotating electrode process (PREP) or plasma atomization instead of gas atomization (Partial: cleaner but lower throughput and costlier; used for premium Ti and some Ni); Cast-and-wrought (VIM-ESR-VAR) disk alloys avoiding powder (Possible for lower-temperature disks but not for hottest PM disks (e.g. LEAP, GE9X high-pressure compressor/turbine))
- Qualified makers: Unknown
- Concentration: High at the top: ALD is the leader; the rest are niche or pilot-scale vendors (hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH | Germany | parent Euronext Amsterdam:AMG | unknown | keep |  |  |
| Retech Systems LLC | US | parent Warsaw Stock Exchange:SWG | unknown | keep_flagged |  |  |
| Consarc / Inductotherm Group | US | private | unknown | not_checked |  |  |
| Phoenix Scientific Industries (PSI Ltd) | UK | private | unknown | not_checked |  |  |
| Arcast Inc. | US | private | unknown | not_checked |  |  |
| SMS group / INTECO / Topcast / Italimpianti | Germany/Austria/Italy | private | unknown | not_checked |  |  |
| Zhuzhou ShuangLing Technology; CPIE (Zhuzhou Hanhe); Shenyang Vacuum Technology; Avimetal | China | unknown | unknown | not_checked |  |  |

### L4 VIM crucible and ceramic refractory liners (`vim-crucibles-refractories`)

- Constraint: Not researched; crucible purity affects ceramic inclusions in castings.
- Substitution: Switch among MgO, spinel, Al2O3, ZrO2 liners by alloy (Possible but each switch requires requalification; alloy chemistry dictates choice (hafnium and aluminium-rich alloys favour specific oxides).); Cold-crucible (water-cooled copper) or electron-beam / skull melting that avoids ceramic contact (Used for titanium and some clean-melt routes; far lower throughput and not qualified for most nickel remelt stock.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Morgan Advanced Materials | UK | LSE:MGAM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Vesuvius plc | UK | LSE:VSVS (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| RHI Magnesita N.V. | Austria/UK | LSE:RHIM (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shinagawa Refractories Co. | Japan | TSE:5351 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| TYK Corporation | Japan | TSE:5363 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Nippon Crucible Co. | Japan | TSE:5355 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Krosaki Harima Corp. | Japan | parent TSE:5401 | unknown | keep_flagged |  |  |
| Saint-Gobain | France | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kyocera Corp | Japan | TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509) | unknown | keep_flagged |  |  |
| Puyang Refractories Group | China | SZSE:002225 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Beijing Lier High-temperature Materials | China | SZSE:002392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chosun Refractories | Korea | KRX:000480 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Almath Crucibles | UK (Northern Ireland) | private | unknown | not_checked |  |  |
| Zircoa | US | private | unknown | not_checked |  |  |
| Allied Mineral Products | US | private | unknown | not_checked |  |  |
| CoorsTek | US | private | unknown | not_checked |  |  |

### L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces (`vim-var-esr-furnaces`)

- Content per parent: 1 per melt line.
- Constraint: ALD and Retech order books full; long lead times.
- Substitution: None.
- Qualified makers: unknown
- Concentration: Few builders (Consarc, ALD, Retech, INTECO, ULVAC, Chinese makers); same vendors serve titanium, superalloy and turbine casting, so aerospace and power-turbine growth compete for the same slots. Class: hypothesis.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Consarc Engineering (Inductotherm Group) | US / UK | private | unknown | not_checked | Leading Western builder of large VAR and ESR furnaces |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. (Retech Systems) | Poland / US | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Smaller Western builder; Retech is titanium-focused |  |
| INTECO melting and casting technologies | Austria | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | private | unknown | not_checked |  |  |
| ULVAC Inc. | Japan | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chinese builders (Shenyang Vacuum Technology, others) | China | unknown | unknown | not_checked |  |  |
| PVA TePla AG (vacuum furnaces) | Germany | XETRA:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L4 Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) (`vim-var-furnaces-bearing`)

- Constraint: Hypothesis only; cross-link to existing chain node.
- Substitution: Electroslag remelting (ESR) in place of VAR for some steels (Partial; ESR is cleaner for sulfur but spec for M50 bearing steel and superalloy disks requires VIM-VAR or triple melt, so not a drop-in.); Used or refurbished furnaces, or retrofit of existing ones (Feasible for small additions; the same builders usually do the retrofits.); Powder metallurgy route (atomisation after VIM) for disks (Still needs VIM furnaces, so it does not remove the need.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH | Germany | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Retech Systems (SECO/WARWICK) | Poland/US | parent Warsaw:SWG | unknown | keep_flagged |  |  |
| Danieli & C. Officine Meccaniche | Italy | Borsa Italiana:DAN / Borsa Italiana:DANR (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ULVAC Inc. | Japan | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Consarc Engineering (Inductotherm Group) | UK/US | private | unknown | not_checked |  |  |
| INTECO melting and casting technologies | Austria | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | private | unknown | not_checked |  |  |
| Chinese builders (e.g. Xi'an and Shenyang vacuum metallurgy furnace makers; names not verified) | China | unknown | unknown | not_checked |  |  |

### L4 Ytterbium oxide and rare-earth disilicate EBC powders (`ytterbium-oxide`)

- Constraint: Ytterbium added to China's controls in Oct 2025 (Rare Element Resources 10-K, verified); EBC supplier set not found; capacity unknown.
- Substitution: Yttrium silicates, mixed rare-earth silicates, hafnia-based layers; BSAS legacy coatings (Partial. Yttrium is also under Chinese controls, EBC systems are qualified per part so any swap needs re-qualification, and BSAS resists steam worse.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| China Northern Rare Earth (Group) High-Tech | China | SSE:600111 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| China Rare Earth Resources and Technology | China | SZSE:000831 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Xiamen Tungsten | China | SSE:600549 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shenghe Resources Holding | China | SSE:600392 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | keep_flagged |  |  |
| Neo Performance Materials (Silmet, Estonia) | Canada/Estonia | TSX:NEO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Oerlikon Metco (Oerlikon) | Switzerland | parent SIX:OERL | unknown | keep_flagged |  |  |
| Linde Advanced Material Technologies |  | parent Nasdaq:LIN | unknown | keep_flagged |  |  |
| Saint-Gobain Coating Solutions | France | Euronext Paris:SGO (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Daiichi Kigenso Kagaku Kogyo | Japan | TSE:4082 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Fujimi Incorporated | Japan | TSE:5384 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Treibacher Industrie / H.C. Starck Solutions / Nippon Yttrium / Santoku / Chinese EBC powder specialists |  | private | unknown | not_checked |  |  |
| Solvay | Belgium | Euronext Brussels:SOLB (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SOLVAY S A /ADR/ (CIK 930826); not verified as this company)) | unknown | keep_flagged |  |  |
| Syensqo | Belgium | Euronext Brussels:SYENS (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Syensqo SA/ADR (CIK 2004340); not verified as this company)) | unknown | keep_flagged |  |  |
| Kennametal (Deloro Stellite thermal spray powders) | US | NYSE:KMT | unknown | drop |  |  |
| NioCorp Developments | US | Nasdaq:NB | unknown | drop |  |  |
| Atlas Critical Minerals | Brazil | Nasdaq:ATCX | unknown | drop |  |  |
| Energy Fuels / Lynas / Iluka / MP Materials / Ucore / USA Rare Earth |  | public | unknown | drop |  |  |

### L4 Calcined zircon flour and sand for shells and cores (`zircon-flour-aero`)

- Constraint: Supplier list from SEC (Chemours, Iluka, Kenmare, Tronox, Rio Tinto QMM zirsil). No shortage evidence found.
- Substitution: Fused silica, alumina and mullite flours in backup coats (already used in backup layers, not the reactive-metal facecoat) (Used for backup layers; poor for facecoat on most superalloys because of reactivity/dimensional change.); Yttria or alumina-based facecoats (used for reactive alloys like titanium aluminide) (Technically proven but far costlier; niche.); Chinese versus Western zircon source (same product, different supplier) (Feasible commercially but needs requalification for aero parts.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chemours | US | NYSE:CC | unknown | keep | Major North American supplier of calcined zircon for investment casting |  |
| Tronox Holdings | UK/US (mines in South Africa, Australia, Brazil) | NYSE:TROX | unknown | keep_flagged | Top-3 zircon miner |  |
| Rio Tinto (Richards Bay Minerals, QMM zirsil) | UK/Australia (mines in South Africa, Madagascar) | NYSE:RIO; also listed on LSE, ASX (symbol there not recorded) | unknown | keep_flagged | Major zircon miner |  |
| Iluka Resources | Australia | ASX:ILU (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | World's largest zircon producer (hypothesis, general knowledge) |  |
| Kenmare Resources | Ireland/Mozambique | KMR (listings unpaired: LSE / Euronext Dublin); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged | Mid-size zircon producer (hypothesis) |  |
| Energy Fuels (incl. former Base Resources assets) | US (HMS in Kenya, Madagascar, Brazil) | NYSE American:UUUU | unknown | keep_flagged | Small zircon producer; mainly uranium/rare earths |  |
| Saint-Gobain ZirPro | France | parent Euronext Paris:SGO | unknown | keep_flagged |  |  |
| Imerys | France | Euronext Paris:NK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Chinese and Indian zircon processors and flour millers (e.g. Lianyungang Chemsize); IREL (India, state-owned); Sibelco (Belgium, private); Doral, Strandline (ASX:STA), Mineral Commodities (ASX:MRC), Image Resources (ASX:IMA) small Australian/African miners |  | unknown | unknown | not_checked |  |  |
| IperionX | US/Australia | Nasdaq:IPX; also listed on ASX (symbol there not recorded) | unknown | drop | Pre-production |  |
| Luxfer Holdings (buyer, not a flour maker) | UK | not an investable equity (equity delisted 2026-11-19, 25-NSE 0000876661-26-000936; reporting terminated 2026-11-30, 15-12G 0002077096-26-000369) | unknown | drop |  |  |

### L5 Aerospace autoclaves and cure ovens (`composite-autoclaves`)

- Constraint: Multi-vendor mature market; no shortage evidence.
- Substitution: Out-of-autoclave (vacuum-bag oven) prepregs, resin infusion/RTM, and press or thermoplastic consolidation (Partial. It is used for secondary structure and some engine parts, but primary-structure parts and the GE9X fan case and blade programs are qualified on autoclave cure, so they cannot be swapped quickly.)
- Qualified makers: Unknown; at least 8 vendors named.
- Concentration: Fragmented, multi-vendor and mostly private; no listed pure-play found.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Thermal Equipment Corp (TEC) | US | private | unknown | not_checked |  |  |
| Taricco Corp | US | private | unknown | not_checked |  |  |
| ASC Process Systems | US | private | unknown | not_checked |  |  |
| Scholz GmbH | Germany | private | unknown | not_checked |  |  |
| Olmar | Spain | private | unknown | not_checked |  |  |
| Akarmak (Akar Makina) | Turkey | private | unknown | not_checked |  |  |
| Bondtech Corp | US | private | unknown | not_checked |  |  |
| Busch (autoclave solutions) | Germany | private | unknown | not_checked |  |  |
| PANINI Srl; Ilshin Autoclave (Korea); several Chinese builders | Italy/Korea/China | unknown | unknown | not_checked |  |  |
| Trio-Tech International |  | Nasdaq:TRT | unknown | drop |  |  |

### L5 Water-cooled copper crucibles, stingers and electron guns (`copper-crucibles-electrodes`)

- Constraint: Hypothesis
- Substitution: Ceramic crucibles (used in VIM) cannot replace copper in VAR/EB because they contaminate the melt (Not feasible for rotating-grade titanium or disk alloys); Plasma arc cold-hearth melting uses plasma torches instead of electron guns, but still uses water-cooled copper hearths (Partial for guns only; not for copper crucibles)
- Qualified makers: unknown
- Concentration: Unknown; likely concentrated in furnace OEMs supplying their own installed base

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies (AMG) |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Retech Systems (SECO/WARWICK) |  | parent WSE:SWG | unknown | keep_flagged |  |  |
| Consarc Engineering (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| Unnamed copper crucible supplier listed on Equipmentimes (est. 2013) |  | unknown | unknown | not_checked |  |  |
| Zak, Inc. (water-cooled copper liners) |  | private | unknown | not_checked |  |  |
| PVA TePla, INTECO, Centorr, Chinese and Japanese furnace builders (e.g. Shenyang Vacuum Technology) |  | unknown | unknown | not_checked |  |  |

### L5 Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) (`custom-furnace-builders-cvi`)

- Constraint: Only one vendor confirmed in SEC filings; others (SECO/WARWICK, Ipsen, PVA TePla, Centorr) are unverified for CVI.
- Substitution: Melt infiltration (MI) of silicon, used for the GE CMC process, which needs high-temperature vacuum furnaces rather than CVI reactors (same builder base) (Already used in part. GE's CMC route combines CVI and melt infiltration, so furnace demand is a mix.); In-house furnace design and build by GE or the CMC maker (Plausible and believed to occur, but unverified.); Larger-batch or faster rapid-CVI (forced-flow, thermal-gradient) processes, which raise parts per furnace (Early. A patent for rapid phase deposition of porous components exists (US 11981607).)
- Qualified makers: At least 2 vendors with a dedicated CVI product; unknown number qualified by GE or other CMC makers.
- Concentration: Two confirmed vendors of dedicated CVI systems (CVD Equipment, PVA TePla); GE may build or specify in-house equipment (unverified). Several larger vacuum-furnace builders are adjacent but unconfirmed for CVI.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| CVD Equipment Corp | US | Nasdaq:CVV | unknown | keep | Only confirmed CVI equipment seller in SEC filings. Very small. |  |
| PVA TePla AG | Germany | Xetra:TPE (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep | Second confirmed vendor of a dedicated CVI system. Revenue share of CVI not foun |  |
| Ipsen | Germany/US | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | private | unknown | not_checked |  |  |
| Consarc Engineering (Inductotherm Group) | US/UK | private | unknown | not_checked |  |  |
| ULVAC, Inc. | Japan | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Adjacent builder; 2026 repeat orders from Thai engine-blade producer and US aero |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | drop |  |  |
| Chugai Ro Co., Ltd. | Japan | TSE:1964 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Koyo Thermo Systems (JTEKT group) | Japan | subsidiary | unknown | drop |  |  |

### L5 Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) (`cvi-precursor-gases`)

- Constraint: Not researched; no sources found.
- Substitution: Other SiC precursors for matrix: dimethyldichlorosilane or polymer-infiltration-and-pyrolysis (polycarbosilane) and melt infiltration with silicon, which GE uses in part (hypothesis) (Process change, requires requalification; CVI with MTS remains standard for SiC/SiC.); Alternative BN precursors: borazine, B2H6/NH3, or BF3/NH3 (Possible but BCl3/NH3 is established; borazine is costlier and specialised.)
- Qualified makers: unknown
- Concentration: Low for MTS (many silicone producers); moderate for BCl3 (few industrial-gas firms). Not a binding constraint.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Wacker Chemie |  | XETRA:WCH (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical |  | TSE:4063 (not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) | unknown | keep_flagged |  |  |
| Dow |  | NYSE:DOW | unknown | keep_flagged |  |  |
| Elkem ASA (Elkem Silicones) |  | OSE:ELK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Evonik Industries |  | XETRA:EVK (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Evonik Industries AG/ADR (CIK 1634157); not verified as this company)) | unknown | keep_flagged |  |  |
| Hoshine Silicon Industry |  | SSE:603260 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Dongyue Group |  | HKEX:189 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Zhejiang Xinan Chemical Industrial Group |  | SSE:600596 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hubei Xingfa Chemicals |  | SSE:600141 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Gelest |  | parent TSE:4188 | unknown | keep_flagged |  |  |
| Merck KGaA (Sigma-Aldrich) |  | XETRA:MRK (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Momentive Performance Materials |  | private | unknown | not_checked |  |  |
| Linde |  | Nasdaq:LIN | unknown | keep_flagged |  |  |
| Air Liquide |  | Euronext Paris:AI (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) |  | TSE:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kanto Denka Kogyo |  | TSE:4047 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Resonac Holdings |  | TSE:4004 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Jiangsu Nata Opto-electronic Material |  | SZSE:300346 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |

### L5 Heavy extrusion and forging presses (`forging-presses-ring-mills`)

- Constraint: Existing map: few vendors, multi-year build

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Danieli (Danieli Breda) | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |

### L5 Arc control and process-monitoring software (drip-short, melt-rate control) (`furnace-controls-software-var`)

- Constraint: Hypothesis
- Substitution: In-house or university-developed controllers (Sandia and Los Alamos built advanced drip-short and model-based melt-rate controllers licensed to industry) (Feasible, since methods are in open literature and patents, but requalification cost keeps customers with the incumbent.); Electroslag remelting (ESR) controls (resistance-based) (Different process, not a substitute for VAR on critical rotating parts.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Consarc Engineering (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| Retech (SECO/WARWICK Group) |  | parent Warsaw:SWG | unknown | keep_flagged |  |  |
| Sandia National Laboratories / Los Alamos (method developers, not vendors) |  | state_owned | unknown | not_checked |  |  |

### L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) (`graphite-hot-zones-cvi`)

- Constraint: Linked to the existing gas-turbines node furnace-hot-zone-graphite-heaters; no CVI-specific shortage found.
- Substitution: Metallic hot zones (molybdenum or tungsten shields and heaters) (Feasible for inert or vacuum furnaces; poor for chlorosilane CVI because halogens attack refractory metals and contaminate parts. Plansee-type suppliers exist. Hypothesis.); Silicon-carbide-coated graphite or monolithic SiC fixtures (Complements rather than replaces graphite; used for surfaces facing the gas. Hypothesis.); C/C composite in place of isostatic graphite for fixtures (Already the norm for baffles and racks; costlier but longer-lived. Hypothesis.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | US | Nasdaq:ENTG | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co., Ltd. | China | SSE:600516 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Jinbo (Hunan Jinbo / 金博股份) | China | SSE STAR Market:688598 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hunan Boyun New Materials (博云新材) | China | SZSE:002297 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Schunk Xycarb Technology / Schunk Carbon Technology | Germany/Netherlands | private | unknown | not_checked |  |  |
| Nippon Carbon Co., Ltd. (in-house graphite/C/C) | Japan | TSE:5302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L5 High-current DC power supplies and controls for VAR/ESR arcs (`high-current-dc-power-supplies`)

- Constraint: Hypothesis
- Substitution: Buy a transformer/rectifier package from a rectifier specialist (ABB, Hitachi Energy, Sécheron) and add third-party controls (Feasible for retrofits and modernisation. The furnace makers' process control is hard to replace.); IGBT/SiC-based DC supplies in place of thyristors (Technically possible and gives lower ripple, but no adoption evidence found.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Consarc Engineering (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| ALD Vacuum Technologies |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| SECO/WARWICK (Retech) |  | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ABB (high-power rectifiers) |  | SIX Swiss Exchange:ABBN (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) | unknown | keep_flagged |  |  |
| Hitachi Energy |  | parent TSE:6501 | unknown | keep_flagged |  |  |
| Sécheron (diode rectifiers, DC-DC converters) |  | private | unknown | not_checked |  |  |

### L5 Induction and resistance heating systems for billets and dies (`induction-heating-furnaces-forging`)

- Constraint: Several suppliers (Ajax Tocco, others)
- Substitution: Gas or electric resistance box and rotary-hearth furnaces for billet pre-heating (Feasible for bulk preheat, slower, less efficient, more scale; induction used where speed and precision matter. Class: hypothesis.); Other induction brands or retrofit of existing lines (High: many global suppliers, so not a hard bottleneck. Class: hypothesis.)
- Qualified makers: Many (at least 10 worldwide); no formal list.
- Concentration: Fragmented; Inductotherm Group brands and Park-Ohio's Ajax Tocco are the main Western suppliers, with EFD, SMS elotherm, GH and Neturen as other majors. Not a bottleneck.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Park-Ohio Holdings Corp (Ajax Tocco Magnethermic) | US | Nasdaq:PKOH | unknown | keep | Largest listed pure induction heating equipment maker in the US. |  |
| inTEST Corp (Ambrell) | US | NYSE American:INTT | unknown | keep_flagged | Niche mid-power induction heating. |  |
| Neturen Co., Ltd. | Japan | TSE:5976 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Japanese induction heating specialist; billet forging line share and aerospace u |  |
| Danieli & C. (Rotelec induction) | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | [note kept private] |  |
| Inductotherm Group (Inductoheat, Pillar, Radyne, Thermatool, Consarc, Banyard, Indel) |  | private | unknown | not_checked | World leader by its own claim. |  |
| EFD Induction | Norway | private | unknown | not_checked |  |  |
| SMS group (SMS elotherm) | Germany | private | unknown | not_checked |  |  |
| GH Group (GH Electrotermia) | Spain | private | unknown | not_checked |  |  |
| Small makers (Eldec, Ultraflex, Elcimag and others) |  | unknown | unknown | not_checked |  |  |
| Park-Ohio Holdings (Erie Press Systems, Ajax/CECO/Erie Press, Ajax Tocco Magnethermic) | US | Nasdaq:PKOH | unknown | not_checked |  |  |
| SECO/WARWICK S.A. | Poland | Warsaw Stock Exchange:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Resistance-furnace substitute rather than confirmed induction supplier. |  |

### L5 Isothermal forging dies (TZM molybdenum and nickel alloy) (`isothermal-dies-tzm`)

- Constraint: Elmet reports strong growth in isothermal dies demand; supplier base small (hypothesis)
- Substitution: Nickel-based cast die alloys (hot-die or isothermal at lower temperature) (Feasible for lower-temperature work; cannot match TZM at the highest temperatures for powder superalloy disks.); Chinese DM02 alloy die material (reported) (Reported development from a Chinese institute; maturity unknown.); Conventional hot-die forging with an insulated or heated die (Possible but gives less near-net shape and lower yield on hard alloys.)
- Qualified makers: Unknown
- Concentration: Very concentrated in the West: Elmet and Plansee are the named non-PRC makers.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Elmet Group Co. (The Elmet Group Co., Elmet Technologies) | US | Nasdaq:ELMT | unknown | not_checked | Only U.S.-owned and U.S.-based maker of tungsten and molybdenum products; named  |  |
| Plansee Group (Plansee SE, with Global Tungsten & Powders) | Austria | private | unknown | not_checked |  |  |
| A.L.M.T. Corp. (Sumitomo Electric group) | Japan | parent TSE:5802 | unknown | keep_flagged |  |  |
| Jinduicheng Molybdenum Group (China) | China | SHA:601958 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L5 Jacquard heads and heavy-duty weaving loom builders (`jacquard-loom-builders`)

- Constraint: No loom lead times or builders found; Albany and Safran appear to build or modify in-house.
- Substitution: Automated fibre placement, braiding or 2D prepreg layup instead of 3D weaving (e.g. the GE90 blade was made from 2D prepreg; Safran and Albany claim 3D weaving gives better impact resistance) (Feasible for older designs, but it gives up the weight and damage-tolerance gains. Already in use on the GE90. Not a substitute for a LEAP or GE9X-type fan case.); Buy standard industrial Jacquard looms from Picanol, Dornier, Itema, Toyota or Tsudakoma and modify them (Plausible and probably how the starting machines were obtained. Unconfirmed.)
- Qualified makers: 0 identified
- Concentration: Unknown. No source names a loom builder for aerospace 3D weaving. The preform process is concentrated at Albany/Safran, who appear to hold the loom know-how.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Stäubli (Stäubli Holding AG) | Switzerland | private | unknown | not_checked |  |  |
| Bonas (Group Bonas) | Belgium | private | unknown | not_checked |  |  |
| Itema S.p.A. | Italy | private | unknown | not_checked |  |  |
| Lindauer DORNIER GmbH | Germany | private | unknown | not_checked |  |  |
| Picanol NV | Belgium | Euronext Brussels:PIC (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop | Plausible base-loom supplier. Not confirmed. |  |
| Toyota Industries Corporation | Japan | TSE:6201 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Tsudakoma Corp | Japan | TSE:6217 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Jingwei Textile Machinery Co., Ltd. | China | SZSE:000666 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Albany International (Albany Engineered Composites) | United States | NYSE:AIN | unknown | drop |  |  |

### L5 Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells (`kroll-reactors-distillation`)

- Constraint: Bespoke multi-year builds; Osaka expansion about 2 years and budget grew about 18%; few suppliers (unverified).
- Substitution: Hunter (sodium) process or non-Kroll routes (e.g. IperionX HAMR powder from TiCl4 or titanium hydride, FFC electrochemical) (Not yet qualified for rotor grade; IperionX positions as sponge substitute for defense, still pre-commercial at scale)
- Qualified makers: Not applicable: equipment is not qualified by engine makers; the sponge plants are (Toho, Osaka, UKTMP, ATTM, VSMPO; Chinese pending)
- Concentration: Largely captive: sponge makers build or specify their own equipment; no independent vendor identified.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Luoyang Sunrui / 725 Institute (CSSC) | China | state_owned | unknown | not_checked |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Osaka Titanium Technologies (in-house design) | Japan | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Toho Titanium (in-house design) | Japan | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| ULVAC Inc. | Japan | TSE:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L5 Heavy fabricated chambers and cranes for 20 t ingot furnaces (`large-fabricated-vessels-melt`)

- Constraint: Not researched
- Substitution: Buy a complete furnace from an OEM rather than separate vessels (This is the normal route); Smaller furnaces (8 to 10 t) with more units (Possible but limited by ingot size needs for large disks)
- Qualified makers: unknown
- Concentration: Furnace OEMs (ALD, Consarc, Retech, INTECO, Danieli) control the market; fabrication is captive or subcontracted and not visible. Hypothesis.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ALD Vacuum Technologies GmbH |  | parent Euronext Amsterdam:AMG | unknown | keep_flagged |  |  |
| SECO/WARWICK (Retech) |  | Warsaw:SWG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Danieli |  | listing not verified (research names Borsa Italiana); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | unknown | keep_flagged |  |  |
| Consarc (Inductotherm Group) |  | private | unknown | not_checked |  |  |
| INTECO melting and casting technologies |  | private | unknown | not_checked |  |  |

### L5 Primary magnesium metal (reductant for Kroll) (`magnesium-metal`)

- Constraint: Alcoa Addy US smelter closed 2022 (10-K); China dominates world magnesium (hypothesis); UKTMP and VSMPO integrate magnesium.
- Substitution: Sodium reduction of TiCl4 (Hunter process) (Used historically. Limited commercial scale. Does not remove the sponge qualification hurdle.); Direct titanium powder routes (IperionX HAMR, FFC electrolysis) that bypass Kroll (Pre-commercial for rotating aerospace grades.); Recycling MgCl2 in closed loop (Already standard; cuts but does not eliminate primary magnesium purchases.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Baowu Magnesium Technology (formerly Yunhai Metals) | China | SZSE:002182 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked | Largest listed Chinese integrated magnesium maker |  |
| ICL Group (Dead Sea Magnesium Ltd, DSM) | Israel | NYSE:ICL; also listed on TASE (symbol there not recorded) | unknown | keep |  |  |
| VSMPO-AVISMA (Berezniki Titanium-Magnesium Works, Russia) | Russia | private | unknown | not_checked |  |  |
| UKTMP (Ust-Kamenogorsk Titanium and Magnesium Plant) | Kazakhstan | state_owned | unknown | not_checked |  |  |
| US Magnesium LLC (Rowley, Utah) | US | private | unknown | not_checked |  |  |
| Chinese Pidgeon smelters (Shaanxi Fugu, Shanxi, Ningxia, Qinghai Salt Lake) | China | unknown | unknown | not_checked |  |  |
| Shemsh Felez Royal | Iran | unknown | unknown | not_checked |  |  |
| Latrobe Magnesium (ASX:LMG) | Australia | ASX:LMG (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L5 Heavy forged/cast press frames, cylinders and large hydraulics (`press-fabrication-heavy-castings`)

- Constraint: Very few heavy-forging and cast-steel shops can make them (hypothesis)
- Substitution: Welded plate or wire-wound (prestressed) frames instead of castings (Already used by some builders; engineering choice, not a true bypass of heavy-steel capacity); Buy an existing used or refurbished press, or retrofit/rebuild an old press (Feasible in the short term (e.g. refurbishments), limited supply)
- Qualified makers: unknown
- Concentration: Probably a handful of press builders and heavy-steel works worldwide (hypothesis, unsourced).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Japan Steel Works | Japan | TSE:5631 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Danieli | Italy | Borsa Italiana:DAN (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Schuler (Andritz) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Hitachi Zosen (Kanadevia) | Japan | TSE:7004 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kurimoto | Japan | TSE:5602 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| China First Heavy Industries (CFHI) | China | SSE:601106 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kobe Steel | Japan | TSE:5406 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| SMS group | Germany | private | unknown | not_checked |  |  |
| Siempelkamp | Germany | private | unknown | not_checked |  |  |
| China National Erzhong Group (CNEG) | China | state_owned | unknown | not_checked |  |  |
| Sumitomo Heavy Industries | Japan | TSE:6302 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Komatsu (Komatsu Industries) | Japan | TSE:6301 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Aida Engineering | Japan | TSE:6118 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |

### L5 Process control, mass flow controllers and furnace control software (`process-control-mfc-cvi`)

- Constraint: Shared with the gas-turbines node furnace-control-software-weighing; no shortage found.
- Substitution: Orifice or critical-flow metering with a regulated supply, or liquid-precursor bubbler and vaporiser systems (Feasible for some process steps. Lower precision, but legacy CVI plants used simpler flow control.)
- Qualified makers: unknown
- Concentration: High: top five makers hold about 71 to 85 percent of the MFC market (industry-report estimates, hypothesis).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MKS Inc | US | Nasdaq:MKSI | unknown | keep |  |  |
| Brooks Instrument | US | subsidiary | unknown | keep_flagged |  |  |
| Horiba Ltd (STEC mass flow controllers) | Japan | TSE:6856 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Horiba, Ltd./ADR (CIK 2088827); not verified as this company)) | unknown | keep_flagged |  |  |
| Fujikin Inc | Japan | unknown | unknown | not_checked |  |  |
| Beijing Sevenstar Flow (Sevenstar) | China | subsidiary | unknown | keep_flagged |  |  |
| Azbil Corp | Japan | TSE:6845 (SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Azbil Corporation/ADR (CIK 2108185); not verified as this company)) | unknown | keep_flagged |  |  |
| Lintec Corp (Lintec Instruments) and Bronkhorst, Alicat | Japan, Netherlands, US | unknown | unknown | not_checked |  |  |
| Ichor Holdings | US | Nasdaq:ICHR | unknown | keep_flagged |  |  |

### L5 Resin injection presses and precision steel moulds (`rtm-presses-moulds`)

- Constraint: Not researched.
- Substitution: Autoclave cure of prepreg or out-of-autoclave infusion with vacuum bag instead of a rigid press (Hexcel notes RTM/RFI/VARTM avoid customer autoclave investment). (Low for certified LEAP/GE9X parts: process is fixed by certification; feasible only for new programmes.); Composite tooling (carbon prepreg HexTool, CFOAM carbon foam) or 3D-printed tooling instead of steel/Invar moulds. (Moderate for prototype or low-temperature tools; high-pressure production RTM tools remain metal.)

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Dieffenbacher | Germany | private | unknown | not_checked |  |  |
| Langzauner | Austria | private | unknown | not_checked |  |  |
| Pinette Emidecau Industries (PEI) | France | private | unknown | not_checked |  |  |
| Macrodyne Technologies | Canada | private | unknown | not_checked |  |  |
| Graco Inc |  | NYSE:GGG | unknown | keep_flagged |  |  |
| Albany International (Albany Engineered Composites) |  | NYSE:AIN | unknown | keep_flagged |  |  |
| Hexcel Corp |  | NYSE:HXL | unknown | keep_flagged |  |  |
| Core Natural Resources (Touchstone Advanced Composites) |  | NYSE:CNR | unknown | keep_flagged |  |  |
| Stratasys |  | Nasdaq:SSYS | unknown | keep_flagged |  |  |
| Schuler (Andritz) |  | subsidiary | unknown | drop |  |  |

### L5 Metal-grade TiCl4 (chlorination of rutile or slag, purification) (`ticl4-chlorination-feedstock`)

- Constraint: Tronox pipeline-supplies ATTM; most producers integrate TiCl4 in-house.
- Substitution: Non-chloride routes (FFC Cambridge, HAMR, hydrogen-assisted reduction, Armstrong) that skip or reduce TiCl4 use; IperionX relies on titanium hydride-dehydride powder and says the Kroll route reduces TiCl4 with magnesium in a costly batch process (Low for rotating engine parts in the near term; niche powder and non-critical uses only); Recycled titanium scrap in place of virgin sponge, which reduces TiCl4 need (Limited for rotating-grade, which restricts scrap content; fine for non-rotating)
- Qualified makers: unknown

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tronox Holdings plc | UK/US/South Africa/Australia/Saudi Arabia | NYSE:TROX | unknown | keep |  |  |
| Toho Titanium Co., Ltd. | Japan | TSE:5727 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Osaka Titanium Technologies Co., Ltd. | Japan | TSE:5726 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| The Chemours Company | US | NYSE:CC | unknown | keep_flagged |  |  |
| Chinese integrated sponge makers (Zunyi Titanium, Pangang titanium, Chaoyang Jinda, Luoyang Shuangrui, Fushun) | China | unknown | unknown | not_checked |  |  |
| ATTM (AMIC and Toho Titanium JV, Saudi Arabia) | Saudi Arabia | private | unknown | not_checked |  |  |
| IperionX Ltd | Australia/US | Nasdaq:IPX; also listed on ASX (symbol there not recorded) | unknown | drop |  |  |
| NioCorp Developments Ltd | US | Nasdaq:NB | unknown | drop |  |  |

### L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces (`vacuum-pumping-systems-melt`)

- Constraint: Hypothesis; not researched
- Substitution: Steam ejectors (Graham Corp type) or liquid-ring pumps as roughing stages (Partial; used in steel degassing, less suited to clean high-vacuum remelt); Oil-vapour booster/diffusion pumps instead of multi-stage Roots (Already used for deepest vacuum; complementary rather than a substitute)
- Qualified makers: Unknown
- Concentration: Few global vendors (Atlas Copco brands, Pfeiffer/Busch, Japanese makers); hypothesis

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco (Leybold, Edwards) |  | Nasdaq Stockholm:ATCO-A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged | Largest; owns two of the top melt-vacuum brands |  |
| Pfeiffer Vacuum Technology AG (Busch) |  | subsidiary | unknown | not_checked |  |  |
| ULVAC Inc. |  | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Kashiyama Industries |  | private | unknown | not_checked |  |  |
| Ebara Corporation |  | Tokyo:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Ingersoll Rand Inc. (Gardner Denver, Nash) |  | NYSE:IR | unknown | drop |  |  |
| Hanbell Precise Machinery |  | TWSE:8478 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | drop |  |  |
| Graham Corp |  | NYSE:GHM | unknown | drop |  |  |

### L5 Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) (`vacuum-pumps-exhaust-scrubbers-cvi`)

- Constraint: Shared with optical node furnace-vacuum-pumps-gas-scrubbing; no shortage evidence found.
- Substitution: Liquid-ring pumps with caustic or water seal (they scrub as they pump) (Feasible and used in chemical plants; less clean and higher water use, poorer ultimate vacuum.); Oil-sealed rotary vane or Roots pump trains with oil traps (Possible at older or lower-cost plants; oil is contaminated by chlorosilane and needs frequent changes.); Thermal oxidiser or burn box plus wet scrubber, or on-site HCl recovery, in place of a point-of-use scrubber (Fully feasible; this is a design choice, not a true substitute for the pump.)
- Qualified makers: Unknown. No aerospace-specific qualification is known; pumps are chosen by furnace builders on chemical compatibility.
- Concentration: Top five dry pump makers hold about 63.5% of the broad dry pump market and the top five abatement makers over 60% (industry-report snippets, hypothesis); Atlas Copco (Edwards, Leybold) is the largest.

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | Sweden | Nasdaq Stockholm:ATCO-A / Nasdaq Stockholm:ATCO-B (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | not_checked |  |  |
| Ebara Corporation | Japan | Tokyo:6361 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| ULVAC, Inc. | Japan | Tokyo:6728 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Global Standard Technology (GST) | South Korea | KOSDAQ:083450 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Hanbell Precise Machinery Co. | Taiwan | TWSE:8478 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| Ingersoll Rand Inc. | United States | NYSE:IR | unknown | keep_flagged |  |  |
| Nippon Sanso Holdings (via Japan Pionics, scrubbers) | Japan | Tokyo:4091 (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) | unknown | keep_flagged |  |  |
| CECO Environmental Corp. | United States | TXSE:CECO | unknown | keep_flagged |  |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) | Germany/Switzerland | private | unknown | not_checked |  |  |
| Kashiyama Industries | Japan | private | unknown | not_checked |  |  |
| DAS Environmental Expert | Germany | private | unknown | not_checked |  |  |

### L5 Yttrium (metal for MCrAlY) (`yttrium-oxide-separation`)

- Constraint: Yttrium depends on Chinese rare-earth separation under export licensing (per parent node).

| Company | Country | Listing | [note kept private] | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| USA Rare Earth, Inc. | US | Nasdaq:USAR | unknown | not_checked |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts (`engine-aftermarket-mro`)

Claims by class: verified 2, hypothesis 10, unknown 1 | priority high

1. **Product**: Shop-visit services on GE90-115B/-110B and GE90 family (and CF6-80, CFM LEAP/CFM56 for context); new life-limited parts (disks, shafts, spacers, seals) with FAA/EASA release; new and repaired HPT blades, vanes, shrouds and combustor parts; used serviceable material; FAA-PMA and DER repair parts; test-cell run and certification.
2. **Demand growth to 2030**: Strong. GE reports commercial services orders up over 30% in Q1 2026, spare parts sales up over 25% in Q2 2026, internal shop visit revenue up 25% (LEAP shop visits up over 50%). GE90 specifics: about 70% of fleet yet to have its second, larger shop visit. Bain: cumulative shop-visit demand through 2030 about 17% above supply at historical capacity growth. No GE90 shop-visit count found. (Figures come from search summaries of GE earnings coverage and a Bain article; the primary transcripts were not opened. GE's 10-K (verified) says services revenue rose on internal shop visit volume and workscopes and on spare parts volume.) [hypothesis] <https://www.geaerospace.com/news/investor-relations/ir-updates/recent-events-your-questions-answered>
3. [note kept private]
4. **Capacity**: Not found for GE90 specifically. Emirates' Dubai facility is said to do 250-300 full-engine shop visits a year across types (hypothesis). GE says it is expanding capacity but gives no GE90 figure. LEAP shop-visit turnaround is about 100 days. (No primary-source GE90 capacity found.) [unknown] <https://boltflight.com/emirates-300-million-engine-mro-expansion-targets-ge90-and-gp7200-piece-part-repairs-in-house/>
5. [note kept private]
6. **Qualification and lead times**: Independent shops need OEM licence or approved repair data. PMA parts need FAA Parts Manufacturer Approval, which takes months to years per part. New LLPs need OEM traceability to forging lot. Test cells must be GE90-rated (thrust over 100,000 lbf), which very few exist (hypothesis).; lead time Shop-visit turnaround of months (LEAP about 100 days, others longer). Airlines contract GE90 MRO for multi-year terms (for example, LATAM's six-year GE Engine Services agreement from 2021). Independent shop licences take years (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1047716/000104771626000046/ltm-20251231.htm>
7. **Substitutes**: FAA-PMA and DER repairs in place of OEM new parts: Real and growing for non-LLP parts; limited for disks and hot blades, where OEM data control and flight-safety risk dominate. [hypothesis]; Used serviceable material (teardowns of retired 777s): Feasible and rising with 777-300ER retirements, but constrained by remaining life on LLPs. [hypothesis]; Engine leasing or exchange instead of overhaul: Possible short term; shifts the bottleneck to spare-engine supply. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE says it is expanding MRO capacity for its growing installed base; spare parts over 95% in backlog entering Q2 2026; commercial services backlog over $210B. (2026) [hypothesis] <https://leehamnews.com/2026/10/21/ge-rides-strong-services-tailwinds-despite-challenging-times/>; Shortage: Independent MRO access limited by all-inclusive power-by-the-hour terms; engine shop turnaround times longer than normal. (2026-06) [hypothesis] <https://www.iata.org/contentassets/85b59d951fc04c1c83fa2aab47824300/single-aisle-aircraft-engines-mro.pdf>; Shortage: JetBlue expects about 270 days per PW1100G shop visit (single-aisle context for shop capacity). (2026-10-26) [verified] <https://www.sec.gov/Archives/edgar/data/1158463/000115846326000097/jblu-20260930.htm>; Pricing: OEM-controlled power-by-the-hour contracts lock in aftermarket revenue; GE90 MRO agreements run multi-year (LATAM six years). (2021-06-18) [verified] <https://www.sec.gov/Archives/edgar/data/1047716/000104771626000046/ltm-20251231.htm>
9. **Inputs (suppliers to the makers)**: Single-crystal HPT blades and vanes (new and repair stock) (component; constrained: yes); Disks and shafts (life-limited parts) (component; constrained: yes); Thermal barrier and bond coatings (re-coating at overhaul) (process; constrained: unknown)
10. **Expansion equipment**: Large-engine test cells (GE90-rated, over 100,000 lbf) (equipment; constrained: unknown); Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection (equipment; constrained: unknown)

### L1 Combustor module (liner, fuel nozzles, dome) (`mod-combustor`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Annular combustor assembly: dome, inner and outer liners (Hastelloy X or Haynes 230 type nickel sheet with thermal barrier coating, or SiC/SiC ceramic matrix composite in the GE9X), swirler/premixer and additively manufactured fuel nozzles (TAPS III in GE9X). OEM-proprietary drawings; sheet to AMS 5536 type specs.
2. **Demand growth to 2030**: No combustor-specific figure found. Demand follows engine deliveries (LEAP ramp, GE9X from 777X) plus shop visits, since liners and nozzles are replaced or repaired at overhaul. (Inference; no source found this pass.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown in aggregate. Only site-level facts found: GE lists Auburn AL additive fuel nozzles, Newark DE CMC shrouds, nozzles and combustor liners, Terre Haute IN combustor assembly. (GE9X supply-chain page; no unit capacity published.) [unknown] <https://www.geaerospace.com/news/articles/manufacturing/linking-ge9x-supply-chain>
5. **Capacity expansions**: GE Aerospace; Additive fuel nozzle production in Auburn AL; CMC combustor liners Newark DE; combustor assembly Terre Haute IN for GE9X; 2017-2020 era; completed [hypothesis] <https://www.geaerospace.com/news/articles/manufacturing/linking-ge9x-supply-chain>
6. **Qualification and lead times**: OEM design authority controls drawings; suppliers need OEM process approvals (welding, coating, drilling), FAA/EASA repair approvals for aftermarket (PMA/DER repairs) and Nadcap special-process accreditation. Lead time not found.; lead time unknown [hypothesis]
7. **Substitutes**: Metal liners with thermal barrier coating instead of CMC (as on GE90, CF6, LEAP-1 earlier builds): High for existing engines; costs fuel burn and cooling air. CMC is design-locked in GE9X. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263) (material; constrained: unknown); CMC hot-section parts and SiC fibre (component; constrained: yes)
10. **Expansion equipment**: CVI/CVD furnaces for CMC (equipment; constrained: unknown); Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles (equipment; constrained: unknown)

### L1 Compressor module (booster and high-pressure compressor) (`mod-compressor`)

Claims by class: verified 2, hypothesis 3, unknown 1 | priority medium

1. **Product**: Booster (low-pressure compressor) plus high-pressure compressor (HPC) rotor and stator module for GE90/GE9X/CF6-80/LEAP: titanium front stages, nickel-alloy rear stages, blisks, vanes, cases.
2. **Demand growth to 2030**: Unquantified: LEAP compressor volume rising with the LEAP ramp; GE9X starting on the 777X; GE90/CF6 compressor demand is spares only. (GE Q3 2026 earnings release shows GE9X deliveries but certification-gated revenue; no sourced compressor-specific growth figure found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000063/ge3q2026earningsrelease.htm>
3. [note kept private]
4. **Capacity**: Unknown; no published compressor-module capacity. Limited by forging and blisk machining. (Not found in SEC search or the single web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM-controlled drawings and process specs (GE S-specs); FAA-certified parts under the engine type certificate; rotating life-limited parts need traceable forging lineage and special-process approvals (forging, shot peen, coating, NDT). Suppliers of PMA/DER repairs need FAA approval.; lead time Typically 18 to 36 months to qualify a new source; forgings 12+ months (hypothesis). [hypothesis] <https://www.geaerospace.com/press-release/ge9x-engine-family/forging-global-links-ge9x-supply-chain>
7. **Substitutes**: Different alloy/stage design: None practical; fixed at certification. Titanium vs nickel by stage temperature; composites not viable in HPC. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE9X production paused in 2025 over HPC static component durability; certification-gated revenue still pending in Q3 2026. [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000063/ge3q2026earningsrelease.htm>; Pricing: RTX disclosed part inspections and retirements for HPC and HPT parts made from affected powder-metal raw material, showing compressor rotating parts are life-limited and quality escapes force replacement demand. [verified] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000006/rtx-20251231.htm>
9. **Inputs (suppliers to the makers)**: Compressor blades, vanes, blisks and cases (titanium and nickel) (component; constrained: yes); Rotating disks and shafts (life-limited parts) (component; constrained: yes); Main shaft bearings (component; constrained: unknown)
10. **Expansion equipment**: 5-axis and linear-friction/milling and electrochemical machining equipment for blisks (equipment; constrained: unknown)

### L1 Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) (`mod-controls-fuel`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Certified FADEC (dual-channel engine control computer with software), engine-driven gear fuel pump, hydromechanical fuel metering unit with servo valve, variable-vane/bleed actuators, and engine sensors (speed, thermocouples/EGT probes, pressure transducers, LVDT/RVDT position sensors) for GE90-115B, GE9X (and CF6-80, LEAP for context). Parts are build-to-print to engine-maker specifications, certified part numbers, DO-178C software / DO-254 hardware, and flight-qualified (high temperature, vibration, EMI).
2. **Demand growth to 2030**: Not quantified from sources. Directional: GE9X ramps with the 777X (first delivery slipped to 2027, hypothesis), LEAP and GTF controls growing (Woodward says LEAP and GTF utilisation should drive commercial services growth); GE90 is a declining fleet but its spares/repair continues. Aeroderivative gas turbines (LM6000/LM9000) also need similar controls. (Woodward FY2026 10-K statement about LEAP/GTF growth is management view; no unit forecast found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
3. [note kept private]
4. **Capacity**: Unknown; no public unit capacity. Woodward is relocating servo-valve production from Santa Clarita CA to Rockford IL to improve delivery quality and first-pass yield, which signals yield-limited rather than demand-limited output on that line. (No source states units per year.) [unknown] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
5. **Capacity expansions**: Woodward; Relocation of servo valve production line from Santa Clarita CA to Rockford IL (announced 2026-03-31); adds None stated (quality/yield move); capex Unknown; FY2026-27; announced [verified] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
6. **Qualification and lead times**: Part numbers certified to the engine type certificate (FAA/EASA); hardware to DO-254, software to DO-178C level A; environmental qualification (DO-160); supplier approval by GE and sole-source programme award at engine design stage. Aftermarket copies possible only via PMA/DER repair approval.; lead time Unknown from sources; new supplier qualification multi-year (hypothesis, 3-5+ years). [hypothesis]
7. **Substitutes**: None for certified part numbers; engine maker would need re-certification to change supplier.: Very low [hypothesis]; PMA / repair-station copies of selected spares (e.g. HEICO-type) for aftermarket: Possible for some parts, not for FADEC software [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Repo notes shortage part numbers for GE90 ECU and fuel control (from map record); not independently verified here. Woodward servo-valve line delivery-quality problems prompted a footprint move. [hypothesis] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>; Pricing: Woodward-GE JV is contractually the fuel system supplier for specified existing and all future GE commercial engines above 50,000 lb thrust (long-term exclusivity-type arrangement). [verified] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>; Pricing: FADEC Alliance is the exclusive FADEC supplier for GE9X; 2018 agreement extended it to future GE commercial engines. [hypothesis] <https://www.baesystems.com/en-us/article/fadc-alliance-chosen-to-provide-engine-controls-for-777x-ge9x-engine>
9. **Inputs (suppliers to the makers)**: High-reliability engine-control electronics (microcontrollers, ASICs, PCBs, connectors) (component; constrained: unknown); Precision-ground pump and servo-valve parts (hardened steel, bearings, tungsten carbide) (component; constrained: unknown); Samarium-cobalt magnets for torque motors and resolvers (material; constrained: unknown); Thermocouple alloys and silicon/SOI pressure sensing elements (material; constrained: no; terminal: Commodity-level alloys and standard sensor dies)
10. **Expansion equipment**: Precision grinding, honing and lapping machines and coordinate measuring machines (equipment; constrained: unknown); Environmental test chambers and automated test equipment for FADEC/valves (equipment; constrained: unknown)

### L1 Fan module (fan blades, fan case, fan frame) (`mod-fan`)

Claims by class: verified 2, calculated 1, hypothesis 3, unknown 1 | priority medium

1. **Product**: GE90 and GE9X composite fan blades (carbon fibre/epoxy, titanium leading edge), 3D-woven carbon/epoxy fan containment case (GE9X, LEAP), titanium fan disk and metallic fan frame, as certified rotor and case assemblies.
2. **Demand growth to 2030**: No GE90/GE9X-specific figure found. GE9X ramps with the 777X; LEAP fan blade and case demand at Albany grew about 20% year on year in 2026. (155.9/130.2 = 1.197 for nine-month sales to Safran (mostly LEAP fan blades and cases).) [calculated] <https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm>
3. **Makers**: 4 makers: 2 keep, 1 keep_flagged, 1 not_checked; listed: GE Aerospace (NYSE:GE), Albany International (Albany Engineered Composites) (NYSE:AIN), Safran (Safran Aircraft Engines) (EPA:SAF)
4. **Capacity**: Unknown; no unit capacity found for fan blades or cases. (Not disclosed in sources reached.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Engine certification (FAA/EASA) of the blade design including blade-off containment and bird-strike tests; process-locked composite layup and cure; NDT of every blade; titanium disks are life-limited parts needing controlled melt and forging. Albany's LEAP supply is under an exclusive long-term cost-plus-fee contract.; lead time Years (design certification); not found for production. [hypothesis] <https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm>
7. **Substitutes**: Hollow wide-chord titanium blades (Rolls-Royce Trent, Pratt GTF): Proven but heavier and costlier; changing GE engines means redesign and recertification. [hypothesis]; Metal fan case (aluminium or titanium plus Kevlar wrap): Heavier; a redesign. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE reports shipping GE9X with an upgraded midseal pending FAA certification; no fan-specific shortage found. [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm>; Pricing: Albany's LEAP fan blade and case revenue is cost-plus-fee under a long-term exclusive contract, which limits its pricing power. [verified] <https://www.sec.gov/Archives/edgar/data/819793/000162828026068150/ain-20260930.htm>
9. **Inputs (suppliers to the makers)**: Aerospace carbon fibre and epoxy prepreg (material; constrained: unknown); Aerospace titanium: sponge, ingot and billet (material; constrained: unknown); Disk forgings (life-limited parts) (component; constrained: unknown); Toughened epoxy matrix resin (RTM and prepreg grade) (material; constrained: unknown)
10. **Expansion equipment**: 3D weaving looms, resin transfer presses and autoclaves (equipment; constrained: unknown)

### L1 High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) (`mod-hpt`)

Claims by class: verified 6, hypothesis 8, unknown 1 | priority high

1. **Product**: HPT module for GE90-115B / GE9X (CF6-80 and LEAP for context): stage 1 and 2 single-crystal nickel-superalloy blades with internal cooling and ceramic thermal-barrier coating, stage 1/2 nozzle vanes (cast, often directionally solidified or single crystal), powder-metal nickel disks (life-limited parts), CMC shrouds on GE9X. Alloys and specs are OEM-proprietary (rhenium-bearing 3rd/4th-generation single-crystal alloys; hypothesis on exact grades). Form: finished, coated, cooling-hole-drilled airfoils; forged disks.
2. **Demand growth to 2030**: High single to low double digit % CAGR in castings demand through 2030 (not quantified by a primary source). Evidence of strong demand: Howmet says capex stays elevated for capacity expansions for aerospace and gas-turbine growth; DPC reserved capacity under long-term agreements. GE9X ramps with 777X; GE90/CF6 aftermarket shop visits remain high. (Qualitative statements in filings; no numeric 2030 forecast found. Commentary says about $11B per year is spent on investment castings and about 30% on single-crystal parts (secondary, hypothesis).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm>
3. [note kept private]
4. [note kept private]
5. **Capacity expansions**: Howmet Aerospace; Capacity expansions in Engine Products, higher depreciation from additional capex; acquired CAM and Brunner; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000036/hwm-20260930.htm>; DPC Holdings (Doncasters); Greenfield superalloy facility in Auburn, Alabama (earlier engine-chain note: about $50M); under_construction [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; GE Aerospace; Acquire CPP for $11.75B; close expected H2 2027 per commentary; close H2 2027 (hypothesis); announced [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm>; SpaceX; Plans Bastrop, Texas foundry for large gas-turbine blades and vanes; announced [hypothesis] <https://www.turbomachinerymag.com/view/ge-aerospace-cpp-acquisition-spacex-turbine-blade-foundry>
6. **Qualification and lead times**: Each part number is qualified by the engine OEM (GE for GE90/GE9X) on alloy, casting process, core, coating and NDT, with first-article and engine/durability testing; FAA-certified part-design approval means changing source requires re-qualification. Casting foundry qualification typically takes years (hypothesis).; lead time Several years to qualify a new source; new foundry plus furnace build 2 to 4 years (hypothesis). DPC is building a greenfield superalloy plant in Auburn, Alabama (under construction). [hypothesis] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>
7. **Substitutes**: CMC (SiC/SiC) shrouds and nozzles reduce cooling air (GE9X): Partial; already used in shrouds, not in stage 1 blades; needs own fibre and furnace chain [hypothesis]; Additive manufacturing of cores or airfoils: Cores via ceramic printing in development; printed single-crystal blades not qualified [hypothesis]; Metal blades from another source (re-qualification): Possible but slow and expensive [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE Aerospace signed to acquire Consolidated Precision Products (castings) for $11.75B to support and expand capacity. [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000064/ge-20260930.htm>; Shortage: DPC has $199.1M remaining performance obligations from long-term capacity reservation arrangements where customers pay fees to reserve and prioritize production capacity. [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; Shortage: DPC signed a minimum 10-year contract with an IGT OEM from 1 Sep 2026 for a defined annual portfolio of gas-turbine blades and vanes. [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; Shortage: Commentary: rising prices, extended lead times, constrained capacity in castings; SpaceX plans its own turbine blade foundry. [hypothesis] <https://www.turbomachinerymag.com/view/ge-aerospace-cpp-acquisition-spacex-turbine-blade-foundry>; Pricing: Capacity-reservation fees paid by customers to DPC and elevated Howmet capex indicate suppliers can charge customers to secure capacity; captive ownership by GE (CPP) may shift bargaining power from independents (analyst view). [hypothesis] <https://finimize.com/content/howmet-sees-jet-engine-parts-demand-staying-hot>
9. **Inputs (suppliers to the makers)**: Ceramic cores and investment shell systems for blade casting (component; constrained: yes); Rhenium (metal pellets, ammonium perrhenate) (raw_material; constrained: yes; terminal: Raw material); Superalloy master alloy / VIM remelt ingot (material; constrained: yes); Thermal barrier, bond and environmental barrier coatings (process; constrained: unknown); Turbine disks (life-limited parts) (component; constrained: yes); CMC hot-section parts and SiC fibre (component; constrained: yes)
10. **Expansion equipment**: Vacuum induction, arc and SX casting furnaces (equipment; constrained: yes); Ceramic additive core printers (equipment; constrained: unknown); EB-PVD and thermal spray coating equipment (equipment; constrained: unknown)

### L1 Low-pressure turbine module (`mod-lpt`)

Claims by class: hypothesis 7 | priority medium

1. **Product**: Aero-grade LPT blades (TiAl, e.g. Ti-48Al-2Cr-2Nb, in the last stages; Inconel/René-type cast nickel in earlier stages), vanes and nozzle segments, nickel or steel forged disks (Inconel 718, Waspaloy), a long LPT shaft (high-strength steel or nickel alloy), and cases and frames (cast or forged nickel/titanium), assembled as a balanced module to engine-maker specification.
2. **Demand growth to 2030**: Hypothesis: low double-digit CAGR for new LPT sets from GE9X ramp (777X certification and first delivery slipped to 2027), LEAP (CFM LEAP output rising), and strong aftermarket for GE90/CF6/GEnx. Not quantified from a primary source. (Based on OEM ramp plans and the aftermarket surge; no primary figure found for LPT module volume.) [hypothesis] <https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck>
3. [note kept private]
4. **Capacity**: Avio Aero Cameri: over 18,000 TiAl LPT blades per year on about 50 Colibrium Additive EBM printers (GE-stated, snippet). Other makers' LPT capacity unknown. (Single search snippet of a GE Aerospace article; not opened. 18,000 blades per year is roughly 1,000-1,500 engine sets if 12-18 TiAl blades per stage, calculation not verified.) [hypothesis] <https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck>
5. **Capacity expansions**: Avio Aero (GE Aerospace); Cameri TiAl EBM LPT blade production: about 50 EBM printers, over 18,000 blades per year; completed [hypothesis] <https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck>
6. **Qualification and lead times**: Engine-maker design authority (GE, Safran) owns the design and approves each supplier and part number, with first-article inspection, special-process approval (casting, EBM, heat treatment, HIP), Nadcap accreditation, FAA/EASA certification, and traceable melt lots for life-limited disks and shafts. TiAl blades also need extensive fatigue and impact testing. Hypothesis from industry practice.; lead time Hypothesis: 12-24 months to qualify a new source for a rotating part; 6-12 months for forging and casting cycle lead times. [hypothesis] <https://www.machinery.co.uk/machinery-news/additive-manufacturing-3d-printing-arcam-ge-avio-titanium-aluminide>
7. **Substitutes**: Nickel-alloy blades in place of TiAl (about twice the density, heavier disks and shaft, worse fuel burn): Technically available (the pre-GEnx design); an engine redesign and recertification would be needed for an existing GE9X, so not a quick fix [hypothesis]; Ceramic-matrix composite LPT blades (Safran/GE research, CMC already used in HPT shrouds on LEAP): Future, not available for GE90/GE9X [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary shortage or pricing evidence for LPT specifically found. Broad forging and casting shortages for jet engines are covered in sibling nodes (sx-turbine-blades-aero, rotating-disks-llp). [hypothesis] <https://www.geaerospace.com/news/articles/driving-efficiency-gains-and-costs-down-flight-deck>
9. **Inputs (suppliers to the makers)**: Titanium aluminide (TiAl) powder and billet (material; constrained: unknown); Turbine disks and shafts (life-limited parts) (component; constrained: yes); Cast nickel airfoils (component; constrained: yes)
10. **Expansion equipment**: Electron beam melting (EBM) printers (equipment; constrained: unknown); Heavy forging presses and ring mills (equipment; constrained: yes)

### L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre (`cmc-components`)

Claims by class: hypothesis 11 | priority high

1. **Product**: Continuous SiC fibre (Hi-Nicalon / Hi-Nicalon Type S class, near-stoichiometric, low oxygen, about 10-14 micron filament, tow form), boron-nitride fibre interface coating, unidirectional prepreg tape, and SiC/SiC parts (CVI or melt-infiltrated) with an environmental barrier coating. Parts are HPT stage 1 shrouds, stage 1 nozzles, and combustor liners.
2. **Demand growth to 2030**: Unknown as a quantified figure. Direction is up. CMC content per LEAP is 18 shrouds, about 1 kg of CMC, and the LEAP build rate is ramping. GE9X (777X) and GE's next-generation engines (RISE and the GE Passport successors) add CMC. A steady-state quantity through 2030 was not found. (Per-engine content is from a trade-press summary of GE material. GE's 10-K confirms continued CMC investment applying across narrowbody and widebody engines, but gives no volume. No fibre tonnage forecast was found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm>
3. [note kept private]
4. **Capacity**: Fibre: Huntsville 10 t/yr SiC fibre at full rate, and NGS (Toyama) second plant about 10 t/yr plus its first plant. CMC tape and prepreg: Huntsville up to 20 t/yr. Neither figure is current. World total is unknown. (Figures come from 2014-2018 announcements, seen only as search snippets. Actual utilisation, yield and any later debottlenecking are unknown. If the Huntsville tape figure were all converted to parts at 1 kg per LEAP, it would be far above current LEAP needs, so the real limit is likely CVI/melt infiltration, coating and part yield, not tape. This is an inference.) [hypothesis] <https://www.geaerospace.com/press-release/other-news-information/ge-aviation-build-unique-materials-factories>
5. **Capacity expansions**: GE Aerospace; Part of a $1B US manufacturing programme for 2026. Includes about $22M in Huntsville, AL for machines making the building blocks of CMC parts, and about $20M in Asheville, NC for equipment to produce CMC engine parts. Other news reports give larger site totals ($55M Huntsville, $48M Asheville), perhaps counting different scopes.; adds Not stated; capex $22M Huntsville plus $20M Asheville (GE breakdown); $55M and $48M site totals in news reports; 2026; announced [hypothesis] <https://www.geaerospace.com/company/investing-in-manufacturing>; NGS Advanced Fibers (Nippon Carbon 50%, GE and Safran); Second Hi-Nicalon plant at Toyama to raise output tenfold (about 10 t/yr). Completed around September 2016 per Japanese report.; adds about 10 t/yr; capex unknown; 2014 announcement, 2016-2017 start; completed [hypothesis] <https://www2.jpx.co.jp/disc/53020/140120140903040818.pdf>
6. **Qualification and lead times**: Fibre must be qualified by the engine maker lot by lot for strength, oxygen content and diameter, then the process (interface coating, tape, matrix, coating) is frozen in the engine certification. The engine and FAA/EASA certification locks the supplier in. Changing fibre source needs a materials re-qualification and a new rig and engine test. Military programmes (XA100) add their own tests.; lead time Multi-year. CMC took GE roughly two decades from research to LEAP entry into service in 2016. A new fibre plant or CMC factory took roughly 2-4 years to build and commission. Lead times for CVI furnaces are not confirmed. [hypothesis] <https://www.geaerospace.com/news/tags/investment>
7. **Substitutes**: Nickel single-crystal superalloy with more cooling air and thermal barrier coatings (the incumbent): Works today and is what is used in every engine without CMC, but costs fuel burn and weight. Not a substitute for a CMC-designed engine without a redesign. [hypothesis]; Oxide/oxide CMC (alumina fibre, such as from 3M Nextel): Usable for lower-temperature parts (exhaust, nozzle liners). Not usable for the hottest HPT parts. [hypothesis]; Carbon/carbon or C/SiC (used in brakes and some rocket nozzles): Oxidises in jet engine gas, not suitable. [hypothesis]; Other SiC fibre supplier (Ube Tyranno, Free Form Fibers and others): Needs a full requalification by GE and Safran; Ube is a commercial source but it is not shown to be qualified for LEAP. Unknown. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No public shortage or allocation statement for CMC or SiC fibre was found. GE's repeated capacity spending ($22M for Huntsville equipment, $20M for Asheville equipment per GE's own March 2026 breakdown) is consistent with tight capacity but does not prove it. (2026-03) [hypothesis] <https://www.geaerospace.com/company/investing-in-manufacturing>; Pricing: No price increases found. The structure suggests strong pricing power for GE and its JV partners because nearly all qualified fibre is captive to the engine makers' own plants and JV. This is inference only. (2026-12) [hypothesis] <https://www.geaerospace.com/news/tags/investment>
9. **Inputs (suppliers to the makers)**: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface (material; constrained: yes); Thermal barrier, bond and environmental barrier coatings (process; constrained: unknown); Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre (chemical; constrained: unknown); Methyltrichlorosilane (MTS) and process gases for SiC matrix by CVI (chemical; constrained: no; terminal: Commodity chemical derived from silicone production.); High-purity graphite heaters, insulation and tooling for CVI furnaces (component; constrained: unknown)
10. **Expansion equipment**: CVI/CVD furnaces for CMC and fibre coating (equipment; constrained: unknown)

### L2 Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) (`composite-fan-blades`)

Claims by class: verified 3, hypothesis 9, unknown 1 | priority high

1. **Product**: (1) Fan blades: carbon-fibre/epoxy laminate or 3D-woven preform (intermediate-modulus aerospace PAN-based fibre, toughened epoxy prepreg or RTM resin), cured in autoclave or RTM press, with a bonded titanium leading edge and polyurethane/erosion coating. (2) Fan cases: 3D-woven carbon preform, resin-transfer-moulded epoxy, sized for fan blade-out containment. Qualified by engine OEM under its own material and process specifications.
2. **Demand growth to 2030**: Unknown as a number. Direction: strongly up. LEAP is ramping toward its production-rate goals, and Hexcel is restarting idled carbon-fibre lines to be ready for 2027 rate increases. The GE9X on the 777X is not yet in volume. (No source states a tonnage or unit figure for engine composite parts through 2030. The direction rests on Hexcel's restart of idled lines (web search summary of its 2026 results) and Albany's description of LEAP volumes and the ASC purchase price that rises with LEAP production. 777X entry into service is believed to be 2027 (my knowledge, not verified).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
3. **Makers**: 9 makers: 1 keep, 6 keep_flagged, 2 not_checked; listed: Albany International (Albany Engineered Composites / Albany Safran Composites, LLC) (NYSE:AIN), Hexcel Corporation (NYSE:HXL), GE Aerospace (captive composite fan blade and case operations, Batesville MS) (NYSE:GE), Toray Industries (incl. Toray Advanced Composites and Toray Composite Materials America) (TSE:3402), Mitsubishi Chemical Group (carbon fibre, Tokai and Sacramento) (TSE:4188), Teijin (Teijin Carbon America / Tenax) (TSE:3401)
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: The engine OEM (GE, Safran/CFM) approves fibre, prepreg or resin, preform and cure process, and each factory. The part must pass blade-out containment, bird-ingestion and ice-impact certification, then FAA/EASA engine certification. Albany's own 10-K says carbon-fibre suppliers 'may be mandated by customer agreements' and alternatives 'would be subject to material qualification or other requirements that may preclude or delay their availability'.; lead time Multi-year (new-source qualification commonly several years; hypothesis). Loom and press lead times unknown. [verified] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
7. **Substitutes**: Titanium hollow or wide-chord fan blades (the pre-composite approach, still used on some engines such as the GEnx's competitors and earlier turbofans): Technically feasible but heavier, so fuel burn rises; no engine could be switched in a short time without re-certification [hypothesis]; Aluminium-lithium or metal-matrix fan cases / Kevlar-wrapped metal containment cases: Possible for cases (older designs), but with a weight penalty and re-certification. [hypothesis]; Alternative carbon-fibre sources (Toray, Teijin, Mitsubishi Chemical, Syensqo) in place of Hexcel: Possible but needs OEM re-qualification, which takes years. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Aerospace carbon fibre and epoxy prepreg (material; constrained: yes); Aerospace titanium (sheet or strip for leading edges) (material; constrained: unknown); PAN precursor (polyacrylonitrile fibre, from acrylonitrile) (chemical; constrained: unknown); Toughened epoxy matrix resin (RTM and prepreg grade) (chemical; constrained: unknown)
10. **Expansion equipment**: 3D weaving looms, resin transfer presses and autoclaves (equipment; constrained: yes)

### L2 Compressor blades, vanes, blisks and cases (titanium and nickel) (`compressor-airfoils-cases`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Forged and machined titanium (front stages: Ti-6Al-4V, Ti-6242, Ti-17) and nickel or steel (rear stages: Inconel 718, Waspaloy) compressor airfoils, integrally bladed disks (blisks) and rolled-ring cases, built to engine-maker proprietary specifications with AS9100 and Nadcap special-process approval.
2. **Demand growth to 2030**: Unknown as a precise figure. Pratt & Whitney adding a seventh isothermal forging press (USD 200M) and Argus reports of strong premium titanium billet demand with 3-6 month quotes point to strong double-digit forging demand growth; a commercial report puts the titanium blisk market growing about 8.7% a year (low reliability). (Web snippets from the search; not opened. Industry-report figure.) [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
3. [note kept private]
4. **Capacity**: Unknown. No maker publishes airfoil or blisk capacity in units; the constraint is heavy isothermal press time, titanium billet and five-axis machining. (No primary source found.) [unknown]
5. **Capacity expansions**: Pratt & Whitney (RTX); Seventh isothermal forging press at Columbus, Georgia, an in-house compressor airfoil and forging plant; capex USD 200M; 2026 announcement; announced [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
6. **Qualification and lead times**: Each part number is qualified by the engine maker (GE, Safran, RR, P&W, MTU): approved melt source for billet, approved forging process and dies, first-article inspection, process-sheet freeze, Nadcap for heat treat, NDT, shot peen, and AS9100. Rotating compressor disks and blisks are life-limited parts needing full traceability. New sources typically take 18-36 months.; lead time Hypothesis: 18-36 months to qualify a new source; premium titanium billet quoted at 3-6 months (Argus snippet). [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
7. **Substitutes**: Hybrid or composite compressor blades/cases (e.g. carbon-fibre cases, polymer-composite stator vanes); additive-built vanes; cast titanium for non-rotating parts: Limited and slow: new designs need an engine redesign and re-certification; cast or additive near-net-shape reduces billet use but not machining/inspection capacity. No quick substitute for rotating airfoils. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Titanium billet demand strong and lead times lengthening for engine components. (2026) [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
9. **Inputs (suppliers to the makers)**: Aerospace titanium ingot and billet (material; constrained: yes); Nickel superalloy ingot and remelt stock (material; constrained: unknown)
10. **Expansion equipment**: Heavy closed-die, isothermal presses and ring mills (equipment; constrained: yes); Isothermal forging dies (TZM molybdenum and nickel alloy) (component; constrained: unknown); Five-axis blisk milling, ECM and inspection equipment (equipment; constrained: unknown)

### L2 Large-engine test cells (GE90-rated, over 100,000 lbf) (`engine-test-cells`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Turnkey engine test cell for engines above 100,000 lbf: structure, inlet and exhaust acoustic silencers, thrust stand and load cells, fuel and oil systems, controls and data acquisition, OEM-correlated for GE90-115B and GE9X.
2. **Demand growth to 2030**: Unknown; modest and project-driven (a few new large cells per year worldwide). (GE9X and GEnx MRO ramp implies new large cells at MRO sites; no quantified forecast found.) [hypothesis] <https://aviationweek.com/mro/haecos-chinese-engine-business-hits-ge90-milestone-readies-test-cell-ge9x>
3. **Makers**: 3 makers: 3 not_checked
4. **Capacity**: Unknown. Output is a few custom projects per year; no maker capacity figures found. [unknown]
5. **Capacity expansions**: HAECO Xiamen; Readying 150,000 lbf test cell for GE9X; unknown [hypothesis] <https://aviationweek.com/mro/haecos-chinese-engine-business-hits-ge90-milestone-readies-test-cell-ge9x>; XEOS (GE Aerospace and Lufthansa Technik); 13-metre engine test facility, Srodaslaska Poland, for GEnx and GE9X; unknown [hypothesis] <https://calspan.com/company/news/construction-will-begin-summer-2019-xeos-13-meter-engine-test-facility-sroda-slaska-poland>
6. **Qualification and lead times**: Engine-OEM approval and correlation runs against the OEM's own cells; environmental and noise permits; airworthiness-authority acceptance of the MRO's test process.; lead time Typically multi-year from design to commissioning (hypothesis). [hypothesis] <https://calspan.com/company/news/construction-will-begin-summer-2019-xeos-13-meter-engine-test-facility-sroda-slaska-poland>
7. **Substitutes**: Use OEM-owned cells (GE Evendale/Peebles) or another MRO's cell and ship the engine: Feasible short term but adds days and shipping cost; slows turnaround. [hypothesis]; Test cells rated for smaller engines (CFM LEAP, CF6): Not for GE90/GE9X thrust. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acoustic silencers and inlet/exhaust ducting for engine test cells (component; constrained: unknown); Thrust measurement load cells and engine data acquisition systems (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L2 Fuel pumps, metering units, actuators and engine sensors (`fuel-control-sensors`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Engine-mounted gear-type main and boost fuel pumps, hydromechanical fuel metering units (HMU), servo valves and electro-hydraulic or electro-mechanical actuators, plus pressure transducers, thermocouples and speed sensors. All are built to GE part numbers and certified under FAA/EASA approvals.
2. **Demand growth to 2030**: Not quantified. Qualitatively up: Woodward says LEAP and GTF content drives growing commercial services demand, and 777X ramps after certification. No GE90-specific number found. (Woodward's FY2026 10-K states LEAP and GTF utilization should contribute to future commercial services growth.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
3. [note kept private]
4. **Capacity**: Unknown. No unit capacity is published by any maker. (Not found in SEC searches or the single web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Parts are specified by GE part number and certified within the engine type certificate. Suppliers are OEM-designated. PMA or DER repair approval is needed for any alternative source. Sensors and pumps need environmental, vibration and life testing to the engine specification.; lead time Unknown. A new design takes years to certify; I found no stated figure. [hypothesis] <https://www.geaerospace.com/sites/default/files/g90cmm.pdf>
7. **Substitutes**: Used serviceable units and overhauled or repaired units, for example HEICO and other repair stations that overhaul fuel pumps, fuel controls and actuators: High for the spares. HEICO's 10-K says the components it overhauls include fuel pumps, fuel controls and actuators. [verified]; PMA alternatives: Possible in principle and OEM-resistant. I found no confirmed GE90 fuel-control PMA. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: The repo hypothesis names the GE90 hydromechanical fuel control and the ECU as scarce spares. I found no independent confirmation of a shortage, price rise or allocation in this pass. [hypothesis] <https://www.geaerospace.com/sites/default/files/g90cmm.pdf>; Pricing: OEM-designated, single-source part numbers imply pricing power for Woodward and for the pump and sensor makers. No price-increase or contract evidence was found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/108312/000119312526468267/wwd-20260930.htm>
9. **Inputs (suppliers to the makers)**: Precision machined hardened steel and aluminium pump and valve bodies, spools and sleeves (component; constrained: unknown); Silicon and strain-gauge sensing elements, thermocouples and RTDs (component; constrained: unknown)
10. **Expansion equipment**: Precision grinding, lapping and honing machines and flow test benches (equipment; constrained: unknown)

### L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) (`main-shaft-bearings`)

Claims by class: management_projection 1, hypothesis 7, unknown 2 | priority medium

1. **Product**: Engine main shaft (thrust ball and roller) bearings for the fan, booster, compressor and turbine rotor shafts: rings in vacuum-melted (VIM-VAR) M50 / M50NiL / CBS-600 / Pyrowear 675-type steels or similar, with steel or hot-pressed bearing-grade silicon nitride (ASTM F2094 type) balls or rollers in hybrid designs, silver-plated machined cages, to OEM engine-specific specifications (for example GE S-series / AMS 6490 and AMS 6491 for M50 steels).
2. **Demand growth to 2030**: Unknown as a number specific to engine main shaft bearings. Direction: rising with engine deliveries and aftermarket shop visits; not quantified from primary sources. (RBC says commercial aerospace demand depends on new build rates and traffic volumes (primary, 10-K). No unit forecast for main shaft bearings was found. Third-party aerospace bearing market reports exist but were not opened and are not relied on.) [unknown] <https://www.sec.gov/Archives/edgar/data/1324948/000121390026057626/ea0288814-10k_rbcbear.htm>
3. [note kept private]
4. **Capacity**: Unknown. No primary source gives global main shaft bearing capacity. Both public leaders say existing capacity is adequate for foreseeable demand in their filings. (RBC 10-K: capacity plus capex of about 3.5% to 4.0% of sales should meet demand. Timken 10-K: capacity levels are adequate. These are company-wide statements, not specific to engine main shaft bearings.) [unknown] <https://www.sec.gov/Archives/edgar/data/1324948/000121390026057626/ea0288814-10k_rbcbear.htm>
5. **Capacity expansions**: Timken; Acquisitions of four bearing companies over about 13 months and new main shaft manufacturing equipment and technology (details not given); adds unknown; capex unknown; 2024-2025; unknown [hypothesis] <https://www.timken.com/timken-world/investing-in-aerospace-to-meet-customer-demand/>; RBC Bearings; Ongoing acquisitions and capex at 3.5-4.0% of sales across the business; no engine main shaft project identified; adds unknown; capex 3.5-4.0% of net sales (company-wide guide); ongoing; unknown [management_projection] <https://www.sec.gov/Archives/edgar/data/1324948/000121390026057626/ea0288814-10k_rbcbear.htm>
6. **Qualification and lead times**: Engine OEM source approval per bearing position (design, material, process and quality approval), special-process approvals for steel melt and ceramic lot traceability, first-article testing and rig/engine test, plus FAA/EASA certification of the engine design that fixes the approved source. Replacement or second sources need re-approval; PMA or repair of bearings is also controlled. Specific GE spec numbers and approval timelines were not verified.; lead time Years for a new source on a new engine position (hypothesis, from industry practice; not verified). RBC says its aerospace bearings are designed and certified during the original aircraft development, often making it primary supplier for the life of the aircraft. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1324948/000121390026114396/ea0309437-10q_rbcbear.htm>
7. **Substitutes**: Steel-only bearings in place of hybrid ceramic-ball bearings: Possible on older designs; new high-speed engines favour hybrids, which run cooler and last longer. Not a free substitute on certified positions. [hypothesis]; Alternative bearing steels (M50 versus M50NiL, CBS-600, Pyrowear 675, newer nitrogen-alloyed steels): Grade choice is fixed in the engine design and certification; switching needs re-qualification. Low near-term feasibility. [hypothesis]; Magnetic or air/foil bearings for main shafts: Not used in large commercial turbofans; not viable by 2030. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary-source evidence of a main shaft bearing shortage, allocation or price increase was found. Timken says aerospace demand is rising and that it is adding capability for engine main shaft positions and acquired four bearing companies in about 13 months, which is company marketing, not a shortage statement. [hypothesis] <https://www.timken.com/timken-world/investing-in-aerospace-to-meet-customer-demand/>; Pricing: Qualified engine bearings are sole-source or primary-source for the life of the program, which gives pricing power over the aftermarket; RBC states it is the sole source for some applications. Pricing actions themselves not found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1324948/000121390026057626/ea0288814-10k_rbcbear.htm>
9. **Inputs (suppliers to the makers)**: Vacuum-melted bearing steels and silicon nitride balls (material; constrained: unknown)
10. **Expansion equipment**: Vacuum induction and vacuum arc remelt furnaces (equipment; constrained: unknown)

### L2 Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection (`repair-equipment`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Process equipment for aero-engine piece-part repair: (a) laser cladding / directed-energy-deposition cells (multi-kW fibre or diode laser, powder feeder, 5-axis robot or CNC, in-process monitoring); (b) HVOF and plasma thermal spray systems (gun, powder feeder, robot, booth); (c) vacuum or inert-atmosphere brazing and diffusion-bonding furnaces (typically 1000-1250 C, 10^-4 mbar class); (d) inspection: industrial CT, structured-light and blue-light 3D scanners, CMMs, eddy-current, fluorescent penetrant lines and borescopes. Grades and forms follow the OEM Engine Manual repair procedures and AMS/NADCAP-accredited processes (for example AMS 2447 for thermal spray, AMS 2675 for vacuum brazing).
2. **Demand growth to 2030**: Not found in a primary source. Direction: positive, tied to growth in shop visits and to airlines and MROs (for example Emirates Engineering, per the map record) adding piece-part repair in house. (No sourced equipment-market figure was found. Demand follows the engine aftermarket (parent node engine-aftermarket-mro) and installed fleet growth.) [hypothesis] <https://aviationweek.com/mro/emerging-technologies/mro-spools-middle-east-beyond>
3. [note kept private]
4. **Capacity**: Unknown. These are low-volume capital goods (tens to low hundreds of units a year per type worldwide) with no stated global output; no capacity shortage was identified. (No source gave unit output for any maker.) [unknown]
5. **Capacity expansions**: Emirates Engineering (Emirates Group, state-owned); Broke ground on a large MRO complex at Dubai South; the map record says it is adding piece-part repair capability; announced [hypothesis] <https://aviationweek.com/mro/emerging-technologies/mro-spools-middle-east-beyond>
6. **Qualification and lead times**: The machine itself is not qualified; the process on it is. Each repair must follow an OEM-approved or FAA Designated Engineering Representative (DER) approved procedure, and the shop needs Part 145 approval plus NADCAP accreditation for coating, brazing, welding and NDT. A new cladding or spray cell must be proven on test coupons and parts, then approved by the engine OEM or regulator for each part number. For GE90, GE keeps repair IP, so third-party shops need licences or DER data.; lead time Hypothesis: 6-18 months to buy, install and qualify a repair cell; the approval of each part-number repair is usually the longest step. [hypothesis]
7. **Substitutes**: Arc and TIG manual welding in place of laser cladding: Feasible and still common, but more heat input and distortion; shops replacing it with laser cladding report better quality (Laser Focus World snippet). [hypothesis]; Replacement with new OEM or PMA parts instead of repairing: Always possible and the OEM preference; costs more, but removes the need for repair equipment. [hypothesis]; Outsourcing repairs to a specialist (Chromalloy, Liburdi, StandardAero, Sulzer, Praxair Surface Technologies): Easy; most operators do this rather than buying equipment. [hypothesis]; Plasma or cold-spray in place of HVOF: Feasible for some coatings; HVOF is preferred for dense carbide coatings. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-power fibre and diode lasers (laser cladding sources) (component; constrained: no); Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys) (material; constrained: unknown); Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown); X-ray tubes and flat-panel detectors for industrial CT (component; constrained: unknown); Industrial robots and 5-axis CNC for repair cells (equipment; constrained: no)
10. **Expansion equipment**: Repair-cell integrators and OEM-approved process licences (Liburdi, Chromalloy, Sulzer) (service; constrained: unknown)

### L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings (`rotating-disks-llp`)

Claims by class: verified 2, management_projection 1, hypothesis 9, unknown 1 | priority high

1. **Product**: Forged, heat-treated and machined rotating parts for large turbofans: HPT and rear-HPC disks, spacers, seals in cast-and-wrought nickel superalloy (718/Waspaloy class) or powder nickel superalloy (Rene 88DT/95/65 class for GE; exact GE90/GE9X grade mapping is hypothesis); titanium (Ti-6242, Ti-6-4, Ti-17 class) front compressor disks and fan shafts; high-strength steel and nickel main shafts. Form: ring-rolled or isothermally forged near-net disks with full ultrasonic and traceability documentation.
2. **Demand growth to 2030**: Not found as a single figure. Direction: engine OEMs ramping (GE LEAP and GE9X, Pratt GTF) and Pratt announced a 30% volume increase in critical rotating parts. Numeric 2030 growth unknown. (Web search snippet on Pratt Columbus GA expansion targeting 30% more output of rotating compressor and turbine disks; could not open the article.) [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
3. [note kept private]
4. **Capacity**: Unknown globally. No tonnage or disk-count capacity found. (Forgers do not publish disk capacity; press count and VIM/VAR furnace count are the usable proxies.) [unknown]
5. **Capacity expansions**: Pratt & Whitney (RTX); $200M Columbus, Georgia forging expansion incl. seventh isothermal forging press; 30% more critical engine part volume (rotating disks); capex $200M; unknown (press snippet; check); announced [hypothesis] <https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article>; ATI; Fifth VIM furnace (+~25% VIM fleet), 2026 net capex $220-240M; capex $220-240M total 2026 net; 2026; announced [management_projection] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>
6. **Qualification and lead times**: Each disk part number is qualified per engine program with OEM-approved source, melt source, forge process freeze, ultrasonic and microstructure testing, and spin and fatigue tests; regulator-approved life limits. New-source qualification typically years (hypothesis).; lead time Presses and VIM/VAR furnaces: multiple years; new-source disk qualification 2-4 years (hypothesis) [hypothesis] <https://www.bcg.com/publications/2024/fixing-aerospaces-supply-chain-for-casting-and-forging>
7. **Substitutes**: Cast-and-wrought instead of powder disks (or reverse): Possible only via full redesign and requalification; years [hypothesis]; Additive manufactured or hot-isostatic-pressed near-net preforms to cut forging press load: Emerging, not yet qualified for main life-limited disks [hypothesis]; Titanium aluminide or composite (bladed ring) rotors: Niche, not a near-term replacement [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ATI plans 2026 net capex of $220-240M after about $60M customer co-funding and adds a fifth VIM furnace (about +25% VIM fleet) (2026-02) [hypothesis] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>; Shortage: ATI has long-term agreements with most major aerospace OEMs (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>; Shortage: Argus Aug 2026: jet engine manufacturing is driving demand for nickel, superalloys and premium-quality titanium; OEMs and alloy producers invested to expand melting, casting and forging or secure supply (2026-08) [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2860247-jet-engines-driving-nickel-pq-titanium-demand>; Shortage: 2023 Pratt powder-metal contamination forced FAA-mandated removal of V2500/PW1100G/PW1500G engines (disk quality escape) (2024-02-12) [verified] <https://www.sec.gov/Archives/edgar/data/1158463/000115846324000006/jblu-20231231.htm>; Pricing: Customer co-funding of forging/melt capex (ATI ~$60M in 2026) indicates OEMs paying to secure capacity (2026-02) [hypothesis] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>
9. **Inputs (suppliers to the makers)**: Nickel superalloy ingot and remelt stock (VIM, VAR, ESR) (material; constrained: yes); Powder-metal superalloy (gas-atomized nickel powder) (material; constrained: yes); Aerospace titanium billet and ingot (material; constrained: yes); Superalloy elements: nickel, cobalt, niobium, tantalum, chromium (raw_material; constrained: unknown; terminal: Mined and refined commodities)
10. **Expansion equipment**: Heavy closed-die, isothermal presses and ring mills (equipment; constrained: yes); Vacuum induction, arc and electroslag furnaces (equipment; constrained: yes)

### L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) (`sx-turbine-blades-aero`)

Claims by class: verified 4, management_projection 1, hypothesis 8, unknown 1 | priority high

1. **Product**: Cast single-crystal (SX) nickel superalloy HPT blades and nozzle guide vanes (e.g. CMSX-4/René N5/N6-class 2nd/3rd-generation alloys with ~3-6% rhenium), with internal ceramic-core cooling passages, laser/EDM drilled cooling holes, platinum-aluminide or MCrAlY bond coat plus EB-PVD or air-plasma-spray yttria-stabilised-zirconia thermal barrier coat. Delivered as finished or near-finished airfoils to engine OEMs (GE, Safran/CFM, Rolls-Royce, Pratt) and MRO shops.
2. **Demand growth to 2030**: Airfoil (blade and vane) demand reported as roughly +30% by 2030; Howmet says industrial gas turbine capacity for 2031 is sold out. Not independently verified. (Trade press (Leeham, Sept 2026) and Howmet commentary reported via aggregators; I did not open the primary documents.) [hypothesis] <https://leehamnews.com/2026/09/09/ge-aerospace-moves-to-secure-critical-engine-casting-capacity/>
3. [note kept private]
4. **Capacity**: Not published in aggregate. Qualitatively, castings are the sector's tightest constraint; DPC cites 'significant supply backlogs, constrained capacity and high barriers to entry'. Howmet Wichita Falls superalloy foundry expansion (about $70M) is in the gas-turbines chain. (No tonnage or blade-count capacity figure found in SEC text or search.) [unknown] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>
5. **Capacity expansions**: GE Aerospace; Acquisition of Consolidated Precision Products (castings); capex $11.75-12bn price (press); close est. 2H27 (per gas-turbines chain); announced [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000063/ge3q2026earningsrelease.htm>; DPC Holdings (Doncasters); Acquired 50% of Montana Precision Products JV (partner Unison, GE Aerospace); capacity investment backed by customer partnerships; Auburn AL superalloy plant (~$50M); 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; Howmet Aerospace; Wichita Falls TX superalloy foundry expansion for blades and vanes; capex ~$70M (from gas-turbines chain); 2026; announced [hypothesis] <https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; SpaceX; Reported own turbine blade foundry in Bastrop TX (low confidence, aggregator); 2026; unknown [hypothesis] <https://www.turbomachinerymag.com/view/ge-aerospace-cpp-acquisition-spacex-turbine-blade-foundry>
6. **Qualification and lead times**: Each blade part number, alloy, core and process route is qualified by the engine OEM (special-process approvals, first-article inspection, foundry audits); new foundries or furnaces need requalification, and engine certification (FAA/EASA) ties the part source to the engine type design, which makes second-sourcing slow. Aftermarket PMA/repair needs separate approval. Typical times are my estimate, not sourced.; lead time Hypothesis: 12-24+ months to qualify a new source or furnace line; long casting furnace and core-tooling lead times. [hypothesis] <https://www.bcg.com/publications/2024/fixing-aerospaces-supply-chain-for-casting-and-forging>
7. **Substitutes**: Directionally solidified or equiaxed castings (lower temperature capability): Used for lower-stage parts; not a substitute for stage-1 HPT in modern engines. [hypothesis]; Ceramic matrix composite (CMC) shrouds and nozzles reduce the number of metal airfoils cooled (GE9X, LEAP): Real but partial: CMC replaces stationary parts, not rotating HPT blades; CMC itself is capacity limited. [hypothesis]; Lower-rhenium alloys: Feasible for some uses, trading durability; needs requalification. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE Aerospace agreed to buy Consolidated Precision Products to expand mission-critical castings capacity for commercial engines, aftermarket and defense; reported price $11.75-12bn. (2026-10-20) [verified] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000063/ge3q2026earningsrelease.htm>; Shortage: Doncasters Q3 2026 revenue $308M, up 39% y/y; Aerospace +45%, IGT +43%; capex supported by strategic customer partnerships (fifth signed). (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>; Shortage: Howmet CEO says 2031 industrial turbine capacity is sold out and 2032 will be spoken for soon; Howmet raised 2026 outlook. (2026) [hypothesis] <https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; Pricing: Doncasters cites operating leverage, pricing and operational excellence behind margin expansion. (2026-11-12) [management_projection] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125825/tm2629268d1_ex99-1.htm>
9. **Inputs (suppliers to the makers)**: Ceramic cores and investment shell systems for blade casting (component; constrained: unknown); Superalloy elements: rhenium, hafnium, tantalum, cobalt, nickel (raw_material; constrained: yes); Nickel superalloy VIM remelt stock (material; constrained: yes); Thermal barrier and bond coatings (process; constrained: unknown)
10. **Expansion equipment**: VIM and SX casting furnaces (equipment; constrained: unknown); EB-PVD and thermal spray equipment (equipment; constrained: unknown)

### L3 Vacuum-melted bearing steels and silicon nitride balls (`bearing-steels-si3n4`)

Claims by class: hypothesis 9, unknown 1 | priority medium

1. **Product**: Aerospace bearing steel bar, billet and ring forgings: M50 (AMS 6490/6491, VIM-VAR), M50NiL (AMS 6278), CBS-50NiL, Pyrowear 675 and 9310 (VIM-VAR), plus grade 3 or better Si3N4 ceramic balls and rollers (hot isostatically pressed or gas-pressure sintered) with traceable heat or lot records.
2. **Demand growth to 2030**: Unknown in tonnes. Demand follows engine production and shop visits (LEAP, GE9X, and GE90 and CF6 overhauls). No source-stated figure found. (Found only a low-quality market report snippet and no primary figure for aerospace bearing steel tonnage.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. The only quantified capacity item found is Daido Steel's VAR expansion (two furnaces) raising its premium steel output by about 20%, not specific to bearings. (Daido Steel expansion reported by Monoist (a Japanese trade site, described in a search result; I could not open the article). Names for makers' tonnage not found.) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2412/24/news082.html>
5. **Capacity expansions**: Daido Steel; Two additional VAR (special remelting) furnaces. Presented for semiconductor equipment steel, but VAR is the same technology that bearing steel needs. Not confirmed as bearing steel capacity.; adds About 20% more premium steel capacity; capex unknown; First unit running 19 Dec 2024; second planned by March 2025; completed [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2412/24/news082.html>; Ellwood Quality Steels (private, US); New vacuum induction melting furnace to pair with existing VAR and ESR; adds unknown; capex unknown; commissioning expected 2026; announced [hypothesis] <https://marketplace.aviationweek.com/suppliers/ellwood-quality-steels-company/products/eqs-steps-forward-invests-new-vacuum-induction-melting-furnace-vim/>; Alleima (Sweden); New VAR furnace at Sandviken for remelted advanced materials (high-nickel and stainless grades, not M50-type steel, so only indirectly relevant); adds unknown; capex unknown; production start autumn 2025; completed [hypothesis] <https://www.alleima.com/en/news-media/archive/2024/05/alleima-increases-production-capacity-in-sandviken-for-advanced-materials/>
6. **Qualification and lead times**: The engine maker (GE, Safran, Rolls-Royce, Pratt & Whitney) and the bearing maker each approve the melt source, with approved-source lists, specification audits (AMS and proprietary), NADCAP heat-treat approval, and ultrasonic and macro-etch inspection of every heat. A new melt or ceramic source typically needs multi-year rig and engine testing. Estimates: 2 to 5 years for steel, 2 to 4 years for ceramic balls.; lead time Hypothesis: VIM-VAR bar lead times are many months. Not verified. [hypothesis] <https://carpentertechnology.com/alloy-finder/cbs-50-nil>
7. **Substitutes**: Air-melt plus vacuum remelt (cheaper route) or ESR-refined steel for aero bearing steel: Being researched (ASM IMAT 2026 paper on a new route for aero-engine bearing steel) but not approved for main shaft use. Low in the near term. [hypothesis]; Full-ceramic bearings or hybrid steel/Si3N4 in place of all-steel bearings: Already used for hybrid bearings (Timken reports aerospace silicon nitride roller bearings). Still depends on ceramic ball makers and steel rings, so it does not remove the steel need. [hypothesis]; Alternative steels (CBS-600, Pyrowear 53, nitrogen steels such as Cronidur 30, X30): Qualified for specific uses; switching a main shaft bearing requires full requalification, so low near-term flexibility. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, allocation or price-increase evidence found for aerospace bearing steel or Si3N4 balls in the searches done. Related: Ellwood Quality Steels ordered a new VIM furnace (expected 2026), a sign of melt-capacity investment, not of a shortage. (2026) [hypothesis] <https://marketplace.aviationweek.com/suppliers/ellwood-quality-steels-company/products/eqs-steps-forward-invests-new-vacuum-induction-melting-furnace-vim/>
9. **Inputs (suppliers to the makers)**: High-purity silicon nitride powder (material; constrained: unknown); Molybdenum, vanadium, chromium and nickel alloying elements (raw_material; constrained: no; terminal: Commodity metals.)
10. **Expansion equipment**: Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) (equipment; constrained: unknown); Hot isostatic presses and gas-pressure sintering furnaces for ceramics (equipment; constrained: unknown)

### L3 Aerospace carbon fibre and epoxy prepreg (`carbon-fibre-prepreg`)

Claims by class: hypothesis 13 | priority high

1. **Product**: Intermediate-modulus PAN carbon fibre (for example 12K and 24K tow, 5-6 GPa tensile, 280-300 GPa modulus class) and toughened epoxy prepreg or resin-transfer-moulding resin to OEM specifications (GE/CFM and Safran material specs); also high-strength T800/T1100-type fibre for airframe use.
2. **Demand growth to 2030**: Hexcel Commercial Aerospace sales up 19.3% year on year in Q3 2026 and 9-month sales up 7.9% total; Hexcel expects production-rate increases in 2027. No verified tonnage figure for 2030 found. (Hexcel 10-Q for Q3 2026 gives verified current growth (a fact, not a 2030 forecast). A web snippet says Hexcel will restart a further carbon-fibre line in Salt Lake City for 2027 rates. Global carbon-fibre demand of 224,510 t in 2025 is from an industry report snippet and was not opened.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526427907/hxl-20260930.htm>
3. **Makers**: 10 makers: 2 keep, 4 keep_flagged, 4 not_checked; listed: Hexcel Corporation (NYSE:HXL), Toray Industries (TSE:3402), Teijin Limited (Toho Tenax) (TSE:3401), Mitsubishi Chemical Group (Grafil, Mitsubishi Chemical Carbon Fiber and Composites) (TSE:4188), Syensqo (ex-Solvay Cytec composite materials) (Euronext Brussels:SYENS), Park Aerospace Corp. (NYSE:PKE)
4. [note kept private]
5. [note kept private]
6. **Qualification and lead times**: Fibre and resin must be qualified against the engine maker's material specification and typically the NCAMP/airframe databases for flight-critical use; a change of fibre or prepreg means re-testing coupons, sub-components and engine blade/case tests. Albany International (blade/case weaver for LEAP) states customers may mandate suppliers and alternatives face qualification that may preclude or delay use.; lead time Multi-year (typically 2-5 years for a new fibre/resin on an engine programme; hypothesis). Restarting an idled fibre line: months plus hiring. [hypothesis] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
7. **Substitutes**: Thermoplastic composites or titanium/aluminium-lithium fan blades: Titanium fan blades are the old design (heavier, used on GEnx-2B/GE9X competitors such as Trent); changing an in-service engine is infeasible, new designs possible but costly. [hypothesis]; Different qualified fibre/prepreg source (Toray, Teijin, Mitsubishi Chemical, Syensqo): Possible only after requalification; on running programmes effectively single-source. [hypothesis]; Chinese fibre (CNBM, Zhongfu Shenying, Jilin Chemical Fibre): Capacity large (China about 52% of global capacity per a snippet) but not aerospace-engine qualified in the West; low feasibility for engine parts. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: PAN precursor fibre and acrylonitrile (from propylene and ammonia) (chemical; constrained: unknown); Aerospace epoxy resins, toughening agents and curing agents (chemical; constrained: unknown); Propylene and ammonia (raw_material; constrained: no; terminal: Commodity chemical feedstock)
10. **Expansion equipment**: Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines (equipment; constrained: unknown)

### L3 Ceramic cores and investment shell systems for blade casting (`ceramic-cores-aero`)

Claims by class: verified 1, hypothesis 9, unknown 1 | priority high

1. **Product**: Injection-moulded (or increasingly 3D-printed) silica, alumina, silica-zircon or alumina-based ceramic cores with micron-level dimensional tolerance and controlled porosity and leachability, plus the multi-layer investment shell system (colloidal silica or ethyl-silicate binder, fused silica, zircon and alumina flours, stucco, wax and pattern materials) used to cast equiaxed, directionally solidified and single-crystal nickel blades and vanes. Spec is customer- and part-specific and set by the engine OEM's process specifications.
2. **Demand growth to 2030**: Roughly 30% growth in advanced airfoil (blade and vane) demand through 2030, as reported in trade press; core demand tracks blade and vane casting volume, plus IGT blades. No core-specific forecast found. (Press report of GE Aerospace's CPP acquisition citing roughly 30% airfoil demand growth to 2030; search snippet only, not opened. Core volume per blade is roughly one-to-one with castings, so the airfoil growth rate is used as a proxy (inference).) [hypothesis] <https://leehamnews.com/2026/09/09/ge-aerospace-moves-to-secure-critical-engine-casting-capacity/>
3. [note kept private]
4. **Capacity**: Unknown. No public global or per-maker core capacity found; most capacity is captive inside casters. (No SEC disclosure from any buyer or maker of core volumes; vendor sites do not give capacity.) [unknown]
5. **Capacity expansions**: Howmet Aerospace; Ceramic core capacity at Whitehall, Michigan casting plant and ceramic cores plant expansion at Morristown, Tennessee; adds unknown; capex unknown; Whitehall completed per trade summary; Morristown started Q2 2025; under_construction [hypothesis] <https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; GE Aerospace; Acquisition of Consolidated Precision Products (casting supplier, including captive core operations) to secure casting capacity; adds unknown; capex unknown; announced Sept 2026; announced [hypothesis] <https://www.turbomachinerymag.com/view/ge-aerospace-cpp-acquisition-spacex-turbine-blade-foundry>; SpaceX; Planned Bastrop foundry for large gas-turbine blades and vanes (would need core capability in-house); adds unknown; capex unknown; 2026 plan; announced [hypothesis] <https://www.turbomachinerymag.com/view/ge-aerospace-cpp-acquisition-spacex-turbine-blade-foundry>
6. [note kept private]
7. **Substitutes**: 3D-printed (stereolithography/DLP) ceramic cores, e.g. Lithoz-type printers and Chinese research lines; also hybrid additive plus hot-press injection: Rapidly maturing for prototypes and complex geometries; anisotropy and yield still limit scale production (2026 Chinese aviation-materials review). Still needs the same ceramic powders and firing, so it relaxes tooling lead times more than material constraints. [hypothesis]; Refractory-metal (molybdenum/platinum) cores and integral-core (core-less) or additive-metal blade routes: Niche, used for thin trailing edges; not a volume substitute for SX blade cores. [hypothesis]; Shell-system alternatives such as ethyl silicate versus colloidal silica binders, alumina versus zircon flours: Available but each change triggers requalification; they shift the supplier mix without removing the need for cores. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Indirect: investment casting of airfoils is the acknowledged bottleneck for jet and gas turbine engines. GE Aerospace moved (Sept 2026) to acquire CPP; Howmet expanded ceramic core capacity at Whitehall MI (completed April 2025/2026 per trade summary) and Morristown TN (started Q2 2025). No source found describes a standalone ceramic core shortage or price rise. (2026-09) [hypothesis] <https://www.industrialinfo.com/news/article/howmet-adds-capacity-as-gas-turbine-demand-skyrockets--364394>; Shortage: SEC full-text search for 'ceramic core(s)' with buy/make cues across 10-K, 20-F, 40-F, 10-Q for 3 years returned zero filings, i.e. no US-listed filer discloses cores as a purchased sole-source input. (2026-12-11) [verified] <https://www.sec.gov/cgi-bin/srch-edgar>
9. **Inputs (suppliers to the makers)**: Calcined zircon flour and sand for shells and cores (material; constrained: unknown); Fused silica, cristobalite and alumina flours and grains (material; constrained: unknown); Colloidal silica and ethyl silicate shell binders (chemical; constrained: no); Investment casting waxes and core binders (chemical; constrained: no)
10. **Expansion equipment**: Precision ceramic core injection dies, presses and firing/leach equipment (equipment; constrained: unknown); Ceramic stereolithography and additive core printers (equipment; constrained: unknown); CT and optical inspection of cores and castings (equipment; constrained: unknown)

### L3 High-purity graphite heaters, insulation and tooling for CVI furnaces (`high-purity-graphite-hot-zones`)

Claims by class: hypothesis 6, unknown 2 | priority medium

1. **Product**: Isostatic (isotropic) or extruded fine-grain graphite, purified to low ash (clean-process grades are typically under 20 ppm), machined into heating elements, heat shields, furnace fixtures and part-holding tooling. Graphite or carbon-fibre felt (soft or rigid) as insulation. Carbon/carbon composite for load-bearing fixtures. Some grades are SiC coated.
2. [note kept private]
3. [note kept private]
4. **Capacity**: Unknown. No maker capacity figures were found in primary sources. (SEC full-text search returned no maker filings. The web search returned only aggregator reports.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Ash and metal impurity limits, density, grain size and thermal expansion set by the furnace builder and CMC producer. Hot-zone changes are controlled inside the CMC process qualification, so a new graphite grade requires furnace run requalification (hypothesis).; lead time Hypothesis: fine-grain graphite blocks take months because of pressing and graphitisation. An unsourced snippet claimed 18 months for the semiconductor grades. [hypothesis]
7. **Substitutes**: Carbon/carbon composite heaters and fixtures (in place of monolithic graphite): Feasible and already used for fixtures. It costs more and needs the same carbon makers. [hypothesis]; Refractory metal hot zones (molybdenum, tungsten) or SiC and MoSi2 heaters: Poor for chlorosilane CVI, because the gas corrodes the metals. Graphite is the standard in this chemistry. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price evidence found for aero CMC graphite. A search snippet attributed semiconductor graphite destocking to SGL Carbon, which points to loose supply rather than shortage. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>
9. **Inputs (suppliers to the makers)**: Petroleum and pitch coke, binder pitch (raw_material; constrained: unknown; terminal: Raw material)
10. **Expansion equipment**: Cold isostatic presses and Acheson or LWG graphitisation furnaces (equipment; constrained: unknown); Halogen purification furnaces (equipment; constrained: unknown)

### L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile) (`pan-acrylonitrile-precursor`)

Claims by class: hypothesis 3, unknown 1 | priority medium

1. **Product**: Aerospace-grade PAN copolymer fibre tow (small tow 3K-24K), very low defects and metal contamination, tuned to each fibre maker's own oxidation and carbonisation line.
2. **Demand growth to 2030**: Not found for aerospace-grade PAN; follows carbon fibre demand (No primary source with a 2030 figure obtained) [unknown]
3. [note kept private]
4. **Capacity**: Unknown for aerospace grade. A search snippet suggests global PAN precursor capacity of about 450,000 t in 2025 with China above half; unverified. [hypothesis]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Precursor is qualified inside the carbon-fibre grade under the engine maker's material specification; changes need requalification. [hypothesis]
7. **Substitutes**: Pitch-based or rayon-based carbon fibre precursors: Not feasible for structural aerospace fibre; PAN dominates. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Acrylonitrile monomer (from propylene and ammonia) (chemical; constrained: no; terminal: yes)
10. **Expansion equipment**: unknown [unknown]
- Import warning: pan-acrylonitrile-precursor.substitutes[0]: no class; treated as hypothesis

### L3 Powder-metal superalloy (gas-atomized nickel powder for disks) (`pm-superalloy-powder`)

Claims by class: verified 1, management_projection 1, hypothesis 8, unknown 1 | priority high

1. **Product**: Argon- or vacuum-gas-atomized (VIGA or EIGA) or plasma-rotating-electrode nickel-base superalloy powder for disk alloys (for example Rene 88DT, Rene 104/ME3, Rene 95, IN100, Alloy 10, LSHR, N18, RR1000, Udimet 720 type), sieved to roughly -270 mesh (about 53 micron) or finer, with very low oxygen and ceramic-inclusion limits, delivered in sealed containers with full lot traceability for HIP/extrusion and isothermal forging. (Grades and size cuts are from industry knowledge: hypothesis.)
2. **Demand growth to 2030**: Unknown in tonnes. ATI states strong growth is expected in powder metal alloys for jet engine disks, with more isothermal forging and additive manufacturing; ATI is investing about $70 million to expand nickel-superalloy powder output. Narrative only, no quantified 2030 powder tonnage found. (ATI 10-K FY2025 says strong growth expected in powder metal alloys; $70M expansion figure comes from a web-search result (metal-am/newequipment) that I could not open. Engine build rates (LEAP, GE9X, GTF recovery) drive disk demand, but no powder tonnage forecast was found.) [management_projection] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
3. [note kept private]
4. **Capacity**: Unknown. No verified world or per-maker annual tonnage for engine-grade disk powder was found. ATI's Oakdale PA powder plant is reported as running near capacity (snippet). (Producers do not publish disk-grade powder capacity; add-ons are small relative to bulk metal markets (hundreds to low thousands of tonnes per year is my rough guess, hypothesis).) [unknown] <https://www.newequipment.com/plant-operations/article/21923173/ati-expanding-nibased-superalloy-capacity>
5. **Capacity expansions**: ATI Inc (NYSE:ATI); Nickel-based superalloy powder capacity expansion for jet engine forgings and additive; Oakdale PA powder plant near capacity; adds unknown; capex about $70 million (snippet); announced years before 2026 (exact date not confirmed); unknown [hypothesis] <https://www.newequipment.com/plant-operations/article/21923173/ati-expanding-nibased-superalloy-capacity>; Powder Alloy Corporation (private, Loveland OH); New vacuum induction melting furnace and upgraded atomisation to scale GRX-810 (NASA oxide-dispersion-strengthened alloy) and GRCop-42 powder; adds unknown; described as significantly increased melt capacity; capex unknown; announced December 2025; announced [hypothesis] <https://www.metal-am.com/powder-alloy-corporation-scales-production-for-grx-810-and-grcop-42-with-vim-and-atomisation-upgrades/>; Amaero (ASX:3DA); Third EIGA atomiser; about 480 t/yr titanium and 200 t/yr refractory powder (mostly not nickel superalloy disk powder); adds see what; capex unknown; 2025; announced [hypothesis] <https://www.metal-am.com/?p=116962>
6. **Qualification and lead times**: Disk makers (GE, Safran, Rolls-Royce, Pratt & Whitney, Honeywell) qualify powder source, atomizer, alloy chemistry, size cut, cleanliness (inclusion counts by sampling and fatigue testing of consolidated material) and process lock-down; changing atomizer or site typically needs re-qualification through spin-pit and fatigue testing. Typical timeline 2 to 5 years (hypothesis, industry knowledge). Life-limited-part rules (FAA/EASA) mean the powder lot is traced to the finished disk.; lead time Hypothesis: 2-5 years to qualify a new powder source for a specific engine program; atomizer lead time roughly 12-24 months. [hypothesis] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000030/a2026-10x208xkerexhibit99.htm>
7. **Substitutes**: Cast-and-wrought superalloy disks (Inconel 718, Waspaloy, Udimet 720 via VIM-VAR-ESR ingot and forging): Works for cooler locations (compressor rear, some LPT) and is cheaper, but cannot reach the temperature and strength of powder disks at HPT; not a drop-in for current HPT disks. Hypothesis. [hypothesis]; Spray-forming / Osprey process or dual-alloy and dual-microstructure disks from powder: Spray-forming is a niche; dual-property disks still need powder. Hypothesis. [hypothesis]; Additive-manufactured disk preforms from powder: Still needs the same powder (and often finer cuts); not a substitute, a competing use of qualified powder. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Powder-metal contamination ('rare condition') forced accelerated removals and inspection of a large share of the Pratt & Whitney PW1100G-JM GTF fleet; RTX still cites it as a risk in Oct 2026. (2026-10-20) [verified] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000030/a2026-10x208xkerexhibit99.htm>; Shortage: ATI Oakdale powder plant reported near capacity (tightness signal, not a documented shortage). (unknown) [hypothesis] <https://www.newequipment.com/plant-operations/article/21923173/ati-expanding-nibased-superalloy-capacity>
9. **Inputs (suppliers to the makers)**: VIM remelt feedstock and master alloy for atomization (material; constrained: yes); Nickel, cobalt, chromium, tantalum, tungsten, molybdenum, niobium, titanium, aluminium (disk alloy elements) (raw_material; constrained: yes; terminal: Mined and refined metals; covered in separate node.); High-purity argon (and helium) atomizing gas (chemical; constrained: no; terminal: Commodity industrial gas.)
10. **Expansion equipment**: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder (equipment; constrained: unknown); Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers (equipment; constrained: yes); Powder sieving, classification and inclusion-detection (clean-room handling, X-ray, electron-beam sampling) (equipment; constrained: unknown); Isothermal forging presses (downstream user of powder billet) (equipment; constrained: yes)

### L3 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface (`sic-fibre`)

Claims by class: hypothesis 12 | priority high

1. **Product**: Continuous near-stoichiometric SiC multifilament yarn (Hi-Nicalon Type S class, roughly 500 filaments per tow, about 12 micron filament, low oxygen, creep-resistant above 1300 C), with a CVD boron nitride (or Si-doped BN) interface coating of a few hundred nanometres, supplied as tow, woven cloth or unidirectional tape for SiC/SiC.
2. **Demand growth to 2030**: Unknown in tonnes. Direction strongly up: CMC content is rising across LEAP, GE9X and military engines, and GE's 10-K says its past and ongoing CMC investments apply across narrowbody and widebody engines. (No published fibre tonnage forecast found. GE 10-K confirms CMC is a continuing investment area; the volume inference comes from LEAP ramp, which is not a stated fibre number.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm>
3. **Makers**: 7 makers: 3 keep_flagged, 4 not_checked; listed: Nippon Carbon Co., Ltd. (TSE:5302), GE Aerospace (Advanced Silicon Carbide Fiber, Huntsville) (NYSE:GE), UBE Corporation (TSE:4208)
4. **Capacity**: Not publicly stated for fibre alone. GE's 2016-era plan: Huntsville CMC operation (fibre plant plus tape plant) to produce up to 20 metric tons per year of CMC material, over 200M USD invested. NGS Toyama capacity is only in old (2014-2018) trade figures that could not be re-verified. (20 t per year figure is from a GE blog describing the 2016 plan, seen only as a search snippet. Current fibre output unknown.) [hypothesis] <https://blog.geaerospace.com/manufacturing/ge-aviation-building-u-s-blueprint-to-industrialize-cmcs/>
5. **Capacity expansions**: GE Aerospace; Huntsville, Alabama SiC fibre factory plus CMC tape factory, over 200M USD, 100 acres; fibre plant commissioning targeted spring 2019; adds up to 20 t per year of CMC material; capex over 200M USD; groundbreaking 2016; fibre commissioning targeted 2019 (later expansions not found); completed [hypothesis] <https://blog.geaerospace.com/manufacturing/ge-aviation-building-u-s-blueprint-to-industrialize-cmcs/>; General Atomics; Onshoring of silicon carbide fibre production for nuclear (not aerospace); announced 2025-12-18; announced [hypothesis] <https://www.ga.com/ga-onshores-critical-silicon-carbide-technology-to-help-power-americas-nuclear-future>; Free Form Fibers; 25M USD financing round to scale laser-CVD ceramic fibre production, Saratoga Springs NY; 2025; announced [hypothesis] <https://compositesworld.com/news/free-form-fibers-25-million-financing-round-scales-up-composites-production>
6. **Qualification and lead times**: Fibre lot must meet engine-maker material specs (oxygen content, tensile strength, creep, diameter, tow uniformity), then be qualified together with the BN coating, matrix process and part design through coupon, element, rig and engine tests plus FAA certification of the engine. Switching fibre source means requalifying the whole CMC part.; lead time Years (hypothesis: 5-10 years from new fibre to certified engine part; GE's CMC programme ran from the 1990s to LEAP entry in 2016). [hypothesis] <https://www.geaerospace.com/news/press-releases/other-news-information/ge-aviation-build-unique-materials-factories>
7. **Substitutes**: Ube Tyranno SiC fibre (Si-Ti-C-O or Zr-containing grades) in place of Hi-Nicalon: Possible in principle but needs full requalification; not publicly confirmed in a GE engine. [hypothesis]; Free Form Fibers laser-CVD SiC fibre and General Atomics SiC fibre (the latter aimed at nuclear cladding): Early commercial stage; no aerospace qualification found; 25M USD financing for Free Form Fibers was reported. [hypothesis]; Oxide-oxide CMC (alumina fibre) and metal alloys with more cooling air: Oxide CMCs are limited to lower temperatures (exhaust and cooler parts) so they cannot replace SiC/SiC in the hot gas path; nickel superalloys cost fuel efficiency. [hypothesis]; Carbon-carbon or SCS-6 monofilament SiC (Specialty Materials): Large-diameter monofilament is not suited to thin shrouds and combustor liners; niche. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No stated fibre shortage found in SEC filings or search. GE and Safran vertically integrated into fibre (Huntsville) in 2016-2019 specifically because of single-source risk. (2016) [hypothesis] <https://www.geaerospace.com/news/press-releases/other-news-information/ge-aviation-build-unique-materials-factories>; Pricing: Hi-Nicalon price and margins not published; sole-source structure implies strong pricing power but no price evidence found. (2026-12-11) [hypothesis] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm>
9. **Inputs (suppliers to the makers)**: Polycarbosilane preceramic polymer and chlorosilane feedstock (chemical; constrained: yes); Boron halide (BCl3) and ammonia precursors for BN interface (chemical; constrained: no; terminal: Commodity specialty gases); Methyltrichlorosilane (MTS) for SiC matrix (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Electron-beam curing and inert high-temperature firing lines for fibre (equipment; constrained: yes); CVI/CVD furnaces for CMC and fibre coating (equipment; constrained: unknown); High-purity graphite hot zones and fibre-firing furnaces (component; constrained: unknown)

### L3 Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre (`sic-fibre-precursor-polycarbosilane`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Polycarbosilane (and polytitanocarbosilane / polyaluminocarbosilane variants) with controlled molecular weight (about 1,000-3,000 Da), low oxygen, spinnable melt; made from high-purity dimethyldichlorosilane / polydimethylsilane. Form: solid resin or flake, shipped under inert gas. Grade specs are proprietary to the fibre makers (Nicalon, Hi-Nicalon, Hi-Nicalon Type S, Tyranno).
2. **Demand growth to 2030**: Unknown for PCS itself; moves with SiC fibre/CMC. GE has talked of multi-fold CMC output growth for LEAP and GE9X. Not quantified here. (No primary figure found for PCS tonnage; derived demand from SiC fibre. A market report (marketpublishers) exists but was not opened.) [unknown] <https://marketpublishers.com/report/chemicals_petrochemicals/other-chemicals-products/global-polycarbosilanes-market-2024-by-manufacturers-regions-type-n-application-forecast-to-2030.html>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Nippon Carbon Co., Ltd. (TSE:5302), UBE Corporation (UBE Industries) (TSE:4208)
4. **Capacity**: Unknown. Fibre makers' in-house PCS capacity is not disclosed; it scales with SiC fibre output (tens to low hundreds of tonnes per year of fibre worldwide, hypothesis). (No disclosure found.) [unknown]
5. **Capacity expansions**: NGS Advanced Fibers (Nippon Carbon / GE / Safran JV); SiC fibre expansion in Toyama, Japan, which implies in-house PCS growth; PCS volume not stated; unknown [hypothesis] <https://www.ornl.gov/publication/silicon-carbide-fiber-manufacturing-cost-and-technology>
6. **Qualification and lead times**: Because PCS sets fibre properties, it is qualified only inside the fibre qualification: fibre lot acceptance by GE/Safran/Rolls-Royce, then CMC part qualification to FAA/EASA certification. A new PCS source effectively means requalifying the fibre (multi-year, hypothesis). Merchant PCS is not used for engine-grade fibre in known supply.; lead time Years (hypothesis) [hypothesis]
7. **Substitutes**: Other SiC-fibre routes not needing PCS: CVD SiC monofilament (Specialty Materials/3M, SCS-Ultra), or polysilazane-based precursors: Different product; monofilament is not a drop-in for woven tow CMC. Low feasibility short term. [hypothesis]; Oxide/oxide CMC (alumina fibre) for cooler parts: Works for some structures, not for 1300C+ turbine parts. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Dimethyldichlorosilane and chlorosilane feedstock (chemical; constrained: no); Sodium metal (Wurtz coupling) and inert solvents (raw_material; constrained: no; terminal: Commodity raw material)
10. **Expansion equipment**: High-pressure/inert autoclave reactors for PCS rearrangement (equipment; constrained: unknown)

### L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) (`superalloy-melt-stock`)

Claims by class: verified 3, management_projection 2, hypothesis 9, unknown 1 | priority high

1. **Product**: Vacuum-induction-melted (VIM) nickel-base superalloy in remelt-bar or ingot form to AMS and OEM specifications (GE B50TF, Rolls-Royce, Pratt & Whitney equivalents). Includes equiaxed, DS and single-crystal casting grades (Rene N5/N6, CMSX-4, CMSX-10, PWA 1484) at tight trace-element limits (sulphur, oxygen, nitrogen, tramp elements). Also VIM+VAR or VIM+ESR+VAR cast-and-wrought billet for disk forgings (Inconel 718, Waspaloy), and master alloy for powder.
2. **Demand growth to 2030**: Not found as a single global figure. Management says demand outruns capacity: ATI is adding a 5th VIM furnace (+~9,000 t/yr, 8-10% of its capacity, +25% of its VIM fleet) and Carpenter is adding about 9,000 t of high-purity melt capacity. Argus reports jet engines drive nickel-based superalloy demand to 2030. (Capacity additions of the two largest independent melters are used as a proxy for expected demand growth. A search snippet quotes ATI management on a ~25% VIM fleet increase. No filing figure for market tonnes was found.) [hypothesis] <https://www.metalnomist.com/2026/04/ati-nickel-superalloy-capacity.html>
3. [note kept private]
4. [note kept private]
5. **Capacity expansions**: ATI; 5th VIM furnace at Bakers South, Monroe NC; adds ~9,000 t/yr (8-10% of capacity; about +25% VIM fleet per management); capex not found; start-up 2H 2027; under_construction [hypothesis] <https://www.metalnomist.com/2026/04/ati-nickel-superalloy-capacity.html>; Carpenter Technology; Brownfield Athens AL: new VIM furnace plus remelt capacity (high-purity); adds ~9,000 t; capex project ~$400M; fiscal 2026 capex revised to $260M (summaries); commissioning early fiscal 2028; qualifications to ~2030; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm>; DPC Holdings (Doncasters); Greenfield superalloy production plant, Auburn AL; adds not found; capex about $50M (index and press); under construction as of Q3 2026; under_construction [hypothesis] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; Universal Stainless (now Aperam); New VAR furnace and 18-ton VIM crucible at North Jackson, remelt expansion completed 2023; adds not stated; capex not stated; 2021-2023; completed [verified] <https://www.sec.gov/Archives/edgar/data/931584/000143774924010032/usap20231231c_10k.htm>
6. [note kept private]
7. **Substitutes**: Recycled revert (returned scrap from foundry runners and failed castings) re-melted into new stock: Already used heavily; limited by chemistry control and OEM revert-content limits, not a true substitute for virgin melt. [hypothesis]; Powder-metal route (atomised powder for printed or HIP parts): Needs VIM master alloy as input anyway, so it does not remove the bottleneck. [hypothesis]; Ceramic matrix composites in the hottest parts: Reduces superalloy per engine for shrouds and some vanes but not blades; slow ramp. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Rhenium (metal pellets, ammonium perrhenate) (raw_material; constrained: yes; terminal: By-product of mined ore); Hafnium (raw_material; constrained: yes; terminal: By-product of zirconium refining); Superalloy revert and scrap (returned foundry scrap, machining turnings) (raw_material; constrained: unknown); Cobalt, tantalum, tungsten and Class 1 nickel (superalloy grade) (raw_material; constrained: unknown; terminal: Mined metals); VIM crucible and ceramic refractory liners (material; constrained: unknown)
10. **Expansion equipment**: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces (equipment; constrained: yes)

### L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten (`sx-alloy-elements`)

Claims by class: verified 4, hypothesis 13 | priority high

1. **Product**: Vacuum-melt-grade metals: nickel class 1 (pellet/briquette/rounds, 99.8%+), cobalt metal (cathode/rounds, 99.8%+), rhenium metal pellets or powder 99.99% (made from ammonium perrhenate), hafnium metal (low-zirconium alloy grade, crystal bar or sponge), tantalum metal or Ta-Nb pellets (vacuum grade), vacuum-grade chromium, tungsten metal powder or pellets. Alloy-specific purity and tramp-element limits are set by GE, RTX, Safran and PCC/Howmet specifications (not public).
2. **Demand growth to 2030**: Unknown in tonnes. Directionally strong: rhenium (about 70% of use is superalloys per a Jaguar Uranium 10-K statement), hafnium demand rising from turbines, nuclear and chip precursors; cobalt demand is mostly batteries. (Jaguar Uranium 10-K says rhenium in superalloys is 70% of world production (quoted from a secondary source). Argus (2026) ties hafnium demand to turbine orders and Japan/Korea nuclear purchases. No quantified 2030 forecast found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2039273/000121390026035549/ea0283433-10k_jaguar.htm>
3. [note kept private]
4. **Capacity**: Rhenium: world primary output a few tens of tonnes per year (my recollection roughly 60 t; Molymet nameplate about 40 t/yr per the index). Hafnium: pure output about 70-75 t/yr in four countries (France, US, China, Russia). Cobalt: DRC export quota capped at 96,600 t for 2026 and 2027, about half of 2024 exports. (Web search snippets (SMM, S&P, Argus) and the existing gas-turbines chain entry for Molymet; no primary source opened.) [hypothesis] <https://news.metal.com/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
5. **Capacity expansions**: Centerra Gold (Langeloth, PA); Langeloth facility has the ability to produce and sell ammonium perrhenate and rhenium metal pellets recovered as by-products of molybdenum disulfide processing (ability stated, no expansion capex found); unknown [verified] <https://www.sec.gov/Archives/edgar/data/1854640/000110465726033394/tm261243d1_ex99-1.htm>; DRC (ARECOMS); Cobalt export quotas 2026-27 (policy, not capacity); announced [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/112426-drc-cobalt-export-ban-may-lift-prices-but-tests-long-term-market-stability>
6. **Qualification and lead times**: Each OEM (GE Aerospace, RTX Pratt & Whitney, Rolls-Royce, Safran) approves specific alloy chemistries and approved melt sources. Master-alloy and revert suppliers need approved-source status. Changing the raw-material source usually needs lot testing, not full re-qualification, but changing recycled content or melter is slow.; lead time Hypothesis: new melt source approval 1-3 years; rhenium and hafnium are bought on annual or multi-year contracts, spot lead times in weeks to months in tight markets. [hypothesis]
7. **Substitutes**: Lower-rhenium or rhenium-free single-crystal alloys (1st/2nd generation, e.g. CMSX-7/PWA 1484-type have 0-3% Re): Possible on new designs but costs 25-50 C of temperature capability; existing GE90/CFM engines are certified on specific alloys, so substitution is not quick [hypothesis]; Ruthenium or other platinum-group additions: Used in 4th gen alloys alongside Re, not a cheaper replacement [hypothesis]; Recycling of blade scrap and revert (rhenium recovered from used blades): Significant in practice and growing; Molymet reportedly has recycling MOU with Maritime House [hypothesis]; Ceramic matrix composites in the hot section (cmc-components node) reduce metal blade count: Real but slow; GE9X and LEAP already use CMC shrouds [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Rhenium metal pellet price averaged an estimated $2,600/kg in 2025, up 90% from 2024; US relies on imports for much of its supply (2026-02) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>; Shortage: Ammonium rhenate in short supply with prices rising in early 2026; Chinese buying absorbed supply (2026-02) [hypothesis] <https://news.metal.com/newscontent/103769111-Rhenium-Market-in-Early-February-Cooling-Trading-Amid-Rising-Prices-Sustained-Supply-Demand-Game-Ahead>; Shortage: Overseas hafnium price about $13,115/kg by April 2026, cumulative rise above 1,400% since 2022; China export licensing constricts one of four supply sources; US 80% tariff concerns (2026-04) [hypothesis] <https://news.metal.com/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>; Shortage: DRC cobalt hydroxide CIF China up 69.9% to $54,674/t on 9 Dec (year not confirmed, likely 2025) after export ban then quotas (2026) [hypothesis] <https://www.spglobal.com/energy/en/news-research/latest-news/metals/112426-drc-cobalt-export-ban-may-lift-prices-but-tests-long-term-market-stability>; Shortage: RTX states it is largely dependent on foreign sources for cobalt, tantalum, chromium, rhenium, nickel and titanium (2026-02-06) [verified] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000006/rtx-20251231.htm>; Shortage: Berkshire/PCC: nickel, titanium, cobalt, tantalum, hafnium, vanadium, rhenium and molybdenum are found in only a few parts of the world (2026-03-02) [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm>; Shortage: GE Vernova relies on a single or few suppliers for cobalt and hafnium among others (2025-02-06) [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681025000011/gev-20241231.htm>; Pricing: Producers of by-product rhenium and hafnium have price power: rhenium +90% in 2025, hafnium multi-fold since 2022 (secondary sources) (2026-02) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>
9. **Inputs (suppliers to the makers)**: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) (process; constrained: yes); Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) (process; constrained: yes); Cobalt (superalloy grade) (raw_material; constrained: yes; terminal: Mined/refined metal); Tantalum metal (superalloy grade) (raw_material; constrained: unknown; terminal: Mined concentrate and refining); Tungsten (APT, metal powder) (raw_material; constrained: yes; terminal: Mined concentrate); Nickel class 1 (pellet, briquette, rounds) (raw_material; constrained: no; terminal: Mined and refined metal); Vacuum-grade chromium metal (raw_material; constrained: unknown; terminal: Commodity metal)
10. **Expansion equipment**: Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners (equipment; constrained: unknown)

### L3 Thermal barrier, bond and environmental barrier coatings (`tbc-bond-coatings-aero`)

Claims by class: verified 3, management_projection 1, hypothesis 9, unknown 2 | priority high

1. **Product**: (a) TBC: 6-8 wt% yttria-stabilised zirconia ceramic, deposited by EB-PVD (columnar) or atmospheric/air plasma spray (lamellar), on (b) bond coats: MCrAlY (NiCoCrAlY) overlay powder applied by LPPS/HVOF/APS, or platinum-modified diffusion aluminide applied by electroplate plus pack/vapour aluminising; (c) EBC for CMC: silicon bond coat plus rare-earth silicate (Yb2Si2O7/Yb2SiO5 or Y-silicates, sometimes with HfO2 or BSAS-type layers) applied by plasma spray or CVD. Engine-OEM specifications and Nadcap-accredited processing.
2. **Demand growth to 2030**: Not found as a stated figure. Direction: coated-part volume follows engine build rates (LEAP ramp, GE9X ramp, GE90 and CF6-80 aftermarket shop visits) plus rapid growth of CMC parts (EBC) in LEAP, GE9X and the military and power-turbine programmes. Aeroderivative and industrial gas turbine demand for data centres adds coated-blade demand from the same powder and coating shops. (No primary source with a coating volume or tonnage forecast was retrieved. Third-party report snippets of market size exist but could not be opened or verified.) [unknown] <https://www.sec.gov/Archives/edgar/data/40545/000004054526000008/ge-20251231.htm>
3. [note kept private]
4. **Capacity**: Unknown. No total or per-maker coating capacity (parts per year, tonnes of powder) found. Most capacity is captive inside OEMs and casters. (Not disclosed in sources searched.) [unknown] <https://www.oerlikon.com/metco/en/media-resources/press-releases/oerlikon-establishes-advanced-coating-technology-center-elevating-aerospace-and-gas-turbine-industries/>
5. **Capacity expansions**: Oerlikon (Metco); Production centre for thermal spray systems and coating services at Campus Reichhold, Aargau, Switzerland, with aerospace turbine test rig; coating technology centre combining thermal spray and PVD; adds not found; capex not found; 2025 announcement; completion date not found; announced [hypothesis] <https://www.oerlikon.com/metco/en/media-resources/press-releases/oerlikon-establishes-advanced-coating-technology-center-elevating-aerospace-and-gas-turbine-industries/>; Oerlikon Metco / ATL Turbine Services; Surface Two thermal spray platform launched July 2025; ATL Turbine Services bought it (Oct-Nov 2025) to expand thermal spray capability for turbine repair; adds not found; capex not found; Jul-Nov 2025; completed [hypothesis] <https://ngw-live.oerlikon.com/ecoma/files/20251105_NewsRelease_ATL_Oerlikon_Metco_Final.pdf?download=1>; ReElement Technologies / USA Rare Earth (yttrium feed, upstream); Planned yttrium oxide supply (~200 t/yr ReElement from Dec 2026; USAR yttrium metal Apr 2026), already recorded in the gas-turbines chain; adds ~200 t/yr Y oxide (as recorded in gas-turbines chain, unverified here); capex not found; 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000038/usar-20260331.htm>
6. **Qualification and lead times**: Coating processes are specified by the engine OEM (GE, Safran, RR, P&W) for each part number, plus Nadcap accreditation for thermal spray, PVD and diffusion coating. A new coater or new powder source needs OEM process approval and part-level testing (thermal cycling, oxidation, engine-representative rig tests), and for EBC on CMC, steam-recession rig tests. New yttria or powder sources must be re-qualified, which is why customers have been testing yttrium-free or reduced-yttrium alternatives only slowly.; lead time Typically multi-year for a new process or new source (hypothesis, from industry knowledge; search snippet said new-entrant certification takes years). Equipment lead time for EB-PVD coaters and thermal spray cells not found. [hypothesis] <https://www.oerlikon.com/metco/en/media-resources/press-releases/oerlikon-metco-coatings-ltd-strengthens-aerospace-offerings-with-nadcap-accreditation/>
7. **Substitutes**: Magnesia- or calcia-stabilised zirconia instead of yttria-stabilised zirconia: Being tested by coating suppliers per Reuters-sourced reporting during the 2025-26 yttrium shortage; lower phase stability at high temperature, so not a drop-in for blade TBCs and needs requalification. [hypothesis]; Other rare-earth zirconates or gadolinium-zirconate TBCs (lower thermal conductivity, CMAS resistant): Used or developed for advanced engines but also rely on rare earths and are not yet standard for GE90/CF6. [hypothesis]; Uncoated or cooled-only parts; CMC without EBC: Not feasible for CMC: SiC recedes in steam, so EBC is mandatory. For metal blades, removing TBC means lower turbine temperature and fuel burn penalty. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China's April 2025 licensing of yttrium and later expansions (Oct 2025 added ytterbium among five more rare earths) restrict supply of the materials in TBC and EBC; US yttrium imports from China fell from 333 t in the eight months before controls to 17 t in the eight months after, per Reuters-sourced reporting. (2026-02/09) [hypothesis] <https://www.miningweekly.com/article/how-obscure-yttrium-became-a-global-flashpoint---reuters-column-2026-09-14>; Shortage: Executives at two North American coating buyers told Reuters they had temporarily paused production for lack of yttrium; coating suppliers are rationing; some testing Mg/Ca-stabilised zirconia. Prices reported up sharply (one figure 60% / far higher, unreliable). (2026-02-26) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-02-26/rare-earth-shortages-worsen-us-aerospace-chips-despite-trade-truce>; Shortage: SEC filings confirm China's controls cover yttrium and ytterbium and are in force. (2026-03-12) [verified] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm>; Shortage: A yttrium user in another industry (MKS) reports the April 2025 yttrium restriction affects its products, corroborating that yttrium supply is tight across industries competing with coatings. (2026-02-24) [verified] <https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm>; Shortage: USA Rare Earth states yttrium is a key material in TBCs and it is mining and processing yttrium (first yttrium metal via LCM in Apr 2026). (2026-05-14) [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000038/usar-20260331.htm>; Pricing: Coating shops with approved processes (Oerlikon, Linde AMT, Chromalloy) are approval-gated and are rationing yttria feedstock; no published coating price increases found. Pricing power sits with approved powder and coating suppliers but is hypothesis only. (2026-02) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-02-26/rare-earth-shortages-worsen-us-aerospace-chips-despite-trade-truce>
9. **Inputs (suppliers to the makers)**: Yttrium oxide separation (99.9%+) and yttria powder (chemical; constrained: yes); Ytterbium oxide and rare-earth disilicate EBC powders (chemical; constrained: yes); MCrAlY bond coat powders and platinum-aluminide coatings (material; constrained: unknown); Zirconia and zircon feedstock (raw_material; constrained: no; terminal: Mined mineral and commodity chemical)
10. **Expansion equipment**: EB-PVD and plasma spray coating equipment (equipment; constrained: yes); Spray-drying and plasma densification equipment for YSZ and EBC powder (equipment; constrained: unknown)

### L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts (`titanium-mill-products`)

Claims by class: verified 3, hypothesis 11 | priority high

1. **Product**: Rotor-grade Ti-6Al-4V (and Ti-6242, Ti-17, Ti-6246 for hotter compressor stages) as triple-melted (VAR-VAR-VAR or hearth plus VAR) ingot, converted to forging billet and bar; fan and compressor disk/blisk, blade and case stock, built on Kroll sponge from approved sources. Specs are engine-maker controlled (GE P-series and AMS 4928/4911 families), hypothesis on exact spec numbers.
2. **Demand growth to 2030**: Aerospace titanium demand is projected to grow at high single digits per year to 2030; no verified tonnage found. Osaka Titanium is adding about 10,000 t/yr of aerospace-grade sponge (stated 40,000 t/yr to about 50,000 t/yr), a supply-side signal of expected demand. (Growth statement from a search snippet and an aggregator on producer expansions, not a primary demand forecast; engine build rates (LEAP, GE9X) drive demand.) [hypothesis] <https://news.metal.com/newscontent/103706466>
3. [note kept private]
4. **Capacity**: Not verified in tonnes by primary source. Search snippets: Osaka Titanium 40,000 t/yr heading to about 50,000 t/yr; China high-end sponge to exceed 50,000 t/yr after Chaoyang Jinda 20,000 t/yr project (full operation 2028). US has zero sponge capacity since Henderson, NV closed in 2020. (Aggregator news (metal.com) and Argus snippets; no company filing read.) [hypothesis] <https://news.metal.com/newscontent/103814531-Chaoyang-Jinda-Completes-20000-ton-Aerospace-Grade-Sponge-Titanium-Project-Aims-for-2028-Full-Operation>
5. **Capacity expansions**: Osaka Titanium Technologies; Amagasaki aerospace-grade sponge expansion, about 10,000 t/yr added; adds about 10,000 t/yr; capex JPY 39 billion (raised from about JPY 33 billion); completion targeted 2027; under_construction [hypothesis] <https://news.metal.com/fr/newscontent/103813207-Osaka-Titanium-Boosts-Expansion-Budget-to-%C2%A539B-Amid-Rising-Costs-Aims-for-2027-Completion>; Chaoyang Jinda Titanium; 20,000 t/yr aerospace-grade sponge project; adds 20,000 t/yr; capex unknown; full operation 2028; under_construction [hypothesis] <https://news.metal.com/newscontent/103814531-Chaoyang-Jinda-Completes-20000-ton-Aerospace-Grade-Sponge-Titanium-Project-Aims-for-2028-Full-Operation>; Western Metal Materials (Western Superconducting subsidiary, China); Phase II adding 4,000 t titanium alloy ingot to 12,000 t total; adds 4,000 t ingot; capex unknown; commissioning August (per June 2026 report); under_construction [hypothesis] <https://news.metal.com/newscontent/103963304-western-metal-materials-boosts-niobium-alloy-capacity-by-80-expands-titanium-output-for-aerospace>; Advanced Metal Industries Cluster / ATTM (Saudi Arabia) with Tronox TiCl4 supply; Saudi titanium sponge plant adjacent to Tronox Yanbu, supplied TiCl4 by pipeline; adds unknown; capex unknown; operating per Tronox 10-K; completed [verified] <https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm>
6. **Qualification and lead times**: Sponge source, melt shop and mill each approved by the engine maker (GE, Rolls-Royce, Pratt, Safran) for rotating-grade titanium; Argus says qualification takes up to about 3 years for standard-quality sponge and 5+ years for premium rotor-grade (hypothesis, snippet). Triple vacuum arc remelting, ultrasonic inspection, and traceability required. RTX booked a 2024 charge for 'initiating alternative titanium sources' at Collins, showing how disruptive switching is.; lead time 3-5+ years for new sponge source (snippet); billet and forging lead times not found. [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2737772-ti-demand-rebound-dependent-on-inventory-draws>
7. **Substitutes**: Nickel superalloys or steel in compressor/fan parts: Poor: much heavier, worse fuel burn; used only in the hot rear stages where titanium cannot survive. [hypothesis]; Carbon-fibre composite fan blades/cases (already used on GE90, GE9X, LEAP): Already adopted; still need titanium leading edges and compressor stages. Does not remove titanium demand. [hypothesis]; Recycled scrap / powder titanium (IperionX HAMR, Metalysis-type routes): Early; not qualified for rotating parts. IperionX says it targets defense and aerospace from recycled feedstock (hypothesis on near-term relevance). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Howmet states it depends on limited or sole source suppliers such as for titanium sponge and specialized alloys. (2026-02-12) [verified] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm>; Shortage: ATI names sponge sourcing countries Japan, Kazakhstan, Saudi Arabia, China and flags foreign-source and cost risk; sponge among raw materials with recent cost inflation. (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>; Shortage: Market softened versus 2023-24 deficit warnings; Toho indicated producers could cut utilisation, so near-term pricing power is weaker than the structural qualification bottleneck suggests. (2026) [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2737772-ti-demand-rebound-dependent-on-inventory-draws>; Pricing: Indicative estimates: sponge about $10-12/kg and aerospace mill products $28-45/kg (March 2026), from a non-authoritative analysis; do not rely. (2026-03) [hypothesis] <https://hrishirc.github.io/iran-war-2026-analysis/resources/titanium>
9. **Inputs (suppliers to the makers)**: Titanium sponge (Kroll) and TiCl4 (material; constrained: yes); Magnesium metal and chlorine for the Kroll process (chemical; constrained: unknown; terminal: Commodity chemicals); Rutile and high-grade titanium slag (raw_material; constrained: unknown; terminal: Mined ore)
10. **Expansion equipment**: Vacuum arc remelting furnaces and hearth melters (equipment; constrained: yes); Heavy closed-die and open-die presses, ring mills (equipment; constrained: yes)
- Import warning: titanium-mill-products.substitutes[0]: no class; treated as hypothesis
- Import warning: titanium-mill-products.substitutes[1]: no class; treated as hypothesis
- Import warning: titanium-mill-products.substitutes[2]: no class; treated as hypothesis

### L3 Toughened epoxy matrix resin (RTM and prepreg grade) (`toughened-epoxy-rtm-resin`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Aerospace-qualified single-component or two-part epoxy systems (for example 180 C-cure RTM resins such as Hexcel HexFlow RTM6/RTM6-2, and toughened 180 C prepreg matrices such as Syensqo PRISM/CYCOM grades), supplied as low-viscosity liquid for injection (RTM, resin film infusion, VARTM) or as the matrix inside prepreg. Each grade is locked to an OEM material specification (GE/Safran/Albany process specs).
2. **Demand growth to 2030**: Unknown for this resin specifically. Proxy: LEAP and GE9X ramp (more fan blades/cases per year); Hexcel guides to recovery in commercial aerospace sales. (No filing quantifies resin-only demand. Hexcel 10-K states LEAP and GE9X engines are composite-rich, which implies demand tracks engine build rates.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
3. **Makers**: 7 makers: 1 keep, 6 keep_flagged; listed: Hexcel Corporation (NYSE:HXL), Syensqo (Cytec Engineered Materials) (Euronext Brussels:SYENS), Toray Industries (incl. Toray Advanced Composites, Toray Composite Materials America) (TSE:3402), Huntsman Corporation (Advanced Materials, Araldite) (NYSE:HUN), Park Aerospace Corp. (NYSE:PKE), Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) (TSE:4188)
4. **Capacity**: Not found. Hexcel makes RTM6 in Europe and the US per its own site; no tonnage disclosed. (No source states resin tonnage; volumes are small relative to fibre.) [unknown] <https://www.hexcel.com/products/prepregs-resins/hexflow-infusion-resins/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM material specification approval of the resin batch process and plant, qualification of the resin together with the fibre and process (allowables testing, bird-strike and blade-out certification of the part), and change-control that locks the formulation and plant. Resin cannot be moved to a new maker without requalifying the part.; lead time Typically multi-year (hypothesis); no source stated. [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
7. **Substitutes**: Bismaleimide or polyimide resins for hotter parts: Not for fan blades; fan sections run cool so epoxy is the right choice; BMI costs more. [hypothesis]; Thermoplastic matrices (PEEK, PEKK): Emerging for brackets and small parts; not qualified for large fan blades/cases in this window. [hypothesis]; Titanium or aluminium fan blades: Technically possible (older engines) but heavier; would be a redesign. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Hexcel 10-K warns raw materials may come from sole or limited sources, and capacity may be hard to install and qualify; this is a general risk, not a resin-specific shortage. [verified] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
9. **Inputs (suppliers to the makers)**: Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners (chemical; constrained: unknown); Toughening modifiers (core-shell rubber, thermoplastic particles) (chemical; constrained: unknown)
10. **Expansion equipment**: Aerospace autoclaves and cure ovens (equipment; constrained: unknown); Resin injection presses and precision steel moulds (equipment; constrained: unknown)

### L4 Aerospace epoxy resins, toughening agents and curing agents (`aerospace-epoxy-resin-systems`)

Claims by class: verified 2, hypothesis 5, unknown 1 | priority medium

1. **Product**: Aerospace-grade thermoset matrix resin for carbon-fibre prepreg and RTM (e.g. Hexcel HexPly 8552/M91/M21-type 120 C and 180 C cure toughened epoxies; Syensqo/Cytec CYCOM and MTM grades; BMI and cyanate-ester variants for hot sections), as film or hot-melt resin supplied to prepreggers. Built from multifunctional epoxies (TGMDA, TGPAP, bisphenol-A/F, novolac), aromatic amine hardeners (DDS, DDM-type) and thermoplastic or core-shell rubber tougheners, qualified to engine and airframe OEM material specifications (GE P-specs, Boeing BMS, Airbus AIMS).
2. **Demand growth to 2030**: Not found in primary sources. Hexcel states commercial aerospace is its main market; hypothesis of roughly high-single-digit annual growth in aerospace prepreg volumes to 2030 tied to A350/787/LEAP rate recovery, resin growing in line with prepreg. (Hexcel 2025 commercial aerospace sales fell 4% per the map record, so near-term demand is flat to modest; growth rests on OEM build-rate ramps, which are projections. No quantitative source read.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
3. **Makers**: 15 makers: 1 keep, 6 keep_flagged, 8 not_checked; listed: Huntsman Corporation (NYSE:HUN), Hexcel Corporation (NYSE:HXL), Syensqo (ex-Cytec Solvay composite materials) (Euronext Brussels:SYENS), Toray Industries (TSE:3402), Teijin Limited (Toho Tenax) (TSE:3401), Mitsubishi Chemical Group (Mitsubishi Chemical Carbon Fiber and Composites) (TSE:4188)
4. **Capacity**: Unknown; no maker publishes aerospace epoxy resin capacity. Resin is captive and not separately reported. (Aerospace resin volumes are small (thousands of tonnes globally) versus 1 million+ tonnes/year of general epoxy; no filing or release read states aerospace-grade resin capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM material specification and process-specification qualification (GE, Safran, Boeing, Airbus); batch-to-batch lot acceptance testing (DSC, rheology, HPLC fingerprint); any change of raw-material source or site triggers requalification. Typical timeline 1-3 years per grade.; lead time Hypothesis: 12-36 months to qualify a new resin or a new raw-material source; resin batch lead times of weeks. [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
7. **Substitutes**: Bismaleimide, cyanate ester or polyimide matrices for hotter parts: Already used where temperatures exceed epoxy limits (Hexcel 10-K lists them); not a substitute on cool fan blades and cases and far more costly. [verified]; Thermoplastic matrices (PEEK, PEKK, PPS): Used on some airframe parts; for engine fan blades and cases not qualified, multi-year effort. [hypothesis]; Different epoxy raw-material supplier for the same chemistry: Chemically easy (commodity molecules) but requires requalification, so practical in 1-3 years. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No aerospace epoxy resin shortage or price allocation found. General epoxy prices rose per Westlake 10-Q (higher epoxy resin sales prices), indicating a commodity not an aerospace constraint. [verified] <https://www.sec.gov/Archives/edgar/data/1262823/000126282326000080/wlk-20260930.htm>; Pricing: Pricing power rests with the prepreg makers (Hexcel, Syensqo, Toray) through specification lock-in, not with raw-resin suppliers; none disclosed. [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
9. **Inputs (suppliers to the makers)**: Epichlorohydrin, bisphenol A and phenol/aniline feedstocks (chemical; constrained: no; terminal: Basic commodity chemical); Aromatic amine hardeners (DDS, DDM-type) and thermoplastic/core-shell tougheners (chemical; constrained: unknown)
10. **Expansion equipment**: Batch reactors, hot-melt filming and prepreg impregnation lines (equipment; constrained: unknown)

### L4 Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines (`carbon-fibre-furnaces-oxidation-ovens`)

Claims by class: management_projection 2, hypothesis 6 | priority medium

1. **Product**: Production-line equipment for aerospace PAN carbon fibre: oxidation ovens (about 200-300 C air, multi-pass tow handling, end seals, tow bands about 300 mm to over 4,000 mm), nitrogen carbonisation furnaces (to about 1,300-1,500 C, gas-tight, cyanide off-gas treatment), optional graphitisation furnaces for high-modulus grades, surface treatment and sizing, and hot-melt epoxy prepreg impregnation lines. Each line is custom-built to reproduce a customer's qualified process.
2. **Demand growth to 2030**: Unknown for the equipment itself. Derived demand: Hexcel's new Decatur, Alabama aerospace fibre line is expected to be qualified in 2028; Toray and Mitsubishi Chemical announced high-end fibre capacity increases. (Derived from fibre-maker expansion news; no equipment market figure found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000095017025014412/hxl-20241231.htm>
3. **Makers**: 5 makers: 1 keep_flagged, 4 not_checked; listed: Toray Industries (TSE:3402)
4. **Capacity**: Unknown: no count of oxidation or carbonisation lines found. Global carbon fibre capacity is reported at about 326,000 t, of which China about 171,000 t (52.5%). (Search snippet from trade press; could not open.) [hypothesis] <https://www.compositesworld.com/news/ata-2025-global-carbon-fiber-composites-market-report-documents-record-demand>
5. **Capacity expansions**: Hexcel; New carbon fibre line at Decatur, Alabama (construction resumed 2023); qualification expected 2028; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/717605/000095017025014412/hxl-20241231.htm>; Toray; Expanded Torayca T1100 line at Decatur, Alabama, doubling T1100 capacity; qualification under way; completed [hypothesis] <https://compositesworld.com:443/news/toray-celebrates-commissioning-of-expanded-torayca-t1100-production-line>; Mitsubishi Chemical Group; Decision to roughly double high-end carbon fibre capacity in Japan and US (Dec 2025 release); announced [hypothesis] <https://www.fibre2fashion.com/news/aerospace-textiles-news/japan-s-mitsubishi-chemical-expands-high-end-carbon-fibre-output-307233-newsdetails.htm>
6. **Qualification and lead times**: The equipment is not itself certified; the fibre it makes must be re-qualified to the engine maker's specification (a new line or oven design means repeating fibre and prepreg qualification). Hexcel expects its new Decatur line to be aerospace-qualified in 2028, roughly 5 years after construction resumed.; lead time Years (construction resumed 2023, qualification 2028). [management_projection] <https://www.sec.gov/Archives/edgar/data/717605/000095017025014412/hxl-20241231.htm>
7. **Substitutes**: Restart idle existing lines instead of buying new equipment (Hexcel's approach): Feasible near term but capped by existing line count [hypothesis]; Buy fibre from another qualified maker (Toray, Teijin, Mitsubishi Chemical, Syensqo): Requires re-qualification at the engine maker; slow [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers) (component; constrained: unknown)
10. **Expansion equipment**: Aerospace carbon fibre and epoxy prepreg (material; constrained: unknown)

### L4 EB-PVD and thermal spray coating equipment (`coating-equipment-aero`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: EB-PVD turbine-blade coaters (multi-ingot vacuum chamber, electron guns, preheat chamber, load lock, rotating multi-part manipulator, ingot feeders) and thermal spray systems (atmospheric and vacuum plasma guns, HVOF guns, powder feeders, controllers, robots, booths) qualified to aero-engine specifications.
2. **Demand growth to 2030**: Unknown for the equipment itself; demand is derived from new blade/vane and CMC barrier-coating capacity, which follows engine production and shop-visit growth. (No equipment-specific growth figure found.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown. Only a handful of EB-PVD production coaters are built per year (hypothesis); no maker publishes unit capacity. (Not found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment must be able to run processes qualified by the engine maker (GE, Safran, Rolls-Royce, Pratt) to their coating specifications; coating shops are approved per line. Vacuum, temperature and coating-thickness repeatability are audited.; lead time Not found; EB-PVD production coaters are custom builds, likely 12-24 months (hypothesis). [hypothesis]
7. **Substitutes**: Air plasma spray TBC instead of EB-PVD: Used today on vanes and static parts; less strain-tolerant, so not accepted on rotating high-pressure blades. [hypothesis]; Directed-vapour or plasma-spray-PVD (hybrid) coaters: Emerging; qualification in engines is slow. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: YSZ ingots and powder (material; constrained: unknown)
10. **Expansion equipment**: Vacuum chambers, electron guns and high-power supplies (component; constrained: unknown)
- Import warning: coating-equipment-aero.substitutes[0]: class 'verified-industry-practice' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L4 Colloidal silica and ethyl silicate shell binders (`colloidal-silica-binders`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Alkaline colloidal silica sols (typically 30-40 wt% SiO2, bimodal or 10-20 nm, low-sodium 'ultra-stable' grades) in drums, totes or bulk; ethyl silicate (hydrolysed TEOS) for alcohol-based shells.
2. **Demand growth to 2030**: unknown; tracks investment-cast blade and vane volumes (No product-specific forecast found; inferred from casting demand in the parent node.) [hypothesis]
3. [note kept private]
4. **Capacity**: unknown (No maker publishes investment-casting binder capacity; silica sol is a large merchant market in which foundry use is a small share.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Foundries and engine-OEM casting specifications qualify a specific binder brand and grade inside a shell process; changing brand means re-running shell strength, permeability and casting trials. Lead time not found. [hypothesis]
7. **Substitutes**: Ethyl silicate (alcohol-based) binders, and hybrid colloidal silica plus ethyl silicate shells: Already in use; interchangeable by process change, not drop-in [hypothesis]; Alumina or zirconia sol binders for reactive alloys: Niche; used for titanium aluminide and special alloys [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Sodium silicate (water glass) and silica sand (raw_material; constrained: no; terminal: yes); Silicon tetrachloride or silicon metal with ethanol for ethyl silicate (chemical; constrained: no; terminal: yes)
10. **Expansion equipment**: Ion-exchange and ultrafiltration concentration equipment (equipment; constrained: no; terminal: yes)

### L4 3D weaving looms, resin transfer presses and autoclaves (`composite-tooling-looms`)

Claims by class: verified 1, hypothesis 5, unknown 2 | priority low

1. **Product**: Jacquard-type multilayer (interlock) 3D weaving looms customised for carbon-fibre fan-blade and fan-case preforms; closed-mould resin-injection (RTM) presses and heated moulds; cure ovens; large aerospace autoclaves with certified temperature and pressure control.
2. **Demand growth to 2030**: Unknown as an equipment quantity. Demand follows composite fan part output: Albany is exclusive supplier of LEAP composite fan blades and cases and also supplies GE9X 3D-woven fan cases. (No equipment order forecast found.) [unknown] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
3. **Makers**: 2 makers: 2 not_checked; listed: Albany International (Albany Engineered Composites / ASC) (NYSE:AIN)
4. **Capacity**: Unknown. No loom, press or autoclave counts or build rates were found. (Not disclosed; Albany lists key manufacturing equipment as a capacity risk.) [unknown] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The equipment is part of the certified process: the loom, mould and cure cycle are frozen with the engine maker and the aviation regulator for each part. Changing or adding a loom or press needs re-qualification of the process (first-article tests, spin and impact tests).; lead time Loom and press lead times not found (unknown). Autoclave: one web procurement guide (April 2026, hypothesis) quotes 15-25 days for standard and 25-40 days for custom units plus installation, which looks implausibly short for large aerospace units. Part qualification itself takes years (hypothesis). [hypothesis] <https://www.htnxt.com/page/Procurement-Guide-2026:-Key-Evaluation-Criteria-for-Composite-Autoclave-Suppliers-8039.html>
7. **Substitutes**: Out-of-autoclave resin infusion or RTM instead of autoclave prepreg: Already used for LEAP-type parts; reduces autoclave need but needs presses and moulds. [hypothesis]; Titanium or metal fan blades (older engines, e.g. CF6-80 family): Possible but heavier and a different engine design; not a substitute within an existing certified engine. [hypothesis]; Other weaving or braiding of preforms (2D layup, braiding): Lower performance for fan cases and blades; would require redesign and re-certification. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Albany flags key manufacturing equipment supply or delays as a risk to production capacity; no actual equipment shortage or price increase found. (2026-02-27) [verified] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>; Shortage: Autoclave cycle time limits composite production rate in general (trade press). (2026) [hypothesis] <https://www.compositesworld.com/articles/robotic-dry-fiber-cell-and-2400-ton-composite-press-reduce-aerostructure-build-time-by-90->
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: Jacquard heads and heavy-duty weaving loom builders (equipment; constrained: unknown); Aerospace autoclaves and cure ovens (equipment; constrained: no); Resin injection presses and precision steel moulds (equipment; constrained: unknown)

### L4 Ceramic stereolithography and additive core printers (`core-am-printers`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Industrial ceramic vat-photopolymerisation (SLA/DLP) printers, with ceramic slurries (silica, alumina, zircon-based), debinding and sintering furnaces, producing cores with tolerances of tens of microns. Form: machine plus consumable ceramic resin.
2. **Demand growth to 2030**: Unknown. Qualitatively growing from a small base as casters use printed cores for prototypes and low-volume or complex parts. (No quantitative forecast found. The one search gave academic sources only.) [unknown] <https://repository.lboro.ac.uk/articles/thesis/Vat-photopolymerisation_3D_printing_silica-based_ceramic_cores_used_in_investment_casting_of_hot_section_parts_for_aero_and_power_turbines/20145623/1>
3. [note kept private]
4. **Capacity**: Unknown. No installed-base or printer-output figures found. (Machines are sold in small numbers to casters and research groups. The engine has no data on units.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each printed core must show dimensional accuracy, strength, leach-out and no metal/ceramic reaction in casting trials. The engine maker and caster must then approve the core as a process change for the blade. Typically a requalification of the casting.; lead time Unknown. Printing takes days. Qualification is plausibly months to years (hypothesis). [hypothesis] <https://fe.up.pt/irf/Proceedings_IRF2018/data/papers/7064.pdf>
7. **Substitutes**: Conventional injection-moulded ceramic cores (die route): The incumbent route and far cheaper at volume. Printing wins only for prototypes, short runs and geometries a die cannot make. [hypothesis]; Refractory-metal or other core materials: Niche. Used for specific features, not a general substitute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Photocurable ceramic slurry (silica/alumina/zircon in resin) (material; constrained: unknown); Calcined zircon flour and sand for shells and cores (raw_material; constrained: unknown; terminal: Mineral raw material)
10. **Expansion equipment**: Debinding and high-temperature sintering furnaces (equipment; constrained: unknown)

### L4 Precision ceramic core injection dies, presses and firing/leach equipment (`core-injection-tooling`)

Claims by class: hypothesis 5, unknown 2 | priority low

1. **Product**: Mating hardened tool-steel die halves (H13 or similar, hypothesis), precision machined by 5-axis milling, wire and sinker EDM and jig grinding to micron tolerances, one set per airfoil design; low-pressure ceramic injection presses (roughly 6 to 400 t clamp, hypothesis); firing kilns and leach autoclaves. Specification detail beyond this was not found in primary sources.
2. **Demand growth to 2030**: unknown; derived demand follows engine and blade output (new airfoil programs for LEAP, GE9X and aeroderivative turbines) but no tooling-specific figure was found (No sourced number for dies or presses. Demand is driven by new blade programs and by die wear and replacement, not by blade volume alone.) [unknown]
3. [note kept private]
4. **Capacity**: unknown (Dies are built mostly in captive tool rooms; no maker discloses capacity. Searches found no figure.) [unknown]
5. **Capacity expansions**: Doncasters (private); Bochum plant being expanded as a core manufacturing centre of excellence; Groton shell line commissioned July 2025; 2025; completed [hypothesis] <https://www.doncasters.com/news/groton-expansion-reaches-major-milestone>
6. **Qualification and lead times**: Dies must hold core dimensions after firing shrinkage and match OEM airfoil data; toolmaker needs OEM or core-maker approval and access to design data. Changing a core or die requires requalifying the casting (hypothesis from the parent ceramic-cores node). Lead time for a new die set: unknown, many months plausible (hypothesis).; lead time unknown [hypothesis] <https://patents.google.com/patent/US11541452>
7. **Substitutes**: Ceramic stereolithography or additive printing of cores (Lithoz, 3DCeram/Sinto) removes the die for prototypes and complex cores: Used for prototypes and low volume; not shown at production volume for turbine blades. Chinese literature is active on 3D-printed ceramic cores. [hypothesis]; Additively made die inserts with conformal thermal control to speed die iteration: Already used; shortens die development but does not remove the die [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence of a die, press or kiln shortage, price increase, allocation or prepayment found. SEC full-text searches for ceramic core, core dies, core tooling and wax injection returned no relevant filer hits; investment casting hits were only Howmet and unrelated filers. [hypothesis] <https://www.sec.gov/cgi-bin/srch-edgar>
9. **Inputs (suppliers to the makers)**: Hot-work tool steel blocks for dies (material; constrained: no; terminal: Standard steel grade)
10. **Expansion equipment**: Ceramic stereolithography and additive core printers (equipment; constrained: unknown); CT and optical inspection of cores and castings (equipment; constrained: unknown); 5-axis milling, wire/sinker EDM and jig grinders for micron die making (equipment; constrained: unknown); High-temperature firing kilns and caustic leach autoclaves (equipment; constrained: unknown)

### L4 CT and optical inspection of cores and castings (`ct-inspection-cores`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Industrial X-ray CT systems (225-450 kV, with blade gripper fixtures and automated defect recognition software), optical 3D scanners and coordinate measuring machines for cores, wax patterns and castings. Capital equipment plus software and service.
2. **Demand growth to 2030**: Unknown (No sourced growth figure found. Direction only: more foundry capacity implies more scanners (hypothesis).) [unknown]
3. [note kept private]
4. **Capacity**: Unknown (No maker discloses unit output.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Scanner must be calibrated and validated per the casting customer's NDT procedure (GE, Rolls-Royce, Safran specs); automated defect recognition needs approval. Metrology CT needs traceable accuracy checks. Not verified from a primary source.; lead time Unknown [hypothesis]
7. **Substitutes**: 2D digital X-ray plus destructive sectioning, ultrasonic wall-thickness gauging: Already used. 2D X-ray shows leftover core but not full 3D wall thickness; ultrasound cannot measure all internal passages. Partial substitutes only. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Industrial X-ray tubes and flat-panel detectors (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 CVI/CVD furnaces for CMC and fibre coating (`cvi-furnaces-cmc`)

Claims by class: verified 1, hypothesis 5 | priority medium

1. **Product**: Production-scale batch vacuum furnaces: (a) isothermal or forced-flow CVI reactors, roughly 1,000-1,100 C and low pressure, with graphite tooling, precursor gas delivery (for example methyltrichlorosilane and hydrogen), and corrosive exhaust handling, used to densify SiC/SiC preforms with a SiC matrix; (b) CVD tow- and preform-coating systems that deposit multi-layer BN and SiC interface coatings on SiC fibre. Custom-built, with hot zones sized to the part (shroud, vane, combustor liner).
2. **Demand growth to 2030**: Unknown as a furnace count. Demand follows the CMC part ramp. GE has announced capacity additions at its CMC plants in Huntsville (about 20 t/yr of CMC raw material at full operation, per press) and Asheville, tied to LEAP shrouds and GE9X and next-generation parts. No furnace-unit forecast was found. (One web search returned GE Aerospace press and news snippets. They show CMC expansions of $22M and $55M at Huntsville and $20M and a reported $105M at Asheville. These are secondary snippets and do not name furnaces. The pages were not opened.) [hypothesis] <https://www.geaerospace.com/news/articles/manufacturing/ge-aviation-building-us-blueprint-industrialize-cmcs>
3. **Makers**: 3 makers: 1 keep, 2 not_checked; listed: CVD Equipment Corp (Nasdaq:CVV)
4. **Capacity**: Unknown. The total number of CVI furnaces worldwide was not found. CVD Equipment says it has shipped one CVI system on a 2022 order, three more on 2023 orders and one more on a 2024 order, all to the same aerospace customer. That is at least 5 production CVI systems ordered from this one vendor in 2022-2024. (Count taken from the CVD Equipment FY2025 10-K sentences quoted below. It is a lower bound for one vendor only. Whether the systems have all been delivered was not checked.) [verified] <https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The furnace is qualified together with the CMC process by the engine maker. The process (temperature, pressure, gas chemistry, cycle time, matrix density and fibre damage) must be proven and frozen under FAA-certified engine programmes, so changing furnace vendors or designs means re-qualifying parts. Specific timelines were not found. Hypothesis: equipment delivery plus process qualification is likely 2-4 years. CVD Equipment states its backlog conversion runs from 30-60 days up to 2 years.; lead time CVD Equipment: backlog completion 'as short as 30-60 days or as long as two years' (all products). No CVI-specific lead time found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm>
7. **Substitutes**: Melt infiltration (MI) CMC: liquid silicon is infiltrated into a preform, which uses faster, cheaper furnaces than slow CVI. GE already uses a hybrid of CVI plus slurry plus melt infiltration for its CMCs.: Already used in combination. It reduces, but does not remove, the CVI furnace need, because the BN coating and the first matrix layer still need CVD/CVI. [hypothesis]; Polymer infiltration and pyrolysis (PIP) or oxide-oxide CMC made without CVI: Used for cooler parts and by other engine makers. Lower temperature capability than SiC/SiC, so it is not a drop-in replacement for HPT shrouds. [hypothesis]; In-house or custom furnaces from general vacuum, graphite or CVD furnace makers (for example SiC-coating furnaces from the optical and gas-turbine chains): Plausible for a new entrant but needs process know-how. Unverified for CMC in this research. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) (component; constrained: unknown); Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) (component; constrained: unknown); Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) (chemical; constrained: unknown); Process control, mass flow controllers and furnace control software (component; constrained: no)
10. **Expansion equipment**: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) (equipment; constrained: yes)
- Import warning: cvi-furnaces-cmc.maker CVD Equipment Corp.agreements[0]: class 'purchase orders' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L4 Electron-beam curing and inert high-temperature firing lines for fibre (`electron-beam-curing-sic`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Production lines for low-oxygen SiC fibre: (1) an electron-beam accelerator (roughly 1-3 MeV class, with a continuous fibre-handling stage, helium or nitrogen inert atmosphere, dose control and cooling) that cross-links polycarbosilane filament so it cannot melt; (2) continuous inert-atmosphere pyrolysis furnaces (about 1,200-1,800 C, nitrogen/argon) that convert the cured filament into near-stoichiometric SiC (Hi-Nicalon / Type S class). Custom-built into each fibre maker's line; not a catalogue product. Accelerator specifics are hypothesis from general knowledge.
2. **Demand growth to 2030**: Unknown for the equipment; derived from SiC fibre/CMC demand, which GE and Safran project to rise strongly (LEAP, GE9X, and GE Vernova/other CMC use). No quantified figure found. (No source found in this pass; web budget used on process identification.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. GE's 2015-18 Huntsville plan was ~10 t/yr fibre (from map record); number of e-beam lines at NGS, Nippon Carbon, UBE and Huntsville not disclosed. (Not disclosed in sources found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Line must hold oxygen below about 1% in the fibre, uniform dose across tow, repeatable fibre tensile strength and creep; then fibre lot qualification by engine OEM (GE/Safran) before CMC part use. Accelerator hardware is standard-qualified for radiation safety; the process recipe is the qualified item.; lead time Unknown; industrial accelerators are typically many months to a year to deliver and commission (hypothesis); fibre qualification takes years per map record. [hypothesis] <https://www.jst.go.jp/pr/jrdc_report/jrdc664/details.html>
7. **Substitutes**: Air oxidation cure (original Nicalon route): Works but leaves ~12 wt% oxygen; fibre loses strength above ~1,200 C, not acceptable for GE-class CMC. [verified]; Chemical (non-irradiation) curing, e.g. in reactive gas or catalytic cross-linking (UBE Tyranno / polysilazane approaches): Used commercially in other fibres and researched for polysilazane precursors (US patent 9587331); partial substitute that avoids accelerators, but low-oxygen Type S-grade qualification not shown. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: GE patent family describes the e-beam irradiation step as the biggest bottleneck in SiC fibre production (dose must be slow, fibre cooled between passes) and proposes platform/cooling designs to speed it up. [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9371423>
9. **Inputs (suppliers to the makers)**: Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre (chemical; constrained: unknown); High-purity graphite and C/C furnace hot zones (component; constrained: unknown); Helium, nitrogen and argon inert gas supply (raw_material; constrained: unknown; terminal: Commodity industrial gas)
10. **Expansion equipment**: Industrial electron-beam accelerators (1-3 MeV class) (equipment; constrained: no); Continuous inert-atmosphere pyrolysis furnaces for fibre (1,200-1,800 C) (equipment; constrained: unknown)

### L4 Heavy closed-die, isothermal presses and ring mills (`forging-presses`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority high

1. **Product**: Closed-die hydraulic or screw presses (roughly 10,000 to 50,000+ tons), isothermal presses with inert or vacuum chamber, induction or resistance die heating and molybdenum (TZM) or nickel-alloy dies; radial-axial seamless ring-rolling mills; heating furnaces and manipulators.
2. **Demand growth to 2030**: Pratt and Whitney says its Columbus, Georgia isothermal press addition raises compressor and turbine disk output about 30 percent by 2028; ATI says its isothermal forging content for Pratt grew six times from 2023 to 2025. No global press-count forecast found. (Web search snippets only (trade press, ATI call transcript); pages not opened.) [hypothesis] <https://www.americanmachinist.com/news/news/55360467/200m-forging-expansion-for-engine-parts-pratt-whitney>
3. [note kept private]
4. **Capacity**: Unknown. Pratt and Whitney's Columbus complex is described as having six isothermal presses today, seventh planned for 2028. No global installed base found. (Snippet from search result summary; not verified.) [unknown] <https://www.metalnomist.com/2026/07/pratt-whitney-capacity-expansion.html>
5. **Capacity expansions**: Pratt and Whitney (RTX); Seventh isothermal forging press at Columbus, Georgia, about $200M, aimed at about 30% more disk output; capex $200M; operational 2028; announced [hypothesis] <https://www.flightglobal.com/engines/pratt-and-whitney-invests-200m-to-expand-forging-capacity-in-georgia/166425.article>; ATI; Expanding melting assets (fifth VIM furnace); isothermal forging content for Pratt grew six times 2023 to 2025; no new press found; melting run-rate by mid-2028; announced [hypothesis] <https://www.aol.com/articles/ati-ati-q4-2025-earnings-150307374.html>
6. **Qualification and lead times**: Presses are qualified through the disk forger's process approval with each engine maker (GE, Pratt, Rolls-Royce, Safran): new press or die set requires first-article forgings, microstructure and spin/fatigue testing for life-limited parts. Lead time for a new heavy press is typically several years (hypothesis; Pratt press announced 2026 for 2028 operation).; lead time About 2 years from announcement to operation for Pratt Columbus (2028 target); longer for equipment fabrication and qualification of new forgers. [hypothesis] <https://www.metalnomist.com/2026/04/rtx-forging-press-investment.html>
7. **Substitutes**: Powder-metal near-net-shape via hot isostatic pressing instead of isothermal forging: Partial; used for some parts but not a drop-in for rotating life-limited disks [hypothesis]; Conventional cast-and-wrought closed-die forging on existing presses: Possible for some alloys (e.g. 718) but not for high-temperature powder disks [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ampco-Pittsburgh reported an extended outage of its 5,000-ton forging press hurting results, showing how few large presses exist and how an outage bites (non-aerospace). (2026-11-10) [verified] <https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm>; Pricing: ATI has long-term agreements with Pratt and Whitney for isothermal and conventional forgings and with Rolls-Royce for disc-quality mill products and precision forgings. (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
9. **Inputs (suppliers to the makers)**: Isothermal forging dies (TZM molybdenum and nickel alloy) (component; constrained: unknown)
10. **Expansion equipment**: Heavy forged/cast press frames, cylinders and large hydraulics (component; constrained: unknown); Induction and resistance heating systems for billets and dies (equipment; constrained: no)

### L4 Fused silica, cristobalite and alumina flours and grains (`fused-silica-alumina-flours`)

Claims by class: verified 1, hypothesis 3, unknown 1 | priority low

1. **Product**: High-purity fused silica flour and grain (low iron and alkali, graded from -325 mesh to coarse grain), cristobalite flour, and calcined or tabular alumina flour and grain, sold to core and shell makers under customer-controlled specifications. Exact grades and specifications not found.
2. **Demand growth to 2030**: Unknown for the material itself. It follows blade and vane casting volumes. (No source found stating growth for this flour; inferred from casting demand. Not checked: Howmet and PCC casting volume guidance.) [hypothesis]
3. **Makers**: 3 makers: 3 not_checked; listed: 3M (fused silica business divested June 2025) (NYSE:MMM)
4. **Capacity**: Unknown (No capacity figure found for aero-grade flours.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Core and shell makers qualify each flour lot and supplier against customer (engine OEM and caster) process specifications: purity, particle-size distribution, shrinkage and leachability. Supplier changes need requalification of cores. Specifics not found.; lead time Unknown (hypothesis: many months for a new source) [hypothesis]
7. **Substitutes**: Zircon flour, zirconia or yttria-based cores for the most demanding alloys, and alumina in place of silica for reactive alloys: Partial. Silica cores remain standard for most blades; substitution needs requalification. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: 3M sold its fused silica business in June 2025 for immaterial proceeds, so a Western supplier changed hands. This is not a shortage. [verified] <https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm>
9. **Inputs (suppliers to the makers)**: High-purity quartz sand and lump (raw_material; constrained: unknown; terminal: Mined raw material)
10. **Expansion equipment**: Electric arc fusion furnaces, mills and classifiers (equipment; constrained: no)

### L4 Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) (`hafnium-zirconium-separation`)

Claims by class: verified 2, hypothesis 8 | priority high

1. **Product**: Hafnium metal (crystal bar or sponge/ingot, typically 'reactor-grade-free' <1% Zr as superalloy additive, 99%+ Hf with Zr 1-3% accepted for alloying), supplied as chunk, sponge, crystal bar, or master alloy; oxide/chloride for chip and coating use. Aerospace buyers qualify to AMS/customer-specific chemistry limits.
2. **Demand growth to 2030**: Unquantified in sources read; direction strongly up: aero engine builds (LEAP, GE9X), gas turbine orders (about 80 GW in 2024 per cited report) and semiconductor high-k demand all compete for roughly 70-150 t/yr of supply (Search snippet from SMM article on AI demand and supply controls; MMTA and CPM estimates conflict (70-75 t vs 140-150 t effective capacity). No primary-source growth rate found.) [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
3. [note kept private]
4. **Capacity**: Global pure hafnium metal supply estimates conflict: 70-75 t/yr (MMTA delegates) vs 140-150 t/yr effective capacity with about 130 t non-military demand (CPM Group, 2025). Producers in France, US, China and Russia. Two US producers (Oregon, Utah) could each potentially reach about 80 t/yr per CPM. (Web search snippets via Argus and SMM; articles not opened; definitions of 'pure metal' vs total capacity likely differ.) [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2677094-hafnium-supply-must-expand-to-meet-demand-mmta>
5. **Capacity expansions**: Westinghouse (Western Zirconium, Utah) and ATI (Albany, Oregon); Both US producers reported able to expand toward about 80 t/yr each under existing permits (CPM view); MMTA says about 50 t combined addition possible; unspecified; unknown [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2740115-hafnium-approaches-two-year-high-on-fresh-demand>
6. **Qualification and lead times**: Nuclear-grade zirconium plant integration (Hf stream exists only where Zr is refined); aerospace alloy producers (VIM melters) qualify hafnium chemistry lots to engine-OEM specs; trace-impurity and Zr content control. A new separation line needs nuclear-licensed feedstock or Zr demand, permits and years of build-out.; lead time Several years for new capacity; alternative supply chains require long validation (per search snippet) [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
7. **Substitutes**: Alloy redesign with lower-Hf or Hf-free single-crystal alloys (e.g. earlier CMSX-4 style compositions): Low-to-medium near term: re-qualification of flight-critical blade alloys takes years and costs performance/durability [hypothesis]; Recycled hafnium from superalloy revert/scrap and sputter-target scrap: Partial: already used by melters; cannot cover growth [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Hafnium prices rose from about $4-5k/kg to about $12-13k/kg between late 2025 and April 2026; China export controls on hafnium from H2 2025 (2026-04) [hypothesis] <https://www.argusmedia.com/en/news/2390849-hafnium-prices-surge-as-supply-concerns-build>; Shortage: GE Vernova discloses reliance on single/few-country suppliers for hafnium (2025-02-06) [verified] <https://www.sec.gov/Archives/edgar/data/1996810/000199681025000011/gev-20241231.htm>; Shortage: Precision Castparts (Berkshire) notes hafnium is found in only a few parts of the world (2026-03-02) [verified] <https://www.sec.gov/Archives/edgar/data/1067983/000119312526083899/brka-20251231.htm>; Pricing: Sellers hold pricing power: by-product supply cannot flex, China restricted exports, and prices roughly tripled [hypothesis] <https://news.metal.com/en/newscontent/103938701-from-stability-to-surge-the-overseas-hafnium-market-caught-between-ai-demand-and-supply-controls>
9. **Inputs (suppliers to the makers)**: Zircon sand / zirconium oxychloride feedstock (raw_material; constrained: unknown; terminal: Mined raw material); Nuclear-grade zirconium (Zr/Hf separation volume driver) (material; constrained: yes)
10. **Expansion equipment**: Rhenium and hafnium refining equipment (solvent-extraction trains, Kroll reduction, EB refiners) (equipment; constrained: unknown)

### L4 Yttrium oxide separation (99.9%+) and yttria powder (`heavy-rare-earth-separation-yttrium`)

Claims by class: verified 1, management_projection 1, hypothesis 13 | priority high

1. **Product**: Yttrium oxide (Y2O3) at 99.9% to 99.999% purity, as fine powder, separated from mixed rare-earth feed by solvent extraction. Thermal-spray and EB-PVD coating grades are then converted into 7-8 wt% yttria-stabilised zirconia (YSZ) powder or ingot. Optical, phosphor and ceramic grades go to other uses.
2. **Demand growth to 2030**: Unknown as a number. No primary-source forecast of aero/turbine yttria demand to 2030 was found. Direction is up: new engines and aeroderivative turbines, plus rising MRO recoating volume. Demand from semiconductor chamber coatings and other uses competes for the same oxide. (S&P Global (Oct 2026) frames a diversified-supply case of about 754 t Y oxide production by 2028 if cost is $8-9/kg. That is a supply scenario, not a demand forecast.) [hypothesis] <https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20Y%20-%20Oct26.pdf>
3. [note kept private]
4. **Capacity**: Unknown. China dominates. Ex-China commercial yttrium oxide capacity is small and mostly pre-commercial in 2026. Shin-Etsu (Japan) is the established non-Chinese separator. USA Rare Earth made first yttrium oxide samples in Oct 2026. (No tonnage found in primary sources. One mining-industry ranking says none of the ten ranked yttrium producers discloses yttrium tonnage.) [hypothesis] <https://rare-earth-mining.com/yttrium-producers/>
5. **Capacity expansions**: USA Rare Earth (NASDAQ:USAR); Wheat Ridge, Colorado separation. First yttrium oxide samples Oct 2026. Subsidiary Less Common Metals produced first yttrium metal. Also owns Serra Verde stake, which is described as the only scaled producer outside Asia of Nd, Pr, Dy, Tb and also yttrium.; adds Not stated; capex Not stated; samples Oct 2026; larger expansion planned by 2030 (per Metal.com press, hypothesis); under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1970622/000197062226000066/exhibit991-earningsrelease.htm>; Energy Fuels (NYSE American:UUUU); White Mesa Mill rare earth separation. Proposed acquisition of Australian Strategic Materials (ASX:ASM) via scheme of arrangement. Whether commercial yttrium oxide is produced was not confirmed in the filings read.; adds Not stated; capex Not stated; 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326003884/exhibit99-1.htm>; Lynas Rare Earths (ASX:LYC); Heavy rare earth separation in Malaysia. Yttrium output reportedly planned from 2028 (earlier graph note, unverified here).; adds Unknown; capex Unknown; 2028; announced [hypothesis] <https://rare-earth-mining.com/yttrium-producers/>; Shin-Etsu Chemical (TYO:4063); Plan to add yttrium separation capacity outside China, per the industry ranking.; adds Unknown; capex Unknown; Unknown; announced [hypothesis] <https://rare-earth-mining.com/yttrium-producers/>; Iluka Resources (ASX:ILU); Eneabba refinery in Western Australia, intended to separate heavy rare earths. Yttrium scope not verified.; adds Unknown; capex Unknown; Unknown; under_construction [hypothesis] <https://rare-earth-mining.com/yttrium-producers/>
6. **Qualification and lead times**: Coating powder buyers (Oerlikon Metco, Saint-Gobain, Praxair/Linde, Tosoh, and the OEMs) need 99.9%+ purity with controlled impurities (Fe, Si, Ca, radioactive Th and U) and consistent particle size. Each engine programme specifies the powder and coating process, and the coater or powder-maker is approved by the OEM and under Nadcap. A new oxide source must be re-qualified through the powder maker and then the coating route.; lead time Hypothesis: 12-36 months for a new oxide source to be approved for rotating-part TBC. Separation plants take years to build. [hypothesis]
7. **Substitutes**: Gadolinium zirconate or other rare-earth zirconate TBCs, and ytterbia or gadolinia co-doped YSZ: Partial. They are used or developed for hotter engines but still use rare earths, some of them also heavy and Chinese-dominated. They are not drop-in for qualified parts. [hypothesis]; Recycling of yttria from coating overspray and stripped parts (Oerlikon states it recycles yttrium): Small volume that cannot cover demand, but it is the fastest non-Chinese source. [hypothesis]; Magnesia, ceria or calcia stabilised zirconia: Poor. These are lower temperature or phase-unstable, and none is qualified for modern blades. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) (raw_material; constrained: yes; terminal: Mined raw material)
10. **Expansion equipment**: Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation (equipment; constrained: unknown); Spray-drying and plasma densification equipment for YSZ and EBC powder (equipment; constrained: unknown)

### L4 Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder (`hip-and-extrusion-equipment`)

Claims by class: hypothesis 8 | priority medium

1. **Product**: Production HIP vessels (about 1-2+ m working diameter, up to ~1,250-1,400 C, 100-200 MPa, controlled rapid cooling) for consolidating superalloy powder cans; large horizontal extrusion presses; vacuum can fill, degas and seal stations.
2. **Demand growth to 2030**: Unknown for powder-consolidation equipment specifically. Wider HIP demand is rising: CISRI-HIPEX reports over 30 machine sales in 2026; Wallwork, Kittyhawk, Bodycote, ITS Bilbao and OWL announced added vessels in 2025-26. (Inferred from trade-press capacity additions; no disk-powder equipment forecast found.) [hypothesis] <https://www.metal-am.com/cisri-hipex-expands-hip-service-network-and-reports-over-30-machine-sales-in-2026/>
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Kobe Steel (Kobelco isostatic presses) (TSE:5406)
4. **Capacity**: Unknown. Only anecdotal: CISRI-HIPEX says over 35 presses installed in China (largest HIPEX 1850: 1,690 mm x 3,500 mm, 1,300 C, 140 MPa); AVIC Chuanxi Machine reportedly contracted a 2.4 m x 3.5 m vessel (world's largest). (Search snippets (metal-am.com, chyxx.com) not opened.) [hypothesis] <https://www.chyxx.com/industry/1250851.html>
5. **Capacity expansions**: Wallwork (UK, private); Second Quintus HIP commissioned late 2025, doubling HIP capacity (service, not powder equipment); completed [hypothesis] <https://www.metal-am.com/wallwork-to-highlight-expanded-hip-capacity-at-formnext/>; Bodycote (LSE:BOY); Adding large HIP vessel at Ohio sites; over EUR 20 million at Magny-Cours, France; announced [hypothesis] <https://www.heattreattoday.com/hip-capacity-expansion-targets-aerospace-demand/>
6. **Qualification and lead times**: Pressure-equipment certification (ASME/PED or Chinese special-equipment licence), furnace temperature uniformity per AMS 2750, and customer/Nadcap acceptance of the HIP cycle and can-weld process for each disk powder route. Lead time not found (hypothesis: 12-24 months for large vessels).; lead time Unknown; hypothesis 12-24 months [hypothesis]
7. **Substitutes**: Hot extrusion of canned powder (no HIP) - already the standard route for many disk alloys: High; used in parallel [hypothesis]; Cast-and-wrought superalloy disks (no powder, no HIP): Medium; lower temperature capability, only for some disks [hypothesis]; Spark plasma / field-assisted sintering: Low for large billets [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Large pressure-vessel forgings and wire winding for HIP vessels (component; constrained: unknown); Molybdenum or graphite hot zones, argon compressors and controls for HIP (component; constrained: unknown)
10. **Expansion equipment**: HIP toll processing services (Bodycote, Wallwork, Kittyhawk, ITS, OWL) (service; constrained: unknown); Heavy extrusion and forging presses (equipment; constrained: yes)

### L4 Hot isostatic presses and gas-pressure sintering furnaces for ceramics (`hip-gps-ceramic-sintering`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Gas-pressure sintering (GPS) furnaces (about 1,800-2,100 C, up to roughly 10 MPa nitrogen, graphite hot zone) and sinter-HIP or HIP units (roughly 100-200 MPa argon), sized for batches of silicon nitride bearing-ball blanks. Output must meet aerospace bearing-ball standards such as ASTM F2094. Hypothesis, from general knowledge.
2. **Demand growth to 2030**: Unknown. Demand follows silicon nitride ball and substrate capacity additions, a small niche. No source quantifies it. (No equipment order or market-size source found.) [unknown]
3. **Makers**: 5 makers: 1 keep_flagged, 4 not_checked; listed: Kobe Steel (Kobelco Machinery, isostatic pressing) (TSE:5406), PVA TePla AG (XETRA:TPE)
4. **Capacity**: Unknown. No unit-output figures found for any builder. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace itself is not aerospace-qualified. The ball maker must qualify the process (temperature, pressure and atmosphere cycle) with the bearing maker and engine OEM, so changing furnaces means requalifying. Lead time for large pressure vessels is typically many months (hypothesis). [hypothesis]
7. **Substitutes**: Hot pressing or spark plasma sintering for small lots: Low to medium for balls. Shape and throughput are limited. [hypothesis]; Sinter-HIP (combined vacuum sinter and HIP cycle) in place of separate GPS: High. It is a variant, not a true substitute, and uses the same equipment makers. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Silicon nitride powder (material; constrained: unknown); Graphite heaters, insulation and high-pressure vessel steel forgings (component; constrained: unknown); High-pressure argon and nitrogen compressors (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 Investment casting waxes and core binders (`investment-wax-binders`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Filled and unfilled pattern waxes (blends of paraffin, microcrystalline wax, natural waxes such as carnauba/montan, resins, polymers; filled with polystyrene or terephthalic-acid fillers), runner/gating waxes, soluble/core waxes, plus the organic binder (wax, thermoplastic or thermoset) used in ceramic-core injection moulding. Supplied as pellets, pastilles, slabs, billets or pucks to casting houses (PCC, Howmet, Doncasters, Chromalloy, etc.)
2. **Demand growth to 2030**: Not found. Tracks aero and IGT casting output (engine builds, LEAP, GE9X, aeroderivatives); no sourced wax-specific growth figure (No primary source found for wax or binder volumes; wax demand proportional to cast part count and largely recycled/reclaimed) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no maker discloses aerospace wax or binder capacity (No public data found) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Casting houses and engine OEMs control wax grade by process specification (shrink, ash content, viscosity, filler type, reclaim compatibility); a change of wax requires re-validation of die dimensions and shell burnout, typically a part-process requalification. Core binders are qualified within the core-making specification. Lead time unknown.; lead time unknown (months for process requalification, hypothesis) [hypothesis]
7. **Substitutes**: Additively manufactured (stereolithography or 3D-printed) patterns in resin/wax-like materials; direct ceramic-shell 3D printing: Used for prototypes and low volume; Stratasys 20-F cites SLA investment-casting patterns; not displacing injected wax in high-volume blade production (hypothesis) [hypothesis]; Alternative core binders (ethyl-silicate, thermoplastic vs. thermoset systems) and reclaimed/recycled wax: Reclaim is standard practice and reduces purchase volume; binder choice is tied to core process [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Paraffin, microcrystalline and Fischer-Tropsch wax base stocks (raw_material; constrained: no; terminal: Commodity refinery by-product); Wax fillers and resins (polystyrene, terephthalic acid, hydrocarbon resins, carnauba) (chemical; constrained: unknown; terminal: Commodity chemicals)
10. **Expansion equipment**: Wax injection presses and pattern-assembly equipment (equipment; constrained: unknown)

### L4 MCrAlY bond coat powders and platinum-aluminide coatings (`mcraly-bond-coats`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: (a) Gas-atomised MCrAlY alloy powders (Ni, Co or NiCo base with Cr, Al, Y, sometimes Re, Ta, Hf, Si), tight size cuts (roughly 5-25 or 10-45 micron) for vacuum/low-pressure plasma spray or HVOF, plus ingots/cathodes for EB-PVD; (b) platinum-aluminide diffusion coatings: electroplated platinum then pack-cementation or vapour-phase aluminising, plus aluminide pack powders and masking materials. Each is approved per OEM coating specification.
2. **Demand growth to 2030**: Not found as a stand-alone figure; tracks hot-section parts and repair demand (new LEAP/GE9X/GE90 builds plus shop visits). Specific growth unknown. (No source located for MCrAlY/Pt-aluminide market size; own inference only.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown (no maker discloses MCrAlY powder or Pt-aluminide capacity). (No capacity disclosures found in SEC or search results.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: OEM specification approval (GE, RR, Safran, P&W) of powder chemistry and size distribution, Nadcap accreditation for coating shops (chemical processing/thermal spray), lot traceability. Some Re/Ta-bearing MCrAlY grades are sold only to OEM-approved users (Hoganas product page).; lead time Unknown; typically many months to years per programme (hypothesis). [hypothesis] <https://www.hoganas.com/en/powder-technologies/surface-coating/products/vps-lpps/mcraiy/>
7. **Substitutes**: MCrAlY versus Pt-aluminide are partial substitutes for each other depending on part and TBC method: Only per part and with OEM re-qualification [hypothesis]; Palladium, ruthenium or Pt-free aluminide (Ni-aluminide) bond coats: Exist in the literature and some repair use; requalification needed [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Powder-metal superalloy (gas-atomized nickel powder) (material; constrained: unknown); Platinum (electroplating salts and anodes) (raw_material; constrained: unknown; terminal: yes); Yttrium (metal for MCrAlY) (raw_material; constrained: yes; terminal: yes)
10. **Expansion equipment**: Gas atomisers (equipment; constrained: unknown); VPS/LPPS, HVOF and EB-PVD coating equipment (equipment; constrained: unknown)

### L4 PAN precursor fibre and acrylonitrile (from propylene and ammonia) (`pan-precursor-acrylonitrile`)

Claims by class: verified 2, hypothesis 8 | priority medium

1. **Product**: Aerospace-grade PAN precursor tow: acrylonitrile-based copolymer (typically about 95-99% acrylonitrile with itaconic acid, methyl acrylate or similar comonomer), spun as small tow (3K-12K filaments) for aerospace or large tow for industrial use, wound on spools, with tightly controlled molecular weight, filament diameter and low metal-ion content. Feedstock is polymer-grade liquid acrylonitrile from the Sohio ammoxidation of propylene. Exact aerospace precursor specs are proprietary (hypothesis, own knowledge).
2. **Demand growth to 2030**: PAN-based carbon fibre market about USD 4.63bn in 2025 to USD 6.59bn by 2030 (about 7% a year). Aerospace and engine is the slowest-growing segment: Hexcel commercial aerospace sales fell 4.0% in 2025. (Market-research press-release snippet (unopened) plus Hexcel 10-K for the aerospace data point.) [hypothesis] <https://www.marketsandmarkets.com/PressReleases/pan-based-carbon-fiber.asp>
3. **Makers**: 15 makers: 1 keep, 11 keep_flagged, 3 not_checked; listed: Hexcel Corporation (NYSE:HXL), Toray Industries (TSE:3402), Teijin Limited (Toho Tenax) (TSE:3401), Mitsubishi Chemical Group (Grafil / Pyrofil) (TSE:4188), Syensqo (ex Cytec/Solvay) (Euronext Brussels:SYENS), HS Hyosung Advanced Materials (KRX:298050)
4. **Capacity**: Global PAN precursor capacity about 450,000 t in 2025, China above 50%; Jilin Chemical Fibre about 120,000 t. A second report claims Jilin and Bluestar hold up to 70% of global capacity, which conflicts and is not used. (Single report snippets, unopened, conflicting; no maker-level capacity for Hexcel, Toray, Teijin or Mitsubishi Chemical found.) [hypothesis] <https://faxiangongchang.com/en/reports/china-carbon-fiber-2026>
5. **Capacity expansions**: HS Hyosung Advanced Materials (KRX:298050); Carbon fibre capacity reported rising from about 6,500 t to about 14,000 t by end 2025, target 24,000 t by 2028 with about KRW 1 trillion; industrial not aerospace grade.; adds about 7,500 t by end 2025; 24,000 t total by 2028; capex about KRW 1 trillion; 2025-2028; announced [hypothesis] <https://www.inews24.com/view/1540471>; Jilin Chemical Fibre; Reported about 70,000 t carbon fibre capacity, projected above 100,000 t by 2026; precursor about 120,000 t; adds 30,000+ t carbon fibre (projection); capex unknown; to 2026; announced [hypothesis] <https://faxiangongchang.com/en/reports/china-carbon-fiber-2026>
6. **Qualification and lead times**: Engine OEMs qualify the finished fibre/prepreg to their own material specifications, which freezes the precursor recipe, spinning line and furnace; any change of supplier, comonomer, solvent or line forces re-qualification of fibre and composite parts. Hence aerospace precursor is almost always captive to the fibre maker.; lead time Re-qualification typically takes years; a new precursor/fibre line takes about 2-3 years to build and tune (hypothesis, own knowledge). [hypothesis] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
7. **Substitutes**: Pitch- or rayon-based carbon fibre precursors: Low for engine blades; PAN is about 90% of carbon fibre and has the best tensile strength (hypothesis). [hypothesis]; Bio-based acrylonitrile (Trillium, backed by HS Hyosung Advanced Materials): Same molecule so a drop-in feedstock in principle, but fibre requalification still needed; early stage (Korean press, 2025). [hypothesis]; Titanium or other non-composite fan blades: Only by redesigning the engine; heavier and costlier. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage signal found. Hexcel says it increased PAN and carbon fibre capacity in recent years, and its 2025 commercial aerospace sales fell 4.0%. [verified] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>; Pricing: Hexcel hedges propylene (principal component of acrylonitrile) with swaps, so the input is exposed to petrochemical cycles; no evidence of precursor price increases. [verified] <https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm>
9. **Inputs (suppliers to the makers)**: Propylene and ammonia (raw_material; constrained: no; terminal: Commodity feedstock); Spinning solvents (DMSO, DMAc, DMF, zinc chloride, sodium thiocyanate), comonomers (itaconic acid, methyl acrylate) and spin finish (chemical; constrained: unknown)
10. **Expansion equipment**: Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines (equipment; constrained: unknown)

### L4 Spray-drying and plasma densification equipment for YSZ and EBC powder (`plasma-spray-powder-agglomeration`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Spray dryers, sintering furnaces and plasma spheroidisation/densification units that turn fine oxide powders (7-8% yttria-stabilised zirconia, ytterbium/yttrium silicate EBC) into free-flowing spray-grade powder of roughly 10-125 micron granules
2. **Demand growth to 2030**: Unknown for the equipment; powder demand follows engine builds and CMC/EBC adoption (No source found) [unknown]
3. [note kept private]
4. **Capacity**: Unknown (No data found; powder lines are small batch operations) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The powder, not the machine, is qualified by each engine OEM and coater (Nadcap-type approval, per-programme specification). Changing the powder process line triggers requalification. Lead times not found. [hypothesis]
7. **Substitutes**: Buy finished powder from Oerlikon Metco, Saint-Gobain or Hoganas instead of building lines: High for coaters; the powder makers already own the equipment [hypothesis]; Suspension or solution-precursor plasma spray (SPS/SPPS), which skips agglomerated powder: Low to medium; still developmental for engine hardware [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Zirconia and zircon feedstock (raw_material; constrained: no); Yttria and ytterbia rare-earth oxides (raw_material; constrained: yes; terminal: Mined and separated raw material)
10. **Expansion equipment**: unknown [unknown]

### L4 Polycarbosilane preceramic polymer and chlorosilane feedstock (`polycarbosilane-precursor`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Polycarbosilane (PCS) and polytitanocarbosilane-type preceramic polymers, spinnable, low-oxygen grades (melt-spinnable, softening point roughly 200-250 C, molecular weight about 1,000-2,000), made from chlorosilane (dimethyldichlorosilane / methylchlorosilane) feedstock via sodium dechlorination to polysilane then thermal rearrangement (Yajima process), or by Kumada rearrangement. Delivered as resin or fed directly into in-house spinning lines.
2. **Demand growth to 2030**: Not found as a primary-sourced figure. Demand follows SiC fibre for CMCs (GE9X, LEAP shrouds, GE Vernova HA/LM turbines); directionally several-fold growth in fibre from 2024 to 2030 per management ramp plans. (Market-research pages found by search give vague CAGR claims without checkable method; no primary source read. Treat as unknown.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/silicon-carbide-fiber-market>
3. **Makers**: 7 makers: 2 keep_flagged, 5 not_checked; listed: Nippon Carbon Co., Ltd. (TSE:5302), UBE Corporation (TSE:4208)
4. **Capacity**: Unknown. No maker discloses polycarbosilane tonnage; capacity is implicit in SiC fibre capacity (GE/NGS Huntsville plant announced for 2018 start; NGS second plant in Toyama built 2016 per search summary). (No SEC or primary data found; precursor is captive.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Precursor lot must meet fibre-maker specs for oxygen content, molecular weight distribution, softening point and metal/halide impurity; fibre then must be qualified into CMC parts under engine OEM and FAA/EASA certification (typically multi-year). Because the polymer is captive, qualification is effectively that of the fibre line.; lead time Unknown; fibre and CMC qualification measured in years (hypothesis). [hypothesis]
7. **Substitutes**: Alternative SiC fibre routes with no polymer step: CVD SiC monofilament (Specialty Materials / Textron), or fibre from other polymers (Tyranno polytitanocarbosilane, Chinese KD/Zerafiber polymers); all still rely on a preceramic polymer except CVD fibres: CVD monofilament is thick and unsuitable for woven CMC plies in GE's designs; practically low near-term substitutability. [hypothesis]; Oxide-oxide CMC fibres (Nextel alumina-silica, 3M) for cooler parts: Works for exhaust and nozzle parts only, not turbine hot-section shrouds and blades. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Chlorosilanes (dimethyldichlorosilane, methylchlorosilanes) for polysilane synthesis (chemical; constrained: no; terminal: Commodity silicone intermediate.); Sodium metal and reagents for Wurtz-type dechlorination (chemical; constrained: unknown; terminal: Commodity metal reagent.)
10. **Expansion equipment**: High-pressure autoclave reactors and inert-atmosphere polymerisation equipment (equipment; constrained: unknown)

### L4 Powder sieving, classification and inclusion-detection (clean-room handling, X-ray, electron-beam sampling) (`powder-screening-inspection`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: Inert-gas, clean-room powder sieving and classification lines (typically sub-150 micron cut for disk alloys such as Rene 88DT, ME3, Rene 104, Alloy 10, N18, U720), plus inclusion-detection: electrostatic or electromagnetic separators, CT or X-ray on loose powder and cans, electron-beam button melting, and ultrasonic and etch inspection of billet. Process-controlled and qualified per customer specification (for example GE and Pratt and Whitney powder-cleanliness specs), not an off-the-shelf standard.
2. **Demand growth to 2030**: Unknown as a separate number. Demand follows powder-metal disk output, which rises with engine deliveries (LEAP, GE9X, GEnx rate increases) and with powder-based additive manufacturing. No source found giving a growth figure for screening equipment. (No source found in the single web search or SEC search.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. Capacity is embedded in each powder maker's plant. One datapoint: Amaero (titanium powder, not nickel) commissioned a custom titanium powder sieving system in August 2026 that, with a third atomizer, roughly doubled titanium throughput. (Amaero 10-Q for the quarter ended 2026-09-30, company statement about its own plant.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>
5. **Capacity expansions**: Amaero Inc. (NASDAQ/ASX: AMRO); Custom titanium powder sieving system plus third EIGA atomizer at McDonald, Tennessee; adds about 100% titanium throughput increase; capex unknown; June to August 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>
6. **Qualification and lead times**: Powder cleanliness is qualified at the disk-maker level: customer-approved process, inclusion-count limits on test samples, and seeded-defect proof. Equipment itself is not separately qualified, but a change in screening process normally requires re-qualification of the powder and disk with the engine maker, typically many months to years. Not verified from a primary source.; lead time Unknown; engine-maker disk requalification commonly 1 to 3 years (hypothesis). [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11275037>
7. **Substitutes**: Gas-flow density separation of oxide contaminants from superalloy powder (patent US 12703008), electromagnetic separation, CT of loose powder: Complement rather than replacement; emerging, not yet confirmed as qualified in production. [hypothesis]; Cast-and-wrought or spray-formed disk alloys (avoid powder entirely): Used for cooler disks, but hottest-section disks need powder strength; not a drop-in substitute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Powder-metal superalloy powder (parent, same node) (material; constrained: yes)
10. **Expansion equipment**: Industrial ultrasonic and vibratory sieving machines (Russell Finex, Retsch, Sweco, Haver, Kason) (equipment; constrained: unknown); Industrial X-ray and CT inspection systems for powder, cans and billet (equipment; constrained: unknown); Electron-beam button melting and metallography labs and SEM analysis (equipment; constrained: unknown)

### L4 Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners (`rhenium-hafnium-refining-equipment`)

Claims by class: hypothesis 5, unknown 2 | priority low

1. **Product**: Plant equipment: wet scrubbers and strong-base ion-exchange columns for perrhenate recovery; evaporator/crystalliser for ammonium perrhenate; hydrogen reduction furnaces for rhenium powder; Zr/Hf liquid-liquid solvent-extraction mixer-settler or pulsed-column trains; vacuum or electron-beam melting furnaces and iodide crystal-bar cells for hafnium. Target products: ammonium perrhenate (>99.99%), rhenium pellets/powder 99.99%, hafnium sponge/crystal bar with low Zr.
2. **Demand growth to 2030**: Not available for the equipment itself; demand is derived from rhenium and hafnium demand (single-crystal blades for aero and land gas turbines), which is growing with engine and data-center turbine output. No quantified figure found. (No source found for equipment demand; only the parent node's qualitative claim of 2025-26 price rises.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. Not a capacity-limited product; supply of rhenium (~40 t/yr nameplate at largest producer per parent map record) is limited by feedstock. (Parent record constraint text; no equipment-maker capacity data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: No formal customer qualification for equipment; the output metal must meet aerospace superalloy master-alloy purity specs (e.g. low Zr in hafnium, 99.99% rhenium). Equipment needs materials resistant to hot acid/perrhenate, radiological controls for Zr/Hf feed (nuclear-grade), and process engineering by the owner. Lead time for a new roaster-gas recovery circuit or SX train is hypothesised at 18-36 months including permitting.; lead time hypothesis: 18-36 months [hypothesis]
7. **Substitutes**: Buy rhenium/hafnium from existing producers instead of building recovery: Default route; no equipment needed but no new supply either [hypothesis]; Recycle rhenium from scrap superalloy and catalyst (re-processing plants, e.g. Rhenium Alloys, Molymet, Centerra): Already significant; uses similar ion-exchange and hydrogen reduction equipment [hypothesis]; Low-rhenium or rhenium-free superalloys (e.g. CMSX-4 Plus alternatives, René N500) for blades: Possible over years; needs engine requalification [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Parent map record reports rhenium price +90% in 2025 and hafnium prices multiplied since 2022; no equipment shortage found. Real constraint is feedstock, not equipment. [hypothesis] <https://www.sec.gov/Archives/edgar/data/101829/000010182926000006/rtx-20251231.htm>
9. **Inputs (suppliers to the makers)**: Molybdenite concentrate roaster off-gas (rhenium feedstock) (raw_material; constrained: yes; terminal: By-product raw material of copper-molybdenum mining); Nuclear-grade zirconium feed (hafnium source) (raw_material; constrained: yes; terminal: By-product feedstock); Strong-base ion-exchange resins (material; constrained: no)
10. **Expansion equipment**: Vacuum, hydrogen and electron-beam furnaces (equipment; constrained: no); Hydrometallurgy and solvent-extraction plant engineering (service; constrained: no)

### L4 Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) (`rhenium-moly-roaster-recovery`)

Claims by class: verified 2, hypothesis 9 | priority high

1. **Product**: Ammonium perrhenate (APR, catalytic or metallurgical grade, about 69% Re) and rhenium metal pellets or powder (99.99% Re) for superalloy melters and catalyst makers
2. **Demand growth to 2030**: No quantified 2030 forecast found. Superalloy use (about 70% of demand per a 2026 SEC technical report) tracks engine and gas-turbine build rates, which are rising. (USGS: world output about 81 t in 2025 (+1%) while price rose 78-90%, which shows demand outrunning inelastic supply. The 2030 growth number itself is unknown.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>
3. [note kept private]
4. **Capacity**: World output about 81 t in 2025 (USGS snippet). Molymet nameplate about 40 t/yr, roughly half of world supply. Other makers unquantified. (Both figures are from a search snippet of USGS Mineral Commodity Summaries; I could not open the PDF.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rhenium.pdf>
5. **Capacity expansions**: Molymet and Maritime House (Canada); MOU to partner on recycling rhenium-bearing materials into APR and rhenium metal; announced [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2781413-molymet-maritime-house-sign-re-recycling-mou-update>; Centerra Gold (Langeloth); Langeloth facility has the ability to produce and sell ammonium perrhenate and rhenium metal pellets as by-products; no expansion found; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1854640/000110465926033394/tm261243d1_ex99-1.htm>
6. **Qualification and lead times**: Superalloy melters qualify rhenium by purity (typically 99.99% metal, with controlled sulphur, oxygen and trace-element limits), form (pellet, powder, APR) and lot traceability. Alloy-specific approval by engine makers applies at the melt stage, not the rhenium stage. APR for catalysts needs separate purity grades.; lead time Unknown. A new recovery circuit needs a roaster feed of molybdenite, so lead time is set by building plant on an existing roaster. Estimated 1-3 years (hypothesis). [hypothesis]
7. **Substitutes**: Lower-rhenium or rhenium-free single-crystal alloys (for example CMSX-4 Plus variants, ruthenium-bearing alloys, first-generation SX grades): Partial. Engine makers have cut rhenium content, but the highest-temperature blades need it, and qualified engine alloys cannot be changed quickly. [hypothesis]; Recycled rhenium from superalloy scrap and spent Pt-Re catalysts (Molymet and Maritime House MOU reported by Argus): Already a significant secondary source. Limited by scrap volumes and engine overhaul cycles. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Molybdenite concentrate from copper-moly mines (raw_material; constrained: yes; terminal: yes)
10. **Expansion equipment**: Ion-exchange resins and scrubbing equipment for rhenium capture (equipment; constrained: unknown)

### L4 High-purity silicon nitride powder (`si3n4-powder`)

Claims by class: management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Alpha-rich Si3N4 powder, sub-micron, low oxygen and metals, with yttria/alumina sintering aids, for HIP or gas-pressure-sintered bearing balls. Imide route (purest) or silicon direct nitridation plus milling (cheaper). Grade details are hypothesis.
2. **Demand growth to 2030**: Unknown for bearing grade. One report: total Si3N4 powder USD 92.24M (2025) to 108.30M (2032), CAGR 2.32%. AMB substrate demand is the faster competing use. (Market-research snippet, not opened) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silicon-Nitride-Powder-Research-41809163>
3. **Makers**: 5 makers: 3 keep_flagged, 2 not_checked; listed: UBE Corporation (TSE:4208), Denka Co., Ltd. (TSE:4061), AlzChem Group AG (Xetra:ACT)
4. **Capacity**: Unknown. UBE says its new plant lifts silicon nitride capacity to about 1.5x. No tonnage found. [unknown] <https://ube-ind.co.jp/ube/en/news/2023/20230713_01.html>
5. **Capacity expansions**: UBE Corporation; New silicon nitride plant, capacity about 1.5x; 2H FY2025; announced [management_projection] <https://ube-ind.co.jp/ube/en/news/2023/20230713_01.html>
6. **Qualification and lead times**: Bearing makers qualify powder lot and source against aerospace ball specs (flaw size, fatigue life); lead time likely 1-2 years (hypothesis). [hypothesis]
7. **Substitutes**: Steel balls (all-steel hybrid-free bearings): Feasible but loses speed and weight benefits [hypothesis]; Chinese direct-nitridation powder replacing Japanese imide powder: Plausible for lower grades, unproven for aero [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Parent node cites an unverified vendor-blog claim of 70-80% China share; no primary source found. [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silicon-Nitride-Powder-Research-41809163>
9. **Inputs (suppliers to the makers)**: High-purity silicon metal powder (raw_material; constrained: no; terminal: yes); Silicon tetrachloride and ammonia (chemical; constrained: no; terminal: yes)
10. **Expansion equipment**: High-temperature nitriding and milling equipment (equipment; constrained: unknown)
- Import warning: si3n4-powder.substitutes[0]: no class; treated as hypothesis
- Import warning: si3n4-powder.substitutes[1]: no class; treated as hypothesis

### L4 VIM remelt feedstock and master alloy for atomization (`superalloy-master-alloy`)

Claims by class: verified 1, calculated 1, management_projection 2, hypothesis 7, unknown 2 | priority medium

1. **Product**: Vacuum-induction-melted (VIM) nickel superalloy bar/ingot of disk-powder grade (e.g. Rene 88DT, Rene 95, ME3/LSHR, N18, Udimet 720, Inconel 718/718Plus, Waspaloy), chemistry-certified 'master heat' or 'remelt stock' that is re-melted in a gas atomizer (VIGA/EIGA). Supplied as 100-500 kg round electrodes/bars or 3-10 t heats, with very low oxygen, nitrogen, sulphur and tramp elements (ppm level), under AMS and engine-maker (GE S-/P&W PWA/RR RRP) specifications.
2. **Demand growth to 2030**: Not found as a published figure for this specific feedstock. Derived demand follows jet-engine disk and power-turbine casting output; engine OEMs guide to roughly high-single to low-double digit annual aerospace superalloy volume growth, and Carpenter sizes its Athens, AL VIM addition to meet that growth. Treat any percentage as unknown. (No primary source states a CAGR for master-alloy feedstock. Carpenter's Feb 2025 investor update says it operates 7 VIM furnaces with customer qualifications and is adding another VIM plus remelt at Athens, AL, implying demand above existing melt capacity.) [unknown] <https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm>
3. **Makers**: unknown [unknown]
4. **Capacity**: Not disclosed in tonnes for master-alloy feedstock specifically. Known VIM assets: Carpenter 7 VIM furnaces (plus 1 under plan at Athens, AL); ATI VIM at Monroe NC, Bakers NC, Richland WA (Monroe adding a further furnace) and Lockport NY (nickel); DPC building greenfield superalloy plant in Auburn AL. No world total found. (Furnace counts are filing-stated; tonnage is not. Hypothesis: global aerospace-grade VIM nickel capacity is held by roughly 10-15 melt shops.) [unknown] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
5. **Capacity expansions**: Carpenter Technology (NYSE:CRS); New VIM furnace plus additional remelt capacity at Athens, AL; high-purity melt for aerospace; adds Not quantified in the slide; 'capacity estimates dependent on product mix'; capex Not captured; Announced Feb 2025; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm>; DPC Holdings / Doncasters (NYSE:DPC); Greenfield superalloy facility in Auburn, Alabama (internal supply to IGT castings, some aerospace); adds Not stated; capex ~$50M per engine map record (not re-verified); Under construction as of Q3 2026 10-Q; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm>; ATI (NYSE:ATI); Fifth VIM furnace at Monroe, NC (per map record; not re-verified in the 10-K text I read); adds Not stated; capex Unknown; Unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
6. **Qualification and lead times**: Each melter and each alloy chemistry is approved by the engine OEM (GE, Pratt & Whitney, Rolls-Royce, Safran) and, for powder, by the disk forger and atomizer; includes heat-by-heat chemistry, gas (O/N/H) limits, trace-element control, melt-practice freeze, and often NADCAP-accredited testing. Powder-contamination events (2023 P&W GTF recall) tightened inclusion screening.; lead time Typically 1-3 years to qualify a new furnace or new source; hypothesis, not found in a primary source. [hypothesis] <https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm>
7. **Substitutes**: Buy pre-atomized powder instead of making master alloy in-house (or vice-versa: in-house melt-and-atomize): Moves the bottleneck, not removes it; either way a VIM melt is needed. [hypothesis]; Cast-and-wrought disk alloys (718, Waspaloy) instead of powder disks: Lower temperature limit; feasible only for cooler stages, not a drop-in for hottest disks. [hypothesis]; Revert (recycled returned scrap) blended into virgin heats to reduce virgin-element need: Already standard, limited by spec caps on revert fraction in critical rotating parts. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Carpenter is adding high-purity VIM and remelt capacity at Athens, AL because current qualified melt capacity is insufficient for aerospace growth. (2025-02-18) [management_projection] <https://www.sec.gov/Archives/edgar/data/17843/000001784325000007/crs-investorupdateeventp.htm>; Shortage: Universal Stainless premium (VIM) alloy sales rose about 61% in Q2 2024 vs Q2 2023 ($20.7M vs $12.9M), with aerospace sales $68.6M vs $51.3M, showing strong premium-melt demand. (2024-07-31) [calculated] <https://www.sec.gov/Archives/edgar/data/931584/000143774924023991/ex_683048.htm>; Shortage: Market-research summary (unverified) cites VIM/VAR infrastructure bottlenecks and a Carpenter Reading PA premium melt phase 2 delay to H2 2027. (2026-12) [hypothesis] <https://datahorizzonresearch.com/casting-superalloy-ingot-market-72563>; Pricing: No primary evidence found of master-alloy-specific price increases, allocation or prepayments. Nickel-alloy surcharges pass through raw-material cost; premium alloys carry higher margin (hypothesis). (2024-07-31) [hypothesis] <https://www.sec.gov/Archives/edgar/data/931584/000143774924023991/ex_683048.htm>
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: unknown [unknown]

### L4 Superalloy revert and scrap (returned foundry scrap, machining turnings) (`superalloy-scrap-revert`)

Claims by class: verified 2, hypothesis 4, unknown 1 | priority medium

1. **Product**: Segregated, grade-certified nickel/cobalt superalloy returns (for example Inconel 718, Waspaloy, Rene-type and CMSX-type chemistries) as solid revert (gates, risers, rejected castings, forging offcuts) and cleaned or briquetted turnings, with heat-lot traceability, chemistry certificate and contamination limits set by the engine OEM and melter specifications.
2. **Demand growth to 2030**: No quantified forecast found; demand follows superalloy melt volume and engine and power-turbine casting output, both expected to rise. (One 2026 academic study (via search snippet) expects titanium and nickel superalloy aerospace waste to grow over the next two decades. No number read.) [hypothesis] <https://asm.confex.com/asm/aero26/webprogram/Paper65205.html>
3. [note kept private]
4. **Capacity**: Unknown. No tonnage of revert generated or reprocessed found. (Revert is internal to melters and foundries; no filing quantifies it. A 1980s US Bureau of Mines study said about 70 percent of processed superalloy scrap in 1986 was recycled into the same superalloy (historical, snippet).) [unknown] <https://www.tms.org/Superalloys/10.7449/1988/Superalloys_1988_367_376.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Grade segregation, heat-lot traceability, cleaning and chemistry certification; engine OEM and melter limits on revert fraction per alloy; processors must be approved by the melter or OEM (closed-loop or tolling). Lead time not found.; lead time unknown [hypothesis] <https://www.rolls-royce.com/media/our-stories/discover/2017/revert.aspx>
7. **Substitutes**: Virgin nickel, cobalt and master alloys: Fully feasible technically but costlier and exposed to nickel/cobalt/rhenium price and supply; revert cannot be fully replaced without raising melt cost. [hypothesis]; Powder-route recycling (e.g. Continuum Powders, 6K turning scrap into powders): Emerging; serves additive manufacturing rather than cast ingot feed. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Howmet states customers failing to return titanium revert can raise purchased titanium at inflated cost, showing revert return is a commercial lever (titanium, not nickel). [verified] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm>; Shortage: ATI lists nickel-, titanium-bearing scrap among principal raw materials and says scrap, nickel, hafnium and cobalt costs have been volatile. [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>
9. **Inputs (suppliers to the makers)**: Nickel, cobalt, rhenium primary metals (raw_material; constrained: unknown; terminal: Commodity raw material)
10. **Expansion equipment**: Vacuum induction melting furnaces (equipment; constrained: yes)
- Import warning: superalloy-scrap-revert.substitutes[0]: no class; treated as hypothesis
- Import warning: superalloy-scrap-revert.substitutes[1]: no class; treated as hypothesis

### L4 Titanium sponge (Kroll process) and TiCl4 (`titanium-sponge`)

Claims by class: verified 3, management_projection 2, hypothesis 8, unknown 1 | priority high

1. **Product**: Kroll-process titanium sponge, aerospace/rotating-grade (low oxygen, iron, chlorine, magnesium and nitrogen; low hardness; no high-density or hard-alpha inclusion risk), plus metal-grade TiCl4 (distilled, vanadium-free) as feedstock. Delivered as crushed sponge in drums for electrode pressing and VAR melting.
2. **Demand growth to 2030**: Not quantified from a primary source. Qualitative: sponge demand described as robust on aircraft recovery; Toho reportedly scaled back its aerospace titanium demand forecast (Argus, date not verified). No tonnage CAGR found. (Rio Tinto 6-K Jan 2024 says sponge demand remains robust on aircraft recovery. Argus headline 'Japan's Toho scales back aerospace Ti demand forecast' seen only as a title in search results, not read.) [unknown] <https://www.sec.gov/Archives/edgar/data/863064/000162828024001327/ex01_4qresults.htm>
3. [note kept private]
4. **Capacity**: Not found as a verified global total. Known items: Osaka Titanium Amagasaki 40,000 t/yr rising to 50,000 t/yr by FY2027; ATTM (Saudi) nameplate 15,600 t/yr with about 12,000 t made in 2025 (one report); Saudi output 15,000 t in 2024 per Argus citing USGS. Toho Titanium capacity could not be confirmed. China plus Russia described as about 75-80% of global sponge capacity (IperionX). (Figures come from search snippets and IperionX statements, not read primary company documents. Aerospace-approved share is much smaller than total.) [hypothesis] <https://news.metal.com/fr/newscontent/103813207-Osaka-Titanium-Boosts-Expansion-Budget-to-%C2%A539B-Amid-Rising-Costs-Aims-for-2027-Completion>
5. **Capacity expansions**: Osaka Titanium Technologies; Amagasaki sponge expansion +10,000 t/yr (40,000 to 50,000); budget raised from about 33 to 39 billion yen on 13 March 2026; adds 10,000 t/yr; capex about JPY 39 billion (revised from about 33 billion); completion end FY2027 (March 2028); under_construction [hypothesis] <https://news.metal.com/fr/newscontent/103813207-Osaka-Titanium-Boosts-Expansion-Budget-to-%C2%A539B-Amid-Rising-Costs-Aims-for-2027-Completion>; ATTM (AMIC / Toho Titanium JV, Yanbu, Saudi Arabia); New sponge plant next to Tronox Yanbu TiCl4 supply; ramping toward 15,600 t/yr nameplate; adds 15,600 t/yr nameplate; capex unknown; ramp-up 2023-2026; completed [hypothesis] <https://www.metalnomist.com/2026/05/attm-titanium-sponge-operations.html>; IperionX (substitute route, not sponge); US titanium powder production; submitted DoD consortium proposal covering titanium supply chain and sponge substitutes; adds unknown; capex unknown; proposal Oct 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1898601/000114036126041117/ef20084556_ex99-1.htm>
6. **Qualification and lead times**: Each engine OEM (GE Aerospace, Rolls-Royce, Pratt & Whitney, Safran) qualifies sponge sources for rotating-grade use; a new source must pass long melt, forging and fatigue test programmes, and each downstream melter (ATI, Howmet, PCC/Timet, VSMPO) must also approve it, often per plant and per process change. Qualification described by the brief as 3-5+ years. Chinese sponge is reported not qualified for critical rotating aerospace uses.; lead time 3-5+ years qualification (brief; not independently verified); new sponge plants take years to build and ramp (ATTM still ramping); Osaka expansion about 2 years to FY2027. [hypothesis] <https://www.metalnomist.com/2026/05/attm-titanium-sponge-operations.html>
7. **Substitutes**: Recycled titanium scrap/revert in the melt: Limited for rotating parts: scrap must be traceable and clean; reduces but does not remove sponge need. [hypothesis]; IperionX HAMR: titanium powder from titanium hydride or scrap, bypassing sponge and ingot; DoD funding sought: Early commercial; not qualified for rotating engine parts. [management_projection]; Other reduction routes (Armstrong, FFC electrolytic, Metalysis, sodium reduction): Pilot scale only; not qualified for rotors. [hypothesis]; Redesign with nickel alloys, composites or steel: Weight and temperature penalties; no practical substitute for fan/compressor rotating parts in a certified engine. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Howmet 10-K: depends on limited or sole source suppliers for titanium sponge and specialised metal alloys. (2026-02-12) [verified] <https://www.sec.gov/Archives/edgar/data/4281/000000428126000012/hwm-20251231.htm>; Shortage: ATI 10-K: sponge sourced from Japan, Kazakhstan, Saudi Arabia and China; sponge cost volatile; foreign sourcing risk. (2026-02-20) [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>; Shortage: IperionX 20-F: US has no commercial titanium sponge production and depends on imports. (2026-09-29) [verified] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm>; Pricing: Sponge makers sell on ore-index formulas; the bottleneck is qualified volume and time, with no evident price spike, allocation or prepayment found. Osaka expects export prices to dip temporarily. (2026-05) [hypothesis] <https://www.osaka-ti.co.jp/e/e_ir/pdf/e-ir202605_01.pdf>
9. **Inputs (suppliers to the makers)**: Primary magnesium metal (reductant for Kroll) (material; constrained: unknown); Metal-grade TiCl4 (chlorination of rutile or slag, purification) (chemical; constrained: unknown); Natural and synthetic rutile and titanium slag (raw_material; constrained: unknown; terminal: Mined ore and mineral sand concentrate); Chlorine (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells (equipment; constrained: yes)

### L4 Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers (`vigaeiga-atomizers`)

Claims by class: verified 2, hypothesis 5, unknown 1 | priority high

1. **Product**: Industrial vacuum inert-gas atomization systems: VIGA (ALD markets batches up to about 2,500 kg), EIGA (crucible-free, for Ti and refractory alloys), plasma atomizers (Retech PGA300 class). Output is spherical powder for powder-metal disks and additive manufacturing.
2. **Demand growth to 2030**: Unknown for atomizers; derived from powder-metal disk and additive powder demand. Powder makers are adding units (Amaero: 3 EIGA now, 4th ordered). (No source read gives atomizer unit demand.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453526/ck0002141616-ex99_1.htm>
3. [note kept private]
4. **Capacity**: Unknown: no vendor output (units per year) found. Lead times and builds hypothesised at 12-24 months. (Map record says 12-24 month builds (hypothesis); Amaero ordered its 4th EIGA in Dec 2025 for commissioning June 2027, about 18 months.) [unknown] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>
5. **Capacity expansions**: Amaero International (powder buyer of EIGA atomizers); Fourth EIGA Premium atomizer and argon recycling system on order; June 2027; announced [verified] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>; CPIE (Zhuzhou Hanhe Industrial Equipment); Showcasing continuous-electrode EIGA atomisation technology at Formnext 2026; announced [hypothesis] <https://www.metal-am.com/?p=118640>; Retech (SECO/WARWICK); Orders for two PGA300 high-volume plasma gas atomisers; announced [hypothesis] <https://www.metal-am.com/?p=97798>
6. **Qualification and lead times**: Each atomizer and powder line must be re-qualified by the engine maker (GE, Safran, Pratt, RR) per disk program: powder cleanliness (inclusion counts), chemistry, particle size, and process control. Atomizer design (crucible, nozzle, ceramic-free melt path) drives inclusion levels.; lead time About 18 months from binding order to commissioning (Amaero example), plus qualification of powder; hypothesis for longer. [verified] <https://www.sec.gov/Archives/edgar/data/2141616/000119312526453527/ck0002141616-20260930.htm>
7. **Substitutes**: Plasma rotating electrode process (PREP) or plasma atomization instead of gas atomization: Partial: cleaner but lower throughput and costlier; used for premium Ti and some Ni [hypothesis]; Cast-and-wrought (VIM-ESR-VAR) disk alloys avoiding powder: Possible for lower-temperature disks but not for hottest PM disks (e.g. LEAP, GE9X high-pressure compressor/turbine) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Melt crucibles, tundish and nozzle ceramics (component; constrained: unknown); Vacuum pumping systems for melt furnaces (component; constrained: unknown); High-purity argon gas (material; constrained: no; terminal: Industrial gas)
10. **Expansion equipment**: Powder screening and inspection (equipment; constrained: unknown)

### L4 VIM crucible and ceramic refractory liners (`vim-crucibles-refractories`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Pre-fired or rammed crucible liner for VIM furnaces (about 0.5 to 20 tonne): fused or sintered MgO, Al2O3, MgAl2O4 spinel or stabilised ZrO2, typically 98 to 99.9% purity with controlled SiO2, CaO, Fe and alkali, low porosity, made to the furnace drawing and alloy; also pour cups, launders, filters and nozzle ceramics.
2. **Demand growth to 2030**: Unknown as a separate figure; consumption scales with VIM tonnage, which ATI, Carpenter, Doncasters and others are expanding (new furnaces not running before late 2027 per parent record). Hypothesis: high-single to low-double-digit % per year through 2030. (Derived from parent node melt-capacity expansions; no crucible-specific source found.) [hypothesis]
3. **Makers**: 16 makers: 12 keep_flagged, 4 not_checked; listed: Morgan Advanced Materials (LSE:MGAM), Vesuvius plc (LSE:VSVS), RHI Magnesita N.V. (LSE:RHIM), Shinagawa Refractories Co. (TSE:5351), TYK Corporation (TSE:5363), Nippon Crucible Co. (TSE:5355)
4. **Capacity**: Unknown. No public capacity figures for VIM-grade crucibles found. (No source located; SEC full-text search returned no filers that disclose VIM crucibles.) [unknown] <https://almathcrucibles.com/services/pressed-ceramics/refractory-crucibles/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each melt shop and engine OEM (GE, PCC, Rolls-Royce) approves the crucible material and supplier as part of the alloy melt process; change of liner chemistry or supplier typically requires trial heats, cleanliness (inclusion) testing and OEM process-change approval. Lead time estimated months to years.; lead time Hypothesis: 6 to 24 months for a new supplier or liner chemistry. [hypothesis] <https://link.springer.com/article/10.1007/s12613-020-2098-9>
7. **Substitutes**: Switch among MgO, spinel, Al2O3, ZrO2 liners by alloy: Possible but each switch requires requalification; alloy chemistry dictates choice (hafnium and aluminium-rich alloys favour specific oxides). [hypothesis]; Cold-crucible (water-cooled copper) or electron-beam / skull melting that avoids ceramic contact: Used for titanium and some clean-melt routes; far lower throughput and not qualified for most nickel remelt stock. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Fused alumina and sintered/fused magnesia grain (raw_material; constrained: unknown); Zirconia and zircon feedstock (raw_material; constrained: unknown)
10. **Expansion equipment**: Isostatic presses and high-temperature kilns for oxide ceramics (equipment; constrained: unknown)

### L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces (`vim-var-esr-furnaces`)

Claims by class: verified 2, hypothesis 9, unknown 1 | priority high

1. **Product**: Vacuum arc remelting (VAR) furnaces for titanium and nickel ingot (consumable-electrode, water-cooled copper crucible, typically 600 to 1,000 mm ingot diameter, 10 to 25 t, hard-vacuum, with arc-length and drip-short control), electron-beam cold hearth (EBCHM) and plasma arc cold hearth melters, vacuum induction melters (VIM) and ESR furnaces that make the electrode and feedstock. Triple-melt (VIM+ESR+VAR for nickel; VAR x3 or CHM+VAR x2 for rotor-grade titanium) is the standard for rotating-quality material.
2. **Demand growth to 2030**: Not found as a furnace unit forecast. Indirect indicators: ATI describes a Project Vulcan order of 1 x 18 t VIM, 2 x 20 t ESR and 2 x 20 t VAR furnaces from Consarc, an ATI Richland titanium doubling with a second EB hearth furnace plus on-site VAR, and a 5th VIM furnace at Monroe adding about 8-10% / roughly 9,000 t per year for 2H 2027. Engine builders (GE, RTX, Safran) are ramping LEAP and GTF output through 2030. (Argus Media articles via web search (snippets, not opened); no primary furnace-unit demand figure found) [hypothesis] <https://api.argusmedia.com/articles/2860247>
3. [note kept private]
4. **Capacity**: Unknown. Global installed base of rotor-grade titanium VAR/EBCHM furnaces is concentrated at about 8-10 producers (ATI, TIMET/PCC, VSMPO-AVISMA, Howmet/RTI, Carpenter, Western Superconducting, Baoti, Toho/Osaka Titanium, Kobe, Nippon Steel). Furnace-builder annual output is not disclosed. (No source found for builder output or lead time; the one web hit covered ATI orders only.) [unknown]
5. **Capacity expansions**: ATI (NYSE:ATI); Project Vulcan: 1 x 18 t VIM, 2 x 20 t ESR, 2 x 20 t VAR furnaces from Consarc Engineering; Richland WA titanium doubling with 2nd EB hearth furnace plus on-site VAR; Monroe 5th VIM (+8-10%, ~9,000 t/yr); adds Monroe about 9,000 t/yr; Richland roughly doubled (per ATI fact sheet); capex unknown; Monroe 2H 2027; Vulcan commissioning 2028 per Argus; announced [hypothesis] <https://api.argusmedia.com/articles/2860247>; Castings Technology International (UK) via Retech; Second Retech VAR consumable caster for new 18,000 m2 titanium casting facility; adds unknown; capex unknown; transition planned before end-2026; announced [hypothesis] <https://www.secowarwick.com/en/?p=196717>; Universal Stainless (now Aperam) ; New VAR furnace and 18-ton VIM crucible at North Jackson, further remelt expansion completed 2023 (specialty steel); adds unknown; capex $5.2m lease component for VAR expansion financing; 2021-2023; completed [verified] <https://www.sec.gov/Archives/edgar/data/931584/000143774924010032/usap20231231c_10k.htm>
6. **Qualification and lead times**: Furnaces are not qualified by themselves. The metal producer's melt practice (furnace, process control, ingot size) is qualified by each engine maker (GE Aerospace S-400/S-1000 type specs, RTX, Rolls-Royce, Safran) and by the FAA/EASA through rotating-quality titanium controls. Approval of a new furnace line commonly takes 1-3 years on top of delivery and install (hypothesis).; lead time Furnace delivery plausibly 18-30 months plus commissioning (hypothesis). Observed: ATI Vulcan furnaces ordered before the 2025 airshow with commissioning in 2028 per Argus. ATI's quoted PQ titanium lead time is about 20 months. [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2899089-ati-lifts-outlook-on-engine-specialties-demand>
7. **Substitutes**: Powder metallurgy or additive routes for titanium parts that skip ingot melting (near-net-shape): Limited today for rotating fan and compressor parts, but powder is made from melted bar so it still needs VAR-class melting [hypothesis]; Cold hearth melting (EB or plasma) instead of or in addition to VAR for premium-quality titanium: Used already; it is a different furnace from the same small vendor set (ALD, Retech, Consarc, INTECO) [hypothesis]; Re-use of existing furnaces and upgrades/controls retrofits to raise yield: Partial; OEMs cap ingot size and qualified furnaces [hypothesis]
8. **Shortage and pricing evidence**: Shortage: PQ titanium lead times extended to about 20 months (ATI) and Argus reports PQ billet delivery quotes of 3 to 6 months in June, showing the melt/VAR step is tight. [hypothesis] <https://www.argusmedia.com/en/news-and-insights/latest-market-news/2899089-ati-lifts-outlook-on-engine-specialties-demand>; Shortage: ATI domestic melting operations in Monroe, Bakers (NC) and Richland (WA) use VIM, VAR, ESR, plasma and electron-beam melting; ATI also states products have long manufacturing lead times. [verified] <https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm>; Pricing: No furnace price data found. SECO/WARWICK reports repeated Retech and Vector orders but no contract values. [hypothesis] <https://www.secowarwick.com/en/?p=190618>
9. **Inputs (suppliers to the makers)**: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces (component; constrained: unknown); High-current DC power supplies and controls for VAR/ESR arcs (component; constrained: unknown); Water-cooled copper crucibles, stingers and electron guns (component; constrained: unknown); Arc control and process-monitoring software (drip-short, melt-rate control) (service; constrained: unknown)
10. **Expansion equipment**: Heavy fabricated chambers and cranes for 20 t ingot furnaces (equipment; constrained: unknown)

### L4 Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) (`vim-var-furnaces-bearing`)

Claims by class: hypothesis 10, unknown 1 | priority medium

1. **Product**: Vacuum induction melting (VIM) furnaces (crucibles of roughly 1 to 30 t, induction power supply, vacuum pumping, pouring or electrode-casting) and vacuum arc remelting (VAR) furnaces (water-cooled copper moulds, ingots of about 0.4 to 1.0 m diameter, high-current DC supply, load-cell melt-rate control). Bearing steels (M50, M50NiL, CBS-50NiL, Pyrowear 675) go VIM then VAR. Same hardware class as existing node vim-var-esr-furnaces. Correction to map record: ALD Vacuum Technologies is owned by AMG (Euronext Amsterdam:AMG), not Ametek.
2. **Demand growth to 2030**: Unknown as a number. Demand follows capacity additions by melters (ATI, Carpenter, Universal Stainless, Special Metals, Ellwood, Aerolloy and others) for aerospace and gas-turbine alloys. Several melters announced VIM/VAR/ESR furnace purchases in 2021-2026. (Inferred from announced melter furnace orders; no market-size figure verified.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/931584/000143774924010032/usap20231231c_10k.htm>
3. [note kept private]
4. **Capacity**: Unknown. Furnace-builder output is not published. Qualitatively: a handful of builders deliver on the order of a few to a few dozen large VIM/VAR units a year worldwide (hypothesis, no source). (No builder discloses units per year.) [unknown]
5. **Capacity expansions**: Danieli (Borsa Italiana:DAN); Supply of 8 t VIM and 10 t ESR furnace to Galperti Special Alloys (Italy); 2026; announced [hypothesis] <https://www.steelorbis.com/steel-news/latest-news/italys-galperti-special-alloys-awards-danieli-contract-for-new-furnaces-1451725.htm>; Retech (SECO/WARWICK, WSE:SWG); VAR consumable caster furnace for Castings Technology (UK), repeat order; date not stated; unknown; announced [hypothesis] <https://www.thestar.co.uk/your-world/new-furnace-lifts-castings-technology-to-new-heights-8945953>; Ellwood Quality Steels (US, private); New VIM furnace to sit with existing VAR and ESR; furnace supplier not identified; commissioning expected 2026; under_construction [hypothesis] <https://marketplace.aviationweek.com/suppliers/ellwood-quality-steels-company/products/eqs-steps-forward-invests-new-vacuum-induction-melting-furnace-vim/>; Aerolloy / PTC Industries (India, BSE/NSE listed PTC Industries); VAR furnace commissioned, plus VIM, for titanium and superalloys (customer, not builder); 2025; completed [hypothesis] <https://themachinemaker.com/news/aerolloy-installs-advanced-var-furnace-to-produce-large-scale-titanium-castings/>
6. **Qualification and lead times**: The furnace itself has no certification, but the melter must qualify the furnace and process with each engine maker (GE, Rolls-Royce, Safran, Pratt) and bearing maker per spec (for example AMS 6491 M50, AMS 6278 M50NiL) via trial melts and audits. Delivery of a large VAR/VIM typically takes 12 to 24 months, plus commissioning and customer qualification of 1 to 3 years.; lead time Delivery 12-24 months (hypothesis); customer qualification 1-3 years (hypothesis) [hypothesis]
7. **Substitutes**: Electroslag remelting (ESR) in place of VAR for some steels: Partial; ESR is cleaner for sulfur but spec for M50 bearing steel and superalloy disks requires VIM-VAR or triple melt, so not a drop-in. [hypothesis]; Used or refurbished furnaces, or retrofit of existing ones: Feasible for small additions; the same builders usually do the retrofits. [hypothesis]; Powder metallurgy route (atomisation after VIM) for disks: Still needs VIM furnaces, so it does not remove the need. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Melters across the US, Europe and India are adding VIM, VAR or ESR furnaces at the same time (Ellwood VIM, Galperti VIM+ESR from Danieli, Aerolloy VAR, Castings Technology repeat Retech order), so furnace builders see simultaneous orders. No published shortage or price increase was found. (2025-2026) [hypothesis] <https://www.aist.org/galperti-turns-to-danieli-for-vim-and-esr-furnaces>
9. **Inputs (suppliers to the makers)**: VIM crucible and ceramic refractory liners (material; constrained: unknown); Large water-cooled vacuum chambers, high-power induction power supplies and furnace controls (component; constrained: unknown); Graphite hot-zone parts (component; constrained: unknown; terminal: yes)
10. **Expansion equipment**: unknown [unknown]

### L4 Ytterbium oxide and rare-earth disilicate EBC powders (`ytterbium-oxide`)

Claims by class: verified 5, hypothesis 4 | priority medium

1. **Product**: Yb2O3 at 99.9-99.99% (3N-4N) as feedstock; rare-earth disilicate or monosilicate (Yb2Si2O7, Yb2SiO5, Y2Si2O7) thermal-spray powder, spray-dried or plasma-densified, typically 20-60 micron, controlled phase purity, flowability and impurity limits, qualified to OEM specifications.
2. **Demand growth to 2030**: Unknown in tonnes. Directionally strong: CMC content per engine is rising (LEAP shrouds, GE9X combustor and shrouds, CFM RISE, CMC hot sections in turbines). (No filing quantifies EBC powder volume. Inference from CMC adoption; not verified.) [hypothesis]
3. [note kept private]
4. **Capacity**: Unknown. Global Yb2O3 output is small and almost entirely Chinese; outside China ytterbium appears only as a by-product in mixed heavies streams (e.g. NioCorp's planned heavies carbonate). (No capacity figure by maker found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526449936/nb-ex10_3.htm>
5. **Capacity expansions**: NioCorp Developments; Planned Elk Creek heavies carbonate offtake including ytterbium (no production yet); announced [verified] <https://www.sec.gov/Archives/edgar/data/1512228/000119312526449936/nb-ex10_3.htm>; MP Materials; Heavy rare earth separation capacity planned at Mountain Pass (Dy/Tb focus; Yb not stated); announced [verified] <https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm>; ReAlloys / Saskatchewan Research Council; SRC runs one of few heavy rare earth separation facilities outside China; ReAlloys has a relationship with it; completed [verified] <https://www.sec.gov/Archives/edgar/data/1567900/000162828026056817/aloy-20260630.htm>
6. **Qualification and lead times**: Powder must be approved on each OEM and coater specification (GE, Safran, RTX; coaters such as Howmet, Chromalloy, Oerlikon, Linde AMT). Part-level and engine testing of the EBC system and Nadcap-accredited spraying add years. Lot chemistry, phase and particle-size controls are tight.; lead time Plausibly 2-4 years for a new powder source (hypothesis) [hypothesis]
7. **Substitutes**: Yttrium silicates, mixed rare-earth silicates, hafnia-based layers; BSAS legacy coatings: Partial. Yttrium is also under Chinese controls, EBC systems are qualified per part so any swap needs re-qualification, and BSAS resists steam worse. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China expanded rare earth export controls in October 2025 to add ytterbium, holmium, erbium, thulium and europium, bringing 12 of 17 REEs under restriction. [verified] <https://www.sec.gov/Archives/edgar/data/1419806/000141980626000004/reemf-20251231x10k.htm>; Shortage: China is the predominant producer of ytterbium. [verified] <https://www.sec.gov/Archives/edgar/data/2109150/000162828026067448/inio-20260930.htm>
9. **Inputs (suppliers to the makers)**: Heavy rare earth separation (Yb, Y oxides) (process; constrained: yes); Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite) (raw_material; constrained: yes; terminal: Mined raw material); High-purity silica powder for silicate synthesis (raw_material; constrained: no; terminal: Commodity input)
10. **Expansion equipment**: Spray-drying and plasma densification equipment for powder (equipment; constrained: unknown)

### L4 Calcined zircon flour and sand for shells and cores (`zircon-flour-aero`)

Claims by class: verified 1, management_projection 3, hypothesis 7, unknown 1 | priority low

1. **Product**: Zircon (zirconium silicate, ZrSiO4) milled to a fine flour (typically about 325 mesh or finer) plus coarser zircon sand for stucco, low in iron, titanium and uranium/thorium, calcined to remove moisture and volatiles. Supplied bagged or bulk to shell-system makers and foundries for facecoat slurries and as filler in some ceramic cores. Specs (particle size distribution, Fe2O3, TiO2, radioactivity) are set by the shell-system makers and foundries.
2. **Demand growth to 2030**: Unknown for casting-grade zircon. Aero and power-turbine casting volumes are expected to grow with engine build rates and gas turbine orders, but this is a tiny share of world zircon use (ceramics tile dominates). Not quantified. (No source found giving casting-grade zircon demand; total market is driven by Chinese ceramics/tile demand.) [unknown]
3. [note kept private]
4. **Capacity**: World zircon mine supply is on the order of 1.2-1.5 Mt/yr (hypothesis from general knowledge of USGS data, not retrieved). Casting-grade calcined flour capacity is not published; Chemours does not disclose it. (Not found in SEC filings or searched sources.) [hypothesis] <https://www.chemanalyst.com/NewsAndDeals/NewsDetails/will-zircon-sand-prices-continue-to-rise-amid-tightening-supply-43929>
5. **Capacity expansions**: Rio Tinto (Richards Bay Minerals); First phase of a project to support RBM supply of zircon and ilmenite; second phase later; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm>; IperionX (ASX/NASDAQ:IPX); Titan Critical Minerals Project (Tennessee) planned as a US source of titanium minerals, heavy rare earths and zircon; development-stage, no production; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1898601/000114036126041117/ef20084556_ex99-1.htm>; Energy Fuels (NYSE American/TSX:UUUU); Heavy mineral sands projects (Toliara, Madagascar; Bahia, Brazil; Base Resources assets Kwale, Kenya) produce ilmenite, rutile, zircon; unknown [management_projection] <https://www.sec.gov/Archives/edgar/data/1385849/000106299326005306/form8k.htm>
6. **Qualification and lead times**: Foundry and shell-system maker specification and lot-by-lot certification (grain-size distribution, impurity limits, low radioactivity, loss on ignition). Changing a facecoat raw-material source in aerospace casting normally needs customer (engine OEM) process-change approval, typically many months. Lead time figures not found.; lead time unknown (hypothesis: 6-18 months for approval of a new source) [hypothesis]
7. **Substitutes**: Fused silica, alumina and mullite flours in backup coats (already used in backup layers, not the reactive-metal facecoat): Used for backup layers; poor for facecoat on most superalloys because of reactivity/dimensional change. [hypothesis]; Yttria or alumina-based facecoats (used for reactive alloys like titanium aluminide): Technically proven but far costlier; niche. [hypothesis]; Chinese versus Western zircon source (same product, different supplier): Feasible commercially but needs requalification for aero parts. [hypothesis]
8. [note kept private]
9. **Inputs (suppliers to the makers)**: Zircon-bearing heavy mineral sands concentrate and primary zircon (raw_material; constrained: unknown; terminal: Mined raw material)
10. **Expansion equipment**: Calcining kilns, micronizing mills and classifiers for zircon flour (equipment; constrained: no)

### L5 Aerospace autoclaves and cure ovens (`composite-autoclaves`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: ASME-code pressure vessel with heating, circulation, vacuum, cooling and PLC cure-recipe control and data logging, to aerospace process specs (for example Nadcap AMS 2750 pyrometry), in sizes from about 1 m to over 8 m in diameter and 20 m or more in length. Cure ovens are the unpressurised version for out-of-autoclave prepreg.
2. **Demand growth to 2030**: Unknown; mid single-digit annual market growth is implied by the industry reports but I did not read them. Demand is driven by composite rate ramps (777X, 787, A350, LEAP/GE9X composite parts) and a trend toward out-of-autoclave cure that can reduce autoclave need. (No primary source found within the search budget.) [hypothesis] <https://www.marketresearch.com/Bosson-Research-v4252/Global-Aerospace-Autoclaves-Research-Status-41608901>
3. **Makers**: 9 makers: 9 not_checked
4. **Capacity**: Unknown. There are no public capacity figures; build time for a large autoclave is typically 12-18 months (hypothesis). (No source states industry capacity.) [unknown]
5. **Capacity expansions**: LOC Industries (buyer, private); Adding a Taricco 8 x 20 ft autoclave and a new high-bay cleanroom; 2027; announced [hypothesis] <https://www.compositesworld.com/news/loc-industries-to-add-taricco-autoclave-in-2027>
6. **Qualification and lead times**: The vessel must meet ASME Section VIII (or PED/equivalent) and the controls must meet the OEM or Nadcap uniformity specification. Customers qualify the system by thermal survey and by qualifying the process on production parts. Lead time for a large system is probably 12-18 months (hypothesis).; lead time about 12-18 months (hypothesis) [hypothesis] <https://www.compositesworld.com/news/loc-industries-to-add-taricco-autoclave-in-2027>
7. **Substitutes**: Out-of-autoclave (vacuum-bag oven) prepregs, resin infusion/RTM, and press or thermoplastic consolidation: Partial. It is used for secondary structure and some engine parts, but primary-structure parts and the GE9X fan case and blade programs are qualified on autoclave cure, so they cannot be swapped quickly. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Pressure-vessel steel plate, forgings and heads (material; constrained: no; terminal: Commodity steel product.); Autoclave controls, PLCs, thermocouples and vacuum pumps (component; constrained: unknown)
10. **Expansion equipment**: Large pressure-vessel welding and ASME code fabrication shops (equipment; constrained: unknown)

### L5 Water-cooled copper crucibles, stingers and electron guns (`copper-crucibles-electrodes`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Oxygen-free (OFHC) or CuCrZr copper crucibles/moulds with internal water cooling (typically several hundred to 1000+ mm bore for VAR ingots), water-cooled copper stingers (electrode holders), cold hearths, and high-voltage electron-beam guns sized to a specific furnace model.
2. **Demand growth to 2030**: Unknown; follows VAR/EB furnace utilisation and new furnace orders for titanium and superalloy ingot, which follow jet-engine build rates (No source found quantifying crucible or gun demand. It is a derived wear-part demand of the parent furnace node.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no public capacity data for crucible or gun makers (Makers are mostly private or in-house within furnace builders) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Crucible dimensions and copper grade are fixed by the furnace design (the furnace OEM or the ingot producer's approved drawing). Any change to the crucible on a qualified melt practice (for example for engine-rotating-grade titanium or nickel) normally needs re-qualification by the engine maker, so ingot producers tend to buy from the furnace OEM or a long-used supplier. Leak-tightness and water-flow testing are required.; lead time Unknown; hypothesis: months for custom crucibles, longer for e-beam guns [hypothesis]
7. **Substitutes**: Ceramic crucibles (used in VIM) cannot replace copper in VAR/EB because they contaminate the melt: Not feasible for rotating-grade titanium or disk alloys [hypothesis]; Plasma arc cold-hearth melting uses plasma torches instead of electron guns, but still uses water-cooled copper hearths: Partial for guns only; not for copper crucibles [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Oxygen-free copper and CuCrZr alloy plate, forgings and tube (material; constrained: unknown; terminal: Raw material; no further useful decomposition); High-voltage power supplies and electron-gun cathodes (component; constrained: unknown)
10. **Expansion equipment**: Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces (equipment; constrained: yes)

### L5 Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) (`custom-furnace-builders-cvi`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Production CVI reactor: gas-tight vacuum retort or hot-wall furnace, multi-zone resistance heating up to about 1,000-1,600 C, work zone up to about 1 m diameter (CVD Equipment CVI3500 quotes 43 inches), reactive-gas delivery (methyltrichlorosilane, hydrogen), scrubbing of chlorine-bearing exhaust, and process control software. Also BN and SiC tow or preform coating CVD lines.
2. **Demand growth to 2030**: Unknown for CVI furnaces specifically; likely strongly positive, since CMC part volumes for LEAP and GE9X are ramping. No quantified forecast found. (Inference from CMC part ramp. CVD Equipment's own aerospace revenue is lumpy and fell year over year (Q1 2026 aerospace $1.1M vs $2.5M in Q1 2025), so equipment orders do not track engine output smoothly.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/766792/000149315226023044/form10-q.htm>
3. **Makers**: 6 makers: 2 keep, 1 keep_flagged, 3 not_checked; listed: CVD Equipment Corp (Nasdaq:CVV), PVA TePla AG (Xetra:TPE), ULVAC, Inc. (TSE:6728)
4. **Capacity**: Unknown. No count of CVI furnaces built per year or installed worldwide was found. (Equipment is custom and customers are confidential.) [unknown]
5. **Capacity expansions**: CVD Equipment Corp; Launched CVI3500 high-volume production CVI platform (work zone up to 43 in, up to 1600 C) for SiC/SiC gas turbine components; 2025; completed [verified] <https://cvdequipment.com/wp-content/uploads/2025/04/CVI3500%E2%84%A2-Brochure_Final-WEB.pdf>
6. **Qualification and lead times**: The equipment itself has no formal certification. The customer qualifies the process and parts: furnace uniformity, gas flow and deposition repeatability must be proven on the customer's CMC process before engine-part qualification. Builders also need gas-tight large-vessel fabrication skills and safe handling of chlorosilane exhaust.; lead time Not found. Hypothesis: custom reactors take 12-24 months from order to commissioning. [hypothesis]
7. **Substitutes**: Melt infiltration (MI) of silicon, used for the GE CMC process, which needs high-temperature vacuum furnaces rather than CVI reactors (same builder base): Already used in part. GE's CMC route combines CVI and melt infiltration, so furnace demand is a mix. [hypothesis]; In-house furnace design and build by GE or the CMC maker: Plausible and believed to occur, but unverified. [hypothesis]; Larger-batch or faster rapid-CVI (forced-flow, thermal-gradient) processes, which raise parts per furnace: Early. A patent for rapid phase deposition of porous components exists (US 11981607). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price increase specific to CVI furnaces was found. Builders of general vacuum furnaces report strong aerospace demand: Ipsen USA reported its largest equipment order in company history (Jan 2026) and Q1 2026 vacuum furnace bookings above $52M. [hypothesis] <https://www.metal-am.com/ipsen-ships-record-number-of-vacuum-furnaces/>
9. **Inputs (suppliers to the makers)**: Large gas-tight stainless and graphite-lined vacuum vessels and graphite hot zones (component; constrained: unknown); Methyltrichlorosilane (MTS) precursor gas supply (chemical; constrained: unknown); Vacuum pumps and chlorosilane exhaust scrubbing (component; constrained: unknown); Graphite and C/C heating elements and insulation (material; constrained: unknown; terminal: yes)
10. **Expansion equipment**: Large-vessel fabrication, welding and machining capacity (service; constrained: unknown; terminal: yes)

### L5 Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) (`cvi-precursor-gases`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority low

1. **Product**: Deposition-grade MTS (about 98-99%+ GC purity, 99.99% metals basis offered for CVD) in cylinders or drums; electronic-grade BCl3 (about 99.99%+) and NH3 (about 99.999%); hydrogen carrier. Actual GE/Safran CMC specifications are proprietary and not found.
2. **Demand growth to 2030**: Unknown directly; volume follows CMC part output (LEAP shrouds, GE9X, future engines). Not quantified. (No source found giving precursor-gas volumes.) [unknown]
3. **Makers**: 18 makers: 17 keep_flagged, 1 not_checked; listed: Wacker Chemie (XETRA:WCH), Shin-Etsu Chemical (TSE:4063), Dow (NYSE:DOW), Elkem ASA (Elkem Silicones) (OSE:ELK), Evonik Industries (XETRA:EVK), Hoshine Silicon Industry (SSE:603260)
4. **Capacity**: Not quantifiable. Global silicone monomer capacity is millions of tonnes per year (Direct Process), and MTS is a minor fraction of that; CMC use is a tiny share. (Own knowledge of Direct Process co-products; no source read.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer (CMC maker) qualifies the supplier lot against the process specification: purity, metals, moisture, other chlorosilane content; change of source typically requires re-validation of CMC properties.; lead time Unknown; likely many months for re-qualification (hypothesis). [hypothesis]
7. **Substitutes**: Other SiC precursors for matrix: dimethyldichlorosilane or polymer-infiltration-and-pyrolysis (polycarbosilane) and melt infiltration with silicon, which GE uses in part (hypothesis): Process change, requires requalification; CVI with MTS remains standard for SiC/SiC. [hypothesis]; Alternative BN precursors: borazine, B2H6/NH3, or BF3/NH3: Possible but BCl3/NH3 is established; borazine is costlier and specialised. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found for MTS, BCl3 or NH3. One supply-side change: Dow ended polysiloxane operations at Barry, Wales in May 2026, removing a chlorosilane source for Cabot; this does not show MTS scarcity. [verified] <https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm>
9. **Inputs (suppliers to the makers)**: Silicon metal and chloromethane for the Direct Process (raw_material; constrained: no; terminal: Bulk raw material); Boron oxide/boron carbide feed for BCl3 (raw_material; constrained: unknown; terminal: Raw material); Electronic-grade ammonia and hydrogen (chemical; constrained: no; terminal: Bulk gases)
10. **Expansion equipment**: CVI/CVD furnaces for CMC and fibre coating (equipment; constrained: yes)

### L5 Arc control and process-monitoring software (drip-short, melt-rate control) (`furnace-controls-software-var`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: PLC/SCADA control package for VAR (and ESR) furnaces: drip-short electrode-gap control, melt-rate control from load cell and current, stirring/field control, recipe management, and a data historian for traceability to AMS 2280 and customer specs.
2. **Demand growth to 2030**: Unknown as a separate number. It follows VAR furnace additions and retrofits for aerospace remelt capacity. (No source found that sizes the software separately. Derived demand from remelt capacity for aero superalloy and titanium.) [unknown]
3. [note kept private]
4. **Capacity**: Not applicable as a unit capacity. A few vendors deliver a handful of furnace control systems a year. Not quantified. (No source.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The control system sits inside the furnace and the melt practice is qualified by engine OEMs (GE Aerospace, Rolls-Royce, Pratt, Safran) under process specs (for example GE P-series, AMS 2280 for nickel alloys). Changing the controller or melt algorithm means requalifying the melt practice. Hypothesis.; lead time Unknown. A retrofit is typically months, and requalification adds more. [hypothesis]
7. **Substitutes**: In-house or university-developed controllers (Sandia and Los Alamos built advanced drip-short and model-based melt-rate controllers licensed to industry): Feasible, since methods are in open literature and patents, but requalification cost keeps customers with the incumbent. [hypothesis]; Electroslag remelting (ESR) controls (resistance-based): Different process, not a substitute for VAR on critical rotating parts. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current DC power supplies and controls for VAR/ESR arcs (component; constrained: unknown)
10. **Expansion equipment**: Vacuum induction, vacuum arc and electroslag furnaces (equipment; constrained: unknown)

### L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) (`graphite-hot-zones-cvi`)

Claims by class: hypothesis 10 | priority medium

1. **Product**: Fine-grain isostatic graphite (typically grain size 10-20 um, purified to under about 5-20 ppm ash for process-contact parts) machined into heaters, heat shields, susceptor and rack fixtures; graphite or PAN/rayon-based carbon felt and rigid felt insulation; C/C composite baffles, plates, bolts and fixtures; optional CVD SiC or pyrolytic carbon coating. Exact grades used in GE CVI furnaces were not found.
2. **Demand growth to 2030**: Unknown for CVI hot zones specifically; the overlying graphite demand is growing (China special-graphite demand 11.5 kt in 2019 to 250 kt-class 2024 per an industry summary). CMC part volumes are driven by LEAP and GE9X ramps. (Industry-portal figure via search snippet only; no filing quantifies hot-zone demand for CVI furnaces.) [hypothesis] <https://www.chyxx.com/industry/1224709.html>
3. [note kept private]
4. [note kept private]
5. **Capacity expansions**: Mersen; Started isostatic graphite production at Columbia, Tennessee, aimed at semiconductor use, plus added extruded capacity at the site.; adds unknown; capex unknown; 2024-2025 (per market profile); completed [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>; Toyo Tanso; Expanding SiC and TaC coated graphite and high-purity processing capacity across US, Italy and China sites.; adds unknown; capex unknown; 2024-2026; announced [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>; Tokai Carbon; Adding isostatic graphite capacity in Japan and the US for semiconductor-grade products.; adds unknown; capex unknown; 2024-2026; announced [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
6. **Qualification and lead times**: Furnace hot-zone graphite is bought by furnace builders and by the CMC maker; the controls are purity (ash, boron, metals) so the SiC/BN deposit is not contaminated, gas tightness or coating integrity against halogen gases, and dimensional stability over many thermal cycles. Customer process qualification (GE Aerospace/Safran) is by furnace trial runs; no published aerospace-specific approval was found. Lead times for large purified blocks are reported at up to 18 months in an unsourced market summary.; lead time Up to about 18 months for large high-purity isostatic blocks (unsourced industry summary); not verified. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
7. **Substitutes**: Metallic hot zones (molybdenum or tungsten shields and heaters): Feasible for inert or vacuum furnaces; poor for chlorosilane CVI because halogens attack refractory metals and contaminate parts. Plansee-type suppliers exist. Hypothesis. [hypothesis]; Silicon-carbide-coated graphite or monolithic SiC fixtures: Complements rather than replaces graphite; used for surfaces facing the gas. Hypothesis. [hypothesis]; C/C composite in place of isostatic graphite for fixtures: Already the norm for baffles and racks; costlier but longer-lived. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No CVI-specific shortage found. Map record itself states that graphite competes with semiconductor and furnace demand; a market-summary claim of 18-month lead times for high-purity isostatic graphite is unsourced. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
9. **Inputs (suppliers to the makers)**: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (component; constrained: unknown); Premium coke and binder pitch for isostatic graphite (raw_material; constrained: unknown; terminal: Raw material.); Halogen purification and CVD SiC coating for graphite (process; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces, large cold isostatic presses and graphite machining (equipment; constrained: unknown)

### L5 High-current DC power supplies and controls for VAR/ESR arcs (`high-current-dc-power-supplies`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Water-cooled thyristor- or reactor-controlled rectifier systems (transformer, rectifier, DC bus, controller) delivering roughly 10-48 kA DC at tens of volts to a vacuum arc remelting (VAR) furnace, with drip-short and arc-gap control; and low-frequency AC or DC supplies for ESR
2. **Demand growth to 2030**: unknown; follows new VAR/ESR furnace orders for superalloy and titanium melt expansion (SEC search found US superalloy melters adding VAR capacity (Universal Stainless, 10-K 2021). No sized forecast for supplies.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/931584/000156459022005590/usap-10k_20211231.htm>
3. [note kept private]
4. **Capacity**: unknown; the supplies are built to order alongside each furnace, with no stand-alone capacity figure found (No source found.) [unknown] <https://www.ald-vt.com/portfolio/engineering/machinery/vacuum-arc-remelting-furnace-var/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The power supply is qualified as part of the furnace and the melt process, under customer approval of the melt shop (GE, Safran, RR) and AMS 2280-type process controls. The ripple, current stability and drip-short control response are process-critical. [hypothesis] <https://consarc.com/wp-content/uploads/sites/9/2024/01/Consarc_VAR_web.pdf>
7. **Substitutes**: Buy a transformer/rectifier package from a rectifier specialist (ABB, Hitachi Energy, Sécheron) and add third-party controls: Feasible for retrofits and modernisation. The furnace makers' process control is hard to replace. [hypothesis]; IGBT/SiC-based DC supplies in place of thyristors: Technically possible and gives lower ripple, but no adoption evidence found. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current IGBT and SiC MOSFET power modules (component; constrained: unknown); Rectifier/induction power supply expertise (shared) (component; constrained: no)
10. **Expansion equipment**: VAR/ESR furnaces (equipment; constrained: unknown)

### L5 Induction and resistance heating systems for billets and dies (`induction-heating-furnaces-forging`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Medium-frequency induction billet heaters, typically multi-coil modular lines of 300 kW to several MW with solid-state inverters, programmable power profiles, pyrometer control and billet handling, for nickel-superalloy and titanium billets. Resistance and induction heating for isothermal forging dies (molybdenum TZM, nickel alloy).
2. **Demand growth to 2030**: Unknown for the equipment itself; follows forging demand (aero-engine and gas-turbine forgings growing) but no source quantifies induction heater demand. (No source found.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. No maker publishes unit output. (No capacity data found.) [unknown] <https://inductothermgroup.com/inductoforge-products/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer process qualification inside the forge (temperature uniformity surveys, pyrometry calibration, controls verification) rather than a part-level approval of the heater. Engine-maker forging approvals cover the forging process, so a heater change means requalifying the process.; lead time Unknown; custom induction lines likely several months. Not evidenced. [hypothesis]
7. **Substitutes**: Gas or electric resistance box and rotary-hearth furnaces for billet pre-heating: Feasible for bulk preheat, slower, less efficient, more scale; induction used where speed and precision matter. Class: hypothesis. [hypothesis]; Other induction brands or retrofit of existing lines: High: many global suppliers, so not a hard bottleneck. Class: hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors) (component; constrained: no); Water-cooled copper tube and coil fabrication (material; constrained: no; terminal: Commodity copper tubing.); Isothermal forging dies (TZM molybdenum and nickel alloy) (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]
- Import warning: induction-heating-furnaces-forging.substitutes[0]: no class; treated as hypothesis
- Import warning: induction-heating-furnaces-forging.substitutes[1]: no class; treated as hypothesis

### L5 Isothermal forging dies (TZM molybdenum and nickel alloy) (`isothermal-dies-tzm`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Machined dies (upper and lower tooling blocks) of TZM (Mo-0.5Ti-0.08Zr with carbon) molybdenum alloy, cut from vacuum-arc-cast or powder-metallurgy (sintered, then rolled or forged) plate and billet, sized for large disk-forging presses. Used in vacuum or inert gas at roughly 1,000 C or more. Nickel-based cast die alloys are an alternative for lower-temperature isothermal work.
2. **Demand growth to 2030**: No market forecast found. Elmet reports rising isothermal die demand from multiple aerospace manufacturers: CMC division revenue up 36.8% in Q2 2026 and 30.2% in H1 2026, driven partly by isothermal forging dies. (Company-reported growth drivers only, not a market forecast; demand follows isothermal press count and powder-disk production rates.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000162828026056460/elmt-20260703.htm>
3. [note kept private]
4. **Capacity**: Unknown. No die capacity figure (tonnes or dies per year) was found for any maker. (Not disclosed in the Elmet filings read.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each disk maker (for example GE, Pratt and Whitney, Rolls-Royce suppliers) qualifies die material and supplier by process. Elmet describes becoming 'supplier of record' through early co-development with customers as a barrier to entry. Material needs controlled chemistry, uniform grain and defect-free large blocks. Lead time and exact approvals were not found.; lead time Unknown; likely many months for large blocks (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026043190/ea0270360-05.htm>
7. **Substitutes**: Nickel-based cast die alloys (hot-die or isothermal at lower temperature): Feasible for lower-temperature work; cannot match TZM at the highest temperatures for powder superalloy disks. [hypothesis]; Chinese DM02 alloy die material (reported): Reported development from a Chinese institute; maturity unknown. [hypothesis]; Conventional hot-die forging with an insulated or heated die: Possible but gives less near-net shape and lower yield on hard alloys. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Elmet states isothermal die demand grew from multiple leading aerospace makers, and CMC revenue also benefited from favourable tungsten pricing. This signals tight demand but is not an explicit shortage. [verified] <https://www.sec.gov/Archives/edgar/data/2101698/000121390026043190/ea0270360-05.htm>
9. **Inputs (suppliers to the makers)**: TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy) (material; constrained: unknown); Molybdenum and tungsten powder, sintering and rolling capacity (material; constrained: yes); Molybdenum oxide from concentrate (mined molybdenite) (raw_material; constrained: unknown; terminal: Mined raw material.)
10. **Expansion equipment**: Presses, vacuum arc furnaces and large rolling mills for refractory metals (equipment; constrained: unknown)

### L5 Jacquard heads and heavy-duty weaving loom builders (`jacquard-loom-builders`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Heavy-duty electronically controlled Jacquard looms (Jacquard heads with thousands of individually addressable hooks), customised for thick, tapered carbon-tow 3D preforms. Not an off-the-shelf catalogue item. Exact specification not public.
2. **Demand growth to 2030**: Unknown for looms specifically. Demand follows composite fan blade and case preform output (GE9X, LEAP). Not quantified. (No loom order data found. Loom demand is inferred from the engine ramps and from Albany's Rochester NH capacity additions, which I could not verify in this pass.) [unknown]
3. **Makers**: 4 makers: 4 not_checked
4. **Capacity**: Unknown. No loom builder or loom volume was identified for aerospace 3D weaving. (No source found.) [unknown] <https://compositesworld.com/articles/plant-tour-albany-engineered-composites-rochester-nh-us>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Loom builders do not qualify directly. The preform weaver (Albany) qualifies its process with Safran and GE under engine certification. A new loom would need to reproduce a qualified preform architecture. Lead times for custom looms are not public.; lead time unknown [hypothesis] <https://compositesworld.com/news/safran-albany-international-extend-strategic-cooperation-on-advanced-composites>
7. **Substitutes**: Automated fibre placement, braiding or 2D prepreg layup instead of 3D weaving (e.g. the GE90 blade was made from 2D prepreg; Safran and Albany claim 3D weaving gives better impact resistance): Feasible for older designs, but it gives up the weight and damage-tolerance gains. Already in use on the GE90. Not a substitute for a LEAP or GE9X-type fan case. [hypothesis]; Buy standard industrial Jacquard looms from Picanol, Dornier, Itema, Toyota or Tsudakoma and modify them: Plausible and probably how the starting machines were obtained. Unconfirmed. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Custom machine shops and controls for building bespoke looms (service; constrained: unknown; terminal: Not identified; too speculative to decompose.)
10. **Expansion equipment**: unknown [unknown]

### L5 Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells (`kroll-reactors-distillation`)

Claims by class: hypothesis 4 | priority medium

1. **Product**: Batch Kroll reduction retorts (alloy or stainless-clad steel vessels), vacuum-tight distillation furnaces with pumping trains, TiCl4 feed and molten Mg handling, and molten-salt MgCl2 electrolysis cells producing Mg and Cl2 for recycle. Specifications are plant-specific and proprietary; vessel sizes not found.
2. **Demand growth to 2030**: Follows sponge capacity additions: Osaka Titanium Amagasaki +10,000 t/yr (40,000 to 50,000) by FY2027, plus Toho/ATTM Saudi and Chinese additions. No equipment-market figure found. (Inferred from press reports of sponge expansions; equipment demand itself not quantified.) [hypothesis] <https://news.metal.com/newscontent/103706466>
3. [note kept private]
4. **Capacity**: Unknown: no public count of retorts or furnaces. Installed sponge capacity at Osaka Titanium is 40,000 t/yr (press). (Equipment counts not disclosed; web search found no breakdown of equipment spend.) [hypothesis] <https://news.metal.com/newscontent/103706466>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment itself is not qualified by engine makers; the sponge plant, process and melt route are approved (rotor grade). New retorts/furnaces at an approved site still need process re-validation. Lead time: roughly 2 years build for Osaka's expansion (budget reportedly raised from about 33bn to 39bn yen, completion FY2027).; lead time about 2 years (Osaka Amagasaki) [hypothesis] <https://news.metal.com/fr/newscontent/103813207-Osaka-Titanium-Boosts-Expansion-Budget-to-%C2%A539B-Amid-Rising-Costs-Aims-for-2027-Completion>
7. **Substitutes**: Hunter (sodium) process or non-Kroll routes (e.g. IperionX HAMR powder from TiCl4 or titanium hydride, FFC electrochemical): Not yet qualified for rotor grade; IperionX positions as sponge substitute for defense, still pre-commercial at scale [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Magnesium metal and chlorine for the Kroll process (material; constrained: unknown); Stainless/alloy steel plate for retorts and liners (material; constrained: unknown; terminal: Generic heavy-plate steel; no evidence found)
10. **Expansion equipment**: Vacuum pumps for distillation trains (equipment; constrained: unknown)

### L5 Heavy fabricated chambers and cranes for 20 t ingot furnaces (`large-fabricated-vessels-melt`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Welded water-cooled steel vacuum or slag-bath furnace shells (melt chamber, mould jacket, furnace head, electrode ram column) plus heavy overhead cranes and ingot handling, sized for 15 to 50 t VAR/ESR ingots. ALD's product page lists ingot diameters to 1,500 mm and weights to 50 t. Built to vacuum leak-tightness and pressure-vessel standards.
2. **Demand growth to 2030**: Unknown; follows VAR/ESR/VIM furnace orders, a few large units per year worldwide (No source quantifies order counts. Indicators of continuing orders: Alleima new VAR at Sandviken (2025), Ellwood Quality Steels new VIM (2026), Danieli 8 t VIM and 10 t ESR for Galperti (May 2026).) [hypothesis] <https://www.bisinfotech.com/alleima-increases-production-capacity-in-sandviken-for-advanced-materials/>
3. [note kept private]
4. **Capacity**: Unknown (No data on shell fabrication capacity found; searches returned nothing.) [unknown]
5. **Capacity expansions**: Ellwood Quality Steels; New vacuum induction melting furnace; commissioning 2026; under_construction [hypothesis] <https://marketplace.aviationweek.com/suppliers/ellwood-quality-steels-company/products/eqs-steps-forward-invests-new-vacuum-induction-melting-furnace-vim/>; Alleima (STO:ALLEI); New VAR furnace at Sandviken; 2025; under_construction [hypothesis] <https://www.bisinfotech.com/alleima-increases-production-capacity-in-sandviken-for-advanced-materials/>
6. **Qualification and lead times**: Vessel must meet vacuum leak rate and pressure-code requirements; the furnace as a whole is qualified by the metal producer with engine OEMs (long). Shell fabrication itself has no engine-OEM qualification known. Not verified.; lead time Unknown; whole furnace is a multi-year project per the parent record [hypothesis]
7. **Substitutes**: Buy a complete furnace from an OEM rather than separate vessels: This is the normal route [hypothesis]; Smaller furnaces (8 to 10 t) with more units: Possible but limited by ingot size needs for large disks [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Heavy plate pressure-vessel fabrication and leak-tight welding (service; constrained: unknown); Heavy carbon and stainless steel plate (raw_material; constrained: no; terminal: Commodity steel)
10. **Expansion equipment**: Heavy overhead cranes (50 t+) for ingot handling (equipment; constrained: unknown)
- Import warning: large-fabricated-vessels-melt.qualification: no class; treated as hypothesis
- Import warning: large-fabricated-vessels-melt.substitutes[0]: no class; treated as hypothesis
- Import warning: large-fabricated-vessels-melt.substitutes[1]: no class; treated as hypothesis

### L5 Primary magnesium metal (reductant for Kroll) (`magnesium-metal`)

Claims by class: verified 2, hypothesis 9 | priority medium

1. **Product**: Primary magnesium ingot of about 99.9% purity (Chinese Mg9990 / ASTM B92 class) for the Kroll reactor, or molten magnesium recycled in-plant from the MgCl2 electrolysis cell. Low iron, nickel, copper and chloride matter because impurities carry into the titanium. The exact grade each sponge maker requires is not public (hypothesis).
2. **Demand growth to 2030**: Unknown for the Kroll reductant specifically. Titanium sponge demand growth is the driver; Chinese primary magnesium output was reported near 110,000 t by June 2026 against 2025 capacity of about 1.59 Mt (operating rate about 64%), so the world is oversupplied. (Trade-press figures from search snippets, not opened.) [hypothesis] <https://news.metal.com/newscontent/104128212-global-magnesium-supply-and-trade-patterns-reshaped-by-strategic-demand-and-new-projects>
3. [note kept private]
4. **Capacity**: China about 1.59 Mt/yr nameplate (2025), output about 1.0 Mt. Rest of world under 10% of output. USGS Mineral Commodity Summaries 2026 has the authoritative country figures but was not opened. (SMM trade-press snippets via web search; USGS MCS 2026 link seen only as a search result.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-magnesium-metal.pdf>
5. [note kept private]
6. **Qualification and lead times**: Sponge makers qualify magnesium suppliers on chemistry (Fe, Ni, Cu, Cl) as part of their own process control. Aerospace rotor-grade titanium is qualified at engine-maker level on the sponge and ingot route, not on the magnesium. Most sponge makers are integrated or run closed-loop. Specific lead times are not public (hypothesis).; lead time Unknown. New Pidgeon plant roughly 1-2 years; new electrolytic plant several years (hypothesis). [hypothesis]
7. **Substitutes**: Sodium reduction of TiCl4 (Hunter process): Used historically. Limited commercial scale. Does not remove the sponge qualification hurdle. [hypothesis]; Direct titanium powder routes (IperionX HAMR, FFC electrolysis) that bypass Kroll: Pre-commercial for rotating aerospace grades. [hypothesis]; Recycling MgCl2 in closed loop: Already standard; cuts but does not eliminate primary magnesium purchases. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US has no primary magnesium production; Luxfer says its US Magnesium supplier idled its plant and declared force majeure, so Luxfer does not know when ingot purchases can resume. [verified] <https://www.sec.gov/Archives/edgar/data/1096056/000109605625000015/lxfr-20241231.htm>; Shortage: China is oversupplied; Chinese ingot prices were reported under pressure in 2025, so no global price squeeze. [hypothesis] <https://news.metal.com/newscontent/103700819-the-magnesium-market-experienced-uneven-performance-in-2025-with-magnesium-ingots-under-pressure-and-magnesium-alloys-in>
9. **Inputs (suppliers to the makers)**: Calcined dolomite (raw_material; constrained: no; terminal: Mined rock); Ferrosilicon 75% (material; constrained: no); Carnallite or MgCl2 brine (raw_material; constrained: unknown; terminal: Raw brine)
10. **Expansion equipment**: Pidgeon retorts and electrolytic cells (equipment; constrained: unknown)

### L5 Heavy forged/cast press frames, cylinders and large hydraulics (`press-fabrication-heavy-castings`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Cast or welded steel press frames (columns, crossheads, platens), forged main cylinders and rams, and the high-pressure oil or water hydraulic drive of a heavy forging press (roughly 30,000 to 60,000 tonnes force). Grade, specification and tonnage are not documented in sources found.
2. **Demand growth to 2030**: unknown; demand is lumpy and tied to a handful of new heavy presses (No sourced installed base or order book found. The only web result was paywalled market-research marketing pages.) [unknown]
3. [note kept private]
4. **Capacity**: unknown; no tabulated global capacity of heavy press-frame or cylinder fabrication found (SEC full-text search returned zero relevant hits across three phrasings; one permitted web search returned only vendor lists.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Press-builder track record and customer acceptance of the finished press; material certification of very large castings/forgings (ultrasonic testing, heat treatment, pressure testing of cylinders). Specifics not sourced (hypothesis).; lead time Years per press (engine-maker statements cite multi-year builds; the parent node records about USD 200 million per press including building) [hypothesis]
7. **Substitutes**: Welded plate or wire-wound (prestressed) frames instead of castings: Already used by some builders; engineering choice, not a true bypass of heavy-steel capacity [hypothesis]; Buy an existing used or refurbished press, or retrofit/rebuild an old press: Feasible in the short term (e.g. refurbishments), limited supply [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ampco-Pittsburgh 10-Q Q3 2026 reports an extended outage of a 5,000-ton forging press at a US plant hurting roll shipments; shows press downtime matters but is not a shortage of press components. [verified] <https://www.sec.gov/Archives/edgar/data/6176/000119312526454378/ap-20260930.htm>
9. **Inputs (suppliers to the makers)**: Very large steel ingots, castings and forgings (100+ tonne pieces) (component; constrained: unknown); High-pressure hydraulic pumps, valves and accumulators (component; constrained: unknown)
10. **Expansion equipment**: Very large vertical lathes, boring mills and heat-treat furnaces (equipment; constrained: unknown)

### L5 Process control, mass flow controllers and furnace control software (`process-control-mfc-cvi`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority low

1. **Product**: Thermal or Coriolis mass flow controllers, rated for corrosive or vapour service (stainless or Hastelloy wetted parts), with pressure controllers, vacuum throttle valves and furnace PLC or SCADA recipe software.
2. **Demand growth to 2030**: Unknown for this niche. It follows CMC furnace additions (GE LEAP, GE9X and others), which are a negligible share of total MFC demand. (No source found that gives MFC demand for CVI furnaces. The broader MFC market is driven by semiconductors.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown. The MFC makers were not found to report capacity. (One web search plus SEC full-text search. No capacity data found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer process qualification of the furnace recipe, gas compatibility and calibration against the process gas. Aerospace CMC processes are locked by the engine maker, so changing the MFC model needs re-validation. No lead times found.; lead time Unknown [hypothesis]
7. **Substitutes**: Orifice or critical-flow metering with a regulated supply, or liquid-precursor bubbler and vaporiser systems: Feasible for some process steps. Lower precision, but legacy CVI plants used simpler flow control. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ultra Clean Holdings reports it has in the past experienced shortages of components such as mass flow controllers, valves and regulators. This concerned semiconductor demand, not CVI. [verified] <https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm>
9. **Inputs (suppliers to the makers)**: MFC sensors, piezo or solenoid valves and precision flow bodies (component; constrained: no); CVI precursor gases (chemical; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 Resin injection presses and precision steel moulds (`rtm-presses-moulds`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Closed-mould RTM tooling for aerospace composite fan cases and blades: heated hydraulic press with clamp force and platen size matched to the part, metered high-pressure epoxy injection and vacuum, plus part-specific precision moulds in tool steel or Invar 36, machined to tight tolerance and certified with the engine maker's process. Exact tonnage and mould specifications were not found.
2. **Demand growth to 2030**: Unknown; indirect. Demand follows LEAP fan blade/case output and GE9X case ramp, plus new programmes. No sourced press or mould order data found. (Albany 10-K (FY2025) says its strategy focuses on 3D weaving and resin transfer molding to certify new products; no quantified tooling demand.) [unknown] <https://www.sec.gov/Archives/edgar/data/819793/000162828026012906/ain-20251231.htm>
3. **Makers**: 9 makers: 5 keep_flagged, 4 not_checked; listed: Graco Inc (NYSE:GGG), Albany International (Albany Engineered Composites) (NYSE:AIN), Hexcel Corp (NYSE:HXL), Core Natural Resources (Touchstone Advanced Composites) (NYSE:CNR), Stratasys (Nasdaq:SSYS)
4. **Capacity**: Unknown; no installed press or mould capacity figures found. Tooling is bespoke per part so capacity is measured in tool slots and machining hours, not units. (Not disclosed in sources searched.) [unknown]
5. **Capacity expansions**: Langzauner (private, Austria); Built world's largest RTM press system for aerostructures installed at the University of Sheffield AMRC; completed [hypothesis] <https://www.amrc.group.shef.ac.uk/news/world-s-largest-rtm-press-system-at-the-amrc-to-revolutionise-aerospace-manufacturing>
6. **Qualification and lead times**: The mould and press become part of the certified process (engine maker approves tool geometry, cure cycle, injection parameters). A new mould or press for a certified part typically needs first-article inspection and process requalification. Lead time hypothesis: months for mould machining, years for new-supplier process qualification.; lead time Months to build a mould; years to qualify a new process (hypothesis, not sourced). [hypothesis] <https://www.amrc.group.shef.ac.uk/news/world-s-largest-rtm-press-system-at-the-amrc-to-revolutionise-aerospace-manufacturing>
7. **Substitutes**: Autoclave cure of prepreg or out-of-autoclave infusion with vacuum bag instead of a rigid press (Hexcel notes RTM/RFI/VARTM avoid customer autoclave investment).: Low for certified LEAP/GE9X parts: process is fixed by certification; feasible only for new programmes. [hypothesis]; Composite tooling (carbon prepreg HexTool, CFOAM carbon foam) or 3D-printed tooling instead of steel/Invar moulds.: Moderate for prototype or low-temperature tools; high-pressure production RTM tools remain metal. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Invar 36 and tool steel plate/bar for precision moulds (material; constrained: unknown); Toughened epoxy RTM resin (chemical; constrained: unknown)
10. **Expansion equipment**: Large 5-axis gantry machining centres for mould cutting (equipment; constrained: unknown)

### L5 Metal-grade TiCl4 (chlorination of rutile or slag, purification) (`ticl4-chlorination-feedstock`)

Claims by class: management_projection 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Metal-grade (sponge-grade) liquid TiCl4: purified by distillation to remove VOCl3 and other vanadium, iron, silicon and tin chlorides; delivered by pipe or sealed tank to Kroll or Hunter reduction. Typical purity is well above 99.9% with trace vanadium and oxygen carriers controlled to aerospace-sponge limits. Pigment-grade TiCl4 is a lower-purity stream. I did not find a published numeric spec.
2. **Demand growth to 2030**: Unknown for metal-grade TiCl4 specifically; it follows aerospace titanium sponge demand. No sourced growth figure found. (USGS says US sponge imports hit an estimated 44,000 t in 2025, above the 2023 record of 40,300 t, which signals strong aerospace and defence pull. Chinese market commentary (SMM) describes 2025 as an industry chain under pressure. No 2030 forecast was read.) [unknown] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium.pdf>
3. **Makers**: 6 makers: 1 keep, 3 keep_flagged, 2 not_checked; listed: Tronox Holdings plc (NYSE:TROX), Toho Titanium Co., Ltd. (TSE:5727), Osaka Titanium Technologies Co., Ltd. (TSE:5726), The Chemours Company (NYSE:CC)
4. **Capacity**: Unknown. Metal-grade TiCl4 capacity is not separately published; it is roughly 4 t TiCl4 per t sponge. China sponge capacity about 260,000 t/y in 2024 (Statista snippet). (Implied TiCl4 for metal is about 4 t per t of sponge (calculated from Ti 47.9 / TiCl4 189.7 atomic weights, gives 3.96 t TiCl4 per t Ti, before losses).) [hypothesis] <https://statista.com/statistics/1394495/global-titanium-sponge-production-capacity-by-country>
5. **Capacity expansions**: NioCorp Developments (NASDAQ:NB); Plans TiCl4 as one of eight commercial products from Elk Creek, Nebraska; development stage, not producing; Traxys has exclusive marketing right for TiCl4 (8-K 2026-10-16); adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1512228/000153949726002703/n2574_x324-8k.htm>; IperionX (NASDAQ:IPX / ASX:IPX); Titan project feasibility study contemplates conversion of natural rutile to TiCl4 and sponge for aerospace and defence; IperionX's current business is powder, not sponge; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm>
6. **Qualification and lead times**: Sponge makers qualify the sponge, not TiCl4 alone, with engine OEMs (GE, Rolls-Royce, Safran) via rotating-grade qualification; changing TiCl4 source means re-qualifying sponge lots. Merchant supply (Tronox to ATTM) is by dedicated pipeline, so it is locked to site. Lead times for a new chlorinator are multi-year (permitting, corrosion-resistant build). Not verified from a document.; lead time Unknown; new chlorination plus Kroll sponge capacity typically several years (hypothesis). [hypothesis]
7. **Substitutes**: Non-chloride routes (FFC Cambridge, HAMR, hydrogen-assisted reduction, Armstrong) that skip or reduce TiCl4 use; IperionX relies on titanium hydride-dehydride powder and says the Kroll route reduces TiCl4 with magnesium in a costly batch process: Low for rotating engine parts in the near term; niche powder and non-critical uses only [hypothesis]; Recycled titanium scrap in place of virgin sponge, which reduces TiCl4 need: Limited for rotating-grade, which restricts scrap content; fine for non-rotating [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US relies on imports: the last US sponge plant (Utah, about 500 t/y) closed in 2024, and Japan supplied 73% of 2025 US sponge imports. This is a supply-concentration indicator, not a TiCl4 price signal. No TiCl4-specific price increase or allocation evidence was found. [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium.pdf>; Pricing: Weak for pure TiCl4 sellers: it is captive to sponge plants; Tronox supplies ATTM by pipeline, a sole-customer arrangement. No price-increase evidence found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm>
9. **Inputs (suppliers to the makers)**: Natural and synthetic rutile and titanium slag (raw_material; constrained: unknown; terminal: Mined raw material, already mapped in another chain); Chlorine and calcined petroleum coke (chemical; constrained: no; terminal: Commodity chemicals)
10. **Expansion equipment**: Fluidised-bed chlorinators and corrosion-resistant distillation/scrubber equipment (equipment; constrained: unknown)

### L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces (`vacuum-pumping-systems-melt`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Multi-stage pump trains for VIM, VAR and EB furnaces: oil-sealed or dry screw backing pumps, one to three Roots blower stages, optional oil-vapour booster pumps for about 1e-4 mbar, plus dust filters, traps, valves and controls. Vendor notes describe three-stage layouts with 2-3 parallel trains per VIM furnace. Supplied as an engineered skid.
2. **Demand growth to 2030**: Unknown; follows VIM/VAR melt capacity growth for superalloy and titanium (No source found for melt-pump demand specifically.) [unknown]
3. [note kept private]
4. **Capacity**: Unknown; no maker publishes melt-grade Roots/dry-pump capacity [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace builder and ingot melter qualify the pump train with the furnace (ultimate pressure, leak-up rate, dust tolerance); changes to the vacuum system typically need furnace requalification under melt specs (hypothesis).; lead time Unknown; engineered systems likely months (hypothesis) [hypothesis]
7. **Substitutes**: Steam ejectors (Graham Corp type) or liquid-ring pumps as roughing stages: Partial; used in steel degassing, less suited to clean high-vacuum remelt [hypothesis]; Oil-vapour booster/diffusion pumps instead of multi-stage Roots: Already used for deepest vacuum; complementary rather than a substitute [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision cast iron housings and machined lobe rotors for Roots and screw pumps (component; constrained: unknown); Vacuum pump oils and PFPE fluids (chemical; constrained: no; terminal: Commodity-like specialty lubricant)
10. **Expansion equipment**: Precision rotor profile grinding and balancing machines (equipment; constrained: unknown)

### L5 Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) (`vacuum-pumps-exhaust-scrubbers-cvi`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Corrosion-resistant dry screw or claw vacuum pump (roughly 100 to 1000+ m3/h, nitrogen-purged, heated), optional booster, inlet cold trap or particle filter, and a wet-scrubber or burn-wet abatement unit neutralising HCl and chlorosilane to exhaust limits, supplied as a skid. Standard industrial product, not an aerospace-specified part.
2. **Demand growth to 2030**: Not quantified for this part. Demand follows CMC CVI furnace additions (GE LEAP, GE9X, military CMC) and is small next to semiconductor demand for the same pumps. Semiconductor dry pump and abatement market growth reports exist but their figures were not readable. (No source found that sizes CVI-specific pump demand; the one web search returned only paywalled market-report listings.) [unknown] <https://www.marketsandmarkets.com/ResearchInsight/abatement-equipment-companies.asp>
3. [note kept private]
4. **Capacity**: Unknown. Not a binding constraint: the same pumps are built by many firms in volume for semiconductor fabs. (No maker capacity found. Industry-report snippets say the top five dry vacuum pump firms (Atlas Copco, Busch, Ebara, ULVAC, Ingersoll Rand) hold about 63.5% of the broad dry pump market in 2025 and the top five abatement firms over 60%.) [unknown] <https://www.gminsights.com/de/industry-analysis/dry-vacuum-pumps-market>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Chemical compatibility with HCl and chlorosilane (no elastomer attack, hot-pump operation above the dew point of ammonium or silicon chlorides), solids handling, safe handling of pyrophoric or flammable chlorosilane residues, and plant emissions permits. Qualified by the furnace builder and the CMC producer, not by an aerospace authority. No aerospace qualification of the pumps is known.; lead time Unknown; standard dry pump and abatement units are typically quoted in weeks to a few months (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: Liquid-ring pumps with caustic or water seal (they scrub as they pump): Feasible and used in chemical plants; less clean and higher water use, poorer ultimate vacuum. [hypothesis]; Oil-sealed rotary vane or Roots pump trains with oil traps: Possible at older or lower-cost plants; oil is contaminated by chlorosilane and needs frequent changes. [hypothesis]; Thermal oxidiser or burn box plus wet scrubber, or on-site HCl recovery, in place of a point-of-use scrubber: Fully feasible; this is a design choice, not a true substitute for the pump. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Perfluoropolyether (PFPE) pump oils and greases for corrosive-service pumps (chemical; constrained: no); Corrosion-resistant coated or Ni-alloy pump rotors and housings (component; constrained: no; terminal: General machining and plating, widely available.)
10. **Expansion equipment**: Pump assembly and helium-leak test equipment (equipment; constrained: no; terminal: Generic factory equipment.)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 Combustor module (liner, fuel nozzles, dome) `mod-combustor` (researched)
  - L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre `cmc-components` (researched; constrained: yes)
    - L3 High-purity graphite heaters, insulation and tooling for CVI furnaces `high-purity-graphite-hot-zones` (researched; constrained: unknown)
      - L4 Cold isostatic presses and Acheson or LWG graphitisation furnaces `isostatic-graphite-presses-graphitisation-furnaces` (not researched; constrained: unknown)
      - L4 Halogen purification furnaces `graphite-purification-halogen` (not researched; constrained: unknown)
      - L4 Petroleum and pitch coke, binder pitch `petroleum-needle-coke` (not researched; terminal: Raw material; constrained: unknown)
    - L3 Methyltrichlorosilane (MTS) and process gases for SiC matrix by CVI `mts-methyltrichlorosilane-precursor` (not researched; terminal: Commodity chemical derived from silicone production.; constrained: no)
    - L3 Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre `sic-fibre-precursor-polycarbosilane` (researched; constrained: unknown)
      - L4 Dimethyldichlorosilane and chlorosilane feedstock `dimethyldichlorosilane-chlorosilanes` (not researched; constrained: no)
      - L4 High-pressure/inert autoclave reactors for PCS rearrangement `pcs-pressure-reactors` (not researched; constrained: unknown)
      - L4 Sodium metal (Wurtz coupling) and inert solvents `sodium-lithium-coupling-metals` (not researched; terminal: Commodity raw material; constrained: no)
    - L3 Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface `sic-fibre` (researched; constrained: yes)
      - L4 Boron halide (BCl3) and ammonia precursors for BN interface `bcl3-boron-halide-nh3-gases` (not researched; terminal: Commodity specialty gases; constrained: no)
      - L4 CVI/CVD furnaces for CMC and fibre coating `cvi-furnaces-cmc` (researched; constrained: unknown)
        - L5 Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) `custom-furnace-builders-cvi` (researched; constrained: yes)
          - L6 Graphite and C/C heating elements and insulation `graphite-heating-elements` (not researched; terminal: no reason given; constrained: unknown)
          - L6 Large gas-tight stainless and graphite-lined vacuum vessels and graphite hot zones `large-gas-tight-vacuum-vessels` (not researched; constrained: unknown)
          - L6 Large-vessel fabrication, welding and machining capacity `large-vessel-welding-and-machining` (not researched; terminal: no reason given; constrained: unknown)
          - L6 Methyltrichlorosilane (MTS) precursor gas supply `methyltrichlorosilane-mts` (not researched; constrained: unknown)
          - L6 Vacuum pumps and chlorosilane exhaust scrubbing `vacuum-pumps-and-exhaust-scrubbers` (not researched; constrained: unknown)
        - L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) `graphite-hot-zones-cvi` (researched; constrained: unknown)
          - L6 Graphite felt insulation and carbon-carbon composite baffles `graphite-felt-cc-composites` (not researched; constrained: unknown)
          - L6 Graphitisation furnaces, large cold isostatic presses and graphite machining `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown)
          - L6 Halogen purification and CVD SiC coating for graphite `cvd-sic-coating-and-purification` (not researched; constrained: unknown)
          - L6 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown)
          - L6 Premium coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (not researched; terminal: Raw material.; constrained: unknown)
        - L5 Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) `cvi-precursor-gases` (researched; constrained: unknown)
          - L6 Boron oxide/boron carbide feed for BCl3 `boron-oxide-chlorination-feed` (not researched; terminal: Raw material; constrained: unknown)
          - L6 Electronic-grade ammonia and hydrogen `hydrogen-carrier-ammonia` (not researched; terminal: Bulk gases; constrained: no)
          - L6 Silicon metal and chloromethane for the Direct Process `direct-process-silicon-metal` (not researched; terminal: Bulk raw material; constrained: no)
        - L5 Process control, mass flow controllers and furnace control software `process-control-mfc-cvi` (researched; constrained: no)
          - L6 MFC sensors, piezo or solenoid valves and precision flow bodies `mfc-thermal-sensors-valves` (not researched; constrained: no)
        - L5 Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) `vacuum-pumps-exhaust-scrubbers-cvi` (researched; constrained: unknown)
          - L6 Corrosion-resistant coated or Ni-alloy pump rotors and housings `corrosion-resistant-pump-castings-and-rotors` (not researched; terminal: General machining and plating, widely available.; constrained: no)
          - L6 Perfluoropolyether (PFPE) pump oils and greases for corrosive-service pumps `pfpe-vacuum-pump-lubricants` (not researched; constrained: no)
          - L6 Pump assembly and helium-leak test equipment `pump-and-abatement-assembly-test-equipment` (not researched; terminal: Generic factory equipment.; constrained: no)
      - L4 Electron-beam curing and inert high-temperature firing lines for fibre `electron-beam-curing-sic` (researched; constrained: yes)
        - L5 Continuous inert-atmosphere pyrolysis furnaces for fibre (1,200-1,800 C) `inert-continuous-pyrolysis-furnaces` (not researched; constrained: unknown)
        - L5 Helium, nitrogen and argon inert gas supply `inert-process-gases-helium-nitrogen` (not researched; terminal: Commodity industrial gas; constrained: unknown)
        - L5 High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) `graphite-hot-zones-cvi` (researched; constrained: unknown) (seen above)
        - L5 Industrial electron-beam accelerators (1-3 MeV class) `electron-beam-accelerators` (not researched; constrained: no; not followed: deepen pass: suggested for the next pass)
      - L4 Polycarbosilane preceramic polymer and chlorosilane feedstock `polycarbosilane-precursor` (researched; constrained: yes)
        - L5 Chlorosilanes (dimethyldichlorosilane, methylchlorosilanes) for polysilane synthesis `chlorosilanes-dimethyldichlorosilane` (not researched; terminal: Commodity silicone intermediate.; constrained: no)
        - L5 High-pressure autoclave reactors and inert-atmosphere polymerisation equipment `polymer-synthesis-reactors` (not researched; constrained: unknown)
        - L5 Sodium metal and reagents for Wurtz-type dechlorination `sodium-dispersion-dechlorination` (not researched; terminal: Commodity metal reagent.; constrained: unknown)
    - L3 Thermal barrier, bond and environmental barrier coatings `tbc-bond-coatings-aero` (researched; constrained: unknown)
      - L4 EB-PVD and thermal spray coating equipment `coating-equipment-aero` (researched; constrained: yes)
        - L5 Vacuum chambers, electron guns and high-power supplies `custom-high-temp-vacuum-furnace-builders` (not researched; constrained: unknown)
        - L5 YSZ ingots and powder `yttria-ysz-powder` (not researched; constrained: unknown)
      - L4 MCrAlY bond coat powders and platinum-aluminide coatings `mcraly-bond-coats` (researched; constrained: unknown)
        - L5 Platinum (electroplating salts and anodes) `platinum-metal` (not researched; terminal: no reason given; constrained: unknown)
        - L5 Yttrium (metal for MCrAlY) `yttrium-oxide-separation` (not researched; terminal: no reason given; constrained: yes)
      - L4 Spray-drying and plasma densification equipment for YSZ and EBC powder `plasma-spray-powder-agglomeration` (researched; constrained: unknown)
        - L5 Yttria and ytterbia rare-earth oxides `yttria-rare-earth-oxides` (not researched; terminal: Mined and separated raw material; constrained: yes)
      - L4 Ytterbium oxide and rare-earth disilicate EBC powders `ytterbium-oxide` (researched; constrained: yes)
        - L5 Heavy rare earth ore and concentrate (ionic clay, xenotime, monazite) `heavy-rare-earth-ore-concentrate` (not researched; terminal: Mined raw material; constrained: yes)
        - L5 High-purity silica powder for silicate synthesis `silica-high-purity-powder` (not researched; terminal: Commodity input; constrained: no)
      - L4 Yttrium oxide separation (99.9%+) and yttria powder `heavy-rare-earth-separation-yttrium` (researched; constrained: yes)
        - L5 Heavy-REE-bearing feedstock (ionic clay MREC, xenotime/monazite, heavy REE carbonates) `heavy-ree-feedstock-ionic-clay-monazite` (not researched; terminal: Mined raw material; constrained: yes)
        - L5 Solvent extraction mixer-settler banks, extractants and calcination kilns for rare earth separation `rare-earth-solvent-extraction-equipment` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Zirconia and zircon feedstock `zirconia-zircon-feedstock` (not researched; terminal: Mined mineral and commodity chemical; constrained: no)
    - L4 CVI/CVD furnaces for CMC and fibre coating `cvi-furnaces-cmc` (researched; constrained: unknown) (seen above)
  - L2 Metal powder-bed 3D printers and cobalt-chrome/nickel powder for fuel nozzles `metal-am-powder-bed-machines` (not researched; constrained: unknown)
  - L2 Nickel/cobalt alloy sheet for combustors (Hastelloy X, Haynes 230, Nimonic 263) `combustor-sheet-alloys` (not researched; constrained: unknown)
  - L4 CVI/CVD furnaces for CMC and fibre coating `cvi-furnaces-cmc` (researched; constrained: unknown) (seen above)
- L1 Compressor module (booster and high-pressure compressor) `mod-compressor` (researched)
  - L2 5-axis and linear-friction/milling and electrochemical machining equipment for blisks `five-axis-blisk-machining` (not researched; constrained: unknown)
  - L2 Compressor blades, vanes, blisks and cases (titanium and nickel) `compressor-airfoils-cases` (researched; constrained: yes)
    - L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts `titanium-mill-products` (researched; constrained: yes)
      - L4 Heavy closed-die, isothermal presses and ring mills `forging-presses` (researched; constrained: yes)
        - L5 Heavy forged/cast press frames, cylinders and large hydraulics `press-fabrication-heavy-castings` (researched; constrained: unknown)
          - L6 High-pressure hydraulic pumps, valves and accumulators `high-pressure-hydraulic-pumps-valves` (not researched; constrained: unknown)
          - L6 Very large steel ingots, castings and forgings (100+ tonne pieces) `large-steel-castings-forgings-heavy` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L6 Very large vertical lathes, boring mills and heat-treat furnaces `heavy-machining-boring-mills` (not researched; constrained: unknown)
        - L5 Induction and resistance heating systems for billets and dies `induction-heating-furnaces-forging` (researched; constrained: no)
          - L5 Isothermal forging dies (TZM molybdenum and nickel alloy) `isothermal-dies-tzm` (researched; constrained: unknown)
            - L6 Molybdenum and tungsten powder, sintering and rolling capacity `mo-w-powder-sintering-capacity` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
            - L6 Molybdenum oxide from concentrate (mined molybdenite) `molybdenum-concentrate-roasting` (not researched; terminal: Mined raw material.; constrained: unknown)
            - L6 TZM and molybdenum plate and billet (vacuum arc cast or powder-metallurgy) `tzm-plate-billet` (not researched; constrained: unknown)
          - L6 Medium-frequency power inverters (IGBT/SiC power semiconductors and capacitors) `igbt-power-modules-inverters` (not researched; constrained: no)
          - L6 Water-cooled copper tube and coil fabrication `copper-tube-coils` (not researched; terminal: Commodity copper tubing.; constrained: no)
        - L5 Isothermal forging dies (TZM molybdenum and nickel alloy) `isothermal-dies-tzm` (researched; constrained: unknown) (seen above)
      - L4 Magnesium metal and chlorine for the Kroll process `magnesium-ti-reduction` (not researched; terminal: Commodity chemicals; constrained: unknown)
      - L4 Rutile and high-grade titanium slag `titanium-feedstock-rutile-slag` (not researched; terminal: Mined ore; constrained: unknown)
      - L4 Titanium sponge (Kroll process) and TiCl4 `titanium-sponge` (researched; constrained: yes)
        - L5 Chlorine `chlorine` (not researched; terminal: Commodity chemical; constrained: no)
        - L5 Kroll retorts, vacuum distillation furnaces and MgCl2 electrolysis cells `kroll-reactors-distillation` (researched; constrained: yes)
          - L6 Stainless/alloy steel plate for retorts and liners `kroll-vessel-alloy-steel` (not researched; terminal: Generic heavy-plate steel; no evidence found; constrained: unknown)
        - L5 Metal-grade TiCl4 (chlorination of rutile or slag, purification) `ticl4-chlorination-feedstock` (researched; constrained: unknown)
          - L6 Chlorine and calcined petroleum coke `chlorine-petroleum-coke` (not researched; terminal: Commodity chemicals; constrained: no)
          - L6 Fluidised-bed chlorinators and corrosion-resistant distillation/scrubber equipment `fluidised-bed-chlorinators` (not researched; constrained: unknown)
        - L5 Natural and synthetic rutile and titanium slag `rutile-titanium-slag` (not researched; terminal: Mined ore and mineral sand concentrate; constrained: unknown)
        - L5 Primary magnesium metal (reductant for Kroll) `magnesium-metal` (researched; constrained: unknown)
          - L6 Calcined dolomite `calcined-dolomite` (not researched; terminal: Mined rock; constrained: no)
          - L6 Carnallite or MgCl2 brine `magnesium-chloride-brine` (not researched; terminal: Raw brine; constrained: unknown)
          - L6 Ferrosilicon 75% `ferrosilicon` (not researched; constrained: no)
          - L6 Pidgeon retorts and electrolytic cells `pidgeon-retort-furnaces` (not researched; constrained: unknown)
      - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown)
        - L5 Arc control and process-monitoring software (drip-short, melt-rate control) `furnace-controls-software-var` (researched; constrained: unknown)
          - L5 High-current DC power supplies and controls for VAR/ESR arcs `high-current-dc-power-supplies` (researched; constrained: unknown)
            - L6 High-current IGBT and SiC MOSFET power modules `sic-igbt-power-modules` (not researched; constrained: unknown)
            - L6 Rectifier/induction power supply expertise (shared) `mf-induction-power-supplies` (not researched; constrained: no)
        - L5 Heavy fabricated chambers and cranes for 20 t ingot furnaces `large-fabricated-vessels-melt` (researched; constrained: unknown)
          - L6 Heavy carbon and stainless steel plate `stainless-carbon-steel-plate` (not researched; terminal: Commodity steel; constrained: no)
          - L6 Heavy overhead cranes (50 t+) for ingot handling `heavy-overhead-cranes` (not researched; constrained: unknown)
          - L6 Heavy plate pressure-vessel fabrication and leak-tight welding `heavy-plate-vessel-fabrication` (not researched; constrained: unknown)
        - L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces `vacuum-pumping-systems-melt` (researched; constrained: unknown)
          - L6 Precision cast iron housings and machined lobe rotors for Roots and screw pumps `pump-rotor-housing-castings` (not researched; constrained: unknown)
          - L6 Precision rotor profile grinding and balancing machines `rotor-grinding-machines` (not researched; constrained: unknown)
          - L6 Vacuum pump oils and PFPE fluids `vacuum-pump-fluids` (not researched; terminal: Commodity-like specialty lubricant; constrained: no)
        - L5 High-current DC power supplies and controls for VAR/ESR arcs `high-current-dc-power-supplies` (researched; constrained: unknown) (seen above)
        - L5 Water-cooled copper crucibles, stingers and electron guns `copper-crucibles-electrodes` (researched; constrained: unknown)
          - L6 High-voltage power supplies and electron-gun cathodes `high-voltage-power-supplies-eb` (not researched; constrained: unknown)
          - L6 Oxygen-free copper and CuCrZr alloy plate, forgings and tube `ofhc-copper-cucrzr` (not researched; terminal: Raw material; no further useful decomposition; constrained: unknown)
    - L3 Five-axis blisk milling, ECM and inspection equipment `five-axis-machining-blisk` (not researched; constrained: unknown)
    - L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) `superalloy-melt-stock` (researched; constrained: yes)
      - L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten `sx-alloy-elements` (researched; constrained: yes)
        - L4 Cobalt (superalloy grade) `cobalt` (not researched; terminal: Mined/refined metal; constrained: yes)
        - L4 Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) `hafnium-zirconium-separation` (researched; constrained: yes)
          - L5 Nuclear-grade zirconium (Zr/Hf separation volume driver) `zirconium-nuclear-cladding-demand` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L5 Zircon sand / zirconium oxychloride feedstock `zircon-sand` (not researched; terminal: Mined raw material; constrained: unknown)
        - L4 Nickel class 1 (pellet, briquette, rounds) `nickel-class1` (not researched; terminal: Mined and refined metal; constrained: no)
        - L4 Rhenium and hafnium refining equipment: ion-exchange and scrubber plants, hydrogen reduction furnaces, solvent-extraction trains, electron-beam or crystal-bar refiners `rhenium-hafnium-refining-equipment` (researched; constrained: unknown)
          - L5 Hydrometallurgy and solvent-extraction plant engineering `solvent-extraction-plant-engineering` (not researched; constrained: no)
          - L5 Molybdenite concentrate roaster off-gas (rhenium feedstock) `molybdenite-concentrate-roaster-gas` (not researched; terminal: By-product raw material of copper-molybdenum mining; constrained: yes)
          - L5 Nuclear-grade zirconium feed (hafnium source) `zirconium-hafnium-nuclear-zirconium-feed` (not researched; terminal: By-product feedstock; constrained: yes)
          - L5 Strong-base ion-exchange resins `ion-exchange-resins` (not researched; constrained: no)
          - L5 Vacuum, hydrogen and electron-beam furnaces `vacuum-hydrogen-furnaces` (not researched; constrained: no)
        - L4 Rhenium recovery from molybdenite roaster flue gas (scrubbing, ion exchange, ammonium perrhenate) `rhenium-moly-roaster-recovery` (researched; constrained: yes)
          - L5 Ion-exchange resins and scrubbing equipment for rhenium capture `rhenium-recovery-ion-exchange-resin` (not researched; constrained: unknown)
          - L5 Molybdenite concentrate from copper-moly mines `molybdenite-concentrate` (not researched; terminal: no reason given; constrained: yes)
        - L4 Tantalum metal (superalloy grade) `tantalum` (not researched; terminal: Mined concentrate and refining; constrained: unknown)
        - L4 Tungsten (APT, metal powder) `tungsten` (not researched; terminal: Mined concentrate; constrained: yes)
        - L4 Vacuum-grade chromium metal `chromium-metal-vacuum-grade` (not researched; terminal: Commodity metal; constrained: unknown)
      - L4 Cobalt, tantalum, tungsten and Class 1 nickel (superalloy grade) `cobalt-superalloy` (not researched; terminal: Mined metals; constrained: unknown)
      - L4 Hafnium `hafnium` (not researched; terminal: By-product of zirconium refining; constrained: yes)
      - L4 Rhenium (metal pellets, ammonium perrhenate) `rhenium` (not researched; terminal: Raw material; constrained: yes)
      - L4 Superalloy revert and scrap (returned foundry scrap, machining turnings) `superalloy-scrap-revert` (researched; constrained: unknown)
        - L5 Nickel, cobalt, rhenium primary metals `nickel-cobalt-feed` (not researched; terminal: Commodity raw material; constrained: unknown)
        - L5 Vacuum induction melting furnaces `vim-furnaces` (not researched; constrained: yes)
      - L4 VIM crucible and ceramic refractory liners `vim-crucibles-refractories` (researched; constrained: unknown)
        - L5 Isostatic presses and high-temperature kilns for oxide ceramics `isostatic-presses-kilns-ceramics` (not researched; constrained: unknown)
      - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown) (seen above)
    - L4 Heavy closed-die, isothermal presses and ring mills `forging-presses` (researched; constrained: yes) (seen above)
    - L5 Isothermal forging dies (TZM molybdenum and nickel alloy) `isothermal-dies-tzm` (researched; constrained: unknown) (seen above)
  - L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) `main-shaft-bearings` (researched; constrained: unknown)
    - L3 Vacuum-melted bearing steels and silicon nitride balls `bearing-steels-si3n4` (researched; constrained: unknown)
      - L4 High-purity silicon nitride powder `si3n4-powder` (researched; constrained: unknown)
        - L5 High-purity silicon metal powder `silicon-metal-powder` (not researched; terminal: no reason given; constrained: no)
        - L5 High-temperature nitriding and milling equipment `nitriding-furnaces` (not researched; constrained: unknown)
        - L5 Silicon tetrachloride and ammonia `sicl4-ammonia` (not researched; terminal: no reason given; constrained: no)
      - L4 Hot isostatic presses and gas-pressure sintering furnaces for ceramics `hip-gps-ceramic-sintering` (researched; constrained: unknown)
        - L5 Graphite heaters, insulation and high-pressure vessel steel forgings `graphite-heating-elements-insulation` (not researched; constrained: unknown)
        - L5 High-pressure argon and nitrogen compressors `high-pressure-gas-compressors` (not researched; constrained: unknown)
      - L4 Molybdenum, vanadium, chromium and nickel alloying elements `bearing-steel-alloying` (not researched; terminal: Commodity metals.; constrained: no)
      - L4 Vacuum induction and vacuum arc remelt furnaces (shared with superalloys) `vim-var-furnaces-bearing` (researched; constrained: unknown)
        - L5 Graphite hot-zone parts `furnace-hot-zone-graphite-heaters` (not researched; terminal: no reason given; constrained: unknown)
        - L5 Large water-cooled vacuum chambers, high-power induction power supplies and furnace controls `large-vacuum-chambers-controls` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown) (seen above)
  - L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings `rotating-disks-llp` (researched; constrained: yes)
    - L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts `titanium-mill-products` (researched; constrained: yes) (seen above)
    - L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) `superalloy-melt-stock` (researched; constrained: yes) (seen above)
    - L3 Powder-metal superalloy (gas-atomized nickel powder for disks) `pm-superalloy-powder` (researched; constrained: yes)
      - L4 Heavy closed-die, isothermal presses and ring mills `forging-presses` (researched; constrained: yes) (seen above)
      - L4 High-purity argon (and helium) atomizing gas `argon-high-purity` (not researched; terminal: Commodity industrial gas.; constrained: no)
      - L4 Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder `hip-and-extrusion-equipment` (researched; constrained: unknown)
        - L5 HIP toll processing services (Bodycote, Wallwork, Kittyhawk, ITS, OWL) `hip-services` (not researched; constrained: unknown)
        - L5 Heavy extrusion and forging presses `forging-presses-ring-mills` (not researched; constrained: yes)
        - L5 Large pressure-vessel forgings and wire winding for HIP vessels `high-pressure-vessels-forgings` (not researched; constrained: unknown)
        - L5 Molybdenum or graphite hot zones, argon compressors and controls for HIP `hip-furnace-heating-elements` (not researched; constrained: unknown)
      - L4 Powder sieving, classification and inclusion-detection (clean-room handling, X-ray, electron-beam sampling) `powder-screening-inspection` (researched; constrained: unknown)
        - L5 Electron-beam button melting and metallography labs and SEM analysis `electron-beam-melting-sampling` (not researched; constrained: unknown)
        - L5 Industrial X-ray and CT inspection systems for powder, cans and billet `powder-ct-xray-inspection` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Industrial ultrasonic and vibratory sieving machines (Russell Finex, Retsch, Sweco, Haver, Kason) `ultrasonic-sieving-machines` (not researched; constrained: unknown)
      - L4 VIM remelt feedstock and master alloy for atomization `superalloy-master-alloy` (researched; constrained: yes)
      - L4 Vacuum induction gas atomizers (VIGA/EIGA) and plasma-rotating-electrode atomizers `vigaeiga-atomizers` (researched; constrained: yes)
        - L5 High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces `vacuum-pumping-systems-melt` (researched; constrained: unknown) (seen above)
        - L5 High-purity argon gas `argon-gas` (not researched; terminal: Industrial gas; constrained: no)
        - L5 Melt crucibles, tundish and nozzle ceramics `induction-melting-crucibles-refractories` (not researched; constrained: unknown)
    - L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten `sx-alloy-elements` (researched; constrained: yes) (seen above)
    - L4 Heavy closed-die, isothermal presses and ring mills `forging-presses` (researched; constrained: yes) (seen above)
    - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown) (seen above)
- L1 Engine aftermarket: GE90 shop visits, life-limited part replacement, repairs and PMA parts `engine-aftermarket-mro` (researched)
  - L2 Large-engine test cells (GE90-rated, over 100,000 lbf) `engine-test-cells` (researched; constrained: unknown)
    - L3 Acoustic silencers and inlet/exhaust ducting for engine test cells `acoustic-silencers-test-cell` (not researched; constrained: unknown)
    - L3 Thrust measurement load cells and engine data acquisition systems `thrust-load-cells-data-acquisition` (not researched; constrained: unknown)
  - L2 Repair equipment: laser cladding, HVOF thermal spray, brazing furnaces, blade inspection `repair-equipment` (researched; constrained: unknown)
    - L3 High-power fibre and diode lasers (laser cladding sources) `high-power-fibre-lasers` (not researched; constrained: no)
    - L3 Industrial robots and 5-axis CNC for repair cells `industrial-robots-cnc` (not researched; constrained: no)
    - L3 Repair-cell integrators and OEM-approved process licences (Liburdi, Chromalloy, Sulzer) `repair-cell-integrators` (not researched; constrained: unknown)
    - L3 Thermal spray and cladding powders (WC-Co, MCrAlY, nickel and cobalt alloys) `thermal-spray-powders` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements `vacuum-furnace-hot-zones` (not researched; constrained: unknown)
    - L3 X-ray tubes and flat-panel detectors for industrial CT `industrial-ct-xray-sources` (not researched; constrained: unknown)
  - L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) `sx-turbine-blades-aero` (researched; constrained: yes)
    - L3 Ceramic cores and investment shell systems for blade casting `ceramic-cores-aero` (researched; constrained: unknown)
      - L4 CT and optical inspection of cores and castings `ct-inspection-cores` (researched; constrained: unknown)
        - L5 Industrial X-ray tubes and flat-panel detectors `xray-tubes-detectors` (not researched; constrained: unknown)
      - L4 Calcined zircon flour and sand for shells and cores `zircon-flour-aero` (researched; constrained: unknown)
        - L5 Calcining kilns, micronizing mills and classifiers for zircon flour `zircon-calcining-milling-equipment` (not researched; constrained: no)
        - L5 Zircon-bearing heavy mineral sands concentrate and primary zircon `heavy-mineral-sands-zircon-concentrate` (not researched; terminal: Mined raw material; constrained: unknown)
      - L4 Ceramic stereolithography and additive core printers `core-am-printers` (researched; constrained: unknown)
        - L4 Calcined zircon flour and sand for shells and cores `zircon-flour-aero` (researched; constrained: unknown) (seen above)
        - L5 Debinding and high-temperature sintering furnaces `debinding-sintering-furnaces` (not researched; constrained: unknown)
        - L5 Photocurable ceramic slurry (silica/alumina/zircon in resin) `photocurable-ceramic-slurry` (not researched; constrained: unknown)
      - L4 Colloidal silica and ethyl silicate shell binders `colloidal-silica-binders` (researched; constrained: no)
        - L5 Ion-exchange and ultrafiltration concentration equipment `silica-sol-reactors-ultrafiltration` (not researched; terminal: no reason given; constrained: no)
        - L5 Silicon tetrachloride or silicon metal with ethanol for ethyl silicate `ethanol-tetraethyl-silicate` (not researched; terminal: no reason given; constrained: no)
        - L5 Sodium silicate (water glass) and silica sand `sodium-silicate` (not researched; terminal: no reason given; constrained: no)
      - L4 Fused silica, cristobalite and alumina flours and grains `fused-silica-alumina-flours` (researched; constrained: unknown)
        - L5 Electric arc fusion furnaces, mills and classifiers `fused-silica-melting-furnaces` (not researched; constrained: no)
        - L5 High-purity quartz sand and lump `high-purity-quartz-sand` (not researched; terminal: Mined raw material; constrained: unknown)
      - L4 Investment casting waxes and core binders `investment-wax-binders` (researched; constrained: no)
        - L5 Paraffin, microcrystalline and Fischer-Tropsch wax base stocks `paraffin-microcrystalline-wax` (not researched; terminal: Commodity refinery by-product; constrained: no)
        - L5 Wax fillers and resins (polystyrene, terephthalic acid, hydrocarbon resins, carnauba) `wax-fillers-resins` (not researched; terminal: Commodity chemicals; constrained: unknown)
        - L5 Wax injection presses and pattern-assembly equipment `wax-injection-presses` (not researched; constrained: unknown)
      - L4 Precision ceramic core injection dies, presses and firing/leach equipment `core-injection-tooling` (researched; constrained: unknown)
        - L5 5-axis milling, wire/sinker EDM and jig grinders for micron die making `tool-steel-edm-5axis-machines` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 High-temperature firing kilns and caustic leach autoclaves `core-firing-kilns-autoclaves` (not researched; constrained: unknown)
        - L5 Hot-work tool steel blocks for dies `tool-steel-h13` (not researched; terminal: Standard steel grade; constrained: no)
    - L3 Nickel superalloy ingot and remelt stock (VIM, VAR, ESR cast-and-wrought and master alloy) `superalloy-melt-stock` (researched; constrained: yes) (seen above)
    - L3 Superalloy elements: nickel, cobalt, rhenium, hafnium, tantalum, chromium, tungsten `sx-alloy-elements` (researched; constrained: yes) (seen above)
    - L3 Thermal barrier, bond and environmental barrier coatings `tbc-bond-coatings-aero` (researched; constrained: unknown) (seen above)
    - L4 EB-PVD and thermal spray coating equipment `coating-equipment-aero` (researched; constrained: yes) (seen above)
    - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown) (seen above)
  - L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings `rotating-disks-llp` (researched; constrained: yes) (seen above)
  - L3 Thermal barrier, bond and environmental barrier coatings `tbc-bond-coatings-aero` (researched; constrained: unknown) (seen above)
- L1 Engine controls and fuel system (FADEC, fuel pump and metering, sensors, actuators) `mod-controls-fuel` (researched)
  - L2 Environmental test chambers and automated test equipment for FADEC/valves `avionics-test-equipment` (not researched; constrained: unknown)
  - L2 Fuel pumps, metering units, actuators and engine sensors `fuel-control-sensors` (researched)
    - L3 Precision grinding, lapping and honing machines and flow test benches `precision-grinding-lapping-machines` (not researched; constrained: unknown)
    - L3 Precision machined hardened steel and aluminium pump and valve bodies, spools and sleeves `precision-machined-steel-alloy-housings` (not researched; constrained: unknown)
    - L3 Silicon and strain-gauge sensing elements, thermocouples and RTDs `strain-gauge-pressure-sensing-elements` (not researched; constrained: unknown)
  - L2 High-reliability engine-control electronics (microcontrollers, ASICs, PCBs, connectors) `hirel-electronics-controls` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Precision grinding, honing and lapping machines and coordinate measuring machines `precision-grinding-lapping-equipment` (not researched; constrained: unknown)
  - L2 Precision-ground pump and servo-valve parts (hardened steel, bearings, tungsten carbide) `precision-gear-pump-servo-parts` (not researched; constrained: unknown)
  - L2 Samarium-cobalt magnets for torque motors and resolvers `smco-magnets-torque-motors` (not researched; constrained: unknown)
  - L2 Thermocouple alloys and silicon/SOI pressure sensing elements `sensor-alloys-sensing-elements` (not researched; terminal: Commodity-level alloys and standard sensor dies; constrained: no)
- L1 Fan module (fan blades, fan case, fan frame) `mod-fan` (researched)
  - L2 Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) `composite-fan-blades` (researched)
    - L3 Aerospace carbon fibre and epoxy prepreg `carbon-fibre-prepreg` (researched; constrained: yes)
      - L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile) `pan-acrylonitrile-precursor` (researched; constrained: unknown)
        - L4 Acrylonitrile monomer (from propylene and ammonia) `acrylonitrile-monomer` (not researched; terminal: no reason given; constrained: no)
      - L4 Aerospace epoxy resins, toughening agents and curing agents `aerospace-epoxy-resin-systems` (researched; constrained: unknown)
        - L5 Aromatic amine hardeners (DDS, DDM-type) and thermoplastic/core-shell tougheners `aromatic-amine-curing-agents` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Batch reactors, hot-melt filming and prepreg impregnation lines `epoxy-resin-reactors-hot-melt-film-lines` (not researched; constrained: unknown)
        - L5 Epichlorohydrin, bisphenol A and phenol/aniline feedstocks `epichlorohydrin-bisphenol-a` (not researched; terminal: Basic commodity chemical; constrained: no)
      - L4 Carbon-fibre oxidation ovens, carbonisation furnaces and prepreg impregnation lines `carbon-fibre-furnaces-oxidation-ovens` (researched; constrained: unknown)
        - L5 Furnace hot zones, seals and exhaust treatment (graphite heaters, insulation, cyanide scrubbers) `high-purity-graphite-furnace-hot-zones` (not researched; constrained: unknown)
      - L4 PAN precursor fibre and acrylonitrile (from propylene and ammonia) `pan-precursor-acrylonitrile` (researched; constrained: unknown)
        - L5 Spinning solvents (DMSO, DMAc, DMF, zinc chloride, sodium thiocyanate), comonomers (itaconic acid, methyl acrylate) and spin finish `pan-spinning-solvents-comonomers` (not researched; constrained: unknown)
      - L4 Propylene and ammonia `propylene-ammonia-feedstock` (not researched; terminal: Commodity chemical feedstock; constrained: no)
    - L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts `titanium-mill-products` (researched; constrained: yes) (seen above)
    - L3 PAN precursor (polyacrylonitrile fibre, from acrylonitrile) `pan-acrylonitrile-precursor` (researched; constrained: unknown) (seen above)
    - L3 Toughened epoxy matrix resin (RTM and prepreg grade) `toughened-epoxy-rtm-resin` (researched; constrained: unknown)
      - L4 Epoxy base resins (bisphenol, aminophenol-type) and aromatic amine hardeners `epoxy-base-resins-amine-hardeners` (not researched; constrained: unknown)
      - L4 Toughening modifiers (core-shell rubber, thermoplastic particles) `resin-tougheners` (not researched; constrained: unknown)
      - L5 Aerospace autoclaves and cure ovens `composite-autoclaves` (researched; constrained: no)
        - L6 Autoclave controls, PLCs, thermocouples and vacuum pumps `autoclave-controls-instrumentation` (not researched; constrained: unknown)
        - L6 Large pressure-vessel welding and ASME code fabrication shops `pressure-vessel-fabrication` (not researched; constrained: unknown)
        - L6 Pressure-vessel steel plate, forgings and heads `pressure-vessel-steel-plate` (not researched; terminal: Commodity steel product.; constrained: no)
      - L5 Resin injection presses and precision steel moulds `rtm-presses-moulds` (researched; constrained: unknown)
        - L6 Invar 36 and tool steel plate/bar for precision moulds `invar-36-tooling-alloy` (not researched; constrained: unknown)
        - L6 Large 5-axis gantry machining centres for mould cutting `large-5-axis-machining-centres` (not researched; constrained: unknown)
    - L4 3D weaving looms, resin transfer presses and autoclaves `composite-tooling-looms` (researched; constrained: yes)
      - L5 Aerospace autoclaves and cure ovens `composite-autoclaves` (researched; constrained: no) (seen above)
      - L5 Jacquard heads and heavy-duty weaving loom builders `jacquard-loom-builders` (researched; constrained: unknown)
        - L6 Custom machine shops and controls for building bespoke looms `cnc-machine-shops-looms` (not researched; terminal: Not identified; too speculative to decompose.; constrained: unknown)
      - L5 Resin injection presses and precision steel moulds `rtm-presses-moulds` (researched; constrained: unknown) (seen above)
  - L2 Compressor blades, vanes, blisks and cases (titanium and nickel) `compressor-airfoils-cases` (researched; constrained: yes) (seen above)
  - L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) `main-shaft-bearings` (researched; constrained: unknown) (seen above)
  - L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings `rotating-disks-llp` (researched; constrained: yes) (seen above)
  - L3 Aerospace carbon fibre and epoxy prepreg `carbon-fibre-prepreg` (researched; constrained: yes) (seen above)
  - L3 Aerospace titanium: sponge, ingot and billet for fan and compressor parts `titanium-mill-products` (researched; constrained: yes) (seen above)
  - L3 Toughened epoxy matrix resin (RTM and prepreg grade) `toughened-epoxy-rtm-resin` (researched; constrained: unknown) (seen above)
  - L4 3D weaving looms, resin transfer presses and autoclaves `composite-tooling-looms` (researched; constrained: yes) (seen above)
- L1 High-pressure turbine module (stage 1 and 2 blades, vanes, disks, shrouds) `mod-hpt` (researched)
  - L2 Ceramic matrix composite (CMC) hot-section parts and SiC fibre `cmc-components` (researched; constrained: yes) (seen above)
  - L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) `main-shaft-bearings` (researched; constrained: unknown) (seen above)
  - L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) `sx-turbine-blades-aero` (researched; constrained: yes) (seen above)
  - L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings `rotating-disks-llp` (researched; constrained: yes) (seen above)
  - L3 Ceramic cores and investment shell systems for blade casting `ceramic-cores-aero` (researched; constrained: unknown) (seen above)
  - L3 Thermal barrier, bond and environmental barrier coatings `tbc-bond-coatings-aero` (researched; constrained: unknown) (seen above)
  - L4 Ceramic stereolithography and additive core printers `core-am-printers` (researched; constrained: unknown) (seen above)
  - L4 EB-PVD and thermal spray coating equipment `coating-equipment-aero` (researched; constrained: yes) (seen above)
  - L4 Rhenium (metal pellets, ammonium perrhenate) `rhenium` (not researched; terminal: Raw material; constrained: yes) (seen above)
  - L4 VIM remelt feedstock and master alloy for atomization `superalloy-master-alloy` (researched; constrained: yes) (seen above)
  - L4 Vacuum induction, vacuum arc and electroslag furnaces and SX casting furnaces `vim-var-esr-furnaces` (researched; constrained: unknown) (seen above)
- L1 Low-pressure turbine module `mod-lpt` (researched)
  - L2 Electron beam melting (EBM) printers `ebm-printers-tial` (not researched; constrained: unknown)
  - L2 Main shaft bearings (aerospace bearing steels, ceramic rolling elements) `main-shaft-bearings` (researched; constrained: unknown) (seen above)
  - L2 Single-crystal high-pressure turbine blades and vanes for jet engines (casting and coatings) `sx-turbine-blades-aero` (researched; constrained: yes) (seen above)
  - L2 Titanium aluminide (TiAl) powder and billet `titanium-aluminide-powder-billet` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Turbine and compressor disks and shafts (life-limited parts): powder-metal and cast-and-wrought superalloy forgings `rotating-disks-llp` (researched; constrained: yes) (seen above)
  - L4 Heavy closed-die, isothermal presses and ring mills `forging-presses` (researched; constrained: yes) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | [note kept private] | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Albany International (new to the engine) | NYSE:AIN | unknown (-) | strong | composite-fan-blades, composite-tooling-looms | [note kept private] | [note kept private] |
| CVD Equipment Corporation (dropped by a verifier) | Nasdaq Capital Market:CVV | unknown (-) | strong | cvi-furnaces-cmc, tbc-bond-coatings-aero, sic-fibre | [note kept private] | [note kept private] |
| Carpenter Technology | NYSE:CRS | unknown (-) | moderate | superalloy-melt-stock, pm-superalloy-powder, bearing-steels-si3n4 | What it is: a vacuum melter of specialty alloys, with 7 VIM furnaces and about 9,000 t of new high-purity melt capacity planned (management projection, commissioning early fiscal 2028). Aerospace and defense is over 60% of revenue. Management says the supply-demand imbalance will widen. Earnings dri | [note kept private] |
| Elmet Group Co. (new to the engine) | unconfirmed:ELMT | unknown (-) | moderate | forging-presses, rotating-disks-llp | What it is: the dies that shape engine disks in isothermal presses (hot dies at the same temperature as the metal) are made from molybdenum alloys. Elmet's CMC division revenue rose $15.3M (36.8%) in the quarter ended 2026-07-03, driven by higher isothermal forging dies for aerospace. That puts it o | [note kept private] |
| Hexcel Corporation (new to the engine) | NYSE:HXL | unknown (-) | moderate | carbon-fibre-prepreg, composite-fan-blades | What it is: carbon fibre and epoxy prepreg (fibre pre-soaked in resin) are the raw material of composite fan blades and cases and of the 787/A350 airframes. Hexcel is the one maker confirmed as supplying engine OEMs (CFAN is a customer) and is restarting idled Salt Lake City carbon-fibre lines (4 of | [note kept private] |
| PVA TePla AG | XETRA:TPE | unknown (-) | moderate | custom-furnace-builders-cvi, hip-gps-ceramic-sintering | [note kept private] | [note kept private] |
| TAT Technologies Ltd (new to the engine) | NASDAQ and TASE:TATT | unknown (-) | moderate | mcraly-bond-coats | [note kept private] | [note kept private] |
| Tronox Holdings | NYSE:TROX | unknown (-) | moderate | titanium-sponge | What it is: titanium sponge, the raw porous metal behind fan and compressor parts, needs titanium tetrachloride. Tronox supplies TiCl4 by pipeline to ATTM, the Saudi sponge plant (JV of AMIC and Toho), one of the few approved non-Russian rotor-grade sources. Earnings drivers: negligible next to its  | Contract terms and price; Whether the ATTM ramp reaches nameplate; Materiality to Tronox earnings (likely low) |
| USA Rare Earth, Inc. | NASDAQ:USAR | unknown (-) | moderate | heavy-rare-earth-separation-yttrium, ytterbium-oxide | Yttria is the key ingredient of the ceramic heat-shield coatings on turbine blades, and of the CMC environmental barrier coatings. Almost all separated yttrium comes from China, and its oxide price outside China is reported at 125 to about 196 times the Chinese price. USA Rare Earth is one of few li | [note kept private] |
| Azad Engineering Ltd | NSE:AZAD | unknown (-) | weak | mod-hpt, compressor-airfoils-cases | [note kept private] | Aero versus power-turbine split; Engine programs; Primary-source filing (NSE) check |
| Neo Performance Materials (Silmet, Estonia) | TSX:NEO | unknown (-) | weak | heavy-rare-earth-separation-yttrium, ytterbium-oxide | [note kept private] | [note kept private] |
| Nippon Carbon Co., Ltd. (new to the engine) | TSE:5302 | unknown (-) | weak | sic-fibre, cmc-components | What it is: it owns 50% of NGS Advanced Fibers, which makes the silicon carbide fibre (Hi-Nicalon type) that GE and Safran need for CMC shrouds and liners. GE and Safran own 25% each. Together with GE's Huntsville plant on licensed technology, NGS is effectively the only qualified source, a near-mon | Current JV ownership; Fibre revenue share; Capacity and expansion; Need a Nippon Carbon securities report (not an SEC filer) |
| Osaka Titanium Technologies (new to the engine) | TSE:5726 | unknown (-) | weak | titanium-sponge, titanium-mill-products | What it is: a Kroll-process titanium sponge maker, one of the few approved rotor-grade sources for fan and compressor parts. Press reports it is raising capacity from 40,000 to about 50,000 t/yr by FY2027 (not read from company PDF). Earnings drivers: sponge volumes and prices with aerospace titaniu | [note kept private] |
| Park Aerospace Corp. (new to the engine) | NYSE:PKE | unknown (-) | weak | carbon-fibre-prepreg, composite-fan-blades | What it is: a small maker of aerospace composite materials (prepreg), the same input class as Hexcel. Verifier confirmed the carbon-fibre-prepreg product but called the engine claim generic. Earnings drivers: widebody and engine composite ramp. Listed only as a watch idea because engine programme qu | Is it qualified on any GE or Safran engine part; Share of sales that is engine |
| SIFCO Industries | NYSE American:SIF | unknown (-) | weak | rotating-disks-llp, compressor-airfoils-cases, engine-aftermarket-mro | What it is: a small closed-die forger of turbine engine components. Receivables come from turbine engine makers and overhaul companies, and it plans around MRO schedules. Disks and shafts are life-limited parts replaced at shop visits, and forging capacity is scarce. Earnings drivers: forging demand | [note kept private] |

### Private makers to watch

- Consolidated Precision Products (CPP) (Private equity; GE Aerospace signed to acquire for $11.75B): Major casting capacity moving into GE ownership.
- Chromalloy (Private (Veritas Capital per node research; Carlyle per another entry, unresolved)): Blade repair, coatings and castings for aero and power turbines.
- NGS Advanced Fibers (Nippon Carbon 50%, GE 25%, Safran 25%): One of only two qualified SiC fibre sources.
- Aubert & Duval (Airbus, Safran, Tikehau (bought from Eramet in 2023, per knowledge)): European disk and powder forger and bearing-steel melter.
- ATTM (Saudi titanium sponge) (AMIC and Toho Titanium JV): New non-Russian rotor-grade sponge source, still ramping.
- Consarc (Inductotherm), INTECO, Centorr (Private): Vacuum melting and casting furnace builders with long lead times.
- CoorsTek, Lithoz, Remet (Private): Ceramic cores, 3D-printed cores and silicon nitride balls.
- Kulite (Private): Engine pressure sensors.
- Precision Castparts (PCC) (Berkshire Hathaway): With Howmet, the dominant critical-casting supplier.
- Advanced SiC Fiber Huntsville / NGS Advanced Fibers (GE Aerospace and Nippon Carbon JV): Captive SiC fibre supply for CMCs.
- Quintus Technologies (Private): Leading production hot isostatic press vendor (hypothesis).
- Aerolloy / PTC Industries (Listed in India (NSE:PTCIL) subsidiary activity; Aerolloy private arm): Titanium and superalloy castings with a VAR furnace order.
- Evident (Olympus NDT) (Private): Borescope and NDT inspection used in overhaul.

### Rejected

- Howmet Aerospace (HWM): [note kept private]
- ATI Inc. (ATI): Already known; large; disks, titanium and melt are central but the node is well covered. Best read-through to Carpenter and Elmet.
- DPC Holdings (Doncasters): Strong evidence (Q3 2026 revenue +39%) but already known to the engine and covered in the gas-turbines chain; part of its castings are IGT, not aero.
- IperionX: Verifier: not a maker of engine-grade titanium mill products; pre-commercial.
- FTAI Aviation: Verifier: narrowbody (CFM56, V2500) platform, no GE90 mention.
- TAT Technologies: Verifier: landing gear, APU and heat exchangers, not engine overhaul.
- StandardAero: Repair is aftermarket service, not composite blade manufacture; already known.
- [note kept private]
- Toho Titanium: Known list shows it delisted from TSE; ATTM JV is private.
- Haynes/VDM (Acerinox), Universal Stainless (Aperam): No longer separately listed; parents large; wrought sheet and bar, not single-crystal stock.
- Ecolab, Chemours: Tangential inputs (shell binder, zircon flour); under 5% of segment sales; core is a wrong node.
- Oerlikon, Linde AMT, Saint-Gobain, Sandvik, Curtiss-Wright: Coating and powder roles unverified from primary sources; large diversified parents.
- RBC Bearings, Timken, Schaeffler, SKF: [note kept private]
- MTU Aero Engines: [note kept private]
- Crane Co: Engine pressure sensors are a small part of a large diversified company; GE90 supply unconfirmed. SEC search for engine pressure sensors returned no hits.
- Park-Ohio (Ajax Tocco): Induction heating is fragmented and not a bottleneck; already known on the electrical-distribution chain.
- Elmet, CVD Equipment, SIFCO, Park Aerospace, Albany, Hexcel, Nippon Carbon, Osaka Titanium, Tronox, Carpenter: Already on the earlier shortlist for this chain.
- Universal Stainless: No longer an independent US listing in the engine's known list (Euronext Amsterdam APAM entry); premium-melt demand is real but not a new name.
- [note kept private]: [note kept private]
- Chinese rare-earth and graphite listings (China Northern Rare Earth, Shenghe, Xiamen Tungsten, Fangda, Jinbo): Product link to jet-engine grades unverified, state-linked, and aero qualification unlikely; kept only as context for the yttrium price gap.
- Chinese PAN, resin, silicone and refractory names, Hyosung, Aksa, Kukdo, Hoshine etc.: Industrial grades, commodity markets with no shortage signal, no aerospace-engine qualification evidence.
- Energy Fuels: Appeared in an SEC yttrium search through its pending Australian Strategic Materials acquisition, but I could not verify yttrium oxide output; park as an open lead.

### Chain findings

- The real bottleneck is upstream metal, not the engine: investment-cast single-crystal blades and vanes (Howmet, PCC, Doncasters, CPP, Chromalloy) and forged disks (ATI, PCC Wyman-Gordon, Howmet). GE paying about $11.75B for CPP, Howmet saying 2031 power-turbine capacity is sold out and Doncasters' Q3 2026 revenue +39% all point to castings. The castings are shared with data-center gas turbines (LM6000, LM9000), so aero and AI power compete for the same furnaces, cores and rhenium.
- Melt capacity is the second pinch: ATI (fifth VIM furnace, +25% fleet, about 80% pre-contracted) and Carpenter (+9,000 t) are adding furnaces, none before late 2027. That makes furnace builders (Consarc, ALD, SECO/WARWICK Retech) and long-term agreements the leading signals. Carpenter is the cleaner investable name than ATI because it is less covered.
- The tightest and least visible node is silicon carbide fibre: only NGS Advanced Fibers (Nippon Carbon 50%, GE and Safran 25% each) and GE Huntsville make engine-grade fibre. CVD Equipment is the only listed CVI furnace maker found, with 5 furnaces ordered 2022-24 from one unnamed customer, but its backlog is falling, so this is a lumpy, not a rising, signal.
- Where it is NOT the bottleneck: carbon fibre (Hexcel has idle lines; Teijin idled a US plant), main shaft bearings (no shortage evidence from any filer), and titanium sponge (market softened versus 2023-24 deficit warnings; the constraint is qualification time and the lack of US sponge, not price). Ceramic cores are plausibly a hidden co-constraint but no filer discloses a core shortage.
- Single-source structure at the composite end: Albany is the only LEAP fan blade and case supplier (cost-plus-fee), so its upside is volume, not price.
- Rare earths and by-product metals are the cross-chain risk: yttrium and ytterbium export licensing in China (April and October 2025) is already pausing some coaters, and rhenium (+90% in 2025) and hafnium (about +1,400% since 2022, per press, unverified) are by-products tied to copper-moly and nuclear zirconium, so they cannot scale with engines.
- Aftermarket: GE keeps IP and parts for the GE90; about 70% of the fleet has yet to have its second shop visit, which pulls on disks and blades. Independents (MTU, Lufthansa Technik, HAECO) are licensed. Only GE and LATAM (six-year agreement from 2021, to about mid-2027) are verified GE90 agreements.
- Likely links to the AI chips chain (not yet indexed): CVD/CVI furnaces and SiC-coated graphite hot zones, high-purity graphite and vacuum furnace builders are shared with wafer-processing equipment.
- Yttrium is the sharpest verified-by-press constraint in this pass: oxide outside China is reported at 125x to about 196x Chinese prices, China exports fell 26% y/y in Jan-Sep 2026, and Lynas yttrium is not due until 2028 (press, hypothesis).
- [note kept private]
- Dedicated CVI furnace supply is just two confirmed vendors, CVD Equipment and PVA TePla. CVD is already shortlisted; PVA TePla is the new, German-listed way to own CMC capacity growth.
- Most precursor and feedstock parts (polycarbosilane, PAN precursor, TiCl4, colloidal silica, epoxy) are captive inside Japanese or US integrated makers, so the listed 'maker' is the fibre or sponge company rather than a separate supplier.
- Surprise: many shortage signals sit in raw materials (hafnium, rhenium, yttrium, ytterbium) driven by Chinese export controls, not in engine hardware; hafnium has risen from about $4-5k/kg to about $12-13k/kg.
- [note kept private]
- Cross-chain overlap is strong: yttria coatings, airfoil castings and MCrAlY/aluminide coatings serve jet and power turbines alike (gas-turbines chain).
- [note kept private]

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| NGS Advanced Fibers | GE and Safran | 2012 onward | equity (joint venture, about 25% each, Nippon Carbon 50%) |  | Per search snippet; one source names Snecma as the holder | https://ceramics.org/company/ngs-advanced-fibers |

## [note kept private]

- Freeport-McMoRan (sx-alloy-elements): No primary source. Drop as a rhenium maker until an SEC or company document shows rhenium output. Rhenium is mainly recovered from moly roasters, and Molymet and Centerra's Langeloth are the documente
- Gaona Aero Material (SZ:300034) and Western Superconducting (SHA:688122) (superalloy-melt-stock): Evidence is a mismatched URL. Both are Chinese suppliers to domestic programmes and are not shown to supply GE/CFM. Drop from the Western chain unless a primary source shows qualification. Move to a s
- Japanese melters (Daido Steel, Proterial) (superalloy-melt-stock): No evidence and no listing. The Proterial private-buyout claim is not verified. Drop until a company report names engine-grade VIM supply.
- PTC Industries (Aerolloy) (superalloy-melt-stock): A superalloy-melt-stock maker with no source, duplicating the sx-turbine-blades-aero entry. Drop from melt-stock until a primary source is found.
- Ube Corporation (cmc-components): Duplicate of the sic-fibre UBE entry, and listed under cmc-components, where UBE does not make CMC parts. The only evidence is about silicon nitride, a different product. Keep UBE only as a fibre make
- CVD Equipment Corporation (cmc-components): Does not make CMC. It sells the furnaces others use to make CMC. Move to the equipment node (cvi-furnaces-cmc) and out of cmc-components. The 10-K says customers use its systems to make CMCs; it does 
- CVD Equipment Corp (sic-fibre): Equipment maker, not a fibre maker. The 10-K lists a CVD/CVI production coating system for CMC coatings on fibre preforms and tow-coating systems; the CVD page says no fibre is made. Remove from sic-f
- Erasteel (Eramet group) (pm-superalloy-powder): Erasteel is known for tool-steel and high-speed-steel powders. No primary source shows nickel superalloy disk powder. SEC full-text search finds no 'Erasteel' document. The bigger Eramet-linked supera
- Amaero International (ASX:3DA) (pm-superalloy-powder): Amaero's own Q3 2026 release (8-K, 2026-11-09) calls it a producer of refractory and titanium alloy spherical powders for additive manufacturing and PM-HIP. It runs three EIGA atomizers with about 480
- Pratt and Whitney (RTX) (forging-presses): The entry itself says Pratt is a user of isothermal presses, not a press builder. It does not belong as a maker under forging-presses. The Columbus GA operation is already covered under rotating-disks
- StandardAero (EB Airfoils) (composite-fan-blades): Repair and overhaul is aftermarket service, not manufacture of new composite fan blades. The filing does not say composite. Move it to an aftermarket node.
- Albany International (buyer) (carbon-fibre-prepreg): Record Albany as a buyer or customer of this node, not a maker.
- Albany International (AEC/ASC) (composite-tooling-looms): Albany is a user of the equipment. Do not list it as a maker of looms or tooling.
- Safran (Safran Aircraft Engines / Safran Aerosystems composites) (composite-tooling-looms): Safran owns weaving know-how but does not sell looms. Keep it as the customer and designer of the fan-blade preform, not as a loom maker.
- IperionX Ltd (titanium-mill-products): Not a maker of titanium mill products (ingot/billet) for engine parts. The cited 8-K/6-K says only that it is positioned as a domestic titanium supplier and has government awards: a positioning statem
- IperionX Ltd (titanium-sponge): Entry itself says it does not make sponge; it is a sponge-bypass powder route. A DIBC proposal naming titanium including sponge substitutes as a priority is a request, not a product. Drop from titaniu
- PVA TePla AG (vacuum furnaces) (vim-var-esr-furnaces): The entry's own evidence says no direct PVA evidence found and cites a SECO/WARWICK page, so there is no source for the claim. Aero/turbine link unconfirmed; drop from this node unless a primary sourc
- JTEKT (Koyo), NSK, NTN, Nachi-Fujikoshi, Minebea (main-shaft-bearings): Drop as a lumped entry: five different companies with no primary evidence. If kept, split per company. NSK, NTN and Minebea (aerospace bearings) are plausible aerospace bearing makers; JTEKT and Nachi
- SINTX Technologies (bearing-steels-si3n4): Does not supply aerospace bearing balls; medical-focused. Drop from this node.
- Metallus Inc. (formerly TimkenSteel) (main-shaft-bearings): Industrial bearing steel, not aerospace main shaft grade (M50, VIM-VAR). Drop for this node.
- Kyocera (main-shaft-bearings): No evidence of aerospace bearing balls; evidence link is unrelated. Drop unless a primary source is found.
- ATI Inc. (bearing-steels-si3n4): Bearing steel supply not supported; ATI belongs in superalloy/titanium nodes instead.
- Timken Company (steel segment) (bearing-steels-si3n4): Timken spun off its steel business as TimkenSteel (now Metallus) in 2014 (my knowledge); the 'steel segment' and Canton steelmaking claim is wrong for Timken. Timken is a buyer of bearing steel. Drop 
- Kyocera Corp (bearing-steels-si3n4): No evidence of aerospace silicon nitride balls; duplicate of dropped entry.
- RBC Bearings (bearing-steels-si3n4): Wrong node: RBC is a customer of bearing steel, not a maker. Keep only under main-shaft-bearings.
- TAT Technologies (engine-aftermarket-mro): The 20-F says TAT, through its Piedmont subsidiary, provides MRO for landing gear, APUs, and machining/plating, and makes heat exchangers and accessories at TAT Israel. The proposed 'life-limited part
- FTAI Aviation (engine-aftermarket-mro): The 10-K says FTAI is a leading independent engine maintenance platform focused on CFM56-5B, CFM56-7B and V2500 (737NG and A320ceo). A GE90 search of the filing found no mention. It is a narrowbody pl
- Energy Fuels Inc. (heavy-rare-earth-separation-yttrium): I read the 10-Q hits in context (efr-20260930.htm). Yttrium oxide appears only in a price table (Benchmark North American yttrium oxide $1,750/kg at 30 Sep 2026, $2,000 at 30 Oct 2026) and in a forwar
- Freeport-McMoRan (rhenium-moly-roaster-recovery): SEC full-text search for rhenium with make cues plus Freeport returned 0 filings in about 2.5 years. No primary evidence of rhenium recovery. Treat as unconfirmed and drop until a source appears. Free
- Nissin Electric Co., Ltd. (NHV) (electron-beam-curing-sic): The only evidence is a 2009 technical report that was never opened. No link to SiC-fibre supply. It is a generic accelerator maker, so drop as a maker of this node.
- Iwasaki Electric Co., Ltd. (Eye Graphics group) (electron-beam-curing-sic): [note kept private]
- IBA (Ion Beam Applications) (electron-beam-curing-sic): The evidence URL is only sec.gov, with no document. Own knowledge only. Rhodotron and Dynamitron machines are real products, but no link to SiC fibre. Drop for this node.
- Ushio Inc. (electron-beam-curing-sic): No source opened. Ushio e-beam tubes are for thin-film curing and sterilising. No fibre link. Drop.
- Noritake Co., Limited (continuous inert furnaces) (electron-beam-curing-sic): No source. Generic furnace maker, no SiC fibre link. Drop.
- SECO/WARWICK S.A. (electron-beam-curing-sic): No source and no link to continuous fibre firing lines. A generic vacuum furnace maker. Drop for this node.
- Lynas Rare Earths (heavy-rare-earth-separation-yttrium): The record itself says yttrium is planned, not confirmed. Not a current maker. Drop until production is shown.
- Iluka Resources (heavy-rare-earth-separation-yttrium): The record itself says the Eneabba refinery is under construction and not producing. Not a current maker.
- Shin-Etsu Chemical (polycarbosilane-precursor): The record says polycarbosilane itself is not confirmed and the role is only chlorosilane feedstock. Not a maker of this part.
- Wacker Chemie (polycarbosilane-precursor): Chlorosilane feedstock only; polycarbosilane not confirmed. Not a maker of this part.
- Kennametal (Deloro Stellite thermal spray powders) (ytterbium-oxide): Evidence was memory only. Stellite thermal-spray powders are metal/carbide alloys, not rare-earth oxide; Stellite is not a current Kennametal business as I recall (divested). No ytterbium oxide produc
- NioCorp Developments (ytterbium-oxide): Pre-production (Elk Creek not built). The cited exhibit is a planned offtake term listing Yb in a heavies carbonate, which is a mixed carbonate, not Yb2O3, and not a current product. Not a maker today
- Atlas Critical Minerals (ytterbium-oxide): Exploration company; a resource table entry is not production. Not a maker.
- Chugai Ro Co., Ltd. (custom-furnace-builders-cvi): Memory only, no CVI evidence. Generic industrial furnace maker.
- Koyo Thermo Systems (JTEKT group) (custom-furnace-builders-cvi): Not separately listed; blank listing; JTEKT is a bearings/steering group so parent listing adds no chain exposure. No CVI evidence.
- SECO/WARWICK S.A. (custom-furnace-builders-cvi): Makes vacuum furnaces; CVI not confirmed and cited release is generic. Vacuum furnace supplier, not CVI.
- ALD Vacuum Technologies (AMG Critical Materials) (custom-furnace-builders-cvi): No CVI evidence; melting and heat-treat furnaces only. Parent listing correct, subsidiary not itself listed.
- Fanuc (core-injection-tooling): Generic CNC and EDM maker; cited URL is the EDGAR search page, not evidence. No core-die link.
- DMG Mori (core-injection-tooling): Generic machine tools; no evidence of ceramic core die supply.
- Hermle (core-injection-tooling): Generic 5-axis machine builder; no core-die evidence.
- Morgan Advanced Materials (Certech) (core-injection-tooling): Makes ceramic cores (the product above this part), not the tooling; own note says tooling is captive. Wrong node.
- Energy Fuels / Lynas / Iluka / MP Materials / Ucore / USA Rare Earth (ytterbium-oxide): Bundle of six companies in one record; cannot be one listing. MP's filing lists Yb among heavy REE, which is not production. Split and check individually; Lynas and Iluka do not publicly sell Yb2O3 fr
- Osaka Titanium Technologies (in-house design) (kroll-reactors-distillation): Captive use, not a seller of Kroll equipment. Cited press piece is about capacity, not equipment.
- Toho Titanium (in-house design) (kroll-reactors-distillation): Captive. Cited Tronox 10-K says ATTM uses Tronox TiCl4: irrelevant to Kroll reactor supply and not about Toho equipment.
- ULVAC Inc. (kroll-reactors-distillation): No source for Kroll retorts.
- CVD Equipment Corp (carbon-fibre-furnaces-oxidation-ovens): Own note says no carbon-fibre line evidence. CVD tow-coating systems are not oxidation ovens.
- CVD Equipment Corp (coating-equipment-aero): Own record says not EB-PVD or thermal spray; wrong node.
- ULVAC Inc. (coating-equipment-aero): Aero TBC coater supply not verified.
- Sintx Technologies (si3n4-powder): Real Si3N4 user/producer but not a supplier to the engine chain; drop from the maker list (or keep only as a note on medical-grade powder).
- Taekwang Industrial (pan-precursor-acrylonitrile): unverified
- Nippon Carbon Co., Ltd. (in-house graphite/C/C) (graphite-hot-zones-cvi): unverified
- Jinduicheng Molybdenum Group (China) (isothermal-dies-tzm): unverified
- Picanol NV (jacquard-loom-builders): unverified
- Jingwei Textile Machinery Co., Ltd. (jacquard-loom-builders): unverified
- Toyota Industries Corporation (jacquard-loom-builders): unverified
- Tsudakoma Corp (jacquard-loom-builders): unverified
- Albany International (Albany Engineered Composites) (jacquard-loom-builders): refuted
- ALD Vacuum Technologies (AMG) (hip-and-extrusion-equipment): unverified
- Latrobe Magnesium (ASX:LMG) (magnesium-metal): Pilot only, not a commercial maker today.
- Ingersoll Rand Inc. (Gardner Denver, Nash) (vacuum-pumping-systems-melt): Quote lists power, mining, oil and gas, chemical, general industrial uses; no melt-furnace or VAR use. Class stays verified for the quote but it does not support this node.
- Graham Corp (vacuum-pumping-systems-melt): Evidence URL is a Leybold page that does not mention Graham; no source read for steel degassing or VAR.
- Kawasaki Heavy Industries (mod-hpt): No evidence of HPT parts; its known GE role is elsewhere in the engine (hypothesis).
- Servotronics, Inc. (acquired by TransDigm July 2025) (mod-controls-fuel): Not an independent public company. Also an 8-K dated 2025-07-01 is described as the merger agreement; the agreement is dated 2025-05-18.
- Nabtesco Corp (candidate) (mod-controls-fuel): No engine content evidence.
- Pfeiffer Vacuum (Busch) (vacuum-pumping-systems-melt): unverified
- Ebara Corporation (vacuum-pumping-systems-melt): ASML filing is semiconductor context; no melt use.
- Hanbell Precise Machinery (vacuum-pumping-systems-melt): Screw compressor maker; no vacuum evidence.
- IHI Corporation (mod-combustor): Listing as GE9X participant is not combustor evidence.
- Mitsubishi Heavy Industries (compressor-airfoils-cases): Found MHI role on GEnx is the combustor case, not compressor airfoils/cases; no GE9X or GE90 compressor role found. Wrong part for this node.
- Hindustan Aeronautics (compressor-airfoils-cases): Military engine licence production/MRO; no GE90/GE9X/LEAP compressor supply evidence; homepage only.
- AECC Aviation Power (compressor-airfoils-cases): Self-described as not on Western programmes; outside the chain's engines.
- Pall Aerospace (Danaher Corp, NYSE:DHR) (fuel-control-sensors): Fuel filter is not a fuel control or sensor, so wrong part for this node. SEC search found no Pall aerospace statement. Parent relationship is own knowledge.
- Servotronics Inc (fuel-control-sensors): The cited sentence is generic ('technology and expertise in applications for its servo valves') and says nothing about jet engine fuel control; SEC search found no engine link.
- Bystronic (repair-equipment): Sheet-metal laser cutting; no cladding or engine repair evidence; self-described marginal.
- Keyence (repair-equipment): General inspection sensors; no engine repair link, only an aggregator-style page.
- Cognex (repair-equipment): SEC search for aerospace use returned nothing; self-labelled unverified.
- Olympus Corporation (Evident, borescopes and NDT) (repair-equipment): NDT and borescope industrial business moved to Evident (private) in 2022, so the listed company no longer makes the part.
- Fujimi Incorporated (repair-equipment): Consumable powders, not equipment; already known (gas-turbines chain).
- Tocalo Co. (repair-equipment): Coating service firm, not an equipment maker for this node; already known (gas-turbines chain).
- Rolls-Royce plc (mod-fan): Trent engines are outside this chain's engines (GE90/GE9X/CF6/LEAP); context only.
- Pratt & Whitney (RTX) (mod-fan): GTF is not in the chain; no source read; listing field blank.
- Gelest (Mitsubishi Chemical Group subsidiary) (sic-fibre-precursor-polycarbosilane): Catalogue research quantities only; not a fibre-grade polycarbosilane supplier. The only evidence is an industry-report snippet. Not a public company itself.
- Gurit Holding AG (toughened-epoxy-rtm-resin): Evidence URL was a placeholder (example.invalid). Mainly wind and marine; aerospace small. No source.
- Olin Corporation (aerospace-epoxy-resin-systems): Commodity epoxy feedstock (epichlorohydrin, liquid and solid resins), not aerospace epoxy systems. The cited document is a 10-Q for Sept 2026, not a 10-K; quote search for aerospace in it returned not
- Westlake Corporation (Westlake Epoxy, incl. ex-Hexion epoxy) (aerospace-epoxy-resin-systems): General epoxy feedstock; the cited quote is about epoxy prices, not aerospace systems. Not an aerospace-qualified resin system maker on this evidence.
- Gurit Holding (aerospace-epoxy-resin-systems): Duplicate of Gurit entry; wind and marine focus, no aerospace evidence.
- Guangwei Composites (Weihai Guangwei) (aerospace-epoxy-resin-systems): A carbon fibre and prepreg maker, so a buyer or formulator of epoxy rather than a resin system maker; no source opened.
- Sintx Technologies, Inc. (core-am-printers): Silicon nitride materials maker and CMC developer; not a core printer maker.
- Desktop Metal, Inc. (core-am-printers): Acquired by Nano Dimension and delisted. Ceramic core printer role was never read. Attribute any binder-jet capability to Nano Dimension.
- Hexagon AB (ct-inspection-cores): No source at all (cited URL is a Nikon page). Drop until evidence.
- Nordson Corp (Matrix/Dage X-ray) (ct-inspection-cores): 10-K says X-ray systems serve semiconductor and PCB industries, not blades or castings.
- Varex Imaging (ct-inspection-cores): Component supplier (tubes, detectors) to CT makers, not a CT system maker for cores.
- Carbolite Gero (Verder Group) (hip-gps-ceramic-sintering): Private; research-scale furnaces, no source.
- Calumet, Inc. (investment-wax-binders): Evidence is an unread exhibit; no investment-casting wax link shown.
- Envista Holdings (Kerr) (investment-wax-binders): Dental waxes; no aerospace casting role evidenced.
- 3M (fused-silica-alumina-flours): 10-K confirms fused silica business sold June 2025; no longer a maker.
- SECO/WARWICK S.A. (hip-gps-ceramic-sintering): No source for ceramic GPS.
- Fujimi Incorporated (mcraly-bond-coats): Pure hypothesis; no source.
- Carpenter Technology (mcraly-bond-coats): MCrAlY unsupported.
- Johnson Matthey (platinum plating salts, Pt-aluminide co-developer with Rolls-Royce) (mcraly-bond-coats): 1981 co-development paper; platinum input supplier, not a bond coat maker, and its platinum business was reorganized in recent years. Unverified.
- SCI Engineered Materials (plasma-spray-powder-agglomeration): Not shown to make the part. SEC full-text searches for YSZ thermal-barrier powder returned 0 hits.
- Amaero Inc. (powder-screening-inspection): Buyer or user of sieving equipment, not a maker. Wrong alloy family.
- Metallus Inc. (superalloy-scrap-revert): Steel melter. It does not handle nickel superalloy revert in a way the filing shows.
- Luxfer Holdings (buyer, not a flour maker) (zircon-flour-aero): Buyer of zircon sand, not a flour maker; remove from the zircon flour node.
- Trio-Tech International (composite-autoclaves): Its autoclaves are semiconductor test pressure vessels, not aerospace composite cure autoclaves. Not a maker of this part.
- IperionX (zircon-flour-aero): Resource only, no production. Exclude from the maker list.
- Sumitomo Heavy Industries (press-fabrication-heavy-castings): Only an aggregator listing. It is not a maker of heavy-press frames on any evidence seen.
- Komatsu (Komatsu Industries) (press-fabrication-heavy-castings): Mid-size presses; the listing itself says it is probably not heavy-class. Drop for heavy press fabrication.
- Aida Engineering (press-fabrication-heavy-castings): Mainly stamping and servo presses, far below the tonnage needed. The maker's own record already says it is probably too small.
- SECO/WARWICK S.A. (induction-heating-furnaces-forging): Drop from this node; it stays under the VAR nodes.
- Schuler (Andritz) (rtm-presses-moulds): No evidence at all for RTM. Drop for this node.
- IperionX Ltd (ticl4-chlorination-feedstock): Not a TiCl4 maker. The cited 20-F/feasibility text is a plan to convert rutile to TiCl4 and sponge in future; candidate only. A search for IperionX with TiCl4 chlorination returned no SEC hits showing
- NioCorp Developments Ltd (ticl4-chlorination-feedstock): Development-stage; no Elk Creek production. The Oct/Nov 2026 filings list TiCl4 only among 'Other Products' in an offtake/marketing definition (future co-product). Not a maker today.
- Makino Milling Machine (core-injection-tooling): Die and mould machining is a core Makino business, but core-die role unverified. Spot check 2026-12-11: Makino sells machining centres and EDM machines that a toolmaker could use to cut core dies. It 
- Albany International (AEC, blade and case preform weaver; buyer) (carbon-fibre-prepreg): Confirmation 2026-12-11: makes 3D-woven carbon fibre preforms and resin-transfer-moulded composite components (fan blades and cases), not this part; listed under composite-fan-blades instead.
- DPC Holdings (Doncasters) (ceramic-cores-aero): Captive cores are not supported by any filing. The EDGAR browse URL is not a source. Confirmation 2026-12-11: makes Investment-cast turbine airfoils and structural castings, plus VIM superalloys, not 
- Park Aerospace Corp. (composite-fan-blades): Prepreg maker with a generic engine claim. Do not present it as a fan-blade supplier. Confirmation 2026-12-11: makes Aerospace thermoset prepregs and advanced composite materials used in jet-engine st
- SIFCO Industries (engine-aftermarket-mro): SIFCO is a forging maker (forging, heat treating, machining, testing), not an engine overhaul or PMA business. The 10-K says its receivables are due from turbine engine manufacturers and turbine engin
- Carpenter Technology (rotating-disks-llp): The original evidence cited an ATI filing and was marked hypothesis, which is right. The Carpenter filing says it produces powder metals and certain metal powders. It says nothing about turbine disk f
- Toho Titanium Co., Ltd. (titanium-mill-products): Listing wrong in this entry (shows TSE:5727 as live). Treat as subsidiary of JX Advanced Metals TSE:5016. Evidence is a trade-press snippet only (class hypothesis, correct). Only primary support found
- Ultra Clean Holdings (process-control-mfc-cvi): 

