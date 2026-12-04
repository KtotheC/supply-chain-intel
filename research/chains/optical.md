# Optical interconnect for AI data centers (pluggable transceivers, co-packaged optics, optical circuit switches) down to compound semiconductor materials and their equipment

Chain file `sectors/datacenter/chains/optical.json`, updated 2026-12-04. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

## Level 0: end demand

| Metric | Value | Period | Source |
|---|---|---|---|
| Big-4 hyperscaler capex (Google, Amazon, Microsoft, Meta) | about $725B in 2026, up 77% from $410B in 2025 | CY2026 guidance as of Q1 2026 earnings | news | https://finance.yahoo.com/markets/article/magnificent-7-earnings-rush-reveals-ai-spending-surge-with-hyperscaler-capex-set-to-reach-725-billion-in-2026-224901707.html | FT compilation: four companies plan $725bn capex in 2026, +77% vs $410bn |
| AI optical transceiver market value | $16.5B (2025) to $26B (2026) | 2025-2026 | industry_report | https://www.trendforce.com/presscenter/news/20260420-13017.html | TrendForce: AI optical transceiver market from $16.5bn in 2025 to $26bn in 2026; component shortages are the main bottleneck to capacity expansion |
| Ethernet optical transceiver sales growth | +120% in 2026, +76% in 2027, slowing to 20% by 2031 | 2026-2031 (LightCounting 'Soft Landing' scenario) | industry_report | https://www.lightwaveonline.com/home/news/55410716/ethernet-optical-transceiver-set-to-grow-120-in-2026 | LightCounting forecasts 120% growth for 2026, 76% for 2027 and 20% by 2031 |
| Transceiver demand vs supply gap | demand about 30% above supply | April 2026 | news | https://www.tomshardware.com/tech-industry/semiconductors/lumentum-ceo-says-the-indium-phosphide-shortage-will-become-worse-than-memory | LightCounting April 2026: demand ~30% above supply, easing by end of 2026; Lumentum CEO: EML and pump-laser gap >30% |
| 800G-and-above transceiver units | about 150 million units | 2026 and 2027 (wording ambiguous; may be cumulative) | industry_report | https://www.yolegroup.com/strategy-insights/opinion-optical-transceivers-at-the-chokepoint-of-ai-growth-and-supply-chain-constraints/ | Yole expects ~150M 800G-and-above transceivers in 2026 and 2027; lasers are a significant upstream bottleneck |
| 1.6T module units | >10 million units in 2026; 800G shipments more than double | 2026 | industry_report | https://www.lightwaveonline.com/home/article/55387778/cignal-ai-says-hyperscaler-investment-is-radically-reshaping-the-optical-components-market?es_id=5a3cfd2411 | Cignal AI: 1.6TbE module market on track to surpass 10M units in 2026 |
| Optical transceivers per GPU (scale-out plus front-end, no spares) | ~4 per GPU (GB300, all 800G); ~5 per GPU (Vera Rubin, 800G NIC side with 1.6T switch side); roughly double that if Rubin uses all-800G pluggables | 2026-2027 platforms (modeled) | company_site | https://www.naddod.com/ai-insights/vera-rubin-vs-gb300-how-does-the-architecture-upgrade-change-demand-for-switches-and-optical-transceivers | NADDOD model: Rubin has 2x ConnectX-9 per GPU (1.6 Tb/s), so transceivers per GPU go from ~4 to ~5 |
| 1.6T DSP supply gap | 2026 demand >20M against 16-17M shipped (gap 3-4M); 2027 gap >20M; 1.6T DSP LTA price $120-150 | 2026-2027 | web_snippet | https://hao.cnyes.com/post/269604 | Nomura expert call (Sept 22, 2026) as reported by cnyes: 1.6T supply is the main bottleneck, with the gap lasting at least to 2H27 because of TSMC 3nm |
| EML plus CW-DFB laser capacity | about 50.7M units per month in 2026, roughly double 2025 | 2026 | industry_report | https://www.trendforce.com/presscenter/news/20260603-13077.html | TrendForce: combined monthly EML and CW-DFB LD capacity reaches ~50.7M units in 2026. Top-3 EML vendors (Lumentum, Broadcom, Mitsubishi Electric) hold 72%; top CW-DFB vendors hold ~74% |
| InP substrate demand vs effective capacity (China industry estimates) | 2.6-3.0M wafers/yr demand in 2026 vs ~0.75M effective capacity; lead times 24-40 weeks | 2026 | web_snippet | https://www.huxiu.com/article/4883468.html | Chinese industry reports: global InP demand 2.6-3.0M wafers/yr against ~750k effective capacity; customers wait 24-40 weeks |
| Nvidia strategic optics investments | $2B each in Lumentum and Coherent ($4B total), with multibillion-dollar purchase commitments and capacity access rights | announced 2026-03-02 | company_release | https://nvidianews.nvidia.com/news/nvidia-announces-strategic-partnership-with-lumentum-to-develop-state-of-the-art-optics-technology | NVIDIA strategic partnership with Lumentum: investment plus multibillion purchase commitment and future capacity access rights for advanced laser components |
| Lumentum revenue and OCS revenue | FQ1'27 revenue $1.26B (+137% y/y); OCS revenue >$108.0M in the quarter; FQ2'27 guidance $1.575-1.625B | quarter ended 2026-09-26 | sec_filing | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm | 'continued the ramp of optical circuit switch shipments, which contributed more than $108.0 million of revenue during the three months ended September 26, 2026' |
| AXT InP substrate revenue | Q3 2026 InP revenue ~$54.3M vs $13.1M a year earlier; total revenue $73.4M; GAAP gross margin 56.0% | Q3 2026 | trade_press | https://semiconductor-today.com/news_items/2026/nov/axt-161126.shtml | InP revenue $54.3m, more than four times the $13.1m of a year earlier and +77% q/q, driven by optical connectivity for AI data centers |
| MOCVD order intake (Aixtron) | Q3 2026 orders EUR274.9M (+122% y/y), ~68% optoelectronics; equipment backlog EUR549.4M; FY2026 revenue guidance ~EUR560M | Q3 2026 | trade_press | https://www.semiconductor-today.com/news_items/2026/nov/aixtron-111126.shtml | Demand for InP-based optical components continues to exceed expectations; backlog gives visibility into 2027 |
| Silicon photonics foundry commitments (Tower) | $1.3B of 2027 SiPho revenue under contract; $290M customer prepayments for capacity reservation; Japan capacity to reach ~40x 2025 levels by 2029 | announced May 2026 | trade_press | https://www.semiconductor-today.com/news_items/2026/may/tower-140526.shtml | Tower SiPho contracts for 2027 revenue and capacity-reservation prepayments |
| Photonics-SOI wafer revenue (Soitec) | FY27 (to Mar-2027) photonics-SOI revenue [withheld] FY26 (~[withheld]); a later report says >[withheld] | FY2027 | company_release | https://www.nasdaq.com/press-release/soitec-trading-update-2026-09-02 | Soitec trading update: photonics-SOI revenue 2.5-3x the FY26 level |
| Optical fiber shortage | 180M fiber-km shortfall in 2026; plant utilization 92%; inventory down to 1 month; bend-insensitive fiber spot price >5x 2025; tight through 2028 | 2026-2028 | industry_report | https://www.trendforce.com/presscenter/news/20261019-13275.html | TrendForce (Oct 19, 2026): fiber shortage from AI data centers; finished-fiber prices 2.8x to >5x 2025 levels; operators moving to LTAs |
| CPO switch ramp | Nvidia Spectrum-X CPO switch shipping to select partners and Broadcom 51.2T Bailly CPO entering volume manufacturing (mid-2026); volume ramp expected 2027-2028 | 2026-2028 | industry_report | https://www.trendforce.com/presscenter/news/20260727-13151.html | TrendForce: CPO switches in early shipment. Bottlenecks are optical engine yield, silicon photonics supply and advanced packaging capacity |

## Tree

- **L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants)** `pluggable-transceivers` (medium, 4 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 6 makers)
    - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 10 makers)
      - **L3 Germanium tetrachloride (GeCl4), fiber-optic grade** `germanium-tetrachloride` (medium, 5 makers)
    - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 16 makers)
  - **L2 Free-space optical isolators** `optical-isolators` (medium, 2 makers)
    - **L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)** `faraday-rotator-garnet` (high, 5 makers)
  - **L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs)** `vcsels` (low, 0 makers)
    - **L3 GaAs substrates (6-inch, for VCSELs)** `gaas-substrates` (low, 0 makers)
      - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (medium, 8 makers)
      - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers)
        - **L4 Boric acid / boron oxide feedstock for B2O3 encapsulant** `boron-oxide-feedstock` (medium, 0 makers)
        - **L4 Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD** `boron-halide-ammonia-precursors` (medium, 0 makers)
        - **L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure)** `pbn-cvd-furnaces` (low, 1 makers)
          - **L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers** `custom-high-temp-vacuum-furnace-builders` (medium, 0 makers)
          - **L5 Electronic-grade BCl3 and NH3 precursors** `bcl3-boron-halide-nh3-gases` (medium, 0 makers)
          - **L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD** `high-purity-graphite-hot-zones` (medium, 0 makers)
        - **L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD** `high-purity-graphite-mandrels` (medium, 0 makers)
      - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 5 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers) (seen above)
        - **L5 High-purity graphite hot zones, heaters and insulation** `hot-zone-graphite-insulation` (medium, 0 makers)
        - **L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus** `inp-polycrystal-synthesis` (high, 6 makers)
          - **L6 6N-7N high-purity indium metal** `high-purity-indium-6n-7n` (high, 7 makers)
            - **L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal** `indium-purification-equipment` (medium, 0 makers)
          - **L6 6N-7N red/yellow phosphorus** `high-purity-phosphorus-6n-7n` (medium, 0 makers)
          - **L6 High-pressure InP synthesis furnaces** `inp-polycrystal-synthesis-furnaces` (medium, 1 makers)
            - **L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis** `high-pressure-vessels-forgings` (medium, 0 makers)
            - **L7 PBN crucibles and high-purity graphite hot-zone parts** `pbn-crucibles-graphite` (medium, 0 makers)
          - **L6 pBN crucibles and B2O3 encapsulant** `pbn-crucibles-b2o3` (medium, 0 makers)
        - **L5 Pressure vessels, multi-zone power and temperature controls** `high-pressure-vessels-controls` (medium, 0 makers)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 13 makers)
    - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 5 makers)
      - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 7 makers)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 8 makers)
          - **L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling** `high-purity-quartz-graphite-crucibles-indium` (medium, 0 makers)
          - **L4 Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust)** `zinc-smelter-indium-residues` (medium, 0 makers)
          - **L4 Recycled ITO sputtering-target scrap (4N indium feed)** `indium-itos-scrap-recycling` (low, 7 makers)
            - **L5 Electrolysis and acid-leach refining lines for indium reclaim** `indium-electrolytic-refining-equipment` (medium, 0 makers)
            - **L5 ITO target manufacturing and display sputtering fabs (source of scrap)** `ito-target-makers-scrap-supply` (medium, 0 makers)
          - **L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium** `zone-refining-vacuum-distillation-equipment` (medium, 0 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers) (seen above)
        - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 5 makers) (seen above)
      - **L3 MOCVD-grade phosphine and arsine** `hydride-gases` (low, 0 makers)
      - **L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)** `mocvd-precursors` (high, 14 makers)
        - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (medium, 8 makers) (seen above)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 8 makers) (seen above)
        - **L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification** `mo-synthesis-alkyl-feedstock` (medium, 0 makers)
        - **L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers** `mo-cylinders-valves-purifiers` (medium, 0 makers)
        - **L4 High-purity red/yellow phosphorus and 7N arsenic** `high-purity-red-phosphorus-arsenic` (medium, 6 makers)
          - **L5 Crude arsenic metal/arsenic trioxide from smelter by-product** `crude-arsenic-trioxide` (medium, 0 makers)
          - **L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification** `zone-refining-sublimation-equipment` (medium, 0 makers)
          - **L5 Yellow (white) phosphorus feedstock and electric-furnace phosphorus** `yellow-phosphorus-crude` (medium, 0 makers)
        - **L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification** `trace-impurity-analytics` (medium, 0 makers)
        - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers)
          - **L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)** `mocvd-gas-delivery-mfc` (medium, 0 makers)
          - **L5 In-situ reflectance, curvature and temperature metrology for MOCVD** `mocvd-insitu-metrology` (medium, 0 makers)
          - **L5 Pyrolytic boron nitride crucibles and effusion cells for MBE** `pbn-crucibles-effusion-cells` (medium, 0 makers)
          - **L5 Quartzware, showerheads and reactor liners** `mocvd-quartzware-showerheads` (medium, 0 makers)
          - **L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE** `sic-coated-graphite-susceptors` (medium, 9 makers)
            - **L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces** `cvd-sic-coating-furnaces` (medium, 5 makers)
              - **L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces** `furnace-hot-zone-graphite-insulation` (medium, 0 makers)
              - **L7 Methyltrichlorosilane (MTS) and process gases for CVD SiC** `mts-methyltrichlorosilane-precursor` (medium, 0 makers)
              - **L7 Vacuum pumps, halogen gas handling and scrubbers** `furnace-vacuum-pumps-gas-scrubbing` (medium, 0 makers)
            - **L6 Calcined petroleum coke and coal-tar pitch binder** `petroleum-coke-pitch-feedstock` (medium, 0 makers)
            - **L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite** `cip-presses-graphite-forming` (medium, 0 makers)
            - **L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** `semiconductor-grade-isostatic-graphite` (medium, 7 makers)
              - **L7 Fine calcined coke filler and coal-tar/petroleum pitch binder** `graphite-calcined-coke-pitch-binder` (medium, 0 makers)
              - **L7 Halogen gases (chlorine/freon) for purification** `halogen-purification-gases` (medium, 0 makers)
              - **L7 Halogen purification and graphitization furnaces** `graphite-purification-furnaces` (medium, 0 makers)
              - **L7 Large cold isostatic presses (CIP)** `graphite-cip-presses` (medium, 0 makers)
            - **L6 Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor** `methyltrichlorosilane-mts` (medium, 0 makers)
            - **L6 Precision CNC machining of graphite susceptor geometry** `precision-graphite-machining` (medium, 0 makers)
          - **L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust** `mocvd-vacuum-and-abatement` (medium, 0 makers)
      - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 7 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 7 makers)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 4 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 6 makers)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 4 makers)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 11 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 5 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 7 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 4 makers) (seen above)
  - **L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane** `eml-lasers` (high, 10 makers)
    - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 0 makers) (seen above)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 5 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 7 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 7 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 4 makers) (seen above)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 6 makers) (seen above)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 4 makers) (seen above)
  - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 0 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 3 makers)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 4 makers)
  - **L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T)** `optical-dsps` (high, 3 makers)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 9 makers)
    - **L3 Photonics-SOI wafers (200/300mm)** `photonics-soi-wafers` (high, 3 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 6 makers) (seen above)
    - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 5 makers)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (low, 2 makers)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (low, 0 makers)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 1 makers)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 16 makers) (seen above)
- **L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules** `cpo-optical-engines` (high, 2 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 6 makers) (seen above)
  - **L2 Free-space optical isolators** `optical-isolators` (medium, 2 makers) (seen above)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 13 makers) (seen above)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 11 makers) (seen above)
  - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 0 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 3 makers) (seen above)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 4 makers) (seen above)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 9 makers) (seen above)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (low, 2 makers) (seen above)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (low, 0 makers) (seen above)
  - **L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)** `cpo-advanced-packaging` (medium, 2 makers)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 1 makers) (seen above)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 16 makers) (seen above)
  - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 5 makers) (seen above)
- **L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)** `fiber-cabling-connectivity` (medium, 1 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 6 makers) (seen above)
  - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 10 makers) (seen above)
- **L1 Optical circuit switches (OCS)** `optical-circuit-switches` (high, 2 makers)
  - **L2 OCS MEMS mirror arrays and 2D fiber collimator arrays** `ocs-mems-mirror-arrays` (medium, 2 makers)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 1 makers) (seen above)

## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| IQE plc | LSE AIM:IQE.L | [withheld] (2026-11-09) | inp-epiwafers | keep | InP epiwafers for lasers and PDs, and InP epi for SiPh hybrid integration (Cardiff, Newport) | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | [withheld] (2026-03-05) | sic-coated-graphite-susceptors | keep | Isostatic graphite and in-house SiC/TaC-coated graphite (PERMA KOTE brand) susceptors for semiconductor epitaxy; stated  | https://kitaishihon.com/company/5310/story |
| Aehr Test Systems | Nasdaq:AEHR | [withheld] (2026-11-18) | laser-burn-in-test | keep | FOX-XP wafer-level test and burn-in systems (WaferPak) for silicon photonics wafers with integrated lasers, plus SiC/GaN | https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | eml-lasers | keep | InP EML chips (100G/200G per lane) made in-house in its InP fabs, including Sagamihara, Japan; also lasers for CPO | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | eml-lasers | keep | InP EMLs and side-emitting lasers from its internal fab | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Mitsubishi Electric | TSE:6503.T | unknown (-) | eml-lasers | keep | 100G/200G EML chips at its High Frequency & Optical Device Works (Itami) and an affiliate plant | https://www.businesswire.com/news/home/20230301005514/en/ |
| Coherent Corp. | NYSE:COHR | unknown (-) | eml-lasers | keep | EMLs (plus VCSELs and CW lasers) on in-house InP, moving to 6-inch | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | cw-dfb-lasers | keep | High-power CW DFB lasers from its internal InP fab | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | cw-dfb-lasers | keep | CW lasers for SiPh and CPO, including 400 mW CW samples for CPO | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | cw-dfb-lasers | keep | High-power CW laser sources and laser arrays for CPO external laser sources (ELSFP) | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Furukawa Electric | TSE:5801.T | unknown (-) | cw-dfb-lasers | keep | DFB laser diode chips, including 100 mW, for ELSFP external laser sources for CPO; 8- and 16-channel ELS modules | https://eetimes.itmedia.co.jp/ee/spv/2512/23/news032.html |
| Tower Semiconductor | NASDAQ / TASE:TSEM | unknown (-) | siph-pics | keep | SiPho foundry (PH18 platforms; 1.6T in HVM, 3.2T and CPO in development) in Migdal HaEmek, Newport Beach, San Antonio an | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| GlobalFoundries (incl. AMF Singapore) | NASDAQ:GFS | unknown (-) | siph-pics | keep | Silicon photonics foundry (Fotonix monolithic platform; AMF 200mm SiPh). Joint InP plus SiPh service with SMART Photonic | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm |
| STMicroelectronics | NYSE / Euronext Paris:STM | unknown (-) | siph-pics | keep | PIC100 300mm silicon photonics (Crolles) for hyperscaler pluggables; TSV variant for NPO/CPO | https://finviz.com/news/333245/stmicroelectronics-enters-high-volume-production-of-its-industry-leading-silicon-photonics-platform-to-support-ai-infrastructure-demand |
| United Microelectronics (UMC) | TWSE / NYSE:UMC | unknown (-) | siph-pics | keep | 12-inch silicon photonics wafers (Singapore Fab 12i) for SILITH; own 12-inch platform in 2027 based on licensed imec iSi | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Marvell Technology | NASDAQ:MRVL | unknown (-) | optical-dsps | keep | PAM and coherent-lite optical DSPs (Ara 3nm 1.6T), drivers, TIAs, SiPh, LPO chipsets | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| Credo Technology Group | NASDAQ:CRDO | unknown (-) | optical-dsps | keep | Optical PAM4 DSPs (plus AECs, retimers); all wafers from TSMC | https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm |
| FOCI Fiber Optic Communications (上詮) | TPEx:3363.TWO | unknown (-) | fiber-arrays-fau | keep | Silicon photonics connectors and fiber attach for CPO (partner of Himax and TSMC-ecosystem CPO) | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | inp-substrates | keep | VB-grown InP substrates (Itami), semi-insulating and n-type, including 6-inch | https://www.miningweekly.com/article/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11 |
| JX Advanced Metals | TSE:5016.T | unknown (-) | inp-substrates | keep | InP substrates (semi-insulating and n-type) | https://www.miningweekly.com/article/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11 |
| Sumitomo Chemical | TSE:4005.T | unknown (-) | inp-epiwafers | keep | 4-inch InP epiwafers (Ibaraki) | https://semiconductor-today.com/news_items/2026/aug/sumitomochemical-310826.shtml |
| Oxide Corporation | TSE Growth:6521.T | unknown (-) | faraday-rotator-garnet | keep | Faraday rotator crystals (garnet) at its No.6 plant, Hokuto, Yamanashi | https://www.logi-today.com/990053 |
| Corning | NYSE:GLW | unknown (-) | optical-fiber-preform | keep | Optical fiber (incl. ClearCurve ultra-bendable multimode for hyperscale data centers and single-mode), cable and connect | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Fujikura | TSE:5803.T | unknown (-) | optical-fiber-preform | keep | Optical fiber and fiber cable (incl. high-density data center cable); preform in-house (not separately verified here) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | optical-fiber-preform | keep | Optical fiber (incl. ultra-low-loss and bend-insensitive) and cable; preform in-house (not separately verified here) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Furukawa Electric (incl. OFS) | TSE:5801.T | unknown (-) | optical-fiber-preform | keep | Optical fiber, preform and high-density data center fiber cable (OFS in the US) | https://www.sec.gov/Archives/edgar/data/1000230/000143774924038248/occ20241031c_10k.htm |
| Yangtze Optical Fibre and Cable (YOFC) | SSE / HKEX:601869.SS / 6869.HK | unknown (-) | optical-fiber-preform | keep | Fiber preform (rod), single-mode, bend-insensitive and specialty (polarization-maintaining) fiber and cable | https://www.sec.gov/Archives/edgar/data/2044255/000121390026043573/ea0285064-20f_antalpha.htm |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | mocvd-reactors | keep | Lumina TurboDisc As/P MOCVD, plus Spector ion-beam deposition and WaferEtch tools for InP laser fabs; also MBE | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Coherent | NYSE:COHR | unknown (-) | photodetectors | keep | InP photodiodes, incl. 200G PDs | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| MACOM Technology Solutions | Nasdaq:MTSI | unknown (-) | photodetectors | keep | Photodetectors (with TIAs, drivers and lasers) for single-mode, multimode and SiPh transceivers up to 1.6T | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Broadcom | Nasdaq:AVGO | unknown (-) | photodetectors | keep | 200G InP PDs (captive and merchant) | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Lumentum | Nasdaq:LITE | unknown (-) | photodetectors | keep | Photodiodes and high-speed laser transmitters (200G PD released) | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Coherent | NYSE:COHR | unknown (-) | optical-isolators | keep | Optical isolators (passive optics) for datacom transceivers; Faraday rotator materials (in-house growth of specialty mat | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Coherent | NYSE:COHR | unknown (-) | thermoelectric-coolers | keep | Thermoelectric coolers for datacom transceivers | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Veeco Instruments (Spector IBD) | Nasdaq:VECO | unknown (-) | facet-coating | keep | Spector ion beam deposition systems for AR/HR laser-diode facet coatings, used for InP-based optical components | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| FormFactor | Nasdaq:FORM | unknown (-) | siph-wafer-test | keep | Wafer probers and probe cards plus optical probing (Keystone Photonics) for SiPh, CPO and NPO wafer-level and known-good | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm |
| Teradyne (Quantifi Photonics) | Nasdaq:TER | unknown (-) | siph-wafer-test | keep | Photonic integrated circuit (PIC) test solutions and silicon photonics test within its Product Test segment | https://www.sec.gov/Archives/edgar/data/97210/000119312526441091/ter-20260927.htm |
| Lumentum Holdings Inc. | Nasdaq:LITE | unknown (-) | optical-circuit-switches | keep | Optical circuit switches (OCS) for data centers; ramping shipments and expanding manufacturing | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | optical-circuit-switches | keep | Optical circuit switches (OCS) sold into the datacenter market, alongside transceivers and CPO | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Fabrinet | NYSE:FN | unknown (-) | pluggable-transceivers | keep | Contract manufacturing (advanced optical packaging and precision optical assembly) of optical communication components,  | https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | pluggable-transceivers | keep | Datacenter optical transceivers; also expanding InP laser capacity in Sherman TX and Sweden | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Lumentum Holdings Inc. | Nasdaq:LITE | unknown (-) | pluggable-transceivers | keep | Cloud (data center) transceivers, plus laser chips and laser assemblies | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | cpo-optical-engines | keep | Co-packaged optics products sold into the datacenter market | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Fabrinet | NYSE:FN | unknown (-) | optical-module-contract-manufacturing | keep | Advanced optical packaging and precision optical manufacturing services for optical communication modules and sub-system | https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm |
| MACOM Technology Solutions Holdings, Inc. | Nasdaq:MTSI | unknown (-) | tia-drivers | keep | TIAs, modulator drivers, lasers and photodetectors as chipsets for single-mode, multimode and silicon photonics transcei | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Marvell Technology, Inc. | Nasdaq:MRVL | unknown (-) | tia-drivers | keep | Laser drivers, TIAs and LPO chipsets, alongside PAM4 DSPs, silicon photonics and CPO | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| SGL Carbon SE | XETRA:SGL | unknown (-) | sic-coated-graphite-susceptors | keep | SIGRAFINE isostatic graphite and graphite susceptors with SiC coating for LED/MOCVD and Si/SiC epitaxy; coats parts abov | https://www.sglcarbon.com/en/markets-solutions/applications/silicon-and-sic-epitaxy/ |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | semiconductor-grade-isostatic-graphite | keep | Isotropic graphite (world's largest claimed), SiC-coated semiconductor parts | https://kitaishihon.com/company/5310/story |
| SGL Carbon SE | Xetra:SGL | unknown (-) | semiconductor-grade-isostatic-graphite | keep | Isostatic graphite (Bonn), SiC-coated semiconductor components | https://www.sglcarbon.com/en/markets-solutions/material/sigrafine-isostatic-graphite/ |
| PVA TePla AG | Xetra/Frankfurt (also Vienna):TPE | unknown (2026-11-14) | cvd-sic-coating-furnaces | keep | Graphite purification furnaces (Carbon.Pure, 2,200-2,400 C), CVD systems for SiC coating/HTCVD, high-temperature vacuum  | https://www.pvatepla.com/products-technologies/purification/graphite-purification/ |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | eml-lasers | keep_flagged | InP lasers. Strong in CW-DFB; its EML volume is not confirmed in this pass | https://udn.com/news/story/7240/9543590 |
| Accelink Technologies (光迅科技) | SZSE:002281.SZ | unknown (-) | eml-lasers | keep_flagged | In-house EML chips (small-batch trial production) | https://caifuhao.eastmoney.com/news/20260418123730643587940 |
| LuxNet Corporation (華星光通) | TPEx:4979.TWO | unknown (-) | eml-lasers | keep_flagged | EML laser line (volume production started Q3 2026); also back-end processing of LandMark CW lasers | https://uanalyze.com.tw/articles/9075056989 |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | cw-dfb-lasers | keep_flagged | CW DFB laser dies on its own InP substrates (vertically integrated) | https://www.trendforce.com/presscenter/news/20260603-13077.html |
| LuxNet Corporation (華星光通) | TPEx:4979.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | CW laser back end (chip processing, testing, burn-in) for LandMark epi | https://uanalyze.com.tw/articles/9075056989 |
| GCS Holdings (環宇-KY) | TPEx:4991.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | 70 mW CW DFB lasers (in volume production, small shipments) and 200G photodiodes; 100 mW CW in development | https://blog.fugle.tw/post/earnings-call-4991-2026-11-03 |
| Henan Shijia Photons Technology (仕佳光子) | SSE STAR:688313.SS | unknown (-) | cw-dfb-lasers | keep_flagged | 70-100 mW CW DFB laser chips (small batch to batch shipments); also AWG chips, MPO/MMC and FAU-related passives | https://finance.eastmoney.com/a/202608203847737715.html |
| MACOM Technology Solutions | NASDAQ:MTSI | unknown (-) | cw-dfb-lasers | keep_flagged | 75 mW and 100 mW CW lasers for 1.6T SiPh (qualifying); InP/GaAs fabs in North Carolina and France | https://www.benzinga.com/node/62182563 |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | Nasdaq Stockholm:SIVE.ST | unknown (-) | cw-dfb-lasers | keep_flagged | InP DFB laser arrays (CW) for CPO external light sources; high-power ELS development | https://www.semiconductor-today.com/news_items/2026/mar/sivers-onet-enablence-170326.shtml |
| TSMC | TWSE / NYSE:2330.TW | unknown (-) | siph-pics | keep_flagged | COUPE SiPh (PIC plus EIC stacking) for CPO and pluggables | https://www.trendforce.com/news/2026/07/30/news-mass-production-and-capacity-expansion-accelerate-reshaping-the-foundry-landscape-in-silicon-photonics/ |
| Intel | NASDAQ:INTC | unknown (-) | siph-pics | keep_flagged | 300mm SiPh with heterogeneously integrated InP lasers (foundry and in-house) | https://www.trendforce.com/news/2026-10-20/news-intel-claims-industrys-only-high-volume-300mm-inp-silicon-photonics-capability-as-cpo-gains-momentum/ |
| Samsung Electronics (Foundry) | KRX:005930.KS | unknown (-) | siph-pics | keep_flagged | Silicon photonics foundry service (newly launched) | https://www.design-reuse.com/news/202530301-samsung-electronics-launches-silicon-photonics-foundry-business |
| X-FAB Silicon Foundries | Euronext Paris:XFAB.PA | unknown (-) | siph-pics | keep_flagged | Open-platform silicon photonics (and SiN with Ligentec); data-center design wins including an actuator for optical circu | https://www.finanznachrichten.de/nachrichten-2026-10/69978690-x-fab-third-quarter-2026-results-004.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | optical-dsps | keep_flagged | Taurus BCM83640 3nm 1.6T PAM4 optical DSP | https://futurumgroup.com/insights/broadcoms-dsp-launch-intensifies-the-ai-optics-race-with-marvell/ |
| Suzhou TFC Optical Communication (天孚通信) | SZSE ChiNext:300394.SZ | unknown (-) | fiber-arrays-fau | keep_flagged | FAUs for CPO, ELS modules, 1.6T optical engines, passive couplers | https://data.eastmoney.com/report/info/AP202608201828192006.html |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | SZSE ChiNext:300620.SZ | unknown (-) | fiber-arrays-fau | keep_flagged | Fiber array units for transceivers | https://wap.stockstar.com/detail/IG2026112500035029 |
| Corning | NYSE:GLW | unknown (-) | fiber-arrays-fau | keep_flagged | Optical fiber and connectivity (FAU/CPO fiber-routing role per the task list; product-level FAU evidence not retrieved i | https://www.sec.gov/Archives/edgar/data/24741/000120677426000273/glw4631061-8k.htm |
| Henan Shijia Photons (仕佳光子) | SSE STAR:688313.SS | unknown (-) | fiber-arrays-fau | keep_flagged | AWG chips, MPO/MMC and FAU arrays (investor commentary); funding MPO/MMC capacity | https://caifuhao.eastmoney.com/news/20260617200701256063040 |
| IntelliEPI (英特磊) | TPEx:4971.TWO | unknown (-) | inp-epiwafers | keep_flagged | MBE-grown InP epiwafers (PD, laser, HBT) | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html |
| Teck Resources Ltd (Trail Operations) | NYSE / TSX:TECK / TECK.B | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Primary refined indium, a by-product of zinc refining at Trail BC, sold into the US. Purity is not stated; not shown to  | https://www.sec.gov/Archives/edgar/data/886986/000088698626000004/teck-20251231xexx991aif.htm |
| GlobalWafers | TPEx:6488.TWO | unknown (-) | photonics-soi-wafers | keep_flagged | Silicon wafers (SOI capability). Photonics-SOI qualification unverified. | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | faraday-rotator-garnet | keep_flagged | Magneto-optic garnet rotators and isolators, mostly for its own transceivers and isolators | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Fujian Castech Crystals (福晶科技) | SZSE:002222.SZ | unknown (-) | faraday-rotator-garnet | keep_flagged | Faraday rotators (about 1% of revenue) | https://finance.eastmoney.com/a/202603273687008773.html |
| Hengtong Optic-Electric | SSE:600487.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Zhongtian Technology (ZTT) | SSE:600522.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| FiberHome Telecommunication Technologies | SSE:600498.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Shin-Etsu Chemical | TSE:4063.T | unknown (-) | optical-fiber-preform | keep_flagged | Synthetic quartz and preform materials for optical fiber (merchant preform role not verified in this pass) | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Quartz-Glass-Fiber-Optics-43614937 |
| Riber | Euronext Growth Paris:RIB.PA | unknown (-) | mocvd-reactors | keep_flagged | MBE production systems (MBE 6000) used for InP photonic chips, a substitute for MOCVD in some structures | https://www.optionfinance.fr/info-financiere-en-continu/d/2026-07-22-riber.html |
| JEOL | TSE:6951.T | unknown (-) | grating-lithography | keep_flagged | Electron-beam lithography systems (JBX-8100FS series) used for DFB laser grating writing | https://meeting.jsap.or.jp/jsapm/wp-content/uploads/2026/02/0316_W8E-101_JEOL-1.pdf |
| Ushio | TSE:6925.T | unknown (-) | grating-lithography | keep_flagged | Interference (holographic) exposure system for DFB gratings: 266nm DPSS source, pitch-compensation optics (0.01nm fringe | https://eetimes.itmedia.co.jp/ee/articles/2508/27/news044.html |
| Chroma ATE | TWSE:2360.TW | unknown (-) | laser-burn-in-test | keep_flagged | Laser diode burn-in and lifetime test systems (58604/58605 modules with up to 256/768 SMU channels, ACC/APC modes); CPO  | https://chromaus.com/product/58605/58605-EN.pdf |
| Lianxun Instruments (联讯仪器) | SSE STAR:688808.SS | unknown (-) | laser-burn-in-test | keep_flagged | Chip-on-carrier (CoC) optical-chip burn-in (aging) test systems, optical-chip KGD sorting systems, SiPh wafer test syste | https://stock.10jqka.com.cn/20260831/c679462022.shtml |
| MKS Instruments (Newport / ILX Lightwave) | Nasdaq:MKSI | unknown (-) | laser-burn-in-test | keep_flagged | Laser diode life-test/burn-in (LTS-9300) and LIV test systems (LRS-9434) | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Mycronic (MRSI Systems) | Nasdaq Stockholm:MYCR.ST | unknown (-) | die-bonders-active-alignment | keep_flagged | MRSI high-precision die bonders for lasers, PDs and photonic components | https://iconnect007.com/article/152107/mycronic-reports-38-q3-sales-growth/152104/smt |
| TOYO Automation (東佑達) | public | unknown (-) | die-bonders-active-alignment | keep_flagged | Linear motion modules and CPO optical coupling alignment platforms (with Suruga Seiki) | https://finance.technews.tw/2026/09/02/metrology/ |
| GMT Global (高明鐵) | public | unknown (-) | die-bonders-active-alignment | keep_flagged | Six-axis precision stages for fiber-coupling alignment in CPO processes | https://uanalyze.com.tw/articles/8639154225 |
| Allring Tech (萬潤) | TPEx:6187.TWO | unknown (-) | die-bonders-active-alignment | keep_flagged | Silicon photonics coupling equipment (extension of its dispensing and assembly tools) | https://uanalyze.com.tw/articles/8639154225 |
| Hiwin Mikrosystem (大銀微系統) | TWSE:4576.TW | unknown (-) | die-bonders-active-alignment | keep_flagged | Precision positioning platforms for CPO/SiPh inspection equipment (a component of test/alignment tools) | https://finance.technews.tw/2026/09/02/metrology/ |
| Kulicke & Soffa | Nasdaq:KLIC | unknown (-) | die-bonders-active-alignment | keep_flagged | APTURA fluxless thermo-compression bonding for heterogeneous integration, including CPO | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| Bozhon Precision (博众精工) | SSE STAR:688097.SS | unknown (-) | die-bonders-active-alignment | keep_flagged | Optical module coupling equipment (entering) | https://gitcode.csdn.net/6a2a602b662f9a54cb7cf7f9.html |
| Colibri Technologies (科瑞技术) | SZSE:002957.SZ | unknown (-) | die-bonders-active-alignment | keep_flagged | Optical module coupling equipment (entering) | https://gitcode.csdn.net/6a2a602b662f9a54cb7cf7f9.html |
| Mitsubishi Electric | TSE:6503.T | unknown (-) | photodetectors | keep_flagged | 200Gbps PIN-PD for 800G/1.6T | https://businesswire.com/news/home/20240819633951/en |
| WIN Semiconductors (穩懋) | TPEx:3105.TWO | unknown (-) | photodetectors | keep_flagged | 200G PD chips (InP/compound foundry and products) | https://technews.tw/2026/04/02/win-semiconductors-2026-1-6t-pd-products/ |
| GCS Holdings (環宇-KY) | TPEx:4991.TWO | unknown (-) | photodetectors | keep_flagged | InP PIN PDs (100G shipping, 200G entering volume) and CW lasers | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html |
| IntelliEPI (英特磊) | TPEx:4971.TWO | unknown (-) | photodetectors | keep_flagged | MBE epiwafers for InP PIN PDs (200G) | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html |
| Visual Photonics Epitaxy (全新) | TWSE:2455.TW | unknown (-) | photodetectors | keep_flagged | Compound-semiconductor epiwafers incl. PD epi (upgrading to 200G) | https://technews.tw/?p=1557398 |
| Tower Semiconductor | Nasdaq:TSEM | unknown (-) | photodetectors | keep_flagged | SiPh foundry chips that include photodiodes (Ge-on-Si) for pluggable transceivers; 1.6T platform ramping, CPO in develop | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Lante Optics (蓝特光学) | SSE STAR:688127.SS | unknown (-) | micro-optics-lenses | keep_flagged | Glass-molded aspheric lenses and lens arrays for optical modules | https://hao.cnyes.com/post/265312 |
| Union Optech (宇瞳光学) | SZSE ChiNext:300790.SZ | unknown (-) | micro-optics-lenses | keep_flagged | Glass-molded aspheric lenses for 800G modules (sampling) | https://hao.cnyes.com/post/265312 |
| Himax Technologies | Nasdaq:HIMX | unknown (-) | micro-optics-lenses | keep_flagged | Wafer-level optics (WLO) micro-lens arrays for CPO connectors; in-house active alignment of tiny optics | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| LightPath Technologies | Nasdaq:LPTH | unknown (-) | micro-optics-lenses | keep_flagged | Precision molded glass aspheric optics; fiber collimators now a very small part of activity | https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm |
| Ferrotec Holdings | TSE:6890.T | unknown (-) | thermoelectric-coolers | keep_flagged | Micro thermoelectric modules for optical transceivers (1.6T) | https://www.ferrotec.co.jp/optical_transceiver/en/ |
| Lumentum | Nasdaq:LITE | unknown (-) | ocs-mems-mirror-arrays | keep_flagged | In-house 2D MEMS tilting-mirror arrays and optics for its OCS (an NxN switch needs 2N mirrors) | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| 5N Plus | TSX:VNP | unknown (-) | high-purity-gallium | keep_flagged | Refined high-purity gallium. Ramaco names Canada (5N Plus) as a principal producer; the exact grade (6N/7N) is not state | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Rio Tinto with Indium Corporation (Quebec gallium pilot) | NYSE/LSE/ASX:RIO | unknown (-) | high-purity-gallium | not_checked | Pilot gallium recovery from alumina in Quebec, with Indium Corp refining | https://www.kitco.com/news/off-the-wire/2026-09-18/niche-metals-test-wests-resilience-chinese-export-curbs |
| DOWA Holdings (DOWA Electronics Materials) | TSE:5714 | unknown (-) | high-purity-gallium | keep_flagged | High-purity gallium refining and recycling (prior knowledge; Japan is named as a refined producer country) | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Sumitomo Chemical | TSE:4005 | unknown (-) | high-purity-gallium | keep_flagged | High-purity gallium refining and recycling for GaAs/GaN (prior knowledge, unverified this run) | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | mocvd-precursors | keep_flagged | MO sources (TMIn, TMGa, TEGa, TMAl), plus electronic specialty gases and photoresists | https://szse.io/releases/300346-jiangsu-nata-opto-electronic-material-co-ltd/1225087490-notice-of-disclosure-for-the-2025-annual-report |
| JX Advanced Metals | TSE:5016 | unknown (-) | mocvd-precursors | keep_flagged | Trimethylindium and triethylindium, plus InP substrates and indium | https://www.trendforce.com/news/2026/06/16/news-jx-advanced-metals-to-invest-jpy-120b-through-fy2030-expand-inp-capacity-up-to-10x-as-cpo-demand-accelerates/ |
| Merck KGaA / EMD Electronics | XETRA:MRK | unknown (-) | mocvd-precursors | keep_flagged | Metalorganic precursors (TMGa, TEGa) for MOCVD, named as a principal western precursor producer | https://www.marketresearch.com/Bosson-Research-v4252/Global-High-Purity-Metalorganic-Precursors-40703014 |
| Air Liquide | Euronext Paris:AI | unknown (-) | mocvd-precursors | keep_flagged | Gallium precursors (TMGa/TEGa), per the Ramaco TRS | https://www.giiresearch.com/report/ires1950278-trimethylindium-market-by-production-process-form.html |
| Entegris | Nasdaq:ENTG | unknown (-) | mocvd-precursors | keep_flagged | Organometallic and inorganic deposition precursors. Its own 10-K lists Mo, W, Ti, Hf, Zr and Al films; III-V (Ga/In) MO  | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Albemarle | NYSE:ALB | unknown (-) | mocvd-precursors | keep_flagged | Aluminum, magnesium and zinc alkyls 'used in ... electronics' (possible TMAl/DEZn feedstock). MOCVD/electronic grade is  | https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/alb-20251231.htm |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | TSE:4063 | unknown (-) | pbn-crucibles | keep_flagged | PBN crucibles, boats and parts made by high-temperature CVD | https://www.microsi.com/?p=178 |
| Denka | TSE:4061 | unknown (-) | pbn-crucibles | keep_flagged | pBN products (task seed marks unverified) | https://www.microsi.com/?p=178 |
| Umicore | Euronext Brussels:UMI | unknown (-) | germanium-tetrachloride | keep_flagged | Germanium refining from imported concentrates (Belgium). The Ramaco TRS says an Oklahoma facility makes GeCl4 for US fib | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Ramaco Resources (Brook Mine, prospective) | Nasdaq:METC | unknown (-) | germanium-tetrachloride | not_checked | Planned germanium oxide (and gallium and rare-earth oxides) from coal-hosted critical minerals; not producing | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| PVA TePla | XETRA:TPE | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Kronos VGF crystal-growth systems for InP and GaAs single crystals; 4-6 inch crucibles; up to 40 bar | https://www.pvatepla.com/products-technologies/crystal-growth/vertical-gradient-freeze/ |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Vertical Bridgman crystal growth furnaces (task seed marks it sourced; URL not provided) | https://www.huxiu.com/article/4883468.html |
| Sumitomo Electric Industries (in-house) | TSE:5802 | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Captive VB/VGF growth for InP and GaAs substrates (task seed marks unverified) | https://www.huxiu.com/article/4883468.html |
| Samco Inc | TSE Prime:6387 | unknown (-) | inp-etch-tools | keep_flagged | ICP/RIE plasma etch (and deposition) systems for compound semiconductors, including InP laser and PD structures | https://toyokeizai.net/articles/-/949912 |
| Oxford Instruments (Plasma Technology) | LSE:OXIG | unknown (-) | inp-etch-tools | keep_flagged | Front-end plasma etch and deposition solutions for InP lasers and photodiodes | https://www.oxinst.com/learning/view/article/front-end-plasma-solutions-for-inp-based-lasers-and-photodiodes |
| Veeco Instruments (WaferEtch / WaferStorm wet processing) | Nasdaq:VECO | unknown (-) | inp-etch-tools | not_checked | WaferEtch and WaferStorm single-wafer wet etch, clean and lift-off systems, ordered for InP laser manufacturing | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Oxford Instruments (IonFab IBD) | LSE:OXIG | unknown (-) | facet-coating | keep_flagged | Ion beam deposition and etch tools; use for facet coating is unverified this run | https://www.oxinst.com/learning/view/article/front-end-plasma-solutions-for-inp-based-lasers-and-photodiodes |
| Optorun | TSE:6235 | unknown (-) | facet-coating | keep_flagged | Optical thin-film (IAD e-beam and sputter) coaters; laser facet use is unverified | https://iconnect007.com/article/147995/ai-boom-sparks-laser-crunch-as-nvidia-tightens-grip-on-supply-chain/147992/design |
| Chroma ATE | TWSE:2360 | unknown (-) | siph-wafer-test | keep_flagged | CPO and silicon photonics test equipment (investing in CPO test) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| Advantest | TSE:6857 | unknown (-) | siph-wafer-test | keep_flagged | ATE and test cells for SiPh/CPO (task seed marks it sourced; detail not re-verified) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| MPI Corporation | TPEx:6223 | unknown (-) | siph-wafer-test | keep_flagged | Probe cards and probe systems, including photonics probing (task seed marks unverified) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| POET Technologies Inc. | Nasdaq / TSXV:POET | unknown (-) | cpo-optical-engines | keep_flagged | Optical Interposer-based optical engines for 800G/1.6T pluggables and CPO/NPO/LPO formats, plus LightBar O-band and C-ba | https://www.sec.gov/Archives/edgar/data/1437424/000149315226014253/form20-f.htm |
| ASE Technology Holding Co., Ltd. | NYSE / TWSE:ASX / 3711.TW | unknown (-) | cpo-advanced-packaging | keep_flagged | Co-packaged optics processing capability within its advanced packaging portfolio (FOCoS, 2.5D/3D) | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Amkor Technology, Inc. | Nasdaq:AMKR | unknown (-) | cpo-advanced-packaging | keep_flagged | Silicon photonics and CPO packaging solutions in co-development with customers | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| Optical Cable Corporation | Nasdaq:OCC | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fiber optic and copper data communication cabling and connectivity for enterprise, data center and harsh-environment mar | https://www.sec.gov/Archives/edgar/data/1000230/000143774926029950/occ20260731_10q.htm |
| PVA TePla AG (Kronos VGF; InP synthesis systems) | XETRA (Germany):TPE | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Merchant VGF crystal growth systems for GaAs and InP (standard up to ~10 bar; InP special version up to 40 bar) and InP  | https://www.pvatepla.com/products-technologies/crystal-growth/vertical-gradient-freeze/ |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | mocvd-reactors | keep_flagged | ET-3000 MOCVD for compound semiconductor R&D; not a production InP supplier | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Jiangsu Nata Opto-electronic Material (Nata, subsidiary Feiyuan Gas runs phosphine) | SZSE ChiNext:300346.SZ | unknown (-) | mocvd-precursors | not_checked | TMIn (5 t/yr nameplate, ~2 t/yr high-purity), other MO sources (TMGa, TMAl etc.), 7N phosphine and arsenic hydride via F | https://wap.stockstar.com/detail/RB2026072500006368 |
| Nippon Chemical Industrial | TSE:4092 | unknown (-) | mocvd-precursors | keep_flagged | High-purity red phosphorus (feed for InP polycrystal and phosphine/dopant uses); not phosphine itself | https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html |
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | public | unknown (-) | mocvd-precursors | not_checked | Electronic-grade phosphine and arsine and some MO sources (Air Liquide named as a leading TMIn competitor in a market re | https://www.giiresearch.com/report/ires1950278-trimethylindium-market-by-production-process-form.html |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | pbn-crucibles | keep_flagged | PBN products listed among major manufacturers in a vendor report; engine context lists Shin-Etsu MicroSi. Not confirmed  | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Pyrolytic-Boron-Nitride-PBN-39441414 |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | pbn-crucibles | keep_flagged | Listed among major PBN producers in a vendor report. Unverified. | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Pyrolytic-Boron-Nitride-PBN-39441414 |
| Kennametal (Sintec Ceramics, PBN components) | NYSE:KMT | unknown (-) | pbn-crucibles | keep_flagged | Kennametal's site has a PBN components page under its Sintec Ceramics boron nitride and ceramic components line. | https://kennametal.com/co/en/products/sintec-ceramics/boron-nitride-and-ceramic-components/pbn.html |
| Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) | SZSE:002428 | unknown (2026-11-10) | inp-polycrystal-synthesis | keep_flagged | Germanium and InP substrates; reportedly integrated into InP raw material supply and says it has contracted 2027 InP raw | https://m.cls.cn/detail/2530539 |
| AXT Inc (Tongmei and raw-material affiliates) | NASDAQ:AXTI | unknown (-) | inp-polycrystal-synthesis | keep_flagged | Captive InP polycrystal and raw materials; sells 7N gallium, pBN crucibles, B2O3 via subsidiaries; holds equity in priva | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| PVA TePla AG (synthesis and VGF systems) | XETRA:TPE | unknown (-) | inp-polycrystal-synthesis | keep_flagged | Kronos VGF InP crystal growth systems (4 and 6 inch); InP synthesis systems per engine context, not independently confir | https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Ultra-high-purity isostatic graphite and SiC/TaC-coated semiconductor components (claim from secondary sources) | https://issuu.com/adityasable/docs/sic_susceptor_market |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Isostatic extruded graphite and high-purity graphite tooling for semiconductor, compound semiconductor and PV; coated pa | https://us.mersen.com/en/products/isostatic-extruded-graphite |
| Entegris (Poco Graphite) | NASDAQ:ENTG | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Poco graphite and SiC-coated graphite components for semiconductor (unverified in this run) | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Young Poong Corp. (Seokpo smelter) | KRX:000670 | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Indium from zinc smelting at Seokpo. Index Mundi table gives 110 t capacity (undated); market cap not found. | https://www.indexmundi.com/en/commodities/minerals/indium/indium_t2.html |
| Nippon Chemical Industrial Co., Ltd. | TSE:4092 | unknown (2026-09-15) | high-purity-red-phosphorus-arsenic | keep_flagged | 6N (99.9999%) high-purity red phosphorus, from Fukushima plants, for InP optical compound semiconductors and semiconduct | https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html |
| AXT Inc (raw material subsidiaries in China) | Nasdaq:AXTI | unknown (-) | high-purity-red-phosphorus-arsenic | not_checked | Arsenic, InP poly-crystal starting material, 4N-8N gallium, germanium, pBN crucibles, via China JV raw-material companie | https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm |
| Korea Zinc | KRX:010130 | unknown (-) | high-purity-indium-6n-7n | keep_flagged | Refined indium up to 99.999% (5N) at Onsan; described as the world's largest refined indium producer | https://www.asiae.co.kr/en/article/2025021808373763372 |
| DOWA Holdings | TSE:5714 | unknown (-) | high-purity-indium-6n-7n | keep_flagged | High-purity indium (named as known maker in the engine context; not verified in this run) | https://www.dowa.co.jp |
| JX Advanced Metals | TSE:5016 | unknown (-) | high-purity-indium-6n-7n | keep_flagged | High-purity indium and InP materials (engine context; not verified here) | https://www.nikko-metal.jp |
| 5N Plus | TSX:VNP | unknown (-) | high-purity-indium-6n-7n | keep_flagged | High-purity indium and compounds; Teck feedstock agreements for indium and germanium (dates inconsistent in search resul | https://newswire.ca/news-releases/5n-plus-inc-and-teck-metals-ltd-sign-memorandum-of-understanding-forlong-term-supply-of-strategic-metals-539048151.html |
| Umicore | Euronext Brussels:UMI | unknown (-) | high-purity-indium-6n-7n | keep_flagged | High-purity indium and germanium products (engine context) | https://www.umicore.com |
| PVA TePla AG | XETRA:TPE.DE | unknown (-) | inp-polycrystal-synthesis-furnaces | keep_flagged | KRONOS VGF crystal growth systems (100-150 mm InP) and, per analyst notes, InP synthesis systems. | https://www.edisongroup.com/research/strong-order-momentum-continues/bm-3035 |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | semiconductor-grade-isostatic-graphite | keep_flagged | Ultra-high-purity isostatic graphite for semiconductor use (per market reports) | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Mersen | Euronext Paris:MRN | unknown (-) | semiconductor-grade-isostatic-graphite | keep_flagged | Isostatic and extruded graphite, US plant Columbia TN, semiconductor focus | https://www.mersen.com/en/news-and-events/mersen-inaugurates-graphite-manufacturing-capacities-usa |
| Fangda Carbon New Material | SSE:600516 | unknown (-) | semiconductor-grade-isostatic-graphite | keep_flagged | Ultra-high-purity isostatic graphite; claims 6N batch supply to SiC/Si semiconductor makers, substituting imports | https://stock.10jqka.com.cn/20260917/c680008865.shtml |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 | unknown (-) | semiconductor-grade-isostatic-graphite | keep_flagged | Isostatic ultrafine graphite, 10,000 t/yr line, semiconductor and PV uses | https://www.chyxx.com/industry/1224709.html |
| Entegris (POCO) | Nasdaq:ENTG | unknown (-) | semiconductor-grade-isostatic-graphite | keep_flagged | POCO premium graphite for EDM, glass, other uses; semiconductor use implied | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Chugai Ro Co., Ltd. | TSE:1964 | unknown (-) | cvd-sic-coating-furnaces | keep_flagged | Industrial furnaces including carbonizing, graphitizing and purification furnaces for carbon materials, 3,000 C+ ultra-h | https://chugai.co.jp/wp/wp-content/uploads/2021/07/highf/pdf/CR_HIGH_PERFORMANCE_ALLOYS_06.pdf |
| Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) | SZSE:000711 | unknown (-) | indium-itos-scrap-recycling | not_checked | Zinc-residue indium recovery (crude indium via Guizhou Hongtai); ITO target line in restart; planned indium recycling | https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-05-27/19ae335c-3aa9-412e-88a9-d7a7e1788ea5.PDF |
| JX Advanced Metals | TSE:5016 | unknown (-) | indium-itos-scrap-recycling | keep_flagged | Indium recovery from ITO scrap (US patent family 'Method for collection of valuable metal from ITO scrap', assignee not  | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8003065 |
| Mitsui Mining & Smelting | TSE:5706 | unknown (-) | indium-itos-scrap-recycling | keep_flagged | ITO targets and indium recycling (named in node seed; not verified) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf |
| Sumitomo Metal Mining | TSE:5713 | unknown (-) | indium-itos-scrap-recycling | keep_flagged | Indium refining and ITO target feed (seed list; not verified) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf |
| Korea Zinc | KRX:010130 | unknown (-) | indium-itos-scrap-recycling | keep_flagged | 99.99%+ indium ingot from zinc by-product at Onsan (primary, not scrap) | https://v.daum.net/v/4JVSH4IkXb |

## Makers by node

### L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules (`cpo-optical-engines`)

- Content per parent: Quantum-X switch: 144 ports at 800G (115 Tb/s). Spectrum-X SN6810: 128 ports and SN6800: 512 ports at 800G. Many optical engines and FAUs per switch (exact count unknown). A CPO module may need more than 100 active-alignment steps.
- Constraint: Optical engine yield, SiPh supply and CoWoS-class advanced packaging, which competes with AI accelerators (TrendForce). Equipment and qualified component lead times are 3-4 months, and Taiwan tool suppliers are adding shifts.
- Substitution: High-density pluggables (1.6T/3.2T) and NPO. Adoption is gated by serviceability and yield.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| POET Technologies Inc. | Canada | Nasdaq / TSXV:POET | unknown | keep_flagged | Design and development company with early-stage production through subsidiaries  |  |

### L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) (`fiber-cabling-connectivity`)

- Content per parent: Unknown per GPU. Thousands of fibers per row; bend-insensitive fiber is used inside buildings.
- Constraint: Fiber supply short by 180M fiber-km in 2026, prices up 2.8x to >5x, shortage through 2028. New ferrule formats have few makers, and second-source agreements were only signed in Feb 2026.
- Substitution: Multicore and hollow-core fiber are emerging. Connector formats can be swapped but the fiber cannot.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Optical Cable Corporation | US | Nasdaq:OCC | unknown | keep_flagged | US micro-cap downstream cabler. It buys fiber, so it is exposed to the fiber sho |  |

### L1 Optical circuit switches (OCS) (`optical-circuit-switches`)

- Content per parent: An NxN MEMS switch needs 2N mirrors (about 600 for a 300x300 R300, by calculation). Each OCS also needs OCS-optimized transceivers with extra loss budget.
- Constraint: Few qualified vendors and specialized MEMS fabrication and packaging. Lumentum reports a backlog above $400M (Feb 2026) and says it is expanding manufacturing over coming quarters.
- Substitution: Electrical packet switches with more optics. Liquid-crystal and piezo alternatives exist from few vendors.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum Holdings Inc. | US | Nasdaq:LITE | unknown | keep |  | capacity_reservation Unnamed customer 2026-09 $100.0M (recorded as accrued A/R with an offsetting contract liability) |
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |

### L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) (`pluggable-transceivers`)

- Content per parent: About 4 transceivers per GPU (GB300, all 800G) and about 5 per GPU (Rubin, mixed 800G/1.6T), excluding spares (NADDOD estimate)
- Constraint: Module assembly scales in months (AOI went from [withheld] to a target of [withheld] units/month within 2026). The binding constraints are upstream: InP lasers, 3nm DSPs, Faraday rotators and InP substrates. Lumentum is reportedly sold out through 2028.
- Substitution: CPO and NPO replace switch-side pluggables from 2027-28. Copper (AEC/DAC) works only within a rack or row. LPO removes the DSP but not the lasers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Optoelectronics, Inc. | US | Nasdaq:AAOI | [withheld] | keep |  | customer_investment Amazon (affiliate) 2025-03-13 Warrant for up to 7,945,399 shares at $23.6956 |
| Fabrinet | Cayman Islands (operations in Thailand) | NYSE:FN | unknown | keep |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| Lumentum Holdings Inc. | US | Nasdaq:LITE | unknown | keep |  |  |

### L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) (`cw-dfb-lasers`)

- Content per parent: Estimate: 1-2 per 800G SiPh DR8 (one CW split across 4 lanes), 2-4 per 1.6T; several to 16 per CPO ELS module (estimate).
- Constraint: TrendForce: long equipment lead times plus labor-intensive die-cutting and aging (burn-in) tests, much of it outsourced; 'the CW ecosystem is approaching a capacity crunch'. Top CW-DFB vendors hold ~74% of capacity. Uses the same InP substrate and epi supply as EMLs.
- Substitution: Low: every SiPh design needs an InP or III-V laser. Quantum-dot lasers and heterogeneous InP-on-Si are in development.
- Qualified makers: About 8-10 makers ship 70-100 mW CW DFBs in volume: Broadcom, Sumitomo Electric, Coherent, LandMark (epi) with LuxNet (back end), Lumentum, AOI, Yuanjie, Furukawa, plus GCS (70 mW) and Shijia (small batch). Far fewer are qualified at 300-400 mW for CPO external laser sources: Coherent and AOI are sampling. Entrants: MACOM (75 mW production late 2027, CW market targeted for 2028), Sivers (DFB arrays), and Aeluma (quantum-dot lasers, development stage). Mitsubishi Electric is unverified for CW.
- Concentration: High. Broadcom, Sumitomo, Coherent and LandMark/LuxNet hold about 74% of CW-DFB capacity (TrendForce). Equipment lead times and burn-in labor limit expansion. Chinese suppliers are taking large orders: Yuanjie got a RMB1.744B order from 'customer B' in Nov 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yuanjie Semiconductor Technology (源杰科技) | China | SSE STAR:688498.SS | [withheld] | keep | leading Chinese merchant; fast-rising challenger | purchase_order Customer B (undisclosed) 2026-11-13 RMB1.744B (excl. tax) |
| LandMark Optoelectronics (聯亞光電) | Taiwan | TPEx:3081.TWO | [withheld] | keep_flagged | leader in merchant CW epi (part of the 74% top group with LuxNet) | supply_agreement Large US data-center customer (unnamed) |
| Applied Optoelectronics | US | NASDAQ:AAOI | [withheld] | keep | challenger; mostly captive, for its own transceivers | customer_investment Amazon 2025-03-13 warrant for 7,945,399 shares at $23.6956; award Texas Semiconductor Innovation Fund 2026-04-29 $20,852,518; prepayment Yun |
| Broadcom | US | NASDAQ:AVGO | unknown | keep | leader (top CW-DFB capacity) |  |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | leader |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | leader | customer_investment NVIDIA 2026-03-02 $2B equity |
| LuxNet Corporation (華星光通) | Taiwan | TPEx:4979.TWO | unknown | keep_flagged | part of the top-4 CW group (with LandMark) |  |
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep | major |  |
| GCS Holdings (環宇-KY) | Taiwan / US (Torrance, CA InP fab) | TPEx:4991.TWO | unknown | keep_flagged | niche / entrant | supply_agreement InP substrate suppliers (unnamed) |
| Henan Shijia Photons Technology (仕佳光子) | China | SSE STAR:688313.SS | unknown | keep_flagged | entrant |  |
| Furukawa Electric | Japan | TSE:5801.T | unknown | keep | challenger |  |
| MACOM Technology Solutions | US | NASDAQ:MTSI | unknown | keep_flagged | entrant; targeting the CW market in 2028 |  |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | Sweden / UK | Nasdaq Stockholm:SIVE.ST | unknown | keep_flagged | niche | mou O-Net, Enablence 2026-03-17; other SemiNex 2026-08 $3.4M program; purchase_order Ayar Labs 2023-07 $1M |

### L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane (`eml-lasers`)

- Content per parent: 4 EMLs per 800G (4x200G); 8 per 800G DR8 (8x100G) or 1.6T DR8 (8x200G). Mitsubishi: four 200G EMLs make 800G, eight make 1.6T.
- Constraint: Three vendors hold 72% of supply. Nvidia has locked capacity, pushing lead times beyond 2027. Lumentum CEO says the EML gap exceeds 30%. New InP fab lines take 2-3 years, and Lumentum's new US 6-inch fab is not in mass production until mid-2028. Each wafer needs regrowth, e-beam or DTL gratings, facet coating and burn-in.
- Substitution: Partly: SiPh modulators with CW lasers, which moves the bottleneck to CW lasers. VCSELs only for short reach. TFLN for 400G/lane later.
- Qualified makers: About 5 makers ship 100G/200G-per-lane EMLs in volume to Western module makers: Lumentum, Broadcom, Mitsubishi Electric, Coherent and probably Sumitomo Electric. Source Photonics (now owned by DSBJ) says its 200G EML is in mass production. Yuanjie, Everbright and Accelink are in validation or small batches, with 200G volume targeted for late 2026 to 2027. Basis: TrendForce plus Chinese and Taiwanese trade press. Not covered: Hisense Broadband, HiSilicon and HGTech/Yunling, whose in-house EML capacity is unverified.
- Concentration: Very high. Lumentum, Broadcom and Mitsubishi hold about 72% (TrendForce, Jun 2026), and Mitsubishi alone is said to have about 50% of data-center EMLs. Nvidia has reserved capacity, and lead times run past 2027. On Nov 1, 2026 Lumentum signed a merger agreement with Marvell, which would move a top-3 EML maker under a DSP vendor.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yuanjie Semiconductor Technology (源杰科技) | China | SSE STAR:688498.SS | [withheld] | keep | challenger in EML; China's leading merchant InP laser-chip maker |  |
| Everbright Photonics / Changguang Huaxin (长光华芯) | China | SSE STAR:688048.SS | [withheld] | not_checked | entrant |  |
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep | leader; one of the top 3 with 72% combined EML share | customer_investment NVIDIA 2026-03-02 about $2B (2,876,415 Series A convertible preferred shares; $695/share per OPN); other Marvell Technology 2026-11-01; capa |
| Broadcom | US | NASDAQ:AVGO | unknown | keep | leader (top 3) |  |
| Mitsubishi Electric | Japan | TSE:6503.T | unknown | keep | leader; said to hold about 50% of data-center EMLs |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | major supplier | customer_investment NVIDIA 2026-03-02 $2B (7,788,161 shares at $256.80) |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | top 3 in combined EML plus CW-DFB capacity (55% with Broadcom and Lumentum) |  |
| Source Photonics (索尔思光电) | China / Taiwan fabs | subsidiary | unknown | keep_flagged | challenger; claimed to be the only Chinese-linked supplier of 200G EML to North  | other Dongshan Precision (Chaoyi Group HK) 2025-06 up to RMB5.935B including convertible bonds |
| Accelink Technologies (光迅科技) | China | SZSE:002281.SZ | unknown | keep_flagged | entrant / captive |  |
| LuxNet Corporation (華星光通) | Taiwan | TPEx:4979.TWO | unknown | keep_flagged | niche / entrant in EML |  |

### L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies (`fiber-arrays-fau`)

- Content per parent: About 1 FAU per SiPh pluggable (estimate); many per CPO switch, one or more per optical engine (estimate)
- Constraint: Sub-micron coupling tolerance, customer-specific qualification, and fast-rising CPO demand. TFC said 1.6T engine output was below plan in April 2026 because of individual material shortages.
- Substitution: Low within a design. Vendors can be second-sourced over months.
- Qualified makers: Fragmented passive supply. Qualified FAU and CPO fiber-attach makers with evidence: TFC (天孚通信 300394.SZ), Advanced Fiber Resources/Agix (300620.SZ), Hengdong Light (private), FOCI (3363.TWO), Corning (GLW). US Conec, Hakusan and Senko are known private players but no source was retrieved here. Naming note: 'T&S Communications' is 太辰光 (300570.SZ), a separate MPO/shuffle maker; 300394.SZ is TFC (Suzhou TFC Optical Communication). Roughly 6-10 qualified makers, with tight per-customer qualification.
- Concentration: Medium. Many vendors, but each module or CPO design qualifies one or two. For Innolight, the reported main FAU suppliers are Agix (AFR) and Hengdong Light. Short-term constraint: TFC's 1.6T engine output was limited by material shortages in 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Suzhou TFC Optical Communication (天孚通信) | China (Thailand capacity) | SZSE ChiNext:300394.SZ | unknown | keep_flagged | leader in China passives and optical engines |  |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | China | SZSE ChiNext:300620.SZ | unknown | keep_flagged | main FAU supplier to Innolight (reported) |  |
| Hengdong Light (珩东光) | China | private | unknown | not_checked | gaining FAU share |  |
| FOCI Fiber Optic Communications (上詮) | Taiwan | TPEx:3363.TWO | unknown | keep | niche leader in SiPh connectors |  |
| Corning | US | NYSE:GLW | unknown | keep_flagged | major | customer_investment NVIDIA 2026-05-06 |
| Henan Shijia Photons (仕佳光子) | China | SSE STAR:688313.SS | unknown | keep_flagged | niche |  |

### L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules (`laser-submounts-ceramic-packages`)

- Content per parent: Estimate: 1 submount per laser die (chip-on-submount), and 1 ceramic or metal-ceramic package per hermetic TOSA, ROSA or external laser source module
- Constraint: Unverified this run. High-power 300-400 mW CW and external laser source designs need high-thermal-conductivity submounts and hermetic packages, and HTCC ceramic package makers are few (Kyocera, Niterra/NTK, Sinopack). The only sourced fact is that Broadcom's 10-K lists ceramic packages among the materials its fiber-optic laser manufacturing relies on. Needs web or trade-press confirmation of tightness.
- Substitution: Silicon or glass submounts for lower-power dies; non-hermetic packaging for some SiPh designs

### L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO (`micro-optics-lenses`)

- Content per parent: Estimate: 2-8 lens elements or arrays per module
- Constraint: Chinese press lists silicon lenses among upstream bottlenecks. One analysis says capacity is limited by cleanrooms, imported equipment and optical-grade silicon, with a gap above 40% (source unclear). New suppliers need 3-6 months of qualification to meet consistency specs.
- Substitution: Moderate: glass molded lenses vs silicon lenses vs WLO, but each change needs requalification.
- Qualified makers: Few qualified volume suppliers for transceiver coupling lenses: Lante Optics is the incumbent; Union Optech is qualifying (3-6 months); Himax WLO targets CPO with FOCI. Not verified in this pass: Focuslight/SUSS MicroOptics, Enplas, AAC, Crystal-Optech, Tengjing, Hoya, Sumita, and silicon-lens makers. LightPath makes molded aspheres but reports almost no datacom activity.
- Concentration: Moderate-high. Silicon lenses are listed among upstream bottlenecks; one analysis cites a gap above 40% (source unclear). Requalification of 3-6 months slows new entrants.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lante Optics (蓝特光学) | China | SSE STAR:688127.SS | unknown | keep_flagged | incumbent leader (per Chinese press) |  |
| Union Optech (宇瞳光学) | China | SZSE ChiNext:300790.SZ | unknown | keep_flagged | challenger (qualifying) |  |
| Himax Technologies | Taiwan | Nasdaq:HIMX | unknown | keep_flagged | challenger |  |
| LightPath Technologies | US | Nasdaq:LPTH | unknown | keep_flagged | niche; no evidence of datacom transceiver supply |  |

### L2 OCS MEMS mirror arrays and 2D fiber collimator arrays (`ocs-mems-mirror-arrays`)

- Content per parent: 2N mirrors per NxN switch (e.g. about 600 for a 300x300); 2 collimator arrays per switch (estimate)
- Constraint: Specialized MEMS fabrication and hermetic packaging, mostly in-house at Lumentum and Google. External suppliers not identified.
- Substitution: Liquid-crystal (Coherent) or piezo (Polatis) switching engines.
- Qualified makers: Effectively 1 verified volume maker of OCS MEMS mirror arrays: Lumentum, in-house. Google reportedly builds in-house (not verified). No merchant supplier of 2D MEMS mirror arrays or matched 2D collimator arrays was found: SEC full-text 'MEMS mirror' returned only a LiDAR filer and 'fiber collimator' returned nothing. Competing engines: liquid crystal (Coherent) and piezo beam steering (Polatis).
- Concentration: Extreme (captive). Lumentum's OCS revenue passed $108M in the quarter to Sep 26, 2026, with manufacturing expansion planned. ficonTEC has orders for two automated OCS production lines from an unnamed leading Swiss customer, which suggests a piezo-based OCS ramp outside MEMS.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum | US | Nasdaq:LITE | unknown | keep_flagged | leader (captive) |  |
| Polatis (HUBER+SUHNER) | UK/Switzerland | SIX:HUBN.SW | unknown | not_checked | niche/substitute |  |

### L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) (`optical-dsps`)

- Content per parent: 1 per pluggable module; 0 for LPO
- Constraint: Broadcom/Marvell duopoly, TSMC 3nm capacity and yield, and about 2 years of customer qualification for new entrants. Reported 2026 gap of 3-4M units, widening to >20M in 2027.
- Substitution: LPO/LRO (no DSP or half DSP) and CPO (DSP-less engines next to the switch ASIC).
- Qualified makers: Volume 200G/lane (1.6T) PAM4 optical DSP suppliers: Broadcom (Taurus, 3nm) and Marvell (Ara, 3nm) dominate. Credo ships optical PAM4 DSPs. MaxLinear (Keystone/Rushmore) was not confirmed in this pass because no source was retrieved. Chinese in-house DSPs (e.g., HiSilicon) are unverified. So 2-3 qualified at 1.6T, all on TSMC.
- Concentration: Duopoly (Broadcom, Marvell) on TSMC 3nm. A Nomura expert call puts the gap at 3-4M units in 2026, widening to more than 20M in 2027. Qualification takes about 2 years. Marvell has agreed to merge with Lumentum (Nov 2026), and Nvidia (preferred stock), Google (warrant) and Amazon (warrant) all hold financial stakes in Marvell.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadcom | US | NASDAQ:AVGO | unknown | keep_flagged | leader |  |
| Marvell Technology | US | NASDAQ:MRVL | unknown | keep | leader | customer_investment NVIDIA 2026-03-31; customer_investment Google 2026-08-18; customer_investment Amazon 2025-12-02; other Lumentum Holdings 2026-11-01 |
| Credo Technology Group | US / Cayman | NASDAQ:CRDO | unknown | keep | challenger |  |

### L2 Free-space optical isolators (`optical-isolators`)

- Content per parent: Estimate: 1-2 per single-mode module, or 1 per laser path or array
- Constraint: Isolators are reported as a bottleneck for 800G/1.6T capacity because Faraday rotators are short. Isolator makers prepay to lock rotator capacity for 2026-27, and prices are up about 50%.
- Substitution: Hard: on-chip isolators are not production-ready. Some SiPh designs reduce the count.
- Qualified makers: Faraday rotators and isolator cores: about 2 dominant sources (Coherent/II-VI and GRANOPT). Free-space isolator assembly has more makers, mostly Chinese. The node brief lists Henan Xinyu Guangke, Fujian Castech (002222.SZ), Shin-Etsu Chemical (4063.T) and Kyocera (6971.T); none were re-verified here because web search ran out and SEC full text has no 'optical isolators' maker hits.
- Concentration: Very high at the Faraday rotator garnet level. Isolators are reported as an 800G/1.6T capacity bottleneck. Isolator makers prepay to lock 2026-27 rotator capacity, and prices are up about 50% per the node brief.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent | US | NYSE:COHR | unknown | keep | leader (with GRANOPT, dominates per Chinese press) |  |
| GRANOPT | Japan | private | unknown | not_checked | leader (co-dominant with Coherent) |  |

### L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs (`photodetectors`)

- Content per parent: One per lane: 4-8 per module (estimate)
- Constraint: Shares InP epi and fab capacity with lasers, and 200G PDs need new qualification. Less acute than lasers.
- Substitution: Ge-on-Si PDs inside SiPh receivers.
- Qualified makers: 200G/lane InP PIN PDs are volume-qualified at about 4-7 makers. Chinese press says only MACOM and Broadcom supply stably. Coherent, Lumentum and Mitsubishi Electric have released or sampled. WIN Semiconductors has been in volume since April 2026; GCS is entering volume with 2027 as its first full year. Chinese makers (Xifeng, Xinshengjie, Xilian) are sampling but have not passed volume reliability qualification. Ge-on-Si PDs come with SiPh foundry processes (Tower verified; others not checked). Epi suppliers: IntelliEPI, Visual Photonics.
- Concentration: Moderately high at 200G. PDs share InP substrate, epi and fab capacity with lasers; GCS cites InP substrate shortages limiting 2026 PD shipments. Hamamatsu and Kyoto Semiconductor not verified (web search budget ran out).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent | US | NYSE:COHR | unknown | keep | leader |  |
| MACOM Technology Solutions | US | Nasdaq:MTSI | unknown | keep | leader (one of two stable 200G PD suppliers per Chinese press) |  |
| Broadcom | US | Nasdaq:AVGO | unknown | keep | leader |  |
| Lumentum | US | Nasdaq:LITE | unknown | keep | leader |  |
| Mitsubishi Electric | Japan | TSE:6503.T | unknown | keep_flagged | leader (Japan) |  |
| WIN Semiconductors (穩懋) | Taiwan | TPEx:3105.TWO | unknown | keep_flagged | challenger (in volume since April 2026) |  |
| GCS Holdings (環宇-KY) | Taiwan/US | TPEx:4991.TWO | unknown | keep_flagged | challenger | supply_agreement InP substrate suppliers (unnamed) 2026-11-03 |
| IntelliEPI (英特磊) | Taiwan | TPEx:4971.TWO | unknown | keep_flagged | epi supplier (niche) |  |
| Visual Photonics Epitaxy (全新) | Taiwan | TWSE:2455.TW | unknown | keep_flagged | epi supplier |  |
| Tower Semiconductor | Israel | Nasdaq:TSEM | unknown | keep_flagged | leader (SiPh foundry) |  |
| Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) | China | unknown | unknown | not_checked | entrants; sampling, not yet through volume reliability qualification |  |

### L2 Silicon photonics PICs and foundry capacity (`siph-pics`)

- Content per parent: 1 PIC per SiPh pluggable; one or more per CPO optical engine (estimate)
- Constraint: Few volume foundries. Tower has $1.3B of 2027 SiPho revenue contracted, $290M of prepayments, and its new 300mm Japan capacity is not ready until Q4 2027. Yole cites SiPh foundry yield and known-good-die testing as bottlenecks.
- Substitution: EML-based designs (also constrained); TFLN or InP PICs for 400G/lane.
- Qualified makers: Volume SiPh foundries for 800G/1.6T: Tower (largest), GlobalFoundries (including AMF Singapore), TSMC (COUPE in production), STMicroelectronics (PIC100 300mm HVM for hyperscalers), and UMC (first mass-production wafers Jul 2026; qualified by a top-tier cloud customer per Counterpoint). Intel claims high-volume 300mm InP-on-SiPh capability. Samsung has entered. X-FAB volume photonics from 2028. SilTerra has done a PDK tapeout. Everbright's 8-inch line opens around end-2026. So 5-6 qualified volume sources today.
- Concentration: High. Foreign brokers estimate Tower holds at least 50% share. Capacity is booked through prepaid reservations: Tower $290M of prepayments with reservations through 2028, and ST capacity backed by long-term reservations. Upstream, all depend on Soitec 300mm photonics-SOI.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Tower Semiconductor | Israel | NASDAQ / TASE:TSEM | unknown | keep | leader (foreign brokers estimate ≥50% share) | prepayment Largest SiPho customers (unnamed) 2026-05-13 $290M received; supply_agreement SiPho customers (unnamed) 2026-05-13 $1.3B of 2027 revenue (minimum com |
| GlobalFoundries (incl. AMF Singapore) | US / Singapore | NASDAQ:GFS | unknown | keep | leader / #2 |  |
| TSMC | Taiwan | TWSE / NYSE:2330.TW | unknown | keep_flagged | leader-scale entrant |  |
| STMicroelectronics | France / Italy | NYSE / Euronext Paris:STM | unknown | keep | challenger, in HVM | capacity_reservation Hyperscalers / module customers (unnamed) 2026 |
| United Microelectronics (UMC) | Taiwan / Singapore | TWSE / NYSE:UMC | unknown | keep | new entrant in volume | purchase_order SILITH 2026-07 Initial PIC orders up to about 10,000 wafers (press report); other imec 2025-12-08 |
| Intel | US | NASDAQ:INTC | unknown | keep_flagged | claims to be the only high-volume 300mm InP-on-SiPh source |  |
| Samsung Electronics (Foundry) | Korea | KRX:005930.KS | unknown | keep_flagged | entrant |  |
| X-FAB Silicon Foundries | Belgium / Germany | Euronext Paris:XFAB.PA | unknown | keep_flagged | niche; volume photonics production expected from 2028 |  |
| Everbright Photonics / Xingyao Photonics (星钥光子) | China | subsidiary | unknown | not_checked | entrant |  |

### L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane (`tfln-modulators`)

- Content per parent: Estimate: 1 modulator array per 400G/lane module (from 2027+)
- Constraint: Foundry readiness and LNOI wafer supply chain maturity; few volume fabs.
- Substitution: SiPh MZMs at 400G/lane, InP EMLs, or plasmonic and polymer modulators.

### L2 Micro thermoelectric coolers (TEC) (`thermoelectric-coolers`)

- Content per parent: About 1 per EML-based module; SiPh CW designs vary (estimate)
- Constraint: Moderate. Few volume micro-TEC makers. Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity; a Chinese vendor cites single-point supply risk.
- Substitution: Uncooled lasers in some SiPh designs.
- Qualified makers: Verified in this pass: 3 datacom micro-TEC sources (Ferrotec, KELK, Coherent). The node brief also lists Phononic, Tark Thermal Solutions, Sheetak (private) and Guangdong Fuxin (688662.SS); these were not re-verified because web search ran out and SEC full text found only Coherent. Estimate: 5-8 qualified micro-TEC makers worldwide.
- Concentration: Moderate-high. Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity. A Chinese vendor cites single-point supply risk (node brief). Uncooled SiPh lasers are a partial substitute.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ferrotec Holdings | Japan | TSE:6890.T | unknown | keep_flagged | leader |  |
| KELK | Japan | subsidiary | unknown | not_checked | leader |  |
| Coherent | US | NYSE:COHR | unknown | keep | leader |  |

### L2 TIAs and laser/modulator drivers (`tia-drivers`)

- Content per parent: Roughly 1-2 multi-channel TIAs plus 1-2 drivers per module (estimate)
- Constraint: Moderate. Depends on SiGe BiCMOS foundry capacity (Tower and GF are also filling SiPh), and 200G/lane parts need requalification.
- Substitution: Integration into DSP or CMOS for LPO and CPO.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MACOM Technology Solutions Holdings, Inc. | US | Nasdaq:MTSI | unknown | keep |  | customer_investment IQE plc 2026-05-28 GBP30.0M ($40.4M) equity (~12%) plus a GBP15.0M ($20.2M) convertible loan note |
| Marvell Technology, Inc. | US | Nasdaq:MRVL | unknown | keep |  |  |

### L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) (`vcsels`)

- Content per parent: 8 per 800G SR8 (estimate, one per lane)
- Constraint: Lower than InP. GaAs supply is broader, but 200G VCSELs are still in development and China requires export permits for GaAs wafers too.
- Substitution: Single-mode SiPh or EML links are replacing multimode at 200G/lane.

### L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) (`faraday-rotator-garnet`)

- Content per parent: 1 rotator chip per isolator
- Constraint: Concentrated: Coherent and Granopt dominate, and Coherent reportedly stopped direct external sales in 2025. Rare earths for SGGG come almost entirely from China, which caused Granopt production cuts from Jan 2026. A furnace restart takes about 6 months. Rotator prices are up about 50%. New capacity arrives in 2H FY2026-27 (Oxide) and by FY2027 (Granopt 3x).
- Substitution: Very low in the near term.
- Qualified makers: About 5 makers. Coherent (mostly captive; reported to have stopped direct external sales in 2025) and Granopt (SMM 51% / MGC 49%) dominate. Oxide Corp (6521.T) is expanding. Fujian Castech (rotators about 1% of its revenue) and Senyi Quantum (private, Xiamen) are smaller. Shin-Etsu Chemical is a legacy source, unverified in this pass. SGGG substrate supply runs through SMM Precision and depends on Chinese rare earths.
- Concentration: Very high. Two makers dominate merchant supply and Coherent mostly supplies itself. Granopt cut output from Jan 2026 because of delays in Chinese rare-earth approvals. Restarting a furnace takes about 6 months, and rotator prices are up about 50%. New capacity: Oxide in 2H of FY ending Feb 2027 (plus ¥0.841B added Oct 2026), and Granopt 3x by end FY2027.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Granopt | Japan | private | unknown | not_checked | leader (duopoly with Coherent) |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep_flagged | leader, largely captive |  |
| Oxide Corporation | Japan | TSE Growth:6521.T | unknown | keep | challenger |  |
| Fujian Castech Crystals (福晶科技) | China | SZSE:002222.SZ | unknown | keep_flagged | niche |  |
| Senyi Quantum (森意量子) | China (Xiamen) | private | unknown | not_checked | niche, expanding; top supplier to Henan Xinyu (isolator maker) |  |

### L3 GaAs substrates (6-inch, for VCSELs) (`gaas-substrates`)

- Content per parent: Unknown; a 6-inch wafer carries tens of thousands of VCSEL dies (estimate)
- Constraint: Moderate. GaAs from China also needs export permits (AXT's three product families). Non-China supply is broader.
- Substitution: Low for VCSELs; SiPh or EML displace multimode links.

### L3 Germanium tetrachloride (GeCl4), fiber-optic grade (`germanium-tetrachloride`)

- Content per parent: Unknown per km. Fiber preform making consumes about 30-35% of global germanium.
- Constraint: China controls about 60-68% of germanium supply and requires licenses; Chinese exports were reportedly near zero in April 2026. Ge prices outside China are $2,500-6,500/kg. Tetrachloride-specific trade data is thin.
- Substitution: Pure-silica-core fiber (fluorine-doped cladding) for some types; recycling.
- Qualified makers: Fiber-grade GeCl4 makers are very few. In the West it is essentially Umicore: germanium refining in Belgium, and an Oklahoma facility (very likely Umicore's Quapaw site) that makes GeCl4 for US fiber makers. In China: Yunnan Lincang Xinyuan Germanium, Yunnan Chihong Zn&Ge, and probably Vital Materials (unverified). Upstream germanium: China about 80-82% of refined output, Teck Trail about 11%, plus Umicore and PPM Pure Metals (Germany). Concentration is extreme, and tetrachloride-specific trade data is thin.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) | China | SZSE:002428 | [withheld] | not_checked | Major Chinese producer |  |
| Umicore | Belgium/US | Euronext Brussels:UMI | unknown | keep_flagged | Main western germanium refiner and GeCl4 supplier |  |
| Yunnan Chihong Zinc & Germanium | China | SSE:600497 | unknown | not_checked | Major Chinese producer |  |
| PPM Pure Metals | Germany | private | unknown | not_checked | Small ex-China producer |  |
| Ramaco Resources (Brook Mine, prospective) | US | Nasdaq:METC | unknown | not_checked | Prospective |  |
| Teck Resources Ltd (Trail Operations / Red Dog) | Canada / US (Alaska) | NYSE / TSX:TECK / TECK.B | unknown | drop |  |  |

### L3 High-purity gallium (6N-7N) (`high-purity-gallium`)

- Content per parent: Unknown per wafer
- Constraint: China makes about 99% of refined gallium. The ban on exports to the US is suspended only to Jan 27, 2027, and licensing still applies. Western refinery projects start 2027-28.
- Substitution: Recycling. No substitute element in III-V epi.
- Qualified makers: Refined high-purity gallium: about 340 t/yr of world capacity and about 320 t produced in 2024. Per the Ramaco TRS, the principal refined producers are in China (dominant), Canada (5N Plus), Japan, Slovakia and the US (one unnamed New York refiner). Primary low-purity gallium is about 99% Chinese. My estimate of ex-China merchant 6N-7N sellers is 4-6: 5N Plus, DOWA, Sumitomo Chemical, Indium Corp, the Slovak producer and the NY refiner; the Japanese names are not verified this run. AXT is the only US-listed 6N/7N seller I found, and it refines in China. New western primary supply comes 2027-28 and later: Alcoa Wagerup (up to 100 t/yr, final investment decision July 2026), Korea Zinc Crucible in Tennessee (about 54 t/yr), ATALCO in Louisiana (up to 50 t/yr), METLEN in Greece (50 t/yr target) and Rio Tinto/Indium Corp in Quebec (pilot). Concentration: extreme at the primary stage (China), high at the 6N-7N stage.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (via China subsidiaries Nanjing JinMei Gallium, ChaoYang JinMei Gallium, MaAnShan JinMei Gallium, ChaoYang ShuoMei High Purity Semiconductor Materials) | US (production in China) | Nasdaq:AXTI | unknown | not_checked | Niche, vertically integrated (substrates plus raw materials). Sales of refined g | capacity_reservation Lumentum Operations LLC 2026-07-26 $87M of deposits ($43.5M within 30 business days; $43.5M on terms set in 2028), applied as shipment cred |
| 5N Plus | Canada | TSX:VNP | unknown | keep_flagged | One of the few ex-China refined gallium producers |  |
| Atlantic Alumina (ATALCO) | US (Gramercy, Louisiana) | private | unknown | not_checked | Announced project |  |
| Rio Tinto with Indium Corporation (Quebec gallium pilot) | Canada (Quebec) | NYSE/LSE/ASX:RIO | unknown | not_checked | Pilot, target 2027 |  |
| Indium Corporation | US | private | unknown | not_checked | Niche western refiner |  |
| DOWA Holdings (DOWA Electronics Materials) | Japan | TSE:5714 | unknown | keep_flagged | Main Japanese refiner (unverified this run) |  |
| Sumitomo Chemical | Japan | TSE:4005 | unknown | keep_flagged | unknown |  |
| Nichia Corporation | Japan | private | unknown | not_checked | Captive or niche |  |

### L3 MOCVD-grade phosphine and arsine (`hydride-gases`)

- Content per parent: Unknown per run
- Constraint: Low to moderate. Several qualified industrial-gas makers; purity drives InP mobility and laser yield.
- Substitution: TBP and TBAs liquid precursors (niche).

### L3 High-purity indium (6N-7N) and InP polycrystalline feedstock (`indium-and-inp-polycrystal`)

- Content per parent: Estimate: about 10 g of indium in a polished 3-inch, 600-um InP wafer (InP is ~79% In by mass), several times that before growth and slicing losses
- Constraint: Indium is a by-product of zinc refining and cannot be scaled on its own. China makes about 70% of world output, and customs scrutiny of indium exports tightened in June 2026. 6N indium rose from ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026).
- Substitution: Recycling of InP scrap and ITO; no substitute element.
- Qualified makers: Unknown for 6N-7N specifically. At least 5 ex-China producers (Korea Zinc, Young Poong, Teck, Nyrstar, plus Japanese refiners) plus Indium Corporation as a high-purity processor, but which of them hold qualifications at TMIn makers (Nouryon, JX, Nata) was not found.
- Concentration: By USGS 2025 estimates China makes about 760 t of roughly 1,000+ t of world refinery output, and South Korea (180 t) plus Japan (65 t) and Canada (40 t) make most of the rest. Korea Zinc alone is about 97 t. Concentration is high and rising, because China controls InP exports (since Feb 2025) and tightened scrutiny of indium metal in June 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Korea Zinc Co., Ltd. | South Korea | KRX:010130 | [withheld] | keep_flagged | Largest non-Chinese refiner; Young Poong is the other Korean producer. |  |
| DOWA Holdings (Dowa Metals & Mining) | Japan | TSE:5714 | [withheld] | not_checked |  |  |
| Indium Corporation | US | private | unknown | not_checked | leading Western refiner | other Rio Tinto 2026-02-19 |
| AXT Inc. raw-material subsidiaries | China | subsidiary | unknown | not_checked | captive / merchant |  |
| Teck Resources Ltd (Trail Operations) | Canada | NYSE / TSX:TECK / TECK.B | unknown | keep_flagged | One of the few non-Chinese primary indium producers. Corporate status after the  |  |
| Young Poong Corp. (Seokpo smelter) | South Korea | KRX:000670 | unknown | keep_flagged |  |  |
| Nyrstar (Auby, France; Port Pirie, Australia) | France / Australia | private | unknown | not_checked |  |  |
| Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) |  | unknown | unknown | not_checked |  |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | drop |  |  |

### L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) (`inp-epiwafers`)

- Content per parent: 1 epi wafer per device wafer; EMLs need extra butt-joint and regrowth steps
- Constraint: MOCVD tool backlogs, substrate allocation, and long qualification (over 2 years for InP foundry capacity, per a sponsored DCF article). IntelliEPI says substrate shortages cut its InP epi output in 2H25.
- Substitution: In-house epi at large laser makers; merchant epi is hard to switch once qualified.
- Qualified makers: Merchant InP laser/PD epi suppliers: IQE (UK), LandMark (TW), IntelliEPI (TW) and Sumitomo Chemical (JP, 4-inch volume from Aug 2026). Visual Photonics Epitaxy is unverified. Most EML/CW epi is grown in-house by Lumentum, Broadcom, Coherent, Mitsubishi, Sumitomo Electric and AOI (MBE/MOCVD per its 10-Q). So about 4 merchant suppliers.
- Concentration: High for merchant supply. LandMark dominates merchant CW epi. IQE is tied up with Tower and MACOM. Substrate allocation limits output: IntelliEPI's 2H25 InP epi output was cut by Chinese export controls.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IQE plc | UK | LSE AIM:IQE.L | unknown | keep_flagged | leading merchant epi house | customer_investment MACOM 2026-05 £30.0M ($40.4M) for about 12% new shares plus a £15.0M ($20.2M) 5-year zero-coupon convertible loan note; supply_agreement Tow |
| Applied Optoelectronics (in-house) | US | NASDAQ:AAOI | [withheld] | keep | captive |  |
| IQE plc | UK | LSE AIM:IQE.L | [withheld] | keep | leading merchant epi house | customer_investment MACOM 2026-05 £30.0M ($40.4M) for about 12% new shares plus a £15.0M ($20.2M) 5-year zero-coupon convertible loan note; supply_agreement Tow |
| IntelliEPI (英特磊) | Taiwan / US (Richardson, TX) | TPEx:4971.TWO | unknown | keep_flagged | niche / challenger |  |
| Sumitomo Chemical | Japan | TSE:4005.T | unknown | keep | entrant at volume |  |

### L3 Indium phosphide (InP) substrates, 2- to 6-inch (`inp-substrates`)

- Content per parent: Estimate: a 3-inch wafer yields thousands of laser dies before yield. Coherent says 6-inch gives more than 4x the devices of 3-inch at less than half the cost.
- Constraint: Three makers hold about 80-90% of supply (Sumitomo, AXT, JX). China has required export permits since Feb 2025, and AXT calls permits its biggest challenge. Lead times are 24-40 weeks and 6-inch prices are up sharply. New crystal-growth capacity takes 18 months to several years: JX's new capacity arrives after 2028, and Yunnan Xinyao's project reaches full output in 2H27.
- Substitution: None for InP lasers. Heterogeneous InP-on-Si and 6-inch migration reduce substrate area per device.
- Qualified makers: Qualified merchant InP substrate makers: Sumitomo Electric, AXT/Tongmei and JX Advanced Metals (about 90% combined). Smaller: Freiberger (4-inch commercial; about 6-inch in R&D) and Yunnan Germanium/Xinyao (AOI LTA from 2027). AXT also lists Vital and CCTC as substrate competitors. Entrants: Wuhan Tianyuan/Zhongxun (no revenue as of 1H26). So 3 at scale and 2-3 more.
- Concentration: Very high. AXT plus Sumitomo hold about 80% and JX about 10% (Reuters). AXT and Yunnan Xinyao ship from China and need export permits. AXT says permits are its biggest challenge and it has a backlog awaiting permits. Customers are prepaying: Lumentum $87M, Coherent $22.3M, Casela about $25.4M, and AOI up to $40M to Yunnan Xinyao.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao | China | SZSE:002428.SZ | [withheld] | keep_flagged | challenger | supply_agreement Applied Optoelectronics 2026-11 2027 contract up to about $194.4M; 180k 4-inch wafers/yr (900k total) |
| AXT Inc. (Beijing Tongmei) | US / China (Beijing, Kazuo) | NASDAQ:AXTI | [withheld] | keep | leader (about 80% with Sumitomo) | capacity_reservation Lumentum 2026-07 $43.5M initial deposit plus $43.5M in 2028; prepayment Coherent 2026-07-02 $22,288,500; prepayment Casela 2026-Q2 about $2 |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep | leader (about 80% together with AXT) |  |
| JX Advanced Metals | Japan | TSE:5016.T | unknown | keep | #3 (about 10%) |  |
| Freiberger Compound Materials | Germany | private | unknown | not_checked | niche |  |
| Wuhan Tianyuan / Zhongxun Semiconductor | China | subsidiary | unknown | not_checked | entrant |  |
| Vital Materials (先导) | China | private | unknown | not_checked | unknown |  |

### L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) (`mocvd-precursors`)

- Content per parent: Not found. TMIn and phosphine are consumed in grams to kilograms per epi run, and precursor spend is a low single-digit percent of epiwafer cost (hypothesis; no source). Cost leverage is therefore small, but supply interruption stops epi.
- Constraint: Few qualified electronic-grade makers, and requalification is slow for laser epi. Indium cost passes through: JX raised TMIn/TEIn prices in June 2026. Nata's high-purity TMIn capacity is reportedly ~2 t/yr out of 5 t total.
- Substitution: Low once qualified.
- Qualified makers: Not found in any primary source. Engine map lists about 6 TMIn makers.
- Concentration: Few qualified makers for laser-grade TMIn (Nouryon, Nata, JX, Merck/EMD, UP Chemical/Yoke, plus a few private European). Phosphine/arsine are served by more industrial-gas makers. Chokepoint is upstream indium refining, not synthesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nouryon | Netherlands/US | private | unknown | not_checked | Leader in solid TMIn (prior knowledge) |  |
| Jiangsu Nata Opto-electronic Material | China | SZSE ChiNext:300346 | unknown | keep_flagged | China's leading MO-source maker |  |
| JX Advanced Metals | Japan | TSE:5016 | unknown | keep_flagged | Major large-cap supplier of TMIn/TEIn |  |
| Merck KGaA / EMD Electronics | Germany/US | XETRA:MRK | unknown | keep_flagged | Leader in the West |  |
| Air Liquide | France | Euronext Paris:AI | unknown | keep_flagged | Named principal western supplier |  |
| Entegris | US | Nasdaq:ENTG | unknown | keep_flagged | Uncertain for III-V MO sources |  |
| Albemarle | US | NYSE:ALB | unknown | keep_flagged | Bulk metal-alkyl producer; electronic-grade role uncertain |  |
| Dockweiler Chemicals | Germany | private | unknown | not_checked | Niche |  |
| UP Chemical (subsidiary of Jiangsu Yoke Technology) | South Korea | subsidiary | unknown | not_checked | unknown for TMIn/TMGa |  |
| Jiangsu Nata Opto-electronic Material (Nata, subsidiary Feiyuan Gas runs phosphine) | China | SZSE ChiNext:300346.SZ | unknown | not_checked | Largest China MO-source maker; already in the engine; claimed >80% domestic opti |  |
| Nouryon (HPMO business) | Netherlands/Sweden | private | unknown | not_checked | Historic leader in MO sources for LED/laser |  |
| Nippon Chemical Industrial | Japan | TSE:4092 | unknown | keep_flagged | Small-cap Japanese chemical firm feeding the P side of InP; announced expansion  |  |
| UP Chemical (Yoke Technology) | South Korea | subsidiary | unknown | keep_flagged | Korean precursor maker; parent Yoke Technology |  |
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | France/Germany-US/Japan | public | unknown | not_checked | Large caps, one line; Nippon Sanso Holdings (Matheson) is not in the engine's kn |  |

### L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) (`optical-fiber-preform`)

- Content per parent: Unknown per GPU; the 2026 shortfall is 180M fiber-km
- Constraint: Utilization 92%, inventory down to 1 month, preform expansion takes 18-24 months, and the shortage lasts through 2028.
- Substitution: None for fiber. Multicore fiber raises density per strand.
- Qualified makers: Estimate: 8-12 vertically integrated preform-to-fiber groups supply most of world volume. Verified in this pass: Corning, Fujikura, Sumitomo Electric, Furukawa/OFS, YOFC, Hengtong, ZTT and FiberHome. Not re-verified here: Prysmian, Sterlite/STL, Futong, LS Cable, Lightera branding, Shin-Etsu's merchant preform role. Bend-insensitive G.657.A2 data center fiber has a narrower qualified set: Corning, the three Japanese makers and the top Chinese makers. Upstream synthetic silica tube and cylinder supply for preforms is concentrated in Heraeus and Shin-Etsu (Corning in-house).
- Concentration: High and tightening. Preform is the binding upstream constraint: CRU says US BABA-compliant fiber is sold out for 2026 with lead times over 50 weeks. Utilization is 92% and inventory about 1 month. Chinese head makers (YOFC, Hengtong, ZTT, FiberHome) run preform and fiber at high utilization. G.657.A2 preform quotes rose about 550% and G.652D more than 180% vs early 2025. Preform expansion takes 12-24 months. A secondary summary says Fujikura's new capacity has no schedule and Furukawa's starts in 2H FY2028. A Chinese claim of CR5 above 75% is unverified. IPG Photonics makes preforms, but only for its own fiber lasers, not telecom; it is excluded.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Corning | US | NYSE:GLW | unknown | keep | leader (largest Western fiber maker) | customer_investment NVIDIA 2026-05-06 Warrant for up to 15M shares at $180 plus a pre-funded warrant for 3M shares; the engine's extraction saw $500M; supply_ag |
| Fujikura | Japan | TSE:5803.T | unknown | keep | leader (Japan's fastest-growing info-comm fiber business) |  |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep | leader |  |
| Furukawa Electric (incl. OFS) | Japan | TSE:5801.T | unknown | keep | leader |  |
| Yangtze Optical Fibre and Cable (YOFC) | China | SSE / HKEX:601869.SS / 6869.HK | unknown | keep | leader (China's largest preform/fiber maker) |  |
| Hengtong Optic-Electric | China | SSE:600487.SS | unknown | keep_flagged | leader (China top tier) |  |
| Zhongtian Technology (ZTT) | China | SSE:600522.SS | unknown | keep_flagged | leader (China top tier) |  |
| FiberHome Telecommunication Technologies | China | SSE:600498.SS | unknown | keep_flagged | China top tier |  |
| Heraeus Covantics (Heraeus Group) | Germany | private | unknown | not_checked | key upstream material supplier |  |
| Shin-Etsu Chemical | Japan | TSE:4063.T | unknown | keep_flagged | upstream supplier |  |

### L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (`pbn-crucibles`)

- Content per parent: 1 crucible per growth run; crucible life is limited, and patent literature cites about 10-15 uses before delamination
- Constraint: A consumable that scales directly with InP and GaAs ingot runs. Few high-purity CVD pBN makers, and AXT supplies its own growth plus the open market from a Chinese subsidiary (so export risk applies).
- Substitution: Quartz or graphite only for some processes; pBN is standard for VGF InP.
- Qualified makers: unknown; roughly 5-8 names appear in vendor reports, none verified as qualified for InP
- Concentration: Very concentrated for merchant high-purity pBN and thinly evidenced. Only one US filer (AXT) discloses pBN sales, via a Chinese consolidated subsidiary; other named makers (Shin-Etsu, Momentive, Morgan, Kennametal, Chinese privates) rest on vendor-report lists or a product page and are unconfirmed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (Beijing BoYu Semiconductor Vessel Craftwork Technology, consolidated) | US (production in China) | Nasdaq:AXTI | unknown | not_checked | Captive plus open market. Sales of pBN crucibles are rising on 'stronger market  |  |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | Japan/US | TSE:4063 | unknown | keep_flagged | Large-cap leader |  |
| CG Material | China | private | unknown | not_checked | Niche; may be a fabricator or reseller rather than a CVD producer |  |
| Xiamen Innovacera | China | private | unknown | not_checked | Niche |  |
| Momentive Technologies | US | private | unknown | not_checked | Historically a leader (ex-GE Advanced Ceramics) |  |
| Denka | Japan | TSE:4061 | unknown | keep_flagged | unknown |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged | Large cap, one line only. |  |
| Morgan Advanced Materials | UK | LSE:MGAM | unknown | keep_flagged | Mid cap UK advanced ceramics and carbon group; PBN would be a very small part of |  |
| Kennametal (Sintec Ceramics, PBN components) | US/Germany | NYSE:KMT | unknown | keep_flagged | Large industrial tools group; PBN immaterial to revenue. Worth a follow-up only  |  |
| Guojing New Material, Thermic Edge, CVT, Stanford Advanced Materials, CG Material |  | unknown | unknown | not_checked |  |  |

### L3 Photonics-SOI wafers (200/300mm) (`photonics-soi-wafers`)

- Content per parent: A small fraction of a 300mm wafer per PIC (hundreds of PICs per wafer, estimate)
- Constraint: Soitec holds about 95% share (UBS). Customers sign multi-year capacity reservations with deposits. Only France and Singapore are qualified; no new plant is needed until ~2029.
- Substitution: Bulk-Si SiPh processes and SiN platforms for some functions; other SOI makers would need long requalification.
- Qualified makers: Effectively 1 qualified volume supplier: Soitec, with an estimated 95% share (UBS) and Smart Cut 300mm photonics-SOI qualified in France and Singapore. Shin-Etsu Handotai and GlobalWafers supply SOI/Si wafers to foundries, but their photonics-SOI qualification is unverified. GF's 20-F says alternate SOI suppliers will not supply significant volume in the near term. Okmetic (owned by NSIG) and Simgui are unverified.
- Concentration: Extreme. Soitec holds about 95%, and customers sign multi-year capacity reservations with deposits. Soitec sees no new plant needed until about 2029. FY27 photonics-SOI revenue is guided at [withheld] FY26 (just over [withheld]). A >$300M figure appears only in an unverified secondary source.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Soitec | France / Singapore | Euronext Paris:SOI.PA | unknown | keep | dominant (about 95% per UBS) | capacity_reservation Photonics-SOI customers (unnamed) 2026-08 |
| Shin-Etsu Handotai (Shin-Etsu Chemical) | Japan | subsidiary | unknown | not_checked | possible second source (unverified) |  |
| GlobalWafers | Taiwan | TPEx:6488.TWO | unknown | keep_flagged | possible second source (unverified) |  |

### L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) (`cpo-advanced-packaging`)

- Content per parent: Estimate: one advanced-package integration flow per CPO switch package, with several optical engines (PIC/EIC stacks) per package
- Constraint: Competes with AI accelerators for CoWoS-class capacity (TrendForce, as cited in the CPO node). Only a few OSATs and foundries state CPO capability: TSMC COUPE, ASE (stated CPO processing capability) and Amkor (CPO in development). Volumes and qualification status are not disclosed.
- Substitution: In-house assembly at module makers or a pluggable or near-packaged optics fallback

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASE Technology Holding Co., Ltd. | Taiwan | NYSE / TWSE:ASX / 3711.TW | unknown | keep_flagged |  |  |
| Amkor Technology, Inc. | US | Nasdaq:AMKR | unknown | keep_flagged |  |  |

### L4 Precision die bonders and active-alignment / fiber-coupling equipment (`die-bonders-active-alignment`)

- Content per parent: Several bonding steps per module; more than 100 active-alignment steps per CPO module
- Constraint: CPO tool suppliers are adding shifts, and component delivery times are 3-4 months. TrendForce says the bottleneck is shifting from alignment accuracy to test speed. Few qualified high-volume vendors.
- Substitution: Passive alignment and self-aligned connectors (long term).
- Qualified makers: Precision photonics die bonders: about 4-6 vendors (MRSI/Mycronic, ASMPT, Palomar, Finetech, K&S for TCB; only MRSI and K&S verified here). Active alignment/fiber coupling: 10+ vendors. In 2024 the global top 3 in module coupling (Leishen, Liechi Intelligent, ficonTEC) held 56% (Guohai Securities). CPO-grade high-volume coupling is a smaller set: ficonTEC, Suruga Seiki with TOYO, Aerotech/Santec/Senko, and the Taiwan group (Allring, GMT) ramping into 2027.
- Concentration: Moderate. Chinese vendors deliver in 3-4 months versus 8-10 months for overseas high-end vendors, and the binding constraint is said to be skilled tuning engineers. Taiwan suppliers report order visibility to Q2 2027 and are expanding. TrendForce says the bottleneck is shifting to test speed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| RoboTechnik (ficonTEC) | China (ficonTEC in Germany) | SZSE ChiNext / HKEX:300757.SZ (A); H-share listed HKEX 2026-09-29 | [withheld] | keep_flagged | leader; top-3 global module coupling share in 2024 | purchase_order unnamed customer F and subsidiaries 2026-03-25 and 2026-04-02 about RMB850M of coupling equipment; purchase_order unnamed leading Swiss customer  |
| Mycronic (MRSI Systems) | Sweden | Nasdaq Stockholm:MYCR.ST | unknown | keep_flagged | leader in photonics die bonding |  |
| Suruga Seiki | Japan | unknown | unknown | not_checked | reported global #1 share in CPO coupling alignment platforms |  |
| TOYO Automation (東佑達) | Taiwan | public | unknown | keep_flagged | challenger |  |
| GMT Global (高明鐵) | Taiwan | public | unknown | keep_flagged | challenger |  |
| Allring Tech (萬潤) | Taiwan | TPEx:6187.TWO | unknown | keep_flagged | challenger |  |
| FitTech | Taiwan | unknown | unknown | not_checked | challenger |  |
| Hiwin Mikrosystem (大銀微系統) | Taiwan | TWSE:4576.TW | unknown | keep_flagged | component supplier to tool makers | purchase_order unnamed domestic SiPh inspection equipment maker 2026-08 repeat volume order (undisclosed) |
| Aerotech, Santec and Senko (PICAlign) | US / Japan | TSE (Santec); Aerotech and Senko private:Santec 6777.T | unknown | not_checked | challenger |  |
| Kulicke & Soffa | Singapore/US | Nasdaq:KLIC | unknown | keep_flagged | challenger (TCB for CPO; not an active-alignment specialist) |  |
| Leishen Technology (镭神技术) | China | unknown | unknown | not_checked | leader (top-3 global coupling share in 2024) |  |
| Liechi Intelligent (猎奇智能) | China | unknown | unknown | not_checked | leader (top-3 global coupling share in 2024) |  |
| Weijian Intelligent (微见智能) | China | unknown | unknown | not_checked | challenger (domestic mainstream) |  |
| Laile Optoelectronics (来勒光电) | China | unknown | unknown | not_checked | challenger (domestic mainstream) |  |
| Bozhon Precision (博众精工) | China | SSE STAR:688097.SS | unknown | keep_flagged | entrant |  |
| Colibri Technologies (科瑞技术) | China | SZSE:002957.SZ | unknown | keep_flagged | entrant |  |

### L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving (`facet-coating`)

- Content per parent: Every laser bar or die is coated
- Constraint: Specialized tools (Veeco Spector IBD is named tool of record) and bar-handling throughput. The labor-intensive die-cutting step is a known CW bottleneck.
- Substitution: Moderate. ECR sputtering or IAD e-beam, with requalification.
- Qualified makers: Veeco's Spector IBD is the named tool of record and Veeco calls itself 'a market leader' in ion beam deposition. Alternatives are Oxford Instruments IonFab (IBD), ECR sputtering (MES Afty, private), IAD e-beam coaters (Optorun, Shincron) and Scia Systems/4Wave (IBD, private); all of these are unverified this run. Bar cleaving and handling tools (e.g., Loomis, Dynatex, private) are also unverified. For high-power CW laser facets, concentration is high (1 dominant vendor plus 2-4 alternatives).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Veeco Instruments (Spector IBD) | US | Nasdaq:VECO | unknown | keep | Market leader in IBD and tool of record for laser facet coating | purchase_order Undisclosed InP optical-component manufacturers |
| Oxford Instruments (IonFab IBD) | UK | LSE:OXIG | unknown | keep_flagged | Challenger (unverified) |  |
| Optorun | Japan | TSE:6235 | unknown | keep_flagged | unknown |  |
| Shincron | Japan | private | unknown | not_checked | unknown |  |

### L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography (`grating-lithography`)

- Content per parent: Every DFB/EML wafer needs one grating write step (estimate)
- Constraint: E-beam throughput is low: one customer said the alternative was buying 'tens of e-beam tools'. Eulitha's backlog fills its capacity until mid-2028, with new capacity from Q1 2027. Vendors are few and mostly private.
- Substitution: Holographic or interference lithography (lower flexibility) and nanoimprint (unverified for volume).
- Qualified makers: E-beam direct write for DFB gratings: about 3-5 tool vendors (JEOL, Raith, Vistec, Elionix, Crestec), all with low throughput. High-throughput DTL: one vendor (Eulitha), sold out to mid-2028. Interference/holographic alternative: Ushio's tool goes on sale in spring 2027, plus in-house holographic setups.
- Concentration: High. Eulitha is the single DTL source and doubles capacity only from Q1 2027. Ushio frames the DFB shortage as caused by low e-beam productivity. Most e-beam vendors are private; JEOL is the only listed pure play verified here.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Eulitha | Switzerland | private | unknown | not_checked | leader/sole vendor of DTL |  |
| JEOL | Japan | TSE:6951.T | unknown | keep_flagged | leader in e-beam direct write |  |
| Ushio | Japan | TSE:6925.T | unknown | keep_flagged | challenger/substitute; sales from spring 2027 |  |
| Vistec Electron Beam | Germany | private | unknown | not_checked | niche |  |
| Raith | Germany | private | unknown | not_checked | niche; no 2026 DFB-specific orders found |  |
| Elionix | Japan | private | unknown | not_checked | niche |  |
| Crestec | Japan | private | unknown | not_checked | niche |  |

### L4 High-purity red/yellow phosphorus and 7N arsenic (`high-purity-red-phosphorus-arsenic`)

- Content per parent: Small mass per wafer; one MOCVD InP epi run consumes grams of phosphine; elemental P/As tonnage low (unquantified)
- Constraint: Nippon Chemical Industrial announced +60% high-purity red phosphorus capacity by FY2027, which hints demand pressure; arsenic 7N supply is China-heavy but not checked.
- Substitution: Lower-grade (5N) phosphorus/arsenic with in-house purification (Partial; adds cost and yield risk, vertical integration (AXT) is the real workaround); Alternative P/As sources for MOCVD, e.g. tertiarybutylphosphine/arsine alternatives (TBP, TBA) (Reduces phosphine/arsine use for safety but TBP/TBA still derive from the same elemental P/As; no true substitute for the element); Non-InP technologies (silicon photonics with external CW lasers, VCSEL on GaAs) (GaAs also needs arsenic; SiPh still needs InP lasers; no near-term elimination)
- Qualified makers: unknown
- Concentration: China-heavy for arsenic and red phosphorus; Japan (NCI, Furukawa Denshi) the main non-China supply; AXT is vertically integrated in China. Based on limited evidence.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Chemical Industrial Co., Ltd. | Japan | TSE:4092 | unknown | keep_flagged | Only non-Chinese maker identified with a stated 6N red phosphorus expansion, +60 |  |
| AXT Inc (raw material subsidiaries in China) | US/China | Nasdaq:AXTI | unknown | not_checked | Vertically integrated consumer of own arsenic; formed a new arsenic subsidiary |  |
| Furukawa Denshi (Furukawa group; exact parent not confirmed) |  | unknown | unknown | not_checked |  |  |
| Donghai Dongfang High-purity Electronic Material | China | private | unknown | not_checked |  |  |
| PPM Pure Metals (arsenic; Germany) | Germany | subsidiary | unknown | not_checked |  |  |
| Sichuan Western Minmetals / Emei Semiconductor Material / Shandong Humon / Haichen Optoelectronic / Jiangxi Deyi | China | private | unknown | not_checked |  |  |

### L4 Recycled ITO sputtering-target scrap (4N indium feed) (`indium-itos-scrap-recycling`)

- Constraint: Not researched. Display-target recycling is a known second feed in Japan, Korea and China, but I found no tonnage or filing in this pass.
- Substitution: Primary indium from zinc smelter by-product (Teck Trail, Korea Zinc Onsan, Chinese smelters) (Main alternative; 4N feed is fungible with scrap-derived indium, so scrap is a price-sensitive swing supplier, not a unique input.); Indium from zinc-residue / solid hazardous waste recovery (Chinese) (Operating at small scale (6.63 t crude in 2025 at one unit).); Non-indium transparent conductors (AZO, graphene, metal mesh) reduce ITO demand and future scrap (Partial, display-dependent; no effect on InP photonics feed.)
- Qualified makers: unknown
- Concentration: Unknown; recovery reported mainly in Japan and Korea (USGS), with Chinese entrants emerging.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Indium Corporation | US | private | unknown | keep_flagged |  |  |
| Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) | China | SZSE:000711 | unknown | not_checked | Speculative small cap; not yet a proven ITO scrap recycler |  |
| JX Advanced Metals | Japan | TSE:5016 | unknown | keep_flagged |  |  |
| Mitsui Mining & Smelting | Japan | TSE:5706 | unknown | keep_flagged |  |  |
| Sumitomo Metal Mining | Japan | TSE:5713 | unknown | keep_flagged |  |  |
| Korea Zinc | Korea | KRX:010130 | unknown | keep_flagged |  |  |
| Samsung Corning Advanced Glass | Korea | private | unknown | not_checked |  |  |
| SCI Engineered Materials | US | NASDAQ:SCIA | unknown | drop |  |  |

### L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) (`inp-etch-tools`)

- Content per parent: Multiple etch steps per laser wafer
- Constraint: Moderate. Specialty vendors; Samco reports record orders and a backlog more than doubled, driven by data-center optical devices.
- Substitution: Between qualified vendors, with requalification.
- Qualified makers: About 6-8 vendors. The specialist compound-semiconductor ICP vendors are Samco, Oxford Instruments Plasma Technology and Plasma-Therm (with Corial). Others are SPTS (KLA), ULVAC, Sentech and Lam/AMAT for silicon photonics. For wet processing, Veeco WaferEtch is named for InP laser manufacturing. Moderate concentration. Samco reports record orders and a doubled backlog from data-center optical devices.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Samco Inc | Japan | TSE Prime:6387 | unknown | keep_flagged | Niche specialist; record orders and a backlog more than doubled on data-center o |  |
| Oxford Instruments (Plasma Technology) | UK | LSE:OXIG | unknown | keep_flagged | Specialist leader in compound-semi R&D and pilot lines |  |
| Veeco Instruments (WaferEtch / WaferStorm wet processing) | US | Nasdaq:VECO | unknown | not_checked | Strong position in wet processing. Merger agreement with Axcelis (Sept 30, 2025) | other Axcelis Technologies 2025-09-30 |
| KLA (SPTS Technologies) | UK/US | subsidiary | unknown | not_checked | Broad specialty-semi vendor |  |

### L4 Laser burn-in, reliability and wafer-level burn-in systems (`laser-burn-in-test`)

- Content per parent: All laser dies go through burn-in (hours to days); SiPh wafers increasingly get wafer-level burn-in
- Constraint: Burn-in time limits throughput. TrendForce flags aging tests as a CW bottleneck. Aehr's lead SiPh customer keeps placing follow-on orders, and OpenLight placed its first production order in Dec 2026.
- Substitution: More racks (capital) or wafer-level burn-in instead of die-level.
- Qualified makers: Die-level and chip-on-carrier (CoC) burn-in has about 5-7 commercial vendors: Chroma, Lianxun, Yelo, MKS/Newport (ILX), Semight, plus in-house racks at laser makers. Wafer-level burn-in for SiPh wafers with integrated lasers has effectively one volume vendor (Aehr FOX-XP, self-described leader with repeat orders and a new OpenLight customer).
- Concentration: Moderate for CoC burn-in, with China's Lianxun ramping fast. Very high for SiPh wafer-level burn-in (Aehr). Citi expects Chroma's burn-in systems to contribute meaningfully from 2027.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aehr Test Systems | US | Nasdaq:AEHR | [withheld] | keep | self-described market leader in wafer-level burn-in for SiPh transceivers | purchase_order OpenLight Photonics 2026-12-01 complete FOX-XP production WLBI cell (undisclosed); purchase_order unnamed lead SiPh customer 2026-08-04 fully aut |
| Chroma ATE | Taiwan | TWSE:2360.TW | unknown | keep_flagged | leader (photonics test was about 37% of Q1 2026 sales) |  |
| Lianxun Instruments (联讯仪器) | China | SSE STAR:688808.SS | unknown | keep_flagged | challenger, #1 domestic (5.2% domestic share of optoelectronic device test equip |  |
| Yelo | UK | private | unknown | not_checked | niche |  |
| MKS Instruments (Newport / ILX Lightwave) | US | Nasdaq:MKSI | unknown | keep_flagged | niche/legacy |  |
| Semight | unknown (Japan listing on Ipros) | unknown | unknown | not_checked | niche |  |

### L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) (`mocvd-reactors`)

- Content per parent: Unknown wafers per tool per month
- Constraint: Essentially two Western vendors. Aixtron's equipment backlog is EUR549M with visibility into 2027, and Veeco took >$250M of InP-laser orders in one release. Tool install plus process qualification takes many months.
- Substitution: MBE for some structures; low otherwise.
- Qualified makers: Two Western production MOCVD suppliers shown to be qualified for InP optical laser production (Aixtron, Veeco). MBE: Riber and Veeco. No confirmed InP optical order for AMEC or Taiyo Nippon Sanso.
- Concentration: Two vendors dominate InP optical MOCVD (Aixtron about 70%, Veeco about 20%, both press estimates, unverified). Veeco is merging into Axcelis (close expected by end Q1 2027).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aixtron | Germany | Xetra:AIXA.DE | unknown | keep | leader, about 70% of InP MOCVD for optical communications (Chinese trade press) | purchase_order Lumentum 2026-05-19 multiple G10-AsP systems (value undisclosed); purchase_order Nokia 2026-11-24 repeat G10-AsP orders (undisclosed) |
| Veeco Instruments | US | Nasdaq:VECO | unknown | keep | challenger, about 20% of InP MOCVD (Chinese trade press) | purchase_order unnamed global optical laser maker 2026-03-02 multiple Lumina MOCVD and Spector IBD systems; purchase_order InP laser makers (unnamed) 2026-05 >$ |
| Riber | France | Euronext Growth Paris:RIB.PA | unknown | keep_flagged | niche (MBE alternative) | purchase_order unnamed European photonics maker (targets optical connectivity for AI data centers) 2025-12-29 two MBE 6000 production systems with services; pur |
| CVD Equipment Corp | US | Nasdaq:CVV | unknown | keep_flagged |  |  |
| Advanced Micro-Fabrication Equipment (AMEC) | China | SSE STAR:688012.SS | unknown | drop | challenger (domestic), focused on GaAs |  |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) | Japan | TSE:4091.T | unknown | drop |  |  |
| Axcelis Technologies | US | Nasdaq:ACLS | unknown | drop |  |  |

### L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) (`optical-module-contract-manufacturing`)

- Content per parent: 1 assembly flow per module (count of outsourced modules unknown)
- Constraint: Module assembly scales in months, but cleanroom buildings and trained precision-assembly labor take longer. Fabrinet's filings list capacity expansion (a new building at its Chonburi campus, contracted Feb 2025) as a risk factor. Concentration is high for Western OEMs (Fabrinet; Jabil is named for CPO and silicon photonics). Not a binding constraint compared with InP lasers.
- Substitution: In-house module lines at Coherent, AAOI, Innolight and Eoptolink

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fabrinet | Cayman Islands (operations in Thailand) | NYSE:FN | unknown | keep |  |  |

### L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure) (`pbn-cvd-furnaces`)

- Constraint: Qualification is reportedly per furnace (hypothesis), so adding furnaces is slow. Furnaces are likely built in-house or custom made; no merchant builder was identified.
- Substitution: Build the CVD furnace in-house (as the pBN makers appear to do) (Most likely the dominant route; needs process know-how and graphite hot zones, not purchasable off the shelf as a turnkey pBN line); Generic high-temperature graphite vacuum furnace builders or CVD/CVI turnkey suppliers (e.g. Hakuto offers custom CVD/CVI systems per its listing; Chinese listing of 'BN coating deposition furnace' with graphite heater >1600 C) (Plausible for customization; capability for pBN at 1,800-2,000 C and quality is unproven); Alternatives to pBN crucibles (quartz for GaAs/InP LEC is not viable for B2O3/high-T; hot-pressed BN or PG-coated graphite) (Poor for VGF/LEC InP: pBN is preferred for purity; sintered BN adds contamination)
- Qualified makers: unknown
- Concentration: Likely highly concentrated and mostly vertically integrated (furnaces built in-house by pBN makers); no merchant builder confirmed.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Acme furnace (marketplace listing: 'BN coating boron nitride deposition furnace') | China | private | unknown | not_checked |  |  |
| Hakuto Co., Ltd. (CVD/CVI turnkey systems, as listed) | Japan | TSE:7433 | unknown | drop | Possible custom CVD builder, unconfirmed for pBN |  |
| AXT Inc (Beijing BoYu pBN subsidiary; furnaces presumed in-house) | US/China | Nasdaq:AXTI | unknown | drop | End-user of furnaces, not a furnace supplier |  |

### L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) (`siph-wafer-test`)

- Content per parent: Every PIC wafer is tested; KGD screening before CPO assembly
- Constraint: Moderate. Few integrated optical-electrical probe platforms. FormFactor's 2026 CPO revenue is running well above plan.
- Substitution: Between vendors.
- Qualified makers: About 5-7 suppliers of integrated optical-electrical wafer-probe platforms: FormFactor (leader, with Keystone Photonics), Teradyne (Quantifi Photonics; collaborating with FormFactor), Advantest, Chroma ATE and MPI Corporation. Instrument and light-source vendors include Keysight, EXFO and Santec (unverified this run). Moderately concentrated: FormFactor plus Teradyne likely hold the high-volume CPO/KGD programs; no share data.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| FormFactor | US | Nasdaq:FORM | unknown | keep | Leader in SiPh/CPO wafer-level test. Raised its 2026 CPO outlook from $10-20M to | other Keystone Photonics (seller) 2025-12-15 $20.6M total consideration, net of $1.7M cash acquired; other Teradyne |
| Teradyne (Quantifi Photonics) | US / New Zealand | Nasdaq:TER | unknown | keep | Challenger or co-leader; bought Quantifi for $127.2M (May 31, 2025) | other Quantifi Photonics (seller) 2025-05-31 $127.2M |
| Chroma ATE | Taiwan | TWSE:2360 | unknown | keep_flagged | Challenger |  |
| Advantest | Japan | TSE:6857 | unknown | keep_flagged | Large-cap incumbent |  |
| MPI Corporation | Taiwan | TPEx:6223 | unknown | keep_flagged | unknown |  |

### L4 VGF/VB crystal growth furnaces for InP and GaAs (`vgf-crystal-growth-furnaces`)

- Content per parent: Unknown ingots per furnace-year. One Chinese project plans 300 InP growth furnaces for 250k wafers/yr (company unnamed).
- Constraint: Specialized and often built in-house (AXT, Sumitomo). 6-inch InP growth recipes take years to qualify. Few merchant vendors.
- Substitution: LEC or VB methods (also specialized).
- Qualified makers: Unknown. One merchant vendor identified (PVA TePla); in-house at AXT confirmed.
- Concentration: Thin. Merchant InP furnace supply appears to be PVA TePla alone; the three largest substrate makers (AXT, Sumitomo, JX) build or modify their own. Only AXT's in-house claim is verified from a filing.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc / Beijing Tongmei Xtal (in-house) | US (production in China) | Nasdaq:AXTI | [withheld] | keep_flagged | Captive |  |
| PVA TePla | Germany | XETRA:TPE | unknown | keep_flagged | Leading merchant VGF vendor; supplied the first commercial production VGF for In |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Niche merchant vendor |  |
| Sumitomo Electric Industries (in-house) | Japan | TSE:5802 | unknown | keep_flagged | Captive |  |
| PVA TePla AG (Kronos VGF; InP synthesis systems) | Germany | XETRA (Germany):TPE | unknown | keep_flagged | Only listed merchant supplier of InP VGF furnaces found |  |
| Sumitomo Electric (in-house, unverified) | Japan | TSE:5802 | unknown | drop |  |  |
| JX Advanced Metals (in-house, unverified) | Japan | TSE:5016 | unknown | drop |  |  |
| Kobelco (vertical Bridgman, from engine context) | Japan | TSE:5406 | unknown | drop |  |  |

### L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus (`inp-polycrystal-synthesis`)

- Constraint: Engine node indium-and-inp-polycrystal: 6N indium price up sharply and Chinese export scrutiny. PVA TePla's InP synthesis systems entered the order book in Q1 2026 (Edison snippet).
- Substitution: In-situ synthesis in the growth furnace (inject P into In melt) instead of pre-synthesised polycrystal (Used by some, notably in LEC; lower yield and harder stoichiometry control for VGF. Partial substitute only.); Recycled InP and indium from scrap/sputter targets, with refining (Meaningful marginal supply (indium is largely recycled), but needs 6N refining. Does not remove need for synthesis.); Non-InP platforms (silicon photonics with external CW lasers still need InP; thin-film lithium niobate, GaAs QD lasers) (Reduces but does not eliminate InP demand through 2030.)
- Qualified makers: Unknown
- Concentration: Unknown. China dominates indium supply (about 70%, search snippet, hypothesis). Merchant polycrystal reportedly dominated by a few Chinese private makers; Japanese and AXT supply is captive.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) | China | SZSE:002428 | unknown | keep_flagged | Chinese InP substrate maker (about 1.3 万 6-inch wafers, about CNY 300m order boo |  |
| Shaanxi Indium Jie | China | private | unknown | not_checked | Reported leading independent polycrystal supplier in China (single unverified so |  |
| Beijing Mingjia | China | private | unknown | not_checked | Small Chinese merchant polycrystal maker. |  |
| AXT Inc (Tongmei and raw-material affiliates) | US/China | NASDAQ:AXTI | unknown | keep_flagged | Substrate maker vertically integrating upstream. |  |
| PVA TePla AG (synthesis and VGF systems) | Germany | XETRA:TPE | unknown | keep_flagged | Equipment, not material. |  |
| Indium Corporation (private, US) | US | private | unknown | not_checked | Refiner. |  |
| Sumitomo Electric Industries | Japan | TSE:5802 | unknown | drop | Large cap; one line only. |  |
| Dowa Holdings, JX Advanced Metals, Umicore, 5N Plus, Vital Materials | Japan/Belgium/Canada/China | public | unknown | drop | Candidate 6N indium suppliers; unverified. |  |

### L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE (`sic-coated-graphite-susceptors`)

- Constraint: No primary evidence of shortage found; one search returned only market-research claims (unverified) that Japanese and European suppliers control most semiconductor-grade isostatic graphite. Parts are reactor-specific, so changing supplier needs requalification.
- Substitution: TaC-coated graphite (higher-temperature, longer life; used in SiC and some GaN epi) (Same makers (Toyo Tanso, Semicera, Tokai) offer it; costlier; needs requalification. Not a way around graphite-supplier concentration.); Bare or pyrolytic-carbon (PyC) coated graphite (Used in some processes (Semicera lists PyC); contamination limits for InP/As/P chemistry unknown.); Non-graphite carriers (molybdenum, sapphire, SiC bulk) in MBE and some MOCVD (MBE uses Mo blocks widely; for planetary MOCVD graphite is standard. Bulk sintered SiC is possible but costly. Feasibility for InP volume production unverified.)
- Qualified makers: Unknown; at least 4 listed public makers and 4 or more private ones.
- Concentration: Appears concentrated in a handful of Japanese/European makers plus a rising set of Chinese private coaters; unquantified, based on market-report lists only.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep | Vertically integrated (graphite plus coating); likely the leading maker |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Entegris (Poco Graphite) | United States | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Schunk Xycarb Technology | Netherlands | private | unknown | not_checked |  |  |
| Semicera | China | private | unknown | not_checked |  |  |
| Xiangshang Carbon / Henergy / Guojing New Material | China | unknown | unknown | not_checked |  |  |
| Ibiden / Netzsch Graphite / GrafTech |  | unknown | unknown | not_checked |  |  |

### L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces (`cvd-sic-coating-furnaces`)

- Content per parent: unknown; one coating furnace JPY 2bn (reported) per roughly +50% coating capacity at Toyo Tanso
- Constraint: Toyo Tanso spent JPY 2bn on one coating furnace (press); furnaces often built in-house or by specialist furnace makers; makers not identified.
- Substitution: Buy coated susceptors from Chinese coaters (Semicorex etc.) instead of building furnaces (Partial; quality and purity qualification for InP epi unproven); Bulk CVD SiC or solid SiC parts, or TaC/other coatings (Possible for some SiC epi uses; costly, not a drop-in for InP/GaN susceptors)
- Qualified makers: unknown
- Concentration: Few identified makers: PVA TePla (Germany) and Chugai Ro (Japan) are the public ones found; most large coaters build or specify furnaces in-house; Chinese vendors list low-cost furnaces. Concentration not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG | Germany | Xetra/Frankfurt (also Vienna):TPE | unknown | keep | Western specialist for graphite purification and CVD furnaces; lists SiC CVD for |  |
| Chugai Ro Co., Ltd. | Japan | TSE:1964 | unknown | keep_flagged | Japanese furnace maker with carbon-material furnace delivery record |  |
| Ruideer / Sinter HIP Furnace (listing site) | China | private | unknown | not_checked | Chinese vendor, low-cost |  |
| Semicorex | China | private | unknown | not_checked | Coater and furnace supplier |  |
| Shinko Yogyo (Kakino) / Thermonic ENG / Centorr Vacuum Industries / Ipsen | Japan/US | private | unknown | not_checked | Smaller graphitization/vacuum furnace makers |  |
| Toyo Tanso Co., Ltd. (in-house furnaces, also end user) | Japan | TSE:5310 | unknown | drop | Main user of the equipment; the parent node |  |

### L6 6N-7N high-purity indium metal (`high-purity-indium-6n-7n`)

- Constraint: Indium is a by-product of zinc smelting; China about [withheld] of supply; refined indium price up about [withheld] YTD 2026 (SMM, hypothesis); China export scrutiny tightened June 2026 and InP and indium compounds controlled since Feb 2025.
- Substitution: Recycled indium (ITO sputtering target scrap) re-refined to 6N (Feasible and widely used in Japan, Korea and China; supply is itself tied to ITO demand); GaAs or silicon-photonics architectures that need less InP (external CW lasers still need InP) (Partial; no substitute for InP in 1310/1550 nm lasers and detectors)
- Qualified makers: Unknown
- Concentration: China about 70% of refined indium supply (engine context, SMM, hypothesis). Korea Zinc about 11% of global demand (press, hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Indium Corporation | US | private | unknown | not_checked |  |  |
| Korea Zinc | South Korea | KRX:010130 | unknown | keep_flagged |  |  |
| DOWA Holdings | Japan | TSE:5714 | unknown | keep_flagged |  |  |
| JX Advanced Metals | Japan | TSE:5016 | unknown | keep_flagged |  |  |
| 5N Plus | Canada | TSX:VNP | unknown | keep_flagged |  |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | keep_flagged |  |  |
| Vital Materials | China | private | unknown | not_checked |  |  |
| Yunnan Chihong Zinc & Germanium | China | SSE:600497 | unknown | drop |  |  |

### L6 High-pressure InP synthesis furnaces (`inp-polycrystal-synthesis-furnaces`)

- Constraint: PVA TePla synthesis systems reportedly in order book Q1 2026 (engine context); no lead time or other maker found.
- Substitution: In-house synthesis (substrate makers build their own, as AXT's raw-material subsidiaries and Sumitomo Electric reportedly do) or in-situ synthesis inside the LEC puller. (Feasible but not a way around the equipment need. It means building or buying the same class of tool. Source: engine context only.); Buying finished polycrystal or indium-phosphorus melt from third parties. (Limited by merchant polycrystal capacity, which is the constraint itself.)
- Qualified makers: unknown
- Concentration: Appears highly concentrated (PVA TePla the only named merchant maker), but this rests on thin evidence.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG | Germany | XETRA:TPE.DE | unknown | keep_flagged |  |  |

### L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) (`semiconductor-grade-isostatic-graphite`)

- Constraint: Market-report claims only that a few Japanese and European firms (Toyo Tanso, Tokai, SGL, Mersen, Ibiden) dominate; sub-ppm purity raises barriers. No primary shortage evidence.
- Substitution: Coated metal or SiC/ceramic bulk susceptors; extruded graphite for non-critical parts (Low for MOCVD heated susceptors (graphite thermal and RF coupling properties); partial for some hot-zone parts. Unverified.)
- Qualified makers: unknown
- Concentration: Reported as concentrated among a few Japanese and European firms, with Chinese entrants (Fangda, Dongfang) claiming import substitution; unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Mersen | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | Xetra:SGL | unknown | keep |  |  |
| Fangda Carbon New Material | China | SSE:600516 | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | keep_flagged |  |  |
| Entegris (POCO) | US | Nasdaq:ENTG | unknown | keep_flagged |  |  |
| Ibiden | Japan | TSE:4062 | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L3 High-purity indium (6N-7N) and InP polycrystalline feedstock (`indium-and-inp-polycrystal`)

Claims by class: verified 2, hypothesis 13 | priority high

1. **Product**: Indium metal, 99.9999% (6N) to 99.99999% (7N), ingots, shot or wire, used as the sole metal feed for trimethylindium (TMIn) and triethylindium, and for InP polycrystal synthesis. It is made from crude/4N indium recovered from zinc-smelter residues and then refined by electrorefining, vacuum distillation and zone refining.
2. **Demand growth to 2030**: Unknown in tonnes for the AI-optics slice. Only generic market forecasts found: one market-research firm projects total indium demand of about 2.68 kt in 2026 rising to 3.73 kt in 2031 (about +39% over five years). Lumentum and LightCounting report InP laser demand about 30% above supply in April 2026. Indium for TMIn and InP is a small share of total tonnage (ITO and solder dominate), so price and export-control exposure matters more than volume. (Japanese search snippet citing a market-research firm (gii.co.jp); the LightCounting and Lumentum figures come from context notes. I could not open the primary reports.) [hypothesis] <https://www.gii.co.jp/report/moi2062126-indium-market-share-analysis-industry-trends.html>
3. **Makers**: 8 makers: 3 keep_flagged, 5 not_checked; listed: AXT Inc. raw-material subsidiaries (subsidiary), Teck Resources Ltd (Trail Operations) (NYSE / TSX:TECK / TECK.B), Korea Zinc Co., Ltd. (KRX:010130), Young Poong Corp. (Seokpo smelter) (KRX:000670), DOWA Holdings (Dowa Metals & Mining) (TSE:5714)
4. **Capacity**: 2025 refinery output (USGS estimate): China about 760 t, South Korea 180 t, Japan 65 t, Canada 40 t. Refinery capacity: China about 1,100 t, South Korea 310 t, Japan 70 t, Canada 70 t. The US recovered no indium from ores in 2025 and imported about 220 t. Global primary refined output was about 1,020 t in 2023 (USGS). These figures cover all grades; the 6N-7N share is not stated anywhere I found. (USGS MCS 2026 figures seen only through a search summary; the PDF was not opened. Class is therefore hypothesis, although USGS is a government source and would be verified if read directly.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf>
5. **Capacity expansions**: Korea Zinc (010130.KS); Reports indium output of about 90-100 t per year, 97 t in 2025. Press also mentions a separate rare-metals recovery project (2028 start, 15.5 t per year), but the metal is not named in the snippet and I could not confirm it is indium.; 2028 for the 15.5 t project (unconfirmed); unknown [hypothesis] <https://www.segye.com/newsView/20251019510594>; Rio Tinto with Indium Corporation; First primary gallium extracted in an R&D project. This is gallium, not indium, and is shown only as evidence of Indium Corporation's partner activity.; 2025 annual report; completed [verified] <https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm>; No indium-metal refining expansion by Teck, Dowa, Umicore or Nyrstar found; A Japanese search for Dowa, Sumitomo Metal Mining and Mitsui Kinzoku found no indium refining expansion. JX Advanced Metals is spending up to JPY 120bn over four years on InP substrates (downstream of this node, not indium metal).; 2026-2030; unknown [hypothesis] <https://monoist.itmedia.co.jp/mn/articles/2606/17/news019.html>
6. **Qualification and lead times**: The metal itself needs trace-impurity certification (ICP-MS/GDMS at ppb level for Si, S, Zn, Fe, Cu and others), and the TMIn makers then requalify each indium lot and refiner. For laser-grade epi, the precursor and the epiwafer both have to be requalified at the device maker, and that step is the slow one. Specific months are not stated in anything I read.; lead time Unknown. New refining lines depend on zinc-smelter by-product feed, so output cannot be added without more zinc throughput or new residue sources. [hypothesis]
7. **Substitutes**: No substitute for indium in InP lasers and detectors, or for TMIn in InP and InGaAs epi.: None in the near term. Silicon photonics with external lasers still needs InP CW lasers. Recycling of ITO sputtering scrap (Japan, Korea) can supply 4N feed that is then re-refined to 6N, and that is the main alternative source. [hypothesis]; Non-Chinese primary indium (Korea Zinc, Teck Trail, Nyrstar, Dowa, Umicore) in place of Chinese supply.: Partly feasible, but ex-China capacity is thin: Korea and Japan together are about 380 t of capacity against about 1,100 t in China. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: The SMM average refined indium price is up about 80% cumulatively since the start of 2026. (2026) [hypothesis] <https://news.metal.com/newscontent/104102348-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>; Shortage: Korean press puts the March 2026 average indium price at USD 725/kg, about 85% above a year earlier. Expert Market Research cites about $680/kg global average for Q2 2026. (2026-03) [hypothesis] <https://www.etoday.co.kr/news/view/2566351>; Shortage: China tightened customs scrutiny of indium metal in June 2026. InP has been on China's export control list since Feb 2025, and AXT calls export permits its biggest current challenge. (2026-06) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-06-11/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre>; Shortage: The US Defense Logistics Agency cancelled an indium metal purchase request, with sources citing lack of supply. (unknown) [hypothesis] <https://www.fastmarkets.com/insights/us-defense-logistics-agency-cancels-indium-metal-request-sources-cite-lack-of-supply/>; Shortage: Smelters are moving to separate indium payables in zinc concentrate contracts as prices rise. (2026) [hypothesis] <https://www.fastmarkets.com/insights/rising-indium-prices-drive-shift-towards-separate-concentrate-payables-lme-week/>; Shortage: Teck says improved by-product prices, including indium, lifted Q4 profitability. (2026-02-19) [verified] <https://www.sec.gov/Archives/edgar/data/886986/000088698626000004/teck-20251231xexx991aif.htm>; Pricing: Producers hold pricing power, because indium is a by-product with output tied to zinc throughput. Contract terms are shifting toward separate indium payables. [hypothesis] <https://www.fastmarkets.com/insights/rising-indium-prices-drive-shift-towards-separate-concentrate-payables-lme-week/>
9. **Inputs (suppliers to the makers)**: Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust) (raw_material; constrained: yes; terminal: By-product of mined zinc ore; cannot be decomposed further.); Recycled ITO sputtering-target scrap (4N indium feed) (raw_material; constrained: unknown); High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling (component; constrained: unknown)
10. **Expansion equipment**: Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium (equipment; constrained: unknown)

### L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) (`mocvd-precursors`)

Claims by class: hypothesis 15, unknown 1 | priority high

1. **Product**: Electronic/semiconductor-grade metalorganics (trimethylindium TMIn, triethylindium, TMGa/TEGa, TMAl, DEZn, dopants such as DMZn/CBr4/disilane) at 6N-7N metal purity with ppb-level oxygen, water and Si/C/Zn impurities, supplied as solid TMIn or liquids in electropolished stainless bubblers/cylinders; plus 6N-7N phosphine and arsine in cylinders (including sub-atmospheric adsorbent SDS cylinders). Laser/photodetector InP epi (EML, CW-DFB, PIN/APD) is the most purity-sensitive use because residual oxygen and carbon degrade carrier lifetime and laser yield. Solid-TMIn delivery stability (vapor pressure consistency) is an additional spec.
2. **Demand growth to 2030**: No primary-source tonnage forecast found. Directional only: InP-based 800G/1.6T optical demand is pulling InP substrates and epi up sharply (AXT reports Q3-2026 revenue +162% y/y on InP; JX plans ~3x InP substrate capacity by 2030 vs 2025, ~10x per Taiwanese press). Third-party market reports put TMIn at roughly $47M (2025) to $54.5M (2026) with 7.5% CAGR, or $82.5M in 2026 rising to $185M by 2035, and they disagree by about 2x, so the market is small in dollars and the forecasts are unreliable. (Precursor demand scales with InP epi wafer starts, which scale with laser count per transceiver (1.6T needs more lasers). Because TMIn is consumed in grams per wafer-run, dollar demand is small compared with the cost of an outage to the laser chain. No verified tonnes figure.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926033941/ex_1013304.htm>
3. **Makers**: 14 makers: 8 keep_flagged, 6 not_checked; listed: Jiangsu Nata Opto-electronic Material (SZSE ChiNext:300346), JX Advanced Metals (TSE:5016), Merck KGaA / EMD Electronics (XETRA:MRK), Air Liquide (Euronext Paris:AI), Entegris (Nasdaq:ENTG), Albemarle (NYSE:ALB)
4. **Capacity**: Only one maker-level figure found: Jiangsu Nata (300346.SZ) TMIn nameplate 5 t/yr, of which high-purity (laser-grade) about 2 t/yr (up from earlier figure, raised per company reply); a third-party article claims 1.5 t/yr of 7N optical-chip TMIn, full, with orders booked to 2027, and >80% domestic share (unconfirmed by company). Nata phosphine ~140 t/yr from existing engine map (not re-verified here). World total electronic-grade TMIn, TMGa, arsine and phosphine capacity not found. (Company interactive-platform reply (secondary retelling via web-search summary, not opened). Global capacity by maker not published; Nouryon, Merck/EMD, JX, UP Chemical, Adeka/Tosoh do not disclose.) [unknown] <https://wap.stockstar.com/detail/RB2026072500006368>
5. **Capacity expansions**: Jiangsu Nata Opto-electronic (300346.SZ); Raised high-purity TMIn capacity to ~2 t/yr within 5 t/yr total, per company reply on investor platform; adds high-purity share raised to about 2 t/yr; capex unknown; 2026; completed [hypothesis] <https://wap.stockstar.com/detail/RB2026072500006368>; Nippon Chemical Industrial (4092.T); Expand high-purity red phosphorus production at Fukushima No.2 plant (phosphorus feed for InP polycrystal/dopants), about +60% capacity; adds about +60% vs current; capex unknown; completion and start of operations FY2027; announced [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2608/13/news030.html>; JX Advanced Metals (5016.T); InP substrate expansion (demand pull on TMIn/TEIn); reported price hikes, with press tying them to trimethylindium and triethylindium cost pass-through; adds 3x InP substrates vs 2025 (Japanese press) / 10x (Taiwanese press); capex unknown; 2030 target; announced [hypothesis] <https://technews.tw/2026/06/17/jx-metals-expands-inp-substrate-production-tenfold-customer-demand-plans-price-hike/>; Aeluma (ALMU); Customer-side: bought Aixtron 200 mm MOCVD system for non-InP photonics (consumes TMGa/TMAl/arsine); adds unknown; capex unknown; 2026-11; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1828805/000121390026119000/ea031196101ex99-1.htm>
6. **Qualification and lead times**: Laser-grade epi requires per-lot certificates (ICP-MS metals, GC/FTIR impurities, O/H2O), then growth of test structures (PL, SIMS, mobility, laser threshold/lifetime) on the customer's own MOCVD reactor; any change of precursor source or bubbler fill process normally triggers requalification. Solid TMIn needs delivery-rate stability testing. Telecom/datacom laser reliability testing (burn-in, Telcordia-type lifetime) extends this.; lead time Not found in a primary source; industry practice is roughly 6-18 months for new precursor source qualification at an InP laser epi house (hypothesis, not verified). [hypothesis]
7. **Substitutes**: Alternative indium sources/forms (triethylindium, solid-source TMIn from a different maker): Medium for sourcing within qualified makers; TEIn is also hit by the same indium cost. Each switch needs requalification. [hypothesis]; Non-InP photonics (GaAs/SiPh/TFLN lasers or external CW sources, VCSEL multimode): Low-medium. Aeluma explicitly buying Aixtron MOCVD for non-InP photonics; but long-reach EML/CW lasers for 800G/1.6T DR/FR remain InP. These substitutes still use TMGa/TMAl/arsine so they do not remove the node. [hypothesis]; Solid-source MBE (elemental In, P cracker) replacing MOCVD for some InP epi: Low for volume; MBE throughput is much lower and the industry is MOCVD-based. [hypothesis]; Safer alternatives to arsine/phosphine (TBAs, TBP): Medium; used in some lines for safety, but not drop-in for qualified laser recipes. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Indium refined prices at decade highs: Rotterdam benchmark $500-600/kg Feb 2026; SMM refined indium about +80% cumulative in 2026 (date unclear). Engine map: 6N indium ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026). [hypothesis] <https://news.metal.com/newscontent/MEYHICMJFQ7INA4FCWCMUFSH47B4E3DUMRVOEWI-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>; Shortage: China's Feb-2025 export controls on indium compounds (InP, TMIn, TEIn and production technology) were left out of the Nov-2025 trade truce that paused gallium/germanium/antimony controls; precursor makers outside China depend on non-Chinese indium refining. [hypothesis] <https://www.csis.org/analysis/us-china-trade-truce-has-not-solved-gallium-problem>; Shortage: Gallium spot hit record $1,850/kg in April 2026 (Fastmarkets); Chinese unwrought gallium exports down 94% in 2025 vs 2024. Raises TMGa input cost. [hypothesis] <https://www.mining.com/web/gallium-price-jumps-as-buyers-lock-in-supply-before-china-export-controls/>; Shortage: Nata high-purity TMIn reported full with orders booked to 2027 (third-party, unconfirmed). [hypothesis] <https://wap.stockstar.com/detail/RB2026072500006368>; Pricing: Press says JX InP substrate price revisions could double or triple prices and flow through to TMIn/TEIn; no JX-published TMIn price list or percentage found. (2026-06) [hypothesis] <https://technews.tw/2026/06/17/jx-metals-expands-inp-substrate-production-tenfold-customer-demand-plans-price-hike/>
9. **Inputs (suppliers to the makers)**: High-purity indium (6N-7N) refined from zinc by-product (raw_material; constrained: yes); High-purity gallium (6N-7N) (raw_material; constrained: yes); High-purity red/yellow phosphorus and 7N arsenic (raw_material; constrained: unknown); Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification (chemical; constrained: unknown)
10. **Expansion equipment**: Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers (equipment; constrained: unknown); MOCVD reactors (consumers of the precursors; gate on epi growth) (equipment; constrained: unknown); ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification (equipment; constrained: unknown)

### L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (`pbn-crucibles`)

Claims by class: verified 1, calculated 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Pyrolytic boron nitride (pBN) crucibles (CVD-deposited free-standing vessels, used roughly 500-1,500 C per AXT) for VGF/VB growth of InP and GaAs ingots, plus high-purity anhydrous B2O3 encapsulant (used for LEC). The same pBN is also sold for MBE/MOCVD hardware and OLED effusion cells. Specific purity, wall thickness and diameter specs were not found in primary sources.
2. **Demand growth to 2030**: unknown (no primary-source figure found). Demand is derived from InP/GaAs ingot runs. A Chinese press piece (Huxiu, via search snippet) puts 2026 global InP substrate demand at about 2M wafers and 2027 at 2.5-2.8M, roughly +25-40% in one year. Vendor market reports give 375.5M USD (2025) to 618.9M USD (2032), CAGR 7.4%, for the crucible market, but these are inconsistent with a 198.8M USD (2025) estimate for all PBN. (Industry-report and press snippets could not be opened and are mutually inconsistent. The only primary signal is AXT's 10-Q: raw materials sales (gallium and pBN crucibles) rose 44.3% to $9.7M in Q3 2026 and 26.2% to $27.3M in the nine months, 'resulting from stronger market demand'. That figure mixes gallium and pBN.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
3. **Makers**: 10 makers: 5 keep_flagged, 5 not_checked; listed: AXT Inc (Beijing BoYu Semiconductor Vessel Craftwork Technology, consolidated) (Nasdaq:AXTI), Shin-Etsu Chemical (Shin-Etsu MicroSi) (TSE:4063), Denka (TSE:4061), Shin-Etsu Chemical (TSE:4063), Morgan Advanced Materials (LSE:MGAM), Kennametal (Sintec Ceramics, PBN components) (NYSE:KMT)
4. **Capacity**: unknown. No maker publishes pBN crucible capacity. CVD furnace count and output per maker are not disclosed in anything found. (No capacity data in SEC filings or search results. Search summaries only say entry barriers are high and that each new CVD furnace needs months of qualification, with buyers approving furnaces one by one (hypothesis, vendor report).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: High purity to avoid melt contamination (Si, C, B-related defects) and consistent wall thickness and density. Search summaries (hypothesis) say customers approve each CVD furnace separately and qualification takes months. Crucibles are consumable, used for a limited number of runs, so qualification gates repeat supply.; lead time Months per new CVD furnace qualification (hypothesis, report snippet). Not confirmed by a primary source. [hypothesis] <https://www.futuremarketinsights.com/competitive-analysis/pyrolytic-boron-nitride-market>
7. **Substitutes**: Quartz (fused silica) crucibles / ampoules for GaAs and InP LEC or Bridgman: Poor for InP VGF: Si contamination and wetting/sticking with melt; the standard high-purity path uses pBN. Not verified from primary source. [hypothesis]; Graphite crucibles with pBN coating, or sintered hBN: Lower purity, so only marginal for semi-insulating or optical-grade InP. Coating still needs CVD pBN. [hypothesis]; Captive production by substrate makers (AXT through its consolidated subsidiary; Sumitomo Electric and JX likely in-house or via Japanese suppliers): Only available to vertically integrated producers; it is the main route around open-market scarcity. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT's pBN crucible and refined gallium sales grew on 'stronger market demand' (Q3 and 9M 2026). [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>; Shortage: No primary-source evidence of price increases, allocation, prepayments or long-term agreements for pBN crucibles was found. AXT's raw materials sales are small ($27.3M for nine months) against its $73.4M Q3 revenue. [calculated] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD (material; constrained: unknown); Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD (chemical; constrained: no; terminal: Commodity industrial gases); Boric acid / boron oxide feedstock for B2O3 encapsulant (raw_material; constrained: no; terminal: Mined borate / commodity chemical)
10. **Expansion equipment**: CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure) (equipment; constrained: unknown)

### L4 High-purity red/yellow phosphorus and 7N arsenic (`high-purity-red-phosphorus-arsenic`)

Claims by class: verified 2, hypothesis 9, unknown 1 | priority medium

1. **Product**: 6N-7N (99.9999-99.99999%) red phosphorus (lump/pieces, 2-10 mm) used for InP polycrystal synthesis and MOCVD phosphine; 6N-7N5 metallic arsenic (lump) for GaAs/InGaAs/arsine and GaAs crystal growth. Trace metal and oxide impurities at ppb level; packed under inert atmosphere.
2. **Demand growth to 2030**: unknown (no quantified tonnage found); qualitative: InP demand for AI optical links described as rising, with Nippon Chemical sizing a +60% red phosphorus capacity step by FY2027 (No source found giving tonnes of 6N phosphorus/arsenic demand. Only the NCI expansion size and LightCounting/Lumentum InP shortage commentary (in existing context) are available. Physical content per InP wafer is tiny, so the input is a small-tonnage market.) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html>
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Nippon Chemical Industrial Co., Ltd. (TSE:4092), AXT Inc (raw material subsidiaries in China) (Nasdaq:AXTI), PPM Pure Metals (arsenic; Germany) (subsidiary)
4. **Capacity**: unknown globally; Nippon Chemical Industrial +~60% vs current at Fukushima No.2 (absolute tonnes not found); Donghai Dongfang claims tens of tonnes of 7N arsenic supplied to China market since 2015 (No primary capacity data located. 7N arsenic tens-of-tonnes figure is company self-description via search snippet (hypothesis).) [unknown] <https://mono.ipros.com/product/detail/2000790625>
5. **Capacity expansions**: Nippon Chemical Industrial (4092.T); High-purity red phosphorus production equipment expansion at Fukushima No.2 plant (Miharu, Fukushima); 6N product; adds approx +60% vs current; capex unknown (not found); completion and start of operation within FY2027; announced [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html>; AXT Inc; Newly formed subsidiary focused on production and sale of arsenic (China raw-material arm); adds unknown; capex unknown; per FY2025 10-K; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>
6. **Qualification and lead times**: Customer (InP/GaAs polycrystal, substrate and hydride-gas makers) qualification on impurity assay (GDMS), lot consistency, packaging; epi-grade end use means downstream qualification chain is long. AXT states it keeps vertically integrated raw-material companies for reliable supply and shorter lead times. Specific months not found.; lead time unknown; NCI plant expansion completes within FY2027 (about 12-16 months from Aug 2026 announcement) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>
7. **Substitutes**: Lower-grade (5N) phosphorus/arsenic with in-house purification: Partial; adds cost and yield risk, vertical integration (AXT) is the real workaround [hypothesis]; Alternative P/As sources for MOCVD, e.g. tertiarybutylphosphine/arsine alternatives (TBP, TBA): Reduces phosphine/arsine use for safety but TBP/TBA still derive from the same elemental P/As; no true substitute for the element [hypothesis]; Non-InP technologies (silicon photonics with external CW lasers, VCSEL on GaAs): GaAs also needs arsenic; SiPh still needs InP lasers; no near-term elimination [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Nippon Chemical Industrial is expanding high-purity red phosphorus 60% specifically for InP optical comms, indicating demand above existing capacity (2026-08-10) [hypothesis] <https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html>; Shortage: A Chinese brokerage report (July 2026) calls high-purity red phosphorus a bottleneck with supply-disruption risk (snippet only, not opened) (2026-07-23) [hypothesis] <https://pdf.dfcfw.com/pdf/H3_AP202607231827274688_1.pdf>; Shortage: AXT stockpiles arsenic/gallium during Chinese export restriction periods; China export permits are a risk to the arsenic/GaAs/InP chain (2026-03-17) [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>; Pricing: No price increases, allocation or LTAs found for P/As. SMM publishes a China 7N arsenic price but value not retrievable. Arsenic itself not confirmed on China's MOFCOM export-control list; gallium/germanium are. (2026-07) [hypothesis] <https://www.metal.com/other-minor-metals/202209070004>
9. **Inputs (suppliers to the makers)**: Yellow (white) phosphorus feedstock and electric-furnace phosphorus (raw_material; constrained: unknown; terminal: Commodity chemical from phosphate rock; purification is the value-add of the node); Crude arsenic metal/arsenic trioxide from smelter by-product (raw_material; constrained: unknown; terminal: Smelter by-product commodity)
10. **Expansion equipment**: Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification (equipment; constrained: unknown)

### L4 Recycled ITO sputtering-target scrap (4N indium feed) (`indium-itos-scrap-recycling`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: Spent ITO (In2O3:SnO2, typically 90:10 wt%) sputtering-target remnants, target-manufacturing offcuts/grinding sludge and chamber-deposit residues, reclaimed by acid dissolution or electrolysis to 4N (99.99%) indium, then refined to 5N-7N for TMIn, InP polycrystal and InP substrate feed. Form: indium ingot/shot at 4N-4N5, or In-Sn alloy intermediate that must be split.
2. **Demand growth to 2030**: Unknown as a stand-alone figure. 2025 context (hypothesis): world indium output about 1,100 t (China ~760 t); world refined indium consumption 2,316 t (Antaike). ITO is most of indium consumption. No source quantifies scrap-derived indium (USGS says scrap-recovery data are not available). (Search snippets only; USGS MCS 2026 chapter not opened.) [hypothesis] <https://www.chyxx.com/industry/1245077.html>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) (SZSE:000711), JX Advanced Metals (TSE:5016), Mitsui Mining & Smelting (TSE:5706), Sumitomo Metal Mining (TSE:5713), Korea Zinc (KRX:010130)
4. **Capacity**: Unknown. No ITO-scrap recycling capacity tonnage found for any maker. Only data points: Indium Target New Materials' Guizhou Hongtai unit processed 3,181.87 t solid/hazardous waste and made 6.63 t crude indium in 2025 (zinc-residue based, not ITO scrap); planned 500 t/yr high-purity indium recycling project in Chuxiong (community post, low reliability). (Searched English, Japanese, Korean, Chinese; no company or government capacity figure surfaced.) [unknown] <https://caifuhao.eastmoney.com/news/20260724085156138469860>
5. **Capacity expansions**: Indium Target New Materials (Harbin) Co., 000711.SZ (formerly ST Jinglan); Hongling subsidiary ITO target project reported in trial operation, phase 1 50 t/yr; planned 500 t/yr high-purity indium recycling project; adds 50 t/yr ITO targets (phase 1); 500 t/yr indium recycling (planned); capex unknown; 2026-07 trial run; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260724085156138469860>
6. **Qualification and lead times**: Scrap must be segregated by target type (ITO vs IGZO vs AZO) and Sn content; reclaimed indium must reach 4N then be refined to 6N-7N, and trace metals (Fe, Cu, Pb, Sn, Zn) controlled before use in TMIn or InP. Photonics customers requalify any new indium source or process. Specific timelines not found.; lead time Unknown [hypothesis] <https://www.indium.com/ja/blog/indium-corporations-ito-and-igzo-reclaim-and-recycle-program-helps-customers-increase-roi/>
7. **Substitutes**: Primary indium from zinc smelter by-product (Teck Trail, Korea Zinc Onsan, Chinese smelters): Main alternative; 4N feed is fungible with scrap-derived indium, so scrap is a price-sensitive swing supplier, not a unique input. [hypothesis]; Indium from zinc-residue / solid hazardous waste recovery (Chinese): Operating at small scale (6.63 t crude in 2025 at one unit). [hypothesis]; Non-indium transparent conductors (AZO, graphene, metal mesh) reduce ITO demand and future scrap: Partial, display-dependent; no effect on InP photonics feed. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Photonics-relevant indium tightening: 6N indium reported ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026), and China customs scrutiny of indium exports tightened June 2026 (from existing chain map, not rechecked). [hypothesis] <https://v.daum.net/v/4JVSH4IkXb>
9. **Inputs (suppliers to the makers)**: ITO target manufacturing and display sputtering fabs (source of scrap) (process; constrained: no)
10. **Expansion equipment**: Electrolysis and acid-leach refining lines for indium reclaim (equipment; constrained: unknown)

### L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) (`mocvd-reactors`)

Claims by class: verified 2, hypothesis 11 | priority high

1. **Product**: Production MOCVD reactors able to handle arsenide-phosphide chemistry (AsH3/PH3, TMIn/TMGa/TMAl) on 3-inch to 6-inch InP and GaAs wafers: Aixtron G10-AsP (planetary/close-coupled showerhead, tool of record for laser epi), Veeco Lumina/Lumina+ (TurboDisc). Production MBE for InP/GaAs and quantum-dot lasers (Riber, Veeco). Critical consumable parts: SiC-coated graphite susceptors/satellite discs, showerheads, quartzware, gas panels with MFCs, in-situ reflectance/curvature metrology, pBN crucibles and MBE effusion cells.
2. **Demand growth to 2030**: No 2030 tool-unit forecast found. Near-term: Aixtron equipment backlog EUR549.4M at 2026-09-30 (vs EUR257.8M end-2025), Q3 orders EUR274.9M (+122% y/y), optoelectronics about 68% of Q3 orders, mostly InP optical. Veeco says deliveries of its $250M+ InP laser orders begin 2026 and accelerate significantly in 2027; Veeco compound-semi revenue +268% y/y in Q3 2026 (19% of revenue). A Jiwei report says optical comms/lasers are about 15% of global MOCVD applications. (Aixtron figures come from search-result summaries (Quartr, Semiconductor Today), not the primary release, which I could not open. Veeco Q3 revenue growth and 19% share are from the 10-Q (verified, see sources). No 2030 equipment forecast located.) [hypothesis] <https://www.semiconductor-today.com/news_items/2026/nov/aixtron-111126.shtml>
3. **Makers**: 4 makers: 2 keep, 2 keep_flagged; listed: Aixtron (Xetra:AIXA.DE), Veeco Instruments (Nasdaq:VECO), Riber (Euronext Growth Paris:RIB.PA), CVD Equipment Corp (Nasdaq:CVV)
4. **Capacity**: Aixtron roughly 120 MOCVD tools/yr (all applications) per a Taiwan financial article; orders reportedly exceed this. Veeco says it is executing a manufacturing expansion plan; no unit figure found. Riber delivered 12 MBE machines in 2025. (Aixtron 120/yr is a press figure (cnyes) I could not verify against a primary source. Riber 12 machines and EUR30.9M MBE sales are from Riber results as seen in search snippets. Veeco expansion statement is from its Q3 2026 earnings deck (SEC exhibit 99.2).) [hypothesis] <https://hao.cnyes.com/post/256393>
5. **Capacity expansions**: Aixtron; Multiple G10-AsP orders from Lumentum for InP lasers and detectors; 2026-2027; announced [hypothesis] <https://www.trendforce.com/news/2026/05/29/news-aixtron-received-multiple-orders-from-lumentum-due-to-ai-optical-communication-boom/>; Veeco; $250M+ orders for Spector IBD, Lumina MOCVD, WaferEtch for InP lasers; further Lumina+ order Aug 2026; capex customer order value, not supplier capex; deliveries 2026-2027; announced [verified] <https://www.laserfocusworld.com/directory/laser-sources/lasers-solid-state/press-release/55375730/veeco-instruments-inc-veeco-announces-250-million-in-equipment-orders-for-manufacturing-indium-phosphide-lasers>; Riber; MBE order book EUR26.8M at 2026-06-30; ROSIE platform; announced [hypothesis] <https://www.optionfinance.fr/info-financiere-en-continu/d/2026-07-22-riber.html>
6. **Qualification and lead times**: Customer qualifies the tool and then the epi process (uniformity, defectivity, long-campaign stability, P/As switching, Fe or Zn/Si doping control). Veeco says the Lumina order makes it the customer's production tool of record, i.e. tool choice is sticky once qualified. Parts such as susceptors are tuned per reactor, so second-sourcing needs requalification.; lead time Aixtron lead time reportedly about 12 months (CEO, via earnings-call summary); a Taiwan article says orders placed now deliver in Q2 2027. Tool install plus process qualification takes many months (from the engine's prior context). [hypothesis] <https://www.laserfocusworld.com/directory/laser-sources/lasers-solid-state/press-release/55375730/veeco-instruments-inc-veeco-announces-250-million-in-equipment-orders-for-manufacturing-indium-phosphide-lasers>
7. **Substitutes**: MBE instead of MOCVD for InP/GaAs lasers: Partial. AAOI runs both MBE and MOCVD in house (10-Q). Riber targets quantum-dot lasers for data centers, but MBE throughput per tool is lower and the EML/DFB industry standard is MOCVD. [hypothesis]; Chinese MOCVD (AMEC, Naura) for InP: Not yet shown. Jiwei says domestic tools are 78% of new China installs, but this is mostly LED/GaN; I found no confirmed InP optical order for AMEC. [hypothesis]; Silicon photonics with external CW lasers: Does not remove demand, it still needs InP CW-DFB lasers. [hypothesis]; Taiyo Nippon Sanso MOCVD: Its published tools are GaN and gallium oxide; no InP optical order found. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Lead times about 12 months and new orders deliver Q2 2027; demand exceeds Aixtron's roughly 120 tool/yr capacity [hypothesis] <https://hao.cnyes.com/post/256393>; Shortage: No evidence found of a shortage of susceptors, showerheads or MFCs limiting reactor output; the SiC-coated graphite search returned only market-research pages [verified] <https://www.sglcarbon.com/en/markets-solutions/applications/silicon-and-sic-epitaxy/>; Pricing: Aixtron backlog more than doubled in 2026 with visibility into 2027; capacity reservations and contract structures reported to shift delivery timing [hypothesis] <https://quartr.com/events/aixtron-se-aixa-q3-2026_oqrHH8Cp>
9. **Inputs (suppliers to the makers)**: SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE (component; constrained: unknown); Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) (component; constrained: unknown); Quartzware, showerheads and reactor liners (component; constrained: unknown); Pyrolytic boron nitride crucibles and effusion cells for MBE (component; constrained: unknown)
10. **Expansion equipment**: In-situ reflectance, curvature and temperature metrology for MOCVD (equipment; constrained: unknown); Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust (equipment; constrained: unknown)

### L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure) (`pbn-cvd-furnaces`)

Claims by class: hypothesis 4, unknown 2 | priority low

1. **Product**: Batch hot-wall CVD reactor: vacuum-tight water-cooled chamber, graphite heater and insulation, 1,500-2,000 C operation at low pressure (torr range), mandrels/graphite tooling, BCl3 (or other B-halide) and NH3 gas delivery, vacuum pumping, and HCl/NH4Cl scrubbing. Output is free-standing pyrolytic boron nitride (typically wall <=3 mm) shaped on mandrels into VGF/LEC/MBE crucibles. Largely custom-built, high-temperature vacuum furnace engineering.
2. **Demand growth to 2030**: Unknown. No quantified pBN furnace or pBN crucible demand forecast found. Demand is derivative of InP/GaAs ingot growth (InP substrate output for optical lasers) and OLED/MBE/MOCVD use. (No source found in 5 allowed searches or in SEC full text. Derivative inference only: InP substrate demand tied to AI optical transceivers, which the parent nodes of this chain describe as growing strongly.) [unknown]
3. **Makers**: 1 makers: 1 not_checked
4. **Capacity**: Unknown. No furnace counts or pBN output by maker found. (AXT 10-K (FY2025) and 10-Q (Q3 2026) disclose that a consolidated China subsidiary makes pBN crucibles and sells them on the open market, but give no furnace count or capacity.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Process qualification is by deposited pBN purity and density/columnar microstructure; reportedly per furnace and per recipe (hypothesis). Furnace thermal uniformity, graphite purity and gas flow design drive yield. No primary-source lead times for building a furnace found.; lead time Unknown [hypothesis]
7. **Substitutes**: Build the CVD furnace in-house (as the pBN makers appear to do): Most likely the dominant route; needs process know-how and graphite hot zones, not purchasable off the shelf as a turnkey pBN line [hypothesis]; Generic high-temperature graphite vacuum furnace builders or CVD/CVI turnkey suppliers (e.g. Hakuto offers custom CVD/CVI systems per its listing; Chinese listing of 'BN coating deposition furnace' with graphite heater >1600 C): Plausible for customization; capability for pBN at 1,800-2,000 C and quality is unproven [hypothesis]; Alternatives to pBN crucibles (quartz for GaAs/InP LEC is not viable for B2O3/high-T; hot-pressed BN or PG-coated graphite): Poor for VGF/LEC InP: pBN is preferred for purity; sintered BN adds contamination [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD (component; constrained: unknown); Electronic-grade BCl3 and NH3 precursors (chemical; constrained: no; terminal: Commodity specialty chemicals)
10. **Expansion equipment**: Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers (equipment; constrained: unknown)

### L4 VGF/VB crystal growth furnaces for InP and GaAs (`vgf-crystal-growth-furnaces`)

Claims by class: verified 2, management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Vertical gradient freeze / vertical Bridgman furnaces for single-crystal InP boules (2- to 6-inch), with multi-zone heater hot zones, graphite/insulation, pBN crucibles and pressure-rated vessels (PVA TePla offers a special InP version up to 40 bar; standard GaAs version about 10 bar); plus InP synthesis (polycrystal) systems and, for LEC, high-pressure puller vessels. Mostly custom-built, with temperature control and gradient profiles as the know-how.
2. **Demand growth to 2030**: No furnace-unit forecast found. Indirect: AXT guides InP capacity to about 2.75-3x its year-end-2025 level by end-2026 and a further doubling in 2027, which implies roughly 5-6x furnace-hours at AXT alone versus end-2025 (inference). InP is an AI optical bottleneck; LightCounting forecasts Ethernet transceiver sales +120% in 2026 and +76% in 2027. (AXT target is a management projection (via search snippet of Q3-2026 release, not read directly); the multiple is my arithmetic: 2.75-3x then 2x = 5.5-6x. No equipment-specific market size found.) [hypothesis] <https://semiconductor-today.com/news_items/2026/nov/axt-161126.shtml>
3. **Makers**: 5 makers: 5 keep_flagged; listed: PVA TePla (XETRA:TPE), Kobe Steel (Kobelco) (TSE:5406), AXT Inc / Beijing Tongmei Xtal (in-house) (Nasdaq:AXTI), Sumitomo Electric Industries (in-house) (TSE:5802), PVA TePla AG (Kronos VGF; InP synthesis systems) (XETRA (Germany):TPE)
4. **Capacity**: Unknown. No source states global furnace count or boule output. Substrate supply is concentrated in Sumitomo Electric, AXT (Tongmei) and JX Advanced Metals (about 80-90% per the engine's inp-substrates node). Merchant furnace builders (PVA TePla) are a small supplier set; the largest substrate makers build their own. (Not found in the sources searched.) [unknown]
5. **Capacity expansions**: AXT Inc (Tongmei); InP capacity doubling target for 2026 surpassed in August; now about [withheld] year-end 2025 by end-2026; another doubling targeted in 2027. 10-Q also mentions an acquisition to support future manufacturing capacity expansion in China, and a Dingxing government agreement covering equipment that might be used for InP and germanium substrates.; capex Not found; 2026-2027; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
6. **Qualification and lead times**: Furnaces: thermal-field tuning to low-dislocation, twin-free growth; AXT lists furnace temperature and pressure control as a yield driver. Crystals: customer qualification of each substrate source, then lead time and quality dominate (AXT 10-K). 6-inch InP recipes reportedly take years (engine node note, unverified).; lead time Not found for furnaces. PVA TePla listed first InP synthesis systems in its order book in Q1 2026 (Edison, search snippet). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>
7. **Substitutes**: Build furnaces in-house (AXT/Tongmei, Sumitomo, JX do this): Feasible for incumbents, which is why furnace supply is not the first bottleneck for them; hard for new entrants. [hypothesis]; Buy merchant VGF/VB systems (PVA TePla Kronos, Freiberger Compound Materials used PVA's first commercial VGF): Available but with a thin vendor set; recipe know-how still has to be developed. [verified]; LEC (liquid-encapsulated Czochralski) high-pressure pullers: Established InP route, but higher dislocation density than VGF; not a clean substitute for laser-grade 6-inch (general industry knowledge, unverified). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT CEO says InP demand continues to exceed supply; Q3-2026 revenue $73.4M vs $28.0M a year earlier; InP $54.3M. About $90M of Q4 revenue is supported by existing export permits. [hypothesis] <https://finviz.com/news/412101/axt-inc-announces-third-quarter-2026-financial-results>; Shortage: AXT sells pBN crucibles on the open market and says raw-materials revenue rose on stronger pBN crucible demand (Q3 2026 vs Q3 2025). [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: pBN crucibles and B2O3 encapsulant (component; constrained: unknown); InP polycrystal synthesis systems and 6N-7N indium and red phosphorus (material; constrained: yes)
10. **Expansion equipment**: High-purity graphite hot zones, heaters and insulation (component; constrained: unknown); Pressure vessels, multi-zone power and temperature controls (equipment; constrained: unknown)

### L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus (`inp-polycrystal-synthesis`)

Claims by class: verified 3, hypothesis 12 | priority high

1. **Product**: Stoichiometric polycrystalline InP charge (typically synthesised from 6N-7N indium plus 6N-7N red/yellow phosphorus; used as the feed for VGF/VB/LEC boules), the high-pressure synthesis furnaces that make it, and the 6N-7N indium metal and phosphorus feed. Specification: 6N+ purity, low carrier concentration, correct stoichiometry, low oxide and inclusions. Form: polycrystal ingots or lumps of several kg per charge.
2. **Demand growth to 2030**: Unknown in tonnes. Demand is derived from InP substrate demand (EML/CW lasers, photodetectors). Press sources describe an InP shortage with demand about 30% above supply in April 2026; no sourced polycrystal tonnage forecast found. (Existing engine context (LightCounting via Tom's Hardware, April 2026) and Chinese media; no primary source for polycrystal volume.) [hypothesis] <https://www.tomshardware.com/tech-industry/semiconductors/lumentum-ceo-says-the-indium-phosphide-shortage-will-become-worse-than-memory>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) (SZSE:002428), AXT Inc (Tongmei and raw-material affiliates) (NASDAQ:AXTI), PVA TePla AG (synthesis and VGF systems) (XETRA:TPE)
4. **Capacity**: Independent (merchant) polycrystal in China reported at about 250 t/yr for Shaanxi Indium Jie (50 t existing plus 200 t phase 2 targeted for end-2026) and Beijing Mingjia about 23 t/yr target. Sumitomo Electric and AXT are mainly captive. Global total unknown. (Single Chinese-language investment article reposted on Eastmoney via search snippet; not opened, figures unverified.) [hypothesis] <https://caifuhao.eastmoney.com/news/20260409130542420422060>
5. **Capacity expansions**: Shaanxi Indium Jie (private, China); InP polycrystal phase 2, +200 t/yr; adds 200 t/yr; target end-2026; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260409130542420422060>; Beijing Mingjia (private, China); InP polycrystal from 3 t to 20 t/yr; adds 17 t/yr; end-2026; announced [hypothesis] <https://caifuhao.eastmoney.com/news/20260409130542420422060>; PVA TePla (XETRA:TPE); InP synthesis systems entered order book Q1 2026 per engine context (Edison); I could not confirm a PVA synthesis product page, only the Kronos VGF growth system brochure.; adds unknown; 2026; unknown [verified] <https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf>
6. **Qualification and lead times**: Polycrystal is qualified inside the substrate maker's own process (boule yield, EPD, carrier concentration). Merchant polycrystal buyers must pass wafer-level yield trials. Indium and phosphorus lots need ICP-MS/GDMS certification at 6N+. Chinese media state that purification, yield and certification are the weak links for domestic chains.; lead time Unknown; no sourced figure. Synthesis furnaces are custom high-pressure builds (not found quoted). [hypothesis] <https://cj.sina.com.cn/articles/view/2868676035/aafc85c302001vrk6>
7. **Substitutes**: In-situ synthesis in the growth furnace (inject P into In melt) instead of pre-synthesised polycrystal: Used by some, notably in LEC; lower yield and harder stoichiometry control for VGF. Partial substitute only. [hypothesis]; Recycled InP and indium from scrap/sputter targets, with refining: Meaningful marginal supply (indium is largely recycled), but needs 6N refining. Does not remove need for synthesis. [hypothesis]; Non-InP platforms (silicon photonics with external CW lasers still need InP; thin-film lithium niobate, GaAs QD lasers): Reduces but does not eliminate InP demand through 2030. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China placed indium phosphide and related indium compounds under export control in February 2025; further indium-related controls reported Feb 2026; June 2026 Reuters-sourced reports of slower approvals and tighter customs checks on indium exports. (2026-06) [hypothesis] <https://chinaglobalsouth.com/2026/06/19/china-indium-export-checks-ai-demand-surge/>; Shortage: SMM: average refined indium price up about 80% since start of 2026, decade high (refined indium, not 6N-specific). (2026) [hypothesis] <https://news.metal.com/newscontent/104102348-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>; Shortage: Yunnan Germanium (002428.SZ) says existing and under-construction InP wafer capacity is locked by customers through end-2027 and it has contracted 2027 InP raw material supply (Nov 10 2026 investor record). (2026-11-10) [hypothesis] <https://m.cls.cn/detail/2530539>; Shortage: Coherent 10-Q: expanding InP capacity in Sherman TX and Sweden to address increased demand and industry-wide shortage. (2026-11-04) [verified] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm>; Shortage: AXT 10-Q 2026-11-12: it invests in privately held Chinese raw-material companies to secure critical raw materials at competitive cost; raw material inventory rose to $42.0m from $24.1m at 31 Dec 2025. (2026-11-12) [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>; Pricing: Refined indium price roughly [withheld] YTD 2026 (SMM); 6N-specific price not found. (2026) [hypothesis] <https://news.metal.com/newscontent/104102348-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>
9. **Inputs (suppliers to the makers)**: 6N-7N high-purity indium metal (material; constrained: yes); 6N-7N red/yellow phosphorus (chemical; constrained: unknown); pBN crucibles and B2O3 encapsulant (component; constrained: unknown)
10. **Expansion equipment**: High-pressure InP synthesis furnaces (equipment; constrained: unknown)

### L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE (`sic-coated-graphite-susceptors`)

Claims by class: hypothesis 10 | priority medium

1. **Product**: Wafer carriers (susceptors, satellite discs, planetary-reactor ceiling/cover parts) machined from fine-grain, high-purity isostatic (CIP-molded) graphite, then purified (halogen, typically <5 ppm ash class) and coated with dense CVD silicon carbide (tens to ~100+ micrometres) so graphite does not outgas or contaminate InP/GaAs epitaxy. Reactor-specific geometry (Aixtron planetary satellites, Veeco/Emcore turbodisc carriers, 4-6 inch pockets). Consumable with periodic recoat or replacement. For some chemistries (GaN, high-temp SiC epi) TaC coating is an alternative. Not identical to SiC-epi susceptors, though the same makers serve both.
2. **Demand growth to 2030**: Unknown in physical units. Third-party market-report claims only: SiC-coated graphite susceptor market about $331M (2025) to $609M (2032), roughly 9% CAGR; another report $220M (2024) to $456M (2032). The two bases disagree. Toyo Tanso plans about 3x SiC susceptor capacity by 2028, but its demand is mostly SiC power-device epitaxy, not InP. (Search snippets of paid market reports (marketresearch.com / LP Information, issuu); not opened, no methodology. InP-specific susceptor demand not found; InP laser/EML epi growth (optical chain context) would raise installed MOCVD/MBE base and replacement demand, but no quantification found.) [hypothesis] <https://www.marketresearch.com/LP-Information-Inc-v4134/Global-SiC-Coated-Graphite-Susceptor-44861402/>
3. **Makers**: 9 makers: 2 keep, 3 keep_flagged, 4 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris (Poco Graphite) (NASDAQ:ENTG)
4. **Capacity**: Unknown in total. Only fragments: Toyo Tanso targets about 3x current SiC susceptor capacity by 2028 (press); Semicera (China, private) claims >10,000 susceptor units shipped in 2025 on about $55M revenue (self-reported marketing). (Press and company marketing snippets; no filing-level capacity data found. SEC full-text search returned zero hits for susceptor/SiC-coated graphite phrases among US filers, so the node is dominated by non-US private or foreign-listed makers.) [hypothesis] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (TSE:5310); Plans about 3x SiC susceptor production capacity by 2028; JPY 2.0bn SiC coating furnace at Production Technology Center (Kanonji) to start 2024; isostatic graphite capacity reinforcement at Takuma plant due to complete H2 2024; capex plan FY2024-28 raised to JPY 76.5bn (+49%); capex JPY 76.5bn FY2024-28 group plan; JPY 2.0bn coating furnace; 2024-2028; announced [hypothesis] <https://www.toyotanso.co.jp/News/180713.release.investment.sic.pdf>; Tokai Carbon (TSE:5301); New production facility commissioned 2023 for 200mm SiC wafer demand (unverified secondary claim); capex unknown; 2023; completed [hypothesis] <https://issuu.com/adityasable/docs/sic_susceptor_market>; Semicera (China, private); New 59,000 sqm campus for SiC, TaC, PyC coatings launched 2025; capex unknown; 2025; completed [hypothesis] <https://www.semi-cera.com/news/semicera-announces-new-manufacturing-facility-for-advanced-sic-tac-and-pyc-coating-technologies/>
6. **Qualification and lead times**: Customer (reactor OEM or fab) qualification on purity (particles, metal contamination, outgassing), coating uniformity and adhesion, thermal profile/emissivity and flatness of pockets, and thermal-cycle life; geometry is reactor-specific, so switching supplier needs requalification of epi uniformity and wavelength/thickness control. Lead time not found.; lead time Not found in a primary source; typical several months to a year is my inference only. [hypothesis]
7. **Substitutes**: TaC-coated graphite (higher-temperature, longer life; used in SiC and some GaN epi): Same makers (Toyo Tanso, Semicera, Tokai) offer it; costlier; needs requalification. Not a way around graphite-supplier concentration. [hypothesis]; Bare or pyrolytic-carbon (PyC) coated graphite: Used in some processes (Semicera lists PyC); contamination limits for InP/As/P chemistry unknown. [hypothesis]; Non-graphite carriers (molybdenum, sapphire, SiC bulk) in MBE and some MOCVD: MBE uses Mo blocks widely; for planetary MOCVD graphite is standard. Bulk sintered SiC is possible but costly. Feasibility for InP volume production unverified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary-source evidence of a susceptor shortage, price increase or allocation was found. Toyo Tanso management reportedly describes SiC-power-related demand as significantly declining as of FY2026 Q1, which points to spare capacity in SiC-coated graphite, not scarcity. (2026) [hypothesis] <https://quartr.com/events/toyo-tanso-co-ltd-5310-q1-2026_Ftgfj9Cb>
9. **Inputs (suppliers to the makers)**: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) (material; constrained: unknown); Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor (chemical; constrained: no; terminal: Commodity organosilicon chemical); Calcined petroleum coke and coal-tar pitch binder (raw_material; constrained: no; terminal: Commodity raw material); Precision CNC machining of graphite susceptor geometry (process; constrained: no; terminal: Generic machining)
10. **Expansion equipment**: CVD SiC coating furnaces and graphite purification/graphitization furnaces (equipment; constrained: unknown); Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite (equipment; constrained: unknown)

### L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces (`cvd-sic-coating-furnaces`)

Claims by class: management_projection 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: (a) Hot-wall vacuum CVD furnaces for depositing dense beta-SiC (typically MTS/H2 chemistry, about 1100-1400 C) on isostatic graphite susceptors, satellite discs and rings, with large batch chambers. (b) Graphite purification furnaces (halogen/Cl2 or vacuum, 2,200-2,400 C) and graphitization furnaces (Acheson or direct-resistance, up to about 3,000 C+) to get ash below ppm levels.
2. **Demand growth to 2030**: unknown; no furnace-unit forecast found. Derived demand follows MOCVD/epi susceptor volume (InP lasers, GaN, SiC epi), which is expected to rise with the 800G/1.6T transceiver ramp. (Only indirect evidence: Toyo Tanso plans JPY 12.5bn semiconductor capex FY2021-26 for coating and purification capacity (news, hypothesis class).) [unknown]
3. **Makers**: 5 makers: 1 keep, 1 keep_flagged, 3 not_checked; listed: PVA TePla AG (Xetra/Frankfurt (also Vienna):TPE), Chugai Ro Co., Ltd. (TSE:1964)
4. **Capacity**: unknown in absolute terms; Toyo Tanso coating capacity reportedly to rise about 50% vs 2022 after the new JPY 2bn furnace (Single Japanese press article (Newswitch) seen via search snippet; the article is from about 2022 and the later outcome was not verified.) [hypothesis] <https://newswitch.jp/p/35816>
5. **Capacity expansions**: Toyo Tanso (TSE 5310); New CVD-SiC coating furnace, Kannonji production technology center, JPY 2bn; adds +50% coating capacity vs 2022 (plan); capex JPY 2bn (plan); operation planned 2024; unknown [management_projection] <https://newswitch.jp/p/35816>
6. **Qualification and lead times**: Furnace qualification is internal to the coater: furnace and process must yield coating density, thickness uniformity and purity that the MOCVD customer (Aixtron, Veeco, epi houses) accepts, which then needs customer susceptor qualification (months to over a year, unconfirmed). Graphite purification needs halogen gas handling and scrubbers.; lead time One Chinese vendor listing states 5-6 months lead time for a SiC CVD coating furnace (marketing claim only). [hypothesis] <https://www.sinterhipfurnace.com/sale-49000398-silicon-carbide-cvd-coating-furnace-for-graphite-susceptor-or-etching-ring.html>
7. **Substitutes**: Buy coated susceptors from Chinese coaters (Semicorex etc.) instead of building furnaces: Partial; quality and purity qualification for InP epi unproven [hypothesis]; Bulk CVD SiC or solid SiC parts, or TaC/other coatings: Possible for some SiC epi uses; costly, not a drop-in for InP/GaN susceptors [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No evidence found of a furnace-maker shortage or allocation; furnaces are often in-house or custom built. Constraint is inferred only from the single-plant scale of Toyo Tanso spending. [hypothesis] <https://newswitch.jp/p/35816>
9. **Inputs (suppliers to the makers)**: High-purity graphite hot-zone parts and carbon felt insulation for furnaces (component; constrained: unknown); Methyltrichlorosilane (MTS) and process gases for CVD SiC (chemical; constrained: no; terminal: commodity chemical)
10. **Expansion equipment**: Vacuum pumps, halogen gas handling and scrubbers (equipment; constrained: unknown)

### L6 6N-7N high-purity indium metal (`high-purity-indium-6n-7n`)

Claims by class: verified 1, hypothesis 10, unknown 1 | priority high

1. **Product**: Refined indium metal at 99.9999% (6N) to 99.99999% (7N) purity, as ingot, shot or bar, further purified (zone refining, vacuum distillation, electro-refining) from 4N-5N refinery output. Main mass input to InP polycrystal synthesis (with 6N-7N red phosphorus) and to MOCVD precursors (TMI/TEI). Lower grades go to ITO, solders, CIGS and InSb.
2. **Demand growth to 2030**: Unknown for 6N-7N specifically. Primary indium demand is dominated by ITO, so InP is a small mass sink but the fastest-growing one; no sourced tonnage forecast for InP-grade indium found. (Not found within the search budget. Transceiver market growth in the engine context (LightCounting: Ethernet optical transceiver sales +120% in 2026, +76% in 2027) implies strong InP wafer demand, but I did not convert it to indium tonnes.) [unknown] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf>
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: Korea Zinc (KRX:010130), DOWA Holdings (TSE:5714), JX Advanced Metals (TSE:5016), 5N Plus (TSX:VNP), Umicore (Euronext Brussels:UMI)
4. **Capacity**: Global refined indium supply is roughly 1,000-1,400 t/yr; the 6N-7N share is unknown. Korea Zinc reportedly about 150 t/yr (about 11% of global demand). (The Korea Zinc figure is from a press snippet that I could not open. The 1,360 t total is my arithmetic (150 / 0.11), not a stated number. China is about 70% of supply per the engine's context (SMM, hypothesis).) [hypothesis] <https://www.asiae.co.kr/en/article/2025021808373763372>
5. **Capacity expansions**: Korea Zinc (KRX: 010130); Planned gallium plant at Onsan; expected to yield more than 16 t/yr of indium as by-product, with the gallium plant at 15 t/yr by 2028; adds more than 16 t/yr indium (by-product); capex unknown; 2028; announced [hypothesis] <https://www.asiae.co.kr/en/article/2025101912133200337>; 5N Plus (TSX: VNP); 50% expansion of the St. George, Utah facility (germanium, InSb, GaAs, CdTe, CZT); the release does not state indium capacity; adds about 50% of the site; indium share not disclosed; capex unknown; Construction from Q3 2026, completion in H2 2027; announced [hypothesis] <https://www.newswire.ca/news-releases/5n-to-expand-st-george-utah-production-facility-by-50-to-support-future-growth-857059381.html>
6. **Qualification and lead times**: InP substrate makers qualify indium lots on impurity profile (sub-ppm metals, low S, Si and Zn) and the resulting boule yield and dislocation density; the downstream substrate-to-laser-maker qualification takes many months. Specific indium-lot qualification times were not found.; lead time Unknown [hypothesis]
7. **Substitutes**: Recycled indium (ITO sputtering target scrap) re-refined to 6N: Feasible and widely used in Japan, Korea and China; supply is itself tied to ITO demand [hypothesis]; GaAs or silicon-photonics architectures that need less InP (external CW lasers still need InP): Partial; no substitute for InP in 1310/1550 nm lasers and detectors [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China controls on InP and indium compounds since Feb 2025, expanded Feb 4, 2026; scrutiny of indium metal export tightened in June 2026. Refined indium metal was not on the control list as of the reports found. [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-06-11/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre>; Shortage: US Defense Logistics Agency cancelled an indium metal solicitation, with sources citing lack of supply. [hypothesis] <https://www.fastmarkets.com/insights/us-defense-logistics-agency-cancels-indium-metal-request-sources-cite-lack-of-supply/>; Shortage: Lumentum 10-K FY2026 and Coherent 10-K FY2026 list InP among materials available from a single or limited number of suppliers; Broadcom's 10-Q (Sept 2026) says the same for InP wafers. [verified] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm>; Pricing: Refined indium started 2026 at $383/kg and peaked at $408/kg in June (USGS price series, per search summary). Other series differ: SMM and Expert Market Research show roughly $680-775/kg. The engine context's 'about [withheld] YTD' remains hypothesis. [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf>; Pricing: China indium-related exports in July 2026 were about 20.3 t, down 66.8% YoY, under export controls (SMM, customs data). [hypothesis] <https://news.metal.com/newscontent/MEYHICMJFQ7INA4FCWCMUFSH47B4E3DUMRVOEWI-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>
9. **Inputs (suppliers to the makers)**: Zinc smelter indium-bearing residues and concentrate (raw_material; constrained: yes; terminal: By-product of mined zinc ore.)
10. **Expansion equipment**: Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal (equipment; constrained: unknown)

### L6 High-pressure InP synthesis furnaces (`inp-polycrystal-synthesis-furnaces`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: High-pressure (tens of bar) in-situ or injection InP synthesis systems that react 6N-7N indium with red or white phosphorus in a pressure vessel to produce stoichiometric polycrystalline InP charge for VGF/VB/LEC growth. Specific pressure, charge size and grade specifications were not found in any primary source.
2. **Demand growth to 2030**: Unknown for synthesis furnaces specifically. Only a PVA TePla estimate of 510-580 InP growth furnaces (a different product), relayed by an analyst note. (Edison Research summary seen only as a search snippet and not opened. Synthesis-system demand is not quantified anywhere I found.) [hypothesis] <https://www.edisongroup.com/research/q2-the-trough-long-term-drivers-expand/BM-3675/>
3. **Makers**: 1 makers: 1 keep_flagged; listed: PVA TePla AG (XETRA:TPE.DE)
4. **Capacity**: Unknown. No merchant capacity figure for InP synthesis furnaces, or for the polycrystal they produce, was found. (No SEC or primary-source figure found.) [unknown]
5. **Capacity expansions**: PVA TePla; InP is named as an R&D and growth focus, with the first InP synthesis systems ordered and being delivered in 2026.; 2026; unknown [hypothesis] <https://quartr.com/events/pva-tepla-ag-tpe-q2-2026_FG5b9chq>
6. **Qualification and lead times**: Not found in any source. Inferred only: synthesis charge purity (low Si, S, Fe) feeds directly into substrate yield, so substrate makers must requalify any new polycrystal source.; lead time Equipment lead time not found. [hypothesis]
7. **Substitutes**: In-house synthesis (substrate makers build their own, as AXT's raw-material subsidiaries and Sumitomo Electric reportedly do) or in-situ synthesis inside the LEC puller.: Feasible but not a way around the equipment need. It means building or buying the same class of tool. Source: engine context only. [hypothesis]; Buying finished polycrystal or indium-phosphorus melt from third parties.: Limited by merchant polycrystal capacity, which is the constraint itself. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: PVA TePla InP synthesis systems are in the order book (Q1 2026) and first systems are being delivered in 2026. Customer and value are not named. [hypothesis] <https://www.edisongroup.com/research/strong-order-momentum-continues/bm-3035>
9. **Inputs (suppliers to the makers)**: High-pressure vessels, forgings and refractory or quartz liners for synthesis (component; constrained: unknown); PBN crucibles and high-purity graphite hot-zone parts (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) (`semiconductor-grade-isostatic-graphite`)

Claims by class: hypothesis 8 | priority medium

1. **Product**: Isotropic graphite blocks, CIP-molded from fine coke/pitch powder (grain about 5-20 um), baked, graphitized and halogen-purified to very low ash (semiconductor grade is low-ppm; some Chinese makers claim 6N). Supplied as blocks/discs, then machined and SiC CVD-coated into MOCVD/MBE susceptors and satellite discs.
2. **Demand growth to 2030**: No quantified InP/MOCVD figure found. Toyo Tanso targets SiC-semiconductor sales about [withheld] FY2023 by FY2028; China special-graphite demand 115kt (2019) to 250kt (2024). Toyo Tanso also reports SiC demand declining in FY2026 Q1. InP epi is a small slice. (Search snippets only; pages not opened.) [hypothesis] <https://marketscreener.com/quote/stock/TOYO-TANSO-CO-LTD-6498714/news/Toyo-Tanso-Medium-Term-Management-Plan-2024-2028-46114412>
3. **Makers**: 7 makers: 2 keep, 5 keep_flagged; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), Mersen (Euronext Paris:MRN), SGL Carbon SE (Xetra:SGL), Fangda Carbon New Material (SSE:600516), Dongfang Tanso (Dongfang Carbon) (Beijing Stock Exchange:832175)
4. **Capacity**: Global total not found. Toyo Tanso: 15,000 t/yr system decided 2007, plus about 30% material capacity increase vs 2019 during 2024. Mersen Columbia TN: 2,000 t/yr isostatic. SGL Bonn: 5,000 to 15,000 t/yr (2010 announcement). Dongfang Tanso (BSE 832175): 10,000 t/yr isostatic line. (Snippets and a 2010 trade-press item; none opened or current.) [hypothesis] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (5310.T); New purification-process building at Takuma (Kagawa), JPY5bn, +50% purification capacity vs 2022, due 2025; SiC-coating furnace completed 2H2024; capex plan JPY76.5bn FY2024-28; capex JPY5bn (plant); JPY76.5bn (plan); 2024-2026; announced [hypothesis] <https://newswitch.jp/p/41808>; Mersen; US isostatic graphite production at Columbia TN; acquired Graphite Machining Inc. July 2024; 2024; completed [hypothesis] <https://us.mersen.com/en/news-and-events/acquisition-specialty-graphite-production-capacity-mersen>
6. **Qualification and lead times**: Sub-ppm to low-ppm metal impurities, density/grain uniformity, then SiC coating adhesion and thermal-cycle life; every reactor/epi customer qualifies susceptor plus graphite. Lead times not found. [hypothesis]
7. **Substitutes**: Coated metal or SiC/ceramic bulk susceptors; extruded graphite for non-critical parts: Low for MOCVD heated susceptors (graphite thermal and RF coupling properties); partial for some hot-zone parts. Unverified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary shortage or allocation evidence found; SiC-linked demand reported weak in 2026 (Toyo Tanso, SGL). (2026) [hypothesis] <https://envalith.com/en/companies/5310/overview>; Pricing: None found for isostatic graphite; GrafTech electrode price hikes are a different product. [hypothesis] <https://www.nasdaq.com/press-release/graftech-announces-graphite-electrode-price-increase-2026-03-26>
9. **Inputs (suppliers to the makers)**: Fine calcined coke filler and coal-tar/petroleum pitch binder (raw_material; constrained: unknown); Halogen gases (chlorine/freon) for purification (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Halogen purification and graphitization furnaces (equipment; constrained: unknown); Large cold isostatic presses (CIP) (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) `pluggable-transceivers` (not researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (not researched)
    - L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) `optical-fiber-preform` (not researched)
      - L3 Germanium tetrachloride (GeCl4), fiber-optic grade `germanium-tetrachloride` (not researched)
    - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (not researched)
  - L2 Free-space optical isolators `optical-isolators` (not researched)
    - L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) `faraday-rotator-garnet` (not researched)
  - L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) `vcsels` (not researched)
    - L3 GaAs substrates (6-inch, for VCSELs) `gaas-substrates` (not researched)
      - L3 High-purity gallium (6N-7N) `high-purity-gallium` (not researched)
      - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched)
        - L4 Boric acid / boron oxide feedstock for B2O3 encapsulant `boron-oxide-feedstock` (not researched; terminal: Mined borate / commodity chemical; constrained: no)
        - L4 Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD `boron-halide-ammonia-precursors` (not researched; terminal: Commodity industrial gases; constrained: no)
        - L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure) `pbn-cvd-furnaces` (researched; constrained: unknown)
          - L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers `custom-high-temp-vacuum-furnace-builders` (not researched; constrained: unknown; not followed: agent cap for this run)
          - L5 Electronic-grade BCl3 and NH3 precursors `bcl3-boron-halide-nh3-gases` (not researched; terminal: Commodity specialty chemicals; constrained: no)
          - L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD `high-purity-graphite-hot-zones` (not researched; constrained: unknown)
        - L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD `high-purity-graphite-mandrels` (not researched; constrained: unknown)
      - L4 VGF/VB crystal growth furnaces for InP and GaAs `vgf-crystal-growth-furnaces` (researched)
        - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched) (seen above)
        - L5 High-purity graphite hot zones, heaters and insulation `hot-zone-graphite-insulation` (not researched; constrained: unknown)
        - L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus `inp-polycrystal-synthesis` (researched; constrained: yes)
          - L6 6N-7N high-purity indium metal `high-purity-indium-6n-7n` (researched; constrained: yes)
            - L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal `indium-purification-equipment` (not researched; constrained: unknown; not followed: agent cap for this run)
          - L6 6N-7N red/yellow phosphorus `high-purity-phosphorus-6n-7n` (not researched; constrained: unknown)
          - L6 High-pressure InP synthesis furnaces `inp-polycrystal-synthesis-furnaces` (researched; constrained: unknown)
            - L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis `high-pressure-vessels-forgings` (not researched; constrained: unknown)
            - L7 PBN crucibles and high-purity graphite hot-zone parts `pbn-crucibles-graphite` (not researched; constrained: unknown)
          - L6 pBN crucibles and B2O3 encapsulant `pbn-crucibles-b2o3` (not researched; constrained: unknown)
        - L5 Pressure vessels, multi-zone power and temperature controls `high-pressure-vessels-controls` (not researched; constrained: unknown)
  - L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) `cw-dfb-lasers` (not researched)
    - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (not researched)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (not researched)
      - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (not researched)
        - L3 High-purity indium (6N-7N) and InP polycrystalline feedstock `indium-and-inp-polycrystal` (researched)
          - L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling `high-purity-quartz-graphite-crucibles-indium` (not researched; constrained: unknown)
          - L4 Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust) `zinc-smelter-indium-residues` (not researched; terminal: By-product of mined zinc ore; cannot be decomposed further.; constrained: yes)
          - L4 Recycled ITO sputtering-target scrap (4N indium feed) `indium-itos-scrap-recycling` (researched; constrained: unknown)
            - L5 Electrolysis and acid-leach refining lines for indium reclaim `indium-electrolytic-refining-equipment` (not researched; constrained: unknown)
            - L5 ITO target manufacturing and display sputtering fabs (source of scrap) `ito-target-makers-scrap-supply` (not researched; constrained: no)
          - L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium `zone-refining-vacuum-distillation-equipment` (not researched; constrained: unknown)
        - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched) (seen above)
        - L4 VGF/VB crystal growth furnaces for InP and GaAs `vgf-crystal-growth-furnaces` (researched) (seen above)
      - L3 MOCVD-grade phosphine and arsine `hydride-gases` (not researched)
      - L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) `mocvd-precursors` (researched)
        - L3 High-purity gallium (6N-7N) `high-purity-gallium` (not researched) (seen above)
        - L3 High-purity indium (6N-7N) and InP polycrystalline feedstock `indium-and-inp-polycrystal` (researched) (seen above)
        - L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification `mo-synthesis-alkyl-feedstock` (not researched; constrained: unknown)
        - L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers `mo-cylinders-valves-purifiers` (not researched; constrained: unknown)
        - L4 High-purity red/yellow phosphorus and 7N arsenic `high-purity-red-phosphorus-arsenic` (researched; constrained: unknown)
          - L5 Crude arsenic metal/arsenic trioxide from smelter by-product `crude-arsenic-trioxide` (not researched; terminal: Smelter by-product commodity; constrained: unknown)
          - L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification `zone-refining-sublimation-equipment` (not researched; constrained: unknown)
          - L5 Yellow (white) phosphorus feedstock and electric-furnace phosphorus `yellow-phosphorus-crude` (not researched; terminal: Commodity chemical from phosphate rock; purification is the value-add of the node; constrained: unknown)
        - L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification `trace-impurity-analytics` (not researched; constrained: unknown)
        - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown)
          - L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) `mocvd-gas-delivery-mfc` (not researched; constrained: unknown)
          - L5 In-situ reflectance, curvature and temperature metrology for MOCVD `mocvd-insitu-metrology` (not researched; constrained: unknown)
          - L5 Pyrolytic boron nitride crucibles and effusion cells for MBE `pbn-crucibles-effusion-cells` (not researched; constrained: unknown)
          - L5 Quartzware, showerheads and reactor liners `mocvd-quartzware-showerheads` (not researched; constrained: unknown)
          - L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE `sic-coated-graphite-susceptors` (researched; constrained: unknown)
            - L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces `cvd-sic-coating-furnaces` (researched; constrained: unknown)
              - L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces `furnace-hot-zone-graphite-insulation` (not researched; constrained: unknown)
              - L7 Methyltrichlorosilane (MTS) and process gases for CVD SiC `mts-methyltrichlorosilane-precursor` (not researched; terminal: commodity chemical; constrained: no)
              - L7 Vacuum pumps, halogen gas handling and scrubbers `furnace-vacuum-pumps-gas-scrubbing` (not researched; constrained: unknown)
            - L6 Calcined petroleum coke and coal-tar pitch binder `petroleum-coke-pitch-feedstock` (not researched; terminal: Commodity raw material; constrained: no)
            - L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite `cip-presses-graphite-forming` (not researched; constrained: unknown)
            - L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) `semiconductor-grade-isostatic-graphite` (researched; constrained: unknown)
              - L7 Fine calcined coke filler and coal-tar/petroleum pitch binder `graphite-calcined-coke-pitch-binder` (not researched; constrained: unknown; not followed: agent cap for this run)
              - L7 Halogen gases (chlorine/freon) for purification `halogen-purification-gases` (not researched; terminal: Commodity chemical; constrained: no)
              - L7 Halogen purification and graphitization furnaces `graphite-purification-furnaces` (not researched; constrained: unknown; not followed: breadth limit)
              - L7 Large cold isostatic presses (CIP) `graphite-cip-presses` (not researched; constrained: unknown)
            - L6 Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor `methyltrichlorosilane-mts` (not researched; terminal: Commodity organosilicon chemical; constrained: no)
            - L6 Precision CNC machining of graphite susceptor geometry `precision-graphite-machining` (not researched; terminal: Generic machining; constrained: no)
          - L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust `mocvd-vacuum-and-abatement` (not researched; constrained: unknown)
      - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (not researched) (seen above)
    - L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography `grating-lithography` (not researched)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (not researched)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (not researched)
    - L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving `facet-coating` (not researched)
  - L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs `photodetectors` (not researched)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (not researched) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (not researched) (seen above)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (not researched) (seen above)
  - L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane `eml-lasers` (not researched)
    - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (not researched) (seen above)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (not researched) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (not researched) (seen above)
    - L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography `grating-lithography` (not researched) (seen above)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (not researched) (seen above)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (not researched) (seen above)
    - L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving `facet-coating` (not researched) (seen above)
  - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (not researched) (seen above)
  - L2 Micro thermoelectric coolers (TEC) `thermoelectric-coolers` (not researched)
  - L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO `micro-optics-lenses` (not researched)
  - L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) `optical-dsps` (not researched)
  - L2 Silicon photonics PICs and foundry capacity `siph-pics` (not researched)
    - L3 Photonics-SOI wafers (200/300mm) `photonics-soi-wafers` (not researched)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (not researched) (seen above)
    - L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) `siph-wafer-test` (not researched)
  - L2 TIAs and laser/modulator drivers `tia-drivers` (not researched)
  - L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane `tfln-modulators` (not researched)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (not researched)
  - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (not researched) (seen above)
- L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules `cpo-optical-engines` (not researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (not researched) (seen above)
  - L2 Free-space optical isolators `optical-isolators` (not researched) (seen above)
  - L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) `cw-dfb-lasers` (not researched) (seen above)
  - L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs `photodetectors` (not researched) (seen above)
  - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (not researched) (seen above)
  - L2 Micro thermoelectric coolers (TEC) `thermoelectric-coolers` (not researched) (seen above)
  - L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO `micro-optics-lenses` (not researched) (seen above)
  - L2 Silicon photonics PICs and foundry capacity `siph-pics` (not researched) (seen above)
  - L2 TIAs and laser/modulator drivers `tia-drivers` (not researched) (seen above)
  - L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane `tfln-modulators` (not researched) (seen above)
  - L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) `cpo-advanced-packaging` (not researched)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (not researched) (seen above)
  - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (not researched) (seen above)
  - L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) `siph-wafer-test` (not researched) (seen above)
- L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) `fiber-cabling-connectivity` (not researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (not researched) (seen above)
  - L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) `optical-fiber-preform` (not researched) (seen above)
- L1 Optical circuit switches (OCS) `optical-circuit-switches` (not researched)
  - L2 OCS MEMS mirror arrays and 2D fiber collimator arrays `ocs-mems-mirror-arrays` (not researched)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (not researched) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| AXT Inc | NASDAQ:AXTI | unknown (-) | strong | pbn-crucibles, vgf-crystal-growth-furnaces, inp-polycrystal-synthesis, high-purity-red-phosphorus-arsenic | Included as the demand anchor and as the only SEC-verified pBN crucible seller. 10-Q: its subsidiary makes pBN crucibles used in its own ingot growth and sold on the open market; raw materials revenue rose on refined gallium and pBN crucibles. Raw materials (gallium, pBN, B2O3) were [withheld] of [withheld]  | Market cap; Export permit renewal risk; pBN crucible revenue split and third-party sales; Whether it is already priced as the InP play (known to engine) |
| Veeco Instruments | NASDAQ:VECO | unknown (-) | strong | mocvd-reactors | One of two Western production MOCVD makers shown qualified for InP optical lasers (with Aixtron), plus MBE. 10-Q 2026-11-04 states AI demand via silicon photonics and InP lasers; compound semiconductor was 19% of Q3 revenue, up 268% (company-sourced). Earnings lever: laser-maker orders, which manage | Merger terms and what Axcelis holders get; Where the $250M order statement came from; Market cap |
| Aixtron SE | Xetra:AIXA | unknown (-) | moderate | mocvd-reactors | Tool of record for InP laser epi (G10-AsP). Backlog EUR549.4M at 2026-09-30 vs EUR257.8M at end-2025 and Q3 orders EUR274.9M (+122%), about 68% optoelectronics (press summaries, hypothesis). Lumentum ordered multiple G10-AsP systems (announced 2026-05-19, value undisclosed). Large relative to its si | Press release was not opened; confirm text; Market cap and how much is already in the price; Share of InP in the backlog |
| Nippon Chemical Industrial Co., Ltd. (new to the engine) | TSE:4092 | unknown (-) | moderate | high-purity-red-phosphorus-arsenic, mocvd-precursors | Makes 6N red phosphorus, the phosphorus feed for InP polycrystal and phosphine. Announced in Aug 2026 a roughly 60% capacity increase at Fukushima No.2, onstream within FY2027, explicitly for InP optical devices. Press says it and Rasa Industries split the world market, so qualified supply is two or | Get the TDnet release of Aug 2026 (capex amount, tonnes, start date); Red phosphorus share of sales and margin; Rasa Industries (TSE 4022, not verified as listing) as a second name; Any customer agree |
| PVA TePla AG | XETRA:TPE | unknown (2026-11-14) | moderate | vgf-crystal-growth-furnaces, inp-polycrystal-synthesis-furnaces, inp-polycrystal-synthesis, cvd-sic-coating-furnaces | Only merchant furnace builder identified for InP crystal growth (Kronos VGF, special InP version to 40 bar) and first InP synthesis systems. Constraint: the largest substrate makers build furnaces in-house, so a merchant supplier is scarce, and AXT alone guides to 5-6x InP furnace-hours versus end-2 | Size and customers of InP synthesis and VGF orders; share of order book; Read the Kronos product page and annual report (verifier says never opened); Why Q3 revenue slipped and whether InP orders are  |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | weak | mocvd-precursors | Metalorganic precursor maker (TMIn, TMGa, TMAl) and phosphine; reported TMIn nameplate 5 t/yr with about 2 t/yr laser-grade, said to be full with orders booked to 2027 and over 80% domestic share. TMIn is a small dollar market (third-party reports $47-82M, disagreeing 2x) but a purity-gated input to | Annual report MD&A search: 南大光电 三甲基铟 年度报告; TMIn revenue and margin; Feiyuan Gas ownership; Whether any non-Chinese InP epi house qualifies Nata; Market cap |
| Riber SA | Euronext Growth Paris:RIB | unknown (-) | weak | mocvd-reactors | Production MBE systems for InP and GaAs lasers; MBE was about 77% of 2025 revenue (30.9 of 40.3, calculated from press numbers) and 12 MBE machines were delivered in 2025. A very small company where a few laser-maker orders would change earnings. | Order intake and backlog from the latest results; Any InP optical customer; Market cap and liquidity |
| Toyo Tanso Co., Ltd. (new to the engine) | TSE:5310 | unknown (-) | weak | sic-coated-graphite-susceptors, semiconductor-grade-isostatic-graphite | Confirmed by the verifier as a maker of isostatic graphite and SiC-coated susceptors; FY2025 (Mar 2025) net sales JPY 46.2bn. It is a watch candidate rather than a thesis: the SiC-power demand it serves is reported weak in FY2026 Q1, so spare capacity, not scarcity, is the evidence. Upside only if I | InP share of susceptor sales; Securities report segment data; Market cap with a source |
| Yunnan Germanium Co., Ltd. (new to the engine) | SZSE:002428 | unknown (2026-11-10) | weak | inp-polycrystal-synthesis | Chinese germanium and InP wafer maker (Yunnan Xinyao). A Nov 10 2026 investor record, per CLS news, says existing and under-construction InP wafer capacity is locked by customers through end-2027 and 2027 InP raw material supply is contracted. That is the strongest 'sold out' statement in the batch, | Obtain the Shenzhen investor-relations record itself; InP wafer capacity and share of revenue; Qualification at non-Chinese laser makers |

### Private makers to watch

- Nouryon (HPMO) (Nouryon, Carlyle-owned): Major TMIn and metalorganic precursor maker; no public exposure.
- Dockweiler Chemicals (Private): Metalorganic precursor maker; low confidence.
- Schunk Xycarb Technology (Schunk Group (private, Germany)): SiC-coated graphite susceptors; no shortage evidence.
- Shaanxi Indium Jie (Private, China): Merchant InP polycrystal, about 50 t existing plus 200 t phase 2 targeted for end-2026 (press).
- Indium Corporation (Private, US): High-purity indium processor; relevant to ex-China supply.
- Rasa Industries (Believed listed in Tokyo (TSE 4022, not verified)): Named in press as the other high-purity red phosphorus maker; check listing and evidence.

### Rejected

- Korea Zinc: Large cap; indium is a minor by-product refined to about 5N, not the 6N-7N the chain needs; the 97 t and [withheld] t figures are press only and the market cap given earlier was unsourced.
- Hakuto: Verifier: trading company and agent, no pBN furnace capability shown.
- Sumitomo Electric, JX Advanced Metals (as furnace or polycrystal makers), Kobelco: Dropped by verifier: no source for the furnace or polycrystal claims; captive use anyway. JX stays relevant for InP substrates only.
- Axcelis: Does not make the product; only the acquirer of Veeco.
- AMEC and Taiyo Nippon Sanso: Different grade (GaN LED or power), no InP tool shown; dropped by verifier.
- SCI Engineered Materials: Consumer of indium, not a refiner or precursor maker.
- Umicore, Yunnan Chihong, Ibiden, PPM Pure Metals, the Dowa/JX/Umicore/5N/Vital bundle: Verifier dropped: no evidence or placeholder source, or not a public company.
- Dowa, 5N Plus, Mersen, SGL Carbon, Tokai Carbon, Entegris, Merck KGaA, Fangda Carbon, Dongfang Tanso: Product link to the InP chain is unverified or immaterial to earnings. 5N Plus-Teck is an MOU with no date or value. SGL reports SiC weakness; Entegris and Merck are large and already followed.
- CVD Equipment Corp: Its MOCVD tool is R&D grade, not a production InP reactor; not a meaningful supplier.
- Kennametal, Shin-Etsu, Morgan Advanced Materials: pBN named only in market-report lists or an unopened page, and immaterial to such large companies.
- Indium Target New Materials (000711): Loss-making with tiny volume; not a refiner or precursor maker.

### Chain findings

- The tightest verified constraint is InP substrates and the capacity behind them: Coherent's 10-Q (2026-11-04) cites an 'industry-wide shortage', and AXT's Q3 revenue is $73.4M vs $28.0M a year earlier. The constraint is substrates, not the equipment that makes them.
- Reactors are the second real queue: Aixtron backlog EUR549.4M with about 12-month lead times, and Veeco guides InP laser deliveries to accelerate in 2027. Most of this evidence is press or management commentary, not filings.
- Furnaces: no filing shows a merchant-furnace bottleneck. Big substrate makers build in-house; PVA TePla is the only merchant name, and its InP evidence is one Edison snippet.
- Inputs: indium (+80% year to date per SMM, unverified, and USGS series differ: $383-408/kg) and China's export controls on InP and indium compounds are the likeliest cause of price pressure. The precursor market is small in dollars ($47-82M TMIn), so it matters through purity and supply security rather than revenue size.
- Not a bottleneck on the evidence found: SiC-coated graphite susceptors and isostatic graphite (SiC-power demand weak at Toyo Tanso and SGL), and pBN crucibles (AXT raw materials only 13% of revenue, no price or allocation evidence).
- Red phosphorus is the most under-covered node: a duopoly per press (Nippon Chemical and Rasa Industries) with a 60% expansion announced by Nippon Chemical, yet no English-language or filing coverage.
- Gaps: web budget was 2 of 3 searches used; SEC searches for trimethylindium and InP sole-source returned no foreign makers, so no new private makers were discovered. Market caps are mostly unknown; only PVA TePla has one (secondary, [withheld] on 2026-11-14).

## Bottleneck hypotheses

Written in the form: demand in units, content per unit, number of qualified makers, then one candidate with its market cap, capacity and agreements. The top three by rank were each given to a skeptic told to refute them. A refuted hypothesis is kept as a record of what does not hold.

### 1. H1-inp-substrate-axt: survived skeptic (confidence medium); evidence high

Global EML plus CW-DFB InP laser capacity is expected to reach about 50.7M units per month in 2026, roughly double 2025, i.e. about +25M units/month (TrendForce, Jun 2026; the increment is my calculation). Each 800G module needs 4 (4x200G) to 8 (DR8) InP lasers and each 1.6T DR8 needs 8 (Mitsubishi Electric), all grown on InP substrates. Only 3 manufacturers supply InP substrates at scale, Sumitomo Electric, AXT and JX, with about 90% combined (Reuters via miningweekly; AXT 10-Q names Sumitomo and JX as its InP competitors). One of them, AXT (NASDAQ:AXTI), has a market cap of about [withheld] (2026-12-01, upstream research record, not re-verified). It is reportedly ahead of plan to double InP capacity in 2026, but its exports are gated by Chinese MOFCOM permits, with a backlog of orders awaiting permits (10-Q). In July 2026 it signed a capacity reservation agreement running to CY2031 with Lumentum ($43.5M initial deposit, SEC exhibit 10.1), plus a $22.3M 6-inch InP prepayment from Coherent (8-K).

- Path: L0 AI data center buildout > pluggable-transceivers > eml-lasers / cw-dfb-lasers / photodetectors > inp-epiwafers > inp-substrates
- Demand: Combined EML plus CW-DFB laser capacity is ~50.7M units/month in 2026, roughly double 2025. Lumentum's CEO puts the EML and pump-laser supply gap above 30%. Chinese industry reports put 2026 InP substrate demand at 2.6-3.0M wafers/yr against ~0.75M effective capacity, with 24-40 week lead times; the wafer-size basis is unstated, so treat it as directional. Coherent's 10-Q says it is expanding InP 'to address ... industry-wide shortage'. (industry_report | https://www.trendforce.com/presscenter/news/20260603-13077.html ; news | https://www.tomshardware.com/tech-industry/semiconductors/lumentum-ceo-says-the-indium-phosphide-shortage-will-become-worse-than-memory ; web_snippet | https://www.huxiu.com/article/4883468.html ; sec_filing |)
- Content per unit: 4 EMLs per 800G (4x200G), 8 per 1.6T (8x200G) per Mitsubishi Electric; 8 per 800G DR8 (8x100G). Plus one InP PD per lane (4-8 per module, estimate) unless Ge-on-Si PDs are used. Estimate: a 3-inch InP wafer (~45 cm2) carries thousands to tens of thousands of laser dies before yield (die area ~0.1-0.3 mm2). So substrate cost per laser is small, and demand is price-inelastic once a substrate is qualified. (company_release | https://www.businesswire.com/news/home/20230301005514/en/ (Mitsubishi: four 200G EMLs make 800G, eight make 1.6T); die-count figure is my estimate)
- Qualified makers: 3 at scale (about 90% combined), plus 2-3 smaller (Freiberger 4-inch, Yunnan Xinyao 4-inch, pre-revenue Chinese entrants): Sumitomo Electric Industries (TSE:5802), AXT Inc / Beijing Tongmei (NASDAQ:AXTI), JX Advanced Metals (TSE:5016), Freiberger Compound Materials (private), Yunnan Xinyao / Yunnan Germanium (SZSE:002428)
- Candidate: AXT Inc. (NASDAQ:AXTI), market cap unknown
  - Capacity: Upstream record: ahead of plan to double InP capacity in 2026, InP backlog above $100M (Q3 2026 trade press). 10-Q: April 2026 net proceeds of $600.1M earmarked to raise Tongmei InP capacity 'for export worldwide'; land in Tongzhou, Beijing bought for ~$17.2M for future expansion; 6-inch InP in development. The binding limit is MOFCOM permits ('backlog of orders for which we have not yet received permits'). Q3 2026 ship-to mix: China 55%, Europe 20%, APAC ex-China 13%, Taiwan 10%, Japan 1%, North America 1%. Wafers per year: unknown.
  - Agreements: Confirmed: Lumentum Capacity Reservation Agreement dated 2026-07-26, CY26-CY31, initial deposit $43.5M, minimum order quantities redacted, covering an InP wafer AXT 'is currently developing' (ex_1017241). A second $43.5M deposit in 2028 is trade press only. Confirmed: Coherent Master Development and Supply Agreement, June 2026, 6-inch InP, $22,288,500 prepayment, 3-year term (8-K). Unverified: Casela ~$25.4M (trade press). 10-Q aggregate: ~$179.5M of contractual advance payments, ~$92.4M received by 2026-09-30, possibly refundable. Oct 2026: Tongmei equity of ~$285-545M from New Investors with redemption rights.
  - Check (confirmed): Lumentum capacity reservation agreement (2026-07-26): term, deposits, minimum quantities, most-favored pricing or right of first offer: Confirmed by the 8-K (filed 2026-07-29) and the redacted contract, filed as Exhibit 10.1 to the Q3 10-Q on 2026-11-12. TERM: 6 years from the effective date, renewable in 1-year periods by written agreement. The press release instead says 'running through December 31st, 2031', and Table A covers CY26-CY31. DEPOSITS: an initial deposit of $43.5M, due within 30 business days. A second deposit of $43
  - Check (confirmed): backlog of orders awaiting Chinese export permits: The Q3 2026 10-Q (filed 2026-11-12) confirms that a backlog exists. The company does not quantify it in dollars or units. Context from the filing: Tongmei received its first InP export permits from China's Ministry of Commerce on 2025-06-11, for certain customers in Europe and Japan. The company 'can reasonably expect' permits for shipments to the U.S. to 'eventually be granted', but the timing is
  - Check (partly): reported $25.4M prepayment from Casela: The claim mislabels the $25.4M. It is the TOTAL value of Casela's binding 2027 purchase commitment (RMB 173,000,000), not a prepayment. The contract is a Long-term Supply Agreement signed 2026-06-11 between Tongmei and Nanjing Casela Technologies, with deliveries running from 2027-01-01 to 2027-12-31. The 'prepayment' in the filing is 50% of the price (about $12.7M), due within 15 business days of
  - Check (partly): October 2026 Tongmei equity financing from new investors: amount, valuation, redemption rights, resulting AXT ownership of Tongmei: The agreements were signed 2026-10-27 (8-K filed 2026-10-28). INVESTORS: BNK-B3 HK Holdings Limited, managed by an unnamed 'leading Asia asset manager', plus other institutions, 'including an institutional investor who is an affiliate of an existing customer'. AMOUNT: confirmed. The minimum is RMB 1,912,350,000 (about $285M) and the maximum RMB 3,668,639,053.25 (about $545M); these USD figures are
  - Check (confirmed): InP capacity doubling in 2026: The CEO said in the Q3 2026 earnings release (Exhibit 99.1 to the 8-K filed 2026-10-29) that AXT committed to double InP capacity in 2026 and has surpassed that goal. He also said the 2026 InP revenue opportunity has more than quadrupled. These are management statements: no wafer counts or capacity units are disclosed, so the size of the expansion cannot be checked independently. Other filings say
- Profit impact: Already large. Q3 2026 revenue was $73.4M (+162.6% y/y) with gross margin 56.0% (22.3% a year earlier), operating income $28.4M and net income to AXT $25.7M ($0.39 diluted) (10-Q). My estimates from there: annualized Q3 gives [withheld] P/E on a [withheld] cap, and EV ~[withheld] (cap - [withheld] cash and investments + [withheld] short-term loans) gives [withheld] annualized operating income. In a scenario where 2026 capacity doubles and is permitted at Q3 economics, InP revenue is ~[withheld], total ~[withheld] and operating income ~[withheld], about [withheld] EV/EBIT. That upside is diluted by Chinese tax, the existing 7.28% Tongmei minority, the new Tongmei investors and possible most-favored pricing for Lumentum. Net: meaningful further upside only if permits flow; the shortage itself is largely visible in the price.
- Unknown: AXT's own share of merchant InP supply (Reuters gives only AXT+Sumitomo combined); InP capacity in wafers per year and the size of the permit backlog; Wafer diameter and quantities in the Lumentum agreement (redacted); Whether the most-favored pricing and right of first offer for Lumentum are in the agreement (upstream record; not confirmed in my quote pass); Valuation and dilution of the Oct 2026 Tongmei financing; Basis of the 2.6-3.0M wafers/yr demand figure; data-center laser die counts alone seem too small to explain it (my estimate), so non-datacom InP demand or yield loss must matter
- Would be disproved by: MOFCOM slows or revokes InP export approvals (watch Q4 2026 and Q1 2027 Europe, Japan and North America ship-to revenue in the 10-K and 10-Q); InP revenue stalls near the Q3 2026 run-rate despite the capacity doubling, which would show permits rather than crystal growth are the binding limit; Sumitomo Electric (3.1x by FY2028) or JX (7-10x, mostly after 2028) bring capacity in earlier, or Coherent's in-house 6-inch InP cuts merchant demand; AXT's 6-inch development (the subject of both the Lumentum and Coherent deals) slips, triggering refunds of advances; Transceiver shortage eases by end-2026 as LightCounting expects, and InP ASPs fall; Tongmei financing and redemption terms leak more value to minority holders than the market expects
- Skeptic: Web search was unavailable for this whole run because the shared per-turn search budget was used up. None of the non-SEC sources were re-checked: TrendForce's [withheld]/month, the Reuters share split (AXT+Sumitomo [withheld], JX [withheld]), Mitsubishi's lasers per module, the Lumentum CEO's >[withheld] gap, the Chinese [withheld] wafers/yr demand figure, 'ahead of plan to double InP capacity', the Casela deal and the market cap. They rest only on the upstream records in sectors/datacenter/chains/optical.json. Only the SEC claims below were verified.
- Skeptic: Market cap has no source. The [withheld] figure comes from an upstream record with no underlying document, so under the evidence rules market_cap_usd should be null. The only SEC price point is the April 2026 offering at [withheld] a share (10-Q). With [withheld] shares outstanding on 2026-11-04 (10-Q cover), that price implies about [withheld] (my arithmetic, not a stated market cap). [withheld] would mean about [withheld] a share. Every valuation multiple in profit_impact ([withheld] P/E, [withheld] EV/EBIT, [withheld] scenario EV/EBIT) inherits this gap.
- Skeptic: The demand number measures InP laser capacity, not substrate demand, and it does not quantitatively support a substrate shortage. +25M lasers a month is about 300M a year. At several thousand good dies per 3-inch wafer (the hypothesis's own die-size estimate), that is well under 0.1-0.25M 3-inch wafers a year (my estimate), small next to the ~0.75M wafers/yr capacity claim. So the substrate tightness looks mostly policy-driven (MOFCOM permits, the 6-inch transition, qualification) rather than a crystal-capacity shortfall. Sumitomo's 3.1x and JX's 7-10x expansions, plus Chinese entrants, could 
- Skeptic: The 'InP shortage' evidence mostly concerns laser and device fabs, not substrates. Coherent's 'expanding our indium phosphide capacity in Sherman, Texas, and Sweden to address ... industry-wide shortage' and its 6-inch InP expansion 'in the United States and Europe' are device-fab capacity. The Lumentum CEO's supply gap is about EML and pump lasers. Direct evidence of a substrate shortage is narrower: AXT's permit backlog, customer deposits and prepayments, and lead times (Chinese reports, unverified this run).

### 2. H2-cw-dfb-merchant-epi-landmark: refuted by skeptic (confidence low); evidence medium

Global EML plus CW-DFB laser capacity is expected to reach about 50.7M units per month in 2026, roughly double 2025 (TrendForce). LuxNet alone is taking CW back-end capacity from [withheld] to [withheld] units per month in Q4 2026 (uanalyze). Each SiPh 800G DR8 needs about 1-2 high-power CW DFB lasers and each 1.6T about 2-4 (estimate: one CW split across 2-4 lanes). A CPO external-laser-source module carries 8 or 16 lasers (Furukawa/OFS 8- and 16-channel ELSFP). Only about 4 supplier groups hold ~74% of CW-DFB capacity: Broadcom, Sumitomo Electric, Coherent and LandMark/LuxNet (TrendForce). One of them, LandMark Optoelectronics (TPEx:3081), has a market cap I could not retrieve this run (unknown). Its orders exceed capacity with a further expansion planned in 2027, and it reportedly signed a 4-year 2027-2030 long-term agreement with an unnamed large US data-center customer (trade press, unverified).

- Path: L0 AI data center buildout > pluggable-transceivers / cpo-optical-engines > cw-dfb-lasers > inp-epiwafers
- Demand: EML plus CW-DFB capacity is ~50.7M units/month in 2026, about 2x 2025. TrendForce: 'the CW ecosystem is approaching a capacity crunch' because of equipment lead times and labor-heavy die-cutting and burn-in. 1.6T modules are on track for more than 10M units in 2026 (Cignal AI). Yuanjie took a RMB1.744B order for high-power laser chips from 'customer B' (Nov 2026), larger than its 9M-2026 revenue. (industry_report | https://www.trendforce.com/presscenter/news/20260603-13077.html ; industry_report | https://www.lightwaveonline.com/home/article/55387778/cignal-ai-says-hyperscaler-investment-is-radically-reshaping-the-optical-components-market?es_id=5a3cfd2411 ; news | https://cfi.net.cn/p2026111)
- Content per unit: Estimate: 1-2 CW lasers per 800G SiPh module and 2-4 per 1.6T, since one CW source is split across 2-4 modulator lanes. 8 or 16 lasers per CPO ELSFP module (Furukawa/OFS 16-channel ELSFP). Each laser die needs MOCVD epi on InP, which is LandMark's front-end step. (company_release | https://www.ofsoptics.com/?p=990537 (16-channel ELSFP); per-module CW count is an estimate from the tree node)
- Qualified makers: About 8-10 ship 70-100 mW CW DFBs in volume, but 4 groups hold ~74% of capacity. Far fewer (Coherent, AOI sampling) are at 300-400 mW for CPO.: Broadcom, Sumitomo Electric, Coherent, LandMark Optoelectronics (epi/front end) with LuxNet (back end), Lumentum, Applied Optoelectronics (mostly captive), Yuanjie Semiconductor, Furukawa Electric
- Candidate: LandMark Optoelectronics (聯亞光電) (TPEx:3081), market cap unknown (unknown (web search budget exhausted this run))
  - Capacity: Orders exceed capacity; capacity expanding again in 2027 (uanalyze). LuxNet, its CW back-end partner, is taking monthly CW capacity from 1.5M to 3-4M units in Q4 2026. LandMark itself depends on InP substrates through a reported 5-year substrate supply deal with an unnamed supplier (digitimes).
  - Agreements: Reported 4-year LTA (2027-2030) with an unnamed large US data-center customer; binding status and value unknown (trade press only, unverified). Reported 5-year InP substrate supply deal with an unnamed supplier (digitimes, attribution uncertain).
  - Check (partly): Four-year 2027-2030 long-term agreement with a large US data-center customer (binding? value?): The agreement exists. Media citing LandMark's 2026-08-26 material-information filing report a 4-year (2027-2030) long-term supply contract for CW lasers used in data centers, with a large US customer. It extends an existing long-term cooperation framework and is for AI, high-performance computing (HPC) and data-center applications. Not disclosed: the customer's name, total contract value, unit pri
  - Check (partly): Latest quarterly revenue and growth; CW laser epi share: The revenue part is confirmed. Q3 2026 revenue was NT$1.562bn, +28% QoQ and +183% YoY. Net income was NT$621M, EPS NT$6.12 (a record), gross margin 58.56% and operating margin about 49%. Latest month: Oct 2026 revenue NT$570M (+183.0% YoY). The CW laser share is NOT disclosed in anything I found. Proxies: datacom is about 80-85% of revenue, mostly silicon-photonics (SiPh) products. An analyst esti
  - Check (confirmed): Capacity expansion plans and InP substrate supply agreement: Confirmed in media coverage of the 2026-08-26 filings. LandMark approved up to NT$2.27bn of new production equipment. It also signed long-term agreements locking in indium phosphide (InP) substrate supply from US and Japanese suppliers. The suppliers are not named in the sources I found, and pricing and volume terms are undisclosed. In Aug 2026 the board added NT$3bn of capex, bringing the cumulat
- Profit impact: High operating leverage. Q3 2026 revenue was [withheld], [withheld] y/y, with profit driven by CW lasers for 1.6T/3.2T external lasers (uanalyze). 1Q26 profit rose [withheld] (digitimes). A multi-year LTA with a hyperscaler-tier customer would make CW epi a contracted annuity. Valuation unknown, so I cannot say whether this is priced.
- Unknown: Market cap; LandMark's share of the ~74% group versus LuxNet; Customer identity and binding terms of the 2027-2030 LTA; Who LandMark's InP substrate supplier is (China-sourced or not); Whether LandMark's epi is qualified for 300-400 mW CPO lasers
- Would be disproved by: Chinese CW makers (Yuanjie, Shijia) qualify at US module makers and take share at lower prices; MACOM (CW production late 2027, market entry 2028) and Furukawa (more than 5x DFB output) add capacity faster than demand; Broadcom and Intel heterogeneous InP-on-Si or other in-house lasers reduce merchant CW demand; LandMark's substrate supply is cut by Chinese permits (if its supplier ships from China); The LTA turns out to be non-binding or volume-flexible
- Skeptic: Search limit: the shared web-search budget (200 per turn) was already used up when this check started, so I ran no new web searches. For non-SEC facts I relied on URLs other agents had already gathered (/tmp/chainwork-optical/notes.md and the repo's sectors/datacenter/chains/optical.json). I also ran 14 SEC full-text and quote calls. Nothing could be checked on MOPS, TPEx or in Taiwan press.
- Skeptic: The demand figure is a supply figure. TrendForce's ~50.7M units/month (June 2026) is combined EML plus CW-DFB capacity, not demand. The hypothesis gives no sourced CW-specific demand in laser units, so no gap is shown. Capacity roughly doubling year on year argues against a lasting shortage. Rough check using estimates, not sources: about 75M 800G-and-above modules a year (Yole's ~150M over 2026-27, which may be cumulative) times about 5 lasers per module is ~31M lasers/month, below the 50.7M/month nameplate. A shortage then depends on yield and the CW/EML mix, which nobody has quantified.
- Skeptic: The per-module CW content is a core number with no source: 1-2 per 800G DR8 and 2-4 per 1.6T come from the repo tree's own estimate. The 8/16 lasers per ELSFP is per external-laser module, not per switch or per bit. How many ELS modules a CPO switch uses is unknown. CPO is generally described as using fewer lasers per bit than pluggables (not sourced this run), so CPO may not multiply CW unit demand.
- Skeptic: The '4 groups hold ~74%' vendor list is contested inside the repo. optical.json credits TrendForce with naming Broadcom, Sumitomo Electric, Coherent and LandMark/LuxNet. The other agent's notes on the same release (https://www.trendforce.com/presscenter/news/20260603-13077.html) record 'Broadcom/Lumentum/Sumitomo 55% combined'. Leaving Lumentum out is suspect. Its FY26 10-K says it supplies 'high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics', and Nvidia put $2B each into Lumentum and Coherent with capacity-access rights. LandMark's own s

### 3. H3-mocvd-aixtron: refuted by skeptic (confidence low); evidence medium

Global InP laser capacity (EML plus CW-DFB) is expected to reach about 50.7M units per month in 2026, roughly double 2025 (TrendForce). Aixtron's Q3 2026 order intake was EUR274.9M (+122% y/y), about 68% optoelectronics, or ~EUR187M by my calculation (semiconductor-today). Each InP laser or PD wafer needs MOCVD epitaxy, plus extra regrowth runs for EML butt-joints (node brief; wafers per tool per month unknown). Only 2 vendors are qualified for As/P MOCVD in volume optical-communications epi: Aixtron (~70%) and Veeco (~20%) (Chinese trade press via cnyes). One of them, Aixtron (XETRA:AIXA), has a market cap of about [withheld] (around 2026-10-29, upstream record). It has an equipment backlog of [withheld], about one year of its ~[withheld] FY2026 revenue guidance, and a tool lead time of about 14 months. Recent orders are multi-system G10-AsP orders from Lumentum (May 2026) and repeat orders from Nokia for 2027 delivery (press, values undisclosed), not multiyear agreements.

- Path: L0 AI data center buildout > pluggable-transceivers > eml-lasers / cw-dfb-lasers / photodetectors > inp-epiwafers > mocvd-reactors
- Demand: Q3 2026 orders EUR274.9M (+122% y/y), ~68% optoelectronics, backlog EUR549.4M. 'Demand for InP-based optical components continues to exceed expectations; backlog gives visibility into 2027.' Veeco separately reports more than $250M of InP-laser equipment orders, with deliveries peaking in 2027 (trade press, unverified figure). (trade_press | https://www.semiconductor-today.com/news_items/2026/nov/aixtron-111126.shtml ; trade_press | https://semiconductor-today.com/news_items/2026/may/veeco-060526.shtml)
- Content per unit: One epitaxial growth per device wafer, plus regrowth for EMLs (node brief). Tool throughput in wafers per month is unknown, so tools per million lasers cannot be calculated. (tree node inp-epiwafers / mocvd-reactors (no quantitative source))
- Qualified makers: 2 at volume for InP photonics (about 70/20 split); AMEC and NAURA focus on GaAs and LED; Riber MBE is a partial substitute: Aixtron (XETRA:AIXA), Veeco Instruments (NASDAQ:VECO, merger with Axcelis pending)
- Candidate: Aixtron SE (XETRA:AIXA), market cap unknown
  - Capacity: Backlog EUR549.4M. FY2026 revenue guidance about EUR560M +/- 30M; Q3 revenue EUR183.6M (+60%). Tool lead time about 14 months (Chinese press).
  - Agreements: Purchase orders, not long-term agreements: Lumentum multiple G10-AsP systems (2026-05-19; headline seen, value undisclosed); Nokia repeat G10-AsP orders for 2027 delivery (2026-11-24, trade press). There are no customer prepayment or equity agreements on record.
  - Check (partly): Q3 2026 order intake and optoelectronics share: Order intake is confirmed across several sources, including the company's own ad hoc headline 'AI-driven demand fuels strong order momentum': Q3/2026 order intake was EUR 274.9m, up 122% YoY from EUR 124.0m. Nine-month intake was EUR 660.9m (+76%). The optoelectronics share, about 68% of Q3 equipment order intake (power electronics about 24%), comes only from a secondary, AI-generated summary of t
  - Check (confirmed): equipment backlog at 2026-09-30: The equipment order backlog was EUR 549.4m at 2026-09-30, against EUR 286.5m a year earlier (about +92%). Management says the backlog gives revenue visibility into 2027, and that most of it is indium-phosphide (InP) optical applications. Compound Semiconductor and Semiconductor Today agree, and the November update repeats it. I found no disclosure of prepayments, customer deposits or named custome
  - Check (confirmed): FY2026 revenue guidance: FY2026 revenue guidance is EUR 560m +/- EUR 30m. It was raised on 2026-04-14 from EUR 520m +/- 30m, together with gross margin of about 42% (previously 41-42%) and EBIT margin of about 17-20% (previously 16-19%). The guidance includes mid-single-digit EUR million one-off restructuring costs. It was confirmed with Q1, with the Q3 results (29 Oct 2026) and again in the 11 Nov 2026 update. One aggreg
- Profit impact: Moderate. Optoelectronics orders of roughly EUR187M in one quarter (my calculation) against a ~EUR560M revenue year is a large mix shift. However, Aixtron's GaN/SiC power business is cyclical and could offset it, and equipment demand tends to overshoot and then digest. Implied [withheld] FY2026 sales at a [withheld] cap (my calculation; FX ~1.08 assumed), so it looks partly priced.
- Unknown: Wafer throughput per G10-AsP tool; Share of backlog that is InP versus GaAs VCSEL/microLED; Current market cap (the [withheld] is from late October)
- Would be disproved by: Opto order intake falls in Q4 2026 or Q1 2027 as laser makers digest tools (equipment pull-forward); Veeco, once combined with Axcelis, gains share in InP; Chinese laser makers qualify domestic MOCVD (export licences already restrict Aixtron sales into China); Power-electronics orders fall enough to offset optoelectronics growth
- Skeptic: Market cap has no source. The hypothesis cites [withheld] from an upstream record dated around 2026-10-29, with no exact date. That record is not in the repo: grep finds no Aixtron market cap in research/market_data/quotes.csv, the chain files or site/chains.json. Under the evidence rules market_cap_usd must be null. The [withheld] sales multiple rests on that unsourced cap plus an assumed FX rate of [withheld]. I did not check the current EUR/USD rate.
- Skeptic: Demand number is capacity, and part of it has no source. The repo's TrendForce record (https://www.trendforce.com/presscenter/news/20260603-13077.html, June 2026) supports only 'combined monthly EML and CW-DFB LD capacity reaches ~50.7M units in 2026'. The 'roughly double 2025' part is not in the quoted text. It is also laser-unit capacity, not MOCVD tool demand. The link from lasers to tools (dies per wafer, wafers per tool per month, regrowth runs) has no quantitative source, so tools per million lasers cannot be derived. A core link has no number, so by default the hypothesis is refuted.
- Skeptic: Optoelectronics is not the same as InP. Treating ~68% of Q3 orders (~EUR187M) as InP laser demand is unsupported. As/P MOCVD also serves GaAs space solar and other photonics. Rocket Lab's equipment-financing exhibit lists several Aixtron G10-AsP reactors at its SolAero space-solar site in Albuquerque (https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-ex10_28.htm). Veeco's FY2025 10-K says its Lumina+ As/P orders support 'AI data centers and low earth orbit space grade solar cells'. The InP share of Aixtron's orders and backlog is unknown, so EUR187M is an upper bound. The
- Skeptic: Qualified-maker count is overstated and weakly sourced. The 70/20 split comes from one post on hao.cnyes.com, a user-post platform (web_snippet quality). That split itself leaves ~10% to other vendors. The repo's own chain node lists AMEC (688012.SS) and Taiyo Nippon Sanso (4091.T) as unverified makers. MBE is a volume route for lasers: Applied Optoelectronics' Q3 2026 10-Q says it makes its lasers 'using a proprietary Molecular Beam Epitaxy ("MBE"), and Metal Organic Chemical Vapor Deposition ("MOCVD") alternative processes'. Veeco also sells MBE. 'Only 2 qualified' should read: 2 dominant MO

### 4. H4-merchant-inp-epi-iqe: not reviewed; evidence medium

Global InP laser capacity is expected to reach about 50.7M units per month in 2026, roughly double 2025 (TrendForce). Each laser or PD device wafer requires one InP epitaxial wafer, plus regrowth for EMLs (node brief). Only about 4 merchant InP laser/PD epi suppliers are qualified: IQE, LandMark, IntelliEPI and Sumitomo Chemical (4-inch volume from Aug 2026); most EML and CW epi is captive at the laser makers. One of them, IQE plc (LSE AIM:IQE.L), has a market cap I could not retrieve this run (unknown). MACOM paid [withheld] for about [withheld] of new shares in May 2026; my estimate of the implied equity value at that placing is ~[withheld]. IQE's capacity situation is unknown, and its output depends on substrate allocation. In May 2026 MACOM made an equity plus convertible-note investment that came with long-term supply agreements (MACOM 10-K), and IQE reportedly has a multi-year InP epi supply agreement with Tower for SiPh (trade press, unverified).

- Path: L0 AI data center buildout > pluggable-transceivers / cpo-optical-engines > eml-lasers / cw-dfb-lasers / photodetectors / siph-pics > inp-epiwafers
- Demand: Laser capacity doubles in 2026 (TrendForce). IntelliEPI says Chinese export controls on InP substrates cut its InP epi output in 2H25, which shows merchant epi is constrained by substrate supply. MACOM invested in IQE 'to secure access to wafer capacity and critical materials'. (industry_report | https://www.trendforce.com/presscenter/news/20260603-13077.html ; trade_press | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html ; sec_filing | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm)
- Content per unit: One epi wafer per device wafer. EMLs need extra butt-joint and regrowth steps. Merchant epi is hard to switch once qualified. (tree node inp-epiwafers)
- Qualified makers: About 4 merchant suppliers; Visual Photonics Epitaxy unverified: IQE plc (LSE AIM:IQE.L), LandMark Optoelectronics (TPEx:3081), IntelliEPI (TPEx:4971), Sumitomo Chemical (TSE:4005)
- Candidate: IQE plc (LSE AIM:IQE), market cap unknown (unknown. My estimate of the placing-implied equity value is about [withheld] ([withheld] / [withheld]); this is not a market cap.)
  - Capacity: Cardiff and Newport epi capacity, utilization unknown. Photonics revenue was GBP57.1M in FY2025 (optics.org).
  - Agreements: Confirmed (MACOM 10-K): MACOM completed on 2026-05-28 a GBP30.0M ($40.4M) investment for ~12% of new shares plus a GBP15.0M ($20.2M) five-year zero-coupon convertible loan note, long-term supply agreements and two board seats. Unverified: multi-year InP epiwafer supply agreement with Tower Semiconductor (optics.org; not in Tower's 20-F).
  - Check (confirmed): MACOM investment May 2026: GBP30.0M for ~12% of new shares, GBP15.0M five-year zero-coupon convertible loan note, long-term supply agreements, board seats: MACOM's SEC filings confirm every element. MACOM signed the subscription on 27 April 2026 and completed it on 28 May 2026. One wording fix: the ~12% is a share of IQE's total issued shares on the issuance date, not '12% of new shares'. MACOM's Q2 FY26 10-Q (filed 2026-05-07) said 'less than 12%'. At the [withheld] subscription price, [withheld] buys about [withheld] shares, which is about [withhel
  - Check (confirmed): multi-year InP epiwafer supply agreement with Tower Semiconductor: Tower Semiconductor's Form 6-K of 15 June 2026 carries the joint IQE/Tower release. It describes a multi-year agreement for IQE to supply InP epiwafers for Tower's silicon photonics platforms serving AI data centre optical connectivity: 200G/lane pluggable transceivers, prototyping of 400G/lane modulators, and optical circuit switches. Tower commits to a minimum purchase in year one and minimum vo
  - Check (partly): latest revenue, photonics revenue, net cash/debt: The latest reported period is H1 2026 (six months to 30 June 2026; results published around 8-9 September 2026). Revenue was GBP 64.6M, up 43% from GBP 45.3M. Photonics revenue was GBP 38.5M, up 45% from GBP 26.6M, which IQE attributes to US defence funding releases and AI/data centre growth. Wireless was GBP 26.0M. Adjusted net cash was GBP 30.2M at 30 June 2026, against adjusted net debt of GBP 
- Profit impact: Potentially large relative to the company's size. IQE was under a sale review until the ~GBP81M MACOM-led round. A filled InP photonics line with contracted offtake from MACOM and Tower could move it from losses to profit, but the magnitude is unknown without current revenue and margin data.
- Unknown: Market cap; InP epi capacity and utilization; Whether the Tower agreement is binding and its volumes; IQE's InP substrate suppliers
- Would be disproved by: Big laser makers expand captive epi instead (Lumentum's multi-system Aixtron order points this way); IQE cannot secure InP substrates (it is downstream of AXT, Sumitomo and JX); Sumitomo Chemical's 4-inch InP epi entry (Aug 2026) takes merchant share; IQE's GaAs wireless business keeps diluting photonics margins

### 5. H5-faraday-rotator-oxide: not reviewed; evidence low

Global 800G-and-above transceiver production is expected to total about 150M units across 2026 and 2027 (Yole; the wording may mean cumulative). Each single-mode module requires about 1-2 free-space optical isolators (estimate), and each isolator one Faraday rotator garnet chip, so roughly 150-300M rotator chips over two years (my estimate). Only about 2 makers dominate merchant rotator supply: Coherent, which reportedly stopped direct external sales in 2025, and Granopt (SMM 51% / MGC 49%, private), with Oxide, Fujian Castech and Senyi Quantum smaller (Chinese press). One of them, Oxide Corporation (TSE Growth:6521), has a market cap I could not retrieve this run (unknown). It is expanding rotator capacity with [withheld] of capex starting in 2H of the fiscal year ending Feb 2027, plus a further [withheld] added in Oct 2026 (logi-today). No multiyear customer agreement has been identified; isolator makers reportedly prepay unnamed rotator makers to lock 2026-27 capacity.

- Path: L0 AI data center buildout > pluggable-transceivers / cpo-optical-engines > optical-isolators > faraday-rotator-garnet
- Demand: Yole: ~150M 800G-and-above transceivers in 2026 and 2027. Chinese press calls isolators an 800G/1.6T capacity bottleneck due to the global Faraday rotator shortage; isolator makers prepay to lock rotator capacity; rotator prices are up about 50% (node brief). (industry_report | https://www.yolegroup.com/strategy-insights/opinion-optical-transceivers-at-the-chokepoint-of-ai-growth-and-supply-chain-constraints/ ; web_snippet | https://gmt8press.com/content/detail/338780 ; web_snippet | https://finance.ifeng.com/c/8xxi9LgO6d5)
- Content per unit: Estimate: 1-2 isolators per single-mode module, or 1 per laser path or array; 1 rotator chip per isolator. Some SiPh designs reduce the count. (tree node optical-isolators (estimate; no quantitative source))
- Qualified makers: About 2 dominant (Coherent mostly captive, Granopt) plus ~3 smaller: Coherent (NYSE:COHR, mostly captive), Granopt (private; Sumitomo Metal Mining 51% / Mitsubishi Gas Chemical 49%), Oxide Corporation (TSE:6521), Fujian Castech (SZSE:002222; rotators ~1% of revenue), Senyi Quantum (private)
- Candidate: Oxide Corporation (TSE Growth:6521), market cap unknown (unknown (web search budget exhausted))
  - Capacity: JPY1.455B capex for rotator capacity at the No.6 plant (Hokuto, Yamanashi), starting 2H of FY ending Feb 2027; another JPY0.841B added in Oct 2026. Competing new supply: Granopt plans to triple output by end FY2027 versus FY2025, after cutting production from Jan 2026 because Chinese rare-earth approvals for SGGG substrates were delayed. Restarting a furnace takes about 6 months.
  - Agreements: None found for Oxide. Isolator-maker prepayments to rotator makers are reported, counterparties unnamed (ifeng).
  - Check (confirmed): Faraday rotator capacity capex of JPY1.455B plus JPY0.841B added in October 2026: Two dated Japanese reports on Oxide's TDnet disclosures back this up. On 2026-08-19 Oxide announced a JPY 1,455M capex to expand Faraday rotator capacity at its Factory 6 in Hokuto, Yamanashi, with operation starting in 2H of FY2/2027. On 2026-10-14 it approved an additional JPY 841M (acquisition price), added on top of the August investment, for data-center optical communications. The total is ab
  - Check (unverified): share of revenue from optical isolator / Faraday rotator materials: No disclosed figure was found for the share of revenue from Faraday rotators or optical isolator materials. The only revenue mix found is that the semiconductor segment is about 66% of consolidated revenue, so the Faraday rotator line is at most a minority of sales, though its exact share is unknown. The company's FY2/2027 revenue forecast is JPY 9,828M (-2.1% YoY). The segment breakdown in the 1H
  - Check (unverified): customer prepayments or long-term agreements: None of the sources found mention customer prepayments, take-or-pay contracts or long-term supply agreements. The disclosures found describe capex driven by data-center demand and a strategic equity investment from JX Advanced Metals. JX is a materials and InP-substrate partner that will help Oxide strengthen mass production; it is not a disclosed customer, and its investment is not a prepayment. 
- Profit impact: Potentially high. Oxide is a small crystal company, so a sold-out rotator line at prices up ~50% could be material, but its rotator revenue share is unknown. The Granopt bottleneck rests on rare earths (and, from my knowledge, gallium in SGGG) that depend on Chinese approvals, which also limits how fast anyone can add supply.
- Unknown: Market cap; Rotator share of Oxide revenue; Whether Oxide is qualified at major isolator makers; Actual rotator price trend (the +50% figure is from the node brief)
- Would be disproved by: Granopt restores output and triples capacity on schedule, ending the price spike; Coherent resumes external rotator sales; SiPh and CPO designs cut isolator count per module; Oxide's rotator line yields poorly or customers do not qualify it

### 6. H6-photonics-soi-soitec: not reviewed; evidence medium

Global silicon photonics PIC production is expected to rise steeply. TSMC's PIC capacity is estimated to go from about 500 to 15,000 wafers/month by 4Q26 and at least 25,000 by 2028 (Commercial Times via TrendForce). Tower has $1.3B of 2027 SiPho revenue contracted, and ST plans to quadruple PIC100 capacity by 2027. Each SOI-based PIC wafer requires one photonics-SOI starting wafer, with hundreds of PICs per 300mm wafer (estimate). Only 1 manufacturer is volume-qualified: Soitec, with ~95% share (UBS via The Star), and GlobalFoundries' 20-F names Soitec as its 300mm SOI dependence. That company, Soitec (Euronext Paris:SOI.PA), has a market cap I could not retrieve this run (unknown). It says no new plant is needed until about 2029, so capacity is adequate; it is a concentration point, not a shortage. It has multi-year capacity reservations with deposits from unnamed customers (news).

- Path: L0 AI data center buildout > pluggable-transceivers / cpo-optical-engines > siph-pics > photonics-soi-wafers
- Demand: TSMC PIC capacity estimated at 25k wafers/month by 2028. Tower: $1.3B of 2027 SiPho revenue under contract and $290M of prepayments. ST: capacity to quadruple by 2027, backed by reservations. Soitec guides FY27 (to Mar-2027) photonics-SOI revenue at [withheld] FY26 (just over [withheld]). (trade_press | https://www.trendforce.com/news/2026/07/08/news-tsmc-pic-capacity-seen-surging-to-25k-wafersmonth-by-2028-nvidia-broadcom-eyed-as-early-coupe-customers/ ; trade_press | https://www.semiconductor-today.com/news_items/2026/may/tower-140526.shtml ; company_release | https://www.nasdaq.com)
- Content per unit: One photonics-SOI wafer per SOI-based PIC wafer start; hundreds of PICs per 300mm wafer (estimate). Bulk-Si and SiN platforms avoid SOI for some functions. (tree node photonics-soi-wafers (estimate))
- Qualified makers: 1 volume-qualified (about 95%); Shin-Etsu Handotai and GlobalWafers unverified for photonics grade: Soitec (Euronext Paris:SOI.PA)
- Candidate: Soitec (Euronext Paris:SOI), market cap unknown (unknown (web search budget exhausted))
  - Capacity: Bernin (France) and Singapore qualified; no new plant needed until about 2029 (task brief). Supply is not short.
  - Agreements: Multi-year capacity reservations with deposits from unnamed photonics-SOI customers (The Star, 2026-08-31; unverified counterparties and values).
  - Check (partly): Photonics-SOI revenue FY2026 and guidance FY2027: FY26 (year to March 2026) Photonics-SOI revenue was slightly above $100m. Soitec's own 2-Sep-2026 trading update confirms this, and Reuters says it 'barely crossed the $100 million mark'. FY27 guidance was raised in steps: 'more than double' FY26 at Q1 (July 2026), then [withheld] FY26 on 2-Sep-2026, then above [withheld] with the H1 FY27 results (about [withheld] Nov 2026). Only a secondary Taiwa
  - Check (confirmed): multi-year capacity reservations with deposits from photonics customers: The H1 FY27 release (Nov 2026) says the capacity reservation agreements are backed by cash deposits and add up to about $1.2bn of customer commitments for the coming years. Secondary summaries say most Photonics-SOI customers are committed through 2028. Reuters (31-Aug-2026) adds detail. There are more than 10 agreements, about 80% of which were to be signed within one to two weeks. Prices are fix
  - Check (partly): share of photonics-SOI supply (~95%?): The ~95% figure is a sell-side estimate, not a number Soitec reports. Reuters (31-Aug-2026) attributes it to UBS, and Bank of America is separately cited at ~95% of Photonics-SOI wafer supply. Reuters also says rivals, including Taiwan's GlobalWafers, are trying to enter the market. UBS later cut the stock to 'sell'. I did not find a company-disclosed market share.
- Profit impact: Moderate. Photonics-SOI goes from ~$100M (FY26) to $250-300M guided for FY27 (company release). A >$300M figure appears only in an unchecked secondary source. Because capacity is ample, the gain is volume plus pricing power from near-monopoly, not shortage pricing. Soitec's core smartphone RF-SOI business, not quantified here, may dominate the stock.
- Unknown: Market cap; Photonics-SOI share of total Soitec revenue and margin; Value of the capacity-reservation deposits; Whether TSMC COUPE uses Soitec wafers
- Would be disproved by: A second photonics-SOI source (Shin-Etsu Handotai, GlobalWafers, Okmetic) qualifies at Tower, GF, TSMC or ST; Foundries move PIC flows to bulk-Si or SiN; TSMC's PIC ramp does not use Soitec SOI; Weakness in the RF-SOI core offsets photonics gains

### 7. H7-dfb-grating-lithography: not reviewed; evidence low

Global InP laser capacity is expected to reach about 50.7M units per month in 2026, roughly double 2025 (TrendForce). Each DFB or EML wafer requires one grating-write step (estimate), done by slow e-beam direct write or by displacement Talbot lithography (DTL). Only 1 maker sells high-throughput DTL tools (Eulitha, private), whose backlog fills capacity until mid-2028 with doubled capacity from Q1 2027. About 3-5 e-beam vendors exist, mostly private. The listed exposures are JEOL (TSE:6951, market cap unknown), for which DFB is a small part of e-beam demand, and Ushio (TSE:6925, market cap unknown), whose interference grating tool goes on sale in spring 2027. The bottleneck is real, but the evidence does not support a strong public-equity hypothesis.

- Path: L0 AI data center buildout > pluggable-transceivers / cpo-optical-engines > eml-lasers / cw-dfb-lasers > grating-lithography
- Demand: Eulitha delivered multiple automated DTL tools to InP DFB foundries; one customer said the alternative was buying 'tens of e-beam tools'. Eulitha's backlog fills capacity until mid-2028. Ushio says DFB lasers for CPO are short because e-beam grating writing has low productivity. (trade_press | https://semiconductor-today.com/news_items/2026/nov/eulitha-041126.shtml ; trade_press | https://compoundsemiconductor.net/article/125794/Eulitha_ramps_tool_deliveries_for_InP_lasers ; trade_press | https://eetimes.itmedia.co.jp/ee/articles/2508/27/news044.html)
- Content per unit: One grating write per DFB or EML wafer (estimate). Tools per wafer-start are unknown. (tree node grating-lithography (estimate))
- Qualified makers: 1 DTL vendor; ~3-5 e-beam vendors; Ushio interference tool from 2027: Eulitha (private), JEOL (TSE:6951), Raith/Vistec (private), Elionix (private), Crestec (private), Ushio (TSE:6925, substitute)
- Candidate: JEOL Ltd. (listed proxy; the true bottleneck holder Eulitha is private) (TSE:6951), market cap unknown (unknown)
  - Capacity: Unknown. JEOL says EB lithography is also used in DFB laser production, with demand rising worldwide (JSAP 2026 material).
  - Agreements: None found.
- Profit impact: Low for the listed names: DFB grating tools are a small slice of JEOL's and Ushio's revenue (judgment, not sourced). High for private Eulitha, which is not investable.
- Unknown: E-beam tool count needed per million lasers; Eulitha ownership and any listed acquirer; JEOL and Ushio market caps
- Would be disproved by: Eulitha's doubled capacity (Q1 2027) plus Ushio's tool remove the constraint by 2027-28; Laser makers adopt holographic or nanoimprint gratings in-house

### Real bottleneck, but priced in

- Yuanjie Semiconductor Technology (688498.SS): Real CW leader with a [withheld] order. But at [withheld] (2026-11-13) against Q3 revenue of [withheld] (about [withheld] annualized, my calculation), it trades near [withheld] run-rate sales, and the order 'may be changed or terminated'.
- RoboTechnik / ficonTEC (300757.SZ): [withheld] (2026-09-30) for an equipment maker with a backlog above [withheld], in a coupling-tool market with 10+ vendors and Chinese rivals delivering in [withheld] months.
- Aehr Test Systems (AEHR): [withheld] (2026-11-18) against [withheld] of quarterly revenue, about [withheld] annualized sales (my calculation). Wafer-level burn-in is a throughput option rather than a binding bottleneck, because laser makers can add die-level racks.
- Lumentum (LITE): Sold out through 2028, with Nvidia's [withheld] investment and OCS ramping. Its value is now anchored by the pending Marvell merger, and it is a large cap.
- Everbright Photonics (688048.SS): [withheld] (2026-11-13) while 200G EML mass production is still a Q4 2026 plan; priced for success before qualification.
- Aixtron (AIXA.DE), partly: [withheld] (late Oct 2026), about [withheld] FY2026 sales (my calculation). It is the real MOCVD duopolist, but equipment orders can overshoot, and the price already reflects a doubled opto order rate.

### Cheap, but no moat

- Optical Cable Corp (OCC): Micro-cap fiber cabler that buys fiber; the 2026 fiber shortage (prices [withheld] to >[withheld]) squeezes it rather than rewarding it. Valuation not verified this run.
- Sivers Semiconductors (SIVE.ST): DFB arrays for CPO, but Q3 sales fell sharply and its ELS partnership with O-Net and Enablence is a non-binding MOU.
- GCS Holdings (4991.TWO): Small InP fab with 70 mW CW and 200G PDs, but [withheld] mW CW slipped to 3Q27 and it depends on other suppliers for substrates; behind the top-4 CW group.
- Chinese coupling-equipment entrants (Bozhon 688097.SS, Colibri 002957.SZ, Leishen, Liechi): Coupling tools have 10+ vendors with [withheld] month deliveries; the constraint is skilled engineers, not tool IP.
- Union Optech (300790.SZ): Glass-molded asphere entrant still failing batch-consistency specs at O-Net; lenses have several substitutes.
- Riber (RIB.PA): Small MBE vendor; MBE is only a partial substitute for MOCVD, and orders are a few systems a year.
- POET Technologies (POET): Optical-interposer engines are development stage, not shown to be a qualified volume supplier.

### Evidence gaps

- Web search was unavailable this run (shared budget used up), so current market caps for LandMark, LuxNet, Oxide, IQE, Soitec, JEOL, Ushio, Sumitomo Electric and JX are null. Aixtron's figure dates from late October.
- AXT's own share of merchant InP supply: Reuters gives only AXT+Sumitomo ~80%, and neither company discloses InP wafer volumes or capacity in wafers.
- Size of AXT's order backlog awaiting MOFCOM permits, and the permit approval rate.
- Basis of the 2.6-3.0M InP wafers/yr demand claim (wafer size, datacom versus PON/sensors). My estimate suggests data-center laser dies alone need far fewer wafers, so the demand-supply gap claim needs reconciling.
- Redacted terms of the AXT-Lumentum agreement (wafer diameter, annual minimums). Most-favored pricing and right of first offer are not confirmed in my quote pass.
- Whether Coherent and Lumentum grow any InP substrates in-house, and how fast Coherent's 6-inch InP reduces merchant substrate demand per device.
- Faraday rotator volumes, prices and Granopt's restart status; Oxide's rotator revenue share.
- Identity, binding terms and volumes of LandMark's 2027-2030 LTA and of its 5-year InP substrate deal.
- MOCVD wafer throughput per tool, needed to convert laser growth into tool demand.
- Soitec's >$300M photonics-SOI figure is only from a secondary source.

## Customer investments in suppliers

| Supplier | Customer | Date | Instrument | Value | Terms | Source |
|---|---|---|---|---|---|---|
| Lumentum Holdings (LITE) | NVIDIA | 2026-03-02 | convertible preferred equity | about $2B (2,876,415 Series A convertible preferred; $695/share per OPN) | Non-exclusive; paired with a multibillion-dollar purchase commitment and future capacity access rights; Lumentum to build a new US fab | https://www.sec.gov/Archives/edgar/data/1633978/000119312526085412/d41019d8k.htm |
| Coherent Corp. (COHR) | NVIDIA | 2026-03-02 | common equity | $2B (7,788,161 shares at $256.80) | To fund R&D, future capacity expansion and operations, with a purchase commitment and capacity access | https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm |
| Marvell Technology (MRVL) | NVIDIA | 2026-03-31 | convertible preferred equity | 2,000,000 Series A convertible preferred shares (dollar value not extracted) | Securities Purchase Agreement dated Mar 31, 2026 | https://www.sec.gov/Archives/edgar/data/1835632/000119312526134462/d113606d8k.htm |
| Marvell Technology (MRVL) | Google | 2026-08-18 | warrant | up to 58,970,907 shares at $206.58 | Issued with a collaboration; 1,360,867 shares vested at issuance (rest vest on conditions) | https://www.sec.gov/Archives/edgar/data/1835632/000119312526356217/d412696d8k.htm |
| Marvell Technology (MRVL) | Amazon | 2025-12-02 | warrant | up to 1,045,171 shares | Tied to a commercial agreement | https://www.sec.gov/Archives/edgar/data/1835632/000119312525305271/d81371d8k.htm |
| Applied Optoelectronics (AAOI) | Amazon | 2025-03-13 | warrant | 7,945,399 shares at $23.6956 | 1,324,233 exercisable at issuance; 6,621,166 vest with up to $4B of Amazon purchases over 10 years | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm |
| Corning (GLW) | NVIDIA | 2026-05-06 | warrant and pre-funded warrant | warrant for up to 15M shares at $180 plus a pre-funded warrant (repo extraction recorded about $500M; verify) | Under a long-term partnership with NVIDIA | https://www.sec.gov/Archives/edgar/data/24741/000120677426000273/glw4631061-8k.htm |
| AXT Inc. (AXTI) | Lumentum | 2026-07 | capacity deposit / prepayment | $43.5M initial plus $43.5M in 2028 ($87M total) | Minimum annual InP allocation through Dec 31, 2031; deposits credited against shipments; refundable if AXT misses capacity, delivery or expo | https://www.semiconductor-today.com/news_items/2026/jul/axt-lumentum-300726.shtml |
| AXT Inc. (AXTI) | Coherent | 2026-07-02 | prepayment | $22,288,500 | AXT expands Beijing capacity 2026-2028 and commits agreed capacity to Coherent (reported as 6-inch InP development and supply) | https://www.sec.gov/Archives/edgar/data/1051627/000143774926022557/axti20260630_8k.htm |
| AXT Inc. (AXTI) | Casela | 2026-Q2 | prepayment (sources differ: may be a purchase commitment) | about $25.4M | InP substrates for 2027 | https://semiconductor-today.com/news_items/2026/aug/axt-040826.shtml |
| Yunnan Xinyao / Yunnan Germanium (002428.SZ) | Applied Optoelectronics | 2026 | prepayment | up to $40M ($20M payable in 2026) | Under a 2027-2031 LTA for 180k 4-inch InP wafers/yr; 2027 contract up to about $194.4M; cancellable if export permits are not obtained | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm |
| IQE plc (IQE.L) | MACOM | 2026-05 | equity plus convertible loan note | £30.0M ($40.4M) for about 12% new shares plus a £15.0M ($20.2M) 5-year zero-coupon convertible loan note | Includes long-term supply agreements and two board seats; part of an about £81M round that ended IQE's sale review | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Tower Semiconductor (TSEM) | Largest SiPho customers (unnamed) | 2026-05-13 | prepayment / capacity reservation | $290M received; further 2028 prepayments due by Jan 2027 (reported) | Capacity reserved through 2028, credited against future purchases; $1.3B of 2027 revenue under minimum commitments | https://www.semiconductor-today.com/news_items/2026/may/tower-140526.shtml |
| Soitec (SOI.PA) | Photonics-SOI customers (unnamed) | 2026-08 | capacity reservation deposits | unknown | Multi-year capacity reservations with deposits | https://www.thestar.com.my/tech/tech-news/2026/08/31/soitec-locks-customers-into-multi-year-deals-as-ai-wafer-demand-surges |
| STMicroelectronics (STM) | Hyperscalers / module makers (unnamed) | 2026 | capacity reservation (cash advances reported by one analysis) | unknown | PIC100 capacity expansion (4x by 2027) fully backed by long-term capacity reservation commitments | https://finviz.com/news/333245/stmicroelectronics-enters-high-volume-production-of-its-industry-leading-silicon-photonics-platform-to-support-ai-infrastructure-demand |
| Corning (GLW) | unnamed customers under long-term supply agreements | 2026-02-12 (10-K) | customer deposits / prepayments | not disclosed in quoted sentence | 'We receive cash deposits or consideration, generally non-refundable, from customers under long-term supply agreements.' | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| AXT (AXTI) | Lumentum | 2026-07-26 | capacity reservation deposits | $87M ($43.5M within 30 business days; $43.5M on terms set in 2028) | Six-year InP substrate capacity reservation through 2031 with a redacted minimum annual commitment; deposits applied as shipment credits | https://www.sec.gov/Archives/edgar/data/1051627/000143774926027677/axti20260630_10q.htm |
| AXT (AXTI) | Coherent | 2026-06-30 | capacity prepayment | $22,288,500 | Funds 6-inch InP capacity in Beijing 2026-2028; applied against committed capacity | https://www.sec.gov/Archives/edgar/data/1051627/000143774926022557/axti20260630_8k.htm |
| AXT (AXTI) | Casela (pairing uncertain) | 2026-08 | prepayment | $25.4M (reported) | Reported alongside Coherent prepayment; the customer-amount pairing is uncertain | https://semiconductor-today.com/news_items/2026/aug/axt-040826.shtml |
| Faraday rotator makers (unnamed) | optical isolator makers (unnamed) | 2026 | prepayment | not disclosed | Prepayments to lock Faraday rotator capacity for 2026-2027 amid the isolator bottleneck | https://finance.ifeng.com/c/8xxi9LgO6d5 |
| Astera Labs (ALAB) | Amazon | 2026-02-05 | warrant (vests on purchases) | 3,262,299 shares at $142.82, vesting on up to $6.5B of purchases | Vests with Amazon payments for smart fabric switches, signal conditioning and optical engine products; expires 2033 | https://www.sec.gov/Archives/edgar/data/1736297/000110465926012606/tm265461d1_8k.htm |
| Marvell Technology (MRVL) | Google | 2026-08-19 | warrant (engine candidate, terms not verified) | unknown | Engine extraction flagged a Google warrant; not verified in this pass | https://www.sec.gov/Archives/edgar/data/1835632/000119312526356217/d412696d8k.htm |
| Silvaco (SVCO) | Micron | 2026-08-06 | senior unsecured convertible note | [withheld] at [withheld] | Automatic conversion 2028-08-07 at the lower of [withheld] FMV or [withheld] of the 2026-08-05 close; to accelerate FTCO adoption | https://www.sec.gov/Archives/edgar/data/1943289/000162828026054383/svco-20260806.htm |
| AXT Inc (AXTI) | Lumentum (Lumentum Operations LLC) | 2026-07-26 | capacity reservation deposits | $87.0M (two deposits of $43.5M) | First $43.5M within 30 business days of signing; second $43.5M on terms set in 2028. Deposits are applied as shipment credits against InP su | https://www.sec.gov/Archives/edgar/data/1051627/000143774926027677/axti20260630_10q.htm |
| AXT Inc (AXTI) | Coherent Corp (COHR) | 2026-06-30 | capacity prepayment | $22,288,500 | AXT expands manufacturing capacity of 6-inch InP at Beijing in 2026-2028 and commits an agreed capacity to Coherent. The program is in devel | https://www.sec.gov/Archives/edgar/data/1051627/000143774926022557/axti20260630_8k.htm |
| Alcoa Corp (AA), Wagerup gallium plant | Japan Australia Gallium Associates (JOGMEC + Sojitz), with a US/Australia/Alcoa SPV | 2026-06 (JV formed); FID announced 2026-07-14 | joint-venture project funding (equity/JV contributions) | Not disclosed. Alcoa's own cash contribution on JV formation was $24M. | The JV funds construction and the first 24 months of operations of a gallium plant (up to about 100 t/yr per the Ramaco TRS). Sojitz is a Ja | https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm |
| AXT Inc. (Beijing Tongmei) | Lumentum Operations LLC | 2026-07-26 | Capacity reservation agreement with deposit (InP substrates) | $43.5M initial deposit | 6-year term (CY26-CY31) with minimum prime-wafer commitments by year (redacted). Most-favored pricing for Lumentum and a right of first offe | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/ex_1017241.htm |
| IQE plc | MACOM Technology Solutions | 2026-05-28 | Equity stake, convertible loan note and long-term supply agreements | GBP30.0M ($40.4M) for ~12% of shares plus a GBP15.0M ($20.2M) convertible note | 5-year zero-coupon note, repaid from year 3 and convertible at the equity price. Two board seats. Purpose: secure wafer capacity and critica | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Applied Optoelectronics | Amazon (affiliate) | 2025-03-13 | Customer warrant | Up to 7,945,399 shares at $23.6956 | 10-year term. 1,324,233 shares exercisable at issuance; the rest vest with Amazon purchases of up to $4B of AAOI products. Accounted for as  | https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm |
| Lumentum Holdings | Unnamed customer | 2026-09 | Manufacturing capacity reservation agreement | $100.0M (accrued A/R with an offsetting non-current contract liability) | Product line and term not disclosed in the quoted text | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| Tower Semiconductor | Unnamed SiPho customers | 2026 | Committed capacity reservation with prepayments | Not stated in the quote (the tree cites $290M of prepayments) | Capacity reserved through 2028 in exchange for prepayments received and to be received, credited against future purchases | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Private Chinese raw-material companies | AXT Inc | 2026-11-12 | equity investments | unknown from my read | Strategic investments to gain raw material access at competitive cost (Note 7) | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |

## Dropped by verifiers (25)

- Aeluma (cw-dfb-lasers): An R&D aspiration, not a CW-DFB product today. The 10-K figure of $276.2M as of Dec 31, 2025 is non-affiliate market value (public float), not market cap.
- Aeluma (photodetectors): Aeluma is development-stage, with revenue mainly from government contracts. It does not commercially supply data-center photodetectors today, an R&D aspiration under the task rules. Revisit if it anno
- Coherent (ocs-mems-mirror-arrays): Coherent's OCS uses liquid-crystal switching, not MEMS mirror arrays, so it does not make this node's product. Re-file it as a substitute under the optical-circuit-switches node. The 10-K frames OCS a
- Alcoa Corp (Wagerup gallium JV) (high-purity-gallium): Alcoa does not make gallium today, so it should be reclassified as prospective supply rather than a current maker. The 'up to 100 t/yr' figure comes from the Ramaco TRS, not from Alcoa. That TRS descr
- Korea Zinc (Crucible project, Tennessee) (high-purity-gallium): This is an announced project and not producing, so it is not a current maker. Keep it only as prospective supply. There is no Korea Zinc primary source and no confirmed project status, FID or start da
- METLEN Energy & Metals (high-purity-gallium): This is a target or plan, not production, so treat it as prospective supply only. The Kitco item is a task-seed summary that was not re-checked. There is no METLEN primary source.
- Teck Resources (Trail Operations) (germanium-tetrachloride): Teck is an upstream germanium producer, not a GeCl4 maker. Reassign it to an upstream germanium node. The merger is pending; it is a large cap. Source for merger status: https://www.sec.gov/Archives/e
- AXT Inc (China raw-material subsidiaries) (germanium-tetrachloride): AXT makes Ge and GeO2, used mainly for its own Ge substrates. It does not make fiber-grade GeCl4, so it is the wrong node.
- Coherent Corp (in-house) (vgf-crystal-growth-furnaces): The finder's evidence is the FY2024 10-K, which is outdated. The current 10-K says Coherent buys InP substrates from third parties, consistent with its June 2026 AXT prepayment deal. Coherent is not a
- Hakuto Co., Ltd. (CVD/CVI turnkey systems, as listed) (pbn-cvd-furnaces): Hakuto is a trading and technical-sales company. The listing is a catalogue entry for customer-designed CVD/CVI systems; no PBN furnace capability and no maker status shown. Treat as a likely distribu
- Sumitomo Electric (in-house, unverified) (vgf-crystal-growth-furnaces): The only source cited is AXT's 10-K, which says nothing about Sumitomo furnaces. No evidence for this product.
- JX Advanced Metals (in-house, unverified) (vgf-crystal-growth-furnaces): The only source cited is AXT's 10-K, which says nothing about JX furnaces. No evidence for this product.
- Kobelco (vertical Bridgman, from engine context) (vgf-crystal-growth-furnaces): No source read for this claim; the cited PVA TePla page does not mention Kobelco.
- Sumitomo Electric Industries (inp-polycrystal-synthesis): Captive use per a Chinese web snippet only. If captive, not a supplier of the product.
- Dowa Holdings, JX Advanced Metals, Umicore, 5N Plus, Vital Materials (inp-polycrystal-synthesis): No evidence supplied and no distinct company; entry cannot be assessed as a maker. Split and re-source individually.
- AXT Inc (Beijing BoYu pBN subsidiary; furnaces presumed in-house) (pbn-cvd-furnaces): Evidence is about pBN crucibles, not about building or selling CVD furnaces. Presuming in-house furnaces is inference, not a source.
- Yunnan Chihong Zinc & Germanium (high-purity-indium-6n-7n): The evidence URL is example.invalid, a placeholder, so there is no real source at all. Indium by-product claim is unsupported.
- Advanced Micro-Fabrication Equipment (AMEC) (mocvd-reactors): GaN LED/power MOCVD is a different grade from InP. Drop from the InP node unless an InP tool is shown.
- Taiyo Nippon Sanso (Nippon Sanso Holdings) (mocvd-reactors): Different grade: not an InP reactor maker on the evidence. Drop.
- Axcelis Technologies (mocvd-reactors): Does not make the product today. Treat it as a Veeco acquirer or proxy only, not a maker.
- Ibiden (semiconductor-grade-isostatic-graphite): Only a company list. Drop unless a primary source shows semiconductor-grade isostatic graphite.
- Toyo Tanso Co., Ltd. (in-house furnaces, also end user) (cvd-sic-coating-furnaces): In-house use, not a furnace seller. Belongs in the susceptor node, not the furnace-maker node. Drop here.
- SCI Engineered Materials (indium-itos-scrap-recycling): Not a recycler, indium refiner or precursor maker; it is a consumer of indium. Off-chain for epitaxy precursors.
- Umicore (indium-and-inp-polycrystal): No support for an indium or InP polycrystal maker claim.
- PPM Pure Metals (Germany) (high-purity-red-phosphorus-arsenic): Not a public company; the parent listing is unverified.

