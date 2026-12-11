# AI accelerator chips (GPUs and custom ASICs with HBM memory) from the packaged accelerator down to wafers, lithography, process materials, gases and their equipment

Chain file `sectors/datacenter/chains/ai-chips.json`, updated 2026-12-11. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| Nvidia quarterly revenue, Q3 FY2027 (quarter ended Oct 2026) | $115.8B total, +103% y/y; Data Center $107.6B, +110% y/y (about 93% of total) | quarter, Nov 2026 | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/ (company release dated 2026-11-17, seen only as a search-result summary, page not opened) |
| Nvidia Q4 FY2027 revenue guidance | $130.0B +/-3%, assuming no China data-center compute | quarter ending Jan 2027 | Same Nvidia press release (via search summary), 2026-11-17 |
| Nvidia FY2026 (year to Jan 2026) data center revenue growth and margin | Data Center revenue up 68% y/y; gross margin 71.1% (75.0% prior year); Blackwell the majority of Data Center revenue; Blackwell Ultra launched and scaled in FY26 | FY2026 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm (10-K filed 2026-02-25) |
| Nvidia supply and component commitments for upcoming products | $390B, up from $279B one quarter earlier, mainly memory bought under long-term agreements | as of Oct 2026 | https://www.guru3d.com/story/nvidia-q3-fy2027-usd-1158-billion-revenue-data-center-usd-1076-billion-usd-130-billion-q4/ (trade press, Nov 2026) |
| Nvidia buys HBM from three makers and CoWoS from TSMC | "We purchase memory from SK Hynix Inc., Micron Technology, Inc., and Samsung." "We utilize CoWoS technology for semiconductor packaging." | FY2026 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm (10-K, 2026-02-25) |
| AMD / OpenAI GPU purchase agreement | 6 gigawatts of AMD GPUs, first gigawatt on Instinct MI450 series, agreement dated October 2025 | deployments over multiple years (schedule not found) | https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm (AMD 10-K filed 2026-02-04) |
| TSMC capital spending (the foundry and CoWoS packager that builds nearly all of these chips) | 2025 actual NT$1,272,411M (US$40,895M at NT$31.11/US$). 2026 guided US$52B-56B, with capacity for 2 nm and 3 nm, plus specialty technologies and advanced packaging (Fab 24) | 2025 actual; 2026 is guidance (management_projection) | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm (20-F filed 2026-04-16) |
| TSMC CoWoS capacity estimates | About 120,000-140,000 wafers per month by end 2026 (TSMC alone); about 170,000 in 2027; about 260,000 by end 2028. Supply-demand gap was about 20% in mid 2026, seen narrowing to about 10% by end 2026 | end 2026 to end 2028 | https://www.trendforce.com/news/2026-09-14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/ and https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands (Sept and June 2026, via search summaries) |
| Micron DRAM revenue (HBM is a part of this) | $100.68B in FY2026 (year to Sept 2026) vs $28.58B in FY2025 and $17.60B in FY2024 | FY2026 | https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm (10-K filed 2026-10-09) |
| HBM market size | About $35B in 2025, about $58B in 2026; 2030 estimates range from about $98B up to $150B. SK hynix guides about 30% a year growth through 2030 | 2025-2030 | https://www.mordorintelligence.com/industry-reports/high-bandwidth-memory-market and https://www.tomshardware.com/tech-industry/sk-hynix-projects-hbm-market-to-be-worth-tens-of-billions-of-dollars-by-2030-says-ai-memory-industry-will-expand-30-percent-annually-over-five-years (search summaries, 2026) |
| HBM supplier share | Estimates vary: SK hynix 45-56%, Samsung 17-32%, Micron 21-23% | 2026 | Search summaries of trade press and a 2026 shipment dataset (Mordor, TrendForce bulletin 2026-06-23 https://www.trendforce.com/research/download/RP260623IP3) |
| HBM4 ramp status | All three makers reported qualified for Nvidia Vera Rubin. Samsung and Micron in HBM4 volume shipping by June 2026; SK hynix mass production pushed to 3Q26 over interface synchronisation issues. Micron 2026 HBM4 allocation reportedly sold out | 2026 | https://www.trendforce.com/research/download/RP260623IP3 (TrendForce HBM bulletin 2026-06-23, search summary) |
| ASML sales and units (the only maker of EUV scanners) | 2025 net sales EUR 32.7B (2024: EUR 28.3B); 535 new systems (2024: 583); gross margin 52.8%; 5,100 suppliers | FY2025 | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm (20-F filed 2026-02-25) |
| ASML latest quarter and 2027-28 outlook | Q3 2026 sales EUR 11.7B, net income EUR 5.0B, 113 new systems, net bookings about EUR 5.4B; Q4 guided EUR 14.2-15.2B and 2026 EUR 44-45B; ASML says planned 2027 and 2028 supply will fall short of customer demand and it is looking at adding capacity beyond the earlier +30% for 2028; High-NA moved from development to production | Q3 2026; guidance to 2028 | https://seekingalpha.com/pr/20684919 and https://investinglive.com/stocks/asml-says-2027-and-2028-supply-will-fall-short-of-demand-as-q3-sales-hit-a-record/ (Oct 2026, search summaries) |
| KLA backlog (inspection and metrology, the yield tools) | Backlog rose from $7.86B (30 Jun 2025) to $12.57B (30 Jun 2026) 'due to strong demand driven by the AI infrastructure buildout' | FY ended Jun 2026 | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm (10-K filed 2026-08-06) |
| Silicon wafer shipments | Global silicon wafer shipments +13.4% y/y in Q3 2026 (SEMI). SUMCO said on 2026-11-11 it cannot fill requested 300 mm volumes but forecast a FY2026 operating loss of JPY 3.3B because long-term contract pricing limits its upside | Q3 2026 | https://technode.global/prnasia/worldwide-silicon-wafer-shipments-increase-13-4-year-on-year-in-q3-2026-semi-reports/ and https://xenospectrum.com/en/sumco-q3-2026-price-sensitivity/ (search summaries) |
| Helium supply shock | Iranian strikes on Qatar gas-processing plants (Qatar is about one third of world helium) plus Strait of Hormuz shipping limits have cut helium supply and raised its price, per an equipment maker's annual report; recovery 'may take an extended period' | FY ended Sep 2026 | https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm (Amtech Systems 10-K filed 2026-12-09) |
| ABF substrate glass cloth (T-glass) shortage | Nittobo has about 90% of world T-glass supply, most 2025-26 output already allocated; Nittobo raised cloth prices up to 20% in 2025; Resonac announced a [withheld] price rise on its CCL and prepreg range from March 2026; substrate makers expected [withheld] q/q price rises in H1 2026; new greenfield substrate capacity not before 2027 | 2025-2027 | https://www.yolegroup.com/strategy-insights/ai-supply-chain-at-risk-between-t-glass-shortage-and-emerging-glass-core/ and https://www.tomshardware.com/tech-industry/shortages-of-crucial-chip-packaging-material-threatens-ai-accelerator-supply-chains-nittobos-fukushima-plant-is-tripling-capacity-but-itll-take-years-before-market (2025-26, search summaries) |
| ASE annual report risk statement on ABF substrates | ABF substrate 'may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI, elevated manufacturing difficulty, and heavy capital requirements for capacity expansion' | FY2025 | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm (ASE 20-F filed 2026-04-01) |
| Lead times | Not found in sources I could open. Nvidia says it places non-cancellable orders 'in advance of our historical lead times' and pays deposits to secure supply | FY2026 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm (10-K, 2026-02-25) |

## Tree

- **L1 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding)** `cowos-advanced-packaging` (high, 8 makers)
  - **L2 ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates)** `abf-substrates` (high, 9 makers)
    - **L3 ABF insulating film and its epoxy, silica filler and resin inputs** `abf-film-resin` (high, 4 makers)
      - **L4 High-purity silicon metal / quartz feed for synthetic silica** `abf-silica-feed-quartz` (medium, 0 makers)
      - **L4 PET carrier and protective films (optical-grade)** `abf-carrier-pet-film` (medium, 0 makers)
      - **L4 Precision roll-to-roll coating, drying and lamination lines for dry film** `abf-coating-lamination-equipment` (low, 8 makers)
        - **L5 Multi-zone clean drying ovens and solvent handling** `cleanroom-drying-ovens` (medium, 0 makers)
        - **L5 Slot-die and comma-coater heads, precision rolls and tension-control systems** `precision-coating-heads-dies` (medium, 0 makers)
      - **L4 Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives** `abf-epoxy-resin-hardener` (medium, 10 makers)
        - **L5 Aromatic diphenols and aryl acid chlorides for active-ester synthesis** `abf-epoxy-active-ester-monomers` (medium, 0 makers)
        - **L5 Epichlorohydrin, bisphenol and phenol feedstocks** `epichlorohydrin` (medium, 0 makers)
        - **L5 Glass-lined reactors and thin-film distillation for chloride purification** `epoxy-resin-reactors-purification` (medium, 0 makers)
      - **L4 Ultra-fine spherical fused silica filler (sub-micron, surface-treated)** `abf-spherical-silica-filler` (medium, 8 makers)
        - **L5 Flame/VMC spheroidizing furnaces, classifiers and jet mills** `vmc-flame-spheroidizing-furnaces` (medium, 0 makers)
        - **L5 Silane coupling agents for surface treatment** `silane-coupling-agents` (medium, 0 makers)
    - **L3 Copper foil, plating chemistry and drill/laser consumables** `substrate-copper-foil-chemicals` (medium, 14 makers)
      - **L4 Foil plating drums and electrodeposition lines** `titanium-drum-foil-equipment` (medium, 0 makers)
      - **L4 High-purity copper cathode / feedstock** `copper-cathode-ofhc` (medium, 0 makers)
      - **L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers** `plating-chemistry-desmear` (medium, 7 makers)
        - **L5 Organic plating additives (suppressors, accelerators, levelers)** `plating-additives-organic` (medium, 0 makers)
        - **L5 Palladium salts for electroless activation** `palladium-activator` (medium, 0 makers)
        - **L5 Plating lines: tanks, rectifiers, conveyors** `plating-line-hardware` (medium, 0 makers)
    - **L3 FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI** `fc-bga-substrate-equipment` (high, 8 makers)
      - **L4 CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources** `laser-sources-scanners-uv-light` (medium, 16 makers)
        - **L5 Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica)** `laser-crystals-optics-znse` (medium, 0 makers)
        - **L5 Precision servo motors and encoders (Japanese) for scanners and tools** `precision-servo-motors-encoders` (medium, 1 makers)
        - **L5 UV LED chips and spatial light modulators (DMD) for direct imaging** `uv-led-chips-dmd-modulators` (medium, 0 makers)
      - **L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers** `plating-chemistry-desmear` (medium, 7 makers) (seen above)
      - **L4 Precision servo motors, drives, linear stages and motion controllers (Japan)** `japanese-servo-motors-controllers` (high, 21 makers)
        - **L5 High-resolution optical/magnetic encoders and resolvers** `precision-encoders` (medium, 0 makers)
        - **L5 IGBT/SiC power modules and microcontrollers for servo drives** `power-semiconductors-drives` (medium, 0 makers)
        - **L5 Neodymium-iron-boron permanent magnets for servo motors** `rare-earth-magnets-ndfeb` (medium, 0 makers)
        - **L5 Stator winding and magnet-assembly machinery** `motor-winding-machines` (medium, 0 makers)
    - **L3 Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn** `low-cte-glass-cloth` (high, 9 makers)
      - **L4 Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines** `high-precision-looms` (low, 8 makers)
        - **L5 Heat-cleaning furnaces and silane finishing lines for glass cloth** `heat-cleaning-finishing-lines` (medium, 0 makers)
        - **L5 Precision reeds, heddles, shedding and servo electronics for looms** `loom-reeds-heddles-electronics` (medium, 0 makers)
        - **L5 Warping and sizing machines for glass yarn** `warping-sizing-machines` (medium, 0 makers)
      - **L4 Glass-melting furnaces and platinum-rhodium fibre-drawing bushings** `glass-yarn-furnace-bushings` (high, 7 makers)
        - **L5 Glass furnace refractories and furnace engineering (e.g. Saint-Gobain, AGC Ceramics)** `glass-furnace-refractories` (medium, 0 makers)
      - **L4 High-purity glass batch (silica sand, alumina, magnesia) for T-glass** `glass-batch-silica-alumina` (medium, 0 makers)
      - **L4 Platinum and rhodium alloy for bushings** `platinum-rhodium-alloy` (medium, 0 makers)
      - **L4 Silane coupling agents and sizing chemicals for glass cloth finishing** `silane-sizing-chemicals` (low, 5 makers)
        - **L5 Silicon metal, chlorosilanes and alcohols feedstock for alkoxysilanes** `silicon-metal-and-chlorosilanes` (medium, 0 makers)
  - **L2 Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers** `silicon-interposer` (high, 9 makers)
    - **L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles)** `silicon-wafers-300mm` (medium, 13 makers)
      - **L4 Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making** `crystal-growth-wafering-equipment` (medium, 13 makers)
        - **L5 Diamond wire and slurry for wafer slicing** `diamond-wire` (medium, 0 makers)
        - **L5 Fused-quartz crucibles for crystal growth** `high-purity-quartz-crucibles` (medium, 0 makers)
        - **L5 High-purity graphite hot zones** `high-purity-graphite-hot-zones` (medium, 0 makers)
        - **L5 Superconducting/magnetic-field coils for MCZ pullers** `superconducting-magnets-for-crystal-growth` (medium, 0 makers)
      - **L4 Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane)** `polysilicon-feedstock` (medium, 11 makers)
        - **L5 Large low-cost electricity (about 50-60 kWh per kg for Siemens)** `electricity-polysilicon` (medium, 0 makers)
        - **L5 Metallurgical-grade silicon metal (98.5-99.5%) and high-purity quartz** `metallurgical-silicon-metal` (medium, 0 makers)
        - **L5 Siemens CVD reactors (bell jars), hydrogenation converters, distillation columns and high-purity graphite chucks/electrodes** `polysilicon-reactors-graphite` (medium, 0 makers)
        - **L5 Trichlorosilane, hydrogen chloride, hydrogen and chlorine (process chemicals)** `trichlorosilane-chlorosilanes` (medium, 0 makers)
      - **L4 High-purity quartz sand and fused-quartz crucibles for crystal growth** `hpq-quartz-crucibles` (high, 10 makers)
        - **L5 Arc-fusion crucible moulding furnaces and graphite moulds/electrodes** `arc-fusion-crucible-furnaces` (medium, 6 makers)
          - **L6 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers)
          - **L6 High-purity isostatic graphite blocks (for moulds)** `isostatic-graphite-blocks-purification` (medium, 0 makers)
        - **L5 HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting)** `hpq-processing-equipment` (low, 7 makers)
          - **L6 Chlorine and HCl gas for hot chlorination** `hcl-chlorine-gas` (medium, 0 makers)
          - **L6 High-purity hydrofluoric and hydrochloric acid for leaching** `hf-semiconductor-acids` (medium, 0 makers)
          - **L6 Optical sorters, magnetic separators, flotation cells** `sorting-and-magnetic-separators` (medium, 0 makers)
        - **L5 Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination)** `spruce-pine-hpq-ore` (high, 5 makers)
          - **L6 Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination** `hcl-hf-chlorine-leach-chemicals` (medium, 0 makers)
          - **L6 Pegmatite quartz ore deposits (Spruce Pine mining rights)** `pegmatite-quartz-ore-mining` (medium, 0 makers)
        - **L5 Synthetic silica (SiCl4 / sol-gel) for crucible inner layers** `synthetic-fused-silica-feed` (medium, 11 makers)
          - **L6 Hydrogen and oxygen process gases** `hydrogen-oxygen-flame-gases` (medium, 0 makers)
          - **L6 Silicon alkoxides (TEOS/TMOS) for sol-gel** `silicon-alkoxides-teos` (medium, 0 makers)
          - **L6 Silicon tetrachloride (SiCl4) electronic grade** `silicon-tetrachloride-sicl4` (medium, 0 makers)
    - **L3 CMP slurries, pads and post-CMP cleaners** `cmp-consumables` (medium, 14 makers)
      - **L4 CMP polishers (Applied Materials, Ebara)** `cmp-tools` (medium, 0 makers)
      - **L4 Ceria and colloidal/fumed silica abrasive particles** `cerium-oxide-abrasive` (medium, 0 makers)
      - **L4 Polyurethane pad resins and pad conditioner diamond discs** `polyurethane-pad-material` (medium, 0 makers)
    - **L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors)** `deposition-precursors-targets` (medium, 26 makers)
      - **L4 Fluorine and anhydrous HF for WF6** `tungsten-hexafluoride-fluorine` (medium, 0 makers)
      - **L4 High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal** `ruthenium-molybdenum-refined-metal` (high, 0 makers)
      - **L4 PVD sputtering and ALD/CVD tools** `pvd-sputter-systems` (medium, 0 makers)
      - **L4 Vacuum melting, HIP, rolling and bonding equipment for targets** `target-vacuum-melting-hip-bonding` (medium, 0 makers)
    - **L3 EUV and ArF photoresists and high-purity process chemicals** `euv-photoresist-chemicals` (high, 11 makers)
      - **L4 Clean-room polymerisation, blending and filling lines** `resist-clean-synthesis-plant` (medium, 9 makers)
        - **L5 Fluoropolymer-lined/high-purity reactors, tanks and clean-room fit-out** `high-purity-reactors-tanks` (medium, 0 makers)
      - **L4 Coater/developer tracks and resist quality metrology** `resist-coat-develop-track` (medium, 9 makers)
        - **L5 ASML scanner-track interface and inline metrology (KLA, Onto, Hitachi High-Tech)** `lithography-scanner-interface` (medium, 0 makers)
      - **L4 Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists** `resist-photoacid-generators-monomers` (medium, 15 makers)
        - **L5 High-purity solvents (PGMEA etc.)** `high-purity-solvents-pgmea` (medium, 0 makers)
        - **L5 Specialty organic intermediates (adamantane derivatives, fluorinated sulfonic acids, triarylsulfonium precursors)** `resist-specialty-intermediates` (medium, 0 makers)
      - **L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH** `semi-grade-acids-solvents-wet-chem` (medium, 14 makers)
        - **L5 Acid-grade fluorspar and anhydrous HF** `acid-grade-fluorspar-hf` (medium, 0 makers)
        - **L5 Commodity feedstocks (sulfur, ammonia, methanol, propylene oxide, ethylene)** `methanol-ammonia-sulfur-commodity-feeds` (medium, 0 makers)
        - **L5 Sub-boiling distillation, ultra-clean tanks and fluoropolymer packaging** `high-purity-chemical-purification-equipment` (medium, 0 makers)
      - **L4 Ultra-pure filtration, purification and contamination-free packaging for resists** `resist-purification-filtration` (medium, 6 makers)
        - **L5 Cleanroom membrane casting and cartridge assembly lines** `membrane-casting-lines` (medium, 0 makers)
        - **L5 High-purity PFA/PTFE and HDPE resins for bottles and liners** `fluoropolymer-resin-high-purity` (medium, 0 makers)
        - **L5 Specialty filter membrane polymers and media (nylon, UPE, PTFE/PFA)** `filtration-membrane-polymers` (medium, 0 makers)
    - **L3 Polyimide/PBO and low-k dielectric films for RDL** `rdl-dielectrics-polyimide` (medium, 10 makers)
      - **L4 Coater/developer tracks and aligners/steppers for RDL polymer patterning** `rdl-coat-develop-track-litho` (medium, 0 makers)
      - **L4 High-purity solvents (NMP, GBL, cyclopentanone)** `high-purity-solvents-nmp-gbl` (medium, 0 makers)
      - **L4 Photoactive compounds (diazonaphthoquinone, photoinitiators)** `photoactive-compounds-pac-pag` (medium, 0 makers)
      - **L4 Specialty diamines and dianhydrides (PMDA, ODA, BPDA, PBO monomers)** `polyimide-monomers-diamines-dianhydrides` (medium, 0 makers)
    - **L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM** `wafer-thinning-grinding-dicing` (high, 13 makers)
      - **L4 Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF)** `dicing-grinding-consumables` (medium, 12 makers)
        - **L5 Acrylic UV-curable adhesives and polyolefin base film for tape** `adhesive-polymer-film` (medium, 0 makers)
        - **L5 Synthetic industrial diamond grit and micron powder** `industrial-diamond-grit` (medium, 0 makers)
      - **L4 TSV copper electroplating chemistry and precursors** `tsv-plating-chemistry` (medium, 6 makers)
        - **L5 High-purity copper sulfate / methanesulfonic acid electrolyte** `copper-sulfate-msa-electrolyte` (medium, 0 makers)
        - **L5 Proprietary plating organic additives (accelerator, suppressor, leveler)** `plating-organic-additives` (medium, 0 makers)
      - **L4 TSV deep-silicon etch and copper plating/liner/CMP tools** `tsv-etch-plating-tools` (medium, 10 makers)
        - **L5 RF power, vacuum pumps, ceramics and valves for etch/plating tools** `wfe-subsystems-rf-vacuum` (medium, 0 makers)
      - **L4 Temporary bonding adhesives, release layers and glass/silicon carriers** `temporary-bonding-adhesives-carriers` (medium, 12 makers)
        - **L5 Low-CTE glass wafer carriers** `glass-carrier-wafers` (medium, 0 makers)
      - **L4 UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders** `laser-debond-sources` (low, 6 makers)
    - **L3 i-line/KrF steppers and scanners with large-field stitching for interposer wiring** `mature-node-litho-steppers` (medium, 6 makers)
      - **L4 Large-field projection lenses and optics for i-line/KrF** `projection-lens-optics` (medium, 0 makers)
      - **L4 Nanometre wafer stages, encoders and alignment systems** `precision-wafer-stage` (medium, 0 makers)
      - **L4 i-line mercury lamps and KrF excimer lasers** `mercury-lamp-krf-laser` (medium, 0 makers)
    - **L4 TSV deep-silicon etch and copper plating/liner/CMP tools** `tsv-etch-plating-tools` (medium, 10 makers) (seen above)
  - **L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer** `tc-hybrid-bonders` (high, 8 makers)
    - **L3 Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures** `bonder-formic-plasma-modules` (medium, 9 makers)
      - **L4 Electronic-grade formic acid and nitrogen carrier gas** `formic-acid-electronic-grade` (medium, 0 makers)
      - **L4 Formic acid exhaust abatement and gas safety systems** `formic-abatement-systems` (medium, 0 makers)
      - **L4 RF plasma sources, vacuum chambers, mass-flow controllers** `bonder-plasma-sources-rf` (medium, 0 makers)
    - **L3 Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling** `bonder-heater-head-ceramics` (medium, 13 makers)
      - **L4 High-purity aluminium nitride powder** `aln-powder-high-purity` (medium, 0 makers)
      - **L4 Hot-press/sintering furnaces and precision lapping/grinding machines** `sintering-lapping-equipment` (medium, 0 makers)
      - **L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** `precision-ceramics-esc-quartz-parts` (high, 26 makers)
        - **L5 High-purity alumina, AlN, SiC and yttria powders** `high-purity-ceramic-powders` (medium, 0 makers)
        - **L5 Hot presses, sintering furnaces and precision grinding/lapping machines** `ceramic-sintering-grinding-equipment` (medium, 0 makers)
        - **L5 Yttria and yttrium-oxyfluoride coating materials** `yttria-coating-materials` (medium, 0 makers)
    - **L3 Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology** `hybrid-bond-prep-cmp-plasma` (high, 21 makers)
      - **L4 CMP polishing tools with integrated post-CMP clean** `cmp-polishing-tools` (medium, 2 makers)
      - **L4 Colloidal silica and ceria abrasive particles for CMP slurry** `cmp-abrasive-particles-ceria-silica` (medium, 1 makers)
      - **L4 Plasma activation and surface-clean modules for wafer bonding** `plasma-activation-modules` (medium, 2 makers)
    - **L3 Machine vision, alignment optics and lasers/cameras** `bonder-vision-optics` (medium, 16 makers)
      - **L4 CMOS and InGaAs SWIR image sensors for vision cameras** `industrial-image-sensors-swir` (medium, 0 makers)
    - **L3 Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders** `bonder-precision-motion-stages` (medium, 10 makers)
      - **L4 Granite and technical ceramic (alumina, SiC) stage bases** `granite-ceramic-bases` (medium, 0 makers)
      - **L4 Optical and magnetic linear encoders and glass scales** `linear-encoders-scales` (medium, 0 makers)
      - **L4 Precision grinding and lapping machines and metrology for stage parts** `lapping-grinding-machines` (medium, 0 makers)
      - **L5 Neodymium-iron-boron permanent magnets for servo motors** `rare-earth-magnets-ndfeb` (medium, 0 makers) (seen above)
    - **L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** `precision-ceramics-esc-quartz-parts` (high, 26 makers) (seen above)
  - **L2 Wafer and mask inspection and metrology for yield** `wafer-inspection-metrology` (high, 11 makers)
    - **L3 Calibration wafers, defect standards and reference materials** `cleanroom-test-wafers-reference-standards` (low, 9 makers)
      - **L4 Aerosol particle deposition and certification systems** `particle-deposition-systems` (medium, 0 makers)
      - **L4 Size-certified PSL and silica spheres** `psl-silica-certified-spheres` (medium, 0 makers)
    - **L3 Electron-beam columns, multibeam sources and SEM components** `ebeam-columns-electron-sources` (medium, 12 makers)
      - **L4 Column assembly, alignment, ultra-clean machining and beam-test benches** `ebeam-column-alignment-test-ultraclean` (medium, 0 makers)
      - **L4 Electron detectors, scintillators, PMTs and high-speed cameras** `ebeam-electron-detectors-scintillators` (low, 9 makers)
        - **L5 Czochralski crystal growth furnaces and vacuum aluminium coating equipment** `crystal-growth-furnaces-czochralski` (medium, 0 makers)
        - **L5 Photomultiplier tubes and silicon photomultipliers** `photomultiplier-tubes-sipm` (medium, 0 makers)
        - **L5 YAG:Ce / YAP:Ce single-crystal scintillators and P47 phosphor** `scintillator-crystals-yag-yap` (medium, 0 makers)
      - **L4 Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips)** `ebeam-electron-emitters` (low, 10 makers)
        - **L5 Electropolishing, UHV test and welding equipment for emitter tips** `emitter-tip-fabrication-equipment` (medium, 0 makers)
        - **L5 LaB6 and CeB6 single-crystal rods** `lanthanum-cerium-hexaboride-crystal` (medium, 0 makers)
        - **L5 Single-crystal tungsten <100> wire and rod** `single-crystal-tungsten-wire` (medium, 0 makers)
        - **L5 Zirconium source for ZrO coating (zirconium hydride, high-purity Zr)** `zirconium-hydride-oxide-coating` (medium, 0 makers)
      - **L4 Magnetic lens pole-piece alloys (permalloy and soft-iron), precision ceramics and tungsten** `ebeam-magnetic-lens-materials-ceramics` (medium, 0 makers)
      - **L4 Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam** `ebeam-multibeam-aperture-micro-optics` (low, 3 makers)
        - **L5 Deep reactive ion etch and lithography equipment for MEMS aperture fabrication** `ebeam-multibeam-deep-silicon-etch-equipment` (medium, 0 makers)
        - **L5 MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes)** `mems-wafer-foundry-for-multibeam` (medium, 0 makers)
      - **L4 Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies** `ebeam-uhv-vacuum-and-hv-supplies` (low, 14 makers)
        - **L5 Helium leak detectors, bakeout and clean-assembly equipment for UHV pumps** `uhv-pump-assembly-and-test-equipment` (medium, 0 makers)
        - **L5 High-voltage regulated power supplies (kV) for e-beam tools** `hv-power-supplies-ebeam` (medium, 0 makers)
        - **L5 Stainless/titanium UHV chambers and high-purity getter materials** `ultra-high-vacuum-chamber-machining` (medium, 0 makers)
      - **L4 Vibration-isolated precision stages, wafer handlers and active isolation** `ebeam-precision-stages-motion` (low, 6 makers)
        - **L5 Granite, ceramic and non-magnetic alloys for stage bodies** `vacuum-compatible-nonmagnetic-materials` (medium, 0 makers)
        - **L5 Linear motors, encoders and laser interferometers** `linear-motors-encoders-interferometers` (medium, 0 makers)
    - **L3 High-speed TDI/CMOS image sensors and GPU compute for defect classification** `inspection-sensors-compute` (low, 8 makers)
    - **L3 Precision DUV/UV optics, lasers and light sources for inspection tools** `inspection-optical-subsystems` (medium, 6 makers)
      - **L4 Low-damage UV optical coatings and precision polishing services** `uv-optical-coatings` (medium, 11 makers)
        - **L5 High-purity oxide and fluoride coating materials (HfO2, SiO2, Al2O3, MgF2, LaF3)** `coating-source-materials` (medium, 0 makers)
        - **L5 Ion-beam sputtering and coating deposition chambers** `ibs-coating-systems` (medium, 0 makers)
        - **L5 Ultra-precision polishing and surface metrology equipment** `optical-polishing-metrology` (medium, 0 makers)
      - **L4 Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion** `uv-nonlinear-crystals` (medium, 5 makers)
        - **L5 Flux-growth furnaces and polishing/coating equipment for borate crystals** `crystal-growth-furnaces-uv` (medium, 0 makers)
        - **L5 High-purity borate and flux raw materials (barium carbonate, boric acid, lithium and caesium salts)** `barium-borate-feedstock` (medium, 0 makers)
      - **L4 Pump lasers and diodes for DPSS UV lasers** `uv-pump-diodes` (low, 11 makers)
        - **L5 GaAs substrates and epitaxial wafers for laser diodes** `gaas-laser-epiwafers` (medium, 0 makers)
        - **L5 MOCVD epitaxy reactors** `mocvd-epi-tools` (medium, 0 makers)
      - **L4 UV-grade fused silica and calcium fluoride optical blanks** `uv-grade-fused-silica-caf2` (medium, 12 makers)
        - **L5 Acid-grade fluorspar and high-purity CaF2 powder** `high-purity-caf2-powder-fluorspar` (medium, 0 makers)
        - **L5 High-purity SiCl4 or silane feed for synthetic fused silica** `silicon-tetrachloride-synthetic-silica-feed` (medium, 0 makers)
        - **L5 Precision polishing and interferometric metrology for blanks** `optical-polishing-metrology-interferometers` (medium, 0 makers)
        - **L5 Vacuum Bridgman-Stockbarger crystal growth furnaces and precision annealing ovens** `crystal-growth-furnaces-caf2` (medium, 0 makers)
    - **L3 Ultra-precise air-bearing wafer stages and vibration isolation** `air-bearing-stages-motion` (low, 15 makers)
      - **L4 Linear and planar motors with rare-earth magnets** `linear-planar-motors-magnets` (medium, 0 makers)
      - **L4 Optical encoders and laser interferometers** `position-encoders-interferometers` (medium, 0 makers)
      - **L4 SiC, alumina ceramic and granite stage structures** `sic-ceramic-granite-stage-bodies` (medium, 0 makers)
      - **L4 Ultra-precision lapping, grinding and interferometric flatness metrology equipment** `ceramic-lapping-grinding-equipment` (medium, 0 makers)
    - **L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools** `vacuum-pumps-abatement` (medium, 8 makers)
      - **L5 Burners, plasma sources and ceramic/coated corrosion-resistant parts** `abatement-burner-plasma-modules` (medium, 0 makers)
      - **L5 Electric motors and drives for dry pumps** `pump-motors-and-drives` (medium, 0 makers)
      - **L5 Precision cast and machined pump rotors and housings** `vacuum-pump-castings-rotors` (medium, 0 makers)
      - **L5 Precision rotor grinding and machining centers** `precision-rotor-grinding-machines` (medium, 0 makers)
  - **L2 Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain)** `wet-process-grinding-equipment` (medium, 18 makers)
    - **L3 Diamond grinding wheels, back-grind tapes** `diamond-grinding-wheels-tapes` (medium, 0 makers)
    - **L3 Laser sources and air-bearing stages for debond and grinding** `uv-ir-laser-sources-spindles-stages` (medium, 0 makers)
    - **L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH** `semi-grade-acids-solvents-wet-chem` (medium, 14 makers) (seen above)
  - **L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D** `underfill-mold-compounds` (medium, 5 makers)
    - **L4 Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts** `electronic-epoxy-resins-hardeners` (medium, 19 makers)
      - **L5 Caustic soda** `caustic-soda` (medium, 0 makers)
      - **L5 Epichlorohydrin, bisphenol and phenol feedstocks** `epichlorohydrin` (medium, 0 makers) (seen above)
      - **L5 Glass-lined reactors, wiped-film distillation and flaking lines for high-purity resin** `resin-reactors-purification` (medium, 0 makers)
      - **L5 Phenol, cresol, biphenol, naphthol and dicyclopentadiene feedstocks** `phenol-cresol-biphenol-feedstocks` (medium, 0 makers)
    - **L4 Precision film coating, dispersion/milling and molding equipment for NCF and compression molding** `film-coating-lamination-equipment` (medium, 7 makers)
      - **L5 Precision slot-die coating heads and metering pumps** `slot-die-heads` (medium, 0 makers)
      - **L5 Vacuum chambers, precision platens, servo presses and heating systems for molding presses** `precision-motion-vacuum-components-molding` (medium, 0 makers)
      - **L5 Zirconia milling beads and mill liners** `bead-mill-media` (medium, 0 makers)
    - **L4 Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC** `spherical-silica-filler` (medium, 12 makers)
      - **L5 Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers** `spheroidization-furnaces` (medium, 0 makers)
      - **L5 High-purity quartz sand / fused silica feedstock and silicon metal powder** `high-purity-quartz-silica-feed` (medium, 2 makers)
      - **L5 Silane coupling agents for surface treatment** `silane-coupling-agents` (medium, 0 makers) (seen above)
- **L1 Accelerator wafer sort, final test, burn-in and system-level test** `accelerator-final-test` (high, 14 makers)
  - **L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards)** `hbm-stack-test-burn-in` (medium, 18 makers)
    - **L3 Burn-in boards and sockets** `burn-in-sockets-boards` (medium, 0 makers)
    - **L3 MEMS probe pins, ceramic and space-transformer substrates for probe cards** `mems-probe-pins-substrates` (medium, 0 makers)
    - **L3 Memory ATE test systems and wafer probers** `memory-ate-tester` (medium, 0 makers)
  - **L2 Probe cards and wafer probers** `probe-cards-wafer-sort` (high, 0 makers)
  - **L2 SoC automatic test equipment (testers)** `soc-automatic-test-equipment` (high, 0 makers)
  - **L2 Test handlers, burn-in systems and SLT cells** `burn-in-slt-handlers` (medium, 0 makers)
- **L1 HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill)** `hbm-stacking` (high, 4 makers)
  - **L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards)** `hbm-stack-test-burn-in` (medium, 18 makers) (seen above)
  - **L2 HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die** `dram-die-fab` (high, 8 makers)
    - **L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment)** `wfe-deposition-etch-cmp` (high, 36 makers)
      - **L3 CMP slurries, pads and post-CMP cleaners** `cmp-consumables` (medium, 14 makers) (seen above)
      - **L3 Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads)** `wfe-ceramic-quartz-parts` (high, 1 makers)
      - **L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors)** `deposition-precursors-targets` (medium, 26 makers) (seen above)
      - **L3 Dry vacuum pumps and gate valves** `high-vacuum-pumps-valves` (medium, 0 makers)
      - **L3 EUV and ArF photoresists and high-purity process chemicals** `euv-photoresist-chemicals` (high, 11 makers) (seen above)
      - **L3 Precision CNC machining, welding and ultra-clean cleaning/coating lines for tool subsystems** `wfe-subsystem-machining-equipment` (medium, 0 makers)
      - **L3 Precision machined modules, weldments and frame assemblies outsourced by tool makers** `wfe-precision-machined-modules` (medium, 0 makers)
      - **L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases** `electronic-specialty-gases` (high, 21 makers)
        - **L4 Crude helium from natural gas fields** `helium-supply` (medium, 0 makers)
        - **L4 Crude neon and krypton/xenon from steel-plant air separation units** `neon-crude-from-air-separation` (medium, 0 makers)
        - **L4 Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6)** `fluorspar-hydrofluoric-acid` (medium, 0 makers)
        - **L4 Gas purification, high-purity cylinders, valves and fluorine electrolysis cells** `gas-purifiers-cylinders-valves` (medium, 0 makers)
        - **L4 High-purity tungsten metal powder for WF6** `high-purity-tungsten-metal` (high, 0 makers)
        - **L4 Neon, xenon and helium recovery and recycling systems** `rare-gas-recovery-recycling-systems` (medium, 0 makers)
        - **L4 Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks** `silicon-metal-ammonia-hydrogen-feedstocks` (medium, 0 makers)
      - **L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** `precision-ceramics-esc-quartz-parts` (high, 26 makers) (seen above)
      - **L4 RF power generators and matching networks, gas panels, mass flow controllers and valves** `rf-power-gas-delivery` (medium, 13 makers)
        - **L5 Electropolished UHP stainless steel tubing and weldments** `uhp-stainless-tubing` (medium, 0 makers)
        - **L5 MFC sensors, micro-valves, ceramics and UHP valves/fittings** `mfc-sensors-valves-components` (high, 0 makers)
        - **L5 Orbital welding and UHP assembly cleanroom equipment** `orbital-welding-equipment` (medium, 0 makers)
        - **L5 RF power transistors, capacitors and ceramic/vacuum variable capacitors** `rf-power-electronics-ceramics` (medium, 0 makers)
      - **L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools** `vacuum-pumps-abatement` (medium, 8 makers) (seen above)
    - **L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles)** `euv-lithography` (high, 8 makers)
      - **L3 Actinic EUV mask-blank and mask inspection tools** `euv-actinic-inspection` (high, 2 makers)
        - **L4 Compact 13.5 nm EUV plasma light sources for metrology (e.g. Energetiq, Hamamatsu)** `euv-light-source-inspection` (medium, 0 makers)
        - **L4 Multilayer EUV mirrors and Schwarzschild-type imaging optics** `euv-mirror-optics` (medium, 0 makers)
      - **L3 EUV and ArF photoresists and high-purity process chemicals** `euv-photoresist-chemicals` (high, 11 makers) (seen above)
      - **L3 EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector** `euv-light-source` (high, 4 makers)
        - **L4 CO2 laser optics: diamond/ZnSe windows, mirrors, lenses** `co2-laser-optics-diamond-znse` (medium, 9 makers)
          - **L5 High-purity zinc and hydrogen selenide/selenium for CVD ZnSe growth** `cvd-znse-feedstock-zinc-selenium` (medium, 0 makers)
          - **L5 Ion-beam/ion-assisted coating and precision polishing for 10.6 micron optics** `ir-optical-coating-polishing-tools` (medium, 0 makers)
          - **L5 Microwave-plasma CVD diamond reactors and high-purity methane/hydrogen** `cvd-diamond-reactors-methane` (medium, 0 makers)
        - **L4 EUV collector: multilayer-coated large ellipsoidal mirror** `euv-collector-mirror` (high, 2 makers)
          - **L5 Collector substrate (large cooled mirror body, material not confirmed)** `euv-collector-substrate` (medium, 0 makers)
        - **L4 High-power pulsed CO2 drive laser and amplifier chain** `euv-co2-drive-laser` (high, 3 makers)
          - **L5 Kilowatt RF generators for CO2 gas discharge excitation** `rf-power-supplies-laser` (medium, 0 makers)
          - **L5 Laser gas mix (CO2, N2, He) and helium** `specialty-gases-co2-laser-mix` (medium, 0 makers)
          - **L5 Precision alignment, optical coating and vacuum/gas-flow assembly equipment for high-power laser build** `laser-amplifier-assembly-equipment` (medium, 0 makers)
        - **L4 Hydrogen buffer gas, vacuum vessel and pumps for the source** `euv-source-hydrogen-vacuum` (medium, 0 makers)
        - **L4 Multilayer (Mo/Si) deposition and metrology tools for collector mirrors** `euv-multilayer-coating-tools` (low, 4 makers)
          - **L5 High-purity molybdenum and silicon sputtering targets** `sputtering-targets-mo-si` (medium, 0 makers)
        - **L4 Tin droplet generator and high-purity tin** `euv-tin-droplet-generator` (low, 5 makers)
          - **L5 Droplet nozzle capillaries and piezo actuators** `droplet-nozzle-piezo` (medium, 0 makers)
          - **L5 Refined tin (smelting and electro-refining)** `refined-tin` (medium, 0 makers)
          - **L5 Vacuum distillation and zone refining equipment for tin** `tin-purification-equipment` (medium, 0 makers)
      - **L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles** `euv-mask-blanks-pellicles` (high, 10 makers)
        - **L4 Carbon nanotube and polysilicon pellicle membranes and frames** `cnt-pellicle-membranes` (medium, 9 makers)
          - **L5 CNT membrane CVD reactors (e.g. Canatu CNT100 SEMI)** `cnt-reactor-cvd` (medium, 0 makers)
          - **L5 Carbon nanotube (CNT) aerogel films (EUV-transparent, floating-catalyst CVD)** `carbon-nanotube-films` (high, 0 makers)
          - **L5 EUV pellicle transmission, durability and EUV-exposure test tools** `euv-pellicle-inspection-test` (medium, 0 makers)
          - **L5 Pellicle frames (low-outgassing alloy/Si frames) and mounting equipment** `pellicle-frames-mounting` (medium, 0 makers)
          - **L5 Polysilicon/SiN thin-film membrane wafers and etch release processing** `polysilicon-sin-membrane-wafers` (medium, 0 makers)
        - **L4 EUV actinic mask and blank inspection tools** `actinic-blank-inspection` (high, 3 makers)
          - **L5 Bright 13.5 nm plasma light source for inspection (e.g. Lasertec URASHIMA; Energetiq/Hamamatsu class)** `euv-inspection-light-source` (medium, 0 makers)
          - **L5 EUV multilayer mirrors and EUV-sensitive back-thinned CCD/TDI cameras** `euv-inspection-optics-detectors` (medium, 0 makers)
          - **L5 Ultra-high-vacuum chambers, nanometre stages and EUV-compatible mask handling** `uhv-nanostage-vacuum` (medium, 0 makers)
        - **L4 Molybdenum, silicon, ruthenium and tantalum-based absorber target materials** `mask-blank-sputter-targets-films` (medium, 0 makers)
        - **L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics** `fused-silica-ule-substrates` (medium, 9 makers)
          - **L5 High-purity silicon tetrachloride and titanium tetrachloride glass precursors** `silicon-tetrachloride-titanium-precursors` (medium, 0 makers)
          - **L5 Ultra-flat polishing and interferometry equipment for glass blanks** `glass-polishing-metrology-equipment` (medium, 0 makers)
      - **L3 EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates** `euv-optics-zeiss` (high, 3 makers)
        - **L4 Ion beam figuring and multilayer deposition systems for mirrors** `ion-beam-figuring-and-multilayer-coating-tools` (medium, 7 makers)
          - **L5 Broad-beam ion sources, grids and RF/vacuum components** `ion-sources-and-grids` (medium, 0 makers)
          - **L5 High-purity molybdenum, silicon and ruthenium sputter targets** `mo-si-sputter-targets` (medium, 0 makers)
        - **L4 Picometre-class interferometers and surface metrology** `euv-mirror-metrology-interferometry` (low, 7 makers)
          - **L5 Frequency-stabilised HeNe and single-frequency lasers** `stabilised-laser-sources` (medium, 0 makers)
          - **L5 Ion-beam figuring and magnetorheological polishing tools** `ion-beam-figuring-tools` (medium, 0 makers)
          - **L5 Reference flats and spheres (fused silica, ULE) and computer-generated holograms** `zerodur-ule-reference-flats` (high, 0 makers)
          - **L5 Vibration isolation and thermally stabilised metrology enclosures** `vibration-isolation-metrology-enclosures` (medium, 0 makers)
        - **L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics** `fused-silica-ule-substrates` (medium, 9 makers) (seen above)
      - **L3 High-purity tin for droplet generators** `tin-high-purity` (medium, 0 makers)
      - **L3 Ion beam deposition tools for multilayer mirror coating on blanks** `ion-beam-deposition-tools` (high, 2 makers)
        - **L4 Broad-beam ion sources, grids and power supplies for IBD** `ion-sources-and-ion-optics` (medium, 0 makers)
        - **L4 EUV actinic mask and blank inspection tools** `actinic-blank-inspection` (high, 3 makers) (seen above)
        - **L4 High-purity Mo, Si and Ru sputtering targets** `high-purity-mo-si-ru-sputter-targets` (medium, 0 makers)
        - **L4 UHV pumps and cleanroom blank-handling robots** `high-vacuum-pumps-and-robotics` (medium, 0 makers)
      - **L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases** `electronic-specialty-gases` (high, 21 makers) (seen above)
      - **L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** `precision-ceramics-esc-quartz-parts` (high, 26 makers) (seen above)
      - **L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics** `fused-silica-ule-substrates` (medium, 9 makers) (seen above)
      - **L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools** `vacuum-pumps-abatement` (medium, 8 makers) (seen above)
    - **L2 Ion implantation tools** `ion-implant` (low, 8 makers)
      - **L3 Dopant source gases (BF3, PH3, AsH3, GeF4)** `dopant-gases` (medium, 0 makers)
      - **L3 Vacuum pumps, high-voltage power supplies, magnets** `high-vacuum-pumps-power` (medium, 0 makers)
      - **L5 High-purity graphite hot zones** `high-purity-graphite-hot-zones` (medium, 0 makers) (seen above)
    - **L2 Photomasks and reticles (EUV and DUV masks) and mask writing** `photomasks` (medium, 12 makers)
      - **L3 Actinic EUV mask-blank and mask inspection tools** `euv-actinic-inspection` (high, 2 makers) (seen above)
      - **L3 E-beam mask writers (multi-beam and VSB)** `mask-writers` (high, 0 makers)
      - **L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles** `euv-mask-blanks-pellicles` (high, 10 makers) (seen above)
      - **L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics** `fused-silica-ule-substrates` (medium, 9 makers) (seen above)
    - **L2 Wafer and mask inspection and metrology for yield** `wafer-inspection-metrology` (high, 11 makers) (seen above)
    - **L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles)** `silicon-wafers-300mm` (medium, 13 makers) (seen above)
    - **L3 Deposition, etch, and capacitor-high-aspect-ratio process tools for DRAM** `dram-deposition-etch-equipment` (medium, 2 makers)
    - **L3 EUV and ArF photoresists and high-purity process chemicals** `euv-photoresist-chemicals` (high, 11 makers) (seen above)
    - **L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases** `electronic-specialty-gases` (high, 21 makers) (seen above)
  - **L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer** `tc-hybrid-bonders` (high, 8 makers) (seen above)
  - **L2 Wafer and mask inspection and metrology for yield** `wafer-inspection-metrology` (high, 11 makers) (seen above)
  - **L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D** `underfill-mold-compounds` (medium, 5 makers) (seen above)
  - **L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM** `wafer-thinning-grinding-dicing` (high, 13 makers) (seen above)
  - **L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** `precision-ceramics-esc-quartz-parts` (high, 26 makers) (seen above)
- **L1 Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming)** `leading-edge-logic-fab` (high, 6 makers)
  - **L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment)** `wfe-deposition-etch-cmp` (high, 36 makers) (seen above)
  - **L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles)** `euv-lithography` (high, 8 makers) (seen above)
  - **L2 Ion implantation tools** `ion-implant` (low, 8 makers) (seen above)
  - **L2 Photomasks and reticles (EUV and DUV masks) and mask writing** `photomasks` (medium, 12 makers) (seen above)
  - **L2 Wafer and mask inspection and metrology for yield** `wafer-inspection-metrology` (high, 11 makers) (seen above)
  - **L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles)** `silicon-wafers-300mm` (medium, 13 makers) (seen above)
  - **L3 CMP slurries, pads and post-CMP cleaners** `cmp-consumables` (medium, 14 makers) (seen above)
  - **L3 EUV and ArF photoresists and high-purity process chemicals** `euv-photoresist-chemicals` (high, 11 makers) (seen above)
  - **L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases** `electronic-specialty-gases` (high, 21 makers) (seen above)

## How it fits together

The end product is the packaged AI accelerator: a large compute die (Nvidia or AMD GPU, or a Broadcom/Marvell custom ASIC) sitting beside several HBM memory stacks on one module. Everything below is a layer that module depends on.

Layer 1, three separate hand-offs. (a) The compute die [leading-edge-logic-fab] is printed almost entirely by TSMC on N4/N3-class processes. (b) The HBM stacks [hbm-stacking] are built by only three companies, SK hynix, Samsung and Micron. Each stack is 8-16 thin DRAM dies joined by copper-filled vertical holes (TSVs). Micron's 10-K says its HBM4 12-high stack is in volume production and that it designs and makes its own base logic die. (c) The two are joined by 2.5D packaging, TSMC's CoWoS [cowos-advanced-packaging], which mounts the dies on a silicon interposer and then on a large substrate. CoWoS has been the main gate on accelerator shipments since 2023. Capacity figures (about 70k wafers/month at end-2025 heading to 120-140k at end-2026, with a 10-20% supply gap) come from press and are hypothesis. TSMC is sending interposer wafers to partners [silicon-interposer]. GlobalFoundries' own 6-K confirms a $2B, multi-year deal signed October 2026. TSMC's 6-K also mentions outsourcing to VIS. Finished accelerators are tested [accelerator-final-test].

Layer 2, the package: ABF substrates [abf-substrates] are the multi-layer boards under the module. Two Japanese materials suppliers set the ceiling. Ajinomoto makes the ABF insulating film [abf-film-resin], and Nittobo makes the T-glass cloth that keeps the board flat [low-cte-glass-cloth]. Each is estimated at about 90% share (press, hypothesis). Substrate makers are Ibiden, Unimicron, Nan Ya PCB, Kinsus, Samsung Electro-Mechanics and others. ASE's 20-F warns that ABF substrates may face shortages and longer lead times. Silicon Motion's 20-F names T-glass shortages as a risk. Both are verified. Substrate tool lead times reportedly went from about 6 to about 30 months [fc-bga-substrate-equipment]. HBM stacking also depends on bonders [tc-hybrid-bonders]. Hanmi leads thermo-compression bonding (about 71%, press), with ASMPT gaining. Besi leads hybrid bonding, and Applied Materials is raising its Besi stake to about 20% (Applied's release). Other inputs are wafer thinning and TSV tools [wafer-thinning-grinding-dicing] (Disco, EVG, SUSS) and underfill and film materials [underfill-mold-compounds] (Resonac, Namics and others, all unverified).

Layer 3, the fab tools and inspection. Both logic and DRAM dies need EUV lithography [euv-lithography], and ASML is the only maker. Its 20-F says output is limited by Carl Zeiss SMT, its sole optics supplier [euv-optics-zeiss]. The tin-plasma light source is ASML's Cymer unit with a TRUMPF CO2 laser [euv-light-source]. Mask blanks come from Hoya and AGC, together about 93% (report, hypothesis), with Veeco's ion-beam deposition tools used to coat them [euv-mask-blanks-pellicles]. ASML guides about 65 low-NA EUV tools in 2026 and says planned 2027-28 supply will fall short of demand (management projection). Masks [photomasks], deposition/etch/CMP [wfe-deposition-etch-cmp] (Applied, Lam, TEL) and ion implant [ion-implant] sit alongside. Inspection and metrology [wafer-inspection-metrology] is led by KLA, with Onto, Nova and Camtek in packaging and HBM inspection. Onto reports a volume agreement with an unnamed HBM maker.

Layer 4, materials. Photoresists and wet chemicals [euv-photoresist-chemicals] are dominated by JSR, TOK and Shin-Etsu. Press says they raised prices on 1 Oct 2026 and that JSR lead times reached about 4 months (hypothesis). Gases [electronic-specialty-gases] (helium, neon, NF3, WF6), CMP consumables, deposition precursors and sputter targets, vacuum pumps and abatement, RF and gas-delivery subsystems, and ceramic chamber parts [precision-ceramics-esc-quartz-parts] make up the rest.

Layer 5, raw materials. 300 mm wafers [silicon-wafers-300mm] come from five makers with about 90% share (Shin-Etsu, SUMCO, GlobalWafers, Siltronic, SK Siltron). They start from electronic-grade polysilicon [polysilicon-feedstock] and fused-quartz crucibles [hpq-quartz-crucibles]. The best quartz sand comes from Spruce Pine, North Carolina, estimated at 70-90% of supply (secondary sources). Hurricane Helene halted both producers there in 2024.

Where it is hard to expand: single or near-single sources (TSMC CoWoS, ASML/Zeiss, Ajinomoto, Nittobo, Hoya/AGC) combined with multi-year equipment and qualification lead times. My inference: the binding constraint moves between CoWoS, HBM and substrates, and capacity added in one layer is wasted if the next layer does not grow with it.

### Bottlenecks

- `cowos-advanced-packaging`: TSMC holds the large majority of CoWoS-class capacity. OSATs and Intel EMIB are secondary. Press puts demand 10-20% above supply in 2026 and capacity near 120-140k wafers/month at end-2026. Equipment lead times are 7-30 months. The class is hypothesis because the capacity and gap figures are press estimates. [hypothesis]
- `euv-optics-zeiss`: ASML's 20-F states output is limited by Carl Zeiss SMT, its sole and exclusive optics supplier. ASML says planned 2027-28 supply will fall short of demand (management projection). It is adding about 30% capacity in 2027. [verified]
- `abf-film-resin`: Ajinomoto is estimated at [withheld] of ABF film, with rationing and price rises of about [withheld] reported in press. The only verified part is ASE's 20-F warning of ABF shortage risk. The next film plant is not expected before about 2032. [hypothesis]
- `low-cte-glass-cloth`: Nittobo makes about 90% of T-glass (press). Silicon Motion's 20-F names T-glass shortages as a material risk (verified), and new capacity is not expected before 2027. Challengers (Taiwan Glass and others) are still in qualification. [hypothesis]
- `hbm-stacking`: Only three companies stack HBM at scale. Stack yield is the limiter, and TrendForce expects supply to stay short of demand into 2027. Micron's 10-K confirms HBM4 is in volume production but gives no capacity figure. [hypothesis]
- `tc-hybrid-bonders`: Hanmi is about 71% of TC bonders (press), with dual-sourcing to ASMPT and Hanwha under way. Besi leads hybrid bonding. Bonder throughput caps stack output, and tool lead times are unknown. [hypothesis]
- `euv-mask-blanks-pellicles`: Hoya and AGC hold about 93% (industry report), with Lasertec the main actinic inspection supplier. Veeco's 10-Q reports rising demand for IBD tools for mask blanks (verified). [hypothesis]
- `fc-bga-substrate-equipment`: Substrate tool lead times reportedly rose from about 6 to about 30 months because of a shortage of Japanese motion components. This rests on one Korean outlet relayed by TrendForce, so capex ordered now produces output in 2028 or later. [hypothesis]
- `euv-photoresist-chemicals`: JSR, TOK and Shin-Etsu hold about 85-90% of EUV resist. Press reports a joint price rise on 1 Oct 2026 and about 4-month lead times at JSR, which I could not verify. [hypothesis]
- `hpq-quartz-crucibles`: Spruce Pine, with two producers, is estimated at 70-90% of high-purity quartz. Hurricane Helene halted both in 2024, and a facility closure was reported for mid-2026 (unverified). Semiconductor-grade supply is tight even though the solar-grade market is oversupplied. [hypothesis]
- `silicon-interposer`: TSMC is outsourcing interposer wafers to VIS, UMC and GlobalFoundries. GlobalFoundries' 6-K confirms a $2B multi-year deal with ramp from H1 2028 (GF's own statement only). Outsourcing indicates in-house capacity is tight. The wider constraint is chip-on-wafer assembly. [verified]

## Connections to other chains

- **Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming)** (`leading-edge-logic-fab`)
  - the same product: TSMC 3nm-class leading-edge logic wafer fabrication in optical (`leading-edge-logic-fab`) [hypothesis, same_id]. Both chains have a node with the same node id (leading-edge-logic-fab).
  - the same makers: Silicon photonics PICs and foundry capacity in optical (`siph-pics`) [hypothesis, research]. TSMC makes both AI compute dies and SiPh/COUPE; its mature-node and 65 nm photonic lines are separate from leading-edge capacity but the customer (Nvidia, Broadcom) is shared.
  - competing uses: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, research]. Not the same node, but AI power-delivery ICs (PMIC/BCD) compete for 8-inch capacity that IGBT dies need.
- **HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill)** (`hbm-stacking`)
  - competing uses: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [hypothesis, research]. Co-packaged optics packaging uses the same hybrid/TC bonders, TSV and 2.5D/3D capacity (SoIC/CoWoS-class) as HBM accelerators, competing for bonders and OSAT capacity.
  - the same makers: Precision die bonders and active-alignment / fiber-coupling equipment in optical (`die-bonders-active-alignment`) [hypothesis, research]. Kulicke & Soffa, Besi-class and ASMPT-class precision die and thermo-compression bonders serve both optical module assembly and HBM stacking; same pool of bonder makers.
  - shared equipment: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. Wafer probe and test (FormFactor, Advantest, Teradyne) serve HBM known-good-die/stack test and silicon photonics test.
- **2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding)** (`cowos-advanced-packaging`)
  - the same product: CoWoS-class / COUPE advanced packaging in optical (`cowos-advanced-packaging`) [hypothesis, same_id]. Both chains have a node with the same node id (cowos-advanced-packaging).
  - competing uses: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [calculated, research]. Co-packaged optics uses CoWoS/SoIC/FOCoS-class lines at TSMC, ASE and Amkor, so CPO ramps draw on the same interposer, bonder and engineer capacity as GPUs.
  - the same makers: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [verified, research]. Same three packaging makers appear in the optical chain node.
  - competing uses: Co-packaged / near-packaged optics engines and external laser source (ELS) modules in optical (`cpo-optical-engines`) [hypothesis, research]. COUPE/CPO packaging competes with accelerator CoWoS-class capacity at TSMC and OSATs (TrendForce, per map record).
  - competing uses: Silicon photonics PICs and foundry capacity in optical (`siph-pics`) [hypothesis, research]. TSMC COUPE stacks the photonic die on SoIC/CoWoS-class packaging, so CPO engines compete with AI accelerators for the same advanced packaging capacity.
- **Accelerator wafer sort, final test, burn-in and system-level test** (`accelerator-final-test`)
  - shared equipment: Co-packaged / near-packaged optics engines and external laser source (ELS) modules in optical (`cpo-optical-engines`) [hypothesis, research]. Wafer and package test (FormFactor, Teradyne, Advantest) is used for CPO known-good-die test.
  - the same makers: Laser burn-in, reliability and wafer-level burn-in systems in optical (`laser-burn-in-test`) [hypothesis, research]. Burn-in and reliability test systems from Aehr, Chroma and others serve lasers and accelerator packages.
  - shared equipment: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. FormFactor probe cards, Advantest and Teradyne testers sell into both silicon-photonics wafer test and accelerator wafer sort and final test. FormFactor lists SK hynix as a 10%+ customer (10-Q, Sep 2026).
  - the same makers: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. FormFactor probe stations, Advantest and Teradyne testers sell into both silicon photonics wafer test and accelerator wafer test.
- **Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers** (`silicon-interposer`)
  - competing uses: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [verified, research]. Camtek's 6-K cites COUPE photonic engines on CoWoS, so CPO consumes the same interposer and chip-on-wafer capacity as accelerators.
  - the same makers: Silicon photonics PICs and foundry capacity in optical (`siph-pics`) [hypothesis, research]. TSMC, GlobalFoundries and Tower make both silicon photonics wafers and mature-node specialty wafers; GF's Malta and Fab 8 type mature capacity and its silicon photonics lines compete for the same 300 mm tools and engineering.
- **ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates)** (`abf-substrates`)
  - the same product: ABF / FC-BGA package substrates in optical (`abf-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (abf-substrates).
  - a shared input: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [hypothesis, research]. CPO modules sit on large ABF/FC-BGA substrates.
  - the same makers: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) in optical (`semiconductor-grade-isostatic-graphite`) [hypothesis, research]. Ibiden is a top ABF substrate maker and also a graphite and ceramics maker.
- **Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn** (`low-cte-glass-cloth`)
  - competing uses: Platinum for PtAl bond coats in gas-turbines (`platinum-group-metal-pt`) [hypothesis, research]. Glass fibre is drawn through platinum-rhodium bushings, so platinum-group metal supply and refurbishment is shared. Inferred from general process knowledge.
- **ABF insulating film and its epoxy, silica filler and resin inputs** (`abf-film-resin`)
  - a shared input: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. ABF needs sub-micron spherical silica, a finer grade from the same fused-silica industry (Denka).
  - a shared input: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Filled epoxy systems compete for epoxy resin and hardener supply.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. ABF is a silica-filled epoxy system and uses the same resin and hardener chemistry as electrical casting resins, though at tiny volume.
- **Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D** (`underfill-mold-compounds`)
  - a shared input: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Spherical fused silica is the main filler in underfill and mold compound.
  - a shared input: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Filled epoxy casting systems share epoxy resin and silica/alumina filler supply.
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Both rely on electronic-grade epoxy resins and hardeners.
  - a shared input: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Spherical alumina is the thermally conductive filler option in high-end underfill.
- **Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer** (`tc-hybrid-bonders`)
  - shared equipment: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [hypothesis, research]. Hybrid/thermo-compression bonders used for PIC+EIC stacking are the same tool class as for HBM and SoIC.
  - shared equipment: Co-packaged / near-packaged optics engines and external laser source (ELS) modules in optical (`cpo-optical-engines`) [hypothesis, research]. Precision die/hybrid bonding tools used for EIC-on-PIC stacking.
  - shared equipment: Precision die bonders and active-alignment / fiber-coupling equipment in optical (`die-bonders-active-alignment`) [hypothesis, research]. High-accuracy die and thermo-compression bonders from the same small maker pool (K&S, ASMPT, Besi class) serve optical module assembly and HBM stacking.
  - the same makers: Precision die bonders and active-alignment / fiber-coupling equipment in optical (`die-bonders-active-alignment`) [hypothesis, research]. ASMPT, Besi, K&S, Toray Engineering, Shibaura and others build advanced-packaging bonders and compete for the same engineering and component capacity.
  - the same product: Thermo-compression and hybrid bonders in optical (`tc-hybrid-bonders`) [hypothesis, same_id]. Both chains have a node with the same node id (tc-hybrid-bonders).
  - the same makers: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) in gas-turbines (`module-packaging-equipment`) [hypothesis, research]. Besi and K&S also sell die-attach tools for power-module packaging.
- **Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM** (`wafer-thinning-grinding-dicing`)
  - the same makers: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [verified, research]. Veeco's WaferEtch wet-processing line, which its 10-K says addresses wafer thinning, appears in both chains.
- **EUV lithography (scanners, optics, light source, mask blanks, pellicles)** (`euv-lithography`)
  - the same makers: CVD SiC coating furnaces and graphite purification/graphitization furnaces in optical (`cvd-sic-coating-furnaces`) [hypothesis, research]. Corning and Heraeus make high-purity fused silica that also appears in the optical chain. Corning ULE glass is the EUV substrate class. Check the overlap on fused silica nodes.
  - the same product: EUV lithography and advanced mask sets for 3nm in optical (`euv-lithography`) [hypothesis, same_id]. Both chains have a node with the same node id (euv-lithography).
  - shared equipment: DFB grating lithography: e-beam lithography and displacement Talbot lithography in optical (`grating-lithography`) [hypothesis, research]. Both chains depend on lithography and mask-writing ecosystems (JEOL, Raith e-beam tools), at very different scales. Weak link.
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Vacuum pumps and valves are a shared input class (EUV tools run in vacuum, as do turbine furnaces), though the grades differ. The link is plausible but the node id match was not verified closely.
  - the same makers: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [hypothesis, research]. TRUMPF supplies the CO2 drive laser that turns tin into EUV light and also sells industrial high-power lasers; same laser factory and optics suppliers.
- **EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates** (`euv-optics-zeiss`)
  - a shared input: High-purity quartz sand and synthetic silica for fused quartz in optical (`high-purity-quartz-sand-feed`) [hypothesis, research]. Both depend on high-purity synthetic/fused silica supply, but at very different grades; ULE and synthetic fused silica blanks are a much more demanding niche than flour for crucibles. Weak link, hypothesis.
- **EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector** (`euv-light-source`)
  - the same makers: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [hypothesis, research]. TRUMPF makes the EUV CO2 drive laser and also industrial lasers; the technology differs (CO2 vs fiber) but the maker is shared.
- **EUV mask blanks (multilayer-coated low-expansion glass) and pellicles** (`euv-mask-blanks-pellicles`)
  - shared equipment: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [verified, research]. Veeco's ion-beam deposition systems coat EUV mask blanks and laser facets (Veeco 10-K/10-Q).
  - the same makers: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [verified, research]. Veeco's ion-beam deposition (Spector IBD) is the tool used for EUV mask blank multilayers and for laser facet coatings; same product line and lead times.
  - the same makers: MOCVD reactors for InP/GaAs photonics (As/P-capable) in optical (`mocvd-reactors`) [hypothesis, research]. Veeco sells MOCVD reactors to photonics and IBD tools for EUV blanks, so one company's lead times serve both.
- **Wafer and mask inspection and metrology for yield** (`wafer-inspection-metrology`)
  - the same makers: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [verified, research]. KLA (via SPTS) makes etch tools in the optical chain and dominates inspection here.
  - a shared input: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. Vacuum-based fab and inspection tools use the same dry pump and abatement makers (Edwards, Ebara, Pfeiffer) as MOCVD exhaust.
  - the same makers: ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification in optical (`trace-impurity-analytics`) [hypothesis, research]. Thermo Fisher, Hitachi High-Tech, Bruker and Horiba also appear in chip metrology; analytical instrument makers overlap.
  - a shared input: NDT: X-ray/CT, ultrasonic, FPI and crystal-orientation inspection in gas-turbines (`ndt-ct-inspection`) [hypothesis, research]. Both rely on X-ray/electron imaging detectors and high-resolution CT-style imaging components; the link is generic and not verified.
- **Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment)** (`wfe-deposition-etch-cmp`)
  - a shared input: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, research]. Same dry pump and abatement suppliers.
  - the same product: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [hypothesis, research]. InP dry/wet etch tools are the same class of plasma etch equipment made by Oxford Instruments/SPTS (KLA) and Lam-class makers at smaller scale.
  - the same makers: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [hypothesis, research]. Large silicon etch makers (Lam, AMAT, TEL, Naura, AMEC) compete for the same etch-chamber subsystem supply; InP tools are a small niche beside them.
  - a shared input: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. Gas panels, MFCs and valves from Ichor, MKS and UCT are used in both fab tools and MOCVD reactors.
  - the same makers: MOCVD reactors for InP/GaAs photonics (As/P-capable) in optical (`mocvd-reactors`) [hypothesis, research]. MOCVD reactor makers Aixtron and Veeco are also CVD tool makers; they compete for the same vacuum, RF and gas-panel subsystems.
  - a shared input: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Deposition and etch tools use the same class of vacuum pumps and valves as turbine casting furnaces.
- **EUV and ArF photoresists and high-purity process chemicals** (`euv-photoresist-chemicals`)
  - the same makers: MOCVD-grade phosphine and arsine in optical (`hydride-gases`) [hypothesis, research]. Merck KGaA / EMD Electronics supplies high-purity chemicals and gases to both photonics epitaxy and chip fabs.
  - a shared input: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid in cooling (`acid-grade-fluorspar-hf`) [hypothesis, research]. Electronic-grade HF etchants and fluorinated resist components derive from the same fluorspar chain.
- **300 mm prime silicon wafers (and polysilicon, quartz crucibles)** (`silicon-wafers-300mm`)
  - the same makers: Photonics-SOI wafers (200/300mm) in optical (`photonics-soi-wafers`) [hypothesis, research]. Shin-Etsu, GlobalWafers and Soitec supply SOI wafers for silicon photonics and prime wafers for AI chips from related crystal-growth and wafering capacity.
  - the same product: 300 mm prime silicon wafers (donor and handle wafers) in optical (`silicon-wafers-300mm`) [hypothesis, same_id]. Both chains have a node with the same node id (silicon-wafers-300mm).
  - a shared input: Silicon photonics PICs and foundry capacity in optical (`siph-pics`) [hypothesis, research]. 300 mm photonics-SOI wafers are made by the same few wafer makers (Soitec, Shin-Etsu, SUMCO class) as other 300 mm SOI/silicon wafers.
  - a shared input: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, research]. Silicon wafers are the input of 200 mm power-semiconductor fabs, and crystal growers allocate pullers across sizes.
- **Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane)** (`polysilicon-feedstock`)
  - a shared input: Ferrosilicon, pig iron/scrap, electricity in electrical-distribution (`goes-ferrosilicon-power`) [hypothesis, research]. Polysilicon and ferrosilicon both start from silicon metal and cheap electricity.
  - a shared input: Polycarbosilane precursor polymer and high-purity silane feedstock for SiC fibre in aero-engines (`sic-fibre-precursor-polycarbosilane`) [hypothesis, research]. Both depend on chlorosilane chemistry (Shin-Etsu, Wacker, Tokuyama, Hemlock).
- **High-purity quartz sand and fused-quartz crucibles for crystal growth** (`hpq-quartz-crucibles`)
  - a shared input: High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling in optical (`high-purity-quartz-graphite-crucibles-indium`) [hypothesis, research]. Fused quartz ware uses the same high-purity quartz supply as silicon crystal-growth crucibles, which dominate demand for it.
  - the same makers: Quartzware, showerheads and reactor liners in optical (`mocvd-quartzware-showerheads`) [hypothesis, research]. Heraeus, Momentive, Shin-Etsu and Ferrotec make fused quartz for crucibles and for MOCVD quartzware, from the same Spruce Pine sand.
  - competing uses: Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification in optical (`zone-refining-sublimation-equipment`) [hypothesis, research]. High-purity quartz is also needed for silicon crystal growth crucibles, competing for the same feedstock.
  - competing uses: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Turbine investment-casting cores consume fused silica flour from overlapping quartz suppliers (Tosoh listed there).
  - competing uses: VIM crucible and refractory liners in rare-earth-magnets (`vim-crucibles-refractories-input`) [hypothesis, research]. Different material (fused quartz) but shared crucible-making skills; not a direct substitute.
- **Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making** (`crystal-growth-wafering-equipment`)
  - the same product: Wire saws, grinders, polishers and cleaning tools for wafering in optical (`crystal-growth-wafering-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (crystal-growth-wafering-equipment).
  - shared equipment: Indium phosphide (InP) substrates, 2- to 6-inch in optical (`inp-substrates`) [hypothesis, research]. Wire saws, grinders, polishers and epi reactors for wafering are the same classes of tool used for silicon.
  - a shared input: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) in optical (`semiconductor-grade-isostatic-graphite`) [hypothesis, research]. Silicon puller hot zones use the same fine isostatic graphite (Toyo Tanso, Tokai Carbon, SGL) as photonics crystal growth.
  - the same makers: VGF/VB crystal growth furnaces for InP and GaAs in optical (`vgf-crystal-growth-furnaces`) [hypothesis, research]. PVA TePla builds silicon pullers and VGF furnaces for InP/GaAs.
- **Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases** (`electronic-specialty-gases`)
  - a shared input: Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD in optical (`boron-halide-ammonia-precursors`) [hypothesis, research]. High-purity ammonia and halide gases draw on the same purification capacity.
  - the same makers: MOCVD-grade phosphine and arsine in optical (`hydride-gases`) [hypothesis, research]. Same industrial gas majors (Linde, Air Liquide, Merck, Nippon Sanso) and Chinese specialty-gas makers produce dopant gases including phosphine and arsine for silicon ion implant and epitaxy.
  - competing uses: High-purity argon in gas-turbines (`argon-gas`) [hypothesis, research]. Helium and argon from the same industrial-gas majors are used as atomizing gas for superalloy powder; helium is scarce. Node id approximate.
  - a shared input: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid in cooling (`acid-grade-fluorspar-hf`) [hypothesis, research]. NF3, WF6 and HF all come from fluorspar-based fluorine chemistry, which also feeds brazing flux for cooling hardware.
  - competing uses: Helium leak testing, skiving and microchannel machining equipment in cooling (`leak-test-skiving`) [hypothesis, research]. Helium for leak-testing liquid-cooling parts competes with fab helium use, per the Qatar shortage noted by the research agent.
- **CMP slurries, pads and post-CMP cleaners** (`cmp-consumables`)
  - a shared input: Indium phosphide (InP) substrates, 2- to 6-inch in optical (`inp-substrates`) [hypothesis, research]. Epi-ready polishing uses CMP-type slurries, pads and cleaners.
- **Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors)** (`deposition-precursors-targets`)
  - a shared input: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Sputter targets (Si, Ta, Ti, Al) feed dielectric coatings.
  - a shared input: Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification in optical (`mo-synthesis-alkyl-feedstock`) [hypothesis, research]. Not verified: AI-chip chain likely uses the same aluminium alkyl (TMA) for ALD alumina films; recorded as a hypothesis only, node id unconfirmed.
  - the same makers: Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) in optical (`mocvd-precursors`) [hypothesis, research]. Merck/EMD and JX Advanced Metals make precursors for both photonics MOCVD and chip-fab deposition.
  - competing uses: Hafnium in gas-turbines (`hafnium`) [hypothesis, research]. Hafnium high-k precursors and sputter targets for chip fabs buy the same hafnium metal.
  - competing uses: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. Semiconductor sputter targets and barrier layers consume high-purity tantalum from the same refiners (Materion Konasol acquisition, JX).
  - a shared input: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, research]. Chip fabs use tungsten (WF6, targets) for contacts; the turbine chain also draws on tungsten supply. Inferred from product knowledge.
  - the same makers: High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr in electrical-distribution (`cr-powder`) [hypothesis, research]. High-purity Cr is also used for sputter targets (Sirui chromium powder goes to superalloys and targets per snippet).
  - competing uses: Hafnium recovered from nuclear-grade zirconium refining (Zr/Hf solvent extraction, Kroll reduction) in aero-engines (`hafnium-zirconium-separation`) [verified, research]. Hafnium chloride and oxide for high-k gate precursors and sputter targets draw on the same scarce hafnium; Entegris lists hafnium precursors.
  - competing uses: Tantalum (crucibles, sheet) in rare-earth-magnets (`tantalum`) [hypothesis, research]. Tantalum sputter targets compete for the same refined tantalum; JX Advanced Metals and Plansee are on both.
- **Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools** (`vacuum-pumps-abatement`)
  - competing uses: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, research]. Fab tools take the same pumps and abatement capacity.
  - the same product: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. Same dry pumps and abatement used on fab deposition and etch tools; same vendors.
  - the same makers: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. Edwards, Pfeiffer and Ebara supply vacuum and abatement to photonics MOCVD and chip fabs.
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Same high-vacuum pump makers sell to turbine-casting vacuum furnaces; EUV and e-beam columns (ULVAC in the turbine chain) also need high vacuum.
  - the same makers: Helium leak testing, skiving and microchannel machining equipment in cooling (`leak-test-skiving`) [hypothesis, research]. Inficon and Pfeiffer sell helium leak detectors to cooling-part makers and chip-tool builders.
  - the same makers: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Edwards, Ebara and Pfeiffer sell dry pumps to chip fabs; competing demand for the same vendors' factories.
  - the same product: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same dry pumps and halogen/silane abatement used in fab CVD and epitaxy.
  - the same makers: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Pumps and corrosive-exhaust abatement for CVI are the same product family.
  - competing uses: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Semiconductor fabs are the largest buyer of dry vacuum pumps (ULVAC, Ebara, Edwards), so chip demand sets vendor priorities.
  - competing uses: Japanese and European vacuum furnace and jet mill builders in rare-earth-magnets (`ndfeb-ex-china-equipment-builders`) [hypothesis, research]. Vacuum pumps are demanded by semiconductor tools and by furnaces alike (ULVAC and others make both).
  - the same makers: Qualified rare-earth strip-casting furnace builders (delivery slots) in rare-earth-magnets (`strip-caster-furnace-builders-capacity`) [hypothesis, research]. ULVAC is also a major semiconductor vacuum equipment maker; its engineering and plant capacity serves both.
  - competing uses: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. Semiconductor fabs are the largest buyer of dry pumps; chip-fab demand sets the pump vendors' priorities and capacity, though magnet casters need only a small share.
- **RF power generators and matching networks, gas panels, mass flow controllers and valves** (`rf-power-gas-delivery`)
  - a shared input: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [hypothesis, research]. ICP etchers use RF generators, matching networks and gas panels also consumed by silicon wafer-fab tools.
  - the same makers: Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers in optical (`mo-cylinders-valves-purifiers`) [hypothesis, research]. Entegris and Ultra Clean supply purifiers and valves to photonics and chip fabs.
  - the same product: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. Same gas panels, MFCs and valves used on wafer-fab tools; same makers.
  - the same makers: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. Ultra Clean, MKS and Ichor supply gas panels and flow controllers to MOCVD and wafer-fab tools.
  - the same product: RF power generators, matching networks and gas panels in optical (`rf-power-gas-delivery`) [hypothesis, same_id]. Both chains have a node with the same node id (rf-power-gas-delivery).
  - the same product: Process control, mass flow controllers and furnace control software in aero-engines (`process-control-mfc-cvi`) [hypothesis, research]. The same MFCs, valves and gas panels are made by Horiba, MKS, Fujikin and Ichor, and CVI buys from the semiconductor-driven supply base.
- **Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)** (`precision-ceramics-esc-quartz-parts`)
  - the same makers: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, research]. Quartz and ceramic part makers overlap.
  - the same makers: Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules in optical (`laser-submounts-ceramic-packages`) [hypothesis, research]. Kyocera and Niterra supply AlN ceramic packages for lasers and ceramics for chip tools.
  - the same makers: Quartzware, showerheads and reactor liners in optical (`mocvd-quartzware-showerheads`) [hypothesis, research]. Same ceramic and quartz parts makers.
  - a shared input: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. AlN and Si3N4 powder and sintering capacity (Kyocera, Ferrotec, NGK) are shared with power-module substrates.
  - the same makers: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. Kyocera, Maruwa, Ferrotec, CeramTec and others make both precision ceramics and substrates
  - shared equipment: Isostatic/dry presses, high-temperature sintering kilns, precision grinding in electrical-distribution (`ceramic-forming-sintering-equipment`) [hypothesis, research]. Isostatic presses, kilns and precision grinders are shared.
  - the same makers: High-voltage porcelain, alumina ceramic and silicone-rubber housings in electrical-distribution (`ceramic-porcelain`) [hypothesis, research]. Kyocera, NGK and CoorsTek make both technical alumina ceramics and these parts.
  - a shared input: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Both rely on high-purity alumina powder.
  - the same makers: Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization) in electrical-distribution (`metallized-alumina-envelope`) [hypothesis, research]. Kyocera and CeramTec make alumina ceramics for vacuum interrupters and for chip-tool parts.
  - competing uses: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttria-coated chamber parts in chip fabs use the same yttrium oxide
  - shared equipment: Hot isostatic presses and gas-pressure sintering furnaces for ceramics in aero-engines (`hip-gps-ceramic-sintering`) [hypothesis, research]. Same hot-pressing and sintering equipment and technical-ceramics makers (CoorsTek, Morgan, CeramTec, Saint-Gobain).
  - a shared input: Ytterbium oxide and rare-earth disilicate EBC powders in aero-engines (`ytterbium-oxide`) [hypothesis, research]. Yttria and rare-earth oxide coatings also used in semiconductor chamber parts
- **Ultra-low-expansion glass and synthetic fused silica for masks and optics** (`fused-silica-ule-substrates`)
  - the same makers: Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) in optical (`fiber-cabling-connectivity`) [hypothesis, research]. Corning also makes fused silica for optics; synthetic silica capacity is shared know-how.
- **FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI** (`fc-bga-substrate-equipment`)
  - competing uses: Co-packaged / near-packaged optics engines and external laser source (ELS) modules in optical (`cpo-optical-engines`) [hypothesis, research]. CPO and optical engines also need ABF/high-layer substrates and packaging; they compete for the same substrate capacity and thus the same tool slots.
  - the same makers: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [hypothesis, research]. Laser sources and scanner optics (Coherent, MKS/Spectra-Physics class) serve substrate via drills and industrial lasers. Plausible, unconfirmed.
- **Precision DUV/UV optics, lasers and light sources for inspection tools** (`inspection-optical-subsystems`)
  - the same makers: Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO in optical (`micro-optics-lenses`) [hypothesis, research]. Coherent and other optics and crystal makers serve both inspection light sources and optical interconnect.
- **Electron-beam columns, multibeam sources and SEM components** (`ebeam-columns-electron-sources`)
  - the same makers: DFB grating lithography: e-beam lithography and displacement Talbot lithography in optical (`grating-lithography`) [hypothesis, research]. JEOL (TSE:6951) is already in the engine for the optical chain, and it also makes e-beam lithography tools and SEMs. Raith is also in the optical chain and makes e-beam writers and columns that overlap with SEM columns.
  - a shared input: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. E-beam columns need ultra-high vacuum pumps like those in the turbine vacuum node (ULVAC).
  - competing uses: Sintered NdFeB permanent magnets and rare earths in cooling (`ndfeb-magnets`) [hypothesis, research]. Magnetic lenses use high-grade magnetic materials; volumes are tiny next to cooling-pump motors, so this is a weak link.
- **HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards)** (`hbm-stack-test-burn-in`)
  - competing uses: High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) in optical (`cw-dfb-lasers`) [hypothesis, research]. Burn-in/test equipment makers (e.g. Aehr) serve both; weak link.
  - the same makers: Laser burn-in, reliability and wafer-level burn-in systems in optical (`laser-burn-in-test`) [hypothesis, research]. Wafer/stack burn-in tools and probe-contact technology overlap.
  - shared equipment: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. Probers and probe cards from FormFactor, MPI, Tokyo Electron are common to wafer test.
- **Ion beam deposition tools for multilayer mirror coating on blanks** (`ion-beam-deposition-tools`)
  - shared equipment: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Same family of ion beam deposition tools (Veeco) used for EUV mask blank multilayers; competing demand on Veeco IBD capacity.
  - the same makers: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Veeco Spector IBD for laser facet coating; same toolmaker
  - the same makers: MOCVD reactors for InP/GaAs photonics (As/P-capable) in optical (`mocvd-reactors`) [hypothesis, research]. Veeco also sells MOCVD
- **High-purity tin for droplet generators** (`tin-high-purity`)
  - the same product: High-purity tin (Sn) for LMC baths in gas-turbines (`tin-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (tin-high-purity).
- **Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders** (`bonder-precision-motion-stages`)
  - the same product: Sub-micron motion stages and piezo/air-bearing positioners in optical (`bonder-precision-motion-stages`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-precision-motion-stages).
  - the same makers: Sub-micron motion stages and piezo/air-bearing positioners in optical (`bonder-precision-motion-stages`) [hypothesis, research]. Index file lists Hiwin Mikrosystem (TWSE:4576) and Aerotech in the optical chain; node id guessed, check the index file.
  - a shared input: Precision die bonders and active-alignment / fiber-coupling equipment in optical (`die-bonders-active-alignment`) [hypothesis, research]. Both rely on sub-micron motion stages (Aerotech, PI, Newport/MKS).
- **Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling** (`bonder-heater-head-ceramics`)
  - the same product: Bond heads and ceramic heater tooling in optical (`bonder-heater-head-ceramics`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-heater-head-ceramics).
  - a shared input: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. AlN powder and sintered AlN ceramics are also used for DBC/AMB power substrates.
- **Machine vision, alignment optics and lasers/cameras** (`bonder-vision-optics`)
  - the same product: Machine-vision cameras and optics in optical (`bonder-vision-optics`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-vision-optics).
  - a shared input: Precision die bonders and active-alignment / fiber-coupling equipment in optical (`die-bonders-active-alignment`) [hypothesis, research]. Alignment cells use the same machine-vision cameras and optics as bonders.
- **Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology** (`hybrid-bond-prep-cmp-plasma`)
  - shared equipment: CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) in optical (`cpo-advanced-packaging`) [hypothesis, research]. Hybrid bond prep steps for SoIC-X style PIC/EIC stacking.
- **Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC** (`spherical-silica-filler`)
  - the same makers: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Japanese fused silica makers (Denka, Admatechs, Tatsumori) make spherical fused silica filler; casting flour is a different, ground (angular) product.
  - a shared input: Fused silica, cristobalite and alumina flours and grains in aero-engines (`fused-silica-alumina-flours`) [hypothesis, research]. Both use fused silica as feedstock.
- **Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts** (`electronic-epoxy-resins-hardeners`)
  - a shared input: Bushing-grade epoxy resin, hardener and filler casting systems in electrical-distribution (`bushing-epoxy-system`) [hypothesis, research]. Same base epoxy resin producers (Huntsman, Olin, Westlake, Nippon Steel Chemical, DIC, Nan Ya).
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Electronic-grade epoxy and anhydride hardeners come from the same producers and the same bisphenol A and epichlorohydrin base.
  - a shared input: Aerospace epoxy resins, toughening agents and curing agents in aero-engines (`aerospace-epoxy-resin-systems`) [hypothesis, research]. Specialty epoxies (novolac, multifunctional) from Nippon Steel Chemical & Material, DIC, Nippon Kayaku, Nan Ya, Kukdo compete for the same epoxy production lines as electronics grades.
  - a shared input: Toughened epoxy matrix resin (RTM and prepreg grade) in aero-engines (`toughened-epoxy-rtm-resin`) [hypothesis, research]. Both use bisphenol/novolac epoxy and amine hardeners from the same base-chemical producers (Huntsman, Westlake, Nan Ya, Kukdo-type houses).
- **Glass-melting furnaces and platinum-rhodium fibre-drawing bushings** (`glass-yarn-furnace-bushings`)
  - competing uses: Platinum for PtAl bond coats in gas-turbines (`platinum-group-metal-pt`) [hypothesis, research]. Platinum for PtAl bond coats competes for the same platinum supply
- **Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines** (`high-precision-looms`)
  - the same makers: 3D weaving looms, resin transfer presses and autoclaves in aero-engines (`composite-tooling-looms`) [hypothesis, research]. 3D weaving looms for composite preforms come from the same small textile-machinery industry.
  - the same makers: Jacquard heads and heavy-duty weaving loom builders in aero-engines (`jacquard-loom-builders`) [hypothesis, research]. Same industrial loom builders (Toyota Industries, Tsudakoma, Picanol, Dornier) make the air-jet and rapier looms used for ultra-thin glass cloth in AI chip substrates, so they compete for the same loom builders' attention and capacity.
- **Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives** (`abf-epoxy-resin-hardener`)
  - a shared input: Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation in electrical-distribution (`ri-paper-resin-cores`) [hypothesis, research]. Huntsman and other epoxy makers also supply resin to bushing and transformer insulation, sharing epichlorohydrin and bisphenol feedstock.
- **PET carrier and protective films (optical-grade)** (`abf-carrier-pet-film`)
  - a shared input: Spunbond nonwoven production lines (wide-width) in electrical-distribution (`pet-spunbond-lines`) [hypothesis, research]. Both use PET polymer as feedstock; PET chip grade supply competes at the margin, though volumes are very different.
- **EUV collector: multilayer-coated large ellipsoidal mirror** (`euv-collector-mirror`)
  - shared equipment: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Ion beam deposition tools used for laser facet coating overlap with the tool class for multilayer mirrors; Veeco serves both (its 10-Q cites compound-semiconductor demand from AI optical connectivity).
- **Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion** (`uv-nonlinear-crystals`)
  - the same makers: Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) in optical (`faraday-rotator-garnet`) [hypothesis, research]. Castech also makes Faraday rotator crystals for optical isolators. Node id is a guess from a grep of all_nodes.json, so check it.
- **UV-grade fused silica and calcium fluoride optical blanks** (`uv-grade-fused-silica-caf2`)
  - a shared input: Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO in optical (`micro-optics-lenses`) [hypothesis, research]. Fused silica optical blanks/wafers are an alternative lens-array substrate; competes for optical-grade silica makers (Corning, Hoya, AGC, Ohara).
- **Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies** (`ebeam-uhv-vacuum-and-hv-supplies`)
  - the same makers: High-capacity vacuum pump trains (roots blowers, dry/oil pumps) for melting furnaces in aero-engines (`vacuum-pumping-systems-melt`) [hypothesis, research]. Pfeiffer (Busch) also supplies melting-furnace vacuum pumping.
  - the same makers: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Same pump makers (Pfeiffer/Busch, Edwards, ULVAC) sell vacuum pump trains to other industries. Different pump class, though.
- **Synthetic silica (SiCl4 / sol-gel) for crucible inner layers** (`synthetic-fused-silica-feed`)
  - the same makers: Optical fiber and fiber preform (incl. bend-insensitive single-mode) in optical (`optical-fiber-preform`) [hypothesis, research]. Synthetic silica tubes and rods for preforms come from Heraeus, Shin-Etsu and Tosoh-type quartz makers that also serve fabs.
- **Arc-fusion crucible moulding furnaces and graphite moulds/electrodes** (`arc-fusion-crucible-furnaces`)
  - the same product: Arc-fusion crucible moulding furnaces in optical (`arc-fusion-crucible-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (arc-fusion-crucible-furnaces).
  - the same makers: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite makers (Toyo Tanso, Mersen, Entegris-POCO, Ibiden) supply hot zones elsewhere.
  - shared equipment: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Graphite supply expansion needs the same cold isostatic presses and graphitisation furnaces.
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Moulds are machined from high-purity isostatic graphite, the same product made by the same few carbon makers.
  - a shared input: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite in gas-turbines (`needle-coke-pitch-isographite`) [hypothesis, research]. Graphite feedstock coke and pitch.
  - competing uses: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Graphite moulds and electrodes draw on the same isostatic graphite.
- **Broad-beam ion sources, grids and power supplies for IBD** (`ion-sources-and-ion-optics`)
  - a shared input: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Broad-beam ion sources and grids are inputs to IBD tools.
- **Neodymium-iron-boron permanent magnets for servo motors** (`rare-earth-magnets-ndfeb`)
  - a shared input: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. Both use sintered NdFeB magnets; EC fan rotors compete for the same magnet supply.
  - the same product: Strip casters, jet mills, vacuum sintering furnaces in cooling (`magnet-furnaces-strip-caster`) [hypothesis, research]. Same NdFeB magnets and therefore same production equipment.
  - one is made from the other: NdPr metal and strip-cast alloy in cooling (`ndpr-metal-alloy`) [hypothesis, research]. NdPr metal and alloy feed NdFeB magnets for servo motors in the AI chip equipment chain.
  - a shared input: Dy/Tb oxide-to-metal and alloy metallization (fluoride/calciothermic/electrolytic) furnaces in cooling (`ree-metallization-reduction`) [hypothesis, research]. NdFeB magnets for servo motors use the same Dy/Tb metal.
  - competing uses: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. NdFeB servo magnets compete for Dy/Tb.
  - a shared input: Rotor retention sleeves and magnet coatings in cooling (`rotor-sleeve`) [hypothesis, research]. Same NdFeB magnets and platers as servo motors
  - the same makers: Samarium and cobalt for SmCo in cooling (`samarium-cobalt`) [hypothesis, research]. Shin-Etsu, TDK, Proterial make both NdFeB and SmCo.
  - a shared input: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. Servo motors for chip tools and EV traction motors draw on the same sintered NdFeB magnet capacity.
  - one is made from the other: Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources in rare-earth-magnets (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Servo, linear and planar motors in lithography and wafer tools use NdFeB magnets with Dy/Tb diffusion.
  - the same product: Magnet machining, coating, grain-boundary diffusion and magnetising in rare-earth-magnets (`magnet-finishing-coating-machining`) [hypothesis, research]. Servo-motor magnets need the same finishing.
  - one is made from the other: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [verified, research]. The magnets from these machines go into lithography and wafer-handling motors.
  - one is made from the other: Magnet recycling (swarf and end-of-life) and rare-earth-free alternatives (iron nitride, ferrite, reduced-dysprosium designs) in rare-earth-magnets (`magnet-recycling-alternatives`) [hypothesis, research]. Servo and linear motors in lithography and wafer-handling tools use NdFeB; recycled or reduced-Dy magnets are a possible cushion but qualification is slow.
  - one is made from the other: Magnet swarf and end-of-life magnet scrap (feed) in rare-earth-magnets (`magnet-swarf-recycling-feed`) [hypothesis, research]. Servo-motor NdFeB magnets for chip tools draw on the same Dy and Tb supply that scrap recycling aims to supplement.
  - one is made from the other: NdPr metal and NdFeB alloy (fluoride molten-salt electrolysis, strip-cast alloy flake) in rare-earth-magnets (`ndpr-metal-alloy`) [hypothesis, research]. Servo, linear and planar motor magnets in lithography and wafer handling depend on this alloy.
  - one is made from the other: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Wafer-stage and lithography motors use NdFeB magnets built from this oxide.
  - the same product: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Servo-motor magnets for chip tools are the same sintered NdFeB, from Shin-Etsu, Proterial, TDK and JL Mag, per the research agents. Makers named are not confirmed from primary sources.
  - the same makers: Samarium-cobalt magnets for defense, aerospace and high-temperature motors (samarium metal, cobalt) in rare-earth-magnets (`smco-magnets`) [hypothesis, research]. Servo motor magnets for chip tools are mostly NdFeB, but Shin-Etsu, TDK and Proterial also make SmCo; the same magnet plants and furnaces serve both.
- **High-resolution optical/magnetic encoders and resolvers** (`precision-encoders`)
  - the same product: High-resolution optical/magnetic encoders and resolvers in rare-earth-magnets (`precision-encoders`) [hypothesis, same_id]. Both chains have a node with the same node id (precision-encoders).
- **IGBT/SiC power modules and microcontrollers for servo drives** (`power-semiconductors-drives`)
  - the same makers: 200 mm silicon wafer fab capacity for IGBT dies in gas-turbines (`8-inch-silicon-wafer-foundry`) [hypothesis, research]. Infineon, Mitsubishi Electric and Fuji Electric make IGBTs for servo drives too.
  - the same product: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) in gas-turbines (`module-packaging-equipment`) [hypothesis, research]. Same IGBT/SiC power module family, built on the same tools.
  - a shared input: Busway, bus duct, UPS, static switches and PDUs (white-space power) in electrical-distribution (`busway-ups-pdu`) [hypothesis, research]. UPS rectifiers/inverters use IGBT/SiC modules from Infineon, Mitsubishi Electric and Fuji Electric.
  - the same product: IGBT/SiC power modules and film capacitors for UPS in electrical-distribution (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
  - a shared input: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. EC fan drive boards use the same class of MOSFET/IGBT power chips and microcontrollers.
  - a shared input: Variable frequency drives and motor controls in cooling (`vfd`) [hypothesis, research]. Same IGBT/SiC power modules and MCUs feed servo drives and VFDs.
  - a shared input: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. IGBT/SiC modules for drives.
  - the same product: IGBT/SiC power modules and microcontrollers for servo drives in rare-earth-magnets (`power-semiconductors-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (power-semiconductors-drives).
- **Stator winding and magnet-assembly machinery** (`motor-winding-machines`)
  - competing uses: Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) in electrical-distribution (`winding-wire`) [hypothesis, research]. EV traction-motor flat wire (hairpin) competes for the same flat-wire drawing and enamelling capacity
  - the same product: High-speed rotor balancing, automatic winding and motor test equipment in cooling (`rotor-balancing-winding-equipment`) [hypothesis, research]. Same stator winding machinery (Nittoku, Aumann, Odawara) listed in the AI chips chain.
  - shared equipment: EV and hybrid traction motors (permanent-magnet synchronous) in rare-earth-magnets (`ev-traction-motors`) [hypothesis, research]. Stator winding and magnet-assembly machinery is the same equipment family used to scale EV motor lines.
  - the same product: Stator hairpin winding and magnet-insertion assembly machinery in rare-earth-magnets (`motor-winding-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (motor-winding-machines).
- **Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination** (`hcl-hf-chlorine-leach-chemicals`)
  - a shared input: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Hydrochloric acid and chlorine chemistry is the same commodity.
  - a shared input: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Hydrochloric acid is the same chlor-alkali commodity.
- **High-purity aluminium nitride powder** (`aln-powder-high-purity`)
  - the same product: High-purity aluminium nitride powder in gas-turbines (`aln-powder-high-purity`) [hypothesis, same_id]. Both chains have a node with the same node id (aln-powder-high-purity).
  - a shared input: Silicon nitride AMB and alumina/AlN DBC ceramic substrates in gas-turbines (`amb-dbc-ceramic-substrates`) [hypothesis, research]. AlN DBC uses the same high-purity AlN powder and ceramic sintering
- **Hot-press/sintering furnaces and precision lapping/grinding machines** (`sintering-lapping-equipment`)
  - shared equipment: Spray-drying, sintering and plasma densification equipment for YSZ powder in gas-turbines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. Ceramic sintering furnaces overlap.
- **Epichlorohydrin, bisphenol and phenol feedstocks** (`epichlorohydrin`)
  - a shared input: Filled epoxy resin and anhydride hardener for vacuum impregnation in electrical-distribution (`epoxy-ris-resin`) [hypothesis, research]. Same epichlorohydrin and bisphenol A feedstocks.
- **Flame/VMC spheroidizing furnaces, classifiers and jet mills** (`vmc-flame-spheroidizing-furnaces`)
  - shared equipment: Calcining kilns, micronizing mills and classifiers for zircon flour in gas-turbines (`zircon-calcining-milling-equipment`) [hypothesis, research]. Jet mills and fine classifiers are also needed for spheroidized filler powders.
- **MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes)** (`mems-wafer-foundry-for-multibeam`)
  - the same product: MEMS wafer foundry and silicon deep-etch processing (SOI wafers) in optical (`mems-wafer-foundry-for-multibeam`) [hypothesis, same_id]. Both chains have a node with the same node id (mems-wafer-foundry-for-multibeam).
  - shared equipment: OCS MEMS mirror arrays and 2D fiber collimator arrays in optical (`ocs-mems-mirror-arrays`) [hypothesis, research]. Silicon deep-etch MEMS wafer processing and deep reactive ion etch tools are shared with MEMS aperture fabrication.
- **Deep reactive ion etch and lithography equipment for MEMS aperture fabrication** (`ebeam-multibeam-deep-silicon-etch-equipment`)
  - the same product: Deep reactive ion etch and lithography equipment for MEMS in optical (`ebeam-multibeam-deep-silicon-etch-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (ebeam-multibeam-deep-silicon-etch-equipment).
  - shared equipment: OCS MEMS mirror arrays and 2D fiber collimator arrays in optical (`ocs-mems-mirror-arrays`) [hypothesis, research]. Deep reactive ion etch tools used for MEMS mirrors.
- **High-purity silicon tetrachloride and titanium tetrachloride glass precursors** (`silicon-tetrachloride-titanium-precursors`)
  - a shared input: Germanium tetrachloride (GeCl4), fiber-optic grade in optical (`germanium-tetrachloride`) [hypothesis, research]. Same family of high-purity chloride glass precursors made with similar distillation equipment.
- **Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica)** (`laser-crystals-optics-znse`)
  - the same makers: Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO in optical (`micro-optics-lenses`) [hypothesis, research]. Fujian Castech (002222.SZ) and Coherent make precision optics in both chains.
- **Precision servo motors and encoders (Japanese) for scanners and tools** (`precision-servo-motors-encoders`)
  - competing uses: Defense and aerospace motors, actuators and guidance systems in rare-earth-magnets (`defense-aerospace-actuators`) [hypothesis, research]. Precision servo motors compete for the same SmCo/NdFeB supply and for motor-winding capacity.
- **High-purity quartz sand / fused silica feedstock and silicon metal powder** (`high-purity-quartz-silica-feed`)
  - a shared input: Quartzware, showerheads and reactor liners in optical (`mocvd-quartzware-showerheads`) [hypothesis, research]. Fused quartz depends on high-purity quartz sand (Spruce Pine) or synthetic silica; competes with crucible demand.
  - competing uses: High-purity fused silica grain and flour in gas-turbines (`fused-silica-flour-feed`) [hypothesis, research]. Competes for high-purity quartz feed; chips take far purer grades, so little real overlap in casting grade.
- **Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers** (`spheroidization-furnaces`)
  - shared equipment: Spray-drying, sintering and plasma densification equipment for YSZ powder in gas-turbines (`plasma-spray-powder-agglomeration`) [hypothesis, research]. Plasma and flame spheroidization reactors serve both ceramic spray powders and electronics fillers.
  - the same product: Plasma spheroidization reactors in gas-turbines (`spheroidization-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (spheroidization-furnaces).
- **RF power, vacuum pumps, ceramics and valves for etch/plating tools** (`wfe-subsystems-rf-vacuum`)
  - a shared input: InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) in optical (`inp-etch-tools`) [hypothesis, research]. Vacuum pumps, ceramics and valves for etch tools come from the same subsystem suppliers.
- **Silicon tetrachloride (SiCl4) electronic grade** (`silicon-tetrachloride-sicl4`)
  - a shared input: Germanium tetrachloride (GeCl4), fiber-optic grade in optical (`germanium-tetrachloride`) [hypothesis, research]. GeCl4 is co-vaporised with SiCl4 in the preform deposition process; both are chloride glass precursors.
  - a shared input: Optical fiber and fiber preform (incl. bend-insensitive single-mode) in optical (`optical-fiber-preform`) [hypothesis, research]. High-purity SiCl4 is the main glass-forming feed for preforms and also for synthetic silica used in chips.
  - the same product: Silicon tetrachloride (SiCl4), fiber grade in optical (`silicon-tetrachloride-sicl4`) [hypothesis, same_id]. Both chains have a node with the same node id (silicon-tetrachloride-sicl4).
- **SoC automatic test equipment (testers)** (`soc-automatic-test-equipment`)
  - the same makers: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. Advantest and Teradyne testers feed photonics test cells.
- **Probe cards and wafer probers** (`probe-cards-wafer-sort`)
  - a shared input: Laser burn-in, reliability and wafer-level burn-in systems in optical (`laser-burn-in-test`) [hypothesis, research]. Wafer-level contact (probe cards and WaferPak contactors) uses similar MEMS probe and substrate supply.
  - the same product: Probe cards and wafer probers in optical (`probe-cards-wafer-sort`) [hypothesis, same_id]. Both chains have a node with the same node id (probe-cards-wafer-sort).
  - the same makers: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) in optical (`siph-wafer-test`) [hypothesis, research]. FormFactor and MPI make probe cards and probers for chips too.
- **Test handlers, burn-in systems and SLT cells** (`burn-in-slt-handlers`)
  - the same product: Burn-in systems and handlers (existing) in optical (`burn-in-slt-handlers`) [hypothesis, same_id]. Both chains have a node with the same node id (burn-in-slt-handlers).
  - the same product: Laser burn-in, reliability and wafer-level burn-in systems in optical (`laser-burn-in-test`) [hypothesis, research]. Aehr FOX-XP and Cohu burn-in systems serve both AI processor and photonics burn-in; Aehr cites AI processor WLBI as its lead segment, so photonics competes with it for the same tool output.
  - the same makers: Module assembly and test equipment (die attach, sintering, wire/ribbon bond, power-cycling test) in gas-turbines (`module-packaging-equipment`) [hypothesis, research]. Aehr, K&S and ASMPT sell test and bonding tools into both power and AI chip packaging.
- **Dry vacuum pumps and gate valves** (`high-vacuum-pumps-valves`)
  - the same product: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [calculated, research]. Same dry pumps and gate valves; semiconductor fabs compete for the same VAT, Edwards, Pfeiffer, Ebara and Ulvac output.
  - competing uses: Dry, oil-sealed and Roots vacuum pump trains in rare-earth-magnets (`dry-roots-vacuum-pump-trains`) [hypothesis, research]. Fab tools use the same dry pumps in far larger volume (Edwards, Ebara, ULVAC, Busch); fab demand cycle sets pump makers' capacity.
  - a shared input: Large vacuum pumps, vessels and chill-wheel assemblies for strip casters in rare-earth-magnets (`vacuum-pumping-chambers-strip-caster`) [hypothesis, research]. Dry pumps and valves for fab tools use the same vendors.
  - the same product: High-vacuum pumps and hydrogen-safe systems in rare-earth-magnets (`vacuum-pumping-systems-melt`) [hypothesis, research]. Semiconductor fabs use the same Edwards, Ebara, Pfeiffer, ULVAC, Shimadzu and Osaka Vacuum pump families. The node id is a guess; the engine index was only grepped for names, not confirmed. Check the index before using it.
  - competing uses: Dry and diffusion vacuum pumps and gas handling for furnaces and jet mills in rare-earth-magnets (`vacuum-pumps-magnet-furnaces`) [hypothesis, research]. Semiconductor fab demand for dry pumps competes for the same makers' capacity.
- **Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads)** (`wfe-ceramic-quartz-parts`)
  - the same product: Quartzware, showerheads and reactor liners in optical (`mocvd-quartzware-showerheads`) [hypothesis, research]. Same fused-quartz and showerhead machining capability serves silicon wafer-fab chamber parts, competing for the same quartz makers.
  - the same product: Ceramic and quartz chamber parts in optical (`wfe-ceramic-quartz-parts`) [hypothesis, same_id]. Both chains have a node with the same node id (wfe-ceramic-quartz-parts).
  - competing uses: Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification in optical (`zone-refining-sublimation-equipment`) [hypothesis, research]. Quartz tubes and parts also go to wafer fab equipment.
- **Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6)** (`fluorspar-hydrofluoric-acid`)
  - competing uses: Low-GWP refrigerants (R1234ze, R513A, R515B) and coolant fluids (propylene glycol, dielectric) in cooling (`refrigerants`) [hypothesis, research]. Semiconductor fluorine gases and refrigerants both draw on HF supply.
  - a shared input: Neodymium fluoride, lithium fluoride and HF-derived salt electrolyte in rare-earth-magnets (`fluoride-salts-ndf3-lif`) [hypothesis, research]. Fluorspar-derived anhydrous HF is the fluorine source for these salts and also feeds NF3 and WF6 for chips, so the two chains draw on the same HF supply.
  - a shared input: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Same fluorspar/HF supply
  - the same product: Fluorspar and anhydrous hydrofluoric acid in rare-earth-magnets (`fluorspar-hydrofluoric-acid`) [hypothesis, same_id]. Both chains have a node with the same node id (fluorspar-hydrofluoric-acid).
- **High-purity tungsten metal powder for WF6** (`high-purity-tungsten-metal`)
  - competing uses: Molybdenum and tungsten powder, sintering and rolling capacity in gas-turbines (`mo-w-powder-sintering-capacity`) [hypothesis, research]. Semiconductor WF6 tungsten and AI demand compete for non-China tungsten
  - competing uses: Tungsten (APT, tungsten metal powder) for superalloy melting in gas-turbines (`tungsten`) [hypothesis, research]. Chip makers buy very pure tungsten powder for WF6 gas and compete with superalloy melters for non-Chinese APT and powder.
  - competing uses: Tungsten APT and high-purity tungsten powder in rare-earth-magnets (`tungsten-apt-powder-rare-earth`) [hypothesis, research]. High-purity W powder for WF6 competes for the same Chinese-controlled APT.
- **Crude helium from natural gas fields** (`helium-supply`)
  - a shared input: Optical fiber and fiber preform (incl. bend-insensitive single-mode) in optical (`optical-fiber-preform`) [hypothesis, research]. Helium is used in preform consolidation and draw cooling and competes with chip fabs for supply.
- **Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks** (`silicon-metal-ammonia-hydrogen-feedstocks`)
  - a shared input: 6N-7N red/yellow phosphorus in optical (`high-purity-phosphorus-6n-7n`) [hypothesis, research]. Phosphorus feedstocks also listed there.
  - a shared input: MOCVD-grade phosphine and arsine in optical (`hydride-gases`) [hypothesis, research]. Lists phosphorus and arsenic feedstocks, the raw inputs of these hydrides.
  - a shared input: Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) in rare-earth-magnets (`yellow-phosphorus-chlorides`) [hypothesis, research]. That node lists phosphorus feedstock for chip dopants and compounds.
- **Gas purification, high-purity cylinders, valves and fluorine electrolysis cells** (`gas-purifiers-cylinders-valves`)
  - the same product: Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers in optical (`mo-cylinders-valves-purifiers`) [hypothesis, research]. Same product class (purifiers, high-purity cylinders, valves) sold to silicon fabs; shared makers Entegris, Swagelok, Pall, Parker.
  - the same makers: ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification in optical (`trace-impurity-analytics`) [hypothesis, research]. Same ultra-high-purity gas ecosystem; trace moisture analyzers are sold to the gas purification and delivery customer base.
  - a shared input: Molten-salt electrolysis cells and metal-reduction furnaces in rare-earth-magnets (`rare-earth-metal-electrolysis-furnaces`) [hypothesis, research]. Fluorine/fluoride electrolysis cells and handling overlap in know-how (weak link).
- **High-purity alumina, AlN, SiC and yttria powders** (`high-purity-ceramic-powders`)
  - a shared input: Micro thermoelectric coolers (TEC) in optical (`thermoelectric-coolers`) [hypothesis, research]. AlN and alumina ceramic plate supply overlaps.
  - competing uses: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. High-purity alumina/yttria powders also feed semiconductor ceramics.
  - a shared input: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttria powders for ceramic parts.
  - a shared input: High-voltage porcelain, alumina ceramic and silicone-rubber housings in electrical-distribution (`ceramic-porcelain`) [hypothesis, research]. Alumina powder competes with semiconductor ceramic parts demand.
  - the same product: High-purity alumina powder (95% Al2O3 body grade) in electrical-distribution (`high-purity-alumina-powder`) [hypothesis, research]. Same family of ceramic powders (alumina) from Sumitomo Chemical, Tokuyama, Almatis; ai-chips uses higher purity grades.
- **Yttria and yttrium-oxyfluoride coating materials** (`yttria-coating-materials`)
  - competing uses: Heavy rare earth separation (yttrium oxide 99.9%+) in gas-turbines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Semiconductor chamber yttria coatings use the same Y2O3 supply.
  - competing uses: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [hypothesis, research]. Yttria for etch-chamber coatings uses yttrium co-produced in the same heavy clays and xenotime.
- **Hot presses, sintering furnaces and precision grinding/lapping machines** (`ceramic-sintering-grinding-equipment`)
  - shared equipment: Ceramic core injection tooling and additive core printers in gas-turbines (`core-tooling-am`) [hypothesis, research]. Ceramic sintering furnaces and grinding equipment overlap.
- **MEMS probe pins, ceramic and space-transformer substrates for probe cards** (`mems-probe-pins-substrates`)
  - the same product: MEMS probe pins and substrates in optical (`mems-probe-pins-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (mems-probe-pins-substrates).
- **Burn-in boards and sockets** (`burn-in-sockets-boards`)
  - the same product: Burn-in boards, sockets and wafer contactors in optical (`burn-in-sockets-boards`) [hypothesis, same_id]. Both chains have a node with the same node id (burn-in-sockets-boards).
  - a shared input: Laser burn-in, reliability and wafer-level burn-in systems in optical (`laser-burn-in-test`) [hypothesis, research]. Burn-in boards, sockets and contactor consumables are inputs to both.
- **E-beam mask writers (multi-beam and VSB)** (`mask-writers`)
  - the same makers: DFB grating lithography: e-beam lithography and displacement Talbot lithography in optical (`grating-lithography`) [hypothesis, research]. Mask writers use e-beam technology; JEOL, Advantest and NuFlare compete for e-beam column and stage engineering capacity.
  - the same product: E-beam mask writers / e-beam columns and precision stages in optical (`mask-writers`) [hypothesis, same_id]. Both chains have a node with the same node id (mask-writers).
- **Linear and planar motors with rare-earth magnets** (`linear-planar-motors-magnets`)
  - the same product: Industrial servo, robot and humanoid actuator motors in rare-earth-magnets (`industrial-servo-robot-motors`) [hypothesis, research]. Linear and planar motors in lithography and wafer-handling tools are specialised servo motors using the same NdFeB (and sometimes SmCo). They compete with EV, robot and wind demand for high-grade magnet capacity and Dy/Tb.
  - one is made from the other: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [hypothesis, research]. Wafer-stage motors use NdFeB magnets made on this equipment.
  - competing uses: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Semiconductor tool motors compete with EV, robot and wind for the same high-grade magnet capacity and Dy/Tb.
- **CMOS and InGaAs SWIR image sensors for vision cameras** (`industrial-image-sensors-swir`)
  - competing uses: Indium phosphide (InP) substrates, 2- to 6-inch in optical (`inp-substrates`) [hypothesis, research]. InGaAs SWIR sensors are also built on InP substrates and compete for the same wafers.
- **High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal** (`ruthenium-molybdenum-refined-metal`)
  - competing uses: Hafnium in gas-turbines (`hafnium`) [hypothesis, research]. Lists high-purity hafnium metal as a chip-fab input drawing on the same supply.
  - competing uses: Tantalum metal (superalloy grade) in gas-turbines (`tantalum`) [hypothesis, research]. High-purity tantalum metal is also listed there for chip use.
  - a shared input: Alloy-grade cobalt refining outside China in rare-earth-magnets (`alloy-grade-cobalt-refining`) [hypothesis, research]. High-purity cobalt metal for interconnect and deposition targets draws on the same refiners (Umicore, Sumitomo Metal Mining).
  - a shared input: Cobalt metal and samarium-cobalt alloy feed in rare-earth-magnets (`cobalt-for-smco`) [hypothesis, research]. High-purity cobalt metal for deposition targets draws on the same refiners (Umicore, Sumitomo Metal Mining).
- **PVD sputtering and ALD/CVD tools** (`pvd-sputter-systems`)
  - shared equipment: EB-PVD thermal barrier coating systems in gas-turbines (`eb-pvd-coaters`) [hypothesis, research]. Both are vacuum PVD equipment sharing electron guns, pumps and vacuum parts (ULVAC overlap); different applications.
- **Vacuum melting, HIP, rolling and bonding equipment for targets** (`target-vacuum-melting-hip-bonding`)
  - shared equipment: Hot isostatic pressing (HIP) presses and services in gas-turbines (`hip-services`) [hypothesis, research]. HIP vessels also used for sputtering target consolidation.
- **High-purity copper cathode / feedstock** (`copper-cathode-ofhc`)
  - the same product: High-purity copper cathode / rod in electrical-distribution (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
  - a shared input: Copper-chromium contact material and ceramic envelopes for interrupters in electrical-distribution (`cu-cr-contact`) [hypothesis, research]. High-purity copper feedstock.
  - a shared input: Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC) in electrical-distribution (`winding-wire`) [hypothesis, research]. High-purity copper cathode feeds rod and wire
  - a shared input: Direct-to-chip cold plates and loop manifolds in cooling (`cold-plates`) [hypothesis, research]. Both ultimately rely on high-purity copper cathode.
  - the same product: Refined copper cathode / billet in cooling (`copper-cathode-ofhc`) [hypothesis, same_id]. Both chains have a node with the same node id (copper-cathode-ofhc).
- **High-purity graphite hot zones** (`high-purity-graphite-hot-zones`)
  - the same product: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD in optical (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite hot zones for crystal and polysilicon growth
  - the same makers: High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD in optical (`high-purity-graphite-mandrels`) [hypothesis, research]. Same graphite makers supply semiconductor crystal-growth hot zones.
  - the same product: High-purity graphite hot zones, heaters and insulation in optical (`hot-zone-graphite-insulation`) [hypothesis, research]. Same hot-zone graphite parts used in silicon and SiC crystal/CVD furnaces.
  - the same makers: PBN crucibles and high-purity graphite hot-zone parts in optical (`pbn-crucibles-graphite`) [hypothesis, research]. Same isostatic graphite makers (Toyo Tanso, Tokai Carbon, Ibiden, Mersen, SGL, Entegris/POCO) supply silicon crystal growth hot zones; competing demand for same blocks.
  - competing uses: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. Same graphite suppliers serve semiconductor crystal and silicon-carbide growth hot zones and compete for the same purified capacity.
  - the same makers: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. Same graphite makers supply hot zones
  - competing uses: Graphite heaters, insulation and ceramic crucibles in gas-turbines (`graphite-heaters-insulation`) [hypothesis, research]. Silicon crystal growth uses the same isostatic graphite hot zones
  - the same product: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - the same product: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-graphite-hot-zones).
  - competing uses: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Semiconductor graphite parts draw on the same isostatic graphite supply.
  - the same product: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. Same product for semiconductor furnaces; semiconductor and SiC customers are larger buyers of isostatic graphite.
- **Fused-quartz crucibles for crystal growth** (`high-purity-quartz-crucibles`)
  - the same makers: High-pressure vessels, forgings and refractory or quartz liners for synthesis in optical (`high-pressure-vessels-forgings`) [hypothesis, research]. Fused-quartz liners and ampoules come from the same quartz makers (Heraeus, Ferrotec Quartz, Momentive).
  - the same product: Fused-quartz crucibles for crystal growth in optical (`high-purity-quartz-crucibles`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-quartz-crucibles).
  - competing uses: High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling in optical (`high-purity-quartz-graphite-crucibles-indium`) [hypothesis, research]. Silicon and solar crucible demand competes for high-purity quartz sand and fused-quartz capacity.
- **Stainless/titanium UHV chambers and high-purity getter materials** (`ultra-high-vacuum-chamber-machining`)
  - the same makers: Stainless steel welded or hydroformed metal bellows in electrical-distribution (`vi-bellows`) [hypothesis, research]. Enpro (Technetics) makes edge-welded metal bellows for semiconductor vacuum equipment as well as other uses; the same edge-welded bellows capacity and skills serve both.
- **Caustic soda** (`caustic-soda`)
  - a shared input: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Caustic soda is the same commodity as in the AI-chip chain.
  - a shared input: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Caustic soda is the same commodity. MP is recommissioning its own chlor-alkali plant (planned, 10-K).
- **High-purity molybdenum and silicon sputtering targets** (`sputtering-targets-mo-si`)
  - the same makers: ITO target manufacturing and display sputtering fabs (source of scrap) in optical (`ito-target-makers-scrap-supply`) [hypothesis, research]. Mitsui Mining, JX Advanced Metals and SCI Engineered Materials also make sputtering targets for semiconductors. Node id is a guess and was not checked against the index file.
  - competing uses: Molybdenum oxide and hydrogen-reduced Mo powder in rare-earth-magnets (`molybdenum-oxide-powder-rare-earth`) [hypothesis, research]. Semiconductor moly targets compete for high-purity Mo powder.
- **Zirconia milling beads and mill liners** (`bead-mill-media`)
  - the same product: Zirconia milling beads and mill liners in gas-turbines (`bead-mill-media`) [hypothesis, same_id]. Both chains have a node with the same node id (bead-mill-media).
  - a shared input: Calcining kilns, micronizing mills and classifiers for zircon flour in gas-turbines (`zircon-calcining-milling-equipment`) [hypothesis, research]. Zirconia milling beads and liners are consumables of fine mills.
- **Plating lines: tanks, rectifiers, conveyors** (`plating-line-hardware`)
  - the same makers: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. Plating rectifiers come from the same DC power vendors.
- **MFC sensors, micro-valves, ceramics and UHP valves/fittings** (`mfc-sensors-valves-components`)
  - the same product: MFC sensors, micro-valves, ceramics and UHP valves/fittings in optical (`mfc-sensors-valves-components`) [hypothesis, same_id]. Both chains have a node with the same node id (mfc-sensors-valves-components).
  - a shared input: Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) in optical (`mocvd-gas-delivery-mfc`) [hypothesis, research]. MFC sensors and UHP valves feed these panels.
  - the same makers: Valves, sensors and electronic expansion valves in cooling (`valves-controls`) [hypothesis, research]. Different product (semiconductor-grade valves) but the same type of precision-valve makers; low overlap.
- **Electropolished UHP stainless steel tubing and weldments** (`uhp-stainless-tubing`)
  - a shared input: Stainless steel welded or hydroformed metal bellows in electrical-distribution (`vi-bellows`) [hypothesis, research]. Thin austenitic stainless strip and tube is a shared input.
- **Acid-grade fluorspar and anhydrous HF** (`acid-grade-fluorspar-hf`)
  - the same product: Acid-grade fluorspar (97% CaF2) and hydrofluoric acid in cooling (`acid-grade-fluorspar-hf`) [hypothesis, same_id]. Both chains have a node with the same node id (acid-grade-fluorspar-hf).
  - a shared input: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Acid-grade fluorspar and HF also feed semiconductor fluorine chemicals; competing use for HF
- **Ion-beam sputtering and coating deposition chambers** (`ibs-coating-systems`)
  - shared equipment: Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving in optical (`facet-coating`) [hypothesis, research]. Ion-beam sputtering chambers overlap with facet coating tool families.
- **GaAs substrates and epitaxial wafers for laser diodes** (`gaas-laser-epiwafers`)
  - the same makers: Co-packaged / near-packaged optics engines and external laser source (ELS) modules in optical (`cpo-optical-engines`) [hypothesis, research]. Compound-semiconductor epi houses supply laser wafers.
  - shared equipment: High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) in optical (`cw-dfb-lasers`) [hypothesis, research]. GaAs laser epi shares MOCVD tools and some fabs, competing for reactor capacity.
  - the same product: GaAs laser epiwafers in optical (`gaas-laser-epiwafers`) [hypothesis, same_id]. Both chains have a node with the same node id (gaas-laser-epiwafers).
  - the same product: GaAs substrates (6-inch, for VCSELs) in optical (`gaas-substrates`) [hypothesis, research]. GaAs substrates for laser diodes, same wafers and same makers (AXT, Sumitomo, Freiberger).
  - shared equipment: InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) in optical (`inp-epiwafers`) [hypothesis, research]. GaAs and InP epi share MOCVD reactors (Aixtron, Veeco) and precursors; same merchant growers (IQE, IntelliEPI, VPEC).
  - the same makers: Indium phosphide (InP) substrates, 2- to 6-inch in optical (`inp-substrates`) [hypothesis, research]. GaAs substrates/epiwafers for lasers share crystal-growth makers and epi tools with InP.
  - shared equipment: In-situ reflectance, curvature and temperature metrology for MOCVD in optical (`mocvd-insitu-metrology`) [hypothesis, research]. GaAs laser epi growth uses in-situ monitoring.
- **MOCVD epitaxy reactors** (`mocvd-epi-tools`)
  - shared equipment: High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) in optical (`cw-dfb-lasers`) [hypothesis, research]. Same MOCVD reactor class (Aixtron, Veeco) used for InP epi.
  - shared equipment: InP electro-absorption modulated lasers (EML), 100G/200G per lane in optical (`eml-lasers`) [hypothesis, research]. MOCVD reactors (Veeco, Aixtron) used for InP epitaxy are shared with other compound-semiconductor demand.
  - shared equipment: InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) in optical (`inp-epiwafers`) [hypothesis, research]. Same MOCVD reactor makers and backlog.
  - the same product: In-situ reflectance, curvature and temperature metrology for MOCVD in optical (`mocvd-insitu-metrology`) [hypothesis, research]. The same MOCVD reactors and their in-situ sensors are used for GaAs and InP laser epi in the AI-chips chain.
  - shared equipment: Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust in optical (`mocvd-vacuum-and-abatement`) [hypothesis, research]. MOCVD reactors in the AI-chips chain also need this exhaust train.
  - shared equipment: InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs in optical (`photodetectors`) [hypothesis, research]. MOCVD reactors for InP PD epi are the same tool class as the AI-chips MOCVD node.
- **Precision cast and machined pump rotors and housings** (`vacuum-pump-castings-rotors`)
  - a shared input: Vacuum pumps, halogen gas handling and scrubbers in optical (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, research]. Pump rotors and housings are common inputs.
  - the same product: Precision cast and machined pump rotors and housings in optical (`vacuum-pump-castings-rotors`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-castings-rotors).
  - a shared input: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Pump rotors and housings castings feed both.
  - a shared input: Dry, oil-sealed and Roots vacuum pump trains in rare-earth-magnets (`dry-roots-vacuum-pump-trains`) [hypothesis, research]. Pump rotors and housings castings.
- **Burners, plasma sources and ceramic/coated corrosion-resistant parts** (`abatement-burner-plasma-modules`)
  - the same product: Burners, plasma sources and ceramic/coated corrosion-resistant parts in optical (`abatement-burner-plasma-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (abatement-burner-plasma-modules).
- **Electric motors and drives for dry pumps** (`pump-motors-and-drives`)
  - the same product: Electric motors and drives for dry pumps in optical (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps in cooling (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same makers: Variable frequency drives and motor controls in cooling (`vfd`) [hypothesis, research]. Drive makers such as Yaskawa, Nidec, Delta and Mitsubishi Electric also supply motors and drives to other chains.
  - the same makers: Data center cooling motors: magnetic-bearing chillers, pumps and fans in rare-earth-magnets (`datacenter-cooling-motors-fans`) [hypothesis, research]. Motors for dry pumps in fabs, same motor type.
  - the same product: Electric motors and drives for dry pumps in rare-earth-magnets (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
- **Precision rotor grinding and machining centers** (`precision-rotor-grinding-machines`)
  - the same product: Precision rotor grinding and machining centers in optical (`precision-rotor-grinding-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (precision-rotor-grinding-machines).
- **High-purity isostatic graphite blocks (for moulds)** (`isostatic-graphite-blocks-purification`)
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in optical (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [verified, research]. Same fine-grain halogen-purified isostatic graphite blocks, used for moulds in ai-chips chain.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in rare-earth-magnets (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - competing uses: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, research]. Semiconductor graphite parts compete for the same isostatic graphite and purification capacity.
- **Graphitisation furnaces and cold isostatic presses** (`graphite-graphitisation-furnaces-cip-presses`)
  - the same product: Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite in optical (`cip-presses-graphite-forming`) [hypothesis, research]. Same equipment mapped in ai-chips chain; competing demand for scarce press and furnace capacity.
  - the same product: Large cold isostatic presses (CIP) in optical (`graphite-cip-presses`) [hypothesis, research]. Same CIP equipment.
  - the same product: Graphitisation furnaces and cold isostatic presses in optical (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same equipment used for isostatic graphite for chip crystal growth moulds.
  - the same product: Graphitisation furnaces, large cold isostatic presses and graphite machining in aero-engines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces and cold isostatic presses in rare-earth-magnets (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
- **Optical sorters, magnetic separators, flotation cells** (`sorting-and-magnetic-separators`)
  - the same product: Magnet detection and alloy-sorting equipment (magnetic separators, XRF, automated disassembly) in rare-earth-magnets (`magnet-identification-sorting-tech`) [hypothesis, research]. Optical sorters and magnetic separators from the same vendors (Steinert, Eriez, Sesotec, Redwave, Tomra, Metso).
  - the same makers: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Metso also makes mineral processing equipment used upstream of separation.


## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| TSMC (Taiwan Semiconductor Manufacturing Co.) | TWSE / NYSE:2330.TW / TSM | unknown (-) | cowos-advanced-packaging | keep | CoWoS-S/R/L interposers and chip-on-wafer assembly; originator and dominant producer; SoIC 3D stacking | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm |
| ASE Technology Holding (includes SPIL) | TWSE / NYSE:3711.TW / ASX | unknown (-) | cowos-advanced-packaging | keep | 2.5D, CoWoS-like, CoPoS/CoWoP, FOCoS-Bridge, WoS back end and increasingly chip-on-wafer front end | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| UMC (United Microelectronics) | TWSE / NYSE:2303.TW / UMC | unknown (-) | cowos-advanced-packaging | keep | Silicon interposer wafers (merchant interposer supplier for 2.5D; historically for Xilinx and others) | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Micron Technology | NASDAQ:MU | unknown (-) | hbm-stacking | keep | HBM3E and HBM4 36GB 12-high stacks; in-house base logic die; stacking in Taiwan/Japan/Singapore | https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | abf-substrates | keep | High-end FC-BGA substrates for GPUs and CPUs, historically a major Nvidia GPU substrate supplier, also supplies Intel. | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm |
| Unimicron Technology Corp. | TWSE:3037 | unknown (-) | abf-substrates | keep | ABF FC-BGA substrates for CoWoS-class AI packages, also PCBs. | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Kinsus Interconnect Technology Corp. | TWSE:3189 | unknown (-) | abf-substrates | keep | ABF and BT substrates, reported to gain Nvidia high-end substrate share in 2027 with Rubin. | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Samsung Electro-Mechanics | KRX:009150 | unknown (-) | abf-substrates | keep | FC-BGA substrates for AI, servers and CPUs, plus MLCCs and camera modules. | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm |
| ASML Holding NV | Euronext Amsterdam / Nasdaq:ASML | unknown (-) | euv-lithography | keep | The only maker of production EUV scanners (NXE low-NA and EXE High-NA), plus the Cymer EUV light source in San Diego. | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm |
| Veeco Instruments Inc. | Nasdaq:VECO | unknown (-) | euv-lithography | keep | Ion beam deposition systems that deposit the multilayer mirror coating on EUV mask blanks, and is expanding into EUV pel | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| KLA Corporation | NASDAQ:KLAC | unknown (-) | wafer-inspection-metrology | keep | Patterned/unpatterned wafer defect inspectors, reticle inspectors (including EUV), optical and e-beam metrology, advance | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm |
| ASML (HMI e-beam, YieldStar optical metrology) | NASDAQ/Euronext Amsterdam:ASML | unknown (-) | wafer-inspection-metrology | keep | eScan multibeam e-beam wafer inspection (25 beams), HMI e-beam metrology, YieldStar optical overlay metrology | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm |
| Applied Materials | NASDAQ:AMAT | unknown (-) | wafer-inspection-metrology | keep | E-beam and optical inspection (Enlight, SEMVision) and CD-SEM | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Onto Innovation | NYSE:ONTO | unknown (-) | wafer-inspection-metrology | keep | Optical CD and thin-film metrology, 2D/3D macro inspection, Dragonfly G5 advanced packaging inspection, packaging lithog | https://www.sec.gov/Archives/edgar/data/704532/000119312526059380/onto-ex99_1.htm |
| Nova Ltd. | NASDAQ and TASE:NVMI | unknown (-) | wafer-inspection-metrology | keep | Optical CD, materials and X-ray metrology, Dragonfly-class advanced-packaging metrology; software analytics | https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm |
| Camtek Ltd. | NASDAQ and TASE:CAMT | unknown (-) | wafer-inspection-metrology | keep | 2D inspection and 3D metrology for advanced packaging, HBM, chiplets, CIS, compound semiconductors (Eagle, Hawk, Golden  | https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm |
| Tokyo Ohka Kogyo (TOK) | TSE:4186 | unknown (-) | euv-photoresist-chemicals | keep | EUV, ArF, KrF resists, developers, high-purity solvents | https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm |
| DuPont (Rohm and Haas Electronic Materials) | NYSE:DD | unknown (-) | euv-photoresist-chemicals | keep | Photoresists, anti-reflective coatings, CMP | https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm |
| Shin-Etsu Chemical (Shin-Etsu Handotai) | TSE:4063 | unknown (-) | silicon-wafers-300mm | keep | 300 mm polished and epi wafers, SOI; also own quartz crucible supply (Shin-Etsu Quartz) and polysilicon | https://www.sec.gov/Archives/edgar/data/1709048/000170904825000024/gfs-20241231.htm |
| SUMCO Corporation | TSE:3436 | unknown (-) | silicon-wafers-300mm | keep | 300 mm polished and epi wafers; captive crucibles via Japan Super Quartz | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| GlobalWafers Co., Ltd. | TPEx:6488 | unknown (-) | silicon-wafers-300mm | keep | 300 mm polished/epi wafers, SOI; plants in Taiwan, Japan, Korea, Italy, Denmark, US (Sherman TX) | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Kulicke & Soffa | NASDAQ:KLIC | unknown (-) | tc-hybrid-bonders | keep | APTURA fluxless thermo-compression bonder for HPC and HBM; hybrid bonding capability | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| ACM Research | NASDAQ:ACMR | unknown (-) | wafer-thinning-grinding-dicing | keep | Ultra ECP 3d TSV copper plating, Ultra SFP and cleaning tools for advanced packaging | https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm |
| Veeco Instruments | NASDAQ:VECO | unknown (-) | wafer-thinning-grinding-dicing | keep | WaferEtch wet etch platform for wafer thinning and bumping | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| TSMC | TWSE / NYSE:2330 / TSM | unknown (-) | silicon-interposer | keep | CoWoS-S/L/R silicon interposers and RDL in its own advanced packaging fabs; outsources part to VIS, UMC, GF | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm |
| United Microelectronics Corp (UMC) | TWSE / NYSE:2303 / UMC | unknown (-) | silicon-interposer | keep | 2.5D Si interposer wafers with deep trench capacitors, shipped to major customers; active TSV-middle interposer in valid | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| GlobalFoundries | NASDAQ:GFS | unknown (-) | silicon-interposer | keep | Silicon interposers for TSMC CoWoS, US-based, customer-specific designs | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm |
| KLA Corporation (Orbotech) | Nasdaq:KLAC | unknown (-) | fc-bga-substrate-equipment | keep | Direct imaging (laser DI) and AOI/inspection for PCBs and IC substrates through its PCB and Component Inspection segment | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm |
| SCHMID Group N.V. | Nasdaq:SHMD | unknown (-) | fc-bga-substrate-equipment | keep | Wet-process and plating equipment for high-end PCBs and IC substrates; says embedded-trace (ET) is next-level technology | https://www.sec.gov/Archives/edgar/data/1987240/000110465926062643/shmd-20251231x20f.htm |
| ASML Holding (Cymer Light Sources, San Diego) | Euronext Amsterdam / NASDAQ:ASML | unknown (-) | euv-light-source | keep | EUV source assembly (vessel, droplet generator, controls) and integration of laser and collector; the only commercial EU | https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | euv-mask-blanks-pellicles | keep | Ion beam deposition tools (NEXUS IBD) that coat EUV blanks; also EUV pellicle deposition business with Tier 1 foundry | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | inspection-optical-subsystems | keep | 193 nm excimer lasers and 266 nm DPSS lasers (CW and pulsed, e.g. Azure NX) positioned for wafer and reticle inspection | https://www.coherent.com/feol |
| ASML (HMI, Hermes Microvision, Taiwan and Veldhoven) | Nasdaq / Euronext Amsterdam:ASML | unknown (-) | ebeam-columns-electron-sources | keep | Single-beam and multibeam e-beam inspection and metrology tools (eScan, eP5, eScan 1100 with 25 beams) with in-house col | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm |
| Applied Materials | Nasdaq:AMAT | unknown (-) | ebeam-columns-electron-sources | keep | eBeam review and inspection (SEMVision, PROVision) with in-house columns, plus CD-SEM (VeritySEM) from process control | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Lasertec Corporation | TSE:6920 | unknown (-) | euv-actinic-inspection | keep | ACTIS actinic patterned EUV mask inspection and ABICS actinic blank inspection systems | https://www.lasertec.co.jp/en/news/2025/20251031_3912.html |
| Applied Materials | NASDAQ:AMAT | unknown (-) | hybrid-bond-prep-cmp-plasma | keep | Reflexion CMP tools, plasma and clean modules, and with Besi the integrated hybrid-bonding line; supplies SK hynix per p | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| Entegris | NASDAQ:ENTG | unknown (-) | hybrid-bond-prep-cmp-plasma | keep | CMP slurries, pads, post-CMP cleans and hybrid-bonding CMP solutions | https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm |
| ACM Research | NASDAQ:ACMR | unknown (-) | hybrid-bond-prep-cmp-plasma | keep | Post-CMP cleaning (SAPS megasonic) tools | https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm |
| Veeco Instruments Inc. | Nasdaq:VECO | unknown (-) | ion-beam-deposition-tools | keep | NEXUS IBD / IBD-LDD ion beam deposition systems for EUV mask blank multilayers; IBD300 under evaluation at DRAM customer | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Lasertec Corporation | TSE:6920 | unknown (-) | actinic-blank-inspection | keep | ACTIS series actinic EUV patterned-mask inspection, EUV blank inspection tools (MAGICS/ABICS lines), and in-house EUV so | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm |
| Rockwell Automation | NYSE:ROK | unknown (-) | japanese-servo-motors-controllers | keep | Servo drives, rotary servo motors, linear actuators, independent cart technology (Kinetix) | https://www.sec.gov/Archives/edgar/data/1024478/000102447826000048/rok-20260930.htm |
| Novanta Inc | NASDAQ:NOVT | unknown (-) | japanese-servo-motors-controllers | keep | Precision motors, servo drives, position sensors, motion control software | https://www.sec.gov/Archives/edgar/data/1076930/000107693026000009/novt-20251231.htm |
| Allient Inc | NASDAQ:ALNT | unknown (-) | japanese-servo-motors-controllers | keep | Servo and brushless motors, drives, controls (Allied Motion/Globe Motors) | https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm |
| Allient Inc (formerly Allied Motion) | Nasdaq:ALNT | unknown (-) | bonder-precision-motion-stages | keep | Brushless servo and torque motors, motion controllers, servo drives and incremental and absolute optical encoders. | https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm |
| AMETEK Inc | NYSE:AME | unknown (-) | bonder-precision-motion-stages | keep | Precision motion control solutions for semiconductor and other automation applications (Electromechanical group). | https://www.sec.gov/Archives/edgar/data/1037868/000103786826000016/ame-20251231.htm |
| Coherent Corp. | NYSE:COHR | unknown (2025-12-31) | co2-laser-optics-diamond-znse | keep | Vertically integrated CVD ZnSe, polycrystalline diamond windows and CO2 laser optics; claims to be the largest supplier  | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Disco Corporation | TSE:6146 | unknown (-) | dicing-grinding-consumables | keep | Diamond grinding wheels and dicing blades; also dominant grinder and dicer maker | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| Kulicke & Soffa Industries | NASDAQ:KLIC | unknown (-) | dicing-grinding-consumables | keep | Dicing blades (and capillaries, wedges) made at its China facility | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| Corning Incorporated | NYSE:GLW | unknown (-) | fused-silica-ule-substrates | keep | ULE titania-silicate glass for EUV mask substrates and scanner optics (Extreme ULE for High-NA) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| AGC Inc. | TSE:5201 | unknown (-) | fused-silica-ule-substrates | keep | Own low-expansion glass and EUV mask blanks (glass through coating); synthetic quartz | https://www.agc.com/en/news/detail/1203819_2814.html |
| Coherent Corp. | NYSE:COHR | unknown (-) | laser-sources-scanners-uv-light | keep | CO2 lasers, excimer and solid-state lasers for industrial and semiconductor/display use | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| MKS Inc (Spectra-Physics, ESI) | Nasdaq:MKSI | unknown (-) | laser-sources-scanners-uv-light | keep | Photonics components (UV/ps lasers), CO2 and UV laser via-drilling systems (ESI Geode) and plating chemistry | https://www.sec.gov/Archives/edgar/data/1049502/000119312526449631/mksi-20260930.htm |
| Novanta Inc | Nasdaq:NOVT | unknown (-) | laser-sources-scanners-uv-light | keep | Galvanometer scanners (Cambridge Technology) and Synrad CO2 lasers | https://www.sec.gov/Archives/edgar/data/1076930/000095017025026131/novt-20241231.htm |
| 3M | NYSE:MMM | unknown (-) | temporary-bonding-adhesives-carriers | keep | Wafer Support System: UV-curable temporary adhesive plus Light-To-Heat-Conversion release coating for glass-carrier lase | https://www.3m.com/3M/en_US/p/d/b00042821/ |
| Lam Research | NASDAQ:LRCX | unknown (-) | tsv-etch-plating-tools | keep | Syndion deep silicon etch and SABRE 3D copper plating for TSV | https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm |
| ACM Research | NASDAQ:ACMR | unknown (-) | tsv-etch-plating-tools | keep | Ultra ECP 3d electroplating platform for TSV; Ultra ECP ap for advanced packaging | https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm |
| Corning Incorporated | NYSE:GLW | unknown (-) | uv-grade-fused-silica-caf2 | keep | Fused silica (HPFS) and OptiGrade CaF2 for lithography and laser optics | https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/laser-optics.html |
| Nikon Corporation | TSE:7731 | unknown (-) | uv-grade-fused-silica-caf2 | keep | NICF series large single-crystal CaF2 for lithography lenses (also in-house for its scanners) | https://www.nikon.com/business/components/lineup/materials/caf2/ |
| Cohu | Nasdaq:COHU | unknown (-) | accelerator-final-test | keep | Test handlers, contactors, power probe cards, thermal test; named Advantest, Teradyne, Hon Precision as competitors | https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm |
| Micronics Japan (MJC) | TSE:6871 | unknown (-) | accelerator-final-test | keep | Probe cards, 97.7% of 2025 sales; world-leading in memory/HBM probe cards | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Technoprobe | Euronext Milan (Italy):TPRO | unknown (-) | accelerator-final-test | keep | Probe cards for GPUs/ASICs/SoCs, one of the largest probe card makers | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| ASM International | Euronext Amsterdam:ASM | unknown (-) | wfe-deposition-etch-cmp | keep | Single-wafer ALD (market leader), epitaxy (Si, SiGe), PECVD, vertical furnaces | https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm |
| SCREEN Holdings | TSE:7735 | unknown (-) | wfe-deposition-etch-cmp | keep | Single-wafer and batch wet cleaning, coater/developer, thermal processing | https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm |
| Wonik IPS | KOSDAQ:240810 | unknown (-) | wfe-deposition-etch-cmp | keep | CVD, ALD, plasma etch and OLED/semiconductor deposition equipment for Samsung and SK hynix | https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm |
| Element Solutions Inc (EFC Gases and Advanced Materials) | NYSE:ESI | unknown (-) | electronic-specialty-gases | keep | High-purity electronic gases and rare gases plus recovery, filling and recycling systems | https://www.sec.gov/Archives/edgar/data/1590714/000159071426000010/esi-20251231.htm |
| Enpro Inc. (Technetics Semi) | NYSE:NPO | unknown (-) | precision-ceramics-esc-quartz-parts | keep | New and refurbished electrostatic chuck pedestals and front-end wafer-processing sub-systems | https://www.sec.gov/Archives/edgar/data/1164863/000162828026009798/npo-20251231.htm |
| Micronics Japan (MJC) | TSE:6871 | unknown (-) | hbm-stack-test-burn-in | keep | Memory (DRAM/HBM) probe cards | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Japan Electronic Materials (JEM) | TSE:6855 | unknown (-) | hbm-stack-test-burn-in | keep | Vertical probe cards incl. for DRAM | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Technoprobe | Euronext Milan (Borsa Italiana):TPRO | unknown (-) | hbm-stack-test-burn-in | keep | Probe cards mainly for logic/SoC, entering DRAM | https://www.sec.gov/Archives/edgar/data/97210/000119312526441091/ter-20260927.htm |
| TSE Co. | KOSDAQ:131290 | unknown (-) | hbm-stack-test-burn-in | keep | DRAM probe cards for Samsung | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Tekscend Photomask (ex Toppan Photomask) | Tokyo Stock Exchange:429A | unknown (-) | photomasks | keep | Merchant photomasks incl. EUV; sites in Japan, Taiwan, Korea, Germany, US | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Dai Nippon Printing (DNP) | Tokyo Stock Exchange:7912 | unknown (-) | photomasks | keep | Merchant photomasks incl. EUV; JV with Photronics in Xiamen; DNP Photomask Europe in Italy | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Taiwan Mask Corp | TWSE:2338 | unknown (-) | photomasks | keep | Photomasks for Taiwan foundries | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| SK-Electronics | Tokyo Stock Exchange:6677 | unknown (-) | photomasks | keep | Photomasks for IC and flat panel | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Shenzhen Newway Photomask | Shanghai STAR:688401 | unknown (-) | photomasks | keep | Domestic Chinese photomasks | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Qingyi Photomask | Shanghai STAR:688138 | unknown (-) | photomasks | keep | Domestic Chinese photomasks (flat panel and IC) | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Novanta Inc | NASDAQ:NOVT | unknown (-) | air-bearing-stages-motion | keep | Air bearing spindles and air bearings, precision motors, servo drives, encoders and motion control (Automation Enabling  | https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm |
| Amtech Systems (BTU International subsidiary) | NASDAQ:ASYS | unknown (-) | bonder-formic-plasma-modules | keep | Formic acid fluxless reflow ovens/zones for semiconductor assembly | https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm |
| Entegris (incl. former CMC Materials) | NASDAQ:ENTG | unknown (-) | cmp-consumables | keep | CMP slurries (tungsten, dielectric, copper, barrier, molybdenum, SiC, GaN), CMP pads, post-CMP cleaners; also CMP slurry | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| DuPont / Qnity Electronics (CMP pads and slurries, Electronics spin-off) | NYSE:Q | unknown (-) | cmp-consumables | keep | CMP pads (IC1000 family) and slurries; the electronics business was spun off as Qnity; DuPont retains NYSE:DD | https://www.sec.gov/Archives/edgar/data/2058873/000205887326000043/q-20260930.htm |
| Solstice Advanced Materials (ex-Honeywell Electronic Materials) | NYSE/NASDAQ:SOLS | unknown (-) | deposition-precursors-targets | keep | Sputtering targets incl. copper-manganese for advanced nodes | https://www.sec.gov/Archives/edgar/data/2064953/000206495326000100/sols-20260930.htm |
| Materion Corp | NYSE:MTRN | unknown (-) | deposition-precursors-targets | keep | Precious-metal and high-purity targets, evaporation materials for semiconductors (Ru, Pt etc.) | https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm |
| Element Solutions (MacDermid Alpha) | NYSE:ESI | unknown (-) | substrate-copper-foil-chemicals | keep | Plating and desmear chemistry for PCBs and substrates (own knowledge) | https://www.sec.gov/Archives/edgar/data/1590714/000159071426000018/esi-20251231.htm |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | ion-beam-figuring-and-multilayer-coating-tools | keep | Ion beam deposition systems (IBD, Spector family) used for EUV mask blank Mo/Si multilayers and optical coatings; IBD300 | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| MKS Inc (Atotech) | Nasdaq:MKSI | unknown (-) | plating-chemistry-desmear | keep | Atotech desmear, Printoganth electroless copper, Cupraganth Pd-free activation, plating lines | https://atotech.com/desmear-and-metallization |
| Tokyo Electron | TSE:8035 | unknown (-) | resist-coat-develop-track | keep | CLEAN TRACK coater/developers (about 87-91% share) | https://247wallst.com/investing/2026/10/22/tokyo-electron-ltd-controls-87-of-this-semiconductor-equipment-market-can-smaller-rivals-break-in/ |
| ACM Research | NASDAQ:ACMR | unknown (-) | resist-coat-develop-track | keep | Ultra Track 300 mm tracks and Ultra C coaters/developers for advanced packaging; new entrant | https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm |
| Entegris | NASDAQ:ENTG | unknown (-) | resist-purification-filtration | keep | Liquid filtration, high-purity packaging (NowPak), and dispense systems for photoresists; gas microcontamination control | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Advanced Energy Industries | NASDAQ:AEIS | unknown (-) | rf-power-gas-delivery | keep | RF plasma power generators and matching networks, DC and pulsed power for semiconductor etch and deposition (precision p | https://www.sec.gov/Archives/edgar/data/927003/000110465926014731/aeis-20251231x10k.htm |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | uv-pump-diodes | keep | Diode lasers, including pump sources for high-power fiber lasers and for optical amplifiers. Its DPSS-specific pump line | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | uv-pump-diodes | keep | Pump lasers and high-power diode lasers made in house, and DPSS lasers that use them | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Axcelis Technologies | NASDAQ:ACLS | unknown (-) | ion-implant | keep | Purion family ion implanters (high-current, high-energy, medium-current, SiC power) | https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm |
| Applied Materials | NASDAQ:AMAT | unknown (-) | ion-implant | keep | Varian-heritage high-current, medium-current and high-energy implanters | https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm |
| Photronics Inc | Nasdaq:PLAB | [withheld] (2026-12-03) | photomasks | not_checked | Merchant IC and flat-panel photomasks including high-end (28nm and below) and EUV-related work | https://www.sec.gov/Archives/edgar/data/810136/000114036126047453/ef20087395_ex99-2.htm |
| Amkor Technology | Nasdaq:AMKR | unknown (-) | cowos-advanced-packaging | keep_flagged | Back-end (wafer-on-substrate) steps for CoWoS under TSMC licence; own 2.5D/S-SWIFT and fan-out; copper hybrid bonding in | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| Intel Foundry (EMIB / EMIB-T / Foveros) | Nasdaq:INTC | unknown (-) | cowos-advanced-packaging | keep_flagged | Embedded silicon-bridge 2.5D packaging, an alternative to CoWoS | https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm |
| Samsung Electronics (I-Cube, X-Cube) | KRX:005930.KS | unknown (-) | cowos-advanced-packaging | keep_flagged | I-Cube 2.5D interposer packaging | https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/ |
| SK hynix | KRX:000660 | unknown (-) | hbm-stacking | keep_flagged | HBM3E/HBM4 stacks, MR-MUF process; incumbent leader | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Samsung Electronics | KRX:005930 | unknown (-) | hbm-stacking | keep_flagged | HBM3E/HBM4 stacks using NCF TCB; HBM4 shipping since 2Q26 | https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80 |
| LG Innotek | KRX:011070 | unknown (-) | abf-substrates | keep_flagged | FC-BGA substrates, plus camera modules and others. | https://www.trendforce.com/news/2026/08/27/news-samsung-electro-mechanics-lg-innotek-ramp-up-ai-substrate-capacity-as-1h-utilization-reportedly-nears-90/ |
| AT&S Austria Technologie & Systemtechnik AG | Vienna:ATS | unknown (-) | abf-substrates | keep_flagged | ABF IC substrates (Kulim, Malaysia) and HDI PCBs. | https://www.trendforce.com/news/?p=67147 |
| HOYA Corporation | Tokyo Stock Exchange:7741 | unknown (-) | euv-lithography | keep_flagged | EUV mask blanks (multilayer-coated ULE-type glass substrates), plus mask blanks for DUV. It also makes some actinic and  | https://www.semiconductorx.com/semiconductor-euv-mask-blanks.html |
| AGC Inc. | Tokyo Stock Exchange:5201 | unknown (-) | euv-lithography | keep_flagged | EUV mask blanks and low-expansion glass substrates, from its Electronics division. It also makes synthetic quartz. | https://www.agc.com/en/news/pdf/20230427e.pdf |
| Lasertec Corporation | Tokyo Stock Exchange:6920 | unknown (-) | euv-lithography | keep_flagged | Actinic (13.5 nm) EUV mask blank and mask inspection systems, which the industry uses to qualify blanks and masks. | https://www.semiconductorx.com/semiconductor-euv-mask-blanks.html |
| Mitsui Chemicals Inc. | Tokyo Stock Exchange:4183 | unknown (-) | euv-lithography | keep_flagged | EUV pellicles, including the carbon-nanotube (CNT) pellicle developed with imec. | https://www.optica-opn.org/home/industry/2023/december/imec_and_mitsui_partner_on_key_euv_lithography_com/ |
| Lasertec Corporation | Tokyo Stock Exchange:6920 | unknown (-) | wafer-inspection-metrology | keep_flagged | Actinic EUV mask and mask-blank inspection (ACTIS, MATRICS); SiC wafer inspection | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm |
| Tokyo Electron / Bruker / Cohu / PDF Solutions / Ebara etc. (secondary) | public | unknown (-) | wafer-inspection-metrology | keep_flagged | Tokyo Electron minor inspection (~5% est); Bruker optical/stylus profilometry (SEC-listed BRKR); Cohu inspection of pack | https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | TSE:4063 | unknown (-) | euv-photoresist-chemicals | keep_flagged | EUV, ArF, KrF resists; also silicon wafers | https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography |
| Sumitomo Chemical | TSE:4005 | unknown (-) | euv-photoresist-chemicals | keep_flagged | ArF/KrF/EUV resists, high-purity chemicals | https://www.mordorintelligence.com/industry-reports/evu-photoresist-materials-market |
| Merck KGaA / EMD Electronics (AZ Electronic Materials) | XETRA:MRK | unknown (-) | euv-photoresist-chemicals | keep_flagged | Photoresists, solvents, high-purity chemicals | https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm |
| Dongjin Semichem | KRX:005290 | unknown (-) | euv-photoresist-chemicals | keep_flagged | EUV resist used by Samsung on one layer (2022); ArF/KrF resists; thinners | https://english.etnews.com/20221202200001 |
| Nanda Optoelectronic (南大光电) | SZSE:300346 | unknown (-) | euv-photoresist-chemicals | keep_flagged | ArF resist, about 50 t/yr design capacity, 6 products validated; 2025 ArF revenue about RMB 20 million | https://finance.eastmoney.com/a/202609243883866719.html |
| Tongcheng New Materials / Kempur (彤程新材) | SSE:603650 | unknown (-) | euv-photoresist-chemicals | keep_flagged | KrF/ArF/i-line resists, Shanghai total about 1,000 t | https://finance.eastmoney.com/a/202609243883866719.html |
| Jingrui Electronic Materials (晶瑞电材) | SZSE:300655 | unknown (-) | euv-photoresist-chemicals | keep_flagged | i-line, KrF, small-batch ArF resists; high-purity wet chemicals | https://finance.eastmoney.com/a/202609243883866719.html |
| Siltronic AG | XETRA:WAF | unknown (-) | silicon-wafers-300mm | keep_flagged | 300 mm polished/epi wafers (Burghausen, Freiberg, Singapore) | https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm |
| Wacker Chemie | XETRA:WCH | unknown (-) | silicon-wafers-300mm | keep_flagged | Electronic-grade polysilicon (Burghausen, Nunchritz) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Tokuyama Corporation | TSE:4043 | unknown (-) | silicon-wafers-300mm | keep_flagged | Electronic-grade polysilicon (Yamaguchi), Malaysia plant | https://www.sec.gov/Archives/edgar/data/1163653/000119312524167439/d834744d6ka.htm |
| OCI Holdings | KRX:010060 | unknown (-) | silicon-wafers-300mm | keep_flagged | Polysilicon (OCI TerraSolar Malaysia), semi-grade capable | https://www.semi.org/en/semi-press-release/semi-forecasts-11.8-percent-growth-in-silicon-wafer-shipments-in-2026-with-record-highs-expected-through-2029 |
| Ferrotec Holdings | TSE:6890 | unknown (-) | silicon-wafers-300mm | keep_flagged | Quartz crucibles, graphite and CVD parts, plus 300 mm wafers in China (Ferrotec subsidiaries) | https://www.sec.gov/Archives/edgar/data/1001902/000119312525057827/d896482d10ka.htm |
| Chinese 300 mm entrants (NSIG / National Silicon Industry Group, Zhonghuan Advanced, Gritek, Zing Semiconductor) | public | unknown (-) | silicon-wafers-300mm | not_checked | 300 mm wafers for domestic fabs, mostly mature node | https://www.semi.org/en/semi-press-release/semi-forecasts-11.8-percent-growth-in-silicon-wafer-shipments-in-2026-with-record-highs-expected-through-2029 |
| Hanmi Semiconductor | KRX:042700 | unknown (-) | tc-hybrid-bonders | keep_flagged | Dual TC bonders for HBM (SK hynix, Micron); developing hybrid bonders | https://view.asiae.co.kr/en/article/2025122209224722092 |
| ASMPT | HKEX:0522 | unknown (-) | tc-hybrid-bonders | keep_flagged | TCB (including SK hynix HBM4 orders) and hybrid bonders | https://www.trendforce.com/news/?p=46501 |
| BE Semiconductor Industries (Besi) | Euronext Amsterdam:BESI | unknown (-) | tc-hybrid-bonders | keep_flagged | Hybrid bonders (leader), die attach, TCB | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| Applied Materials | NASDAQ:AMAT | unknown (-) | tc-hybrid-bonders | keep_flagged | Hybrid bonding partner and Besi shareholder; own wafer-bonding/CMP tools | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| Namics Corporation | TSE:4971 | unknown (-) | underfill-mold-compounds | keep_flagged | Capillary and NCF/NCP underfill, die attach and encapsulants for advanced packaging; widely cited as a leading HBM/2.5D  | https://imapsource.org/article/128219-advanced-package-evaluation-platform-through-collaboration.pdf |
| Resonac Holdings | TSE:4004 | unknown (-) | underfill-mold-compounds | keep_flagged | NCF for TC bonding, epoxy mold compound, liquid compression molding compound, TIM | https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html |
| Sumitomo Bakelite | TSE:4203 | unknown (-) | underfill-mold-compounds | keep_flagged | Epoxy mold compound (largest EMC supplier per 2021 report), liquid molding compounds | https://apps.digitimes.com/news/a20210531PD203.html |
| Henkel (Loctite) | XETRA:HEN3 | unknown (-) | underfill-mold-compounds | keep_flagged | Capillary underfill, NCP and encapsulants | https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html |
| Disco Corporation | TSE:6146 | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Wafer grinders, dicing saws, laser saws, polishers for HBM DRAM thinning and dicing | https://disco.co.jp/eg/news/corp/20260302.html |
| Tokyo Seimitsu (Accretech) | TSE:7729 | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Dicing saws and grinders/polishers (second source to Disco, hypothesis) | https://www.accretech.jp |
| SUSS MicroTec SE | XETRA:SMHN | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Temporary bonders and debonders, coaters, hybrid bonders | https://www.suss.com/en/company/events/ises-taiwan |
| Tokyo Electron | TSE:8035 | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Wafer bonders/debonders, etch, coater/developer, cleaning for HBM | https://www.tel.com |
| Lam Research | NASDAQ:LRCX | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Syndion deep silicon (TSV) etch, SABRE 3D copper plating for TSV fill, Striker ALD TSV liners | https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm |
| Applied Materials | NASDAQ:AMAT | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | TSV etch, CVD liners, PVD barrier/seed, CMP for HBM (my knowledge) | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| AMEC (Advanced Micro-Fabrication Equipment) | SSE STAR:688012 | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | TSV deep silicon etch (my knowledge) | https://www.amecnsh.com |
| Naura Technology | SZSE:002371 | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Etch and plating tools incl. TSV (my knowledge) | https://www.naura.com |
| Amkor / Akoustis GDSI | NASDAQ:AMKR | unknown (-) | wafer-thinning-grinding-dicing | keep_flagged | Wafer thinning as service (Amkor); Akoustis GDSI offered thinning services above 50 microns (minor) | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| Vanguard International Semiconductor (VIS) | TWSE (Taiex-listed; TSMC affiliate):5347 | unknown (-) | silicon-interposer | keep_flagged | Interposer production outsourced from TSMC (confirmed only by a TSMC 6-K sentence) | https://www.sec.gov/Archives/edgar/data/1046179/000104617926000280/tsmctosell81ofvanguardinte.htm |
| SkyWater Technology | NASDAQ:SKYT | unknown (-) | silicon-interposer | keep_flagged | Interposer technology licensed from IMEC at Florida facility; early-stage | https://www.sec.gov/Archives/edgar/data/1819974/000181997425000010/skyt-20241229.htm |
| ASE Technology Holding (incl. SPIL) | TWSE / NYSE:3711 / ASX | unknown (-) | silicon-interposer | keep_flagged | 2.5D silicon interposer packaging, FOCoS, CoWoS-class (CoWoP) services; SPIL leads CoWoS-like projects (press) | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Samsung Electronics (Foundry, I-Cube) | KRX:005930 | unknown (-) | silicon-interposer | keep_flagged | I-Cube silicon interposer packaging, mostly captive for HBM-plus-logic | https://www.digitimes.com/news/a20250628RS401.html?chid=2 |
| Nitto Boseki Co., Ltd. (Nittobo) | TSE:3110 | unknown (-) | low-cte-glass-cloth | keep_flagged | T-glass yarn and ultra-thin low-CTE glass cloth for IC substrates (about 90% share per press); also low-Dk NE-glass clot | https://www.trendforce.com/news/2025/11/24/news-what-is-glass-fiber-fabric-and-why-is-t-glass-critical-for-ai-servers/ |
| Chien Jung / Jian Rong (建榮, Baotek) | TPEx:5340 | unknown (-) | low-cte-glass-cloth | keep_flagged | Weaves T-glass and other high-end cloth from Nittobo yarn; has no own yarn plant | https://www.businessweekly.com.tw/business/blog/3021767 |
| Nan Ya Plastics | TWSE:1303 | unknown (-) | low-cte-glass-cloth | keep_flagged | Weaves Nittobo yarn into glass cloth; reported to handle about 20% of Nittobo cloth by 2027; also makes own electronic g | https://trendforce.com/news/2025/11/28/news-nittobo-expands-glass-fiber-output-with-nan-ya-nan-ya-to-handle-20-by-2027-amid-ai-surge |
| Taiwan Glass Industry Corp. | TWSE:1802 | unknown (-) | low-cte-glass-cloth | keep_flagged | Electronic glass yarn and cloth including Low-Dk and Low-CTE; claims world number two in high-end cloth | https://money.udn.com/money/story/5612/9562886 |
| Fulltech Fiber Glass (富喬 / Fu Chiao) | TWSE:1815 | unknown (-) | low-cte-glass-cloth | keep_flagged | Glass yarn and cloth; shifting capacity to low-Dk high-end; high-end share 45% to 60%; Thailand plant H2 2027 | https://news.tvbs.com.tw/money/4038193 |
| Asahi Kasei (Asahi-Schwebel) | TSE:3407 | unknown (-) | low-cte-glass-cloth | keep_flagged | Ultra-thin glass cloth for substrates via Asahi-Schwebel (Taiwan, Japan); reported entering low-CTE; not confirmed | https://en.wikipedia.org/wiki/Nitto_Boseki |
| Unitika | TSE:3103 | unknown (-) | low-cte-glass-cloth | keep_flagged | Ultrathin low-expansion glass cloth for smartphone chip substrates | https://www.trendforce.com/news/?p=62198 |
| Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) | TSE:2802 | unknown (-) | abf-film-resin | keep_flagged | ABF build-up film (GX series etc.), the dominant supplier; produced at Gunma and Kawasaki sites via Ajinomoto Fine-Techn | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Sekisui Chemical Co., Ltd. | TSE:4204 | unknown (-) | abf-film-resin | keep_flagged | Build-up/insulating films for substrates (reported few percent share) | https://www.techradar.com/pro/japanese-firm-behind-ubiquitous-msg-is-ramping-up-production-of-key-material-in-semiconductor-packaging |
| Resonac Holdings Corporation | TSE:4004 | unknown (-) | abf-film-resin | keep_flagged | Photosensitive and other dielectric films and resin materials for packaging; not confirmed as an ABF-class build-up film | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| MKS Inc (Atotech) | Nasdaq:MKSI | unknown (-) | fc-bga-substrate-equipment | keep_flagged | Wet-process chemistry and plating/desmear equipment for IC substrates via the Atotech subsidiary; also lasers via Spectr | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-ex21_1.htm |
| Nova Ltd. | Nasdaq:NVMI | unknown (-) | fc-bga-substrate-equipment | keep_flagged | Metrology platforms targeted at advanced packaging, TSV, PCB and IC-substrate measurement (adjacent, not core substrate  | https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm |
| Mitsubishi Electric | TSE:6503 | unknown (-) | fc-bga-substrate-equipment | keep_flagged | CO2 laser via-drilling machines for PCB and substrates (from general knowledge). | https://www.mitsubishielectric.co.jp/ja/events/2026/jpca/ |
| Ushio Inc | TSE:6925 | unknown (-) | fc-bga-substrate-equipment | keep_flagged | Direct-imaging and exposure systems and UV light sources (hypothesis). | https://www.trendforce.com/news/2026-11-26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months-amid-surging-ai-substrate-demand/ |
| Corning Incorporated | NYSE:GLW | unknown (-) | euv-optics-zeiss | keep_flagged | ULE (ultra-low-expansion titania-silica) glass, the substrate class for EUV mirrors and mask blanks (from my knowledge) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| HOYA Corporation | TSE:7741 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | EUV and other photomask blanks (multilayer-coated glass), also mask blanks for ArF/KrF; reported leading EUV blank suppl | https://www.hoya.com/ir/2026/en/review/it.html |
| AGC Inc. | TSE:5201 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | EUV mask blanks, from synthetic glass material through multilayer coating (claims full in-house chain) | https://www.agc.com/en/news/pdf/20230427e.pdf |
| S&S Tech | KOSDAQ:101490 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | Photomask blanks including EUV blank development/supply, and pellicles | https://sites.google.com/view/visionany12/research-reports/photomask-blank-binary-psm-euv-market |
| Mitsui Chemicals | TSE:4183 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | EUV pellicles (CNT membrane; also now ASML-transferred pellicle production per search result) | https://jp.mitsuichemicals.com/en/release/2024/2024_0528_1/index.htm |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | Photomask blanks (ArF/KrF; EUV blank status unverified) and pellicles for DUV | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Lasertec | TSE:6920 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | EUV mask blank and mask actinic inspection (ACTIS A200HiT, A300 for High-NA) | https://www.lasertec.co.jp/en/ir/plan/message.html |
| Corning | NYSE:GLW | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | ULE ultra-low-expansion glass and HPFS fused silica for EUV optics and masks | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| FST | KOSDAQ:036810 | unknown (-) | euv-mask-blanks-pellicles | keep_flagged | Pellicles (DUV, EUV development) | https://www.mordorintelligence.com/industry-reports/euv-pellicle-market |
| MKS Instruments (Spectra-Physics / Newport) | Nasdaq:MKSI | unknown (-) | inspection-optical-subsystems | keep_flagged | Ultrafast and UV DPSS lasers, precision optics (from my knowledge; not verified in this session) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&company=MKS |
| Hamamatsu Photonics | TSE:6965.T | unknown (-) | inspection-optical-subsystems | keep_flagged | Deep-UV lamps and light sources, UV detectors and image sensors for inspection (from knowledge) | https://www.sec.gov/Archives/edgar/data/1681622/000168162226000086/var-20261002.htm |
| Ushio Inc. | TSE:6925.T | unknown (-) | inspection-optical-subsystems | keep_flagged | Deep-UV and excimer lamps, UV light sources (from knowledge) | https://www.rp-photonics.com/bg/buy_ultraviolet_lasers.html.html |
| Fujian Castech Crystals | SZSE:002222.SZ | unknown (-) | inspection-optical-subsystems | keep_flagged | Nonlinear crystals (BBO, LBO) used to frequency-convert lasers to 266 nm (from knowledge; known to engine in optical cha | https://www.coherent.com/news/blog/semiconductors-inspection |
| KLA Corporation | Nasdaq:KLAC | unknown (-) | ebeam-columns-electron-sources | keep_flagged | e-beam wafer inspection and review (eSL10, eDR series) with in-house columns, as a niche beside its optical lines | https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm |
| JEOL Ltd. | TSE:6951 | unknown (-) | ebeam-columns-electron-sources | keep_flagged | Scanning and transmission electron microscopes, e-beam lithography and mask-writer tools, electron guns and columns. It  | https://www.gminsights.com/industry-analysis/e-beam-wafer-inspection-system-market/amp |
| Thermo Fisher Scientific (FEI) | NYSE:TMO | unknown (-) | ebeam-columns-electron-sources | keep_flagged | SEM, FIB-SEM and TEM columns and Schottky or cold-field emitters used in fab failure analysis and process development la | https://www.thermofisher.com |
| Denka Co., Ltd. | TSE:4061 | unknown (-) | ebeam-columns-electron-sources | keep_flagged | Thermionic electron emitters (LaB6 and tungsten) and field-emission sources sold to microscope makers. I did not verify  | https://www.denka.co.jp |
| Jiangsu Pacific Quartz Co (Pacific Quartz) | SSE:603688 | unknown (-) | hpq-quartz-crucibles | keep_flagged | High-purity quartz sand from its own deposits, quartz tubes and quartz crucibles for PV and semiconductor | https://stock.stockstar.com/JC2025102800025888.shtml |
| Ferrotec Holdings | TSE:6890 | unknown (-) | hpq-quartz-crucibles | keep_flagged | Large quartz crucibles (mainly PV, Yinchuan China) and quartzware | https://www.coherentmarketinsights.com/industry-reports/quartz-crucible-market |
| Ferroglobe PLC | NASDAQ:GSM | unknown (-) | hpq-quartz-crucibles | keep_flagged | High-purity quartz quarries in the US, Spain and South Africa (mainly feed to its own silicon metal; whether any is cruc | https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm |
| Camtek | NASDAQ and TASE:CAMT | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Inspection and metrology (Hawk, Eagle) for hybrid bonding, bumps, HBM | https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm |
| Nova | NASDAQ:NVMI | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Optical and materials metrology for TSV and hybrid bonding (WMC platform) | https://www.sec.gov/Archives/edgar/data/1109345/000117891325003090/zk2533714.htm |
| Onto Innovation | NYSE:ONTO | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Metrology (OCD, thin film, wafer stress) and macro defect inspection used around CMP | https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm |
| Amtech Systems | NASDAQ:ASYS | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Polishing/CMP-related consumables and equipment, mostly for SiC and mature wafers; peripheral to hybrid bonding, not a c | https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm |
| Fujifilm Holdings (Fujifilm Electronic Materials) | TSE:4901 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Advanced-packaging CMP slurry for hybrid bonding, buffing cleaner, post-CMP cleaners; claims top share in copper-interco | https://www.fujifilm.com/jp/en/news/hq/12973 |
| Ebara Corporation | TSE:6361 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP polishing tools with integrated post-CMP clean; major CMP tool maker with Applied | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| Resonac Holdings | TSE:4004 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP slurries (ceria and others) and related materials | https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm |
| Fujimi Incorporated | TSE:5384 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Polishing slurries and abrasive powders (silica, alumina), including CMP slurries | https://www.fujifilm.com/jp/en/news/hq/12973 |
| Merck KGaA (EMD Electronics, Versum CMP slurries) | XETRA:MRK | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP slurries and post-CMP cleaners via Versum Materials | https://www.fujifilm.com/jp/en/news/hq/12973 |
| DuPont / Qnity Electronics (CMP pads and slurries) | NYSE:DD | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP pads (IC1000/Dow legacy) and slurries; the electronics business was to be spun out as Qnity (ticker to be checked) | https://www.sec.gov/Archives/edgar/data/1666700/000166670026000058/exhibit991enrschedules-3q26.htm |
| Park Systems | KOSDAQ:140860 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Atomic force microscopy and CMP-profile metrology for nm-level surface flatness and dishing | https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm |
| Hwatsing Technology (Huahai Qingke) | SSE STAR:688120 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | China's leading CMP equipment maker, plus thinning and cleaning tools; hybrid-bond-specific CMP not confirmed | https://static.sse.com.cn/stock/disclosure/announcement/c/202606/688120_20260626_RQAM.pdf |
| Hubei Dinglong | SZSE:300054 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP polishing pads and slurries/cleaners | https://www.cnfin.com/gs-lb/detail/20260829/4462305_1.html |
| Anji Microelectronics | SSE STAR:688019 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | CMP slurries (copper, dielectric) and post-CMP cleaners | https://www.cnfin.com/gs-lb/detail/20260829/4462305_1.html |
| SUSS MicroTec | XETRA:SMHN | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Wafer bonders with plasma activation modules and cleaning for hybrid bonding | https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm |
| Tokyo Electron | TSE:8035 | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Wafer bonders with surface activation, cleaning and CMP-adjacent tools (large cap) | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| KLA Corporation | NASDAQ:KLAC | unknown (-) | hybrid-bond-prep-cmp-plasma | keep_flagged | Inspection and metrology (large cap) | https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm |
| ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning | Euronext Amsterdam / Nasdaq:ASML | unknown (-) | euv-collector-mirror | keep_flagged | Builds the source vessel into which the collector is installed; may service or refurbish collectors in-house. Not shown  | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit81.htm |
| Umicore (Precious Metals Engineering) | Euronext Brussels:UMI | unknown (-) | glass-yarn-furnace-bushings | not_checked | Platinum engineered glass-industry equipment incl. fibre bushings (brochure PEM glass industries, 2011; current activity | https://pem.umicore.com/storage/pem/brochure-pem-glass-industries-2011-en.pdf |
| Johnson Matthey | LSE:JMAT | unknown (-) | glass-yarn-furnace-bushings | not_checked | Named on the map as a maker; no bushing evidence found in this pass | https://www.heraeus-precious-metals.com/en/products-solutions/category/equipment-for-glass-making/products-for-glass-fibers/ |
| XRF Scientific (Platinum Products / Pt ware for fibreglass) | ASX:XRF | unknown (-) | glass-yarn-furnace-bushings | keep_flagged | Platinum products for fibreglass production, per its site (search hit) | https://www.xrfscientific.com/platinum-products-fiberglass-production/ |
| Furuya Metal Co., Ltd. | TSE Growth:7826 | unknown (-) | glass-yarn-furnace-bushings | keep_flagged | Precious-metal fabricator (iridium, platinum products); glass-fibre bushing activity is hypothesis from own knowledge, u | https://www.furuyametal.co.jp/ |
| Owens Corning (in-house bushing and furnace operation) | NYSE:OC | unknown (-) | glass-yarn-furnace-bushings | not_checked | Glass fibre maker; buys bushings, not a bushing maker | https://www.sec.gov/Archives/edgar/data/1370946/000137094626000225/oc-20260930.htm |
| Yaskawa Electric | TSE:6506 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | AC servo motors and Sigma-series servo drives, motion controllers, linear servo motors | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Mitsubishi Electric | TSE:6503 | unknown (-) | japanese-servo-motors-controllers | not_checked | MELSERVO servo motors and amplifiers, motion controllers | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Panasonic Holdings (Industry Solutions, MINAS servo) | TSE:6752 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | MINAS A6 servo motors and drives | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Fanuc | TSE:6954 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Alpha-i servo motors, amplifiers, CNC controllers | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Nidec | TSE:6594 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Precision motors, servo and drive units | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Sanyo Denki | TSE:6516 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | SANMOTION servo systems, precision motors | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Omron | TSE:6645 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Servo systems and motion controllers | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Oriental Motor | TSE:6644 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Stepper and servo motors (AZ series) | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Minebea Mitsumi | TSE:6479 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Precision small motors and encoders | https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/ |
| Regal Rexnord | NYSE:RRX | unknown (-) | japanese-servo-motors-controllers | keep_flagged | High-efficiency miniature servo motors, controls, drives, linear actuators, precision motion control | https://www.sec.gov/Archives/edgar/data/82811/ |
| Moog Inc | NYSE:MOG-A | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Servo valves, servo drives and motors (mostly aerospace/industrial) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000067887 |
| Parker-Hannifin | NYSE:PH | unknown (-) | japanese-servo-motors-controllers | not_checked | Servo motors, drives, linear stages (Electromechanical division) | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000076334 |
| Siemens AG | XETRA:SIE | unknown (-) | japanese-servo-motors-controllers | not_checked | SIMOTICS servo motors and SINAMICS drives | https://www.sec.gov/ |
| Hiwin Mikrosystem | TWSE:4576 | unknown (-) | japanese-servo-motors-controllers | not_checked | Linear motors, servo drives, direct-drive motors, stages | https://www.sec.gov/ |
| Delta Electronics | TWSE:2308 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | ASDA servo systems | https://www.sec.gov/ |
| Shenzhen Inovance Technology | SZSE:300124 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Servo systems and drives | https://www.sec.gov/ |
| Estun Automation | SZSE:002747 | unknown (-) | japanese-servo-motors-controllers | keep_flagged | Servo systems and motion controllers | https://www.sec.gov/ |
| Jiangsu Pacific Quartz (Shiying Gufen) | SSE:603688 | unknown (-) | spruce-pine-hpq-ore | keep_flagged | Chinese pegmatite-derived HPQ sand up to about 5N4 (not Spruce Pine); semiconductor-grade sand mostly captive | https://finance.eastmoney.com/a/202605273751504445.html |
| Graphene & Solar Technologies Ltd (Ausquartz) | OTC:GSTX | unknown (-) | spruce-pine-hpq-ore | keep_flagged | Australian high purity quartz sand via Ausquartz; claims HPQ business | https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm |
| Grand Process Technology (弘塑) | TPEx:3131 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Wet benches and single-wafer spin wet processors for CoWoS | https://news.cnyes.com/news/id/5869612 |
| Scientech (辛耘企業) | TWSE:3583 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Wet process tools, wafer thinning/grinding and bonding/debonding equipment; agent for Japanese tools | https://smart.businessweekly.com.tw/Reading/IndepArticle.aspx?id=6021406 |
| All Ring Tech (萬潤科技) | TPEx:6187 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Dispensing, film-attach, AOI, laser drilling equipment for advanced packaging | https://ww2.money-link.com.tw/realtimenews/NewsContent.aspx?PU=0017&SN=72741900 |
| Gallant Precision Machining / GPM (志聖工業) | TWSE:2467 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Baking/curing ovens, vacuum lamination, laser equipment; G2C+ alliance member | https://technews.tw/2024/10/18/cowos-equipment-factory/ |
| Gallant Micro Machining / Gallant (均豪精密 5443; 均華精密 6640) | TPEx:5443 / 6640 | unknown (-) | wet-process-grinding-equipment | not_checked | Wafer/panel handling, die bonding, AOI and wet/cleaning tools (均豪 5443); die bonders (均華); exact split of the two entiti | https://ww2.money-link.com.tw/realtimenews/NewsContent.aspx?PU=0017&SN=72741900 |
| Disco Corporation | TSE:6146 | unknown (-) | wet-process-grinding-equipment | not_checked | Wafer grinders, polishers, dicing and laser saws; world leader in thinning | https://www.disco.co.jp/ |
| Tokyo Seimitsu (Accretech) | TSE:7729 | unknown (-) | wet-process-grinding-equipment | not_checked | Grinders/polishers, dicers | https://www.accretech.jp/ |
| Screen Holdings | TSE:7735 | unknown (-) | wet-process-grinding-equipment | not_checked | Single-wafer and batch wet cleaning, coater/developers | https://www.screen.co.jp/ |
| Tokyo Electron | TSE:8035 | unknown (-) | wet-process-grinding-equipment | not_checked | Temporary bonding/debonding, wafer bonders, coaters, cleaners | https://www.tel.com/ |
| Ebara Corporation | TSE:6361 | unknown (-) | wet-process-grinding-equipment | not_checked | CMP and cleaning tools | https://www.ebara.com/ |
| Okamoto Machine Tool Works | TSE:6125 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Wafer grinders and surface grinders | https://www.okamoto-machinetool.com/ |
| Shibaura Mechatronics | TSE:6590 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Wet cleaning, bonders, laser processing for packaging | https://www.shibaura.co.jp/ |
| Musashi Engineering | TSE:7220 | unknown (-) | wet-process-grinding-equipment | keep_flagged | Precision dispensers | https://www.musashi-engineering.co.jp/ |
| ACM Research | NASDAQ:ACMR | unknown (-) | wet-process-grinding-equipment | not_checked | Single-wafer cleaning, Ultra C advanced packaging wet tools | https://www.sec.gov/ |
| Veeco Instruments | NASDAQ:VECO | unknown (-) | wet-process-grinding-equipment | not_checked | WaferStorm single-wafer wet cleaning and WaferEtch thinning | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| SUSS MicroTec | XETRA:SMHN | unknown (-) | wet-process-grinding-equipment | not_checked | Temporary bonders/debonders, coaters, laser debond | https://www.suss.com/ |
| Amtech Systems | NASDAQ:ASYS | unknown (-) | wet-process-grinding-equipment | keep_flagged | Thermal/cure ovens and sintering for packaging; relevance to CoWoS unverified | https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm |
| Kyocera Corp | TSE:6971 | unknown (-) | bonder-heater-head-ceramics | not_checked | AlN and SiC ceramic heaters and semiconductor equipment ceramic parts; bond-head supply is hypothesis | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| NGK Insulators | TSE:5333 | unknown (-) | bonder-heater-head-ceramics | keep_flagged | AlN ceramic heaters and electrostatic chucks for semiconductor tools; bond-head supply unconfirmed | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | bonder-heater-head-ceramics | not_checked | AlN ceramic heaters and wafer holders (unconfirmed for bond heads) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Niterra (NGK Spark Plug) | TSE:5334 | unknown (-) | bonder-heater-head-ceramics | keep_flagged | Ceramic heaters and electrostatic chucks for semiconductor tools (unconfirmed for bond heads) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Maruwa Co | TSE:5344 | unknown (-) | bonder-heater-head-ceramics | keep_flagged | AlN and alumina ceramic parts and substrates; heater-grade parts possible | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Mico Ceramics | KOSDAQ:059090 | unknown (-) | bonder-heater-head-ceramics | keep_flagged | Korean AlN/ceramic parts, heaters and ESC for semiconductor equipment; possible local supplier to Korean bonder makers | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Ferrotec Holdings | TSE:6890 | unknown (-) | bonder-heater-head-ceramics | not_checked | Advanced ceramics (including AlN) and semiconductor equipment parts | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Enpro Inc (Technetics Semi) | NYSE:NPO | unknown (-) | bonder-heater-head-ceramics | keep_flagged | Electrostatic chuck pedestals and wafer sub-systems; adjacent to heater parts, not a confirmed bond-head maker | https://www.sec.gov/Archives/edgar/data/1164863/000162828026009798/npo-20251231.htm |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | bonder-heater-head-ceramics | not_checked | Technical ceramics; possible, unconfirmed | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Hanmi Semiconductor | KRX:042700 | unknown (-) | bonder-heater-head-ceramics | not_checked | Designs its own TCB bond heads and tooling in-house (integrator, ceramic element sourced), hypothesis | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| ASMPT | HKEX:0522 | unknown (-) | bonder-heater-head-ceramics | not_checked | In-house bond-head design for TCB, hypothesis | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608 |
| Tungray Technologies Inc | Nasdaq:TRSG | unknown (-) | bonder-precision-motion-stages | keep_flagged | Direct drive motors and linear DC motors, plus engineer-to-order high-precision motion platforms, sold to OEMs in semico | https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm |
| Novanta Inc | Nasdaq:NOVT | unknown (-) | bonder-precision-motion-stages | not_checked | Air bearing spindles, precision motors and servo drives, position sensors and motion control software (Automation Enabli | https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm |
| MKS Instruments (Newport precision motion) | Nasdaq:MKSI | unknown (-) | bonder-precision-motion-stages | not_checked | Precision motion control and vibration control (Newport stages, isolation tables) in its Photonics Solutions Division. | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Hiwin Mikrosystem (Hiwin Technologies group) | TWSE:4576.TW | unknown (-) | bonder-precision-motion-stages | not_checked | Linear motors, linear stages, direct-drive motors, precision motion for semiconductor tools (hypothesis from knowledge;  | https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm |
| Yaskawa Electric | TSE:6506 | unknown (-) | bonder-precision-motion-stages | keep_flagged | Servo motors, linear servo motors, drives and controllers; strong in semiconductor equipment (hypothesis). | https://www.yaskawa.co.jp |
| Renishaw plc | LSE:RSW | unknown (-) | bonder-precision-motion-stages | keep_flagged | Optical and magnetic linear and rotary encoders (RESOLUTE, ATOM) used in stages (hypothesis). | https://www.renishaw.com |
| Canon Inc. | TSE (also NYSE ADR: CAJ):7751 | unknown (-) | mature-node-litho-steppers | keep_flagged | FPA-5520iV i-line stepper with HR and large-field options for advanced packaging (CoWoS, fan-out); also KrF scanners | https://global.canon/en/product/indtech/semicon/fpa5520iv.html |
| Nikon Corporation | TSE:7731 | unknown (-) | mature-node-litho-steppers | keep_flagged | i-line and KrF steppers and scanners for mature nodes, and packaging-oriented tools (not confirmed by a source read in t | https://bits-chips.com/article/asmls-xt260-i-line-scanner-set-to-become-most-advanced-litho-system-in-advanced-packaging/ |
| ASML Holding N.V. | Euronext Amsterdam / NASDAQ:ASML | unknown (-) | mature-node-litho-steppers | keep_flagged | TWINSCAN XT:260 i-line scanner for advanced packaging; also KrF/ArF DUV scanners | https://www.asml.com/products/duv-lithography-systems/twinscan-xt-260 |
| Ushio Inc. / Orbotech (KLA) / Adtec (maskless direct imaging) | public | unknown (-) | mature-node-litho-steppers | not_checked | Maskless or direct-imaging exposure tools: substitute for coarse layers, not stepper makers (hypothesis) | https://bits-chips.com/article/asmls-xt260-i-line-scanner-set-to-become-most-advanced-litho-system-in-advanced-packaging/ |
| DIC Corporation | TSE:4631 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Active-ester resins (HPC series) and specialty epoxy for electronics (named on map; product detail unverified here) | https://uspto.report/patent/grant/10,059,798 |
| Nippon Kayaku | TSE:4272 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Specialty electronic epoxy resins and hardeners (map-named) | /home/user/supply-chain-intel/sectors/datacenter/chains/ai-chips.json |
| Mitsubishi Chemical Group | TSE:4188 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Epoxy resins (jER) and related (map-named) | /home/user/supply-chain-intel/sectors/datacenter/chains/ai-chips.json |
| Huntsman Corporation (Advanced Materials) | NYSE:HUN | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Basic and advanced epoxy resins; electronic-grade ABF-type suitability unverified | https://www.sec.gov/Archives/edgar/data/1307954/000143774926004526/hun20251231_10k.htm |
| Shengquan Group | SSE:605589 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Electronic-grade phenolic and epoxy resins, high-frequency high-speed materials | https://stock.10jqka.com.cn/20261202/c682428748.shtml |
| Hongchang Electronic Materials | SSE:603002 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Epoxy resin and ABF-type build-up film material (film maker; resin maker per company profile, unverified) | https://pdf.dfcfw.com/pdf/H3_AP202507091705814965_1.pdf |
| Tongyu New Material (Tongyu Xincai) | public | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Electronic resin, reported expanding for AI compute | https://stock.10jqka.com.cn/20261202/c682428748.shtml |
| Nan Ya Plastics | TWSE:1303 | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Electronic epoxy resins (map-named under sibling node) | /home/user/supply-chain-intel/sectors/datacenter/chains/ai-chips.json |
| Kukdo Chemical | public | unknown (-) | abf-epoxy-resin-hardener | keep_flagged | Electronic epoxy resins (sibling node; unverified) | /home/user/supply-chain-intel/sectors/datacenter/chains/ai-chips.json |
| Denka Co., Ltd. | TSE:4061 | unknown (-) | abf-spherical-silica-filler | keep_flagged | Fused spherical silica (FB/SFP series) for semiconductor and substrate resins | https://www.nikkan.co.jp/articles/view/00635885 |
| Tokuyama Corporation | TSE:4043 | unknown (-) | abf-spherical-silica-filler | keep_flagged | Sol-gel spherical silica (Excelica) for semiconductor resins; hypothesis from own knowledge | https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135 |
| Jiangsu Lianrui New Material (Novoray) | SSE STAR:688300 | unknown (-) | abf-spherical-silica-filler | keep_flagged | Spherical silica and alumina fillers for epoxy molding compounds and substrates; Chinese leader | https://www.giiresearch.com/report/ires1939546-spherical-silica-filler-semiconductor-market-by.html |
| Anhui Estone Materials & Technology | SSE STAR:688733 | unknown (-) | abf-spherical-silica-filler | keep_flagged | Spherical alumina and silica powders; ABF-grade status unverified | https://www.giiresearch.com/report/ires1939546-spherical-silica-filler-semiconductor-market-by.html |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | co2-laser-optics-diamond-znse | keep_flagged | Long-standing Japanese maker of ZnSe and CO2 laser optics (via its infrared optics unit, hypothesis from my own knowledg | https://www.coherent.com/news/blog/euv-lithography |
| Lintec Corporation | TSE:7966 | unknown (-) | dicing-grinding-consumables | keep_flagged | Back-grind tapes, dicing tapes and DAF | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Nitto Denko Corporation | TSE:6988 | unknown (-) | dicing-grinding-consumables | keep_flagged | Semiconductor process tapes (back-grind, dicing, believed DAF); not confirmed from an opened source | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Furukawa Electric | TSE:5801 | unknown (-) | dicing-grinding-consumables | keep_flagged | UV-release dicing and back-grind tapes for thin and backside-metal wafers | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Mitsui Chemicals (ICT Materia / Tohcello) | TSE:4183 | unknown (-) | dicing-grinding-consumables | keep_flagged | UV dicing tapes for stealth dicing and dicing-before-grinding; back-grind tapes | https://www.marketpublishers.com/report/industry/other_industries/global-dicing-n-backgrinding-tapes-market-research-report-2024status-n-outlook.html |
| Denka Company Limited | TSE:4061 | unknown (-) | dicing-grinding-consumables | keep_flagged | Dicing tapes | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Resonac Holdings | TSE:4004 | unknown (-) | dicing-grinding-consumables | keep_flagged | DAF / die-attach film, from my knowledge only | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Asahi Diamond Industrial | TSE:6140 | unknown (-) | dicing-grinding-consumables | keep_flagged | Diamond wheels and dicing blades, my knowledge only | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Kinik Company | TWSE:1560 | unknown (-) | dicing-grinding-consumables | keep_flagged | Diamond wafer-grinding wheels and CMP pad conditioners, my knowledge only | https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market |
| Denka Co., Ltd. | TSE:4061 | unknown (-) | ebeam-electron-emitters | not_checked | LaB6 (lanthanum hexaboride) cathodes, sold under the Denka name for Zeiss, JEOL and other microscopes; also Schottky/oth | https://www.fishersci.com/shop/products/lab6-denka-cthd-kf-shrp-605u/501902178 |
| JEOL Ltd. | TSE:6951 | unknown (-) | ebeam-electron-emitters | not_checked | Emitters (LaB6, Schottky, cold-field) for its own SEM/TEM and e-beam lithography tools (in-house, from the map record) | https://www.emsdiasum.com/jeol-lab6-605 |
| Thermo Fisher Scientific (FEI) | NYSE:TMO | unknown (-) | ebeam-electron-emitters | not_checked | Schottky (X-FEG) emitter, in-house for its electron microscopes; its component page refers other inquiries to Applied Ph | https://thermofisher.com/blog/materials/electron-source-fundamentals |
| ASML Holding (HMI) | Nasdaq/Euronext Amsterdam:ASML | unknown (-) | ebeam-electron-emitters | not_checked | In-house emitters and multibeam source arrays for e-beam inspection | https://www.sec.gov/Archives/edgar/data/937966/000093796626000000/ |
| Oxford Instruments plc | LSE:OXIG | unknown (-) | ebeam-electron-emitters | not_checked | Reseller of LaB6 filaments (listing seen); not confirmed as a manufacturer | https://estore.oxinst.com/jp/products/microscopy-supplies/electron-microscopy/filaments/zid51-1625-0171 |
| HOYA Corporation | TSE:7741 | unknown (-) | fused-silica-ule-substrates | keep_flagged | EUV mask blanks and substrates; buys Corning ULE (2007 paper), may process own glass | https://semiengineering.com/euv-mask-blank-biz-heats-up |
| Shin-Etsu Chemical (Shin-Etsu Quartz) | TSE:4063 | unknown (-) | fused-silica-ule-substrates | keep_flagged | Synthetic fused silica for photomask substrates and optics (hypothesis, from knowledge) | https://www.gii.co.jp/report/qyr1368945-global-photomask-synthetic-quartz-substrate-market.html |
| Tosoh Corporation (Tosoh Quartz) | TSE:4042 | unknown (-) | fused-silica-ule-substrates | keep_flagged | Fused quartz and synthetic silica glass for semiconductor and optics (hypothesis) | https://www.gii.co.jp/compare/photomask/ |
| Nikon Corporation | TSE:7731 | unknown (-) | fused-silica-ule-substrates | keep_flagged | Synthetic fused silica and CaF2 for its own lithography optics (hypothesis from knowledge) | https://www.gii.co.jp/compare/photomask/ |
| Ohara Inc. | TSE:5218 | unknown (-) | fused-silica-ule-substrates | keep_flagged | Low-expansion glass-ceramic (Clearceram) and optical glass, possible EUV optics substrate use (hypothesis) | https://www.gii.co.jp/compare/photomask/ |
| Toyota Industries Corporation (Textile Machinery) | TSE:6201 | unknown (-) | high-precision-looms | keep_flagged | JAT/JAT910-series air-jet looms, used for fine filament and glass yarn weaving | https://www.gii.co.jp/report/tbrc2183635-air-jet-loom-global-market-report.html |
| Tsudakoma Corp. | TSE:6217 | unknown (-) | high-precision-looms | keep_flagged | ZAX/ZA air-jet and water-jet looms and weaving preparation; historically sold glass-fabric looms in Japan and Asia | https://www.gii.co.jp/report/tbrc2183635-air-jet-loom-global-market-report.html |
| Picanol NV | Euronext Brussels:PIC | unknown (-) | high-precision-looms | keep_flagged | OMNIplus-i air-jet and OptiMax-i rapier looms, the global loom share leader | https://www.gii.co.jp/report/tbrc2183635-air-jet-loom-global-market-report.html |
| Jingwei Textile Machinery Co. (China Hi-Tech/CNTMC group) | SZSE:000666 | unknown (-) | high-precision-looms | keep_flagged | JWF air-jet and rapier looms (China's largest domestic loom brand; glass-fabric suitability unverified) | https://www.mordorintelligence.com/ja/industry-reports/global-weaving-machinery-market |
| KLA Corporation (Orbotech) | Nasdaq:KLAC | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | Direct imaging systems and UV laser drilling for PCB/substrates | https://www.sec.gov/Archives/edgar/data/319201/000031920124000021/klac-20240630.htm |
| Ushio Inc | TSE:6925 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | UV lamps, UV LED and laser-based exposure light sources and direct imaging modules | https://www.ushio.co.jp |
| Han's Laser Technology Industry Group | SZSE:002008 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | Industrial lasers and PCB laser drilling/direct imaging equipment (ABF capability unconfirmed in search) | https://www.hanslaser.com |
| Mitsubishi Electric | TSE:6503 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | CO2 laser drilling machines for PCB/package substrates (laser built in-house) | https://iconnect007.com |
| Screen Holdings | TSE:7735 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | Direct imaging systems with laser/LED light engines | https://iconnect007.com |
| Orc Manufacturing | TSE:6420 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | UV exposure lamps and direct imaging exposure equipment (from knowledge) | https://www.orc.co.jp |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | Xenon, mercury-xenon lamps and UV LED light sources | https://www.hamamatsu.com |
| Tongtai Machine & Tool | TWSE:4526 | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | Combined UV/CO2 laser drill machines for small vias in advanced packaging | https://iconnect007.com |
| E&R Engineering | public | unknown (-) | laser-sources-scanners-uv-light | keep_flagged | ABF laser and plasma drilling tools up to 700x700 mm | https://www.dqindia.com/esdm/er-highlights-laser-and-plasma-technologies-for-advanced-packaging-at-semicon-taiwan-2025-10589286 |
| Wacker Chemie AG (Wacker Polysilicon) | XETRA:WCH | unknown (-) | polysilicon-feedstock | keep_flagged | Electronic-grade polysilicon rods/chunks (Burghausen DE, Charleston Tennessee US); also solar grade and granular | https://www.bernreuter.com/newsroom/polysilicon-news/tag/semiconductor/ |
| Tokuyama Corporation | TSE:4043 | unknown (-) | polysilicon-feedstock | not_checked | Semiconductor-grade polysilicon (Tokuyama and Malaysia plants; Siemens) | https://www.bernreuter.com/newsroom/polysilicon-news/tag/semiconductor/ |
| OCI Holdings Co., Ltd. (OCI TerraSus, Malaysia) | KRX:010060 | unknown (-) | polysilicon-feedstock | not_checked | Polysilicon, solar and electronic grade, from Malaysia plant | https://www.pv-tech.org/oci-holdings-double-polysilicon-production-meet-us-demand/ |
| Mitsubishi Materials Corporation (Mitsubishi Polycrystalline Silicon) | TSE:5711 | unknown (-) | polysilicon-feedstock | keep_flagged | Semiconductor-grade polysilicon from Yokkaichi (hypothesis; status of current operation unverified); also minority stake | https://www.pv-tech.org/chinese-firms-nine-top-ten-polysilicon-manufacturers-2024/ |
| Daqo New Energy Corp. | NYSE:DQ (NYSE); 688303 (SSE STAR) | unknown (-) | polysilicon-feedstock | keep_flagged | Solar-grade polysilicon at scale; developing semiconductor grade (20-F: no prior experience) | https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm |
| Tongwei Co., Ltd. | SSE:600438 | unknown (-) | polysilicon-feedstock | keep_flagged | Electronic-grade polysilicon, said to reach 1,000 t/yr; mostly solar | https://www.mordorintelligence.com/industry-reports/polysilicon-market/companies |
| GCL Technology Holdings (granular FBR polysilicon) | HKEX:3800 | unknown (-) | polysilicon-feedstock | keep_flagged | Granular polysilicon (FBR); electronic-grade status not verified | https://www.pv-tech.org/chinese-firms-nine-top-ten-polysilicon-manufacturers-2024/ |
| Toyo Gosei Co., Ltd. | TSE:4970 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Photo-acid generators and other photosensitive materials plus high-purity solvents for resists; leading merchant PAG mak | https://www.meti.go.jp/policy/economy/economic_security/semicon/nintei_anpohandoutai_keikaku_23.pdf |
| ADEKA Corporation | TSE:4401 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | PAGs for EUV/ArF resists; developing polymer-bound PAG monomers | https://monoist.itmedia.co.jp/mn/articles/2608/21/news053.html |
| Daicel Corporation | TSE:4202 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Lactone/alicyclic acrylate monomers and resist polymers (named in map record) | internal:map-record |
| Osaka Organic Chemical Industry | TSE:4187 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Specialty (meth)acrylate monomers including adamantyl and ArF resist monomers | internal:map-record |
| Maruzen Petrochemical | TSE:4149 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Poly(hydroxystyrene) and hydroxystyrene monomers, resist polymers (hypothesis from knowledge) | none |
| Nippon Shokubai | TSE:4114 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Specialty acrylate monomers (hypothesis) | none |
| Mitsubishi Chemical Group | TSE:4188 | unknown (-) | resist-photoacid-generators-monomers | not_checked | Specialty monomers and resist polymers (named in map record) | internal:map-record |
| Nippon Soda | TSE:4041 | unknown (-) | resist-photoacid-generators-monomers | keep_flagged | Poly(hydroxystyrene) (VP resins) for KrF/EUV resists (hypothesis) | none |
| Dongjin Semichem | KRX:005290 | unknown (-) | resist-photoacid-generators-monomers | not_checked | Korean resists and resist raw materials; PAG/polymer in-house extent unknown | none |
| Beijing Kempur / Tongcheng New Materials | SSE:603650 | unknown (-) | resist-photoacid-generators-monomers | not_checked | Resist resins and PAGs for KrF/ArF (hypothesis); maker of photoresist resins | none |
| Merck KGaA (EMD Electronics/AZ) | XETRA:MRK | unknown (-) | resist-photoacid-generators-monomers | not_checked | Resists with in-house monomers/PAGs | none |
| JSR, Tokyo Ohka Kogyo (TSE:4186), Shin-Etsu Chemical, Sumitomo Chemical (TSE:4005), DuPont (NYSE:DD) | public | unknown (-) | resist-photoacid-generators-monomers | not_checked | In-house resin/monomer/PAG for their own resists (captive, mostly not sold) | internal:map-record |
| Denka Co., Ltd. | TSE:4061 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical fused silica (FB series) and spherical alumina for EMC, underfill and ABF | https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135 |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical silica filler, reported capacity increase 2021 | https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135 |
| Tokuyama Corporation | TSE:4043 | unknown (-) | spherical-silica-filler | keep_flagged | Sol-gel spherical silica (Excelica) for filler (hypothesis from own knowledge) | https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135 |
| Resonac Holdings | TSE:4004 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical alumina fillers (AS series), and also buys silica for its own EMC and film products | https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135 |
| Jiangsu Lianrui New Material Co. | SSE STAR:688300 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical silica and spherical alumina including low-alpha grades; the leading Chinese maker | https://m.gelonghui.com/news/5316622 |
| Bestry (Anhui Estone Materials Technology, 壹石通) | SSE STAR:688733 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical alumina and spherical silica fillers (own knowledge; not seen in search results) | https://m.gelonghui.com/news/5316622 |
| Jiangsu Yoke Technology (雅克科技) | SZSE:002409 | unknown (-) | spherical-silica-filler | keep_flagged | Spherical silica via a subsidiary, per secondary press only | https://caifuhao.eastmoney.com/news/20260602145203911729360 |
| Fujian Yuanli Active Carbon / Yuanli Co. (元力股份) | SZSE:300174 | unknown (-) | spherical-silica-filler | not_checked | Silica; reportedly acquiring Fujian Tongsheng (spherical silica), unverified | https://caifuhao.eastmoney.com/news/20260602145203911729360 |
| Tokyo Ohka Kogyo (TOK) | TSE:4186 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Temporary bonding/debonding materials for wafer thinning (believed, ZEROTM-type); not confirmed by a source opened here | https://www.jstage.jst.go.jp/article/photopolymer/35/2/35_153/_article |
| Nissan Chemical Corporation | TSE:4021 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Wafer temporary bonding / laser-release materials (believed from prior knowledge; not confirmed in this pass) | https://www.meti.go.jp/meti_lib/report/2022FY/000178.pdf |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Silicone-based temporary bonding adhesives for wafer thinning (believed); also silicon wafers via Shin-Etsu Handotai | https://www.yano.co.jp/market%5Freports/C66121500 |
| Resonac Holdings | TSE:4004 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Temporary bonding films and materials for thin wafer handling (believed, legacy Hitachi Chemical) | https://www.yano.co.jp/market%5Freports/C66121500 |
| Toray Industries | TSE:3402 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Temporary bonding adhesive materials (believed); sister Toray Engineering makes bonders | https://www.yano.co.jp/market%5Freports/C66121500 |
| Daxin Materials | TWSE:5234 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Taiwan specialty materials supplier believed to offer temporary bonding materials for advanced packaging; unverified | https://www.yano.co.jp/market%5Freports/C66121500 |
| Corning | NYSE:GLW | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Glass carrier wafers (low-CTE glass) for wafer-level and thin-wafer processing | https://www.3m.com/3M/en_US/semiconductor-us/solutions/advancedpackaging |
| AGC Inc. | TSE:5201 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Glass carrier wafers/substrates for semiconductor packaging (believed) | https://www.yano.co.jp/market%5Freports/C66121500 |
| Nippon Electric Glass | TSE:5214 | unknown (-) | temporary-bonding-adhesives-carriers | keep_flagged | Thin glass carriers and wafer-shaped glass for packaging (believed, own knowledge) | https://www.yano.co.jp/market%5Freports/C66121500 |
| Applied Materials | NASDAQ:AMAT | unknown (-) | tsv-etch-plating-tools | keep_flagged | TSV etch, liner/barrier/seed PVD-CVD, copper plating, CMP | https://www.mordorintelligence.com/industry-reports/hbm-through-silicon-via-tsv-technology-and-equipment-market |
| Tokyo Electron | TSE:8035 | unknown (-) | tsv-etch-plating-tools | keep_flagged | Deep silicon etch and deposition for TSV (map-listed; not verified here) | https://www.trendforce.com/news/2025/06/16/news-three-semiconductor-makers-accelerate-the-development-of-hbm-advanced-packaging-equipment/ |
| AMEC (Advanced Micro-Fabrication Equipment) | SSE STAR:688012 | unknown (-) | tsv-etch-plating-tools | keep_flagged | Deep TSV silicon etch | https://www.trendforce.com/news/2026/04/21/news-china-memory-expansion-lifts-domestic-equipment-suppliers-amec-wuhan-jingce-hwatsing-acm-in-focus/ |
| Naura Technology | SZSE:002371 | unknown (-) | tsv-etch-plating-tools | keep_flagged | Deep silicon etch, deposition and Ausip T830 TSV electroplating | https://www.trendforce.com/news/2026/04/21/news-china-memory-expansion-lifts-domestic-equipment-suppliers-amec-wuhan-jingce-hwatsing-acm-in-focus/ |
| Hwatsing Technology (Beijing Huahaijingke) | public | unknown (-) | tsv-etch-plating-tools | keep_flagged | CMP tools, named in the same China memory-equipment article; ticker not verified (STAR listed, hypothesis) | https://www.trendforce.com/news/2026/04/21/news-china-memory-expansion-lifts-domestic-equipment-suppliers-amec-wuhan-jingce-hwatsing-acm-in-focus/ |
| Ebara Corporation | TSE:6361 | unknown (-) | tsv-etch-plating-tools | keep_flagged | CMP tools and post-CMP clean (map-listed) | https://www.trendforce.com/news/2025/06/16/news-three-semiconductor-makers-accelerate-the-development-of-hbm-advanced-packaging-equipment/ |
| AGC Inc. | TSE:5201 | unknown (-) | uv-grade-fused-silica-caf2 | keep_flagged | Synthetic fused silica AQ series for photomask substrates and optical lenses | https://www.agc.com/innovation/library/pdf/53-05.pdf |
| Tosoh Corporation | TSE:4042 | unknown (-) | uv-grade-fused-silica-caf2 | keep_flagged | Synthetic and fused quartz glass (Tosoh Quartz), including optical grades | https://www.tosoh.co.jp/product/assets/about_quartz_glass.pdf |
| JENOPTIK AG | Xetra:JEN | unknown (-) | uv-grade-fused-silica-caf2 | keep_flagged | Single-crystal CaF2 optics for semiconductor applications | https://www.laserfocusworld.com/optics/article/16568435/jenoptik-shows-off-its-calcium-fluoride-optics-at-semicon-west |
| Coherent Corp. | NYSE:COHR | unknown (-) | uv-grade-fused-silica-caf2 | not_checked | CaF2 and other infrared and UV optical materials for its own products | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Fabrinet | NYSE:FN | unknown (-) | uv-grade-fused-silica-caf2 | not_checked | Custom crystals and synthetic fused silica glass products (contract fabrication; likely not lithography grade) | https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm |
| Fujian Castech Crystals | SZSE:002222 | unknown (-) | uv-grade-fused-silica-caf2 | not_checked | Optical crystals and components; CaF2 not confirmed | https://www.laserfocusworld.com/directory/product/14145736/intrinsic-crystal-technology-co-ltd-calcium-fluoridecaf2-material |
| Fujian Castech Crystals (福晶科技) | SZSE:002222 | unknown (-) | uv-nonlinear-crystals | not_checked | BBO, LBO and other nonlinear and laser crystals, optical elements | https://finance.eastmoney.com/a/202604293724087617.html |
| Coherent Corp. | NYSE:COHR | unknown (-) | uv-nonlinear-crystals | not_checked | BBO, LBO, CLBO and other nonlinear crystals; CLBO up to 75 mm | https://www.coherent.com/optics/crystals/nonlinear-crystals/borate.html |
| Oxide Corporation | TSE Growth:6521 | unknown (-) | uv-nonlinear-crystals | not_checked | CLBO and other nonlinear crystals and UV lasers (from my knowledge) | https://photonics.com/Buyers-Guide/ca48413/Nonlinear-Optical-Materials |
| Tosoh Corporation (Tosoh Quartz) | TSE:4042 | unknown (-) | synthetic-fused-silica-feed | not_checked | Synthetic quartz glass materials and fused quartz products incl. crucibles | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Synthetic-Quartz-Ingot-Competitive-40838157 |
| SUMCO Corporation (Japan Super Quartz) | TSE:3436 | unknown (-) | synthetic-fused-silica-feed | not_checked | Captive crucibles with synthetic inner layers via subsidiary Japan Super Quartz (Sumco majority-owned, Mitsubishi Materi | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| Corning Incorporated | NYSE:GLW | unknown (-) | synthetic-fused-silica-feed | not_checked | Synthetic fused silica by SiCl4 flame hydrolysis (optical grade); not shown to supply crucible powder | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| AGC Inc. | TSE:5201 | unknown (-) | synthetic-fused-silica-feed | not_checked | Synthetic quartz glass (optical grade), crucible powder not confirmed | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| Nikon Corporation | TSE:7731 | unknown (-) | synthetic-fused-silica-feed | keep_flagged | Synthetic silica glass for photomasks/optics; not crucible powder | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| Jiangsu Pacific Quartz Co | SSE:603688 | unknown (-) | synthetic-fused-silica-feed | not_checked | High-purity quartz sand and crucible-grade sand; synthetic route unconfirmed | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Synthetic-Quartz-Ingot-Competitive-40838157 |
| Hubei Feilihua Quartz Glass | SZSE:300395 | unknown (-) | synthetic-fused-silica-feed | keep_flagged | Quartz glass products and semiconductor quartz; synthetic powder unconfirmed | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| Ferrotec Holdings (Ferrotec Quartz) | TSE:6890 | unknown (-) | synthetic-fused-silica-feed | not_checked | Quartz crucibles; synthetic inner layer unconfirmed | https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html |
| Advantest | TSE:6857 | unknown (-) | accelerator-final-test | not_checked | SoC and memory ATE (V93000), SLT systems, probe-card interface hardware | https://www.rcrwireless.com/20260130/test-measurement/advantest-rises-with-the-ai-tide |
| Teradyne | Nasdaq:TER | unknown (-) | accelerator-final-test | not_checked | SoC ATE (UltraFLEX family), also test for AI accelerators | https://www.rcrwireless.com/20260130/test-measurement/advantest-rises-with-the-ai-tide |
| FormFactor | Nasdaq:FORM | unknown (-) | accelerator-final-test | keep_flagged | Probe cards, probe stations for GPUs/ASICs and HBM | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm |
| Aehr Test Systems | Nasdaq:AEHR | unknown (-) | accelerator-final-test | not_checked | Wafer-level and package-level burn-in and test systems (FOX), WaferPak full-wafer probe contactors | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| inTEST Corp | NYSE American:INTT | unknown (-) | accelerator-final-test | keep_flagged | Thermal test systems, handlers/wafer prober interface hardware (wafer sort environment) | https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm |
| Hon Precision | TPEx/TWSE:7769 (unverified) | unknown (-) | accelerator-final-test | keep_flagged | Handlers and ATE (Taiwan); named by Cohu as competitor | https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm |
| Chroma ATE | TWSE:2360 | unknown (-) | accelerator-final-test | not_checked | Test and burn-in systems, SLT / power devices, thermal handlers | https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm |
| Tokyo Seimitsu (Accretech) | TSE:7729 | unknown (-) | accelerator-final-test | not_checked | Wafer probers | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| Tokyo Electron | TSE:8035 | unknown (-) | accelerator-final-test | not_checked | Wafer probers (Precio series) | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| ASE Technology Holding (test services) | NYSE/TWSE:ASX / 3711 | unknown (-) | accelerator-final-test | not_checked | Outsourced wafer probe, final test, burn-in and system-level test (service, runs on others' equipment) | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Amkor Technology (test services) | Nasdaq:AMKR | unknown (-) | accelerator-final-test | not_checked | Outsourced wafer probe, burn-in, system-level and final test | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm |
| Taiwan Semiconductor Manufacturing Company (TSMC) | TWSE / NYSE:2330 / TSM | unknown (-) | leading-edge-logic-fab | not_checked | N4/N3/N2 compute wafers for Nvidia, AMD, Broadcom, Marvell and others; effectively the sole merchant supplier at the lea | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm |
| Intel Foundry (Intel) | NASDAQ:INTC | unknown (-) | leading-edge-logic-fab | not_checked | Intel 18A / 14A logic wafers; mainly internal products, external AI accelerator customers unconfirmed here | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm |
| SMIC (Semiconductor Manufacturing International Corp) | HKEX / SSE STAR:0981.HK / 688981.SS | unknown (-) | leading-edge-logic-fab | keep_flagged | N+2 7 nm-class logic wafers for China-market AI accelerators (e.g. Huawei Ascend, reported); no EUV | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm |
| Applied Materials | NASDAQ:AMAT | unknown (-) | wfe-deposition-etch-cmp | not_checked | CVD, ALD, PVD, epitaxy, ion implant, etch, e-beam metrology, CMP; widest portfolio | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Lam Research | NASDAQ:LRCX | unknown (-) | wfe-deposition-etch-cmp | not_checked | Etch (conductor, dielectric, high-aspect-ratio), CVD, ALD, tungsten fill, plating, wet clean | https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm |
| Tokyo Electron | TSE:8035 | unknown (-) | wfe-deposition-etch-cmp | not_checked | Etch, CVD, ALD, furnaces, wet clean, coater/developer tracks, wafer prober | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Kokusai Electric | TSE:6525 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Batch (vertical furnace) ALD, CVD, oxidation/anneal; spun out of Hitachi Kokusai, KKR/Applied-owned history | https://www.sec.gov/Archives/edgar/data/1404912/000140491226000034/kkr-20260930.htm |
| Ebara Corporation | TSE:6361 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | CMP polishers and post-CMP clean (precision machinery segment); dry vacuum pumps | https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm |
| ULVAC | TSE:6728 | unknown (-) | wfe-deposition-etch-cmp | not_checked | PVD/sputter, CVD and etch tools and vacuum pumps | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Tazmo | TSE:6266 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Coaters/developers and wet equipment for semiconductors and displays (small) | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Shibaura Mechatronics | TSE:6590 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Wet cleaning, plasma etch/ash and bonding tools for semiconductor lines (small/mid) | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Samco Inc | TSE:6387 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Small plasma etch and PECVD tools for compound semiconductors, MEMS | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Jusung Engineering | KOSDAQ:036930 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | CVD/ALD, epitaxy and thin-film equipment for memory and display | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| PSK Inc | KOSDAQ:319660 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Dry strip (photoresist ash), descum and dry clean tools; leader in strip for DRAM/NAND | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Eugene Technology | KOSDAQ:084370 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Low-pressure CVD, epitaxy and furnaces for Samsung/SK hynix | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| TES Co | KOSDAQ:095610 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | CVD, dry clean and gas-phase etch equipment for memory fabs | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Naura Technology | SZSE:002371 | unknown (-) | wfe-deposition-etch-cmp | not_checked | Etch, PVD, CVD, furnaces, wet clean, ALD, gas MFCs; largest Chinese WFE maker (owns Mattson via Beijing Naura Microelect | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| AMEC (Advanced Micro-Fabrication Equipment) | SSE STAR:688012 | unknown (-) | wfe-deposition-etch-cmp | not_checked | Capacitively and inductively coupled plasma etch, MOCVD (LED), expanding to LPCVD/ALD | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Piotech (Tuojing) | SSE STAR:688072 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | PECVD, ALD, SACVD, HDPCVD deposition tools for domestic fabs and hybrid bonding | https://www.sec.gov/Archives/edgar/data/1049502/000104950226066820/mksi-20251231.htm |
| Hwatsing Technology | SSE STAR:688120 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | CMP polishers with post-CMP clean; China's leading CMP maker | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Kingsemi (Hefei Kingsemi / Shenyang) | SSE STAR:688037 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Coater/developer tracks and single-wafer wet clean | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| ACM Research (ACM Shanghai) | NASDAQ:ACMR | unknown (-) | wfe-deposition-etch-cmp | not_checked | Single-wafer and tank wet cleaning (Ultra C), PECVD, furnace, track, electroplating, panel-level; sub ACM Shanghai liste | https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm |
| Veeco Instruments | NASDAQ:VECO | unknown (-) | wfe-deposition-etch-cmp | not_checked | Ion beam deposition/etch, MOCVD, wet processing (WaferStorm/WaferEtch); post-merger context with Axcelis in progress per | https://www.sec.gov/Archives/edgar/data/103145/000155837025001001/veco-20241231x10k.htm |
| Oxford Instruments (Plasma Technology) | LSE:OXIG | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | ALE, ICP etch, ALD and PECVD for compound semiconductors and R&D | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| CVD Equipment Corp | NASDAQ:CVV | unknown (-) | wfe-deposition-etch-cmp | not_checked | Small CVD, PVT and thermal process systems (research and materials, not leading-edge fabs) | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| PVA TePla | Xetra:TPE | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Plasma systems and crystal-growing furnaces; peripheral to fab deposition | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Scientech Corp | TWSE:3583 | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | Wet bench/clean equipment and related process tools for TSMC and Taiwanese fabs (small/mid) | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Revasum | ASX:RVS | unknown (-) | wfe-deposition-etch-cmp | keep_flagged | CMP grinders and polishers for SiC and silicon | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |
| Linde plc | NASDAQ/NYSE:LIN | unknown (-) | electronic-specialty-gases | not_checked | Electronic gases, rare gases, helium, NF3/specialty fluorine gases via Linde Electronics; Linde Electronics & Specialty  | https://www.sec.gov/Archives/edgar/data/1707925/000162828026011430/lindeplc10k-ex2101.htm |
| Air Products and Chemicals | NYSE:APD | unknown (-) | electronic-specialty-gases | keep_flagged | NF3 (over 2,000 t/year), silane, helium and rare gases, specialty electronic gases; has a dedicated Helium and Rare Gase | https://www.sec.gov/Archives/edgar/data/2969/000000296926000050/apd-20260930.htm |
| Air Liquide (incl. Air Liquide Electronics/Voltaix) | Euronext Paris:AI | unknown (-) | electronic-specialty-gases | not_checked | Electronic specialty gases, rare gases, helium, dopant and precursor gases | https://www.sec.gov/Archives/edgar/data/1707925/000162828026011430/lindeplc10k-ex2101.htm |
| Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) | TSE:4091 | unknown (-) | electronic-specialty-gases | not_checked | Electronic specialty gases (silane, ammonia, dopants, rare gases), helium; Matheson in US | https://www.gasworld.com/story/japans-nf3-sector-under-strain-as-global-competition-bites/2167279.article/ |
| CSSC Special Gases (China Shipbuilding Special Gases; Peric) | Shanghai STAR:688146 | unknown (-) | electronic-specialty-gases | keep_flagged | Ultra-high-purity NF3, WF6 and 90+ other specialty gases; integrated-circuit about 61% of revenue per a 2026 article | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Haohua Technology (Sinochem/ChemChina group, Chenguang Research Institute) | Shanghai:600378 | unknown (-) | electronic-specialty-gases | keep_flagged | Fluorine-based electronic gases incl. NF3, WF6 and others | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Nanda Optoelectronic (Nata Opto-electronic, 南大光电) | SZSE:300346 | unknown (-) | electronic-specialty-gases | not_checked | Electronic specialty gases (NF3, phosphine, arsine) alongside MO precursors; already tracked in engine | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Hua Te Gas (华特气体) | Shanghai STAR:688268 | unknown (-) | electronic-specialty-gases | keep_flagged | Excimer-laser neon-mixed gases, rare gases, specialty gases for fabs; reputed domestic leader in Ne/Kr/Xe laser mixes | https://pdf.dfcfw.com/pdf/H301_AP202305241587131051_1.pdf |
| Jinhong Gas (金宏气体) | Shanghai STAR:688106 | unknown (-) | electronic-specialty-gases | keep_flagged | Bulk and specialty electronic gases including ammonia, nitrous oxide, silane | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Kemei Gas (凯美特气) | Shenzhen:002549 | unknown (-) | electronic-specialty-gases | keep_flagged | Electronic-grade gases and rare gases (recovered from petrochemical streams), moving into semiconductor-grade | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Qiaoyuan Gas (侨源股份) | Shanghai:301286 | unknown (-) | electronic-specialty-gases | keep_flagged | Air-separation gases with expanding rare gases (neon, xenon, krypton) and electronic gas business | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Hyosung Chemical (NF3 business, Hyosung Group) | KRX:298000 | unknown (-) | electronic-specialty-gases | keep_flagged | NF3 and other fluorine gases | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Nitrogen-Trifluoride-NF3-Forecast-43724997 |
| Kanto Denka Kogyo | TSE:4047 | unknown (-) | electronic-specialty-gases | keep_flagged | NF3, WF6, other fluorine gases; Aug 2025 fire damaged an NF3 line | https://eetimes.itmedia.co.jp/ee/spv/2505/27/news123.html |
| Central Glass | TSE:4044 | unknown (-) | electronic-specialty-gases | keep_flagged | NF3, WF6, other fluorine electronic gases | https://www.gasworld.com/story/japans-nf3-sector-under-strain-as-global-competition-bites/2167279.article/ |
| Resonac Holdings (WF6, specialty gases, ammonia) | TSE:4004 | unknown (-) | electronic-specialty-gases | not_checked | WF6 and other high-purity specialty gases (one of Japan's two main WF6 suppliers, hypothesis) | https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4 |
| Mitsui Chemicals (NF3 via Shimonoseki Mitsui Chemicals) | TSE:4183 | unknown (-) | electronic-specialty-gases | not_checked | NF3 until March 2026, now exiting | https://www.gasworld.com/story/japans-nf3-sector-under-strain-as-global-competition-bites/2167279.article/ |
| Merck KGaA (EMD Electronics, formerly Versum Materials) | XETRA:MRK | unknown (-) | electronic-specialty-gases | not_checked | Specialty gases (silane, dopants, NF3) via Versum | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Nitrogen-Trifluoride-NF3-Forecast-43724997 |
| Kyocera Corporation | TSE:6971 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Fine-ceramic semiconductor equipment components: alumina, AlN, SiC parts, electrostatic chucks, ceramic stage parts (map | https://www.techtimes.com/articles/317858/20260606/toto-electrostatic-chuck-unit-outearns-toilet-business-ai-nand-demand-pushes-20-capacity-expansion.htm |
| NGK Corporation (formerly NGK Insulators) | TSE:5333 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Ceramic components, electrostatic chucks and AlN/alumina parts for semiconductor equipment; JPY 206.5B expansion | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Niterra Co., Ltd. (formerly NGK Spark Plug), incl. NTK Ceratec | TSE:5334 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Ceramic electrostatic chucks, ceramic heaters and alumina/AlN parts via NTK Ceratec | https://www.intelmarketresearch.com/semiconductor-wafer-electrostatic-chucks-market-35867 |
| Sumitomo Osaka Cement Co., Ltd. | TSE:5232 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Electrostatic chucks (new plant roughly doubling output) and ceramic parts | https://www.sphericalinsights.com/blogs/top-15-companies-in-global-electrostatic-chucks-market-statistics-report-till-2035- |
| Toto Ltd. (Toto Advanced Ceramics) | TSE:5332 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Electrostatic chucks and ceramic parts; ESC unit reportedly out-earns toilet business | https://www.techtimes.com/articles/317858/20260606/toto-electrostatic-chuck-unit-outearns-toilet-business-ai-nand-demand-pushes-20-capacity-expansion.htm |
| Entegris, Inc. | NASDAQ:ENTG | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Electrostatic chucks and proprietary low-temperature plasma coatings for ion implant tool core components | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| CVD Equipment Corp | NASDAQ:CVV | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Quartzware for its own process tools, partly made in-house (captive, immaterial to this chain) | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Ferrotec Holdings | TSE:6890 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Quartz, SiC and ceramic parts and coated parts for semiconductor equipment (hypothesis from knowledge) | https://www.ferrotec.co.jp/ |
| Tosoh Corporation (Tosoh Quartz) | TSE:4042 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Fused quartz and silica glass parts for semiconductor equipment (hypothesis) | https://www.tosoh.com/ |
| AGC Inc. | TSE:5201 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Synthetic quartz glass and ceramics (hypothesis) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Tocalo Co., Ltd. | TSE:3433 | unknown (-) | precision-ceramics-esc-quartz-parts | keep_flagged | Thermal-spray and yttria plasma-resistant coatings on chamber parts (coating, not bulk ceramic) | https://www.tocalo.co.jp/ |
| Maruwa Co., Ltd. | TSE:5344 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Alumina and AlN ceramic parts and substrates, including semiconductor equipment parts (hypothesis) | https://www.maruwa-g.com/ |
| Krosaki Harima Corp. | TSE:5352 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Fine ceramics including semiconductor-equipment parts (hypothesis) | https://www.krosaki.co.jp/ |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Solid CVD-SiC parts and SiC-coated graphite for semiconductor etch and furnace (hypothesis) | https://www.tokaicarbon.co.jp/ |
| Mico Ltd. / KoMiCo (incl. Mico Ceramics) | KOSDAQ:059090 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Parts cleaning and coating, and via Mico Ceramics ceramic heaters and electrostatic chucks (localising a Japanese-domina | https://thevc.kr/mico |
| Hana Materials Inc. | KOSDAQ:166090 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Silicon and SiC focus rings and electrodes for etch chambers | https://wikidocs.net/blog/@zsnote/16037/ |
| WONIK QnC | KOSDAQ:074600 | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Fused quartz parts and ceramic coatings for semiconductor equipment; cited as a main quartz beneficiary of memory recove | https://wikidocs.net/blog/@zsnote/16037/ |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | precision-ceramics-esc-quartz-parts | not_checked | Technical ceramics including semiconductor parts (hypothesis) | https://www.morganadvancedmaterials.com/ |
| SK hynix | KRX:000660 | unknown (-) | dram-die-fab | not_checked | HBM-grade DRAM wafers (1b/1c) and HBM stacks; HBM leader in HBM3E | https://www.neoteo.com/en/cxmts-reported-dram-share-fell-to-9-in-q3 |
| Samsung Electronics | KRX:005930 | unknown (-) | dram-die-fab | not_checked | DRAM wafers and HBM; own foundry for HBM4 base die (hypothesis) | https://eetimes.itmedia.co.jp/ee/spv/2611/10/news019.html |
| Micron Technology | NASDAQ:MU | unknown (-) | dram-die-fab | not_checked | DRAM wafers on 1-beta and 1-gamma (EUV); HBM4 with in-house CMOS base die | https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm |
| TSMC | TWSE/NYSE:2330 / TSM | unknown (-) | dram-die-fab | keep_flagged | HBM4 logic base die for some HBM makers (reported, not verified here) | https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm |
| Nanya Technology | TWSE:2408 | unknown (-) | dram-die-fab | keep_flagged | Commodity and specialty DRAM (DDR4/DDR5, LPDDR); no HBM; uses own 10nm-class fabs, not HBM-grade | https://www.counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b |
| Winbond Electronics | TWSE:2344 | unknown (-) | dram-die-fab | keep_flagged | Specialty and niche DRAM (DDR3/4, LPDDR, CUBE 3D memory for edge AI); not HBM-grade | https://www.counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b |
| FormFactor | NASDAQ:FORM | unknown (-) | hbm-stack-test-burn-in | not_checked | DRAM and HBM probe cards, probe stations | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm |
| Advantest | TSE:6857 | unknown (-) | hbm-stack-test-burn-in | not_checked | Memory ATE test systems for DRAM/HBM | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| Teradyne | NASDAQ:TER | unknown (-) | hbm-stack-test-burn-in | not_checked | Memory and SoC ATE | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm |
| Aehr Test Systems | NASDAQ:AEHR | unknown (-) | hbm-stack-test-burn-in | not_checked | FOX wafer-level test and burn-in systems, WaferPak contactors, package-level burn-in systems and boards | https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm |
| Cohu | NASDAQ:COHU | unknown (-) | hbm-stack-test-burn-in | not_checked | HBM inspection, test handlers, contactors and probe-pin interface solutions | https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm |
| MPI Corporation | TPEx:6223 | unknown (-) | hbm-stack-test-burn-in | not_checked | Probe stations and advanced probe cards | https://www.trendforce.com/research/download/RP260626XO3 |
| Chunghwa Precision Test Tech (CHPT) | TWSE:6510 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Probe cards and PCB test boards | https://www.trendforce.com/research/download/RP260626XO3 |
| WinWay Technology | TPEx:6515 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Burn-in and test sockets and probe pins | https://www.trendforce.com/research/download/RP260626XO3 |
| Chroma ATE | TWSE:2360 | unknown (-) | hbm-stack-test-burn-in | not_checked | Test and burn-in systems | https://www.yolegroup.com/product/quarterly-monitor/semiconductor-test-consumables-market-monitor/ |
| Unitest | KOSDAQ:086390 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Memory burn-in and test equipment | https://www.yolegroup.com/product/quarterly-monitor/semiconductor-test-consumables-market-monitor/ |
| Yamaichi Electronics | TSE:6941 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Burn-in sockets | https://www.yolegroup.com/product/quarterly-monitor/semiconductor-test-consumables-market-monitor/ |
| Tokyo Seimitsu | TSE:7729 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Wafer probers | https://www.yolegroup.com/product/quarterly-monitor/semiconductor-test-consumables-market-monitor/ |
| Kyec (King Yuan Electronics) | TWSE:2449 | unknown (-) | hbm-stack-test-burn-in | keep_flagged | Outsourced test and burn-in services | https://www.yolegroup.com/product/quarterly-monitor/semiconductor-test-consumables-market-monitor/ |
| Toppan Holdings | Tokyo Stock Exchange:7911 | unknown (-) | photomasks | keep_flagged | Photomasks via Tekscend/Toppan Photomask; parent group | https://www.semi.org/en/news-resources/market-data/photomask-characterization |
| GlobalFoundries | Nasdaq:GFS | unknown (-) | photomasks | not_checked | In-house photomask manufacturing; some sold as revenue | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm |
| TSMC (in-house) | TWSE/NYSE:2330/TSM | unknown (-) | photomasks | not_checked | Captive advanced masks | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| Samsung Electronics, Intel, Micron (captive) | public | unknown (-) | photomasks | not_checked | Captive advanced masks | https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm |
| MKS Inc (Newport) | NASDAQ:MKSI | unknown (-) | air-bearing-stages-motion | not_checked | Precision motion control, air-bearing and hybrid air/mechanical stages (DynamYX, HybrYX) and optical tables/vibration is | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Tungray Technologies Inc | NASDAQ:TRSG | unknown (-) | air-bearing-stages-motion | keep_flagged | Linear motors with control modules and customized high-precision motion platforms (engineer-to-order) for semiconductor  | https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm |
| Canon Inc (Canon Semiconductor Equipment / industrial air bearings) | TSE:7751 | unknown (-) | air-bearing-stages-motion | keep_flagged | In-house lithography wafer stages and air bearings sold for grinding, cutting, trimming and measurement equipment. | https://canon.jp/business/solution/indtech/ab/en |
| Nikon Corp | TSE:7731 | unknown (-) | air-bearing-stages-motion | keep_flagged | In-house wafer stages for its own lithography and metrology tools (captive). | https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm |
| ASML Holding | NASDAQ and Euronext Amsterdam:ASML | unknown (-) | air-bearing-stages-motion | not_checked | Captive wafer stages for its lithography systems (faster wafer stages in NXE tools); not sold externally. | https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm |
| NSK Ltd | TSE:6471 | unknown (-) | air-bearing-stages-motion | keep_flagged | Precision positioning stages, linear motor tables and ball screws for semiconductor tools (hypothesis from knowledge). | https://www.nsk.com |
| THK Co | TSE:6481 | unknown (-) | air-bearing-stages-motion | keep_flagged | Linear motion guides and precision stages and actuators for semiconductor equipment (hypothesis). | https://www.thk.com |
| Tokyo Seimitsu (Accretech) | TSE:7729 | unknown (-) | air-bearing-stages-motion | keep_flagged | Air-bearing spindles and stages inside its own probers and dicers (hypothesis, largely captive). | https://www.accretech.jp |
| Hiwin Technologies | TWSE:2049 | unknown (-) | air-bearing-stages-motion | keep_flagged | Linear guides, linear motor stages; affiliate Hiwin Mikrosystem (TWSE:4576, already known) makes precision positioning s | https://www.hiwin.tw |
| Hiwin Mikrosystem | TWSE:4576 | unknown (-) | air-bearing-stages-motion | not_checked | Precision motion stages and linear motors (already known to the engine in the optical chain). | https://www.hiwin.tw |
| Kyocera Corp | TSE:6971 | unknown (-) | air-bearing-stages-motion | keep_flagged | Fine-ceramic stage components, SiC beams and ceramic air-bearing guide parts for lithography and inspection equipment (h | https://www.kyocera.com |
| Kulicke & Soffa Industries | NASDAQ:KLIC | unknown (-) | bonder-formic-plasma-modules | not_checked | Fluxless TCB bonders with integrated plasma and/or formic-acid vapor oxide-reduction modules | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| Origin Co., Ltd. | Tokyo:6513 | unknown (-) | bonder-formic-plasma-modules | keep_flagged | Formic acid reduction vacuum reflow furnaces (listing seen; company identity to confirm) | https://mono.ipros.com/en/cg2/Reflow%20oven/ |
| PVA TePla AG | XETRA:TPE | unknown (-) | bonder-formic-plasma-modules | not_checked | Vacuum and plasma process systems; formic capability not confirmed | https://www.pvatepla.com |
| Basler AG | XETRA:BSL | unknown (-) | bonder-vision-optics | keep_flagged | Industrial cameras; markets vision for HBM thermo-compression and hybrid bonding | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Cognex Corporation | NASDAQ:CGNX | unknown (-) | bonder-vision-optics | keep_flagged | Machine vision systems and software, used in semiconductor equipment | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Keyence Corporation | TSE:6861 | unknown (-) | bonder-vision-optics | keep_flagged | Machine vision cameras and laser displacement sensors | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Teledyne Technologies (Teledyne DALSA, FLIR) | NYSE:TDY | unknown (-) | bonder-vision-optics | keep_flagged | Industrial and SWIR cameras | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Novanta Inc. | NASDAQ:NOVT | unknown (-) | bonder-vision-optics | keep_flagged | Lasers, optics, vision and motion components for OEM equipment incl. semiconductor | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001076930 |
| MKS Instruments (Newport/Spectra-Physics optics, lasers) | NASDAQ:MKSI | unknown (-) | bonder-vision-optics | not_checked | Precision optics and lasers, motion | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | bonder-vision-optics | not_checked | Precision optics and lasers | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000820318 |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | bonder-vision-optics | not_checked | Image sensors, SWIR cameras, laser sources | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Omron Corporation | TSE:6645 | unknown (-) | bonder-vision-optics | keep_flagged | Machine vision and sensors | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Jenoptik AG | XETRA:JEN | unknown (-) | bonder-vision-optics | keep_flagged | Precision optics, laser and vision for semiconductor equipment | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Computar (CBC Co.) | TSE:8147 | unknown (-) | bonder-vision-optics | keep_flagged | Machine-vision lenses | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Tamron | TSE:7740 | unknown (-) | bonder-vision-optics | not_checked | Industrial lenses | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Luster LightTech | SSE STAR:688127 | unknown (-) | bonder-vision-optics | not_checked | Machine vision and optical inspection | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| OPT Machine Vision Tech | SSE STAR:688686 | unknown (-) | bonder-vision-optics | not_checked | Machine vision light sources and lenses | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Sunny Optical | HKEX:2382 | unknown (-) | bonder-vision-optics | not_checked | Optical lenses | https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/ |
| Thermo Fisher Scientific (SURF-CAL particle size standards, ex Duke Scientific) | NYSE:TMO | unknown (-) | cleanroom-test-wafers-reference-standards | not_checked | SURF-CAL polystyrene particle size standards for scanning surface inspection calibration | https://www.thermofisher.com/order/catalog/product/ar/en/PD-125B |
| RS Technologies Co., Ltd. | TSE:3445 | unknown (-) | cleanroom-test-wafers-reference-standards | not_checked | Reclaimed and prime 300 mm test/monitor wafers (hypothesis from knowledge; not verified this pass) | https://www.rs-tec.jp |
| Kinik Company | TWSE:1560 | unknown (-) | cleanroom-test-wafers-reference-standards | not_checked | Wafer reclaim/regeneration (and diamond discs); test-wafer adjacent (hypothesis) | https://www.kinik.com.tw |
| Phoenix Silicon International | TWSE:8028 | unknown (-) | cleanroom-test-wafers-reference-standards | not_checked | Reclaimed and test wafers (hypothesis from knowledge) | https://www.psi.com.tw |
| Pure Wafer plc | LSE:PUR | unknown (-) | cleanroom-test-wafers-reference-standards | not_checked | Reclaimed silicon test/monitor wafers (hypothesis; listing status not rechecked) | https://www.purewafer.com |
| Fujimi Incorporated | TSE:5384 | unknown (-) | cmp-consumables | keep_flagged | CMP slurries and polishing compounds (colloidal and fumed silica, alumina), silicon wafer polishing | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-CMP-Slurry-Pads-Research-41708169 |
| Resonac Holdings (ex Hitachi Chemical / Showa Denko) | TSE:4004 | unknown (-) | cmp-consumables | not_checked | CMP slurries incl. ceria slurries for STI | https://www.snsinsider.com/reports/cmp-slurry-market-11235 |
| Fujifilm Holdings (Fujifilm Electronic Materials) | TSE:4901 | unknown (-) | cmp-consumables | keep_flagged | CMP slurries (copper, barrier, dielectric) and post-CMP cleaners | https://www.fortunebusinessinsights.com/cmp-slurry-market-115384 |
| AGC Inc. | TSE:5201 | unknown (-) | cmp-consumables | not_checked | CMP slurries (ceria, via AGC Seimi Chemical), listed in market report | https://www.fortunebusinessinsights.com/cmp-slurry-market-115384 |
| Hubei Dinglong Co. (Anji pads domestic leader) | SZSE:300054 | unknown (-) | cmp-consumables | keep_flagged | CMP polishing pads (China's main domestic pad maker) and slurry; named in market-report lists | https://www.gii.tw/report/qyr1862414-cmp-polishing-materials-global-market-share.html |
| Anji Microelectronics (Anji Technology) | SSE STAR:688019 | unknown (-) | cmp-consumables | keep_flagged | CMP slurries (copper, barrier, silicon) and post-CMP cleaners; leading Chinese slurry maker | https://www.gii.tw/report/qyr1862414-cmp-polishing-materials-global-market-share.html |
| Soulbrain Co. | KRX:357780 | unknown (-) | cmp-consumables | keep_flagged | CMP slurries and wet chemicals (own knowledge) | https://www.snsinsider.com/reports/cmp-slurry-market-11235 |
| KC Tech | KOSDAQ:281820 | unknown (-) | cmp-consumables | keep_flagged | CMP slurry (ceria) and CMP-related parts/cleaning (own knowledge) | https://www.snsinsider.com/reports/cmp-slurry-market-11235 |
| Merck KGaA (EMD Electronics, Versum legacy) | XETRA:MRK | unknown (-) | cmp-consumables | not_checked | CMP slurries (from Versum Materials acquisition), own knowledge | https://www.snsinsider.com/reports/cmp-slurry-market-11235 |
| Ebara | TSE:6361 | unknown (-) | cmp-consumables | not_checked | CMP tools mainly, also cleaning; not a slurry maker (equipment) | https://www.snsinsider.com/reports/cmp-slurry-market-11235 |
| JX Advanced Metals | TSE:5016 | unknown (-) | deposition-precursors-targets | not_checked | Semiconductor sputtering targets (Ta, Ti, Cu, Co, Ni alloys, high-purity); world leader | https://en.wikipedia.org/wiki/JX_Advanced_Metals |
| Tosoh Corp | TSE:4042 | unknown (-) | deposition-precursors-targets | not_checked | Sputtering targets (Ti, Ta, Cu, Co, Ru; Tosoh SMD in US) | https://marketresearch.com/APO-Research-Inc-v4273/Global-Sputtering-Target-Semiconductor-Growth-40380366 |
| Entegris Inc | NASDAQ:ENTG | unknown (-) | deposition-precursors-targets | not_checked | Deposition precursors (Mo, W, Ru, high-k) and delivery | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| SCI Engineered Materials | OTC:SCIA | unknown (-) | deposition-precursors-targets | keep_flagged | Small maker of ceramic and metal sputtering targets (mainly non-semiconductor-leading-edge) | https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm |
| Linde plc (Praxair Surface Technologies / Advanced Materials) | NYSE:LIN | unknown (-) | deposition-precursors-targets | not_checked | Sputtering targets (Praxair Electronics) and WF6 and other specialty gases/precursors | https://marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Sputtering-Target-Semiconductor-Competitive-39391932 |
| Merck KGaA / EMD Electronics (incl. Versum) | XETRA:MRK | unknown (-) | deposition-precursors-targets | not_checked | ALD/CVD precursors (high-k, metals), thin-film materials | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Air Liquide (ALOHA precursors, Schumacher) | Euronext Paris:AI | unknown (-) | deposition-precursors-targets | keep_flagged | ALD/CVD precursors and WF6/specialty gases | https://www.airliquide.com |
| ULVAC Inc (Ulvac Materials) | TSE:6728 | unknown (-) | deposition-precursors-targets | not_checked | Sputtering targets (also FPD) plus PVD tools | https://marketresearch.com/APO-Research-Inc-v4273/Metal-Target-Material-Research-40191257 |
| Mitsubishi Materials | TSE:5711 | unknown (-) | deposition-precursors-targets | keep_flagged | Sputtering targets (Cu, Al, Ti, Mo; own knowledge) | https://www.marketresearch.com |
| Kobe Steel (Kobelco Research Institute) | TSE:5406 | unknown (-) | deposition-precursors-targets | keep_flagged | Sputtering targets (Al alloys, mainly display; some semiconductor) | https://www.kobelco.co.jp |
| Ningbo Jiangfeng Electronic Materials | SZSE ChiNext:300666 | unknown (-) | deposition-precursors-targets | keep_flagged | Ultra-high-purity Al, Ti, Ta, Cu targets for 12-inch foundries (TSMC, SMIC supplier per own knowledge) | https://marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Sputtering-Target-Semiconductor-Competitive-39391932 |
| Fujian Acetron New Materials | SSE STAR:688456 (unverified) | unknown (-) | deposition-precursors-targets | keep_flagged | Sputtering targets and Mo, W alloys for semiconductors/display (own knowledge) | https://www.marketresearch.com |
| DNF Co | KOSDAQ:092070 | unknown (-) | deposition-precursors-targets | keep_flagged | ALD/CVD precursors (high-k, Si, metal) for Samsung/SK hynix | https://www.dnfsolution.com |
| Hansol Chemical | KRX:014680 | unknown (-) | deposition-precursors-targets | keep_flagged | Semiconductor precursors (Si and others) and materials | https://www.hansolchemical.com |
| Wonik Materials | KOSDAQ:104830 | unknown (-) | deposition-precursors-targets | keep_flagged | Specialty gases and precursors (own knowledge) | https://www.wonik.com |
| Adeka Corp | TSE:4401 | unknown (-) | deposition-precursors-targets | keep_flagged | High-k and metal ALD precursors, notable in DRAM | https://www.adeka.co.jp |
| Kanto Denka Kogyo | TSE:4047 | unknown (-) | deposition-precursors-targets | keep_flagged | Tungsten hexafluoride and fluorine gases | https://www.kantodenka.co.jp |
| Resonac Holdings | TSE:4004 | unknown (-) | deposition-precursors-targets | not_checked | WF6 and high-purity gases, ALD precursors | https://www.resonac.com |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | deposition-precursors-targets | not_checked | MO sources and ALD/CVD precursors (Hf, Zr, Si; own knowledge) | https://www.natachem.com |
| Mitsubishi Chemical Group (Gelest) | TSE:4188 | unknown (-) | deposition-precursors-targets | keep_flagged | Organometallic and silicon precursors (Gelest) | https://www.gelest.com |
| Umicore | Euronext Brussels:UMI | unknown (-) | deposition-precursors-targets | not_checked | Cobalt/precious metals, ALD precursors historically (own knowledge) | https://www.umicore.com |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | inspection-sensors-compute | not_checked | CCD/CMOS image sensors incl. TDI-type and photomultiplier tubes used in wafer inspection tools | https://www.hamamatsu.com/jp/en/applications/semiconductor/common-process-steps/inspection-for-particle-contamination-and-surface-defects.html |
| Teledyne Technologies (Teledyne DALSA / Teledyne e2v) | NYSE:TDY | unknown (-) | inspection-sensors-compute | keep_flagged | TDI and CMOS line-scan/area sensors and cameras for semiconductor inspection (DALSA Canada, e2v UK/France) | https://www.teledynedalsa.com/en/learn/markets-and-applications/mv/semiconductor |
| Basler AG | Xetra:BSL | unknown (-) | inspection-sensors-compute | keep_flagged | TDI line-scan cameras for semiconductor wafer inspection (camera level, sensors sourced) | https://www.baslerweb.com/en-us/use-cases/semicon-inspection-tdi-camera/ |
| Vieworks | KOSDAQ:100120 | unknown (-) | inspection-sensors-compute | keep_flagged | Hybrid CCD/CMOS TDI cameras (named as early commercial maker); ticker from own knowledge | https://www.vision-systems.com/articles/print/volume-23/issue-8/features/hybrid-tdi-cameras-take-on-advanced-applications.html |
| NVIDIA | Nasdaq:NVDA | unknown (-) | inspection-sensors-compute | not_checked | GPUs used for defect-classification compute (large cap, competes with AI chain) | https://www.vision-systems.com/boards-software/article/16739697/tdi-cameras-image-processors-team-up-for-wafer-auditing |
| Tower Semiconductor | Nasdaq/TASE:TSEM | unknown (-) | inspection-sensors-compute | not_checked | Foundry for specialised CMOS image sensors, pixels for high-end machine vision cameras | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Toray Industries (Photoneece PSPI) | TSE:3402 | unknown (-) | rdl-dielectrics-polyimide | not_checked | Photoneece photosensitive polyimide/PBO for buffer coat and RDL | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Fujifilm Holdings (Fujifilm Electronic Materials, ZEMATES line) | TSE:4901 | unknown (-) | rdl-dielectrics-polyimide | not_checked | Liquid and film polyimides and PBO for RDL, PFAS-free PBO announced 2026 | https://asset.fujifilm.com/www/em-global/files/2026-04/9e2170f551b0b85114a8cf00de9a769e/zemates.pdf |
| Asahi Kasei (PIMEL) | TSE:3407 | unknown (-) | rdl-dielectrics-polyimide | not_checked | PIMEL photosensitive polyimide for buffer coat, bump passivation and RDL dielectric | https://www.asahi-kasei.co.jp/ake-mate/pimel/en/contact/contact/ |
| Sumitomo Bakelite (Sumiresin Excel CRC PBO) | TSE:4203 | unknown (-) | rdl-dielectrics-polyimide | not_checked | Positive-tone PBO photosensitive buffer coat/RDL dielectric | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Qnity Electronics (DuPont electronics spin-off) | NYSE:Q | unknown (-) | rdl-dielectrics-polyimide | not_checked | Interconnect Solutions and semiconductor materials incl. advanced packaging; polyimide/PSPI link via HD MicroSystems unv | https://www.sec.gov/Archives/edgar/data/2058873/000205887326000043/q-20260930.htm |
| Eternal Materials | TWSE:1717 | unknown (-) | rdl-dielectrics-polyimide | keep_flagged | Photosensitive polyimide and electronic materials (own knowledge) | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Daxin Materials | TWSE:5234 | unknown (-) | rdl-dielectrics-polyimide | keep_flagged | Display/semiconductor photosensitive materials; PSPI likely (own knowledge) | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Ube Corporation | TSE:4208 | unknown (-) | rdl-dielectrics-polyimide | keep_flagged | Polyimide varnish (U-Varnish); packaging PSPI unverified | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Jingrui Electronic Materials (Beijing Kempur/Kehua) | SZSE:300655 | unknown (-) | rdl-dielectrics-polyimide | keep_flagged | Chinese photoresist maker with PSPI development (own knowledge) | https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml |
| Mitsui Mining & Smelting (Mitsui Kinzoku) | TSE:5706 | unknown (-) | substrate-copper-foil-chemicals | not_checked | MicroThin ultra-thin carrier copper foil and HVLP foil for substrates and PCBs | https://www.pcgamer.com/hardware/major-copper-foil-supplier-raises-prices-by-12-percent-potentially-ushering-in-a-fresh-wave-of-spikey-prices-for-pcbs-and-plenty-of-pc-components-besides/ |
| JX Advanced Metals | TSE:5016 | unknown (-) | substrate-copper-foil-chemicals | not_checked | Rolled and electrodeposited copper foil; HVLP foil (reported) | https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/ |
| Furukawa Electric (Furukawa Circuit Foil) | TSE:5801 | unknown (-) | substrate-copper-foil-chemicals | not_checked | Electrodeposited copper foil (knowledge, not verified this pass) | https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/ |
| Nan Ya Plastics (Nan Ya copper foil) | TWSE:1303 | unknown (-) | substrate-copper-foil-chemicals | not_checked | Electrodeposited copper foil (HVLP) | https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/ |
| Chang Chun Group (Chang Chun Petrochemical) | TWSE:1301/1304 family (Chang Chun Petrochemical 1301 is Formosa-linked; Chang Chun Plastics 1301 uncertain) | unknown (-) | substrate-copper-foil-chemicals | keep_flagged | Electrodeposited copper foil (HVLP) | https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/ |
| Co-Tech Development (Taiwan Copper Foil) | TPEx:8358 | unknown (-) | substrate-copper-foil-chemicals | keep_flagged | Electrodeposited copper foil for PCB and batteries (own knowledge) | https://www.sec.gov/Archives/edgar/data/1875016/000149315226019802/form20-f.htm |
| Doosan Corporation Electro-Materials | KRX:000150 | unknown (-) | substrate-copper-foil-chemicals | not_checked | CCL, and copper foil products (own knowledge) | https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/ |
| Resonac Holdings | TSE:4004 | unknown (-) | substrate-copper-foil-chemicals | not_checked | Copper-clad laminate and related materials; foil unverified | https://www.pcgamer.com/hardware/major-copper-foil-supplier-raises-prices-by-12-percent-potentially-ushering-in-a-fresh-wave-of-spikey-prices-for-pcbs-and-plenty-of-pc-components-besides/ |
| MKS Inc (Atotech) | Nasdaq:MKSI | unknown (-) | substrate-copper-foil-chemicals | not_checked | Plating chemistry for substrates (desmear, electroless and electrolytic copper) | https://www.sec.gov/ |
| C. Uyemura & Co | TSE:4966 | unknown (-) | substrate-copper-foil-chemicals | not_checked | Plating chemistry for PCBs and substrates | https://www.sec.gov/ |
| Mitsubishi Gas Chemical | TSE:4182 | unknown (-) | substrate-copper-foil-chemicals | keep_flagged | Resin-coated copper foil (reported [withheld] price rise) | https://www.pcgamer.com/hardware/major-copper-foil-supplier-raises-prices-by-12-percent-potentially-ushering-in-a-fresh-wave-of-spikey-prices-for-pcbs-and-plenty-of-pc-components-besides/ |
| DuPont / Qnity Electronics | NYSE:Q | unknown (-) | substrate-copper-foil-chemicals | not_checked | Plating chemistry (map record) | https://www.sec.gov/ |
| Hirano Tecseed Co., Ltd. | TSE:6245 | unknown (-) | abf-coating-lamination-equipment | keep_flagged | Roll-to-roll precision coating, drying and laminating lines for functional films (hypothesis; listing status not verifie | https://www.ipros.com/en/cg3/Roll-to-roll vacuum laminator/ |
| Chugai Ro Co., Ltd. | TSE:1964 | unknown (-) | abf-coating-lamination-equipment | not_checked | Industrial furnaces and drying ovens, possible supplier of drying sections (hypothesis) | https://www.ipros.com/en/cg3/Roll-to-roll vacuum laminator/ |
| Mitsui Chemicals | Tokyo Stock Exchange:4183 | unknown (-) | cnt-pellicle-membranes | keep_flagged | CNT EUV pellicle (licensed from ASML; imec partnership for CNT membranes), mass production plant planned at Iwakuni-Ohta | https://jp.mitsuichemicals.com/en/release/2023/2023_1215/index.htm |
| ASML | Euronext Amsterdam / Nasdaq:ASML | unknown (-) | cnt-pellicle-membranes | keep_flagged | Polysilicon-core EUV pellicles historically; licensed CNT work to Mitsui | https://jp.mitsuichemicals.com/en/release/2023/2023_1215/index.htm |
| FST (Fine Semitech) | KOSDAQ:036810 | unknown (-) | cnt-pellicle-membranes | keep_flagged | Pellicles (ArF/EUV); CNT EUV pellicle membranes via Canatu license | https://v.daum.net/v/20250406135400865 |
| S&S Tech | KOSDAQ:101490 | unknown (-) | cnt-pellicle-membranes | keep_flagged | EUV pellicle development (also mask blanks) | https://v.daum.net/v/20250406135400865 |
| Lintec Corporation | Tokyo Stock Exchange:7966 | unknown (-) | cnt-pellicle-membranes | keep_flagged | CNT-sheet based EUV dust-proof film (pellicle membrane); mass production planned as early as 2026 | https://www.trendforce.com/news/?p=57973 |
| NGK Insulators | Tokyo Stock Exchange:5333 | unknown (-) | cnt-pellicle-membranes | keep_flagged | Named EUV pellicle developer (December 2025 article) | https://eetimes.itmedia.co.jp/ee/spv/2512/17/news040_5.html |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | cnt-pellicle-membranes | keep_flagged | Expanding EUV business into pellicle applications; says it is winning production business at a Tier 1 foundry for EUV pe | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Ferrotec Holdings | TSE:6890 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Czochralski crystal pullers and graphite/quartz hot-zone parts via Kayex/Ferrotec crystal growth unit | https://www.sec.gov/ |
| PVA TePla AG | XETRA:TPE | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Czochralski and float-zone crystal growing systems | https://www.sec.gov/ |
| Zhejiang Jingsheng Mechanical & Electrical (Jing-Sheng) | SZSE:300316 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | 8-12 inch Czochralski and float-zone furnaces, plus wafer grinding/polishing and epi tools | https://stock.10jqka.com.cn/20260709/c678078393.shtml |
| Naura Technology | SZSE:002371 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Crystal growth furnaces and epi equipment (also main fab tools) | https://stock.10jqka.com.cn/20260709/c678078393.shtml |
| Disco Corporation | TSE:6146 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Wafer slicing/grinding/polishing tools (wire saw, grinders) | https://stock.10jqka.com.cn/20260709/c678078393.shtml |
| Okamoto Machine Tool Works | TSE:6125 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Wafer grinders, polishers | https://stock.10jqka.com.cn/20260709/c678078393.shtml |
| Tokyo Seimitsu (Accretech) | TSE:7729 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Wafer slicing, grinding, polishing equipment | https://stock.10jqka.com.cn/20260709/c678078393.shtml |
| Applied Materials | Nasdaq:AMAT | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Epitaxial reactors (large cap) | https://www.sec.gov/ |
| ASM International | Euronext Amsterdam:ASM | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Epitaxial reactors (large cap) | https://www.sec.gov/ |
| Takatori Corporation | TSE:6338 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Wire saws for silicon and SiC | https://www.sec.gov/ |
| Revasum (Strasbaugh) | ASX:RVS | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Wafer grinders and CMP, mainly SiC | https://www.sec.gov/ |
| Wuxi Shangji Automation | SSE:603185 | unknown (-) | crystal-growth-wafering-equipment | keep_flagged | Crystal pullers (mainly solar), wire saws | https://www.sec.gov/ |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | ebeam-electron-detectors-scintillators | keep_flagged | Photomultiplier tubes, MPPC silicon photomultipliers, scintillator-PMT modules; possible detector supplier to e-beam too | https://www.rp-photonics.com/bg/buy_scintillation_detectors.html.html |
| onsemi | NASDAQ:ON | unknown (-) | ebeam-electron-detectors-scintillators | not_checked | Silicon photomultipliers (SiPM), a solid-state alternative to PMTs; use in electron detection unknown. | https://www.sec.gov/Archives/edgar/data/1097864/000109786426000006/on-20251231.htm |
| Mirion Technologies | NYSE:MIR | unknown (-) | ebeam-electron-detectors-scintillators | not_checked | Scintillation radiation detectors for nuclear instrumentation, not e-beam. Adjacent, not a confirmed supplier. | https://www.sec.gov/Archives/edgar/data/1809987/000162828026009869/mir-20251231.htm |
| Saint-Gobain (scintillation crystals) | Euronext Paris:SGO | unknown (-) | ebeam-electron-detectors-scintillators | not_checked | Scintillation crystals (NaI, LaBr3, YAG-type); SEM-grade supply unverified. | https://tedpella.com/Scintillators_html/Scintillators.aspx |
| Thermo Fisher Scientific (in-house) | NYSE:TMO | unknown (-) | ebeam-electron-detectors-scintillators | not_checked | In-house SEM detectors for its own microscopes (map record, unverified). | https://www.globalsino.com/EM/page4865.html |
| Photonis (Exosens) | Euronext Paris:EXA | unknown (-) | ebeam-electron-detectors-scintillators | keep_flagged | Photomultiplier tubes, microchannel plates and electron detectors (my knowledge; not verified here). | https://www.rp-photonics.com/bg/buy_scintillation_detectors.html.html |
| MKS Inc (Newport) | Nasdaq:MKSI | unknown (-) | ebeam-precision-stages-motion | not_checked | Newport HybrYX/HybrYX-HD air-bearing wafer inspection stages with soft isolation system; optical tables and vibration is | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Novanta Inc (air bearings and spindles) | Nasdaq:NOVT | unknown (-) | ebeam-precision-stages-motion | keep_flagged | High-speed precision air bearings and air bearing spindles (a component, not complete stages) | https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm |
| Hiwin Mikrosystem | TWSE:4576 | unknown (-) | ebeam-precision-stages-motion | not_checked | Linear motors and precision stages (hypothesis; known to engine from optical chain) | https://www.hiwin.tw |
| ULVAC, Inc. | Tokyo:6728 | unknown (-) | ebeam-uhv-vacuum-and-hv-supplies | not_checked | Vacuum pumps including ion, cryo, turbomolecular and dry pumps, plus vacuum equipment | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Ion-Pumps-Size-Type-40552746 |
| Agilent Technologies (Varian vacuum) | NYSE:A | unknown (-) | ebeam-uhv-vacuum-and-hv-supplies | not_checked | Ion pumps, turbo pumps and dry pumps, sold under the Agilent Vacuum brand (ex-Varian) | https://www.sec.gov/Archives/edgar/data/1090872/ |
| Advanced Energy Industries | Nasdaq:AEIS | unknown (-) | ebeam-uhv-vacuum-and-hv-supplies | not_checked | High-voltage power supplies (among its power conversion products) | https://www.sec.gov/Archives/edgar/data/927003/000092700324000003/aeis-20231231x10k.htm |
| HEICO Corp (high-voltage power units) | NYSE:HEI | unknown (-) | ebeam-uhv-vacuum-and-hv-supplies | not_checked | High-voltage power supplies and interface units, mainly for aerospace/defense. No e-beam link was verified. | https://www.sec.gov/Archives/edgar/data/46619/000004661925000082/hei-20251031.htm |
| Shimadzu Corporation (turbomolecular pumps) | Tokyo:7701 | unknown (-) | ebeam-uhv-vacuum-and-hv-supplies | keep_flagged | Turbomolecular pumps | https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Ion-Pumps-Manufacturers-Regions-42352082 |
| Olin Corporation | NYSE:OLN | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Liquid and solid epoxy resins (commodity to formulated; not specifically electronic grade) | https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm |
| Westlake Corporation (incl. Hexion epoxy) | NYSE:WLK | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Epoxy resins (commodity/specialty) | https://www.sec.gov/Archives/edgar/data/1262823/000126282326000080/wlk-20260930.htm |
| Huntsman Corporation (Advanced Materials) | NYSE:HUN | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Araldite epoxy resins and hardeners, incl. formulated systems | https://www.huntsman.com |
| Nippon Kayaku | TSE:4272 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Cresol-novolac (EOCN) and biphenyl-type (NC-3000) epoxy resins and phenolic hardeners for mold compound | https://www.nipponkayaku.co.jp |
| DIC Corporation | TSE:4631 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Epoxy resins (HP series dicyclopentadiene, naphthalene) and active-ester hardeners | https://www.specialchem.com/adhesives/news/dic-corporation-to-boost-epoxy-resin-capacity-by-59-with-jpy3-bn-subsidy |
| Mitsubishi Chemical Group | TSE:4188 | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | jER epoxy resins incl. biphenyl type for EMC | https://www.mitsubishichem.com |
| Sumitomo Chemical | TSE:4005 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | ESCN cresol-novolac epoxy resins | https://www.sumitomo-chem.co.jp |
| Sumitomo Bakelite | TSE:4203 | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Phenolic resins/hardeners (largely captive for its own mold compound) | https://www.blackridgeresearch.com/news-releases/sumitomo-bakelite-expands-advanced-semiconductor-materials-production-in-china-and-singapore |
| Resonac Holdings | TSE:4004 | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Epoxy/phenolic resins, largely captive for its mold compound | https://www.resonac.com |
| Air Water Inc. | TSE:4088 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Epoxy resins and phenolic hardeners (chemicals division) | https://www.awi.co.jp |
| Asahi Yukizai | TSE:4216 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Phenolic novolac resins | https://www.asahi-yukizai.co.jp |
| Nan Ya Plastics | TWSE:1303 | unknown (-) | electronic-epoxy-resins-hardeners | not_checked | Electronics-grade epoxy resins (also for CCL) | https://www.npc.com.tw |
| Eternal Materials | TWSE:1717 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Epoxy resins incl. electronics grades | https://www.eternal-group.com |
| Kukdo Chemical | KRX:007690 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Epoxy resins incl. cresol-novolac for EMC; Korea's largest epoxy maker | https://www.kukdo.com |
| Mitsubishi Gas Chemical | TSE:4182 | unknown (-) | electronic-epoxy-resins-hardeners | keep_flagged | Cyanate-ester and BT resins, amine hardeners | https://www.mgc.co.jp |
| Nikon Corporation | TSE:7731 | unknown (-) | euv-mirror-metrology-interferometry | keep_flagged | Lithography-stage laser interferometers and optical metrology in-house; sells precision measuring equipment | https://www.nikon.com |
| Bruker Corporation (Nano Surfaces, Wyko optical profilers) | NASDAQ:BRKR | unknown (-) | euv-mirror-metrology-interferometry | keep_flagged | White-light interferometric optical profilers (Contour/Wyko lines) | https://www.bruker.com |
| Fujifilm Holdings (Fujinon optical interferometers) | TSE:4901 | unknown (-) | euv-mirror-metrology-interferometry | keep_flagged | Fizeau interferometers for optics testing | https://www.fujifilm.com |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | euv-multilayer-coating-tools | keep_flagged | Ion Beam Deposition (IBD) systems; verified for EUV mask blanks, not shown for collector mirrors; IBD300 under evaluatio | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| ASML Holding (Cymer Light Sources, San Diego) | Euronext Amsterdam / NASDAQ:ASML | unknown (-) | euv-tin-droplet-generator | keep_flagged | In-house EUV droplet generator inside the Cymer-built EUV source | https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm |
| JX Advanced Metals (formerly JX Nippon Mining & Metals) | TSE:5016 | unknown (-) | euv-tin-droplet-generator | keep_flagged | Probably high-purity tin ingots for EUV target use. The 'High purity tin and method for manufacturing same' patents are, | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11136680 |
| 5N Plus Inc. | TSX:VNP | unknown (-) | euv-tin-droplet-generator | keep_flagged | High-purity metals including tin, as I recall. Not confirmed for EUV. | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12129529 |
| Towa Corporation | TSE:6315 | unknown (-) | film-coating-lamination-equipment | keep_flagged | Compression and transfer molding systems for HBM, wafer- and panel-level packaging | https://finance.technews.tw/2026/11/09/towa-raises-financial-forecast/ |
| Hirano Tecseed | TSE:6245 | unknown (-) | film-coating-lamination-equipment | keep_flagged | Roll-to-roll coating, drying and laminating lines for functional film | https://www.hirano-tecseed.co.jp/ |
| Lintec | TSE:7966 | unknown (-) | film-coating-lamination-equipment | keep_flagged | Wafer tape mounters and laminators alongside films | https://www.lintec.co.jp/ |
| Oxford Instruments (IonFab IBD/IBE) | LSE:OXIG | unknown (-) | ion-beam-figuring-and-multilayer-coating-tools | keep_flagged | IonFab ion beam deposition and etch tools for optics, lasers, sensors; no evidence of EUV mirror qualification | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| Optorun Co., Ltd. | TSE:6235 | unknown (-) | ion-beam-figuring-and-multilayer-coating-tools | keep_flagged | Optical thin-film vacuum deposition and sputtering systems; ion-assisted; not shown to make EUV-grade IBD | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| Shincron Co., Ltd. | TSE:6234 | unknown (-) | ion-beam-figuring-and-multilayer-coating-tools | keep_flagged | Optical thin-film sputtering and ion-assisted deposition systems; ticker and listing from own knowledge (engine lists it | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| ULVAC, Inc. | TSE:6728 | unknown (-) | ion-beam-figuring-and-multilayer-coating-tools | keep_flagged | Sputtering and vacuum deposition systems including mask blank sputtering lines (own knowledge); EUV blank Mo/Si tool rol | https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | laser-debond-sources | keep_flagged | Excimer, solid-state and CO2 industrial lasers; 10-K cites laser lift-off process use. | https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm |
| MKS Inc (Spectra-Physics, Newport) | Nasdaq:MKSI | unknown (-) | laser-debond-sources | keep_flagged | Solid-state UV and ultrafast lasers (Spectra-Physics) | https://coherent.com/news/blog/semiconductors-beol |
| Novanta Inc. | Nasdaq:NOVT | unknown (-) | laser-debond-sources | keep_flagged | Air bearing spindles (Westwind) and lasers/galvo scanners | https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm |
| Han's Laser Technology | SZSE:002008 | unknown (-) | laser-debond-sources | keep_flagged | UV DPSS lasers and laser processing equipment | https://coherent.com/news/blog/semiconductors-beol |
| Element Solutions Inc (MacDermid Alpha Electronics Solutions) | NYSE:ESI | unknown (-) | plating-chemistry-desmear | keep_flagged | MacDermid Alpha M-System desmear plus electroless copper, Systek IC-substrate chemistry | https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm |
| DuPont (electronics unit, Qnity) | NYSE:DD | unknown (-) | plating-chemistry-desmear | keep_flagged | Circuposit SAP8000 electroless copper, Circuposit 7800 desmear | https://www.pp.dupont.com/content/dupont/amer/us/en/electronics-industrial/ic-substrate.html |
| C. Uyemura & Co. | TSE:4966 | unknown (-) | plating-chemistry-desmear | keep_flagged | Electroless and electrolytic plating chemistry for substrates (own knowledge; ticker unverified) | https://atotech.com/desmear-and-metallization |
| Okuno Chemical Industries | TSE:4062 | unknown (-) | plating-chemistry-desmear | keep_flagged | Plating chemicals (own knowledge; ticker unverified) | https://atotech.com/desmear-and-metallization |
| MEC Company | TSE:4971 | unknown (-) | plating-chemistry-desmear | keep_flagged | Adhesion-promotion and etch chemistry for PCBs/substrates (own knowledge) | https://atotech.com/desmear-and-metallization |
| Tokyo Ohka Kogyo (TOK) | TSE:4186 | unknown (-) | resist-clean-synthesis-plant | keep_flagged | ArF/KrF/EUV photoresists, developers, high-purity chemicals; own blending/filling plants in Japan, Korea, Taiwan | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | resist-clean-synthesis-plant | keep_flagged | Photoresists (KrF/ArF/EUV) and photomask blanks; Isesaki new facility, Douliu Taiwan line | https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography |
| Sumitomo Chemical | TSE:4005 | unknown (-) | resist-clean-synthesis-plant | keep_flagged | ArF/KrF photoresists | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| Dongjin Semichem | KRX:005290 | unknown (-) | resist-clean-synthesis-plant | keep_flagged | ArF/KrF resists, Korea; EUV resist development | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| Merck KGaA (EMD Electronics, AZ) | XETRA:MRK | unknown (-) | resist-clean-synthesis-plant | keep_flagged | Photoresists and ancillary chemicals (AZ Electronic Materials) | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| DuPont (Qnity electronic materials) | NYSE:DD | unknown (-) | resist-clean-synthesis-plant | keep_flagged | KrF/ArF photoresists, CMP, ancillary (spun into Qnity) | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| Tongcheng New Materials / Kempur | SSE:603650 | unknown (-) | resist-clean-synthesis-plant | keep_flagged | Chinese KrF/ArF resist via Beijing Kempur and resin supply | https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/ |
| SCREEN Holdings (SCREEN Semiconductor Solutions) | TSE:7735 | unknown (-) | resist-coat-develop-track | keep_flagged | Coater/developers, about 4.0% of 2025 track revenue | https://247wallst.com/investing/2026/10/22/tokyo-electron-ltd-controls-87-of-this-semiconductor-equipment-market-can-smaller-rivals-break-in/ |
| Kingsemi (Shenyang Kingsemi) | Shanghai STAR:688037 | unknown (-) | resist-coat-develop-track | keep_flagged | Chinese coater/developers, about 3.4% share; ACM names it a competitor | https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm |
| SUSS MicroTec | XETRA:SMHN | unknown (-) | resist-coat-develop-track | keep_flagged | Coaters/developers for advanced packaging and MEMS (not EUV) | https://sharedresearch.jp/en/companies/8035/report/694cef3d05f04596c2a90b52 |
| Cobetter Filtration Group | Shenzhen (ChiNext) / Chinese listing unverified:unverified | unknown (-) | resist-purification-filtration | keep_flagged | Photoresist and semiconductor liquid filter membranes and cartridges | https://marketpublishers.com/report/hardware/semiconductors/global-semiconductor-liquid-filter-gir.html |
| MKS Inc. (MKS Instruments) | NASDAQ:MKSI | unknown (-) | rf-power-gas-delivery | not_checked | RF generators and matching networks (ENI/Advanced Energy rival), MFCs, vacuum valves, pressure and gas delivery componen | https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/ |
| Ichor Holdings | NASDAQ:ICHR | unknown (-) | rf-power-gas-delivery | not_checked | Gas delivery systems/gas panels, own advanced flow controller (AFC) pressure-based MFC replacement, weldments and fluid  | https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm |
| Ultra Clean Holdings | NASDAQ:UCTT | unknown (-) | rf-power-gas-delivery | not_checked | OEM gas delivery systems (weldments, MFCs, valves integrated) and critical subsystems. Buys MFCs, valves and regulators  | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Horiba Ltd (STEC) | TSE:6856 | unknown (-) | rf-power-gas-delivery | keep_flagged | Semiconductor mass flow controllers and pressure/flow instruments. | https://www.semi.org/zh/products-services/market-data/mass-flow-controller-statistics |
| Comet Holding AG | SIX:COTN | unknown (-) | rf-power-gas-delivery | keep_flagged | RF generators and matching networks (Comet Plasma Control Technologies) for etch/deposition. | https://www.semi.org/zh/products-services/market-data/mass-flow-controller-statistics |
| Daihen Corp | TSE:6622 | unknown (-) | rf-power-gas-delivery | keep_flagged | RF generators and matching boxes for semiconductor plasma tools (from my knowledge). | https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/ |
| Azbil Corp | TSE:6845 | unknown (-) | rf-power-gas-delivery | keep_flagged | Mass flow controllers (candidate). | https://www.futuremarketinsights.com/reports/mass-flow-controller-market |
| CKD Corp | TSE:6407 | unknown (-) | rf-power-gas-delivery | keep_flagged | Precision gas valves and components (candidate). | https://www.futuremarketinsights.com/reports/mass-flow-controller-market |
| Stella Chemifa | TSE:4109 | unknown (-) | semi-grade-acids-solvents-wet-chem | keep_flagged | Ultra-high-purity HF, buffered HF, high-purity fluoride chemicals | https://www.itiger.com/news/2614702459 |
| Kanto Denka Kogyo | TSE:4047 | unknown (-) | semi-grade-acids-solvents-wet-chem | keep_flagged | HF (anhydrous/aqueous) and fluorine chemicals | https://www.indexbox.io/blog/hydrogen-fluoride-japan-market-overview-2024-3/ |
| Soulbrain | KRX:357780 | unknown (-) | semi-grade-acids-solvents-wet-chem | keep_flagged | HF, sulfuric acid, hydrogen peroxide, phosphoric acid, etchants for fabs | https://www.itiger.com/news/2614702459 |
| Resonac Holdings | TSE:4004 | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | High-purity HF and gases/chemicals | https://www.indianchemicalnews.com/chemical/resonac-ramps-up-high-purity-hf-gas-production-30945 |
| Mitsubishi Gas Chemical | TSE:4182 | unknown (-) | semi-grade-acids-solvents-wet-chem | keep_flagged | Ultra-pure hydrogen peroxide, ammonia water, other electronic chemicals (hypothesis) | n/a |
| Tokuyama Corporation | TSE:4043 | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | Semiconductor-grade IPA and TMAH developer (hypothesis) | n/a |
| Merck KGaA / EMD Electronics | XETRA:MRK | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | Selectipur/Selectilux high-purity chemicals | n/a |
| Avantor | NYSE:AVTR | unknown (-) | semi-grade-acids-solvents-wet-chem | keep_flagged | J.T.Baker electronic-grade chemicals (hypothesis) | n/a |
| Entegris | NASDAQ:ENTG | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | Blended/packaged specialty chemicals, filtration, packaging | n/a |
| Jingrui Electronic Materials | SZSE:300655 | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | Ultra-clean high-purity chemicals (wet electronic chemicals), photoresist | n/a |
| Dongjin Semichem | KRX:005290 | unknown (-) | semi-grade-acids-solvents-wet-chem | not_checked | Resist thinners and process chemicals | n/a |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | silane-sizing-chemicals | keep_flagged | Broad silane coupling agent range (KBM/KBE series) used for glass fibre finishing | https://m.chemicalbook.com/ProductCatalog_EN/2219.htm |
| Evonik Industries (Dynasylan) | XETRA:EVK | unknown (-) | silane-sizing-chemicals | keep_flagged | Dynasylan silanes and sizing systems for glass fabrics | https://silanes.evonik.com/en/markets-and-applications/glass-fibres-insulation/glass-fabrics |
| Dow (DOWSIL Z-series silanes) | NYSE:DOW | unknown (-) | silane-sizing-chemicals | keep_flagged | DOWSIL Z-6269 and other silanes for glass adhesion in composites | https://www.dow.com/en-us/pdp.dowsil-z-6269-silane.04103545z.html |
| Wacker Chemie | XETRA:WCH | unknown (-) | silane-sizing-chemicals | keep_flagged | GENIOSIL organofunctional silanes | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Silane-Coupling-Agents-Research-41810138 |
| Qnity Electronics (ex-DuPont electronics; DuPont TSV Copper) | NYSE:Q | unknown (-) | tsv-plating-chemistry | not_checked | Three-component TSV copper plating chemistry (DuPont/Rohm and Haas heritage), plus copper pillar and RDL plating | https://www.dupont.com/electronics-industrial/through-silicone-via-copper.html |
| BASF | XETRA:BAS | unknown (-) | tsv-plating-chemistry | keep_flagged | Cupur TSV series copper plating chemistry | https://electronics-electric.basf.com/global/en/electronics/semiconductors_solutions/wet-deposition |
| MKS Inc (Atotech) | Nasdaq:MKSI | unknown (-) | tsv-plating-chemistry | keep_flagged | Advanced-packaging copper plating chemistry (Atotech); TSV fill offering not verified | https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi10-q2026930exx321.htm |
| Element Solutions (MacDermid Alpha / Enthone) | NYSE:ESI | unknown (-) | tsv-plating-chemistry | not_checked | Semiconductor copper plating chemistry (MacDermid Enthone heritage); TSV share not verified | https://www.sec.gov/Archives/edgar/data/1101302/000110130225000015/entg-20241231.htm |
| IDEX Corporation (Optical Technologies: Advanced Thin Films, CVI Laser Optics, Iridian, Micro-LAM) | NYSE:IEX | unknown (-) | uv-optical-coatings | keep_flagged | Complex optical coatings, precision substrate forming and optical assemblies including laser optics; UV-grade capability | https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm |
| Enpro Inc. (Advanced Surface Technologies: optical coatings) | NYSE:NPO | unknown (-) | uv-optical-coatings | keep_flagged | Optical coatings and precision cleaning for semiconductor tools; segment sales grew on optical coatings | https://www.sec.gov/Archives/edgar/data/1164863/000162828026052211/npo-20260630.htm |
| Materion Corporation (Precision Optics segment) | NYSE:MTRN | unknown (-) | uv-optical-coatings | keep_flagged | Thin film coatings, optical filter materials, sputter-coated precision-converted thin film materials (filters; UV-lithog | https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | uv-optical-coatings | keep_flagged | Precision UV optics and coatings, fused silica and CaF2 optics (known maker on parent node) | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Jenoptik AG | Xetra (Frankfurt):JEN | unknown (-) | uv-optical-coatings | keep_flagged | Precision UV/DUV optics with coatings for semiconductor equipment makers | https://www.jenoptik.com |
| Nikon Corporation | Tokyo:7731 | unknown (-) | uv-optical-coatings | keep_flagged | In-house polishing and coating of lithography optics (known maker on parent node) | https://www.nikon.com |
| Hoya Corporation | Tokyo:7741 | unknown (-) | uv-optical-coatings | keep_flagged | UV-grade glass, EUV mask blanks; coating of blanks | https://www.hoya.com |
| nLIGHT, Inc. | NASDAQ:LASR | unknown (-) | uv-pump-diodes | keep_flagged | High-power semiconductor (diode) lasers, including pump modules, and fiber lasers, from its Camas, Washington fab | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| IPG Photonics | NASDAQ:IPGP | unknown (-) | uv-pump-diodes | keep_flagged | Diode lasers made in house, mainly for its own fiber lasers. Not a merchant DPSS UV pump supplier, as far as I found. | https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | uv-pump-diodes | keep_flagged | Semiconductor laser diodes and laser modules (hypothesis, from own knowledge; not checked) | https://www.hamamatsu.com |
| Han's Laser Technology | SZSE:002008 | unknown (-) | uv-pump-diodes | keep_flagged | Industrial lasers and pump sources (hypothesis; unverified) | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| Focuslight Technologies | SSE STAR:688167 | unknown (-) | uv-pump-diodes | keep_flagged | High-power diode laser bars, stacks and micro-optics (hypothesis from own knowledge; not verified here) | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| Wuhan Raycus Fiber Laser Technologies | SZSE:300747 | unknown (-) | uv-pump-diodes | keep_flagged | Fiber lasers; named by nLIGHT as a competitor. Whether it makes DPSS pump diodes is unconfirmed. | https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm |
| Ebara Corporation | TSE:6361 | unknown (-) | vacuum-pumps-abatement | keep_flagged | Dry vacuum pumps and point-of-use abatement for fabs, plus CMP tools | https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html |
| ULVAC Inc. | TSE:6728 | unknown (-) | vacuum-pumps-abatement | keep_flagged | Dry pumps, cryo pumps and vacuum systems | https://www.datamintelligence.com/research-report/semiconductor-vacuum-pump-market |
| GST (Global Standard Technology) | KOSDAQ:083450 | unknown (-) | vacuum-pumps-abatement | keep_flagged | Point-of-use abatement systems and temperature controllers for fabs | https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html |
| CS Clean Solutions | public | unknown (-) | vacuum-pumps-abatement | keep_flagged | Semiconductor exhaust abatement (scrubbers) | https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | arc-fusion-crucible-furnaces | not_checked | High-purity isostatic graphite parts (hypothesis) | https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | arc-fusion-crucible-furnaces | not_checked | Fine-grain graphite (hypothesis for moulds) | https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm |
| Fangda Carbon New Material | SSE:600516 | unknown (-) | arc-fusion-crucible-furnaces | not_checked | Graphite electrodes and isotropic graphite (hypothesis) | https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm |
| Tomra Systems ASA (Tomra Mining sensor-based sorting) | Euronext Oslo:TOM | unknown (-) | hpq-processing-equipment | keep_flagged | Sensor-based (optical, X-ray) sorters usable for quartz pre-sorting | https://www.sec.gov/Archives/edgar/data/1852551/000149315226045120/form10-k.htm |
| Metso Corporation (Metso Outotec) | Nasdaq Helsinki:METSO | unknown (-) | hpq-processing-equipment | keep_flagged | Crushing, grinding, flotation, magnetic separation and leaching equipment for minerals plants; no confirmed complete 4N8 | https://www.sec.gov/Archives/edgar/data/1023514/000162828026068459/csa_copperxmines-k1300trs2.htm |
| FLSmidth & Co | Nasdaq Copenhagen:FLS | unknown (-) | hpq-processing-equipment | keep_flagged | Minerals processing flowsheets and equipment (flotation, leaching); not confirmed for HPQ | https://www.sec.gov/Archives/edgar/data/1798562/000162828026073463/tmc-20260930.htm |
| NAURA Technology Group | SZSE:002371 | unknown (-) | ion-implant | keep_flagged | Ion implanters (among broad equipment line) | https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm |
| Hwatsing Technology | SSE STAR:688120 | unknown (-) | ion-implant | keep_flagged | Ion implanters (CMP is main business) | https://cset.georgetown.edu/article/inside-beijings-chipmaking-offensive-one-year-on/ |
| TSMC | TWSE/NYSE:2330 / TSM | unknown (-) | leading-edge-logic-fab | not_checked | Logic-process wafers used as HBM4 base/logic dies; no DRAM wafer fabrication | https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm |
| ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning | Euronext Amsterdam / Nasdaq:ASML | unknown (-) | euv-light-source | not_checked | EUV light source vessel integration and collector servicing | https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit81.htm |
| Ebara Corporation | TSE:6361 | unknown (-) | cmp-polishing-tools | not_checked | 300 mm CMP polishing tools with integrated post-CMP clean | https://www.ebara.com/en/ |
| Fujimi Incorporated | TSE:5384 | unknown (-) | cmp-abrasive-particles-ceria-silica | not_checked | CMP polishing slurries and abrasive powders (silica, alumina) | https://www.fujimiinc.co.jp/english/ |
| Hwatsing Technology (Huahai Qingke) | SSE STAR:688120 | unknown (-) | cmp-polishing-tools | not_checked | CMP polishing equipment with integrated cleaning, and wafer thinning tools | https://static.sse.com.cn/stock/disclosure/announcement/c/202606/688120_20260626_RQAM.pdf |
| Merck KGaA (EMD Electronics, Versum CMP slurries) | XETRA:MRK | unknown (-) | cmp-consumables | not_checked | CMP slurries and post-CMP cleaning chemicals | https://www.merckgroup.com/en |
| Park Systems | KOSDAQ:140860 | unknown (-) | wafer-inspection-metrology | not_checked | Atomic force microscopes and AFM-based surface metrology (incl. CMP roughness/dishing measurement); no CMP tools, slurry | https://www.parksystems.com |
| SUSS MicroTec | XETRA:SMHN | unknown (-) | plasma-activation-modules | not_checked | Wafer bonders and bond-cluster modules with plasma activation and cleaning for hybrid/fusion bonding; no CMP or standalo | https://www.suss.com |
| Tokyo Electron | TSE:8035 | unknown (-) | plasma-activation-modules | not_checked | Wafer bonders with surface modification/activation (Synapse series) and cleaning tools; no CMP polishers known | https://www.tel.com |
| Minebea Mitsumi | TSE:6479 | unknown (-) | precision-servo-motors-encoders | not_checked | Small precision DC/stepper/BLDC motors, bearings, resolvers and sensors; no known 50 W to several kW AC servo drive line | https://www.minebeamitsumi.com |
| Tocalo Co., Ltd. | TSE:3433 | unknown (-) | wfe-ceramic-quartz-parts | not_checked | Thermal-spray and yttria plasma-resistant coatings on chamber parts (coating service) | https://www.tocalo.co.jp/ |
| Intel (Foveros / EMIB) | NASDAQ:INTC | unknown (-) | cowos-advanced-packaging | not_checked | EMIB silicon bridges and Foveros 3D stacking, mostly captive | https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm |
| Graphene & Solar Technologies Ltd (Ausquartz) | OTC:GSTX | unknown (-) | high-purity-quartz-silica-feed | not_checked | Australian quartz/silica sand, pilot-scale high purity quartz, not Spruce Pine and not shown to be crucible grade | https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm |
| Jiangsu Pacific Quartz (Shiying Gufen) | SSE:603688 | unknown (-) | high-purity-quartz-silica-feed | not_checked | Chinese-pegmatite high-purity quartz sand (largely captive) and fused quartz products | https://finance.eastmoney.com/a/202605273751504445.html |
| Kingsemi (Hefei Kingsemi / Shenyang) | SSE STAR:688037 | unknown (-) | resist-coat-develop-track | not_checked | Coater/developer tracks (main product), plus scrubbers and single-wafer cleaners | https://www.sse.com.cn/star/en/marketdata/snapshot/c/5539589.shtml |
| Oxford Instruments (Plasma Technology) | LSE:OXIG | unknown (-) | dram-deposition-etch-equipment | not_checked | Plasma etch, ALD and PECVD tools for R&D, compound semiconductors and small-wafer (up to 200 mm) pilot or low-volume pro | https://plasma.oxinst.com/products |
| Samco Inc | TSE:6387 | unknown (-) | dram-deposition-etch-equipment | not_checked | Small-batch or single-wafer plasma etch, PECVD and ALD systems for compound semiconductors, MEMS and R&D | https://www.samco.co.jp/en/products/ |
| Tazmo | TSE:6266 | unknown (-) | resist-coat-develop-track | not_checked | Coater/developer tracks and wet process equipment (small) | https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm |

## Makers by node

### L1 Accelerator wafer sort, final test, burn-in and system-level test (`accelerator-final-test`)

- Content per parent: 1 test insertion sequence per package, plus test of each of 6-12 HBM stacks and the interposer. Test time per accelerator is unknown.
- Constraint: Advantest has a dominant share of test systems for SoC and memory (hypothesis); the number of testers needed rises with longer, parallel burn-in for large packages. Probe cards for HBM and large dies are hard to make (FormFactor says its high-frequency capability helps 'in HBM testing'). Handlers and burn-in boards for large, hot packages are scarce.
- Substitution: Teradyne is the second source for testers. Not interchangeable quickly: test programs are written for one platform.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Advantest | Japan | TSE:6857 | unknown | not_checked | Largest; est. about 65% of tester market (second-hand) |  |
| Teradyne | US | Nasdaq:TER | unknown | not_checked |  |  |
| FormFactor | US | Nasdaq:FORM | unknown | keep_flagged |  |  |
| Cohu | US | Nasdaq:COHU | unknown | keep |  |  |
| Aehr Test Systems | US | Nasdaq:AEHR | unknown | not_checked |  |  |
| inTEST Corp | US | NYSE American:INTT | unknown | keep_flagged |  |  |
| Micronics Japan (MJC) | Japan | TSE:6871 | unknown | keep |  |  |
| Technoprobe | Italy | Euronext Milan (Italy):TPRO | unknown | keep |  |  |
| Hon Precision | Taiwan | TPEx/TWSE:7769 (unverified) | unknown | keep_flagged |  |  |
| Chroma ATE | Taiwan | TWSE:2360 | unknown | not_checked |  |  |
| Tokyo Seimitsu (Accretech) | Japan | TSE:7729 | unknown | not_checked |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | not_checked |  |  |
| ASE Technology Holding (test services) | Taiwan | NYSE/TWSE:ASX / 3711 | unknown | not_checked |  |  |
| Amkor Technology (test services) | US | Nasdaq:AMKR | unknown | not_checked |  |  |

### L1 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) (`cowos-advanced-packaging`)

- Content per parent: 1 CoWoS-class module per accelerator; interposer area about 2-3.3x the reticle size (hypothesis), so only about 15-30 modules per 300 mm interposer wafer (hypothesis).
- Constraint: TSMC is the main source (CoWoS-S, CoWoS-L, CoWoS-R). ASE/SPIL and Amkor offer comparable lines. Press estimate: TSMC capacity about 120-140k wafers/month end 2026, a roughly 20% shortfall in mid-2026 narrowing to about 10% (hypothesis). Large substrates and large interposers need new fab space and new bonders and inspection tools.
- Substitution: Intel EMIB/Foveros and Samsung I-Cube exist but are not widely used for top GPUs. Panel-level packaging (CoPoS, CoWoP) is in development per ASE's 20-F. OSAT lines (ASE, Amkor) take overflow for the back-end 'on substrate' step.
- Qualified makers: TSMC plus 2-3 OSATs (licensed for back end only); Intel EMIB-T emerging; no other volume 2.5D source for the largest interposers
- Concentration: TSMC holds the large majority of CoWoS-class capacity; OSATs (ASE/SPIL, Amkor) are secondary back-end sources, Intel EMIB the only credible rival.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TSMC (Taiwan Semiconductor Manufacturing Co.) | Taiwan | TWSE / NYSE:2330.TW / TSM | unknown | keep | Dominant; the large majority of Nvidia, AMD and custom ASIC volume |  |
| Amkor Technology | United States (ops in Korea, Taiwan, Japan, China, Vietnam) | Nasdaq:AMKR | unknown | keep_flagged | Largest US OSAT; secondary CoWoS back-end source |  |
| ASE Technology Holding (includes SPIL) | Taiwan | TWSE / NYSE:3711.TW / ASX | unknown | keep | Largest OSAT; fastest-growing CoWoS overflow capacity |  |
| Siliconware Precision Industries (SPIL) | Taiwan | subsidiary | unknown | keep_flagged | Secondary source |  |
| Intel Foundry (EMIB / EMIB-T / Foveros) | United States (packaging in New Mexico, Malaysia) | Nasdaq:INTC | unknown | keep_flagged | Emerging alternative |  |
| Samsung Electronics (I-Cube, X-Cube) | South Korea | KRX:005930.KS | unknown | keep_flagged | Minor for AI accelerators; in-house and select customers |  |
| UMC (United Microelectronics) | Taiwan | TWSE / NYSE:2303.TW / UMC | unknown | keep | Interposer second source |  |
| Intel (Foveros / EMIB) | US | NASDAQ:INTC | unknown | not_checked |  |  |

### L1 HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) (`hbm-stacking`)

- Content per parent: 6 to 12 HBM stacks per accelerator package (typical for Blackwell/Rubin-class; exact count varies by product, hypothesis), each 8-16 DRAM dies plus a base die.
- Constraint: Three makers only (SK hynix, Samsung, Micron). HBM uses about three times the wafer area per bit of standard DRAM (hypothesis), so it steals capacity from normal memory, and stacking yield is low and the process is slow. Nvidia's commitments of $390B are mostly memory (hypothesis, press). Micron's 10-K warns that AI demand 'may intensify competition for critical materials, manufacturing equipment, advanced packaging capacity'.
- Substitution: None for AI training/inference at this bandwidth. GDDR or LPDDR are used in cheaper inference cards. No fourth HBM maker outside China (CXMT in development, hypothesis).
- Qualified makers: 3 stackers at scale (SK hynix, Samsung, Micron); about 4-6 TC/hybrid bonder vendors
- Concentration: Highly concentrated: three memory makers stack HBM; equipment from a handful of bonder, grinder and underfill suppliers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SK hynix | South Korea | KRX:000660 | unknown | keep_flagged | Largest HBM supplier historically (press: about 60-70% share, falling in 2026);  |  |
| Samsung Electronics | South Korea | KRX:005930 | unknown | keep_flagged | Regaining share; targeting about 38% by end-2026 (press) |  |
| Micron Technology | United States | NASDAQ:MU | unknown | keep | Third supplier; capacity concentrated on HBM3E, minor HBM4 revision |  |
| ChangXin Memory Technologies (CXMT) | China | private | unknown | not_checked | Early entrant; export controls restrict HBM and tools |  |

### L1 Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) (`leading-edge-logic-fab`)

- Content per parent: 1 large logic die per accelerator package (Blackwell and Rubin use 2 near-reticle-size dies); a 300 mm wafer yields only a few dozen to about 60 such large dies. Unknown exact counts.
- Constraint: TSMC is effectively the only supplier for the newest nodes; AMD says it relies on TSMC for all wafers of 7 nm and smaller GPUs and processors. Capacity at N3/N2 is shared with phones and PCs. Big dies lose more to defects, so yield equipment matters more.
- Substitution: Samsung Foundry and Intel Foundry exist but have not carried big merchant AI GPUs at scale (hypothesis). Moving a design to a new foundry takes 1-2 years.
- Qualified makers: One merchant maker at N3/N2 for AI accelerators (TSMC); Samsung and Intel qualified for some products but not demonstrated at scale for AI GPUs; SMIC 7 nm-class for China (hypothesis).
- Concentration: Extreme: TSMC is effectively the sole supplier of leading-edge AI compute wafers; 3-4 companies worldwide can make this class of logic at all.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Taiwan Semiconductor Manufacturing Company (TSMC) | Taiwan | TWSE / NYSE:2330 / TSM | unknown | not_checked |  |  |
| Samsung Foundry (Samsung Electronics) | South Korea | KRX:005930 | unknown | not_checked |  |  |
| Intel Foundry (Intel) | United States | NASDAQ:INTC | unknown | not_checked |  |  |
| SMIC (Semiconductor Manufacturing International Corp) | China | HKEX / SSE STAR:0981.HK / 688981.SS | unknown | keep_flagged |  |  |
| Rapidus | Japan | private | unknown | not_checked |  |  |
| TSMC | Taiwan | TWSE/NYSE:2330 / TSM | unknown | not_checked |  |  |

### L2 ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) (`abf-substrates`)

- Content per parent: 1 large ABF substrate per accelerator module (area several times a CPU substrate); total ABF film area per module unknown.
- Constraint: ABF film is effectively a single-source product (Ajinomoto, about 100% for high-end, per industry convention, hypothesis). T-glass cloth is also near single-source (Nittobo about 90%, mostly allocated for 2025-26). Substrate makers need capital-intensive new lines, and a high-layer-count line takes 2+ years. ASE's 20-F warns ABF 'may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI'. Resonac [withheld] price rise on CCL/prepreg from March 2026 (hypothesis).
- Substitution: Glass-core substrates (Intel, Absolics/SKC, Samsung Electro-Mechanics) are the planned successor but are not yet in volume (hypothesis). Few alternatives to ABF film exist from Sekisui and others at lower grades (hypothesis).
- Qualified makers: Unknown. At least 6 to 8 substrate makers are active in AI-class FC-BGA (Ibiden, Unimicron, Kinsus, Nan Ya PCB, Samsung Electro-Mechanics, LG Innotek, Shinko, AT&S). Only 1 qualified ABF film maker and 1 T-glass supplier at scale.
- Concentration: Very high at the materials layer: Ajinomoto holds about 90-95% of ABF film and Nittobo about 90% of T-glass cloth (media estimates, hypothesis). At the substrate layer, ASE's 20-F says IC substrates come from a limited number of suppliers, naming Kinsus, Nan Ya PCB and Unimicron (verified).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep | Largest high-end substrate supplier (reported) |  |
| Unimicron Technology Corp. | Taiwan | TWSE:3037 | unknown | keep | Largest ABF substrate maker by volume (hypothesis) | customer_investment United Microelectronics Corp (UMC) 2025-12-17 |
| Nan Ya Printed Circuit Board Corp. | Taiwan | TWSE:8046 | unknown | keep | Top-three Taiwan substrate maker named by ASE |  |
| Kinsus Interconnect Technology Corp. | Taiwan | TWSE:3189 | unknown | keep | Mid-size Taiwan ABF maker; Nvidia share gain reported |  |
| Samsung Electro-Mechanics | South Korea | KRX:009150 | unknown | keep | Korean leader |  |
| LG Innotek | South Korea | KRX:011070 | unknown | keep_flagged | Korean challenger ramping AI substrates |  |
| Shinko Electric Industries (Fujitsu group; taken private by JIC in 2025, hypothesis) | Japan | private | unknown | not_checked | Top-tier Japan substrate maker |  |
| AT&S Austria Technologie & Systemtechnik AG | Austria (plants in Malaysia and China) | Vienna:ATS | unknown | keep_flagged | Non-Asian substrate maker; an EMIB partner |  |
| Daeduck Electronics, Shennan Circuits, Zhen Ding, Simmtech, Korea Circuit, Victory Giant (not researched) | South Korea / China / Taiwan | unknown | unknown | not_checked | Smaller or secondary (hypothesis) |  |

### L2 HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die (`dram-die-fab`)

- Content per parent: 8 to 16 DRAM dies plus 1 base die per HBM stack.
- Constraint: HBM consumes about 3x wafer area per bit versus standard DRAM (industry knowledge, hypothesis); DRAM capacity shifted to HBM.
- Substitution: None quickly.
- Qualified makers: 3 makers at HBM grade (SK hynix, Samsung, Micron); CXMT/Nanya/Winbond not HBM-qualified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SK hynix | South Korea | KRX:000660 | unknown | not_checked | Number 2 DRAM, HBM leader |  |
| Samsung Electronics | South Korea | KRX:005930 | unknown | not_checked | Number 1 DRAM, 38% Q3 2026 |  |
| Micron Technology | US | NASDAQ:MU | unknown | not_checked | Number 3, about 21% Q3 2026 |  |
| TSMC | Taiwan | TWSE/NYSE:2330 / TSM | unknown | keep_flagged | Foundry for base die |  |
| ChangXin Memory Technologies (CXMT) | China | private | unknown | not_checked | Number 4, about 9% Q3 2026 |  |
| Nanya Technology | Taiwan | TWSE:2408 | unknown | keep_flagged | Small, but benefits when big three shift wafers to HBM |  |
| Winbond Electronics | Taiwan | TWSE:2344 | unknown | keep_flagged | Niche; does not make HBM dies |  |
| Fujian Jinhua Integrated Circuit | China | state_owned | unknown | not_checked |  |  |

### L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles) (`euv-lithography`)

- Content per parent: Count unknown. ASML sold 535 systems in 2025 (all types); EUV unit count not found. About 20+ EUV layers per advanced logic chip (hypothesis).
- Constraint: ASML is 'the world's only manufacturer of EUV lithography systems'. Output is limited by Carl Zeiss SMT, its sole supplier of lenses, mirrors, illuminators and collectors, under an exclusive arrangement. ASML says 2027 and 2028 planned supply falls short of demand. Export limits also exclude China.
- Substitution: None for leading-edge nodes (Canon nanoimprint and Chinese EUV efforts are not production-ready, hypothesis). Multi-patterning with ArF immersion (also ASML, Nikon) is the fallback at higher cost.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASML Holding NV | Netherlands | Euronext Amsterdam / Nasdaq:ASML | unknown | keep | Monopoly in EUV scanners. 2025 sales EUR 32.7bn, with 535 new systems sold and 5 |  |
| Carl Zeiss SMT GmbH (Carl Zeiss AG, foundation-owned) | Germany | private | unknown | not_checked | Sole source for EUV optics. This is the binding capacity constraint on ASML outp | supply_agreement ASML 2026-02-25 |
| HOYA Corporation | Japan | Tokyo Stock Exchange:7741 | unknown | keep_flagged | One of two dominant EUV blank makers (with AGC; reportedly about 93% combined, h |  |
| AGC Inc. | Japan | Tokyo Stock Exchange:5201 | unknown | keep_flagged | Second dominant EUV blank maker. |  |
| Lasertec Corporation | Japan | Tokyo Stock Exchange:6920 | unknown | keep_flagged | Reported as the only commercial actinic blank and mask inspector, though one rep |  |
| Mitsui Chemicals Inc. | Japan | Tokyo Stock Exchange:4183 | unknown | keep_flagged | Main commercial EUV pellicle supplier; CNT version has 94% transmission and 5,00 |  |
| Veeco Instruments Inc. | United States | Nasdaq:VECO | unknown | keep | Equipment supplier to blank makers. Already known to the engine through the opti |  |
| TRUMPF SE + Co. KG (CO2 drive laser) | Germany | private | unknown | not_checked | Sole or near-sole source (hypothesis). |  |
| Gigaphoton Inc. (Komatsu subsidiary) | Japan | subsidiary | unknown | drop | Only a potential alternative source technology. |  |
| Photronics Inc. | United States | Nasdaq:PLAB | unknown | drop | Customer rather than maker. |  |
| Canon Inc. / Nikon Corp. | Japan | Tokyo Stock Exchange:7751 / [withheld] | unknown | drop | Substitute vendors only. |  |

### L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) (`hbm-stack-test-burn-in`)

- Constraint: FormFactor 10-K says it competes in HBM test; Advantest, Teradyne HBM test mentioned; no shortage data found.
- Substitution: Shift test steps between wafer-level and package-level, or system-level test after stacking (Partial; reduces probe load but raises scrap cost of bad stacks, so KGD test remains needed); In-house test and built-in self-test in the DRAM die (Complements but does not replace external probing and burn-in)
- Qualified makers: Unknown
- Concentration: Probe cards and memory ATE are concentrated among a few firms (Advantest, FormFactor, MJC, JEM, Technoprobe); share figures not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| FormFactor | US | NASDAQ:FORM | unknown | not_checked |  |  |
| Advantest | Japan | TSE:6857 | unknown | not_checked |  |  |
| Teradyne | US | NASDAQ:TER | unknown | not_checked |  |  |
| Aehr Test Systems | US | NASDAQ:AEHR | unknown | not_checked |  |  |
| Cohu | US | NASDAQ:COHU | unknown | not_checked |  |  |
| Micronics Japan (MJC) | Japan | TSE:6871 | unknown | keep |  |  |
| Japan Electronic Materials (JEM) | Japan | TSE:6855 | unknown | keep |  |  |
| Technoprobe | Italy | Euronext Milan (Borsa Italiana):TPRO | unknown | keep |  |  |
| MPI Corporation | Taiwan | TPEx:6223 | unknown | not_checked |  |  |
| Chunghwa Precision Test Tech (CHPT) | Taiwan | TWSE:6510 | unknown | keep_flagged |  |  |
| WinWay Technology | Taiwan | TPEx:6515 | unknown | keep_flagged |  |  |
| Chroma ATE | Taiwan | TWSE:2360 | unknown | not_checked |  |  |
| TSE Co. | South Korea | KOSDAQ:131290 | unknown | keep |  |  |
| Unitest | South Korea | KOSDAQ:086390 | unknown | keep_flagged |  |  |
| Yamaichi Electronics | Japan | TSE:6941 | unknown | keep_flagged |  |  |
| Tokyo Seimitsu | Japan | TSE:7729 | unknown | keep_flagged |  |  |
| Kyec (King Yuan Electronics) | Taiwan | TWSE:2449 | unknown | keep_flagged |  |  |
| Semes | South Korea | subsidiary | unknown | keep_flagged |  |  |

### L2 Ion implantation tools (`ion-implant`)

- Content per parent: A few to a dozen implant steps per wafer on advanced nodes.
- Constraint: Axcelis and Applied Materials share most of the market; Sumitomo Heavy (SEN) is the third. Dopant gases are on the gases node.
- Substitution: None.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Axcelis Technologies | US | NASDAQ:ACLS | unknown | keep | Second-largest implanter maker; says it mainly competes with Applied Materials |  |
| Applied Materials | US | NASDAQ:AMAT | unknown | keep | Largest implanter maker (reported ~63% unit share 2024, hypothesis) |  |
| Sumitomo Heavy Industries Ion Technology (SEN) | Japan | subsidiary | unknown | keep | Third supplier |  |
| Nissin Ion Equipment | Japan | subsidiary | unknown | keep_flagged | Smaller Japanese maker |  |
| Kingstone Semiconductor (Kaishitong, Wanye Enterprises affiliate) | China | private | unknown | not_checked | China domestic leader (hypothesis); parent Wanye Enterprises (SSE:600641) listin |  |
| NAURA Technology Group | China | SZSE:002371 | unknown | keep_flagged | Emerging domestic implanter supplier |  |
| Hwatsing Technology | China | SSE STAR:688120 | unknown | keep_flagged | Emerging domestic entrant; ticker from my knowledge |  |
| CETC (China Electronics Technology Group) implanter units | China | state_owned | unknown | not_checked | State-owned domestic maker |  |

### L2 Photomasks and reticles (EUV and DUV masks) and mask writing (`photomasks`)

- Content per parent: About 60-100 masks per leading-edge chip design; large new designs pay masks cost in the tens of millions of dollars (hypothesis).
- Constraint: Multi-beam mask writers come only from NuFlare and IMS Nanofabrication (Intel-owned and Bain-owned, hypothesis); EUV mask blank supply and mask inspection tools (Lasertec, KLA) are the limit.
- Substitution: None.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Photronics Inc | US | Nasdaq:PLAB | [withheld] | not_checked |  |  |
| Tekscend Photomask (ex Toppan Photomask) | Japan | Tokyo Stock Exchange:429A | unknown | keep |  |  |
| Toppan Holdings | Japan | Tokyo Stock Exchange:7911 | unknown | keep_flagged |  |  |
| Dai Nippon Printing (DNP) | Japan | Tokyo Stock Exchange:7912 | unknown | keep |  |  |
| Taiwan Mask Corp | Taiwan | TWSE:2338 | unknown | keep |  |  |
| SK-Electronics | Japan | Tokyo Stock Exchange:6677 | unknown | keep |  |  |
| Shenzhen Newway Photomask | China | Shanghai STAR:688401 | unknown | keep |  |  |
| Qingyi Photomask | China | Shanghai STAR:688138 | unknown | keep |  |  |
| GlobalFoundries | US | Nasdaq:GFS | unknown | not_checked |  |  |
| TSMC (in-house) | Taiwan | TWSE/NYSE:2330/TSM | unknown | not_checked |  |  |
| Samsung Electronics, Intel, Micron (captive) | Korea/US | public | unknown | not_checked |  |  |
| Compugraphics, Photocreate, Nippon Filcon, PKL (Korea) |  | unknown | unknown | not_checked |  |  |

### L2 Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers (`silicon-interposer`)

- Content per parent: 1 interposer per CoWoS-S module, or a smaller 'local silicon bridge' set per CoWoS-L module (hypothesis).
- Constraint: Mostly made inside TSMC; UMC is a small second source (hypothesis). Needs large-field lithography tools, plating (TSV fill, RDL), CMP, and 100% inspection of wiring. Reconstituted-wafer (CoWoS-L) steps add new yield issues.
- Substitution: Organic interposers, glass interposers and silicon bridges (CoWoS-L, EMIB) are being phased in. Glass is early (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TSMC | Taiwan | TWSE / NYSE:2330 / TSM | unknown | keep | Dominant; captive production plus outsourcing | supply_agreement GlobalFoundries 2026-10 $2 billion |
| United Microelectronics Corp (UMC) | Taiwan | TWSE / NYSE:2303 / UMC | unknown | keep | Main merchant second source |  |
| GlobalFoundries | US (Malta, NY) | NASDAQ:GFS | unknown | keep | New entrant; ramp H1 2028 (reported) | supply_agreement TSMC 2026-10 $2 billion |
| Vanguard International Semiconductor (VIS) | Taiwan | TWSE (Taiex-listed; TSMC affiliate):5347 | unknown | keep_flagged | Existing TSMC outsource partner; volume unknown |  |
| SkyWater Technology | US | NASDAQ:SKYT | unknown | keep_flagged | Small US entrant |  |
| ASE Technology Holding (incl. SPIL) | Taiwan | TWSE / NYSE:3711 / ASX | unknown | keep_flagged | OSAT challenger, mostly assembly rather than interposer wafers |  |
| Samsung Electronics (Foundry, I-Cube) | South Korea | KRX:005930 | unknown | keep_flagged | Captive; no filing confirmation found |  |
| Silicon Box | Singapore | private | unknown | not_checked | Private challenger, volume for AI unverified |  |
| Nhanced Semiconductors (being acquired by Quantum Computing Inc.) | US | private | unknown | not_checked | Tiny, peripheral |  |
| Amkor Technology | US (ops in Korea, Taiwan, Arizona 2028) | NASDAQ:AMKR | unknown | drop | OSAT alternative; Arizona campus production reported 2028 |  |
| Intel (Foveros / EMIB) | US | NASDAQ:INTC | unknown | drop | Alternative architecture |  |

### L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer (`tc-hybrid-bonders`)

- Content per parent: Bonder time per HBM stack is minutes; one bonder makes about a few thousand stacks a month (hypothesis). Tool count needed unknown.
- Constraint: Few suppliers: Hanmi Semiconductor (SK hynix main), ASMPT (Micron, SK hynix), Hanwha Semitech, Semes (Samsung), Shinkawa/Yamaha (Micron), Besi (hybrid), K&S (TCB for 2.5D). Korean customers have been moving between vendors. K&S 10-K names hybrid and TC bonding as technologies.
- Substitution: Mass reflow (MR) for lower-layer stacks; hybrid bonding (Besi/AMAT, ASMPT, EVG, SUSS, TEL) later.
- Qualified makers: Unknown; reportedly 2-3 TCB vendors at SK hynix (Hanmi, ASMPT), Micron (Hanmi), Samsung (SEMES plus others), Hanwha not in volume.
- Concentration: TCB: Hanmi about 71% (revenue, to Q3 2025) falling as ASMPT gains; hybrid: Besi leads, with Applied as partner. All shares are press-sourced.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hanmi Semiconductor | South Korea | KRX:042700 | unknown | keep_flagged | Leader in HBM TCB (about 71% share by revenue through Q3 2025, per TechInsights  |  |
| ASMPT | Hong Kong / Singapore | HKEX:0522 | unknown | keep_flagged | No. 2 in TCB, share gaining; states target of [withheld] share (secondary source |  |
| BE Semiconductor Industries (Besi) | Netherlands | Euronext Amsterdam:BESI | unknown | keep_flagged | Hybrid bonding leader; 23 customers; Applied Materials stake going to about 20% |  |
| Kulicke & Soffa | Singapore/US | NASDAQ:KLIC | unknown | keep | Smaller TCB player; Advanced Solutions segment |  |
| Hanwha Semitech | South Korea | subsidiary | unknown | keep_flagged | Challenger; reportedly not yet in SK hynix volume use |  |
| SEMES | South Korea | subsidiary | unknown | keep_flagged |  |  |
| Applied Materials | US | NASDAQ:AMAT | unknown | keep_flagged |  |  |
| EV Group, SUSS MicroTec, Toray Engineering, SET (France), Finetech, LG Electronics |  | unknown | unknown | not_checked |  |  |
| Shinkawa / Yamaha Motor (Robotics) | Japan | subsidiary | unknown | drop |  |  |

### L2 Wafer and mask inspection and metrology for yield (`wafer-inspection-metrology`)

- Content per parent: Dozens of inspection and metrology steps per wafer; one inspection tool serves about 1-3 EUV scanners' worth of output (hypothesis).
- Constraint: KLA dominates process control (backlog $7.86B to $12.57B in a year, 'driven by the AI infrastructure buildout'). Onto Innovation, Camtek, Nova, Lasertec, Applied Materials and Hitachi High-Tech cover niches (packaging inspection, EUV mask inspection, e-beam). Demand from HBM stacking and big dies is rising faster than capacity.
- Substitution: Limited; every fab qualifies recipes on specific tools.
- Qualified makers: Qualification is per customer and per step; KLA reported TSMC >10% of revenue, Onto Dragonfly G5 qualified at one 2.5D logic and one HBM customer (snippet).
- Concentration: KLA roughly 50-74% of inspection/metrology depending on definition (not verified in filings); Lasertec plus KLA about 93% of EUV mask inspection (industry report snippet); Onto, Nova and Camtek concentrated in advanced packaging/HBM.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| KLA Corporation | US | NASDAQ:KLAC | unknown | keep | Global leader, share estimates 53%-74% of inspection/metrology depending on sour |  |
| ASML (HMI e-beam, YieldStar optical metrology) | Netherlands | NASDAQ/Euronext Amsterdam:ASML | unknown | keep | Number three by share estimate (~11%) |  |
| Applied Materials | US | NASDAQ:AMAT | unknown | keep | Second largest by share estimates (9.8%-15%) |  |
| Onto Innovation | US | NYSE:ONTO | unknown | keep | Leader in advanced-packaging inspection; closest to KLA among specialists | supply_agreement Leading HBM maker (unnamed)  >$240M volume agreement for Dragonfly |
| Nova Ltd. | Israel | NASDAQ and TASE:NVMI | unknown | keep | Specialist, key in leading-edge logic and HBM metrology |  |
| Camtek Ltd. | Israel | NASDAQ and TASE:CAMT | unknown | keep | Leading specialist in HBM/advanced-packaging inspection; sole integration facili | purchase_order Two HBM manufacturers (unnamed)  >$260M expected revenue 2026-2027 |
| Lasertec Corporation | Japan | Tokyo Stock Exchange:6920 | unknown | keep_flagged | With KLA reportedly ~93% of EUV mask inspection |  |
| Hitachi High-Tech Corporation | Japan | subsidiary | unknown | keep | Share ~7.8% estimate; strong in CD-SEM |  |
| Tokyo Electron / Bruker / Cohu / PDF Solutions / Ebara etc. (secondary) | Japan/US | public | unknown | keep_flagged | Niche |  |
| Korean and Taiwanese specialists (Nextin, Park Systems, Muetec, Hermes Epitek, Machvision, Utechzone) and Chinese domestic makers (Skyverse, RSIC) | KR/TW/CN | unknown | unknown | not_checked | Not verified in this research; named from prior knowledge only |  |
| Park Systems | South Korea | KOSDAQ:140860 | unknown | not_checked |  |  |

### L2 Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain) (`wet-process-grinding-equipment`)

- Constraint: Taiwanese press says equipment orders are waiting on TSMC allocation; vendors' own backlog not checked.
- Substitution: Imported tools from Disco, Screen, TEL, EV Group, SUSS, ACM Research instead of Taiwanese vendors (High for grinding (Disco dominant) and wet cleaning; localisation is a TSMC preference, not a technical limit); Panel-level (CoPoS) lines reuse some wet/dispense tool types but need panel-format versions (Medium; new tools needed from ~2028)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Grand Process Technology (弘塑) | Taiwan | TPEx:3131 | unknown | keep_flagged |  |  |
| Scientech (辛耘企業) | Taiwan | TWSE:3583 | unknown | keep_flagged |  |  |
| All Ring Tech (萬潤科技) | Taiwan | TPEx:6187 | unknown | keep_flagged |  |  |
| Gallant Precision Machining / GPM (志聖工業) | Taiwan | TWSE:2467 | unknown | keep_flagged |  |  |
| Gallant Micro Machining / Gallant (均豪精密 5443; 均華精密 6640) | Taiwan | TPEx:5443 / 6640 | unknown | not_checked |  |  |
| Disco Corporation | Japan | TSE:6146 | unknown | not_checked |  |  |
| Tokyo Seimitsu (Accretech) | Japan | TSE:7729 | unknown | not_checked |  |  |
| Screen Holdings | Japan | TSE:7735 | unknown | not_checked |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | not_checked |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | not_checked |  |  |
| Okamoto Machine Tool Works | Japan | TSE:6125 | unknown | keep_flagged |  |  |
| Shibaura Mechatronics | Japan | TSE:6590 | unknown | keep_flagged |  |  |
| Musashi Engineering | Japan | TSE:7220 | unknown | keep_flagged |  |  |
| ACM Research | US (ops in China) | NASDAQ:ACMR | unknown | not_checked |  |  |
| Veeco Instruments | US | NASDAQ:VECO | unknown | not_checked |  |  |
| SUSS MicroTec | Germany | XETRA:SMHN | unknown | not_checked |  |  |
| EV Group | Austria | private | unknown | not_checked |  |  |
| Amtech Systems | US | NASDAQ:ASYS | unknown | keep_flagged |  |  |
| Marketech International (帆宣) | Taiwan | TWSE:6196 | unknown | drop |  |  |

### L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) (`wfe-deposition-etch-cmp`)

- Content per parent: Hundreds of process steps per wafer. Tool counts per wafer start unknown.
- Constraint: Three Western/Japanese firms make most advanced-node tools. Their own supply chains (vacuum pumps, RF power, ceramics, valves, quartz) are shared and tight. Export controls restrict sales to China.
- Substitution: Naura, AMEC, Piotech in China for mature nodes only.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Materials | US | NASDAQ:AMAT | unknown | not_checked | No.1 WFE supplier; leader in PVD, epitaxy, CMP (with Ebara) |  |
| Lam Research | US | NASDAQ:LRCX | unknown | not_checked | Leader in etch and tungsten/ALD fill; NAND and DRAM heavy |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | not_checked | No.3 WFE; near-monopoly in coater/developers for EUV |  |
| ASM International | Netherlands | Euronext Amsterdam:ASM | unknown | keep | Leader in ALD for high-k/metal gate and gate-all-around; key beneficiary of GAA  |  |
| Kokusai Electric | Japan | TSE:6525 | unknown | keep_flagged | Leader in batch deposition furnaces (with TEL); key in 3D NAND and DRAM |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged | No.2 in CMP behind Applied; major dry-pump maker |  |
| SCREEN Holdings | Japan | TSE:7735 | unknown | keep | Leader in wet clean; No.1-2 in cleaning with TEL and Lam |  |
| Hitachi High-Tech |  | subsidiary | unknown | not_checked | Strong in etch for memory and mature logic |  |
| ULVAC | Japan | TSE:6728 | unknown | not_checked | Mid-size Japanese PVD maker; larger in flat-panel and electronic components |  |
| Canon Anelva |  | subsidiary | unknown | keep_flagged |  |  |
| Tazmo | Japan | TSE:6266 | unknown | keep_flagged |  |  |
| Shibaura Mechatronics | Japan | TSE:6590 | unknown | keep_flagged |  |  |
| Samco Inc | Japan | TSE:6387 | unknown | keep_flagged |  |  |
| Koyo Thermo Systems |  | subsidiary | unknown | keep_flagged |  |  |
| Wonik IPS | South Korea | KOSDAQ:240810 | unknown | keep | Main Korean deposition maker |  |
| Jusung Engineering | South Korea | KOSDAQ:036930 | unknown | keep_flagged |  |  |
| PSK Inc | South Korea | KOSDAQ:319660 | unknown | keep_flagged |  |  |
| Eugene Technology | South Korea | KOSDAQ:084370 | unknown | keep_flagged |  |  |
| TES Co | South Korea | KOSDAQ:095610 | unknown | keep_flagged |  |  |
| SEMES |  | subsidiary | unknown | not_checked |  |  |
| Hanwha Semitech |  | subsidiary | unknown | keep_flagged |  |  |
| Naura Technology | China | SZSE:002371 | unknown | not_checked | No.1 in China; strong domestic share |  |
| AMEC (Advanced Micro-Fabrication Equipment) | China | SSE STAR:688012 | unknown | not_checked | No.2 in China; etch into advanced node lines |  |
| Piotech (Tuojing) | China | SSE STAR:688072 | unknown | keep_flagged | China's leading thin-film deposition maker |  |
| Hwatsing Technology | China | SSE STAR:688120 | unknown | keep_flagged |  |  |
| Kingsemi (Hefei Kingsemi / Shenyang) | China | SSE STAR:688037 | unknown | keep_flagged |  |  |
| ACM Research (ACM Shanghai) | US/China | NASDAQ:ACMR | unknown | not_checked | Challenger in cleaning and plating, with China-weighted revenue |  |
| Veeco Instruments | US | NASDAQ:VECO | unknown | not_checked |  |  |
| KLA (SPTS Technologies) |  | subsidiary | unknown | not_checked |  |  |
| Oxford Instruments (Plasma Technology) | UK | LSE:OXIG | unknown | keep_flagged |  |  |
| CVD Equipment Corp | US | NASDAQ:CVV | unknown | not_checked |  |  |
| PVA TePla | Germany | Xetra:TPE | unknown | keep_flagged |  |  |
| Plasma-Therm |  | private | unknown | not_checked |  |  |
| Evatec | Switzerland | private | unknown | not_checked |  |  |
| Scientech Corp | Taiwan | TWSE:3583 | unknown | keep_flagged |  |  |
| Revasum | Australia/US | ASX:RVS | unknown | keep_flagged |  |  |

### L3 ABF insulating film and its epoxy, silica filler and resin inputs (`abf-film-resin`)

- Content per parent: Film layers per substrate: 10-20 build-up layers (hypothesis); thickness a few tens of microns.
- Constraint: One dominant source (Ajinomoto Fine-Techno). Spherical fused silica filler comes from a few Japanese producers (Admatechs, Denka, Tatsumori; hypothesis). The film's formulation and know-how are proprietary.
- Substitution: Sekisui Chemical and Chinese start-ups sell competing build-up films; qualification takes 1-2 years (hypothesis).
- Qualified makers: At least 7 substrate makers reportedly qualified on Ajinomoto ABF (hypothesis); Sekisui few; others unknown
- Concentration: Ajinomoto roughly 90-95% (media, hypothesis); Sekisui a few percent; others negligible at AI grade.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) | Japan | TSE:2802 | unknown | keep_flagged | Dominant, roughly 90-95% share (media estimate) |  |
| Sekisui Chemical Co., Ltd. | Japan | TSE:4204 | unknown | keep_flagged | Distant second |  |
| Resonac Holdings Corporation | Japan | TSE:4004 | unknown | keep_flagged | Challenger/adjacent |  |
| Chinese and Korean entrants (e.g. Taiwan/China resin-film developers; Doosan, Kukdo-type epoxy houses) |  | unknown | unknown | not_checked |  |  |

### L3 Ultra-precise air-bearing wafer stages and vibration isolation (`air-bearing-stages-motion`)

- Constraint: Not researched
- Substitution: Mechanical (crossed-roller or recirculating) bearing stages with linear motors or piezo flexures (Workable for lower-end tools and short travel (MKS offers hybrid air/mechanical stages), but not for the highest-accuracy, long-travel inspection or lithography uses.); Magnetic levitation planar stages (used in vacuum/EUV and e-beam) (Established where air cannot be used (vacuum); more complex and costly.)
- Qualified makers: Unknown
- Concentration: Lithography stages are captive (ASML, Nikon, Canon); merchant inspection and metrology stages are spread across a handful of specialists (PI, Aerotech, MKS Newport, Novanta, Hiwin, NSK, THK). Hypothesis, no share figures found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MKS Inc (Newport) | US | NASDAQ:MKSI | unknown | not_checked |  |  |
| Novanta Inc | US | NASDAQ:NOVT | unknown | keep |  |  |
| Tungray Technologies Inc | Singapore | NASDAQ:TRSG | unknown | keep_flagged |  |  |
| Canon Inc (Canon Semiconductor Equipment / industrial air bearings) | Japan | TSE:7751 | unknown | keep_flagged |  |  |
| Nikon Corp | Japan | TSE:7731 | unknown | keep_flagged |  |  |
| ASML Holding | Netherlands | NASDAQ and Euronext Amsterdam:ASML | unknown | not_checked |  |  |
| NSK Ltd | Japan | TSE:6471 | unknown | keep_flagged |  |  |
| THK Co | Japan | TSE:6481 | unknown | keep_flagged |  |  |
| Tokyo Seimitsu (Accretech) | Japan | TSE:7729 | unknown | keep_flagged |  |  |
| Hiwin Technologies | Taiwan | TWSE:2049 | unknown | keep_flagged |  |  |
| Hiwin Mikrosystem | Taiwan | TWSE:4576 | unknown | not_checked |  |  |
| Kyocera Corp | Japan | TSE:6971 | unknown | keep_flagged |  |  |
| Physik Instrumente (PI) | Germany | private | unknown | not_checked |  |  |
| Aerotech | US | private | unknown | not_checked |  |  |
| VDL ETG, Prodrive, Heidenhain/ETEL, Integrated Dynamics Engineering, Technical Manufacturing Corp, Kinetic Systems, Minus K |  | private | unknown | not_checked |  |  |
| Renishaw plc | UK | LSE:RSW | unknown | drop |  |  |
| Beijing U-Precision Tech (Hwatsing Precision) | China | public | unknown | drop |  |  |

### L3 Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures (`bonder-formic-plasma-modules`)

- Constraint: K&S describes plasma and formic-acid options; supplier base not found.
- Substitution: Plasma instead of formic acid, or the two combined (K&S offers each singly or together) (Already offered; choice depends on application); Conventional flux with cleaning, or hybrid (copper-to-copper dielectric) bonding which needs no solder (Flux is used in mass-reflow MR-MUF flows today; hybrid bonding is a longer-term replacement for HBM)
- Qualified makers: Unknown
- Concentration: Fragmented small niche; K&S integrates its own; ovens from about 6 specialists

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kulicke & Soffa Industries |  | NASDAQ:KLIC | unknown | not_checked |  |  |
| Amtech Systems (BTU International subsidiary) |  | NASDAQ:ASYS | unknown | keep |  |  |
| Rehm Thermal Systems | Germany | private | unknown | not_checked |  |  |
| Heller Industries | US | private | unknown | not_checked |  |  |
| Yield Engineering Systems (YES) | US | private | unknown | not_checked |  |  |
| PINK GmbH | Germany | private | unknown | not_checked |  |  |
| Origin Co., Ltd. | Japan | Tokyo:6513 | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | not_checked |  |  |
| Plasma-Therm | US | private | unknown | not_checked |  |  |

### L3 Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling (`bonder-heater-head-ceramics`)

- Constraint: Hypothesis; links to ceramics node.
- Substitution: Metal (stainless/Ti/Mo) heaters with ceramic insulation plates (Used in older bond heads; poorer flatness and heat-up speed. Partial substitute.); SiC or silicon nitride heaters (Feasible with the same ceramic makers; also covered by this node.); Laser or induction heating of the die (Used in some bonders; not yet standard for HBM.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kyocera Corp |  | TSE:6971 | unknown | not_checked |  |  |
| NGK Insulators |  | TSE:5333 | unknown | keep_flagged |  |  |
| Sumitomo Electric Industries |  | TSE:5802 | unknown | not_checked |  |  |
| Niterra (NGK Spark Plug) |  | TSE:5334 | unknown | keep_flagged |  |  |
| Maruwa Co |  | TSE:5344 | unknown | keep_flagged |  |  |
| Mico Ceramics |  | KOSDAQ:059090 | unknown | keep_flagged |  |  |
| Ferrotec Holdings |  | TSE:6890 | unknown | not_checked |  |  |
| Enpro Inc (Technetics Semi) |  | NYSE:NPO | unknown | keep_flagged |  |  |
| Morgan Advanced Materials |  | LSE:MGAM | unknown | not_checked |  |  |
| CoorsTek |  | private | unknown | not_checked |  |  |
| CeramTec |  | private | unknown | not_checked |  |  |
| Hanmi Semiconductor |  | KRX:042700 | unknown | not_checked |  |  |
| ASMPT |  | HKEX:0522 | unknown | not_checked |  |  |

### L3 Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders (`bonder-precision-motion-stages`)

- Constraint: Not researched; micron placement depends on it. SEC search found no direct buyer statements.
- Substitution: In-house stage design by the bonder maker (Hanmi, ASMPT, Besi, Shinkawa and Semes are believed to do some of this) (High for large makers; this is the main alternative to buying.); Crossed-roller or ball-screw stages instead of air bearing or linear motor (Cheaper but cannot reach micron-level speed and accuracy for hybrid bonding; usable for coarser TCB axes.)
- Concentration: Unknown; likely fragmented among large bonder makers' in-house designs and a handful of specialist suppliers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tungray Technologies Inc | Singapore/China (Qingdao) | Nasdaq:TRSG | unknown | keep_flagged | Micro-cap, China-based, tiny share of the global market. |  |
| Novanta Inc | US | Nasdaq:NOVT | unknown | not_checked | US specialist in OEM precision components. |  |
| Allient Inc (formerly Allied Motion) | US | Nasdaq:ALNT | unknown | keep | Mid-size US motion maker; semiconductor exposure unverified. |  |
| MKS Instruments (Newport precision motion) | US | Nasdaq:MKSI | unknown | not_checked | Large cap; one line. |  |
| AMETEK Inc | US | NYSE:AME | unknown | keep | Large cap; motion is a small part. |  |
| Hiwin Mikrosystem (Hiwin Technologies group) | Taiwan | TWSE:4576.TW | unknown | not_checked |  |  |
| Yaskawa Electric | Japan | TSE:6506 | unknown | keep_flagged |  |  |
| Renishaw plc | UK | LSE:RSW | unknown | keep_flagged |  |  |
| Aerotech Inc | US | private | unknown | not_checked |  |  |
| THK Co, NSK Ltd, Nikon, Canon, Sanyo Denki, Nidec, Fanuc, Mitsubishi Electric, Mitutoyo, Magnescale (Sony group) and Heidenhain (private, Germany), Physik Instrumente (private, Germany), Sodick |  | unknown | unknown | not_checked |  |  |

### L3 Machine vision, alignment optics and lasers/cameras (`bonder-vision-optics`)

- Constraint: Not researched.
- Substitution: In-house bonder-maker vision modules (e.g. ASMPT AMICRA uses four high-resolution camera systems; Besi quotes 100 nm alignment) (Already common; bonder makers integrate or design their own optics.); Swap among merchant camera and lens vendors (Basler, Teledyne, Japanese lens makers) (Feasible but needs recalibration and requalification per tool.)
- Qualified makers: unknown
- Concentration: Fragmented; not a bottleneck.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Basler AG | Germany | XETRA:BSL | unknown | keep_flagged |  |  |
| Cognex Corporation | US | NASDAQ:CGNX | unknown | keep_flagged |  |  |
| Keyence Corporation | Japan | TSE:6861 | unknown | keep_flagged |  |  |
| Teledyne Technologies (Teledyne DALSA, FLIR) | US | NYSE:TDY | unknown | keep_flagged |  |  |
| Novanta Inc. | US | NASDAQ:NOVT | unknown | keep_flagged |  |  |
| MKS Instruments (Newport/Spectra-Physics optics, lasers) | US | NASDAQ:MKSI | unknown | not_checked |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | not_checked |  |  |
| Hamamatsu Photonics | Japan | TSE:6965 | unknown | not_checked |  |  |
| Omron Corporation | Japan | TSE:6645 | unknown | keep_flagged |  |  |
| Jenoptik AG | Germany | XETRA:JEN | unknown | keep_flagged |  |  |
| Computar (CBC Co.) | Japan | TSE:8147 | unknown | keep_flagged |  |  |
| Tamron | Japan | TSE:7740 | unknown | not_checked |  |  |
| Luster LightTech | China | SSE STAR:688127 | unknown | not_checked |  |  |
| OPT Machine Vision Tech | China | SSE STAR:688686 | unknown | not_checked |  |  |
| Sunny Optical | China | HKEX:2382 | unknown | not_checked |  |  |
| Carl Zeiss / Thorlabs / Edmund Optics / Excelitas / MVTec / IDS |  | private | unknown | not_checked |  |  |
| LightPath Technologies | US | NASDAQ:LPTH | unknown | drop |  |  |

### L3 Calibration wafers, defect standards and reference materials (`cleanroom-test-wafers-reference-standards`)

- Constraint: Not researched
- Substitution: Using production or reclaimed monitor wafers with in-house characterized defects (Partial; fine for relative matching, not for absolute size calibration or tool acceptance.); Alternative standard makers (Thermo Fisher SURF-CAL spheres, Applied Physics, VLSI Standards) (Feasible among the few qualified vendors; tool makers typically specify the reference.)
- Qualified makers: Few (about 4 to 6 commercial standards vendors, hypothesis)
- Concentration: Highly concentrated niche; a handful of vendors, with the NIST traceability chain behind all of them (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TSI Inc. (MSP Semiconductor Metrology) | US | private | unknown | not_checked |  |  |
| Thermo Fisher Scientific (SURF-CAL particle size standards, ex Duke Scientific) | US | NYSE:TMO | unknown | not_checked |  |  |
| VLSI Standards (Tennessee VLSI Standards, Inc.) | US | NASDAQ:KLAC | unknown | not_checked |  |  |
| Applied Physics (appliedphysicsusa.com) | US | private | unknown | not_checked |  |  |
| NIST (reference materials) | US | state_owned | unknown | not_checked |  |  |
| RS Technologies Co., Ltd. | Japan | TSE:3445 | unknown | not_checked |  |  |
| Kinik Company | Taiwan | TWSE:1560 | unknown | not_checked |  |  |
| Phoenix Silicon International | Taiwan | TWSE:8028 | unknown | not_checked |  |  |
| Pure Wafer plc | UK | LSE:PUR | unknown | not_checked |  |  |

### L3 CMP slurries, pads and post-CMP cleaners (`cmp-consumables`)

- Content per parent: Tens of CMP steps per wafer.
- Constraint: Existing node.
- Substitution: None at leading edge.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Entegris (incl. former CMC Materials) | US | NASDAQ:ENTG | unknown | keep | Largest broad-line CMP consumables supplier |  |
| DuPont / Qnity Electronics (CMP pads and slurries, Electronics spin-off) | US | NYSE:Q | unknown | keep |  |  |
| Fujimi Incorporated | Japan | TSE:5384 | unknown | keep_flagged |  |  |
| Resonac Holdings (ex Hitachi Chemical / Showa Denko) | Japan | TSE:4004 | unknown | not_checked |  |  |
| Fujifilm Holdings (Fujifilm Electronic Materials) | Japan | TSE:4901 | unknown | keep_flagged |  |  |
| AGC Inc. | Japan | TSE:5201 | unknown | not_checked |  |  |
| Hubei Dinglong Co. (Anji pads domestic leader) | China | SZSE:300054 | unknown | keep_flagged |  |  |
| Anji Microelectronics (Anji Technology) | China | SSE STAR:688019 | unknown | keep_flagged |  |  |
| Soulbrain Co. | South Korea | KRX:357780 | unknown | keep_flagged |  |  |
| KC Tech | South Korea | KOSDAQ:281820 | unknown | keep_flagged |  |  |
| Merck KGaA (EMD Electronics, Versum legacy) | Germany | XETRA:MRK | unknown | not_checked |  |  |
| Ebara | Japan | TSE:6361 | unknown | not_checked |  |  |
| Nitta DuPont / Fujibo / SKC / Ace Nanochem / Cabot Micro legacy (pad and slurry makers named from knowledge) |  | unknown | unknown | not_checked |  |  |
| Merck KGaA (EMD Electronics, Versum CMP slurries) | Germany | XETRA:MRK | unknown | not_checked |  |  |
| 3M | US | NYSE:MMM | unknown | drop |  |  |

### L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) (`deposition-precursors-targets`)

- Content per parent: Grams per wafer; specifics unknown.
- Constraint: Existing node.
- Substitution: Often none; new metals (Ru, Mo) are being qualified.
- Concentration: Targets highly concentrated: JX Advanced Metals about 64 percent of semiconductor targets in 2023 (Fuji Keizai via web snippet, hypothesis). Precursors fragmented among Merck, Entegris, Air Liquide, Korean/Japanese specialists.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JX Advanced Metals | Japan | TSE:5016 | unknown | not_checked | Leader, about 64 percent of semiconductor targets in 2023 (Fuji Keizai, via web  |  |
| Tosoh Corp | Japan | TSE:4042 | unknown | not_checked |  |  |
| Solstice Advanced Materials (ex-Honeywell Electronic Materials) | US | NYSE/NASDAQ:SOLS | unknown | keep |  |  |
| Materion Corp | US | NYSE:MTRN | unknown | keep |  |  |
| Entegris Inc | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| SCI Engineered Materials | US | OTC:SCIA | unknown | keep_flagged |  |  |
| Linde plc (Praxair Surface Technologies / Advanced Materials) | Ireland/US | NYSE:LIN | unknown | not_checked |  |  |
| Merck KGaA / EMD Electronics (incl. Versum) | Germany | XETRA:MRK | unknown | not_checked |  |  |
| Air Liquide (ALOHA precursors, Schumacher) | France | Euronext Paris:AI | unknown | keep_flagged |  |  |
| ULVAC Inc (Ulvac Materials) | Japan | TSE:6728 | unknown | not_checked |  |  |
| Mitsubishi Materials | Japan | TSE:5711 | unknown | keep_flagged |  |  |
| Kobe Steel (Kobelco Research Institute) | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Ningbo Jiangfeng Electronic Materials | China | SZSE ChiNext:300666 | unknown | keep_flagged |  |  |
| Fujian Acetron New Materials | China | SSE STAR:688456 (unverified) | unknown | keep_flagged |  |  |
| Konfoong Materials International (KFMI) | China/US | private | unknown | not_checked |  |  |
| Plansee Group | Austria | private | unknown | not_checked |  |  |
| DNF Co | Korea | KOSDAQ:092070 | unknown | keep_flagged |  |  |
| Hansol Chemical | Korea | KRX:014680 | unknown | keep_flagged |  |  |
| Wonik Materials | Korea | KOSDAQ:104830 | unknown | keep_flagged |  |  |
| UP Chemical (Yoke Technology) | Korea | KOSDAQ:084850 | unknown | not_checked |  |  |
| Adeka Corp | Japan | TSE:4401 | unknown | keep_flagged |  |  |
| Kanto Denka Kogyo | Japan | TSE:4047 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | not_checked |  |  |
| Jiangsu Nata Opto-electronic Material | China | SZSE ChiNext:300346 | unknown | not_checked |  |  |
| Mitsubishi Chemical Group (Gelest) | Japan | TSE:4188 | unknown | keep_flagged |  |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | not_checked |  |  |
| Soulbrain Co | Korea | KOSDAQ:357780 | unknown | drop |  |  |
| Tanaka Holdings (Tanaka Kikinzoku) | Japan | TSE:5384 | unknown | drop |  |  |

### L3 Deposition, etch, and capacitor-high-aspect-ratio process tools for DRAM (`dram-deposition-etch-equipment`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Oxford Instruments (Plasma Technology) | UK | LSE:OXIG | unknown | not_checked |  |  |
| Samco Inc | Japan | TSE:6387 | unknown | not_checked |  |  |

### L3 Electron-beam columns, multibeam sources and SEM components (`ebeam-columns-electron-sources`)

- Constraint: Only ASML HMI, Hitachi High-Tech, Applied and KLA make in-house columns (hypothesis from competitor lists)
- Substitution: Optical inspection and scatterometry (OCD) from KLA, Nova, Onto and Camtek (Partial. Optical handles most layers, but it cannot resolve the smallest defects or buried voids. Shrinking features make it harder.); Ion-beam, X-ray (XRF/XRR) and AFM metrology (Park Systems) (Niche and complementary, not a replacement.); Voltage-contrast electrical test and inline parametric test (Partial. Slower feedback and no defect location.)
- Qualified makers: Not found. Production CD-SEM has essentially one source (Hitachi High-Tech, at about 70%), with Applied Materials and others behind it. E-beam inspection has ASML HMI as the leader, with KLA and Applied as other sources.
- Concentration: Very high. Hitachi High-Tech holds about 70% of CD-SEM (company statement, hypothesis). ASML HMI leads e-beam inspection and says it has the only multibeam inspection system in production. The other column makers (Thermo Fisher, Zeiss, Tescan, JEOL) mostly serve labs, not fabs.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASML (HMI, Hermes Microvision, Taiwan and Veldhoven) | Netherlands / Taiwan | Nasdaq / Euronext Amsterdam:ASML | unknown | keep | Leader in e-beam inspection and the only maker of production multibeam inspectio |  |
| Hitachi High-Tech Corporation | Japan | TSE:6501 | unknown | keep | About 70% share of CD-SEM (company statement), the leader |  |
| Applied Materials | United States | Nasdaq:AMAT | unknown | keep | Number 2 or 3 in e-beam review and CD-SEM (hypothesis) |  |
| KLA Corporation | United States | Nasdaq:KLAC | unknown | keep_flagged | Focuses on optical inspection and does e-beam as a smaller line (hypothesis from |  |
| JEOL Ltd. | Japan | TSE:6951 | unknown | keep_flagged | Strong in research microscopes; minor in inline fab metrology (hypothesis) |  |
| Thermo Fisher Scientific (FEI) | United States / Czech Republic | NYSE:TMO | unknown | keep_flagged | Large share of the electron-microscope column market (hypothesis) |  |
| Carl Zeiss (private foundation-owned, Germany) | Germany | private | unknown | not_checked | Niche player in semiconductor labs and failure analysis (hypothesis) |  |
| Tescan (private, Czech Republic) | Czech Republic | private | unknown | not_checked | Niche in labs (hypothesis from own knowledge) |  |
| Denka Co., Ltd. | Japan | TSE:4061 | unknown | keep_flagged | One of a handful of emitter suppliers (hypothesis) |  |
| IMS Nanofabrication (Intel majority-owned, Bain Capital minority; Austria) | Austria | private | unknown | not_checked | Leader in multibeam mask writers (hypothesis from own knowledge) |  |
| NuFlare Technology (Toshiba group) | Japan | subsidiary | unknown | keep_flagged | Co-leader with IMS in e-beam mask writers (hypothesis) |  |
| Raith GmbH (private, Germany) | Germany | private | unknown | not_checked | Niche in research (hypothesis) |  |

### L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases (`electronic-specialty-gases`)

- Content per parent: Hundreds of cubic metres of gases per wafer fab hour; helium per tool is unknown.
- Constraint: Hydrogen and high-purity gases are used in EUV tools; no shortage evidence found here.
- Substitution: Hydrogen can replace helium in some cooling steps; neon is hard to replace in excimer lasers (hypothesis); recycling and recovery systems cut helium use.
- Qualified makers: Unknown; at least 5 industrial-gas majors plus roughly 10 NF3/WF6 specialists (hypothesis)
- Concentration: NF3 and WF6: roughly a dozen producers, shifting from Japan to China and Korea. Neon and helium: supply is concentrated in industrial-gas majors (Linde, Air Liquide, Air Products, Nippon Sanso) buying crude by-product streams from a few sources. Unquantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Linde plc |  | NASDAQ/NYSE:LIN | unknown | not_checked |  |  |
| Air Products and Chemicals |  | NYSE:APD | unknown | keep_flagged |  |  |
| Air Liquide (incl. Air Liquide Electronics/Voltaix) |  | Euronext Paris:AI | unknown | not_checked |  |  |
| Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) |  | TSE:4091 | unknown | not_checked |  |  |
| Element Solutions Inc (EFC Gases and Advanced Materials) |  | NYSE:ESI | unknown | keep |  |  |
| CSSC Special Gases (China Shipbuilding Special Gases; Peric) |  | Shanghai STAR:688146 | unknown | keep_flagged |  |  |
| Haohua Technology (Sinochem/ChemChina group, Chenguang Research Institute) |  | Shanghai:600378 | unknown | keep_flagged |  |  |
| Nanda Optoelectronic (Nata Opto-electronic, 南大光电) |  | SZSE:300346 | unknown | not_checked |  |  |
| Hua Te Gas (华特气体) |  | Shanghai STAR:688268 | unknown | keep_flagged |  |  |
| Jinhong Gas (金宏气体) |  | Shanghai STAR:688106 | unknown | keep_flagged |  |  |
| Kemei Gas (凯美特气) |  | Shenzhen:002549 | unknown | keep_flagged |  |  |
| Qiaoyuan Gas (侨源股份) |  | Shanghai:301286 | unknown | keep_flagged |  |  |
| SK Specialty (formerly SK Materials; owned by SK Inc, sold to private equity) |  | private | unknown | not_checked |  |  |
| Hyosung Chemical (NF3 business, Hyosung Group) |  | KRX:298000 | unknown | keep_flagged |  |  |
| Kanto Denka Kogyo |  | TSE:4047 | unknown | keep_flagged |  |  |
| Central Glass |  | TSE:4044 | unknown | keep_flagged |  |  |
| Resonac Holdings (WF6, specialty gases, ammonia) |  | TSE:4004 | unknown | not_checked |  |  |
| Mitsui Chemicals (NF3 via Shimonoseki Mitsui Chemicals) |  | TSE:4183 | unknown | not_checked |  |  |
| Merck KGaA (EMD Electronics, formerly Versum Materials) |  | XETRA:MRK | unknown | not_checked |  |  |
| Shandong FeiYuan (NF3, China) |  | unknown | unknown | not_checked |  |  |
| Messer, Iwatani, Air Water, Foosung, Soulbrain, Wonik Materials, Daikin (fluorine gases), SIAD, Gulf Cryo |  | unknown | unknown | not_checked |  |  |

### L3 Actinic EUV mask-blank and mask inspection tools (`euv-actinic-inspection`)

- Constraint: Lasertec is reported as the only commercial maker, though one source disputes this.
- Substitution: Deep-UV (193-266 nm) blank inspection (KLA, Lasertec MAGICS) plus wafer printing checks and e-beam (Partial: misses some buried phase defects; actinic remains the de facto qualifier); Zeiss AIMS EUV aerial-image review of suspect sites (Complement for reviewing, not full-mask inspection)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lasertec Corporation | Japan | TSE:6920 | unknown | keep | Only confirmed commercial maker |  |
| Carl Zeiss SMT (AIMS EUV) |  | private | unknown | not_checked |  |  |
| KLA Corporation |  | NASDAQ:KLAC | unknown | drop |  |  |

### L3 EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector (`euv-light-source`)

- Content per parent: 1 source per scanner.
- Constraint: Two companies, one inside ASML. Source and collector lifetimes (cleaning, replacement) drive uptime. Tin, hydrogen and specialized gases are consumed continuously.
- Substitution: None in volume. Alternative light sources (free-electron laser) are research projects (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASML Holding (Cymer Light Sources, San Diego) | Netherlands / US | Euronext Amsterdam / NASDAQ:ASML | unknown | keep | Sole producer |  |
| TRUMPF (TRUMPF Lasersystems for Semiconductor Manufacturing) | Germany | private | unknown | not_checked | Sole known supplier of EUV drive laser |  |
| Cymer (ASML Holding) | United States | Euronext Amsterdam / Nasdaq:ASML | unknown | not_checked |  |  |
| ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning | Netherlands / US | Euronext Amsterdam / Nasdaq:ASML | unknown | not_checked |  |  |
| Carl Zeiss SMT (collector mirror, believed) | Germany | subsidiary | unknown | drop | Believed sole collector maker |  |
| Gigaphoton (Komatsu subsidiary) | Japan | subsidiary | unknown | drop | Potential alternative source |  |
| Coherent Corp. | US | NYSE:COHR | unknown | drop | Possible CO2 optics supplier |  |

### L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles (`euv-mask-blanks-pellicles`)

- Content per parent: Each mask set for a leading chip uses a few dozen EUV masks; each needs 1 blank. Blank counts unknown.
- Constraint: Blank makers are Hoya, AGC and S&S Optica (hypothesis); the multilayer coating tool is the Veeco IBD ('ion beam deposition systems used in the production of EUV mask blanks'). Zero-defect blanks have low yield. Pellicles are made by ASML licensees such as Mitsui Chemicals and Imec spinouts (hypothesis).
- Substitution: None for EUV. Pellicle-less operation is used on some layers at the cost of yield.
- Qualified makers: Qualified EUV blank vendors: 2 dominant (Hoya, AGC) plus a small third (S&S Tech, unverified); EUV pellicle: ASML/Mitsui, with others in development.
- Concentration: Reported top-2 (Hoya, AGC) share about 93 percent of EUV blanks, unverified industry-report figure; inspection concentrated in Lasertec; IBD deposition concentrated in Veeco.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| HOYA Corporation | Japan | TSE:7741 | unknown | keep_flagged | One of two dominant EUV blank makers; new Singapore plant planned |  |
| AGC Inc. | Japan | TSE:5201 | unknown | keep_flagged | Second dominant EUV blank maker |  |
| S&S Tech | South Korea | KOSDAQ:101490 | unknown | keep_flagged | Small third blank maker (about 85% top-3 share claim) |  |
| Mitsui Chemicals | Japan | TSE:4183 | unknown | keep_flagged | Emerging pellicle volume maker |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged | Possible additional blank maker, not verified for EUV |  |
| Veeco Instruments | United States | Nasdaq:VECO | unknown | keep | Equipment maker, not blank maker; pending merger with Axcelis (8-K Oct 2025) |  |
| Lasertec | Japan | TSE:6920 | unknown | keep_flagged | Dominant inspection supplier; FY June 2026 orders 237.5bn yen, sales 230.5bn yen |  |
| Corning | United States | NYSE:GLW | unknown | keep_flagged | Large cap, one line |  |
| FST | South Korea | KOSDAQ:036810 | unknown | keep_flagged | Korean pellicle maker, unverified here |  |
| Canatu | Finland | private | unknown | not_checked | Private CNT membrane developer |  |
| ASML Holding | Netherlands | Nasdaq/Euronext:ASML | unknown | drop | Large cap, one line |  |

### L3 EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates (`euv-optics-zeiss`)

- Content per parent: Each EUV scanner needs one complete optical set (low-NA: illuminator plus 6-mirror projection optics plus collector; High-NA: larger, anamorphic optics); one Zeiss optics set per scanner.
- Constraint: Single source: Carl Zeiss SMT (private, Oberkochen), which says it supplies all of ASML's EUV optics. Zeiss builds on glass blanks from Corning (ULE) and Schott (Zerodur) (hypothesis). Polishing, coating and metrology tools are custom and few.
- Substitution: None.
- Qualified makers: 1 (Carl Zeiss SMT is the sole qualified EUV optics maker for ASML)
- Concentration: Single source: ASML's 20-F states Carl Zeiss SMT is its sole supplier of lenses, mirrors, illuminators and collectors.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Carl Zeiss SMT GmbH (Carl Zeiss AG) | Germany | private | unknown | not_checked | Sole supplier of ASML EUV optics | supply_agreement ASML Netherlands B.V. |
| Corning Incorporated |  | NYSE:GLW | unknown | keep_flagged |  |  |
| SCHOTT AG | Germany | private | unknown | not_checked |  |  |
| Veeco Instruments |  | Nasdaq:VECO | unknown | drop |  |  |

### L3 EUV and ArF photoresists and high-purity process chemicals (`euv-photoresist-chemicals`)

- Content per parent: 1 resist coat per lithography layer; a few litres per thousand wafers (hypothesis); dozens of litres of wet chemicals per wafer.
- Constraint: Japan dominates resists: JSR (JIC-owned), Tokyo Ohka Kogyo, Shin-Etsu Chemical, Sumitomo Chemical and Fujifilm; Korean Dongjin Semichem and others are second tier. Supply is concentrated, and Japan's 2019 export restrictions on Korea showed how a resist can become a political lever (hypothesis). High-purity chemicals rely on fluorine and hydrofluoric acid. Photoresist qualification takes 1-2 years per layer.
- Substitution: Little. A fab can double-source a mature ArF resist but EUV resists are tuned to the scanner and the process (hypothesis). Metal-oxide and dry resists (Lam, Inpria/JSR) are new options.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| JSR Corporation (Inpria subsidiary) | Japan | private | unknown | not_checked |  |  |
| Tokyo Ohka Kogyo (TOK) | Japan | TSE:4186 | unknown | keep |  |  |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Sumitomo Chemical | Japan | TSE:4005 | unknown | keep_flagged |  |  |
| Fujifilm Electronic Materials | Japan | subsidiary | unknown | keep |  |  |
| DuPont (Rohm and Haas Electronic Materials) | US | NYSE:DD | unknown | keep |  |  |
| Merck KGaA / EMD Electronics (AZ Electronic Materials) | Germany | XETRA:MRK | unknown | keep_flagged |  |  |
| Dongjin Semichem | South Korea | KRX:005290 | unknown | keep_flagged |  |  |
| Nanda Optoelectronic (南大光电) | China | SZSE:300346 | unknown | keep_flagged |  |  |
| Tongcheng New Materials / Kempur (彤程新材) | China | SSE:603650 | unknown | keep_flagged |  |  |
| Jingrui Electronic Materials (晶瑞电材) | China | SZSE:300655 | unknown | keep_flagged |  |  |
| Entegris | US | NASDAQ:ENTG | unknown | drop |  |  |

### L3 FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI (`fc-bga-substrate-equipment`)

- Constraint: Lead times reportedly rose from about 6 to about 30 months (ETNews via TrendForce, Nov 2026).
- Substitution: Buy more substrates from existing idle or older lines, or use second-hand tools (Low-moderate: fine-line ABF needs current-generation tools; older lines are not capable of large AI substrates.); Glass-core or panel-level substrates and silicon/organic interposer alternatives (Not near-term; they need their own new equipment (laser-induced etch, panel plating) and are 2028+ ramps.); Chinese domestic tool makers (Han's Laser, domestic DI and plating suppliers) (Partial for mid-end; unproven at AI-grade fine line. Not verified.)
- Qualified makers: unknown
- Concentration: Few makers per tool type; Japanese motion-component supply reportedly the common bottleneck (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| KLA Corporation (Orbotech) | US/Israel | Nasdaq:KLAC | unknown | keep |  |  |
| MKS Inc (Atotech) | US/Germany | Nasdaq:MKSI | unknown | keep_flagged |  |  |
| SCHMID Group N.V. | Germany | Nasdaq:SHMD | unknown | keep |  |  |
| Nova Ltd. | Israel | Nasdaq:NVMI | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503 | unknown | keep_flagged |  |  |
| Ushio Inc | Japan | TSE:6925 | unknown | keep_flagged |  |  |
| Meiki Co., Ltd. | Japan | unknown | unknown | not_checked |  |  |
| Screen Holdings; Camtek; C. Uyemura; Han's Laser; Utechzone |  | unknown | unknown | not_checked |  |  |
| Via Mechanics | Japan | TSE:6590 | unknown | drop |  |  |

### L3 Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology (`hybrid-bond-prep-cmp-plasma`)

- Constraint: Hybrid bonding needs atomically flat Cu/oxide; Entegris and Camtek/Nova cite hybrid bonding CMP and metrology growth in 2026 filings.
- Substitution: Thermo-compression bonding with micro-bumps (TCB) instead of hybrid bonding, which removes the need for atomic-flat CMP surfaces (Fully used today for HBM up to 16-high; hybrid bonding is expected only from HBM4E/HBM5 or for 3D logic, so TCB is a real alternative while stacks fit within height limits.); Direct bonding without CMP (Not feasible; flatness from CMP is a hard physical requirement.)
- Qualified makers: Unknown. Entegris cites 55+ advanced-packaging engagements and process-of-record wins; SK hynix reportedly bought Applied CMP and plasma tools for hybrid bonding.
- Concentration: CMP tools: Applied Materials and Ebara dominate, Hwatsing rising in China. Copper CMP slurry: Fujifilm claims top share, with Entegris, Resonac, Merck and Anji next. Metrology: KLA, Camtek, Nova, Onto, Park Systems. All shares unquantified here.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Materials | US | NASDAQ:AMAT | unknown | keep | CMP and plasma leader in the US; large cap |  |
| Entegris | US | NASDAQ:ENTG | unknown | keep |  |  |
| Camtek | Israel | NASDAQ and TASE:CAMT | unknown | keep_flagged |  |  |
| Nova | Israel | NASDAQ:NVMI | unknown | keep_flagged |  |  |
| Onto Innovation | US | NYSE:ONTO | unknown | keep_flagged |  |  |
| ACM Research | US/China | NASDAQ:ACMR | unknown | keep |  |  |
| Amtech Systems | US | NASDAQ:ASYS | unknown | keep_flagged |  |  |
| Fujifilm Holdings (Fujifilm Electronic Materials) | Japan | TSE:4901 | unknown | keep_flagged |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| Fujimi Incorporated | Japan | TSE:5384 | unknown | keep_flagged |  |  |
| Merck KGaA (EMD Electronics, Versum CMP slurries) | Germany | XETRA:MRK | unknown | keep_flagged |  |  |
| DuPont / Qnity Electronics (CMP pads and slurries) | US | NYSE:DD | unknown | keep_flagged |  |  |
| Park Systems | South Korea | KOSDAQ:140860 | unknown | keep_flagged |  |  |
| Hwatsing Technology (Huahai Qingke) | China | SSE STAR:688120 | unknown | keep_flagged |  |  |
| Hubei Dinglong | China | SZSE:300054 | unknown | keep_flagged |  |  |
| Anji Microelectronics | China | SSE STAR:688019 | unknown | keep_flagged |  |  |
| SUSS MicroTec | Germany | XETRA:SMHN | unknown | keep_flagged |  |  |
| EV Group |  | private | unknown | not_checked |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | keep_flagged |  |  |
| KLA Corporation | US | NASDAQ:KLAC | unknown | keep_flagged |  |  |
| Kulicke & Soffa | Singapore/US | NASDAQ:KLIC | unknown | drop |  |  |

### L3 Precision DUV/UV optics, lasers and light sources for inspection tools (`inspection-optical-subsystems`)

- Constraint: Nova and Onto cite limited and sometimes sole-source suppliers; specific part not named in the filings I read
- Substitution: Solid-state or fibre-based DUV sources in place of excimer lasers or lamps (Emerging; a Chinese Academy of Sciences solid-state 193 nm source reported only 70 mW at 6 kHz, and a 199 nm fibre source for mask inspection 50 mW; lab-stage, not drop-in replacements); Electron-beam inspection (no UV optics) for some defect classes (Used where optical resolution runs out, but far slower, so it complements rather than replaces optical inspection)
- Qualified makers: unknown
- Concentration: Believed concentrated in a handful of laser and optics suppliers, but not verified with primary sources.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. | US | NYSE:COHR | unknown | keep | One of the main merchant suppliers of 266 nm and 193 nm inspection lasers (hypot |  |
| MKS Instruments (Spectra-Physics / Newport) | US | Nasdaq:MKSI | unknown | keep_flagged | Plausible UV laser and optics supplier to inspection toolmakers |  |
| Hamamatsu Photonics | Japan | TSE:6965.T | unknown | keep_flagged | Named as known maker in node input; not verified |  |
| Ushio Inc. | Japan | TSE:6925.T | unknown | keep_flagged | Plausible DUV lamp supplier |  |
| Fujian Castech Crystals | China | SZSE:002222.SZ | unknown | keep_flagged | Crystal input to UV lasers |  |
| Carl Zeiss (Zeiss SMT / Semiconductor Manufacturing Technology) | Germany | private | unknown | not_checked | Not verified for inspection optics specifically |  |
| Nikon Corp. | Japan | TSE:7731.T | unknown | drop | Unverified |  |

### L3 High-speed TDI/CMOS image sensors and GPU compute for defect classification (`inspection-sensors-compute`)

- Constraint: No source found; hypothesis only
- Substitution: Digital TDI built from multi-line CMOS sensors with FPGA accumulation (Feasible and cheaper but lower sensitivity/noise performance than true TDI; used in less demanding inspection); Photomultiplier tubes / point detectors in laser-scanning dark-field tools (Hamamatsu) (Already used in some wafer inspection architectures); FPGA or ASIC image processing instead of GPUs (Feasible; GPU use is a convenience, not a necessity)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hamamatsu Photonics | Japan | TSE:6965 | unknown | not_checked |  |  |
| Teledyne Technologies (Teledyne DALSA / Teledyne e2v) | US/Canada/UK/France | NYSE:TDY | unknown | keep_flagged |  |  |
| Basler AG | Germany | Xetra:BSL | unknown | keep_flagged |  |  |
| Tucsen Photonics | China | private | unknown | not_checked |  |  |
| Vieworks | South Korea | KOSDAQ:100120 | unknown | keep_flagged |  |  |
| NVIDIA | US | Nasdaq:NVDA | unknown | not_checked |  |  |
| Gpixel | China | private | unknown | not_checked |  |  |
| Tower Semiconductor | Israel | Nasdaq/TASE:TSEM | unknown | not_checked |  |  |

### L3 Ion beam deposition tools for multilayer mirror coating on blanks (`ion-beam-deposition-tools`)

- Constraint: Veeco says it is key to EUV blank multilayer deposition and demand is rising.
- Substitution: Magnetron/DC sputtering with defect reduction, or custom in-house IBD (Not verified; IBD described as process tool of record in web snippets (hypothesis))
- Qualified makers: 1 (Veeco) confirmed
- Concentration: Near-sole supplier (Veeco) for EUV blank IBD per own filing; Zeiss in-house

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Veeco Instruments Inc. | US | Nasdaq:VECO | unknown | keep | Main toolmaker for EUV blank IBD per own filing |  |
| Carl Zeiss SMT (in-house IBF/coating) | Germany | private | unknown | not_checked |  |  |
| Oxford Instruments (IonFab IBD) | UK | LSE:OXIG | unknown | drop |  |  |

### L3 Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn (`low-cte-glass-cloth`)

- Content per parent: Glass cloth is the core of each substrate; weight per substrate unknown.
- Constraint: Nittobo (Japan, Fukushima) is about 90% of T-glass supply (hypothesis), with most 2025-26 output allocated. Expansion by Nittobo to nearly double electronic-materials sales by March 2028 and Nanya to weave about 20% of Nittobo's cloth by 2027 (hypothesis). New glass furnaces and loom lines take years.
- Substitution: Taiwan Glass, Chinese makers (Grace Fabric, Honghe, Sinoma), Asahi Kasei and Unitika make lower-grade or emerging low-CTE cloth. Substitute designs: reduce glass content or switch to glass-core substrates (not ready).
- Qualified makers: One dominant qualified maker (Nittobo and captive weavers); one to three challengers in qualification.
- Concentration: Nittobo about 90% of T-glass supply (press, hypothesis); Taiwan Glass the main reported challenger.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nitto Boseki Co., Ltd. (Nittobo) | Japan | TSE:3110 | unknown | keep_flagged | Dominant, near-monopoly in T-glass |  |
| Fulong Glass Fiber (福隆玻纖), Chiayi, Taiwan | Taiwan | subsidiary | unknown | keep_flagged |  |  |
| Chien Jung / Jian Rong (建榮, Baotek) | Taiwan | TPEx:5340 | unknown | keep_flagged | Captive weaver for Nittobo |  |
| Nan Ya Plastics | Taiwan | TWSE:1303 | unknown | keep_flagged |  |  |
| Taiwan Glass Industry Corp. | Taiwan | TWSE:1802 | unknown | keep_flagged | Most advanced challenger; qualification unconfirmed (press says Ibiden/Resonac p |  |
| Fulltech Fiber Glass (富喬 / Fu Chiao) | Taiwan | TWSE:1815 | unknown | keep_flagged |  |  |
| Asahi Kasei (Asahi-Schwebel) | Japan | TSE:3407 | unknown | keep_flagged |  |  |
| Unitika | Japan | TSE:3103 | unknown | keep_flagged |  |  |
| Chinese weavers (e.g. Honghe/Grace Fabric, China Jushi, Sinoma Science & Technology/Taishan Fiberglass) | China | unknown | unknown | not_checked |  |  |

### L3 i-line/KrF steppers and scanners with large-field stitching for interposer wiring (`mature-node-litho-steppers`)

- Constraint: Few makers; no shortage evidence found (hypothesis).
- Substitution: Dedicated large-field packaging steppers such as Canon FPA-5520iV HR/large-field option, or ASML XT:260 scanner (launched Oct 2025, up to 270 wafers per hour per ASML) (These are the main tools themselves; the XT:260 is a new competitor to Canon.); Laser direct imaging or maskless lithography (Orbotech/KLA, Ushio, Adtec, SCREEN) for coarser layers (Works for substrates and panel-level wiring; not yet fine enough for most interposer layers.); Reusing older DUV or leading-edge scanners (ASML, Nikon) with stitching (Technically possible but wasteful; costs far more per layer than i-line.)
- Qualified makers: Unknown
- Concentration: Very concentrated: Canon, Nikon and ASML for packaging steppers (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Canon Inc. | Japan | TSE (also NYSE ADR: CAJ):7751 | unknown | keep_flagged | Leading supplier of i-line packaging steppers (hypothesis) |  |
| Nikon Corporation | Japan | TSE:7731 | unknown | keep_flagged |  |  |
| ASML Holding N.V. | Netherlands | Euronext Amsterdam / NASDAQ:ASML | unknown | keep_flagged |  |  |
| Shanghai Micro Electronics Equipment (SMEE) | China | private | unknown | not_checked |  |  |
| Ultratech (JetStep packaging steppers) | US | subsidiary | unknown | not_checked |  |  |
| Ushio Inc. / Orbotech (KLA) / Adtec (maskless direct imaging) | Japan / Israel-US | public | unknown | not_checked |  |  |
| SUSS MicroTec SE | Germany | XETRA:SMHN | unknown | drop |  |  |

### L3 Polyimide/PBO and low-k dielectric films for RDL (`rdl-dielectrics-polyimide`)

- Constraint: Own knowledge, hypothesis.
- Substitution: Epoxy/ABF-type build-up films, polymer-free inorganic (oxide/nitride) dielectrics in silicon RDL, low-k oxide in damascene interposer BEOL (Partial: damascene oxide used for the finest interposer layers already; polymer needed for thick stress-buffer layers. Glass-core and hybrid bonding change but do not remove demand.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toray Industries (Photoneece PSPI) |  | TSE:3402 | unknown | not_checked |  |  |
| Fujifilm Holdings (Fujifilm Electronic Materials, ZEMATES line) |  | TSE:4901 | unknown | not_checked |  |  |
| Asahi Kasei (PIMEL) |  | TSE:3407 | unknown | not_checked |  |  |
| Sumitomo Bakelite (Sumiresin Excel CRC PBO) |  | TSE:4203 | unknown | not_checked |  |  |
| HD MicroSystems |  | private | unknown | not_checked |  |  |
| Qnity Electronics (DuPont electronics spin-off) |  | NYSE:Q | unknown | not_checked |  |  |
| Eternal Materials |  | TWSE:1717 | unknown | keep_flagged |  |  |
| Daxin Materials |  | TWSE:5234 | unknown | keep_flagged |  |  |
| Ube Corporation |  | TSE:4208 | unknown | keep_flagged |  |  |
| Jingrui Electronic Materials (Beijing Kempur/Kehua) |  | SZSE:300655 | unknown | keep_flagged |  |  |
| Kolon Industries |  | KRX:120110 | unknown | drop |  |  |

### L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles) (`silicon-wafers-300mm`)

- Content per parent: 1 wafer yields roughly 60 large GPU dies at best; DRAM wafers yield many HBM dies. Number of wafers per accelerator is small (about 0.02-0.1 logic wafers plus DRAM wafers, hypothesis).
- Constraint: Five makers hold about 90% of the world's supply: Shin-Etsu Handotai, SUMCO, GlobalWafers, Siltronic, SK Siltron (hypothesis). Wafer shipments were up 13.4% y/y in Q3 2026; SUMCO said it cannot fill requested 300 mm volumes. Pricing under long-term contracts has not risen quickly (SUMCO forecasts an operating loss). New crystal-growth capacity takes 2-3 years.
- Substitution: None; fabs qualify several suppliers at once. Chinese makers (NSIG, Zhonghuan, Xi'an Eswin) are rising for mature nodes.
- Qualified makers: Five suppliers qualified for leading-edge 300 mm (Shin-Etsu, SUMCO, GlobalWafers, Siltronic, SK Siltron); hypothesis
- Concentration: Top five wafer makers about 90% of 300 mm supply; high-purity quartz concentrated in Spruce Pine, NC (hypothesis, own knowledge)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shin-Etsu Chemical (Shin-Etsu Handotai) | Japan | TSE:4063 | unknown | keep | Global leader, about 30% share (hypothesis) |  |
| SUMCO Corporation | Japan | TSE:3436 | unknown | keep | Number 2, pure play, about 25% share (hypothesis) |  |
| GlobalWafers Co., Ltd. | Taiwan | TPEx:6488 | unknown | keep | Number 3, about 15% (hypothesis) |  |
| Siltronic AG | Germany | XETRA:WAF | unknown | keep_flagged | Number 4, about 12% (hypothesis) |  |
| SK Siltron | South Korea | subsidiary | unknown | keep_flagged | Number 5, about 10% (hypothesis) |  |
| Wacker Chemie | Germany | XETRA:WCH | unknown | keep_flagged | Top-2 non-China electronic polysilicon |  |
| Hemlock Semiconductor (Corning) | United States | subsidiary | unknown | keep | Largest US electronic polysilicon source |  |
| Tokuyama Corporation | Japan | TSE:4043 | unknown | keep_flagged | Top-3 electronic polysilicon |  |
| OCI Holdings | South Korea / Malaysia | KRX:010060 | unknown | keep_flagged | Non-China polysilicon |  |
| Ferrotec Holdings | Japan/China | TSE:6890 | unknown | keep_flagged | Crucible and Chinese 300 mm wafer entrant |  |
| Heraeus Covantics / Heraeus Quarzglas | Germany | private | unknown | not_checked | Major crucible supplier |  |
| Momentive Technologies | United States/Japan | private | unknown | not_checked | Major crucible supplier |  |
| Chinese 300 mm entrants (NSIG / National Silicon Industry Group, Zhonghuan Advanced, Gritek, Zing Semiconductor) | China | public | unknown | not_checked | Growing; not qualified for leading-edge AI parts |  |

### L3 Copper foil, plating chemistry and drill/laser consumables (`substrate-copper-foil-chemicals`)

- Constraint: Not checked
- Substitution: Resin-coated copper foil / alternative laminates (Partial; used in some build-up designs but still needs copper foil); Semi-additive process (thin seed plating) replacing thick foil on build-up layers (Already standard for fine-line ABF layers; reduces foil use but increases plating-chemistry use); Glass-core substrates with sputtered seed layers (Emerging; shifts demand from foil to sputtering targets and plating chemistry)
- Concentration: Hypothesis: carrier-supported ultra-thin foil concentrated in Japanese makers (Mitsui Kinzoku, JX); HVLP also in Taiwan (Chang Chun, Nan Ya).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mitsui Mining & Smelting (Mitsui Kinzoku) | Japan | TSE:5706 | unknown | not_checked | Leading supplier of carrier-supported ultra-thin foil (hypothesis) |  |
| JX Advanced Metals | Japan | TSE:5016 | unknown | not_checked |  |  |
| Furukawa Electric (Furukawa Circuit Foil) | Japan | TSE:5801 | unknown | not_checked |  |  |
| Nan Ya Plastics (Nan Ya copper foil) | Taiwan | TWSE:1303 | unknown | not_checked |  |  |
| Chang Chun Group (Chang Chun Petrochemical) | Taiwan | TWSE:1301/1304 family (Chang Chun Petrochemical 1301 is Formosa-linked; Chang Chun Plastics 1301 uncertain) | unknown | keep_flagged | Exact listed entity and ticker not confirmed; verify (Chang Chun Petrochemical i |  |
| Co-Tech Development (Taiwan Copper Foil) | Taiwan | TPEx:8358 | unknown | keep_flagged |  |  |
| SK Nexilis (SKC) | South Korea | subsidiary | unknown | keep_flagged |  |  |
| Doosan Corporation Electro-Materials | South Korea | KRX:000150 | unknown | not_checked |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | not_checked |  |  |
| MKS Inc (Atotech) | USA/Germany | Nasdaq:MKSI | unknown | not_checked |  |  |
| C. Uyemura & Co | Japan | TSE:4966 | unknown | not_checked |  |  |
| Element Solutions (MacDermid Alpha) | USA | NYSE:ESI | unknown | keep |  |  |
| Mitsubishi Gas Chemical | Japan | TSE:4182 | unknown | keep_flagged |  |  |
| DuPont / Qnity Electronics | USA | NYSE:Q | unknown | not_checked |  |  |

### L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D (`underfill-mold-compounds`)

- Content per parent: Thin polymer layers between each of 8-16 dies per HBM stack; mass per package unknown.
- Constraint: Materials need very low warpage and high thermal conductivity, are qualified for years with each memory maker. Few suppliers; Namics, Resonac, Nagase, Sumitomo Bakelite and Henkel (hypothesis).
- Substitution: Hybrid bonding removes the need for underfill between layers, so it could shrink this market later.
- Qualified makers: unknown
- Concentration: Believed concentrated in a handful of Japanese formulators, but unverified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Namics Corporation | Japan | TSE:4971 | unknown | keep_flagged | leading underfill specialist (hypothesis) |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| Sumitomo Bakelite | Japan | TSE:4203 | unknown | keep_flagged |  |  |
| Henkel (Loctite) | Germany | XETRA:HEN3 | unknown | keep_flagged |  |  |
| Samsung SDI / Hanwha / Dongjin / Korean EMC makers | South Korea | unknown | unknown | not_checked |  |  |
| Nagase & Co (Nagase ChemteX) | Japan | TSE:8012 | unknown | drop |  |  |
| Chang Wah Electromaterials (CWE) | Taiwan | TWSE:unknown | unknown | drop |  |  |

### L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM (`wafer-thinning-grinding-dicing`)

- Content per parent: About 8-16 thinned wafers per stack-set; one grinding and one dicing pass per wafer.
- Constraint: Disco is the dominant maker of grinders, dicers and laser dicers (hypothesis); Lam (SABRE plating, Syndion TSV etch), TEL, AMAT supply the TSV tools; EVG, SUSS, TEL supply temporary bonders. Capacity tightens with HBM growth.
- Substitution: None quickly; each customer qualifies specific tool sets.
- Qualified makers: Unknown; SK hynix, Samsung and Micron each qualify their own grinder/debond tool sets, three buyers.
- Concentration: Grinders and dicers believed highly concentrated in Disco (hypothesis); temporary bonding concentrated in EVG and SUSS; TSV etch/fill spread across large toolmakers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Disco Corporation | Japan | TSE:6146 | unknown | keep_flagged | Believed dominant (my knowledge: majority share of grinders/dicers) |  |
| Tokyo Seimitsu (Accretech) | Japan | TSE:7729 | unknown | keep_flagged |  |  |
| EV Group (EVG) | Austria | private | unknown | not_checked | Leading in temporary bonding since 2001 |  |
| SUSS MicroTec SE | Germany | XETRA:SMHN | unknown | keep_flagged |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | keep_flagged |  |  |
| Lam Research | US | NASDAQ:LRCX | unknown | keep_flagged |  |  |
| Applied Materials | US | NASDAQ:AMAT | unknown | keep_flagged |  |  |
| ACM Research | US/China | NASDAQ:ACMR | unknown | keep |  |  |
| Veeco Instruments | US | NASDAQ:VECO | unknown | keep |  |  |
| AMEC (Advanced Micro-Fabrication Equipment) | China | SSE STAR:688012 | unknown | keep_flagged |  |  |
| Naura Technology | China | SZSE:002371 | unknown | keep_flagged |  |  |
| Plasma-Therm | US | private | unknown | not_checked |  |  |
| Amkor / Akoustis GDSI | US | NASDAQ:AMKR | unknown | keep_flagged |  |  |
| Okamoto Machine Tool Works | Japan | TSE:6125 | unknown | drop |  |  |

### L3 Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) (`wfe-ceramic-quartz-parts`)

- Constraint: Hypothesis: few qualified suppliers (NGK, Kyocera, Ferrotec, CoorsTek, Shinko, Heraeus, Tosoh) and parts are consumables that rise with wafer starts.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tocalo Co., Ltd. | Japan | TSE:3433 | unknown | not_checked |  |  |

### L4 Precision roll-to-roll coating, drying and lamination lines for dry film (`abf-coating-lamination-equipment`)

- Constraint: New plant needs clean-room coating lines; plant lead time 5-6 years reported; line builders not identified.
- Substitution: Other coating methods (comma coater vs slot die) or lines from non-Japanese builders such as Coatema or Polytype (Feasible technically but needs re-tuning and customer requalification; no sign of constraint on the tool itself (hypothesis))
- Qualified makers: unknown
- Concentration: Unknown; likely a few Japanese builders (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hirano Tecseed Co., Ltd. | Japan | TSE:6245 | unknown | keep_flagged |  |  |
| Chugai Ro Co., Ltd. | Japan | TSE:1964 | unknown | not_checked |  |  |
| Toray Engineering Co., Ltd. | Japan | subsidiary | unknown | not_checked |  |  |
| Yasui Seiki | Japan | private | unknown | not_checked |  |  |
| Meiki Co., Ltd. | Japan | private | unknown | not_checked |  |  |
| Coatema Coating Machinery | Germany | private | unknown | not_checked |  |  |
| Dynachem Automatic Lamination Technologies | US | private | unknown | not_checked |  |  |
| Sidrabe Inc. | Latvia/US | private | unknown | not_checked |  |  |
| Nordson Corporation | US | NASDAQ:NDSN | unknown | drop |  |  |

### L4 Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives (`abf-epoxy-resin-hardener`)

- Constraint: Ajinomoto's recipe is proprietary; underlying resin makers (DIC, Nippon Kayaku, Nippon Steel Chemical & Material, Mitsubishi Chemical) are several, but low-loss active-ester hardeners are concentrated (hypothesis).
- Substitution: Cyanate ester, benzoxazine or phenolic hardeners instead of active esters (Partial. Ajinomoto's newer ABF grades already blend cyanate ester into epoxy; lower-loss active esters are preferred at AI speeds but alternatives exist for mid-grade layers.); Non-epoxy dielectrics (polyimide, PPE, liquid-crystal polymers) (Low for ABF-type build-up in the near term; different process and qualification.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| DIC Corporation | Japan | TSE:4631 | unknown | keep_flagged |  |  |
| Nippon Kayaku | Japan | TSE:4272 | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material | Japan | TSE (parent):5401 | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group | Japan | TSE:4188 | unknown | keep_flagged |  |  |
| Huntsman Corporation (Advanced Materials) | US | NYSE:HUN | unknown | keep_flagged |  |  |
| Shengquan Group | China | SSE:605589 | unknown | keep_flagged |  |  |
| Hongchang Electronic Materials | China | SSE:603002 | unknown | keep_flagged |  |  |
| Tongyu New Material (Tongyu Xincai) | China | public | unknown | keep_flagged |  |  |
| Nan Ya Plastics | Taiwan | TWSE:1303 | unknown | keep_flagged |  |  |
| Kukdo Chemical | Korea | public | unknown | keep_flagged |  |  |
| Westlake Corp (Westlake Epoxy) | US | NYSE:WLK | unknown | drop |  |  |
| Daosheng Tianhe | China | public | unknown | drop |  |  |

### L4 Ultra-fine spherical fused silica filler (sub-micron, surface-treated) (`abf-spherical-silica-filler`)

- Constraint: Few specialist makers (hypothesis); filler is roughly 60-80% of film by weight and sets thermal expansion. Not verified.
- Substitution: Crushed (angular) fused silica (Not feasible for ABF: rough surfaces and wide particle spread cannot support fine lines; used only in coarse epoxy molding compounds.); Spherical alumina or boron nitride (Poor: higher thermal expansion and dielectric constant; used where heat conduction matters, not for ABF insulation.); Glass-core or glass-fabric substrates reducing reliance on ABF fillers (Long-term (2027+) and partial; still needs fillers in build-up layers.)
- Qualified makers: unknown
- Concentration: Hypothesis: a handful of Japanese firms (Admatechs, Denka, Nippon Steel Chemical & Material, Tokuyama, Tatsumori) supply nearly all sub-micron ABF grades.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Admatechs Co., Ltd. | Japan | subsidiary | unknown | keep_flagged | Largest; JPY 23bn FY2024 sales target |  |
| Denka Co., Ltd. | Japan | TSE:4061 | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material (Micron unit) | Japan | subsidiary | unknown | keep_flagged |  |  |
| Tokuyama Corporation | Japan | TSE:4043 | unknown | keep_flagged |  |  |
| Tatsumori Ltd. | Japan | private | unknown | not_checked |  |  |
| Jiangsu Lianrui New Material (Novoray) | China | SSE STAR:688300 | unknown | keep_flagged |  |  |
| Anhui Estone Materials & Technology | China | SSE STAR:688733 | unknown | keep_flagged |  |  |
| Sibelco | Belgium | private | unknown | not_checked |  |  |
| Nippon Shokubai | Japan | TSE:4114 | unknown | drop |  |  |
| AGC Si-Tech (subsidiary of AGC Inc.) | Japan | subsidiary | unknown | drop |  |  |

### L4 EUV actinic mask and blank inspection tools (`actinic-blank-inspection`)

- Constraint: Lasertec dominant; backlog reportedly 322.9bn yen (secondary summary).
- Substitution: DUV-wavelength (193/199 nm) optical mask inspection plus e-beam inspection (KLA, Hitachi High-Tech, ASML HMI) (Partial. Cannot see multilayer phase defects well; used in combination, not a replacement.); Wafer printability check: print test wafers and inspect (indirect) (Slow and costly; used as a backstop, not a substitute for blank qualification.); Zeiss AIMS aerial-image review (Complementary (reviews defects found), does not scan whole mask at speed.)
- Qualified makers: Essentially one commercial actinic maker (Lasertec) plus Zeiss for aerial-image review; KLA not confirmed actinic
- Concentration: Near-monopoly: Lasertec (actinic mask and blank inspection) with Zeiss AIMS complementary

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lasertec Corporation | Japan | TSE:6920 | unknown | keep | Dominant, near-sole commercial maker |  |
| Carl Zeiss SMT GmbH (Carl Zeiss AG) | Germany | private | unknown | not_checked | Sole supplier of AIMS review |  |
| EUV Tech (Martinez, California) | US | private | unknown | not_checked |  |  |
| KLA Corporation | US | Nasdaq:KLAC | unknown | drop | Adjacent, not confirmed actinic |  |
| Hitachi High-Tech / ASML HMI (e-beam mask and wafer inspection) |  | subsidiary | unknown | drop |  |  |

### L4 Colloidal silica and ceria abrasive particles for CMP slurry (`cmp-abrasive-particles-ceria-silica`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fujimi Incorporated | Japan | TSE:5384 | unknown | not_checked |  |  |

### L4 CMP polishing tools with integrated post-CMP clean (`cmp-polishing-tools`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ebara Corporation | Japan | TSE:6361 | unknown | not_checked |  |  |
| Hwatsing Technology (Huahai Qingke) | China | SSE STAR:688120 | unknown | not_checked |  |  |

### L4 Carbon nanotube and polysilicon pellicle membranes and frames (`cnt-pellicle-membranes`)

- Constraint: Mitsui plan only 5,000 sheets/year; start-up unconfirmed.
- Substitution: Run EUV without pellicle with more inspection (Used today at many layers; costs yield and throughput); Polysilicon/SiN membranes (Limited by power; roughly 300 W-class only (hypothesis))

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mitsui Chemicals | Japan | Tokyo Stock Exchange:4183 | unknown | keep_flagged | Incumbent licensee; production start unconfirmed |  |
| ASML | Netherlands | Euronext Amsterdam / Nasdaq:ASML | unknown | keep_flagged | Originator/licensor |  |
| Canatu Oy | Finland | private | unknown | not_checked | Technology source |  |
| FST (Fine Semitech) | South Korea | KOSDAQ:036810 | unknown | keep_flagged | Korean leader, Samsung-asked High-NA pellicle development |  |
| S&S Tech | South Korea | KOSDAQ:101490 | unknown | keep_flagged | Developer |  |
| Lintec Corporation | Japan | Tokyo Stock Exchange:7966 | unknown | keep_flagged | Late entrant |  |
| NGK Insulators | Japan | Tokyo Stock Exchange:5333 | unknown | keep_flagged |  |  |
| Veeco Instruments | US | Nasdaq:VECO | unknown | keep_flagged | Pellicle-related tools, role unclear |  |
| imec | Belgium | state_owned | unknown | not_checked |  |  |

### L4 CO2 laser optics: diamond/ZnSe windows, mirrors, lenses (`co2-laser-optics-diamond-znse`)

- Constraint: Few makers of large-aperture 10.6 micron optics; EUV use unconfirmed
- Substitution: Zinc selenide in place of diamond for lower-power positions, and diamond in place of ZnSe at the highest power; both are already used side by side (Already complementary, not a true substitute at EUV power. ZnSe forms a thermal lens at high power, so diamond is used in the most demanding positions (per Laser Components and search summaries). Reflective mirrors can replace some transmissive optics (hypothesis).); Germanium, GaAs, ZnS (Possible at lower power; higher absorption or lower quality at 10.6 microns (hypothesis).)
- Concentration: Coherent is the only maker tied to EUV, by its own claim.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| Sumitomo Electric Industries | Japan | TSE:5802 | unknown | keep_flagged |  |  |
| Youyan New Materials (GRINM) via Guojinghui | China | SSE:600206 | unknown | keep_flagged |  |  |
| Element Six | UK | private | unknown | not_checked |  |  |
| Diamond Materials GmbH | Germany | private | unknown | not_checked |  |  |
| LASER COMPONENTS GmbH | Germany | private | unknown | not_checked |  |  |
| Hellma Materials | Germany | private | unknown | not_checked |  |  |
| Changchun Yutai Optics | China | private | unknown | not_checked |  |  |
| American Photonics (APC) | US | private | unknown | not_checked |  |  |
| LightPath Technologies | US | Nasdaq:LPTH | unknown | drop |  |  |

### L4 Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making (`crystal-growth-wafering-equipment`)

- Content per parent: 1 puller makes about 1 ingot per 2-3 days (hypothesis); throughput per tool sets wafer output.
- Constraint: Few makers (Ferrotec, PVA TePla, Kayex, Applied Materials epi, ASM, Lam not); no shortage evidence found
- Substitution: Chinese puller makers (Jingsheng) supply Chinese wafer plants.
- Qualified makers: unknown
- Concentration: Hypothesis: a handful of Japanese, German, US and Chinese makers; Chinese makers (Jingsheng, Naura) serve Chinese wafer plants.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ferrotec Holdings | Japan | TSE:6890 | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged |  |  |
| Zhejiang Jingsheng Mechanical & Electrical (Jing-Sheng) | China | SZSE:300316 | unknown | keep_flagged |  |  |
| Naura Technology | China | SZSE:002371 | unknown | keep_flagged |  |  |
| Disco Corporation | Japan | TSE:6146 | unknown | keep_flagged |  |  |
| Okamoto Machine Tool Works | Japan | TSE:6125 | unknown | keep_flagged |  |  |
| Tokyo Seimitsu (Accretech) | Japan | TSE:7729 | unknown | keep_flagged |  |  |
| Applied Materials | US | Nasdaq:AMAT | unknown | keep_flagged |  |  |
| ASM International | Netherlands | Euronext Amsterdam:ASM | unknown | keep_flagged |  |  |
| Takatori Corporation | Japan | TSE:6338 | unknown | keep_flagged |  |  |
| Revasum (Strasbaugh) | Australia | ASX:RVS | unknown | keep_flagged |  |  |
| Wuxi Shangji Automation | China | SSE:603185 | unknown | keep_flagged |  |  |
| Peter Wolters / Lapmaster Wolters / Linton |  | private | unknown | not_checked |  |  |
| Amtech Systems | US | Nasdaq:ASYS | unknown | drop |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | drop |  |  |
| Kokusai Electric | Japan | TSE:6525 | unknown | drop |  |  |

### L4 Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF) (`dicing-grinding-consumables`)

- Constraint: Disco vertically integrates wheels and blades; tape makers Lintec, Nitto Denko, Furukawa Electric believed; unverified
- Substitution: Laser grooving, stealth and plasma dicing replace the blade in some steps (Partial; stealth dicing still uses DAF and tape, so tape persists while blade demand shifts.); Non-Japanese wheels and tapes as second sources (Possible for commodity grades; leading-edge HBM thinning is believed tied to Disco tools.)
- Qualified makers: Unknown
- Concentration: Believed concentrated in Japan; share not verified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Disco Corporation | Japan | TSE:6146 | unknown | keep |  |  |
| Kulicke & Soffa Industries | Singapore | NASDAQ:KLIC | unknown | keep |  |  |
| Lintec Corporation | Japan | TSE:7966 | unknown | keep_flagged |  |  |
| Nitto Denko Corporation | Japan | TSE:6988 | unknown | keep_flagged |  |  |
| Furukawa Electric | Japan | TSE:5801 | unknown | keep_flagged |  |  |
| Mitsui Chemicals (ICT Materia / Tohcello) | Japan | TSE:4183 | unknown | keep_flagged |  |  |
| Denka Company Limited | Japan | TSE:4061 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| PECO Co., Ltd. |  | unknown | unknown | not_checked |  |  |
| Small Precision Tools Co., Ltd. |  | unknown | unknown | not_checked |  |  |
| Asahi Diamond Industrial | Japan | TSE:6140 | unknown | keep_flagged |  |  |
| Kinik Company | Taiwan | TWSE:1560 | unknown | keep_flagged |  |  |

### L4 Electron detectors, scintillators, PMTs and high-speed cameras (`ebeam-electron-detectors-scintillators`)

- Constraint: Few specialist makers. Hamamatsu (TSE:6965) is a possible supplier of PMTs. Not verified.
- Substitution: Solid-state (silicon diode or SiPM/avalanche) electron detectors in place of scintillator plus PMT (Already used in some backscatter and multibeam designs; partly feasible (hypothesis).); Single-crystal YAG or YAP in place of P47 powder (Both sold commercially for SEMs (distributor pages); interchangeable at design level.); In-house detector at the toolmaker (Map record says Hitachi and Thermo Fisher already do this (unverified).)
- Concentration: Likely concentrated: a few PMT vendors (Hamamatsu leads) plus in-house detector design at toolmakers. Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Hamamatsu Photonics | Japan | TSE:6965 | unknown | keep_flagged |  |  |
| onsemi | US | NASDAQ:ON | unknown | not_checked |  |  |
| Mirion Technologies | US | NYSE:MIR | unknown | not_checked |  |  |
| Saint-Gobain (scintillation crystals) | France | Euronext Paris:SGO | unknown | not_checked |  |  |
| Thermo Fisher Scientific (in-house) | US | NYSE:TMO | unknown | not_checked |  |  |
| Hitachi High-Tech (in-house) | Japan | subsidiary | unknown | not_checked |  |  |
| Photonis (Exosens) | France | Euronext Paris:EXA | unknown | keep_flagged |  |  |
| Crytur | Czech Republic | private | unknown | not_checked |  |  |
| ET Enterprises (Electron Tubes) | UK | private | unknown | not_checked |  |  |

### L4 Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips) (`ebeam-electron-emitters`)

- Constraint: Few suppliers, likely some in-house at Hitachi, Thermo and ASML. No shortage evidence found. Low-volume, high-spec item, so it is likely sole-sourced per toolmaker.
- Substitution: Switch between emitter types (LaB6 thermionic, tungsten hairpin filament, Schottky, cold-field) to suit the tool (Not a drop-in swap; a different type means a different gun design. Tungsten hairpins and LaB6 are lower-performance options for non-leading-edge tools.); Optical inspection and scatterometry replacing e-beam tools for some layers (Partial. This cuts emitter demand but cannot resolve the smallest defects.)
- Qualified makers: Unknown. At least 5-6 toolmakers or specialists make or sell emitters (Denka, APTech, Kimball, Hitachi High-Tech, Thermo, JEOL); no qualified-supplier count found.
- Concentration: Highly concentrated by hypothesis: in-house at the big toolmakers plus a handful of specialist merchant suppliers (Denka, APTech); no data on shares.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Denka Co., Ltd. | Japan | TSE:4061 | unknown | not_checked | Leading merchant LaB6 cathode supplier (hypothesis) |  |
| Hitachi High-Tech Corporation | Japan | TSE:6501 | unknown | not_checked | In-house, plus a catalogue of electron-source materials |  |
| JEOL Ltd. | Japan | TSE:6951 | unknown | not_checked |  |  |
| Thermo Fisher Scientific (FEI) | US | NYSE:TMO | unknown | not_checked |  |  |
| Beijing Zhongke Keyi Co., Ltd. (CAS-linked vacuum instrument maker; listing and ticker not confirmed) | China | unknown | unknown | not_checked |  |  |
| Applied Physics Technologies (APTech) | US | private | unknown | not_checked | Specialist merchant supplier of emitters |  |
| Kimball Physics | US | private | unknown | not_checked |  |  |
| Shinko Yogyo (Kakino) / Thermonic ENG | Japan | private | unknown | not_checked |  |  |
| ASML Holding (HMI) | Netherlands | Nasdaq/Euronext Amsterdam:ASML | unknown | not_checked |  |  |
| Oxford Instruments plc | UK | LSE:OXIG | unknown | not_checked |  |  |

### L4 Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam (`ebeam-multibeam-aperture-micro-optics`)

- Constraint: Custom MEMS or silicon-aperture parts, probably made in-house or by single foundry partners. I could not find the maker.
- Substitution: Single-beam variable-shaped-beam mask writers (older tools) (Works for old nodes but is far too slow for EUV curvilinear masks; not a real substitute.); Alternative beamlet generation (micro-column arrays, single beam with electrostatic rastering) (Research only; low.)
- Concentration: Essentially captive to 2 to 3 toolmakers: IMS, NuFlare and ASML HMI; no merchant market.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IMS Nanofabrication GmbH (Vienna) | Austria | private | unknown | not_checked | Captive designer; fab partner unconfirmed |  |
| ASML HMI (ASML Holding) | Netherlands / Taiwan | NASDAQ:ASML | unknown | keep_flagged |  |  |
| Fraunhofer ISIT (Itzehoe) | Germany | private | unknown | not_checked |  |  |
| NuFlare Technology | Japan | subsidiary | unknown | drop |  |  |

### L4 Vibration-isolated precision stages, wafer handlers and active isolation (`ebeam-precision-stages-motion`)

- Constraint: Needed for the tool but I found no maker or shortage information.
- Substitution: In-house stage design by the tool OEM (already common) (High for large OEMs, which already do this; the supplier market is therefore thin); Magnetic-levitation planar stages instead of air bearings (air bearings cannot work in vacuum without differential pumping) (Medium; used in some vacuum tools)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MKS Inc (Newport) |  | Nasdaq:MKSI | unknown | not_checked |  |  |
| Novanta Inc (air bearings and spindles) |  | Nasdaq:NOVT | unknown | keep_flagged |  |  |
| Aerotech |  | private | unknown | not_checked |  |  |
| Physik Instrumente (PI) | Germany | private | unknown | not_checked |  |  |
| Hiwin Mikrosystem | Taiwan | TWSE:4576 | unknown | not_checked |  |  |
| Hitachi High-Tech / ASML HMI / JEOL (captive stages) |  | subsidiary | unknown | not_checked |  |  |

### L4 Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies (`ebeam-uhv-vacuum-and-hv-supplies`)

- Constraint: Several makers of pumps (Pfeiffer, Edwards, ULVAC, Agilent/Varian) exist, but I found no shortage evidence, and this is a hypothesis.
- Substitution: Cryopumps or turbomolecular pumps instead of ion pumps in the column (Partial. Turbo pumps are used widely but add vibration and hydrocarbon or backstreaming risk. The gun region usually still needs ion or NEG pumping.); Another HV supply vendor, or in-house supply at the tool maker (High. Several makers exist, but it needs re-qualification against image stability.)
- Qualified makers: Unknown. About 8 to 12 vacuum pump makers and 4 to 6 HV supply makers worldwide, estimated from search snippets and my own knowledge (hypothesis).
- Concentration: No concentration data found. The niche appears fragmented among specialists, with Pfeiffer, Edwards, Agilent and ULVAC as the best-known names (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | Tokyo:6728 | unknown | not_checked |  |  |
| Agilent Technologies (Varian vacuum) | US | NYSE:A | unknown | not_checked |  |  |
| Pfeiffer Vacuum Technology (Busch Group) | Germany | private | unknown | not_checked |  |  |
| Edwards Vacuum | UK/Sweden | subsidiary | unknown | not_checked |  |  |
| Leybold (Atlas Copco) | Germany | subsidiary | unknown | keep_flagged |  |  |
| Gamma Vacuum | US | private | unknown | not_checked |  |  |
| Thermionics | US | private | unknown | not_checked |  |  |
| KYKY Technology | China | unknown | unknown | not_checked |  |  |
| Advanced Energy Industries | US | Nasdaq:AEIS | unknown | not_checked |  |  |
| HEICO Corp (high-voltage power units) | US | NYSE:HEI | unknown | not_checked |  |  |
| Spellman High Voltage Electronics | US | private | unknown | not_checked |  |  |
| Matsusada Precision | Japan | private | unknown | not_checked |  |  |
| Shimadzu Corporation (turbomolecular pumps) | Japan | Tokyo:7701 | unknown | keep_flagged |  |  |
| Osaka Vacuum (now part of Ebara group) | Japan | subsidiary | unknown | not_checked |  |  |

### L4 Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts (`electronic-epoxy-resins-hardeners`)

- Constraint: Concentrated in Japanese/Korean/Taiwan specialty chemical makers; unverified
- Substitution: Alternative chemistries (cyanate ester, benzoxazine, BT resin, active-ester hardeners) (Used for specific high-end grades but are themselves made by the same few Japanese firms; not a full substitute for epoxy novolac in mold compound.); Commodity bisphenol-A epoxy (Usable for some underfill and liquid grades after purification but not for high-reliability mold compound.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Olin Corporation | US | NYSE:OLN | unknown | not_checked |  |  |
| Westlake Corporation (incl. Hexion epoxy) | US | NYSE:WLK | unknown | not_checked |  |  |
| Huntsman Corporation (Advanced Materials) | US | NYSE:HUN | unknown | not_checked |  |  |
| Nippon Kayaku | Japan | TSE:4272 | unknown | keep_flagged |  |  |
| DIC Corporation | Japan | TSE:4631 | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material | Japan | subsidiary | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group | Japan | TSE:4188 | unknown | not_checked |  |  |
| Sumitomo Chemical | Japan | TSE:4005 | unknown | keep_flagged |  |  |
| Sumitomo Bakelite | Japan | TSE:4203 | unknown | not_checked |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | not_checked |  |  |
| Air Water Inc. | Japan | TSE:4088 | unknown | keep_flagged |  |  |
| Asahi Yukizai | Japan | TSE:4216 | unknown | keep_flagged |  |  |
| Nan Ya Plastics | Taiwan | TWSE:1303 | unknown | not_checked |  |  |
| Eternal Materials | Taiwan | TWSE:1717 | unknown | keep_flagged |  |  |
| Kukdo Chemical | South Korea | KRX:007690 | unknown | keep_flagged |  |  |
| Mitsubishi Gas Chemical | Japan | TSE:4182 | unknown | keep_flagged |  |  |
| Shikoku Chemicals | Japan | private | unknown | not_checked |  |  |
| Meiwa Plastic Industries | Japan | private | unknown | not_checked |  |  |
| Chang Chun Plastics | Taiwan | private | unknown | not_checked |  |  |
| Atul Ltd | India | NSE:ATUL | unknown | drop |  |  |
| Hokko Chemical Industry | Japan | TSE:4992 | unknown | drop |  |  |
| Nippon Chemical Industrial | Japan | TSE:4092 | unknown | drop |  |  |

### L4 High-power pulsed CO2 drive laser and amplifier chain (`euv-co2-drive-laser`)

- Constraint: Single known supplier (TRUMPF per press); needs to scale for 1,000 W+ sources
- Substitution: Gigaphoton/Mitsubishi Electric CO2 driver (20 kW class) for a Gigaphoton LPP source (Developed but no production scanner ships; not available to ASML.); Solid-state / thulium or 2-micron lasers as drivers (Research only; CO2 remains best for conversion efficiency into 13.5 nm.); Free-electron laser or other EUV sources (Research projects; not for fab volume.)
- Concentration: One outside supplier (TRUMPF, private) to the single EUV scanner maker; no listed pure-play exposure. Listed exposure is indirect through ASML, Komatsu and Mitsubishi Electric.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| TRUMPF SE + Co. KG (TRUMPF Lasersystems for Semiconductor Manufacturing) | Germany | private | unknown | not_checked | Sole confirmed outside supplier |  |
| Cymer (ASML Holding) | United States | Euronext Amsterdam / Nasdaq:ASML | unknown | keep_flagged | Source integrator, not laser maker |  |
| Fraunhofer ILT (research partner) | Germany | unknown | unknown | not_checked |  |  |
| Gigaphoton Inc. (with Mitsubishi Electric, CO2 driver) | Japan | TSE:6301 | unknown | drop | Developer, not shipping |  |
| Mitsubishi Electric Corporation | Japan | TSE:6503 | unknown | drop | Potential/secondary |  |

### L4 EUV collector: multilayer-coated large ellipsoidal mirror (`euv-collector-mirror`)

- Constraint: Single believed supplier; consumed by tin debris so recurring demand (hypothesis)
- Substitution: Grazing-incidence (Wolter-type nested shell) collector, used in earlier discharge-produced-plasma sources (Lower collection efficiency; abandoned for LPP production sources. Not a practical substitute (hypothesis).); Alternative EUV source concept (Gigaphoton LPP, free-electron laser, synchrotron-type sources) still needs a collector or equivalent optics (Does not remove the collector; Gigaphoton has not shipped production scanners (map record, hypothesis).); Better protective capping layers and hydrogen/tin mitigation (extends lifetime rather than replacing the part) (Active R&D in patents (Ru, SiC caps), per search snippets (hypothesis).)
- Qualified makers: 1 believed (Carl Zeiss SMT); no public listed maker identified
- Concentration: Single believed supplier (private, Germany); Gigaphoton (Komatsu) is a non-shipping alternative source developer.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Carl Zeiss SMT GmbH | Germany | private | unknown | not_checked | Believed sole supplier |  |
| ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning | Netherlands / US | Euronext Amsterdam / Nasdaq:ASML | unknown | keep_flagged | Integrator and customer, not mirror maker |  |
| Gigaphoton Inc. | Japan | TSE:6301 | unknown | drop | Developer, no production shipments known |  |

### L4 Picometre-class interferometers and surface metrology (`euv-mirror-metrology-interferometry`)

- Constraint: Zeiss largely builds its own metrology; Zygo (Ametek, NYSE:AME) a known interferometer maker, unverified
- Substitution: In-house builds by Zeiss (already the main path) (High; this is current practice); Alternative methods: interferometer without reference optics (TU Delft), stitching, ion-beam figuring feedback with other probes, Shack-Hartmann or at-wavelength metrology (Medium; complementary rather than replacing, research stage for EUV substrates)
- Qualified makers: Unknown; Zeiss SMT in-house plus Zygo as the main known outside supplier
- Concentration: High at the EUV-grade end (Zeiss captive plus Zygo); broader market fragmented across Zygo, Bruker, Fujifilm, 4D Technology, SIOS and others (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Zygo Corporation | US | NYSE:AME | unknown | keep_flagged |  |  |
| Carl Zeiss SMT (in-house metrology) |  | private | unknown | not_checked |  |  |
| Nikon Corporation | Japan | TSE:7731 | unknown | keep_flagged |  |  |
| Bruker Corporation (Nano Surfaces, Wyko optical profilers) | US | NASDAQ:BRKR | unknown | keep_flagged |  |  |
| Fujifilm Holdings (Fujinon optical interferometers) | Japan | TSE:4901 | unknown | keep_flagged |  |  |
| 4D Technology |  | unknown | unknown | not_checked |  |  |
| SIOS Messtechnik GmbH |  | private | unknown | not_checked |  |  |
| Keysight Technologies | US | NYSE:KEYS | unknown | drop |  |  |
| Renishaw plc | UK | LSE:RSW | unknown | drop |  |  |

### L4 Multilayer (Mo/Si) deposition and metrology tools for collector mirrors (`euv-multilayer-coating-tools`)

- Constraint: Specialised ion-beam deposition; makers not identified here
- Substitution: Magnetron sputtering vs ion beam deposition vs plasma ion assisted deposition (Corning patents) (Alternative techniques exist; PIAD described as technically limited for Mo/Si. Method choice, not a way around needing coating tools.); In-house tool build by Zeiss (Believed current practice; makes any outside supplier unnecessary.)
- Qualified makers: unknown
- Concentration: Likely near-captive: coating done in-house at Zeiss (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Veeco Instruments | US | Nasdaq:VECO | unknown | keep_flagged | Adjacent: collector-coating supply unconfirmed |  |
| Carl Zeiss SMT (in-house coating) | Germany | private | unknown | not_checked |  |  |
| Leybold Optics (Buhler Group) | Germany | private | unknown | not_checked |  |  |
| Kenotec / MRC | unknown | unknown | unknown | not_checked |  |  |
| Canon / Nikon (in-house sputtering tools) |  | public | unknown | drop |  |  |

### L4 Tin droplet generator and high-purity tin (`euv-tin-droplet-generator`)

- Constraint: Tin is a commodity but EUV grade purity supplier is unknown; ASML in-house droplet generator
- Substitution: Other target materials, such as xenon or lithium, or a different light source technology (free-electron laser, synchrotron) (Not feasible in the near term. Tin plasma plus a CO2 laser is the only production-proven EUV source, and tin gives the best conversion efficiency at 13.5 nm.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASML Holding (Cymer Light Sources, San Diego) | Netherlands/US | Euronext Amsterdam / NASDAQ:ASML | unknown | keep_flagged | dominant EUV source maker |  |
| Gigaphoton Inc. | Japan | subsidiary | unknown | keep_flagged |  |  |
| JX Advanced Metals (formerly JX Nippon Mining & Metals) | Japan | TSE:5016 | unknown | keep_flagged |  |  |
| 5N Plus Inc. | Canada | TSX:VNP | unknown | keep_flagged |  |  |
| Indium Corporation | US | private | unknown | not_checked |  |  |
| Mitsubishi Materials Corp | Japan | TSE:5711 | unknown | drop |  |  |
| Yunnan Tin Co Ltd | China | SZSE:000960 | unknown | drop |  |  |

### L4 Precision film coating, dispersion/milling and molding equipment for NCF and compression molding (`film-coating-lamination-equipment`)

- Constraint: Not researched; compression-molding tool makers like Towa and Apic Yamada are known
- Substitution: Transfer molding or capillary underfill with mass reflow for some packages (Partial; compression molding is preferred for HBM and large panels); Alternative filler/dispensing approaches (paste NCP) removing film coating need (Medium; shifts demand from coaters to dispensers)
- Qualified makers: unknown
- Concentration: Molding highly concentrated (Towa about two-thirds per press snippet); coating and milling fragmented

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Towa Corporation | Japan | TSE:6315 | unknown | keep_flagged | Leader, about two-thirds of chip molding equipment (TechInsights via press) |  |
| Hirano Tecseed | Japan | TSE:6245 | unknown | keep_flagged |  |  |
| Toray Engineering | Japan | subsidiary | unknown | keep_flagged |  |  |
| Lintec | Japan | TSE:7966 | unknown | keep_flagged |  |  |
| Ashizawa Finetech |  | private | unknown | not_checked |  |  |
| Netzsch (Germany) |  | private | unknown | not_checked |  |  |
| Yasui Seiki |  | private | unknown | not_checked |  |  |
| Apic Yamada Corporation | Japan | TSE:6300 | unknown | drop |  |  |
| BE Semiconductor Industries (Fico molding unit) | Netherlands | Euronext Amsterdam:BESI | unknown | drop |  |  |
| ASMPT | Hong Kong | HKEX:0522 | unknown | drop |  |  |
| Chugai Ro | Japan | TSE:1964 | unknown | drop |  |  |
| Tazmo | Japan | TSE:6266 | unknown | drop |  |  |
| Hosokawa Micron | Japan | TSE:6277 | unknown | drop |  |  |
| Nordson | US | NASDAQ:NDSN | unknown | drop |  |  |

### L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics (`fused-silica-ule-substrates`)

- Content per parent: Small quantities of very high value.
- Constraint: Corning ULE is the established low-expansion glass; AGC makes its own; few qualified makers (hypothesis).
- Substitution: None.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Corning Incorporated |  | NYSE:GLW | unknown | keep | dominant ULE source |  |
| AGC Inc. | Japan | TSE:5201 | unknown | keep |  |  |
| HOYA Corporation | Japan | TSE:7741 | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical (Shin-Etsu Quartz) | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Tosoh Corporation (Tosoh Quartz) | Japan | TSE:4042 | unknown | keep_flagged |  |  |
| SCHOTT AG | Germany | private | unknown | not_checked |  |  |
| Heraeus Covantics / Heraeus Quarzglas | Germany | private | unknown | not_checked |  |  |
| Nikon Corporation | Japan | TSE:7731 | unknown | keep_flagged |  |  |
| Ohara Inc. | Japan | TSE:5218 | unknown | keep_flagged |  |  |
| S&S Tech | South Korea | KOSDAQ:101490 | unknown | drop |  |  |

### L4 Glass-melting furnaces and platinum-rhodium fibre-drawing bushings (`glass-yarn-furnace-bushings`)

- Constraint: New T-glass capacity needs new furnaces (Nittobo building one in Taiwan) and precious-metal bushings; Chinese makers reportedly struggle with T-glass yield. Hypothesis.
- Substitution: Dispersion-strengthened Pt-Rh or Pt-Pd alloys to cut metal use (Heraeus says it is developing a Pt-Pd dispersion-hardened alloy) (Reduces metal cost, does not remove the platinum-group dependence); Non-platinum bushing materials (None known commercially for fine electronic yarn); Alternative low-CTE reinforcement (quartz cloth, organic fibre) avoiding bushings (Quartz is a different, costlier process; limited)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Heraeus Precious Metals (Heraeus Group) | Germany | private | unknown | not_checked |  |  |
| Tanaka Kikinzoku Kogyo (Tanaka Holdings) | Japan | private | unknown | not_checked |  |  |
| Umicore (Precious Metals Engineering) | Belgium | Euronext Brussels:UMI | unknown | not_checked |  |  |
| Johnson Matthey | UK | LSE:JMAT | unknown | not_checked |  |  |
| XRF Scientific (Platinum Products / Pt ware for fibreglass) | Australia | ASX:XRF | unknown | keep_flagged |  |  |
| Furuya Metal Co., Ltd. | Japan | TSE Growth:7826 | unknown | keep_flagged |  |  |
| Owens Corning (in-house bushing and furnace operation) | US | NYSE:OC | unknown | not_checked |  |  |

### L4 Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines (`high-precision-looms`)

- Constraint: Weaving capacity is a named bottleneck (Nan Ya taking 20% of Nittobo weaving), but loom lead times were not found.
- Substitution: Standard E-glass weaving looms already used by PCB-laminate glass weavers (many Taiwanese and Chinese firms) re-tuned for thinner styles (High for hardware; yield and yarn quality are the real limit); Different loom types (air-jet vs rapier) are interchangeable by style; no substitute for weaving itself (Moderate); Non-woven or spread-tow glass sheets and organic/other reinforcements, or glass-core substrates (Low to medium, years from volume)
- Qualified makers: unknown
- Concentration: Top five loom makers (Picanol, Toyota, Itema, Dornier, Staubli per a market report) hold about 50.8% of the general weaving-machine market; no glass-cloth-specific share found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyota Industries Corporation (Textile Machinery) | Japan | TSE:6201 | unknown | keep_flagged | One of top-5 loom makers; textile machinery is a small part of a forklift/auto-p |  |
| Tsudakoma Corp. | Japan | TSE:6217 | unknown | keep_flagged | Small-cap Japanese loom specialist (Ishikawa); loom orders are its core product. |  |
| Picanol NV | Belgium | Euronext Brussels:PIC | unknown | keep_flagged | Largest weaving machine maker; also holds Tessenderlo stake |  |
| Itema S.p.A. | Italy | private | unknown | not_checked |  |  |
| Lindauer DORNIER GmbH | Germany | private | unknown | not_checked |  |  |
| Jingwei Textile Machinery Co. (China Hi-Tech/CNTMC group) | China | SZSE:000666 | unknown | keep_flagged |  |  |
| Shandong Rifa Textile Machinery | China | private | unknown | not_checked |  |  |
| Somet (Società Meccanica Tessile) | Italy | private | unknown | not_checked |  |  |

### L4 High-purity quartz sand and fused-quartz crucibles for crystal growth (`hpq-quartz-crucibles`)

- Content per parent: 1 crucible per ingot pulled (used up in each pull); one 300 mm ingot needs a crucible of about 32-36 inch diameter (hypothesis).
- Constraint: Spruce Pine high-purity quartz is held by Sibelco and The Quartz Corp; crucible makers are Shin-Etsu Quartz, Heraeus, Momentive, Ferrotec and Chinese upstarts. Hurricane Helene closed Spruce Pine mines in 2024, which showed how thin the supply is (hypothesis).
- Substitution: Synthetic quartz sand is possible but costs more. Chinese high-purity quartz is not yet at top grade (hypothesis).
- Qualified makers: unknown; reportedly only a few HPQ sand sources are certified by the major semiconductor equipment makers (hypothesis, Chinese industry report)
- Concentration: Sand: Spruce Pine reported at roughly 70-90 percent of semiconductor/solar HPQ (secondary sources), two producers. Crucibles: a handful of Japanese, German and US firms for semiconductor grade; Chinese makers dominate solar grade.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Sibelco (Spruce Pine HPQ) | Belgium / US | private | unknown | not_checked | One of two Spruce Pine producers; largest single supplier of semiconductor-grade |  |
| The Quartz Corp | US / Norway | private | unknown | not_checked | Second Spruce Pine producer |  |
| Jiangsu Pacific Quartz Co (Pacific Quartz) | China | SSE:603688 | unknown | keep_flagged | Largest Chinese HPQ sand maker; reports own sand certified by several internatio |  |
| Shin-Etsu Quartz (Shin-Etsu Chemical) | Japan | subsidiary | unknown | keep_flagged | Major semiconductor-grade crucible maker, captive to Shin-Etsu wafers and mercha |  |
| Heraeus Covantics (Heraeus Quarzglas) | Germany | private | unknown | not_checked | Major crucible and quartz glass maker |  |
| Momentive Technologies | US | private | unknown | not_checked | Western crucible and quartz maker |  |
| Ferrotec Holdings | Japan / China | TSE:6890 | unknown | keep_flagged | Large crucible capacity, mostly solar |  |
| Ferroglobe PLC | UK / Spain | NASDAQ:GSM | unknown | keep_flagged | Overlooked small cap; HPQ is not shown to be semiconductor-grade |  |
| Lianyungang Southeast Quartz | China | private | unknown | not_checked | Large Chinese crucible producer |  |
| ATSC Solartech | Vietnam | private | unknown | not_checked | Emerging PV crucible maker |  |
| Graphene & Solar Technologies (GSTX) / Ausquartz | Australia / US | OTC:GSTX | unknown | drop | Micro-cap; purity grade not shown |  |

### L4 Ion beam figuring and multilayer deposition systems for mirrors (`ion-beam-figuring-and-multilayer-coating-tools`)

- Constraint: Largely proprietary, in-house at Zeiss (hypothesis); Veeco IBD verified for mask blanks only.
- Substitution: Magnetron sputtering for blank multilayers (Used historically; ion beam gives lower defects and has become standard for blanks (hypothesis).); Magnetorheological finishing and conventional polishing instead of ion beam figuring (Cannot reach final picometre-level figure alone; IBF is the final step (hypothesis).); Merchant IBF/coating from other optics toolmakers (Oxford Instruments IonFab, Optorun, Shincron, Leybold, Evatec, VON ARDENNE) (Do not reach EUV mirror or blank spec as far as found; no evidence they are qualified (hypothesis).)
- Qualified makers: 1 verified merchant (Veeco) plus 1 captive (Zeiss, hypothesis)
- Concentration: Merchant EUV-blank IBD is effectively Veeco; the mirror-scale IBF and coating tools are captive at Zeiss SMT.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Veeco Instruments | US | Nasdaq:VECO | unknown | keep | Leading merchant IBD supplier for EUV mask blanks | merger Axcelis Technologies 2025-10-01 |
| Carl Zeiss SMT (in-house IBF and Mo/Si coating tools) | Germany | private | unknown | not_checked | Captive |  |
| Oxford Instruments (IonFab IBD/IBE) | UK | LSE:OXIG | unknown | keep_flagged | Merchant, non-EUV |  |
| Optorun Co., Ltd. | Japan | TSE:6235 | unknown | keep_flagged | Merchant optics coating |  |
| Shincron Co., Ltd. | Japan | TSE:6234 | unknown | keep_flagged | Merchant optics coating |  |
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep_flagged | Possible |  |
| VON ARDENNE GmbH | Germany | private | unknown | not_checked | Possible |  |

### L4 Precision servo motors, drives, linear stages and motion controllers (Japan) (`japanese-servo-motors-controllers`)

- Constraint: Reported root cause of 30-month tool lead times: shortages of Japanese precision motors, drive components, servos and controllers (ETNews via TrendForce, Nov 2026).
- Substitution: Non-Japanese servo systems (Siemens, Rockwell, Beckhoff, Bosch Rexroth, Moog, Allient, Regal Rexnord, Novanta, Inovance, Estun, Delta, Hiwin) (Feasible but each requires tool redesign, firmware retuning and requalification; high-end encoders and sub-micron stages are the hardest to swap.); Piezo or air-bearing linear stages for finest axes (Only for specific axes; not a general replacement.)
- Qualified makers: Unknown
- Concentration: Japanese makers (Yaskawa, Mitsubishi Electric, Panasonic, Fanuc, Nidec, Sanyo Denki) dominate high-end industrial servo (hypothesis, own knowledge).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yaskawa Electric | Japan | TSE:6506 | unknown | keep_flagged | Global leader in industrial servo |  |
| Mitsubishi Electric | Japan | TSE:6503 | unknown | not_checked |  |  |
| Panasonic Holdings (Industry Solutions, MINAS servo) | Japan | TSE:6752 | unknown | keep_flagged |  |  |
| Fanuc | Japan | TSE:6954 | unknown | keep_flagged |  |  |
| Nidec | Japan | TSE:6594 | unknown | keep_flagged |  |  |
| Sanyo Denki | Japan | TSE:6516 | unknown | keep_flagged |  |  |
| Omron | Japan | TSE:6645 | unknown | keep_flagged |  |  |
| Oriental Motor | Japan | TSE:6644 | unknown | keep_flagged |  |  |
| Minebea Mitsumi | Japan | TSE:6479 | unknown | keep_flagged |  |  |
| Nikon / Tamagawa Seiki (Tamagawa Seiki is Nikon-associated, listed TSE:6505 as Tamagawa? unverified) |  | unknown | unknown | not_checked |  |  |
| Rockwell Automation | US | NYSE:ROK | unknown | keep |  |  |
| Novanta Inc | US | NASDAQ:NOVT | unknown | keep |  |  |
| Regal Rexnord | US | NYSE:RRX | unknown | keep_flagged |  |  |
| Allient Inc | US | NASDAQ:ALNT | unknown | keep |  |  |
| Moog Inc | US | NYSE:MOG-A | unknown | keep_flagged |  |  |
| Parker-Hannifin | US | NYSE:PH | unknown | not_checked |  |  |
| Siemens AG | Germany | XETRA:SIE | unknown | not_checked |  |  |
| Hiwin Mikrosystem | Taiwan | TWSE:4576 | unknown | not_checked |  |  |
| Delta Electronics | Taiwan | TWSE:2308 | unknown | keep_flagged |  |  |
| Shenzhen Inovance Technology | China | SZSE:300124 | unknown | keep_flagged |  |  |
| Estun Automation | China | SZSE:002747 | unknown | keep_flagged |  |  |
| Nabtesco | Japan | TSE:6268 | unknown | drop |  |  |

### L4 UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders (`laser-debond-sources`)

- Constraint: Not researched
- Substitution: Mechanical blade or thermal slide debonding, chemical-release debonding (Current approach but limited as wafers thin for 12-16 high stacks); Photonic (flash lamp) debonding such as PulseForge (Emerging, claimed record results in 2025)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. |  | NYSE:COHR | unknown | keep_flagged |  |  |
| MKS Inc (Spectra-Physics, Newport) |  | Nasdaq:MKSI | unknown | keep_flagged |  |  |
| Novanta Inc. |  | Nasdaq:NOVT | unknown | keep_flagged |  |  |
| Han's Laser Technology |  | SZSE:002008 | unknown | keep_flagged |  |  |
| TRUMPF |  | private | unknown | not_checked |  |  |
| LaserCell |  | private | unknown | not_checked |  |  |
| IPG Photonics |  | Nasdaq:IPGP | unknown | drop |  |  |
| Hamamatsu Photonics |  | TSE:6965 | unknown | drop |  |  |
| Disco Corporation |  | TSE:6146 | unknown | drop |  |  |

### L4 CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources (`laser-sources-scanners-uv-light`)

- Constraint: Not found; plausible overlap with industrial laser capacity.
- Substitution: Plasma etching of vias (SCHMID ET process) instead of laser drilling (Early; SCHMID 20-F describes it as an alternative to laser drilling, not yet mainstream); UV LED or laser direct-imaging light engines replacing mercury lamps (Already happening; lamps persist in mask-based exposure); Picosecond UV laser drilling instead of CO2 for ABF (Feasible for smaller vias, slower and costlier (MKS offers both))

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. |  | NYSE:COHR | unknown | keep |  |  |
| MKS Inc (Spectra-Physics, ESI) |  | Nasdaq:MKSI | unknown | keep |  |  |
| KLA Corporation (Orbotech) |  | Nasdaq:KLAC | unknown | keep_flagged |  |  |
| Ushio Inc |  | TSE:6925 | unknown | keep_flagged |  |  |
| Novanta Inc |  | Nasdaq:NOVT | unknown | keep |  |  |
| Han's Laser Technology Industry Group |  | SZSE:002008 | unknown | keep_flagged |  |  |
| Mitsubishi Electric |  | TSE:6503 | unknown | keep_flagged |  |  |
| Screen Holdings |  | TSE:7735 | unknown | keep_flagged |  |  |
| Orc Manufacturing |  | TSE:6420 | unknown | keep_flagged |  |  |
| Hamamatsu Photonics |  | TSE:6965 | unknown | keep_flagged |  |  |
| Tongtai Machine & Tool |  | TWSE:4526 | unknown | keep_flagged |  |  |
| E&R Engineering |  | public | unknown | keep_flagged |  |  |
| TRUMPF |  | private | unknown | not_checked |  |  |
| Hitachi Via Mechanics |  | unknown | unknown | not_checked |  |  |
| Adtec Engineering |  | private | unknown | not_checked |  |  |
| Nichia / Phoseon (Excelitas) |  | private | unknown | not_checked |  |  |
| Iwasaki Electric / Eye Graphics |  | TSE:6924 | unknown | drop |  |  |

### L4 Plasma activation and surface-clean modules for wafer bonding (`plasma-activation-modules`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SUSS MicroTec | Germany | XETRA:SMHN | unknown | not_checked |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | not_checked |  |  |

### L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers (`plating-chemistry-desmear`)

- Constraint: Not found.
- Substitution: Sputtered or direct-metallization seed layers (Used in some panel-level work; not a drop-in for ABF build-up today (hypothesis).); Palladium-free activation (Atotech Cupraganth MV) (Available; same chemistry class.)
- Qualified makers: Unknown
- Concentration: A few global houses (MKS/Atotech, Element Solutions, DuPont, Uyemura) likely dominate IC-substrate plating chemistry (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MKS Inc (Atotech) |  | Nasdaq:MKSI | unknown | keep |  |  |
| Element Solutions Inc (MacDermid Alpha Electronics Solutions) |  | NYSE:ESI | unknown | keep_flagged |  |  |
| DuPont (electronics unit, Qnity) |  | NYSE:DD | unknown | keep_flagged |  |  |
| C. Uyemura & Co. | Japan | TSE:4966 | unknown | keep_flagged |  |  |
| Okuno Chemical Industries | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| MEC Company | Japan | TSE:4971 | unknown | keep_flagged |  |  |
| Technic Inc |  | private | unknown | not_checked |  |  |
| Meltex Inc. | Japan | TSE:4105 | unknown | drop |  |  |

### L4 Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane) (`polysilicon-feedstock`)

- Content per parent: About 1.2-1.5 kg polysilicon per kg of ingot; a 300 mm ingot weighs about 100-200 kg (hypothesis).
- Constraint: Few non-China semiconductor-grade makers; Section 232 polysilicon investigation noted in SEC filings
- Substitution: None; recycled kerf and scrap supplement.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Wacker Chemie AG (Wacker Polysilicon) | Germany | XETRA:WCH | unknown | keep_flagged | Global leader in chip-grade; largest non-Chinese producer |  |
| Hemlock Semiconductor Group (Hemlock Semiconductor Operations) |  | subsidiary | unknown | not_checked | Largest US maker; only major US chip-grade source with Wacker Tennessee |  |
| Tokuyama Corporation | Japan | TSE:4043 | unknown | not_checked | Top-tier Japanese chip-grade supplier, long-standing to wafer makers |  |
| OCI Holdings Co., Ltd. (OCI TerraSus, Malaysia) | South Korea / Malaysia | KRX:010060 | unknown | not_checked | Largest non-Chinese polysilicon plant; electronic-grade sales up 10% H1 2026 |  |
| Mitsubishi Materials Corporation (Mitsubishi Polycrystalline Silicon) | Japan | TSE:5711 | unknown | keep_flagged | Smaller Japanese producer |  |
| Daqo New Energy Corp. | China | NYSE:DQ (NYSE); 688303 (SSE STAR) | unknown | keep_flagged |  |  |
| Tongwei Co., Ltd. | China | SSE:600438 | unknown | keep_flagged |  |  |
| Xinte Energy Co., Ltd. (TBEA subsidiary) | China | subsidiary | unknown | keep_flagged |  |  |
| GCL Technology Holdings (granular FBR polysilicon) | China | HKEX:3800 | unknown | keep_flagged |  |  |
| Asia Silicon (Qinghai) Co., Ltd. | China | private | unknown | not_checked |  |  |
| REC Silicon (Moses Lake, FBR silane granular) | US | private | unknown | not_checked |  |  |

### L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) (`precision-ceramics-esc-quartz-parts`)

- Content per parent: Many ceramic parts per chamber, replaced every few months to years (hypothesis).
- Constraint: Bonder heads and chucks use ceramics; not researched.
- Substitution: Qualified per tool; moving suppliers takes 6-12 months (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kyocera Corporation | Japan | TSE:6971 | unknown | not_checked |  |  |
| NGK Corporation (formerly NGK Insulators) | Japan | TSE:5333 | unknown | keep_flagged | Leading ESC and ceramic-component maker |  |
| Niterra Co., Ltd. (formerly NGK Spark Plug), incl. NTK Ceratec | Japan | TSE:5334 | unknown | keep_flagged |  |  |
| Sumitomo Osaka Cement Co., Ltd. | Japan | TSE:5232 | unknown | keep_flagged |  |  |
| Toto Ltd. (Toto Advanced Ceramics) | Japan | TSE:5332 | unknown | keep_flagged |  |  |
| Shinko Electric Industries | Japan | private | unknown | not_checked |  |  |
| Entegris, Inc. | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| Enpro Inc. (Technetics Semi) | US | NYSE:NPO | unknown | keep |  |  |
| CVD Equipment Corp | US | NASDAQ:CVV | unknown | keep_flagged |  |  |
| CoorsTek | US | private | unknown | not_checked |  |  |
| Ferrotec Holdings | Japan | TSE:6890 | unknown | not_checked |  |  |
| Shin-Etsu Quartz Products (Shin-Etsu Chemical) | Japan | subsidiary | unknown | not_checked |  |  |
| Tosoh Corporation (Tosoh Quartz) | Japan | TSE:4042 | unknown | not_checked |  |  |
| AGC Inc. | Japan | TSE:5201 | unknown | keep_flagged |  |  |
| Tocalo Co., Ltd. | Japan | TSE:3433 | unknown | keep_flagged |  |  |
| Maruwa Co., Ltd. | Japan | TSE:5344 | unknown | not_checked |  |  |
| Krosaki Harima Corp. | Japan | TSE:5352 | unknown | not_checked |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | not_checked |  |  |
| Mico Ltd. / KoMiCo (incl. Mico Ceramics) | South Korea | KOSDAQ:059090 | unknown | not_checked |  |  |
| Hana Materials Inc. | South Korea | KOSDAQ:166090 | unknown | not_checked |  |  |
| WONIK QnC | South Korea | KOSDAQ:074600 | unknown | not_checked |  |  |
| LK Engineering / Egisco (Korean ESC entrants) | South Korea | unknown | unknown | not_checked |  |  |
| Heraeus (Heraeus Conamic) | Germany | private | unknown | not_checked |  |  |
| Momentive Technologies | US | private | unknown | not_checked |  |  |
| Morgan Advanced Materials | UK | LSE:MGAM | unknown | not_checked |  |  |
| CeramTec | Germany | private | unknown | not_checked |  |  |

### L4 Clean-room polymerisation, blending and filling lines (`resist-clean-synthesis-plant`)

- Constraint: Not researched; likely years of construction and qualification.
- Substitution: Buying resist from existing plants in Japan (shipping) instead of building local plants (Works today but is the bottleneck-and-geopolitics risk driving local plants); Dry (vapour-deposited) resist from Lam Research, which needs different deposition tools instead of a blending plant (Early; limited adoption)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tokyo Ohka Kogyo (TOK) | Japan | TSE:4186 | unknown | keep_flagged |  |  |
| JSR Corporation | Japan | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Fujifilm Electronic Materials | Japan | subsidiary | unknown | keep_flagged |  |  |
| Sumitomo Chemical | Japan | TSE:4005 | unknown | keep_flagged |  |  |
| Dongjin Semichem | South Korea | KRX:005290 | unknown | keep_flagged |  |  |
| Merck KGaA (EMD Electronics, AZ) | Germany | XETRA:MRK | unknown | keep_flagged |  |  |
| DuPont (Qnity electronic materials) | US | NYSE:DD | unknown | keep_flagged |  |  |
| Tongcheng New Materials / Kempur | China | SSE:603650 | unknown | keep_flagged |  |  |

### L4 Coater/developer tracks and resist quality metrology (`resist-coat-develop-track`)

- Constraint: Tokyo Electron dominates EUV coater/developers; resist makers need them for qualification.
- Substitution: SEMES, SCREEN, Kingsemi tracks on non-EUV layers (Feasible for DUV and mature nodes; not proven for EUV layers outside Samsung/China)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tokyo Electron |  | TSE:8035 | unknown | keep |  |  |
| SCREEN Holdings (SCREEN Semiconductor Solutions) |  | TSE:7735 | unknown | keep_flagged |  |  |
| SEMES |  | subsidiary | unknown | keep_flagged |  |  |
| Kingsemi (Shenyang Kingsemi) |  | Shanghai STAR:688037 | unknown | keep_flagged |  |  |
| ACM Research |  | NASDAQ:ACMR | unknown | keep |  |  |
| Suzhou Jingtuo Semiconductor Technology |  | private | unknown | not_checked |  |  |
| SUSS MicroTec |  | XETRA:SMHN | unknown | keep_flagged |  |  |
| Kingsemi (Hefei Kingsemi / Shenyang) | China | SSE STAR:688037 | unknown | not_checked |  |  |
| Tazmo | Japan | TSE:6266 | unknown | not_checked |  |  |

### L4 Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists (`resist-photoacid-generators-monomers`)

- Constraint: Resist makers largely integrate these in-house; few merchant suppliers; not researched.
- Substitution: In-house synthesis by resist makers (JSR, TOK, Shin-Etsu, Sumitomo) (Already common for polymers; PAGs less so. Switch within a resist needs requalification.); Metal-oxide and other non-chemically-amplified EUV resists (Inpria/JSR) needing no PAG (Growing for some EUV layers but not a broad replacement by 2030.); Polymer-bound PAG (ADEKA is developing PAG monomers) (Changes the product form but not the need for specialty synthesis.)
- Qualified makers: unknown
- Concentration: Industry-report snippet: top four merchant PAG makers hold over 90% (hypothesis, unverified)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Gosei Co., Ltd. | Japan | TSE:4970 | unknown | keep_flagged | One of top-4 merchant PAG makers per industry-report snippet |  |
| San-Apro Ltd. | Japan | unknown | unknown | not_checked |  |  |
| ADEKA Corporation | Japan | TSE:4401 | unknown | keep_flagged |  |  |
| Fujifilm Wako Pure Chemical | Japan | subsidiary | unknown | not_checked |  |  |
| Heraeus Epurio (Heraeus Group) | Germany | private | unknown | not_checked |  |  |
| Daicel Corporation | Japan | TSE:4202 | unknown | keep_flagged |  |  |
| Osaka Organic Chemical Industry | Japan | TSE:4187 | unknown | keep_flagged |  |  |
| Maruzen Petrochemical | Japan | TSE:4149 | unknown | keep_flagged |  |  |
| Nippon Shokubai | Japan | TSE:4114 | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group | Japan | TSE:4188 | unknown | not_checked |  |  |
| Nippon Soda | Japan | TSE:4041 | unknown | keep_flagged |  |  |
| Dongjin Semichem | South Korea | KRX:005290 | unknown | not_checked |  |  |
| Beijing Kempur / Tongcheng New Materials | China | SSE:603650 | unknown | not_checked |  |  |
| Merck KGaA (EMD Electronics/AZ) | Germany | XETRA:MRK | unknown | not_checked |  |  |
| JSR, Tokyo Ohka Kogyo (TSE:4186), Shin-Etsu Chemical, Sumitomo Chemical (TSE:4005), DuPont (NYSE:DD) | Japan/US | public | unknown | not_checked |  |  |

### L4 Ultra-pure filtration, purification and contamination-free packaging for resists (`resist-purification-filtration`)

- Constraint: Entegris confirmed in SEC filing as filtration/dispense supplier; others (Pall, 3M) not verified.
- Substitution: Alternative filter vendors per fab (Pall, Cobetter, Roki Techno, etc.) and different membrane chemistries (Possible but needs requalification; Entegris and Pall are entrenched at leading-edge fabs.); No substitute for filtration itself; ppt metal specs cannot be met without it (None)
- Qualified makers: unknown
- Concentration: Entegris and Pall reported (hypothesis, paid-report snippets) to dominate; top five reportedly about 80% of semiconductor liquid filters.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Entegris | US | NASDAQ:ENTG | unknown | keep |  |  |
| Pall Corporation | US | subsidiary | unknown | keep_flagged |  |  |
| Cobetter Filtration Group | China | Shenzhen (ChiNext) / Chinese listing unverified:unverified | unknown | keep_flagged |  |  |
| Shanghai Pullner Filtration | China | unknown | unknown | not_checked |  |  |
| Roki Techno | Japan | unknown | unknown | not_checked |  |  |
| ADVANTEC (Toyo Roshi Kaisha) | Japan | private | unknown | not_checked |  |  |
| Porvair plc | UK | LSE:PRV | unknown | drop |  |  |
| 3M / Solventum (purification and filtration) | US | NYSE:SOLV | unknown | drop |  |  |

### L4 RF power generators and matching networks, gas panels, mass flow controllers and valves (`rf-power-gas-delivery`)

- Content per parent: 1 RF generator and match per plasma chamber; one gas panel per chamber.
- Constraint: Advanced Energy and MKS dominate RF power; MKS, Horiba, Fujikin, Ichor and UCT provide flow control and gas panels. Lead times for new capacity depend on custom power electronics and ceramics.
- Substitution: Chinese vendors supply domestic tool makers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Advanced Energy Industries | US | NASDAQ:AEIS | unknown | keep | Leading RF power supplier |  |
| MKS Inc. (MKS Instruments) | US | NASDAQ:MKSI | unknown | not_checked |  |  |
| Ichor Holdings | US | NASDAQ:ICHR | unknown | not_checked |  |  |
| Ultra Clean Holdings | US | NASDAQ:UCTT | unknown | not_checked |  |  |
| Horiba Ltd (STEC) | Japan | TSE:6856 | unknown | keep_flagged |  |  |
| Fujikin Inc. | Japan | TSE:6405 | unknown | keep_flagged |  |  |
| Comet Holding AG | Switzerland | SIX:COTN | unknown | keep_flagged |  |  |
| TRUMPF Hüttinger | Germany | private | unknown | not_checked |  |  |
| Daihen Corp | Japan | TSE:6622 | unknown | keep_flagged |  |  |
| Azbil Corp | Japan | TSE:6845 | unknown | keep_flagged |  |  |
| CKD Corp | Japan | TSE:6407 | unknown | keep_flagged |  |  |
| Beijing Sevenstar Flow (subsidiary of Naura) | China | subsidiary | unknown | keep_flagged |  |  |
| Bronkhorst | Netherlands | private | unknown | not_checked |  |  |

### L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH (`semi-grade-acids-solvents-wet-chem`)

- Constraint: Multiple suppliers worldwide; purity is the barrier, not volume; HF links to the fluorspar chain.
- Substitution: No substitute for these chemicals in wet cleaning/etch; alternative chemistries (dry etch, ozone water, megasonic) reduce but do not eliminate use (Low; partial reduction only); Reclaimed/recycled solvents and acids (on-site purification) (Moderate for solvents like PGMEA/IPA; reduces purchased volume)
- Qualified makers: Unknown
- Concentration: Moderately concentrated in Japan, Korea, Taiwan, Germany and US specialists for the highest grades; Chinese share rising (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Stella Chemifa | Japan | TSE:4109 | unknown | keep_flagged |  |  |
| Kanto Denka Kogyo | Japan | TSE:4047 | unknown | keep_flagged |  |  |
| Soulbrain | South Korea | KRX:357780 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | not_checked |  |  |
| Mitsubishi Gas Chemical | Japan | TSE:4182 | unknown | keep_flagged |  |  |
| Tokuyama Corporation | Japan | TSE:4043 | unknown | not_checked |  |  |
| Merck KGaA / EMD Electronics | Germany | XETRA:MRK | unknown | not_checked |  |  |
| Avantor | US | NYSE:AVTR | unknown | keep_flagged |  |  |
| Entegris | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| Jingrui Electronic Materials | China | SZSE:300655 | unknown | not_checked |  |  |
| Fujifilm Electronic Materials |  | subsidiary | unknown | not_checked |  |  |
| Morita Chemical Industries | Japan | private | unknown | not_checked |  |  |
| Dongjin Semichem | South Korea | KRX:005290 | unknown | not_checked |  |  |
| Hansol Chemical, ENF Technology, Duksan, Foosung, Sinyang, Jiangyin Jianghua, Jiangyin Runma, Hubei Xingfa, Sanfu, Chang Chun Group, Formosa, Kanto-PPC, Linde, Honeywell, BASF, Sumitomo Chemical |  | unknown | unknown | not_checked |  |  |
| Kanto Chemical | Japan | TSE:4026 | unknown | drop |  |  |

### L4 Silane coupling agents and sizing chemicals for glass cloth finishing (`silane-sizing-chemicals`)

- Constraint: Not researched.
- Substitution: Different silane chemistries (amino vs epoxy vs styryl) from alternative makers (High for the chemical itself, but each change needs requalification of the cloth.)
- Qualified makers: unknown
- Concentration: Mature market with several large global makers; not a constraint.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Momentive Performance Materials (Silquest) | USA | private | unknown | not_checked |  |  |
| Evonik Industries (Dynasylan) | Germany | XETRA:EVK | unknown | keep_flagged |  |  |
| Dow (DOWSIL Z-series silanes) | USA | NYSE:DOW | unknown | keep_flagged |  |  |
| Wacker Chemie | Germany | XETRA:WCH | unknown | keep_flagged |  |  |

### L4 Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC (`spherical-silica-filler`)

- Constraint: Specialist makers (Denka, Admatechs, Tatsumori, Sibelco-type) per my knowledge; unverified
- Substitution: Spherical alumina or boron nitride for thermal conductivity (Partial. Alumina is already used alongside silica for heat-critical grades. It is more abrasive and denser, and it also needs low-alpha purity.); Irregular (crushed) fused silica (Low for HBM or fine-gap underfill. It is used in cheaper EMC but cannot reach the loading or flow needed.); Lower-filled unfilled epoxy (Not viable. It would fail on thermal expansion mismatch.)
- Qualified makers: unknown
- Concentration: Reportedly top three players hold about 57% share, with over 80% of high-purity capacity in three countries (market-report snippet, hypothesis). Japan dominates the premium end.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Denka Co., Ltd. | Japan | TSE:4061 | unknown | keep_flagged | Market-leading premium maker (hypothesis) |  |
| Admatechs Co., Ltd. | Japan | subsidiary | unknown | keep_flagged |  |  |
| Tatsumori Ltd. | Japan | private | unknown | not_checked |  |  |
| Micron Co., Ltd. (Nippon Steel Chemical & Material) | Japan | subsidiary | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Tokuyama Corporation | Japan | TSE:4043 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| Jiangsu Lianrui New Material Co. | China | SSE STAR:688300 | unknown | keep_flagged |  |  |
| Bestry (Anhui Estone Materials Technology, 壹石通) | China | SSE STAR:688733 | unknown | keep_flagged |  |  |
| Jiangsu Yoke Technology (雅克科技) | China | SZSE:002409 | unknown | keep_flagged |  |  |
| Fujian Yuanli Active Carbon / Yuanli Co. (元力股份) | China | SZSE:300174 | unknown | not_checked |  |  |
| NOVORAY | unknown | unknown | unknown | not_checked |  |  |
| Jiangsu Pacific Quartz Co. | China | SSE:603688 | unknown | drop |  |  |

### L4 Temporary bonding adhesives, release layers and glass/silicon carriers (`temporary-bonding-adhesives-carriers`)

- Constraint: Few specialist makers believed (Brewer Science, 3M, TOK, Nissan Chemical; glass carriers Corning, AGC, Schott); not verified
- Substitution: Tape-based or carrier-less thinning (e.g. Taiko-style ring grinding, thin-wafer support tape) (Works for moderately thin wafers; not for 30-50 micron TSV wafers handled through backside processing.); Inorganic release layers with IR laser through a silicon carrier (EVG LayerRelease) (Real alternative; changes who supplies the release layer (tool maker plus coating) but still needs adhesive and carriers.); Hybrid bonding / thinner-die schemes needing less handling (Does not remove thinning for HBM; low near term.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Brewer Science | US | private | unknown | not_checked |  |  |
| 3M | US | NYSE:MMM | unknown | keep |  |  |
| Tokyo Ohka Kogyo (TOK) | Japan | TSE:4186 | unknown | keep_flagged |  |  |
| Nissan Chemical Corporation | Japan | TSE:4021 | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Resonac Holdings | Japan | TSE:4004 | unknown | keep_flagged |  |  |
| Toray Industries | Japan | TSE:3402 | unknown | keep_flagged |  |  |
| Daxin Materials | Taiwan | TWSE:5234 | unknown | keep_flagged |  |  |
| Corning | US | NYSE:GLW | unknown | keep_flagged |  |  |
| AGC Inc. | Japan | TSE:5201 | unknown | keep_flagged |  |  |
| Nippon Electric Glass | Japan | TSE:5214 | unknown | keep_flagged |  |  |
| SCHOTT AG | Germany | private | unknown | not_checked |  |  |

### L4 TSV deep-silicon etch and copper plating/liner/CMP tools (`tsv-etch-plating-tools`)

- Constraint: Concentrated vendor set; lead times not found.
- Substitution: Hybrid bonding / direct copper bonding reduces micro-bumps but still needs TSVs in the stack (Not a substitute for TSVs; TSV tooling demand persists); Chinese domestic tools (AMEC, Naura, ACM) replacing Western tools inside China (Plausible within China only; reported domestic share of Chinese fab equipment 15-30% (hypothesis))
- Qualified makers: Unknown

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lam Research | US | NASDAQ:LRCX | unknown | keep |  |  |
| ACM Research | US/China ops | NASDAQ:ACMR | unknown | keep |  |  |
| Applied Materials | US | NASDAQ:AMAT | unknown | keep_flagged |  |  |
| Tokyo Electron | Japan | TSE:8035 | unknown | keep_flagged |  |  |
| AMEC (Advanced Micro-Fabrication Equipment) | China | SSE STAR:688012 | unknown | keep_flagged |  |  |
| Naura Technology | China | SZSE:002371 | unknown | keep_flagged |  |  |
| Hwatsing Technology (Beijing Huahaijingke) | China | public | unknown | keep_flagged |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged |  |  |
| SEMES | South Korea | subsidiary | unknown | keep_flagged |  |  |
| Plasma-Therm |  | private | unknown | not_checked |  |  |

### L4 TSV copper electroplating chemistry and precursors (`tsv-plating-chemistry`)

- Constraint: Not researched; overlaps deposition-precursors-targets and cmp-consumables
- Substitution: Alternative via metals or paste fill (tungsten CVD, conductive paste); and hybrid bonding reducing TSV count is not eliminating it (Low for HBM; copper plating is the mainstream route.)
- Qualified makers: At least 3 suppliers evidenced by their own materials (DuPont, BASF, Technic); more likely.
- Concentration: Believed concentrated in a handful of Western plating-chemistry houses (DuPont/Qnity, BASF, Technic, MKS/Atotech, Element Solutions); hypothesis, not measured.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Qnity Electronics (ex-DuPont electronics; DuPont TSV Copper) |  | NYSE:Q | unknown | not_checked |  |  |
| BASF |  | XETRA:BAS | unknown | keep_flagged |  |  |
| Technic Inc |  | private | unknown | not_checked |  |  |
| MKS Inc (Atotech) |  | Nasdaq:MKSI | unknown | keep_flagged |  |  |
| Element Solutions (MacDermid Alpha / Enthone) |  | NYSE:ESI | unknown | not_checked |  |  |
| Resonac / Dongjin Semichem / Merck KGaA / C. Uyemura / JCU / Soulbrain |  | unknown | unknown | not_checked |  |  |
| Entegris |  | NASDAQ:ENTG | unknown | drop |  |  |

### L4 UV-grade fused silica and calcium fluoride optical blanks (`uv-grade-fused-silica-caf2`)

- Constraint: Concentrated producers (Corning, Heraeus, Shin-Etsu, CaF2 growers); no shortage evidence found.
- Substitution: Fused silica replacing CaF2 in some KrF/ArF lens elements (Partial: used in many elements already, but CaF2 is still needed for colour correction at 193 nm and for 157 nm.); Mirror-based (reflective) EUV optics (EUV uses ULE glass substrates and multilayer mirrors, not these blanks; it does not replace DUV immersion for most layers.); Synthetic CaF2 from synthetic fluorite (Iwatani) in place of natural fluorspar (Raw-material substitute, not an optics substitute; cost is higher.)
- Qualified makers: unknown
- Concentration: Fused silica concentrated in Corning, Heraeus, AGC, Shin-Etsu Quartz and Tosoh. CaF2 concentrated in Nikon, Corning, Canon Optron and a few specialists. Hypothesis, not measured.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Corning Incorporated |  | NYSE:GLW | unknown | keep |  |  |
| Nikon Corporation |  | TSE:7731 | unknown | keep |  |  |
| AGC Inc. |  | TSE:5201 | unknown | keep_flagged |  |  |
| Tosoh Corporation |  | TSE:4042 | unknown | keep_flagged |  |  |
| Shin-Etsu Quartz Products (Shin-Etsu Chemical) |  | subsidiary | unknown | keep_flagged |  |  |
| Heraeus Covantics / Heraeus Quarzglas |  | private | unknown | not_checked |  |  |
| Canon Optron (Canon Inc.) |  | subsidiary | unknown | keep_flagged |  |  |
| JENOPTIK AG |  | Xetra:JEN | unknown | keep_flagged |  |  |
| Coherent Corp. |  | NYSE:COHR | unknown | not_checked |  |  |
| Fabrinet |  | NYSE:FN | unknown | not_checked |  |  |
| Fujian Castech Crystals |  | SZSE:002222 | unknown | not_checked |  |  |
| Intrinsic Crystal Technology Co Ltd |  | unknown | unknown | not_checked |  |  |
| Iwatani Corporation |  | TSE:8088 | unknown | drop |  |  |

### L4 Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion (`uv-nonlinear-crystals`)

- Constraint: Few makers (Castech, Coherent-owned and Japanese growers) and UV degradation limits crystal life; not verified.
- Substitution: CLBO instead of BBO for 193-266 nm (Already used where power and short wavelength matter; CLBO is hygroscopic and shorter-lived); KBBF or other deep-UV borate crystals (Not commercially scaled (KBBF is beryllium-based and restricted)); Excimer laser (193 nm) or direct diode / fiber-laser UV sources (Partial substitute for some inspection light sources, but with different noise and power)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fujian Castech Crystals (福晶科技) | China | SZSE:002222 | unknown | not_checked |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | not_checked |  |  |
| Oxide Corporation | Japan | TSE Growth:6521 | unknown | not_checked |  |  |
| Raicol Crystals | Israel | private | unknown | not_checked |  |  |
| Gamdan Optics, Crystech, Eksma Optics, Cristal Laser, Inrad Optics (private, various) | US/Europe | private | unknown | not_checked |  |  |

### L4 Low-damage UV optical coatings and precision polishing services (`uv-optical-coatings`)

- Constraint: Ion-beam sputtering and coating chambers are specialised; no data found.
- Substitution: In-house coating by tool maker (Zeiss, Nikon, Canon, KLA) (Already common for lithography; for inspection, vertical integration is possible but needs capital and know-how.); Different coating technology (ion-assisted evaporation, ALD) or reflective/all-mirror designs (Partial; IBS gives best density/low scatter at UV, ALD emerging for conformal layers.)
- Qualified makers: Unknown
- Concentration: Unknown; lithography optics coating is largely in-house at Zeiss, Nikon, Canon; inspection-grade UV coating likely a small set of specialist shops (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IDEX Corporation (Optical Technologies: Advanced Thin Films, CVI Laser Optics, Iridian, Micro-LAM) |  | NYSE:IEX | unknown | keep_flagged |  |  |
| Enpro Inc. (Advanced Surface Technologies: optical coatings) |  | NYSE:NPO | unknown | keep_flagged |  |  |
| Materion Corporation (Precision Optics segment) |  | NYSE:MTRN | unknown | keep_flagged |  |  |
| Coherent Corp. |  | NYSE:COHR | unknown | keep_flagged |  |  |
| Jenoptik AG | Germany | Xetra (Frankfurt):JEN | unknown | keep_flagged |  |  |
| Nikon Corporation | Japan | Tokyo:7731 | unknown | keep_flagged |  |  |
| Hoya Corporation | Japan | Tokyo:7741 | unknown | keep_flagged |  |  |
| Carl Zeiss SMT |  | private | unknown | not_checked |  |  |
| Edmund Optics |  | private | unknown | not_checked |  |  |
| Laser Components GmbH | Germany | private | unknown | not_checked |  |  |
| General Atomics |  | private | unknown | not_checked |  |  |
| Precision Optics Corporation |  | Nasdaq:POCI | unknown | drop |  |  |
| LightPath Technologies |  | Nasdaq:LPTH | unknown | drop |  |  |
| Zhejiang Crystal-Optech Co Ltd | China | Shenzhen:002273 | unknown | drop |  |  |
| Viavi Solutions |  | Nasdaq:VIAV | unknown | drop |  |  |

### L4 Pump lasers and diodes for DPSS UV lasers (`uv-pump-diodes`)

- Constraint: Several diode makers exist; no evidence of shortage.
- Substitution: Lamp pumping (flashlamps) (Obsolete for UV inspection, because noise and lifetime are worse); Fiber-laser or fiber-amplifier sources for 1064 nm followed by frequency conversion (Used in some 266 nm sources; still needs pump diodes, so no escape from the input); Different diode vendors (second sourcing) (Feasible but needs re-qualification)
- Qualified makers: Unknown
- Concentration: Fragmented; low-risk input with many diode suppliers

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep | Large cap |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | Large cap, vertically integrated |  |
| nLIGHT, Inc. | US | NASDAQ:LASR | unknown | keep_flagged | Small/mid cap |  |
| IPG Photonics | US | NASDAQ:IPGP | unknown | keep_flagged | Captive |  |
| Hamamatsu Photonics | Japan | TSE:6965 | unknown | keep_flagged | Mid/large cap |  |
| Han's Laser Technology | China | SZSE:002008 | unknown | keep_flagged | Mid cap |  |
| Focuslight Technologies | China | SSE STAR:688167 | unknown | keep_flagged | Small/mid cap |  |
| Wuhan Raycus Fiber Laser Technologies | China | SZSE:300747 | unknown | keep_flagged | Mid cap |  |
| Trumpf (including its diode and semiconductor laser unit) | Germany | private | unknown | not_checked |  |  |
| BWT Beijing Ltd. | China | private | unknown | not_checked |  |  |
| Everbright Photonics (Suzhou) | China | private | unknown | not_checked |  |  |

### L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools (`vacuum-pumps-abatement`)

- Content per parent: 1 or more pumps per process chamber.
- Constraint: Already a node in this chain; e-beam and X-ray tools need high vacuum
- Substitution: Qualified per tool; changing a pump needs requalification.
- Qualified makers: unknown
- Concentration: Edwards and Ebara lead; one report says the top five abatement players hold over 60% (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Edwards Vacuum | UK/Sweden | Nasdaq Stockholm:ATCO-A | unknown | keep_flagged | leader |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged | co-leader |  |
| Kashiyama Industries | Japan | private | unknown | not_checked |  |  |
| Pfeiffer Vacuum / Busch Group | Germany | private | unknown | not_checked |  |  |
| Leybold | Germany | subsidiary | unknown | keep_flagged |  |  |
| ULVAC Inc. | Japan | TSE:6728 | unknown | keep_flagged | niche |  |
| GST (Global Standard Technology) | South Korea | KOSDAQ:083450 | unknown | keep_flagged | top-five abatement |  |
| CS Clean Solutions | South Korea | public | unknown | keep_flagged |  |  |
| CECO Environmental | US | Nasdaq:CECO | unknown | drop |  |  |

### L5 Arc-fusion crucible moulding furnaces and graphite moulds/electrodes (`arc-fusion-crucible-furnaces`)

- Constraint: Mostly proprietary in-house tooling at crucible makers; not researched.
- Substitution: Alternative fusion routes (plasma or flame fusion, slip-cast/sintered fused silica) for non-critical outer layers or other crucible types (Low for semiconductor 300 mm crucibles; arc fusion is the standard (hypothesis))
- Qualified makers: unknown

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mersen S.A. | France | Euronext Paris:MRN | unknown | not_checked |  |  |
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | not_checked |  |  |
| Fangda Carbon New Material | China | SSE:600516 | unknown | not_checked |  |  |
| Shin-Etsu Quartz (Shin-Etsu Chemical) |  | subsidiary | unknown | not_checked |  |  |
| Japan Super Quartz Corp | Japan | subsidiary | unknown | keep_flagged |  |  |
| Jiangsu Pacific Quartz / Ferrotec / Heraeus / Momentive |  | unknown | unknown | not_checked |  |  |
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | drop |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | drop |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | drop |  |  |
| Graphite India Ltd | India | NSE:GRAPHITE | unknown | drop |  |  |

### L5 High-purity quartz sand / fused silica feedstock and silicon metal powder (`high-purity-quartz-silica-feed`)

- Constraint: Chain already maps Sibelco, The Quartz Corp and Jiangsu Pacific Quartz. Low-uranium and thorium feed is the real limit (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Graphene & Solar Technologies Ltd (Ausquartz) | US / Australia | OTC:GSTX | unknown | not_checked |  |  |
| Jiangsu Pacific Quartz (Shiying Gufen) | China | SSE:603688 | unknown | not_checked |  |  |

### L5 HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting) (`hpq-processing-equipment`)

- Constraint: Not researched; mostly custom plants.
- Substitution: Buy already-purified sand or synthetic silica instead of building a line (Synthetic fused silica (from silicon tetrachloride) avoids quartz ore but costs far more; used for the inner layer only in niche cases (hypothesis))
- Qualified makers: unknown
- Concentration: Process know-how is concentrated in the in-house lines of the few sand and crucible producers; machine suppliers are fragmented.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tomra Systems ASA (Tomra Mining sensor-based sorting) | Norway | Euronext Oslo:TOM | unknown | keep_flagged |  |  |
| Metso Corporation (Metso Outotec) | Finland | Nasdaq Helsinki:METSO | unknown | keep_flagged |  |  |
| FLSmidth & Co | Denmark | Nasdaq Copenhagen:FLS | unknown | keep_flagged |  |  |
| Prominetech (Chinese turnkey vendor) |  | private | unknown | not_checked |  |  |
| Lianyungang Hengpeng Machinery |  | private | unknown | not_checked |  |  |
| Steinert GmbH; Eriez Manufacturing; Sesotec; Redwave |  | private | unknown | not_checked |  |  |
| Sibelco; The Quartz Corp; Shin-Etsu Quartz; Heraeus; Momentive |  | private | unknown | not_checked |  |  |
| Binder+Co AG | Austria | Vienna:BNDR | unknown | drop |  |  |

### L5 Precision servo motors and encoders (Japanese) for scanners and tools (`precision-servo-motors-encoders`)

- Constraint: Parent node cites tool lead time rise to about 30 months from Japanese motor and servo shortage (hypothesis, ETNews via TrendForce)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Minebea Mitsumi | Japan | TSE:6479 | unknown | not_checked |  |  |

### L5 Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination) (`spruce-pine-hpq-ore`)

- Constraint: Near single-region source for semiconductor-grade sand; two producers; Helene shut both in 2024 (hypothesis from press).
- Substitution: Non-Spruce HPQ: Norway, Russia, Brazil, India, Madagascar, Australia, South Africa, Spain and Chinese deposits (Partial. Several produce good lower grades; the top inner-layer grade is still mostly Spruce Pine (hypothesis).); Synthetic fused silica made from silicon tetrachloride or silanes (Possible but costly and not used for large crucibles today (hypothesis).)
- Qualified makers: Two US Spruce Pine producers are reported (one reportedly closed in 2026), plus China's Pacific Quartz in-house.
- Concentration: Very concentrated at the top grade; Sibelco is dominant, with The Quartz Corp reportedly out in mid-2026 (unconfirmed).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Sibelco | Belgium / US | private | unknown | not_checked | Dominant semiconductor-grade source (hypothesis) |  |
| The Quartz Corp | US / Norway | private | unknown | not_checked |  |  |
| Jiangsu Pacific Quartz (Shiying Gufen) | China | SSE:603688 | unknown | keep_flagged |  |  |
| Graphene & Solar Technologies Ltd (Ausquartz) | US / Australia | OTC:GSTX | unknown | keep_flagged |  |  |
| Lianyungang Southeast Quartz | China | private | unknown | not_checked |  |  |
| Ferroglobe PLC | UK | NASDAQ:GSM | unknown | drop |  |  |

### L5 Synthetic silica (SiCl4 / sol-gel) for crucible inner layers (`synthetic-fused-silica-feed`)

- Content per parent: Inner layer of each crucible only, perhaps 1-3 mm of a roughly 10 mm wall; mass per crucible not found.
- Constraint: Alternative to natural sand; makers and volumes not found.
- Substitution: Natural high-purity quartz sand (Spruce Pine: Sibelco, The Quartz Corp) for the inner layer (The incumbent; cheaper and used for most crucibles. Synthetic is the hedge, not a replacement for the whole crucible.); Chinese high-purity quartz sand (e.g. Jiangsu Pacific Quartz) and Brazilian/Norwegian quartz (Improving but not shown at top-tier 300 mm grade at scale.); Synthetic silica from different routes (sol-gel vs SiCl4 flame vs silicon-alkoxide combustion) (All feasible; sol-gel synthetic powder is noted in patents as expensive, which is why it is limited to the inner surface.)
- Qualified makers: Unknown; likely 3-5 firms (Shin-Etsu Quartz, Heraeus, Tosoh, Sumco/JSQ, Momentive) (hypothesis)
- Concentration: Probably highly concentrated in Japan and Germany; no share data found (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Shin-Etsu Quartz Products (Shin-Etsu Chemical) | Japan | TSE:4063 | unknown | not_checked |  |  |
| Tosoh Corporation (Tosoh Quartz) | Japan | TSE:4042 | unknown | not_checked |  |  |
| SUMCO Corporation (Japan Super Quartz) | Japan | TSE:3436 | unknown | not_checked |  |  |
| Heraeus Covantics (Heraeus Quarzglas / Conamic) | Germany | private | unknown | not_checked |  |  |
| Momentive Technologies | US/Japan | private | unknown | not_checked |  |  |
| Corning Incorporated | US | NYSE:GLW | unknown | not_checked |  |  |
| AGC Inc. | Japan | TSE:5201 | unknown | not_checked |  |  |
| Nikon Corporation | Japan | TSE:7731 | unknown | keep_flagged |  |  |
| Jiangsu Pacific Quartz Co | China | SSE:603688 | unknown | not_checked |  |  |
| Hubei Feilihua Quartz Glass | China | SZSE:300395 | unknown | keep_flagged |  |  |
| Ferrotec Holdings (Ferrotec Quartz) | Japan | TSE:6890 | unknown | not_checked |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Accelerator wafer sort, final test, burn-in and system-level test (`accelerator-final-test`)

Claims by class: management_projection 3, hypothesis 8 | priority high

1. **Product**: Automatic test equipment (SoC testers), probe cards and wafer probers, test handlers, burn-in systems and system-level-test (SLT) cells, plus the outsourced test service run on them
2. **Demand growth to 2030**: Not found as a stated 2030 figure. Advantest plans SoC tester output of at least 5,000 units a year by March 2027, up from 3,000 in July 2025, with a mid-term plan to 7,500 and later 10,000 (about 3x on 2025 base). (Company capacity plan reported via search snippet; a second-hand estimate puts the 2025 tester market at about 9.0B USD, up 50%. Not opened.) [management_projection] <https://www.bloomberg.com/news/articles/2026-01-28/advantest-rushes-to-boost-ai-chip-tester-capacity-to-meet-demand>
3. **Makers**: 14 makers: 3 keep, 3 keep_flagged, 8 not_checked; listed: Advantest (TSE:6857), Teradyne (Nasdaq:TER), FormFactor (Nasdaq:FORM), Cohu (Nasdaq:COHU), Aehr Test Systems (Nasdaq:AEHR), inTEST Corp (NYSE American:INTT)
4. **Capacity**: Advantest SoC testers: about 3,000/yr (Jul 2025) rising to at least 5,000/yr by Mar 2027. Other makers' capacity unknown. (Search summary of Advantest statements; not read in a primary document.) [management_projection] <https://apps.digitimes.com/news/a20260129PD222/advantest-soc-ic-inspection-equipment-capacity-2027.html>
5. **Capacity expansions**: Advantest; SoC tester capacity from 3,000 to 5,000+ per year; adds +2,000 testers/yr; by March 2027; announced [management_projection] <https://apps.digitimes.com/news/a20260129PD222/advantest-soc-ic-inspection-equipment-capacity-2027.html>; Micronics Japan (TSE:6871); Expanded memory probe card production capacity; adds not stated; 2026; under_construction [hypothesis] <https://finance.matsui.co.jp/news/574963/index>
6. **Qualification and lead times**: Test programs and device-interface boards are written for one tester platform and qualified with each chip customer; probe cards are custom per die design and must be approved by the chip maker and foundry/OSAT; HBM and large-package probing needs high-frequency, high-current, thermally stable contact. Lead time for testers and probe cards not found.; lead time Unknown (testers reportedly capacity-limited, see shortage evidence) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm>
7. **Substitutes**: Switching tester platform (Advantest to Teradyne or vice versa): Possible but slow: test programs must be rewritten and correlated [hypothesis]; Wafer-level burn-in (Aehr) in place of package-level burn-in: Established for some devices; for large AI packages adoption is early [hypothesis]; Skipping SLT / relying on built-in self-test: Limited; SLT adds coverage that structural test misses [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Advantest is rushing to expand tester capacity; CEO reportedly called 5,000/yr the bare minimum [hypothesis] <https://www.bloomberg.com/news/articles/2026-01-28/advantest-rushes-to-boost-ai-chip-tester-capacity-to-meet-demand>; Shortage: Micronics Japan raised FY2026 guidance on memory probe card capacity expansion; Jan-Sep 2026 sales +62.6% y/y to JPY 81.96B; full-year sales guidance raised JPY 103.8B to 110B [hypothesis] <https://www.asset-alive.com/media/?p=108>; Pricing: Tester and probe-card makers show very high margins (MJC operating margin reported 32.8%), suggesting pricing power; not verified in primary filing [hypothesis] <https://www.asset-alive.com/media/?p=108>
9. **Inputs (suppliers to the makers)**: SoC automatic test equipment (testers) (equipment; constrained: yes); Probe cards and wafer probers (component; constrained: yes); HBM known-good-die, stack test and burn-in (process; constrained: unknown)
10. **Expansion equipment**: Test handlers, burn-in systems and SLT cells (equipment; constrained: unknown)

### L1 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) (`cowos-advanced-packaging`)

Claims by class: verified 1, management_projection 1, hypothesis 14 | priority high

1. **Product**: Packaged 2.5D accelerator modules: silicon (or RDL/bridge-based) interposer wafers with TSVs and multi-layer fine-pitch wiring, with compute and HBM dies attached by micro-bump chip-on-wafer bonding with underfill, then bonded to a large ABF organic substrate (CoWoS-S silicon interposer, CoWoS-R RDL, CoWoS-L local-silicon-interconnect bridges). Interposer sizes are multiples of the reticle (about 3.3x to 5.5x and rising). Alternatives with the same function are Intel EMIB/EMIB-T and Samsung I-Cube.
2. **Demand growth to 2030**: Reported CoWoS-class capacity roughly 70k wafers/month (wpm) end-2025 to about 120-140k wpm end-2026, with 260k wpm targeted by end-2028 (about 3.7x in three years); OSAT partners add about 50-60k wpm. Demand is reportedly still about 10-20% above supply. Nvidia alone reportedly booked about 800-850k CoWoS wafers for 2026. (Taiwanese and industry press and analyst estimates. TSMC does not publish CoWoS wafer capacity. Estimates vary (115k, 125k, 130k, 140k for end-2026), so a range is shown. The 2030 figure is an extrapolation and has no direct source.) [hypothesis] <https://trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028>
3. **Makers**: 8 makers: 3 keep, 4 keep_flagged, 1 not_checked; listed: TSMC (Taiwan Semiconductor Manufacturing Co.) (TWSE / NYSE:2330.TW / TSM), Amkor Technology (Nasdaq:AMKR), ASE Technology Holding (includes SPIL) (TWSE / NYSE:3711.TW / ASX), Siliconware Precision Industries (SPIL) (subsidiary), Intel Foundry (EMIB / EMIB-T / Foveros) (Nasdaq:INTC), Samsung Electronics (I-Cube, X-Cube) (KRX:005930.KS)
4. **Capacity**: TSMC in-house about 70k wpm end-2025, about 115-140k wpm end-2026 (estimates); plus about 50-60k wpm via OSAT partners; combined near 200k wpm per press. Intel EMIB-T projected at 15-20k CoWoS-equivalent wpm in 2027. (All figures are press and analyst estimates. No primary filing states wafers per month. TSMC's 20-F confirms it offers CoWoS and SoIC services but gives no capacity number.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>
5. **Capacity expansions**: TSMC; Total 2026 capex guided at US$52-56 billion; a large share goes to leading-edge and advanced packaging (CoWoS AP7 in Chiayi, Arizona packaging). The packaging share is not stated in the filing.; adds CoWoS to about 130k wpm end-2026 and about 260k wpm end-2028 (press); capex US$52-56 billion total 2026 (all uses); 2026-2028; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>; ASE / SPIL; Building their own chip-on-wafer lines and taking outsourced CoW work from TSMC, partly backed by AMD per reports; adds OSAT CoWoS-class about 50-60k wpm (press); capex unknown; 2026-2027; under_construction [hypothesis] <https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/>; Amkor; Advanced packaging expansion including a US facility in Arizona (not verified in this run); adds unknown; capex unknown; unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm>; Intel Foundry; EMIB-T packaging scale-up as an alternative to CoWoS; adds 15-20k CoWoS-equivalent wpm in 2027, 40-45k in 2028 (analyst projection); capex unknown; 2027-2028; announced [hypothesis] <https://wccftech.com/report-tsmc-to-double-cowos-capacity-by-2028-as-ai-chip-shortage-spills-over-to-rivals/>
6. **Qualification and lead times**: Each accelerator design is co-engineered with TSMC (interposer layout, bump map, HBM placement, thermal and warpage simulation, known-good-die test). Moving a design to another package house means requalifying the full stack (interposer, substrate, underfill, reliability). TSMC licenses WoS (back end) to Amkor, SPIL and ASE, and is now reportedly outsourcing more chip-on-wafer (CoW) front-end steps. Tool qualification of bonders and inspection tools at TSMC is lengthy.; lead time Equipment: 7-9 months from order to shipment per Taiwanese press (Digitimes); Unimicron's chairman says some key equipment has stretched to up to 30 months; thermo-compression bonders commonly cited at 12-18 months. A new CoWoS fab (AP7/Arizona) takes about 2 years to build. [hypothesis] <https://trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-20-material-gap-in-2027>
7. **Substitutes**: Intel EMIB / EMIB-T (silicon bridges embedded in the substrate instead of a full interposer), using Intel Foundry packaging: Real and growing; analysts project 15-20k CoWoS-equivalent wpm in 2027. Requires redesign and Intel packaging qualification; some customers reportedly evaluating. [hypothesis]; OSAT-built 2.5D and FOCoS-Bridge (ASE/SPIL), Amkor S-SWIFT/2.5D, Samsung I-Cube: Medium; already carries some AMD and ASIC volume. ASE's 20-F lists 2.5D/CoWoS/CoPoS/CoWoP offerings. Yield at the largest interposer sizes is less proven. [hypothesis]; Panel-level (CoPoS) and glass-core substrates to relieve the interposer and ABF limits: Roadmap, 2027-2029 timeframe, not yet a volume substitute. [hypothesis]; Monolithic larger dies with fewer memory stacks: Not feasible; reticle limit and HBM bandwidth need drive the packaging approach. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CoWoS supply-demand gap of about 20% in 2026, possibly narrowing to about 10%; Nvidia reportedly booked more than half of capacity (2026-08) [hypothesis] <https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/>; Shortage: TSMC reportedly raised CoWoS prices about 20% (2026) [hypothesis] <https://wccftech.com/tsmc-cowos-price-hike-20-percent-ai-gpu-asic-demand/amp/>; Shortage: TSMC's head of advanced packaging named memory and ABF substrates as key AI bottlenecks and warned ABF stays tight for years; a 5.5-reticle CoWoS reportedly passed 99% yield (2026-08) [hypothesis] <https://www.trendforce.com/news/2026/08/11/news-tsmcs-5-5-reticle-cowos-reportedly-tops-99-yield-flags-memory-abf-as-ai-bottlenecks/>; Shortage: Other filers say AI demand diverts wafer, substrate, memory and advanced packaging capacity, causing shortages, longer lead times and price rises for their parts (2026-04-15) [verified] <https://www.sec.gov/Archives/edgar/data/1119769/000117891326002118/zk2634939.htm>; Pricing: TSMC reportedly raised CoWoS prices about 20%; capacity is allocated to customers ahead of time, with Nvidia reportedly holding more than half (2026) [hypothesis] <https://wccftech.com/tsmc-cowos-price-hike-20-percent-ai-gpu-asic-demand/amp/>
9. **Inputs (suppliers to the makers)**: ABF build-up package substrates (large, high-layer-count) (component; constrained: yes); Silicon interposers and RDL (component; constrained: yes); Underfill and molding compounds (material; constrained: unknown); HBM memory stacks (component; constrained: yes)
10. **Expansion equipment**: Thermo-compression and chip-on-wafer bonders, hybrid bonders (equipment; constrained: yes); Advanced-packaging inspection and metrology (AOI, 3D, bump) (equipment; constrained: unknown); Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain) (equipment; constrained: unknown)

### L1 HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) (`hbm-stacking`)

Claims by class: verified 3, hypothesis 9, unknown 1 | priority high

1. **Product**: Known-good HBM stacks (HBM3E 8/12-high 24-36GB; HBM4 12-high 36GB, 16-high 48GB sampling) built from TSV DRAM dies thinned to roughly 30-50 micron (thickness figure from industry knowledge, hypothesis) on a logic base die, bonded by TCB (NCF or MR-MUF) and later hybrid bonding, with underfill and known-good-die/stack testing.
2. **Demand growth to 2030**: HBM market forecasts about $98-130B by 2029-2030 vs roughly $17-35B in 2024-2025 (about 30-40% CAGR); TrendForce expects HBM bit shipments +50-60% YoY in 2027 and still short of demand. Forecast range is wide and definitions differ (one outlier is about $10B). (Analyst/company forecasts via search snippets (Yole $17.4B 2024 to $98B 2030; Micron roughly $100B by 2028; SK hynix 30%/yr to 2030; Dell'Oro >$130B by 2029). Not opened as primary documents.) [hypothesis] <https://www.tomshardware.com/tech-industry/sk-hynix-projects-hbm-market-to-be-worth-tens-of-billions-of-dollars-by-2030-says-ai-memory-industry-will-expand-30-percent-annually-over-five-years>
3. **Makers**: 4 makers: 1 keep, 2 keep_flagged, 1 not_checked; listed: SK hynix (KRX:000660), Samsung Electronics (KRX:005930), Micron Technology (NASDAQ:MU)
4. **Capacity**: Unknown. No verified stack capacity (wafer starts/month) found. Micron states a new Singapore HBM advanced packaging facility (ground broken Jan 2025) will add meaningful capacity from early calendar 2027. Share by supplier: reports conflict; TrendForce-cited press says Samsung targets about 38% HBM share by end of 2026 after earlier SK hynix dominance of roughly 60-70%. (TSV/stacking capacity is not disclosed in filings found. Equipment base: about 50 TC bonder sets in use for HBM4 at SK hynix per Dec 2025 press.) [unknown] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>
5. **Capacity expansions**: Micron Technology; HBM advanced packaging facility in Singapore; adds unknown; capex not stated in passage found; Broke ground Jan 2025; added capacity beginning early calendar 2027; another fab cleanroom expansion with initial output late calendar 2028; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>
6. **Qualification and lead times**: Each stack must be qualified by the accelerator customer (Nvidia, AMD, Google/Broadcom etc.) on reliability, thermal, speed and power; the stack is also qualified together with the 2.5D packager. HBM4 needs a custom logic base die (TSMC logic process for some suppliers) so qualification now spans memory maker, foundry and packager. Each new bonder or underfill needs process qualification at the memory maker.; lead time Customer qualification of a new HBM generation typically 6-12+ months (hypothesis from press: Samsung HBM3E took more than a year to pass Nvidia; Samsung HBM4 qualified first for Rubin in 2026 per TrendForce). Bonder lead times unknown. [hypothesis] <https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/>
7. **Substitutes**: GDDR7 / LPDDR5X-based accelerator memory (e.g. inference cards): Feasible for inference and cheaper products, but far lower bandwidth density; not a substitute for frontier training GPUs [hypothesis]; Mass reflow molded underfill (MR-MUF, SK hynix) vs NCF with TCB (Samsung, Micron): alternative stacking processes: Already used in parallel; switching costs requalification and yield learning [hypothesis]; Hybrid bonding instead of TCB (mandatory later for 16-20+ high stacks): Hanmi has said TC bonders suffice for HBM4/HBM5; hybrid bonding timing uncertain 2027-2029 [hypothesis]; SRAM-heavy / wafer-scale designs (Cerebras, Groq) avoiding HBM: Niche; not a volume substitute [hypothesis]
8. **Shortage and pricing evidence**: Shortage: HBM and DRAM supply is constrained; TrendForce expects HBM suppliers to retain pricing power through 2027 with supply still short of demand. SK hynix reportedly shifted capacity to DDR5/LPDDR5 amid HBM4 delays. (2026-06-23) [hypothesis] <https://www.trendforce.com/research/download/RP260623IP3>; Shortage: Bonder equipment orders flowing to multiple vendors: SK hynix 44.2B won TC bonder order to Hanmi (Jun 2026); 7 systems to ASMPT with about 100 more mooted (Dec 2025); Hanwha supplying additional HBM4 TC bonders. Dual-sourcing driven by Hanmi-Hanwha patent suit. (2026-06) [hypothesis] <https://www.trendforce.com/news/2026/06/09/news-sk-hynix-reportedly-places-44-2bn-won-tc-bonder-order-with-hanmi-accelerating-hbm4-ramp-up/>; Shortage: Micron 10-K: HBM4 36GB 12-high in volume production in 2026; 48GB 16-high sampled; base logic die designed and made in-house. (2026-10-09) [verified] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>; Shortage: ASML says GPU logic and HBM are both growing fast and driving demand among customers. (2026-02-25) [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011377/asml-2025xannualxreportx.htm>; Pricing: Memory makers keep pricing power through 2027 per TrendForce (HBM supply short of demand) (2026-06-23) [hypothesis] <https://www.trendforce.com/research/download/RP260623IP3>
9. **Inputs (suppliers to the makers)**: Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D (material; constrained: yes); HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die (process; constrained: yes); Precision ceramic and quartz parts and electrostatic chucks (component; constrained: unknown)
10. **Expansion equipment**: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer (equipment; constrained: yes); Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM (equipment; constrained: yes); Wafer and mask inspection and metrology for yield (equipment; constrained: unknown); HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) (equipment; constrained: unknown)

### L1 Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) (`leading-edge-logic-fab`)

Claims by class: verified 4, management_projection 1, hypothesis 6 | priority high

1. **Product**: Processed 300 mm silicon wafers carrying the compute die at 5/4 nm (N4), 3 nm (N3) and, from late 2025, 2 nm (N2) class logic processes, using EUV lithography for the critical layers. Delivered as finished wafers (large reticle-size dies, roughly 800 mm2 for flagship GPUs) to the packager/test house, with known-good-die yield and low defect density.
2. **Demand growth to 2030**: Strong but not quantified from a primary source in this pass. Reported: Goldman Sachs expects data-center AI chips to exceed 40% of TSMC revenue by 2029; Morgan Stanley expects TSMC to lift its AI foundry growth outlook to 60-75%. TSMC says 2025 revenue grew 31.6% on advanced-node mix and wafer shipments and plans capex focused on N2/N3. (Analyst figures relayed by trade press; TSMC's own 2030 CAGR target not found in the one search allowed.) [hypothesis] <https://www.trendforce.com/news/2026/01/15/news-tsmc-flags-significantly-higher-capex-over-next-3-years-arizona-4th-fab-packaging-site-in-works/>
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Taiwan Semiconductor Manufacturing Company (TSMC) (TWSE / NYSE:2330 / TSM), Samsung Foundry (Samsung Electronics) (KRX:005930), Intel Foundry (Intel) (NASDAQ:INTC), SMIC (Semiconductor Manufacturing International Corp) (HKEX / SSE STAR:0981.HK / 688981.SS), TSMC (TWSE/NYSE:2330 / TSM)
4. **Capacity**: TSMC total capacity exceeded 17 million 12-inch-equivalent wafers in 2025 (all nodes, not only leading edge). Reported N2 target about 90,000 wafer starts per month by end-2026 (press, unconfirmed). Split by node for N4/N3 not found. (Total from TSMC 20-F (verified); N2 figure from press report.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>
5. **Capacity expansions**: TSMC; 2026 capex focus on N2 and N3 capacity incl. Fab 20, 21, 22 expansion; advanced packaging Fab 24; capex Guided USD 52-56 bn initially, later reported raised to USD 56-64 bn (press); 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>; TSMC; 2 nm entered volume production; 2025; completed [verified] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>
6. **Qualification and lead times**: Chip designer must license the foundry PDK, design to the node's rules, tape out masks, run test chips and risk production, then qualify yield and reliability. New design on a new foundry typically takes 1-2 years (map hypothesis); first-wafer-to-product at a node is roughly 3 months of cycle time per lot.; lead time About 3 months wafer cycle time; capacity booked a year or more ahead; new fab 2-3 years from groundbreaking. [hypothesis] <https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm>
7. **Substitutes**: Samsung Foundry SF2/SF3 or Intel 18A/14A as alternate sources for the compute die: Possible but requires a redesign and 1-2 years; neither has shown merchant AI GPU volume at scale (hypothesis). Ambarella 10-K says only a few foundries, including Samsung and TSMC, offer 4 nm or 2 nm. [hypothesis]; SMIC N+2 (7 nm-class) for China-market accelerators: Used for domestic Chinese AI chips at lower density and yield; capacity-limited by lack of EUV (hypothesis). [hypothesis]; Older nodes (7 nm/12 nm) at TSMC, GlobalFoundries, UMC: Lower performance per watt; fine for networking/inference chips, not flagship training dies. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Fabless customers report single-source dependence on TSMC for all advanced wafers (Credo exclusively TSMC in FY2026; GSI single-source TSMC). [verified] <https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm>; Shortage: Qualcomm lists TSMC, Samsung and GlobalFoundries as its primary foundries; only a few foundries offer 4 nm or 2 nm (Ambarella). [verified] <https://www.sec.gov/Archives/edgar/data/1280263/000119312526119321/amba-20260131.htm>; Pricing: TSMC 2025 revenue +31.6% driven mainly by ASP uplift from advanced-node mix and shipments (price/mix power). [verified] <https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm>
9. **Inputs (suppliers to the makers)**: 300 mm prime silicon wafers (material; constrained: unknown); Photomasks and reticles (component; constrained: unknown); EUV/ArF photoresists and process chemicals (chemical; constrained: unknown); Specialty and rare gases (material; constrained: unknown); CMP slurries and pads (chemical; constrained: unknown)
10. **Expansion equipment**: EUV lithography scanners, source, optics, masks (equipment; constrained: yes); Deposition, etch, CMP, clean, thermal tools (equipment; constrained: unknown); Wafer inspection and metrology (equipment; constrained: unknown); Ion implantation tools (equipment; constrained: unknown)

### L2 ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) (`abf-substrates`)

Claims by class: verified 2, hypothesis 17 | priority high

1. **Product**: Flip-chip BGA (FC-BGA) IC substrates for AI accelerators and CPUs: 10-20+ build-up layers, ABF dielectric on a T-glass-reinforced (low-CTE) BT or epoxy core, fine line/space of about 8-10 micron or finer, body sizes of 75 mm or more per side, with warpage control. Also substrates for the large 2.5D (CoWoS-class) package base and EMIB-type bridge packages.
2. **Demand growth to 2030**: Not found as a verified number. Press and analyst figures point to demand outrunning supply: an ABF supply gap of about 10% in 2H26 and about 20% in 2027 (Counterpoint, via press). Substrate makers are raising capex sharply (Ibiden about JPY 500B over FY26-28, Samsung Electro-Mechanics KRW 6.78T, Unimicron 2026 capex raised to above NT$53.7B). No 2030 unit or dollar forecast was verified. (Analyst gap figures reported by trade press, not the primary reports. Capex plans imply management expects strong growth but give no 2030 volume.) [hypothesis] <https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator>
3. **Makers**: 9 makers: 5 keep, 2 keep_flagged, 2 not_checked; listed: Ibiden Co., Ltd. (TSE:4062), Unimicron Technology Corp. (TWSE:3037), Nan Ya Printed Circuit Board Corp. (TWSE:8046), Kinsus Interconnect Technology Corp. (TWSE:3189), Samsung Electro-Mechanics (KRX:009150), LG Innotek (KRX:011070)
4. **Capacity**: Unknown in total. Not found as a verified figure. Ibiden says it will take high-end substrate key-process capacity to nearly 3x its 1H FY2024 level by end FY2028 (as reported). Samsung Electro-Mechanics and LG Innotek reported near 90% utilisation in 1H26. (Press-reported company plans, not read in primary filings.) [hypothesis] <https://uanalyze.com.tw/articles/2111553632>
5. **Capacity expansions**: Ibiden (TSE:4062); High-end CPU and GPU substrate expansions of about JPY 151B and JPY 171.5B. Three-year capex plan of about JPY 500B for FY2026-28. Reportedly weighing up to JPY 2 trillion more (unconfirmed). Most new capacity arrives around 2030.; adds Key-process high-end capacity nearly 3x the 1H FY2024 level by end FY2028 (reported); capex JPY 151B + JPY 171.5B announced; about JPY 500B FY26-28 (reported); up to JPY 2T (reported); FY2026-FY2030; announced [hypothesis] <https://www.trendforce.com/news/2026/12/01/news-ibiden-eyes-jpy-2t-expansion-more-capacity-for-intel-emib-taiwan-firms-could-win-more-nvidia-substrate-orders/>; Unimicron (TWSE:3037); 2026 capex raised from NT$34B to above NT$53.7B, with 80-85% of the increase for ABF substrates.; adds unknown; capex NT$53.7B+ (2026); 2026; announced [hypothesis] <https://www.trendforce.com/news/?p=67147>; Samsung Electro-Mechanics (KRX:009150); KRW 6.78T (about US$5B) to expand FC-BGA in Korea and Vietnam.; adds unknown; capex KRW 6.78T; announced Sept 2026 (reported); announced [hypothesis] <https://www.trendforce.com/news/?p=67147>; Ajinomoto (TSE:2802) - ABF film; At least JPY 25B by 2030 to raise ABF output about 50%. Land bought in 2026 for a third ABF site, with operations around 2032.; adds +50% by 2030 (reported); capex JPY 25B+ (to 2030); JPY 1.2B land; 2030 and about 2032; announced [hypothesis] <https://www.trendforce.com/news/2025/04/01/news-japanese-firm-ajinomoto-to-invest-jpy-25-billion-by-2030-to-expand-abf-production/>; Nittobo (TSE:3110) - T-glass cloth; New Fukushima line, about JPY 15B with a JPY 2.4B subsidy, output from early 2027. Total capacity up to about 3x. JPY 80B across Japan and Taiwan, with Taiwan doubling by March 2028.; adds up to 3x T-glass capacity (company claim, reported); capex JPY 15B (Fukushima); JPY 80B total; 2027-2028; under_construction [hypothesis] <https://udn.com/news/story/7240/8972038>
6. **Qualification and lead times**: Each substrate design is qualified by the chip designer and OSAT (for example Nvidia, TSMC, ASE) on warpage, yield, reliability and signal integrity. A switch of ABF or glass-cloth material needs re-qualification. Equipment orders for laser drilling, plating, lamination and inspection now take about 30 months to arrive.; lead time Equipment lead time reported at about 30 months, up from about 6 months. Qualification time for new substrate suppliers or materials was not found. [hypothesis] <https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/>
7. **Substitutes**: Glass-core substrates (glass instead of an organic core): Emerging, not at volume. It removes dependence on T-glass cloth but needs new equipment and new qualification, and it still uses ABF-type build-up layers. Pilot lines only; expected after 2027 (hypothesis). [hypothesis]; Alternative build-up films (Sekisui, Resonac, Taiyo-type dielectrics, Chinese ABF-like films): Possible at the margin. They are not qualified for the largest AI substrates, and Ajinomoto holds roughly 90% or more of the market (media estimates). [hypothesis]; Silicon interposer or bridge routing that reduces substrate layer count (EMIB, CoWoP, CoWoS-L): Shifts some wiring to silicon but still needs a large ABF substrate underneath. Does not remove the dependency. [hypothesis]; Non-T-glass low-CTE cloth (Q-glass or other low-CTE grades from other weavers such as Taiwan Glass or Chinese makers): Partial. Nan Ya is reported to weave about 20% of Nittobo-type glass cloth by 2027 under a shareholder letter. Chinese glass-cloth makers are not yet confirmed as qualified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ASE's 2025 20-F warns that ABF substrate may face a higher risk of supply shortages or longer lead times due to AI demand, difficult manufacturing and heavy capex. It also says IC substrates come from a limited number of suppliers (Kinsus, Nan Ya PCB, Unimicron). (2026-04-01) [verified] <https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm>; Shortage: Silicon Motion's 2025 20-F names T-Glass substrate shortages as a material risk to its SSD controller supply. (2026-04-30) [verified] <https://www.sec.gov/Archives/edgar/data/1329394/000119312526197184/d17718d20f.htm>; Shortage: Unimicron reportedly said T-Glass delays pushed out lead times for ABF substrates used in CoWoS. Counterpoint expects [withheld] QoQ substrate price rises in 1H26. Ajinomoto reportedly rations ABF to AI and high-spec customers and raised ABF film prices (reported at about 30%). (2026) [hypothesis] <https://dev.to/abc_8b09c7009ee0029b85665/ajinomoto-raises-abf-substrate-film-prices-30-as-ai-demand-extends-supply-gap-to-2027-l16>; Shortage: Substrate makers are raising prices. Digitimes reported in Feb 2026 that Unimicron raised substrate prices amid the fiberglass shortage. Nittobo reportedly plans no further T-glass price rises. (2026-08-06) [hypothesis] <https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/>; Shortage: Korean substrate makers are abandoning their debt-free rule to fund AI substrate expansion. (2026-07-21) [hypothesis] <https://en.sedaily.com/finance/2026/07/21/chip-substrate-makers-abandon-debt-free-rule-in-ai-fueled>; Pricing: Ajinomoto reportedly raised ABF film prices (about 30%) and its ABF margins are reported above 50%. This is the strongest pricing power in the chain. (2026-05-08) [hypothesis] <https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-¥1-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/>; Pricing: Substrate makers raised prices from July 2025, especially for T-glass BT, and further in 2026. (2025-07) [hypothesis] <https://counterpointresearch.com/de/reports/From-T-Glass-Crisis-Capacity-Erosion-The-Multi-Year-Substrate-Shortage>
9. **Inputs (suppliers to the makers)**: Low-expansion electronic glass cloth (T-glass) and glass yarn (material; constrained: yes); ABF insulating film and its epoxy, silica filler and resin inputs (material; constrained: yes); Copper foil, plating chemistry and drill/laser consumables (chemical; constrained: unknown)
10. **Expansion equipment**: FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI (equipment; constrained: yes)

### L2 HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die (`dram-die-fab`)

Claims by class: verified 3, hypothesis 6 | priority high

1. **Product**: Processed 300 mm DRAM wafers on 1-alpha/1-beta/1-gamma (1b/1c-class) nodes with EUV layers, yielding known-good DRAM core dies (16-24 Gb) and, for HBM4, a logic base die on an advanced CMOS or foundry logic node.
2. **Demand growth to 2030**: Not quantified from a verified source. Counterpoint (via search snippet) says Q3 2026 DRAM revenue rose nearly 5x year on year, approaching $200B annualised; HBM is the fastest-growing segment. No sourced 2030 figure found. (Single search snippet; industry forecasts of HBM TAM through 2030 not checked (search budget used).) [hypothesis] <https://www.counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b>
3. **Makers**: 8 makers: 3 keep_flagged, 5 not_checked; listed: SK hynix (KRX:000660), Samsung Electronics (KRX:005930), Micron Technology (NASDAQ:MU), TSMC (TWSE/NYSE:2330 / TSM), Nanya Technology (TWSE:2408), Winbond Electronics (TWSE:2344)
4. **Capacity**: Total HBM-grade DRAM wafer capacity not found. DRAM revenue share Q3 2026 (Counterpoint): Samsung 38%, SK hynix 29%, Micron 21%, CXMT 9%. (Revenue share used as a proxy; wafer-start capacity by maker not verified.) [hypothesis] <https://eetimes.itmedia.co.jp/ee/spv/2611/10/news019.html>
5. **Capacity expansions**: Micron; Shipping 1-gamma, its first EUV DRAM node, since 2025; HBM4 36GB 12-high in volume production in 2026 on 1-beta with in-house base die.; adds unknown; capex unknown; 2025-2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>; Veeco / memory customers; Veeco says it is production tool of record at a Tier 1 HBM customer accelerating investments in 2026 (evidence of HBM capex).; adds unknown; capex unknown; 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
6. **Qualification and lead times**: A new DRAM node must be yield-qualified internally, then each HBM generation must pass customer qualification (Nvidia, AMD, Google, Broadcom ASIC customers) on the stacked product; base die must meet JEDEC HBM4 interface and thermal specs. Lead time to build a new fab is multi-year (industry knowledge).; lead time 2-4 years for a new fab shell plus tool install and ramp (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>
7. **Substitutes**: Other memory (SRAM, GDDR, LPDDR, HBF/NAND-based) for part of AI memory: Partial and only at the margin; GDDR/LPDDR also use DRAM wafers so they do not escape the constraint. [hypothesis]; Foundry-built or SRAM on-package memory: Not quickly; capacity per dollar far lower. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: DRAM revenue up nearly 5x year on year in Q3 2026 on AI demand and pricing growth; HBM wafer-area intensity shifts capacity from standard DRAM (supply tightness). [hypothesis] <https://www.counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b>; Shortage: Micron 10-K notes customer purchases under long-term agreements can exceed production needs and raise customer inventories, i.e. long-term agreements exist in the market. [verified] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>
9. **Inputs (suppliers to the makers)**: 300 mm prime silicon wafers (material; constrained: unknown); EUV and ArF photoresists and high-purity process chemicals (chemical; constrained: unknown)
10. **Expansion equipment**: EUV lithography (scanners, optics, light source, mask blanks, pellicles) (equipment; constrained: yes); Deposition, etch, and capacitor-high-aspect-ratio process tools for DRAM (equipment; constrained: unknown); Wafer and mask inspection and metrology for yield (equipment; constrained: unknown)

### L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles) (`euv-lithography`)

Claims by class: verified 4, management_projection 1, hypothesis 12 | priority high

1. **Product**: Production EUV (13.5 nm) step-and-scan systems: low-NA (0.33) TWINSCAN NXE:3800E/3800F class at about 220 wafers per hour, and High-NA (0.55) TWINSCAN EXE:5000/5200B class. Each system includes Zeiss mirror-based projection optics and illuminator, a laser-produced-plasma tin source with CO2 drive laser and collector, and 300 mm wafer handling. Consumables and companion products: reflective masks built on low-thermal-expansion glass (ULE or similar) blanks with a roughly 40-pair Mo/Si multilayer plus absorber, and optional pellicles (membranes that protect masks).
2. **Demand growth to 2030**: ASML guided about 65 low-NA EUV systems shipped in 2026 (+45% on 2025). It plans +30% low-NA EUV and DUV immersion capacity in 2027 and is studying another +30% in 2028. It says planned 2027 and 2028 supply will fall short of customer demand, and some customers want to order for 2029 and 2030. Total 2026 net sales are guided at EUR 44-45bn versus EUR 32.7bn in 2025, which is about +36%. Units to 2030 are not stated, so extrapolation is a hypothesis. (ASML 6-K Q3 2026 states the 30% capacity plan and Q4/full-year guidance. The 20-F FY2025 says customers are interested in ordering for 2029-2030. The 65-unit figure comes from the secondary earnings-call summary found by web search, not a primary filing I read.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm>
3. **Makers**: 8 makers: 2 keep, 4 keep_flagged, 2 not_checked; listed: ASML Holding NV (Euronext Amsterdam / Nasdaq:ASML), HOYA Corporation (Tokyo Stock Exchange:7741), AGC Inc. (Tokyo Stock Exchange:5201), Lasertec Corporation (Tokyo Stock Exchange:6920), Mitsui Chemicals Inc. (Tokyo Stock Exchange:4183), Veeco Instruments Inc. (Nasdaq:VECO)
4. **Capacity**: ASML shipped about 44 low-NA EUV systems in 2024 and 2025 (hypothesis; not re-verified here) and guides about 65 for 2026. 2027 capacity is planned +30% over 2026, and a further +30% is being studied for 2028, which suggests roughly 85 units in 2027 and about 110 in 2028 if both happen (calculated from the 65-unit base, not a company figure). Meanwhile, the sole optics supplier Carl Zeiss SMT caps the total. Zeiss is adding about 25,000 m2 at Oberkochen, but the 2027 uplift is said to come from the existing footprint through cleanroom optimisation and shorter cycle times. High-NA volume is small (a few units per year), though customers have run more than 400,000 wafers on High-NA tools. (65 x 1.3 = 84.5 for 2027, and 84.5 x 1.3 = 110 for 2028. This applies the company's percentage plans to the secondary-source 2026 unit count. Mask blank and pellicle capacity are not disclosed.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>
5. **Capacity expansions**: ASML; Plans +30% low-NA EUV and DUV immersion capacity in 2027 and is investigating a further +30% in 2028; adds +30% in 2027; possible +30% in 2028; capex not stated; 2027-2028; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm>; Carl Zeiss SMT (Carl Zeiss AG, private foundation-owned); About 25,000 m2 of new production floor space at Oberkochen; first building opened July 2026; adds not stated; capex not stated; opened 2026-07; under_construction [hypothesis] <https://tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output>; AGC Inc.; Expanding production capacity for EUV photomask blanks at its Fukushima site; adds not stated; capex not stated; 2026 (reported); announced [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2512/17/news040.html>; Mitsui Chemicals; CNT EUV pellicle, aimed for use on NXE:3800F-class scanners around 2027; adds not stated; capex not stated; 2027 (targeted); announced [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2512/17/news040.html>
6. **Qualification and lead times**: A fab does not qualify a rival scanner, since only ASML sells one. The qualification path is node and process development: each scanner is installed over months, then its overlay, dose, defectivity and uptime are tuned per layer, and photoresist, mask and pellicle combinations must be co-qualified with ASML and the chipmaker. For mask blanks, the chipmaker and mask shop (TSMC, Intel, Samsung, Micron or merchant shops such as Photronics) qualify the blank on defect density, because any single multilayer defect prints; actinic (13.5 nm) blank and mask inspection is used for this. Pellicles must survive high-power EUV heating while staying transparent, which is why adoption is slow.; lead time Hypothesis from general knowledge: a new EUV scanner takes about 12-18 months from order to shipment, and Zeiss optics need multi-year build and metrology lead times. ASML says customers are asking to order for 2029-2030, consistent with multi-year visibility. Hoya or AGC blank qualification is typically 1-3 years (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>
7. **Substitutes**: Multi-patterning with 193 nm DUV immersion (ASML, Nikon) instead of EUV: Technically possible at N7 to N5 class with many more steps, but it is far more expensive, has lower yield and longer cycle time. It is not practical for N3/N2 GPU dies or 1b/1c DRAM at volume. This is a partial fallback only. [hypothesis]; Nanoimprint lithography (Canon) for some DRAM or NAND layers: Canon has shipped systems to Kioxia and others for NAND-like layers. It is not proven for logic or HBM-grade DRAM overlay requirements. Low feasibility near term. [hypothesis]; Alternative EUV sources or scanners (Chinese programmes, for example SMEE and a Huawei-linked effort; xFEL or synchrotron concepts; Substrate's X-ray lithography start-up): No production-ready alternative exists in the 2026-2030 window. Chinese efforts are reported to be at prototype or lab stage. Treat as unverified. [hypothesis]; Lasertec versus other options for inspection, and alternatives to pellicles (running pellicle-less): Pellicle-less operation is the current practice for most layers, accepted at a yield and productivity cost. Pellicles are an upgrade, not a hard requirement. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ASML states unit output is limited by Carl Zeiss SMT, its sole and exclusive optics supplier, and it would effectively cease to conduct business if Zeiss stopped supplying. [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>; Shortage: ASML expects 2027 and 2028 supply, as currently planned, to fall short of demand, so it is adding 30% capacity in 2027 and investigating another 30% in 2028. [management_projection] <https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm>; Shortage: Q3 2026 sales hit a record EUR 11.7bn with gross margin 57.5% and 113 new systems sold; Q4 is guided to EUR 14.2-15.2bn. Gross margin of about 57% at that scale points to strong pricing power. [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm>; Shortage: Veeco reports rising demand for ion beam deposition systems for EUV mask blanks, driven by AI, more EUV layers in logic and EUV adoption in DRAM and HBM. [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>; Shortage: The market data show AGC and Hoya together hold about 93% of EUV mask blank supply (secondary Japanese market report citing a 2026 EU assessment). [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2512/17/news040.html>; Pricing: ASML gross margin was 52.8% in 2025 and is guided to about 56% for 2026 at much higher volume, which shows pricing and mix power for a sole-source tool. High-NA systems are priced above EUR 350m each per widely published figures (hypothesis). (2026-02-25) [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>
9. **Inputs (suppliers to the makers)**: EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates (component; constrained: yes); EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector (component; constrained: yes); EUV mask blanks (multilayer-coated low-expansion glass) and pellicles (component; constrained: yes); Ultra-low-expansion glass and synthetic fused silica for masks and optics (material; constrained: unknown); EUV and ArF photoresists and high-purity process chemicals (chemical; constrained: unknown); Vacuum pumps, abatement and gas exhaust systems for fab tools (equipment; constrained: unknown); Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases (chemical; constrained: unknown); High-purity tin for droplet generators (raw_material; constrained: unknown; terminal: Refined metal, commodity input.)
10. **Expansion equipment**: Actinic EUV mask-blank and mask inspection tools (equipment; constrained: yes); Ion beam deposition tools for multilayer mirror coating on blanks (equipment; constrained: yes)

### L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) (`hbm-stack-test-burn-in`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Fine-pitch DRAM/HBM wafer probe cards (MEMS or vertical, multi-temperature), memory ATE testers, wafer-level and package-level burn-in systems, burn-in boards and sockets, stack-level test handlers and inspection.
2. **Demand growth to 2030**: Strong growth tied to HBM volumes; no company-quantified 2030 figure found (FormFactor 10-Q says DRAM probe card revenue rose on HBM designs for generative AI; Aehr 10-K calls HBM wafer-level burn-in a significant long-term opportunity. Web search snippet (Yole) says probe card demand is driven by high-end memory mainly HBM while burn-in interface boards grow slower.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm>
3. **Makers**: 18 makers: 4 keep, 7 keep_flagged, 7 not_checked; listed: FormFactor (NASDAQ:FORM), Advantest (TSE:6857), Teradyne (NASDAQ:TER), Aehr Test Systems (NASDAQ:AEHR), Cohu (NASDAQ:COHU), Micronics Japan (MJC) (TSE:6871)
4. **Capacity**: Unknown; not disclosed by makers (No maker states units/year capacity. Micronics Japan reported (search snippet) memory probe card sales at quarterly record, implying tight utilisation, unverified.) [unknown]
5. **Capacity expansions**: FormFactor; Restructuring of Probe Cards segment and agreement with Keystone Microtech for probe card technology; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm>
6. **Qualification and lead times**: Each probe card design is qualified by the memory maker for pad pitch, planarity, current, and multi-temperature operation; testers and burn-in systems qualified per HBM generation (HBM3E, HBM4). SK hynix and FormFactor presented multi-temperature HBM probing at SWTest 2026.; lead time Unknown; typically many months of customer qualification per generation (hypothesis) [hypothesis] <https://www.swtest.org/library/2026proc/pdf/M03_03_YANG_SWTest-2026.pdf>
7. **Substitutes**: Shift test steps between wafer-level and package-level, or system-level test after stacking: Partial; reduces probe load but raises scrap cost of bad stacks, so KGD test remains needed [hypothesis]; In-house test and built-in self-test in the DRAM die: Complements but does not replace external probing and burn-in [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Taiwan and Korea late entrants gaining probe card share and customer designs; probe card demand strong. No allocation or price increase found. [hypothesis] <https://www.trendforce.com/research/download/RP260626XO3>
9. **Inputs (suppliers to the makers)**: MEMS probe pins, ceramic and space-transformer substrates for probe cards (component; constrained: unknown); Burn-in boards and sockets (component; constrained: unknown)
10. **Expansion equipment**: Memory ATE test systems and wafer probers (equipment; constrained: unknown)

### L2 Ion implantation tools (`ion-implant`)

Claims by class: verified 1, hypothesis 2, unknown 1 | priority low

1. **Product**: Semiconductor ion implanters: vacuum beamline machines (high-current, medium-current, high-energy, plus SiC-specific) that ionize dopant gases or solids (boron, phosphorus, arsenic), accelerate them (hundreds of eV to ~8 MeV, microamp to milliamp beams) and implant them into 300 mm wafers with tight dose uniformity and low particle/metal contamination.
2. **Demand growth to 2030**: Unknown for implant alone; Axcelis guides to modest growth. Not quantified. (No primary source stating implant-tool TAM growth to 2030 was found; vendor market reports conflict. Demand follows leading-edge logic, DRAM/HBM and SiC power capex, with gate-all-around and backside power adding some implant steps (hypothesis).) [unknown] <https://www.itiger.com/news/1136252991>
3. **Makers**: 8 makers: 3 keep, 3 keep_flagged, 2 not_checked; listed: Axcelis Technologies (NASDAQ:ACLS), Applied Materials (NASDAQ:AMAT), Sumitomo Heavy Industries Ion Technology (SEN) (subsidiary), Nissin Ion Equipment (subsidiary), NAURA Technology Group (SZSE:002371), Hwatsing Technology (SSE STAR:688120)
4. **Capacity**: Unknown; no maker publishes unit capacity. A vendor report claims Applied sold 686 implanters in 2024 (hypothesis). (Only paid market-report snippet; not opened.) [hypothesis] <https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Ion-Implantation-Equipment-Semiconductors-42352980>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Tool-by-tool fab qualification of dose uniformity, particles, metal contamination and productivity; process of record lock-in at each node; multi-quarter evaluation (Axcelis reports Purion evaluation systems in the field at strategic customers). Sole-source or limited-source subcomponents have long lead times.; lead time Long component lead times cited by Axcelis; tool delivery lead time not stated [verified] <https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm>
7. **Substitutes**: Plasma doping / diffusion / epitaxial in-situ doping for specific layers: Partial and niche; implantation remains the principal doping step for transistor formation. Map record: no substitute. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Dopant source gases (BF3, PH3, AsH3, GeF4) (chemical; constrained: unknown); Graphite and tungsten beamline and ion-source parts (component; constrained: unknown); Vacuum pumps, high-voltage power supplies, magnets (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L2 Photomasks and reticles (EUV and DUV masks) and mask writing (`photomasks`)

Claims by class: verified 1, hypothesis 3 | priority medium

1. **Product**: Binary, attenuated phase-shift and EUV reflective masks on 6-inch-square (152 mm) quartz or low-expansion glass blanks, defect-inspected, with pellicle where used.
2. **Demand growth to 2030**: No primary-source figure found. Industry-report snippets imply roughly 4.5% annual growth, with EUV and high-end masks faster as layer counts rise. (Market-research snippets with conflicting market sizes; not opened.) [hypothesis] <https://newscast.jp/smart/news/9401436>
3. **Makers**: 12 makers: 6 keep, 1 keep_flagged, 5 not_checked; listed: Photronics Inc (Nasdaq:PLAB), Tekscend Photomask (ex Toppan Photomask) (Tokyo Stock Exchange:429A), Toppan Holdings (Tokyo Stock Exchange:7911), Dai Nippon Printing (DNP) (Tokyo Stock Exchange:7912), Taiwan Mask Corp (TWSE:2338), SK-Electronics (Tokyo Stock Exchange:6677)
4. **Capacity**: Unknown in aggregate. Photronics lists mask sites in Allen TX, Boise ID, Brookfield CT, Bridgend Wales, Cheonan Korea, Dresden, Hefei, Xiamen, Hsinchu and Taichung. (Photronics FY2025 10-K properties table; no total or share figures stated.) [verified] <https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each mask set is qualified per customer design and fab; leading-edge (28nm and below) work needs multi-beam or VSB e-beam writers, EUV blanks and actinic or e-beam inspection, and customer-specific defect specifications. Lead time unknown.; lead time Unknown; days to weeks per mask set (hypothesis). [hypothesis]
7. **Substitutes**: Maskless direct-write lithography: Not viable for volume leading-edge logic or HBM; used for prototyping and some FPD or packaging [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: EUV mask blanks and pellicles (material; constrained: yes); Ultra-low-expansion glass and fused silica (material; constrained: unknown)
10. **Expansion equipment**: E-beam mask writers (multi-beam and VSB) (equipment; constrained: yes); Mask inspection and repair tools (equipment; constrained: yes)

### L2 Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers (`silicon-interposer`)

Claims by class: verified 6, hypothesis 7 | priority high

1. **Product**: Passive (or lightly active) silicon wafers, 300 mm, built on mature-node (roughly 65 nm and coarser design rules) BEOL-style processing: 3 to 6 fine-pitch copper damascene RDL layers (sub-micron line/space), TSVs (roughly 5 to 10 micron diameter, high aspect ratio, copper-filled), micro-bumps/C4 pads, optionally deep-trench capacitors; reticle-stitched to interposer sizes of about 2x to 3.3x reticle (about 1,700 to 2,700 mm2 and beyond), then thinned and TSV-revealed. Organic RDL interposers (fan-out, CoWoS-R) and silicon bridges (CoWoS-L, EMIB) are variants.
2. **Demand growth to 2030**: Unknown directly. Interposer wafer demand tracks CoWoS-class output, which trade press says could roughly double again by 2028 (TSMC CoWoS capacity reported heading toward 130-140k wafers per month by end-2026). Interposer area per accelerator is also growing (larger reticle multiples), so wafer demand grows faster than accelerator units. No interposer-specific forecast found. (Inferred from CoWoS capacity reports; each CoWoS-S package consumes interposer area, so interposer wafers scale with CoWoS wafers. Search snippet only, not opened.) [hypothesis] <https://wccftech.com/report-tsmc-to-double-cowos-capacity-by-2028-as-ai-chip-shortage-spills-over-to-rivals/>
3. **Makers**: 9 makers: 3 keep, 4 keep_flagged, 2 not_checked; listed: TSMC (TWSE / NYSE:2330 / TSM), United Microelectronics Corp (UMC) (TWSE / NYSE:2303 / UMC), GlobalFoundries (NASDAQ:GFS), Vanguard International Semiconductor (VIS) (TWSE (Taiex-listed; TSMC affiliate):5347), SkyWater Technology (NASDAQ:SKYT), ASE Technology Holding (incl. SPIL) (TWSE / NYSE:3711 / ASX)
4. **Capacity**: No interposer-specific capacity figure found. Proxy: total CoWoS capacity reported at about 120-140k wafers per month at TSMC by end-2026, plus OSAT additions of 50-60k, near 200k per month industry-wide (June 2026 report). One interposer wafer is roughly needed per CoWoS-S wafer-equivalent, but larger interposers mean fewer packages per wafer, so this is not a unit count. UMC, VIS and GF volumes unknown; GF Malta ramp starts H1 2028. (Search-result summary of TrendForce and Digitimes capacity estimates; not primary sources.) [hypothesis] <https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/>
5. **Capacity expansions**: GlobalFoundries; US-based silicon interposer production for TSMC CoWoS at Malta, NY, $2B multi-year manufacturing agreement (reported five-year initial term, framework for further expansion); adds Unknown; capex Contract value $2 billion (revenue to GF, not capex). GF capex not stated here.; Agreement October 2026; volume ramp reported H1 2028; announced [verified] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm>; UMC; 2.5D Si interposer with deep trench capacitors shipped to major customers; active TSV-middle interposer in customer validation; adds Unknown; capex Unknown; 2025-2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm>; SkyWater Technology; Florida fab (acquired from Infineon-era Osceola site) adds interposer technology licensed from IMEC, aimed at US advanced packaging; adds Unknown; capex Unknown; 2025; announced [verified] <https://www.sec.gov/Archives/edgar/data/1819974/000181997425000010/skyt-20241229.htm>
6. **Qualification and lead times**: Design-specific: each interposer is tied to a customer package (GPU plus HBM layout), so a second source must reproduce the same wiring masks, TSV and micro-bump geometry and then pass chip-on-wafer assembly yield and reliability (thermal cycling, warpage) with TSMC. UMC says its 2.5D interposer wafers are shipping to major customers and its active interposer is still being validated with multiple customers. GF is a subcontractor making customer-specific designs for TSMC, not a free-standing merchant.; lead time Not stated in sources. GF deal signed October 2026 with volume ramp expected H1 2028, implying about 18 to 24 months from contract to volume (from trade press). Qualification time unknown. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm>
7. **Substitutes**: Silicon bridges / local silicon interconnect (CoWoS-L, Intel EMIB, Amkor S-SWIFT-style): small silicon pieces embedded in organic or RDL material instead of one full-size interposer: Already in volume (Blackwell uses CoWoS-L). Cuts silicon area but still needs silicon bridge dies and RDL, so it shifts rather than removes the dependency. [hypothesis]; Organic / molded RDL interposers and fan-out (CoWoS-R, InFO, FOCoS, Amkor fine-line RDL or molded interposer): Workable for lower I/O density; Amkor and ASE show these in filings. Less dense than silicon, so not yet a drop-in for top GPU+HBM stacks. [verified]; Glass-core interposers and panel-level substrates (SCHMID/TRUMPF glass process, panel-level fan-out): Development stage per SCHMID 20-F ('in the future'); not a 2027-2028 volume substitute. [verified]; 3D stacking without an interposer (SoIC, hybrid bonding, Foveros): Applies to logic-on-logic, not to attaching HBM at present; complements rather than replaces. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: TSMC is shifting interposer production to partners: VIS (existing outsourcing relationship confirmed in a TSMC 6-K), UMC, and now GlobalFoundries ($2B). Outsourcing of capacity is itself evidence that in-house interposer capacity is tight. (2026-05-15) [verified] <https://www.sec.gov/Archives/edgar/data/1046179/000104617926000280/tsmctosell81ofvanguardinte.htm>; Shortage: CoWoS supply-demand gap about 20% in 2026 per one report, expected to narrow to about 10% by end-2026 per another; sources conflict. (2026-08-05) [hypothesis] <https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands>; Pricing: No interposer-specific price increases found. Pricing power sits in TSMC's CoWoS service as a whole; reports say CoWoS-L is fully booked and OSATs are stepping up. The $2 billion, five-year GF deal indicates committed volume, which is a form of long-term agreement. (2025-12-08) [hypothesis] <https://www.trendforce.com/news/2025/12/08/news-tsmcs-cowos-l-s-reportedly-fully-booked-osat-partners-step-up-with-ases-cowop-in-focus>
9. **Inputs (suppliers to the makers)**: 300 mm prime silicon wafers (material; constrained: no); CMP slurries and pads for copper damascene (chemical; constrained: unknown); Copper plating chemistry, barrier/seed targets (Ta, Ti, Cu) (material; constrained: unknown); i-line/KrF photoresists and thick resists (chemical; constrained: unknown); Polyimide/PBO and low-k dielectric films for RDL (chemical; constrained: unknown)
10. **Expansion equipment**: i-line/KrF steppers and scanners with large-field stitching for interposer wiring (equipment; constrained: unknown); Deep silicon etch, TSV copper electroplating and PVD tools (equipment; constrained: unknown); Wafer thinning, grinding, temporary bonding/debonding (equipment; constrained: unknown)

### L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer (`tc-hybrid-bonders`)

Claims by class: verified 1, hypothesis 11 | priority high

1. **Product**: Die-to-die and die-to-wafer bonding tools: fluxless or NCF-compatible thermo-compression bonders (heated head, force control, about 1 micron placement, multi-head for throughput) for 8-16 high DRAM stacks, plus hybrid (Cu-Cu direct) bonders in cleanroom-class modules with plasma activation for HBM4E/5 and chip-on-wafer 3D integration.
2. **Demand growth to 2030**: TC bonder market about $759M (2025) to $1.6B (2028), roughly 30% CAGR (ASMPT view as relayed by press); hybrid bonder market reported near $2B by 2028; hybrid bonding share of 2.5D+3D interconnects rising to about 12% by 2030 (Camtek, citing industry data) (Press and vendor investor-deck figures; I could not open primary ASMPT documents. Besi reports hybrid-bonding orders in the first nine months of 2026 more than doubled the full-year 2025 level (Reuters via search snippet).) [hypothesis] <https://www.asiae.co.kr/en/article/2025071513415370851>
3. **Makers**: 8 makers: 1 keep, 6 keep_flagged, 1 not_checked; listed: Hanmi Semiconductor (KRX:042700), ASMPT (HKEX:0522), BE Semiconductor Industries (Besi) (Euronext Amsterdam:BESI), Kulicke & Soffa (NASDAQ:KLIC), Hanwha Semitech (subsidiary), SEMES (subsidiary)
4. **Capacity**: Unknown. Not published as unit output per year. Indicators: SK hynix reportedly runs about 50 TC bonder sets for HBM4, about half ASMPT; Besi reports a hybrid-bonder installed or ordered base above 215 systems across 23 customers. (Press-reported; no maker discloses annual tool output.) [hypothesis] <https://www.trendforce.com/news/?p=65805>
5. **Capacity expansions**: Applied Materials / Besi; Applied entered an accelerated share purchase to raise its Besi stake to about 20 percent; Besi joins Applied's EPIC Center as innovation partner; co-innovation extended beyond hybrid bonding to new interconnect architectures; Nov 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm>; Hanmi Semiconductor; Reportedly eyes first TC bonder deliveries for high-bandwidth flash (HBF) in 2H26 and hybrid bonders by 2027; 2H26-2027; announced [hypothesis] <https://www.trendforce.com/news/2026/06/05/news-hbf-opens-new-equipment-race-hanmi-semiconductor-reportedly-eyes-first-tc-bonder-deliveries-in-2h26/>
6. **Qualification and lead times**: Memory makers qualify a bonder on their own HBM line (yield, alignment, throughput per hour, warpage and void control), usually after a joint-development phase on the specific NCF/underfill and die thickness. The tool and the NCF material are co-qualified, and each HBM generation (HBM4 at 16-high, HBM4E) requires re-qualification. Hybrid bonders additionally need CMP-flat wafers, plasma activation and cleanroom-class particle control.; lead time Hypothesis: many months to 2 years for customer qualification; tool delivery likely several months. Not verified. [hypothesis] <https://www.trendforce.com/news/2025/04/24/news-hanmi-semiconductor-reportedly-sees-strong-tc-bonder-demand-from-micron-chinese-clients/>
7. **Substitutes**: Mass reflow with molded underfill (MR-MUF, SK hynix) uses a different bonder/reflow flow and less TCB reliance: Already used at SK hynix for HBM3E, with TCB for HBM4 reported; partial substitute [hypothesis]; Hybrid bonding replacing TCB at HBM4E/HBM5: Shifts demand between makers (Besi, Applied, ASMPT) instead of removing the tool class; Hanmi says TC bonders suffice for HBM4/5, so timing is uncertain [hypothesis]; Fewer-high stacks or alternative memory (e.g. HBF): Does not remove the need for bonders [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Hanmi held about 71.2% of HBM TC bonder revenue through Q3 2025 (TechInsights as cited by Hanmi); SK hynix reportedly dual-sourcing to ASMPT, which reportedly received an order for seven two-head TCB systems. (2025-12-22) [hypothesis] <https://view.asiae.co.kr/en/article/2025122209224722092>; Shortage: Hanmi sued Hanwha Semitech over TCB patents (Dec 2024); Hanwha countersued and sought invalidation; analysts see dual sourcing pressure. (2025-07-15) [hypothesis] <https://www.asiae.co.kr/en/article/2025071513415370851>; Shortage: Besi Q3 2026 orders rose 96% year on year to EUR 342.6M; Applied Materials to raise its Besi stake from about 9% to about 20% via an accelerated share purchase (pending antitrust review). (2026-10-27) [hypothesis] <https://www.trendforce.com/news/2026-10-27/news-applied-materials-to-double-besi-stake-to-20-on-hybrid-bonding-demand-pending-u-s-antitrust-review/>; Pricing: Hanmi record sales in 2025 and a dominant TCB share suggest pricing power; no price-increase data found (2026-02-09) [hypothesis] <https://view.asiae.co.kr/en/article/2026020908430125470>
9. **Inputs (suppliers to the makers)**: Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders (component; constrained: unknown); Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling (component; constrained: unknown); Machine vision, alignment optics and lasers/cameras (component; constrained: unknown); Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures (component; constrained: unknown)
10. **Expansion equipment**: Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology (process; constrained: yes)

### L2 Wafer and mask inspection and metrology for yield (`wafer-inspection-metrology`)

Claims by class: verified 2, hypothesis 7, unknown 1 | priority high

1. **Product**: Production inspection and metrology systems: brightfield/darkfield patterned-wafer defect inspectors (DUV/broadband), e-beam inspection and CD-SEM review tools, optical CD (scatterometry) and film thickness metrology, overlay metrology, actinic and non-actinic mask/blank inspectors, and advanced-packaging 2D/3D inspection and metrology (bumps, hybrid bond, TSV, void). Delivered as cleanroom tools with embedded defect-classification software and fab-wide data analytics; roughly 20-23% of vendor revenue is recurring service.
2. **Demand growth to 2030**: Market above $18B in 2025 after about 15% growth; KLA guides process control systems to grow more than 20% in 2026; Onto guides about 30% revenue growth in 2026; Camtek sees HBM/advanced-packaging inspection TAM above $2B in 2027. No 2030 figure found. (Yole figure and company guidance came from web-search snippets, not opened documents. Direction (process-control intensity rising faster than WFE) is consistent across sources. Camtek 20-F states AI-related products (~50% of its revenue) drive its expected growth.) [hypothesis] <https://www.yolegroup.com/press-release/15-in-2025-metrology-inspection-accelerate-semiconductor-innovation/>
3. **Makers**: 11 makers: 7 keep, 2 keep_flagged, 2 not_checked; listed: KLA Corporation (NASDAQ:KLAC), ASML (HMI e-beam, YieldStar optical metrology) (NASDAQ/Euronext Amsterdam:ASML), Applied Materials (NASDAQ:AMAT), Onto Innovation (NYSE:ONTO), Nova Ltd. (NASDAQ and TASE:NVMI), Camtek Ltd. (NASDAQ and TASE:CAMT)
4. **Capacity**: No unit capacity published. Production is low-volume, build-to-order assembly of a few hundred to low thousands of tools per year across vendors. Market value is roughly $18B+ (2025). (Vendors do not disclose unit output. Camtek states its sole integration facility for most lines is in northern Israel (single-site concentration).) [unknown] <https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm>
5. **Capacity expansions**: Camtek; Acquired FRT (metrology, advanced packaging and SiC) to extend 3D metrology; no specific capacity expansion capex found; completed [verified] <https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm>
6. **Qualification and lead times**: Tool must be qualified in the fab's process of record: matched sensitivity and capture rate on the customer's defect-of-interest, recipe matching tool-to-tool, integration with fab MES and yield software. Advanced-packaging tools are qualified per OSAT/HBM maker (e.g. Dragonfly G5 qualified at a 2.5D logic and an HBM customer). Customers (TSMC alone >10% of KLA revenue) co-develop for node transitions.; lead time Not found in filings; typical new-node evaluation 6-18 months plus tool delivery of several months (hypothesis). KLA warns supplier sole-source parts and lead times can lengthen. [hypothesis] <https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm>
7. **Substitutes**: Electrical test / in-line parametric and yield-learning from sort data (PDF Solutions style): Complements but cannot replace physical inspection; feedback is too slow and cannot localise defects. [hypothesis]; Domestic Chinese inspection tools (Skyverse, RSIC, others) for non-leading-edge nodes: Partial for mature nodes; not shown viable at 3-5 nm or for HBM-class production. Unverified in this research. [hypothesis]; Optical scatterometry vs. CD-SEM vs. X-ray metrology, e-beam vs. optical: Techniques are complementary per step; switching is a re-qualification, not a drop-in. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Camtek received orders/forecast from two HBM makers for 3D metrology and 2D inspection worth over $260M across 2026-27; Onto reported a >$240M volume agreement from a leading HBM maker for Dragonfly (snippets). (2026) [hypothesis] <https://en.globes.co.il/en/article-1001485409>; Shortage: Camtek 20-F states increased demand from AI/HBM/advanced packaging investment; Nova says ~50% of revenue supports AI applications. (2026-03) [verified] <https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm>; Pricing: KLA reported to hold dominant share and rising share as AI chip complexity raises process-control intensity (estimates 53% to 74% by definition). No explicit price increases found. (2026-05) [hypothesis] <https://247wallst.com/technology-3/2026/05/04/kla-is-gaining-share-as-ai-chip-complexity-drives-up-yield-costs/>
9. **Inputs (suppliers to the makers)**: Precision DUV/UV optics, lasers and light sources for inspection tools (component; constrained: unknown); High-speed TDI/CMOS image sensors and GPU compute for defect classification (component; constrained: unknown); Electron-beam columns, multibeam sources and SEM components (component; constrained: yes); Ultra-precise air-bearing wafer stages and vibration isolation (component; constrained: unknown); Vacuum pumps, abatement and gas exhaust systems (equipment; constrained: unknown)
10. **Expansion equipment**: Calibration wafers, defect standards and reference materials (material; constrained: unknown)

### L2 Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain) (`wet-process-grinding-equipment`)

Claims by class: hypothesis 7 | priority medium

1. **Product**: Single-wafer spin cleaners/etchers, automated wet benches, wafer grinders/thinners, temporary bonding/debonding tools, dispensers and die-attach/film tools, laser tools, and bake/curing ovens used in CoWoS-class 2.5D packaging lines (300 mm wafers, interposers, chip-on-wafer).
2. **Demand growth to 2030**: Strong but unquantified for this equipment class; CoWoS capacity reported rising from ~670k wafers/yr (2025) to ~1M (2026), +49% (Taiwanese press via search snippet; no primary-source figure for equipment spend found. TSMC also says capex shifts toward CoPoS (panel) with volume in 2028, which would need new tool types.) [hypothesis] <https://www.businesstoday.com.tw/article/category/183008/post/202604240043/>
3. **Makers**: 18 makers: 8 keep_flagged, 10 not_checked; listed: Grand Process Technology (弘塑) (TPEx:3131), Scientech (辛耘企業) (TWSE:3583), All Ring Tech (萬潤科技) (TPEx:6187), Gallant Precision Machining / GPM (志聖工業) (TWSE:2467), Gallant Micro Machining / Gallant (均豪精密 5443; 均華精密 6640) (TPEx:5443 / 6640), Disco Corporation (TSE:6146)
4. **Capacity**: Unknown; Grand Process reportedly shipped 170-200 tools in 2025, up 70-100% vs 2024 (Analyst commentary in Taiwanese press snippet; not from company filings.) [hypothesis] <https://www.ctee.com.tw/news/20250610701422-430205>
5. **Capacity expansions**: TSMC (customer); CoWoS capacity roughly 670k to 1M wafers/yr 2025 to 2026, driving tool orders; announced [hypothesis] <https://www.businesstoday.com.tw/article/category/183008/post/202604240043/>
6. **Qualification and lead times**: Tool qualification on TSMC lines (process-of-record, particle/defect and thin-wafer handling performance); many Taiwan vendors sit in TSMC's equipment alliances such as G2C+ (GPM named as member in press).; lead time Unknown; press says Grand Process orders booked into 2026 [hypothesis] <https://technews.tw/2024/10/18/cowos-equipment-factory/>
7. **Substitutes**: Imported tools from Disco, Screen, TEL, EV Group, SUSS, ACM Research instead of Taiwanese vendors: High for grinding (Disco dominant) and wet cleaning; localisation is a TSMC preference, not a technical limit [hypothesis]; Panel-level (CoPoS) lines reuse some wet/dispense tool types but need panel-format versions: Medium; new tools needed from ~2028 [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Taiwanese press reports equipment orders are waiting on TSMC allocation and Grand Process order book extends through 2026; vendors' own backlog not verified [hypothesis] <https://www.ctee.com.tw/news/20250610701422-430205>
9. **Inputs (suppliers to the makers)**: Diamond grinding wheels, back-grind tapes (component; constrained: unknown); Laser sources and air-bearing stages for debond and grinding (component; constrained: unknown); Semiconductor-grade acids and solvents (chemical; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) (`wfe-deposition-etch-cmp`)

Claims by class: hypothesis 9, unknown 1 | priority high

1. **Product**: Production-grade, automated single-wafer and batch process tools for 300 mm wafers: CVD/PECVD/ALD and PVD thin-film deposition chambers, electroplating, plasma etch (conductor, dielectric, high-aspect-ratio and atomic-layer etch), CMP polishers with post-CMP clean, single-wafer and batch wet clean, and furnaces/anneal. Each tool is a vacuum or wet platform with chambers, robots, gas/chemical delivery, RF power and software, qualified on a customer's specific process recipe to atomic-level uniformity and defect specs.
2. **Demand growth to 2030**: Total wafer fab equipment (WFE) market grows from about $115-120B (2025, hypothesis) to roughly $144B in 2026 and about $200B by 2028 per SEMI's mid-2026 outlook; deposition and etch are about 40-45% of WFE (hypothesis from supplier mix). A 2030 figure was not found; extrapolation is hypothesis. (SEMI forecast snippets (search result, not opened): WFE +23.1% to $143.9B in 2026, +21.8% in 2027, +14.1% in 2028 to $200B; earlier Dec 2025 SEMI forecast was lower ($135B in 2027). Lam guided 2026 WFE about $140B with upside bias. Lam's own 10-Q lists risk 'growth of deposition and etch intensity' as a driver.) [hypothesis] <https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports>
3. **Makers**: 36 makers: 3 keep, 19 keep_flagged, 14 not_checked; listed: Applied Materials (NASDAQ:AMAT), Lam Research (NASDAQ:LRCX), Tokyo Electron (TSE:8035), ASM International (Euronext Amsterdam:ASM), Kokusai Electric (TSE:6525), Ebara Corporation (TSE:6361)
4. **Capacity**: Not published by tool makers; industry is built to order. Order of magnitude: the three leaders ship thousands of chambers per year; no verified unit capacity found. Lead constraint is subsystem supply, not final assembly. (Tool makers do not disclose unit capacity. Ichor 10-K says five companies account for over 70% of all WFE revenues (verified, concentration only).) [unknown] <https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm>
5. **Capacity expansions**: Lam Research / Applied Materials / Tokyo Electron; Expanded manufacturing and R&D sites (Lam Malaysia, Applied EPIC Center in Silicon Valley, TEL new Miyagi/Kumamoto plants) to meet higher WFE spending; details from memory, not verified in this pass; unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm>; Mixed (SEMI); WFE spend forecast raised through 2028 to about $200B, which is the demand signal behind expansions; announced [hypothesis] <https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports>
6. **Qualification and lead times**: A new tool or chamber is qualified step-by-step on the customer's own process: process-of-record recipe transfer, film/etch uniformity, particle and defect counts, matching across chambers, then high-volume reliability (mean time between cleans, uptime). A new supplier typically wins a single non-critical layer first. Leading-edge logic/DRAM adoption is a multi-year, tool-by-tool design win.; lead time Tool order-to-delivery roughly 6-12 months (hypothesis); process qualification 1-3 years for a new layer at a new supplier (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm>
7. **Substitutes**: Chinese domestic tools (Naura, AMEC, Piotech, ACM Shanghai, Hwatsing) for mature and increasingly 7nm-class nodes inside China: Feasible only inside China and for non-leading-edge layers; export controls bar them from TSMC-class Western supply chains and they lack proven leading-edge ALD/etch yield (hypothesis) [hypothesis]; Korean makers (Wonik IPS, Jusung, PSK, Eugene, TES) for memory and mature logic: Real for Samsung and SK hynix on specific layers (CVD, strip, selective epitaxy, clean); not for EUV-era logic critical etch [hypothesis]; Alternative process routes (area-selective deposition, new etch chemistries): Shifts spending between tool types, does not remove the need for the tools [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Subsystem makers (RF power, gas panels, machined parts) report being the capacity-limited layer; AEIS and MKS target outgrowing WFE. Direct tool-delivery shortage not found in this pass. [hypothesis] <https://www.sec.gov/Archives/edgar/data/927003/000110465926014731/aeis-20251231x10k.htm>; Pricing: Leaders' dominance and rising 'deposition and etch intensity' (more steps per wafer at GAA, backside power and high-layer memory) support share and pricing; services and spares are a large recurring stream. No explicit list-price increase found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm>
9. **Inputs (suppliers to the makers)**: RF power generators and matching networks, gas panels, mass flow controllers and valves (component; constrained: yes); Dry vacuum pumps and gate valves (component; constrained: unknown); Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) (component; constrained: yes); Deposition precursors and sputter targets (material; constrained: unknown); CMP slurries, pads and post-CMP cleaners (chemical; constrained: unknown); Precision machined modules, weldments and frame assemblies outsourced by tool makers (service; constrained: yes)
10. **Expansion equipment**: Precision CNC machining, welding and ultra-clean cleaning/coating lines for tool subsystems (equipment; constrained: unknown; terminal: General industrial machinery.)

### L3 ABF insulating film and its epoxy, silica filler and resin inputs (`abf-film-resin`)

Claims by class: verified 1, hypothesis 11, unknown 1 | priority high

1. **Product**: Dry-film dielectric for build-up substrates, supplied as roll film on a PET carrier, typically 10-40 micrometre thick resin layers (epoxy plus about 60-80% by weight of sub-micron spherical silica, low coefficient of thermal expansion, low dielectric loss, laser-drillable, low-roughness for semi-additive copper plating). Grades include GX-series (GX-13, GX92) and newer low-loss/high-Tg grades for large AI packages.
2. **Demand growth to 2030**: Not found as a stated film figure. Ajinomoto has reportedly planned a roughly 50% ABF capacity increase by about 2030 (implies expected demand growth at least that, plus a new plant around 2032). ABF substrate demand for AI is growing faster than substrates overall because package area and layer counts rise per accelerator. (Nikkei via TechRadar and TrendForce news; no primary filing read. Film demand not independently quantified.) [hypothesis] <https://www.techradar.com/pro/japanese-firm-behind-ubiquitous-msg-is-ramping-up-production-of-key-material-in-semiconductor-packaging>
3. **Makers**: 4 makers: 3 keep_flagged, 1 not_checked; listed: Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) (TSE:2802), Sekisui Chemical Co., Ltd. (TSE:4204), Resonac Holdings Corporation (TSE:4004)
4. **Capacity**: Unknown. No primary-source figure for total ABF film output (area or tonnes) was found. Ajinomoto lines reportedly at near-full utilisation in Q2 2026. (Search results are secondary; Ajinomoto does not disclose film square metres in sources I could open.) [unknown] <https://en.edaily.co.kr/news/eda202608265585/>
5. **Capacity expansions**: Ajinomoto (TSE:2802); Roughly 50% ABF capacity increase; about 25 billion yen over two years at Gunma and Kawasaki sites; adds +50% reported; capex about JPY 25 billion; By about 2030; announced [hypothesis] <https://www.techradar.com/pro/japanese-firm-behind-ubiquitous-msg-is-ramping-up-production-of-key-material-in-semiconductor-packaging>; Ajinomoto (TSE:2802); Land purchase (reported about JPY 1.2 billion) for a new ABF plant; adds unknown; capex unknown; Plant about 2032; announced [hypothesis] <https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-¥1-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/>
6. **Qualification and lead times**: Substrate makers qualify each film grade on their own lines (lamination, laser via drilling, desmear, plating, reliability cycling), then the chip designer and OSAT/foundry (e.g. CoWoS flow) qualify the finished substrate for each product. A new film supplier therefore needs both substrate-maker and chip-customer qualification. Film capacity is said to take 5-6 years from investment approval to first output (market report, hypothesis).; lead time Substrate-maker qualification of a new film: roughly 1-3 years (hypothesis); new film plant 5-6 years per market report; Ajinomoto next plant not before about 2032. [hypothesis] <https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-¥1-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/>
7. **Substitutes**: Sekisui Chemical and other build-up films (Sekisui is reported at a few percent share, mainly lower-end): Partial for mid-range substrates; not yet proven at the largest AI-package spec. Needs long qualification. [hypothesis]; Resonac and Japanese/Taiwanese/Chinese photosensitive or resin-coated-copper dielectrics: Early; used mostly in different substrate types or fan-out packaging, not drop-in for ABF flip-chip BGA. [hypothesis]; Glass-core substrates and organic RDL/interposer approaches (reduce but do not eliminate build-up dielectric use): Years away from volume; glass core still uses build-up dielectric layers. [hypothesis]; Silicon bridges / panel-level fan-out (CoWoS-L, CoPoS) shifting wiring away from organic substrate: Reduces layer count per area but still needs ABF-class substrate underneath. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ASE's 2025 annual report (20-F) warns ABF substrate may face higher risk of shortage or extended lead times due to AI demand, difficulty and capital needs. (2026-04-01) [verified] <https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm>; Shortage: Ajinomoto reportedly prioritising limited ABF supply for AI and high-spec customers; lines near full capacity. (2026-08) [hypothesis] <https://en.edaily.co.kr/news/eda202608265585/>; Shortage: Reported price rises of about [withheld] for ABF film, with supply-demand gap expected to extend to 2027 (secondary outlets; unconfirmed). (2026) [hypothesis] <https://wccftech.com/msg-maker-ajinomoto-to-raise-prices-as-abf-substrate-supply-demand-gap-extends-to-2027/amp/>; Pricing: ABF segment reportedly earns operating margins above 50%, consistent with near-monopoly pricing power. (2026-05-08) [hypothesis] <https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-¥1-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/>
9. **Inputs (suppliers to the makers)**: Ultra-fine spherical fused silica filler (sub-micron, surface-treated) (material; constrained: unknown); Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives (chemical; constrained: unknown); PET carrier and protective films (optical-grade) (material; constrained: no; terminal: Commodity polymer film); High-purity silicon metal / quartz feed for synthetic silica (raw_material; constrained: no; terminal: Raw material)
10. **Expansion equipment**: Precision roll-to-roll coating, drying and lamination lines for dry film (equipment; constrained: unknown)

### L3 Ultra-precise air-bearing wafer stages and vibration isolation (`air-bearing-stages-motion`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Positioning stages that carry a wafer or mask under an inspection, metrology or lithography optic. The stage floats on a thin film of pressurised air (aerostatic bearing), driven by linear or planar magnetic motors and read by laser interferometers or optical encoders. Typical need: nanometre-level positioning, travel of 300 mm or more, high acceleration, granite/SiC/ceramic bodies, cleanroom-compatible (vacuum-compatible magnetic or flexure designs for e-beam tools). Mounted on active or pneumatic vibration isolators.
2. **Demand growth to 2030**: Not found as a stand-alone figure. Demand follows wafer-fab equipment (inspection, metrology, lithography, bonders) which is expanding for AI chips and advanced packaging; no sourced number for stages. (No source read for stage-level demand; the map parent notes extra inspection steps for 2.5D and HBM, which implies growth (hypothesis).) [unknown]
3. **Makers**: 15 makers: 1 keep, 8 keep_flagged, 6 not_checked; listed: MKS Inc (Newport) (NASDAQ:MKSI), Novanta Inc (NASDAQ:NOVT), Tungray Technologies Inc (NASDAQ:TRSG), Canon Inc (Canon Semiconductor Equipment / industrial air bearings) (TSE:7751), Nikon Corp (TSE:7731), ASML Holding (NASDAQ and Euronext Amsterdam:ASML)
4. **Capacity**: Unknown. Stage volume is a small number of units per year per tool maker, not published by any maker. (No maker discloses stage capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each stage design is qualified inside a specific tool by the tool maker: nanometre accuracy, repeatability, particle and outgassing limits, uptime tests and long design-in cycles. Lead time is typically months to a year or more for custom stages (hypothesis, not sourced).; lead time Hypothesis: 6-12+ months for custom stages [hypothesis]
7. **Substitutes**: Mechanical (crossed-roller or recirculating) bearing stages with linear motors or piezo flexures: Workable for lower-end tools and short travel (MKS offers hybrid air/mechanical stages), but not for the highest-accuracy, long-travel inspection or lithography uses. [hypothesis]; Magnetic levitation planar stages (used in vacuum/EUV and e-beam): Established where air cannot be used (vacuum); more complex and costly. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Linear and planar motors with rare-earth magnets (component; constrained: unknown); Optical encoders and laser interferometers (component; constrained: unknown); SiC, alumina ceramic and granite stage structures (material; constrained: unknown)
10. **Expansion equipment**: Ultra-precision lapping, grinding and interferometric flatness metrology equipment (equipment; constrained: unknown)

### L3 Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures (`bonder-formic-plasma-modules`)

Claims by class: verified 2, hypothesis 3, unknown 1 | priority medium

1. **Product**: Process modules fitted to thermo-compression bonders and reflow ovens that strip the oxide skin from solder and copper surfaces without liquid flux, using formic acid vapor in nitrogen or a plasma, plus sealed gas-controlled enclosures and exhaust treatment.
2. **Demand growth to 2030**: Unknown as a number; follows fluxless TCB and advanced-packaging bonder demand (No source found giving a unit forecast for these modules. K&S 10-K says its fluxless TCB targets HPC and HBM; module demand is assumed to track bonder shipments.) [hypothesis]
3. **Makers**: 9 makers: 1 keep, 1 keep_flagged, 7 not_checked; listed: Kulicke & Soffa Industries (NASDAQ:KLIC), Amtech Systems (BTU International subsidiary) (NASDAQ:ASYS), Origin Co., Ltd. (Tokyo:6513), PVA TePla AG (XETRA:TPE)
4. **Capacity**: Unknown (No maker publishes module capacity; build-to-order equipment.) [unknown]
5. **Capacity expansions**: Amtech Systems (BTU); Introduced fluxless reflow capability with targeted formic acid zones for semiconductor assembly, August 2026; 2026-08; completed [verified] <https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm>
6. **Qualification and lead times**: Qualified together with the bonder or oven in the customer's package process: oxide removal, residue-free joints, reliability tests, SEMI S2 safety for toxic gas. Lead time not found. [hypothesis]
7. **Substitutes**: Plasma instead of formic acid, or the two combined (K&S offers each singly or together): Already offered; choice depends on application [verified]; Conventional flux with cleaning, or hybrid (copper-to-copper dielectric) bonding which needs no solder: Flux is used in mass-reflow MR-MUF flows today; hybrid bonding is a longer-term replacement for HBM [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Electronic-grade formic acid and nitrogen carrier gas (chemical; constrained: no; terminal: Commodity chemical); RF plasma sources, vacuum chambers, mass-flow controllers (component; constrained: unknown)
10. **Expansion equipment**: Formic acid exhaust abatement and gas safety systems (equipment; constrained: unknown)

### L3 Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling (`bonder-heater-head-ceramics`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Bond head assembly for a thermo-compression bonder: a vacuum pick-up tool bonded to an aluminium nitride (sometimes SiC) ceramic heater with an embedded resistive circuit and a cooling/isolation block. Flat to a few micrometres, temperature uniform to about 1-2 degC across the die, fast ramp (patent figures of 100 degC/s heating and 50 degC/s cooling) (hypothesis).
2. **Demand growth to 2030**: Unknown as a separate figure. Follows TCB tool shipments for HBM (8-16 bond steps per stack), expected to grow strongly; heads are consumables replaced periodically, so demand is tool installs plus replacement. (No source found giving head volumes; inferred from the parent bonder node.) [hypothesis]
3. **Makers**: 13 makers: 5 keep_flagged, 8 not_checked; listed: Kyocera Corp (TSE:6971), NGK Insulators (TSE:5333), Sumitomo Electric Industries (TSE:5802), Niterra (NGK Spark Plug) (TSE:5334), Maruwa Co (TSE:5344), Mico Ceramics (KOSDAQ:059090)
4. **Capacity**: Unknown; no public capacity figure for bond-head ceramics. (Not disclosed; volumes are small relative to wafer heaters and ESCs.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Flatness and parallelism of the bond face, temperature uniformity, thermal cycling life, particle and outgassing cleanliness, and compatibility with the bonder's force and alignment control. Qualified jointly with the bonder maker, then the bonder is qualified at the HBM maker (hypothesis).; lead time Unknown; hypothesis: months for custom ceramics, plus bonder qualification at the memory maker. [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8925608>
7. **Substitutes**: Metal (stainless/Ti/Mo) heaters with ceramic insulation plates: Used in older bond heads; poorer flatness and heat-up speed. Partial substitute. [hypothesis]; SiC or silicon nitride heaters: Feasible with the same ceramic makers; also covered by this node. [hypothesis]; Laser or induction heating of the die: Used in some bonders; not yet standard for HBM. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity aluminium nitride powder (raw_material; constrained: unknown); Precision ceramic parts and electrostatic chucks (component; constrained: unknown)
10. **Expansion equipment**: Hot-press/sintering furnaces and precision lapping/grinding machines (equipment; constrained: unknown)

### L3 Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders (`bonder-precision-motion-stages`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Positioning subsystem of a die bonder or hybrid bonder: XY gantry or stage with ironless or iron-core linear motors and voice-coil Z axes, air-bearing or crossed-roller guides, granite or ceramic-composite bases, optical or magnetic linear encoders with sub-100 nm resolution, plus servo drives and motion controllers. Typical need is placement accuracy of about 0.2-3 micron for TCB and below 0.2 micron for hybrid bonding (hypothesis, not found in a source).
2. **Demand growth to 2030**: Unknown. Follows bonder tool unit demand (TCB and hybrid bonders for HBM4/HBM4E and CoWoS); not quantified. (No source found giving bonder unit forecasts or stage content per tool.) [unknown]
3. **Makers**: 10 makers: 2 keep, 3 keep_flagged, 5 not_checked; listed: Tungray Technologies Inc (Nasdaq:TRSG), Novanta Inc (Nasdaq:NOVT), Allient Inc (formerly Allied Motion) (Nasdaq:ALNT), MKS Instruments (Newport precision motion) (Nasdaq:MKSI), AMETEK Inc (NYSE:AME), Hiwin Mikrosystem (Hiwin Technologies group) (TWSE:4576.TW)
4. **Capacity**: Unknown. No maker publishes stage capacity; output is low-volume and made to order. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Stage is qualified as part of the bonder (placement repeatability, thermal drift, particle generation for cleanroom use, vibration). Bonder makers typically design-in a stage over a long cycle. Lead time unknown.; lead time Unknown (hypothesis: months for custom stages) [hypothesis]
7. **Substitutes**: In-house stage design by the bonder maker (Hanmi, ASMPT, Besi, Shinkawa and Semes are believed to do some of this): High for large makers; this is the main alternative to buying. [hypothesis]; Crossed-roller or ball-screw stages instead of air bearing or linear motor: Cheaper but cannot reach micron-level speed and accuracy for hybrid bonding; usable for coarser TCB axes. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Neodymium-iron-boron magnets for linear motors (material; constrained: unknown); Granite and technical ceramic (alumina, SiC) stage bases (material; constrained: unknown; terminal: Stone and ceramic blocks lapped to micron flatness); Optical and magnetic linear encoders and glass scales (component; constrained: unknown)
10. **Expansion equipment**: Precision grinding and lapping machines and metrology for stage parts (equipment; constrained: unknown)

### L3 Machine vision, alignment optics and lasers/cameras (`bonder-vision-optics`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Machine-vision subsystems for die bonders: high-resolution area-scan cameras (visible and SWIR/infrared to see through silicon), telecentric lenses, coaxial and ring illumination, vision software, and laser height or leveling sensors, giving sub-micron alignment feedback (hybrid bonding targets about 100-200 nm). A bonding module typically carries several camera stations (wafer mapping, up/down-looking die alignment, post-bond inspection).
2. **Demand growth to 2030**: Not measured directly; follows bonder unit demand (HBM stack counts, HBM4E and hybrid bonding adoption). Press cites hybrid bonder market near USD 2B by 2028. (Vision is a small share of tool cost, so demand scales with bonder shipments.) [hypothesis] <https://www.trendforce.com/news/2025/10/07/news-hybrid-bonder-equipment-market-reportedly-near-2b-by-2028-as-korean-makers-race-to-next-gen-hbm-tools/>
3. **Makers**: 16 makers: 8 keep_flagged, 8 not_checked; listed: Basler AG (XETRA:BSL), Cognex Corporation (NASDAQ:CGNX), Keyence Corporation (TSE:6861), Teledyne Technologies (Teledyne DALSA, FLIR) (NYSE:TDY), Novanta Inc. (NASDAQ:NOVT), MKS Instruments (Newport/Spectra-Physics optics, lasers) (NASDAQ:MKSI)
4. **Capacity**: Unknown; not a capacity-limited component. Merchant machine-vision industry is large and multi-sourced. (No source found for bonder-grade vision capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Sub-micron repeatability, low lens distortion, thermal stability, IR/SWIR through-silicon imaging, calibration with motion stage, cleanroom compatibility. Qualified at the bonder maker (design-in), then at the chipmaker with the whole tool.; lead time Unknown; design-in cycles of a year or more for a new tool platform (hypothesis). [hypothesis] <https://www.baslerweb.com/en/use-cases/semicon-thermo-compression-bonding/>
7. **Substitutes**: In-house bonder-maker vision modules (e.g. ASMPT AMICRA uses four high-resolution camera systems; Besi quotes 100 nm alignment): Already common; bonder makers integrate or design their own optics. [hypothesis]; Swap among merchant camera and lens vendors (Basler, Teledyne, Japanese lens makers): Feasible but needs recalibration and requalification per tool. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: CMOS and InGaAs SWIR image sensors for vision cameras (component; constrained: no)
10. **Expansion equipment**: unknown [unknown]

### L3 Calibration wafers, defect standards and reference materials (`cleanroom-test-wafers-reference-standards`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Certified calibration standards: 200/300 mm silicon wafers with NIST-traceable PSL or silica sphere depositions (about 20 nm to 3 um), step-height, line-width and film-thickness standards, reticle contamination standards, plus SEMI M1/M8 test-grade and SEMI M38 reclaimed monitor wafers.
2. **Demand growth to 2030**: Unknown; follows growth in inspection/metrology fleet and fab count (low-to-mid single digit to low double digit % per year, unquantified) (No source found giving market size or growth for calibration standards; inferred from inspection tool demand.) [hypothesis]
3. **Makers**: 9 makers: 9 not_checked; listed: Thermo Fisher Scientific (SURF-CAL particle size standards, ex Duke Scientific) (NYSE:TMO), VLSI Standards (Tennessee VLSI Standards, Inc.) (NASDAQ:KLAC), RS Technologies Co., Ltd. (TSE:3445), Kinik Company (TWSE:1560), Phoenix Silicon International (TWSE:8028), Pure Wafer plc (LSE:PUR)
4. **Capacity**: Unknown; no capacity figures found (Niche, low-volume, made to order; no filings or releases disclose capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: NIST-traceable size certification, SEMI M-series wafer specs (M1, M8, M38), tool-vendor (e.g. KLA SP-series) acceptance, recertification cycle for aging wafers. Fabs accept a standard once matched to their tool vendor's reference.; lead time Unknown; recertification programs exist (TSI MSP) indicating weeks-scale cycle (hypothesis). [hypothesis] <https://tsi.com/electronics-manufacturing/learn/extend-your-calibration-wafer-lifecycle-with-nist-traceable-recertification>
7. **Substitutes**: Using production or reclaimed monitor wafers with in-house characterized defects: Partial; fine for relative matching, not for absolute size calibration or tool acceptance. [hypothesis]; Alternative standard makers (Thermo Fisher SURF-CAL spheres, Applied Physics, VLSI Standards): Feasible among the few qualified vendors; tool makers typically specify the reference. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: 300 mm polished silicon wafers (substrate) (material; constrained: no); Size-certified PSL and silica spheres (material; constrained: unknown; terminal: Specialty polymer/silica colloids, low volume)
10. **Expansion equipment**: Aerosol particle deposition and certification systems (equipment; constrained: unknown)

### L3 CMP slurries, pads and post-CMP cleaners (`cmp-consumables`)

Claims by class: hypothesis 3, unknown 1 | priority medium

1. **Product**: Chemical-mechanical planarization consumables: ultra-pure slurries (water with nano-abrasive particles of silica, ceria or alumina plus oxidisers and inhibitors), polyurethane polishing pads (plus pad conditioner discs), and post-CMP cleaning chemistries, qualified per fab and per process step (oxide/STI, tungsten, copper, barrier, hybrid-bond dielectric, silicon interposer RDL).
2. **Demand growth to 2030**: Unknown for this node; third-party market reports put CMP slurry at about USD 2.6B in 2025 rising to about USD 5.1B in 2034 (roughly 7-8% a year). Growth above wafer volume is driven by more CMP steps per chip (advanced logic, HBM, 3D NAND, hybrid bonding). (Search snippets of paid market-research reports; not opened or verified.) [hypothesis] <https://www.fortunebusinessinsights.com/cmp-slurry-market-115384>
3. **Makers**: 14 makers: 2 keep, 6 keep_flagged, 6 not_checked; listed: Entegris (incl. former CMC Materials) (NASDAQ:ENTG), DuPont / Qnity Electronics (CMP pads and slurries, Electronics spin-off) (NYSE:Q), Fujimi Incorporated (TSE:5384), Resonac Holdings (ex Hitachi Chemical / Showa Denko) (TSE:4004), Fujifilm Holdings (Fujifilm Electronic Materials) (TSE:4901), AGC Inc. (TSE:5201)
4. **Capacity**: Unknown. No maker publishes slurry or pad capacity; supply is consumables made to order near fabs, not a capacity-limited commodity. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Per-fab, per-process-step qualification of slurry, pad and cleaner as a matched set: defect (scratch) rates, removal rate, uniformity, particle size distribution (large-particle count), metal contamination, lot-to-lot consistency; typically 6-18 months at leading nodes, longer for new chemistries. Local supply and blending near fabs is often required.; lead time Qualification typically 6-18 months (hypothesis, general industry knowledge). [hypothesis]
7. **Substitutes**: No substitute for CMP at leading edge; only substitution is switching supplier or chemistry (silica to ceria for STI, pad types): Low at leading nodes: requalification needed [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Ceria and colloidal/fumed silica abrasive particles (material; constrained: unknown); Polyurethane pad resins and pad conditioner diamond discs (material; constrained: unknown)
10. **Expansion equipment**: CMP polishers (Applied Materials, Ebara) (equipment; constrained: unknown)

### L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) (`deposition-precursors-targets`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: Semiconductor-grade sputtering targets (4N5-6N+ purity, 300 mm discs or rings bonded to Cu/CuCr backing plates, tight grain and texture control) and ALD/CVD precursors (WF6 gas, solid/liquid organometallic and halide compounds of Hf, Zr, Co, Ru, Mo, W, Ta, Al, Si in ampoules or cylinders, ppb metal impurity).
2. **Demand growth to 2030**: Not found as a hard figure; direction is strongly up: more metal layers and ALD steps per advanced logic wafer, HBM stacks with TSVs, backside power and Ru/Mo adoption; third-party market reports (paywalled) forecast mid to high single digit CAGR for semiconductor targets. Treat as hypothesis. (Entegris 10-K states demand drivers from molybdenum adoption and advanced-node precursors; Solstice 10-K cites convergence of front-end and advanced packaging driving high-purity metals demand.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm>
3. **Makers**: 26 makers: 2 keep, 12 keep_flagged, 12 not_checked; listed: JX Advanced Metals (TSE:5016), Tosoh Corp (TSE:4042), Solstice Advanced Materials (ex-Honeywell Electronic Materials) (NYSE/NASDAQ:SOLS), Materion Corp (NYSE:MTRN), Entegris Inc (NASDAQ:ENTG), SCI Engineered Materials (OTC:SCIA)
4. **Capacity**: Unknown by maker; not disclosed. Market is small in dollars (low single-digit billions) and concentrated. (No primary capacity data found.) [unknown] <https://marketresearch.com/QYResearch-Group-v3531/Sputtering-Target-Semiconductor-Global-Share-38367669>
5. **Capacity expansions**: Solstice Advanced Materials; Entered copper-manganese sputtering targets for advanced-node semiconductors; completed [verified] <https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm>; Entegris; Positioning molybdenum precursors and CMP for Mo adoption; expansions in Kaohsiung and Colorado Springs not verified here; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm>
6. **Qualification and lead times**: Each target or precursor lot and process must be qualified at the fab per node and per tool (particle counts, film uniformity, ppb impurity, arcing, target life). Targets typically 6-18 months; new precursors for a new node often 1-3 years. Second sources are qualified slowly, so incumbents hold share. All lead-time figures are hypothesis.; lead time 6-18 months for targets; 1-3 years for new precursors (hypothesis) [hypothesis]
7. **Substitutes**: Ruthenium or molybdenum replacing tungsten/cobalt/copper in narrow lines (changes which targets/precursors, not removes the need): In qualification at leading fabs; Veeco 10-K says low-resistivity metals tungsten, ruthenium and molybdenum are critical for 300 mm front-end. [hypothesis]; ALD/CVD versus PVD route for the same layer: Process choice, shifts demand between targets and precursors; not a supply substitute. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ruthenium (a platinum-group by-product mostly from South Africa) is volatile in price; no semiconductor-specific shortage or allocation found. Tungsten prices spiked on Chinese export controls (own knowledge, unverified). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1104657/000110465726000053/mtrn-20261002.htm>; Pricing: Incumbent concentration (JX about 64 percent of semiconductor targets per Fuji Keizai 2023) and qualification lock-in imply pricing power, but metal cost is mostly passed through. [hypothesis] <https://en.wikipedia.org/wiki/JX_Advanced_Metals>
9. **Inputs (suppliers to the makers)**: High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal (raw_material; constrained: yes); Fluorine and anhydrous HF for WF6 (chemical; constrained: unknown; terminal: Commodity fluorochemical)
10. **Expansion equipment**: PVD sputtering and ALD/CVD tools (equipment; constrained: no); Vacuum melting, HIP, rolling and bonding equipment for targets (equipment; constrained: unknown; terminal: Generic metallurgical equipment)

### L3 Electron-beam columns, multibeam sources and SEM components (`ebeam-columns-electron-sources`)

Claims by class: verified 1, hypothesis 7, unknown 1 | priority medium

1. **Product**: Complete e-beam columns (Schottky or cold-field emitter, condenser and objective lenses, deflectors, detectors) running at about 0.3-30 kV in 1e-7 to 1e-9 Pa ultra-high vacuum. For multibeam: multi-aperture arrays and micro-optics that make about 9-25+ parallel beams. Delivered inside CD-SEM, review-SEM and e-beam inspection tools for 300 mm wafers and masks. Specs: nm-class resolution, sub-nm CD repeatability, high-throughput scanning stage.
2. **Demand growth to 2030**: Not found at component level. Market-research firms put the e-beam wafer inspection system market at about USD 1.0-1.4bn in 2025 and about 1.3-1.5bn in 2026, and say multibeam is about two-thirds of it. Figures vary by firm and may not be reliable. (Paywalled industry-report snippets from a web search. Unit growth through 2030 was not found. ASML says multibeam traction is rising.) [hypothesis] <https://www.gminsights.com/industry-analysis/e-beam-wafer-inspection-system-market/amp>
3. **Makers**: 12 makers: 3 keep, 5 keep_flagged, 4 not_checked; listed: ASML (HMI, Hermes Microvision, Taiwan and Veldhoven) (Nasdaq / Euronext Amsterdam:ASML), Hitachi High-Tech Corporation (TSE:6501), Applied Materials (Nasdaq:AMAT), KLA Corporation (Nasdaq:KLAC), JEOL Ltd. (TSE:6951), Thermo Fisher Scientific (FEI) (NYSE:TMO)
4. **Capacity**: Unknown. Output is a few hundred tools a year at most across the industry, limited by hand-assembly and testing. No units were found. (No public unit or capacity figures found.) [unknown]
5. **Capacity expansions**: Hitachi High-Tech; Launched the GT2000 high-precision e-beam metrology system for the High-NA EUV generation; adds Product launch, no capacity figure; Dec 2023; completed [hypothesis] <https://www.clinicalleader.com/doc/hitachi-high-tech-launches-the-gt-high-precision-electron-beam-metrology-system-meet-needs-semiconductor-devices-development-and-mass-production-in-the-high-na-euv-generation-0001>; ASML (HMI); HMI eScan 1100, first 25-beam multibeam inspection system, now offered as production-ready; adds Unknown; 2025-2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>
6. **Qualification and lead times**: Qualified as part of the whole metrology or inspection tool, not on its own. The fab matches CD-SEM results to references (tool-to-tool matching), checks stability, wafer damage and charging, and approves recipes per process node. Columns are rarely sold separately. New toolmakers mostly sell into R&D or mask shops first.; lead time Unknown. Hypothesis: 1-3 years to qualify a new e-beam tool at a fab and 6-12 months to build a column or tool. [hypothesis]
7. **Substitutes**: Optical inspection and scatterometry (OCD) from KLA, Nova, Onto and Camtek: Partial. Optical handles most layers, but it cannot resolve the smallest defects or buried voids. Shrinking features make it harder. [hypothesis]; Ion-beam, X-ray (XRF/XRR) and AFM metrology (Park Systems): Niche and complementary, not a replacement. [hypothesis]; Voltage-contrast electrical test and inline parametric test: Partial. Slower feedback and no defect location. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Hitachi High-Tech says its CD-SEM share is about 70% (some sources say over 75%). This is a dominant position, but no price data was found. (2023-12-12) [hypothesis] <https://www.hitachi.com/en/press/articles/2023/12/1212/>
9. **Inputs (suppliers to the makers)**: Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips) (component; constrained: unknown); Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam (component; constrained: unknown); Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies (component; constrained: no); Electron detectors, scintillators, PMTs and high-speed cameras (component; constrained: unknown); Magnetic lens pole-piece alloys (permalloy and soft-iron), precision ceramics and tungsten (material; constrained: no; terminal: Commodity-style alloys and machined parts.)
10. **Expansion equipment**: Vibration-isolated precision stages, wafer handlers and active isolation (equipment; constrained: unknown); Column assembly, alignment, ultra-clean machining and beam-test benches (process; constrained: yes; terminal: Skilled labour and in-house processes.)

### L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases (`electronic-specialty-gases`)

Claims by class: verified 1, hypothesis 15 | priority high

1. **Product**: Ultra-high-purity (typically 5N to 7N, ppb-level metals and moisture) gases: NF3, WF6, SiH4, NH3, H2, He, Ne/Kr/Xe excimer-laser mixes, PH3, AsH3, B2H6, GeH4, in cylinders, ISO containers, tube trailers or bulk delivery with on-site purifiers, qualified per fab.
2. **Demand growth to 2030**: Roughly 6-9% a year for electronic gases overall; faster for WF6, NF3 and neon tied to advanced DRAM/HBM and logic layer counts. Not independently verified. (Market research listings (NF3 market about $3.1-3.8B in 2026 growing 7-9% a year) found via web search but not opened; paid reports with little method shown.) [hypothesis] <https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Nitrogen-Trifluoride-NF3-Forecast-43724997>
3. **Makers**: 21 makers: 1 keep, 10 keep_flagged, 10 not_checked; listed: Linde plc (NASDAQ/NYSE:LIN), Air Products and Chemicals (NYSE:APD), Air Liquide (incl. Air Liquide Electronics/Voltaix) (Euronext Paris:AI), Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) (TSE:4091), Element Solutions Inc (EFC Gases and Advanced Materials) (NYSE:ESI), CSSC Special Gases (China Shipbuilding Special Gases; Peric) (Shanghai STAR:688146)
4. **Capacity**: NF3: Air Products alone above 2,000 t/year (older, undated article); fewer than 15 producers worldwide. No reliable global total for WF6, neon or helium found. (Single trade-press headline and a market report snippet; global totals not found.) [hypothesis] <https://www.chemeurope.com/en/news/49797/air-products-increaes-nf3-capacity-almost-50-percent-to-over-2-000-mt-year.html>
5. **Capacity expansions**: Air Products; NF3 capacity raised almost 50% to over 2,000 t/year (date not established, likely older than 2024); completed [hypothesis] <https://www.chemeurope.com/en/news/49797/air-products-increaes-nf3-capacity-almost-50-percent-to-over-2-000-mt-year.html>; CSSC Special Gases (Peric) and Haohua Technology; Accelerating domestic WF6 and NF3 output to fill the supply gap left by Japanese suppliers (no capacity figures found); announced [hypothesis] <https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4>; Mitsui Chemicals; Exit from NF3: production at Shimonoseki Mitsui Chemicals ends March 2026 (capacity reduction); completed [hypothesis] <https://www.gasworld.com/story/japans-nf3-sector-under-strain-as-global-competition-bites/2167279.article/>
6. **Qualification and lead times**: Each gas and each supply source is qualified fab by fab and often tool by tool: impurity specs at ppb level, cylinder and valve cleaning, lot traceability, on-site analysis; switching sources typically needs months of testing. Excimer-laser neon mixes are also qualified with the laser maker (Cymer/ASML, Gigaphoton).; lead time Typically 6-18 months for a new source on a new gas (hypothesis); new NF3/WF6 plants take 1-3 years to build. [hypothesis]
7. **Substitutes**: Neon in DUV excimer lasers: no practical substitute; mitigated by recycling and non-Russian/Ukrainian supply (China, new Western sources).: Low substitution, high mitigation by recycling [hypothesis]; Helium: hydrogen or nitrogen for some cooling/purge steps; recovery and recycling systems cut use.: Partial [hypothesis]; NF3 cleaning: remote-plasma F2 generated on site (fluorine gas) replaces NF3 in some tools; also lower-GWP cleaning chemistries.: Medium; adopted selectively [hypothesis]; WF6 tungsten fill: molybdenum (MoF6/MoO2Cl2) and ruthenium/cobalt in advanced nodes reduce tungsten use but raise other gas demand.: Emerging at advanced nodes [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China's export controls on high-purity tungsten were reported to have left Japan's two main WF6 suppliers short of stock; Chinese WF6 export price reported up from about RMB 350k/t in 2025 to about RMB 1.45M/t in May 2026 (roughly 4x). [hypothesis] <https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4>; Shortage: Japan's NF3 sector is contracting under price competition: Mitsui Chemicals' subsidiary Shimonoseki Mitsui Chemicals ends NF3 production at end of March 2026. This signals oversupply and weak pricing for NF3, the opposite of a shortage. [hypothesis] <https://www.gasworld.com/story/japans-nf3-sector-under-strain-as-global-competition-bites/2167279.article/>; Shortage: Kanto Denka's Shibukawa plant had a fire in August 2025 that damaged an NF3 line (single newsletter, restart not confirmed). [hypothesis] <https://eetimes.itmedia.co.jp/ee/spv/2505/27/news123.html>; Shortage: A Dec 2025 Chinese industry report warns of overcapacity risk in Chinese electronic specialty gases even as import substitution proceeds. [hypothesis] <https://www.jtcopper.com/wp-content/uploads/2026/01/2025行业研究系列：中国电子气体产业发展报告-电子特气国产提升空间广阔，产能过剩风险显现.pdf>; Shortage: Neon supply risk from Russia/Ukraine is disclosed as a semiconductor input risk by many filers (Onto Innovation, Microchip, Jabil, Medtronic). [verified] <https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm>; Pricing: Mixed: WF6 has strong pricing power now because of tungsten export controls (reported [withheld] export price rise, unverified); NF3 is oversupplied with price competition and Japanese exits; industrial-gas majors price on long-term take-or-pay on-site contracts rather than spot. [hypothesis] <https://finance.sina.cn/2026-03-24/detail-inhsavws1656669.d.html?vt=4>
9. **Inputs (suppliers to the makers)**: Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) (raw_material; constrained: unknown; terminal: Mined raw material); High-purity tungsten metal powder for WF6 (material; constrained: yes); Crude neon and krypton/xenon from steel-plant air separation units (raw_material; constrained: yes; terminal: By-product of air separation; supply fixed by steel and ASU output); Crude helium from natural gas fields (raw_material; constrained: unknown; terminal: By-product of natural gas); Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks (raw_material; constrained: unknown; terminal: Commodity chemicals)
10. **Expansion equipment**: Gas purification, high-purity cylinders, valves and fluorine electrolysis cells (equipment; constrained: unknown); Neon, xenon and helium recovery and recycling systems (equipment; constrained: unknown)

### L3 Actinic EUV mask-blank and mask inspection tools (`euv-actinic-inspection`)

Claims by class: hypothesis 4, unknown 1 | priority high

1. **Product**: Vacuum tools that inspect EUV mask blanks and patterned EUV masks with 13.5 nm light so buried multilayer phase defects are found. Cleanroom capital tools with an EUV plasma source, mirror-only optics, EUV-sensitive camera, vacuum reticle handling and defect-review software. Lasertec ABICS (blanks) and ACTIS A150/A200HiT/A300 (patterned masks).
2. **Demand growth to 2030**: No numeric forecast found. Lasertec FY2026 (to June 2026) orders 237.5bn yen vs 105.2bn yen a year earlier; FY2027 revenue guided to 290bn yen (+25.8%). (Search snippets of Lasertec results summaries; primary filing not opened.) [hypothesis] <https://www.gyokaidigest.com/en/companies/lasertec/report/2026-FY>
3. **Makers**: 2 makers: 1 keep, 1 not_checked; listed: Lasertec Corporation (TSE:6920)
4. **Capacity**: Unknown. Lasertec is the only confirmed volume maker; unit output not disclosed. Backlog reported 322.9bn yen (secondary summary). (No unit capacity found) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Chipmakers and mask shops qualify the tool against printed-wafer results and known programmed defects on reference masks; high-NA and through-pellicle inspection need newer models (A300). Lead time not found. [hypothesis]
7. **Substitutes**: Deep-UV (193-266 nm) blank inspection (KLA, Lasertec MAGICS) plus wafer printing checks and e-beam: Partial: misses some buried phase defects; actinic remains the de facto qualifier [hypothesis]; Zeiss AIMS EUV aerial-image review of suspect sites: Complement for reviewing, not full-mask inspection [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Compact 13.5 nm EUV plasma light sources for metrology (e.g. Energetiq, Hamamatsu) (component; constrained: unknown); Multilayer EUV mirrors and Schwarzschild-type imaging optics (component; constrained: unknown); High-speed TDI/CMOS image sensors and GPU compute for defect classification (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L3 EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector (`euv-light-source`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority high

1. **Product**: Production EUV source module for ASML NXE/EXE scanners: CO2 drive laser (pulsed, tens of kW amplifier chain, seed laser and pre-pulse laser), beam transport, tin droplet generator, vacuum vessel with hydrogen buffer gas, and normal-incidence multilayer (Mo/Si) collector mirror with debris mitigation. Output about 250-600 W of 13.5 nm light at intermediate focus today.
2. **Demand growth to 2030**: Source output is rising from about 600 W (current highest industrial) towards 1,000 W (demonstrated as a proof of concept in early 2026), with a stated path to 1,500-2,000 W. Reported ASML aim: up to ~50% more chips per machine by 2030 (about 330 wafers per hour). Unit demand scales with EUV scanner shipments, which are not quantified here. (Trade press coverage of the Feb 2026 ASML announcement. Details differ between outlets (pulse scheme, 330 wph figure). Not read from an ASML primary document. ASML 20-F for FY2024 (verified) states it is further increasing EUV source power to meet customer dose needs, but gives no figures.) [hypothesis] <https://www.techpowerup.com/346671/asml-boosts-euv-power-to-1-000w-for-better-yields-and-lower-chip-costs>
3. **Makers**: 4 makers: 1 keep, 3 not_checked; listed: ASML Holding (Cymer Light Sources, San Diego) (Euronext Amsterdam / NASDAQ:ASML), Cymer (ASML Holding) (Euronext Amsterdam / Nasdaq:ASML), ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning (Euronext Amsterdam / Nasdaq:ASML)
4. **Capacity**: Unknown. One source per scanner; output is tied to ASML EUV scanner shipments. No published source or laser capacity figures found. (No source states annual source or CO2 laser build capacity. Capacity is effectively ASML's scanner output plus TRUMPF laser output.) [unknown]
5. **Capacity expansions**: ASML (Cymer, San Diego); 1,000 W source proof of concept tested at San Diego research facility in 2025; industrialisation into NXE/EXE roadmaps pending; Announced Feb 2026; product timing unknown (reports say by 2030); announced [hypothesis] <https://www.techpowerup.com/346671/asml-boosts-euv-power-to-1-000w-for-better-yields-and-lower-chip-costs>
6. **Qualification and lead times**: Not a merchant product: sources are co-developed with ASML and qualified inside the scanner. Requirements include dose stability, 24/7 uptime, collector lifetime and tin debris control. The CO2 laser supplier is locked in by years of joint development (hypothesis). Typical new-supplier qualification multiple years (hypothesis).; lead time Unknown; multi-year for any new source or laser supplier (hypothesis). [hypothesis]
7. **Substitutes**: Gigaphoton / Komatsu LPP tin source (also CO2 laser driven): Developed to pilot stage; no known production scanner uses it. Low near-term feasibility (hypothesis). [hypothesis]; Alternative drive: solid-state (1 micron) lasers instead of CO2: Research stage; CO2 is far more efficient at converting to EUV with tin. Low (hypothesis). [hypothesis]; Free-electron-laser, synchrotron or xenon discharge sources: Research or too low power for volume production. Not feasible near term (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ASML says it is raising source power to meet customers' dose needs, implying source power is a throughput constraint. No shortage of source modules or lasers is documented. (2025-03-05) [verified] <https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm>
9. **Inputs (suppliers to the makers)**: High-power pulsed CO2 drive laser and amplifier chain (component; constrained: yes); EUV collector: multilayer-coated large ellipsoidal mirror (component; constrained: yes); CO2 laser optics: diamond/ZnSe windows, mirrors, lenses (component; constrained: unknown); Tin droplet generator and high-purity tin (component; constrained: unknown); Hydrogen buffer gas, vacuum vessel and pumps for the source (component; constrained: no; terminal: Commodity gas and generic vacuum hardware)
10. **Expansion equipment**: Multilayer (Mo/Si) deposition and metrology tools for collector mirrors (equipment; constrained: unknown)

### L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles (`euv-mask-blanks-pellicles`)

Claims by class: verified 1, management_projection 8, hypothesis 4 | priority high

1. **Product**: EUV mask blank: ULE-type low-thermal-expansion glass substrate (6025 format, 152 x 152 x 6.35 mm, sub-nm flatness and roughness), Mo/Si multilayer (about 40 pairs, roughly 70 percent reflectivity at 13.5 nm) with Ru capping layer, Ta-based or alternative absorber, back-side conductive coating, qualified to near-zero printable defects. EUV pellicle: membrane (polysilicon/SiNx-based today, CNT or other for higher power) with EUV transmission about 90 percent or more, mounted on a frame.
2. **Demand growth to 2030**: Hoya says it expects medium-term EUV blank growth above 10 percent a year (company statement of expectation); no verified unit figures or 2030 volumes found. Pellicle demand rises with EUV tool installs and source power. Market-research reports exist but could not be opened. (Hoya IR review says EUV blank demand grew strongly on AI chips and expects >10% medium-term growth. Veeco 10-Q says EUV adoption continues to drive demand for IBD used in mask blank production.) [hypothesis] <https://www.hoya.com/ir/2026/en/review/it.html>
3. **Makers**: 10 makers: 1 keep, 8 keep_flagged, 1 not_checked; listed: HOYA Corporation (TSE:7741), AGC Inc. (TSE:5201), S&S Tech (KOSDAQ:101490), Mitsui Chemicals (TSE:4183), Shin-Etsu Chemical (TSE:4063), Veeco Instruments (Nasdaq:VECO)
4. **Capacity**: Unknown in absolute units. AGC target: about 30 percent above its 2025 capacity by gradual expansion from January 2024. Mitsui Chemicals CNT pellicle plan: 5,000 sheets/year at Iwakuni-Ohtake, construction tentatively ending December 2025; actual start-up not confirmed. (Company releases as surfaced by search results; originals not opened.) [management_projection] <https://www.agc.com/en/news/pdf/20230427e.pdf>
5. **Capacity expansions**: AGC; EUV mask blank capacity expansion in Japan under METI supply-chain program; adds about 30% above 2025 level (gradual); capex unknown; from Jan 2024; announced [management_projection] <https://www.agc.com/en/news/pdf/20230427e.pdf>; Hoya; New plant adjacent to existing Singapore facility for EUV blanks; adds unknown; capex unknown; unknown; announced [management_projection] <https://www.hoya.com/ir/2026/en/review/it.html>; Mitsui Chemicals; CNT EUV pellicle mass-production line at Iwakuni-Ohtake Works; adds 5,000 sheets per year; capex unknown; construction tentatively ended Dec 2025; announced [management_projection] <https://jp.mitsuichemicals.com/en/release/2024/2024_0528_1/index.htm>; Mitsui Chemicals; NEDO-backed development of pellicles with 95%+ transmittance and durability for 10,000+ wafers at 1000 W; adds n/a; capex unknown; selected April 2026; announced [management_projection] <https://jp.mitsuichemicals.com/en/release/2026/2026_0423_2/index.htm>
6. **Qualification and lead times**: Blank vendors are qualified by mask shops (Toppan, DNP, Photronics, TSMC, Samsung, Intel in-house shops and others) and by the chipmakers against defect-density, flatness and reflectivity specs, inspected with EUV actinic tools. Pellicles must be qualified by ASML and chipmaker for transmission, thermal and particle durability at rising source power. Hoya reportedly expects customers may move toward multi-sourcing but intends to remain primary supplier.; lead time Not found in sources; qualification of a new blank supplier typically takes years (hypothesis). New IBD tools and a new plant (Hoya Singapore) take 1 to 3 years. [hypothesis] <https://www.hoya.com/ir/2026/en/review/it.html>
7. **Substitutes**: No substitute for a reflective multilayer blank at 13.5 nm; alternatives are other absorber/multilayer designs (phase-shift, high-k absorbers) inside the same blank format: Not a substitute; they are blank upgrades for High-NA. [hypothesis]; Pellicle-less EUV operation (current practice for much DRAM/logic use): Feasible at lower source power and with yield cost; becomes harder as power and utilization rise. Veeco says pellicles increasingly protect masks as utilization scales. [management_projection]; Alternative pellicle membranes (CNT from Mitsui/imec, other materials): In development; Mitsui NEDO project targets 95%+ transmittance for 1000 W sources. [management_projection]
8. **Shortage and pricing evidence**: Shortage: Hoya and AGC reportedly hold about 93 percent share of EUV blanks; Hoya, AGC and S&S Tech about 85 percent of photomask blank capacity per other report. Concentration is evidence of constraint, not a stated shortage. (2026) [hypothesis] <https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-EUV-Mask-Blanks-Supply-43623671>; Shortage: AGC and METI-backed expansion of EUV blank capacity (about 30 percent above 2025), indicating capacity tightness. (2023-04-27) [management_projection] <https://www.agc.com/en/news/pdf/20230427e.pdf>; Shortage: Veeco reports IBD demand tied to EUV blanks and wins pellicle production business at a Tier 1 foundry. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
9. **Inputs (suppliers to the makers)**: Ultra-low-expansion glass and synthetic fused silica for masks and optics (material; constrained: yes); Carbon nanotube and polysilicon pellicle membranes and frames (material; constrained: unknown); Molybdenum, silicon, ruthenium and tantalum-based absorber target materials (raw_material; constrained: unknown; terminal: Metals and targets are commodity-like inputs here; no data found.)
10. **Expansion equipment**: Ion beam deposition systems for Mo/Si multilayers (equipment; constrained: yes); EUV actinic mask and blank inspection tools (equipment; constrained: yes)

### L3 EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates (`euv-optics-zeiss`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority high

1. **Product**: Sets of 6 (low-NA) to 8+ (High-NA, larger anamorphic) aspheric/freeform mirrors plus illuminator and collector mirrors, with Mo/Si multilayer coatings (about 65-70% reflectivity per mirror), figure error well below 0.1 nm RMS, on ULE glass or Zerodur-class glass-ceramic substrates; delivered as integrated, aligned, vacuum-compatible optical columns.
2. **Demand growth to 2030**: ASML is lifting low-NA EUV output capacity by about 30% from roughly 65 systems in 2026 and is evaluating another 30% for 2028; High-NA adds optics of much larger content per tool. Optics demand therefore scales roughly with EUV tool shipments (low-NA about 65 in 2026 to perhaps 85-110 by 2028-2030, plus High-NA). (Derived from a trade press summary of ASML capacity plans (via web search result, not opened). Roughly 65 systems and the 30% steps are as reported; the 2030 range is my extrapolation.) [hypothesis] <https://tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Corning Incorporated (NYSE:GLW)
4. **Capacity**: Not disclosed. Zeiss SMT optics output is the stated cap on ASML scanner output; Zeiss is adding about 25,000 square metres in Oberkochen, plus capacity in Wetzlar, Roßdorf and Jena, but the output gain was not quantified. (EE Times Japan analysis (reported in search summary) notes the July 2026 announcement did not say how much quality-compliant EUV optics output will rise.) [unknown] <https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2026/smt-capacity-expansion.html>
5. **Capacity expansions**: Carl Zeiss SMT (Carl Zeiss AG, private foundation-owned); About 25,000 m2 of additional production and related space at Oberkochen; new office building occupied July 2026 (groundbreaking May 2022); added capacity at Wetzlar, Roßdorf and Jena; adds Not quantified; capex Not found; Milestone July 2026; ongoing; under_construction [hypothesis] <https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2026/smt-capacity-expansion.html>
6. **Qualification and lead times**: Qualification is effectively co-development: ASML and Zeiss SMT run an exclusive strategic cooperation under a multi-agreement contractual framework (ASML 20-F exhibit 4.8). Substrate suppliers must meet nm-scale thermal expansion homogeneity, defect-free bulk and polishability; the optics need metrology traceable to picometres. Lead time for a High-NA optical column is multi-year (hypothesis).; lead time Multi-year for new optics generations (hypothesis); no published figure. [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit48.htm>
7. **Substitutes**: No alternative optics maker for EUV scanners; Chinese programmes (e.g. CIOMP, Changchun) and others pursue domestic EUV optics: Very low in the 2030 window; no commercial EUV optics source outside Zeiss is known to me (hypothesis). [hypothesis]; Fewer-mirror or different-wavelength approaches (DUV multi-patterning, nanoimprint) to reduce EUV demand: Partial; they shift but do not remove demand for leading-edge logic and DRAM EUV layers. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Zeiss SMT production capacity is named by ASML as the limit on the number of lithography systems it can produce. (2026-02-25) [verified] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>; Pricing: Zeiss SMT is sole and exclusive optics supplier to ASML, which pays an exclusive-cooperation arrangement; ASML historically invested in Zeiss SMT (about EUR 1bn R&D funding plus a 24.9% stake, 2016, from my knowledge, not re-verified here). (2016) [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit48.htm>
9. **Inputs (suppliers to the makers)**: Ultra-low-expansion glass (ULE, Zerodur) and synthetic fused silica blanks (material; constrained: unknown)
10. **Expansion equipment**: Picometre-class interferometers and surface metrology (equipment; constrained: unknown); Ion beam figuring and multilayer deposition systems for mirrors (equipment; constrained: unknown)

### L3 EUV and ArF photoresists and high-purity process chemicals (`euv-photoresist-chemicals`)

Claims by class: hypothesis 10, unknown 1 | priority high

1. **Product**: Chemically amplified and metal-oxide EUV resists; ArF immersion/dry and KrF resists; underlayers and anti-reflective coatings; developers (TMAH) and rinses; semiconductor-grade (SEMI G4/G5, ppt-level metals) acids, solvents, peroxide and ammonia. Liquids shipped in ultra-clean filtered packaging.
2. **Demand growth to 2030**: Not found as a verified figure. Qualitative: EUV layer counts rise with N3/N2 logic and 1b/1c DRAM; Japanese suppliers are adding capacity (JSR metal-oxide resist ramp, Shin-Etsu Isesaki plant, TOK Korea plant). (Search snippets only; no quantified 2030 forecast read.) [unknown] <https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography>
3. **Makers**: 11 makers: 3 keep, 7 keep_flagged, 1 not_checked; listed: Tokyo Ohka Kogyo (TOK) (TSE:4186), Shin-Etsu Chemical (Shin-Etsu MicroSi) (TSE:4063), Sumitomo Chemical (TSE:4005), Fujifilm Electronic Materials (subsidiary), DuPont (Rohm and Haas Electronic Materials) (NYSE:DD), Merck KGaA / EMD Electronics (AZ Electronic Materials) (XETRA:MRK)
4. **Capacity**: Global capacity not found. Maker data points: Nanda Optoelectronic ArF resist design capacity about 50 t/yr; Tongcheng (Kempur) Shanghai semiconductor resist total about 1,000 t; Dinglong 300 t line started March 2026 (per Chinese press). (Chinese-language press snippets; tonnage definitions differ by source and one source conflicts with another on Nanda.) [hypothesis] <https://finance.eastmoney.com/a/202609243883866719.html>
5. **Capacity expansions**: JSR (Inpria); Taiwan photoresist plant via JV with Wah Lee and LCY; first production-scale metal-oxide resist facility ramping in South Korea; capex unknown; 2025-2026; under_construction [hypothesis] <https://www.tomshardware.com/tech-industry/jsr-builds-first-taiwan-photoresist-plant-as-japanese-materials-makers-race-to-embed-next-to-tsmc>; Shin-Etsu Chemical; New photoresist facility at Isesaki, Gunma; capex JPY 83 billion (press); unknown; announced [hypothesis] <https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography>; Tokyo Ohka Kogyo; Photoresist plant in South Korea; capex JPY 20 billion (press); unknown; announced [hypothesis] <https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography>; Dinglong (Hubei); 300 t semiconductor materials line in production; capex unknown; Mar 2026; completed [hypothesis] <https://finance.eastmoney.com/a/202609243883866719.html>
6. **Qualification and lead times**: Fab-specific co-development with scanner and process; defect and metal-contamination qualification per layer. Chinese makers say validation has shortened from 1-2 years to 6-12 months (company claim). Korean Dongjin took years before Samsung used its EUV resist on one layer in 2022.; lead time Customer qualification roughly 1-2 years typical; supplier delivery lead time reportedly about 4 months at JSR (Dec 2026 report). [hypothesis] <https://www.trendforce.com/news/2026/12/01/breaking-photoresist-supply-squeeze-threatens-chinas-advanced-node-push-as-jsr-lead-times-reportedly-hit-4-months/>
7. **Substitutes**: Metal-oxide resists (JSR/Inpria, Adeka) and dry resist (Lam) replacing chemically amplified resists on some EUV layers: Complementary, still same makers or adjacent equipment suppliers; does not remove the supplier concentration. [hypothesis]; Domestic Chinese/Korean ArF and KrF resists: Early: ArF localisation reported under 5%; EUV none in China. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: JSR, TOK and Shin-Etsu set new global prices effective 1 Oct 2026; high-end ArF long-term quotes up 16-22% (Chinese press); overseas suppliers cite tight capacity. (2026-12-01) [hypothesis] <https://www.trendforce.com/news/2026/12/01/breaking-photoresist-supply-squeeze-threatens-chinas-advanced-node-push-as-jsr-lead-times-reportedly-hit-4-months/>; Pricing: Three Japanese leaders raised prices at once in Oct 2026, indicating oligopoly pricing power. (2026-09-24) [hypothesis] <https://finance.eastmoney.com/a/202609243883866719.html>
9. **Inputs (suppliers to the makers)**: Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists (chemical; constrained: unknown); Ultra-pure filtration, purification and contamination-free packaging for resists (component; constrained: unknown); Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH (chemical; constrained: no)
10. **Expansion equipment**: Coater/developer tracks and resist quality metrology (equipment; constrained: yes); Clean-room polymerisation, blending and filling lines (equipment; constrained: unknown)

### L3 FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI (`fc-bga-substrate-equipment`)

Claims by class: verified 1, hypothesis 5, unknown 2 | priority high

1. **Product**: Complete process tools for high-layer-count build-up IC substrates (fine line/space of roughly 8/8 um and below, large panel formats): CO2/UV laser via drills, vacuum laminators for ABF film, desmear and electroless/electrolytic copper plating lines, direct-imaging exposure systems, and optical inspection/AOI.
2. **Demand growth to 2030**: Unknown for the tools themselves. Derived from substrate capex: no figure found. (Not found; substrate makers (Unimicron, Ibiden) are raising capex but no equipment-market forecast was retrieved.) [unknown] <https://trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-2>
3. **Makers**: 8 makers: 2 keep, 4 keep_flagged, 2 not_checked; listed: KLA Corporation (Orbotech) (Nasdaq:KLAC), MKS Inc (Atotech) (Nasdaq:MKSI), SCHMID Group N.V. (Nasdaq:SHMD), Nova Ltd. (Nasdaq:NVMI), Mitsubishi Electric (TSE:6503), Ushio Inc (TSE:6925)
4. **Capacity**: Unknown. No tool-maker output figures found. (Tool makers do not publish unit capacity; the key limit is reportedly subcomponent (servo/motor/controller) supply.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Substrate makers qualify each tool on their own lines with ABF film and chip customers (Nvidia, AMD, Broadcom, Google via ASE/TSMC). Tool-level qualification is typically months; the dominant delay is the reported 30-month delivery time (vs ~6 months before), plus installation and ramp. Substrate makers are reportedly sending letters of intent before purchase orders and paying advance deposits to secure slots.; lead time About 30 months reported (previously about 6); Unimicron reportedly says more than 80% of its equipment is at 30 months. [hypothesis] <https://www.trendforce.com/news/2026-11-26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months-amid-surging-ai-substrate-demand/>
7. **Substitutes**: Buy more substrates from existing idle or older lines, or use second-hand tools: Low-moderate: fine-line ABF needs current-generation tools; older lines are not capable of large AI substrates. [hypothesis]; Glass-core or panel-level substrates and silicon/organic interposer alternatives: Not near-term; they need their own new equipment (laser-induced etch, panel plating) and are 2028+ ramps. [hypothesis]; Chinese domestic tool makers (Han's Laser, domestic DI and plating suppliers): Partial for mid-end; unproven at AI-grade fine line. Not verified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Equipment lead times reportedly rose from about 6 to about 30 months; orders piling up for bonding and cutting tools; letters of intent and advance payments to tool makers. (2026-11-26) [hypothesis] <https://www.trendforce.com/news/2026-11-26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months-amid-surging-ai-substrate-demand/>; Shortage: ASE states IC substrates are prone to supply shortages as they come from a limited number of suppliers (Kinsus, Nan Ya PCB, Unimicron). (2026-04-01) [verified] <https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm>
9. **Inputs (suppliers to the makers)**: Precision servo motors, drives, linear stages and motion controllers (Japan) (component; constrained: yes); CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources (component; constrained: unknown); Plating, desmear and etch chemistry and plating-line tanks/rectifiers (chemical; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L3 Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology (`hybrid-bond-prep-cmp-plasma`)

Claims by class: verified 2, management_projection 1, hypothesis 6, unknown 1 | priority high

1. **Product**: Wafer-level CMP tools (copper and dielectric, 300 mm), post-CMP and plasma-activation modules, CMP slurry tuned for Cu/SiO2 or SiCN hybrid-bond surfaces (copper dishing in the single-digit nm range, sub-nm roughness, very low particle and scratch count), buffing and post-CMP cleaners, and nm-level surface and particle metrology (AFM, optical profilometry, inspection).
2. **Demand growth to 2030**: Not quantified for hybrid-bond prep alone. Drivers: HBM4E/HBM5 and 3D logic adopting hybrid bonding; Entegris says hybrid-bonding CMP is a new served market. Third-party: CMP materials market about USD 3.8B in 2025 to USD 4.2B in 2026 (+10.3%). (Market figures from TECHCET via a Chinese news search snippet (not opened). Entegris slide only states hybrid bonding CMP is a new addressable market expansion, with no number. SK hynix expects large-scale hybrid bonding starting with a next-generation HBM (press, TheElec via cls.cn).) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm>
3. **Makers**: 21 makers: 3 keep, 17 keep_flagged, 1 not_checked; listed: Applied Materials (NASDAQ:AMAT), Entegris (NASDAQ:ENTG), Camtek (NASDAQ and TASE:CAMT), Nova (NASDAQ:NVMI), Onto Innovation (NYSE:ONTO), ACM Research (NASDAQ:ACMR)
4. **Capacity**: Unknown. No maker publishes hybrid-bond-specific CMP, plasma or metrology capacity. Fujifilm states CMP slurry plants in Arizona, Hsinchu, Tainan, Cheonan and Kumamoto, with a Zwijndrecht (Belgium) plant planned for spring 2026 (no volume given). (Equipment and consumables are shipped to qualified customers as general CMP/metrology products; hybrid-bond volume is still small (HBM uses TCB today; hybrid bonding is expected from HBM4E or later).) [unknown] <https://www.fujifilm.com/jp/en/news/hq/12973>
5. **Capacity expansions**: Applied Materials / Besi; Expanded strategic partnership beyond hybrid bonding into new interconnect architectures; Applied is a shareholder in Besi; 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm>; Fujifilm; Launched advanced-packaging CMP slurry and buffing cleaner for hybrid bonding; new slurry plant in Zwijndrecht, Belgium planned spring 2026; 2025-2026; announced [hypothesis] <https://www.fujifilm.com/jp/en/news/hq/12973>; Camtek; Hawk platform launched Feb 2025 for chiplets, HBM and hybrid bonding inspection; 2025; completed [verified] <https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm>; SK hynix (customer); Reported order of about KRW 20B hybrid-bonding related equipment including Applied Materials CMP and plasma tools; 2026; announced [hypothesis] <https://www.cls.cn/detail/2330586>
6. **Qualification and lead times**: Each CMP tool, slurry, pad, cleaner and metrology recipe must be qualified on the customer's own copper/oxide stack: dishing and erosion, roughness, scratch and particle counts, then bond yield after anneal. Metrology is matched to the customer's defect libraries. Consumable changes force re-qualification, giving incumbents stickiness. Entegris cites 55+ engagements and 'POR wins' in advanced packaging inflections.; lead time Typically 6-18 months of customer qualification for slurry/pad; equipment orders about 6-12 months (hypothesis from industry knowledge; not found in a source). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm>
7. **Substitutes**: Thermo-compression bonding with micro-bumps (TCB) instead of hybrid bonding, which removes the need for atomic-flat CMP surfaces: Fully used today for HBM up to 16-high; hybrid bonding is expected only from HBM4E/HBM5 or for 3D logic, so TCB is a real alternative while stacks fit within height limits. [hypothesis]; Direct bonding without CMP: Not feasible; flatness from CMP is a hard physical requirement. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: No price increases or allocation found. Consumable and tool suppliers cite share-of-wallet gains (new served market) rather than pricing. [management_projection] <https://www.sec.gov/Archives/edgar/data/1101302/000114036126042892/ef20085135_ex99-2.htm>
9. **Inputs (suppliers to the makers)**: CMP slurries, pads and post-CMP cleaners (material; constrained: unknown); Wafer and mask inspection and metrology for yield (equipment; constrained: unknown); Colloidal silica and ceria abrasive particles for CMP slurry (raw_material; constrained: unknown; terminal: Specialty chemical; not worth decomposing further.)
10. **Expansion equipment**: CMP polishing tools with integrated post-CMP clean (equipment; constrained: unknown); Plasma activation and surface-clean modules for wafer bonding (equipment; constrained: unknown)

### L3 Precision DUV/UV optics, lasers and light sources for inspection tools (`inspection-optical-subsystems`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: UV/DUV laser sources (266 nm CW and pulsed DPSS, 193 nm excimer/solid-state, ~199 nm mask-inspection sources), broadband DUV lamps, and high-NA UV objectives, illuminators, filters, windows and mirrors made of UV-grade fused silica or CaF2 with low-damage coatings.
2. **Demand growth to 2030**: unknown; follows wafer and mask inspection tool shipments (No primary source found. A secondary market report (snippet only, unverified) puts the 266 nm laser market at about USD 144 million for pulsed lasers in 2025, with semiconductor inspection and metrology about 41.8% of applications.) [unknown] <https://pmarketresearch.com/?p=2343340>
3. **Makers**: 6 makers: 1 keep, 4 keep_flagged, 1 not_checked; listed: Coherent Corp. (NYSE:COHR), MKS Instruments (Spectra-Physics / Newport) (Nasdaq:MKSI), Hamamatsu Photonics (TSE:6965.T), Ushio Inc. (TSE:6925.T), Fujian Castech Crystals (SZSE:002222.SZ)
4. **Capacity**: unknown (No capacity figures for UV inspection lasers or UV optics were found in filings or search results.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Parts are designed into each inspection platform; requirements include wavelength and linewidth, noise, power stability, beam pointing, multi-thousand-hour lifetime under UV exposure, and optics damage thresholds. A change of supplier typically needs re-validation of tool performance. Specific lead times not found.; lead time unknown (likely many months to years for design-in; hypothesis) [hypothesis] <https://www.coherent.com/feol>
7. **Substitutes**: Solid-state or fibre-based DUV sources in place of excimer lasers or lamps: Emerging; a Chinese Academy of Sciences solid-state 193 nm source reported only 70 mW at 6 kHz, and a 199 nm fibre source for mask inspection 50 mW; lab-stage, not drop-in replacements [hypothesis]; Electron-beam inspection (no UV optics) for some defect classes: Used where optical resolution runs out, but far slower, so it complements rather than replaces optical inspection [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Coherent 10-K for FY ended June 2026 lists DUV among its defined terms and mentions sole-source suppliers; no shortage of inspection optics documented [hypothesis] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm>
9. **Inputs (suppliers to the makers)**: Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion (material; constrained: unknown); UV-grade fused silica and calcium fluoride optical blanks (material; constrained: unknown); Pump lasers and diodes for DPSS UV lasers (component; constrained: no)
10. **Expansion equipment**: Low-damage UV optical coatings and precision polishing services (process; constrained: unknown)

### L3 High-speed TDI/CMOS image sensors and GPU compute for defect classification (`inspection-sensors-compute`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Time-delay-integration (TDI) line-scan image sensors (CCD, CMOS or hybrid CCD-on-CMOS), high-speed area CMOS sensors, and the frame-grabber/FPGA/GPU compute that processes the image stream to find and classify wafer defects. Typical form: bare sensor die or packaged sensor integrated into the inspection tool optical head (UV/DUV-sensitive, back-illuminated for dark-field), with multi-gigapixel-per-second readout.
2. **Demand growth to 2030**: unknown; follows wafer-inspection tool demand (Parent record cites KLA backlog rising from $7.86B to $12.57B in a year, but no sensor-specific growth figure was found.) [unknown]
3. **Makers**: 8 makers: 3 keep_flagged, 5 not_checked; listed: Hamamatsu Photonics (TSE:6965), Teledyne Technologies (Teledyne DALSA / Teledyne e2v) (NYSE:TDY), Basler AG (Xetra:BSL), Vieworks (KOSDAQ:100120), NVIDIA (Nasdaq:NVDA), Tower Semiconductor (Nasdaq/TASE:TSEM)
4. **Capacity**: unknown (No capacity figures found for TDI/inspection sensors; volumes are small custom runs.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Sensor must be co-designed with the tool optics and readout (UV/DUV quantum efficiency, line rate, noise, dynamic range); tool makers qualify within a tool platform, which locks suppliers in for the platform life. Hypothesis from general knowledge.; lead time unknown (likely multi-year design-in, months for wafer fabrication) [hypothesis] <https://www.baslerweb.com/en-us/use-cases/semicon-inspection-tdi-camera/>
7. **Substitutes**: Digital TDI built from multi-line CMOS sensors with FPGA accumulation: Feasible and cheaper but lower sensitivity/noise performance than true TDI; used in less demanding inspection [hypothesis]; Photomultiplier tubes / point detectors in laser-scanning dark-field tools (Hamamatsu): Already used in some wafer inspection architectures [hypothesis]; FPGA or ASIC image processing instead of GPUs: Feasible; GPU use is a convenience, not a necessity [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: unknown [unknown]
10. **Expansion equipment**: unknown [unknown]

### L3 Ion beam deposition tools for multilayer mirror coating on blanks (`ion-beam-deposition-tools`)

Claims by class: management_projection 1, hypothesis 2, unknown 1 | priority high

1. **Product**: Ultra-low-defect ion beam deposition (IBD) cluster system that deposits about 40 alternating Mo/Si layers plus a Ru cap and absorber onto 152x152 mm low-expansion glass blanks, with sub-angstrom thickness control and near-zero added defects. Multi-chamber vacuum tool (Veeco NEXUS IBD-LDD class).
2. **Demand growth to 2030**: Rising; Veeco says EUV adoption continues to drive IBD demand and its roadmap supports High-NA and larger-format masks. No quantified 2030 figure found. (Qualitative company statement only) [management_projection] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
3. **Makers**: 2 makers: 1 keep, 1 not_checked; listed: Veeco Instruments Inc. (Nasdaq:VECO)
4. **Capacity**: Unknown; tool output believed to be a handful of systems per year (not found). (No installed base or unit capacity figure found) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Blank makers qualify a tool on added-defect density at tens-of-nm size, reflectivity and thickness uniformity, checked with actinic inspection, then transfer to HVM. Lead time believed 12-18 months (hypothesis).; lead time unknown (hypothesis 12-18 months) [hypothesis]
7. **Substitutes**: Magnetron/DC sputtering with defect reduction, or custom in-house IBD: Not verified; IBD described as process tool of record in web snippets (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Broad-beam ion sources, grids and power supplies for IBD (component; constrained: unknown); High-purity Mo, Si and Ru sputtering targets (material; constrained: unknown); UHV pumps and cleanroom blank-handling robots (component; constrained: unknown)
10. **Expansion equipment**: Actinic EUV blank inspection (Lasertec) (equipment; constrained: yes)

### L3 Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn (`low-cte-glass-cloth`)

Claims by class: verified 1, hypothesis 17 | priority high

1. **Product**: Low-CTE (T-glass / Nittobo 'T-glass', roughly 2.8 ppm/K glass fibre, next-generation about 2.0 ppm/K reported) woven glass fabric, ultra-thin styles (about 10-30 micron class) in rolls, plus the continuous-filament glass yarn it is woven from; also low-Dk (NE-glass) cloth for high-speed boards as a neighbouring product on the same looms and furnaces.
2. **Demand growth to 2030**: Not quantified from a primary source. Press and consultants say AI accelerator and substrate demand exceeds supply through at least 2027; Nittobo targets about 3x (later reported up to about 3.6x) T-glass capacity. (Capacity targets are supply-side proxies for expected demand. No stated demand figure to 2030 was found.) [hypothesis] <https://www.tomshardware.com/tech-industry/artificial-intelligence/glass-cloth-could-be-the-next-great-ai-shortage-as-major-manufacturers-scramble-to-secure-critical-material-japanese-manufacturer-courted-by-apple-nvidia-google-and-amazon>
3. **Makers**: 9 makers: 8 keep_flagged, 1 not_checked; listed: Nitto Boseki Co., Ltd. (Nittobo) (TSE:3110), Fulong Glass Fiber (福隆玻纖), Chiayi, Taiwan (subsidiary), Chien Jung / Jian Rong (建榮, Baotek) (TPEx:5340), Nan Ya Plastics (TWSE:1303), Taiwan Glass Industry Corp. (TWSE:1802), Fulltech Fiber Glass (富喬 / Fu Chiao) (TWSE:1815)
4. **Capacity**: Nittobo currently about 90% of T-glass; Fukushima expansion about 3x for leading-edge IC T-glass cloth (mass production planned fiscal Q4 2026, i.e. Jan-Mar 2027); later report of 3.6x target; Taiwan capacity targeted to double from 2025 by March 2028. Absolute tonnes or metres not found. (All figures from press reports of company statements; Nittobo release not opened.) [hypothesis] <https://finance.technews.tw/2026/11/06/fiberglass-cloth-boom-nitto-boseki-raises-forecast-boosts-t-glass-expansion/>
5. **Capacity expansions**: Nittobo; Add glass cloth production equipment at Fukushima business centre; about 3x current leading-edge IC T-glass cloth output; adds about 2x additional (3x total) T-glass cloth; later reported 3.6x target; capex about JPY 15bn (partly METI-subsidised per press); Announced 2025-08-29; production start fiscal Q4 2026 (Jan-Mar 2027); under_construction [hypothesis] <https://www.digitimes.com/news/a20250901PD242.html>; Nittobo (Taiwan: Fulong Glass Fiber, Chiayi); T-glass mass production ceremony; glass-melting furnace and yarn capacity in Taiwan; Taiwan capacity to double from 2025 levels by March 2028; JPY 80bn semiconductor-materials commitment across Japan and Taiwan; capex JPY 80bn (Japan and Taiwan semiconductor materials, press); Feb 2026 ceremony; doubling by Mar 2028; under_construction [hypothesis] <https://ec.ltn.com.tw/article/breakingnews/5340179>; Nan Ya Plastics; Weaving of Nittobo yarn into cloth; about 20% of Nittobo cloth to be woven by Nan Ya by 2027; capex unknown; through 2027; announced [hypothesis] <https://trendforce.com/news/2025/11/28/news-nittobo-expands-glass-fiber-output-with-nan-ya-nan-ya-to-handle-20-by-2027-amid-ai-surge>; Taiwan Glass; High-end lines from 4 to 12 in 2025 (NT$2.25bn); further NT$2bn expansion approved targeting 2027; passed Low-Dk and Low-CTE qualifications; capex NT$2.25bn plus NT$2bn; 2025-2027; under_construction [hypothesis] <https://money.udn.com/money/story/5612/9562886>; Fulltech (Fu Chiao); High-end share rising from 45% to 60% in 2026; new Thailand plant, volume production planned H2 2027; capex unknown; H2 2027; announced [hypothesis] <https://news.tvbs.com.tw/money/4038193>; Nittobo; Next-generation T-glass (about 2.0 ppm vs 2.8 ppm) reportedly planned for 2028; customers may include Nvidia and Apple; capex unknown; 2028; announced [hypothesis] <https://www.trendforce.com/news/2026/02/04/news-nittobo-reportedly-plans-2028-next-gen-t-glass-customers-may-include-nvidia-apple-and-others/>
6. **Qualification and lead times**: Glass cloth must be qualified by the laminate maker (Resonac, Panasonic, Mitsubishi Gas Chemical, Doosan, etc.), then the substrate maker (Ibiden, Unimicron, Shinko, AT&S, Samsung EM) and finally the chip designer (Nvidia, Apple, Google, AMD, Amazon). Needs tight thickness uniformity, low CTE, no pinholes or filament defects, stable resin impregnation and drilling behaviour.; lead time Not found from primary source; press implies 1-2 years of qualification; new furnace and weaving lines roughly 18-24 months (Nittobo Fukushima announced Aug 2025, production Q4 FY2026). Reported: Taiwan Glass passed Low-Dk and Low-CTE cloth qualification and was reported in April 2026 as passing Ibiden and Resonac qualification (unconfirmed press). [hypothesis] <https://udn.com/news/story/7255/9580592>
7. **Substitutes**: Quartz (fused silica) fabric and other ultra-low-CTE glass such as NE/S-glass: Technically possible but costlier and narrower supply; not scalable near term. Hypothesis. [hypothesis]; Glass-core substrates (glass replaces the organic core entirely) as a longer-term route; Yole frames T-glass shortage and glass core as linked: Years from volume; needs new equipment and qualification; 2028-2030 earliest for volume. Hypothesis. [hypothesis]; Chinese and other Taiwanese weavers' low-CTE cloth (Taiwan Glass, Fulltech, Chinese makers): Reported progress at Taiwan Glass; Chinese makers reported lagging on yield and stability for T-glass and NE-glass. Partial and slow. [hypothesis]; Reduce glass content / change core design (thinner cores, different resin systems, E-glass cores with larger CTE mismatch tolerance): Limited for large AI packages where warpage is the problem. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Silicon Motion 20-F names shortages of packaging components including T-Glass substrate as a material risk to meeting customer demand. (2026-04-30) [verified] <https://www.sec.gov/Archives/edgar/data/1329394/000119312526197184/d17718d20f.htm>; Shortage: Yole: most of Nittobo 2025 and 2026 output already committed to hyperscale customers; new capacity not before mid-2027; Nittobo about 90% share. (2026) [hypothesis] <https://www.yolegroup.com/strategy-insights/ai-supply-chain-at-risk-between-t-glass-shortage-and-emerging-glass-core/>; Shortage: Taiwan industry view that cloth shortage persists into second half of next year (2027). (2026) [hypothesis] <https://ec.ltn.com.tw/article/breakingnews/5340179>; Pricing: Nittobo raised composite-material prices up to 20% in mid-2025 (excluding IC-substrate glass fabric); a later report says it considers T-glass price increases largely done with no further hikes planned. (2026-08-06) [hypothesis] <https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/>; Pricing: Ordinary electronic fiberglass cloth up about 50% last year in China with further price adjustments; Fulltech reportedly raised E-glass prices 30% in H2 2026. (2026) [hypothesis] <https://money.udn.com/money/story/5607/9338993>
9. **Inputs (suppliers to the makers)**: High-purity glass batch (silica sand, alumina, magnesia) for T-glass (raw_material; constrained: no; terminal: Mined and refined commodity minerals.); Silane coupling agents and sizing chemicals for glass cloth finishing (chemical; constrained: unknown); Platinum and rhodium alloy for bushings (raw_material; constrained: unknown; terminal: Mined precious metal.)
10. **Expansion equipment**: Glass-melting furnaces and platinum-rhodium fibre-drawing bushings (equipment; constrained: yes); Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines (equipment; constrained: unknown)

### L3 i-line/KrF steppers and scanners with large-field stitching for interposer wiring (`mature-node-litho-steppers`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: i-line (365 nm) and KrF (248 nm) step-and-repeat or step-and-scan exposure tools for 300 mm wafers (and emerging panels), with an enlarged or stitchable exposure field, about 0.8 to 2 micron resolution, overlay accurate enough for multi-field stitching, and high throughput.
2. **Demand growth to 2030**: Unknown as a number. Demand follows CoWoS-class interposer capacity, which TSMC and others are expanding sharply; no sourced tool-unit forecast was found. (Inferred from CoWoS interposer capacity expansion; no sourced forecast of packaging litho tool units.) [hypothesis] <https://bits-chips.com/article/asmls-xt260-i-line-scanner-set-to-become-most-advanced-litho-system-in-advanced-packaging/>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Canon Inc. (TSE (also NYSE ADR: CAJ):7751), Nikon Corporation (TSE:7731), ASML Holding N.V. (Euronext Amsterdam / NASDAQ:ASML), Ultratech (JetStep packaging steppers) (subsidiary), Ushio Inc. / Orbotech (KLA) / Adtec (maskless direct imaging) (public)
4. **Capacity**: Unknown: no unit production figures found for Canon, Nikon or ASML i-line packaging tools. (No primary source with production numbers found; SEC search found none.) [unknown]
5. **Capacity expansions**: ASML (Euronext Amsterdam / NASDAQ: ASML); Launched TWINSCAN XT:260 i-line scanner for advanced packaging, with a quoted throughput up to 270 wafers per hour; October 2025 launch; completed [hypothesis] <https://www.asml.com/products/duv-lithography-systems/twinscan-xt-260>
6. **Qualification and lead times**: Tool must hold overlay and stitching accuracy at field boundaries, run on 300 mm wafers with warped or bonded substrates, and be qualified on the foundry's process line, which usually takes many months. Foundries typically keep a single approved tool set per process step.; lead time Unknown (hypothesis: 6 to 12 months for delivery plus installation and qualification). [hypothesis]
7. **Substitutes**: Dedicated large-field packaging steppers such as Canon FPA-5520iV HR/large-field option, or ASML XT:260 scanner (launched Oct 2025, up to 270 wafers per hour per ASML): These are the main tools themselves; the XT:260 is a new competitor to Canon. [hypothesis]; Laser direct imaging or maskless lithography (Orbotech/KLA, Ushio, Adtec, SCREEN) for coarser layers: Works for substrates and panel-level wiring; not yet fine enough for most interposer layers. [hypothesis]; Reusing older DUV or leading-edge scanners (ASML, Nikon) with stitching: Technically possible but wasteful; costs far more per layer than i-line. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Large-field projection lenses and optics for i-line/KrF (component; constrained: unknown); Nanometre wafer stages, encoders and alignment systems (component; constrained: unknown); i-line mercury lamps and KrF excimer lasers (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L3 Polyimide/PBO and low-k dielectric films for RDL (`rdl-dielectrics-polyimide`)

Claims by class: hypothesis 3, unknown 1 | priority medium

1. **Product**: Photosensitive polyimide (positive and negative tone) and PBO liquid resists, low-temperature cure (about 180-250 C) grades, low-CTE grades for fan-out and panel RDL; also dry-film polyimide and low-k build-up dielectric films. Semiconductor-grade (metal ions in ppb range, filtered to sub-micron) in drums/bottles for spin or slit coating; film on rolls.
2. **Demand growth to 2030**: Unknown for this part; likely tied to advanced-packaging growth (CoWoS/fan-out/2.5D units) which industry reports put in the double digits per year (No sourced market-size figure found; own inference from advanced-packaging growth.) [hypothesis]
3. **Makers**: 10 makers: 4 keep_flagged, 6 not_checked; listed: Toray Industries (Photoneece PSPI) (TSE:3402), Fujifilm Holdings (Fujifilm Electronic Materials, ZEMATES line) (TSE:4901), Asahi Kasei (PIMEL) (TSE:3407), Sumitomo Bakelite (Sumiresin Excel CRC PBO) (TSE:4203), Qnity Electronics (DuPont electronics spin-off) (NYSE:Q), Eternal Materials (TWSE:1717)
4. **Capacity**: Unknown; no maker publishes PSPI capacity (Not found in any source searched.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer-specific qualification: lithographic resolution (few micrometer vias), cure temperature, film stress and warpage on reconstituted wafers, copper adhesion, reliability (HAST, thermal cycling), ionic purity, lot-to-lot consistency; PFAS-free formulation pressure rising.; lead time Roughly 6-18 months per grade per customer (hypothesis). [hypothesis] <https://www.oreilly.com/library/view/advances-in-embedded/9781119314134/c14.xhtml>
7. **Substitutes**: Epoxy/ABF-type build-up films, polymer-free inorganic (oxide/nitride) dielectrics in silicon RDL, low-k oxide in damascene interposer BEOL: Partial: damascene oxide used for the finest interposer layers already; polymer needed for thick stress-buffer layers. Glass-core and hybrid bonding change but do not remove demand. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Specialty diamines and dianhydrides (PMDA, ODA, BPDA, PBO monomers) (chemical; constrained: unknown); High-purity solvents (NMP, GBL, cyclopentanone) (chemical; constrained: no; terminal: yes); Photoactive compounds (diazonaphthoquinone, photoinitiators) (chemical; constrained: unknown)
10. **Expansion equipment**: Coater/developer tracks and aligners/steppers for RDL polymer patterning (equipment; constrained: unknown)

### L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles) (`silicon-wafers-300mm`)

Claims by class: verified 2, hypothesis 10 | priority medium

1. **Product**: 300 mm (12 inch) prime polished and epitaxial silicon wafers, p-type/p+ boron-doped, low defect density (COP-free or annealed), sub-nm flatness and metal contamination below 1e10 atoms/cm2; input polysilicon is 9N-11N electronic-grade; crucibles are high-purity synthetic/natural fused quartz with an ultra-pure inner layer.
2. **Demand growth to 2030**: SEMI (Oct 2026): total silicon wafer shipments +11.8% in 2026 to 14,420 million sq in, record highs each year 2027-2029, reaching 17,034 MSI by 2029 (about +18% vs 2026). TechInsights: wafer shipments about +3% per year, revenue 3.6% CAGR to 2030. 300 mm advanced-logic epi and DRAM polished wafers are the AI-driven parts. (Figures taken from web search result text of SEMI and TechInsights pages; pages not opened. 2029 vs 2026: 17,034/14,420 = 1.18.) [hypothesis] <https://www.semi.org/en/semi-press-release/semi-forecasts-11.8-percent-growth-in-silicon-wafer-shipments-in-2026-with-record-highs-expected-through-2029>
3. **Makers**: 13 makers: 4 keep, 6 keep_flagged, 3 not_checked; listed: Shin-Etsu Chemical (Shin-Etsu Handotai) (TSE:4063), SUMCO Corporation (TSE:3436), GlobalWafers Co., Ltd. (TPEx:6488), Siltronic AG (XETRA:WAF), SK Siltron (subsidiary), Wacker Chemie (XETRA:WCH)
4. **Capacity**: Not found. Hypothesis: 300 mm capacity of roughly 8-9 million wafers per month worldwide; Shin-Etsu about 30%, SUMCO about 25%, GlobalWafers about 15%, Siltronic about 12%, SK Siltron about 10%. (Own knowledge of industry share estimates; no filing or primary figure obtained.) [hypothesis]
5. **Capacity expansions**: GlobalWafers; Sherman, Texas 300 mm wafer fab (about US$3.5bn program, CHIPS Act support), plus Italy/Japan/Korea lines; adds unknown; capex about US$3.5bn (hypothesis); 2025-2028; unknown [hypothesis] <https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm>; SUMCO; Saga/Kyushu 300 mm expansion, paced down against weak non-AI demand; adds unknown; capex unknown; 2026-2028; unknown [hypothesis] <https://www.semi.org/en/semi-press-release/semi-forecasts-11.8-percent-growth-in-silicon-wafer-shipments-in-2026-with-record-highs-expected-through-2029>; Siltronic; Singapore 300 mm fab (about EUR2bn) fully ramped 2025-2026; Freiberg and Burghausen upgrades; adds unknown; capex about EUR2bn (hypothesis); 2022-2026; completed [hypothesis] <https://www.semi.org/en/semi-press-release/semi-forecasts-11.8-percent-growth-in-silicon-wafer-shipments-in-2026-with-record-highs-expected-through-2029>
6. **Qualification and lead times**: Chipmaker qualification of each wafer source per process node: defect density, flatness, metals, epi uniformity; typically 6-18 months for a new supplier or new line, and customers dual-source at a ratio. New crystal puller and polishing capacity takes 2-3 years to build and ramp; long-term contracts (LTAs) of 3-5 years with volume and price are the norm.; lead time Hypothesis: 12-18 months for furnaces, 2-3 years greenfield; supplier qualification 6-18 months. [hypothesis]
7. **Substitutes**: No substitute for silicon at leading-edge logic or DRAM; 200 mm wafers cannot be used for 300 mm tools: None [hypothesis]; Reclaimed/recycled 300 mm wafers (test and monitor wafers) reduce demand for prime wafers: Partial, only for non-product wafers [hypothesis]; Synthetic quartz or coated crucibles and recycled polysilicon reduce reliance on natural quartz: Limited; HPQ sand still core [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Fabless and IDM filers describe silicon wafer capacity as inelastic: if demand exceeds supply wafers could become limited or prohibitively expensive. Boilerplate risk language, not an active shortage. (2026-12-04) [verified] <https://www.sec.gov/Archives/edgar/data/1280263/000119312526488240/amba-20261031.htm>; Shortage: Micron lists silicon wafers among inputs whose availability is impacted by various factors; no active shortage stated. (2026-10-09) [verified] <https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm>; Pricing: Wafer prices are under pressure and wafer makers have had weak pricing outside AI-driven epi/DRAM; 300 mm contract prices largely LTA-fixed. Limited pricing power overall. (2026) [hypothesis] <https://techinsights.com/ja/node/61513>
9. **Inputs (suppliers to the makers)**: High-purity quartz sand and fused-quartz crucibles (raw_material; constrained: yes); Electronic-grade polysilicon (material; constrained: unknown)
10. **Expansion equipment**: Crystal pullers, wire saws, polishers, epi reactors (equipment; constrained: unknown)

### L3 Copper foil, plating chemistry and drill/laser consumables (`substrate-copper-foil-chemicals`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Ultra-thin (2-5 micron carrier-supported) and very-low-profile (HVLP/RTF) electrodeposited copper foil for ABF build-up and core layers; electroless and electrolytic copper plating chemistry (with desmear and etch chemicals); laser-drill and mechanical micro-drill consumables for microvias.
2. **Demand growth to 2030**: Not found as a figure for substrate-grade foil specifically. Qualitative: HVLP4-class foil in structural deficit; one cited analyst estimate (J.P. Morgan, via vendor blogs) of ~700 t/month deficit in 2026 rising to ~1,200 t/month in 2027. (Secondary vendor blog citing J.P. Morgan; could not open primary. Note this deficit is mostly for AI-server PCB/CCL (HVLP on high-speed boards) rather than ABF substrates, which use ultra-thin carrier foil/ semi-additive plating.) [hypothesis] <https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/>
3. **Makers**: 14 makers: 1 keep, 4 keep_flagged, 9 not_checked; listed: Mitsui Mining & Smelting (Mitsui Kinzoku) (TSE:5706), JX Advanced Metals (TSE:5016), Furukawa Electric (Furukawa Circuit Foil) (TSE:5801), Nan Ya Plastics (Nan Ya copper foil) (TWSE:1303), Chang Chun Group (Chang Chun Petrochemical) (TWSE:1301/1304 family (Chang Chun Petrochemical 1301 is Formosa-linked; Chang Chun Plastics 1301 uncertain)), Co-Tech Development (Taiwan Copper Foil) (TPEx:8358)
4. **Capacity**: Unknown; no total or by-maker capacity found. (No primary capacity data retrieved within the 1-search budget; SEC filings do not cover the main foreign makers.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer qualification of foil roughness/adhesion/signal loss and of plating bath fill performance on each substrate line; new foil supplier reportedly needs 12-24 months; capacity expansion cycles reported 18-24 months.; lead time 12-24 months qualification; 18-24 months expansion (hypothesis) [hypothesis] <https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/>
7. **Substitutes**: Resin-coated copper foil / alternative laminates: Partial; used in some build-up designs but still needs copper foil [hypothesis]; Semi-additive process (thin seed plating) replacing thick foil on build-up layers: Already standard for fine-line ABF layers; reduces foil use but increases plating-chemistry use [hypothesis]; Glass-core substrates with sputtered seed layers: Emerging; shifts demand from foil to sputtering targets and plating chemistry [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Mitsui Kinzoku reported to have notified a 12% USD price increase on all MicroThin copper foil from April 2026; Mitsubishi Gas Chemical reportedly 30% on resin-coated copper foil [hypothesis] <https://www.pcgamer.com/hardware/major-copper-foil-supplier-raises-prices-by-12-percent-potentially-ushering-in-a-fresh-wave-of-spikey-prices-for-pcbs-and-plenty-of-pc-components-besides/>; Shortage: HVLP foil processing fees up 30-50% since Dec 2025 (vendor blog) [hypothesis] <https://www.bestpcbs.com/blog/2026/12/hvlp4-copper-foil-shortage/>
9. **Inputs (suppliers to the makers)**: High-purity copper cathode / feedstock (raw_material; constrained: no; terminal: Raw commodity); Plating, desmear and etch chemistry (chemical; constrained: unknown)
10. **Expansion equipment**: Foil plating drums and electrodeposition lines (equipment; constrained: unknown); FC-BGA substrate equipment (laser drills) (equipment; constrained: unknown)

### L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D (`underfill-mold-compounds`)

Claims by class: hypothesis 10 | priority medium

1. **Product**: Silica-filled epoxy dielectric materials: (a) NCF, B-stage film roughly 10-30 um thick for TC bonding between HBM DRAM layers; (b) NCP paste; (c) liquid molded underfill / liquid compression molding compound for MR-MUF; (d) capillary underfill and granular/sheet EMC for 2.5D and package overmold. Needs low-alpha, low-ionic-impurity spherical silica with sub-micron to few-micron particle size, low CTE, high thermal conductivity and low warpage.
2. **Demand growth to 2030**: Unquantified in primary sources. Third-party report (via search snippet) values HBM underfill market at about USD 47.4M in 2025 rising to about USD 120.8M by 2032 (roughly 14% CAGR); TrendForce projects HBM blended ASP +121% YoY and supply 19% short of demand into 2027 per JPMorgan via Maeil. Material demand scales with HBM stack count and layers (12-high to 16-high raises film layers per stack). (Market-report snippet and trade-press items; not read in full; market-report size likely understates total HBM materials spend.) [hypothesis] <https://response.jp/release/dreamnews/20260814/304324.html>
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: Namics Corporation (TSE:4971), Resonac Holdings (TSE:4004), Sumitomo Bakelite (TSE:4203), Henkel (Loctite) (XETRA:HEN3)
4. **Capacity**: Unknown in total. Resonac reportedly aims to expand NCF and thermal interface material capacity to 3.5-5x current level. (Only a market-report snippet; no filing or release read.) [hypothesis] <https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html>
5. **Capacity expansions**: Resonac; NCF and TIM capacity expansion to 3.5-5x current; adds 3.5-5x current NCF/TIM (baseline unknown); capex unknown; unknown; announced [hypothesis] <https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html>
6. **Qualification and lead times**: Customer-specific qualification inside each memory maker's bonding line (void-free fill, warpage, bond-line thickness, cure profile, reliability: thermal cycling, HAST, moisture); materials are co-developed with equipment (TCB tools) and the DRAM maker. Typically 1-2 years for new HBM generations (my estimate).; lead time Unknown; estimated 12-24 months for a new supplier qualification. [hypothesis] <https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html>
7. **Substitutes**: MR-MUF (liquid molded underfill) versus TC-NCF: alternative process routes used by SK hynix versus Micron/Samsung; each route needs its own material: Switching route requires a new line and tools; not near-term for existing capacity [hypothesis]; Hybrid (Cu-Cu) bonding removes underfill between dies for 16-high and beyond; SK hynix reportedly validated 12-high hybrid bonding in April 2026, volume from HBM4E/2027: Long-term partial substitute; still needs dielectric fill and mold compound around the stack; tools scarce (see tc-hybrid-bonders) [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Chang Wah Electromaterials (CWE) reportedly planned price increases for epoxy molding compounds tied to the DRAM price surge (2026-01-29) [hypothesis] <https://apps.digitimes.com/news/a20260129PD218/dram-cwe-price-emc-revenue.html>; Shortage: Resonac raised copper-clad laminate and prepreg prices more than 30% from March 2026 citing tight glass cloth and copper foil (adjacent substrate materials, not underfill) (2026-03-04) [hypothesis] <https://www.digitimes.com/news/a20260304PD237/gases-ccl-ic-materials-price-resonac.html>; Shortage: 2021 EMC shortage: supply 20% below demand, Sumitomo Bakelite largest supplier (historical pattern) (2021-05-31) [hypothesis] <https://apps.digitimes.com/news/a20210531PD203.html>; Pricing: Long qualification cycles mean added Resonac NCF capacity is not expected to cause sharp price declines [hypothesis] <https://marketpublishers.com/report/advanced-materials/composite_materials/global-tc-ncf-gir.html>
9. **Inputs (suppliers to the makers)**: Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC (material; constrained: unknown); Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts (chemical; constrained: unknown)
10. **Expansion equipment**: Precision film coating, dispersion/milling and molding equipment for NCF and compression molding (equipment; constrained: unknown)

### L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM (`wafer-thinning-grinding-dicing`)

Claims by class: hypothesis 11, unknown 1 | priority high

1. **Product**: (1) Back-grinding and stress-relief systems that thin 300 mm DRAM wafers to about 30-50 microns with tight thickness uniformity. (2) Temporary bonding and debonding systems (including laser debond) plus adhesives, release layers and glass or silicon carriers. (3) Dicing systems (blade, laser grooving, stealth, plasma) with dicing tape handling. (4) Deep silicon etch and copper electroplating tools for TSVs, with liner deposition and CMP.
2. **Demand growth to 2030**: Unknown as a number. Proxies: Disco shipments Apr-Jun 2026 JPY 135.9bn (+22.3% y/y, third straight record), Jul-Sep 2026 guide JPY 141bn; Lam expects advanced-packaging revenue growth above 40-50% in calendar 2026; SUSS Q1 2026 orders EUR 149m led by HBM temporary bonding. (Search-result snippets of company results; no HBM-specific unit forecast to 2030 found. Demand scales with HBM wafer starts and layer count (12-16 high), so thinning/dicing steps per stack rise with layers.) [hypothesis] <https://finance.technews.tw/2026/07/24/disco-shipments-beat-forecasts-hit-record-high/>
3. **Makers**: 13 makers: 2 keep, 9 keep_flagged, 2 not_checked; listed: Disco Corporation (TSE:6146), Tokyo Seimitsu (Accretech) (TSE:7729), SUSS MicroTec SE (XETRA:SMHN), Tokyo Electron (TSE:8035), Lam Research (NASDAQ:LRCX), Applied Materials (NASDAQ:AMAT)
4. **Capacity**: Unknown. No unit capacity found for any maker. Disco construction-in-progress doubled from JPY 16.9bn to JPY 33.9bn (FY2025), indicating capacity build; laser saws shipped cumulatively exceed 4,000 units (Feb 2026). (No maker states tool output per year in sources read.) [unknown] <https://disco.co.jp/eg/news/corp/20260302.html>
5. **Capacity expansions**: Disco; Capital investment in land and buildings to expand production capacity; construction in progress JPY 16.9bn to JPY 33.9bn; capex Construction in progress JPY 33.9bn (balance, FY2025); FY2025-2026; under_construction [hypothesis] <https://www.roic.ai/quote/DISPF/transcripts>; Disco; New laser saw for HBM/AI chips with about 50% higher throughput, launch second half FY2026; announced [hypothesis] <https://technews.tw/?p=1484501>
6. **Qualification and lead times**: Tools must be qualified at each memory maker (SK hynix, Samsung, Micron) on thickness uniformity, warpage, particle and chipping limits for 30-50 micron wafers; bond/debond adhesive and carrier must be co-qualified with the tool. Process-of-record lock-in is strong because bad dies kill stacks.; lead time Not found. Hypothesis: 6-12 month customer qualification; tool lead times of roughly 6-12 months. [hypothesis]
7. **Substitutes**: Laser debond (EVG IR LayerRelease) replacing mechanical/thermal slide debond, enabling thinner dies: Already in adoption; changes tool and carrier mix, not removes the step [hypothesis]; Plasma dicing or laser grooving/stealth dicing instead of blade dicing: Used for thin wafers; Disco sells laser saws itself, so does not break dominance [hypothesis]; Hybrid bonding of wafers (wafer-to-wafer) for future HBM, reducing die handling: Still needs thinning and TSV; moves volume toward bonders (tc-hybrid-bonders node) [hypothesis]; Thicker dies / fewer layers: Limited by JEDEC package height; not realistic for 12-16 high [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Disco says HBM demand is quite strong and expected to continue through FY2026, investment led by the three largest memory makers; record shipments three quarters running (2026-07-24) [hypothesis] <https://finance.technews.tw/2026/07/24/disco-shipments-beat-forecasts-hit-record-high/>; Shortage: SUSS order intake EUR 149m in Q1 2026 driven by temporary bonders/debonders for HBM makers; sales had been depressed by weak mid-2025 orders (2026) [hypothesis] <https://financialreports.eu/filings/suss-microtec-se/quarterly-report/2026/43163299/>; Pricing: No price increases or allocation found. Disco and SUSS record orders indicate demand strength only. (2026-07-24) [hypothesis] <https://finance.technews.tw/2026/07/24/disco-shipments-beat-forecasts-hit-record-high/>
9. **Inputs (suppliers to the makers)**: Temporary bonding adhesives, release layers and glass/silicon carriers (material; constrained: unknown); Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF) (component; constrained: unknown); TSV copper electroplating chemistry and precursors (chemical; constrained: unknown)
10. **Expansion equipment**: TSV deep-silicon etch and copper plating/liner/CMP tools (equipment; constrained: no); UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders (component; constrained: unknown)

### L4 Precision roll-to-roll coating, drying and lamination lines for dry film (`abf-coating-lamination-equipment`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Roll-to-roll precision coating line (slot-die or comma/lip coater, multi-zone clean drying oven, protective-film laminating section, winder) producing ABF-type epoxy build-up film on PET carrier at micron-level thickness uniformity, in a clean room. Related but separate tool: vacuum laminators used by substrate makers to apply the film.
2. **Demand growth to 2030**: Unknown. Derived from ABF film demand, which tracks AI package substrate growth; equipment orders arrive in steps when a film maker adds a plant. (No source found on coating-line demand.) [unknown]
3. **Makers**: 8 makers: 1 keep_flagged, 7 not_checked; listed: Hirano Tecseed Co., Ltd. (TSE:6245), Chugai Ro Co., Ltd. (TSE:1964), Toray Engineering Co., Ltd. (subsidiary)
4. **Capacity**: Unknown; no public figure for installed or deliverable coating-line capacity. (Not found in SEC search or the single web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Clean-room (low particle) coating with micron-level thickness uniformity, defect-free film, tight solvent-drying control that avoids premature cure, precise tension control, and film-maker specific recipe tuning. Map record reports plant lead time of 5-6 years for new film capacity (from the map, unverified here).; lead time Line build and tuning likely 12-24 months (hypothesis); whole plant 5-6 years per map record [hypothesis]
7. **Substitutes**: Other coating methods (comma coater vs slot die) or lines from non-Japanese builders such as Coatema or Polytype: Feasible technically but needs re-tuning and customer requalification; no sign of constraint on the tool itself (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Slot-die and comma-coater heads, precision rolls and tension-control systems (component; constrained: unknown); Multi-zone clean drying ovens and solvent handling (equipment; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives (`abf-epoxy-resin-hardener`)

Claims by class: verified 1, hypothesis 7 | priority medium

1. **Product**: High-purity multifunctional epoxy resins (naphthalene, biphenyl, dicyclopentadiene, novolac types), low-loss hardeners (active-ester resins, cyanate esters, benzoxazine, triazine-phenolic novolacs) and flow/leveling additives, sold as resin or solvent solution to ABF-type film formulators. Needs low ionic chloride, tight molecular weight, low dielectric loss and high glass transition.
2. **Demand growth to 2030**: Not quantified. Demand tracks ABF film volume, i.e. high-end FC-BGA substrate area for AI accelerators; direction is strongly up. (Inferred from ASE's 20-F statement of ABF supply-shortage risk from strong AI demand and a Dec 2026 Chinese press report of listed electronic-resin makers expanding for AI compute; no numeric forecast found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm>
3. **Makers**: 10 makers: 10 keep_flagged; listed: DIC Corporation (TSE:4631), Nippon Kayaku (TSE:4272), Nippon Steel Chemical & Material (TSE (parent):5401), Mitsubishi Chemical Group (TSE:4188), Huntsman Corporation (Advanced Materials) (NYSE:HUN), Shengquan Group (SSE:605589)
4. **Capacity**: Unknown for the specialty grades. One unverified figure: Hongchang Electronic (Chinese listed) reportedly makes ABF-type build-up film at 1.728 million square metres per year (film, not resin). (Single investment-concept article summarized in a search snippet; not opened.) [hypothesis] <https://pdf.dfcfw.com/pdf/H3_AP202507091705814965_1.pdf>
5. **Capacity expansions**: Shengquan Group (SSE:605589); Capacity expansion or chain extension plans for electronic-grade epoxy and phenolic resin and high-frequency high-speed materials reported Nov-Dec 2026 (details not read); announced [hypothesis] <https://stock.10jqka.com.cn/20261202/c682428748.shtml>
6. **Qualification and lead times**: Customer-specific: film maker qualifies each resin/hardener lot for purity (chloride, metal ions), flow, cure and dielectric loss; substrate makers then requalify the film. Lead time unknown.; lead time Unknown; film-plus-substrate qualification typically many months to years (hypothesis). [hypothesis]
7. **Substitutes**: Cyanate ester, benzoxazine or phenolic hardeners instead of active esters: Partial. Ajinomoto's newer ABF grades already blend cyanate ester into epoxy; lower-loss active esters are preferred at AI speeds but alternatives exist for mid-grade layers. [hypothesis]; Non-epoxy dielectrics (polyimide, PPE, liquid-crystal polymers): Low for ABF-type build-up in the near term; different process and qualification. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: ABF substrate (whose film this resin goes into) flagged by ASE as facing supply shortage or longer lead times from AI demand. [verified] <https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm>; Shortage: Unimicron said ABF substrate capacity is extremely tight and top-tier 2026 capacity is largely booked (reported by a search snippet, not opened). No resin-level price increases found. [hypothesis] <https://wap.eastmoney.com/a/202612023945601111.html>
9. **Inputs (suppliers to the makers)**: Epichlorohydrin, bisphenol and phenol feedstocks (chemical; constrained: no; terminal: Commodity petrochemical feedstock); Aromatic diphenols and aryl acid chlorides for active-ester synthesis (chemical; constrained: unknown)
10. **Expansion equipment**: Glass-lined reactors and thin-film distillation for chloride purification (equipment; constrained: unknown)

### L4 Ultra-fine spherical fused silica filler (sub-micron, surface-treated) (`abf-spherical-silica-filler`)

Claims by class: hypothesis 8, unknown 1 | priority medium

1. **Product**: Amorphous fused silica powder of near-perfect spheres, typically 0.1-1.0 micron median size, very narrow size spread, top-cut below about 2-3 micron, low uranium/thorium and ionic impurities, coated with a silane coupling agent (epoxy, amino or phenyl type). Sold as dry powder or pre-dispersed slurry.
2. **Demand growth to 2030**: About 10-12% per year for semiconductor spherical silica overall (market report: USD 715.6M in 2025 to USD 1,598M in 2032); finest ABF grades likely faster because AI package substrates are larger with more layers (Search-snippet figure from a paid market report that could not be opened; CAGR is my arithmetic: (1598/715.6)^(1/7)-1 = about 12.2%. Ajinomoto plans at least JPY 25bn ABF investment by 2030.) [hypothesis] <https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135>
3. **Makers**: 8 makers: 6 keep_flagged, 2 not_checked; listed: Admatechs Co., Ltd. (subsidiary), Denka Co., Ltd. (TSE:4061), Nippon Steel Chemical & Material (Micron unit) (subsidiary), Tokuyama Corporation (TSE:4043), Jiangsu Lianrui New Material (Novoray) (SSE STAR:688300), Anhui Estone Materials & Technology (SSE STAR:688733)
4. **Capacity**: Unknown. No maker publishes tonnes of sub-micron ABF-grade capacity; Admatechs reported as the world leader in spherical silica for semiconductor encapsulants with annual sales target [withheld] for FY2024. (No verified capacity figure found. SEC full-text search returned zero hits on all phrasings (the makers are Japanese/Chinese non-SEC filers).) [unknown] <https://newswitch.jp/p/43784>
5. **Capacity expansions**: Admatechs; New plant in Toki, Gifu; existing plants expanded; total JPY 20bn over five years; adds unknown; capex JPY 20bn (reported); progressive start from 2026; announced [hypothesis] <https://www.nikkan.co.jp/articles/view/00635885>
6. **Qualification and lead times**: Customer-by-customer qualification: film maker (Ajinomoto) tests particle size distribution, top-cut, metal and ionic impurities, dispersion stability in resin, coating chemistry, then film-level and substrate reliability (thermal cycling, laser drill, desmear, copper adhesion), then the substrate and chip customers. Hypothesis: 12-24+ months per new grade/source.; lead time Hypothesis: 1-2 years to qualify a new filler source; new plant ramp 2-3 years (Admatechs Toki plant announced 2023, operating from 2026). [hypothesis] <https://www.nikkan.co.jp/articles/view/00635885>
7. **Substitutes**: Crushed (angular) fused silica: Not feasible for ABF: rough surfaces and wide particle spread cannot support fine lines; used only in coarse epoxy molding compounds. [hypothesis]; Spherical alumina or boron nitride: Poor: higher thermal expansion and dielectric constant; used where heat conduction matters, not for ABF insulation. [hypothesis]; Glass-core or glass-fabric substrates reducing reliance on ABF fillers: Long-term (2027+) and partial; still needs fillers in build-up layers. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Sub-micron spherical particle yield described as a key bottleneck of IC substrate fillers; ABF substrates in supply crunch in 2026. [hypothesis] <https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator>; Shortage: Admatechs rebounding to record sales on AI demand after 2022-23 slump, rushing M&A and new plant for capacity. [hypothesis] <https://newswitch.jp/p/43784>
9. **Inputs (suppliers to the makers)**: High-purity silicon metal / quartz feed for synthetic silica (raw_material; constrained: unknown; terminal: Raw material); Silane coupling agents for surface treatment (chemical; constrained: no)
10. **Expansion equipment**: Flame/VMC spheroidizing furnaces, classifiers and jet mills (equipment; constrained: unknown)

### L4 EUV actinic mask and blank inspection tools (`actinic-blank-inspection`)

Claims by class: hypothesis 9, unknown 1 | priority high

1. **Product**: Vacuum inspection tools that illuminate an EUV mask blank or patterned EUV mask with 13.5 nm light (the same wavelength the scanner uses), reflect it off the multilayer mirror, and image it to find phase and amplitude defects of a few nanometres height that DUV or electron-beam tools cannot see. Three forms: (a) blank inspection (e.g. Lasertec MAGICS/ABICS-type); (b) patterned-mask actinic inspection (Lasertec ACTIS A150/A200HiT/A300, the A300 targets high-NA and anamorphic masks); (c) actinic aerial-image review (Zeiss AIMS EUV, which emulates the scanner optics to judge whether a defect will print). Specification: 13.5 nm source with high brightness (Lasertec uses its own plasma source, 'URASHIMA'), reflective EUV optics, EUV-sensitive TDI/CCD camera, ultra-high vacuum, nanometre-stable stage, 152 mm mask handling in an EUV-compatible dual-pod format.
2. **Demand growth to 2030**: Unknown quantitatively. Direction: up with EUV layer count and high-NA adoption (A300 designed for high-NA), but Lasertec reported mask-shop initial-phase demand is largely exhausted and a shift to fab (wafer-fab incoming mask check) demand in 2026; a secondary report says H1 FY26 sales were flat year on year on delivery timing. (Search snippets (marketscreener, investing.com summaries) not opened; no primary Lasertec filing was readable through the available tools. No unit forecast found.) [hypothesis] <https://www.marketscreener.com/news/lasertec-is-beaming-straight-to-the-bank-ce7e51dcde8dfe23>
3. **Makers**: 3 makers: 1 keep, 2 not_checked; listed: Lasertec Corporation (TSE:6920)
4. **Capacity**: Not found. Lasertec is the volume maker; units per year not disclosed in sources read (hypothesis: tens of tools per year across ACTIS, blank inspection and AIMS combined). The map's secondary figure of 322.9bn yen backlog is unverified. (No primary capacity or unit disclosure found.) [unknown]
5. **Capacity expansions**: Lasertec; ACTIS A200HiT high-throughput series released for wafer-fab use, three times the inspection speed of ACTIS A150; Oct 2025; completed [hypothesis] <https://www.lasertec.co.jp/en/news/2025/20251031_3912.html>; Lasertec; ACTIS A300 series actinic EUV patterned mask inspection for high-NA and anamorphic masks with URASHIMA source; 2024-2025; completed [hypothesis] <https://uk.marketscreener.com/quote/stock/LASERTEC-CORPORATION-11551536/news/Lasertec-Corporation-Releases-ACTIS-A300-Series-Actinic-EUV-Patterned-Mask-Inspection-System-45432441/>
6. **Qualification and lead times**: Tool must be matched to blank makers' and mask shops' defect specs, calibrated against scanner printability (AIMS) and accepted by the chipmaker's mask qualification. Co-development with Hoya/AGC and with Intel, TSMC, Samsung over many years (SPIE papers on Lasertec actinic patterned mask inspection for high-NA). Each new tool generation (A150 to A200HiT to A300) needs customer qualification.; lead time Not disclosed; hypothesis: 12-24 months from order to delivery for a bespoke vacuum EUV system. [hypothesis] <https://proceedings.spiedigitallibrary.org/conference-proceedings-of-spie/12751/1275102/Actinic-pattern-mask-inspection-for-high-NA-EUV-lithography/10.1117/12.2686350.full>
7. **Substitutes**: DUV-wavelength (193/199 nm) optical mask inspection plus e-beam inspection (KLA, Hitachi High-Tech, ASML HMI): Partial. Cannot see multilayer phase defects well; used in combination, not a replacement. [hypothesis]; Wafer printability check: print test wafers and inspect (indirect): Slow and costly; used as a backstop, not a substitute for blank qualification. [hypothesis]; Zeiss AIMS aerial-image review: Complementary (reviews defects found), does not scan whole mask at speed. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Not a shortage now: backlog reported declining and mask-shop demand phase exhausted (secondary). [hypothesis] <https://ng.investing.com/news/earnings/lasertec-reports-strong-q1-results-exceeding-market-expectations-93CH-2178008>; Pricing: Lasertec EUV mask inspection (ACTIS) drives most of its revenue and nearly all operating profit, consistent with sole-source pricing power. [hypothesis] <https://www.marketscreener.com/news/lasertec-is-beaming-straight-to-the-bank-ce7e51dcde8dfe23>
9. **Inputs (suppliers to the makers)**: Bright 13.5 nm plasma light source for inspection (e.g. Lasertec URASHIMA; Energetiq/Hamamatsu class) (component; constrained: unknown); EUV multilayer mirrors and EUV-sensitive back-thinned CCD/TDI cameras (component; constrained: unknown); UV/DUV lasers and optics for inspection (component; constrained: unknown)
10. **Expansion equipment**: Ultra-high-vacuum chambers, nanometre stages and EUV-compatible mask handling (equipment; constrained: unknown)

### L4 Carbon nanotube and polysilicon pellicle membranes and frames (`cnt-pellicle-membranes`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Free-standing EUV pellicle: membrane at least 80 percent transmission at 13.5 nm, about 50 nm or less, with frame, mountable on a 6-inch mask
2. **Demand growth to 2030**: Unknown; rises with EUV scanner count and High-NA adoption (No source found quantifying pellicle volume) [unknown]
3. **Makers**: 9 makers: 7 keep_flagged, 2 not_checked; listed: Mitsui Chemicals (Tokyo Stock Exchange:4183), ASML (Euronext Amsterdam / Nasdaq:ASML), FST (Fine Semitech) (KOSDAQ:036810), S&S Tech (KOSDAQ:101490), Lintec Corporation (Tokyo Stock Exchange:7966), NGK Insulators (Tokyo Stock Exchange:5333)
4. **Capacity**: Mitsui plan about 5,000 sheets/year (map record); other makers unknown (Map record; not rechecked) [hypothesis]
5. **Capacity expansions**: Mitsui Chemicals; CNT pellicle mass-production facility, Iwakuni-Ohtake; 2025-2026; announced [hypothesis] <https://jp.mitsuichemicals.com/en/release/2023/2023_1215/index.htm>; FST; Canatu CNT100 SEMI reactor license for production; announced [verified] <https://canatu.com/?p=1663>
6. **Qualification and lead times**: Transmission, thermal and mechanical survival under high-power EUV, no particle shedding, qualification by ASML and chipmakers (TSMC, Samsung); lead time multi-year [hypothesis] <https://v.daum.net/v/20250406135400865>
7. **Substitutes**: Run EUV without pellicle with more inspection: Used today at many layers; costs yield and throughput [hypothesis]; Polysilicon/SiN membranes: Limited by power; roughly 300 W-class only (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Qualification gaps, not price, are the constraint; no price data found [hypothesis] <https://eetimes.itmedia.co.jp/ee/spv/2512/17/news040_5.html>
9. **Inputs (suppliers to the makers)**: Carbon nanotube (CNT) aerogel films (EUV-transparent, floating-catalyst CVD) (material; constrained: yes); Polysilicon/SiN thin-film membrane wafers and etch release processing (process; constrained: unknown); Pellicle frames (low-outgassing alloy/Si frames) and mounting equipment (component; constrained: unknown)
10. **Expansion equipment**: CNT membrane CVD reactors (e.g. Canatu CNT100 SEMI) (equipment; constrained: yes); EUV pellicle transmission, durability and EUV-exposure test tools (equipment; constrained: yes)
- Import warning: cnt-pellicle-membranes.substitutes[0]: no class; treated as hypothesis
- Import warning: cnt-pellicle-membranes.substitutes[1]: no class; treated as hypothesis

### L4 CO2 laser optics: diamond/ZnSe windows, mirrors, lenses (`co2-laser-optics-diamond-znse`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Large-aperture optics for 10.6 micron CO2 laser light: chemical-vapour-deposited (CVD) zinc selenide (ZnSe) lenses and windows, polycrystalline CVD diamond windows (the exit window of the highest-power lasers), and coated metal or silicon mirrors, with very low absorption and anti-reflection coatings for 10.6 microns. Form: polished discs of tens to over 100 mm diameter, needing a very flat surface and near-zero absorption so they do not heat up.
2. **Demand growth to 2030**: Unknown as a number. Demand follows EUV scanner shipments and laser power per source (higher-power sources, High-NA tools) plus industrial CO2 cutting lasers. No sourced optic-level forecast found. (Not found. Hypothesis: it grows with EUV shipments, which management at ASML guides upward, and with source power.) [unknown]
3. **Makers**: 9 makers: 1 keep, 2 keep_flagged, 6 not_checked; listed: Coherent Corp. (NYSE:COHR), Sumitomo Electric Industries (TSE:5802), Youyan New Materials (GRINM) via Guojinghui (SSE:600206)
4. **Capacity**: Unknown. No maker publishes CVD ZnSe or diamond-window capacity for 10.6 micron optics. (No source found; searches returned nothing on capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The optic must be qualified by the laser maker (TRUMPF) and by ASML/Cymer for absorption, wavefront distortion, coating damage threshold and lifetime at tens of kW. Lead time not found; likely long, because a qualification cycle includes lifetime testing (hypothesis).; lead time Not found [hypothesis] <https://www.coherent.com/news/blog/euv-lithography>
7. **Substitutes**: Zinc selenide in place of diamond for lower-power positions, and diamond in place of ZnSe at the highest power; both are already used side by side: Already complementary, not a true substitute at EUV power. ZnSe forms a thermal lens at high power, so diamond is used in the most demanding positions (per Laser Components and search summaries). Reflective mirrors can replace some transmissive optics (hypothesis). [hypothesis]; Germanium, GaAs, ZnS: Possible at lower power; higher absorption or lower quality at 10.6 microns (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity zinc and hydrogen selenide/selenium for CVD ZnSe growth (raw_material; constrained: unknown; terminal: Commodity-type raw material; deeper split not useful)
10. **Expansion equipment**: Microwave-plasma CVD diamond reactors and high-purity methane/hydrogen (equipment; constrained: unknown); Ion-beam/ion-assisted coating and precision polishing for 10.6 micron optics (equipment; constrained: unknown)
- Import warning: co2-laser-optics-diamond-znse.substitutes[0]: no class; treated as hypothesis
- Import warning: co2-laser-optics-diamond-znse.substitutes[1]: no class; treated as hypothesis

### L4 Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making (`crystal-growth-wafering-equipment`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: 300 mm-capable Czochralski pullers (with magnetic-field control, graphite hot zone), multi-wire diamond saws, double-side grinders/lappers, CMP/polishers and single-wafer epitaxial reactors
2. **Demand growth to 2030**: unknown (No source found for equipment-specific demand. Demand follows 300 mm wafer capacity additions; a Chinese industry report snippet puts the 2026 global single-crystal furnace market at USD 5.0bn (unreliable, China data blank).) [unknown] <https://m.gelonghui.com/p/7631052>
3. **Makers**: 13 makers: 12 keep_flagged, 1 not_checked; listed: Ferrotec Holdings (TSE:6890), PVA TePla AG (XETRA:TPE), Zhejiang Jingsheng Mechanical & Electrical (Jing-Sheng) (SZSE:300316), Naura Technology (SZSE:002371), Disco Corporation (TSE:6146), Okamoto Machine Tool Works (TSE:6125)
4. **Capacity**: unknown (No maker-level unit capacity found.) [unknown]
5. **Capacity expansions**: Zhejiang Jingsheng (SZSE:300316); Company states full-chain 8-12 inch silicon wafer equipment now domestically substituted; unknown [hypothesis] <https://stock.10jqka.com.cn/20260709/c678078393.shtml>
6. **Qualification and lead times**: Wafer makers qualify a puller or saw on defect density, oxygen/resistivity uniformity and yield over multiple ingot runs; likely 12-24 months (hypothesis). Epi reactors are qualified by chipmakers on film uniformity and particles.; lead time unknown [hypothesis]
7. **Substitutes**: Chinese puller makers (Zhejiang Jingsheng, Naura) for Chinese wafer plants: Feasible domestically; the Chinese-language snippet says Jingsheng has batch sales of 8-12 inch Czochralski and float-zone furnaces. China semiconductor-grade crystal equipment localisation is only about 30% per a research firm (hypothesis). [hypothesis]; In-house furnace building by Shin-Etsu, SUMCO, Siltronic: Already common, so reduces merchant demand [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found; the map already notes none. [hypothesis] <https://m.gelonghui.com/p/7631052>
9. **Inputs (suppliers to the makers)**: High-purity graphite hot zones (component; constrained: unknown); Fused-quartz crucibles for crystal growth (component; constrained: unknown); Superconducting/magnetic-field coils for MCZ pullers (component; constrained: unknown); Diamond wire and slurry for wafer slicing (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF) (`dicing-grinding-consumables`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Resin- or vitrified-bond diamond wheels (fine mesh) for back-grinders; nickel- or resin-bond dicing blades about 15-30 micron kerf; back-grind tapes; UV-release dicing tapes; DAF film 5-20 micron.
2. **Demand growth to 2030**: Unknown. Qualitatively strong, following HBM wafer starts and stack heights. (No consumables-specific forecast found; inferred from HBM growth.) [hypothesis] <https://www.knowledge-sourcing.com/report/semiconductor-wafer-dicing-tape-market>
3. **Makers**: 12 makers: 2 keep, 8 keep_flagged, 2 not_checked; listed: Disco Corporation (TSE:6146), Kulicke & Soffa Industries (NASDAQ:KLIC), Lintec Corporation (TSE:7966), Nitto Denko Corporation (TSE:6988), Furukawa Electric (TSE:5801), Mitsui Chemicals (ICT Materia / Tohcello) (TSE:4183)
4. **Capacity**: Unknown (No capacity statements found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Wheel or blade must be approved on the customer's grinder or saw and recipe. Tape adhesive must be matched to wafer surface (bumps, TSV, backside metal) and the UV or debond process. Consumable and tool are often co-developed, favouring the tool maker.; lead time Unknown; months of customer qualification (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm>
7. **Substitutes**: Laser grooving, stealth and plasma dicing replace the blade in some steps: Partial; stealth dicing still uses DAF and tape, so tape persists while blade demand shifts. [hypothesis]; Non-Japanese wheels and tapes as second sources: Possible for commodity grades; leading-edge HBM thinning is believed tied to Disco tools. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Synthetic industrial diamond grit and micron powder (raw_material; constrained: unknown; terminal: Raw material); Acrylic UV-curable adhesives and polyolefin base film for tape (material; constrained: unknown; terminal: Commodity-like polymer chemistry)
10. **Expansion equipment**: unknown [unknown]

### L4 Electron detectors, scintillators, PMTs and high-speed cameras (`ebeam-electron-detectors-scintillators`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Everhart-Thornley-type secondary/backscatter electron detectors: a scintillator (P47 phosphor powder or single-crystal YAG:Ce / YAP:Ce, ~50 nm aluminium coated) coupled by light guide to a photomultiplier tube (PMT), silicon photomultiplier (SiPM) or fast solid-state diode, with high-speed readout electronics and cameras. Fast decay (YAP ~40 ns) is needed for high-throughput and multibeam inspection.
2. **Demand growth to 2030**: Unknown. Tied to e-beam inspection and CD-SEM tool unit growth; no sourced figure found. (No source found in SEC search or the single web search.) [unknown]
3. **Makers**: 9 makers: 2 keep_flagged, 7 not_checked; listed: Hamamatsu Photonics (TSE:6965), onsemi (NASDAQ:ON), Mirion Technologies (NYSE:MIR), Saint-Gobain (scintillation crystals) (Euronext Paris:SGO), Thermo Fisher Scientific (in-house) (NYSE:TMO), Hitachi High-Tech (in-house) (subsidiary)
4. **Capacity**: Unknown; no maker publishes capacity for SEM-grade detectors or scintillators. (Nothing found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Toolmaker design-in: the detector must match column geometry, electron energy, bandwidth (tens to hundreds of MHz per channel for multibeam), noise and lifetime under bombardment. Scintillator coating uniformity and afterglow are checked. A new design-in likely takes 12-24 months (hypothesis).; lead time Unknown [hypothesis]
7. **Substitutes**: Solid-state (silicon diode or SiPM/avalanche) electron detectors in place of scintillator plus PMT: Already used in some backscatter and multibeam designs; partly feasible (hypothesis). [hypothesis]; Single-crystal YAG or YAP in place of P47 powder: Both sold commercially for SEMs (distributor pages); interchangeable at design level. [hypothesis]; In-house detector at the toolmaker: Map record says Hitachi and Thermo Fisher already do this (unverified). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: YAG:Ce / YAP:Ce single-crystal scintillators and P47 phosphor (material; constrained: unknown); Photomultiplier tubes and silicon photomultipliers (component; constrained: unknown)
10. **Expansion equipment**: Czochralski crystal growth furnaces and vacuum aluminium coating equipment (equipment; constrained: unknown)

### L4 Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips) (`ebeam-electron-emitters`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Single-crystal tungsten <100> tip, about 0.1-1 mm wire, electropolished to a sub-micron apex. For Schottky emitters the tip carries a zirconium-oxide coating and is spot-welded to a hairpin filament on a ceramic base, with a suppressor and extractor assembly. LaB6 or CeB6 cathodes are a crystal rod or disc about 10-90 degree cone, 10-20 micron flat, held in a graphite or rhenium holder. Cold-field tungsten tips are the same single crystal without the coating. Specs: brightness around 1e8-1e9 A/cm2/sr/V (Schottky), energy spread 0.3-0.7 eV, lifetime thousands of hours at 1e-7 to 1e-9 Pa. Each toolmaker's emitter is a custom interface (base, pin layout), so it is sold as a consumable per tool model.
2. **Demand growth to 2030**: Unknown. Demand follows installed e-beam inspection, CD-SEM and electron-microscope tools plus consumable replacement; no figure found (No source states emitter volumes or growth. Only ASML's 20-F statement that multibeam inspection is mature enough for volume manufacturing hints at growth in multibeam sources (map record, class hypothesis).) [unknown]
3. **Makers**: 10 makers: 10 not_checked; listed: Denka Co., Ltd. (TSE:4061), Hitachi High-Tech Corporation (TSE:6501), JEOL Ltd. (TSE:6951), Thermo Fisher Scientific (FEI) (NYSE:TMO), ASML Holding (HMI) (Nasdaq/Euronext Amsterdam:ASML), Oxford Instruments plc (LSE:OXIG)
4. **Capacity**: Unknown. No maker publishes emitter capacity; the global market is likely thousands to low tens of thousands of units a year (hypothesis) (Not found in SEC filings or searches.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each toolmaker qualifies an emitter to its own gun design (base, pins, geometry) and to beam brightness, noise, drift and lifetime specs, so it is sole-sourced per tool model. Aftermarket LaB6 cathodes are sold as drop-in replacements for Zeiss, JEOL, Hitachi, FEI and others (Denka and APTech listings), which shows some third-party qualification.; lead time Unknown; likely months for a new toolmaker qualification (hypothesis) [hypothesis] <https://www.fishersci.com/shop/products/lab6-denka-cthd-zeis-90-15um/501902222>
7. **Substitutes**: Switch between emitter types (LaB6 thermionic, tungsten hairpin filament, Schottky, cold-field) to suit the tool: Not a drop-in swap; a different type means a different gun design. Tungsten hairpins and LaB6 are lower-performance options for non-leading-edge tools. [hypothesis]; Optical inspection and scatterometry replacing e-beam tools for some layers: Partial. This cuts emitter demand but cannot resolve the smallest defects. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Single-crystal tungsten <100> wire and rod (material; constrained: unknown); LaB6 and CeB6 single-crystal rods (material; constrained: unknown; terminal: Specialty crystal growth, no further decomposition found); Zirconium source for ZrO coating (zirconium hydride, high-purity Zr) (raw_material; constrained: no; terminal: Commodity-like raw material at trace quantities)
10. **Expansion equipment**: Electropolishing, UHV test and welding equipment for emitter tips (equipment; constrained: unknown)

### L4 Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam (`ebeam-multibeam-aperture-micro-optics`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Silicon aperture plates (hundreds of thousands of precisely etched holes) and CMOS+MEMS blanking chips (about 590k aperture/electrode pairs in under 15x15 mm), delivered as consumable-grade modules inside multibeam mask writers (IMS, NuFlare) and multibeam e-beam inspection tools (ASML HMI). Specs: sub-100 nm hole position accuracy, over 99.5% defect-free apertures, vacuum compatible, radiation tolerant.
2. **Demand growth to 2030**: Unknown. Qualitatively strong: multibeam mask writer installs for EUV and High-NA masks, plus ASML multibeam inspection moving toward volume manufacturing. Volume is a handful of tools per year, so unit growth is small in absolute terms. (ASML 2025 20-F says multibeam is at a maturity level to be considered for high-volume manufacturing and expects wider adoption next year. No unit forecasts found.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: ASML HMI (ASML Holding) (NASDAQ:ASML)
4. **Capacity**: Unknown; no public figure. Likely tens of plates or chips per year, in-house or single-partner. (No source states output of these chips.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Defect-free aperture and electrode yield above 99.5% to 99.95% (SPIE papers via search snippet), positional accuracy, charge and contamination stability under years of beam load, co-design with the tool vendor. Qualified only inside a specific toolmaker's column.; lead time Unknown; custom, likely many months per plate or chip set. [hypothesis] <https://journals.spiedigitallibrary.org/conference-proceedings-of-spie/13177/131770T/Make-a-core-engine-ready-to-empower-high-quality-multi/10.1117/12.3032467.full>
7. **Substitutes**: Single-beam variable-shaped-beam mask writers (older tools): Works for old nodes but is far too slow for EUV curvilinear masks; not a real substitute. [hypothesis]; Alternative beamlet generation (micro-column arrays, single beam with electrostatic rastering): Research only; low. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes) (service; constrained: unknown); Electron emitters (component; constrained: unknown)
10. **Expansion equipment**: Deep reactive ion etch and lithography equipment for MEMS aperture fabrication (equipment; constrained: no)

### L4 Vibration-isolated precision stages, wafer handlers and active isolation (`ebeam-precision-stages-motion`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Vacuum-compatible, non-magnetic, nanometre-resolution XY(theta) wafer stages (300 mm) with laser interferometer or encoder feedback, active/passive vibration isolation, plus vacuum wafer-handling robots.
2. **Demand growth to 2030**: Unknown; tracks e-beam inspection/metrology tool shipments and wafer-fab equipment spending (No source found for stage-specific demand. Hypothesis: grows with leading-edge inspection intensity.) [unknown]
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: MKS Inc (Newport) (Nasdaq:MKSI), Novanta Inc (air bearings and spindles) (Nasdaq:NOVT), Hiwin Mikrosystem (TWSE:4576), Hitachi High-Tech / ASML HMI / JEOL (captive stages) (subsidiary)
4. **Capacity**: Unknown (Custom, low-volume, hand-built; no capacity figures disclosed.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Vacuum compatibility, non-magnetic materials, sub-nanometre repeatability, low particle generation, co-design with the column and tool OEM. Hypothesis: 1-3 years of design-in, then locked to tool generation.; lead time unknown [hypothesis]
7. **Substitutes**: In-house stage design by the tool OEM (already common): High for large OEMs, which already do this; the supplier market is therefore thin [hypothesis]; Magnetic-levitation planar stages instead of air bearings (air bearings cannot work in vacuum without differential pumping): Medium; used in some vacuum tools [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Linear motors, encoders and laser interferometers (component; constrained: unknown); Granite, ceramic and non-magnetic alloys for stage bodies (material; constrained: unknown; terminal: Bulk structural materials)
10. **Expansion equipment**: unknown [unknown]

### L4 Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies (`ebeam-uhv-vacuum-and-hv-supplies`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: UHV pump set for e-beam columns: sputter-ion pumps (diode/noble-diode, roughly 10-500 L/s) and non-evaporable getter (NEG) pumps for 1e-7 to 1e-9 Pa. Also magnetically levitated turbomolecular pumps with dry backing pumps, plus low-ripple regulated DC high-voltage supplies (about 1-100 kV, ppm-level stability) for the gun, extractor and lenses. Delivered as OEM modules with controllers.
2. **Demand growth to 2030**: Unknown for this niche. It follows e-beam and inspection tool shipments plus the wider semiconductor vacuum pump market. Ion pump market reports exist but their figures are not usable. (Third-party market reports (marketresearch.com listings) gave only paywalled or placeholder numbers. One snippet cites a noble diode ion pump segment of USD 17.1M in 2025 rising to USD 23.5M by 2034, which would be roughly 3% a year. I could not open it.) [hypothesis] <https://www.industryresearch.biz/market-reports/ion-pumps-market-110464>
3. **Makers**: 14 makers: 2 keep_flagged, 12 not_checked; listed: ULVAC, Inc. (Tokyo:6728), Agilent Technologies (Varian vacuum) (NYSE:A), Edwards Vacuum (subsidiary), Leybold (Atlas Copco) (subsidiary), Advanced Energy Industries (Nasdaq:AEIS), HEICO Corp (high-voltage power units) (NYSE:HEI)
4. **Capacity**: Unknown. No maker capacity figures found; the niche is small (tens of USD millions for ion pumps) and the makers have spare capacity as far as is known. (No filing or release states ion pump or kV supply capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hydrocarbon-free, low-outgassing and bakeable construction. Low vibration and magnetic stray field. Stable ripple-free HV with an arc-protection design. The pump or supply is designed into each tool, and the tool maker qualifies it over months. The usual change-over is a redesign, not a drop-in swap. Evidence for this is hypothesis.; lead time Unknown. Typical catalogue ion pumps and HV modules are likely weeks to a few months (hypothesis). [hypothesis]
7. **Substitutes**: Cryopumps or turbomolecular pumps instead of ion pumps in the column: Partial. Turbo pumps are used widely but add vibration and hydrocarbon or backstreaming risk. The gun region usually still needs ion or NEG pumping. [hypothesis]; Another HV supply vendor, or in-house supply at the tool maker: High. Several makers exist, but it needs re-qualification against image stability. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-voltage regulated power supplies (kV) for e-beam tools (component; constrained: no); Stainless/titanium UHV chambers and high-purity getter materials (material; constrained: unknown; terminal: Commodity metals and alloy parts)
10. **Expansion equipment**: Helium leak detectors, bakeout and clean-assembly equipment for UHV pumps (equipment; constrained: no)

### L4 Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts (`electronic-epoxy-resins-hardeners`)

Claims by class: verified 1, hypothesis 8 | priority medium

1. **Product**: High-purity epoxy resins (cresol-novolac, biphenyl, dicyclopentadiene, naphthalene types; bisphenol-A/F liquid resins for underfill) with very low hydrolysable chloride and sodium, controlled softening point and molecular weight, plus matching phenol-novolac or aralkyl phenolic, acid-anhydride and amine/cyanate hardeners and phosphine/imidazole/amine catalysts. Supplied as flakes, powder or low-viscosity liquids to compounders who blend them with silica filler.
2. **Demand growth to 2030**: Not quantified from a primary source. One market report sizes the epoxy molding compound market at about USD 4.8bn in 2025; growth tied to AI/HBM packaging is likely above the semiconductor-materials average but no figure found. (Search snippet from industry report (could not open); DIC says existing Chiba capacity cannot meet expected demand.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/semiconductor-epoxy-molding-compounds-market>
3. **Makers**: 19 makers: 9 keep_flagged, 10 not_checked; listed: Olin Corporation (NYSE:OLN), Westlake Corporation (incl. Hexion epoxy) (NYSE:WLK), Huntsman Corporation (Advanced Materials) (NYSE:HUN), Nippon Kayaku (TSE:4272), DIC Corporation (TSE:4631), Nippon Steel Chemical & Material (subsidiary)
4. **Capacity**: Unknown in total. DIC plans +59% semiconductor-use epoxy capacity at Chiba; no other maker capacities found. (Only one expansion snippet found; no tonnage data.) [hypothesis] <https://www.specialchem.com/adhesives/news/dic-corporation-to-boost-epoxy-resin-capacity-by-59-with-jpy3-bn-subsidy>
5. **Capacity expansions**: DIC Corporation; New epoxy resin facility adjacent to Chiba plant for semiconductor-use epoxy; adds +59% of semiconductor-use epoxy capacity; capex Up to JPY3bn subsidy (total capex not found); Announced Aug 2025; announced [hypothesis] <https://www.specialchem.com/adhesives/news/dic-corporation-to-boost-epoxy-resin-capacity-by-59-with-jpy3-bn-subsidy>; Sumitomo Bakelite (downstream customer); Expanding mold-compound capacity at Suzhou and Singapore (MUF about 2x, compression granules about 3x), implying higher resin demand; adds downstream only; Announced 2026-10-09; Suzhou lines start FY2030; announced [hypothesis] <https://www.blackridgeresearch.com/news-releases/sumitomo-bakelite-expands-advanced-semiconductor-materials-production-in-china-and-singapore>
6. **Qualification and lead times**: Mold-compound and underfill makers qualify each resin lot-by-lot for ionic purity, gel time, flow, Tg and moisture uptake, then the packaged part passes reliability tests (HAST, temperature cycling) at the OSAT/foundry and chip designer. Hypothesis from industry knowledge.; lead time Roughly 12-24 months for a new resin or hardener to be designed into a mold compound for advanced packaging (hypothesis). [hypothesis]
7. **Substitutes**: Alternative chemistries (cyanate ester, benzoxazine, BT resin, active-ester hardeners): Used for specific high-end grades but are themselves made by the same few Japanese firms; not a full substitute for epoxy novolac in mold compound. [hypothesis]; Commodity bisphenol-A epoxy: Usable for some underfill and liquid grades after purification but not for high-reliability mold compound. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Westlake reported higher epoxy resin sales prices in Q3 2026 (commodity, not electronic-grade specific). [verified] <https://www.sec.gov/Archives/edgar/data/1262823/000126282326000080/wlk-20260930.htm>; Shortage: DIC states existing Chiba epoxy plant lacks capacity for expected demand and is expanding with a government subsidy. [hypothesis] <https://www.specialchem.com/adhesives/news/dic-corporation-to-boost-epoxy-resin-capacity-by-59-with-jpy3-bn-subsidy>
9. **Inputs (suppliers to the makers)**: Epichlorohydrin (chemical; constrained: no); Phenol, cresol, biphenol, naphthol and dicyclopentadiene feedstocks (raw_material; constrained: unknown; terminal: Commodity petrochemical intermediates); Caustic soda (chemical; constrained: no; terminal: Commodity)
10. **Expansion equipment**: Glass-lined reactors, wiped-film distillation and flaking lines for high-purity resin (equipment; constrained: unknown)

### L4 High-power pulsed CO2 drive laser and amplifier chain (`euv-co2-drive-laser`)

Claims by class: management_projection 1, hypothesis 6, unknown 1 | priority high

1. **Product**: Pulsed CO2 laser system (10.6 micron infrared): a low-power seed/pre-pulse laser followed by a multi-stage (about five) RF-excited fast-axial-flow amplifier chain delivering tens of kW average power in nanosecond-class pulses at roughly 50 kHz, with beam-delivery optics, high-purity laser gas and RF power supplies, to hit ~25 micrometre tin droplets in ASML's EUV source.
2. **Demand growth to 2030**: Demand follows EUV scanner shipments (low-NA NXE and High-NA EXE) plus a rising laser power per source (500-600 W now, ASML demonstrated a 1,000 W proof of concept in Feb 2026, via ~100,000 droplets/s and a two-pulse scheme). Quantified unit growth not found; lasers per scanner is one, so unit demand tracks scanner output and content per tool rises with power. (Scaled from ASML EUV scanner output trend; no source states drive-laser unit forecasts.) [hypothesis] <https://www.techpowerup.com/346671/asml-boosts-euv-power-to-1-000w-for-better-yields-and-lower-chip-costs>
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Cymer (ASML Holding) (Euronext Amsterdam / Nasdaq:ASML)
4. **Capacity**: Unknown. TRUMPF does not publish drive-laser output; capacity is effectively the number of EUV scanners ASML ships per year (TRUMPF has said series production of a new EUV laser generation starts in 2026). (No source quantifies units per year.) [unknown] <https://www.trumpf.com/en_US/products/lasers/euv-drive-laser>
5. **Capacity expansions**: TRUMPF; New-generation EUV drive laser series production for higher-power sources; adds unknown; capex unknown; 2026; announced [management_projection] <https://www.trumpf.com/ja_JP/%E3%83%8B%E3%83%A5%E3%83%BC%E3%82%B9%E3%83%AB%E3%83%BC%E3%83%A0/%E3%83%97%E3%83%AC%E3%82%B9%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9-%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB/%E3%83%97%E3%83%AC%E3%82%B9%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9%E8%A9%B3%E7%B4%B0%E3%83%9A%E3%83%BC%E3%82%B8/release/asml-honors-trumpf-for-new-euv-laser-9838/>
6. **Qualification and lead times**: Qualified into ASML/Cymer source over multi-year co-development (TRUMPF has supplied since the early 2010s); needs availability >95-class uptime, pulse stability, power scaling to 1 kW sources, and integration with Cymer's droplet and pre-pulse control. A new entrant would need years of co-development plus years of reliability testing.; lead time Multi-year qualification (hypothesis, several years); per-unit build lead time not found. [hypothesis] <https://www.trumpf.com/ja_JP/%E3%83%8B%E3%83%A5%E3%83%BC%E3%82%B9%E3%83%AB%E3%83%BC%E3%83%A0/%E3%83%97%E3%83%AC%E3%82%B9%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9-%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB/%E3%83%97%E3%83%AC%E3%82%B9%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9%E8%A9%B3%E7%B4%B0%E3%83%9A%E3%83%BC%E3%82%B8/release/asml-honors-trumpf-for-new-euv-laser-9838/>
7. **Substitutes**: Gigaphoton/Mitsubishi Electric CO2 driver (20 kW class) for a Gigaphoton LPP source: Developed but no production scanner ships; not available to ASML. [hypothesis]; Solid-state / thulium or 2-micron lasers as drivers: Research only; CO2 remains best for conversion efficiency into 13.5 nm. [hypothesis]; Free-electron laser or other EUV sources: Research projects; not for fab volume. [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Sole outside supplier to the only EUV scanner maker; no price data found, power-per-source upgrades are the lever for ASML throughput and price. [hypothesis] <https://trendforce.com/news/2026/02/24/news-asml-reportedly-demonstrates-euv-light-source-that-could-lift-chip-output-50-by-2030>
9. **Inputs (suppliers to the makers)**: CO2 laser optics: diamond/ZnSe windows, mirrors, lenses (component; constrained: unknown); Kilowatt RF generators for CO2 gas discharge excitation (component; constrained: unknown); Laser gas mix (CO2, N2, He) and helium (chemical; constrained: unknown; terminal: Commodity gas)
10. **Expansion equipment**: Precision alignment, optical coating and vacuum/gas-flow assembly equipment for high-power laser build (equipment; constrained: unknown)

### L4 EUV collector: multilayer-coated large ellipsoidal mirror (`euv-collector-mirror`)

Claims by class: hypothesis 6, unknown 1 | priority high

1. **Product**: A roughly 0.65 m+ diameter, tens-of-kilogram, near-normal-incidence ellipsoidal mirror with a molybdenum/silicon multilayer (about 40-50 pairs, peak reflectivity targets above 50-60% at 13.5 nm) and a protective capping layer (Ru, SiC or similar, ~5-25 nm), with actively cooled substrate and a central aperture for the CO2 laser beam. Supplied as a replaceable module for the ASML source vessel.
2. **Demand growth to 2030**: Not found as a stated figure. Demand follows installed and shipped EUV scanners plus replacement cycles: each installed source consumes collectors over its life, so demand grows with the EUV installed base (including High-NA) rather than only new shipments. Magnitude unknown. (Derived from the EUV installed base logic; ASML has guided to higher EUV volumes but no collector-specific number is public. A consumption-driven recurring demand is inferred from the lifetime-limiting tin contamination literature.) [hypothesis] <https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf>
3. **Makers**: 2 makers: 1 keep_flagged, 1 not_checked; listed: ASML (Cymer, San Diego) - source integration and collector refurbishment/cleaning (Euronext Amsterdam / Nasdaq:ASML)
4. **Capacity**: Unknown. No public figure for collectors per year; effectively set by Zeiss SMT output and ASML's refurbishment/cleaning loop. (Not disclosed in any source found. ASML's 20-F states systems output is limited by Zeiss SMT capacity (read via map record, not re-quoted here).) [unknown] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit81.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Collector must be co-designed with the ASML source vessel (aperture for the CO2 beam, thermal management, hydrogen buffer gas flow, debris mitigation). Qualification is by ASML only, via lifetime and reflectivity-retention testing in source tests; no third-party market exists. Lead time and qualification period not disclosed.; lead time Not found; multi-month to multi-year development cycle per generation (hypothesis). [hypothesis] <https://publica.fraunhofer.de/handle/publica/375643>
7. **Substitutes**: Grazing-incidence (Wolter-type nested shell) collector, used in earlier discharge-produced-plasma sources: Lower collection efficiency; abandoned for LPP production sources. Not a practical substitute (hypothesis). [hypothesis]; Alternative EUV source concept (Gigaphoton LPP, free-electron laser, synchrotron-type sources) still needs a collector or equivalent optics: Does not remove the collector; Gigaphoton has not shipped production scanners (map record, hypothesis). [hypothesis]; Better protective capping layers and hydrogen/tin mitigation (extends lifetime rather than replacing the part): Active R&D in patents (Ru, SiC caps), per search snippets (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No collector-specific shortage, price or allocation evidence was found. The only related evidence is the ASML statement that EUV output is limited by Zeiss SMT optics capacity, a system-level constraint. [hypothesis] <https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/exhibit81.htm>
9. **Inputs (suppliers to the makers)**: EUV source hydrogen buffer gas and vacuum (material; constrained: no; terminal: Commodity gas); Tin droplet generator (tin supply to plasma) (component; constrained: unknown); Collector substrate (large cooled mirror body, material not confirmed) (component; constrained: unknown)
10. **Expansion equipment**: Multilayer (Mo/Si) deposition and metrology tools for collector mirrors (equipment; constrained: unknown); Picometre-class interferometers and surface metrology (equipment; constrained: unknown)

### L4 Picometre-class interferometers and surface metrology (`euv-mirror-metrology-interferometry`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Phase-shifting Fizeau and Twyman-Green interferometers, stitching and holographic (CGH) null-test setups, and white-light/optical profilers for sub-nanometre figure and roughness; EUV production needs absolute accuracy near 50 pm RMS and reproducibility of tens of pm (hypothesis, from SEMATECH/LBNL papers); form: bespoke lab-scale instruments of roughly 0.1 to 2 m apertures in controlled enclosures.
2. **Demand growth to 2030**: Unknown; tied to number of EUV and High-NA scanners built per year (a few dozen per year) plus mask, wafer and optics metrology. Not separately sized. (No source found for market size; demand follows Zeiss SMT mirror output, which rises with High-NA ramp (hypothesis).) [unknown]
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Zygo Corporation (NYSE:AME), Nikon Corporation (TSE:7731), Bruker Corporation (Nano Surfaces, Wyko optical profilers) (NASDAQ:BRKR), Fujifilm Holdings (Fujinon optical interferometers) (TSE:4901)
4. **Capacity**: Unknown. In-house Zeiss capacity not disclosed; merchant interferometer volumes (hundreds to low thousands of units/year across all vendors) are unverified. (No disclosure found; one web search budget used.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Traceable calibration (NIST/PTB), reproducibility in tens of pm, absolute calibration of reference surfaces, environmental isolation; Zeiss qualifies by building or co-developing in-house. Lead times for custom large-aperture systems plausibly 12-24 months (hypothesis).; lead time Hypothesis: 12-24 months for custom large-aperture systems [hypothesis] <https://euvlsymposium.lbl.gov/pdf/2013/pres/S1-4_KCummings.pdf>
7. **Substitutes**: In-house builds by Zeiss (already the main path): High; this is current practice [hypothesis]; Alternative methods: interferometer without reference optics (TU Delft), stitching, ion-beam figuring feedback with other probes, Shack-Hartmann or at-wavelength metrology: Medium; complementary rather than replacing, research stage for EUV substrates [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or pricing evidence found for merchant interferometers; the bottleneck is metrology capacity inside Zeiss, undisclosed. [hypothesis] <https://euvlsymposium.lbl.gov/pdf/2013/pres/S1-4_KCummings.pdf>
9. **Inputs (suppliers to the makers)**: Frequency-stabilised HeNe and single-frequency lasers (component; constrained: unknown); Reference flats and spheres (fused silica, ULE) and computer-generated holograms (component; constrained: yes)
10. **Expansion equipment**: Vibration isolation and thermally stabilised metrology enclosures (equipment; constrained: unknown); Ion-beam figuring and magnetorheological polishing tools (equipment; constrained: unknown)

### L4 Multilayer (Mo/Si) deposition and metrology tools for collector mirrors (`euv-multilayer-coating-tools`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Large vacuum deposition systems (magnetron sputtering or ion beam) able to coat large curved collector mirrors with about 40-50 Mo/Si bilayers with laterally graded thickness, plus EUV reflectometry and surface-figure metrology.
2. **Demand growth to 2030**: Unknown; likely tracks EUV scanner shipments and collector replacement demand (No source states demand for collector-coating tools; inferred from EUV adoption. Veeco states EUV adoption drives its IBD demand, but that concerns mask blanks.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
3. **Makers**: 4 makers: 1 keep_flagged, 3 not_checked; listed: Veeco Instruments (Nasdaq:VECO)
4. **Capacity**: unknown (No public data on collector coating tool output or number of tools installed at Zeiss.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Coating uniformity and graded thickness to sub-angstrom accuracy over a curved surface, defect and contamination control, EUV reflectivity qualification by reflectometer; tool must be accepted by Zeiss/ASML. Lead time unknown.; lead time unknown [hypothesis]
7. **Substitutes**: Magnetron sputtering vs ion beam deposition vs plasma ion assisted deposition (Corning patents): Alternative techniques exist; PIAD described as technically limited for Mo/Si. Method choice, not a way around needing coating tools. [hypothesis]; In-house tool build by Zeiss: Believed current practice; makes any outside supplier unnecessary. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity molybdenum and silicon sputtering targets (material; constrained: unknown; terminal: Commodity-grade high-purity metals; not researched)
10. **Expansion equipment**: Ion beam deposition tools for multilayer mirror coating on blanks (equipment; constrained: unknown)

### L4 Tin droplet generator and high-purity tin (`euv-tin-droplet-generator`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Droplet generator module (tin reservoir, nozzle, piezo actuator, filters, heaters) and EUV-grade tin ingot or shot, about 5N-7N purity with very low oxygen, carbon and sulfur, supplied as ingots or pellets for loading into the reservoir.
2. **Demand growth to 2030**: Roughly tracks EUV scanner installed base: ASML-sold EUV tools are expected to grow from the low tens per year toward 40-60 per year, with High-NA added. Tin mass per tool is small (kg to tens of kg per year), so tin tonnage demand is trivially small versus the global tin market of about 370 kt a year. (Own inference from ASML public EUV shipment trends and the small mass of tin consumed. Not verified in a primary source in this pass.) [hypothesis]
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: ASML Holding (Cymer Light Sources, San Diego) (Euronext Amsterdam / NASDAQ:ASML), Gigaphoton Inc. (subsidiary), JX Advanced Metals (formerly JX Nippon Mining & Metals) (TSE:5016), 5N Plus Inc. (TSX:VNP)
4. **Capacity**: Unknown. No maker publishes EUV-grade tin capacity or droplet-generator output. ASML and Gigaphoton output is bounded by EUV scanner output, which is about 40-50 tools per year at ASML. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Tin must be qualified by the EUV source maker on nozzle-clogging and droplet stability tests, with oxygen, carbon and sulfur controlled. Patents describe tin ingots that were tested for clogging at about 25 micrometre droplets. Qualification is likely 6-18 months, plus each scanner's source requalification. Lead time is unverified.; lead time Unknown, my estimate is 6-18 months for a new tin supplier. [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10455680>
7. **Substitutes**: Other target materials, such as xenon or lithium, or a different light source technology (free-electron laser, synchrotron): Not feasible in the near term. Tin plasma plus a CO2 laser is the only production-proven EUV source, and tin gives the best conversion efficiency at 13.5 nm. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found for EUV-grade tin or droplet generators. Disclosed risk is nozzle clogging and source uptime, not supply. [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11317501>
9. **Inputs (suppliers to the makers)**: Refined tin (smelting and electro-refining) (raw_material; constrained: no; terminal: Commodity metal); Droplet nozzle capillaries and piezo actuators (component; constrained: unknown)
10. **Expansion equipment**: Vacuum distillation and zone refining equipment for tin (equipment; constrained: unknown)

### L4 Precision film coating, dispersion/milling and molding equipment for NCF and compression molding (`film-coating-lamination-equipment`)

Claims by class: management_projection 1, hypothesis 6 | priority medium

1. **Product**: Three machine families: (1) compression-molding presses (wafer-level and panel-level) that encapsulate HBM stacks and packages in vacuum with micron-level thickness control and low warpage; (2) slot-die/comma coaters with drying ovens, plus wafer film laminators, that make and apply non-conductive film (NCF, a 10-30 micrometre epoxy film on a carrier); (3) dispersion and bead-mill/planetary mixing and filtration equipment that blends silica filler into the epoxy.
2. **Demand growth to 2030**: Not quantified. Towa guided FY2026 (to Mar 2027) revenue up to 71 billion yen from 64 billion and reported first-half orders up 118.8% to 54.78 billion yen, tied to AI/HBM; Towa targets doubling annual revenue by 2032. (Company statements as relayed by trade press; not opened) [management_projection] <https://finance.technews.tw/2026/11/09/towa-raises-financial-forecast/>
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Towa Corporation (TSE:6315), Hirano Tecseed (TSE:6245), Toray Engineering (subsidiary), Lintec (TSE:7966)
4. **Capacity**: Unknown. Towa reportedly exploring capacity to add about 75 billion yen of revenue and a 20 percent Kyoto factory increase (unconfirmed). (Secondary snippets only) [hypothesis] <https://uanalyze.com.tw/articles/9518651479>
5. **Capacity expansions**: Towa; Capacity expansion plan targeting about 75bn yen added revenue; new INNOMS compression molding system going on sale August 2026 with a 50 percent cost-reduction goal; announced [hypothesis] <https://uanalyze.com.tw/articles/9518651479>
6. **Qualification and lead times**: Tool must be qualified in the customer's pilot and volume line (void-free molding, warpage, thickness uniformity, particle control); typically 6-18 months per generation, hypothesis.; lead time Molding presses commonly 6-12 months order to delivery in boom periods (hypothesis). [hypothesis]
7. **Substitutes**: Transfer molding or capillary underfill with mass reflow for some packages: Partial; compression molding is preferred for HBM and large panels [hypothesis]; Alternative filler/dispensing approaches (paste NCP) removing film coating need: Medium; shifts demand from coaters to dispensers [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Towa record orders and raised guidance imply tight demand for molding tools; no explicit lead-time or allocation statement found. [hypothesis] <https://finance.technews.tw/2026/11/09/towa-raises-financial-forecast/>
9. **Inputs (suppliers to the makers)**: Vacuum chambers, precision platens, servo presses and heating systems for molding presses (component; constrained: unknown); Precision slot-die coating heads and metering pumps (component; constrained: unknown); Zirconia milling beads and mill liners (material; constrained: unknown; terminal: yes)
10. **Expansion equipment**: Precision roll-to-roll coating, drying and lamination lines for dry film (equipment; constrained: unknown)

### L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics (`fused-silica-ule-substrates`)

Claims by class: management_projection 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Titania-doped silica glass (ULE, about 7 percent TiO2, near-zero thermal expansion) and glass-ceramic (Zerodur) for EUV mask blanks and scanner mirror substrates; high-purity synthetic fused silica for DUV photomask blanks and lens elements. Forms: 152 x 152 x 6.35 mm polished plates for masks; large blanks for scanner mirrors.
2. **Demand growth to 2030**: Not found as a specific figure; demand follows EUV tool shipments (High-NA adds larger optics and tighter specs) and mask counts. Photomask market reports cited by Japanese aggregators project about [withheld] percent CAGR 2026-2032 (paid-report summary). (Market-research press summaries only; no primary source read.) [hypothesis] <https://newscast.jp/smart/news/8346082>
3. **Makers**: 9 makers: 2 keep, 5 keep_flagged, 2 not_checked; listed: Corning Incorporated (NYSE:GLW), AGC Inc. (TSE:5201), HOYA Corporation (TSE:7741), Shin-Etsu Chemical (Shin-Etsu Quartz) (TSE:4063), Tosoh Corporation (Tosoh Quartz) (TSE:4042), Nikon Corporation (TSE:7731)
4. **Capacity**: Unknown; no maker publishes ULE or substrate capacity. AGC stated EUV mask blank capacity would rise about 30 percent in 2025 versus its then-current capacity. (AGC release via search result only; no absolute figures.) [unknown] <https://www.agc.com/en/news/detail/1203819_2814.html>
5. **Capacity expansions**: AGC; EUVL mask blank production expansion, start Jan 2024, about +30% capacity by 2025; 2024-2025; announced [management_projection] <https://www.agc.com/en/news/detail/1203819_2814.html>
6. **Qualification and lead times**: Substrates must meet flatness, CTE homogeneity, striae/inclusion and surface-defect specs, then be qualified by blank makers, then mask shops, then chipmakers and ASML/Zeiss; Corning ULE is the incumbent specified for EUV masks and optics. Lead times not published (hypothesis: multi-year for new glass).; lead time Unknown; multi-year qualification is hypothesis [hypothesis] <https://www.corning.com/asean/en/products/advanced-optics/product-materials/semiconductor-laser-optic-components/ultra-low-expansion-glass.html>
7. **Substitutes**: Zerodur glass-ceramic (Schott) for mirror blanks: Already used for optics; mask-substrate use limited [hypothesis]; Fused silica for DUV masks: Not usable for EUV because of thermal expansion [hypothesis]; Silicon carbide or other mirror substrates: Research only [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Potential supply shortfall of low-defect EUV mask blanks and high prices reported in 2023 trade article. [hypothesis] <https://semiengineering.com/euv-mask-blank-biz-heats-up>
9. **Inputs (suppliers to the makers)**: High-purity silicon tetrachloride and titanium tetrachloride glass precursors (chemical; constrained: unknown)
10. **Expansion equipment**: Ultra-flat polishing and interferometry equipment for glass blanks (equipment; constrained: unknown)

### L4 Glass-melting furnaces and platinum-rhodium fibre-drawing bushings (`glass-yarn-furnace-bushings`)

Claims by class: hypothesis 7, unknown 1 | priority high

1. **Product**: Fibre-drawing bushings: welded platinum-rhodium alloy boxes (typically Pt-10% Rh; Pt-20% Rh and dispersion-strengthened variants also offered) with hundreds to thousands of precision nozzles, electrically heated, mounted under a high-temperature glass furnace/forehearth. Furnace side: small electric-boosted or oxy-fuel melters with high-purity refractories running low-alkali, high-alumina T-glass batch. Exact grades used for T-glass are not verified.
2. **Demand growth to 2030**: unknown for bushings; follows T-glass cloth demand, which the parent node expects to roughly double Nittobo electronic-materials sales by March 2028 (No bushing-specific forecast found. A snippet cited a forecast of platinum glass-industry demand up 83% y/y to 377 koz in 2026 from a low 2025 base (hypothesis, low-authority snippet).) [hypothesis] <https://platinuminvestment.com/about/60-seconds-in-platinum/2026/06/04>
3. **Makers**: 7 makers: 2 keep_flagged, 5 not_checked; listed: Umicore (Precious Metals Engineering) (Euronext Brussels:UMI), Johnson Matthey (LSE:JMAT), XRF Scientific (Platinum Products / Pt ware for fibreglass) (ASX:XRF), Furuya Metal Co., Ltd. (TSE Growth:7826), Owens Corning (in-house bushing and furnace operation) (NYSE:OC)
4. **Capacity**: unknown; no public bushing or T-glass furnace capacity figures found (SEC and one web search returned nothing quantitative.) [unknown]
5. **Capacity expansions**: Nitto Boseki (Nittobo); New T-glass furnace in Taiwan and expansion of Fukushima output, per the parent node record; announced [hypothesis] <https://www.sec.gov/>
6. **Qualification and lead times**: The glassmaker qualifies bushing and furnace by running its own T-glass: filament-diameter uniformity, breakage rate, bushing life, and no alloy contamination. Then the cloth must be qualified by substrate makers and chip firms. Lead time for a new furnace line plus tuning is plausibly 1-2 years (hypothesis).; lead time unknown; hypothesis 12-24 months for furnace plus tuning [hypothesis]
7. **Substitutes**: Dispersion-strengthened Pt-Rh or Pt-Pd alloys to cut metal use (Heraeus says it is developing a Pt-Pd dispersion-hardened alloy): Reduces metal cost, does not remove the platinum-group dependence [hypothesis]; Non-platinum bushing materials: None known commercially for fine electronic yarn [hypothesis]; Alternative low-CTE reinforcement (quartz cloth, organic fibre) avoiding bushings: Quartz is a different, costlier process; limited [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A snippet says South African PGM refining disruptions transmit directly to fibre-drawing capacity (low-authority, unverified) [hypothesis] <https://platinuminvestment.com/about/60-seconds-in-platinum/2026/06/04/e-glass>
9. **Inputs (suppliers to the makers)**: Platinum and rhodium alloy for bushings (raw_material; constrained: unknown; terminal: Mined PGM metal); High-purity glass batch for T-glass (raw_material; constrained: no; terminal: yes)
10. **Expansion equipment**: Glass furnace refractories and furnace engineering (e.g. Saint-Gobain, AGC Ceramics) (equipment; constrained: unknown)

### L4 Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines (`high-precision-looms`)

Claims by class: hypothesis 8, unknown 1 | priority low

1. **Product**: Industrial air-jet looms (typically 190-280 cm reed width, electronic let-off/take-up, fine-pitch reeds, low-lint weft handling) and rapier looms set up for 5-9 micron filament glass yarn (e.g. 1017/1027/1037/1078/2116 style cloth, ultra-thin styles); plus heat-cleaning (desizing) furnaces and silane finishing/coating lines running roll-to-roll for 10-30 micron cloth.
2. **Demand growth to 2030**: Not found for looms specifically. Proxy: glass cloth capacity is being roughly doubled to tripled by Nittobo by 2027-28; general air-jet loom market ~USD 2.52bn in 2026, ~8% CAGR (market-report figure). (Loom demand follows glass cloth weaving capacity additions; the glass-fabric share of the ~USD 2.5bn air-jet market is not disclosed. Reports quoted in search snippets, not opened.) [hypothesis] <https://www.gii.co.jp/report/tbrc2183635-air-jet-loom-global-market-report.html>
3. **Makers**: 8 makers: 4 keep_flagged, 4 not_checked; listed: Toyota Industries Corporation (Textile Machinery) (TSE:6201), Tsudakoma Corp. (TSE:6217), Picanol NV (Euronext Brussels:PIC), Jingwei Textile Machinery Co. (China Hi-Tech/CNTMC group) (SZSE:000666)
4. **Capacity**: unknown (No loom counts for glass-cloth weaving found. Only indirect: Nan Ya to weave about 20% of Nittobo's specialty glass fabric by 2027 (hypothesis, press).) [unknown]
5. **Capacity expansions**: Nittobo; Plans to roughly triple T-glass cloth capacity by 2027 and develop next-gen T-glass for 2028; will need looms, heat-cleaning lines; 2027-2028; announced [hypothesis] <https://www.trendforce.com/news/2026/02/04/news-nittobo-reportedly-plans-2028-next-gen-t-glass-customers-may-include-nvidia-apple-and-others/>; Nan Ya Plastics; Weaves about 20% of Nittobo's specialty glass fabric by 2027; by 2027; announced [hypothesis] <https://www.trendforce.com/research/download/RP260324EB>
6. **Qualification and lead times**: The loom needs little formal qualification itself; the weaver and fabric are qualified by the substrate maker and chip designer (months of testing per new source per Meticulous Research snippet). Looms must hold tension and density for 10-30 micron cloth, with clean-room-like lint control; heat-cleaning must leave controlled residual carbon.; lead time Loom delivery lead time not found (unknown). Typical loom builders quote many months; hypothesis. [hypothesis] <https://www.meticulousresearch.com/meticulous-next/low-cte-glass-fibre-cloth-outlook-2026-2032>
7. **Substitutes**: Standard E-glass weaving looms already used by PCB-laminate glass weavers (many Taiwanese and Chinese firms) re-tuned for thinner styles: High for hardware; yield and yarn quality are the real limit [hypothesis]; Different loom types (air-jet vs rapier) are interchangeable by style; no substitute for weaving itself: Moderate [hypothesis]; Non-woven or spread-tow glass sheets and organic/other reinforcements, or glass-core substrates: Low to medium, years from volume [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Weaving capacity named as a bottleneck for Nittobo glass cloth (outsourcing to Nan Ya and Chien Jung); no loom-specific shortage or loom price rise found [hypothesis] <https://www.trendforce.com/research/download/RP260324EB>
9. **Inputs (suppliers to the makers)**: Precision reeds, heddles, shedding and servo electronics for looms (component; constrained: unknown); Glass-melting furnaces and platinum-rhodium bushings (glass yarn) (equipment; constrained: yes)
10. **Expansion equipment**: Warping and sizing machines for glass yarn (equipment; constrained: unknown); Heat-cleaning furnaces and silane finishing lines for glass cloth (equipment; constrained: unknown)

### L4 High-purity quartz sand and fused-quartz crucibles for crystal growth (`hpq-quartz-crucibles`)

Claims by class: hypothesis 13 | priority high

1. **Product**: Fused-quartz (fused silica) Czochralski crucibles, 28 to 36 inch class for 300 mm crystal pullers, with a synthetic or ultra-high-purity (about 4N8 to 5N+ SiO2, low Fe/Al/Li/Na/K/B) inner layer, made from natural high-purity quartz sand (or synthetic silica) as the feedstock.
2. **Demand growth to 2030**: Unknown in unit terms. Crucible demand follows 300 mm wafer starts and pull size. Analysts cite SEMI 300 mm fab capacity growth of roughly 7% per year through 2028; no crucible-specific forecast was found. (Derived from a trade-press summary of a SEMI forecast seen in a search snippet, not opened. Solar demand is the larger driver of HPQ sand volume and is currently falling in China.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/ai-and-hpc-semiconductor-silicon-wafer-market>
3. **Makers**: 10 makers: 4 keep_flagged, 6 not_checked; listed: Jiangsu Pacific Quartz Co (Pacific Quartz) (SSE:603688), Shin-Etsu Quartz (Shin-Etsu Chemical) (subsidiary), Ferrotec Holdings (TSE:6890), Ferroglobe PLC (NASDAQ:GSM)
4. **Capacity**: Unknown. Spruce Pine is described by secondary sources as 70 to 90 percent of high-purity quartz for semiconductor and solar use (BloombergNEF 2024 estimate: about 80 percent). No tonnage found. (Secondary sources via search snippet. USGS 2026 Mineral Commodity Summaries (opened only as a search result) says two US firms produced HPQ in 2025, both near Spruce Pine.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-quartz.pdf>
5. **Capacity expansions**: Sibelco; USD 200m project to double Spruce Pine high-purity quartz capacity; reported on track for 2025; separate further program of about USD 500m over 2024-2027 reported by a secondary source; adds about 2x of Sibelco Spruce Pine HPQ (stated by press); capex USD 200m (first project); about USD 500m (second, unverified); 2024-2027; announced [hypothesis] <https://www.mordorintelligence.com/industry-reports/high-purity-quartz-market>; Ferrotec; Large quartz crucible capacity expansion at Yinchuan, China (mainly PV crucibles); adds unknown; capex unknown; FY3/2024; completed [hypothesis] <https://www.coherentmarketinsights.com/industry-reports/quartz-crucible-market>; Jiangsu Pacific Quartz; Own-sand high-purity quartz reported certified at several leading semiconductor firms (Aug 2026 per search result); company said in Oct 2025 its sand passed several international semiconductor equipment makers; adds unknown; capex unknown; 2025-2026; completed [hypothesis] <https://www.sohu.com/a/986983161_121717854>; ATSC Solartech; New crucible production in Vietnam (PV); adds unknown; capex unknown; 2024-2025; announced [hypothesis] <https://www.pv-magazine.com/press-releases/atsc-solartech-spearheads-global-expansion-with-advanced-crucible-production-in-vietnam-2/>
6. **Qualification and lead times**: Each wafer maker qualifies the crucible (and its sand lot) against its crystal-pulling recipe: bubble content, inner-wall purity, dissolution rate, cristobalite formation and oxygen/metal contamination in the ingot. Equipment makers separately qualify quartz sand for their quartzware. Not found: a verified time. Market-research pages claim about 90 days, which I treat as unreliable.; lead time Unknown (likely several months to over a year for a new sand source or crucible supplier; hypothesis) [hypothesis] <https://www.sohu.com/a/986983161_121717854>
7. **Substitutes**: Synthetic fused silica made from silicon tetrachloride or sol-gel (used for the inner layer and for quartz tools): Technically proven for inner layers and many quartzware parts, but costlier and not yet a drop-in replacement for the bulk crucible; hypothesis. [hypothesis]; Non-Spruce Pine natural sources (China Pacific Quartz, Tibet/Jiangsu deposits, Norway Quartz Corp-type pegmatite and Brazil, India, Australia deposits such as Ausquartz): Chinese sand reported certified by several semiconductor equipment makers as of 2025-2026; crucible-grade qualification at leading wafer makers is slower and unverified. [hypothesis]; Crucible-free growth (float zone): Only for small-diameter or power-device wafers, not 300 mm logic or DRAM. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Hurricane Helene (Sept 2024) halted both Spruce Pine HPQ operations (Sibelco and The Quartz Corp), with The Quartz Corp reporting no visibility on restart; at least one facility restarted later. (2024-09) [hypothesis] <https://aol.com/news/largest-spruce-pine-quartz-mine-202345537.html>; Shortage: An indefinite closure of a Spruce Pine production facility was reported for 30 June 2026; the operator and detail are unclear from the snippet and unverified. (2026-06) [hypothesis] <https://farmonaut.com/?p=129000>; Shortage: Counter-evidence on pricing power: PV-grade quartz crucible prices in China have fallen below pre-2023 levels and Pacific Quartz 9M 2025 revenue fell 24.5 percent and net profit 56.8 percent, so the sand and crucible for solar is oversupplied; the tight part is semiconductor-grade. (2025-10) [hypothesis] <https://stock.stockstar.com/JC2025102800025888.shtml>
9. **Inputs (suppliers to the makers)**: Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination) (raw_material; constrained: yes); Synthetic silica (SiCl4 / sol-gel) for crucible inner layers (chemical; constrained: unknown)
10. **Expansion equipment**: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes (equipment; constrained: unknown); HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting) (equipment; constrained: unknown)

### L4 Ion beam figuring and multilayer deposition systems for mirrors (`ion-beam-figuring-and-multilayer-coating-tools`)

Claims by class: verified 1, management_projection 3, hypothesis 4, unknown 1 | priority medium

1. **Product**: Ion beam figuring (IBF) machines and ion beam sputtering / ion beam deposition (IBD) systems: vacuum chambers with ion sources, Mo/Si/Ru sputter targets, substrate manipulators and in-situ thickness and defect control, for mirrors up to about 1 m (EUV projection optics, collectors) and 6-inch mask blanks.
2. **Demand growth to 2030**: Veeco's own served-market view: ion beam deposition (IBD300 front-end semi plus EUV mask blanks and pellicles) from about 120M USD in 2026 to about 500M USD in 2030; the wider lithography and wet processing grouping about 600M to 1.0B USD (about 12% CAGR). No figure found for in-house Zeiss tools; they track ASML EUV and High-NA output. (Veeco Q3 2026 earnings slide; the exact slide layout is ambiguous in the search snippet, so segment attribution is partly inferred.) [management_projection] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122689/veco-ex99d2.htm>
3. **Makers**: 7 makers: 1 keep, 4 keep_flagged, 2 not_checked; listed: Veeco Instruments (Nasdaq:VECO), Oxford Instruments (IonFab IBD/IBE) (LSE:OXIG), Optorun Co., Ltd. (TSE:6235), Shincron Co., Ltd. (TSE:6234), ULVAC, Inc. (TSE:6728)
4. **Capacity**: Unknown. Zeiss SMT in-house IBF and coating capacity is undisclosed; ASML says EUV tool output is limited by Zeiss SMT optics capacity. (No tool counts found. Searched SEC only, no web search used.) [unknown]
5. **Capacity expansions**: Veeco Instruments; IBD300 extension to front-end semiconductor deposition (low-resistivity materials, DRAM evaluation); adds unknown; capex unknown; 2026 evaluation, commercial adoption expected path; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122689/veco-ex99d2.htm>; Axcelis Technologies (merger with Veeco); Axcelis announced a combination with Veeco, citing Veeco ion beam deposition and EUV mask blank leadership; closing status not checked; adds n/a; capex n/a; announced 2025-10-01; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1113232/000110465925095693/tm2527661d3_ex99-5.htm>
6. **Qualification and lead times**: Mask-blank tools must deliver near-zero added defects (particles) on 6-inch blanks, atomic-level layer thickness uniformity and reflectivity, validated by the blank maker and the mask shop. Zeiss tools are proprietary and tied to its metrology. Qualification is multi-year (hypothesis).; lead time Unknown; custom vacuum systems typically 12-24 months (hypothesis) [hypothesis]
7. **Substitutes**: Magnetron sputtering for blank multilayers: Used historically; ion beam gives lower defects and has become standard for blanks (hypothesis). [hypothesis]; Magnetorheological finishing and conventional polishing instead of ion beam figuring: Cannot reach final picometre-level figure alone; IBF is the final step (hypothesis). [hypothesis]; Merchant IBF/coating from other optics toolmakers (Oxford Instruments IonFab, Optorun, Shincron, Leybold, Evatec, VON ARDENNE): Do not reach EUV mirror or blank spec as far as found; no evidence they are qualified (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Veeco states its IBD technology enabled low-defect EUV mask blanks and demand is rising, with IBD300 under evaluation at two leading DRAM customers [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
9. **Inputs (suppliers to the makers)**: High-purity molybdenum, silicon and ruthenium sputter targets (material; constrained: no; terminal: Raw material); Broad-beam ion sources, grids and RF/vacuum components (component; constrained: unknown)
10. **Expansion equipment**: Multilayer (Mo/Si) deposition and metrology tools for collector mirrors (equipment; constrained: unknown); Ion beam deposition tools for multilayer mirror coating on blanks (equipment; constrained: yes); EUV mirror metrology and interferometry (equipment; constrained: unknown)

### L4 Precision servo motors, drives, linear stages and motion controllers (Japan) (`japanese-servo-motors-controllers`)

Claims by class: hypothesis 5, unknown 2 | priority high

1. **Product**: AC servo motors (roughly 50 W to several kW, with 23-bit or higher absolute encoders), matched servo amplifiers/drives, coreless and iron-core linear motors with sub-micron encoders, and multi-axis motion controllers/EtherCAT or equivalent bus interfaces; supplied as qualified motor-drive-encoder sets.
2. **Demand growth to 2030**: Unknown for the specific part; no sourced figure found. Demand is driven by FC-BGA substrate and semiconductor tool build-out plus general factory automation and robotics. (No quantified source located within the search budget.) [unknown]
3. **Makers**: 21 makers: 3 keep, 13 keep_flagged, 5 not_checked; listed: Yaskawa Electric (TSE:6506), Mitsubishi Electric (TSE:6503), Panasonic Holdings (Industry Solutions, MINAS servo) (TSE:6752), Fanuc (TSE:6954), Nidec (TSE:6594), Sanyo Denki (TSE:6516)
4. **Capacity**: Unknown. Suppliers are reported to have limited capacity; no unit capacity found. (TrendForce relaying ETNews says suppliers of Japanese precision motors and controllers have limited capacity.) [unknown] <https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Tool makers design in a specific servo family with matched drive and encoder, tuned in firmware and validated for positional accuracy, settling time and vibration; switching brands means redesign and requalification of the tool. Lead time is typically months for qualification (hypothesis).; lead time Parts that were readily available now take about 6 months to procure (a bonding-equipment maker, via TrendForce); laser equipment maker reports up to 40 months for key Japanese components (single anonymous case). [hypothesis] <https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/>
7. **Substitutes**: Non-Japanese servo systems (Siemens, Rockwell, Beckhoff, Bosch Rexroth, Moog, Allient, Regal Rexnord, Novanta, Inovance, Estun, Delta, Hiwin): Feasible but each requires tool redesign, firmware retuning and requalification; high-end encoders and sub-micron stages are the hardest to swap. [hypothesis]; Piezo or air-bearing linear stages for finest axes: Only for specific axes; not a general replacement. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: FC-BGA substrate equipment lead times rose roughly fivefold to about 30 months; Japanese precision motor, drive, servo and controller shortage reported as root cause. Unimicron chairman said over 80% of its equipment carries 30-month lead times. A laser processing equipment maker faces up to 40 months for key Japanese components, and suppliers could not speed delivery even at a premium. Figures are individual anonymous cases, not an industry average. (2026-11-26) [hypothesis] <https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/>; Pricing: Suppliers reportedly unable to speed delivery even for a premium, implying allocation rather than price-clearing; no list-price increases found. [hypothesis] <https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months/>
9. **Inputs (suppliers to the makers)**: Neodymium-iron-boron permanent magnets for servo motors (component; constrained: unknown); High-resolution optical/magnetic encoders and resolvers (component; constrained: unknown); IGBT/SiC power modules and microcontrollers for servo drives (component; constrained: unknown)
10. **Expansion equipment**: Stator winding and magnet-assembly machinery (equipment; constrained: unknown)

### L4 UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders (`laser-debond-sources`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: For laser debond: a pulsed 355 nm (UV DPSS, nanosecond or picosecond) or about 1064/1340 nm (IR) laser with good beam quality, top-hat beam-shaping optics and galvo/stage scanning, built into the debonder tool; some laser lift-off uses 308 nm excimer lasers. For grinders and dicers: air-bearing spindles with sub-micron runout and air-bearing stages.
2. **Demand growth to 2030**: Not found. Qualitative: Korean press says Samsung and SK hynix are moving HBM debonding to laser as stacks go to 12-16 layers. Market-research sizes of the laser debonding equipment market differ widely (about $205M to $1.4-2.6B for 2026). (Search snippets of paid market reports, not opened.) [hypothesis] <https://www.marketresearch.com/Prof-Research-v4036/Global-Automated-Laser-Debonding-Equipment-43931831>
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Coherent Corp. (NYSE:COHR), MKS Inc (Spectra-Physics, Newport) (Nasdaq:MKSI), Novanta Inc. (Nasdaq:NOVT), Han's Laser Technology (SZSE:002008)
4. **Capacity**: Unknown (No capacity data found for laser sources or spindles for this use.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Laser wavelength and beam profile must be qualified by the debond-tool maker and then by the HBM maker with the specific carrier and release layer; spindles must be qualified with the grinder process. Lead time not found. [hypothesis] <https://packagingeurope.com/ev-group-unveils-breakthrough-low-temperature-laser-debonding-solution-for-fan-out-wafer-level-packaging/3418.article>
7. **Substitutes**: Mechanical blade or thermal slide debonding, chemical-release debonding: Current approach but limited as wafers thin for 12-16 high stacks [hypothesis]; Photonic (flash lamp) debonding such as PulseForge: Emerging, claimed record results in 2025 [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: CO2/UV laser sources, galvo scanners and UV light sources (component; constrained: unknown); Ultra-precise air-bearing stages (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources (`laser-sources-scanners-uv-light`)

Claims by class: hypothesis 8, unknown 1 | priority medium

1. **Product**: CO2 lasers (9.4/10.6 micron, pulsed, tens to hundreds of watts) and UV lasers (355 nm nanosecond or picosecond DPSS) for ABF via drilling; 2-axis galvo scanner heads with f-theta lenses; mercury/metal-halide UV lamps (i-line/h-line/broadband) and UV LED or laser light engines (365/385/405 nm) for exposure and direct imaging
2. **Demand growth to 2030**: No figure found; direction up with FC-BGA/ABF substrate capex (the parent equipment node reports 6 to 30 month tool lead times) (Inferred from parent node; no sourced market forecast read) [hypothesis] <https://iconnect007.com/article/136549/mks-introduces-esi-geode-a-co2-laser-system-for-high-precision-and-highspeed-abf-ic-substrate-manufacturing/136552/smt>
3. **Makers**: 16 makers: 3 keep, 9 keep_flagged, 4 not_checked; listed: Coherent Corp. (NYSE:COHR), MKS Inc (Spectra-Physics, ESI) (Nasdaq:MKSI), KLA Corporation (Orbotech) (Nasdaq:KLAC), Ushio Inc (TSE:6925), Novanta Inc (Nasdaq:NOVT), Han's Laser Technology Industry Group (SZSE:002008)
4. **Capacity**: Unknown; no unit or revenue capacity figures found for sources specifically for substrate tools (Sources are subcomponents of tools; no maker discloses volumes) [unknown]
5. **Capacity expansions**: MKS Inc (ESI); New Geode A CO2 ABF via drilling system and picosecond UV drilling offer for IC substrates; completed [hypothesis] <https://iconnect007.com/article/136549/mks-introduces-esi-geode-a-co2-laser-system-for-high-precision-and-highspeed-abf-ic-substrate-manufacturing/136552/smt>; E&R Engineering (Taiwan); ABF drilling and plasma tools up to 700x700 mm panels shown at SEMICON Taiwan 2025; announced [hypothesis] <https://www.dqindia.com/esdm/er-highlights-laser-and-plasma-technologies-for-advanced-packaging-at-semicon-taiwan-2025-10589286>
6. **Qualification and lead times**: Source is qualified together with the drilling or imaging tool at the substrate maker (via size, taper, resin residue, position accuracy, uptime); changing the laser or lamp supplier inside an installed tool needs requalification. Lead time for the tools is reported at about 30 months.; lead time Tool-level about 30 months (ETNews via TrendForce, Nov 2026, from parent node); component-level unknown [hypothesis]
7. **Substitutes**: Plasma etching of vias (SCHMID ET process) instead of laser drilling: Early; SCHMID 20-F describes it as an alternative to laser drilling, not yet mainstream [hypothesis]; UV LED or laser direct-imaging light engines replacing mercury lamps: Already happening; lamps persist in mask-based exposure [hypothesis]; Picosecond UV laser drilling instead of CO2 for ABF: Feasible for smaller vias, slower and costlier (MKS offers both) [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Substrate equipment lead times reportedly rose from about 6 to about 30 months, attributed to Japanese precision motor and servo shortages (affects scanner and tool builders) [hypothesis] <https://www.trendforce.com>
9. **Inputs (suppliers to the makers)**: UV LED chips and spatial light modulators (DMD) for direct imaging (component; constrained: unknown); Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica) (material; constrained: unknown); Precision servo motors and encoders (Japanese) for scanners and tools (component; constrained: yes)
10. **Expansion equipment**: FC-BGA substrate equipment (equipment; constrained: yes)

### L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers (`plating-chemistry-desmear`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Wet-process chemistry sets for IC-substrate build-up: desmear, electroless copper (Pd or Pd-free activation), acid copper plating and via-fill additives, flash etch, plus plating-line hardware.
2. **Demand growth to 2030**: No stated figure found; demand follows FC-BGA substrate area and layer count. (Inference from parent node.) [hypothesis]
3. **Makers**: 7 makers: 1 keep, 5 keep_flagged, 1 not_checked; listed: MKS Inc (Atotech) (Nasdaq:MKSI), Element Solutions Inc (MacDermid Alpha Electronics Solutions) (NYSE:ESI), DuPont (electronics unit, Qnity) (NYSE:DD), C. Uyemura & Co. (TSE:4966), Okuno Chemical Industries (TSE:4062), MEC Company (TSE:4971)
4. **Capacity**: Unknown [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Qualification by the substrate maker on its specific film and line: via-fill void rate, seed adhesion, fine-line etch, reliability tests. Typically many months (hypothesis). [hypothesis] <https://www.pp.dupont.com/content/dupont/amer/us/en/electronics-industrial/product-family/circuposit-sap8000-electroless-copper.html>
7. **Substitutes**: Sputtered or direct-metallization seed layers: Used in some panel-level work; not a drop-in for ABF build-up today (hypothesis). [hypothesis]; Palladium-free activation (Atotech Cupraganth MV): Available; same chemistry class. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Organic plating additives (suppressors, accelerators, levelers) (chemical; constrained: unknown); Palladium salts for electroless activation (raw_material; constrained: unknown; terminal: Precious metal commodity)
10. **Expansion equipment**: Plating lines: tanks, rectifiers, conveyors (equipment; constrained: unknown)
- Import warning: plating-chemistry-desmear.substitutes[0]: no class; treated as hypothesis
- Import warning: plating-chemistry-desmear.substitutes[1]: no class; treated as hypothesis

### L4 Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane) (`polysilicon-feedstock`)

Claims by class: verified 3, management_projection 1, hypothesis 9 | priority medium

1. **Product**: Polycrystalline silicon rods or chunks, 9N (99.9999999%) to 11N purity, with ppt-level boron/phosphorus and very low carbon and metals, in broken chunk (etched, cleaned, cleanroom-packed), for Czochralski growth of 300 mm wafers; float-zone grade needs rods of higher purity and low-defect surface.
2. **Demand growth to 2030**: Not found as a primary figure. Hypothesis: semiconductor-grade demand grows mid-single digits per year, tracking wafer area; AI/HPC wafers are a small but rising share. (Industry report snippets (Mordor Intelligence etc.) only, not opened; no company-stated demand CAGR found.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/ai-and-hpc-semiconductor-silicon-wafer-market>
3. **Makers**: 11 makers: 6 keep_flagged, 5 not_checked; listed: Wacker Chemie AG (Wacker Polysilicon) (XETRA:WCH), Hemlock Semiconductor Group (Hemlock Semiconductor Operations) (subsidiary), Tokuyama Corporation (TSE:4043), OCI Holdings Co., Ltd. (OCI TerraSus, Malaysia) (KRX:010060), Mitsubishi Materials Corporation (Mitsubishi Polycrystalline Silicon) (TSE:5711), Daqo New Energy Corp. (NYSE:DQ (NYSE); 688303 (SSE STAR))
4. **Capacity**: Chip-grade capacity not established from primary sources. Hypothesis: world electronic-grade roughly 35,000-50,000 t/yr (Wacker, Hemlock, Tokuyama, OCI, Mitsubishi Materials, plus small Chinese lines). Tongwei says electronic-grade up to 1,000 t/yr (search snippet). Solar-grade is more than 3 million t/yr nameplate, mostly China. (Web snippets and own knowledge; no filing quantifies electronic-grade tonnage.) [hypothesis] <https://www.pv-tech.org/oci-holdings-double-polysilicon-production-meet-us-demand/>
5. **Capacity expansions**: OCI Holdings (OCI TerraSus, Malaysia); Double Malaysian polysilicon plant 35,000 t to 70,000 t by 2029; construction start H2 2026; electronic-grade sales reported up 10% in H1 2026; adds +35,000 t (mostly solar-grade; electronic-grade share unknown); capex unknown; 2026-2029; announced [management_projection] <https://www.chemanalyst.com/NewsAndDeals/NewsDetails/oci-holdings-targets-70000-mt-polysilicon-capacity-by-2029-43579>; Hemlock Semiconductor (Corning); CHIPS Act grant (USD 325m reported) to add about 10,000 t semiconductor-grade capacity by 2027; Corning 10-Q shows USD 253m of new equipment leases placed in service and USD 329m not yet commenced at Hemlock, Michigan; adds about 10,000 t (hypothesis, Mordor snippet); capex lease commitments USD 329m not yet commenced (verified, but includes solar); by 2027; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000279/glw-20260930.htm>; Wacker Chemie; Reported new purification line at Burghausen (Jan 2026) lifting semiconductor-grade capacity by over 50% (low-quality blog, unconfirmed); adds unknown; capex unknown; 2026; unknown [hypothesis] <https://hackmd.io/@jhoonsmith2468/SJ75DYY0Ge>; Daqo New Energy; Semiconductor-grade project in Inner Mongolia, planned 21,000 t total (snippet); 20-F states Daqo has no prior experience making semiconductor-grade polysilicon; adds 21,000 t planned (hypothesis); capex unknown; unknown; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm>
6. **Qualification and lead times**: Wafer makers qualify each polysilicon source and plant by metrics such as boron/phosphorus/carbon/metals at ppt-ppb, bulk and surface metals, nucleation behavior in crystal pulling, and cleaning/packaging; this is lot-by-lot. Float-zone and advanced logic wafers are stricter. Hypothesis: 12-24 months for a new source at a wafer maker.; lead time Hypothesis: new plant 2-4 years; new-supplier qualification 12-24 months. [hypothesis] <https://www.bernreuter.com/newsroom/polysilicon-news/tag/semiconductor/>
7. **Substitutes**: Recycled kerf/scrap and off-spec silicon blended into the melt: Partial; only a few percent for prime 300 mm, mostly for solar and lower-grade wafers [hypothesis]; Granular (fluidized-bed, FBR) polysilicon, e.g. REC Silicon/Wacker/GCL: A different route to the same silicon; accepted for some Czochralski work, less for the most demanding wafers [hypothesis]; Chinese chip-grade polysilicon from Tongwei, Asia Silicon, Daqo, Xinte: Rising in China's domestic 200/300 mm chain; US/EU/Japan wafer fabs are cautious on purity and on Section 232 and trade policy [hypothesis]
8. **Shortage and pricing evidence**: Shortage: US Section 232 outcome: Proclamation 11052 (Aug 6, 2026) sets minimum import prices for polysilicon and 15% tariff on derivatives, effective Dec 4, 2026. This raises Western polysilicon pricing power, mostly for solar-grade, and could affect chip-grade import routes. (2026-08-06) [verified] <https://www.sec.gov/Archives/edgar/data/1469367/000162828026070158/run-20260930.htm>; Shortage: No chip-grade shortage, allocation or price increase evidence found. Chip-grade supply is concentrated but mature; solar-grade is in oversupply in China. (2025) [hypothesis] <https://www.bernreuter.com/newsroom/polysilicon-news/article/weak-demand-still-weighed-on-polysilicon-makers-results-in-q2/>; Pricing: Hemlock gets domestic-content demand from US solar makers (T1 Energy has contracts/options for Hemlock polysilicon), supporting US pricing. Chip-grade pricing power unproven. (2026-11) [verified] <https://www.sec.gov/Archives/edgar/data/1992243/000199224326000032/t1-20260930.htm>
9. **Inputs (suppliers to the makers)**: Metallurgical-grade silicon metal (98.5-99.5%) and high-purity quartz (raw_material; constrained: unknown); Trichlorosilane, hydrogen chloride, hydrogen and chlorine (process chemicals) (chemical; constrained: no; terminal: Integrated captive chemistry); Large low-cost electricity (about 50-60 kWh per kg for Siemens) (service; constrained: unknown; terminal: Utility input)
10. **Expansion equipment**: Siemens CVD reactors (bell jars), hydrogenation converters, distillation columns and high-purity graphite chucks/electrodes (equipment; constrained: yes)

### L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) (`precision-ceramics-esc-quartz-parts`)

Claims by class: hypothesis 13 | priority high

1. **Product**: Sintered high-purity alumina (Al2O3), aluminium nitride (AlN), silicon carbide (SiC) and yttria-coated or bulk-yttria ceramic parts; fused quartz and synthetic fused silica rings, tubes, bell jars and boats; and electrostatic chucks (ESCs): ceramic discs (alumina or AlN, Coulomb or Johnsen-Rahbek type) with embedded electrodes and heaters, helium cooling channels and a surface textured to micron tolerances, bonded to a metal base. Parts are machined to micron flatness with very low particle shedding and metal contamination, and are usually refurbished and recoated during life.
2. **Demand growth to 2030**: Roughly 2x for ESCs 2026-2030; consumable rings and quartz track etch and deposition intensity (hypothesis) (Market-research and broker figures only, not primary: one report sizes electrostatic chucks at about $1.8B in 2026 rising to $3.81B by 2035; a Korean broker briefing projects a $1.7B ESC market by 2030 (the two are not consistent). Capacity additions of about 2x (Sumitomo Osaka Cement) and 1.7x (NGK) suggest management expects strong growth.) [hypothesis] <https://markwideresearch.com/electrostatic-chucks-market>
3. **Makers**: 26 makers: 1 keep, 7 keep_flagged, 18 not_checked; listed: Kyocera Corporation (TSE:6971), NGK Corporation (formerly NGK Insulators) (TSE:5333), Niterra Co., Ltd. (formerly NGK Spark Plug), incl. NTK Ceratec (TSE:5334), Sumitomo Osaka Cement Co., Ltd. (TSE:5232), Toto Ltd. (Toto Advanced Ceramics) (TSE:5332), Entegris, Inc. (NASDAQ:ENTG)
4. **Capacity**: Total not disclosed. Announced additions: NGK about +70% semiconductor ceramic capacity (JPY 206.5B); Sumitomo Osaka Cement ESC plant about 2x; Toto ESC about +20% (Company totals not found. Expansion figures come from news summaries of company announcements and were not read at the primary source.) [hypothesis] <https://timestech.in/ngk-to-boost-global-production-capacity-by-70-amid-ai-chip-demand/>
5. **Capacity expansions**: NGK Corporation (formerly NGK Insulators) TSE:5333; Equipment investments across Japan, the US and Malaysia to expand ceramic components for semiconductor equipment; adds about +70% global production capacity; capex JPY 206.5 billion; announced 2026 (one summary dated 2026-12-01, another 2026-04-24; relation unconfirmed); announced [hypothesis] <https://www.communicationstoday.co.in/ngk-to-invest-¥206-5b-to-expand-semiconductor-components-capacity-by-70/>; Sumitomo Osaka Cement TSE:5232; New electrostatic chuck manufacturing facility in Japan; adds about 2x ESC production; capex unknown; completed around July 2026 per a listing; completed [hypothesis] <https://www.sphericalinsights.com/blogs/top-15-companies-in-global-electrostatic-chucks-market-statistics-report-till-2035->; Toto TSE:5332; Electrostatic chuck capacity expansion driven by AI and NAND; adds about +20%; capex unknown; reported June 2026; announced [hypothesis] <https://www.techtimes.com/articles/317858/20260606/toto-electrostatic-chuck-unit-outearns-toilet-business-ai-nand-demand-pushes-20-capacity-expansion.htm>; Korean quartz makers (company not named in source); Silicon and quartz capex that stalled after 2022-23 resumed in 2026; adds unknown; capex unknown; 2026; announced [hypothesis] <https://alphasquare.co.kr/home/theme-factor?theme-id=152>
6. **Qualification and lead times**: Qualified per tool model: first by the equipment maker (Applied, Lam, Tokyo Electron, ASML, bonder makers) on particle count, metal contamination, plasma erosion, thermal uniformity and chucking force, then by the fab or memory maker on wafer data. Moving suppliers takes about 6-12 months (map record; hypothesis). Consumable rings and quartz are qualified per chamber, sometimes with a second source allowed by the chipmaker (hypothesis).; lead time 6-12 months to qualify a new supplier (hypothesis); ESC build lead time not found [hypothesis] <https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm>
7. **Substitutes**: Mechanical or vacuum clamping instead of electrostatic chucking: Not feasible in vacuum plasma etch and deposition; used only in some low-end or atmospheric steps [hypothesis]; Alternative ceramics (AlN vs alumina, SiC vs silicon rings, bulk yttria vs coated): Choice is tool- and process-specific and needs requalification; reduces material risk but not supplier risk [hypothesis]; Second source or Chinese/Korean domestic parts (Hana, Mico, Chinese makers): Feasible for consumables and increasingly ESCs at mature nodes; advanced-node ESCs remain Japanese-dominated (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Toto's electrostatic chuck unit reportedly out-earns its toilet business and AI/NAND demand is pushing a roughly 20% capacity expansion (2026-06-06) [hypothesis] <https://www.techtimes.com/articles/317858/20260606/toto-electrostatic-chuck-unit-outearns-toilet-business-ai-nand-demand-pushes-20-capacity-expansion.htm>; Shortage: NGK, Sumitomo Osaka Cement and Toto all expanding ESC/ceramic capacity at once suggests tight supply, though no allocation or lead-time statement was found (2026) [hypothesis] <https://www.semicone.com/article-584.html>; Pricing: Oligopoly of a few Japanese makers with per-tool qualification; Toto's chuck unit reportedly more profitable than its legacy business (no price-increase data found) (2026-06-06) [hypothesis] <https://www.techtimes.com/articles/317858/20260606/toto-electrostatic-chuck-unit-outearns-toilet-business-ai-nand-demand-pushes-20-capacity-expansion.htm>
9. **Inputs (suppliers to the makers)**: High-purity alumina, AlN, SiC and yttria powders (material; constrained: unknown); High-purity quartz sand and fused quartz (raw_material; constrained: yes; terminal: Mined raw material); Yttria and yttrium-oxyfluoride coating materials (material; constrained: unknown)
10. **Expansion equipment**: Hot presses, sintering furnaces and precision grinding/lapping machines (equipment; constrained: unknown)

### L4 Clean-room polymerisation, blending and filling lines (`resist-clean-synthesis-plant`)

Claims by class: verified 1, hypothesis 8, unknown 1 | priority medium

1. **Product**: A semiconductor-grade photoresist plant: polymerisation reactors for resist resins, clean-room blending tanks, multi-stage ultra-filtration (sub-20 nm, ppt metals) and particle-controlled filling into high-purity containers. Output form: liquid resist in 1-20 L bottles or drums, KrF/ArF/EUV grades, plus developers and anti-reflective coatings.
2. **Demand growth to 2030**: Not quantified; EUV resist volume expected to grow strongly with EUV layer count and 2nm/HBM DRAM ramps (No sourced figure found; growth inferred from the wave of announced resist plants (TOK, JSR, Shin-Etsu, Fujifilm).) [hypothesis] <https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/>
3. **Makers**: 9 makers: 8 keep_flagged, 1 not_checked; listed: Tokyo Ohka Kogyo (TOK) (TSE:4186), Shin-Etsu Chemical (TSE:4063), Fujifilm Electronic Materials (subsidiary), Sumitomo Chemical (TSE:4005), Dongjin Semichem (KRX:005290), Merck KGaA (EMD Electronics, AZ) (XETRA:MRK)
4. **Capacity**: Unknown; no plant-level tonnage or litre capacity found (Search results gave investments and dates but no capacity figures except TOK saying Korean capacity will rise 3-4x by 2030.) [unknown]
5. **Capacity expansions**: Tokyo Ohka Kogyo; New photoresist plant in South Korea, 20 billion yen, to raise Korean capacity 3-4x; capex JPY 20 billion; operations 2030; announced [hypothesis] <https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/>; JSR; First Taiwan photoresist plant, Yunlin County; separate MOR (metal-oxide resist) facility in South Korea; Taiwan 2028; Korea MOR end 2026; under_construction [hypothesis] <https://www.tomshardware.com/tech-industry/jsr-builds-first-taiwan-photoresist-plant-as-japanese-materials-makers-race-to-embed-next-to-tsmc>; Shin-Etsu Chemical; New 83 billion yen facility in Isesaki, Gunma; existing line in Douliu, Yunlin, Taiwan; capex JPY 83 billion; start date not found; under_construction [hypothesis] <https://www.techpowerup.com/342676/japan-ramps-up-photoresist-and-mor-capacity-for-2-nm-euv-lithography>; Fujifilm; About 18 billion yen at Shizuoka for advanced photoresist development and quality assurance; capex JPY 18 billion; 2028; announced [verified] <https://www.fujifilm.com/nl/en/news/hq/14260>
6. **Qualification and lead times**: Customer fab qualification per resist and layer, typically 1-2 years (from map record, hypothesis); plant-level clean-room, filtration and lot-to-lot consistency audits; new sites must re-qualify resists made there.; lead time Construction to operation: roughly 2-4 years (JSR Taiwan announced to come online about 2028; TOK Korea 2030) [hypothesis] <https://www.tomshardware.com/tech-industry/jsr-builds-first-taiwan-photoresist-plant-as-japanese-materials-makers-race-to-embed-next-to-tsmc>
7. **Substitutes**: Buying resist from existing plants in Japan (shipping) instead of building local plants: Works today but is the bottleneck-and-geopolitics risk driving local plants [hypothesis]; Dry (vapour-deposited) resist from Lam Research, which needs different deposition tools instead of a blending plant: Early; limited adoption [hypothesis]
8. **Shortage and pricing evidence**: Pricing: Press reports (per parent record) say the three leaders raised resist prices from 1 Oct 2026 and JSR lead times reached ~4 months; unverified here. [hypothesis] <https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/>
9. **Inputs (suppliers to the makers)**: Photo-acid generators, monomers and polymer resins for resists (chemical; constrained: yes); Ultra-pure filtration, purification and packaging (component; constrained: unknown)
10. **Expansion equipment**: Fluoropolymer-lined/high-purity reactors, tanks and clean-room fit-out (equipment; constrained: unknown)

### L4 Coater/developer tracks and resist quality metrology (`resist-coat-develop-track`)

Claims by class: hypothesis 4 | priority medium

1. **Product**: 300 mm wafer coater/developer track: spin-coat, bake/chill and develop modules, inline interface to EUV and ArF immersion scanners, resist and developer dispense with filtration, plus film and defect metrology. Also 200 mm and advanced-packaging coaters.
2. **Demand growth to 2030**: Market about $3.78B in 2025, down about 2.6% from about $3.88B in 2024; growth to 2030 follows advanced-node litho tool shipments. No sourced 2030 forecast found. (Third-party 2025 market size via press article; no 2030 forecast located.) [hypothesis] <https://247wallst.com/investing/2026/10/22/tokyo-electron-ltd-controls-87-of-this-semiconductor-equipment-market-can-smaller-rivals-break-in/>
3. **Makers**: 9 makers: 2 keep, 4 keep_flagged, 3 not_checked; listed: Tokyo Electron (TSE:8035), SCREEN Holdings (SCREEN Semiconductor Solutions) (TSE:7735), SEMES (subsidiary), Kingsemi (Shenyang Kingsemi) (Shanghai STAR:688037), ACM Research (NASDAQ:ACMR), SUSS MicroTec (XETRA:SMHN)
4. **Capacity**: Unknown. Annual market about $3.78B (2025); TEL about 86.6% by revenue. (No unit capacity located.) [hypothesis]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Tool must be co-qualified with the scanner (ASML interface) and with each resist for defectivity, CD uniformity and throughput on the specific fab layer; fabs run multi-month process qualifications per node.; lead time Unknown; multi-quarter tool delivery and about 1-2 years new-vendor qualification (hypothesis) [hypothesis]
7. **Substitutes**: SEMES, SCREEN, Kingsemi tracks on non-EUV layers: Feasible for DUV and mature nodes; not proven for EUV layers outside Samsung/China [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Resist dispense, filtration and purification (component; constrained: unknown)
10. **Expansion equipment**: ASML scanner-track interface and inline metrology (KLA, Onto, Hitachi High-Tech) (equipment; constrained: unknown)

### L4 Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists (`resist-photoacid-generators-monomers`)

Claims by class: verified 1, hypothesis 8, unknown 1 | priority medium

1. **Product**: Electronic-grade chemically-amplified resist ingredients: (a) PAGs, mainly triarylsulfonium and diaryliodonium salts with fluorinated sulfonate or imide anions, increasingly polymer-bound PAG monomers for EUV; (b) methacrylate/acrylate monomers (adamantyl, lactone, hydroxy-adamantyl, acid-labile ester types) and hydroxystyrene monomers/polymers (KrF, EUV); (c) the finished polymer resins, supplied as solid or solution at ppb-level metals. Grades are customer-specific; batch sizes kg to tonnes.
2. **Demand growth to 2030**: Unknown for this part specifically; one industry-report snippet says EUV PAGs are the fastest-growing PAG segment and puts the whole PAG market at about $0.64B in 2025. Demand tracks EUV/ArF wafer layers and leading-edge and HBM DRAM wafer starts, so likely high single to low double digits CAGR (hypothesis). (Market-research aggregator snippet, not opened; no primary figure found.) [hypothesis] <https://marketresearch.com/GlobalInfoResearch-v4117/Global-Photo-Acid-Generator-PAG-39422175>
3. **Makers**: 15 makers: 7 keep_flagged, 8 not_checked; listed: Toyo Gosei Co., Ltd. (TSE:4970), ADEKA Corporation (TSE:4401), Fujifilm Wako Pure Chemical (subsidiary), Daicel Corporation (TSE:4202), Osaka Organic Chemical Industry (TSE:4187), Maruzen Petrochemical (TSE:4149)
4. **Capacity**: Unknown in total. Known increments: ADEKA PAG line doubling its PAG capacity; Toyo Gosei photosensitive materials/polymer capacity x1.4 vs 2024 at Chiba from April 2029. (Tonnage by maker not published; not found.) [unknown]
5. **Capacity expansions**: ADEKA (TSE:4401); New PAG production line in existing building at Chiba plant, Sodegaura, roughly doubling PAG capacity; also developing polymer-bound PAG monomer at new Semiconductor Innovation Center (Kuki); adds about 2x existing PAG capacity (absolute figure not found); capex about 1 billion yen; construction from Jan 2027, complete Feb 2028, operation from Sep 2028; announced [hypothesis] <https://monoist.itmedia.co.jp/mn/articles/2608/21/news053.html>; Toyo Gosei (TSE:4970); Expansion of photosensitive material (PAG) and polymer capacity at Chiba, Ichikawa and Awaji plants under METI supply-security plan; adds 1.4x 2024 photosensitive material and polymer output (Chiba); capex about 21.1B yen total, subsidy up to about 7.0B yen; Ichikawa/Awaji from Sep 2027; Chiba from Apr 2029; announced [hypothesis] <https://www.meti.go.jp/policy/economy/economic_security/semicon/nintei_anpohandoutai_keikaku_23.pdf>
6. **Qualification and lead times**: Each PAG/monomer/resin is co-developed with a resist formulator and then the fab; lot-to-lot consistency, metals at ppb level, low defectivity and a re-qualification on any site or route change. Typically 1-3 years for a new merchant source at a leading-edge resist (hypothesis).; lead time Unknown; a Dec 2026 press report in the parent record cites about 4 months for JSR resists (unverified). [hypothesis]
7. **Substitutes**: In-house synthesis by resist makers (JSR, TOK, Shin-Etsu, Sumitomo): Already common for polymers; PAGs less so. Switch within a resist needs requalification. [hypothesis]; Metal-oxide and other non-chemically-amplified EUV resists (Inpria/JSR) needing no PAG: Growing for some EUV layers but not a broad replacement by 2030. [hypothesis]; Polymer-bound PAG (ADEKA is developing PAG monomers): Changes the product form but not the need for specialty synthesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Japan's METI certified Toyo Gosei's supply-capacity expansion for photoresist raw materials as an economic-security supply plan with subsidy (about 21.1B yen total, up to about 7.0B yen subsidy), indicating government concern over supply. [verified] <https://www.meti.go.jp/policy/economy/economic_security/semicon/nintei_anpohandoutai_keikaku_23.pdf>; Pricing: No PAG/monomer price increase found; parent record reports resist makers raised prices from Oct 2026 (secondary). [hypothesis] <https://marketresearch.com/GlobalInfoResearch-v4117/Global-Photo-Acid-Generator-PAG-39422175>
9. **Inputs (suppliers to the makers)**: Specialty organic intermediates (adamantane derivatives, fluorinated sulfonic acids, triarylsulfonium precursors) (chemical; constrained: unknown); Ultra-pure filtration, purification and contamination-free packaging for resists (process; constrained: unknown); High-purity solvents (PGMEA etc.) (chemical; constrained: no; terminal: Commodity solvent)
10. **Expansion equipment**: Fluoride-resistant reactors, filtration and drying/milling lines (equipment; constrained: unknown)

### L4 Ultra-pure filtration, purification and contamination-free packaging for resists (`resist-purification-filtration`)

Claims by class: hypothesis 4, unknown 1 | priority medium

1. **Product**: Point-of-use and bulk liquid filters (cartridges, capsules) with 1-20 nm rated membranes, ion-exchange/metal-removal media, plus high-purity PFA/HDPE/fluoropolymer-lined bottles, drums, ATMI/NowPak-type liners, and dispense/pump systems with ppt metals and low extractables.
2. **Demand growth to 2030**: Not found; qualitatively tracks leading-edge wafer starts and EUV/ArF layer count growth. Paid reports give single-digit to low-double-digit CAGR for photoresist filters (figures not readable). (Search snippets of paid market reports with blanks; not opened.) [hypothesis] <https://www.intelmarketresearch.com/photoresist-filters-market-35788>
3. **Makers**: 6 makers: 1 keep, 2 keep_flagged, 3 not_checked; listed: Entegris (NASDAQ:ENTG), Pall Corporation (subsidiary), Cobetter Filtration Group (Shenzhen (ChiNext) / Chinese listing unverified:unverified)
4. **Capacity**: Unknown; not disclosed by any maker. (No source found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Filters and packaging are qualified per resist and per fab/track: extractables and metals testing (ppt), particle retention and bubble/wetting behavior, defect (wafer-level) testing on the coater, and change-control so membrane/polymer lots cannot change without customer approval. Typically many months to over a year for new membranes at advanced nodes (hypothesis).; lead time Unknown; hypothesis several months for qualification of a new supplier. [hypothesis]
7. **Substitutes**: Alternative filter vendors per fab (Pall, Cobetter, Roki Techno, etc.) and different membrane chemistries: Possible but needs requalification; Entegris and Pall are entrenched at leading-edge fabs. [hypothesis]; No substitute for filtration itself; ppt metal specs cannot be met without it: None [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Specialty filter membrane polymers and media (nylon, UPE, PTFE/PFA) (material; constrained: unknown); High-purity PFA/PTFE and HDPE resins for bottles and liners (raw_material; constrained: unknown; terminal: Commodity-like specialty resin)
10. **Expansion equipment**: Cleanroom membrane casting and cartridge assembly lines (equipment; constrained: unknown)

### L4 RF power generators and matching networks, gas panels, mass flow controllers and valves (`rf-power-gas-delivery`)

Claims by class: verified 2, hypothesis 6, unknown 1 | priority medium

1. **Product**: RF plasma power generators (13.56/27/60 MHz and kHz bias, kW-class) with impedance matching networks; integrated gas panels/gas boxes (welded ultra-high-purity stainless/electropolished lines, surface-mount substrates) with mass flow controllers (thermal or pressure-based), regulators, pressure transducers and diaphragm valves for CVD, ALD, etch and PVD tools
2. **Demand growth to 2030**: Follows wafer fab equipment (deposition and etch) spending. No sourced 2030 figure for this subsystem was found. Qualitative: leading-edge logic, HBM and 3D NAND raise etch/ALD step counts and gas lines per tool. (Derived from WFE trends. A paywalled market-research snippet puts the whole MFC market at about USD 1.8B in 2026 with semiconductors about 58% (unverified, could not open).) [hypothesis] <https://www.futuremarketinsights.com/reports/mass-flow-controller-market>
3. **Makers**: 13 makers: 1 keep, 7 keep_flagged, 5 not_checked; listed: Advanced Energy Industries (NASDAQ:AEIS), MKS Inc. (MKS Instruments) (NASDAQ:MKSI), Ichor Holdings (NASDAQ:ICHR), Ultra Clean Holdings (NASDAQ:UCTT), Horiba Ltd (STEC) (TSE:6856), Fujikin Inc. (TSE:6405)
4. **Capacity**: Unknown. No unit capacity found for any maker. (Subsystem makers rarely disclose units. Constraint is custom power electronics, ceramics and MFC sensor/valve components.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Spec-in by tool OEM (Lam, AMAT, TEL, KLA etc.) per process recipe. MFCs are calibrated per gas and flow range, and a change of MFC or generator needs chamber matching and customer re-qualification. UHP cleanliness (particles, leak, moisture) is required. Chinese tool makers qualify domestic parts to cope with export controls.; lead time Not stated in sources found. Chinese toolmakers' orders reportedly run over 80 weeks with MFC shortages stalling delivery (TrendForce). [hypothesis] <https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/>
7. **Substitutes**: Pressure-based or 'advanced flow controller' designs (e.g., Ichor AFC) replacing thermal MFCs: Possible within a vendor-qualified tool, but still an MFC-type function [verified]; Domestic Chinese vendors substituting Western RF generators, MFCs and gas panels in domestic tools: Rapidly improving in standard-grade parts per IndexBox, still behind at the leading edge [hypothesis]; No functional substitute for plasma power or metered gas flow in etch/CVD/ALD: None [hypothesis]
8. **Shortage and pricing evidence**: Shortage: UCT reports it has experienced shortages of components such as mass flow controllers, valves and regulators used in its gas delivery systems [verified] <https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm>; Shortage: Chinese equipment makers' deliveries stalled by parts shortages, especially MFCs [hypothesis] <https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/>; Pricing: No price increase or allocation evidence found for RF generators; MFCs appear supply-limited only in China [hypothesis] <https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/>
9. **Inputs (suppliers to the makers)**: MFC sensors, micro-valves, ceramics and UHP valves/fittings (component; constrained: yes); RF power transistors, capacitors and ceramic/vacuum variable capacitors (component; constrained: unknown); Electropolished UHP stainless steel tubing and weldments (material; constrained: unknown; terminal: Commodity metal product)
10. **Expansion equipment**: Orbital welding and UHP assembly cleanroom equipment (equipment; constrained: unknown)

### L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH (`semi-grade-acids-solvents-wet-chem`)

Claims by class: hypothesis 9 | priority medium

1. **Product**: Ultra-high-purity liquid process chemicals for wafer cleaning, etching and photoresist processing: hydrofluoric acid (HF, incl. buffered HF), sulfuric, nitric, hydrochloric, phosphoric acids, hydrogen peroxide, ammonia water, isopropanol, PGMEA/PGME resist solvents, TMAH developer. SEMI C-series grades (G3/G4/G5): metal impurities at ppt to low ppb, tight particle counts, delivered in clean drums, ISO tanks, tote tanks or bulk tankers.
2. **Demand growth to 2030**: Unknown precisely; wet chemicals track wafer starts and cleaning-step count; likely mid-to-high single digit percent CAGR (hypothesis) (Not found in a primary source. Inferred from wafer capacity growth and rising process-step count at advanced nodes and HBM stacking.) [hypothesis]
3. **Makers**: 14 makers: 5 keep_flagged, 9 not_checked; listed: Stella Chemifa (TSE:4109), Kanto Denka Kogyo (TSE:4047), Soulbrain (KRX:357780), Resonac Holdings (TSE:4004), Mitsubishi Gas Chemical (TSE:4182), Tokuyama Corporation (TSE:4043)
4. **Capacity**: Unknown. Stella Chemifa is believed to be the world's largest producer of ultra-high-purity HF by capacity; no tonnage verified. (Search snippet only; no filing quantified capacity.) [hypothesis] <https://www.itiger.com/news/2614702459>
5. **Capacity expansions**: Resonac (TSE:4004); Announced launch of high-purity hydrogen fluoride production for advanced chip manufacturing; July 2026 per search snippet; announced [hypothesis] <https://www.indianchemicalnews.com/chemical/resonac-ramps-up-high-purity-hf-gas-production-30945>; Soulbrain (KRX:357780); Korean HF plant intended to replace imports from Japan; date unclear; unknown; unknown [hypothesis] <https://ca.news.yahoo.com/south-korean-firm-boost-output-085001895.html>; Stella Chemifa (TSE:4109); Capital and business alliance with Soulbrain (Korea); unknown year; announced [hypothesis] <https://www.itiger.com/news/2614702459>
6. **Qualification and lead times**: Fab-by-fab qualification: SEMI grade certification, lot-to-lot ppt-level metal and particle data, packaging and delivery cleanliness audits, often supply-chain-security dual sourcing. Fabs typically want local supply (blenders or purification plants near fabs).; lead time Roughly 6-24 months per product per fab (hypothesis) [hypothesis]
7. **Substitutes**: No substitute for these chemicals in wet cleaning/etch; alternative chemistries (dry etch, ozone water, megasonic) reduce but do not eliminate use: Low; partial reduction only [hypothesis]; Reclaimed/recycled solvents and acids (on-site purification): Moderate for solvents like PGMEA/IPA; reduces purchased volume [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Japan's 2019 export controls on high-purity HF to Korea showed concentrated supply; no current 2026 shortage evidence found [hypothesis] <https://ca.news.yahoo.com/south-korean-firm-boost-output-085001895.html>
9. **Inputs (suppliers to the makers)**: Acid-grade fluorspar and anhydrous HF (raw_material; constrained: unknown; terminal: yes); Commodity feedstocks (sulfur, ammonia, methanol, propylene oxide, ethylene) (raw_material; constrained: no; terminal: yes)
10. **Expansion equipment**: Sub-boiling distillation, ultra-clean tanks and fluoropolymer packaging (equipment; constrained: unknown)

### L4 Silane coupling agents and sizing chemicals for glass cloth finishing (`silane-sizing-chemicals`)

Claims by class: hypothesis 3, unknown 1 | priority low

1. **Product**: Organofunctional silane coupling agents (amino-, epoxy-, vinyl-, methacryloxy-type, e.g. aminopropyl-triethoxysilane, glycidoxypropyl-trimethoxysilane) applied as a dilute water-based finish on heat-cleaned electronic glass cloth, plus the weaving size/lubricant applied to yarn. Electronics grade: low sodium and chloride ions, consistent purity; liquid in drums or totes.
2. **Demand growth to 2030**: Unknown for this niche; scales with low-CTE cloth volume, which grows with accelerator substrates. Quantity per unit cloth is very small. (No source found on silane volume for glass cloth; inferred from parent node growth.) [hypothesis]
3. **Makers**: 5 makers: 4 keep_flagged, 1 not_checked; listed: Shin-Etsu Chemical (TSE:4063), Evonik Industries (Dynasylan) (XETRA:EVK), Dow (DOWSIL Z-series silanes) (NYSE:DOW), Wacker Chemie (XETRA:WCH)
4. **Capacity**: Unknown; global silane coupling agent capacity is far larger than glass cloth finishing needs. (Not found in SEC search or the single web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Finish recipe is co-qualified with the cloth and the laminate resin system by the substrate maker and chip designer; changing silane type requires requalification of peel strength, moisture resistance and drilling behaviour.; lead time Unknown; likely months within a cloth qualification, hypothesis. [hypothesis]
7. **Substitutes**: Different silane chemistries (amino vs epoxy vs styryl) from alternative makers: High for the chemical itself, but each change needs requalification of the cloth. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Silicon metal, chlorosilanes and alcohols feedstock for alkoxysilanes (raw_material; constrained: no; terminal: Commodity raw material)
10. **Expansion equipment**: unknown [unknown]

### L4 Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC (`spherical-silica-filler`)

Claims by class: management_projection 1, hypothesis 11 | priority medium

1. **Product**: Spherical fused silica (SiO2, amorphous) and spherical alumina (Al2O3) powder. Median particle size about 0.1 to 10 micrometres for underfill, NCF and ABF, and up to about 20 micrometres for EMC. Controlled top-cut (for example no particles above 3 to 5 micrometres for HBM gaps). Uranium and thorium below about 1 ppb (low-alpha grades), low ionic impurities, silane-treated surface. Sold as dry powder or sometimes as slurry. (Specification ranges are hypothesis from industry knowledge.)
2. **Demand growth to 2030**: High-end HBM and advanced-packaging filler demand projected to grow roughly 5x from 2025 to 2032 (about USD 1.28B to USD 7.01B in one market report). The wider spherical silica market is forecast to grow at a double-digit rate. (Paid market-research summary seen only as a search snippet. Figures vary widely between publishers and were not verified. Direction is consistent with HBM unit and layer-count growth, since each HBM stack uses more underfill and mold material.) [hypothesis] <https://www.intelmarketresearch.com/packaging-filler-for-hbm-market-4499>
3. **Makers**: 12 makers: 9 keep_flagged, 3 not_checked; listed: Denka Co., Ltd. (TSE:4061), Admatechs Co., Ltd. (subsidiary), Micron Co., Ltd. (Nippon Steel Chemical & Material) (subsidiary), Shin-Etsu Chemical (TSE:4063), Tokuyama Corporation (TSE:4043), Resonac Holdings (TSE:4004)
4. **Capacity**: Unknown. No verified global or per-maker tonnage was found. One market report claims over 80% of high-purity spherical silica capacity is in three countries and the top three players hold about 57% of share. (Search snippet from market-research summaries; not opened.) [hypothesis] <https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135>
5. **Capacity expansions**: Jiangsu Lianrui New Material (SSE STAR:688300); Planned convertible-bond-funded projects for ultra-pure spherical powder for high-performance high-speed substrates, and for high-thermal-conductivity high-purity spherical powder; adds unknown; capex unknown; 2025 plan; announced [management_projection] <https://m.gelonghui.com/news/5316622>; Shin-Etsu Chemical (TSE:4063); Reported increase in spherical silica filler capacity; adds unknown; capex unknown; Nov 2021; completed [hypothesis] <https://www.marketresearch.com/360iResearch-v4164/Spherical-Silica-Filler-Semiconductor-Product-43472135>; Yuanli Co (SZSE:300174) and Jiangsu Yoke Technology (SZSE:002409); Press says Yuanli is acquiring Fujian Tongsheng and Yoke's subsidiary is entering spherical silica. Both unverified secondary claims.; adds unknown; capex unknown; 2026; unknown [hypothesis] <https://caifuhao.eastmoney.com/news/20260602145203911729360>
6. **Qualification and lead times**: Each filler grade is qualified inside the customer's resin formulation and then in the memory or packaging maker's line (void-free flow, warpage, thermal cycling, alpha-emission counts, moisture and ion extraction). The resin formulator, such as Namics, Resonac, Nagase, Sumitomo Bakelite or Henkel, qualifies the filler first. The HBM maker (SK hynix, Samsung, Micron) then qualifies the full material. Low-alpha certification and particle top-cut control are the gates.; lead time Roughly 12 to 36 months for a new grade or new supplier (hypothesis). [hypothesis] <https://m.gelonghui.com/news/5316622>
7. **Substitutes**: Spherical alumina or boron nitride for thermal conductivity: Partial. Alumina is already used alongside silica for heat-critical grades. It is more abrasive and denser, and it also needs low-alpha purity. [hypothesis]; Irregular (crushed) fused silica: Low for HBM or fine-gap underfill. It is used in cheaper EMC but cannot reach the loading or flow needed. [hypothesis]; Lower-filled unfilled epoxy: Not viable. It would fail on thermal expansion mismatch. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Chinese financial press in mid-2026 describes tight supply and sharp price rises for spherical silica serving AI substrates and packaging. These are secondary, unverified claims. [hypothesis] <https://caifuhao.eastmoney.com/news/20260602145203911729360>; Shortage: Lianrui New Material, per its own investor-platform reply in August 2026, said low-alpha product sales are growing but a small share of revenue, which tempers the 'HBM core supplier' narrative. [hypothesis] <https://news.10jqka.com.cn/20261002/c680432444.shtml>; Pricing: Premium low-alpha and fine-top-cut grades are sold at multiples of standard EMC silica prices (hypothesis from industry knowledge). No verified price increase was found. [hypothesis] <https://caifuhao.eastmoney.com/news/20260602145203911729360>
9. **Inputs (suppliers to the makers)**: High-purity quartz sand / fused silica feedstock and silicon metal powder (raw_material; constrained: unknown; terminal: Raw material); Silane coupling agents for filler surface treatment (chemical; constrained: no; terminal: Commodity specialty chemical)
10. **Expansion equipment**: Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers (equipment; constrained: unknown)

### L4 Temporary bonding adhesives, release layers and glass/silicon carriers (`temporary-bonding-adhesives-carriers`)

Claims by class: hypothesis 7, unknown 1 | priority medium

1. **Product**: Spin-on or film temporary bonding adhesives (thermoplastic, silicone or UV-curable), laser-absorbing or light-to-heat release coatings, and precision wafer-shaped glass (low-CTE borosilicate or alkali-free) or silicon carriers (300 mm, thickness, TTV and flatness controlled, often reusable). Thermal slide, mechanical and laser release variants; laser release dominates for thin HBM.
2. **Demand growth to 2030**: About 8-9% CAGR for the temporary bonding adhesive market (roughly $269m in 2025 to $574m by 2034 per one forecast); HBM stacked-memory processing segment forecast about $91m in 2026 to $244m in 2031 (about 22% CAGR). Estimates vary widely between research firms. (Paid-report summaries from search snippets; not opened. HBM unit growth (more layers, more stacks per accelerator) drives the faster segment.) [hypothesis] <https://www.fortunebusinessinsights.com/jp/temporary-bonding-adhesive-market-111464>
3. **Makers**: 12 makers: 1 keep, 9 keep_flagged, 2 not_checked; listed: 3M (NYSE:MMM), Tokyo Ohka Kogyo (TOK) (TSE:4186), Nissan Chemical Corporation (TSE:4021), Shin-Etsu Chemical (TSE:4063), Resonac Holdings (TSE:4004), Toray Industries (TSE:3402)
4. **Capacity**: Unknown. No maker publishes capacity for adhesives or carriers. Asia-Pacific is about 70% of demand (report figure). (No filing or release quantifies output; materials are low-volume, high-value and not seen to be capacity-limited.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Material must be co-qualified with a specific bonder/debonder tool (EVG, SUSS, TEL) and process flow at the HBM maker (SK hynix, Samsung, Micron). It must withstand backside processing temperature, vacuum, solvents and plating chemistry, give total thickness variation of a few microns, release by laser or heat without residue, and have clean-off chemistry. Carrier glass needs CTE matched to silicon, flatness and low defects.; lead time Likely 12-24 months for a new adhesive system to qualify at an HBM maker (hypothesis, not found in a source). [hypothesis] <https://brewerscience.com/products/debonding-technologies>
7. **Substitutes**: Tape-based or carrier-less thinning (e.g. Taiko-style ring grinding, thin-wafer support tape): Works for moderately thin wafers; not for 30-50 micron TSV wafers handled through backside processing. [hypothesis]; Inorganic release layers with IR laser through a silicon carrier (EVG LayerRelease): Real alternative; changes who supplies the release layer (tool maker plus coating) but still needs adhesive and carriers. [hypothesis]; Hybrid bonding / thinner-die schemes needing less handling: Does not remove thinning for HBM; low near term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found for temporary bonding adhesives or carriers. Search returned only market-size reports and vendor product pages. [hypothesis] <https://www.3m.com/3M/en_US/semiconductor-us/solutions/advancedpackaging/advancedpackaging-tbdb/>; Pricing: Qualified-in lock-in with tool and HBM process gives pricing stickiness, but market is small and not evidenced as constrained (hypothesis). [hypothesis] <https://brewerscience.com/products/debonding-technologies>
9. **Inputs (suppliers to the makers)**: UV/IR laser sources for laser debond (component; constrained: unknown); Low-CTE glass wafer carriers (material; constrained: unknown)
10. **Expansion equipment**: Temporary bonder/debonder tools (EVG, SUSS, TEL) (equipment; constrained: unknown)

### L4 TSV deep-silicon etch and copper plating/liner/CMP tools (`tsv-etch-plating-tools`)

Claims by class: hypothesis 8, unknown 1 | priority medium

1. **Product**: 300 mm single-wafer deep reactive-ion (Bosch-type) silicon etch chambers for high-aspect-ratio vias, liner/barrier/seed deposition tools, copper electrochemical plating (ECD) tools with high-aspect-ratio fill, and CMP plus post-CMP clean tools for DRAM and interposer wafers.
2. **Demand growth to 2030**: No primary-source figure found for this tool niche. Paid-report snippets say HBM TSV equipment grows strongly and TSV etch is about 41% of that market in 2026. (Demand follows HBM wafer starts and stack height (12-high to 16-high raises TSV steps per bit); only industry-report search snippets seen, not opened.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/hbm-through-silicon-via-tsv-technology-and-equipment-market>
3. **Makers**: 10 makers: 2 keep, 7 keep_flagged, 1 not_checked; listed: Lam Research (NASDAQ:LRCX), ACM Research (NASDAQ:ACMR), Applied Materials (NASDAQ:AMAT), Tokyo Electron (TSE:8035), AMEC (Advanced Micro-Fabrication Equipment) (SSE STAR:688012), Naura Technology (SZSE:002371)
4. **Capacity**: Unknown. No vendor tool-output capacity found. (Equipment vendors do not disclose per-niche unit capacity in filings searched.) [unknown]
5. **Capacity expansions**: Applied Materials; Reported June 2026 launch of tools covering TSV reveal, copper plating, dielectric deposition and inspection for HBM; 2026-06; announced [hypothesis] <https://www.mordorintelligence.com/industry-reports/hbm-through-silicon-via-tsv-technology-and-equipment-market>; AMEC (SSE STAR:688012); Says deep TSV etching broke through and supports mass production; new etch products at SEMICON China 2026; 2026; announced [hypothesis] <https://www.trendforce.com/news/2026/04/21/news-china-memory-expansion-lifts-domestic-equipment-suppliers-amec-wuhan-jingce-hwatsing-acm-in-focus/>; Naura (SZSE:002371); Showed high-aspect-ratio TSV electroplating tool Ausip T830 at SEMICON China 2026; 2026; announced [hypothesis] <https://www.trendforce.com/news/2026/04/21/news-china-memory-expansion-lifts-domestic-equipment-suppliers-amec-wuhan-jingce-hwatsing-acm-in-focus/>
6. **Qualification and lead times**: Tools are qualified by each memory maker (SK hynix, Samsung, Micron) and TSMC on its own HBM/interposer lines: via profile, void-free fill, defectivity and throughput must be proven on production wafers; plating chemistry and tool are qualified together. Lead time not found.; lead time Not found [hypothesis] <https://www.trendforce.com/news/2025/12/10/news-chinas-acm-reportedly-lands-memory-giant-orders-eyes-hbm4-compatible-cleaning-systems-by-2026/>
7. **Substitutes**: Hybrid bonding / direct copper bonding reduces micro-bumps but still needs TSVs in the stack: Not a substitute for TSVs; TSV tooling demand persists [hypothesis]; Chinese domestic tools (AMEC, Naura, ACM) replacing Western tools inside China: Plausible within China only; reported domestic share of Chinese fab equipment 15-30% (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, price rise or allocation evidence found for these tools; the map itself notes lead times not found. China HBM buildout (CXMT, YMTC, Huawei) is lifting domestic tool demand. [hypothesis] <https://www.trendforce.com/news/2025/09/26/news-chinas-nand-giant-ymtc-reportedly-moves-into-hbm-using-tsv-following-cxmt-and-huawei/>
9. **Inputs (suppliers to the makers)**: TSV copper electroplating chemistry and precursors (chemical; constrained: unknown); RF power, vacuum pumps, ceramics and valves for etch/plating tools (component; constrained: unknown); CMP slurries, pads and post-CMP cleaners (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]
- Import warning: tsv-etch-plating-tools.substitutes[0]: no class; treated as hypothesis
- Import warning: tsv-etch-plating-tools.substitutes[1]: no class; treated as hypothesis

### L4 TSV copper electroplating chemistry and precursors (`tsv-plating-chemistry`)

Claims by class: hypothesis 3, unknown 1 | priority medium

1. **Product**: High-purity (semiconductor-grade) copper electrolyte plus proprietary organic additive packages (accelerator/suppressor/leveler) for TSV via fill, sold as ready-to-use bath make-up and replenishment, with low metal and particle contamination.
2. **Demand growth to 2030**: Not quantified; follows HBM TSV wafer starts, which are growing steeply with HBM4 (12-16 high stacks). No credible chemistry-specific figure found. (Only a paywalled market-report listing (market research page) was seen; not opened.) [hypothesis] <https://www.marketresearch.com/360iResearch-v4164/TSV-Plating-Electrolyte-Type-Acid-43494916>
3. **Makers**: 6 makers: 2 keep_flagged, 4 not_checked; listed: Qnity Electronics (ex-DuPont electronics; DuPont TSV Copper) (NYSE:Q), BASF (XETRA:BAS), MKS Inc (Atotech) (Nasdaq:MKSI), Element Solutions (MacDermid Alpha / Enthone) (NYSE:ESI)
4. **Capacity**: unknown (No maker publishes TSV chemistry capacity; the product is a small-volume liquid so capacity is unlikely to be the limit.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Qualified per customer (SK hynix, Samsung, Micron) and per plating tool and via geometry; void-free fill, low impurity incorporation, bath life and additive control. Chemistry is typically co-developed with plating-tool makers (ACM Research, Lam, Ebara).; lead time Unknown; hypothesis: 6-18 months for a new HBM generation. [hypothesis]
7. **Substitutes**: Alternative via metals or paste fill (tungsten CVD, conductive paste); and hybrid bonding reducing TSV count is not eliminating it: Low for HBM; copper plating is the mainstream route. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity copper sulfate / methanesulfonic acid electrolyte (chemical; constrained: no); Proprietary plating organic additives (accelerator, suppressor, leveler) (chemical; constrained: unknown)
10. **Expansion equipment**: TSV deep-silicon etch and copper plating/liner/CMP tools (equipment; constrained: unknown)

### L4 UV-grade fused silica and calcium fluoride optical blanks (`uv-grade-fused-silica-caf2`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Optical-grade synthetic fused silica blanks (KrF/ArF excimer-laser grade: controlled OH and H2 content, low birefringence, high homogeneity, high laser-damage resistance; discs and boules up to several hundred mm) and single-crystal CaF2 blanks (VUV/ArF grade: low birefringence, high 193 nm transmission, typically 100-300+ mm diameter) as window, lens-blank or rod forms.
2. **Demand growth to 2030**: Not quantified by any source found. Expected to follow DUV lithography and inspection tool shipments. (No source on blank demand located; inference from tool demand.) [hypothesis]
3. **Makers**: 12 makers: 2 keep, 5 keep_flagged, 5 not_checked; listed: Corning Incorporated (NYSE:GLW), Nikon Corporation (TSE:7731), AGC Inc. (TSE:5201), Tosoh Corporation (TSE:4042), Shin-Etsu Quartz Products (Shin-Etsu Chemical) (subsidiary), Canon Optron (Canon Inc.) (subsidiary)
4. **Capacity**: Unknown. No maker publishes blank capacity; CaF2 is grown in batch furnaces over weeks, which limits output. (Not found in SEC filings or the two web searches.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Blanks must meet lens-maker specs for transmission at 193 nm, birefringence, homogeneity, striae and laser-induced damage and compaction, and be qualified by the scanner and inspection tool maker. Lead time hypothesised at 1-3 years for a new supplier.; lead time Not found; hypothesis of 1-3 years. [hypothesis]
7. **Substitutes**: Fused silica replacing CaF2 in some KrF/ArF lens elements: Partial: used in many elements already, but CaF2 is still needed for colour correction at 193 nm and for 157 nm. [hypothesis]; Mirror-based (reflective) EUV optics: EUV uses ULE glass substrates and multilayer mirrors, not these blanks; it does not replace DUV immersion for most layers. [hypothesis]; Synthetic CaF2 from synthetic fluorite (Iwatani) in place of natural fluorspar: Raw-material substitute, not an optics substitute; cost is higher. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, allocation or price-increase evidence found for these blanks in SEC filings or searches. The map record also states none was found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm>
9. **Inputs (suppliers to the makers)**: Acid-grade fluorspar and high-purity CaF2 powder (raw_material; constrained: unknown; terminal: Mined raw material); High-purity SiCl4 or silane feed for synthetic fused silica (chemical; constrained: unknown)
10. **Expansion equipment**: Vacuum Bridgman-Stockbarger crystal growth furnaces and precision annealing ovens (equipment; constrained: unknown); Precision polishing and interferometric metrology for blanks (equipment; constrained: unknown)

### L4 Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion (`uv-nonlinear-crystals`)

Claims by class: hypothesis 4, unknown 2 | priority medium

1. **Product**: Optical-grade single crystals of beta-barium borate (BBO), lithium triborate (LBO) and caesium lithium borate (CLBO), cut, polished and coated into optical elements (typically a few mm to about 20 mm across, 5-30 mm long; CLBO boules up to about 75 mm), with high homogeneity, low absorption and high UV damage threshold. CLBO is hygroscopic and is shipped in sealed or heated housings.
2. **Demand growth to 2030**: Unknown. No sourced forecast for UV crystals; demand follows DUV inspection-laser volumes. (No source found. Only an actual: Castech's 2025 nonlinear-crystal segment revenue grew 13.68 percent (all end markets, not only semiconductor UV).) [unknown] <https://finance.eastmoney.com/a/202604293724087617.html>
3. **Makers**: 5 makers: 5 not_checked; listed: Fujian Castech Crystals (福晶科技) (SZSE:002222), Coherent Corp. (NYSE:COHR), Oxide Corporation (TSE Growth:6521)
4. **Capacity**: Unknown; no total or per-maker crystal output figure found. (Web search and SEC full-text search returned no capacity numbers.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Crystals are designed into a laser, which is designed into an inspection tool. Changing crystal source means re-testing UV lifetime, beam quality and noise, so qualification probably takes many months. Not verified by a source.; lead time Unknown; crystal growth takes weeks per boule (general knowledge). [hypothesis]
7. **Substitutes**: CLBO instead of BBO for 193-266 nm: Already used where power and short wavelength matter; CLBO is hygroscopic and shorter-lived [hypothesis]; KBBF or other deep-UV borate crystals: Not commercially scaled (KBBF is beryllium-based and restricted) [hypothesis]; Excimer laser (193 nm) or direct diode / fiber-laser UV sources: Partial substitute for some inspection light sources, but with different noise and power [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity borate and flux raw materials (barium carbonate, boric acid, lithium and caesium salts) (raw_material; constrained: unknown; terminal: Commodity chemicals)
10. **Expansion equipment**: Flux-growth furnaces and polishing/coating equipment for borate crystals (equipment; constrained: unknown)

### L4 Low-damage UV optical coatings and precision polishing services (`uv-optical-coatings`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Ultra-smooth polished fused silica, CaF2 and similar UV-grade optics carrying multilayer dielectric coatings (anti-reflective, high-reflector, beam-splitter) deposited mainly by ion-beam sputtering (IBS) or ion-assisted evaporation, with low absorption/scatter, high laser-damage threshold at 193-266 nm, and angstrom-level surface roughness; also fluoride coatings for 193 nm.
2. **Demand growth to 2030**: Unknown specifically; follows wafer-inspection and DUV/EUV tool demand. Enpro reports optical coatings growth in H1 2026. (No source states a market size or growth for UV coatings. Only qualitative: Enpro's Advanced Surface Technologies segment sales rose 16.6% in H1 2026, partly from optical coatings growth.) [unknown] <https://www.sec.gov/Archives/edgar/data/1164863/000162828026052211/npo-20260630.htm>
3. **Makers**: 11 makers: 7 keep_flagged, 4 not_checked; listed: IDEX Corporation (Optical Technologies: Advanced Thin Films, CVI Laser Optics, Iridian, Micro-LAM) (NYSE:IEX), Enpro Inc. (Advanced Surface Technologies: optical coatings) (NYSE:NPO), Materion Corporation (Precision Optics segment) (NYSE:MTRN), Coherent Corp. (NYSE:COHR), Jenoptik AG (Xetra (Frankfurt):JEN), Nikon Corporation (Tokyo:7731)
4. **Capacity**: Unknown. No capacity figures found for UV-grade IBS coating worldwide. (No filing or release gives chamber counts or output for UV coating; only anecdotal capability pages (e.g., General Atomics coats substrates up to 28 inch).) [unknown] <https://www.ga.com/advanced-weapons-technology/optical-coatings>
5. **Capacity expansions**: IDEX Corp (NYSE:IEX); Acquired Micro-LAM (July 2025) to expand Optical Technologies / Materials Science Solutions platform for precision optical coatings and substrate forming; 2025-07; completed [verified] <https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm>
6. **Qualification and lead times**: Design-in by the tool maker; coating spec for absorption, scatter, laser-damage threshold and lifetime at 193/266 nm; lot-to-lot repeatability; change of coater or process triggers re-qualification.; lead time Unknown; likely 1-2 years to qualify a new coating source (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1164863/000162828026052211/npo-20260630.htm>
7. **Substitutes**: In-house coating by tool maker (Zeiss, Nikon, Canon, KLA): Already common for lithography; for inspection, vertical integration is possible but needs capital and know-how. [hypothesis]; Different coating technology (ion-assisted evaporation, ALD) or reflective/all-mirror designs: Partial; IBS gives best density/low scatter at UV, ALD emerging for conformal layers. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: UV-grade fused silica and calcium fluoride substrates (material; constrained: unknown); High-purity oxide and fluoride coating materials (HfO2, SiO2, Al2O3, MgF2, LaF3) (raw_material; constrained: unknown; terminal: Commodity-like raw materials)
10. **Expansion equipment**: Ion-beam sputtering and coating deposition chambers (equipment; constrained: unknown); Ultra-precision polishing and surface metrology equipment (equipment; constrained: unknown)

### L4 Pump lasers and diodes for DPSS UV lasers (`uv-pump-diodes`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority low

1. **Product**: Fiber-coupled or bar-type high-power laser diodes at about 808 nm or 880-888 nm (also 940 nm for fiber-laser pumping), emitting tens of watts per module, which optically pump Nd:YVO4 or Nd:YAG crystals to make 1064 nm light that is then frequency-multiplied to 532 nm and 266 nm for wafer inspection.
2. **Demand growth to 2030**: Unknown for this specific part; it follows inspection-laser demand, a small niche. Broad laser-diode market growth is a mid-to-high single digit percentage a year (hypothesis). (Only market-research vendor listing pages were visible; no figures could be read or verified.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/laser-diode-market>
3. **Makers**: 11 makers: 2 keep, 6 keep_flagged, 3 not_checked; listed: Lumentum Holdings (NASDAQ:LITE), Coherent Corp. (NYSE:COHR), nLIGHT, Inc. (NASDAQ:LASR), IPG Photonics (NASDAQ:IPGP), Hamamatsu Photonics (TSE:6965), Han's Laser Technology (SZSE:002008)
4. **Capacity**: Unknown. No maker discloses pump-diode capacity for DPSS UV lasers. The niche takes a small share of total high-power diode output, which is dominated by fiber-laser pumping. (Not found in filings or searches.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The laser maker qualifies the diode for wavelength (about 808 or 888 nm, tuned to the crystal absorption line), wavelength drift with temperature, power stability, lifetime of tens of thousands of hours, and fiber-coupling quality. The inspection-tool maker then re-qualifies the whole laser if anything changes. Hypothesis from general industry knowledge.; lead time Unknown; typically months for a diode change at the laser maker (hypothesis). [hypothesis]
7. **Substitutes**: Lamp pumping (flashlamps): Obsolete for UV inspection, because noise and lifetime are worse [hypothesis]; Fiber-laser or fiber-amplifier sources for 1064 nm followed by frequency conversion: Used in some 266 nm sources; still needs pump diodes, so no escape from the input [hypothesis]; Different diode vendors (second sourcing): Feasible but needs re-qualification [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price increase found for pump diodes serving DPSS UV lasers. The map record also says several diode makers exist and no shortage is evidenced. [verified] <https://www.sec.gov/Archives/edgar/data/1124796/000112479626000012/lasr-20251231.htm>
9. **Inputs (suppliers to the makers)**: GaAs substrates and epitaxial wafers for laser diodes (material; constrained: unknown)
10. **Expansion equipment**: MOCVD epitaxy reactors (equipment; constrained: unknown)

### L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools (`vacuum-pumps-abatement`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Dry (oil-free) primary vacuum pumps and roots boosters (roughly 100 to 3000+ m3/h) with chemistry-specific options (heated, nitrogen-purged, coated); point-of-use abatement (burn-wet, plasma, electric-heated oxidation) and wet scrubbers; turbomolecular and cryo pumps for high-vacuum tools; heated exhaust lines.
2. **Demand growth to 2030**: Market-report figures only: semiconductor vacuum pump market about USD 4.86bn in 2025 at about 6.5% CAGR; semiconductor exhaust abatement about USD 2.45bn in 2026 rising to USD 4.75bn by 2032. The two sizings conflict. Demand tracks wafer-fab equipment spend. (Vendor-sold market-research teasers seen as search snippets, not opened.) [hypothesis] <https://www.datamintelligence.com/research-report/semiconductor-vacuum-pump-market>
3. **Makers**: 8 makers: 6 keep_flagged, 2 not_checked; listed: Edwards Vacuum (Nasdaq Stockholm:ATCO-A), Ebara Corporation (TSE:6361), Leybold (subsidiary), ULVAC Inc. (TSE:6728), GST (Global Standard Technology) (KOSDAQ:083450), CS Clean Solutions (public)
4. **Capacity**: Unknown. No maker publishes unit capacity; a QYResearch listing says the top five abatement players hold over 60% share. (No capacity data found.) [unknown] <https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html>
5. **Capacity expansions**: Edwards Vacuum (Atlas Copco); New dry vacuum pump manufacturing facility in Genesee County, New York; adds unknown; capex incentive up to USD 18m; 2025; announced [hypothesis] <https://www.datamintelligence.com/research-report/semiconductor-vacuum-pump-market>
6. **Qualification and lead times**: Each pump or abatement model is qualified by the tool maker (Applied, Lam, TEL, ASML) and then by the chipmaker per process; a change needs requalification of the tool recipe. Needs chemistry-specific designs, safety certification (SEMI S2) and field service networks near fabs.; lead time Unknown; hypothesis: months for qualification of a new model, 1 to 2 years for a new entrant to win tool-maker OEM listing. [hypothesis]
7. **Substitutes**: Wet or point-of-use scrubbers versus burn units, or central abatement instead of point-of-use: Partial; choice depends on gas chemistry and fab layout. [hypothesis]; Oil-sealed or liquid-ring pumps: Not feasible for leading-edge etch/deposition (contamination, backstreaming). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Edwards got up to USD 18m incentive tied to a new dry vacuum pump plant in Genesee County, New York (Jan 2025); no shortage or price evidence found. [hypothesis] <https://www.datamintelligence.com/research-report/semiconductor-vacuum-pump-market>
9. **Inputs (suppliers to the makers)**: Precision cast and machined pump rotors and housings (component; constrained: unknown); Burners, plasma sources and ceramic/coated corrosion-resistant parts (component; constrained: unknown); Electric motors and drives for dry pumps (component; constrained: no; terminal: Commodity industrial component)
10. **Expansion equipment**: Precision rotor grinding and machining centers (equipment; constrained: unknown)

### L5 Arc-fusion crucible moulding furnaces and graphite moulds/electrodes (`arc-fusion-crucible-furnaces`)

Claims by class: hypothesis 2, unknown 2 | priority medium

1. **Product**: Rotating-mould arc-fusion furnace (3-phase or DC graphite-electrode arc, mould drive, gas extraction, cooling) plus consumable machined high-purity graphite moulds and graphite electrodes (isostatic or extruded graphite, purified low-ash). Hypothesis from industry knowledge; no source read for exact specifications.
2. **Demand growth to 2030**: Unknown; follows quartz crucible output, which follows Czochralski wafer (semiconductor and solar) volumes. No source found. (No source read) [unknown]
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Mersen S.A. (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Fangda Carbon New Material (SSE:600516), Shin-Etsu Quartz (Shin-Etsu Chemical) (subsidiary), Japan Super Quartz Corp (subsidiary)
4. **Capacity**: Unknown; no public count of arc-fusion furnaces or installed crucible output found. (Mostly in-house tooling, not disclosed) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Furnace and mould must not add metals/alkali to the inner layer; graphite purity (ash) and mould geometry control crucible wall thickness and bubble layer. Crucible makers requalify crucibles with wafer makers after any furnace or mould change (hypothesis).; lead time Unknown; custom furnaces likely many months (hypothesis) [hypothesis]
7. **Substitutes**: Alternative fusion routes (plasma or flame fusion, slip-cast/sintered fused silica) for non-critical outer layers or other crucible types: Low for semiconductor 300 mm crucibles; arc fusion is the standard (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity isostatic graphite blocks (for moulds) (material; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces and cold isostatic presses (equipment; constrained: unknown)

### L5 HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting) (`hpq-processing-equipment`)

Claims by class: hypothesis 2, unknown 2 | priority low

1. **Product**: Processing plant for crude quartz: crushing and scrubbing, magnetic separation, optical or sensor-based sorting, flotation, multi-stage acid leach in fluoropolymer-lined vessels, and a high-temperature chlorine/HCl furnace with scrubbed off-gas; output 4N8+ (99.998%+ SiO2) sand with Fe, Al, Ti, Li, Na, K, B in low ppm to ppb, sized as crucible-grade grains.
2. **Demand growth to 2030**: unknown (No source found on equipment demand. Demand follows HPQ sand and crucible demand, which follows 300 mm wafer output. Not quantified here.) [unknown]
3. **Makers**: 7 makers: 3 keep_flagged, 4 not_checked; listed: Tomra Systems ASA (Tomra Mining sensor-based sorting) (Euronext Oslo:TOM), Metso Corporation (Metso Outotec) (Nasdaq Helsinki:METSO), FLSmidth & Co (Nasdaq Copenhagen:FLS)
4. **Capacity**: unknown (Custom plants; no public count of semiconductor-grade lines. Chinese vendor example: a 50 t/day HPQ line in Urumqi (vendor case study, not verified as 4N8).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The line must reproducibly deliver sand that passes the crucible maker's and then the wafer maker's impurity qualification. Process recipe and contamination control (no metal contact, lined vessels) matter more than machine brand. Lead time and qualification length unknown (hypothesis: 1-3 years from line start to semiconductor qualification). [hypothesis]
7. **Substitutes**: Buy already-purified sand or synthetic silica instead of building a line: Synthetic fused silica (from silicon tetrachloride) avoids quartz ore but costs far more; used for the inner layer only in niche cases (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Chlorine and HCl gas for hot chlorination (chemical; constrained: no; terminal: Commodity chlor-alkali product); High-purity hydrofluoric and hydrochloric acid for leaching (chemical; constrained: unknown; terminal: Commodity wet chemicals)
10. **Expansion equipment**: Optical sorters, magnetic separators, flotation cells (equipment; constrained: no)

### L5 Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination) (`spruce-pine-hpq-ore`)

Claims by class: hypothesis 9 | priority high

1. **Product**: High-purity quartz sand for semiconductor crucible inner layers: typically 4N8 to 5N+ SiO2 (99.998 to 99.999+ percent), with total metallic impurities in low parts per million and very low Al, Li, Na, K, B, Fe, in sized grains from pegmatite ore after flotation, acid leach and hot chlorination.
2. **Demand growth to 2030**: Not found as a figure. Demand follows 300 mm wafer volume, and solar-grade demand is weak. Given AI chip demand, a rise for the semiconductor grade is plausible but unquantified. (No sourced forecast read. Sibelco's roughly $700M two-phase Spruce Pine expansion implies it expects strong growth, but I could not open the primary source.) [hypothesis] <https://sibelco.com/en/news/sibelco-provides-an-update-on-the-expansion-of-its-spruce-pine-usa-high-purity-quartz-operations>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: Jiangsu Pacific Quartz (Shiying Gufen) (SSE:603688), Graphene & Solar Technologies Ltd (Ausquartz) (OTC:GSTX)
4. **Capacity**: Total unknown. Sibelco says it doubled Spruce Pine capacity in 2023-25 (hypothesis). Jiangsu Pacific Quartz states about 100,000 t/yr of HPQ sand (all grades, not semiconductor-only). (Both figures come from search snippets, not primary documents I read. No tonnage found for The Quartz Corp.) [hypothesis] <https://data.eastmoney.com/report/info/AP202606071823340037.html>
5. **Capacity expansions**: Sibelco; Spruce Pine HPQ expansion, phase 1 about $200M (double capacity, target 2025) and phase 2 about $500M (2024-2027); capex about $200M plus about $500M (hypothesis); 2024-2027; under_construction [hypothesis] <https://sibelco.com/en/news/sibelco-provides-an-update-on-the-expansion-of-its-spruce-pine-usa-high-purity-quartz-operations>; Jiangsu Pacific Quartz; HPQ sand to 100,000 t/yr by end-2024; semiconductor-grade sand used in-house; adds 100,000 t/yr (all grades); completed [hypothesis] <https://data.eastmoney.com/report/info/AP202606071823340037.html>
6. **Qualification and lead times**: Crucible makers and wafer makers qualify each sand lot and source by running crystal pulls and checking wafer yield, bubble content, and impurities. Chinese semiconductor-grade sand is reported to be only starting to pass certification.; lead time Unknown; typically many months to years (hypothesis). [hypothesis] <https://finance.eastmoney.com/a/202605273751543824.html>
7. **Substitutes**: Non-Spruce HPQ: Norway, Russia, Brazil, India, Madagascar, Australia, South Africa, Spain and Chinese deposits: Partial. Several produce good lower grades; the top inner-layer grade is still mostly Spruce Pine (hypothesis). [hypothesis]; Synthetic fused silica made from silicon tetrachloride or silanes: Possible but costly and not used for large crucibles today (hypothesis). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Hurricane Helene shut the Spruce Pine mines in 2024; Sibelco announced a restart. The Quartz Corp reportedly said in mid-2026 it would close its Spruce Pine plant indefinitely because of solar-industry losses, which would leave Sibelco as the only US source (single report, unconfirmed). [hypothesis] <https://sibelco.com/en/news/sibelco-provides-an-update-on-the-expansion-of-its-spruce-pine-usa-high-purity-quartz-operations>; Pricing: Sibelco is committing about $700M of expansion while its main rival is reported to have shut down, which suggests strong supplier leverage in the semiconductor grade. No price increase data found. [hypothesis] <https://wlos.com/news/local/sibelco-quartz-north-carolina-spruce-pine-lutnick-jobs-statement-wnc-war-department-nc-western-company-investment-mitchell-county-economy-community>
9. **Inputs (suppliers to the makers)**: Pegmatite quartz ore deposits (Spruce Pine mining rights) (raw_material; constrained: yes; terminal: A natural resource.); Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination (chemical; constrained: no; terminal: Commodity chemicals.)
10. **Expansion equipment**: HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting) (equipment; constrained: unknown)

### L5 Synthetic silica (SiCl4 / sol-gel) for crucible inner layers (`synthetic-fused-silica-feed`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: High-purity synthetic amorphous silica powder (flame hydrolysis of SiCl4, or sol-gel from silicon alkoxides) with metal impurities in the ppb range and controlled hydroxyl (OH) and alkali, fed into an arc to form the bubble-free 1-3 mm inner layer of semiconductor-grade fused-quartz crucibles.
2. **Demand growth to 2030**: Unknown as a separate figure. Demand follows semiconductor-grade crucible volume (300 mm wafer area), with synthetic share of the inner layer likely rising as natural high-purity quartz is constrained. (No source found giving synthetic-powder volumes or growth; inferred from wafer demand.) [hypothesis]
3. **Makers**: 11 makers: 2 keep_flagged, 9 not_checked; listed: Shin-Etsu Quartz Products (Shin-Etsu Chemical) (TSE:4063), Tosoh Corporation (Tosoh Quartz) (TSE:4042), SUMCO Corporation (Japan Super Quartz) (TSE:3436), Corning Incorporated (NYSE:GLW), AGC Inc. (TSE:5201), Nikon Corporation (TSE:7731)
4. **Capacity**: Unknown. No public capacity figure found for synthetic crucible-grade silica powder by any maker. (No filings or releases found; makers are mostly private subsidiaries or business units that do not report it.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each crucible/powder lot is qualified by the wafer maker through crystal-pulling trials (yield, dislocation-free length, bubble and OH behaviour, impurity pickup); synthetic powder must also be qualified by the crucible maker. Typically many months to over a year per wafer-maker/crystal-puller combination (hypothesis).; lead time Not found (hypothesis: 6-18 months to qualify) [hypothesis] <https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html>
7. **Substitutes**: Natural high-purity quartz sand (Spruce Pine: Sibelco, The Quartz Corp) for the inner layer: The incumbent; cheaper and used for most crucibles. Synthetic is the hedge, not a replacement for the whole crucible. [hypothesis]; Chinese high-purity quartz sand (e.g. Jiangsu Pacific Quartz) and Brazilian/Norwegian quartz: Improving but not shown at top-tier 300 mm grade at scale. [hypothesis]; Synthetic silica from different routes (sol-gel vs SiCl4 flame vs silicon-alkoxide combustion): All feasible; sol-gel synthetic powder is noted in patents as expensive, which is why it is limited to the inner surface. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found for synthetic powder itself. The motivating constraint is natural quartz supply: Hurricane Helene shut Spruce Pine mines in 2024 (from the map record). [hypothesis] <https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12227870-20250218.html>
9. **Inputs (suppliers to the makers)**: Silicon tetrachloride (SiCl4) electronic grade (chemical; constrained: no); Hydrogen and oxygen process gases (raw_material; constrained: no; terminal: Commodity); Silicon alkoxides (TEOS/TMOS) for sol-gel (chemical; constrained: unknown)
10. **Expansion equipment**: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) `cowos-advanced-packaging` (researched)
  - L2 ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) `abf-substrates` (researched; constrained: yes)
    - L3 ABF insulating film and its epoxy, silica filler and resin inputs `abf-film-resin` (researched; constrained: yes)
      - L4 High-purity silicon metal / quartz feed for synthetic silica `abf-silica-feed-quartz` (not researched; terminal: Raw material; constrained: no)
      - L4 PET carrier and protective films (optical-grade) `abf-carrier-pet-film` (not researched; terminal: Commodity polymer film; constrained: no)
      - L4 Precision roll-to-roll coating, drying and lamination lines for dry film `abf-coating-lamination-equipment` (researched; constrained: unknown)
        - L5 Multi-zone clean drying ovens and solvent handling `cleanroom-drying-ovens` (not researched; constrained: unknown)
        - L5 Slot-die and comma-coater heads, precision rolls and tension-control systems `precision-coating-heads-dies` (not researched; constrained: unknown)
      - L4 Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives `abf-epoxy-resin-hardener` (researched; constrained: unknown)
        - L5 Aromatic diphenols and aryl acid chlorides for active-ester synthesis `abf-epoxy-active-ester-monomers` (not researched; constrained: unknown)
        - L5 Epichlorohydrin, bisphenol and phenol feedstocks `epichlorohydrin` (not researched; constrained: no)
        - L5 Glass-lined reactors and thin-film distillation for chloride purification `epoxy-resin-reactors-purification` (not researched; constrained: unknown)
      - L4 Ultra-fine spherical fused silica filler (sub-micron, surface-treated) `abf-spherical-silica-filler` (researched; constrained: unknown)
        - L5 Flame/VMC spheroidizing furnaces, classifiers and jet mills `vmc-flame-spheroidizing-furnaces` (not researched; constrained: unknown)
        - L5 Silane coupling agents for surface treatment `silane-coupling-agents` (not researched; terminal: Commodity specialty chemical; constrained: no)
    - L3 Copper foil, plating chemistry and drill/laser consumables `substrate-copper-foil-chemicals` (researched; constrained: unknown)
      - L4 Foil plating drums and electrodeposition lines `titanium-drum-foil-equipment` (not researched; constrained: unknown)
      - L4 High-purity copper cathode / feedstock `copper-cathode-ofhc` (not researched; terminal: Raw commodity; constrained: no)
      - L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers `plating-chemistry-desmear` (researched; constrained: unknown)
        - L5 Organic plating additives (suppressors, accelerators, levelers) `plating-additives-organic` (not researched; constrained: unknown)
        - L5 Palladium salts for electroless activation `palladium-activator` (not researched; terminal: Precious metal commodity; constrained: unknown)
        - L5 Plating lines: tanks, rectifiers, conveyors `plating-line-hardware` (not researched; constrained: unknown)
    - L3 FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI `fc-bga-substrate-equipment` (researched; constrained: yes)
      - L4 CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources `laser-sources-scanners-uv-light` (researched; constrained: unknown)
        - L5 Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica) `laser-crystals-optics-znse` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Precision servo motors and encoders (Japanese) for scanners and tools `precision-servo-motors-encoders` (not researched; constrained: yes)
        - L5 UV LED chips and spatial light modulators (DMD) for direct imaging `uv-led-chips-dmd-modulators` (not researched; constrained: unknown)
      - L4 Plating, desmear and etch chemistry and plating-line tanks/rectifiers `plating-chemistry-desmear` (researched; constrained: unknown) (seen above)
      - L4 Precision servo motors, drives, linear stages and motion controllers (Japan) `japanese-servo-motors-controllers` (researched; constrained: yes)
        - L5 High-resolution optical/magnetic encoders and resolvers `precision-encoders` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 IGBT/SiC power modules and microcontrollers for servo drives `power-semiconductors-drives` (not researched; constrained: unknown)
        - L5 Neodymium-iron-boron permanent magnets for servo motors `rare-earth-magnets-ndfeb` (not researched; constrained: unknown)
        - L5 Stator winding and magnet-assembly machinery `motor-winding-machines` (not researched; constrained: unknown)
    - L3 Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn `low-cte-glass-cloth` (researched; constrained: yes)
      - L4 Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines `high-precision-looms` (researched; constrained: unknown)
        - L5 Heat-cleaning furnaces and silane finishing lines for glass cloth `heat-cleaning-finishing-lines` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Precision reeds, heddles, shedding and servo electronics for looms `loom-reeds-heddles-electronics` (not researched; constrained: unknown)
        - L5 Warping and sizing machines for glass yarn `warping-sizing-machines` (not researched; constrained: unknown)
      - L4 Glass-melting furnaces and platinum-rhodium fibre-drawing bushings `glass-yarn-furnace-bushings` (researched; constrained: yes)
        - L5 Glass furnace refractories and furnace engineering (e.g. Saint-Gobain, AGC Ceramics) `glass-furnace-refractories` (not researched; constrained: unknown)
      - L4 High-purity glass batch (silica sand, alumina, magnesia) for T-glass `glass-batch-silica-alumina` (not researched; terminal: Mined and refined commodity minerals.; constrained: no)
      - L4 Platinum and rhodium alloy for bushings `platinum-rhodium-alloy` (not researched; terminal: Mined precious metal.; constrained: unknown)
      - L4 Silane coupling agents and sizing chemicals for glass cloth finishing `silane-sizing-chemicals` (researched; constrained: unknown)
        - L5 Silicon metal, chlorosilanes and alcohols feedstock for alkoxysilanes `silicon-metal-and-chlorosilanes` (not researched; terminal: Commodity raw material; constrained: no)
  - L2 Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers `silicon-interposer` (researched; constrained: yes)
    - L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles) `silicon-wafers-300mm` (researched; constrained: no)
      - L4 Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making `crystal-growth-wafering-equipment` (researched; constrained: unknown)
        - L5 Diamond wire and slurry for wafer slicing `diamond-wire` (not researched; constrained: unknown)
        - L5 Fused-quartz crucibles for crystal growth `high-purity-quartz-crucibles` (not researched; constrained: unknown)
        - L5 High-purity graphite hot zones `high-purity-graphite-hot-zones` (not researched; constrained: unknown)
        - L5 Superconducting/magnetic-field coils for MCZ pullers `superconducting-magnets-for-crystal-growth` (not researched; constrained: unknown)
      - L4 Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane) `polysilicon-feedstock` (researched; constrained: unknown)
        - L5 Large low-cost electricity (about 50-60 kWh per kg for Siemens) `electricity-polysilicon` (not researched; terminal: Utility input; constrained: unknown)
        - L5 Metallurgical-grade silicon metal (98.5-99.5%) and high-purity quartz `metallurgical-silicon-metal` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Siemens CVD reactors (bell jars), hydrogenation converters, distillation columns and high-purity graphite chucks/electrodes `polysilicon-reactors-graphite` (not researched; constrained: yes)
        - L5 Trichlorosilane, hydrogen chloride, hydrogen and chlorine (process chemicals) `trichlorosilane-chlorosilanes` (not researched; terminal: Integrated captive chemistry; constrained: no)
      - L4 High-purity quartz sand and fused-quartz crucibles for crystal growth `hpq-quartz-crucibles` (researched; constrained: yes)
        - L5 Arc-fusion crucible moulding furnaces and graphite moulds/electrodes `arc-fusion-crucible-furnaces` (researched; constrained: unknown)
          - L6 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown)
          - L6 High-purity isostatic graphite blocks (for moulds) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown)
        - L5 HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting) `hpq-processing-equipment` (researched; constrained: unknown)
          - L6 Chlorine and HCl gas for hot chlorination `hcl-chlorine-gas` (not researched; terminal: Commodity chlor-alkali product; constrained: no)
          - L6 High-purity hydrofluoric and hydrochloric acid for leaching `hf-semiconductor-acids` (not researched; terminal: Commodity wet chemicals; constrained: unknown)
          - L6 Optical sorters, magnetic separators, flotation cells `sorting-and-magnetic-separators` (not researched; constrained: no)
        - L5 Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination) `spruce-pine-hpq-ore` (researched; constrained: yes)
          - L6 Hydrochloric and hydrofluoric acid, chlorine gas for leach and hot chlorination `hcl-hf-chlorine-leach-chemicals` (not researched; terminal: Commodity chemicals.; constrained: no)
          - L6 Pegmatite quartz ore deposits (Spruce Pine mining rights) `pegmatite-quartz-ore-mining` (not researched; terminal: A natural resource.; constrained: yes)
        - L5 Synthetic silica (SiCl4 / sol-gel) for crucible inner layers `synthetic-fused-silica-feed` (researched; constrained: unknown)
          - L6 Hydrogen and oxygen process gases `hydrogen-oxygen-flame-gases` (not researched; terminal: Commodity; constrained: no)
          - L6 Silicon alkoxides (TEOS/TMOS) for sol-gel `silicon-alkoxides-teos` (not researched; constrained: unknown)
          - L6 Silicon tetrachloride (SiCl4) electronic grade `silicon-tetrachloride-sicl4` (not researched; constrained: no; not followed: deepen pass: suggested for the next pass)
    - L3 CMP slurries, pads and post-CMP cleaners `cmp-consumables` (researched; constrained: unknown)
      - L4 CMP polishers (Applied Materials, Ebara) `cmp-tools` (not researched; constrained: unknown)
      - L4 Ceria and colloidal/fumed silica abrasive particles `cerium-oxide-abrasive` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Polyurethane pad resins and pad conditioner diamond discs `polyurethane-pad-material` (not researched; constrained: unknown)
    - L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) `deposition-precursors-targets` (researched; constrained: unknown)
      - L4 Fluorine and anhydrous HF for WF6 `tungsten-hexafluoride-fluorine` (not researched; terminal: Commodity fluorochemical; constrained: unknown)
      - L4 High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal `ruthenium-molybdenum-refined-metal` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 PVD sputtering and ALD/CVD tools `pvd-sputter-systems` (not researched; constrained: no)
      - L4 Vacuum melting, HIP, rolling and bonding equipment for targets `target-vacuum-melting-hip-bonding` (not researched; terminal: Generic metallurgical equipment; constrained: unknown)
    - L3 EUV and ArF photoresists and high-purity process chemicals `euv-photoresist-chemicals` (researched; constrained: unknown)
      - L4 Clean-room polymerisation, blending and filling lines `resist-clean-synthesis-plant` (researched; constrained: unknown)
        - L5 Fluoropolymer-lined/high-purity reactors, tanks and clean-room fit-out `high-purity-reactors-tanks` (not researched; constrained: unknown)
      - L4 Coater/developer tracks and resist quality metrology `resist-coat-develop-track` (researched; constrained: yes)
        - L5 ASML scanner-track interface and inline metrology (KLA, Onto, Hitachi High-Tech) `lithography-scanner-interface` (not researched; constrained: unknown)
      - L4 Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists `resist-photoacid-generators-monomers` (researched; constrained: unknown)
        - L5 High-purity solvents (PGMEA etc.) `high-purity-solvents-pgmea` (not researched; terminal: Commodity solvent; constrained: no)
        - L5 Specialty organic intermediates (adamantane derivatives, fluorinated sulfonic acids, triarylsulfonium precursors) `resist-specialty-intermediates` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH `semi-grade-acids-solvents-wet-chem` (researched; constrained: no)
        - L5 Acid-grade fluorspar and anhydrous HF `acid-grade-fluorspar-hf` (not researched; terminal: no reason given; constrained: unknown)
        - L5 Commodity feedstocks (sulfur, ammonia, methanol, propylene oxide, ethylene) `methanol-ammonia-sulfur-commodity-feeds` (not researched; terminal: no reason given; constrained: no)
        - L5 Sub-boiling distillation, ultra-clean tanks and fluoropolymer packaging `high-purity-chemical-purification-equipment` (not researched; constrained: unknown)
      - L4 Ultra-pure filtration, purification and contamination-free packaging for resists `resist-purification-filtration` (researched; constrained: unknown)
        - L5 Cleanroom membrane casting and cartridge assembly lines `membrane-casting-lines` (not researched; constrained: unknown)
        - L5 High-purity PFA/PTFE and HDPE resins for bottles and liners `fluoropolymer-resin-high-purity` (not researched; terminal: Commodity-like specialty resin; constrained: unknown)
        - L5 Specialty filter membrane polymers and media (nylon, UPE, PTFE/PFA) `filtration-membrane-polymers` (not researched; constrained: unknown)
    - L3 Polyimide/PBO and low-k dielectric films for RDL `rdl-dielectrics-polyimide` (researched; constrained: unknown)
      - L4 Coater/developer tracks and aligners/steppers for RDL polymer patterning `rdl-coat-develop-track-litho` (not researched; constrained: unknown)
      - L4 High-purity solvents (NMP, GBL, cyclopentanone) `high-purity-solvents-nmp-gbl` (not researched; terminal: no reason given; constrained: no)
      - L4 Photoactive compounds (diazonaphthoquinone, photoinitiators) `photoactive-compounds-pac-pag` (not researched; constrained: unknown)
      - L4 Specialty diamines and dianhydrides (PMDA, ODA, BPDA, PBO monomers) `polyimide-monomers-diamines-dianhydrides` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM `wafer-thinning-grinding-dicing` (researched; constrained: yes)
      - L4 Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF) `dicing-grinding-consumables` (researched; constrained: unknown)
        - L5 Acrylic UV-curable adhesives and polyolefin base film for tape `adhesive-polymer-film` (not researched; terminal: Commodity-like polymer chemistry; constrained: unknown)
        - L5 Synthetic industrial diamond grit and micron powder `industrial-diamond-grit` (not researched; terminal: Raw material; constrained: unknown)
      - L4 TSV copper electroplating chemistry and precursors `tsv-plating-chemistry` (researched; constrained: unknown)
        - L5 High-purity copper sulfate / methanesulfonic acid electrolyte `copper-sulfate-msa-electrolyte` (not researched; constrained: no)
        - L5 Proprietary plating organic additives (accelerator, suppressor, leveler) `plating-organic-additives` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 TSV deep-silicon etch and copper plating/liner/CMP tools `tsv-etch-plating-tools` (researched; constrained: unknown)
        - L5 RF power, vacuum pumps, ceramics and valves for etch/plating tools `wfe-subsystems-rf-vacuum` (not researched; constrained: unknown)
      - L4 Temporary bonding adhesives, release layers and glass/silicon carriers `temporary-bonding-adhesives-carriers` (researched; constrained: unknown)
        - L5 Low-CTE glass wafer carriers `glass-carrier-wafers` (not researched; constrained: unknown)
      - L4 UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders `laser-debond-sources` (researched; constrained: unknown)
    - L3 i-line/KrF steppers and scanners with large-field stitching for interposer wiring `mature-node-litho-steppers` (researched; constrained: unknown)
      - L4 Large-field projection lenses and optics for i-line/KrF `projection-lens-optics` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Nanometre wafer stages, encoders and alignment systems `precision-wafer-stage` (not researched; constrained: unknown)
      - L4 i-line mercury lamps and KrF excimer lasers `mercury-lamp-krf-laser` (not researched; constrained: unknown)
    - L4 TSV deep-silicon etch and copper plating/liner/CMP tools `tsv-etch-plating-tools` (researched; constrained: unknown) (seen above)
  - L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer `tc-hybrid-bonders` (researched; constrained: yes)
    - L3 Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures `bonder-formic-plasma-modules` (researched; constrained: unknown)
      - L4 Electronic-grade formic acid and nitrogen carrier gas `formic-acid-electronic-grade` (not researched; terminal: Commodity chemical; constrained: no)
      - L4 Formic acid exhaust abatement and gas safety systems `formic-abatement-systems` (not researched; constrained: unknown)
      - L4 RF plasma sources, vacuum chambers, mass-flow controllers `bonder-plasma-sources-rf` (not researched; constrained: unknown)
    - L3 Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling `bonder-heater-head-ceramics` (researched; constrained: unknown)
      - L4 High-purity aluminium nitride powder `aln-powder-high-purity` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Hot-press/sintering furnaces and precision lapping/grinding machines `sintering-lapping-equipment` (not researched; constrained: unknown)
      - L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) `precision-ceramics-esc-quartz-parts` (researched; constrained: unknown)
        - L5 High-purity alumina, AlN, SiC and yttria powders `high-purity-ceramic-powders` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 Hot presses, sintering furnaces and precision grinding/lapping machines `ceramic-sintering-grinding-equipment` (not researched; constrained: unknown)
        - L5 Yttria and yttrium-oxyfluoride coating materials `yttria-coating-materials` (not researched; constrained: unknown)
    - L3 Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology `hybrid-bond-prep-cmp-plasma` (researched; constrained: yes)
      - L4 CMP polishing tools with integrated post-CMP clean `cmp-polishing-tools` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 Colloidal silica and ceria abrasive particles for CMP slurry `cmp-abrasive-particles-ceria-silica` (not researched; terminal: Specialty chemical; not worth decomposing further.; constrained: unknown)
      - L4 Plasma activation and surface-clean modules for wafer bonding `plasma-activation-modules` (not researched; constrained: unknown)
    - L3 Machine vision, alignment optics and lasers/cameras `bonder-vision-optics` (researched; constrained: unknown)
      - L4 CMOS and InGaAs SWIR image sensors for vision cameras `industrial-image-sensors-swir` (not researched; constrained: no)
    - L3 Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders `bonder-precision-motion-stages` (researched; constrained: unknown)
      - L4 Granite and technical ceramic (alumina, SiC) stage bases `granite-ceramic-bases` (not researched; terminal: Stone and ceramic blocks lapped to micron flatness; constrained: unknown)
      - L4 Optical and magnetic linear encoders and glass scales `linear-encoders-scales` (not researched; constrained: unknown)
      - L4 Precision grinding and lapping machines and metrology for stage parts `lapping-grinding-machines` (not researched; constrained: unknown)
      - L5 Neodymium-iron-boron permanent magnets for servo motors `rare-earth-magnets-ndfeb` (not researched; constrained: unknown) (seen above)
    - L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) `precision-ceramics-esc-quartz-parts` (researched; constrained: unknown) (seen above)
  - L2 Wafer and mask inspection and metrology for yield `wafer-inspection-metrology` (researched; constrained: unknown)
    - L3 Calibration wafers, defect standards and reference materials `cleanroom-test-wafers-reference-standards` (researched; constrained: unknown)
      - L4 Aerosol particle deposition and certification systems `particle-deposition-systems` (not researched; constrained: unknown)
      - L4 Size-certified PSL and silica spheres `psl-silica-certified-spheres` (not researched; terminal: Specialty polymer/silica colloids, low volume; constrained: unknown)
    - L3 Electron-beam columns, multibeam sources and SEM components `ebeam-columns-electron-sources` (researched; constrained: yes)
      - L4 Column assembly, alignment, ultra-clean machining and beam-test benches `ebeam-column-alignment-test-ultraclean` (not researched; terminal: Skilled labour and in-house processes.; constrained: yes)
      - L4 Electron detectors, scintillators, PMTs and high-speed cameras `ebeam-electron-detectors-scintillators` (researched; constrained: unknown)
        - L5 Czochralski crystal growth furnaces and vacuum aluminium coating equipment `crystal-growth-furnaces-czochralski` (not researched; constrained: unknown)
        - L5 Photomultiplier tubes and silicon photomultipliers `photomultiplier-tubes-sipm` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
        - L5 YAG:Ce / YAP:Ce single-crystal scintillators and P47 phosphor `scintillator-crystals-yag-yap` (not researched; constrained: unknown)
      - L4 Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips) `ebeam-electron-emitters` (researched; constrained: unknown)
        - L5 Electropolishing, UHV test and welding equipment for emitter tips `emitter-tip-fabrication-equipment` (not researched; constrained: unknown)
        - L5 LaB6 and CeB6 single-crystal rods `lanthanum-cerium-hexaboride-crystal` (not researched; terminal: Specialty crystal growth, no further decomposition found; constrained: unknown)
        - L5 Single-crystal tungsten <100> wire and rod `single-crystal-tungsten-wire` (not researched; constrained: unknown)
        - L5 Zirconium source for ZrO coating (zirconium hydride, high-purity Zr) `zirconium-hydride-oxide-coating` (not researched; terminal: Commodity-like raw material at trace quantities; constrained: no)
      - L4 Magnetic lens pole-piece alloys (permalloy and soft-iron), precision ceramics and tungsten `ebeam-magnetic-lens-materials-ceramics` (not researched; terminal: Commodity-style alloys and machined parts.; constrained: no)
      - L4 Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam `ebeam-multibeam-aperture-micro-optics` (researched; constrained: unknown)
        - L5 Deep reactive ion etch and lithography equipment for MEMS aperture fabrication `ebeam-multibeam-deep-silicon-etch-equipment` (not researched; constrained: no)
        - L5 MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes) `mems-wafer-foundry-for-multibeam` (not researched; constrained: unknown)
      - L4 Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies `ebeam-uhv-vacuum-and-hv-supplies` (researched; constrained: no)
        - L5 Helium leak detectors, bakeout and clean-assembly equipment for UHV pumps `uhv-pump-assembly-and-test-equipment` (not researched; constrained: no)
        - L5 High-voltage regulated power supplies (kV) for e-beam tools `hv-power-supplies-ebeam` (not researched; constrained: no)
        - L5 Stainless/titanium UHV chambers and high-purity getter materials `ultra-high-vacuum-chamber-machining` (not researched; terminal: Commodity metals and alloy parts; constrained: unknown)
      - L4 Vibration-isolated precision stages, wafer handlers and active isolation `ebeam-precision-stages-motion` (researched; constrained: unknown)
        - L5 Granite, ceramic and non-magnetic alloys for stage bodies `vacuum-compatible-nonmagnetic-materials` (not researched; terminal: Bulk structural materials; constrained: unknown)
        - L5 Linear motors, encoders and laser interferometers `linear-motors-encoders-interferometers` (not researched; constrained: unknown)
    - L3 High-speed TDI/CMOS image sensors and GPU compute for defect classification `inspection-sensors-compute` (researched; constrained: unknown)
    - L3 Precision DUV/UV optics, lasers and light sources for inspection tools `inspection-optical-subsystems` (researched; constrained: unknown)
      - L4 Low-damage UV optical coatings and precision polishing services `uv-optical-coatings` (researched; constrained: unknown)
        - L5 High-purity oxide and fluoride coating materials (HfO2, SiO2, Al2O3, MgF2, LaF3) `coating-source-materials` (not researched; terminal: Commodity-like raw materials; constrained: unknown)
        - L5 Ion-beam sputtering and coating deposition chambers `ibs-coating-systems` (not researched; constrained: unknown)
        - L5 Ultra-precision polishing and surface metrology equipment `optical-polishing-metrology` (not researched; constrained: unknown)
      - L4 Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion `uv-nonlinear-crystals` (researched; constrained: unknown)
        - L5 Flux-growth furnaces and polishing/coating equipment for borate crystals `crystal-growth-furnaces-uv` (not researched; constrained: unknown)
        - L5 High-purity borate and flux raw materials (barium carbonate, boric acid, lithium and caesium salts) `barium-borate-feedstock` (not researched; terminal: Commodity chemicals; constrained: unknown)
      - L4 Pump lasers and diodes for DPSS UV lasers `uv-pump-diodes` (researched; constrained: no)
        - L5 GaAs substrates and epitaxial wafers for laser diodes `gaas-laser-epiwafers` (not researched; constrained: unknown)
        - L5 MOCVD epitaxy reactors `mocvd-epi-tools` (not researched; constrained: unknown)
      - L4 UV-grade fused silica and calcium fluoride optical blanks `uv-grade-fused-silica-caf2` (researched; constrained: unknown)
        - L5 Acid-grade fluorspar and high-purity CaF2 powder `high-purity-caf2-powder-fluorspar` (not researched; terminal: Mined raw material; constrained: unknown)
        - L5 High-purity SiCl4 or silane feed for synthetic fused silica `silicon-tetrachloride-synthetic-silica-feed` (not researched; constrained: unknown)
        - L5 Precision polishing and interferometric metrology for blanks `optical-polishing-metrology-interferometers` (not researched; constrained: unknown)
        - L5 Vacuum Bridgman-Stockbarger crystal growth furnaces and precision annealing ovens `crystal-growth-furnaces-caf2` (not researched; constrained: unknown)
    - L3 Ultra-precise air-bearing wafer stages and vibration isolation `air-bearing-stages-motion` (researched; constrained: unknown)
      - L4 Linear and planar motors with rare-earth magnets `linear-planar-motors-magnets` (not researched; constrained: unknown)
      - L4 Optical encoders and laser interferometers `position-encoders-interferometers` (not researched; constrained: unknown)
      - L4 SiC, alumina ceramic and granite stage structures `sic-ceramic-granite-stage-bodies` (not researched; constrained: unknown)
      - L4 Ultra-precision lapping, grinding and interferometric flatness metrology equipment `ceramic-lapping-grinding-equipment` (not researched; constrained: unknown)
    - L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools `vacuum-pumps-abatement` (researched; constrained: unknown)
      - L5 Burners, plasma sources and ceramic/coated corrosion-resistant parts `abatement-burner-plasma-modules` (not researched; constrained: unknown)
      - L5 Electric motors and drives for dry pumps `pump-motors-and-drives` (not researched; terminal: Commodity industrial component; constrained: no)
      - L5 Precision cast and machined pump rotors and housings `vacuum-pump-castings-rotors` (not researched; constrained: unknown)
      - L5 Precision rotor grinding and machining centers `precision-rotor-grinding-machines` (not researched; constrained: unknown)
  - L2 Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain) `wet-process-grinding-equipment` (researched; constrained: unknown)
    - L3 Diamond grinding wheels, back-grind tapes `diamond-grinding-wheels-tapes` (not researched; constrained: unknown)
    - L3 Laser sources and air-bearing stages for debond and grinding `uv-ir-laser-sources-spindles-stages` (not researched; constrained: unknown)
    - L4 Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH `semi-grade-acids-solvents-wet-chem` (researched; constrained: no) (seen above)
  - L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D `underfill-mold-compounds` (researched; constrained: unknown)
    - L4 Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts `electronic-epoxy-resins-hardeners` (researched; constrained: unknown)
      - L5 Caustic soda `caustic-soda` (not researched; terminal: Commodity; constrained: no)
      - L5 Epichlorohydrin, bisphenol and phenol feedstocks `epichlorohydrin` (not researched; constrained: no) (seen above)
      - L5 Glass-lined reactors, wiped-film distillation and flaking lines for high-purity resin `resin-reactors-purification` (not researched; constrained: unknown)
      - L5 Phenol, cresol, biphenol, naphthol and dicyclopentadiene feedstocks `phenol-cresol-biphenol-feedstocks` (not researched; terminal: Commodity petrochemical intermediates; constrained: unknown)
    - L4 Precision film coating, dispersion/milling and molding equipment for NCF and compression molding `film-coating-lamination-equipment` (researched; constrained: unknown)
      - L5 Precision slot-die coating heads and metering pumps `slot-die-heads` (not researched; constrained: unknown)
      - L5 Vacuum chambers, precision platens, servo presses and heating systems for molding presses `precision-motion-vacuum-components-molding` (not researched; constrained: unknown)
      - L5 Zirconia milling beads and mill liners `bead-mill-media` (not researched; terminal: no reason given; constrained: unknown)
    - L4 Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC `spherical-silica-filler` (researched; constrained: unknown)
      - L5 Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers `spheroidization-furnaces` (not researched; constrained: unknown)
      - L5 High-purity quartz sand / fused silica feedstock and silicon metal powder `high-purity-quartz-silica-feed` (not researched; terminal: Raw material; constrained: unknown)
      - L5 Silane coupling agents for surface treatment `silane-coupling-agents` (not researched; terminal: Commodity specialty chemical; constrained: no) (seen above)
- L1 Accelerator wafer sort, final test, burn-in and system-level test `accelerator-final-test` (researched)
  - L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) `hbm-stack-test-burn-in` (researched; constrained: unknown)
    - L3 Burn-in boards and sockets `burn-in-sockets-boards` (not researched; constrained: unknown)
    - L3 MEMS probe pins, ceramic and space-transformer substrates for probe cards `mems-probe-pins-substrates` (not researched; constrained: unknown)
    - L3 Memory ATE test systems and wafer probers `memory-ate-tester` (not researched; constrained: unknown)
  - L2 Probe cards and wafer probers `probe-cards-wafer-sort` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
  - L2 SoC automatic test equipment (testers) `soc-automatic-test-equipment` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
  - L2 Test handlers, burn-in systems and SLT cells `burn-in-slt-handlers` (not researched; constrained: unknown)
- L1 HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) `hbm-stacking` (researched)
  - L2 HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) `hbm-stack-test-burn-in` (researched; constrained: unknown) (seen above)
  - L2 HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die `dram-die-fab` (researched; constrained: yes)
    - L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) `wfe-deposition-etch-cmp` (researched; constrained: unknown)
      - L3 CMP slurries, pads and post-CMP cleaners `cmp-consumables` (researched; constrained: unknown) (seen above)
      - L3 Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) `wfe-ceramic-quartz-parts` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L3 Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) `deposition-precursors-targets` (researched; constrained: unknown) (seen above)
      - L3 Dry vacuum pumps and gate valves `high-vacuum-pumps-valves` (not researched; constrained: unknown)
      - L3 EUV and ArF photoresists and high-purity process chemicals `euv-photoresist-chemicals` (researched; constrained: unknown) (seen above)
      - L3 Precision CNC machining, welding and ultra-clean cleaning/coating lines for tool subsystems `wfe-subsystem-machining-equipment` (not researched; terminal: General industrial machinery.; constrained: unknown)
      - L3 Precision machined modules, weldments and frame assemblies outsourced by tool makers `wfe-precision-machined-modules` (not researched; constrained: yes)
      - L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases `electronic-specialty-gases` (researched; constrained: unknown)
        - L4 Crude helium from natural gas fields `helium-supply` (not researched; terminal: By-product of natural gas; constrained: unknown)
        - L4 Crude neon and krypton/xenon from steel-plant air separation units `neon-crude-from-air-separation` (not researched; terminal: By-product of air separation; supply fixed by steel and ASU output; constrained: yes)
        - L4 Fluorspar and anhydrous hydrofluoric acid (fluorine source for NF3, WF6) `fluorspar-hydrofluoric-acid` (not researched; terminal: Mined raw material; constrained: unknown)
        - L4 Gas purification, high-purity cylinders, valves and fluorine electrolysis cells `gas-purifiers-cylinders-valves` (not researched; constrained: unknown)
        - L4 High-purity tungsten metal powder for WF6 `high-purity-tungsten-metal` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L4 Neon, xenon and helium recovery and recycling systems `rare-gas-recovery-recycling-systems` (not researched; constrained: unknown)
        - L4 Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks `silicon-metal-ammonia-hydrogen-feedstocks` (not researched; terminal: Commodity chemicals; constrained: unknown)
      - L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) `precision-ceramics-esc-quartz-parts` (researched; constrained: unknown) (seen above)
      - L4 RF power generators and matching networks, gas panels, mass flow controllers and valves `rf-power-gas-delivery` (researched; constrained: yes)
        - L5 Electropolished UHP stainless steel tubing and weldments `uhp-stainless-tubing` (not researched; terminal: Commodity metal product; constrained: unknown)
        - L5 MFC sensors, micro-valves, ceramics and UHP valves/fittings `mfc-sensors-valves-components` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L5 Orbital welding and UHP assembly cleanroom equipment `orbital-welding-equipment` (not researched; constrained: unknown)
        - L5 RF power transistors, capacitors and ceramic/vacuum variable capacitors `rf-power-electronics-ceramics` (not researched; constrained: unknown)
      - L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools `vacuum-pumps-abatement` (researched; constrained: unknown) (seen above)
    - L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles) `euv-lithography` (researched; constrained: yes)
      - L3 Actinic EUV mask-blank and mask inspection tools `euv-actinic-inspection` (researched; constrained: yes)
        - L4 Compact 13.5 nm EUV plasma light sources for metrology (e.g. Energetiq, Hamamatsu) `euv-light-source-inspection` (not researched; constrained: unknown)
        - L4 Multilayer EUV mirrors and Schwarzschild-type imaging optics `euv-mirror-optics` (not researched; constrained: unknown)
      - L3 EUV and ArF photoresists and high-purity process chemicals `euv-photoresist-chemicals` (researched; constrained: unknown) (seen above)
      - L3 EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector `euv-light-source` (researched; constrained: yes)
        - L4 CO2 laser optics: diamond/ZnSe windows, mirrors, lenses `co2-laser-optics-diamond-znse` (researched; constrained: unknown)
          - L5 High-purity zinc and hydrogen selenide/selenium for CVD ZnSe growth `cvd-znse-feedstock-zinc-selenium` (not researched; terminal: Commodity-type raw material; deeper split not useful; constrained: unknown)
          - L5 Ion-beam/ion-assisted coating and precision polishing for 10.6 micron optics `ir-optical-coating-polishing-tools` (not researched; constrained: unknown)
          - L5 Microwave-plasma CVD diamond reactors and high-purity methane/hydrogen `cvd-diamond-reactors-methane` (not researched; constrained: unknown)
        - L4 EUV collector: multilayer-coated large ellipsoidal mirror `euv-collector-mirror` (researched; constrained: yes)
          - L5 Collector substrate (large cooled mirror body, material not confirmed) `euv-collector-substrate` (not researched; constrained: unknown)
        - L4 High-power pulsed CO2 drive laser and amplifier chain `euv-co2-drive-laser` (researched; constrained: yes)
          - L5 Kilowatt RF generators for CO2 gas discharge excitation `rf-power-supplies-laser` (not researched; constrained: unknown)
          - L5 Laser gas mix (CO2, N2, He) and helium `specialty-gases-co2-laser-mix` (not researched; terminal: Commodity gas; constrained: unknown)
          - L5 Precision alignment, optical coating and vacuum/gas-flow assembly equipment for high-power laser build `laser-amplifier-assembly-equipment` (not researched; constrained: unknown)
        - L4 Hydrogen buffer gas, vacuum vessel and pumps for the source `euv-source-hydrogen-vacuum` (not researched; terminal: Commodity gas and generic vacuum hardware; constrained: no)
        - L4 Multilayer (Mo/Si) deposition and metrology tools for collector mirrors `euv-multilayer-coating-tools` (researched; constrained: unknown)
          - L5 High-purity molybdenum and silicon sputtering targets `sputtering-targets-mo-si` (not researched; terminal: Commodity-grade high-purity metals; not researched; constrained: unknown)
        - L4 Tin droplet generator and high-purity tin `euv-tin-droplet-generator` (researched; constrained: unknown)
          - L5 Droplet nozzle capillaries and piezo actuators `droplet-nozzle-piezo` (not researched; constrained: unknown)
          - L5 Refined tin (smelting and electro-refining) `refined-tin` (not researched; terminal: Commodity metal; constrained: no)
          - L5 Vacuum distillation and zone refining equipment for tin `tin-purification-equipment` (not researched; constrained: unknown)
      - L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles `euv-mask-blanks-pellicles` (researched; constrained: yes)
        - L4 Carbon nanotube and polysilicon pellicle membranes and frames `cnt-pellicle-membranes` (researched; constrained: unknown)
          - L5 CNT membrane CVD reactors (e.g. Canatu CNT100 SEMI) `cnt-reactor-cvd` (not researched; constrained: yes)
          - L5 Carbon nanotube (CNT) aerogel films (EUV-transparent, floating-catalyst CVD) `carbon-nanotube-films` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L5 EUV pellicle transmission, durability and EUV-exposure test tools `euv-pellicle-inspection-test` (not researched; constrained: yes)
          - L5 Pellicle frames (low-outgassing alloy/Si frames) and mounting equipment `pellicle-frames-mounting` (not researched; constrained: unknown)
          - L5 Polysilicon/SiN thin-film membrane wafers and etch release processing `polysilicon-sin-membrane-wafers` (not researched; constrained: unknown)
        - L4 EUV actinic mask and blank inspection tools `actinic-blank-inspection` (researched; constrained: yes)
          - L5 Bright 13.5 nm plasma light source for inspection (e.g. Lasertec URASHIMA; Energetiq/Hamamatsu class) `euv-inspection-light-source` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
          - L5 EUV multilayer mirrors and EUV-sensitive back-thinned CCD/TDI cameras `euv-inspection-optics-detectors` (not researched; constrained: unknown)
          - L5 Ultra-high-vacuum chambers, nanometre stages and EUV-compatible mask handling `uhv-nanostage-vacuum` (not researched; constrained: unknown)
        - L4 Molybdenum, silicon, ruthenium and tantalum-based absorber target materials `mask-blank-sputter-targets-films` (not researched; terminal: Metals and targets are commodity-like inputs here; no data found.; constrained: unknown)
        - L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics `fused-silica-ule-substrates` (researched; constrained: yes)
          - L5 High-purity silicon tetrachloride and titanium tetrachloride glass precursors `silicon-tetrachloride-titanium-precursors` (not researched; constrained: unknown)
          - L5 Ultra-flat polishing and interferometry equipment for glass blanks `glass-polishing-metrology-equipment` (not researched; constrained: unknown)
      - L3 EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates `euv-optics-zeiss` (researched; constrained: yes)
        - L4 Ion beam figuring and multilayer deposition systems for mirrors `ion-beam-figuring-and-multilayer-coating-tools` (researched; constrained: unknown)
          - L5 Broad-beam ion sources, grids and RF/vacuum components `ion-sources-and-grids` (not researched; constrained: unknown)
          - L5 High-purity molybdenum, silicon and ruthenium sputter targets `mo-si-sputter-targets` (not researched; terminal: Raw material; constrained: no)
        - L4 Picometre-class interferometers and surface metrology `euv-mirror-metrology-interferometry` (researched; constrained: unknown)
          - L5 Frequency-stabilised HeNe and single-frequency lasers `stabilised-laser-sources` (not researched; constrained: unknown)
          - L5 Ion-beam figuring and magnetorheological polishing tools `ion-beam-figuring-tools` (not researched; constrained: unknown)
          - L5 Reference flats and spheres (fused silica, ULE) and computer-generated holograms `zerodur-ule-reference-flats` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L5 Vibration isolation and thermally stabilised metrology enclosures `vibration-isolation-metrology-enclosures` (not researched; constrained: unknown)
        - L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics `fused-silica-ule-substrates` (researched; constrained: yes) (seen above)
      - L3 High-purity tin for droplet generators `tin-high-purity` (not researched; terminal: Refined metal, commodity input.; constrained: unknown)
      - L3 Ion beam deposition tools for multilayer mirror coating on blanks `ion-beam-deposition-tools` (researched; constrained: yes)
        - L4 Broad-beam ion sources, grids and power supplies for IBD `ion-sources-and-ion-optics` (not researched; constrained: unknown)
        - L4 EUV actinic mask and blank inspection tools `actinic-blank-inspection` (researched; constrained: yes) (seen above)
        - L4 High-purity Mo, Si and Ru sputtering targets `high-purity-mo-si-ru-sputter-targets` (not researched; constrained: unknown)
        - L4 UHV pumps and cleanroom blank-handling robots `high-vacuum-pumps-and-robotics` (not researched; constrained: unknown)
      - L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases `electronic-specialty-gases` (researched; constrained: unknown) (seen above)
      - L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) `precision-ceramics-esc-quartz-parts` (researched; constrained: unknown) (seen above)
      - L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics `fused-silica-ule-substrates` (researched; constrained: yes) (seen above)
      - L4 Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools `vacuum-pumps-abatement` (researched; constrained: unknown) (seen above)
    - L2 Ion implantation tools `ion-implant` (researched; constrained: unknown)
      - L3 Dopant source gases (BF3, PH3, AsH3, GeF4) `dopant-gases` (not researched; constrained: unknown)
      - L3 Vacuum pumps, high-voltage power supplies, magnets `high-vacuum-pumps-power` (not researched; constrained: unknown)
      - L5 High-purity graphite hot zones `high-purity-graphite-hot-zones` (not researched; constrained: unknown) (seen above)
    - L2 Photomasks and reticles (EUV and DUV masks) and mask writing `photomasks` (researched; constrained: unknown)
      - L3 Actinic EUV mask-blank and mask inspection tools `euv-actinic-inspection` (researched; constrained: yes) (seen above)
      - L3 E-beam mask writers (multi-beam and VSB) `mask-writers` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L3 EUV mask blanks (multilayer-coated low-expansion glass) and pellicles `euv-mask-blanks-pellicles` (researched; constrained: yes) (seen above)
      - L4 Ultra-low-expansion glass and synthetic fused silica for masks and optics `fused-silica-ule-substrates` (researched; constrained: yes) (seen above)
    - L2 Wafer and mask inspection and metrology for yield `wafer-inspection-metrology` (researched; constrained: unknown) (seen above)
    - L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles) `silicon-wafers-300mm` (researched; constrained: no) (seen above)
    - L3 Deposition, etch, and capacitor-high-aspect-ratio process tools for DRAM `dram-deposition-etch-equipment` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 EUV and ArF photoresists and high-purity process chemicals `euv-photoresist-chemicals` (researched; constrained: unknown) (seen above)
    - L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases `electronic-specialty-gases` (researched; constrained: unknown) (seen above)
  - L2 Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer `tc-hybrid-bonders` (researched; constrained: yes) (seen above)
  - L2 Wafer and mask inspection and metrology for yield `wafer-inspection-metrology` (researched; constrained: unknown) (seen above)
  - L3 Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D `underfill-mold-compounds` (researched; constrained: unknown) (seen above)
  - L3 Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM `wafer-thinning-grinding-dicing` (researched; constrained: yes) (seen above)
  - L4 Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) `precision-ceramics-esc-quartz-parts` (researched; constrained: unknown) (seen above)
- L1 Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) `leading-edge-logic-fab` (researched)
  - L2 Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) `wfe-deposition-etch-cmp` (researched; constrained: unknown) (seen above)
  - L2 EUV lithography (scanners, optics, light source, mask blanks, pellicles) `euv-lithography` (researched; constrained: yes) (seen above)
  - L2 Ion implantation tools `ion-implant` (researched; constrained: unknown) (seen above)
  - L2 Photomasks and reticles (EUV and DUV masks) and mask writing `photomasks` (researched; constrained: unknown) (seen above)
  - L2 Wafer and mask inspection and metrology for yield `wafer-inspection-metrology` (researched; constrained: unknown) (seen above)
  - L3 300 mm prime silicon wafers (and polysilicon, quartz crucibles) `silicon-wafers-300mm` (researched; constrained: no) (seen above)
  - L3 CMP slurries, pads and post-CMP cleaners `cmp-consumables` (researched; constrained: unknown) (seen above)
  - L3 EUV and ArF photoresists and high-purity process chemicals `euv-photoresist-chemicals` (researched; constrained: unknown) (seen above)
  - L3 Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases `electronic-specialty-gases` (researched; constrained: unknown) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| Camtek Ltd. (new to the engine) | Nasdaq / TASE:CAMT | unknown (-) | strong | wafer-inspection-metrology, hbm-stacking, cowos-advanced-packaging | Camtek makes optical inspection and 3D metrology machines. They check bumps, TSVs, voids and wiring on wafers for advanced packaging and HBM stacks. A single bad die in a 12-16 layer HBM stack scraps the whole stack, so memory makers and OSATs must inspect every wafer. That is what ties inspection t | Market cap needs a dated primary figure; Share of revenue that is HBM or advanced packaging (company says about 50% supports AI); Is the $260M a firm order?; Competition from Onto (Dragonfly) at the s |
| GlobalFoundries | Nasdaq:GFS | unknown (-) | strong | silicon-interposer, cowos-advanced-packaging | TSMC is outsourcing silicon interposers (the passive wiring wafer under the GPU and HBM) because its own capacity is tight. GlobalFoundries states in its 3Q26 6-K that in October 2026 it entered a multi-year, [withheld] manufacturing agreement with TSMC to set up the first US source of interposers f | Market cap; Is [withheld] total or annual?; Capex GF must fund and customer prepayments; Interposer yield and qualification time |
| Onto Innovation (new to the engine) | NYSE:ONTO | unknown (-) | strong | wafer-inspection-metrology, hbm-stacking, cowos-advanced-packaging | Onto makes 2D inspection and 3D bump and TSV metrology tools (Dragonfly) plus lithography and process-control tools. They are used when memory and packaging plants add HBM and 2.5D capacity. In its Feb 2026 release Onto states it closed a volume purchase agreement estimated at over [withheld] with a lead | Market cap needs a dated primary source; Is the agreement binding on volume?; Customer identity (SK hynix, Micron, Samsung); Revenue timing by quarter |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | strong | euv-mask-blanks-pellicles, euv-lithography, wafer-thinning-grinding-dicing | Veeco makes ion beam deposition (IBD) machines. They lay down the roughly 40 pairs of molybdenum and silicon layers that make an EUV mask blank reflect 13.5 nm light. The blank is the glass plate each EUV mask is made from, and Hoya and AGC make nearly all of them (about 93% by one report, unverifie | Revenue share of EUV blank IBD vs total; Market cap; Is Veeco the sole IBD supplier to Hoya and AGC?; Order lead times |
| Veeco Instruments (pending merger with Axcelis) | Nasdaq:VECO | unknown (-) | strong | ion-beam-deposition-tools, ion-beam-figuring-and-multilayer-coating-tools | Veeco's 10-K (2026-02-25) says its Ion Beam Deposition technology deposits the multilayer reflective coating on EUV mask blanks; it is the near-sole merchant IBD supplier. It is already on the shortlist, so listed only as chain evidence, not as a new candidate. | Skip: already shortlisted |
| ACM Research (new to the engine) | Nasdaq:ACMR | unknown (-) | moderate | wafer-thinning-grinding-dicing, tsv-etch-plating-tools, silicon-interposer | ACM makes single-wafer clean and plating tools, including the Ultra ECP 3d for TSV copper fill and Ultra SFP for advanced packaging. TSV fill is needed for both HBM DRAM dies and silicon interposers. It is a mid-cap with most operations in China, so export controls are a major swing factor, and TSV  | TSV and packaging revenue share; Export-control exposure; Market cap; FY2025 10-K confirmation |
| Aehr Test Systems | Nasdaq:AEHR | unknown (-) | moderate | accelerator-final-test | Aehr makes burn-in and parallel test systems (FOX-XP, FOX-NP, Sonoma, Tahoe). Burn-in runs chips hot for hours to weed out early failures. Large hot AI packages need longer burn-in, so more testers per unit shipped. Aehr is a very small company, so a few accelerator or HBM wins could swing earnings, | Named AI customers and share of revenue; Competition from Advantest and Teradyne system-level test; Market cap |
| Amkor Technology | Nasdaq:AMKR | unknown (-) | moderate | cowos-advanced-packaging, accelerator-final-test, silicon-interposer | Amkor is the main US-listed outsourced packager and tester. Its 10-K says its advanced packages may use TSV and silicon interposers to combine HBM and GPUs, and its 10-Q says it offers wafer probe, back-grind, burn-in, system-level and final test. TSMC CoWoS capacity is the bottleneck (reported 10-2 | Nvidia/AMD volumes at Amkor; Market cap; Advanced packaging revenue share; Capex funding |
| Amtech Systems (new to the engine) | Nasdaq:ASYS | unknown (-) | moderate | bonder-formic-plasma-modules | Amtech's 10-K filed 2026-12-09 says its new reflow process uses targeted formic acid zones to remove oxides for fluxless soldering, meeting needs for finer interconnects, thinner substrates and higher reliability. Fluxless oxide removal is needed in thermo-compression bonding of HBM stacks. Small co | Any HBM or CoWoS customer named?; Revenue size of the formic product; Market cap |
| Enpro Inc (Technetics Semi) (new to the engine) | NYSE:NPO | unknown (-) | moderate | precision-ceramics-esc-quartz-parts, bonder-heater-head-ceramics | Enpro's 10-K (2026-02-19) states Technetics Semi makes front-end wafer processing sub-systems and new and refurbished electrostatic chuck pedestals, the ceramic plates that hold wafers in etch and deposition tools. Japanese rivals (NGK, Toto, Sumitomo Osaka Cement, Kyocera, Niterra) are all expandin | Semi segment share of revenue; Refurbished versus new mix; Market cap |
| FormFactor | Nasdaq:FORM | unknown (-) | moderate | accelerator-final-test, hbm-stacking | FormFactor makes probe cards, the many-pin contacts that touch each chip on a wafer during test, including contacts for micro-bumps and TSVs. Its 10-Q (Sept 2026) names SK hynix as a customer of at least 10% of revenue, which ties earnings to HBM test. Earnings change if HBM generations raise probe- | DRAM and HBM share of revenue; Market cap; Competitive position vs Technoprobe |
| Kulicke & Soffa Industries | Nasdaq:KLIC | unknown (-) | moderate | tc-hybrid-bonders, hbm-stacking, cowos-advanced-packaging | K&S makes die-attach and thermocompression bonders (its Advanced Solutions segment). TC bonders press and heat chips together; they set how many HBM stacks and 2.5D packages a plant can make. Reported leaders are Hanmi (about 71% of HBM TC revenue, press), ASMPT and Besi, so K&S is a challenger, not | Advanced Solutions share of revenue; Any named HBM or CoWoS customer; Market cap |
| Lasertec Corporation | TSE:6920 | unknown (-) | moderate | euv-actinic-inspection, actinic-blank-inspection | Lasertec makes the only commercial actinic tools, which inspect EUV masks and blanks using EUV light itself so they see defects that matter to the printed chip. Near-monopoly with long qualification and no substitute. Caveat: backlog reported declining and the mask-shop buying phase looks exhausted, | Read TSE results for order backlog trend; Market cap; High-NA inspection demand; Gigaphoton or Chinese actinic entrants |
| Micronics Japan (MJC) (new to the engine) | TSE:6871 | unknown (-) | moderate | accelerator-final-test, hbm-stack-test-burn-in | MJC makes probe cards, the thousands-of-pins needle boards that touch each chip on a wafer so it can be electrically tested before packaging. Memory makers must test every DRAM die before it goes into an HBM stack, because one bad die scraps the whole stack. MJC is a leader in memory probe cards and | Primary TSE kessan tanshin not read; Market cap; Share of HBM versus conventional DRAM; Q3 pull-forward: Q4 profit lower |
| Photronics Inc (new to the engine) | Nasdaq:PLAB | unknown (-) | moderate | photomasks | Photronics is the largest independent maker of photomasks, the quartz stencils used to print every chip layer, and photomasks are essentially all its revenue (about USD 871M per an earlier-pass investor presentation). Its 10-K (filed 2025-12-17) discusses EUV photomasks. Merchant mask makers are few | How much revenue is high-end (28 nm and below); EUV mask volume; Market cap |
| SCHMID Group N.V. (new to the engine) | Nasdaq Global Select:SHMD | unknown (-) | moderate | fc-bga-substrate-equipment, abf-substrates | SCHMID makes wet-process and plating lines for IC substrates and PCBs. The ABF substrates under AI accelerators need 10-20+ layers and many sets of these tools. Reporting (one Korean outlet via TrendForce) says substrate equipment lead times rose from about 6 to about 30 months. Substrate makers (Un | Revenue mix: IC substrate vs PCB vs solar; Backlog and customers; Market cap and share count; Whether the 30-month claim applies to its tools |
| Towa Corporation (new to the engine) | TSE:6315 | unknown (-) | moderate | film-coating-lamination-equipment | Towa makes compression molding presses that encapsulate HBM and advanced packages in resin, reported to hold about two-thirds of molding (press snippet). Molding is its core business (FY2025 revenue JPY 54.36B), record orders and raised guidance were reported. Concentrated, mid-size, core exposure. | Verify share in company material; Order backlog; Market cap |
| Japan Electronic Materials (JEM) (new to the engine) | TSE:6855 | unknown (-) | weak | hbm-stack-test-burn-in | JEM makes vertical probe cards, the other Japanese merchant probe card supplier alongside MJC, and sells to DRAM and logic makers. A small company in a concentrated niche where each customer qualifies the supplier, so an HBM test build-out can move its earnings. Evidence in this pass is thin: a prio | Read JEM filing for DRAM and HBM exposure; Share of sales to AI-related customers; Market cap |
| Sumitomo Osaka Cement (new to the engine) | TSE:5232 | unknown (-) | weak | precision-ceramics-esc-quartz-parts | A cement maker whose electrostatic chuck business is reported to be doubling output with a new plant. ESC is a high-margin, material share of profit for a mid-size company. | Primary release for the plant; ESC share of profit; Market cap |
| Technoprobe S.p.A. (new to the engine) | Euronext Milan:TPRO | unknown (-) | weak | accelerator-final-test, hbm-stack-test-burn-in | One of the largest probe card makers, dominant in cards for GPUs, ASICs and SoCs, so it sits at the wafer-sort step of the accelerator itself, and is entering DRAM. Not an SEC filer, so evidence here is the earlier-pass finding only. | Read Borsa Italiana annual report for AI accelerator share; Market cap; Exposure to a single large customer |
| Toto Ltd (Toto Advanced Ceramics) (new to the engine) | TSE:5332 | unknown (-) | weak | precision-ceramics-esc-quartz-parts | Best known for toilets, Toto's electrostatic chuck unit is reported to out-earn its bathroom business, with a roughly 20% capacity expansion on AI and NAND demand. Material share of profit with few ESC makers worldwide and long tool qualification. | Confirm in Toto results or release; ESC share of operating profit; Market cap |

### Private makers to watch

- Carl Zeiss SMT (Carl Zeiss Foundation (ASML holds a reported 24.9% stake in the Zeiss SMT holding, from memory)): Sole supplier of EUV optics; ASML 20-F says its output is limited by Zeiss capacity. Probably the tightest single point in the whole chain.
- TRUMPF (EUV CO2 drive laser) (Family-owned): Reported only outside supplier of the EUV laser; a likely link to the jet-engine chain.
- Ajinomoto Fine-Techno (ABF film) (Ajinomoto Co (listed), noted here as the key near-monopoly product): Roughly [withheld] of ABF film (press), reported rationing and price rises.
- EV Group (Private, Austria): Leader in temporary bonding and hybrid bonding tools for HBM.
- JSR / Inpria (Japan Investment Corporation): Taken private in 2024; EUV resist maker, reported lead times of about 4 months.
- Sibelco and The Quartz Corp (Private): Spruce Pine high-purity quartz, the sand behind crucibles; shut down by Hurricane Helene in 2024.
- Shinko Electric (JIC (take-private reported)): High-end ABF substrate maker.
- CXMT (Private, China): Early-stage HBM entrant.
- IMS Nanofabrication and NuFlare (Intel/Bain; Toshiba group): Only multi-beam mask writers.
- Silicon Box (Private): Alternative panel-level interposer and packaging capacity.
- TRUMPF (CO2 drive laser): Sole outside supplier of the EUV drive laser to ASML; private, no listed pure play.
- Zeiss SMT (collector mirror and optics): Single believed supplier of EUV collector and optics, capacity-limits EUV output; owned by a foundation.
- Hemlock Semiconductor (Corning (majority)): Major polysilicon source; exposure only through Corning.

### Rejected

- Shinkawa / Yamaha Motor: Verifier dropped: no source shows an HBM bonder product; a small part of a large group.
- Nagase ChemteX: Verifier dropped: no source for HBM underfill.
- Chang Wah Electromaterials: Verifier dropped: conventional mold compound, not HBM-grade underfill.
- Okamoto Machine Tool: Verifier dropped: minor role, no HBM source.
- Gigaphoton: Verifier dropped: research only, not in commercial EUV scanners.
- Canon / Nikon: Verifier dropped: not EUV makers.
- Photronics: Verifier dropped: photomask user of blanks, not a maker of the node's product.
- Coherent (EUV light source): Verifier dropped: keyword hit only; EUV drive laser is TRUMPF.
- Via Mechanics: Verifier dropped: acquired by Amada in 2025, ticker invalid.
- Graphene & Solar Technologies (GSTX): Verifier dropped: pilot-stage microcap, not a supplier.
- Hoya, AGC, Lasertec, Nittobo, Ajinomoto, Disco, Hanmi, ASMPT, Besi, TOK: Real chokepoint players but non-SEC filers; I found no primary source here (verifier keep_flagged or unverified) and market caps are unknown. Worth a follow-up with TSE/KRX/Euronext filings; not recommended for full evaluation on this evidence.
- ASML, KLA, Applied Materials, Micron, TSMC, SK hynix, Samsung: Large caps; the products are a small share or already well known, and they do not meet the small/mid-cap preference.
- Ferroglobe, Jiangsu Pacific Quartz: Crucible-grade quartz not shown; Ferroglobe's quarries mainly feed its own silicon metal, and Pacific Quartz's solar crucible market is in oversupply.
- Veeco Instruments: Already on the engine's earlier shortlist for this chain.
- Camtek / Onto Innovation / ACM Research / FormFactor / Aehr / K&S: Already on the earlier shortlist.
- Applied Materials, Lam, Tokyo Electron, KLA, TSMC, Samsung, SK hynix, Micron, Linde, Air Liquide, Siemens, Corning, Shin-Etsu: Large caps where the part is immaterial to the company.
- Daqo New Energy: Verifier refuted: solar-grade only, 20-F states no semiconductor-grade experience.
- Tungray Technologies: Micro-cap making linear motors; not shown to supply bonders or any chain part.
- Hwatsing, Anji, Dinglong, Naura and other Chinese names: Hybrid-bond or HBM relevance not confirmed; evidence unverified in this pass.
- Servo makers (Yaskawa, Fanuc, Omron etc.): Servo is a small share of revenue for these diversified groups and no part-specific evidence was gathered.
- Rockwell, Allient, Novanta, Moog, Regal Rexnord: Industrial motion makers; no evidence they supply this chain's constrained servo, so reject for lack of linkage.
- Admatechs, Denka, Tokuyama and silica filler makers: Admatechs unlisted here (parent big); others large diversified. Filler claims unverified.

### Chain findings

- The hard bottleneck is at the materials and optics layer, not the chip equipment. Single-source items: Zeiss EUV optics (ASML 20-F, verified), ABF film (Ajinomoto, about 90-95%, press) and T-glass cloth (Nittobo, about 90%, press). Most of these are private or Japanese filers, so little of it is investable via SEC-visible companies.
- CoWoS packaging is a gap of roughly 10-20% by press estimates, but TSMC is already spreading the work: interposers go to GlobalFoundries ($2B, verified from GF's side), VIS and UMC, and back-end work to OSATs. The squeeze is moving to chip-on-wafer bonders, ABF substrates and memory.
- ABF substrate equipment lead times reportedly rose from about 6 to about 30 months (one Korean outlet via TrendForce, hypothesis). If true, any substrate capex ordered now will not yield output before 2028, and the cause is reportedly a Japanese motor and controller shortage.
- HBM inspection is where primary evidence of firm orders exists: Onto's $240M+ HBM volume agreement is in an 8-K (verified); Camtek's $260M+ claim is press only. Both show memory makers pre-buying tools through 2027.
- Silicon wafers are not a bottleneck on price: SUMCO said it cannot fill volume but pricing is LTA-fixed and weak, so the constraint shows in volume, not margins. Do not treat the five-company wafer oligopoly as a price-power node.
- Bonder supply is fragmenting (Hanmi, ASMPT, Hanwha, SEMES, Besi, K&S) and dual sourcing is pressure on Hanmi's roughly 71% share (press). Applied Materials is increasing its stake in Besi to about 20% (verified in Applied's release).
- Likely cross-chain links: EUV and the silicon wafer chain share fused silica and quartz suppliers (Corning, Heraeus, Shin-Etsu Quartz) with optical and turbine chains; CoWoS capacity competes with co-packaged optics for the same TSMC, ASE and Amkor lines (verified for those makers); platinum-rhodium bushings for glass cloth link to the gas-turbine platinum node; TRUMPF and Coherent lasers and vacuum pumps (Edwards, Ebara) are shared with the jet-engine and other chains (to check once the jet-engine index is ready).
- Gaps: market caps are mostly unknown (no web search used), and Asian chokepoint makers (Nittobo, Ajinomoto, Hoya, AGC, Disco, Hanmi) need exchange filings that SEC tools cannot reach. Several 10-K quotes (ACM FY2024, Lam) are stale or unreadable.
- Memory testing is the clearest constrained layer found: Micronics Japan's FY2026 guidance was raised to sales JPY 110B and operating profit JPY 36.1B on HBM memory probe card demand (press, not primary).
- EUV mask-blank coating (Veeco) and actinic inspection (Lasertec) are single-source niches, but inspection is not short now: Lasertec's backlog is reportedly declining.
- Electrostatic chucks look tight: Toto, NGK, Sumitomo Osaka Cement and others are expanding at once, though no lead-time or allocation statement was found.
- The Japanese servo and motor shortage lengthens substrate-equipment lead times to about 30 months, a hidden brake on ABF substrate capacity.
- NF3 is the opposite of tight: Mitsui Chemicals' subsidiary exits NF3 in March 2026, signalling oversupply, while WF6 is pressured by Chinese tungsten export controls.
- Amtech's formic-acid fluxless process is new and unproven in HBM; hybrid-bond prep is dominated by large caps already known to the engine.
- This pass was limited: SEC full-text search covers few foreign filers, only one web search was used, and market caps could not be sourced, so most candidates rest on press or prior-pass claims.

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| Unimicron Technology Corp. | United Microelectronics Corp (UMC) | 2025-12-17 | capital injection | up to NT$700M | Board approved up to NT$700M on 2025-12-17; UMC is not an accelerator customer, so the purpose is unverified | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Besi | Applied Materials (equipment partner) | 2026-11-12 | equity stake raised from about 9% to about 20% via accelerated share purchase |  | Pending antitrust review; no board seat sought (per trade press) | https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm |
| IMS Nanofabrication | TSMC | 2025-02-27 | Convertible preferred stock | US$432.8 million carrying value (fair value through profit or loss) |  | https://www.sec.gov/Archives/edgar/data/1046179/000104617925000019/tsmc2024q4consolidatedfina.htm |

## Dropped by verifiers (86)

- Shinkawa / Yamaha Motor (Robotics) (tc-hybrid-bonders): Cited source is a Hanmi page on Komachine with no Shinkawa evidence; the entry itself says no direct evidence was read. Drop until a primary source shows an HBM TCB product.
- Nagase & Co (Nagase ChemteX) (underfill-mold-compounds): Entry admits no source; cited report does not confirm. Drop until a primary source found.
- Chang Wah Electromaterials (CWE) (underfill-mold-compounds): Epoxy mold compound for conventional packaging, not HBM stacking underfill; listing unknown; Digitimes snippet only. Wrong product grade for this node.
- Okamoto Machine Tool Works (wafer-thinning-grinding-dicing): Own entry calls role minor and from knowledge only; no HBM source. Drop.
- Via Mechanics (fc-bga-substrate-equipment): Replace with Amada (TSE:6113) as listed parent if retained as a laser-drilling maker.
- Gigaphoton Inc. (Komatsu subsidiary) (euv-lithography): Prior agent itself says it is not a commercial EUV supplier and cited an ASML filing that does not mention it. Not a maker of this product; DUV excimer lasers belong in another node.
- Gigaphoton (Komatsu subsidiary) (euv-light-source): R&D only, not in commercial scanners; fails 'makes today'.
- Canon Inc. / Nikon Corp. (euv-lithography): Entry itself says they are not EUV makers. Remove from EUV maker lists; Canon nanoimprint and Nikon DUV belong in a separate alternatives/DUV node. Canon files 20-F? (Canon files with SEC Form 20-F hi
- Veeco Instruments (euv-optics-zeiss): Entry says itself it is not Zeiss optics; nothing ties Veeco to Zeiss mirrors. Keep Veeco only on the mask-blank node.
- Photronics Inc. (euv-lithography): Photomask maker, downstream user of blanks; not a maker of this node's products. Move to photomasks node.
- Carl Zeiss SMT (collector mirror, believed) (euv-light-source): Not a public maker; no source found; belongs in the optics node as private supplier, hypothesis only.
- Coherent Corp. (euv-light-source): Match was only a zinc selenide keyword hit; EUV supply (the CO2 drive laser is reported to come from Trumpf, private) not stated. Drop from EUV chain.
- ASML Holding (euv-mask-blanks-pellicles): Listing ok but entry is about pellicles, where ASML is only a technology licensor and no source says it still makes them; the evidence cited (imec-Mitsui) does not support it. ASML belongs on scanner 
- Nikon Corp. (inspection-optical-subsystems): No source ties Nikon to inspection optical subsystems. Drop for this node unless a Nikon filing or product page is found.
- Graphene & Solar Technologies (GSTX) / Ausquartz (hpq-quartz-crucibles): A pilot facility and microcap with ambitions, not a commercial supplier into crucibles or wafers. Its own 10-K describes 'ambitions' for polysilicon and wafers. Drop. The $112,160 is non-affiliate sto
- Gigaphoton Inc. (with Mitsubishi Electric, CO2 driver) (euv-co2-drive-laser): R&D only, no scanner shipments; not a supplier to the chain. Komatsu is not a driver-laser maker.
- KLA Corporation (euv-actinic-inspection): No actinic tool found; drop from actinic node.
- Kulicke & Soffa (hybrid-bond-prep-cmp-plasma): Bonder belongs to the bonder node, not prep/CMP/plasma.
- Oxford Instruments (IonFab IBD) (ion-beam-deposition-tools): No evidence of EUV blank IBD; drop.
- KLA Corporation (actinic-blank-inspection): No confirmed actinic tool.
- Hitachi High-Tech / ASML HMI (e-beam mask and wafer inspection) (actinic-blank-inspection): Not actinic; no listing field. Drop from this node.
- Mitsubishi Electric Corporation (euv-co2-drive-laser): Not a supplier to production EUV.
- Gigaphoton Inc. (euv-collector-mirror): Not a collector maker; no evidence.
- Nabtesco (japanese-servo-motors-controllers): Precision reduction gears, not servo motors or controllers; self-described adjacent.
- Marketech International (帆宣) (wet-process-grinding-equipment): Fab facility systems integrator, not a tool maker; record itself says unconfirmed.
- SUSS MicroTec SE (mature-node-litho-steppers): Mask aligners and coaters are a different product from steppers, by the listing's own description. Already known to engine under other nodes.
- Ushio / Orbotech (KLA) / Adtec (direct imaging) (mature-node-litho-steppers): Bundled entry with no single listing; the entry itself says these are substitutes, not stepper makers. Re-submit individually if a source shows a packaging stepper.
- Westlake Corp (Westlake Epoxy) (abf-epoxy-resin-hardener): The 10-K passage concerns commodity base epoxy volumes and prices; nothing shows ABF-grade or electronic-grade supply. Different grade.
- Daosheng Tianhe (abf-epoxy-resin-hardener): No listing confirmed; not a public company on current evidence.
- Nippon Shokubai (abf-spherical-silica-filler): Seahostar is monodisperse specialty silica; no evidence for substrate-filler grade, and the cited source is a market-report page.
- AGC Si-Tech (subsidiary of AGC Inc.) (abf-spherical-silica-filler): Product is cosmetics/general fillers; capacity article is about Resifa Solesphere, not semiconductor filler.
- LightPath Technologies (co2-laser-optics-diamond-znse): Makes small IR lenses by diamond turning, not high-power CO2 laser optics, diamond windows or EUV-grade parts. Different grade.
- S&S Tech (fused-silica-ule-substrates): refuted
- Iwasaki Electric / Eye Graphics (laser-sources-scanners-uv-light): Ticker and entity unclear; resolve before keeping.
- NuFlare Technology (ebeam-multibeam-aperture-micro-optics): unverified
- Fujian Yuanli (Yuanli Co.) (spherical-silica-filler): Only a reported, unverified acquisition target; not shown to make spherical silica today.
- Iwatani Corporation (uv-grade-fused-silica-caf2): Announced synthetic fluorite raw material in 2014 only; not a blank or optical-grade maker, and a 2014 aspiration.
- Jiangsu Pacific Quartz Co. (spherical-silica-filler): High-purity quartz sand feedstock supplier; not shown to make spherical filler.
- Renishaw plc (air-bearing-stages-motion): Makes encoders, a component for stages, not air-bearing stages or bearings.
- Beijing U-Precision Tech (Hwatsing Precision) (air-bearing-stages-motion): Wrong or conflated company; no source opened; listing and ticker unverified.
- LightPath Technologies (bonder-vision-optics): Only a generic optics-maker claim; no link to bonder vision; mostly infrared lenses.
- 3M (cmp-consumables): Not a confirmed maker of CMP pads or slurries; conditioner discs are a different consumable.
- Soulbrain Co (deposition-precursors-targets): unverified
- Tanaka Holdings (Tanaka Kikinzoku) (deposition-precursors-targets): Ticker collision with Fujimi; treat Tanaka as private unless a listing is found.
- Kolon Industries (rdl-dielectrics-polyimide): Different grade; drop for this node.
- Nordson Corporation (abf-coating-lamination-equipment): Slot-die dies are a component, not an ABF coating or lamination line; unproven.
- Amtech Systems (crystal-growth-wafering-equipment): Fab-side CMP/consumables, not crystal growth or wafer-making tools; wrong node.
- Kokusai Electric (crystal-growth-wafering-equipment): Kokusai makes batch ALD/CVD/diffusion furnaces for fabs, not crystal growth or wafering; wrong node unless epi is evidenced.
- Atul Ltd (electronic-epoxy-resins-hardeners): Commodity grade, not semiconductor encapsulation grade.
- Hokko Chemical Industry (electronic-epoxy-resins-hardeners): Catalyst maker, not epoxy resin or hardener. Different part; move to a curing-catalyst node.
- Nippon Chemical Industrial (electronic-epoxy-resins-hardeners): Catalyst maker, not resin or hardener. Different part.
- Ebara Corporation (crystal-growth-wafering-equipment): CMP is a fab tool; the entry itself says wafer-maker use is limited.
- Keysight Technologies (euv-mirror-metrology-interferometry): SEC full-text search for 'laser interferometer' maker cues in 10-Ks (2024-06 onward) returned 0 hits; the original evidence was an EDGAR browse link, not a document. Even if sold, it is position/displ
- Renishaw plc (euv-mirror-metrology-interferometry): Listing LSE:RSW is right, but XL-80 is a position/calibration interferometer, not a surface-figure tool; no primary source read.
- Canon / Nikon (in-house sputtering tools) (euv-multilayer-coating-tools): No listing given, own-use tools only (not a merchant supplier), patent not opened. Nikon (TSE:7731) and Canon (TSE:7751) are listed parents but no merchant product shown.
- Mitsubishi Materials Corp (euv-tin-droplet-generator): Evidence patent does not name the company; EUV qualification unconfirmed; tin refining is not the droplet generator.
- Yunnan Tin Co Ltd (euv-tin-droplet-generator): Pure speculation; cited patent gives purity context only. Refined tin producer, not a generator maker.
- Apic Yamada Corporation (film-coating-lamination-equipment): Molding/trim-form equipment, not film coating or lamination; company site not read.
- Chugai Ro (film-coating-lamination-equipment): Industrial furnaces/dryers; not a coating or lamination tool maker for this node.
- Tazmo (film-coating-lamination-equipment): Coater/developer and dispensing for panels/wafers; no film lamination evidence.
- Hosokawa Micron (film-coating-lamination-equipment): Powder processing, not film coating/lamination equipment.
- IPG Photonics (laser-debond-sources): Evidence URL is Novanta's 10-K, not IPG's; no debond-laser evidence found; SEC search for laser lift-off returned only Coherent.
- BE Semiconductor Industries (Fico molding unit) (film-coating-lamination-equipment): Molding/encapsulation is a different product from film coating/lamination; hybrid bonders also differ. Listing right.
- ASMPT (film-coating-lamination-equipment): Evidence was 'assumed, not verified'; molding and bonders are a different product.
- Nordson (film-coating-lamination-equipment): Nordson 10-K confirms dispensing and polymer processing businesses, but precision dispensing is not film coating/lamination; different product.
- Hamamatsu Photonics (laser-debond-sources): Evidence is a one-word hypothesis; no debond laser shown.
- Disco Corporation (laser-debond-sources): Its own search found laser saw volumes only, no debond laser; Disco builds equipment with in-house spindles, it is a tool maker not a debond-laser source supplier.
- Meltex Inc. (plating-chemistry-desmear): No source; cited Atotech page is irrelevant. Own knowledge says its focus is general metal-finishing/PCB-etch chemistry, not substrate desmear. Drop until a primary source appears.
- Porvair plc (resist-purification-filtration): Only a report mention; Porvair Filtration is mainly metals/aerospace/industrial. No evidence of photoresist-grade filtration. Drop pending primary source.
- 3M / Solventum (purification and filtration) (resist-purification-filtration): Business was divested; Solventum is no longer a maker. Also Thermo Fisher (TMO) is the candidate owner if the business made photoresist filters, which is doubtful (it was mainly bioprocess/food filtra
- Kanto Chemical (semi-grade-acids-solvents-wet-chem): Makes electronic chemicals, but not a public company per my knowledge; remove from public list unless a listing is found.
- Precision Optics Corporation (uv-optical-coatings): Different grade and market.
- Zhejiang Crystal-Optech Co Ltd (uv-optical-coatings): Different grade; no support for UV lithography.
- Viavi Solutions (uv-optical-coatings): Different grade.
- LightPath Technologies (uv-optical-coatings): Different grade.
- CECO Environmental (vacuum-pumps-abatement): Not fab-tool vacuum/process-gas abatement; different product.
- Toyo Tanso Co., Ltd. (arc-fusion-crucible-furnaces): Not a furnace maker; supplier of graphite parts at best.
- Tokai Carbon Co., Ltd. (arc-fusion-crucible-furnaces): Graphite supplier, not furnace maker.
- SGL Carbon SE (arc-fusion-crucible-furnaces): Graphite supplier, not furnace maker.
- Graphite India Ltd (arc-fusion-crucible-furnaces): refuted
- Entegris (tsv-plating-chemistry): No evidence it makes TSV plating chemistry.
- Binder+Co AG (hpq-processing-equipment): SEC search returned zero hits. Cited evidence is knowledge only. Not shown to make HPQ equipment and listing not confirmed. Drop until a primary source is found.
- Entegris (euv-photoresist-chemicals): Reclassify under high-purity process chemicals, filtration and dispense, not resist chemistry. Note: as a CMC Materials parent it also makes CMP slurries. Confirmation 2026-12-11: makes Photoresist fi
- Amkor Technology (silicon-interposer): Better placed as consumer/assembler of interposers, not a maker. Confirmation 2026-12-11: makes 2.5D / HDFO advanced packaging and assembly using interposers, plus fine-line RDL interposer and molded 
- Intel (Foveros / EMIB) (silicon-interposer): Different product (bridge) than the node; relabel or drop from silicon-interposer. Confirmation 2026-12-11: makes EMIB silicon bridges and Foveros 3D stacking, mostly captive, not this part; listed un
- Ferroglobe PLC (spruce-pine-hpq-ore): Confirmation 2026-12-11: The 20-F says it owns quartz quarries as captive input for its silicon metal and ferroalloys. Its high purity silicon efforts target batteries and fillers. Nothing shows Spruc

