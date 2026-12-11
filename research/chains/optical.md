# Optical interconnect for AI data centers (pluggable transceivers, co-packaged optics, optical circuit switches) down to compound semiconductor materials and their equipment

Chain file `sectors/datacenter/chains/optical.json`, updated 2026-12-11. Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; not_checked = found by research, large or private, not re-verified.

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

- **L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants)** `pluggable-transceivers` (high, 10 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 12 makers)
    - **L3 Fiber array assembly, polishing and laser-grooving equipment** `fau-precision-equipment` (medium, 0 makers)
    - **L3 Low-shrink optical epoxy and UV adhesive** `optical-epoxy-uv-adhesive` (medium, 0 makers)
    - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 17 makers)
      - **L3 Germanium tetrachloride (GeCl4), fiber-optic grade** `germanium-tetrachloride` (medium, 10 makers)
        - **L4 Germanium metal, concentrates and germanium dioxide** `germanium-metal-and-dioxide` (high, 0 makers)
        - **L4 High-purity chlorine and hydrochloric acid** `chlorine-hydrochloric-acid` (medium, 0 makers)
        - **L4 High-purity distillation and chlorination equipment (quartz or PTFE-lined, corrosion-resistant)** `ultra-high-purity-distillation-equipment` (medium, 0 makers)
      - **L4 Fluorine dopants (SiF4, C2F6), oxygen, chlorine and helium** `fluorine-dopants-and-process-gases` (medium, 0 makers)
      - **L4 Optical fiber draw towers and coating/curing systems** `fiber-draw-towers` (medium, 0 makers)
      - **L4 Preform deposition lathes (MCVD/PCVD/OVD/VAD), sintering furnaces and overcladding equipment** `preform-deposition-lathes-and-furnaces` (high, 0 makers)
      - **L4 Silicon tetrachloride (SiCl4), fiber grade** `silicon-tetrachloride-sicl4` (medium, 0 makers)
      - **L4 Synthetic and fused silica substrate tubes, rods and overcladding tubes** `synthetic-silica-substrate-tubes` (medium, 0 makers)
      - **L4 UV-curable acrylate fiber coating resins** `fiber-coating-resins` (medium, 0 makers)
    - **L3 Single-mode optical fiber (bare, bend-insensitive)** `optical-fiber-bare` (medium, 0 makers)
    - **L3 V-groove glass or silicon substrates and lids** `v-groove-glass-substrates` (medium, 0 makers)
    - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 24 makers)
      - **L5 Bond heads and ceramic heater tooling** `bonder-heater-head-ceramics` (medium, 0 makers)
      - **L5 Machine-vision cameras and optics** `bonder-vision-optics` (medium, 0 makers)
      - **L5 Optical power meters and tunable light sources for alignment feedback** `optical-power-meters-tunable-light-sources` (medium, 0 makers)
      - **L5 Sub-micron motion stages and piezo/air-bearing positioners** `bonder-precision-motion-stages` (medium, 0 makers)
      - **L5 UV-cure optical adhesives and laser-weld attach** `uv-adhesives-laser-weld-attach` (medium, 0 makers)
  - **L2 Free-space optical isolators** `optical-isolators` (high, 6 makers)
    - **L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)** `faraday-rotator-garnet` (high, 6 makers)
      - **L4 Gadolinium, terbium, yttrium and other rare-earth oxides** `heavy-rare-earth-oxides-gd-tb-y` (medium, 0 makers)
      - **L4 High-purity bismuth oxide and iron oxide, gallium oxide, lead-free flux** `bismuth-oxide-high-purity` (medium, 0 makers)
      - **L4 LPE furnaces and platinum crucibles** `platinum-crucibles-lpe-furnaces` (medium, 0 makers)
      - **L4 SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers** `sggg-substrate-wafers` (high, 0 makers)
    - **L3 LPE crystal growth furnaces, precision polishing, coating and dicing equipment for isolator cores** `crystal-growth-polishing-dicing-equipment` (medium, 0 makers)
    - **L3 Miniature magnets and polarisers (calcite, glass polarisers) for isolators** `isolator-magnets-polarizers` (medium, 0 makers)
  - **L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs)** `vcsels` (low, 11 makers)
    - **L3 GaAs laser epiwafers** `gaas-laser-epiwafers` (medium, 1 makers)
    - **L3 GaAs substrates (6-inch, for VCSELs)** `gaas-substrates` (low, 7 makers)
      - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (high, 10 makers)
        - **L4 Crude gallium from alumina refinery (Bayer) liquor and zinc residues** `bauxite-bayer-liquor-gallium-recovery` (medium, 0 makers)
        - **L4 GaAs/GaN scrap recycling for gallium** `gaas-scrap-recycling` (medium, 0 makers)
        - **L4 Gallium purification equipment (electrolysis, vacuum distillation, zone refining)** `gallium-purification-equipment` (medium, 0 makers)
      - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers)
        - **L4 Boric acid / boron oxide feedstock for B2O3 encapsulant** `boron-oxide-feedstock` (medium, 0 makers)
        - **L4 Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD** `boron-halide-ammonia-precursors` (medium, 0 makers)
        - **L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure)** `pbn-cvd-furnaces` (low, 1 makers)
          - **L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers** `custom-high-temp-vacuum-furnace-builders` (low, 7 makers)
            - **L6 Vacuum pumps and halogen exhaust scrubbers** `vacuum-pumps-and-exhaust-scrubbers` (medium, 0 makers)
          - **L5 Electronic-grade BCl3 and NH3 precursors** `bcl3-boron-halide-nh3-gases` (medium, 0 makers)
          - **L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD** `high-purity-graphite-hot-zones` (low, 10 makers)
            - **L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite** `cip-presses-graphite-forming` (low, 3 makers)
              - **L7 Halogen purification and graphitization furnaces** `graphite-purification-furnaces` (low, 5 makers)
                - **L8 Halogen purification gas supply and scrubbers** `halogen-gas-handling-scrubbers` (medium, 0 makers)
                - **L8 High-current power supplies and induction heating systems for graphitization** `graphite-furnace-power-supplies` (medium, 0 makers)
              - **L7 Large cold isostatic presses (CIP)** `graphite-cip-presses` (medium, 3 makers)
                - **L8 Heavy vessel fabrication and machining shops** `pressure-vessel-fabrication` (medium, 0 makers)
                - **L8 High-pressure pumps, intensifiers and valves** `high-pressure-hydraulic-pumps-valves` (medium, 0 makers)
              - **L7 Large high-pressure steel vessel forgings and wire-winding** `high-pressure-vessel-forgings` (medium, 0 makers)
              - **L8 High-current power supplies and induction heating systems for graphitization** `graphite-furnace-power-supplies` (medium, 0 makers) (seen above)
            - **L6 Graphite felt insulation and carbon-carbon composites** `graphite-felt-cc-composites` (medium, 0 makers)
            - **L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** `semiconductor-grade-isostatic-graphite` (medium, 7 makers)
              - **L7 Fine calcined coke filler and coal-tar/petroleum pitch binder** `graphite-calcined-coke-pitch-binder` (medium, 13 makers)
                - **L8 Decant oil (FCC slurry oil) and coal tar feedstock** `decant-oil-coal-tar-feedstock` (medium, 0 makers)
                - **L8 Delayed coking and rotary calcining equipment** `delayed-coker-calciner-equipment` (medium, 0 makers)
              - **L7 Halogen gases (chlorine/freon) for purification** `halogen-purification-gases` (medium, 0 makers)
              - **L7 Halogen purification and graphitization furnaces** `graphite-purification-furnaces` (low, 5 makers) (seen above)
              - **L7 Large cold isostatic presses (CIP)** `graphite-cip-presses` (medium, 3 makers) (seen above)
            - **L6 Precision CNC machining of graphite susceptor geometry** `precision-graphite-machining` (medium, 0 makers)
        - **L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD** `high-purity-graphite-mandrels` (low, 10 makers)
          - **L5 Graphitisation furnaces and cold isostatic presses** `graphite-graphitisation-furnaces-cip-presses` (medium, 0 makers)
          - **L5 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** `isostatic-graphite-blocks-purification` (medium, 0 makers)
          - **L5 Premium coke and binder pitch for isostatic graphite** `needle-coke-pitch-isographite` (medium, 0 makers)
      - **L4 High-purity arsenic (6N-7N)** `arsenic-high-purity` (medium, 0 makers)
      - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 5 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers) (seen above)
        - **L5 High-purity graphite hot zones, heaters and insulation** `hot-zone-graphite-insulation` (medium, 14 makers)
          - **L6 Graphite felt insulation and carbon-carbon composites** `graphite-felt-cc-composites` (medium, 0 makers) (seen above)
          - **L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** `semiconductor-grade-isostatic-graphite` (medium, 7 makers) (seen above)
          - **L6 Precision CNC machining of graphite susceptor geometry** `precision-graphite-machining` (medium, 0 makers) (seen above)
          - **L7 Fine calcined coke filler and coal-tar/petroleum pitch binder** `graphite-calcined-coke-pitch-binder` (medium, 13 makers) (seen above)
          - **L7 Halogen purification and graphitization furnaces** `graphite-purification-furnaces` (low, 5 makers) (seen above)
          - **L7 Large cold isostatic presses (CIP)** `graphite-cip-presses` (medium, 3 makers) (seen above)
        - **L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus** `inp-polycrystal-synthesis` (high, 6 makers)
          - **L6 6N-7N high-purity indium metal** `high-purity-indium-6n-7n` (high, 7 makers)
            - **L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal** `indium-purification-equipment` (low, 4 makers)
              - **L8 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** `vacuum-furnace-hot-zones` (medium, 0 makers)
          - **L6 6N-7N red/yellow phosphorus** `high-purity-phosphorus-6n-7n` (medium, 6 makers)
            - **L7 Vacuum distillation/sublimation and zone-purification equipment with clean inert-gas packaging** `phosphorus-purification-sublimation-equipment` (medium, 0 makers)
          - **L6 High-pressure InP synthesis furnaces** `inp-polycrystal-synthesis-furnaces` (medium, 1 makers)
            - **L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis** `high-pressure-vessels-forgings` (low, 2 makers)
              - **L8 Fused-quartz liners and ampoules** `fused-quartz-liners-ampoules` (medium, 0 makers)
              - **L8 Heavy forging presses, welding and certified-vessel fabrication** `vessel-welding-machining` (medium, 0 makers)
              - **L8 Pressure-vessel steel plate and forgings** `pressure-vessel-steel-plate` (medium, 0 makers)
            - **L7 PBN crucibles and high-purity graphite hot-zone parts** `pbn-crucibles-graphite` (medium, 14 makers)
          - **L6 pBN crucibles and B2O3 encapsulant** `pbn-crucibles-b2o3` (medium, 7 makers)
        - **L5 Pressure vessels, multi-zone power and temperature controls** `high-pressure-vessels-controls` (medium, 4 makers)
          - **L6 Multi-zone SCR heater power controllers, thermocouples and recipe controllers** `multi-zone-power-controllers` (medium, 0 makers)
          - **L6 Pressure-vessel certification, hydrotest and fabrication services** `pressure-vessel-fabrication-welding-testing` (medium, 0 makers)
          - **L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis** `high-pressure-vessels-forgings` (low, 2 makers) (seen above)
    - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers)
      - **L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)** `mocvd-gas-delivery-mfc` (medium, 8 makers)
        - **L6 MFC sensors, micro-valves, ceramics and UHP valves/fittings** `mfc-sensors-valves-components` (medium, 0 makers)
      - **L5 In-situ reflectance, curvature and temperature metrology for MOCVD** `mocvd-insitu-metrology` (low, 3 makers)
        - **L6 Lasers, photodetectors, spectrometers and precision optics for the sensor heads** `optical-sensor-components` (medium, 0 makers)
      - **L5 Pyrolytic boron nitride crucibles and effusion cells for MBE** `pbn-crucibles-effusion-cells` (low, 8 makers)
      - **L5 Quartzware, showerheads and reactor liners** `mocvd-quartzware-showerheads` (medium, 12 makers)
        - **L6 High-purity quartz sand and synthetic silica for fused quartz** `high-purity-quartz-sand-feed` (medium, 0 makers)
        - **L6 Micro-hole drilling and laser/EDM machines for showerheads** `precision-gun-drilling-edm` (medium, 0 makers)
        - **L6 Quartz fusion furnaces and glass-working lathes** `fused-silica-melting-furnaces` (medium, 0 makers)
      - **L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE** `sic-coated-graphite-susceptors` (medium, 9 makers)
        - **L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces** `cvd-sic-coating-furnaces` (medium, 5 makers)
          - **L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces** `furnace-hot-zone-graphite-insulation` (medium, 7 makers)
          - **L7 Methyltrichlorosilane (MTS) and process gases for CVD SiC** `mts-methyltrichlorosilane-precursor` (medium, 0 makers)
          - **L7 Vacuum pumps, halogen gas handling and scrubbers** `furnace-vacuum-pumps-gas-scrubbing` (low, 7 makers)
            - **L8 PFPE pump oils and greases for corrosive service** `pfpe-vacuum-pump-lubricants` (medium, 0 makers)
            - **L8 Pump assembly and helium-leak test equipment** `pump-and-abatement-assembly-test-equipment` (medium, 0 makers)
        - **L6 Calcined petroleum coke and coal-tar pitch binder** `petroleum-coke-pitch-feedstock` (medium, 0 makers)
        - **L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite** `cip-presses-graphite-forming` (low, 3 makers) (seen above)
        - **L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** `semiconductor-grade-isostatic-graphite` (medium, 7 makers) (seen above)
        - **L6 Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor** `methyltrichlorosilane-mts` (medium, 0 makers)
        - **L6 Precision CNC machining of graphite susceptor geometry** `precision-graphite-machining` (medium, 0 makers) (seen above)
      - **L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust** `mocvd-vacuum-and-abatement` (medium, 11 makers)
        - **L6 Burners, plasma sources and ceramic/coated corrosion-resistant parts** `abatement-burner-plasma-modules` (medium, 0 makers)
        - **L6 Dry-bed adsorbent media for arsine and phosphine (metal-oxide based)** `abatement-adsorbent-media` (medium, 0 makers)
        - **L6 Electric motors and drives for dry pumps** `pump-motors-and-drives` (medium, 0 makers)
        - **L6 Precision cast and machined pump rotors and housings** `vacuum-pump-castings-rotors` (medium, 0 makers)
        - **L6 Precision rotor grinding and machining centers** `precision-rotor-grinding-machines` (medium, 0 makers)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 21 makers)
    - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 13 makers)
      - **L3 Aluminum nitride powder and sintered AlN substrates** `aluminum-nitride-powder-substrates` (medium, 0 makers)
      - **L3 Gold-tin (80/20) solder and precious metals for deposition** `ausn-solder-preform-gold` (medium, 0 makers)
      - **L3 PVD/sputtering and dicing equipment for thin-film metallization** `thin-film-sputtering-equipment` (medium, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 14 makers)
      - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 10 makers)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 7 makers)
          - **L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling** `high-purity-quartz-graphite-crucibles-indium` (low, 6 makers)
            - **L5 Arc-fusion crucible moulding furnaces** `arc-fusion-crucible-furnaces` (medium, 0 makers)
            - **L5 Fused-quartz crucibles for crystal growth** `high-purity-quartz-crucibles` (medium, 0 makers)
            - **L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** `semiconductor-grade-isostatic-graphite` (medium, 7 makers) (seen above)
          - **L4 Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust)** `zinc-smelter-indium-residues` (medium, 0 makers)
          - **L4 Recycled ITO sputtering-target scrap (4N indium feed)** `indium-itos-scrap-recycling` (low, 7 makers)
            - **L5 Electrolysis and acid-leach refining lines for indium reclaim** `indium-electrolytic-refining-equipment` (low, 0 makers)
              - **L6 Electrodes and DC rectifiers for electrowinning cells** `titanium-graphite-electrodes-rectifiers` (medium, 0 makers)
              - **L6 Hydrochloric and sulfuric acid for leaching** `mineral-acids-hcl-h2so4` (medium, 0 makers)
              - **L6 Hydrometallurgy plant engineering contractors** `hydromet-plant-engineering-contractors` (medium, 0 makers)
            - **L5 ITO target manufacturing and display sputtering fabs (source of scrap)** `ito-target-makers-scrap-supply` (low, 9 makers)
          - **L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium** `zone-refining-vacuum-distillation-equipment` (low, 3 makers)
            - **L5 4N-5N crude indium from zinc smelting residues** `indium-4n-crude-feed` (medium, 2 makers)
            - **L5 High-purity quartz and graphite boats and crucibles** `high-purity-quartz-graphite-boats` (medium, 0 makers)
            - **L5 High-vacuum furnaces and pumps** `vacuum-furnace-pumps` (medium, 0 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 10 makers) (seen above)
        - **L4 High-purity red/yellow phosphorus and 7N arsenic** `high-purity-red-phosphorus-arsenic` (medium, 6 makers)
          - **L5 Crude arsenic metal/arsenic trioxide from smelter by-product** `crude-arsenic-trioxide` (medium, 0 makers)
          - **L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification** `zone-refining-sublimation-equipment` (medium, 2 makers)
            - **L6 Custom vacuum multi-zone furnaces and zone refiners** `vacuum-furnace-builders-purification` (medium, 0 makers)
            - **L6 High-purity fused-quartz tubing, ampoules and boats** `high-purity-quartz-tubing-ampoules` (high, 0 makers)
          - **L5 Yellow (white) phosphorus feedstock and electric-furnace phosphorus** `yellow-phosphorus-crude` (medium, 0 makers)
        - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 5 makers) (seen above)
        - **L4 Wire saws, grinders, polishers and cleaning tools for wafering** `crystal-growth-wafering-equipment` (medium, 0 makers)
        - **L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus** `inp-polycrystal-synthesis` (high, 6 makers) (seen above)
        - **L6 6N-7N high-purity indium metal** `high-purity-indium-6n-7n` (high, 7 makers) (seen above)
        - **L6 High-pressure InP synthesis furnaces** `inp-polycrystal-synthesis-furnaces` (medium, 1 makers) (seen above)
      - **L3 MOCVD-grade phosphine and arsine** `hydride-gases` (low, 8 makers)
        - **L4 Toxic-gas cylinders, valves and adsorbent (SDS) packaging** `toxic-gas-cylinders-valves` (medium, 0 makers)
        - **L4 Yellow phosphorus and high-purity arsenic metal** `yellow-phosphorus-arsenic-feedstock` (medium, 0 makers)
        - **L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)** `mocvd-gas-delivery-mfc` (medium, 8 makers) (seen above)
        - **L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust** `mocvd-vacuum-and-abatement` (medium, 11 makers) (seen above)
      - **L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)** `mocvd-precursors` (high, 14 makers)
        - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (high, 10 makers) (seen above)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 7 makers) (seen above)
        - **L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification** `mo-synthesis-alkyl-feedstock` (low, 8 makers)
          - **L5 Aluminium metal (high-purity), hydrogen, ethylene/olefins for alkyl synthesis** `aluminium-metal-ethylene` (medium, 0 makers)
          - **L5 High-purity distillation, sublimation columns, electropolished cylinders and inert-handling equipment** `high-purity-distillation-equipment` (medium, 0 makers)
          - **L5 Methyl and ethyl halides (chloride, bromide, iodide)** `methyl-ethyl-halides` (medium, 0 makers)
        - **L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers** `mo-cylinders-valves-purifiers` (medium, 9 makers)
          - **L5 316L stainless tube, bar and electropolishing** `stainless-316l-electropolish` (medium, 0 makers)
          - **L5 Orbital welders, electropolishing and helium leak-test equipment** `orbital-welding-leak-test` (medium, 0 makers)
          - **L5 Purifier absorbent and getter media** `purifier-getter-media` (medium, 0 makers)
        - **L4 High-purity red/yellow phosphorus and 7N arsenic** `high-purity-red-phosphorus-arsenic` (medium, 6 makers) (seen above)
        - **L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification** `trace-impurity-analytics` (low, 12 makers)
          - **L5 Certified trace-element and gas calibration standards** `certified-calibration-standards` (medium, 0 makers)
          - **L5 Mass analyzers, plasma torches, detectors and turbo pumps for ICP-MS** `mass-spectrometer-components` (medium, 0 makers)
          - **L5 Tunable diode lasers and cavity ring-down optics** `tunable-diode-lasers-cavity-ring-down` (medium, 0 makers)
        - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
      - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
      - **L5 In-situ reflectance, curvature and temperature metrology for MOCVD** `mocvd-insitu-metrology` (low, 3 makers) (seen above)
      - **L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE** `sic-coated-graphite-susceptors` (medium, 9 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 10 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 9 makers)
      - **L5 E-beam mask writers / e-beam columns and precision stages** `mask-writers` (medium, 0 makers)
      - **L5 Phase masks (quartz) and DUV light sources for Talbot lithography** `dtl-phase-masks` (medium, 0 makers)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 9 makers)
      - **L5 Ceramic and quartz chamber parts** `wfe-ceramic-quartz-parts` (medium, 0 makers)
      - **L5 Etch process gases (Cl2, BCl3, CH4, H2, Ar)** `etch-process-gases-chlorine-bcl3` (medium, 0 makers)
      - **L5 RF power generators, matching networks and gas panels** `rf-power-gas-delivery` (medium, 0 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 7 makers)
      - **L5 Burn-in boards, sockets and wafer contactors** `burn-in-sockets-boards` (medium, 0 makers)
      - **L5 Burn-in systems and handlers (existing)** `burn-in-slt-handlers` (medium, 1 makers)
      - **L5 Calibrated photodiode arrays and optical power monitors** `optical-power-sensors-photodiodes` (medium, 0 makers)
      - **L5 Multi-channel precision current sources and source-measure electronics** `precision-multichannel-smu-power` (medium, 0 makers)
      - **L5 Probe cards and wafer probers** `probe-cards-wafer-sort` (medium, 0 makers)
      - **L5 Thermal chambers and temperature control** `thermal-chambers-burn-in` (medium, 0 makers)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 9 makers)
      - **L5 Bar-handling fixtures and cleaving/scribing equipment** `laser-bar-handling-fixtures` (medium, 0 makers)
      - **L5 Dielectric sputter targets and coating materials (Al2O3, SiO2, Ta2O5, TiO2, Si)** `dielectric-coating-materials` (medium, 0 makers)
      - **L5 Ion beam deposition and sputter coating tools for laser facets** `ibd-deposition-tools` (medium, 0 makers)
    - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 17 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 14 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 10 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 9 makers) (seen above)
    - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
    - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 7 makers)
      - **L5 Fiber array units and alignment stages** `fiber-array-units` (medium, 0 makers)
      - **L5 MEMS probe pins and substrates** `mems-probe-pins-substrates` (medium, 0 makers)
      - **L5 Tunable laser and optical measurement instruments** `tunable-laser-sources` (medium, 0 makers)
  - **L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane** `eml-lasers` (high, 12 makers)
    - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 13 makers) (seen above)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 14 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 10 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 9 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 9 makers) (seen above)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 7 makers) (seen above)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 9 makers) (seen above)
    - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers) (seen above)
  - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 13 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 7 makers)
    - **L3 Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers** `bismuth-telluride-ingots` (medium, 0 makers)
    - **L3 Metallised AlN/alumina ceramic plates for TEC** `metallized-ceramic-plates-tec` (medium, 0 makers)
    - **L3 Wafer dicing saws, pick-and-place and solder assembly for micro-TEC** `tec-micro-assembly-equipment` (medium, 0 makers)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 6 makers)
    - **L3 High-resistivity optical-grade silicon wafers (for silicon lenses)** `optical-grade-silicon-wafers` (medium, 0 makers)
    - **L3 Nanoimprint, lithography and deep etch tools for wafer-level micro-lens arrays** `nanoimprint-etch-litho-tools` (medium, 0 makers)
    - **L3 Optical glass preforms and wafers for molded and WLO lenses** `optical-glass-preforms` (medium, 0 makers)
    - **L3 Precision glass molding machines, ultra-precision mold tooling** `precision-glass-molding-machines` (medium, 0 makers)
  - **L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T)** `optical-dsps` (high, 8 makers)
    - **L3 224G PAM4 test and characterization equipment (ATE, BERTs, scopes)** `high-speed-ate-224g` (medium, 0 makers)
    - **L3 EUV lithography and advanced mask sets for 3nm** `euv-lithography` (medium, 0 makers)
    - **L3 Flip-chip BGA packaging and high-speed final test of DSPs** `dsp-packaging-test-osat` (medium, 0 makers)
    - **L3 High-speed SerDes IP and EDA design tools (224G PAM4)** `serdes-ip-eda` (medium, 0 makers)
    - **L3 TSMC 3nm-class leading-edge logic wafer fabrication** `leading-edge-logic-fab` (medium, 0 makers)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 18 makers)
    - **L3 Photomasks and lithography/etch tools for SiPh PICs** `siph-fab-tools-photomasks` (medium, 0 makers)
    - **L3 Photonics-SOI wafers (200/300mm)** `photonics-soi-wafers` (high, 8 makers)
      - **L4 300 mm prime silicon wafers (donor and handle wafers)** `silicon-wafers-300mm` (medium, 0 makers)
      - **L4 High-dose hydrogen/helium ion implanters for Smart Cut** `ion-implanters-smart-cut` (medium, 0 makers)
      - **L4 High-temperature anneal furnaces, CMP/finishing and film-thickness metrology** `soi-anneal-polish-metrology` (medium, 0 makers)
      - **L4 Wafer bonding and plasma activation tools** `wafer-bonding-systems` (medium, 0 makers)
    - **L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)** `cpo-advanced-packaging` (medium, 8 makers)
      - **L5 ABF / FC-BGA package substrates** `abf-substrates` (medium, 0 makers)
      - **L5 Thermo-compression and hybrid bonders** `tc-hybrid-bonders` (medium, 0 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 7 makers) (seen above)
    - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 7 makers) (seen above)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (medium, 7 makers)
    - **L3 Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver** `advanced-cmos-foundry-analog` (medium, 0 makers)
    - **L3 High-frequency wafer probe and test equipment (>50 GHz)** `hf-probe-test-equipment` (medium, 0 makers)
    - **L3 SiGe BiCMOS wafer foundry (high-speed analog)** `sige-bicmos-foundry` (medium, 0 makers)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (medium, 7 makers)
    - **L3 LN dry-etch, ion-slicing and wafer-bonding tools** `tfln-etch-equipment` (medium, 0 makers)
    - **L3 Lithium niobate on insulator (LNOI) wafers** `lnoi-wafers` (medium, 0 makers)
    - **L3 Optical-grade lithium niobate crystal boules** `lithium-niobate-crystal` (medium, 0 makers)
  - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 7 makers) (seen above)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 6 makers)
    - **L5 Cleanroom buildings and trained precision-assembly labor** `cleanroom-construction-labor` (medium, 0 makers)
    - **L5 InP edge-emitting and EML lasers** `inp-laser-chips-eml` (medium, 1 makers)
    - **L5 Precision die bonders, active-alignment and optical test/burn-in equipment** `optical-assembly-test-equipment` (medium, 0 makers)
    - **L5 Silicon photonics PICs and DSPs** `inp-silicon-photonics-chips` (medium, 1 makers)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 24 makers) (seen above)
- **L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules** `cpo-optical-engines` (high, 20 makers)
  - **L2 CPO wafer and package test (probers, ATE, optical alignment)** `cpo-test-equipment` (medium, 0 makers)
  - **L2 CoWoS-class / COUPE advanced packaging** `cowos-advanced-packaging` (high, 0 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 12 makers) (seen above)
  - **L2 Free-space optical isolators** `optical-isolators` (high, 6 makers) (seen above)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 21 makers) (seen above)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 17 makers) (seen above)
  - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 13 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 7 makers) (seen above)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 6 makers) (seen above)
  - **L2 Precision die/fibre alignment and bonding tools** `photonic-die-bonders` (medium, 0 makers)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 18 makers) (seen above)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (medium, 7 makers) (seen above)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (medium, 7 makers) (seen above)
  - **L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)** `cpo-advanced-packaging` (medium, 8 makers) (seen above)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 6 makers) (seen above)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 24 makers) (seen above)
  - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 7 makers) (seen above)
- **L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)** `fiber-cabling-connectivity` (high, 21 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 12 makers) (seen above)
  - **L2 Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines** `fiber-draw-towers-cable-lines` (medium, 0 makers)
  - **L2 Precision-moulded MT/TMT ferrule resin (PPS/glass-filled) and zirconia, plus precision mould tooling** `mt-ferrule-resin-molding` (high, 0 makers)
  - **L3 Germanium tetrachloride (GeCl4), fiber-optic grade** `germanium-tetrachloride` (medium, 10 makers) (seen above)
  - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 17 makers) (seen above)
  - **L4 UV-curable acrylate fiber coating resins** `fiber-coating-resins` (medium, 0 makers) (seen above)
- **L1 Optical circuit switches (OCS)** `optical-circuit-switches` (high, 8 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 12 makers) (seen above)
  - **L2 OCS MEMS mirror arrays and 2D fiber collimator arrays** `ocs-mems-mirror-arrays` (medium, 6 makers)
    - **L3 Deep reactive ion etch and lithography equipment for MEMS** `ebeam-multibeam-deep-silicon-etch-equipment` (medium, 0 makers)
    - **L3 MEMS wafer foundry and silicon deep-etch processing (SOI wafers)** `mems-wafer-foundry-for-multibeam` (medium, 0 makers)
  - **L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)** `optical-module-contract-manufacturing` (medium, 6 makers) (seen above)
## Connections to other chains

- **Co-packaged / near-packaged optics engines and external laser source (ELS) modules** (`cpo-optical-engines`)
  - shared equipment: Accelerator wafer sort, final test, burn-in and system-level test in ai-chips (`accelerator-final-test`) [hypothesis, research]. Wafer and package test (FormFactor, Teradyne, Advantest) is used for CPO known-good-die test.
  - competing uses: 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) in ai-chips (`cowos-advanced-packaging`) [hypothesis, research]. Nvidia and Broadcom CPO engines use TSMC COUPE packaging on the same platform; each CPO engine uses capacity a GPU could use.
  - competing uses: FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI in ai-chips (`fc-bga-substrate-equipment`) [hypothesis, research]. CPO and optical engines also need ABF/high-layer substrates and packaging; they compete for the same substrate capacity and thus the same tool slots.
  - the same makers: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. Compound-semiconductor epi houses supply laser wafers.
  - shared equipment: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, research]. Precision die/hybrid bonding tools used for EIC-on-PIC stacking.
- **Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)** (`fiber-cabling-connectivity`)
  - the same makers: Ultra-low-expansion glass and synthetic fused silica for masks and optics in ai-chips (`fused-silica-ule-substrates`) [hypothesis, research]. Corning also makes fused silica for optics; synthetic silica capacity is shared know-how.
- **InP electro-absorption modulated lasers (EML), 100G/200G per lane** (`eml-lasers`)
  - shared equipment: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. MOCVD reactors (Veeco, Aixtron) used for InP epitaxy are shared with other compound-semiconductor demand.
- **High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** (`cw-dfb-lasers`)
  - shared equipment: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. GaAs laser epi shares MOCVD tools and some fabs, competing for reactor capacity.
  - competing uses: HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) in ai-chips (`hbm-stack-test-burn-in`) [hypothesis, research]. Burn-in/test equipment makers (e.g. Aehr) serve both; weak link.
  - shared equipment: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. Same MOCVD reactor class (Aixtron, Veeco) used for InP epi.
- **InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** (`photodetectors`)
  - shared equipment: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. MOCVD reactors for InP PD epi are the same tool class as the AI-chips MOCVD node.
- **Silicon photonics PICs and foundry capacity** (`siph-pics`)
  - competing uses: 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) in ai-chips (`cowos-advanced-packaging`) [hypothesis, research]. TSMC COUPE stacks the photonic die on SoIC/CoWoS-class packaging, so CPO engines compete with AI accelerators for the same advanced packaging capacity.
  - the same makers: Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) in ai-chips (`leading-edge-logic-fab`) [hypothesis, research]. TSMC makes both AI compute dies and SiPh/COUPE; its mature-node and 65 nm photonic lines are separate from leading-edge capacity but the customer (Nvidia, Broadcom) is shared.
  - the same makers: Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers in ai-chips (`silicon-interposer`) [hypothesis, research]. TSMC, GlobalFoundries and Tower make both silicon photonics wafers and mature-node specialty wafers; GF's Malta and Fab 8 type mature capacity and its silicon photonics lines compete for the same 300 mm tools and engineering.
  - a shared input: 300 mm prime silicon wafers (and polysilicon, quartz crucibles) in ai-chips (`silicon-wafers-300mm`) [hypothesis, research]. 300 mm photonics-SOI wafers are made by the same few wafer makers (Soitec, Shin-Etsu, SUMCO class) as other 300 mm SOI/silicon wafers.
- **Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** (`micro-optics-lenses`)
  - the same makers: Precision DUV/UV optics, lasers and light sources for inspection tools in ai-chips (`inspection-optical-subsystems`) [hypothesis, research]. Coherent and other optics and crystal makers serve both inspection light sources and optical interconnect.
  - the same makers: Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica) in ai-chips (`laser-crystals-optics-znse`) [hypothesis, research]. Fujian Castech (002222.SZ) and Coherent make precision optics in both chains.
  - a shared input: UV-grade fused silica and calcium fluoride optical blanks in ai-chips (`uv-grade-fused-silica-caf2`) [hypothesis, research]. Fused silica optical blanks/wafers are an alternative lens-array substrate; competes for optical-grade silica makers (Corning, Hoya, AGC, Ohara).
- **Micro thermoelectric coolers (TEC)** (`thermoelectric-coolers`)
  - a shared input: High-purity alumina, AlN, SiC and yttria powders in ai-chips (`high-purity-ceramic-powders`) [hypothesis, research]. AlN and alumina ceramic plate supply overlaps.
- **OCS MEMS mirror arrays and 2D fiber collimator arrays** (`ocs-mems-mirror-arrays`)
  - shared equipment: Deep reactive ion etch and lithography equipment for MEMS aperture fabrication in ai-chips (`ebeam-multibeam-deep-silicon-etch-equipment`) [hypothesis, research]. Deep reactive ion etch tools used for MEMS mirrors.
  - shared equipment: MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes) in ai-chips (`mems-wafer-foundry-for-multibeam`) [hypothesis, research]. Silicon deep-etch MEMS wafer processing and deep reactive ion etch tools are shared with MEMS aperture fabrication.
- **Indium phosphide (InP) substrates, 2- to 6-inch** (`inp-substrates`)
  - a shared input: CMP slurries, pads and post-CMP cleaners in ai-chips (`cmp-consumables`) [hypothesis, research]. Epi-ready polishing uses CMP-type slurries, pads and cleaners.
  - shared equipment: Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making in ai-chips (`crystal-growth-wafering-equipment`) [hypothesis, research]. Wire saws, grinders, polishers and epi reactors for wafering are the same classes of tool used for silicon.
  - the same makers: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. GaAs substrates/epiwafers for lasers share crystal-growth makers and epi tools with InP.
  - competing uses: CMOS and InGaAs SWIR image sensors for vision cameras in ai-chips (`industrial-image-sensors-swir`) [hypothesis, research]. InGaAs SWIR sensors are also built on InP substrates and compete for the same wafers.
- **InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** (`inp-epiwafers`)
  - shared equipment: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. GaAs and InP epi share MOCVD reactors (Aixtron, Veeco) and precursors; same merchant growers (IQE, IntelliEPI, VPEC).
  - shared equipment: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. Same MOCVD reactor makers and backlog.
- **GaAs substrates (6-inch, for VCSELs)** (`gaas-substrates`)
  - the same product: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. GaAs substrates for laser diodes, same wafers and same makers (AXT, Sumitomo, Freiberger).
- **Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)** (`mocvd-precursors`)
  - the same makers: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Merck/EMD and JX Advanced Metals make precursors for both photonics MOCVD and chip-fab deposition.
- **MOCVD-grade phosphine and arsine** (`hydride-gases`)
  - the same makers: Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases in ai-chips (`electronic-specialty-gases`) [hypothesis, research]. Linde, Air Liquide, Nippon Sanso (Matheson) and Merck supply high-purity gases to photonics epitaxy and chip fabs.
  - the same makers: EUV and ArF photoresists and high-purity process chemicals in ai-chips (`euv-photoresist-chemicals`) [hypothesis, research]. Merck KGaA / EMD Electronics supplies high-purity chemicals and gases to both photonics epitaxy and chip fabs.
  - a shared input: Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks in ai-chips (`silicon-metal-ammonia-hydrogen-feedstocks`) [hypothesis, research]. Lists phosphorus and arsenic feedstocks, the raw inputs of these hydrides.
  - a shared input: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. Phosphine gas is both a semiconductor hydride gas and the starting point for phosphinic-acid extractants of the Cyanex type.
  - the same product: Phosphine and olefin-derived phosphinic/phosphonic intermediates in rare-earth-magnets (`phosphine-alkylation-intermediates`) [hypothesis, research]. MOCVD-grade phosphine gas is the same molecule; semiconductor-grade supply (Entegris, Nata, Linde, Air Liquide, Nippon Sanso) shares phosphine production capacity with any extractant-grade need.
- **Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** (`pbn-crucibles`)
  - one is made from the other: Zirconia/alumina melt crucibles and liquid tin or aluminum cooling baths in gas-turbines (`ceramic-crucibles-and-liquid-metal-bath`) [hypothesis, research]. Another crystal-growth crucible niche, different material (pBN).
- **Photonics-SOI wafers (200/300mm)** (`photonics-soi-wafers`)
  - the same makers: 300 mm prime silicon wafers (and polysilicon, quartz crucibles) in ai-chips (`silicon-wafers-300mm`) [hypothesis, research]. Shin-Etsu, GlobalWafers and Soitec supply SOI wafers for silicon photonics and prime wafers for AI chips from related crystal-growth and wafering capacity.
- **Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)** (`faraday-rotator-garnet`)
  - a shared input: Dysprosium and terbium oxides/metal (heavy rare earths) in cooling (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Heavy rare earths (Tb/Gd/Y group) under the same China export controls; Tb is used in some rotators and Gd/Ga in SGGG substrates.
  - the same makers: Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion in ai-chips (`uv-nonlinear-crystals`) [hypothesis, research]. Castech also makes Faraday rotator crystals for optical isolators. Node id is a guess from a grep of all_nodes.json, so check it.
  - a shared input: Yttrium oxide separation (99.9%+) and yttria powder in aero-engines (`heavy-rare-earth-separation-yttrium`) [hypothesis, research]. Yttrium/heavy rare-earth separation capacity in China supplies garnet films too.
- **Optical fiber and fiber preform (incl. bend-insensitive single-mode)** (`optical-fiber-preform`)
  - the same makers: High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics in electrical-distribution (`high-power-fiber-laser`) [verified, research]. IPG Photonics draws its own preforms for fiber lasers (10-K, verified); competes for preform know-how, not telecom volume.
  - a shared input: Crude helium from natural gas fields in ai-chips (`helium-supply`) [hypothesis, research]. Helium is used in preform consolidation and draw cooling and competes with chip fabs for supply.
  - a shared input: Silicon tetrachloride (SiCl4) electronic grade in ai-chips (`silicon-tetrachloride-sicl4`) [hypothesis, research]. High-purity SiCl4 is the main glass-forming feed for preforms and also for synthetic silica used in chips.
  - the same makers: Synthetic silica (SiCl4 / sol-gel) for crucible inner layers in ai-chips (`synthetic-fused-silica-feed`) [hypothesis, research]. Synthetic silica tubes and rods for preforms come from Heraeus, Shin-Etsu and Tosoh-type quartz makers that also serve fabs.
- **Germanium tetrachloride (GeCl4), fiber-optic grade** (`germanium-tetrachloride`)
  - a shared input: Silicon tetrachloride (SiCl4) electronic grade in ai-chips (`silicon-tetrachloride-sicl4`) [hypothesis, research]. GeCl4 is co-vaporised with SiCl4 in the preform deposition process; both are chloride glass precursors.
  - a shared input: High-purity silicon tetrachloride and titanium tetrachloride glass precursors in ai-chips (`silicon-tetrachloride-titanium-precursors`) [hypothesis, research]. Same family of high-purity chloride glass precursors made with similar distillation equipment.
- **MOCVD reactors for InP/GaAs photonics (As/P-capable)** (`mocvd-reactors`)
  - the same makers: EUV mask blanks (multilayer-coated low-expansion glass) and pellicles in ai-chips (`euv-mask-blanks-pellicles`) [hypothesis, research]. Veeco sells MOCVD reactors to photonics and IBD tools for EUV blanks, so one company's lead times serve both.
  - the same makers: Ion beam deposition tools for multilayer mirror coating on blanks in ai-chips (`ion-beam-deposition-tools`) [hypothesis, research]. Veeco also sells MOCVD
  - the same makers: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. MOCVD reactor makers Aixtron and Veeco are also CVD tool makers; they compete for the same vacuum, RF and gas-panel subsystems.
- **VGF/VB crystal growth furnaces for InP and GaAs** (`vgf-crystal-growth-furnaces`)
  - the same makers: Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making in ai-chips (`crystal-growth-wafering-equipment`) [hypothesis, research]. PVA TePla builds silicon pullers and VGF furnaces for InP/GaAs.
- **DFB grating lithography: e-beam lithography and displacement Talbot lithography** (`grating-lithography`)
  - the same makers: Electron-beam columns, multibeam sources and SEM components in ai-chips (`ebeam-columns-electron-sources`) [hypothesis, research]. JEOL (TSE:6951) is already in the engine for the optical chain, and it also makes e-beam lithography tools and SEMs. Raith is also in the optical chain and makes e-beam writers and columns that overlap with SEM columns.
  - shared equipment: EUV lithography (scanners, optics, light source, mask blanks, pellicles) in ai-chips (`euv-lithography`) [hypothesis, research]. Both chains depend on lithography and mask-writing ecosystems (JEOL, Raith e-beam tools), at very different scales. Weak link.
  - the same makers: E-beam mask writers (multi-beam and VSB) in ai-chips (`mask-writers`) [hypothesis, research]. Mask writers use e-beam technology; JEOL, Advantest and NuFlare compete for e-beam column and stage engineering capacity.
- **InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** (`inp-etch-tools`)
  - a shared input: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, research]. ICP etchers use RF generators, matching networks and gas panels also consumed by silicon wafer-fab tools.
  - the same makers: Wafer and mask inspection and metrology for yield in ai-chips (`wafer-inspection-metrology`) [verified, research]. KLA (via SPTS) makes etch tools in the optical chain and dominates inspection here.
  - the same makers: Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM in ai-chips (`wafer-thinning-grinding-dicing`) [verified, research]. Veeco's WaferEtch wet-processing line, which its 10-K says addresses wafer thinning, appears in both chains.
  - the same product: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. InP dry/wet etch tools are the same class of plasma etch equipment made by Oxford Instruments/SPTS (KLA) and Lam-class makers at smaller scale.
  - the same makers: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. Large silicon etch makers (Lam, AMAT, TEL, Naura, AMEC) compete for the same etch-chamber subsystem supply; InP tools are a small niche beside them.
  - a shared input: RF power, vacuum pumps, ceramics and valves for etch/plating tools in ai-chips (`wfe-subsystems-rf-vacuum`) [hypothesis, research]. Vacuum pumps, ceramics and valves for etch tools come from the same subsystem suppliers.
- **Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** (`facet-coating`)
  - a shared input: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Sputter targets (Si, Ta, Ti, Al) feed dielectric coatings.
  - shared equipment: EUV collector: multilayer-coated large ellipsoidal mirror in ai-chips (`euv-collector-mirror`) [hypothesis, research]. Ion beam deposition tools used for laser facet coating overlap with the tool class for multilayer mirrors; Veeco serves both (its 10-Q cites compound-semiconductor demand from AI optical connectivity).
  - shared equipment: EUV mask blanks (multilayer-coated low-expansion glass) and pellicles in ai-chips (`euv-mask-blanks-pellicles`) [verified, research]. Veeco's ion-beam deposition systems coat EUV mask blanks and laser facets (Veeco 10-K/10-Q).
  - the same makers: EUV mask blanks (multilayer-coated low-expansion glass) and pellicles in ai-chips (`euv-mask-blanks-pellicles`) [verified, research]. Veeco's ion-beam deposition (Spector IBD) is the tool used for EUV mask blank multilayers and for laser facet coatings; same product line and lead times.
  - shared equipment: Ion-beam sputtering and coating deposition chambers in ai-chips (`ibs-coating-systems`) [hypothesis, research]. Ion-beam sputtering chambers overlap with facet coating tool families.
  - shared equipment: Ion beam deposition tools for multilayer mirror coating on blanks in ai-chips (`ion-beam-deposition-tools`) [hypothesis, research]. Same family of ion beam deposition tools (Veeco) used for EUV mask blank multilayers; competing demand on Veeco IBD capacity.
  - the same makers: Ion beam deposition tools for multilayer mirror coating on blanks in ai-chips (`ion-beam-deposition-tools`) [hypothesis, research]. Veeco Spector IBD for laser facet coating; same toolmaker
  - a shared input: Broad-beam ion sources, grids and power supplies for IBD in ai-chips (`ion-sources-and-ion-optics`) [hypothesis, research]. Broad-beam ion sources and grids are inputs to IBD tools.
- **Laser burn-in, reliability and wafer-level burn-in systems** (`laser-burn-in-test`)
  - the same makers: Accelerator wafer sort, final test, burn-in and system-level test in ai-chips (`accelerator-final-test`) [hypothesis, research]. Burn-in and reliability test systems from Aehr, Chroma and others serve lasers and accelerator packages.
  - the same product: Test handlers, burn-in systems and SLT cells in ai-chips (`burn-in-slt-handlers`) [hypothesis, research]. Aehr FOX-XP and Cohu burn-in systems serve both AI processor and photonics burn-in; Aehr cites AI processor WLBI as its lead segment, so photonics competes with it for the same tool output.
  - a shared input: Burn-in boards and sockets in ai-chips (`burn-in-sockets-boards`) [hypothesis, research]. Burn-in boards, sockets and contactor consumables are inputs to both.
  - the same makers: HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) in ai-chips (`hbm-stack-test-burn-in`) [hypothesis, research]. Aehr FOX wafer-level burn-in and Chroma/Advantest/Teradyne test platforms serve both laser and DRAM burn-in.
  - a shared input: Probe cards and wafer probers in ai-chips (`probe-cards-wafer-sort`) [hypothesis, research]. Wafer-level contact (probe cards and WaferPak contactors) uses similar MEMS probe and substrate supply.
- **Precision die bonders and active-alignment / fiber-coupling equipment** (`die-bonders-active-alignment`)
  - a shared input: Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders in ai-chips (`bonder-precision-motion-stages`) [hypothesis, research]. Both rely on sub-micron motion stages (Aerotech, PI, Newport/MKS).
  - a shared input: Machine vision, alignment optics and lasers/cameras in ai-chips (`bonder-vision-optics`) [hypothesis, research]. Alignment cells use the same machine-vision cameras and optics as bonders.
  - the same makers: HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) in ai-chips (`hbm-stacking`) [hypothesis, research]. Kulicke & Soffa, Besi-class and ASMPT-class precision die and thermo-compression bonders serve both optical module assembly and HBM stacking; same pool of bonder makers.
  - shared equipment: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, research]. High-accuracy die and thermo-compression bonders from the same small maker pool (K&S, ASMPT, Besi class) serve optical module assembly and HBM stacking.
  - the same makers: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, research]. ASMPT, Besi, K&S, Toray Engineering, Shibaura and others build advanced-packaging bonders and compete for the same engineering and component capacity.
- **Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** (`siph-wafer-test`)
  - shared equipment: Accelerator wafer sort, final test, burn-in and system-level test in ai-chips (`accelerator-final-test`) [hypothesis, research]. FormFactor probe cards, Advantest and Teradyne testers sell into both silicon-photonics wafer test and accelerator wafer sort and final test. FormFactor lists SK hynix as a 10%+ customer (10-Q, Sep 2026).
  - the same makers: Accelerator wafer sort, final test, burn-in and system-level test in ai-chips (`accelerator-final-test`) [hypothesis, research]. FormFactor probe stations, Advantest and Teradyne testers sell into both silicon photonics wafer test and accelerator wafer test.
  - shared equipment: HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards) in ai-chips (`hbm-stack-test-burn-in`) [hypothesis, research]. Probers and probe cards from FormFactor, MPI, Tokyo Electron are common to wafer test.
  - shared equipment: HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) in ai-chips (`hbm-stacking`) [hypothesis, research]. Wafer probe and test (FormFactor, Advantest, Teradyne) serve HBM known-good-die/stack test and silicon photonics test.
  - the same makers: Probe cards and wafer probers in ai-chips (`probe-cards-wafer-sort`) [hypothesis, research]. FormFactor and MPI make probe cards and probers for chips too.
  - the same makers: SoC automatic test equipment (testers) in ai-chips (`soc-automatic-test-equipment`) [hypothesis, research]. Advantest and Teradyne testers feed photonics test cells.
- **CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)** (`cpo-advanced-packaging`)
  - a shared input: ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) in ai-chips (`abf-substrates`) [hypothesis, research]. CPO modules sit on large ABF/FC-BGA substrates.
  - competing uses: 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) in ai-chips (`cowos-advanced-packaging`) [calculated, research]. Co-packaged optics uses CoWoS/SoIC/FOCoS-class lines at TSMC, ASE and Amkor, so CPO ramps draw on the same interposer, bonder and engineer capacity as GPUs.
  - the same makers: 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) in ai-chips (`cowos-advanced-packaging`) [verified, research]. Same three packaging makers appear in the optical chain node.
  - competing uses: HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill) in ai-chips (`hbm-stacking`) [hypothesis, research]. Co-packaged optics packaging uses the same hybrid/TC bonders, TSV and 2.5D/3D capacity (SoIC/CoWoS-class) as HBM accelerators, competing for bonders and OSAT capacity.
  - shared equipment: Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology in ai-chips (`hybrid-bond-prep-cmp-plasma`) [hypothesis, research]. Hybrid bond prep steps for SoIC-X style PIC/EIC stacking.
  - competing uses: Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers in ai-chips (`silicon-interposer`) [verified, research]. Camtek's 6-K cites COUPE photonic engines on CoWoS, so CPO consumes the same interposer and chip-on-wafer capacity as accelerators.
  - shared equipment: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, research]. Hybrid/thermo-compression bonders used for PIC+EIC stacking are the same tool class as for HBM and SoIC.
- **Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** (`laser-submounts-ceramic-packages`)
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Kyocera and Niterra supply AlN ceramic packages for lasers and ceramics for chip tools.
- **SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE** (`sic-coated-graphite-susceptors`)
  - the same product: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. The same CVD SiC-on-isostatic-graphite product, sold as susceptors for MOCVD and MBE.
  - the same makers: 4H-SiC substrates (150/200 mm) in gas-turbines (`sic-substrates`) [hypothesis, research]. Graphite crucibles and TaC/SiC-coated graphite parts from Toyo Tanso, Tokai Carbon, SGL, Mersen serve both SiC crystal growth and MOCVD susceptors.
- **High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)** (`semiconductor-grade-isostatic-graphite`)
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Semiconductor-grade isostatic graphite is the same product family; semiconductor demand competes for the same press and purification capacity.
  - the same makers: ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) in ai-chips (`abf-substrates`) [hypothesis, research]. Ibiden is a top ABF substrate maker and also a graphite and ceramics maker.
  - a shared input: Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making in ai-chips (`crystal-growth-wafering-equipment`) [hypothesis, research]. Silicon puller hot zones use the same fine isostatic graphite (Toyo Tanso, Tokai Carbon, SGL) as photonics crystal growth.
  - competing uses: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Semiconductor and SiC crystal furnaces compete for the same high-purity isostatic graphite capacity.
- **CVD SiC coating furnaces and graphite purification/graphitization furnaces** (`cvd-sic-coating-furnaces`)
  - shared equipment: High-temperature halogen purification and CVD SiC coating for graphite in gas-turbines (`cvd-sic-coating-and-purification`) [hypothesis, research]. Same CVD SiC coating and purification furnaces.
  - shared equipment: 4H-SiC substrates (150/200 mm) in gas-turbines (`sic-substrates`) [hypothesis, research]. CVD and high-temperature furnaces overlap with SiC growth furnace suppliers such as PVA TePla.
  - the same makers: EUV lithography (scanners, optics, light source, mask blanks, pellicles) in ai-chips (`euv-lithography`) [hypothesis, research]. Corning and Heraeus make high-purity fused silica that also appears in the optical chain. Corning ULE glass is the EUV substrate class. Check the overlap on fused silica nodes.
  - shared equipment: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. CVI is a close relative of CVD. High-temperature graphite vacuum CVD/CVI furnaces and their builders (for example CVD Equipment Corp) serve both CMC and CVD-SiC coating or pBN deposition.
  - shared equipment: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. CVI is a close relative of CVD. Hot-wall SiC and graphite-hot-zone furnaces come from the same builders. CVD Equipment is listed in the optical chain.
- **High-purity graphite hot zones, heaters and insulation** (`hot-zone-graphite-insulation`)
  - the same product: High-purity graphite heaters, insulation and baffles for DS/SX hot zones in gas-turbines (`furnace-hot-zone-graphite-heaters`) [hypothesis, research]. Same family of parts (graphite heaters, insulation, baffles for vacuum furnace hot zones) from the same makers; only furnace type differs.
  - the same product: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same hot-zone graphite parts used in silicon and SiC crystal/CVD furnaces.
  - a shared input: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, research]. Graphite felt and C/C baffles are the insulation half of this part.
  - the same product: High-purity graphite and C/C furnace hot zones (heaters, insulation, tooling) in aero-engines (`graphite-hot-zones-cvi`) [hypothesis, research]. Same hot-zone graphite and insulation for CVD furnaces.
  - the same product: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. High-purity graphite heaters, insulation and tooling for CVI furnaces; same makers and grades.
  - competing uses: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Isostatic blocks are the feedstock for machined heaters and shields; they compete for the same CIP and purification capacity.
  - competing uses: Graphite and molybdenum hot zones, insulation and heating elements in rare-earth-magnets (`furnace-hot-zones-graphite-moly`) [hypothesis, research]. Optical CVD furnaces compete for the same high-purity isostatic graphite and halogen purification capacity.
  - the same product: Graphite and molybdenum hot zones, heating elements and insulation for sintering furnaces in rare-earth-magnets (`high-purity-graphite-moly-hot-zones-magnet-furnaces`) [hypothesis, research]. High-purity graphite hot zones, heaters and insulation for crystal-growth furnaces; same makers and competes for isostatic graphite.
- **Pressure vessels, multi-zone power and temperature controls** (`high-pressure-vessels-controls`)
  - a shared input: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite heaters and insulation are inside the same kind of hot zone.
  - the same makers: Hot isostatic presses and gas-pressure sintering furnaces for ceramics in aero-engines (`hip-gps-ceramic-sintering`) [hypothesis, research]. Kobe Steel (Kobelco) makes high-pressure isostatic presses and vessels for HIP; the same pressure-vessel know-how and heavy forging capacity underlies both.
  - competing uses: Heavy fabricated chambers and cranes for 20 t ingot furnaces in aero-engines (`large-fabricated-vessels-melt`) [hypothesis, research]. Heavy certified vessel fabrication shops and forgings serve both vacuum melting furnaces and high-pressure crystal growth furnaces; PVA TePla group (via ALD/AMETEK mentions in other nodes) overlaps.
- **Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)** (`mocvd-gas-delivery-mfc`)
  - a shared input: MFC sensors, micro-valves, ceramics and UHP valves/fittings in ai-chips (`mfc-sensors-valves-components`) [hypothesis, research]. MFC sensors and UHP valves feed these panels.
  - the same product: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, research]. Same gas panels, MFCs and valves used on wafer-fab tools; same makers.
  - the same makers: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, research]. Ultra Clean, MKS and Ichor supply gas panels and flow controllers to MOCVD and wafer-fab tools.
  - a shared input: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. Gas panels, MFCs and valves from Ichor, MKS and UCT are used in both fab tools and MOCVD reactors.
  - the same product: Process control, mass flow controllers and furnace control software in aero-engines (`process-control-mfc-cvi`) [hypothesis, research]. The same gas-delivery components are used in MOCVD.
  - the same makers: Process control, mass flow controllers and furnace control software in aero-engines (`process-control-mfc-cvi`) [hypothesis, research]. Horiba/MKS/Brooks MFCs also used in CVI furnaces.
- **Quartzware, showerheads and reactor liners** (`mocvd-quartzware-showerheads`)
  - a shared input: High-purity quartz sand / fused silica feedstock and silicon metal powder in ai-chips (`high-purity-quartz-silica-feed`) [hypothesis, research]. Fused quartz depends on high-purity quartz sand (Spruce Pine) or synthetic silica; competes with crucible demand.
  - the same makers: High-purity quartz sand and fused-quartz crucibles for crystal growth in ai-chips (`hpq-quartz-crucibles`) [hypothesis, research]. Heraeus, Momentive, Shin-Etsu and Ferrotec make fused quartz for crucibles and for MOCVD quartzware, from the same Spruce Pine sand.
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Heraeus and Momentive make quartz parts for MOCVD and chip tools.
  - the same product: Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) in ai-chips (`wfe-ceramic-quartz-parts`) [hypothesis, research]. Same fused-quartz and showerhead machining capability serves silicon wafer-fab chamber parts, competing for the same quartz makers.
- **In-situ reflectance, curvature and temperature metrology for MOCVD** (`mocvd-insitu-metrology`)
  - shared equipment: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, research]. GaAs laser epi growth uses in-situ monitoring.
  - the same product: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. The same MOCVD reactors and their in-situ sensors are used for GaAs and InP laser epi in the AI-chips chain.
- **Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust** (`mocvd-vacuum-and-abatement`)
  - the same makers: High-vacuum pumps and gate valves in gas-turbines (`high-vacuum-pumps-valves`) [hypothesis, research]. Same vacuum pump vendors.
  - shared equipment: MOCVD epitaxy reactors in ai-chips (`mocvd-epi-tools`) [hypothesis, research]. MOCVD reactors in the AI-chips chain also need this exhaust train.
  - the same product: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Same dry pumps and abatement used on fab deposition and etch tools; same vendors.
  - the same makers: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Edwards, Pfeiffer and Ebara supply vacuum and abatement to photonics MOCVD and chip fabs.
  - a shared input: Wafer and mask inspection and metrology for yield in ai-chips (`wafer-inspection-metrology`) [hypothesis, research]. Vacuum-based fab and inspection tools use the same dry pump and abatement makers (Edwards, Ebara, Pfeiffer) as MOCVD exhaust.
  - the same product: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Arsine/phosphine abatement from the same vendors.
- **Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification** (`mo-synthesis-alkyl-feedstock`)
  - a shared input: Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors) in ai-chips (`deposition-precursors-targets`) [hypothesis, research]. Not verified: AI-chip chain likely uses the same aluminium alkyl (TMA) for ALD alumina films; recorded as a hypothesis only, node id unconfirmed.
- **Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers** (`mo-cylinders-valves-purifiers`)
  - the same product: Gas purification, high-purity cylinders, valves and fluorine electrolysis cells in ai-chips (`gas-purifiers-cylinders-valves`) [hypothesis, research]. Same product class (purifiers, high-purity cylinders, valves) sold to silicon fabs; shared makers Entegris, Swagelok, Pall, Parker.
  - the same makers: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, research]. Entegris and Ultra Clean supply purifiers and valves to photonics and chip fabs.
- **ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification** (`trace-impurity-analytics`)
  - the same makers: Gas purification, high-purity cylinders, valves and fluorine electrolysis cells in ai-chips (`gas-purifiers-cylinders-valves`) [hypothesis, research]. Same ultra-high-purity gas ecosystem; trace moisture analyzers are sold to the gas purification and delivery customer base.
  - the same makers: Wafer and mask inspection and metrology for yield in ai-chips (`wafer-inspection-metrology`) [hypothesis, research]. Thermo Fisher, Hitachi High-Tech, Bruker and Horiba also appear in chip metrology; analytical instrument makers overlap.
- **High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD** (`high-purity-graphite-mandrels`)
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Competes for the same isostatic graphite capacity.
  - the same makers: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite makers supply semiconductor crystal-growth hot zones.
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Same purified isostatic graphite blocks used for DS/SX and CVI furnace hot zones.
  - a shared input: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, research]. Same coke and pitch feedstock.
- **Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD** (`boron-halide-ammonia-precursors`)
  - a shared input: Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases in ai-chips (`electronic-specialty-gases`) [hypothesis, research]. High-purity ammonia and halide gases draw on the same purification capacity.
- **Boric acid / boron oxide feedstock for B2O3 encapsulant** (`boron-oxide-feedstock`)
  - a shared input: Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals in electrical-distribution (`goes-mgo-additives`) [hypothesis, research]. Boric acid and borates come from the same producers (Rio Tinto/US Borax, Eti Maden).
  - a shared input: Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) in electrical-distribution (`separator-additives`) [hypothesis, research]. Boric acid supply is shared with the B2O3 encapsulant feed in the optical chain.
- **6N-7N red/yellow phosphorus** (`high-purity-phosphorus-6n-7n`)
  - a shared input: Silicon, ammonia, hydrogen, phosphorus and arsenic feedstocks in ai-chips (`silicon-metal-ammonia-hydrogen-feedstocks`) [hypothesis, research]. Phosphorus feedstocks also listed there.
- **pBN crucibles and B2O3 encapsulant** (`pbn-crucibles-b2o3`)
  - a shared input: Boron halide (BCl3) and ammonia precursors for BN interface in aero-engines (`bcl3-boron-halide-nh3-gases`) [hypothesis, research]. BCl3 and ammonia are used for CVD BN in both pBN crucibles and SiC-fibre BN interface coatings.
  - competing uses: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. BN CVD capacity and boron precursors are shared in principle with BN interface coating; no evidence of tightness.
- **Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite** (`cip-presses-graphite-forming`)
  - the same product: Cold isostatic presses and Acheson/LWG graphitisation furnaces in gas-turbines (`cip-graphitization-furnaces`) [hypothesis, research]. Same equipment (CIP presses and Acheson/LWG furnaces) for isostatic graphite, mapped in the gas-turbine chain.
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same equipment mapped in ai-chips chain; competing demand for scarce press and furnace capacity.
  - the same product: Cold isostatic presses and Acheson or LWG graphitisation furnaces in aero-engines (`isostatic-graphite-presses-graphitisation-furnaces`) [hypothesis, research]. Same equipment mapped in aero-engines chain.
- **Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor** (`methyltrichlorosilane-mts`)
  - a shared input: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. Methyltrichlorosilane is the precursor for SiC deposition, and could also be used for CVI SiC matrix. Whether current CMC makers use it is unconfirmed.
  - the same product: Methyltrichlorosilane (MTS) precursor gas supply in aero-engines (`methyltrichlorosilane-mts`) [hypothesis, same_id]. Both chains have a node with the same node id (methyltrichlorosilane-mts).
  - a shared input: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. CVI SiC matrix is probably grown from methyltrichlorosilane-type precursors, the same family used for CVD SiC coating. Whether current CMC makers use MTS is unconfirmed.
- **Calcined petroleum coke and coal-tar pitch binder** (`petroleum-coke-pitch-feedstock`)
  - shared equipment: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, research]. Same coker and calciner equipment.
- **High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling** (`high-purity-quartz-graphite-crucibles-indium`)
  - competing uses: Fused-quartz crucibles for crystal growth in ai-chips (`high-purity-quartz-crucibles`) [hypothesis, research]. Silicon and solar crucible demand competes for high-purity quartz sand and fused-quartz capacity.
  - a shared input: High-purity quartz sand and fused-quartz crucibles for crystal growth in ai-chips (`hpq-quartz-crucibles`) [hypothesis, research]. Indium purification crucibles and boats use the same high-purity quartz.
- **Yellow (white) phosphorus feedstock and electric-furnace phosphorus** (`yellow-phosphorus-crude`)
  - a shared input: Phosphine and olefin-derived phosphinic/phosphonic intermediates in rare-earth-magnets (`phosphine-alkylation-intermediates`) [hypothesis, research]. Yellow phosphorus is the feedstock for phosphine.
  - the same product: Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) in rare-earth-magnets (`yellow-phosphorus-chlorides`) [hypothesis, research]. Same furnace-made elemental phosphorus feeds both the optical (InP, high-purity phosphorus) and rare-earth extractant chains.
  - the same product: Yellow (white) phosphorus feedstock in rare-earth-magnets (`yellow-phosphorus-crude`) [hypothesis, same_id]. Both chains have a node with the same node id (yellow-phosphorus-crude).
- **Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification** (`zone-refining-sublimation-equipment`)
  - competing uses: High-purity quartz sand and fused-quartz crucibles for crystal growth in ai-chips (`hpq-quartz-crucibles`) [hypothesis, research]. High-purity quartz is also needed for silicon crystal growth crucibles, competing for the same feedstock.
  - competing uses: Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) in ai-chips (`wfe-ceramic-quartz-parts`) [hypothesis, research]. Quartz tubes and parts also go to wafer fab equipment.
- **High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD** (`high-purity-graphite-hot-zones`)
  - the same product: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite hot-zone parts for DS/SX furnaces
  - the same makers: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, research]. Same graphite makers (Toyo Tanso, Mersen, Entegris-POCO, Ibiden) supply hot zones elsewhere.
  - the same product: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Graphite hot zones for crystal and polysilicon growth
  - a shared input: Ceramic matrix composite (CMC) hot-section parts and SiC fibre in aero-engines (`cmc-components`) [hypothesis, research]. CVI furnaces use high-purity graphite heaters, insulation and tooling, which compete with the same graphite supply used in CVD furnaces for other markets.
  - a shared input: Carbon-fibre composite fan blades and fan cases (carbon fibre, prepreg, titanium leading edges) in aero-engines (`composite-fan-blades`) [hypothesis, research]. Carbon-fibre carbonisation and graphitisation furnaces rely on high-purity graphite and carbon-felt parts, so fibre makers draw on the same graphite suppliers (Toyo Tanso, SGL Carbon, Mersen) as semiconductor crystal and CVD furnaces. This is inferred, not sourced.
  - the same product: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same class of isostatic graphite heaters and insulation for CVI furnaces
  - a shared input: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. Same isostatic graphite blocks compete for the same pressing and graphitization capacity
  - competing uses: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. Fibre firing and CVI furnaces need isostatic graphite hot zones, a supply also used for crystal growth and CVD furnaces.
  - a shared input: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. High-temperature fibre firing and CVI furnaces need isostatic graphite hot zones; graphite makers (Toyo Tanso, Mersen, SGL) compete across chains.
- **Electronic-grade BCl3 and NH3 precursors** (`bcl3-boron-halide-nh3-gases`)
  - the same product: Boron halide (BCl3) and ammonia precursors for BN interface in aero-engines (`bcl3-boron-halide-nh3-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (bcl3-boron-halide-nh3-gases).
  - the same product: Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) in aero-engines (`cvi-precursor-gases`) [verified, research]. Same electronic-grade BCl3 and NH3.
  - a shared input: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. The boron nitride fibre interface layer is deposited from boron halide plus ammonia, as for pBN crucibles.
- **Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers** (`custom-high-temp-vacuum-furnace-builders`)
  - the same makers: Custom high-temperature vacuum furnace builders (engineering and fabrication capacity) in aero-engines (`custom-furnace-builders-cvi`) [hypothesis, research]. Same pool of CVD/CVI and vacuum furnace builders (CVD Equipment, Centorr, ALD, SECO/WARWICK, Ipsen, PVA TePla) also serves CMC jet-engine parts.
  - the same product: Vacuum chambers, electron guns and high-power supplies in aero-engines (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
  - competing uses: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [verified, research]. CVD Equipment states CVI system orders from an aerospace company in 2022-2024, competing for the same small builder capacity.
  - shared equipment: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. Same builders.
  - the same makers: CVI/CVD furnaces for CMC and fibre coating in aero-engines (`cvi-furnaces-cmc`) [hypothesis, research]. Same small pool of custom high-temperature vacuum furnace builders.
  - shared equipment: Silicon carbide fibre (Hi-Nicalon type) and boron-nitride interface in aero-engines (`sic-fibre`) [hypothesis, research]. CVD and CVI furnace builders (CVD Equipment, Centorr, Acme-type) serve both CMC and pBN/SiC coating.
  - the same makers: Custom vacuum and hydrogen furnace builders (ALD, SECO/WARWICK, Ipsen, ULVAC, Centorr) in rare-earth-magnets (`custom-furnace-builders`) [hypothesis, research]. Centorr, PVA TePla and ALD also build optical-crystal furnaces.
  - the same product: Custom high-temperature vacuum furnace builders (ALD, PVA TePla, Ipsen, Centorr) in rare-earth-magnets (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, same_id]. Both chains have a node with the same node id (custom-high-temp-vacuum-furnace-builders).
  - the same makers: Vacuum furnace and strip caster builders in rare-earth-magnets (`magnet-furnace-makers-strip-caster`) [hypothesis, research]. PVA TePla, SECO/WARWICK, ALD and Centorr appear as custom vacuum furnace builders there too.
  - the same makers: Magnet manufacturing equipment (strip casters, hydrogen decrepitation, jet mills, field presses, vacuum sintering and grain-boundary diffusion furnaces) in rare-earth-magnets (`magnet-manufacturing-equipment`) [hypothesis, research]. Centorr, PVA TePla and ALD also build optical-crystal and graphite vacuum furnaces.
  - the same makers: Non-Chinese magnet line vendors (ULVAC, Hosokawa Alpine, Netzsch, ALD, SECO/WARWICK) in rare-earth-magnets (`ndfeb-equipment-non-chinese-vendors`) [hypothesis, research]. Centorr Vacuum Industries (AMETEK) appears in the optical chain as a furnace builder.
- **High-pressure vessels, forgings and refractory or quartz liners for synthesis** (`high-pressure-vessels-forgings`)
  - the same product: Large pressure-vessel forgings and wire winding for HIP vessels in gas-turbines (`high-pressure-vessels-forgings`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-vessels-forgings).
  - the same product: Large high-pressure vessel forgings and wire-winding for CIP frames in gas-turbines (`large-pressure-vessel-forgings`) [hypothesis, research]. High-pressure vessel forgings for synthesis equipment draw on the same forgemaster pool.
  - the same makers: Fused-quartz crucibles for crystal growth in ai-chips (`high-purity-quartz-crucibles`) [hypothesis, research]. Fused-quartz liners and ampoules come from the same quartz makers (Heraeus, Ferrotec Quartz, Momentive).
  - the same makers: Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz) in ai-chips (`precision-ceramics-esc-quartz-parts`) [hypothesis, research]. Quartz and ceramic part makers overlap.
  - the same product: Large pressure-vessel forgings and wire winding for HIP vessels in aero-engines (`high-pressure-vessels-forgings`) [hypothesis, research]. Same heavy pressure-vessel forging capability as HIP vessels (different size and use).
  - a shared input: Pressure-vessel steel plate, forgings and heads in aero-engines (`pressure-vessel-steel-plate`) [hypothesis, research]. Both need pressure-vessel steel plate and forgings.
- **PBN crucibles and high-purity graphite hot-zone parts** (`pbn-crucibles-graphite`)
  - competing uses: Isostatic graphite heaters and molybdenum/tungsten hot zone parts in gas-turbines (`high-purity-graphite-hot-zones`) [hypothesis, research]. DS/SX casting furnace hot zones compete for isostatic graphite capacity.
  - the same makers: High-purity graphite hot zones in ai-chips (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same isostatic graphite makers (Toyo Tanso, Tokai Carbon, Ibiden, Mersen, SGL, Entegris/POCO) supply silicon crystal growth hot zones; competing demand for same blocks.
  - competing uses: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, research]. CVI/vacuum furnace hot zones use same blocks and purification capacity.
- **Fine calcined coke filler and coal-tar/petroleum pitch binder** (`graphite-calcined-coke-pitch-binder`)
  - shared equipment: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, research]. Same calciner equipment for calcined coke filler.
  - the same product: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite in gas-turbines (`needle-coke-pitch-isographite`) [hypothesis, research]. Premium coke and binder pitch for isostatic graphite
  - the same product: Calcined petroleum/pitch coke and coal-tar pitch binder in gas-turbines (`needle-pitch-coke-binder`) [hypothesis, research]. Same calcined coke and coal-tar pitch for isostatic graphite hot zones
  - competing uses: Chlorine and calcined petroleum coke in aero-engines (`chlorine-petroleum-coke`) [hypothesis, research]. Calcined coke also used in chlor/TiO2 and aluminum anodes, competing for coke
  - the same product: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, research]. Premium coke and binder pitch for isostatic graphite
  - the same product: Petroleum and pitch coke, binder pitch in aero-engines (`petroleum-needle-coke`) [hypothesis, research]. Petroleum and pitch coke, binder pitch for graphite
- **Halogen purification and graphitization furnaces** (`graphite-purification-furnaces`)
  - the same product: Halogen purification and CVD SiC coating furnaces in gas-turbines (`graphite-purification-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-purification-furnaces).
  - the same makers: Vacuum chambers, electron guns and high-power supplies in aero-engines (`custom-high-temp-vacuum-furnace-builders`) [hypothesis, research]. Vacuum high-temperature furnace builders (ALD/AMG, Centorr, Nabertherm, Ipsen, SECO/WARWICK) overlap with graphite furnace vendors.
  - competing uses: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same high-purity graphite supply and purification furnace hours feed furnace hot zones.
- **Large cold isostatic presses (CIP)** (`graphite-cip-presses`)
  - the same product: Cold isostatic presses and Acheson/LWG graphitisation furnaces in gas-turbines (`cip-graphitization-furnaces`) [hypothesis, research]. Same CIP presses.
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, research]. Same CIP equipment.
  - a shared input: Large pressure-vessel forgings and wire winding for HIP vessels in aero-engines (`high-pressure-vessels-forgings`) [hypothesis, research]. Large forged pressure-vessel steel is shared with HIP vessels.
  - the same makers: Hot isostatic presses, extrusion presses and sealed-can consolidation lines for powder in aero-engines (`hip-and-extrusion-equipment`) [hypothesis, research]. Quintus and Kobe Steel also make HIP presses.
  - the same product: Cold isostatic presses and Acheson or LWG graphitisation furnaces in aero-engines (`isostatic-graphite-presses-graphitisation-furnaces`) [hypothesis, research]. Same CIP equipment.
- **Halogen gases (chlorine/freon) for purification** (`halogen-purification-gases`)
  - the same product: Halogen gases (chlorine/freon) for purification in gas-turbines (`halogen-gases-purification`) [hypothesis, same_name]. Both chains have a node with the same name (halogen gases chlorine freon for purification).
  - the same product: Chlorine / fluorine-bearing purification gases in gas-turbines (`halogen-purification-gases`) [hypothesis, same_id]. Both chains have a node with the same node id (halogen-purification-gases).
- **High-purity graphite hot-zone parts and carbon felt insulation for furnaces** (`furnace-hot-zone-graphite-insulation`)
  - the same product: High-purity graphite heaters, insulation and baffles for DS/SX hot zones in gas-turbines (`furnace-hot-zone-graphite-heaters`) [hypothesis, research]. Same heater and hot-zone parts
  - the same product: High-purity graphite hot-zone parts and carbon felt insulation for furnaces in gas-turbines (`furnace-hot-zone-graphite-insulation`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-hot-zone-graphite-insulation).
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, research]. Graphite hot-zone parts and carbon felt insulation for furnaces
  - competing uses: Graphite heaters, insulation and ceramic crucibles in gas-turbines (`graphite-heaters-insulation`) [hypothesis, research]. Competes for the same isostatic graphite and felt capacity; SiC and semiconductor demand dominates
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, research]. Carbon felt and C/C composites share makers
  - the same product: High-purity graphite heaters, insulation and tooling for CVI furnaces in aero-engines (`high-purity-graphite-hot-zones`) [hypothesis, research]. Same graphite hot-zone makers and products
- **Methyltrichlorosilane (MTS) and process gases for CVD SiC** (`mts-methyltrichlorosilane-precursor`)
  - the same product: Methyltrichlorosilane and other silane precursors, BN precursors (BCl3, NH3) in aero-engines (`cvi-precursor-gases`) [verified, research]. Same MTS used for CVD SiC in the optical chain.
  - the same product: Methyltrichlorosilane (MTS) and process gases for SiC matrix by CVI in aero-engines (`mts-methyltrichlorosilane-precursor`) [hypothesis, same_id]. Both chains have a node with the same node id (mts-methyltrichlorosilane-precursor).
- **Vacuum pumps, halogen gas handling and scrubbers** (`furnace-vacuum-pumps-gas-scrubbing`)
  - the same product: Vacuum pumps, halogen gas handling and scrubbers in gas-turbines (`furnace-vacuum-pumps-gas-scrubbing`) [hypothesis, same_id]. Both chains have a node with the same node id (furnace-vacuum-pumps-gas-scrubbing).
  - a shared input: Precision cast and machined pump rotors and housings in ai-chips (`vacuum-pump-castings-rotors`) [hypothesis, research]. Pump rotors and housings are common inputs.
  - competing uses: Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools in ai-chips (`vacuum-pumps-abatement`) [hypothesis, research]. Fab tools take the same pumps and abatement capacity.
  - a shared input: Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment) in ai-chips (`wfe-deposition-etch-cmp`) [hypothesis, research]. Same dry pump and abatement suppliers.
  - the same product: Vacuum pumps and chlorosilane exhaust scrubbing in aero-engines (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, research]. Chlorosilane exhaust scrubbing with vacuum pumps.
  - the same product: Vacuum pumps and corrosive-exhaust abatement for CVI (HCl, chlorosilane) in aero-engines (`vacuum-pumps-exhaust-scrubbers-cvi`) [hypothesis, research]. Halogen gas handling for furnaces; the optical map record lists no makers.
- **ITO target manufacturing and display sputtering fabs (source of scrap)** (`ito-target-makers-scrap-supply`)
  - the same makers: High-purity molybdenum and silicon sputtering targets in ai-chips (`sputtering-targets-mo-si`) [hypothesis, research]. Mitsui Mining, JX Advanced Metals and SCI Engineered Materials also make sputtering targets for semiconductors. Node id is a guess and was not checked against the index file.
- **Electrolysis and acid-leach refining lines for indium reclaim** (`indium-electrolytic-refining-equipment`)
  - shared equipment: Hydrometallurgy and solvent-extraction plant engineering in aero-engines (`solvent-extraction-plant-engineering`) [hypothesis, research]. Generic solvent-extraction hydromet plant engineers could also build indium reclaim lines.
- **Vacuum pumps and halogen exhaust scrubbers** (`vacuum-pumps-and-exhaust-scrubbers`)
  - the same product: Vacuum pumps and chlorosilane exhaust scrubbing in aero-engines (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
  - the same product: Vacuum pumps and exhaust scrubbers in rare-earth-magnets (`vacuum-pumps-and-exhaust-scrubbers`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pumps-and-exhaust-scrubbers).
- **Decant oil (FCC slurry oil) and coal tar feedstock** (`decant-oil-coal-tar-feedstock`)
  - the same product: Decant oil (FCC slurry oil) and coal tar feedstock in gas-turbines (`decant-oil-coal-tar-feedstock`) [hypothesis, same_id]. Both chains have a node with the same node id (decant-oil-coal-tar-feedstock).
- **Delayed coking and rotary calcining equipment** (`delayed-coker-calciner-equipment`)
  - the same product: Delayed coking and rotary calcining equipment for premium coke in gas-turbines (`delayed-coker-calciner-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (delayed-coker-calciner-equipment).
- **High-current power supplies and induction heating systems for graphitization** (`graphite-furnace-power-supplies`)
  - the same makers: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. High-current supplies for graphitization from the same rectifier vendors.
- **Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements** (`vacuum-furnace-hot-zones`)
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in electrical-distribution (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in cooling (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in aero-engines (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
  - the same product: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements in rare-earth-magnets (`vacuum-furnace-hot-zones`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-furnace-hot-zones).
- **CoWoS-class / COUPE advanced packaging** (`cowos-advanced-packaging`)
  - the same product: 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding) in ai-chips (`cowos-advanced-packaging`) [hypothesis, same_id]. Both chains have a node with the same node id (cowos-advanced-packaging).
- **TSMC 3nm-class leading-edge logic wafer fabrication** (`leading-edge-logic-fab`)
  - the same product: Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming) in ai-chips (`leading-edge-logic-fab`) [hypothesis, same_id]. Both chains have a node with the same node id (leading-edge-logic-fab).
- **EUV lithography and advanced mask sets for 3nm** (`euv-lithography`)
  - the same product: EUV lithography (scanners, optics, light source, mask blanks, pellicles) in ai-chips (`euv-lithography`) [hypothesis, same_id]. Both chains have a node with the same node id (euv-lithography).
- **Gadolinium, terbium, yttrium and other rare-earth oxides** (`heavy-rare-earth-oxides-gd-tb-y`)
  - competing uses: Solvent-extraction separation circuits and extractants for heavy REE in cooling (`ree-solvent-extraction-separation`) [hypothesis, research]. Tb oxide is also used in Faraday rotator garnets; competes for the same terbium.
  - competing uses: Heavy rare earth separation capacity (Dy, Tb solvent extraction) outside China in rare-earth-magnets (`heavy-rare-earth-separation-ex-china`) [hypothesis, research]. Optical isolators (Faraday rotators) use Tb and Gd oxide drawn from the same small separated heavy pool as magnets. Magnets will outbid them on volume.
  - competing uses: Dysprosium and terbium (oxides and metals) from ionic clays, xenotime and other heavy rare earth sources in rare-earth-magnets (`heavy-rare-earths-dy-tb`) [hypothesis, research]. Terbium for Faraday-rotator isolators draws on the same small ex-China heavy supply as magnet diffusion. Magnets will outbid on volume (inference).
  - one is made from the other: Heavy-REE-bearing feedstock (ionic clay MREC, xenotime, monazite) in rare-earth-magnets (`heavy-ree-feedstock-ionic-clay-monazite`) [hypothesis, research]. Downstream oxides (Gd, Tb, Y) come from this feed and compete for the same separation capacity.
  - competing uses: Heavy rare earth feed (ionic clay mixed carbonate, xenotime) outside China in rare-earth-magnets (`ionic-clay-heavy-rare-earth-feed`) [hypothesis, research]. Terbium and yttrium for Faraday rotator garnets compete with magnet use for the same scarce Tb and Y supply.
  - competing uses: Rare earth separation and refining outside China (solvent extraction to separated NdPr, Dy, Tb and Sm oxides) in rare-earth-magnets (`rare-earth-separation`) [hypothesis, research]. Terbium oxide for Faraday-rotator isolators competes with terbium for magnets for the same small ex-China heavy supply.
  - competing uses: Dy/Tb oxide-to-metal and alloy metallization (downstream, not an input) in rare-earth-magnets (`reo-metallization-furnaces`) [hypothesis, research]. Terbium oxide is also used in optical products and competes for the same scarce Tb oxide feed.
  - competing uses: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Terbium oxide is consumed both in magnet diffusion and optical Faraday materials.
- **Wire saws, grinders, polishers and cleaning tools for wafering** (`crystal-growth-wafering-equipment`)
  - the same product: Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making in ai-chips (`crystal-growth-wafering-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (crystal-growth-wafering-equipment).
- **Silicon tetrachloride (SiCl4), fiber grade** (`silicon-tetrachloride-sicl4`)
  - the same product: Silicon tetrachloride (SiCl4) electronic grade in ai-chips (`silicon-tetrachloride-sicl4`) [hypothesis, same_id]. Both chains have a node with the same node id (silicon-tetrachloride-sicl4).
- **300 mm prime silicon wafers (donor and handle wafers)** (`silicon-wafers-300mm`)
  - the same product: 300 mm prime silicon wafers (and polysilicon, quartz crucibles) in ai-chips (`silicon-wafers-300mm`) [hypothesis, same_id]. Both chains have a node with the same node id (silicon-wafers-300mm).
- **Sub-micron motion stages and piezo/air-bearing positioners** (`bonder-precision-motion-stages`)
  - the same product: Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders in ai-chips (`bonder-precision-motion-stages`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-precision-motion-stages).
  - the same makers: Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders in ai-chips (`bonder-precision-motion-stages`) [hypothesis, research]. Index file lists Hiwin Mikrosystem (TWSE:4576) and Aerotech in the optical chain; node id guessed, check the index file.
- **Machine-vision cameras and optics** (`bonder-vision-optics`)
  - the same product: Machine vision, alignment optics and lasers/cameras in ai-chips (`bonder-vision-optics`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-vision-optics).
- **Bond heads and ceramic heater tooling** (`bonder-heater-head-ceramics`)
  - the same product: Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling in ai-chips (`bonder-heater-head-ceramics`) [hypothesis, same_id]. Both chains have a node with the same node id (bonder-heater-head-ceramics).
- **E-beam mask writers / e-beam columns and precision stages** (`mask-writers`)
  - the same product: E-beam mask writers (multi-beam and VSB) in ai-chips (`mask-writers`) [hypothesis, same_id]. Both chains have a node with the same node id (mask-writers).
- **Burn-in boards, sockets and wafer contactors** (`burn-in-sockets-boards`)
  - the same product: Burn-in boards and sockets in ai-chips (`burn-in-sockets-boards`) [hypothesis, same_id]. Both chains have a node with the same node id (burn-in-sockets-boards).
- **Probe cards and wafer probers** (`probe-cards-wafer-sort`)
  - the same product: Probe cards and wafer probers in ai-chips (`probe-cards-wafer-sort`) [hypothesis, same_id]. Both chains have a node with the same node id (probe-cards-wafer-sort).
- **Burn-in systems and handlers (existing)** (`burn-in-slt-handlers`)
  - the same product: Test handlers, burn-in systems and SLT cells in ai-chips (`burn-in-slt-handlers`) [hypothesis, same_id]. Both chains have a node with the same node id (burn-in-slt-handlers).
- **MEMS wafer foundry and silicon deep-etch processing (SOI wafers)** (`mems-wafer-foundry-for-multibeam`)
  - the same product: MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes) in ai-chips (`mems-wafer-foundry-for-multibeam`) [hypothesis, same_id]. Both chains have a node with the same node id (mems-wafer-foundry-for-multibeam).
- **Deep reactive ion etch and lithography equipment for MEMS** (`ebeam-multibeam-deep-silicon-etch-equipment`)
  - the same product: Deep reactive ion etch and lithography equipment for MEMS aperture fabrication in ai-chips (`ebeam-multibeam-deep-silicon-etch-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (ebeam-multibeam-deep-silicon-etch-equipment).
- **Miniature magnets and polarisers (calcite, glass polarisers) for isolators** (`isolator-magnets-polarizers`)
  - one is made from the other: Strip casters, hydrogen decrepitation and field presses in rare-earth-magnets (`magnet-field-presses-strip-casters`) [hypothesis, research]. Isolator magnets come from the same rare earth magnet process.
  - the same makers: Magnet machining, coating, grain-boundary diffusion and magnetising in rare-earth-magnets (`magnet-finishing-coating-machining`) [hypothesis, research]. Miniature isolator magnets are machined and coated by magnet finishers.
  - a shared input: Samarium oxide and samarium metal in rare-earth-magnets (`samarium-oxide-metal`) [hypothesis, research]. Optical isolator magnets may use SmCo or NdFeB; shares the same China-controlled rare-earth metal supply (node id not verified in index).
  - one is made from the other: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Miniature isolator magnets are cut from the same sintered NdFeB or SmCo blocks.
  - a shared input: Sintered NdFeB magnets, including high-grade grades with dysprosium or terbium grain-boundary diffusion, for EV, wind, industrial, robot and defense motors in rare-earth-magnets (`sintered-ndfeb-magnets`) [hypothesis, research]. Miniature isolator magnets are NdFeB or SmCo cut from the same sintered blocks.
- **Metallised AlN/alumina ceramic plates for TEC** (`metallized-ceramic-plates-tec`)
  - the same makers: Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals in electrical-distribution (`mo-mn-metallization-paste`) [hypothesis, research]. Metallised AlN/alumina plates use the same Mo-Mn or thick-film metallization pastes and makers (Kyocera, Maruwa, Xiamen Innovacera).
- **High-purity chlorine and hydrochloric acid** (`chlorine-hydrochloric-acid`)
  - a shared input: Extractants (P507, PC88A, D2EHPA, Cyanex 572 and 801, naphthenic acid), hydrochloric acid, oxalic acid, caustic in rare-earth-magnets (`rare-earth-extractants-acids`) [hypothesis, research]. Chlor-alkali HCl is the same upstream chemistry. Optical needs high purity and magnets need technical grade.
  - a shared input: Solvent extraction equipment, extractants and acids for rare earth separation in rare-earth-magnets (`rare-earth-solvent-extraction-reagents`) [hypothesis, research]. Chlor-alkali HCl is upstream of both. Optical needs high purity, magnets need technical grade.
- **ABF / FC-BGA package substrates** (`abf-substrates`)
  - the same product: ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates) in ai-chips (`abf-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (abf-substrates).
- **Thermo-compression and hybrid bonders** (`tc-hybrid-bonders`)
  - the same product: Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer in ai-chips (`tc-hybrid-bonders`) [hypothesis, same_id]. Both chains have a node with the same node id (tc-hybrid-bonders).
- **Dielectric sputter targets and coating materials (Al2O3, SiO2, Ta2O5, TiO2, Si)** (`dielectric-coating-materials`)
  - a shared input: Separator additives (TiO2, boron, Sr, Sb and sulfur compounds) in electrical-distribution (`separator-additives`) [hypothesis, research]. TiO2 is also a coating material input there, from separate high-purity grades.
- **Premium coke and binder pitch for isostatic graphite** (`needle-coke-pitch-isographite`)
  - the same product: Premium petroleum/coal-tar coke and binder pitch for isostatic graphite in gas-turbines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - the same product: Premium coke and binder pitch for isostatic graphite in aero-engines (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
  - the same product: Premium coke and binder pitch for isostatic graphite in rare-earth-magnets (`needle-coke-pitch-isographite`) [hypothesis, same_id]. Both chains have a node with the same node id (needle-coke-pitch-isographite).
- **Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)** (`isostatic-graphite-blocks-purification`)
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in gas-turbines (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: High-purity isostatic graphite blocks (for moulds) in ai-chips (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in aero-engines (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - a shared input: Rare earth fluorides and LiF-NdF3 electrolyte salts, graphite anodes, W/Mo cathodes in rare-earth-magnets (`fluoride-salts-neodymium-fluoride`) [hypothesis, research]. Same graphite supply
  - the same product: Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) in rare-earth-magnets (`isostatic-graphite-blocks-purification`) [hypothesis, same_id]. Both chains have a node with the same node id (isostatic-graphite-blocks-purification).
  - competing uses: Tungsten and molybdenum crucibles and cathodes; graphite cell linings and anodes in rare-earth-magnets (`refractory-metal-crucibles-cathodes`) [hypothesis, research]. Semiconductor and furnace graphite compete for the same fine-grain graphite capacity.
- **Graphitisation furnaces and cold isostatic presses** (`graphite-graphitisation-furnaces-cip-presses`)
  - the same product: Graphitisation furnaces, large cold isostatic presses and large-format graphite machining in gas-turbines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces and cold isostatic presses in ai-chips (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces, large cold isostatic presses and graphite machining in aero-engines (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
  - the same product: Graphitisation furnaces and cold isostatic presses in rare-earth-magnets (`graphite-graphitisation-furnaces-cip-presses`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-graphitisation-furnaces-cip-presses).
- **Fused-quartz crucibles for crystal growth** (`high-purity-quartz-crucibles`)
  - the same product: Fused-quartz crucibles for crystal growth in ai-chips (`high-purity-quartz-crucibles`) [hypothesis, same_id]. Both chains have a node with the same node id (high-purity-quartz-crucibles).
- **Arc-fusion crucible moulding furnaces** (`arc-fusion-crucible-furnaces`)
  - the same product: Arc-fusion crucible moulding furnaces and graphite moulds/electrodes in ai-chips (`arc-fusion-crucible-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (arc-fusion-crucible-furnaces).
- **RF power generators, matching networks and gas panels** (`rf-power-gas-delivery`)
  - the same product: RF power generators and matching networks, gas panels, mass flow controllers and valves in ai-chips (`rf-power-gas-delivery`) [hypothesis, same_id]. Both chains have a node with the same node id (rf-power-gas-delivery).
- **Ceramic and quartz chamber parts** (`wfe-ceramic-quartz-parts`)
  - the same product: Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads) in ai-chips (`wfe-ceramic-quartz-parts`) [hypothesis, same_id]. Both chains have a node with the same node id (wfe-ceramic-quartz-parts).
- **316L stainless tube, bar and electropolishing** (`stainless-316l-electropolish`)
  - the same product: Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm) in electrical-distribution (`stainless-316l-electropolish`) [hypothesis, same_id]. Both chains have a node with the same node id (stainless-316l-electropolish).
- **MEMS probe pins and substrates** (`mems-probe-pins-substrates`)
  - the same product: MEMS probe pins, ceramic and space-transformer substrates for probe cards in ai-chips (`mems-probe-pins-substrates`) [hypothesis, same_id]. Both chains have a node with the same node id (mems-probe-pins-substrates).
- **Graphite felt insulation and carbon-carbon composites** (`graphite-felt-cc-composites`)
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in gas-turbines (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in aero-engines (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
  - the same product: Graphite felt insulation and carbon-carbon composite baffles in rare-earth-magnets (`graphite-felt-cc-composites`) [hypothesis, same_id]. Both chains have a node with the same node id (graphite-felt-cc-composites).
- **Electrodes and DC rectifiers for electrowinning cells** (`titanium-graphite-electrodes-rectifiers`)
  - the same product: High-current DC rectifiers and induction power supplies in rare-earth-magnets (`dc-rectifiers-furnace-power`) [hypothesis, research]. DC rectifiers for electrowinning cells (indium).
- **MFC sensors, micro-valves, ceramics and UHP valves/fittings** (`mfc-sensors-valves-components`)
  - the same product: MFC sensors, micro-valves, ceramics and UHP valves/fittings in ai-chips (`mfc-sensors-valves-components`) [hypothesis, same_id]. Both chains have a node with the same node id (mfc-sensors-valves-components).
- **High-purity quartz sand and synthetic silica for fused quartz** (`high-purity-quartz-sand-feed`)
  - a shared input: EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates in ai-chips (`euv-optics-zeiss`) [hypothesis, research]. Both depend on high-purity synthetic/fused silica supply, but at very different grades; ULE and synthetic fused silica blanks are a much more demanding niche than flour for crucibles. Weak link, hypothesis.
- **Quartz fusion furnaces and glass-working lathes** (`fused-silica-melting-furnaces`)
  - the same product: Electric arc fusion furnaces, mills and classifiers in gas-turbines (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
  - the same product: Electric arc fusion furnaces, mills and classifiers in aero-engines (`fused-silica-melting-furnaces`) [hypothesis, same_id]. Both chains have a node with the same node id (fused-silica-melting-furnaces).
- **Precision cast and machined pump rotors and housings** (`vacuum-pump-castings-rotors`)
  - the same product: Precision cast and machined pump rotors and housings in ai-chips (`vacuum-pump-castings-rotors`) [hypothesis, same_id]. Both chains have a node with the same node id (vacuum-pump-castings-rotors).
- **Burners, plasma sources and ceramic/coated corrosion-resistant parts** (`abatement-burner-plasma-modules`)
  - the same product: Burners, plasma sources and ceramic/coated corrosion-resistant parts in ai-chips (`abatement-burner-plasma-modules`) [hypothesis, same_id]. Both chains have a node with the same node id (abatement-burner-plasma-modules).
- **Electric motors and drives for dry pumps** (`pump-motors-and-drives`)
  - the same makers: EC fans and motors for heat rejection and air handling in cooling (`ec-fans`) [hypothesis, research]. Small brushless motors and drives; overlapping motor makers (Nidec, Sanyo Denki).
  - the same product: Electric motors (EC/PM, canned) and variable-frequency drives for circulator pumps in cooling (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors and drives for dry pumps in ai-chips (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
  - the same product: Electric motors and drives for dry pumps in rare-earth-magnets (`pump-motors-and-drives`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-motors-and-drives).
- **Precision rotor grinding and machining centers** (`precision-rotor-grinding-machines`)
  - the same product: Precision rotor grinding and machining centers in ai-chips (`precision-rotor-grinding-machines`) [hypothesis, same_id]. Both chains have a node with the same node id (precision-rotor-grinding-machines).
- **PFPE pump oils and greases for corrosive service** (`pfpe-vacuum-pump-lubricants`)
  - the same product: Perfluoropolyether (PFPE) pump oils and greases for corrosive-service pumps in aero-engines (`pfpe-vacuum-pump-lubricants`) [hypothesis, same_id]. Both chains have a node with the same node id (pfpe-vacuum-pump-lubricants).
- **Pump assembly and helium-leak test equipment** (`pump-and-abatement-assembly-test-equipment`)
  - the same product: Pump assembly and helium-leak test equipment in aero-engines (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).
  - the same product: Pump assembly and helium-leak test equipment in rare-earth-magnets (`pump-and-abatement-assembly-test-equipment`) [hypothesis, same_id]. Both chains have a node with the same node id (pump-and-abatement-assembly-test-equipment).
- **High-pressure pumps, intensifiers and valves** (`high-pressure-hydraulic-pumps-valves`)
  - the same product: High-pressure hydraulic pumps, valves and accumulators in aero-engines (`high-pressure-hydraulic-pumps-valves`) [hypothesis, same_id]. Both chains have a node with the same node id (high-pressure-hydraulic-pumps-valves).
- **Heavy vessel fabrication and machining shops** (`pressure-vessel-fabrication`)
  - the same product: Large pressure-vessel welding and ASME code fabrication shops in aero-engines (`pressure-vessel-fabrication`) [hypothesis, same_id]. Both chains have a node with the same node id (pressure-vessel-fabrication).
- **Pressure-vessel steel plate and forgings** (`pressure-vessel-steel-plate`)
  - the same product: Pressure-vessel steel plate, forgings and heads in aero-engines (`pressure-vessel-steel-plate`) [hypothesis, same_id]. Both chains have a node with the same node id (pressure-vessel-steel-plate).
- **GaAs laser epiwafers** (`gaas-laser-epiwafers`)
  - the same product: GaAs substrates and epitaxial wafers for laser diodes in ai-chips (`gaas-laser-epiwafers`) [hypothesis, same_id]. Both chains have a node with the same node id (gaas-laser-epiwafers).
- **Yellow phosphorus and high-purity arsenic metal** (`yellow-phosphorus-arsenic-feedstock`)
  - competing uses: Organophosphorus feedstocks for extractants (phosphorus oxychloride, 2-ethylhexanol, alkyl phosphonic and phosphinic intermediates) in rare-earth-magnets (`organophosphorus-extractant-precursors`) [hypothesis, research]. Yellow phosphorus is the root input of PCl3/POCl3 and also of semiconductor-grade phosphorus and phosphine; both draw on the same Chinese-dominated elemental phosphorus supply (Hubei Xingfa, ICL).
  - a shared input: Yellow (elemental) phosphorus and phosphorus chlorides (PCl3, POCl3) in rare-earth-magnets (`yellow-phosphorus-chlorides`) [hypothesis, research]. Yellow phosphorus is the common upstream for 6N-7N phosphorus and phosphine.


## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | eml-lasers | keep | InP EML chips (100G/200G per lane) made in-house in its InP fabs, including Sagamihara, Japan; also lasers for CPO | https://www.sec.gov/Archives/edgar/data/1633978/000162828025040830/lite-20250628.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | cw-dfb-lasers | keep | High-power CW DFB lasers from its internal InP fab | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | cw-dfb-lasers | keep | CW lasers for SiPh and CPO, including 400 mW CW samples for CPO | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | cw-dfb-lasers | keep | High-power CW laser sources and laser arrays for CPO external laser sources (ELSFP) | https://www.sec.gov/Archives/edgar/data/1633978/000162828025040830/lite-20250628.htm |
| Yuanjie Semiconductor Technology (源杰科技) | SSE STAR:688498.SS | unknown (-) | cw-dfb-lasers | keep | High-power CW DFB laser chips for SiPh modules (main growth driver) | https://cfi.net.cn/p20261114000085.html |
| Furukawa Electric | TSE:5801.T | unknown (-) | cw-dfb-lasers | keep | DFB laser diode chips, including 100 mW, for ELSFP external laser sources for CPO; 8- and 16-channel ELS modules | https://eetimes.itmedia.co.jp/ee/spv/2512/23/news032.html |
| Tower Semiconductor | NASDAQ / TASE:TSEM | unknown (-) | siph-pics | keep | SiPho foundry (PH18 platforms; 1.6T in HVM, 3.2T and CPO in development) in Migdal HaEmek, Newport Beach, San Antonio an | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| GlobalFoundries (incl. AMF Singapore) | NASDAQ:GFS | unknown (-) | siph-pics | keep | Silicon photonics foundry (Fotonix monolithic platform; AMF 200mm SiPh). Joint InP plus SiPh service with SMART Photonic | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm |
| STMicroelectronics | NYSE / Euronext Paris:STM | unknown (-) | siph-pics | keep | PIC100 300mm silicon photonics (Crolles) for hyperscaler pluggables; TSV variant for NPO/CPO | https://finviz.com/news/333245/stmicroelectronics-enters-high-volume-production-of-its-industry-leading-silicon-photonics-platform-to-support-ai-infrastructure-demand |
| United Microelectronics (UMC) | TWSE / NYSE:UMC | unknown (-) | siph-pics | keep | 12-inch silicon photonics wafers (Singapore Fab 12i) for SILITH; own 12-inch platform in 2027 based on licensed imec iSi | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | optical-dsps | keep | Taurus BCM83640 3nm 1.6T PAM4 optical DSP | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Marvell Technology | NASDAQ:MRVL | unknown (-) | optical-dsps | keep | PAM and coherent-lite optical DSPs (Ara 3nm 1.6T), drivers, TIAs, SiPh, LPO chipsets | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| Credo Technology Group | NASDAQ:CRDO | unknown (-) | optical-dsps | keep | Optical PAM4 DSPs (plus AECs, retimers); all wafers from TSMC | https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm |
| AXT Inc. (Beijing Tongmei) | NASDAQ:AXTI | unknown (-) | inp-substrates | keep | VGF InP substrates (2-6 inch, 6-inch in development), plus GaAs and Ge; raw-material subsidiaries make InP starting mate | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Soitec | Euronext Paris:SOI.PA | unknown (-) | photonics-soi-wafers | keep | 200/300mm photonics-SOI wafers (Smart Cut) with tailored BOX and top-Si | https://www.nasdaq.com/press-release/soitec-trading-update-2026-09-02 |
| Oxide Corporation | TSE Growth:6521.T | unknown (-) | faraday-rotator-garnet | keep | Faraday rotator crystals (garnet) at its No.6 plant, Hokuto, Yamanashi | https://www.logi-today.com/990053 |
| Corning | NYSE:GLW | unknown (-) | optical-fiber-preform | keep | Optical fiber (incl. ClearCurve ultra-bendable multimode for hyperscale data centers and single-mode), cable and connect | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Yangtze Optical Fibre and Cable (YOFC) | SSE / HKEX:601869.SS / 6869.HK | unknown (-) | optical-fiber-preform | keep | Fiber preform (rod), single-mode, bend-insensitive and specialty (polarization-maintaining) fiber and cable | https://www.sec.gov/Archives/edgar/data/2044255/000121390026043573/ea0285064-20f_antalpha.htm |
| Aixtron | Xetra:AIXA.DE | unknown (-) | mocvd-reactors | keep | G10-AsP planetary MOCVD reactors for InP/GaAs laser and photodetector epitaxy | https://live.deutsche-boerse.com/news/AIXTRON-receives-multiple-orders-for-G10-AsP-MOCVD-Systems-from-Lumentum-to-support-expansion-of-High-Speed-Optical-Solutions-for-AI-Networks-12201f09-f0ac-4b41-b535-8991bbb0f139 |
| Veeco Instruments | Nasdaq:VECO | unknown (-) | mocvd-reactors | keep | Lumina TurboDisc As/P MOCVD, plus Spector ion-beam deposition and WaferEtch tools for InP laser fabs; also MBE | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Aehr Test Systems | Nasdaq:AEHR | unknown (-) | laser-burn-in-test | keep | FOX-XP wafer-level test and burn-in systems (WaferPak) for silicon photonics wafers with integrated lasers, plus SiC/GaN | https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm |
| Coherent | NYSE:COHR | unknown (-) | photodetectors | keep | InP photodiodes, incl. 200G PDs | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| MACOM Technology Solutions | Nasdaq:MTSI | unknown (-) | photodetectors | keep | Photodetectors (with TIAs, drivers and lasers) for single-mode, multimode and SiPh transceivers up to 1.6T | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Lumentum | Nasdaq:LITE | unknown (-) | photodetectors | keep | Photodiodes and high-speed laser transmitters (200G PD released) | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Tower Semiconductor | Nasdaq:TSEM | unknown (-) | photodetectors | keep | SiPh foundry chips that include photodiodes (Ge-on-Si) for pluggable transceivers; 1.6T platform ramping, CPO in develop | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Coherent | NYSE:COHR | unknown (-) | optical-isolators | keep | Optical isolators (passive optics) for datacom transceivers; Faraday rotator materials (in-house growth of specialty mat | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Coherent | NYSE:COHR | unknown (-) | thermoelectric-coolers | keep | Thermoelectric coolers for datacom transceivers | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Veeco Instruments (WaferEtch / WaferStorm wet processing) | Nasdaq:VECO | unknown (-) | inp-etch-tools | keep | WaferEtch and WaferStorm single-wafer wet etch, clean and lift-off systems, ordered for InP laser manufacturing | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Veeco Instruments (Spector IBD) | Nasdaq:VECO | unknown (-) | facet-coating | keep | Spector ion beam deposition systems for AR/HR laser-diode facet coatings, used for InP-based optical components | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| FormFactor | Nasdaq:FORM | unknown (-) | siph-wafer-test | keep | Wafer probers and probe cards plus optical probing (Keystone Photonics) for SiPh, CPO and NPO wafer-level and known-good | https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm |
| Lumentum Holdings Inc. | Nasdaq:LITE | unknown (-) | optical-circuit-switches | keep | Optical circuit switches (OCS) for data centers; ramping shipments and expanding manufacturing | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | optical-circuit-switches | keep | Optical circuit switches (OCS) sold into the datacenter market, alongside transceivers and CPO | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | pluggable-transceivers | keep | Datacenter optical transceivers; also expanding InP laser capacity in Sherman TX and Sweden | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Lumentum Holdings Inc. | Nasdaq:LITE | unknown (-) | pluggable-transceivers | keep | Cloud (data center) transceivers, plus laser chips and laser assemblies | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | cpo-optical-engines | keep | Co-packaged optics products sold into the datacenter market | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| POET Technologies Inc. | Nasdaq / TSXV:POET | unknown (-) | cpo-optical-engines | keep | Optical Interposer-based optical engines for 800G/1.6T pluggables and CPO/NPO/LPO formats, plus LightBar O-band and C-ba | https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm |
| ASE Technology Holding Co., Ltd. | NYSE / TWSE:ASX / 3711.TW | unknown (-) | cpo-advanced-packaging | keep | Co-packaged optics processing capability within its advanced packaging portfolio (FOCoS, 2.5D/3D) | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Fabrinet | NYSE:FN | unknown (-) | optical-module-contract-manufacturing | keep | Advanced optical packaging and precision optical manufacturing services for optical communication modules and sub-system | https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm |
| Optical Cable Corporation | Nasdaq:OCC | unknown (-) | fiber-cabling-connectivity | keep | Fiber optic and copper data communication cabling and connectivity for enterprise, data center and harsh-environment mar | https://www.sec.gov/Archives/edgar/data/1000230/000143774925038228/occ20251031_10k.htm |
| MACOM Technology Solutions Holdings, Inc. | Nasdaq:MTSI | unknown (-) | tia-drivers | keep | TIAs, modulator drivers, lasers and photodetectors as chipsets for single-mode, multimode and silicon photonics transcei | https://www.sec.gov/Archives/edgar/data/1493594/000149359425000054/mtsi-20251003.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | sic-coated-graphite-susceptors | keep | Isostatic graphite and in-house SiC/TaC-coated graphite (PERMA KOTE brand) susceptors for semiconductor epitaxy; stated  | https://kitaishihon.com/company/5310/story |
| SGL Carbon SE | XETRA:SGL | unknown (-) | sic-coated-graphite-susceptors | keep | SIGRAFINE isostatic graphite and graphite susceptors with SiC coating for LED/MOCVD and Si/SiC epitaxy; coats parts abov | https://www.sglcarbon.com/en/markets-solutions/applications/silicon-and-sic-epitaxy/ |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | semiconductor-grade-isostatic-graphite | keep | Isotropic graphite (world's largest claimed), SiC-coated semiconductor parts | https://kitaishihon.com/company/5310/story |
| SGL Carbon SE | Xetra:SGL | unknown (-) | semiconductor-grade-isostatic-graphite | keep | Isostatic graphite (Bonn), SiC-coated semiconductor components | https://www.sglcarbon.com/en/markets-solutions/material/sigrafine-isostatic-graphite/ |
| PVA TePla AG | Xetra/Frankfurt (also Vienna):TPE | unknown (2026-11-14) | cvd-sic-coating-furnaces | keep | Graphite purification furnaces (Carbon.Pure, 2,200-2,400 C), CVD systems for SiC coating/HTCVD, high-temperature vacuum  | https://www.pvatepla.com/products-technologies/purification/graphite-purification/ |
| Koppers Holdings Inc. | NYSE:KOP | unknown (-) | graphite-calcined-coke-pitch-binder | keep | Coal tar pitch (binder and electrode pitch) and carbon materials | https://www.sec.gov/Archives/edgar/data/1315257/000131525726000012/kop-20251231.htm |
| Lumentum Holdings | Nasdaq:LITE | unknown (-) | cpo-optical-engines | keep | Ultra-high-power CW lasers and ELS for CPO, laser arrays, advanced packaging for CPO | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| Himax Technologies | Nasdaq:HIMX | unknown (-) | cpo-optical-engines | keep | Wafer-level-optics components and CPO products (with FOCI, a silicon photonics connector maker); CPO in engineering prod | https://www.sec.gov/Archives/edgar/data/1342338/000117184326005288/exh_991.htm |
| Marvell Technology | Nasdaq:MRVL | unknown (-) | cpo-optical-engines | keep | SiPh, CPO and NPO chipsets and custom CPO ASIC platform | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| ASE Technology Holding | NYSE / TWSE:ASX / 3711.TW | unknown (-) | cpo-optical-engines | keep | CPO / silicon photonics packaging (OSAT) | https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | inp-epiwafers | keep | In-house InP epi in Sherman TX and Jarfalla Sweden fabs, moving to 6-inch | https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm |
| Corning Incorporated | NYSE:GLW | unknown (-) | fiber-cabling-connectivity | keep | Optical fibre, cable, MPO/MMC connectivity with PRIZM TMT ferrule (licensed) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000253/glw-20260728xex99xq22026.htm |
| Applied Optoelectronics | NASDAQ:AAOI | unknown (-) | photodetectors | keep | Light engines combining lasers and photodiodes for own transceivers (captive, not merchant) | https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm |
| Oxford Instruments (IBD tools) | LSE:OXIG | unknown (-) | facet-coating | keep | Ion beam deposition tools alternative (equipment) | https://www.oxinst.com/learning/view/video/how-ion-beam-deposition-enables-high-power-lasers |
| AXT Inc (consolidated Chinese raw-material subsidiaries) | NASDAQ:AXTI | unknown (-) | high-purity-quartz-graphite-crucibles-indium | keep | pBN crucibles and B2O3, sold for crystal growth, MOCVD/MBE; sold to third parties as well as used in-house | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Entegris | Nasdaq:ENTG | unknown (-) | mo-cylinders-valves-purifiers | keep | Gateskeeper gas purifiers and facility-wide gas purification; SDS and VAC specialty delivery cylinders for hazardous gas | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Albemarle | NYSE:ALB | unknown (-) | mo-synthesis-alkyl-feedstock | keep | Aluminum alkyls (PCS organometallic co-catalysts incl. aluminum, magnesium, zinc alkyls, also used in electronics) | https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/alb-20251231.htm |
| Agilent Technologies | NYSE:A | unknown (-) | trace-impurity-analytics | keep | ICP-MS (7900/8900 series), GC and GC-MS systems | https://www.sec.gov/Archives/edgar/data/1090872/ |
| SCI Engineered Materials, Inc. | OTC:SCIA | unknown (-) | ito-target-makers-scrap-supply | keep | ITO sputtering targets (99% density, rotatable up to 3 m). Generates ITO offcuts and scrap, small scale. | https://www.sec.gov/Archives/edgar/data/830616/000110465926119901/scia-20260930x10q.htm |
| Ultra Clean Holdings | NASDAQ:UCTT | unknown (-) | mocvd-gas-delivery-mfc | keep | Gas delivery systems (weldments, valves, MFC integration) for OEM tools | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Ichor Holdings | NASDAQ:ICHR | unknown (-) | mocvd-gas-delivery-mfc | keep | Gas delivery systems and patented advanced flow controller | https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm |
| AXT Inc (Tongmei, Beijing Boyu pBN unit) | NASDAQ:AXTI | unknown (-) | pbn-crucibles-graphite | keep | pBN crucibles, effusion rings and B2O3, sold in open market and used in-house for InP/GaAs ingots; consolidated subsidia | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Credo Technology Group | NASDAQ:CRDO | unknown (-) | tia-drivers | keep | 50G/lane TIA, laser drivers integrated in PAM4 DSPs and optical chipsets | https://www.sec.gov/Archives/edgar/data/1807794/000162828024029629/crdo-20240427.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | vcsels | keep | GaAs VCSELs for fiber-optic datacom, made in its own fabs; supplied a 200G VCSEL used in a 1.6T SR8 chipset | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | vcsels | keep | VCSELs and VCSEL arrays on 6-inch GaAs for datacenter and communication; demonstrated 200G per lane multimode VCSEL (Mar | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| AXT Inc | Nasdaq:AXTI | unknown (-) | gaas-substrates | keep | GaAs substrates, semi-insulating and semi-conducting incl. six-inch, VGF, made by Beijing Tongmei in China | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | eml-lasers | keep_flagged | InP EMLs and side-emitting lasers from its internal fab | https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm |
| Mitsubishi Electric | TSE:6503.T | unknown (-) | eml-lasers | keep_flagged | 100G/200G EML chips at its High Frequency & Optical Device Works (Itami) and an affiliate plant | https://www.businesswire.com/news/home/20230301005514/en/ |
| Coherent Corp. | NYSE:COHR | unknown (-) | eml-lasers | keep_flagged | EMLs (plus VCSELs and CW lasers) on in-house InP, moving to 6-inch | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | eml-lasers | keep_flagged | InP lasers. Strong in CW-DFB; its EML volume is not confirmed in this pass | https://udn.com/news/story/7240/9543590 |
| Yuanjie Semiconductor Technology (源杰科技) | SSE STAR:688498.SS | unknown (-) | eml-lasers | keep_flagged | InP laser chips: 100G EML (validated), 200G EML (in customer validation), and high-power CW DFB (its main data-center pr | https://cfi.net.cn/p20261114000085.html |
| Everbright Photonics / Changguang Huaxin (长光华芯) | SSE STAR:688048.SS | unknown (-) | eml-lasers | not_checked | 200G EML chips (sampling and customer validation); also building an 8-inch SiPh line | https://cn.chinadaily.com.cn/a/202607/24/WS6a62fbada310d709c2fbf7ac.html |
| Accelink Technologies (光迅科技) | SZSE:002281.SZ | unknown (-) | eml-lasers | keep_flagged | In-house EML chips (small-batch trial production) | https://caifuhao.eastmoney.com/news/20260418123730643587940 |
| LuxNet Corporation (華星光通) | TPEx:4979.TWO | unknown (-) | eml-lasers | keep_flagged | EML laser line (volume production started Q3 2026); also back-end processing of LandMark CW lasers | https://uanalyze.com.tw/articles/9075056989 |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | cw-dfb-lasers | keep_flagged | CW DFB laser dies on its own InP substrates (vertically integrated) | https://www.trendforce.com/presscenter/news/20260603-13077.html |
| LandMark Optoelectronics (聯亞光電) | TPEx:3081.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | InP epitaxial wafers and CW DFB laser front end for SiPh/CPO light sources. Orders exceed capacity. | https://uanalyze.com.tw/articles/4407557898 |
| LuxNet Corporation (華星光通) | TPEx:4979.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | CW laser back end (chip processing, testing, burn-in) for LandMark epi | https://uanalyze.com.tw/articles/9075056989 |
| GCS Holdings (環宇-KY) | TPEx:4991.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | 70 mW CW DFB lasers (in volume production, small shipments) and 200G photodiodes; 100 mW CW in development | https://blog.fugle.tw/post/earnings-call-4991-2026-11-03 |
| Henan Shijia Photons Technology (仕佳光子) | SSE STAR:688313.SS | unknown (-) | cw-dfb-lasers | keep_flagged | 70-100 mW CW DFB laser chips (small batch to batch shipments); also AWG chips, MPO/MMC and FAU-related passives | https://finance.eastmoney.com/a/202608203847737715.html |
| MACOM Technology Solutions | NASDAQ:MTSI | unknown (-) | cw-dfb-lasers | keep_flagged | 75 mW and 100 mW CW lasers for 1.6T SiPh (qualifying); InP/GaAs fabs in North Carolina and France | https://www.benzinga.com/node/62182563 |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | Nasdaq Stockholm:SIVE.ST | unknown (-) | cw-dfb-lasers | keep_flagged | InP DFB laser arrays (CW) for CPO external light sources; high-power ELS development | https://www.semiconductor-today.com/news_items/2026/mar/sivers-onet-enablence-170326.shtml |
| TSMC | TWSE / NYSE:2330.TW | unknown (-) | siph-pics | keep_flagged | COUPE SiPh (PIC plus EIC stacking) for CPO and pluggables | https://www.trendforce.com/news/2026/07/30/news-mass-production-and-capacity-expansion-accelerate-reshaping-the-foundry-landscape-in-silicon-photonics/ |
| Intel | NASDAQ:INTC | unknown (-) | siph-pics | keep_flagged | 300mm SiPh with heterogeneously integrated InP lasers (foundry and in-house) | https://www.trendforce.com/news/2026-10-20/news-intel-claims-industrys-only-high-volume-300mm-inp-silicon-photonics-capability-as-cpo-gains-momentum/ |
| Samsung Electronics (Foundry) | KRX:005930.KS | unknown (-) | siph-pics | keep_flagged | Silicon photonics foundry service (newly launched) | https://www.design-reuse.com/news/202530301-samsung-electronics-launches-silicon-photonics-foundry-business |
| X-FAB Silicon Foundries | Euronext Paris:XFAB.PA | unknown (-) | siph-pics | keep_flagged | Open-platform silicon photonics (and SiN with Ligentec); data-center design wins including an actuator for optical circu | https://www.finanznachrichten.de/nachrichten-2026-10/69978690-x-fab-third-quarter-2026-results-004.htm |
| Suzhou TFC Optical Communication (天孚通信) | SZSE ChiNext:300394.SZ | unknown (-) | fiber-arrays-fau | keep_flagged | FAUs for CPO, ELS modules, 1.6T optical engines, passive couplers | https://data.eastmoney.com/report/info/AP202608201828192006.html |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | SZSE ChiNext:300620.SZ | unknown (-) | fiber-arrays-fau | keep_flagged | Fiber array units for transceivers | https://wap.stockstar.com/detail/IG2026112500035029 |
| FOCI Fiber Optic Communications (上詮) | TPEx:3363.TWO | unknown (-) | fiber-arrays-fau | keep_flagged | Silicon photonics connectors and fiber attach for CPO (partner of Himax and TSMC-ecosystem CPO) | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| Corning | NYSE:GLW | unknown (-) | fiber-arrays-fau | keep_flagged | Optical fiber and connectivity (FAU/CPO fiber-routing role per the task list; product-level FAU evidence not retrieved i | https://www.sec.gov/Archives/edgar/data/24741/000120677426000273/glw4631061-8k.htm |
| Henan Shijia Photons (仕佳光子) | SSE STAR:688313.SS | unknown (-) | fiber-arrays-fau | keep_flagged | AWG chips, MPO/MMC and FAU arrays (investor commentary); funding MPO/MMC capacity | https://caifuhao.eastmoney.com/news/20260617200701256063040 |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | inp-substrates | keep_flagged | VB-grown InP substrates (Itami), semi-insulating and n-type, including 6-inch | https://www.miningweekly.com/article/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11 |
| JX Advanced Metals | TSE:5016.T | unknown (-) | inp-substrates | keep_flagged | InP substrates (semi-insulating and n-type) | https://www.miningweekly.com/article/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11 |
| Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao | SZSE:002428.SZ | unknown (-) | inp-substrates | keep_flagged | 4-inch InP substrates (Yunnan Xinyao subsidiary) | https://finance.eastmoney.com/a/202611033920430091.html |
| IQE plc | LSE AIM:IQE.L | unknown (-) | inp-epiwafers | keep_flagged | InP epiwafers for lasers and PDs, and InP epi for SiPh hybrid integration (Cardiff, Newport) | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| LandMark Optoelectronics (聯亞光電) | TPEx:3081.TWO | unknown (-) | inp-epiwafers | keep_flagged | InP epiwafers for CW DFB lasers, PDs and laser front end | https://www.digitimes.com/news/a20260422PD243.html |
| IntelliEPI (英特磊) | TPEx:4971.TWO | unknown (-) | inp-epiwafers | keep_flagged | MBE-grown InP epiwafers (PD, laser, HBT) | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html |
| Sumitomo Chemical | TSE:4005.T | unknown (-) | inp-epiwafers | keep_flagged | 4-inch InP epiwafers (Ibaraki) | https://semiconductor-today.com/news_items/2026/aug/sumitomochemical-310826.shtml |
| Teck Resources Ltd (Trail Operations) | NYSE / TSX:TECK / TECK.B | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Primary refined indium, a by-product of zinc refining at Trail BC, sold into the US. Purity is not stated; not shown to  | https://www.sec.gov/Archives/edgar/data/886986/000088698626000004/teck-20251231xexx991aif.htm |
| GlobalWafers | TPEx:6488.TWO | unknown (-) | photonics-soi-wafers | keep_flagged | Silicon wafers (SOI capability). Photonics-SOI qualification unverified. | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Fujian Castech Crystals (福晶科技) | SZSE:002222.SZ | unknown (-) | faraday-rotator-garnet | keep_flagged | Faraday rotators (about 1% of revenue) | https://finance.eastmoney.com/a/202603273687008773.html |
| Fujikura | TSE:5803.T | unknown (-) | optical-fiber-preform | keep_flagged | Optical fiber and fiber cable (incl. high-density data center cable); preform in-house (not separately verified here) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Sumitomo Electric Industries | TSE:5802.T | unknown (-) | optical-fiber-preform | keep_flagged | Optical fiber (incl. ultra-low-loss and bend-insensitive) and cable; preform in-house (not separately verified here) | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm |
| Furukawa Electric (incl. OFS) | TSE:5801.T | unknown (-) | optical-fiber-preform | keep_flagged | Optical fiber, preform and high-density data center fiber cable (OFS in the US) | https://www.sec.gov/Archives/edgar/data/1000230/000143774924038248/occ20241031c_10k.htm |
| Hengtong Optic-Electric | SSE:600487.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Zhongtian Technology (ZTT) | SSE:600522.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| FiberHome Telecommunication Technologies | SSE:600498.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Shin-Etsu Chemical | TSE:4063.T | unknown (-) | optical-fiber-preform | keep_flagged | Synthetic quartz and preform materials for optical fiber (merchant preform role not verified in this pass) | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Quartz-Glass-Fiber-Optics-43614937 |
| Riber | Euronext Growth Paris:RIB.PA | unknown (-) | mocvd-reactors | keep_flagged | MBE production systems (MBE 6000) used for InP photonic chips, a substitute for MOCVD in some structures | https://www.optionfinance.fr/info-financiere-en-continu/d/2026-07-22-riber.html |
| JEOL | TSE:6951.T | unknown (-) | grating-lithography | keep_flagged | Electron-beam lithography systems (JBX-8100FS series) used for DFB laser grating writing | https://meeting.jsap.or.jp/jsapm/wp-content/uploads/2026/02/0316_W8E-101_JEOL-1.pdf |
| Ushio | TSE:6925.T | unknown (-) | grating-lithography | keep_flagged | Interference (holographic) exposure system for DFB gratings: 266nm DPSS source, pitch-compensation optics (0.01nm fringe | https://eetimes.itmedia.co.jp/ee/articles/2508/27/news044.html |
| Chroma ATE | TWSE:2360.TW | unknown (-) | laser-burn-in-test | keep_flagged | Laser diode burn-in and lifetime test systems (58604/58605 modules with up to 256/768 SMU channels, ACC/APC modes); CPO  | https://www.chromaate.com |
| Lianxun Instruments (联讯仪器) | SSE STAR:688808.SS | unknown (-) | laser-burn-in-test | keep_flagged | Chip-on-carrier (CoC) optical-chip burn-in (aging) test systems, optical-chip KGD sorting systems, SiPh wafer test syste | https://stock.10jqka.com.cn/20260831/c679462022.shtml |
| MKS Instruments (Newport / ILX Lightwave) | Nasdaq:MKSI | unknown (-) | laser-burn-in-test | keep_flagged | Laser diode life-test/burn-in (LTS-9300) and LIV test systems (LRS-9434) | https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm |
| Mycronic (MRSI Systems) | Nasdaq Stockholm:MYCR.ST | unknown (-) | die-bonders-active-alignment | keep_flagged | MRSI high-precision die bonders for lasers, PDs and photonic components | https://iconnect007.com/article/152107/mycronic-reports-38-q3-sales-growth/152104/smt |
| RoboTechnik (ficonTEC) | SZSE ChiNext / HKEX:300757.SZ (A); H-share listed HKEX 2026-09-29 | unknown (-) | die-bonders-active-alignment | keep_flagged | ficonTEC automated active alignment/fiber-coupling, assembly and test equipment for SiPh/CPO modules (wafer-level to die | https://www.trendforce.com/presscenter/news/20261013-13267.html |
| TOYO Automation (東佑達) | public | unknown (-) | die-bonders-active-alignment | keep_flagged | Linear motion modules and CPO optical coupling alignment platforms (with Suruga Seiki) | https://finance.technews.tw/2026/09/02/metrology/ |
| GMT Global (高明鐵) | public | unknown (-) | die-bonders-active-alignment | keep_flagged | Six-axis precision stages for fiber-coupling alignment in CPO processes | https://uanalyze.com.tw/articles/8639154225 |
| Allring Tech (萬潤) | TPEx:6187.TWO | unknown (-) | die-bonders-active-alignment | keep_flagged | Silicon photonics coupling equipment (extension of its dispensing and assembly tools) | https://uanalyze.com.tw/articles/8639154225 |
| Hiwin Mikrosystem (大銀微系統) | TWSE:4576.TW | unknown (-) | die-bonders-active-alignment | keep_flagged | Precision positioning platforms for CPO/SiPh inspection equipment (a component of test/alignment tools) | https://finance.technews.tw/2026/09/02/metrology/ |
| Kulicke & Soffa | Nasdaq:KLIC | unknown (-) | die-bonders-active-alignment | keep_flagged | APTURA fluxless thermo-compression bonding for heterogeneous integration, including CPO | https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm |
| Bozhon Precision (博众精工) | SSE STAR:688097.SS | unknown (-) | die-bonders-active-alignment | keep_flagged | Optical module coupling equipment (entering) | https://gitcode.csdn.net/6a2a602b662f9a54cb7cf7f9.html |
| Colibri Technologies (科瑞技术) | SZSE:002957.SZ | unknown (-) | die-bonders-active-alignment | keep_flagged | Optical module coupling equipment (entering) | https://gitcode.csdn.net/6a2a602b662f9a54cb7cf7f9.html |
| Broadcom | Nasdaq:AVGO | unknown (-) | photodetectors | keep_flagged | 200G InP PDs (captive and merchant) | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Mitsubishi Electric | TSE:6503.T | unknown (-) | photodetectors | keep_flagged | 200Gbps PIN-PD for 800G/1.6T | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| WIN Semiconductors (穩懋) | TPEx:3105.TWO | unknown (-) | photodetectors | keep_flagged | 200G PD chips (InP/compound foundry and products) | https://technews.tw/2026/04/02/win-semiconductors-2026-1-6t-pd-products/ |
| GCS Holdings (環宇-KY) | TPEx:4991.TWO | unknown (-) | photodetectors | keep_flagged | InP PIN PDs (100G shipping, 200G entering volume) and CW lasers | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| IntelliEPI (英特磊) | TPEx:4971.TWO | unknown (-) | photodetectors | keep_flagged | MBE epiwafers for InP PIN PDs (200G) | https://www.digitimes.com/news/a20260319PD206/nvidia-optical-communications-cpo-intelliepi.html |
| Visual Photonics Epitaxy (全新) | TWSE:2455.TW | unknown (-) | photodetectors | keep_flagged | Compound-semiconductor epiwafers incl. PD epi (upgrading to 200G) | https://technews.tw/?p=1557398 |
| Lante Optics (蓝特光学) | SSE STAR:688127.SS | unknown (-) | micro-optics-lenses | keep_flagged | Glass-molded aspheric lenses and lens arrays for optical modules | https://hao.cnyes.com/post/265312 |
| Union Optech (宇瞳光学) | SZSE ChiNext:300790.SZ | unknown (-) | micro-optics-lenses | keep_flagged | Glass-molded aspheric lenses for 800G modules (sampling) | https://hao.cnyes.com/post/265312 |
| Himax Technologies | Nasdaq:HIMX | unknown (-) | micro-optics-lenses | keep_flagged | Wafer-level optics (WLO) micro-lens arrays for CPO connectors; in-house active alignment of tiny optics | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| LightPath Technologies | Nasdaq:LPTH | unknown (-) | micro-optics-lenses | keep_flagged | Precision molded glass aspheric optics; fiber collimators now a very small part of activity | https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm |
| Ferrotec Holdings | TSE:6890.T | unknown (-) | thermoelectric-coolers | keep_flagged | Micro thermoelectric modules for optical transceivers (1.6T) | https://www.ferrotec.co.jp |
| Lumentum | Nasdaq:LITE | unknown (-) | ocs-mems-mirror-arrays | keep_flagged | In-house 2D MEMS tilting-mirror arrays and optics for its OCS (an NxN switch needs 2N mirrors) | https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm |
| AXT Inc (via China subsidiaries Nanjing JinMei Gallium, ChaoYang JinMei Gallium, MaAnShan JinMei Gallium, ChaoYang ShuoMei High Purity Semiconductor Materials) | Nasdaq:AXTI | unknown (-) | high-purity-gallium | not_checked | Raw gallium (4N) and high-purity gallium (6N and 7N), sold on the open market. Also arsenic, germanium, GeO2, pBN crucib | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| 5N Plus | TSX:VNP | unknown (-) | high-purity-gallium | keep_flagged | Refined high-purity gallium. Ramaco names Canada (5N Plus) as a principal producer; the exact grade (6N/7N) is not state | https://www.kitco.com/news/off-the-wire/2026-09-18/niche-metals-test-wests-resilience-chinese-export-curbs |
| Rio Tinto with Indium Corporation (Quebec gallium pilot) | NYSE/LSE/ASX:RIO | unknown (-) | high-purity-gallium | not_checked | Pilot gallium recovery from alumina in Quebec, with Indium Corp refining | https://www.kitco.com/news/off-the-wire/2026-09-18/niche-metals-test-wests-resilience-chinese-export-curbs |
| DOWA Holdings (DOWA Electronics Materials) | TSE:5714 | unknown (-) | high-purity-gallium | keep_flagged | High-purity gallium refining and recycling (prior knowledge; Japan is named as a refined producer country) | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Sumitomo Chemical | TSE:4005 | unknown (-) | high-purity-gallium | keep_flagged | High-purity gallium refining and recycling for GaAs/GaN (prior knowledge, unverified this run) | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | mocvd-precursors | keep_flagged | MO sources (TMIn, TMGa, TEGa, TMAl), plus electronic specialty gases and photoresists | https://szse.io/releases/300346-jiangsu-nata-opto-electronic-material-co-ltd/1225087490-notice-of-disclosure-for-the-2025-annual-report |
| JX Advanced Metals | TSE:5016 | unknown (-) | mocvd-precursors | keep_flagged | Trimethylindium and triethylindium, plus InP substrates and indium | https://www.trendforce.com/news/2026/06/16/news-jx-advanced-metals-to-invest-jpy-120b-through-fy2030-expand-inp-capacity-up-to-10x-as-cpo-demand-accelerates/ |
| Merck KGaA / EMD Electronics | XETRA:MRK | unknown (-) | mocvd-precursors | keep_flagged | Metalorganic precursors (TMGa, TEGa) for MOCVD, named as a principal western precursor producer | https://www.marketresearch.com/Bosson-Research-v4252/Global-High-Purity-Metalorganic-Precursors-40703014 |
| Air Liquide | Euronext Paris:AI | unknown (-) | mocvd-precursors | keep_flagged | Gallium precursors (TMGa/TEGa), per the Ramaco TRS | https://www.giiresearch.com/report/ires1950278-trimethylindium-market-by-production-process-form.html |
| Entegris | Nasdaq:ENTG | unknown (-) | mocvd-precursors | keep_flagged | Organometallic and inorganic deposition precursors. Its own 10-K lists Mo, W, Ti, Hf, Zr and Al films; III-V (Ga/In) MO  | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Albemarle | NYSE:ALB | unknown (-) | mocvd-precursors | keep_flagged | Aluminum, magnesium and zinc alkyls 'used in ... electronics' (possible TMAl/DEZn feedstock). MOCVD/electronic grade is  | https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/alb-20251231.htm |
| AXT Inc (Beijing BoYu Semiconductor Vessel Craftwork Technology, consolidated) | Nasdaq:AXTI | unknown (-) | pbn-crucibles | not_checked | pBN crucibles for single-crystal ingot growth (VGF InP/GaAs/Ge), pBN effusion parts for MBE/MOCVD/OLED, quartz tubing an | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | TSE:4063 | unknown (-) | pbn-crucibles | keep_flagged | PBN crucibles, boats and parts made by high-temperature CVD | https://www.microsi.com/?p=178 |
| Denka | TSE:4061 | unknown (-) | pbn-crucibles | keep_flagged | pBN products (task seed marks unverified) | https://www.microsi.com/?p=178 |
| Umicore | Euronext Brussels:UMI | unknown (-) | germanium-tetrachloride | keep_flagged | Germanium refining from imported concentrates (Belgium). The Ramaco TRS says an Oklahoma facility makes GeCl4 for US fib | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf |
| Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) | SZSE:002428 | unknown (-) | germanium-tetrachloride | keep_flagged | Germanium products. Ramaco names it a major Chinese producer. Its fiber-grade GeCl4 line is from prior knowledge and unv | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf |
| Ramaco Resources (Brook Mine, prospective) | Nasdaq:METC | unknown (-) | germanium-tetrachloride | not_checked | Planned germanium oxide (and gallium and rare-earth oxides) from coal-hosted critical minerals; not producing | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| PVA TePla | XETRA:TPE | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Kronos VGF crystal-growth systems for InP and GaAs single crystals; 4-6 inch crucibles; up to 40 bar | https://www.pvatepla.com/products-technologies/crystal-growth/vertical-gradient-freeze/ |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Vertical Bridgman crystal growth furnaces (task seed marks it sourced; URL not provided) | https://www.huxiu.com/article/4883468.html |
| AXT Inc / Beijing Tongmei Xtal (in-house) | Nasdaq:AXTI | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Proprietary VGF growth of InP, GaAs and Ge ingots on captive furnaces, including 6-inch InP capacity; not sold externall | https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm |
| Sumitomo Electric Industries (in-house) | TSE:5802 | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Captive VB/VGF growth for InP and GaAs substrates (task seed marks unverified) | https://www.huxiu.com/article/4883468.html |
| Samco Inc | TSE Prime:6387 | unknown (-) | inp-etch-tools | keep_flagged | ICP/RIE plasma etch (and deposition) systems for compound semiconductors, including InP laser and PD structures | https://financialfilings.com/companies/samco-inc/ |
| Oxford Instruments (Plasma Technology) | LSE:OXIG | unknown (-) | inp-etch-tools | keep_flagged | Front-end plasma etch and deposition solutions for InP lasers and photodiodes | https://financialfilings.com/companies/samco-inc/ |
| Oxford Instruments (IonFab IBD) | LSE:OXIG | unknown (-) | facet-coating | keep_flagged | Ion beam deposition and etch tools; use for facet coating is unverified this run | https://www.oxinst.com/learning/view/article/front-end-plasma-solutions-for-inp-based-lasers-and-photodiodes |
| Optorun | TSE:6235 | unknown (-) | facet-coating | keep_flagged | Optical thin-film (IAD e-beam and sputter) coaters; laser facet use is unverified | https://www.sec.gov/Archives/edgar/data/1001902/ |
| Teradyne (Quantifi Photonics) | Nasdaq:TER | unknown (-) | siph-wafer-test | keep_flagged | Photonic integrated circuit (PIC) test solutions and silicon photonics test within its Product Test segment | https://www.sec.gov/Archives/edgar/data/97210/000119312526441091/ter-20260927.htm |
| Chroma ATE | TWSE:2360 | unknown (-) | siph-wafer-test | keep_flagged | CPO and silicon photonics test equipment (investing in CPO test) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| Advantest | TSE:6857 | unknown (-) | siph-wafer-test | keep_flagged | ATE and test cells for SiPh/CPO (task seed marks it sourced; detail not re-verified) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| MPI Corporation | TPEx:6223 | unknown (-) | siph-wafer-test | keep_flagged | Probe cards and probe systems, including photonics probing (task seed marks unverified) | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| Amkor Technology, Inc. | Nasdaq:AMKR | unknown (-) | cpo-advanced-packaging | keep_flagged | Silicon photonics and CPO packaging solutions in co-development with customers | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| Marvell Technology, Inc. | Nasdaq:MRVL | unknown (-) | tia-drivers | keep_flagged | Laser drivers, TIAs and LPO chipsets, alongside PAM4 DSPs, silicon photonics and CPO | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| PVA TePla AG (Kronos VGF; InP synthesis systems) | XETRA (Germany):TPE | unknown (-) | vgf-crystal-growth-furnaces | keep_flagged | Merchant VGF crystal growth systems for GaAs and InP (standard up to ~10 bar; InP special version up to 40 bar) and InP  | https://www.pvatepla.com/products-technologies/crystal-growth/vertical-gradient-freeze/ |
| CVD Equipment Corp | Nasdaq:CVV | unknown (-) | mocvd-reactors | keep_flagged | ET-3000 MOCVD for compound semiconductor R&D; not a production InP supplier | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Jiangsu Nata Opto-electronic Material (Nata, subsidiary Feiyuan Gas runs phosphine) | SZSE ChiNext:300346.SZ | unknown (-) | mocvd-precursors | not_checked | TMIn (5 t/yr nameplate, ~2 t/yr high-purity), other MO sources (TMGa, TMAl etc.), 7N phosphine and arsenic hydride via F | https://wap.stockstar.com/detail/RB2026072500006368 |
| Nippon Chemical Industrial | TSE:4092 | unknown (-) | mocvd-precursors | keep_flagged | High-purity red phosphorus (feed for InP polycrystal and phosphine/dopant uses); not phosphine itself | https://monoist.itmedia.co.jp/mn/spv/2608/13/news031.html |
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | public | unknown (-) | mocvd-precursors | keep_flagged | Electronic-grade phosphine and arsine and some MO sources (Air Liquide named as a leading TMIn competitor in a market re | https://www.giiresearch.com/report/ires1950278-trimethylindium-market-by-production-process-form.html |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | pbn-crucibles | keep_flagged | PBN products listed among major manufacturers in a vendor report; engine context lists Shin-Etsu MicroSi. Not confirmed  | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Pyrolytic-Boron-Nitride-PBN-39441414 |
| Morgan Advanced Materials | LSE:MGAM | unknown (-) | pbn-crucibles | keep_flagged | Listed among major PBN producers in a vendor report. Unverified. | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Pyrolytic-Boron-Nitride-PBN-39441414 |
| Kennametal (Sintec Ceramics, PBN components) | NYSE:KMT | unknown (-) | pbn-crucibles | keep_flagged | Kennametal's site has a PBN components page under its Sintec Ceramics boron nitride and ceramic components line. | https://kennametal.com/co/en/products/sintec-ceramics/boron-nitride-and-ceramic-components/pbn.html |
| Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) | SZSE:002428 | unknown (2026-11-10) | inp-polycrystal-synthesis | keep_flagged | Germanium and InP substrates; reportedly integrated into InP raw material supply and says it has contracted 2027 InP raw | https://m.cls.cn/detail/2530539 |
| AXT Inc (Tongmei and raw-material affiliates) | NASDAQ:AXTI | unknown (-) | inp-polycrystal-synthesis | keep_flagged | Captive InP polycrystal and raw materials; sells 7N gallium, pBN crucibles, B2O3 via subsidiaries; holds equity in priva | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| PVA TePla AG (synthesis and VGF systems) | XETRA:TPE | unknown (-) | inp-polycrystal-synthesis | keep_flagged | Kronos VGF InP crystal growth systems (4 and 6 inch); InP synthesis systems per engine context, not independently confir | https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Ultra-high-purity isostatic graphite and SiC/TaC-coated semiconductor components (claim from secondary sources) | https://issuu.com/adityasable/docs/sic_susceptor_market |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Isostatic extruded graphite and high-purity graphite tooling for semiconductor, compound semiconductor and PV; coated pa | https://us.mersen.com/en/products/isostatic-extruded-graphite |
| Entegris (Poco Graphite) | NASDAQ:ENTG | unknown (-) | sic-coated-graphite-susceptors | keep_flagged | Poco graphite and SiC-coated graphite components for semiconductor (unverified in this run) | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Korea Zinc Co., Ltd. | KRX:010130 | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Refined indium recovered at Onsan (Ulsan) from its zinc circuit. Press says 97 t in 2025. Index Mundi lists capacity of  | https://www.etoday.co.kr/news/view/2566351 |
| Young Poong Corp. (Seokpo smelter) | KRX:000670 | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Indium from zinc smelting at Seokpo. Index Mundi table gives 110 t capacity (undated); market cap not found. | https://www.indexmundi.com/en/commodities/minerals/indium/indium_t2.html |
| DOWA Holdings (Dowa Metals & Mining) | TSE:5714 | unknown (-) | indium-and-inp-polycrystal | not_checked | Listed in the chain map as a high-purity indium maker, but I found no document that confirms indium production or capaci | https://ycharts.com/companies/DWMNF/market_cap |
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
| CVD Equipment Corporation | Nasdaq:CVV | unknown (-) | custom-high-temp-vacuum-furnace-builders | keep_flagged | CVD, CVI and PVT systems (custom). Filing states CVI systems for CMC jet-engine parts. No pBN mention found. | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| PVA TePla AG | XETRA:TPE | unknown (-) | custom-high-temp-vacuum-furnace-builders | keep_flagged | Vacuum and crystal-growth furnaces (VGF, InP synthesis); pBN CVD furnaces unverified | https://www.pvatepla.com |
| SECO/WARWICK S.A. | GPW Warsaw:SWG | unknown (-) | custom-high-temp-vacuum-furnace-builders | keep_flagged | Vacuum furnaces; CVD not verified | https://www.secowarwick.com |
| GrafTech International | NYSE:EAF | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Needle coke (petroleum, captive Seadrift) mainly for its own electrodes; not isotropic filler | https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm |
| Phillips 66 | NYSE:PSX | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Petroleum needle coke and specialty cokes | https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm |
| Himadri Speciality Chemical | NSE:HSCL | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Coal tar pitch and carbon black feedstock (India) | https://www.himadri.com |
| Mitsubishi Chemical Group | TSE:4188 | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Coal tar derivatives, needle coke and pitch (Japan) | https://www.mitsubishichem.com |
| ENEOS Holdings | TSE:5020 | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Petroleum needle/specialty coke | https://www.hd.eneos.co.jp |
| POSCO Future M | KRX:003670 | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Needle coke and pitch (Pohang) | https://www.poscofuturem.com |
| China Steel Chemical Corp | TWSE:1723 | unknown (-) | graphite-calcined-coke-pitch-binder | keep_flagged | Coal tar pitch and carbon materials (Taiwan) | https://www.cscc.com.tw |
| SECO/WARWICK | WSE:SWG | unknown (-) | graphite-purification-furnaces | keep_flagged | Vacuum furnaces; listed on directindustry as graphitization furnace | https://www.directindustry.com/prod/seco-warwick/product-16223-2659007.html |
| ULVAC, Inc. | TSE:6728 | unknown (-) | indium-purification-equipment | keep_flagged | General vacuum furnaces and vacuum melting/distillation systems; not confirmed for indium purification | https://www.indium.com/corporate/media-center/news/high-purity-indium-at-svc/ |
| PVA TePla AG | XETRA:TPE | unknown (-) | indium-purification-equipment | keep_flagged | Crystal-growing and high-temperature vacuum furnaces; zone-melting units for silicon; indium use not confirmed | https://www.pvatepla.com |
| NVIDIA | Nasdaq:NVDA | unknown (-) | cpo-optical-engines | keep_flagged | Designs Quantum-X and Spectrum-X Photonics CPO switches; engines made with TSMC COUPE | https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm |
| Broadcom | Nasdaq:AVGO | unknown (-) | cpo-optical-engines | keep_flagged | Bailly/Davisson CPO switch with in-house SiPh engines | https://newsletter.semianalysis.com/p/co-packaged-optics-cpo-book-scaling |
| TSMC (COUPE) | TWSE / NYSE:2330.TW / TSM | unknown (-) | cpo-optical-engines | keep_flagged | SiPh PIC fab and COUPE EIC-on-PIC stacking for Nvidia engines | https://newsletter.semianalysis.com/i/178153689/tsmc-coupe-is-emerging-as-the-integration-option-of-choice |
| Suzhou TFC Optical Communication (T&S) | SZSE ChiNext:300394.SZ | unknown (-) | cpo-optical-engines | keep_flagged | FAU and ELS external laser source for CPO; CPO products in delivery | https://uanalyze.com.tw/articles/8331255940 |
| Celestica | NYSE/TSX:CLS | unknown (-) | cpo-optical-engines | keep_flagged | Designs and builds CPO Ethernet switch systems (hyperscaler program award) | https://www.sec.gov/Archives/edgar/data/1030894/000103089426000030/cls-20260331prcondensedfs.htm |
| Tower Semiconductor | Nasdaq/TASE:TSEM | unknown (-) | cpo-optical-engines | keep_flagged | SiPh PIC foundry for engines; CPO platform prototyping | https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm |
| Amkor Technology | Nasdaq:AMKR | unknown (-) | cpo-optical-engines | not_checked | SiPh and CPO wafer-level packaging | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| GlobalFoundries | Nasdaq:GFS | unknown (-) | cpo-optical-engines | keep_flagged | SiPh and SiGe capacity for CPO/NPO (Marvell agreement) | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm |
| UMC | NYSE / TWSE:UMC / 2303.TW | unknown (-) | cpo-optical-engines | keep_flagged | SiPh foundry (imec iSiPP300 licence, CPO-compatible); not yet volume | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Furukawa Electric | TSE:5801.T | unknown (-) | cpo-optical-engines | not_checked | ELS / laser source; reported sample shipments | https://uanalyze.com.tw/articles/8331255940 |
| Sumitomo Electric | TSE:5802.T | unknown (-) | cpo-optical-engines | keep_flagged | High-power CW lasers (one of top-3 laser suppliers per Fact.MR via SemiEngineering); CPO ELS supply not verified | https://semiengineering.com/lasers-are-the-heartbeat-of-the-optical-ai-data-center/ |
| Shenzhen Mingpu Magnetoelectric (铭普光磁) | SZSE:002902.SZ | unknown (-) | cpo-optical-engines | keep_flagged | ELS samples delivered | https://uanalyze.com.tw/articles/8331255940 |
| Eoptolink (Zhongji-class transceiver maker) | SZSE:300502.SZ | unknown (-) | optical-circuit-switches | keep_flagged | NX200 and NX300 OCS products shown at OFC 2026; OCP OCS project member | https://www.yolegroup.com/industry-news/eoptolink-demos-its-nx200-and-nx300-series-optical-circuit-switching-ocs-solution-at-ofc-2026/ |
| Accelink Technologies | SZSE:002281.SZ | unknown (-) | optical-circuit-switches | not_checked | 320x320 OCS shown at OFC 2026 (per market report) | https://www.opencompute.org/documents/ocp-ocs-white-paper-april-2026-final-pdf |
| LandMark Optoelectronics (LuxNet) | TPEx:3081.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | CW-DFB laser chips and InP epiwafers | https://technews.tw/2026/06/03/ai-data-center-expansion-drives-eml-cw-dfb-ld-monthly-capacity-to-50-7m-by-2026/ |
| Yuanjie Semiconductor | SSE STAR:688498.SS | unknown (-) | cw-dfb-lasers | keep_flagged | CW DFB laser chips (map record, source not re-opened) | https://pdf.dfcfw.com/pdf/H3_AP202604221821439407_1.pdf |
| GCS Holdings | TPEx:4991.TWO | unknown (-) | cw-dfb-lasers | keep_flagged | InP/GaAs foundry; CW DFB per map record | https://technews.tw/2026/06/03/ai-data-center-expansion-drives-eml-cw-dfb-ld-monthly-capacity-to-50-7m-by-2026/ |
| Mitsubishi Electric | TSE:6503.T | unknown (-) | cw-dfb-lasers | keep_flagged | EML leader; CW unverified | https://technews.tw/2026/06/03/ai-data-center-expansion-drives-eml-cw-dfb-ld-monthly-capacity-to-50-7m-by-2026/ |
| Everbright Photonics (Changguang Huaxin) | SSE STAR:688048.SS | unknown (-) | cw-dfb-lasers | keep_flagged | High-power laser chips; CW DFB involvement unverified (hypothesis) | https://pdf.dfcfw.com/pdf/H3_AP202604221821439407_1.pdf |
| Henan Shijia Photons (Sourcephotonics) | SSE STAR:688313.SS | unknown (-) | cw-dfb-lasers | keep_flagged | DFB/CW laser chips (hypothesis, own knowledge; not verified) | https://pdf.dfcfw.com/pdf/H3_AP202604221821439407_1.pdf |
| Accelink Technologies | SZSE:002281.SZ | unknown (-) | cw-dfb-lasers | keep_flagged | Optical chips incl. lasers; CW unverified | https://pdf.dfcfw.com/pdf/H3_AP202604221821439407_1.pdf |
| Sumitomo Electric Industries (Sumitomo Electric Device Innovations) | TSE:5802 | unknown (-) | eml-lasers | keep_flagged | EML chips and TOSA | https://www.trendforce.com/presscenter/news/20251208-12823.html |
| Furukawa Electric | TSE:5801 | unknown (-) | eml-lasers | keep_flagged | Historic 10G/25G EML and DFB lasers; 200G status unknown | https://www.trendforce.com/presscenter/news/20251208-12823.html |
| Browave (波若威) | TPEx/TWSE (not confirmed):3163 | unknown (-) | fiber-arrays-fau | keep_flagged | FAU and fiber shuffle box lines for CPO; reported on Nvidia Vera Rubin platform | https://money.udn.com/money/amp/story/5607/9465556 |
| Fujikura (5803.T) | TSE:5803 | unknown (-) | fiber-arrays-fau | keep_flagged | Fiber connectivity, CPO-related development per blog; FAU not confirmed | https://www.tousaiblog.org/koudenyuugou-kanren |
| Furukawa Electric (5801.T) | TSE:5801 | unknown (-) | fiber-arrays-fau | keep_flagged | Compact 12-core CPO connector (per blog); FAU not confirmed | https://www.tousaiblog.org/koudenyuugou-kanren |
| MaxLinear, Inc. | NASDAQ:MXL | unknown (-) | optical-dsps | keep_flagged | Keystone PAM4 DSP (800G/1.6T class); Rushmore 1.6T-capable optical products in development | https://www.sec.gov/Archives/edgar/data/1288469/000128846926000060/a09302026exhibit991.htm |
| MACOM Technology Solutions | NASDAQ:MTSI | unknown (-) | optical-dsps | keep_flagged | Named competitor of Marvell; 100G/lane driver/TIA and PHY chips; optical DSP not confirmed | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| MediaTek Inc. | TWSE:2454 | unknown (-) | optical-dsps | keep_flagged | Named competitor in Marvell 10-K; optical DSP product not confirmed | https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm |
| Semtech Corporation | NYSE/NASDAQ:SMTC | unknown (-) | optical-dsps | keep_flagged | 100G/lane driver/TIA chips per Chinese press (one of three producers with Marvell and MACOM); not a confirmed 200G DSP m | https://news.cnyes.com/news/id/6614058 |
| Innolight (中际旭创) and Eoptolink (新易盛) | SZSE:300308.SZ / 300502.SZ | unknown (-) | optical-dsps | keep_flagged | Module makers (buyers of DSPs), not DSP makers; listed to avoid misclassification. Any in-house DSP is unverified. | https://finance.eastmoney.com/news/1354,202609123872755458.html |
| TSMC (COUPE / SiPh) | TWSE / NYSE:2330 / TSM | unknown (-) | siph-pics | not_checked | Silicon photonics engine die and COUPE packaging (SoIC stacking of photonic die with electronic die) for CPO | https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm |
| Credo Technology (DustPhotonics acquisition) | Nasdaq:CRDO | unknown (-) | siph-pics | keep_flagged | Designs SiPho PICs (DustPhotonics bought for $1.3B total purchase consideration); fabless, uses foundries | https://www.sec.gov/Archives/edgar/data/1807794/000162828026076473/credoq22027ex-991.htm |
| Marvell Technology / Lumentum (announced combination) | Nasdaq:MRVL / LITE | unknown (-) | siph-pics | keep_flagged | Designs SiPho PICs (Marvell via Inphi); November 2026 announced Marvell-Lumentum combination covering SiPho, InP, SiGe | https://www.sec.gov/Archives/edgar/data/1835632/000119312526442714/d81187dex992.htm |
| Coherent | NYSE:COHR | unknown (-) | siph-pics | not_checked | Designs SiPho and CPO products; large cap, one line only | https://www.sec.gov/Archives/edgar/data/820318/000119312526346860/d128030dex992.htm |
| SkyWater Technology | Nasdaq:SKYT | unknown (-) | siph-pics | keep_flagged | US specialty foundry that cited silicon photonics among advanced technologies; whether it runs volume SiPh wafers was no | https://www.sec.gov/Archives/edgar/data/1819974/ |
| SMIC (pre-development) | HKEX / SSE STAR:0981.HK / 688981.SS | unknown (-) | siph-pics | not_checked | Reportedly only R&D and small-batch SiPh tape-outs | https://eu.36kr.com/zh/p/3703814253195655 |
| Himax Technologies (wafer-level optics for CPO, with FOCI) | Nasdaq:HIMX | unknown (-) | siph-pics | keep_flagged | Wafer-level optics for CPO fibre coupling; not PICs | https://www.sec.gov/Archives/edgar/data/1342338/000117184325007062/exh_991.htm |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | faraday-rotator-garnet | not_checked | Garnet Faraday rotator materials (older reports; current status unverified) | https://www.logi-today.com/1011115 |
| LandMark Optoelectronics (LuxNet) | TPEx:3081 | unknown (-) | inp-epiwafers | keep_flagged | InP epi, largely captive for own CW DFB lasers, also merchant | map-record:inp-epiwafers |
| Visual Photonics Epitaxy (VPEC) | TWSE:2455 | unknown (-) | inp-epiwafers | keep_flagged | Merchant III-V epi (GaAs, InP) | map-record:inp-epiwafers |
| Sanan Optoelectronics | SSE:600703 | unknown (-) | inp-epiwafers | keep_flagged | In-house InP epitaxy for 6-inch InP optical chips; epi capacity toward ~6,000 wafers/month | https://finance.eastmoney.com/a/202608223850129153.html |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | inp-epiwafers | keep_flagged | Captive InP epi for EML/CW lasers | https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/ |
| Sumitomo Electric | TSE:5802 | unknown (-) | inp-epiwafers | keep_flagged | Captive InP epi for lasers and PDs | map-record:cw-dfb-lasers |
| Mitsubishi Electric | TSE:6503 | unknown (-) | inp-epiwafers | keep_flagged | Captive InP epi for EML and PIN-PD | map-record:eml-lasers |
| Yuanjie Semiconductor | SSE STAR:688498 | unknown (-) | inp-epiwafers | keep_flagged | In-house InP epi for EML/CW DFB | map-record:eml-lasers |
| Intel (300mm InP-on-Si photonics) | NASDAQ:INTC | unknown (-) | inp-epiwafers | keep_flagged | Captive III-V on 300mm SiPh | https://www.trendforce.com/news/2026/10/20/news-intel-claims-industrys-only-high-volume-300mm-inp-silicon-photonics-capability-as-cpo-gains-momentum/ |
| Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) | Shenzhen Stock Exchange:002428 | unknown (-) | inp-substrates | keep_flagged | InP substrates through subsidiary Yunnan Xinyao (Lincang Xinyuan Germanium group); 6-inch epi process developed with Jiu | https://www.huxiu.com/article/4885116.html |
| Yangtze Optical Fibre and Cable (YOFC, Changfei) | SSE / HKEX:601869.SS / 6869.HK | unknown (-) | optical-fiber-preform | keep_flagged | Preforms (PCVD, VAD, OVD) and fiber, all grades; reported about 5,600 t/yr preform capacity and 14.6% global fiber share | https://finance.eastmoney.com/a/202609113871911665.html |
| FiberHome Telecommunication Technologies (Fenghuo) | SSE:600498.SS | unknown (-) | optical-fiber-preform | keep_flagged | Preforms and fiber (Wuhan); preform project with 2-year build | https://finance.eastmoney.com/a/202609113871911665.html |
| Prysmian (incl. Draka) | Borsa Italiana:PRY | unknown (-) | optical-fiber-preform | keep_flagged | Preforms and fiber (France, Netherlands, Italy, Brazil); YOFC shareholder | https://www.trendforce.com/presscenter/news/20261019-13275.html |
| Sterlite Technologies (STL) | NSE/BSE:STLTECH | unknown (-) | optical-fiber-preform | keep_flagged | Preforms and fiber (Aurangabad) and cable | https://www.trendforce.com/presscenter/news/20261019-13275.html |
| Tongding Interconnection Information | SZSE:002491.SZ | unknown (-) | optical-fiber-preform | keep_flagged | Fiber and cable; preform integration unknown | https://finance.eastmoney.com/a/202606233778478541.html |
| IPG Photonics | Nasdaq:IPGP | unknown (-) | optical-fiber-preform | keep_flagged | Captive preforms and drawing for specialty active fiber in its own fiber lasers; not a telecom merchant | https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm |
| Soitec S.A. | Euronext Paris:SOI | unknown (-) | photonics-soi-wafers | keep_flagged | Smart Cut engineered substrates including photonics-SOI (200mm and 300mm); dominant source of photonics SOI | https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm |
| National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic | Shanghai STAR Market:688126 | unknown (-) | photonics-soi-wafers | keep_flagged | Licensed Soitec Smart Cut SOI: 200mm in production, 300mm SOI in mass-production ramp 2026; photonics SOI volume shipmen | https://news.10jqka.com.cn/20260916/c679940522.shtml |
| Shin-Etsu Chemical (Shin-Etsu Handotai) | Tokyo Stock Exchange:4063 | unknown (-) | photonics-soi-wafers | keep_flagged | SOI wafers (bonded and Smart Cut under licence historically); photonics-grade volume unconfirmed | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| SUMCO Corporation | Tokyo Stock Exchange:3436 | unknown (-) | photonics-soi-wafers | not_checked | Silicon wafers; has made SOI wafers historically, photonics SOI unconfirmed (hypothesis) | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Mycronic AB (MRSI Systems) | Nasdaq Stockholm:MYCR | unknown (-) | die-bonders-active-alignment | not_checked | MRSI high-accuracy die bonders and photonics/optoelectronics assembly platforms | https://www.knowledge-sourcing.com/report/multichannel-fiber-array-active-alignment-equipment-for-co-packaged-optics-market |
| Santec Holdings | TSE:6777 | unknown (-) | die-bonders-active-alignment | keep_flagged | Optical power meters, tunable lasers and light sources inside PICAlign alignment systems (with Aerotech, SENKO); not a s | https://www.senko.com/aerotech-santec-and-senko-unveil-advanced-active-alignment-architecture-for-high-volume-co-packaged-optics/ |
| ASMPT | HKEX:0522 | unknown (-) | die-bonders-active-alignment | not_checked | Advanced-packaging and die-attach bonders; named in the CPO alignment market report | https://www.knowledge-sourcing.com/report/multichannel-fiber-array-active-alignment-equipment-for-co-packaged-optics-market |
| Advantest | TSE:6857 | unknown (-) | grating-lithography | not_checked | Electron-beam lithography systems (EBL line, from own knowledge); main business is test equipment | https://www.advantest.com |
| Advantest | TSE:6857 | unknown (-) | laser-burn-in-test | keep_flagged | Large-cap ATE and burn-in; photonics-specific burn-in not verified | https://www.advantest.com |
| Belden Inc. | NYSE:BDC | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre and copper cable, enterprise connectivity | https://www.sec.gov/Archives/edgar/data/913142/000091314226000009/bdc-20251231.htm |
| Amphenol Corporation | NYSE:APH | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre optic interconnect (MPO assemblies) through Amphenol Fiber Optic Technology and other units; CommScope CCS acquisi | https://www.sec.gov/Archives/edgar/data/820313/000110465926013549/aph-20251231xex21d1.htm |
| Bel Fuse Inc. | Nasdaq:BELFA/BELFB | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre optic interconnect assemblies (structured cabling flagged in search); adjacent | https://www.sec.gov/Archives/edgar/data/729580/ |
| Fujikura Ltd. | TSE:5803 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre, high-count ribbon cable, MPO and fusion splicers | https://www.tomshardware.com/tech-industry/ai-data-centers-are-consuming-fiber-optic-cable-faster-than-suppliers-can-make-it |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre, ribbon cable, MT connectors | https://www.tomshardware.com/tech-industry/ai-data-centers-are-consuming-fiber-optic-cable-faster-than-suppliers-can-make-it |
| Furukawa Electric (incl. OFS) | TSE:5801 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre, rollable ribbon cable; OFS in US | https://www.tomshardware.com/tech-industry/ai-data-centers-are-consuming-fiber-optic-cable-faster-than-suppliers-can-make-it |
| Yangtze Optical Fibre and Cable (YOFC) | SSE / HKEX:601869 / 6869 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Preforms, fibre, cable | https://forklog.com/en/ai-and-war-strain-global-fiber-optic-supply-as-china-sets-terms/ |
| Hengtong Optic-Electric | SSE:600487 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Preforms, fibre, cable, MPO | https://forklog.com/en/ai-and-war-strain-global-fiber-optic-supply-as-china-sets-terms/ |
| Zhongtian Technology (ZTT) | SSE:600522 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre, cable | https://forklog.com/en/ai-and-war-strain-global-fiber-optic-supply-as-china-sets-terms/ |
| FiberHome Telecommunication Technologies | SSE:600498 | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre and cable | https://forklog.com/en/ai-and-war-strain-global-fiber-optic-supply-as-china-sets-terms/ |
| Suzhou TFC Optical Communication (Tianfu) | SZSE ChiNext:300394 | unknown (-) | fiber-cabling-connectivity | keep_flagged | MT ferrule assemblies, FAU, passive components | https://iconnect007.com/article/152032/optical-fiber-prices-surge-amid-data-centerdriven-shortages-through-2028/152029/ein |
| FOCI Fiber Optic Communications | TPEx:3363 | unknown (-) | fiber-cabling-connectivity | keep_flagged | MT ferrule assemblies, FAU | https://iconnect007.com/article/152032/optical-fiber-prices-surge-amid-data-centerdriven-shortages-through-2028/152029/ein |
| Prysmian S.p.A. | Borsa Italiana:PRY | unknown (-) | fiber-cabling-connectivity | keep_flagged | Optical fibre and high-count ribbon cable | https://www.fierce-network.com/broadband/major-fiber-vendors-strategize-huge-demand-ai-2026 |
| Hexatronic Group | Nasdaq Stockholm:HTRO | unknown (-) | fiber-cabling-connectivity | keep_flagged | Fibre cable, microduct and data center connectivity (knowledge only) | https://www.fierce-network.com/broadband/major-fiber-vendors-strategize-huge-demand-ai-2026 |
| Sterlite Technologies | NSE:STLTECH | unknown (-) | fiber-cabling-connectivity | keep_flagged | Optical fibre and cable | https://communicationstoday.co.in/global-optical-fibre-shortfall-to-hit-180m-kilometres-in-2026/ |
| Zhongji Innolight | SZSE ChiNext:300308.SZ | unknown (-) | pluggable-transceivers | keep_flagged | 800G/1.6T DSP and LPO pluggables, largest by share | https://counterpointresearch.com/en/insights/fcc-china-ban-ai-component |
| Eoptolink | SZSE ChiNext:300502.SZ | unknown (-) | pluggable-transceivers | keep_flagged | 800G/1.6T pluggables, LPO | https://www.yolegroup.com/product/report/optical-transceivers-for-datacom-and-telecom-2026/ |
| Accelink Technologies | SZSE:002281.SZ | unknown (-) | pluggable-transceivers | keep_flagged | Datacom and telecom transceivers | https://www.sec.gov/ |
| HGTech (Huagong Zhengyuan, Wuhan) | SZSE:000988.SZ | unknown (-) | pluggable-transceivers | keep_flagged | Datacom transceivers; named a top-3 Chinese supplier | https://meishijournal.com/ai-optical-transceiver-china-rise/2 |
| Kyocera | TSE:6971 | unknown (-) | laser-submounts-ceramic-packages | keep_flagged | AlN and alumina laser submounts with optional AuSn, ceramic and HTCC packages for optical devices | https://global.kyocera.com/prdct/semicon/semi/fo/submount.html |
| Niterra (NTK Ceratec) | TSE:5334 | unknown (-) | laser-submounts-ceramic-packages | keep_flagged | HTCC ceramic packages (unverified for optical use) | https://global.kyocera.com/prdct/semicon/semi/fo/submount.html |
| Maruwa | TSE:5344 | unknown (-) | laser-submounts-ceramic-packages | keep_flagged | AlN ceramic substrates and packages (unverified for laser submounts) | https://global.kyocera.com/prdct/semicon/semi/fo/submount.html |
| Sinopack (Zhongci Electronics, CETC 13th institute) | SZSE:003031 | unknown (-) | laser-submounts-ceramic-packages | keep_flagged | HTCC ceramic housings for optical devices (unverified) | https://global.kyocera.com/prdct/semicon/semi/fo/submount.html |
| Tong Hsing Electronic (同欣電子) | TPEx:6271 (from memory, unverified) | unknown (-) | laser-submounts-ceramic-packages | keep_flagged | AlN thin-film submounts with PVD AuSn; ceramic substrates | https://www.trendforce.com/news/2026/07/01/exclusive-interview-tong-hsing-optical-communications-hvdc-and-low-earth-orbit-satellite-a-glorious-start-to-the-future/ |
| Vishay Intertechnology (Specialty Thin Film) | NYSE:VSH | unknown (-) | laser-submounts-ceramic-packages | not_checked | Thin-film metallized submounts with pre-deposited AuSn | https://www.pulse.bot/hardware/news/vishay-specialty-thin-film-introduces-thin-film-metallized-submount-platform-8bce13ec-9094-4f7d-8ed1-479b46167f7b/ |
| Focuslight Technologies | SSE STAR:688167 | unknown (-) | laser-submounts-ceramic-packages | not_checked | Laser diode packaging and submounts (unverified) | https://focuslight.com/ |
| Broadcom, MACOM (buyers only) | NASDAQ:AVGO, MTSI | unknown (-) | laser-submounts-ceramic-packages | not_checked | Not makers; they buy ceramic packages | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm |
| Focuslight Technologies (炬光科技) | SSE STAR:688167.SS | unknown (-) | micro-optics-lenses | not_checked | Reported by one article as the only domestic mass producer of silicon lenses (wafer-level micro-optics, from its Swiss/G | https://caifuhao.eastmoney.com/news/20260510072712898791720 |
| Coherent Corp. | NYSE:COHR | unknown (-) | micro-optics-lenses | not_checked | Makes micro-optics in-house for its transceivers (not verified here) | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| Google (Alphabet) | NASDAQ:GOOGL | unknown (-) | ocs-mems-mirror-arrays | not_checked | Palomar OCS with a home-grown internal MEMS design. Captive use, not sold. | https://arxiv.org/pdf/2208.10041.pdf |
| Accelink Technologies | SZSE:002281.SZ | unknown (-) | ocs-mems-mirror-arrays | not_checked | 320x320 OCS shown at OFC 2026 per map record; switching engine technology not confirmed as MEMS. | https://www.lumentum.com/en/products/data-center/optical-circuit-switches |
| IPG Photonics | NASDAQ:IPGP | unknown (-) | optical-isolators | keep_flagged | Isolators within its optical component portfolio, mainly for fibre lasers; datacom relevance not shown | https://www.sec.gov/Archives/edgar/data/1111928/000111192824000019/ipgp-20231231.htm |
| Fujian Castech Crystals (Fuzhou Fujing) | SZSE:002222.SZ | unknown (-) | optical-isolators | keep_flagged | Crystals and magneto-optic products incl. Faraday rotators/isolator cores | https://finance.eastmoney.com/a/202603273687008773.html |
| Shin-Etsu Chemical | TSE:4063.T | unknown (-) | optical-isolators | keep_flagged | Faraday rotators and isolators (long-standing Japanese supplier per older article on map record; current status unverifi | https://www.sec.gov/ |
| Quantum Computing Inc. (LSI photonic foundry) | NASDAQ:QUBT | unknown (-) | photodetectors | keep_flagged | Chip-scale avalanche photodiodes and other photonic chips (thin-film LN foundry); small scale | https://www.sec.gov/Archives/edgar/data/1758009/000121390026022417/ea0278445-10k_quantum.htm |
| Hamamatsu Photonics | TSE:6965 | unknown (-) | photodetectors | keep_flagged | InGaAs PIN photodiodes and APDs (industrial, telecom monitor; datacom 200G unverified) | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | photodetectors | keep_flagged | InP optical devices incl. photodiodes for telecom (own knowledge, unchecked) | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| Accelink Technologies | SZSE:002281 | unknown (-) | photodetectors | keep_flagged | In-house photodetector chips for its modules (hypothesis) | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| OSI Systems (OSI Optoelectronics) | NASDAQ:OSIS | unknown (-) | photodetectors | keep_flagged | InGaAs photodiodes (telecom/industrial); datacom 200G unverified | https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics |
| Guangdong Fuxin Technology | SSE STAR:688662 | unknown (-) | thermoelectric-coolers | keep_flagged | Thermoelectric modules (unverified, from map record) | https://www.sec.gov/ |
| Umicore (Germanium Products / Optical Materials) | Euronext Brussels:UMI | unknown (-) | germanium-tetrachloride | not_checked | Germanium tetrachloride for fiber optics, from imported and recycled germanium (USGS describes a Quapaw OK producer; ide | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf |
| Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) | SSE:600961 | unknown (-) | germanium-tetrachloride | keep_flagged | Germanium metal, GeO2, GeCl4 from lead-zinc smelting residues (my knowledge, not verified) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf |
| 5N Plus | TSX:VNP | unknown (-) | germanium-tetrachloride | keep_flagged | Refined germanium, GeO2 and germanium compounds; GeCl4 possible (hypothesis) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf |
| TSMC | TWSE / NYSE:2330 / TSM | unknown (-) | cpo-advanced-packaging | keep_flagged | COUPE compact universal photonic engine (SiPh PIC + EIC stacked with SoIC-X) and COUPE on Substrate; CoWoS for ASIC inte | https://www.trendforce.com/news/2026/05/18/news-tsmc-targets-2h26-coupe-on-substrate-nvidia-could-eye-long-term-substrate-deals-amid-cpo-push/ |
| Powertech Technology Inc. (PTI) | TWSE:6239 | unknown (-) | cpo-advanced-packaging | keep_flagged | Reported expansion into CPO and FOPLP packaging; capability level unconfirmed | https://www.trendforce.com/news/2026/05/05/news-ase-powertech-kyec-capex-may-hit-nt370b-this-year-as-ai-drives-record-osat-investment/ |
| Himax Technologies (with FOCI) | NASDAQ:HIMX | unknown (-) | cpo-advanced-packaging | not_checked | Wafer-level optics (WLO) for CPO fibre-coupling with FOCI; component/connector, not full packaging | https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm |
| Intel (Foundry packaging, EMIB; silicon photonics) | NASDAQ:INTC | unknown (-) | cpo-advanced-packaging | not_checked | EMIB-class packaging and in-house silicon photonics; CPO packaging unverified in this pass | https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | facet-coating | keep_flagged | Performs facet coating in-house for its InP EML and CW lasers (hypothesis, not confirmed in filings read) | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | facet-coating | keep_flagged | In-house facet coating for its InP and GaAs lasers (inferred) | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | facet-coating | keep_flagged | In-house facet coating for its laser diodes (inferred) | https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isotropic graphite (IG series), purified grades, SiC/TaC-coated parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Fine-grain isotropic graphite | https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm |
| SGL Carbon SE | XETRA:SGL | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isostatic graphite, purified grades and coated parts | https://www.sglcarbon.com |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isostatic graphite and furnace hot-zone parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market |
| Entegris (POCO Graphite) | NASDAQ:ENTG | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Ultra-fine isotropic graphite and coated parts | https://www.entegris.com |
| Fangda Carbon New Material | SSE:600516 | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isostatic graphite (secondary line behind electrode and anode materials) | https://www.mordorintelligence.com/industry-reports/special-graphite-market |
| Dongfang Tanso (Dongfang Carbon) | BSE:832175 | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isostatic graphite | https://www.mordorintelligence.com/industry-reports/special-graphite-market |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | high-purity-graphite-mandrels | keep_flagged | Isotropic graphite (from its ceramics/carbon business) | https://www.ibiden.com |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | high-purity-quartz-graphite-crucibles-indium | keep_flagged | pBN products (per existing map record, unverified here); also quartz and silicon materials | https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm |
| Toyo Tanso | TSE:5310 | unknown (-) | high-purity-quartz-graphite-crucibles-indium | keep_flagged | Isostatic graphite for boats and crucibles (from existing map record) | https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm |
| Tokai Carbon | TSE:5301 | unknown (-) | high-purity-quartz-graphite-crucibles-indium | keep_flagged | Isostatic graphite (existing map record) | https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm |
| Naura Technology Group | SZSE:002371 | unknown (-) | inp-etch-tools | keep_flagged | Silicon and compound-semiconductor ICP etch tools; plausible supplier to Chinese InP laser makers such as Yuanjie | https://financialfilings.com/companies/samco-inc/ |
| Advanced Micro-Fabrication Equipment (AMEC) | SSE STAR:688012 | unknown (-) | inp-etch-tools | keep_flagged | ICP etch tools including compound-semiconductor/LED-class ICP; InP use unconfirmed | https://financialfilings.com/companies/samco-inc/ |
| Ultra Clean Holdings | Nasdaq:UCTT | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Gas delivery systems and gas delivery component solutions; integrator of valves into panels. | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Parker Hannifin | NYSE:PH | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Ultra-high-purity valves and fittings (Parker Veriflo, Autoclave); named by Ultra Clean as a gas delivery component comp | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Fujikin Incorporated | TSE:6405 | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Ultra-high-purity valves, fittings and gas delivery components. | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Donaldson Company | NYSE:DCI | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Industrial gas purification filtration, drying and purification products (general, not clearly semiconductor-grade). | https://www.sec.gov/Archives/edgar/data/29644/000002964426000085/dci-20260731.htm |
| Nippon Sanso Holdings (Japan Pionics) | TSE:4091 | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Point-of-use gas purifiers (Japan Pionics) and cylinders. | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| SAES Getters (SAES Pure Gas) | Borsa Italiana:SG | unknown (-) | mo-cylinders-valves-purifiers | keep_flagged | Point-of-use gas purifiers (own knowledge, unverified). | https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm |
| Lanxess (Chemtura legacy aluminium alkyls) | XETRA:LXS | unknown (-) | mo-synthesis-alkyl-feedstock | keep_flagged | Aluminium alkyls including TMA, 6N grades per market reports | https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Trimethylaluminum-TMA-Research-Competitive-41795774 |
| Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) | TSE:4183 | unknown (-) | mo-synthesis-alkyl-feedstock | keep_flagged | Aluminium alkyls via Nippon Aluminum Alkyls JV with Albemarle (stake sold by Albemarle in 2025) | https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/alb-20251231.htm |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | mo-synthesis-alkyl-feedstock | keep_flagged | Electronic-grade TMA, TMGa, TMIn and other MO sources (reportedly integrated from alkyl), TMIn about 5 t/yr | https://caifuhao.eastmoney.com/news/20260623230148911234920 |
| Merck KGaA (EMD Electronics / SAFC) | XETRA:MRK | unknown (-) | mo-synthesis-alkyl-feedstock | not_checked | High-purity MO precursors, in-house alkyl purification (unverified) | https://www.marketresearch.com/ |
| Jabil Inc. | NYSE:JBL | unknown (-) | optical-module-contract-manufacturing | keep_flagged | Large EMS; named for silicon photonics and CPO work; announced 1.6T LRO transceiver collaboration with Sivers. Volume tr | https://evertiq.com/design/2026-04-15-sivers-and-jabil-team-up-on-16t-optical-transceivers-for-ai-data-centres |
| Sanmina Corporation | Nasdaq:SANM | unknown (-) | optical-module-contract-manufacturing | keep_flagged | EMS with optical and communications manufacturing; optical transceiver volume work not confirmed. Bought AMD's ZT System | https://www.sec.gov/Archives/edgar/data/2488/000000248826000021/amd-20251227.htm |
| Celestica | NYSE/TSX:CLS | unknown (-) | optical-module-contract-manufacturing | keep_flagged | Data center EMS and networking hardware; optical module contract assembly not confirmed (hypothesis). | https://www.sec.gov/Archives/edgar/data/1030894/000103089426000011/exhibit10292025.htm |
| Applied Optoelectronics (in-house assembly, not contract) | Nasdaq:AAOI | unknown (-) | optical-module-contract-manufacturing | keep_flagged | Builds its own transceivers with own lasers; counted as the in-house substitute, not a contract maker. Target above 500k | https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm |
| Robo Technik (ficonTEC) | SZSE ChiNext / HKEX:300757.SZ | unknown (-) | siph-wafer-test | keep_flagged | WLT-D2 double-sided wafer test system via ficonTEC subsidiary | https://www.trendforce.com/insights/cpo-testing-market-opportunities |
| Keysight Technologies | NYSE:KEYS | unknown (-) | siph-wafer-test | keep_flagged | PIC wafer-test instrument solution integrated with FormFactor Velox | https://www.semi.org/en/blogs/testing-silicon-photonics-at-scale |
| Thermo Fisher Scientific | NYSE:TMO | unknown (-) | trace-impurity-analytics | keep_flagged | ICP-MS (iCAP RQ/TQ, Element sector-field), GC-MS; also promotes UHP gas analysis for semiconductors | https://www.thermofisher.com/blog/materials/?p=15178 |
| Shimadzu Corporation | TSE:7701 | unknown (-) | trace-impurity-analytics | keep_flagged | ICP-MS, GC, GC-MS | https://www.shimadzu.com |
| Bruker Corporation | NASDAQ:BRKR | unknown (-) | trace-impurity-analytics | keep_flagged | ICP-MS/ICP-OES (ex Varian), mass spectrometers | https://www.sec.gov/Archives/edgar/data/1109354/000119312526211889/brkr-20260331.htm |
| Danaher (SCIEX mass spectrometry) | NYSE:DHR | unknown (-) | trace-impurity-analytics | keep_flagged | Mass spectrometry (mostly life-science; SCIEX ICP-MS in lower share) | https://www.sec.gov/Archives/edgar/data/313616/ |
| Baker Hughes (Panametrics) | NASDAQ:BKR | unknown (-) | trace-impurity-analytics | keep_flagged | HygroTrace trace moisture analyzers | https://instrumart.com/products/22884/panametrics-hygrotrace |
| AMETEK (Model 5900UHP trace moisture analyzer) | NYSE:AME | unknown (-) | trace-impurity-analytics | keep_flagged | Model 5900UHP trace moisture analyzer; also Spectro ICP-OES | https://www.process-insights.com/wp-content/uploads/2022/06/AN_25_Trace_H2O_in_Electronic_Grade_Gases.pdf |
| Horiba Ltd | TSE:6856 | unknown (-) | trace-impurity-analytics | keep_flagged | Gas and ICP-OES analyzers (Jobin Yvon); relevance to ppb gas certification not confirmed | https://www.horiba.com |
| PVA TePla AG | XETRA:TPE | unknown (-) | high-pressure-vessels-controls | keep_flagged | Kronos VGF crystal growth systems with 40 bar high-pressure chamber and multi-zone heater control for InP/GaAs, vessel a | https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | high-pressure-vessels-controls | keep_flagged | Vertical Bridgman crystal growth furnaces (per map record, unverified) | https://www.pvatepla.com/products-technologies/crystal-growth/vertical-gradient-freeze/ |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite and purified, coated graphite parts for semiconductor and furnace hot zones | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic fine-grain graphite and SiC-coated graphite | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite and processed graphite parts | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| SGL Carbon SE | XETRA:SGL | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite and furnace insulation components | https://www.azom.com/news.aspx?newsID=23704 |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Isostatic graphite, hot zones and felt insulation; Columbia, Tennessee plant | https://www.manufacturingdive.com/news/Synthetic-graphite-manufacturer-Mersen-opens-tennessee-plant/687847/ |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Ultra-fine-grain isostatic graphite and coated parts (POCO) | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Fangda Carbon New Material Co. | SSE:600516 | unknown (-) | high-purity-graphite-hot-zones | keep_flagged | Graphite electrodes and specialty graphite; isostatic development | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 | unknown (-) | high-purity-graphite-hot-zones | not_checked | Isostatic and specialty graphite products | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Isotropic graphite blocks and machined graphite parts for semiconductor and crystal-growth furnaces, SiC-coated graphite | https://newswitch.jp/p/41808 |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Fine isotropic graphite and machined graphite parts for semiconductor and furnace use. | https://www.mynewsdesk.com/uk/companiesandmarkets-com/pressreleases/isostatic-graphite-market-represented-by-toyo-tanso-as-the-world-s-largest-manufacturer-797090 |
| SGL Carbon SE | Xetra:SGL | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Isostatic graphite (Bonn, Yangquan), graphite felt and C/C hot-zone parts, SiC-coated graphite. | https://www.mynewsdesk.com/uk/companiesandmarkets-com/pressreleases/isostatic-graphite-market-represented-by-toyo-tanso-as-the-world-s-largest-manufacturer-797090 |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Isostatic and extruded graphite, machined hot-zone parts, graphite felt and C/C insulation for high-temperature furnaces | https://www.mersen.com/en/news-and-events/mersen-inaugurates-graphite-manufacturing-capacities-usa |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | hot-zone-graphite-insulation | keep_flagged | POCO fine-grain graphite and machined/coated parts for semiconductor equipment and furnaces. | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-12312025xex211.htm |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Isotropic graphite (carbon products unit); hot-zone use unverified. | https://www.mynewsdesk.com/uk/companiesandmarkets-com/pressreleases/isostatic-graphite-market-represented-by-toyo-tanso-as-the-world-s-largest-manufacturer-797090 |
| Fangda Carbon New Material Co., Ltd. | SSE:600516 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Isostatic/special graphite and carbon materials. | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Ultrafine isostatic graphite and machined parts; 10,000 t/yr line claimed. | https://www.chyxx.com/industry/1224709.html |
| Morgan Advanced Materials plc | LSE:MGAM | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Carbon and graphite components, furnace parts and insulation (knowledge-based). | https://www.morgan-advancedmaterials.com |
| Nippon Carbon Co., Ltd. | TSE:5302 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Graphite/carbon products; hot-zone relevance unverified. | https://www.nipponcarbon.co.jp |
| Kureha Corporation | TSE:4023 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Carbon-fibre felt and rigid insulation boards for high-temperature furnaces (knowledge-based). | https://www.kureha.co.jp |
| Hunan Boyun New Materials | SZSE:002297 | unknown (-) | hot-zone-graphite-insulation | keep_flagged | Carbon-carbon thermal-field parts (heaters, crucibles, insulation) mostly for photovoltaic silicon puller furnaces; InP/ | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Mitsui Mining & Smelting | TSE:5706 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO targets; named as scrap recycler/maker in the existing map record. | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-ITO-Sputtering-Targets-Size-40550870 |
| JX Advanced Metals | TSE:5016 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO sputtering targets (JX Nippon Mining & Metals listed in market-report maker list). | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-ITO-Sputtering-Targets-Size-40550870 |
| Tosoh Corp (Tosoh SMD) | TSE:4042 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO sputtering targets. | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-ITO-Sputtering-Targets-Size-40550870 |
| Umicore | Euronext Brussels:UMI | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO sputtering targets (Thin Film Products, Balzers). | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-ITO-Sputtering-Targets-Size-40550870 |
| Corning (Samsung Corning Advanced Glass JV) | NYSE:GLW | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO targets via the Samsung Corning Advanced Glass line named in the map record. Parent link is from my knowledge. | https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231x10kexx21.htm |
| Longhua Technology Group | SZSE:300263 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO targets per map record; not verified. | https://www.marketresearch.com/APO-Research-Inc-v4273/ITO-Sputtering-Targets-Research-35764898 |
| Oulai New Materials | STAR:688530 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO targets per map record; not verified. | https://www.marketresearch.com/APO-Research-Inc-v4273/ITO-Sputtering-Targets-Research-35764898 |
| Asia Material (Rongbai/Asia Materials) | SZSE:300706 | unknown (-) | ito-target-makers-scrap-supply | keep_flagged | ITO targets per map record; not verified. | https://www.marketresearch.com/APO-Research-Inc-v4273/ITO-Sputtering-Targets-Research-35764898 |
| MKS Inc (incl. Brooks) | NASDAQ:MKSI | unknown (-) | mocvd-gas-delivery-mfc | keep_flagged | Mass flow controllers, valves, pressure controllers | https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Semiconductor-Mass-Flow-Controller-39419675 |
| Horiba (STEC) | TSE:6856 | unknown (-) | mocvd-gas-delivery-mfc | keep_flagged | Mass flow controllers; vendor report cites ~61% share | https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Semiconductor-Mass-Flow-Controller-39419675 |
| Fujikin | TSE:6405 | unknown (-) | mocvd-gas-delivery-mfc | keep_flagged | UHP valves, MFCs, gas panels | https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Semiconductor-Mass-Flow-Controller-39419675 |
| CVD Equipment Corp | NASDAQ:CVV | unknown (-) | mocvd-gas-delivery-mfc | keep_flagged | In-house chemical and gas delivery systems for own MOCVD/CVD tools | https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm |
| Aixtron SE (in-house pyrometry and reflectance option, with LayTec OEM) | Xetra:AIXA | unknown (-) | mocvd-insitu-metrology | keep_flagged | Integrates LayTec tools as an option on its reactors and may build its own temperature sensing. Not verified as an indep | https://www.azom.com/news.aspx?newsID=30696 |
| Aixtron SE (in-house showerheads and quartz parts) | XETRA:AIXA | unknown (-) | mocvd-quartzware-showerheads | keep_flagged | Proprietary showerheads (Close Coupled Showerhead) and chamber parts for its own MOCVD reactors | https://compoundsemiconductor.net/article/91639/Momentive_Extends_Manufacturing_Capacity_Of_TaC |
| Ferrotec Holdings (Ferrotec Quartz) | TSE:6890 | unknown (-) | mocvd-quartzware-showerheads | keep_flagged | Fused quartz and ceramic chamber parts for semiconductor equipment (hypothesis; MOCVD share unknown) | internal:known.txt |
| Tosoh Corp (Tosoh Quartz) | TSE:4042 | unknown (-) | mocvd-quartzware-showerheads | keep_flagged | Fused quartz glass products and ingots for semiconductor use (hypothesis) | internal:known.txt |
| Shin-Etsu Chemical (Shin-Etsu Quartz) | TSE:4063 | unknown (-) | mocvd-quartzware-showerheads | not_checked | Synthetic and fused quartz (hypothesis) | internal:known.txt |
| Jiangsu Pacific Quartz | SSE:603688 | unknown (-) | mocvd-quartzware-showerheads | not_checked | Quartz sand and fused quartz products (hypothesis re MOCVD parts) | internal:known.txt |
| Hubei Feilihua Quartz Glass | SZSE:300395 | unknown (-) | mocvd-quartzware-showerheads | not_checked | Fused quartz materials and parts (hypothesis) | internal:known.txt |
| WONIK QnC | KOSDAQ:074600 | unknown (-) | mocvd-quartzware-showerheads | not_checked | Quartz and ceramic parts for semiconductor equipment (hypothesis) | internal:known.txt |
| Ebara Corporation | Tokyo Stock Exchange:6361 | unknown (-) | mocvd-vacuum-and-abatement | keep_flagged | Dry vacuum pumps and point-of-use abatement (burn-wet, dry) sold as a matched pair | https://www.marketsandmarkets.com/ResearchInsight/abatement-equipment-companies.asp |
| ULVAC, Inc. | Tokyo Stock Exchange:6728 | unknown (-) | mocvd-vacuum-and-abatement | keep_flagged | Dry pumps, cryo pumps, vacuum systems | https://www.gminsights.com/de/industry-analysis/dry-vacuum-pumps-market |
| GST (Global Standard Technology) | KOSDAQ:083450 | unknown (-) | mocvd-vacuum-and-abatement | keep_flagged | Point-of-use abatement systems (scrubbers) and temperature controllers | https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html |
| AXT Inc (via consolidated Beijing BoYu Semiconductor Vessel Craftwork Technology) | Nasdaq:AXTI | unknown (-) | pbn-crucibles-effusion-cells | not_checked | pBN crucibles, pBN insulating parts, effusion rings; used in own ingot growth and sold on the open market | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Riber | Euronext Growth Paris:RIB | unknown (-) | pbn-crucibles-effusion-cells | keep_flagged | MBE systems and effusion cells (in-house; crucible supply source unknown) | https://patents.google.com/patent/US5827371 |
| Veeco Instruments (MBE effusion cells; Chorus unibody crucible lineage) | Nasdaq:VECO | unknown (-) | pbn-crucibles-effusion-cells | keep_flagged | MBE effusion sources and cells, which use pBN crucibles | https://patents.google.com/patent/US5827371 |
| Kennametal (Sintec Ceramics, PBN components) | NYSE:KMT | unknown (-) | pbn-crucibles-effusion-cells | keep_flagged | PBN components per map record | https://patents.google.com/patent/US5158750 |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | pbn-crucibles-effusion-cells | keep_flagged | Believed to make pBN crucibles and parts (own knowledge) | https://patents.google.com/patent/US5158750 |
| Kobe Steel (Kobelco) | TSE:5406 | unknown (-) | cip-presses-graphite-forming | keep_flagged | Cold and hot isostatic presses (CIP/HIP) for ceramics, graphite and powder metals | https://www.kobelco.co.jp |
| Nikkiso Co. | TSE:6376 | unknown (-) | cip-presses-graphite-forming | keep_flagged | Isostatic press systems (CIP/HIP) via its industrial division | https://www.nikkiso.com |
| Nippon Chemical Industrial Co., Ltd. | TSE:4092 | unknown (-) | high-purity-phosphorus-6n-7n | keep_flagged | High-purity red phosphorus (reported global leader, 6N-7N) | https://www.stcn.com/article/detail/4036370.html |
| RASA Industries | TSE:4022 (unverified from memory) | unknown (-) | high-purity-phosphorus-6n-7n | keep_flagged | High-purity red phosphorus (reported second Japanese source) | https://www.stcn.com/article/detail/4036370.html |
| Hubei Xingfa Chemicals | SSE:600141 | unknown (-) | high-purity-phosphorus-6n-7n | keep_flagged | Yellow phosphorus; reportedly developing 6N/7N red phosphorus | https://www.stcn.com/article/detail/4036370.html |
| AXT Inc (via consolidated Chinese raw-material subsidiaries, incl. Beijing BoYu Semiconductor Vessel Craftwork Technology) | Nasdaq:AXTI | unknown (-) | pbn-crucibles-b2o3 | not_checked | pBN crucibles (used in own ingot growth and sold in the open market) and boron oxide (B2O3), per 10-Q | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products) | TSE:4063 | unknown (-) | pbn-crucibles-b2o3 | keep_flagged | Hypothesis only: map record lists it as a pBN source; not verified here. | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | Isostatic graphite, machined hot-zone parts, carbon felt | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | Isostatic graphite for semiconductor use | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| SGL Carbon SE | XETRA:SGL | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | Isostatic graphite, rigid and soft felt, hot-zone parts | https://www.azom.com/news.aspx?newsID=23704 |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | Isostatic and extruded graphite, insulation felt | https://siliconsemiconductor.net/article/117135/Mersen_opens_manufacturing_facility |
| Entegris, Inc. (POCO Graphite) | NASDAQ:ENTG | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | POCO fine-grain graphite and parts | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-12312025xex211.htm |
| Fangda Carbon New Material | SSE:600516 | unknown (-) | furnace-hot-zone-graphite-insulation | keep_flagged | Isostatic graphite (per map) | https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies |
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | Nasdaq Stockholm:ATCO-A | unknown (-) | furnace-vacuum-pumps-gas-scrubbing | keep_flagged | Dry pumps, boosters and abatement for semiconductor and CVD service | https://www.sec.gov/Archives/edgar/data/933974/000162828026075072/azta-20260930.htm |
| Ebara Corporation | TSE:6361 | unknown (-) | furnace-vacuum-pumps-gas-scrubbing | keep_flagged | Dry pumps and dry abatement systems | https://www.giiresearch.com/report/qyr1873669-semiconductor-abatement-systems-global-market.html |
| ULVAC Inc | TSE:6728 | unknown (-) | furnace-vacuum-pumps-gas-scrubbing | keep_flagged | Dry and rotary vacuum pumps, vacuum systems (my knowledge) | https://www.giiresearch.com/report/qyr1873669-semiconductor-abatement-systems-global-market.html |
| GST (Global Standard Technology) | KOSDAQ:083450 | unknown (-) | furnace-vacuum-pumps-gas-scrubbing | keep_flagged | Semiconductor exhaust scrubbers (abatement) | https://www.giiresearch.com/report/qyr1873669-semiconductor-abatement-systems-global-market.html |
| Kobe Steel (Kobelco Machinery, isostatic pressing) | TSE:5406 | unknown (-) | graphite-cip-presses | keep_flagged | Isostatic presses; large CIP capability not verified in this pass | https://quintustechnologies.com/news/lingchuang |
| PVA TePla AG | Xetra:TPE | unknown (-) | high-pressure-vessels-forgings | keep_flagged | InP crystal growth (Kronos VGF, up to 40 bar special version) and synthesis furnaces including their pressure chambers;  | https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf |
| Entegris (POCO Graphite) | NASDAQ:ENTG | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isostatic graphite, machined/purified parts, SiC-coated graphite for semiconductor | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-12312025xex211.htm |
| Toyo Tanso Co., Ltd. | TSE:5310 | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isotropic (isostatic) graphite, purified and SiC-coated parts, hot-zone and crucible parts; leading world producer | https://www.toyotanso.co.jp |
| Tokai Carbon Co., Ltd. | TSE:5301 | unknown (-) | pbn-crucibles-graphite | keep_flagged | Fine/isostatic graphite and SiC-coated parts for semiconductor; also electrodes | https://www.tokaicarbon.co.jp |
| Ibiden Co., Ltd. | TSE:4062 | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isostatic graphite and SiC-coated graphite | https://www.ibiden.com |
| Mersen S.A. | Euronext Paris:MRN | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isostatic graphite, graphite hot zones, carbon felt insulation, SiC-coated graphite | https://www.mersen.com |
| SGL Carbon SE | XETRA:SGL | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isostatic graphite, SiC-coated graphite, graphite felt | https://www.sglcarbon.com |
| Fangda Carbon New Material | SSE:600516 | unknown (-) | pbn-crucibles-graphite | keep_flagged | Isostatic graphite and specialty graphite (hypothesis) | https://www.sse.com.cn |
| Shin-Etsu Chemical | TSE:4063 | unknown (-) | pbn-crucibles-graphite | keep_flagged | pBN (pyrolytic boron nitride) ware and crucibles (hypothesis from memory) | https://www.shinetsu.co.jp |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | pbn-crucibles-graphite | keep_flagged | pBN crucibles used for its own and sold InP/GaAs growth (hypothesis) | https://sumitomoelectric.com |
| Hankook Carbon | KOSPI:017960 | unknown (-) | pbn-crucibles-graphite | keep_flagged | Graphite and SiC-coated semiconductor parts, carbon felt (hypothesis) | https://www.hankookcarbon.com |
| Kennametal (Henze Boron Nitride Products) | NYSE:KMT | unknown (-) | pbn-crucibles-graphite | keep_flagged | Boron nitride (mainly hot-pressed hBN, possibly pBN); ownership of Henze unverified | https://www.kennametal.com |
| Quantum Computing Inc. (QCi) | Nasdaq:QUBT | unknown (-) | tfln-modulators | keep_flagged | TFLN photonic chips and foundry services at Arizona facility; initially quantum/sensing products, with TFLN modulators a | https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm |
| UMC / Wavetek (foundry partner) | TWSE (also NYSE:UMC ADR):2303 | unknown (-) | tfln-modulators | keep_flagged | Foundry manufacturing of HyperLight TFLN chiplets on 6-inch (Wavetek) and 8-inch (UMC) | https://www.trendforce.com/news/2026/03/12/news-umc-hyperlight-team-up-to-mass-produce-tfln-chiplets-targeting-1-6t-data-center-bandwidth/ |
| Sumitomo Osaka Cement | TSE:5232 | unknown (-) | tfln-modulators | keep_flagged | LN optical modulators (bulk/telecom; thin-film variants reported, unverified) | https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm |
| Advanced Fiber Resources (Agiltron/Agix, 光库科技) | SZSE ChiNext:300620 | unknown (-) | tfln-modulators | keep_flagged | LN modulators (bulk; thin-film development reported, unverified) | https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm |
| EMCORE Corp | Nasdaq:EMKR | unknown (-) | tfln-modulators | keep_flagged | Lithium niobate wafer fabrication and LN-based devices (bulk LN, not thin-film evidenced) | https://www.sec.gov/Archives/edgar/data/808326/000080832624000030/emkr-20240630.htm |
| Broadcom | NASDAQ:AVGO | unknown (-) | tia-drivers | keep_flagged | In-house and merchant TIAs/drivers bundled with DSPs and lasers (unverified) | https://www.sec.gov/Archives/edgar/data/1493594/000149359425000054/mtsi-20251003.htm |
| Semtech | NASDAQ:SMTC | unknown (-) | tia-drivers | keep_flagged | FiberEdge TIAs and drivers for PAM4 data-center optics (from own knowledge; SEC search for 'FiberEdge' returned nothing) | https://wallstreetcn.com/articles/3779593 |
| Analog Devices | NASDAQ:ADI | unknown (-) | tia-drivers | keep_flagged | High-speed TIAs and drivers (Maxim heritage) | https://wallstreetcn.com/articles/3779593 |
| MaxLinear | NASDAQ:MXL | unknown (-) | tia-drivers | keep_flagged | 800G PAM4 DSPs with integrated drivers and TIA companion chips (own knowledge) | https://wallstreetcn.com/articles/3779593 |
| Lumentum Holdings | NASDAQ:LITE | unknown (-) | vcsels | keep_flagged | VCSELs and VCSEL arrays, primarily for 3D sensing; datacom VCSEL is unverified. Marvell and Lumentum announced a combina | https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm |
| WIN Semiconductors | TPEx:3105 | unknown (-) | vcsels | keep_flagged | Pure-play GaAs foundry; fabricates PicoJool 200G VCSELs on 6-inch GaAs; likely others | https://semiconductor-today.com/news_items/2026/jun/picojool-160626.shtml |
| ams OSRAM | SIX:AMS | unknown (-) | vcsels | keep_flagged | VCSELs (ex Vixar, Princeton Optronics), mainly sensing; datacom unverified | https://compoundsemiconductor.net/article/125980/VCSEL_market_forecast_to_reach_228b_by_2034 |
| Sanan Optoelectronics | SSE:600703 | unknown (-) | vcsels | keep_flagged | GaAs VCSEL/RF foundry, datacom VCSEL unverified | https://eu.36kr.com/de/p/4092975777497857 |
| Furukawa Electric | TSE:5801 | unknown (-) | vcsels | keep_flagged | VCSELs (sensing and datacom) per own knowledge | https://compoundsemiconductor.net/article/125980/VCSEL_market_forecast_to_reach_228b_by_2034 |
| Tower Semiconductor | NASDAQ:TSEM | unknown (-) | vcsels | keep_flagged | Foundry mention: its own VCSEL process alongside InP lasers and silicon photonics | https://www.sec.gov/Archives/edgar/data/928876/000117891324000960/zk2431158.htm |
| Sumitomo Electric Industries | TSE:5802 | unknown (-) | gaas-substrates | keep_flagged | GaAs substrates (merchant and in-house) | https://compoundsemiconductor.net/article/126056/A_seismic_shift_in_the_supply_chain |
| Coherent Corp. | NYSE:COHR | unknown (-) | gaas-substrates | keep_flagged | GaAs substrates grown in-house (captive, for its VCSELs); not a merchant seller as far as found | https://www.sec.gov/Archives/edgar/data/820318/000082031825000024/iivi-20251216_d2.htm |
| DOWA Holdings (DOWA Electronics Materials) | TSE:5714 | unknown (-) | gaas-substrates | keep_flagged | GaAs wafers (from my knowledge, unverified) | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Entegris (SDS sub-atmospheric cylinders for arsine, phosphine, GeF4, BF3) | NASDAQ:ENTG | unknown (-) | hydride-gases | keep_flagged | Delivery systems (SDS adsorbent cylinders) that safely store and deliver arsine and phosphine; filler/delivery rather th | https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm |
| Jiangsu Nata Opto-electronic Material (Nanda Optoelectronic) | SZSE ChiNext:300346 | unknown (-) | hydride-gases | keep_flagged | Electronic phosphine and arsine; map record says ~140 t phosphine. | sectors/datacenter/chains/optical.json |
| Merck KGaA / EMD Electronics | XETRA:MRK | unknown (-) | hydride-gases | keep_flagged | Hydride gases for MOCVD (per map record, not verified by me) | sectors/datacenter/chains/optical.json |
| Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) | TSE:4091 | unknown (-) | hydride-gases | keep_flagged | Specialty and electronic gases incl. hydrides | sectors/datacenter/chains/optical.json |
| Linde plc | NASDAQ/NYSE:LIN | unknown (-) | hydride-gases | keep_flagged | Electronic specialty gases incl. hydrides (unverified) | sectors/datacenter/chains/optical.json |
| Air Liquide | Euronext Paris:AI | unknown (-) | hydride-gases | keep_flagged | Electronic specialty gases incl. hydrides (unverified) | sectors/datacenter/chains/optical.json |
| Nippon Chemical Industrial | TSE:4092 | unknown (-) | hydride-gases | keep_flagged | Phosphorus chemicals; phosphine maker per map record (unverified) | sectors/datacenter/chains/optical.json |
| TSMC (COUPE) | TWSE / NYSE:2330.TW / TSM | unknown (-) | cpo-advanced-packaging | not_checked | SiPh foundry and COUPE PIC+EIC advanced packaging | https://newsletter.semianalysis.com/i/178153689/tsmc-coupe-is-emerging-as-the-integration-option-of-choice |
| UMC | NYSE / TWSE:UMC / 2303.TW | unknown (-) | siph-pics | not_checked | Silicon photonics foundry process (licensed) | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Everbright Photonics (Changguang Huaxin) | SSE STAR:688048.SS | unknown (-) | gaas-laser-epiwafers | not_checked | High-power GaAs semiconductor laser chips | https://pdf.dfcfw.com/pdf/H3_AP202604221821439407_1.pdf |
| Korea Zinc | KRX:010130 | unknown (-) | indium-4n-crude-feed | not_checked | 4N-5N refined indium from zinc smelting, used for ITO and solder | https://www.koreazinc.co.kr/en/?p=608 |
| Young Poong Corp. (Seokpo smelter) | KRX:000670 | unknown (-) | indium-4n-crude-feed | not_checked | Crude/4N indium from zinc smelting | https://www.indexmundi.com/en/commodities/minerals/indium/indium_t2.html |
| Applied Optoelectronics (in-house) | NASDAQ:AAOI | unknown (-) | inp-laser-chips-eml | not_checked | Finished InP/GaAs lasers and transceivers using in-house epitaxy | https://www.sec.gov/Archives/edgar/data/1158114/000143774925005575/aaoi20241231_10k.htm |
| Intel (300mm InP-on-Si photonics) | NASDAQ:INTC | unknown (-) | inp-silicon-photonics-chips | not_checked | Silicon photonics PICs with bonded InP lasers | https://bits-chips.com/article/intel-pitches-300mm-silicon-photonics-with-integrated-inp-lasers/ |
| AXT Inc (Tongmei and raw-material affiliates) | NASDAQ:AXTI | unknown (-) | pbn-crucibles-b2o3 | not_checked | InP/GaAs substrates, pBN crucibles, B2O3, refined gallium | https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm |
| Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) | SZSE:002428 | unknown (-) | inp-substrates | not_checked | InP and germanium substrates; raw material purchasing | https://m.cls.cn/detail/2530539 |
| Cohu | NASDAQ:COHU | unknown (-) | burn-in-slt-handlers | not_checked | Packaged-IC test handlers, ATE and burn-in/thermal test equipment | https://www.sec.gov/Archives/edgar/data/21535/000143774925004612/cohu20241228_10k.htm |
| Innolight (中际旭创) and Eoptolink (新易盛) | SZSE:300308.SZ / 300502.SZ | unknown (-) | pluggable-transceivers | not_checked | 800G/1.6T pluggable optical transceivers | https://finance.eastmoney.com/news/1354,202609123872755458.html |

## Makers by node

### L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules (`cpo-optical-engines`)

- Content per parent: Quantum-X switch: 144 ports at 800G (115 Tb/s). Spectrum-X SN6810: 128 ports and SN6800: 512 ports at 800G. Many optical engines and FAUs per switch (exact count unknown). A CPO module may need more than 100 active-alignment steps.
- Constraint: Optical engine yield, SiPh supply and CoWoS-class advanced packaging, which competes with AI accelerators (TrendForce). Equipment and qualified component lead times are 3-4 months, and Taiwan tool suppliers are adding shifts.
- Substitution: High-density pluggables (1.6T/3.2T) and NPO. Adoption is gated by serviceability and yield.
- Qualified makers: Few: about 2 engine platforms in 2026 (Nvidia/TSMC COUPE, Broadcom), with Marvell and Celestica programs emerging.
- Concentration: High: Nvidia/TSMC and Broadcom own the system designs; lasers concentrated in Coherent, Lumentum, Sumitomo (about 68% share per Fact.MR via SemiEngineering; hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| POET Technologies Inc. | Canada | Nasdaq / TSXV:POET | unknown | keep | Design and development company with early-stage production through subsidiaries  |  |
| NVIDIA | US | Nasdaq:NVDA | unknown | keep_flagged | Platform leader (system and engine design) |  |
| Broadcom | US | Nasdaq:AVGO | unknown | keep_flagged |  |  |
| TSMC (COUPE) | Taiwan | TWSE / NYSE:2330.TW / TSM | unknown | keep_flagged |  |  |
| Lumentum Holdings | US | Nasdaq:LITE | unknown | keep |  |  |
| Suzhou TFC Optical Communication (T&S) | China | SZSE ChiNext:300394.SZ | unknown | keep_flagged |  |  |
| Himax Technologies | Taiwan | Nasdaq:HIMX | unknown | keep | Small-mid cap; CPO optics/connector supplier, share of revenue not found |  |
| Celestica | Canada | NYSE/TSX:CLS | unknown | keep_flagged | System builder; engines sourced from others |  |
| Marvell Technology | US | Nasdaq:MRVL | unknown | keep |  |  |
| Tower Semiconductor | Israel | Nasdaq/TASE:TSEM | unknown | keep_flagged |  |  |
| ASE Technology Holding | Taiwan | NYSE / TWSE:ASX / 3711.TW | unknown | keep |  |  |
| Amkor Technology | US | Nasdaq:AMKR | unknown | not_checked |  |  |
| GlobalFoundries | US | Nasdaq:GFS | unknown | keep_flagged |  |  |
| UMC | Taiwan | NYSE / TWSE:UMC / 2303.TW | unknown | keep_flagged |  |  |
| Furukawa Electric | Japan | TSE:5801.T | unknown | not_checked |  |  |
| Sumitomo Electric | Japan | TSE:5802.T | unknown | keep_flagged |  |  |
| Guangchuanglian (光创联, Everbright/HGTECH-related; owner not confirmed) |  | unknown | unknown | not_checked |  |  |
| Shenzhen Mingpu Magnetoelectric (铭普光磁) | China | SZSE:002902.SZ | unknown | keep_flagged |  |  |
| Ayar Labs / Lightmatter / Celestial AI / Ranovus / Nubis (Ciena acquired) |  | private | unknown | not_checked |  |  |

### L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) (`fiber-cabling-connectivity`)

- Content per parent: Unknown per GPU. Thousands of fibers per row; bend-insensitive fiber is used inside buildings.
- Constraint: Fiber supply short by 180M fiber-km in 2026, prices up 2.8x to >5x, shortage through 2028. New ferrule formats have few makers, and second-source agreements were only signed in Feb 2026.
- Substitution: Multicore and hollow-core fiber are emerging. Connector formats can be swapped but the fiber cannot.
- Qualified makers: TMT/MMC ferrule: 2 qualified (US Conec, Corning as licensee) plus Hakusan as reported second source; MT/MPO ferrule: several (US Conec, Hakusan, Sanwa, Senko, TFC, FOCI, Sumitomo, Fujikura)
- Concentration: Fibre: Corning plus Japanese (Fujikura, Sumitomo, Furukawa) and Chinese (YOFC, Hengtong, ZTT) makers hold most supply; TMT ferrules effectively single-source (US Conec) until 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Optical Cable Corporation | US | Nasdaq:OCC | unknown | keep | US micro-cap downstream cabler. It buys fiber, so it is exposed to the fiber sho |  |
| Corning Incorporated | US | NYSE:GLW | unknown | keep | Largest Western fibre and connectivity maker; large cap | supply/capacity agreement Meta; multi-year supply 2027-2032 Verizon |
| Belden Inc. | US | NYSE:BDC | unknown | keep_flagged | Mid cap US cable maker |  |
| Amphenol Corporation | US | NYSE:APH | unknown | keep_flagged | Large cap |  |
| Bel Fuse Inc. | US | Nasdaq:BELFA/BELFB | unknown | keep_flagged | Small cap |  |
| Fujikura Ltd. | Japan | TSE:5803 | unknown | keep_flagged | Major Japanese high-count cable maker |  |
| Sumitomo Electric Industries | Japan | TSE:5802 | unknown | keep_flagged | Major fibre and cable maker |  |
| Furukawa Electric (incl. OFS) | Japan | TSE:5801 | unknown | keep_flagged | Announced about JPY100bn expansion |  |
| Yangtze Optical Fibre and Cable (YOFC) | China | SSE / HKEX:601869 / 6869 | unknown | keep_flagged |  |  |
| Hengtong Optic-Electric | China | SSE:600487 | unknown | keep_flagged |  |  |
| Zhongtian Technology (ZTT) | China | SSE:600522 | unknown | keep_flagged |  |  |
| FiberHome Telecommunication Technologies | China | SSE:600498 | unknown | keep_flagged |  |  |
| Suzhou TFC Optical Communication (Tianfu) | China | SZSE ChiNext:300394 | unknown | keep_flagged |  |  |
| FOCI Fiber Optic Communications | Taiwan | TPEx:3363 | unknown | keep_flagged |  |  |
| Prysmian S.p.A. | Italy | Borsa Italiana:PRY | unknown | keep_flagged |  |  |
| Hexatronic Group | Sweden | Nasdaq Stockholm:HTRO | unknown | keep_flagged |  |  |
| Sterlite Technologies | India | NSE:STLTECH | unknown | keep_flagged |  |  |
| US Conec | US | private | unknown | not_checked | Dominant ferrule source |  |
| Hakusan Mfg | Japan | private | unknown | not_checked |  |  |
| Sanwa Technologies | Japan | private | unknown | not_checked |  |  |
| Senko Advanced Components | Japan/US | private | unknown | not_checked |  |  |
| Preformed Line Products | US | Nasdaq:PLPC | unknown | drop | Small cap; peripheral |  |

### L1 Optical circuit switches (OCS) (`optical-circuit-switches`)

- Content per parent: An NxN MEMS switch needs 2N mirrors (about 600 for a 300x300 R300, by calculation). Each OCS also needs OCS-optimized transceivers with extra loss budget.
- Constraint: Few qualified vendors and specialized MEMS fabrication and packaging. Lumentum reports a backlog above $400M (Feb 2026) and says it is expanding manufacturing over coming quarters.
- Substitution: Electrical packet switches with more optics. Liquid-crystal and piezo alternatives exist from few vendors.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum Holdings Inc. | US | Nasdaq:LITE | unknown | keep | Leading commercial MEMS OCS vendor; OCS revenue over $108M in the Sep 2026 quart | capacity_reservation Unnamed customer 2026-09 $100.0M (recorded as accrued A/R with an offsetting contract liability) |
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| Polatis (HUBER+SUHNER) | Switzerland | SIX:HUBN | unknown | not_checked |  |  |
| Eoptolink (Zhongji-class transceiver maker) | China | SZSE:300502.SZ | unknown | keep_flagged |  |  |
| Accelink Technologies | China | SZSE:002281.SZ | unknown | not_checked |  |  |
| Google (in-house OCS) |  | private | unknown | not_checked |  |  |
| Calient Technologies |  | private | unknown | not_checked |  |  |
| DiCon Fiberoptics |  | private | unknown | not_checked |  |  |
| UTStarcom Holdings Corp. | China | Nasdaq:UTSI | unknown | drop |  |  |

### L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) (`pluggable-transceivers`)

- Content per parent: About 4 transceivers per GPU (GB300, all 800G) and about 5 per GPU (Rubin, mixed 800G/1.6T), excluding spares (NADDOD estimate)
- Constraint: Module assembly scales in months (AOI went from [withheld] to a target of [withheld] units/month within 2026). The binding constraints are upstream: InP lasers, 3nm DSPs, Faraday rotators and InP substrates. Lumentum is reportedly sold out through 2028.
- Substitution: CPO and NPO replace switch-side pluggables from 2027-28. Copper (AEC/DAC) works only within a rack or row. LPO removes the DSP but not the lasers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Optoelectronics, Inc. | US | Nasdaq:AAOI | [withheld] | keep |  | customer_investment Amazon (affiliate) 2025-03-13 Warrant for up to 7,945,399 shares at $23.6956 |
| Coherent Corp. | US | NYSE:COHR | unknown | keep |  |  |
| Lumentum Holdings Inc. | US | Nasdaq:LITE | unknown | keep |  |  |
| Zhongji Innolight | China | SZSE ChiNext:300308.SZ | unknown | keep_flagged |  |  |
| Eoptolink | China | SZSE ChiNext:300502.SZ | unknown | keep_flagged |  |  |
| Accelink Technologies | China | SZSE:002281.SZ | unknown | keep_flagged |  |  |
| HGTech (Huagong Zhengyuan, Wuhan) | China | SZSE:000988.SZ | unknown | keep_flagged |  |  |
| Hisense Broadband | China | subsidiary | unknown | keep_flagged |  |  |
| Source Photonics |  | private | unknown | not_checked |  |  |
| Innolight (中际旭创) and Eoptolink (新易盛) | China | SZSE:300308.SZ / 300502.SZ | unknown | not_checked |  |  |
| Fabrinet | Cayman Islands (operations in Thailand) | NYSE:FN | unknown | drop |  |  |
| POET Technologies | Canada | NASDAQ/TSXV:POET | unknown | drop |  |  |

### L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) (`cw-dfb-lasers`)

- Content per parent: Estimate: 1-2 per 800G SiPh DR8 (one CW split across 4 lanes), 2-4 per 1.6T; several to 16 per CPO ELS module (estimate).
- Constraint: TrendForce: long equipment lead times plus labor-intensive die-cutting and aging (burn-in) tests, much of it outsourced; 'the CW ecosystem is approaching a capacity crunch'. Top CW-DFB vendors hold ~74% of capacity. Uses the same InP substrate and epi supply as EMLs.
- Substitution: Low: every SiPh design needs an InP or III-V laser. Quantum-dot lasers and heterogeneous InP-on-Si are in development.
- Qualified makers: About 8-10 makers ship 70-100 mW CW DFBs in volume: Broadcom, Sumitomo Electric, Coherent, LandMark (epi) with LuxNet (back end), Lumentum, AOI, Yuanjie, Furukawa, plus GCS (70 mW) and Shijia (small batch). Far fewer are qualified at 300-400 mW for CPO external laser sources: Coherent and AOI are sampling. Entrants: MACOM (75 mW production late 2027, CW market targeted for 2028), Sivers (DFB arrays), and Aeluma (quantum-dot lasers, development stage). Mitsubishi Electric is unverified for CW.
- Concentration: High. Broadcom, Sumitomo, Coherent and LandMark/LuxNet hold about 74% of CW-DFB capacity (TrendForce). Equipment lead times and burn-in labor limit expansion. Chinese suppliers are taking large orders: Yuanjie got a RMB1.744B order from 'customer B' in Nov 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Optoelectronics | US | NASDAQ:AAOI | [withheld] | keep_flagged | challenger; mostly captive, for its own transceivers | customer_investment Amazon 2025-03-13 warrant for 7,945,399 shares at $23.6956; award Texas Semiconductor Innovation Fund 2026-04-29 $20,852,518; prepayment Yun |
| Broadcom | US | NASDAQ:AVGO | unknown | keep | leader (top CW-DFB capacity) |  |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | leader |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | leader | customer_investment NVIDIA 2026-03-02 $2B equity |
| LandMark Optoelectronics (聯亞光電) | Taiwan | TPEx:3081.TWO | unknown | keep_flagged | leader in merchant CW epi (part of the 74% top group with LuxNet) | supply_agreement Large US data-center customer (unnamed) |
| LuxNet Corporation (華星光通) | Taiwan | TPEx:4979.TWO | unknown | keep_flagged | part of the top-4 CW group (with LandMark) |  |
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep | major |  |
| Yuanjie Semiconductor Technology (源杰科技) | China | SSE STAR:688498.SS | unknown | keep | leading Chinese merchant; fast-rising challenger | purchase_order Customer B (undisclosed) 2026-11-13 RMB1.744B (excl. tax) |
| GCS Holdings (環宇-KY) | Taiwan / US (Torrance, CA InP fab) | TPEx:4991.TWO | unknown | keep_flagged | niche / entrant | supply_agreement InP substrate suppliers (unnamed) |
| Henan Shijia Photons Technology (仕佳光子) | China | SSE STAR:688313.SS | unknown | keep_flagged | entrant |  |
| Furukawa Electric | Japan | TSE:5801.T | unknown | keep | challenger |  |
| MACOM Technology Solutions | US | NASDAQ:MTSI | unknown | keep_flagged | entrant; targeting the CW market in 2028 |  |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | Sweden / UK | Nasdaq Stockholm:SIVE.ST | unknown | keep_flagged | niche | mou O-Net, Enablence 2026-03-17; other SemiNex 2026-08 $3.4M program; purchase_order Ayar Labs 2023-07 $1M |
| LandMark Optoelectronics (LuxNet) | Taiwan | TPEx:3081.TWO | unknown | keep_flagged |  |  |
| Yuanjie Semiconductor | China | SSE STAR:688498.SS | unknown | keep_flagged |  |  |
| GCS Holdings | Taiwan | TPEx:4991.TWO | unknown | keep_flagged |  |  |
| Mitsubishi Electric | Japan | TSE:6503.T | unknown | keep_flagged |  |  |
| HieFo Corporation | US | private | unknown | not_checked |  |  |
| Everbright Photonics (Changguang Huaxin) | China | SSE STAR:688048.SS | unknown | keep_flagged |  |  |
| Henan Shijia Photons (Sourcephotonics) | China | SSE STAR:688313.SS | unknown | keep_flagged |  |  |
| Accelink Technologies | China | SZSE:002281.SZ | unknown | keep_flagged |  |  |

### L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane (`eml-lasers`)

- Content per parent: 4 EMLs per 800G (4x200G); 8 per 800G DR8 (8x100G) or 1.6T DR8 (8x200G). Mitsubishi: four 200G EMLs make 800G, eight make 1.6T.
- Constraint: Three vendors hold 72% of supply. Nvidia has locked capacity, pushing lead times beyond 2027. Lumentum CEO says the EML gap exceeds 30%. New InP fab lines take 2-3 years, and Lumentum's new US 6-inch fab is not in mass production until mid-2028. Each wafer needs regrowth, e-beam or DTL gratings, facet coating and burn-in.
- Substitution: Partly: SiPh modulators with CW lasers, which moves the bottleneck to CW lasers. VCSELs only for short reach. TFLN for 400G/lane later.
- Qualified makers: Unknown; handful at 200G.
- Concentration: Three vendors about 72% of supply per map record (unverified here).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep | leader; one of the top 3 with 72% combined EML share | customer_investment NVIDIA 2026-03-02 about $2B (2,876,415 Series A convertible preferred shares; $695/share per OPN); other Marvell Technology 2026-11-01; capa |
| Broadcom | US | NASDAQ:AVGO | unknown | keep_flagged | leader (top 3) |  |
| Mitsubishi Electric | Japan | TSE:6503.T | unknown | keep_flagged | leader; said to hold about 50% of data-center EMLs |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep_flagged | major supplier | customer_investment NVIDIA 2026-03-02 $2B (7,788,161 shares at $256.80) |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | top 3 in combined EML plus CW-DFB capacity (55% with Broadcom and Lumentum) |  |
| Yuanjie Semiconductor Technology (源杰科技) | China | SSE STAR:688498.SS | unknown | keep_flagged | challenger in EML; China's leading merchant InP laser-chip maker |  |
| Everbright Photonics / Changguang Huaxin (长光华芯) | China | SSE STAR:688048.SS | unknown | not_checked | entrant |  |
| Accelink Technologies (光迅科技) | China | SZSE:002281.SZ | unknown | keep_flagged | entrant / captive |  |
| LuxNet Corporation (華星光通) | Taiwan | TPEx:4979.TWO | unknown | keep_flagged | niche / entrant in EML |  |
| Sumitomo Electric Industries (Sumitomo Electric Device Innovations) | Japan | TSE:5802 | unknown | keep_flagged |  |  |
| Hisense Broadband (Hisense Visual Technology) | China | SSE:600060 | unknown | keep_flagged |  |  |
| Furukawa Electric | Japan | TSE:5801 | unknown | keep_flagged |  |  |
| Source Photonics (索尔思光电) | China / Taiwan fabs | subsidiary | unknown | drop | challenger; claimed to be the only Chinese-linked supplier of 200G EML to North  | other Dongshan Precision (Chaoyi Group HK) 2025-06 up to RMB5.935B including convertible bonds |

### L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies (`fiber-arrays-fau`)

- Content per parent: About 1 FAU per SiPh pluggable (estimate); many per CPO switch, one or more per optical engine (estimate)
- Constraint: Sub-micron coupling tolerance, customer-specific qualification, and fast-rising CPO demand. TFC said 1.6T engine output was below plan in April 2026 because of individual material shortages.
- Substitution: Low within a design. Vendors can be second-sourced over months.
- Qualified makers: unknown
- Concentration: Concentrated in Chinese listed makers (TFC, Agix) for volume; Taiwan players are entering; ferrules concentrated in a few private Japanese/US firms. Not quantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Suzhou TFC Optical Communication (天孚通信) | China (Thailand capacity) | SZSE ChiNext:300394.SZ | unknown | keep_flagged | leader in China passives and optical engines |  |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | China | SZSE ChiNext:300620.SZ | unknown | keep_flagged | main FAU supplier to Innolight (reported) |  |
| Hengdong Light (珩东光) | China | private | unknown | not_checked | gaining FAU share |  |
| FOCI Fiber Optic Communications (上詮) | Taiwan | TPEx:3363.TWO | unknown | keep_flagged | niche leader in SiPh connectors |  |
| Corning | US | NYSE:GLW | unknown | keep_flagged | major | customer_investment NVIDIA 2026-05-06 |
| Henan Shijia Photons (仕佳光子) | China | SSE STAR:688313.SS | unknown | keep_flagged | niche |  |
| Browave (波若威) | Taiwan | TPEx/TWSE (not confirmed):3163 | unknown | keep_flagged |  |  |
| Asia Optical (玉晶光 as titled in source; entity unclear) |  | unknown | unknown | not_checked |  |  |
| Fujikura (5803.T) | Japan | TSE:5803 | unknown | keep_flagged |  |  |
| Furukawa Electric (5801.T) | Japan | TSE:5801 | unknown | keep_flagged |  |  |
| US Conec | US | private | unknown | not_checked |  |  |
| Hakusan, Senko, Sanwa Technologies | Japan | private | unknown | not_checked |  |  |
| Largan Precision (大立光) | Taiwan | TWSE:3008 | unknown | drop |  |  |
| Taisol/Titanium (鈦昇 Tai Sheng, laser processing) |  | public | unknown | drop |  |  |
| Fabrinet (NYSE:FN) | Cayman/Thailand | NYSE:FN | unknown | drop |  |  |

### L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules (`laser-submounts-ceramic-packages`)

- Content per parent: Estimate: 1 submount per laser die (chip-on-submount), and 1 ceramic or metal-ceramic package per hermetic TOSA, ROSA or external laser source module
- Constraint: Unverified this run. High-power 300-400 mW CW and external laser source designs need high-thermal-conductivity submounts and hermetic packages, and HTCC ceramic package makers are few (Kyocera, Niterra/NTK, Sinopack). The only sourced fact is that Broadcom's 10-K lists ceramic packages among the materials its fiber-optic laser manufacturing relies on. Needs web or trade-press confirmation of tightness.
- Substitution: Silicon or glass submounts for lower-power dies; non-hermetic packaging for some SiPh designs
- Qualified makers: unknown
- Concentration: Unknown; hermetic ceramic packages likely concentrated in Japanese and CETC-linked makers (hypothesis); thin-film submounts fragmented.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kyocera |  | TSE:6971 | unknown | keep_flagged | leader in ceramic packages |  |
| Niterra (NTK Ceratec) |  | TSE:5334 | unknown | keep_flagged |  |  |
| Maruwa |  | TSE:5344 | unknown | keep_flagged |  |  |
| Sinopack (Zhongci Electronics, CETC 13th institute) |  | SZSE:003031 | unknown | keep_flagged |  |  |
| Tong Hsing Electronic (同欣電子) |  | TPEx:6271 (from memory, unverified) | unknown | keep_flagged |  |  |
| Vishay Intertechnology (Specialty Thin Film) |  | NYSE:VSH | unknown | not_checked |  |  |
| SemiGen |  | private | unknown | not_checked |  |  |
| Xiamen Innovacera Advanced Materials |  | private | unknown | not_checked |  |  |
| Remtec |  | private | unknown | not_checked |  |  |
| Schott |  | private | unknown | not_checked |  |  |
| Tecnisco |  | unknown | unknown | not_checked |  |  |
| Focuslight Technologies |  | SSE STAR:688167 | unknown | not_checked |  |  |
| Broadcom, MACOM (buyers only) |  | NASDAQ:AVGO, MTSI | unknown | not_checked |  |  |

### L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO (`micro-optics-lenses`)

- Content per parent: Estimate: 2-8 lens elements or arrays per module
- Constraint: Chinese press lists silicon lenses among upstream bottlenecks. One analysis says capacity is limited by cleanrooms, imported equipment and optical-grade silicon, with a gap above 40% (source unclear). New suppliers need 3-6 months of qualification to meet consistency specs.
- Substitution: Moderate: glass molded lenses vs silicon lenses vs WLO, but each change needs requalification.
- Qualified makers: unknown
- Concentration: Reported as concentrated in a handful of Chinese suppliers (Lante, Focuslight, Union Optech) per press; unverified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lante Optics (蓝特光学) | China | SSE STAR:688127.SS | unknown | keep_flagged | incumbent leader (per Chinese press) |  |
| Union Optech (宇瞳光学) | China | SZSE ChiNext:300790.SZ | unknown | keep_flagged | challenger (qualifying) |  |
| Himax Technologies | Taiwan | Nasdaq:HIMX | unknown | keep_flagged | challenger |  |
| LightPath Technologies | US | Nasdaq:LPTH | unknown | keep_flagged | niche; no evidence of datacom transceiver supply |  |
| Focuslight Technologies (炬光科技) | China | SSE STAR:688167.SS | unknown | not_checked | claimed leader in silicon lenses |  |
| Coherent Corp. | United States | NYSE:COHR | unknown | not_checked |  |  |
| Precision Optics Corp | United States | Nasdaq:POCI | unknown | drop |  |  |

### L2 OCS MEMS mirror arrays and 2D fiber collimator arrays (`ocs-mems-mirror-arrays`)

- Content per parent: 2N mirrors per NxN switch (e.g. about 600 for a 300x300); 2 collimator arrays per switch (estimate)
- Constraint: Specialized MEMS fabrication and hermetic packaging, mostly in-house at Lumentum and Google. External suppliers not identified.
- Substitution: Liquid-crystal (Coherent) or piezo (Polatis) switching engines.
- Qualified makers: Unknown; only Lumentum and Google confirmed as volume MEMS OCS builders
- Concentration: Very high: two captive or semi-captive producers, with no merchant supplier identified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Lumentum | US | Nasdaq:LITE | unknown | keep_flagged | leader (captive) |  |
| Polatis (HUBER+SUHNER) | UK/Switzerland | SIX:HUBN.SW | unknown | not_checked | niche/substitute |  |
| Google (Alphabet) | US | NASDAQ:GOOGL | unknown | not_checked | Captive |  |
| DiCon Fiberoptics | US | private | unknown | not_checked |  |  |
| Accelink Technologies | CN | SZSE:002281.SZ | unknown | not_checked |  |  |
| Omnitron Sensors | US | private | unknown | not_checked |  |  |

### L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) (`optical-dsps`)

- Content per parent: 1 per pluggable module; 0 for LPO
- Constraint: Broadcom/Marvell duopoly, TSMC 3nm capacity and yield, and about 2 years of customer qualification for new entrants. Reported 2026 gap of 3-4M units, widening to >20M in 2027.
- Substitution: LPO/LRO (no DSP or half DSP) and CPO (DSP-less engines next to the switch ASIC).
- Qualified makers: 2 confirmed at volume (Broadcom, Marvell); Credo and MaxLinear ramping
- Concentration: Broadcom plus Marvell reported at about 90% of 800G/1.6T datacom DSP share (Chinese industry post, unverified); all fabless at TSMC.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadcom | US | NASDAQ:AVGO | unknown | keep | leader |  |
| Marvell Technology | US | NASDAQ:MRVL | unknown | keep | leader | customer_investment NVIDIA 2026-03-31; customer_investment Google 2026-08-18; customer_investment Amazon 2025-12-02; other Lumentum Holdings 2026-11-01 |
| Credo Technology Group | US / Cayman | NASDAQ:CRDO | unknown | keep | challenger |  |
| MaxLinear, Inc. | US | NASDAQ:MXL | unknown | keep_flagged | Small but ramping challenger; infrastructure revenue up 210% y/y |  |
| MACOM Technology Solutions | US | NASDAQ:MTSI | unknown | keep_flagged | Adjacent (analog front end), not a confirmed DSP maker |  |
| MediaTek Inc. | Taiwan | TWSE:2454 | unknown | keep_flagged | Possible entrant (hypothesis) |  |
| Semtech Corporation | US | NYSE/NASDAQ:SMTC | unknown | keep_flagged | Adjacent, unverified |  |
| Innolight (中际旭创) and Eoptolink (新易盛) | China | SZSE:300308.SZ / 300502.SZ | unknown | keep_flagged | Customers |  |
| Montage Technology (澜起科技) | China | SSE STAR:688008 (STAR Market; HKEX listing status unverified) | unknown | drop | Unconfirmed entrant |  |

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
| IPG Photonics |  | NASDAQ:IPGP | unknown | keep_flagged |  |  |
| Fujian Castech Crystals (Fuzhou Fujing) | China | SZSE:002222.SZ | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063.T | unknown | keep_flagged |  |  |
| Henan Xinyu Guangke | China | private | unknown | not_checked |  |  |
| Cambridge Technology (剑桥科技) | China | public | unknown | drop |  |  |

### L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs (`photodetectors`)

- Content per parent: One per lane: 4-8 per module (estimate)
- Constraint: Shares InP epi and fab capacity with lasers, and 200G PDs need new qualification. Less acute than lasers.
- Substitution: Ge-on-Si PDs inside SiPh receivers.
- Qualified makers: Unknown
- Concentration: Unknown; many 1.6T makers appear to make photodiodes in-house, with Coherent, Lumentum, MACOM and Broadcom the named merchant or captive suppliers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Coherent | US | NYSE:COHR | unknown | keep | leader |  |
| MACOM Technology Solutions | US | Nasdaq:MTSI | unknown | keep | leader (one of two stable 200G PD suppliers per Chinese press) |  |
| Broadcom | US | Nasdaq:AVGO | unknown | keep_flagged | leader |  |
| Lumentum | US | Nasdaq:LITE | unknown | keep | leader |  |
| Mitsubishi Electric | Japan | TSE:6503.T | unknown | keep_flagged | leader (Japan) |  |
| WIN Semiconductors (穩懋) | Taiwan | TPEx:3105.TWO | unknown | keep_flagged | challenger (in volume since April 2026) |  |
| GCS Holdings (環宇-KY) | Taiwan/US | TPEx:4991.TWO | unknown | keep_flagged | challenger | supply_agreement InP substrate suppliers (unnamed) 2026-11-03 |
| IntelliEPI (英特磊) | Taiwan | TPEx:4971.TWO | unknown | keep_flagged | epi supplier (niche) |  |
| Visual Photonics Epitaxy (全新) | Taiwan | TWSE:2455.TW | unknown | keep_flagged | epi supplier |  |
| Tower Semiconductor | Israel | Nasdaq:TSEM | unknown | keep | leader (SiPh foundry) |  |
| Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) | China | unknown | unknown | not_checked | entrants; sampling, not yet through volume reliability qualification |  |
| Applied Optoelectronics | US | NASDAQ:AAOI | unknown | keep |  |  |
| Quantum Computing Inc. (LSI photonic foundry) | US | NASDAQ:QUBT | unknown | keep_flagged |  |  |
| Hamamatsu Photonics | Japan | TSE:6965 | unknown | keep_flagged |  |  |
| Sumitomo Electric Industries | Japan | TSE:5802 | unknown | keep_flagged |  |  |
| Accelink Technologies | China | SZSE:002281 | unknown | keep_flagged |  |  |
| OSI Systems (OSI Optoelectronics) | US | NASDAQ:OSIS | unknown | keep_flagged |  |  |
| Aeluma, Inc. | US | NASDAQ:ALMU | unknown | drop |  |  |
| Source Photonics | China/US | subsidiary | unknown | drop |  |  |

### L2 Silicon photonics PICs and foundry capacity (`siph-pics`)

- Content per parent: One to two PIC dies per DR8 800G/1.6T module (design dependent); several PIC dies per CPO optical engine. Hypothesis.
- Constraint: Few volume foundries. Tower has $1.3B of 2027 SiPho revenue contracted, $290M of prepayments, and its new 300mm Japan capacity is not ready until Q4 2027. Yole cites SiPh foundry yield and known-good-die testing as bottlenecks.
- Substitution: EML-based designs (also constrained); TFLN or InP PICs for 400G/lane.
- Qualified makers: At least 4 volume foundries (Tower, GlobalFoundries/AMF, TSMC, UMC), plus ST; Intel in-house.
- Concentration: Merchant volume is concentrated in Tower and GlobalFoundries/AMF, with TSMC leading CPO integration. Designers (Broadcom, Nvidia, Marvell, Credo, Coherent, Lumentum) depend on them.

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
| TSMC (COUPE / SiPh) | Taiwan | TWSE / NYSE:2330 / TSM | unknown | not_checked | Leader for CPO integration with Nvidia and Broadcom |  |
| Credo Technology (DustPhotonics acquisition) | US/Cayman | Nasdaq:CRDO | unknown | keep_flagged | Designer, not a fab |  |
| Marvell Technology / Lumentum (announced combination) | US | Nasdaq:MRVL / LITE | unknown | keep_flagged | Designer, not a fab |  |
| Coherent | US | NYSE:COHR | unknown | not_checked | Designer, part-integrated |  |
| SkyWater Technology | US | Nasdaq:SKYT | unknown | keep_flagged | Small, unconfirmed |  |
| Guangzhou Yuexin (CanSemi) | China | private | unknown | not_checked |  |  |
| SMIC (pre-development) | China | HKEX / SSE STAR:0981.HK / 688981.SS | unknown | not_checked | Not volume |  |
| Himax Technologies (wafer-level optics for CPO, with FOCI) | Taiwan | Nasdaq:HIMX | unknown | keep_flagged | Adjacent, not a PIC maker |  |
| UMC | Taiwan | NYSE / TWSE:UMC / 2303.TW | unknown | not_checked |  |  |
| Quantum Computing Inc (TFLN foundry, adjacent) | US | Nasdaq:QUBT | unknown | drop | Adjacent / substitute |  |

### L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane (`tfln-modulators`)

- Content per parent: Estimate: 1 modulator array per 400G/lane module (from 2027+)
- Constraint: Foundry readiness and LNOI wafer supply chain maturity; few volume fabs.
- Substitution: SiPh MZMs at 400G/lane, InP EMLs, or plasmonic and polymer modulators.
- Qualified makers: unknown; only HyperLight (with UMC/Wavetek) has publicly claimed a qualified 6-inch volume TFLN line
- Concentration: Highly concentrated and early: HyperLight plus foundry partners, with bulk-LN incumbents in Japan and China.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quantum Computing Inc. (QCi) | US | Nasdaq:QUBT | unknown | keep_flagged | Small foundry; data center 400G/lane volume not evidenced |  |
| HyperLight Corporation | US | private | unknown | not_checked | Leading TFLN platform company |  |
| UMC / Wavetek (foundry partner) | Taiwan | TWSE (also NYSE:UMC ADR):2303 | unknown | keep_flagged |  |  |
| Sumitomo Osaka Cement | Japan | TSE:5232 | unknown | keep_flagged |  |  |
| Fujitsu Optical Components / 1Finity | Japan | subsidiary | unknown | keep_flagged |  |  |
| Advanced Fiber Resources (Agiltron/Agix, 光库科技) | China | SZSE ChiNext:300620 | unknown | keep_flagged |  |  |
| EMCORE Corp | US | Nasdaq:EMKR | unknown | keep_flagged |  |  |
| Lightwave Logic | US | Nasdaq:LWLG | unknown | drop |  |  |

### L2 Micro thermoelectric coolers (TEC) (`thermoelectric-coolers`)

- Content per parent: About 1 per EML-based module; SiPh CW designs vary (estimate)
- Constraint: Moderate. Few volume micro-TEC makers. Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity; a Chinese vendor cites single-point supply risk.
- Substitution: Uncooled lasers in some SiPh designs.
- Qualified makers: Verified in this pass: 3 datacom micro-TEC sources (Ferrotec, KELK, Coherent). The node brief also lists Phononic, Tark Thermal Solutions, Sheetak (private) and Guangdong Fuxin (688662.SS); these were not re-verified because web search ran out and SEC full text found only Coherent. Estimate: 5-8 qualified micro-TEC makers worldwide.
- Concentration: Moderate-high. Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity. A Chinese vendor cites single-point supply risk (node brief). Uncooled SiPh lasers are a partial substitute.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ferrotec Holdings | Japan | TSE:6890.T | unknown | keep_flagged | leader |  |
| KELK | Japan | subsidiary | unknown | keep_flagged | leader |  |
| Coherent | US | NYSE:COHR | unknown | keep | leader |  |
| Tark Thermal Solutions (formerly Laird Thermal Systems) |  | private | unknown | not_checked |  |  |
| Phononic | US | private | unknown | not_checked |  |  |
| Sheetak Inc. | US | private | unknown | not_checked |  |  |
| Guangdong Fuxin Technology | China | SSE STAR:688662 | unknown | keep_flagged |  |  |

### L2 TIAs and laser/modulator drivers (`tia-drivers`)

- Content per parent: Roughly 1-2 multi-channel TIAs plus 1-2 drivers per module (estimate)
- Constraint: Moderate. Depends on SiGe BiCMOS foundry capacity (Tower and GF are also filling SiPh), and 200G/lane parts need requalification.
- Substitution: Integration into DSP or CMOS for LPO and CPO.
- Qualified makers: Unknown; likely 5-8 merchant suppliers at 200G/lane (hypothesis).
- Concentration: Concentrated among US fabless analog/mixed-signal firms; shares unknown.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| MACOM Technology Solutions Holdings, Inc. | US | Nasdaq:MTSI | unknown | keep |  | customer_investment IQE plc 2026-05-28 GBP30.0M ($40.4M) equity (~12%) plus a GBP15.0M ($20.2M) convertible loan note |
| Marvell Technology, Inc. | US | Nasdaq:MRVL | unknown | keep_flagged |  |  |
| Credo Technology Group | US (Cayman) | NASDAQ:CRDO | unknown | keep |  |  |
| Broadcom | US | NASDAQ:AVGO | unknown | keep_flagged |  |  |
| Semtech | US | NASDAQ:SMTC | unknown | keep_flagged |  |  |
| Analog Devices | US | NASDAQ:ADI | unknown | keep_flagged |  |  |
| MaxLinear | US | NASDAQ:MXL | unknown | keep_flagged |  |  |

### L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) (`vcsels`)

- Content per parent: 8 per 800G SR8 (estimate, one per lane)
- Constraint: Lower than InP. GaAs supply is broader, but 200G VCSELs are still in development and China requires export permits for GaAs wafers too.
- Substitution: Single-mode SiPh or EML links are replacing multimode at 200G/lane.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Broadcom |  | NASDAQ:AVGO | unknown | keep | Large cap, dominant datacom VCSEL maker |  |
| Coherent Corp. |  | NYSE:COHR | unknown | keep |  |  |
| Lumentum Holdings |  | NASDAQ:LITE | unknown | keep_flagged |  |  |
| WIN Semiconductors | Taiwan | TPEx:3105 | unknown | keep_flagged |  |  |
| TRUMPF Photonic Components |  | private | unknown | not_checked |  |  |
| PicoJool |  | private | unknown | not_checked |  |  |
| Vertilite (Changzhou) | China | private | unknown | not_checked |  |  |
| ams OSRAM | Austria | SIX:AMS | unknown | keep_flagged |  |  |
| Sanan Optoelectronics | China | SSE:600703 | unknown | keep_flagged |  |  |
| Furukawa Electric | Japan | TSE:5801 | unknown | keep_flagged |  |  |
| Tower Semiconductor | Israel | NASDAQ:TSEM | unknown | keep_flagged |  |  |
| Ricoh | Japan | TSE:7752 | unknown | drop |  |  |
| SemiLEDs | Taiwan | NASDAQ:LEDS | unknown | drop |  |  |

### L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) (`faraday-rotator-garnet`)

- Content per parent: 1 rotator chip per isolator
- Constraint: Concentrated: Coherent and Granopt dominate, and Coherent reportedly stopped direct external sales in 2025. Rare earths for SGGG come almost entirely from China, which caused Granopt production cuts from Jan 2026. A furnace restart takes about 6 months. Rotator prices are up about 50%. New capacity arrives in 2H FY2026-27 (Oxide) and by FY2027 (Granopt 3x).
- Substitution: Very low in the near term.
- Qualified makers: unknown
- Concentration: Highly concentrated: Granopt, Oxide, Coherent (captive) and a few Chinese makers supply nearly all datacom rotators.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Granopt | Japan | private | unknown | not_checked | leader (duopoly with Coherent) |  |
| Oxide Corporation | Japan | TSE Growth:6521.T | unknown | keep | challenger |  |
| Fujian Castech Crystals (福晶科技) | China | SZSE:002222.SZ | unknown | keep_flagged | niche |  |
| Senyi Quantum (森意量子) | China (Xiamen) | private | unknown | not_checked | niche, expanding; top supplier to Henan Xinyu (isolator maker) |  |
| Senyi Quantum (Xiamen) | China | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | not_checked |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | drop | leader, largely captive |  |

### L3 GaAs laser epiwafers (`gaas-laser-epiwafers`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Everbright Photonics (Changguang Huaxin) | China | SSE STAR:688048.SS | unknown | not_checked |  |  |

### L3 GaAs substrates (6-inch, for VCSELs) (`gaas-substrates`)

- Content per parent: Unknown; a 6-inch wafer carries tens of thousands of VCSEL dies (estimate)
- Constraint: Moderate. GaAs from China also needs export permits (AXT's three product families). Non-China supply is broader.
- Substitution: Low for VCSELs; SiPh or EML displace multimode links.
- Qualified makers: unknown
- Concentration: Few merchant suppliers (AXT, Sumitomo, Freiberger, Vital). Shares not found.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc |  | Nasdaq:AXTI | unknown | keep |  |  |
| Sumitomo Electric Industries |  | TSE:5802 | unknown | keep_flagged |  |  |
| Freiberger Compound Materials | Germany | private | unknown | not_checked |  |  |
| Vital Materials (Guangdong Vital / 先导稀材) | China | private | unknown | not_checked |  |  |
| Coherent Corp. |  | NYSE:COHR | unknown | keep_flagged |  |  |
| DOWA Holdings (DOWA Electronics Materials) |  | TSE:5714 | unknown | keep_flagged |  |  |
| Xiamen Powerway Advanced Material | China | unknown | unknown | not_checked |  |  |

### L3 Germanium tetrachloride (GeCl4), fiber-optic grade (`germanium-tetrachloride`)

- Content per parent: Unknown per km. Fiber preform making consumes about 30-35% of global germanium.
- Constraint: China controls about 60-68% of germanium supply and requires licenses; Chinese exports were reportedly near zero in April 2026. Ge prices outside China are $2,500-6,500/kg. Tetrachloride-specific trade data is thin.
- Substitution: Pure-silica-core fiber (fluorine-doped cladding) for some types; recycling.
- Qualified makers: unknown
- Concentration: High: China dominates germanium feedstock (about 60-68%). Western GeCl4 supply appears concentrated in a few refiners (Umicore Quapaw per USGS, plus possibly Teck and 5N Plus).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Umicore | Belgium/US | Euronext Brussels:UMI | unknown | keep_flagged | Main western germanium refiner and GeCl4 supplier |  |
| Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) | China | SZSE:002428 | unknown | keep_flagged | Major Chinese producer |  |
| Yunnan Chihong Zinc & Germanium | China | SSE:600497 | unknown | keep_flagged | Major Chinese producer |  |
| PPM Pure Metals | Germany | private | unknown | not_checked | Small ex-China producer |  |
| Ramaco Resources (Brook Mine, prospective) | US | Nasdaq:METC | unknown | not_checked | Prospective |  |
| Umicore (Germanium Products / Optical Materials) | Belgium (plants Olen; Quapaw, Oklahoma US) | Euronext Brussels:UMI | unknown | not_checked |  |  |
| Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) | China | SSE:600961 | unknown | keep_flagged |  |  |
| 5N Plus | Canada (plants incl. Germany/Belgium/US) | TSX:VNP | unknown | keep_flagged |  |  |
| Vital Materials (Guangdong Vital / Xiandao) | China | private | unknown | not_checked |  |  |
| Nanjing Germanium Co. and other Chinese private makers (Sichuan Western Minmetals, Emei Semiconductor) | China | private | unknown | not_checked |  |  |
| Teck Resources Ltd (Trail Operations / Red Dog) | Canada / US (Alaska) | NYSE / TSX:TECK / TECK.B | unknown | drop |  |  |
| AXT Inc (Emeishan Jia Mei and other raw-material subsidiaries) | US/China | Nasdaq:AXTI | unknown | drop |  |  |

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
| Chinese refiners (Zhuzhou Smelter, Feinan Resources, Yunnan Chihong Zinc & Germanium, Chalco, Vital Materials, Emei Semiconductor and others) | China | unknown | unknown | not_checked |  |  |
| Russian and Korean refiners (unnamed) |  | unknown | unknown | not_checked |  |  |
| AXT Inc. raw-material subsidiaries | China | subsidiary | unknown | not_checked |  |  |
| Nichia Corporation | Japan | private | unknown | drop | Captive or niche |  |
| Metlen Energy & Metals | Greece | ATHEX:MTLN | unknown | drop | planned, not producing |  |
| Alcoa Corporation | US/Australia | NYSE:AA | unknown | drop | planned |  |

### L3 MOCVD-grade phosphine and arsine (`hydride-gases`)

- Content per parent: Unknown per run
- Constraint: Low to moderate. Several qualified industrial-gas makers; purity drives InP mobility and laser yield.
- Substitution: TBP and TBAs liquid precursors (niche).
- Qualified makers: unknown
- Concentration: Unknown; likely a handful of industrial-gas majors plus Chinese specialists (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Entegris (SDS sub-atmospheric cylinders for arsine, phosphine, GeF4, BF3) |  | NASDAQ:ENTG | unknown | keep_flagged | Safe-delivery packaging leader (hypothesis) |  |
| Jiangsu Nata Opto-electronic Material (Nanda Optoelectronic) | China | SZSE ChiNext:300346 | unknown | keep_flagged |  |  |
| Merck KGaA / EMD Electronics | Germany | XETRA:MRK | unknown | keep_flagged |  |  |
| Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) | Japan | TSE:4091 | unknown | keep_flagged |  |  |
| Linde plc |  | NASDAQ/NYSE:LIN | unknown | keep_flagged |  |  |
| Air Liquide |  | Euronext Paris:AI | unknown | keep_flagged |  |  |
| Nippon Chemical Industrial | Japan | TSE:4092 | unknown | keep_flagged |  |  |
| Other candidates not verified: Hua Te Gas (688268), CSSC Special Gases/Peric (688146), Jinhong Gas (688106), Sumitomo Seika, Resonac, SK Specialty, Air Products |  | unknown | unknown | not_checked |  |  |
| Emcore and Coherent (consumers only) |  | NASDAQ/NYSE:EMKR/COHR | unknown | drop |  |  |

### L3 High-purity indium (6N-7N) and InP polycrystalline feedstock (`indium-and-inp-polycrystal`)

- Content per parent: Estimate: about 10 g of indium in a polished 3-inch, 600-um InP wafer (InP is ~79% In by mass), several times that before growth and slicing losses
- Constraint: Indium is a by-product of zinc refining and cannot be scaled on its own. China makes about 70% of world output, and customs scrutiny of indium exports tightened in June 2026. 6N indium rose from ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026).
- Substitution: Recycling of InP scrap and ITO; no substitute element.
- Qualified makers: Unknown for 6N-7N specifically. At least 5 ex-China producers (Korea Zinc, Young Poong, Teck, Nyrstar, plus Japanese refiners) plus Indium Corporation as a high-purity processor, but which of them hold qualifications at TMIn makers (Nouryon, JX, Nata) was not found.
- Concentration: By USGS 2025 estimates China makes about 760 t of roughly 1,000+ t of world refinery output, and South Korea (180 t) plus Japan (65 t) and Canada (40 t) make most of the rest. Korea Zinc alone is about 97 t. Concentration is high and rising, because China controls InP exports (since Feb 2025) and tightened scrutiny of indium metal in June 2026.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Indium Corporation | US | private | unknown | not_checked | leading Western refiner | other Rio Tinto 2026-02-19 |
| Teck Resources Ltd (Trail Operations) | Canada | NYSE / TSX:TECK / TECK.B | unknown | keep_flagged | One of the few non-Chinese primary indium producers. Corporate status after the  |  |
| Korea Zinc Co., Ltd. | South Korea | KRX:010130 | unknown | keep_flagged | Largest non-Chinese refiner; Young Poong is the other Korean producer. |  |
| Young Poong Corp. (Seokpo smelter) | South Korea | KRX:000670 | unknown | keep_flagged |  |  |
| DOWA Holdings (Dowa Metals & Mining) | Japan | TSE:5714 | unknown | not_checked |  |  |
| Nyrstar (Auby, France; Port Pirie, Australia) | France / Australia | private | unknown | not_checked |  |  |
| Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) |  | unknown | unknown | not_checked |  |  |
| AXT Inc. raw-material subsidiaries | China | subsidiary | unknown | drop | captive / merchant |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | drop |  |  |

### L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) (`inp-epiwafers`)

- Content per parent: 1 epi wafer per device wafer; EMLs need extra butt-joint and regrowth steps
- Constraint: MOCVD tool backlogs, substrate allocation, and long qualification (over 2 years for InP foundry capacity, per a sponsored DCF article). IntelliEPI says substrate shortages cut its InP epi output in 2H25.
- Substitution: In-house epi at large laser makers; merchant epi is hard to switch once qualified.
- Qualified makers: unknown
- Concentration: Most volume captive at integrated laser makers; merchant InP epi is a small set (IQE, IntelliEPI, Sumitomo Chemical, LandMark, VPEC). Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| IQE plc | UK | LSE AIM:IQE.L | unknown | keep_flagged | leading merchant epi house | customer_investment MACOM 2026-05 £30.0M ($40.4M) for about 12% new shares plus a £15.0M ($20.2M) 5-year zero-coupon convertible loan note; supply_agreement Tow |
| LandMark Optoelectronics (聯亞光電) | Taiwan | TPEx:3081.TWO | unknown | keep_flagged | leader in merchant InP laser epi | supply_agreement InP substrate supplier (unnamed) 2026-04 |
| IntelliEPI (英特磊) | Taiwan / US (Richardson, TX) | TPEx:4971.TWO | unknown | keep_flagged | niche / challenger |  |
| Sumitomo Chemical | Japan | TSE:4005.T | unknown | keep_flagged | entrant at volume |  |
| LandMark Optoelectronics (LuxNet) | Taiwan | TPEx:3081 | unknown | keep_flagged |  |  |
| Visual Photonics Epitaxy (VPEC) | Taiwan | TWSE:2455 | unknown | keep_flagged |  |  |
| Sanan Optoelectronics | China | SSE:600703 | unknown | keep_flagged |  |  |
| Coherent Corp. | US | NYSE:COHR | unknown | keep | captive |  |
| Lumentum Holdings | US | NASDAQ:LITE | unknown | keep_flagged | captive |  |
| Sumitomo Electric | Japan | TSE:5802 | unknown | keep_flagged | captive |  |
| Mitsubishi Electric | Japan | TSE:6503 | unknown | keep_flagged | captive |  |
| Yuanjie Semiconductor | China | SSE STAR:688498 | unknown | keep_flagged | captive |  |
| Wuhan Tianyuan (acquired InP epi entrant) |  | unknown | unknown | not_checked |  |  |
| Intel (300mm InP-on-Si photonics) | US | NASDAQ:INTC | unknown | keep_flagged |  |  |
| Applied Optoelectronics (in-house) | US | NASDAQ:AAOI | [withheld] | drop | captive |  |
| Broadcom | US | NASDAQ:AVGO | unknown | drop | captive |  |
| POET Technologies | Canada | NASDAQ:POET | unknown | drop | customer |  |

### L3 Indium phosphide (InP) substrates, 2- to 6-inch (`inp-substrates`)

- Content per parent: One InP wafer yields hundreds to thousands of laser or PD die depending on size; 6-inch has about 2x the area of 4-inch. Exact die per wafer by product not found.
- Constraint: Three makers hold about 80-90% of supply (Sumitomo, AXT, JX). China has required export permits since Feb 2025, and AXT calls permits its biggest challenge. Lead times are 24-40 weeks and 6-inch prices are up sharply. New crystal-growth capacity takes 18 months to several years: JX's new capacity arrives after 2028, and Yunnan Xinyao's project reaches full output in 2H27.
- Substitution: None for InP lasers. Heterogeneous InP-on-Si and 6-inch migration reduce substrate area per device.
- Qualified makers: 3 large (Sumitomo, AXT, JX) plus Yunnan Xinyao qualifying in China; Freiberger small volume
- Concentration: Reported: AXT plus Sumitomo about 80%, JX about 10%; three makers over 90% (secondary sources, hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | leader (about 80% together with AXT) |  |
| AXT Inc. (Beijing Tongmei) | US / China (Beijing, Kazuo) | NASDAQ:AXTI | unknown | keep | leader (about 80% with Sumitomo) | capacity_reservation Lumentum 2026-07 $43.5M initial deposit plus $43.5M in 2028; prepayment Coherent 2026-07-02 $22,288,500; prepayment Casela 2026-Q2 about $2 |
| JX Advanced Metals | Japan | TSE:5016.T | unknown | keep_flagged | #3 (about 10%) |  |
| Freiberger Compound Materials | Germany | private | unknown | not_checked | niche |  |
| Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao | China | SZSE:002428.SZ | unknown | keep_flagged | challenger | supply_agreement Applied Optoelectronics 2026-11 2027 contract up to about $194.4M; 180k 4-inch wafers/yr (900k total) |
| Wuhan Tianyuan / Zhongxun Semiconductor | China | subsidiary | unknown | not_checked | entrant |  |
| Vital Materials (先导) | China | private | unknown | not_checked | unknown |  |
| Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) | China | Shenzhen Stock Exchange:002428 | unknown | keep_flagged | Claims about 80% of China's domestic InP substrate market and #3 globally (broke |  |
| Wafer Technology Ltd (IQE subsidiary) | UK | subsidiary | unknown | keep_flagged |  |  |
| Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) | China | SZSE:002428 | unknown | not_checked |  |  |
| Vital Materials (Guangdong Vital Advanced Materials / Xianda) | China | Shanghai Stock Exchange (ticker per map record, unverified):600641 | unknown | drop |  |  |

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
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | France/Germany-US/Japan | public | unknown | keep_flagged | Large caps, one line; Nippon Sanso Holdings (Matheson) is not in the engine's kn |  |

### L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) (`optical-fiber-preform`)

- Content per parent: Unknown per GPU; the 2026 shortfall is 180M fiber-km
- Constraint: Utilization 92%, inventory down to 1 month, preform expansion takes 18-24 months, and the shortage lasts through 2028.
- Substitution: None for fiber. Multicore fiber raises density per strand.
- Qualified makers: About 8-10 vertically integrated merchant makers worldwide (Corning, YOFC, Hengtong, ZTT, FiberHome, Fujikura, Sumitomo, Furukawa/OFS, Prysmian, STL); count is a hypothesis.
- Concentration: Four Chinese integrated makers plus Corning, Prysmian and three Japanese makers hold most preform capacity (hypothesis); YOFC about 14.6% global fiber share in 2025 (press).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Corning | US | NYSE:GLW | unknown | keep | leader (largest Western fiber maker) | customer_investment NVIDIA 2026-05-06 Warrant for up to 15M shares at $180 plus a pre-funded warrant for 3M shares; the engine's extraction saw $500M; supply_ag |
| Fujikura | Japan | TSE:5803.T | unknown | keep_flagged | leader (Japan's fastest-growing info-comm fiber business) |  |
| Sumitomo Electric Industries | Japan | TSE:5802.T | unknown | keep_flagged | leader |  |
| Furukawa Electric (incl. OFS) | Japan | TSE:5801.T | unknown | keep_flagged | leader |  |
| Yangtze Optical Fibre and Cable (YOFC) | China | SSE / HKEX:601869.SS / 6869.HK | unknown | keep | leader (China's largest preform/fiber maker) |  |
| Hengtong Optic-Electric | China | SSE:600487.SS | unknown | keep_flagged | leader (China top tier) |  |
| Zhongtian Technology (ZTT) | China | SSE:600522.SS | unknown | keep_flagged | leader (China top tier) |  |
| FiberHome Telecommunication Technologies | China | SSE:600498.SS | unknown | keep_flagged | China top tier |  |
| Heraeus Covantics (Heraeus Group) | Germany | private | unknown | not_checked | key upstream material supplier |  |
| Shin-Etsu Chemical | Japan | TSE:4063.T | unknown | keep_flagged | upstream supplier |  |
| Yangtze Optical Fibre and Cable (YOFC, Changfei) | China | SSE / HKEX:601869.SS / 6869.HK | unknown | keep_flagged | Global #2 by share (press) |  |
| FiberHome Telecommunication Technologies (Fenghuo) | China | SSE:600498.SS | unknown | keep_flagged | Top-4 Chinese integrated maker |  |
| Prysmian (incl. Draka) | Italy | Borsa Italiana:PRY | unknown | keep_flagged |  |  |
| Sterlite Technologies (STL) | India | NSE/BSE:STLTECH | unknown | keep_flagged |  |  |
| Tongding Interconnection Information | China | SZSE:002491.SZ | unknown | keep_flagged |  |  |
| Zhejiang Futong Optical Fibre Technology | China | private | unknown | not_checked |  |  |
| IPG Photonics | US | Nasdaq:IPGP | unknown | keep_flagged | Captive, not a merchant |  |
| Shenzhen SDG Information | China | SZSE:000070.SZ | unknown | drop |  |  |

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
- Concentration: Soitec about 95% of photonics SOI (UBS estimate via press, hypothesis); GlobalFoundries names Soitec its primary 300mm SOI supplier (verified).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Soitec | France / Singapore | Euronext Paris:SOI.PA | unknown | keep | dominant (about 95% per UBS) | capacity_reservation Photonics-SOI customers (unnamed) 2026-08 |
| Shin-Etsu Handotai (Shin-Etsu Chemical) | Japan | subsidiary | unknown | not_checked | possible second source (unverified) |  |
| GlobalWafers | Taiwan | TPEx:6488.TWO | unknown | keep_flagged | possible second source (unverified) |  |
| Soitec S.A. | France | Euronext Paris:SOI | unknown | keep_flagged | About 95% share of photonics SOI (UBS estimate via press) | capacity reservation agreements with deposits Photonics-SOI customers (unnamed) 2026-08-31 about $1.2bn of commitments |
| National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic | China | Shanghai STAR Market:688126 | unknown | keep_flagged | Only Chinese company licensed by Soitec; early volume | technology licence (Smart Cut SOI) Soitec 2026-03 |
| Shin-Etsu Chemical (Shin-Etsu Handotai) | Japan | Tokyo Stock Exchange:4063 | unknown | keep_flagged |  |  |
| SUMCO Corporation | Japan | Tokyo Stock Exchange:3436 | unknown | not_checked |  |  |
| Okmetic Oy | Finland | subsidiary | unknown | keep_flagged |  |  |

### L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) (`cpo-advanced-packaging`)

- Content per parent: Estimate: one advanced-package integration flow per CPO switch package, with several optical engines (PIC/EIC stacks) per package
- Constraint: Competes with AI accelerators for CoWoS-class capacity (TrendForce, as cited in the CPO node). Only a few OSATs and foundries state CPO capability: TSMC COUPE, ASE (stated CPO processing capability) and Amkor (CPO in development). Volumes and qualification status are not disclosed.
- Substitution: In-house assembly at module makers or a pluggable or near-packaged optics fallback
- Qualified makers: Unknown; no maker discloses qualified CPO volumes
- Concentration: Highly concentrated: TSMC (COUPE) plus ASE/SPIL and Amkor, which are the only filers with SEC-verified CPO packaging statements.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ASE Technology Holding Co., Ltd. | Taiwan | NYSE / TWSE:ASX / 3711.TW | unknown | keep |  |  |
| Amkor Technology, Inc. | US | Nasdaq:AMKR | unknown | keep_flagged |  |  |
| TSMC | Taiwan | TWSE / NYSE:2330 / TSM | unknown | keep_flagged |  |  |
| Powertech Technology Inc. (PTI) | Taiwan | TWSE:6239 | unknown | keep_flagged |  |  |
| Himax Technologies (with FOCI) | Taiwan | NASDAQ:HIMX | unknown | not_checked |  |  |
| Intel (Foundry packaging, EMIB; silicon photonics) | US | NASDAQ:INTC | unknown | not_checked |  |  |
| JCET Group / Tongfu Microelectronics / Hana Micron / Nepes (candidates) |  | unknown | unknown | not_checked |  |  |
| TSMC (COUPE) | Taiwan | TWSE / NYSE:2330.TW / TSM | unknown | not_checked |  |  |
| Taiwan Semiconductor KYEC (King Yuan Electronics) | Taiwan | TWSE:2449 | unknown | drop |  |  |

### L4 Precision die bonders and active-alignment / fiber-coupling equipment (`die-bonders-active-alignment`)

- Content per parent: Several bonding steps per module; more than 100 active-alignment steps per CPO module
- Constraint: CPO tool suppliers are adding shifts, and component delivery times are 3-4 months. TrendForce says the bottleneck is shifting from alignment accuracy to test speed. Few qualified high-volume vendors.
- Substitution: Passive alignment and self-aligned connectors (long term).
- Qualified makers: Few qualified high-volume vendors (map record, hypothesis); exact number unknown
- Concentration: Specialist tier is concentrated in MRSI/Mycronic and ficonTEC/RoboTechnik, with motion/optical partners such as Aerotech, Santec and SENKO. Unquantified.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mycronic (MRSI Systems) | Sweden | Nasdaq Stockholm:MYCR.ST | unknown | keep_flagged | leader in photonics die bonding |  |
| RoboTechnik (ficonTEC) | China (ficonTEC in Germany) | SZSE ChiNext / HKEX:300757.SZ (A); H-share listed HKEX 2026-09-29 | unknown | keep_flagged | leader; top-3 global module coupling share in 2024 | purchase_order unnamed customer F and subsidiaries 2026-03-25 and 2026-04-02 about RMB850M of coupling equipment; purchase_order unnamed leading Swiss customer  |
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
| Mycronic AB (MRSI Systems) | Sweden/US | Nasdaq Stockholm:MYCR | unknown | not_checked | Leading photonics-specific bonder vendor |  |
| Santec Holdings | Japan | TSE:6777 | unknown | keep_flagged |  |  |
| Aerotech | US | private | unknown | not_checked |  |  |
| SENKO Advanced Components | Japan/US | private | unknown | not_checked |  |  |
| ASMPT | Hong Kong | HKEX:0522 | unknown | not_checked |  |  |
| TOYO Automation, GMT Global, Allring Tech, FitTech | Taiwan/Korea (hypothesis) | unknown | unknown | not_checked |  |  |
| Palomar Technologies | US | private | unknown | not_checked |  |  |
| Besi, Toray Engineering, Shibaura Mechatronics, Finetech, Physik Instrumente, MKS (Newport) | Europe/Japan | unknown | unknown | not_checked |  |  |

### L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving (`facet-coating`)

- Content per parent: Every laser bar or die is coated
- Constraint: Specialized tools (Veeco Spector IBD is named tool of record) and bar-handling throughput. The labor-intensive die-cutting step is a known CW bottleneck.
- Substitution: Moderate. ECR sputtering or IAD e-beam, with requalification.
- Qualified makers: unknown
- Concentration: Tools concentrated in Veeco (named tool of record); the coating step itself is done in-house by laser makers, so it is vertically integrated and not separately traded.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Veeco Instruments (Spector IBD) | US | Nasdaq:VECO | unknown | keep | Market leader in IBD and tool of record for laser facet coating | purchase_order Undisclosed InP optical-component manufacturers |
| Oxford Instruments (IonFab IBD) | UK | LSE:OXIG | unknown | keep_flagged | Challenger (unverified) |  |
| Optorun | Japan | TSE:6235 | unknown | keep_flagged | unknown |  |
| Shincron | Japan | private | unknown | not_checked | unknown |  |
| Lumentum Holdings |  | NASDAQ:LITE | unknown | keep_flagged |  |  |
| Coherent Corp. |  | NYSE:COHR | unknown | keep_flagged |  |  |
| Sumitomo Electric Industries |  | TSE:5802 | unknown | keep_flagged |  |  |
| Oxford Instruments (IBD tools) |  | LSE:OXIG | unknown | keep |  |  |
| Innolume GmbH | Germany | private | unknown | not_checked |  |  |

### L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography (`grating-lithography`)

- Content per parent: Every DFB/EML wafer needs one grating write step (estimate)
- Constraint: E-beam throughput is low: one customer said the alternative was buying 'tens of e-beam tools'. Eulitha's backlog fills its capacity until mid-2028, with new capacity from Q1 2027. Vendors are few and mostly private.
- Substitution: Holographic or interference lithography (lower flexibility) and nanoimprint (unverified for volume).
- Qualified makers: Unknown
- Concentration: Talbot tools: one vendor (Eulitha). E-beam: about five or six vendors, mostly private; JEOL the only clearly listed pure-play.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Eulitha | Switzerland | private | unknown | not_checked | leader/sole vendor of DTL |  |
| JEOL | Japan | TSE:6951.T | unknown | keep_flagged | leader in e-beam direct write |  |
| Ushio | Japan | TSE:6925.T | unknown | keep_flagged | challenger/substitute; sales from spring 2027 |  |
| Vistec Electron Beam | Germany | private | unknown | not_checked | niche |  |
| Raith | Germany | private | unknown | not_checked | niche; no 2026 DFB-specific orders found |  |
| Elionix | Japan | private | unknown | not_checked | niche |  |
| Crestec | Japan | private | unknown | not_checked | niche |  |
| Advantest | Japan | TSE:6857 | unknown | not_checked |  |  |
| Raith GmbH | Germany | private | unknown | not_checked |  |  |

### L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD (`high-purity-graphite-mandrels`)

- Constraint: Not checked against primary sources. Graphite is a general material with several suppliers (Toyo Tanso, SGL, Mersen, Tokai Carbon, all hypothesis), but purified grades are a narrower pool.
- Substitution: Vitreous/glassy carbon or SiC-coated graphite or C/C composite for heaters (Partial for heaters and coatings; mandrels need machinable isotropic graphite.); Molybdenum/tungsten hot zones (Poor for pBN CVD at high temperature with reactive gases; unverified.)
- Qualified makers: unknown
- Concentration: Unknown; likely concentrated among Japanese, German, French, US and Chinese isostatic graphite makers (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Entegris (POCO Graphite) | US | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Fangda Carbon New Material | China | SSE:600516 | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | BSE:832175 | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| Schunk Carbon Technology | Germany | private | unknown | not_checked |  |  |
| Bay Carbon / Americarb / Calcarb | US/UK | private | unknown | not_checked |  |  |

### L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling (`high-purity-quartz-graphite-crucibles-indium`)

- Constraint: Not researched. AXT's subsidiaries sell pBN crucibles, which suggests the product exists as a niche, but no shortage evidence was found.
- Substitution: Switch between quartz, graphite and pBN depending on temperature and chemistry (quartz is cheapest below ~1,000 C but reacts with reactive melts; pBN is cleanest; graphite is robust but can add carbon) (Good among the three for indium itself, which is relatively unreactive; in-house or Chinese-sourced ware is also an option for refiners.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (consolidated Chinese raw-material subsidiaries) | US/China | NASDAQ:AXTI | unknown | keep |  |  |
| Xiamen Innovacera Advanced Materials | China | private | unknown | not_checked |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Toyo Tanso | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Heraeus (Heraeus Conamic) | Germany | private | unknown | not_checked |  |  |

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
- Qualified makers: Unknown
- Concentration: Specialist niche: a handful of vendors (Samco, Oxford, SPTS, Plasma-Therm) plus Veeco in wet; moderate concentration, switching requires requalification (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Samco Inc | Japan | TSE Prime:6387 | unknown | keep_flagged | Niche specialist; record orders and a backlog more than doubled on data-center o |  |
| Oxford Instruments (Plasma Technology) | UK | LSE:OXIG | unknown | keep_flagged | Specialist leader in compound-semi R&D and pilot lines |  |
| Veeco Instruments (WaferEtch / WaferStorm wet processing) | US | Nasdaq:VECO | unknown | keep | Strong position in wet processing. Merger agreement with Axcelis (Sept 30, 2025) | other Axcelis Technologies 2025-09-30 |
| KLA (SPTS Technologies) | UK/US | subsidiary | unknown | not_checked | Broad specialty-semi vendor |  |
| SPTS Technologies (KLA) | United Kingdom/United States | subsidiary | unknown | keep_flagged |  |  |
| Plasma-Therm | United States | private | unknown | not_checked |  |  |
| Naura Technology Group | China | SZSE:002371 | unknown | keep_flagged |  |  |
| Advanced Micro-Fabrication Equipment (AMEC) | China | SSE STAR:688012 | unknown | keep_flagged |  |  |
| ULVAC / SENTECH / Evatec / Trion / Corial |  | unknown | unknown | not_checked |  |  |
| Lam Research / Applied Materials / Tokyo Electron / Hitachi High-Tech |  | public | unknown | drop |  |  |

### L4 Laser burn-in, reliability and wafer-level burn-in systems (`laser-burn-in-test`)

- Content per parent: All laser dies go through burn-in (hours to days); SiPh wafers increasingly get wafer-level burn-in
- Constraint: Burn-in time limits throughput. TrendForce flags aging tests as a CW bottleneck. Aehr's lead SiPh customer keeps placing follow-on orders, and OpenLight placed its first production order in Dec 2026.
- Substitution: More racks (capital) or wafer-level burn-in instead of die-level.
- Qualified makers: At least 2 named SiPh customers for Aehr (OpenLight plus an unnamed lead customer).
- Concentration: Merchant wafer-level photonics burn-in is effectively one listed vendor (Aehr); die-level racks are split among small private firms and captive in-house builds.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Chroma ATE | Taiwan | TWSE:2360.TW | unknown | keep_flagged | leader (photonics test was about 37% of Q1 2026 sales) |  |
| Aehr Test Systems | US | Nasdaq:AEHR | unknown | keep | self-described market leader in wafer-level burn-in for SiPh transceivers | purchase_order OpenLight Photonics 2026-12-01 complete FOX-XP production WLBI cell (undisclosed); purchase_order unnamed lead SiPh customer 2026-08-04 fully aut |
| Lianxun Instruments (联讯仪器) | China | SSE STAR:688808.SS | unknown | keep_flagged | challenger, #1 domestic (5.2% domestic share of optoelectronic device test equip |  |
| Yelo | UK | private | unknown | not_checked | niche |  |
| MKS Instruments (Newport / ILX Lightwave) | US | Nasdaq:MKSI | unknown | keep_flagged | niche/legacy |  |
| Semight | unknown (Japan listing on Ipros) | unknown | unknown | not_checked | niche |  |
| Advantest | Japan | TSE:6857 | unknown | keep_flagged |  |  |
| Cohu | US | NASDAQ:COHU | unknown | drop |  |  |
| In-house burn-in at laser makers (Lumentum, Coherent, Broadcom, IPG) |  | public | unknown | drop |  |  |

### L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers (`mo-cylinders-valves-purifiers`)

- Constraint: Entegris (ENTG) sells SDS cylinders and purifiers (verified in 10-K); lead times not found.
- Substitution: Aluminium or other-alloy cylinders, or non-metal-gasket fittings (Low for metalorganics and hydrides; contamination and leak risk (hypothesis)); Bulk or pipeline delivery of gas instead of cylinders (Applies to large fabs only; not for MOCVD metalorganics (hypothesis))

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Entegris | US | Nasdaq:ENTG | unknown | keep |  |  |
| Ultra Clean Holdings | US | Nasdaq:UCTT | unknown | keep_flagged |  |  |
| Parker Hannifin | US | NYSE:PH | unknown | keep_flagged |  |  |
| Fujikin Incorporated | Japan | TSE:6405 | unknown | keep_flagged |  |  |
| Swagelok Company | US | private | unknown | not_checked |  |  |
| Pall Corporation (Danaher) | US | subsidiary | unknown | keep_flagged |  |  |
| Donaldson Company | US | NYSE:DCI | unknown | keep_flagged |  |  |
| Nippon Sanso Holdings (Japan Pionics) | Japan | TSE:4091 | unknown | keep_flagged |  |  |
| SAES Getters (SAES Pure Gas) | Italy | Borsa Italiana:SG | unknown | keep_flagged |  |  |
| Ichor Holdings | US | Nasdaq:ICHR | unknown | drop |  |  |

### L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification (`mo-synthesis-alkyl-feedstock`)

- Constraint: Not researched; commodity organics plus proprietary purification know-how is the real barrier.
- Substitution: Alternative alkyl routes (alkyl halide plus metal, or alkyl-aluminium transfer) at the precursor maker (Feasible; both routes are already used. The alkyl is not scarce, purification is the barrier.); Different precursor chemistry (for example TEGa instead of TMGa) (Possible per growth recipe but epi requalification is slow.)
- Concentration: Bulk aluminium alkyls are held by a few producers (Nouryon, Lanxess, Albemarle, Tosoh Finechem; hypothesis). Electronics-grade finishing is held by a handful of precursor houses.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nouryon |  | private | unknown | not_checked |  |  |
| Albemarle |  | NYSE:ALB | unknown | keep |  |  |
| Lanxess (Chemtura legacy aluminium alkyls) |  | XETRA:LXS | unknown | keep_flagged |  |  |
| Tosoh Finechem |  | subsidiary | unknown | keep_flagged |  |  |
| Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) |  | TSE:4183 | unknown | keep_flagged |  |  |
| Jiangsu Nata Opto-electronic Material |  | SZSE ChiNext:300346 | unknown | keep_flagged |  |  |
| Anhui Botai Electronic Materials |  | unknown | unknown | not_checked |  |  |
| Merck KGaA (EMD Electronics / SAFC) |  | XETRA:MRK | unknown | not_checked |  |  |
| Westlake Corp |  | NYSE:WLK | unknown | drop |  |  |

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
- Qualified makers: 1 confirmed contract maker (Fabrinet); 4 EMS candidates unconfirmed
- Concentration: High for Western OEM outsourcing: Fabrinet leads, with Jabil, Sanmina, Celestica and Benchmark only possible challengers. Chinese leaders assemble in-house.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fabrinet | Cayman Islands (operations in Thailand) | NYSE:FN | unknown | keep | Dominant for Western OEMs | customer warrant Amazon.com 2025-03-12 |
| Jabil Inc. | US | NYSE:JBL | unknown | keep_flagged |  |  |
| Sanmina Corporation | US | Nasdaq:SANM | unknown | keep_flagged |  |  |
| Celestica | Canada | NYSE/TSX:CLS | unknown | keep_flagged |  |  |
| Applied Optoelectronics (in-house assembly, not contract) | US (Texas, Taiwan, China) | Nasdaq:AAOI | unknown | keep_flagged |  |  |
| Foxconn Interconnect Technology / Hon Hai, Luxshare, Sercomm, Flex, Plexus, Kimball Electronics |  | unknown | unknown | not_checked |  |  |
| Benchmark Electronics | US | NYSE:BHE | unknown | drop |  |  |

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
| Teradyne (Quantifi Photonics) | US / New Zealand | Nasdaq:TER | unknown | keep_flagged | Challenger or co-leader; bought Quantifi for $127.2M (May 31, 2025) | other Quantifi Photonics (seller) 2025-05-31 $127.2M |
| Chroma ATE | Taiwan | TWSE:2360 | unknown | keep_flagged | Challenger |  |
| Advantest | Japan | TSE:6857 | unknown | keep_flagged | Large-cap incumbent |  |
| MPI Corporation | Taiwan | TPEx:6223 | unknown | keep_flagged | unknown |  |
| Robo Technik (ficonTEC) | China/Germany | SZSE ChiNext / HKEX:300757.SZ | unknown | keep_flagged |  |  |
| Keysight Technologies | US | NYSE:KEYS | unknown | keep_flagged |  |  |

### L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification (`trace-impurity-analytics`)

- Constraint: Not researched.
- Substitution: Alternative techniques: ICP-OES or GD-MS (glow discharge MS) for solids and metals, APIMS or FTIR for gas impurities, outsourcing to contract analytical labs (High; multiple routes exist and none is capacity constrained)
- Qualified makers: unknown
- Concentration: Multi-vendor mature market; top few instrument makers (Agilent, Thermo, Shimadzu, Bruker, Danaher/SCIEX) dominate ICP-MS (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Agilent Technologies | US | NYSE:A | unknown | keep | One of the leading ICP-MS and GC vendors |  |
| Thermo Fisher Scientific | US | NYSE:TMO | unknown | keep_flagged |  |  |
| Shimadzu Corporation | Japan | TSE:7701 | unknown | keep_flagged |  |  |
| Bruker Corporation | US | NASDAQ:BRKR | unknown | keep_flagged |  |  |
| Danaher (SCIEX mass spectrometry) | US | NYSE:DHR | unknown | keep_flagged |  |  |
| Baker Hughes (Panametrics) | US | NASDAQ:BKR | unknown | keep_flagged |  |  |
| AMETEK (Model 5900UHP trace moisture analyzer) | US | NYSE:AME | unknown | keep_flagged |  |  |
| Tiger Optics | US | private | unknown | not_checked |  |  |
| Process Insights / Michell (Process Sensing Technologies) | UK/US | private | unknown | not_checked |  |  |
| Horiba Ltd | Japan | TSE:6856 | unknown | keep_flagged |  |  |
| Hitachi High-Tech | Japan | subsidiary | unknown | keep_flagged |  |  |
| Nu Instruments (AMETEK/Spectro) | UK | subsidiary | unknown | keep_flagged |  |  |
| Revvity (PerkinElmer analytical business) | US | NYSE:RVTY | unknown | drop |  |  |
| Spectris plc (Servomex) | UK | LSE:SXS | unknown | drop |  |  |
| Astrotech Corp | US | NASDAQ:ASTC | unknown | drop |  |  |

### L4 VGF/VB crystal growth furnaces for InP and GaAs (`vgf-crystal-growth-furnaces`)

- Content per parent: Unknown ingots per furnace-year. One Chinese project plans 300 InP growth furnaces for 250k wafers/yr (company unnamed).
- Constraint: Specialized and often built in-house (AXT, Sumitomo). 6-inch InP growth recipes take years to qualify. Few merchant vendors.
- Substitution: LEC or VB methods (also specialized).
- Qualified makers: Unknown. One merchant vendor identified (PVA TePla); in-house at AXT confirmed.
- Concentration: Thin. Merchant InP furnace supply appears to be PVA TePla alone; the three largest substrate makers (AXT, Sumitomo, JX) build or modify their own. Only AXT's in-house claim is verified from a filing.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla | Germany | XETRA:TPE | unknown | keep_flagged | Leading merchant VGF vendor; supplied the first commercial production VGF for In |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Niche merchant vendor |  |
| AXT Inc / Beijing Tongmei Xtal (in-house) | US (production in China) | Nasdaq:AXTI | unknown | keep_flagged | Captive |  |
| Sumitomo Electric Industries (in-house) | Japan | TSE:5802 | unknown | keep_flagged | Captive |  |
| PVA TePla AG (Kronos VGF; InP synthesis systems) | Germany | XETRA (Germany):TPE | unknown | keep_flagged | Only listed merchant supplier of InP VGF furnaces found |  |
| Sumitomo Electric (in-house, unverified) | Japan | TSE:5802 | unknown | drop |  |  |
| JX Advanced Metals (in-house, unverified) | Japan | TSE:5016 | unknown | drop |  |  |
| Kobelco (vertical Bridgman, from engine context) | Japan | TSE:5406 | unknown | drop |  |  |

### L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium (`zone-refining-vacuum-distillation-equipment`)

- Constraint: Equipment makers not identified in the sources I read. Refiners typically build or customise this in-house, so it is likely not the binding constraint compared with feed supply.
- Substitution: Buy 5N-6N indium from an existing refiner (Indium Corp, Dowa, Umicore, Chinese refiners) instead of building a line (Normal practice; but those refiners face the same indium feed limit.); Different purification routes (vacuum distillation only, electrorefining only, or 6N-7N via zone refining of 5N feed) (A 2024 paper found by web search describes combined vacuum distillation plus zone refining to reach 7N; routes are interchangeable per refiner, not per machine.)
- Qualified makers: unknown
- Concentration: No identified concentration; equipment is mostly built in-house by refiners.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Indium Corporation |  | private | unknown | not_checked |  |  |
| Chinese made-in-china.com vacuum furnace vendors (for example Runjing Lab) |  | unknown | unknown | not_checked |  |  |
| Bhabha Atomic Research Centre (BARC), India |  | state_owned | unknown | not_checked |  |  |
| PVA TePla AG |  | XETRA (Deutsche Boerse):TL0 | unknown | drop |  |  |
| ALD Vacuum Technologies (owned by AMG Critical Materials) |  | subsidiary | unknown | drop |  |  |

### L5 Burn-in systems and handlers (existing) (`burn-in-slt-handlers`)


| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Cohu | US | NASDAQ:COHU | unknown | not_checked |  |  |

### L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers (`custom-high-temp-vacuum-furnace-builders`)

- Constraint: No merchant pBN furnace vendor confirmed; candidates (Hakuto, Centorr Vacuum Industries, Chinese listings such as Acme) unverified for pBN. Lead times unknown.
- Substitution: Buy pBN crucibles from outside makers instead of building furnaces (Possible but the same few pBN makers apply); Graphite or quartz crucibles for some growth methods (Low for VGF InP/GaAs because of contamination)
- Qualified makers: unknown
- Concentration: Unresolved: no merchant pBN furnace vendor confirmed; likely in-house or custom.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| CVD Equipment Corporation | US | Nasdaq:CVV | unknown | keep_flagged |  |  |
| AVS, Incorporated | US | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries (AMETEK) | US | subsidiary | unknown | keep_flagged |  |  |
| ALD Vacuum Technologies (AMG Critical Materials) | DE | subsidiary | unknown | keep_flagged |  |  |
| PVA TePla AG | DE | XETRA:TPE | unknown | keep_flagged |  |  |
| SECO/WARWICK S.A. | PL | GPW Warsaw:SWG | unknown | keep_flagged |  |  |
| Acme furnace (marketplace listing) | CN | private | unknown | not_checked |  |  |
| Hakuto Co., Ltd. | JP | TSE:7433 | unknown | drop |  |  |

### L5 Pressure vessels, multi-zone power and temperature controls (`high-pressure-vessels-controls`)

- Constraint: Not researched; PVA TePla's 40 bar InP version implies certified high-pressure vessels.
- Substitution: Liquid-encapsulated Czochralski (LEC) high-pressure pullers, which also use pressure vessels (Used historically for InP, but give higher dislocation density; VGF/VB is preferred for low-defect 4-6 inch laser-grade substrates. Still needs a pressure vessel.); Buying InP wafers instead of building furnaces (Not a substitute for a wafer maker; only a few suppliers exist.)
- Qualified makers: unknown; likely 1 merchant vendor (PVA TePla) plus in-house builds
- Concentration: High: one confirmed merchant vendor; most crystal makers appear to build in-house (hypothesis)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged | Leading merchant vendor |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Linton Crystal Technologies | US | private | unknown | not_checked |  |  |
| Cyberstar | France | private | unknown | not_checked |  |  |
| AXT Inc (Beijing Tongmei Xtal) - in-house | US/China | NASDAQ:AXTI | unknown | drop |  |  |
| Sumitomo Electric Industries - in-house | Japan | TSE:5802 | unknown | drop |  |  |

### L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD (`high-purity-graphite-hot-zones`)

- Constraint: Graphite grade and purity matter for pBN purity; no shortage evidence found in this pass (not searched). Established isostatic graphite makers exist (e.g. Toyo Tanso, Mersen, SGL, Tokai Carbon) per general knowledge, unverified here.
- Substitution: Molybdenum or tungsten metal hot zones (Possible but costly; BCl3/NH3 chemistry and temperature favour graphite.); Carbon-carbon composite heaters and baffles (Feasible for some parts; usually made by the same graphite makers.); Lower-grade Chinese molded or extruded graphite (Cheaper, but purity and uniformity may be insufficient for pBN.)
- Qualified makers: unknown

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | USA | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co. | China | SSE:600516 | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | not_checked |  |  |
| Chengdu Carbon | China | unknown | unknown | not_checked |  |  |
| Bay Carbon / Americarb / Calcarb |  | private | unknown | not_checked |  |  |
| Graphite India Limited | India | NSE:GRAPHITE | unknown | drop |  |  |

### L5 High-purity graphite hot zones, heaters and insulation (`hot-zone-graphite-insulation`)

- Constraint: Not researched; no source read.
- Substitution: C/C composite heaters, baffles and fasteners instead of monolithic graphite (Already used where life matters; higher cost, same carbon supplier base.); Refractory-metal (Mo, W, Ta) heaters and multi-layer metal reflective shields (all-metal hot zone) (Feasible and used in some furnaces; costlier, different gradient, needs redesign and re-qualification.); Ceramic (SiC, MoSi2) or metal-wire multi-zone resistance heaters (Moderate for InP/GaAs temperatures; needs furnace redesign.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged | Largest isostatic graphite maker by reported share (about 16%, hypothesis). |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | Xetra:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged | Third by reported share (about 10%). |  |
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| Fangda Carbon New Material Co., Ltd. | China | SSE:600516 | unknown | keep_flagged |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | keep_flagged |  |  |
| Morgan Advanced Materials plc | UK | LSE:MGAM | unknown | keep_flagged |  |  |
| Nippon Carbon Co., Ltd. | Japan | TSE:5302 | unknown | keep_flagged |  |  |
| Kureha Corporation | Japan | TSE:4023 | unknown | keep_flagged |  |  |
| Hunan Boyun New Materials | China | SZSE:002297 | unknown | keep_flagged |  |  |
| Schunk Carbon Technology / Schunk Xycarb | Germany/Netherlands | private | unknown | not_checked |  |  |
| Calcarb / Americarb / Bay Carbon | UK/US | private | unknown | not_checked |  |  |

### L5 4N-5N crude indium from zinc smelting residues (`indium-4n-crude-feed`)

- Constraint: Parent record (source: engine map; not re-verified here).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Korea Zinc | South Korea | KRX:010130 | unknown | not_checked |  |  |
| Young Poong Corp. (Seokpo smelter) | South Korea | KRX:000670 | unknown | not_checked |  |  |

### L5 Electrolysis and acid-leach refining lines for indium reclaim (`indium-electrolytic-refining-equipment`)

- Constraint: Not researched; standard hydrometallurgy.
- Substitution: Pyrometallurgical or vacuum-distillation recovery of In-Sn alloy (Feasible for alloy scrap; ITO oxide scrap is normally leached.); Buying primary indium from zinc smelters instead of reclaiming (Possible but primary supply is by-product limited and China export controls tightened.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Mitsui Mining & Smelting |  | TSE:5706 | unknown | drop |  |  |
| Sumitomo Metal Mining |  | TSE:5713 | unknown | drop |  |  |
| Metso (Outotec) |  | Nasdaq Helsinki:METSO | unknown | drop |  |  |
| Andritz |  | Vienna:ANDR | unknown | drop |  |  |

### L5 InP edge-emitting and EML lasers (`inp-laser-chips-eml`)

- Constraint: Yole: 200G/lane EML shortage controlled by Coherent and Lumentum gates 1.6T volume in 2026 (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Applied Optoelectronics (in-house) | US | NASDAQ:AAOI | unknown | not_checked |  |  |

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

### L5 Silicon photonics PICs and DSPs (`inp-silicon-photonics-chips`)

- Constraint: Not examined in this pass; see parent transceiver node.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Intel (300mm InP-on-Si photonics) | US | NASDAQ:INTC | unknown | not_checked |  |  |

### L5 ITO target manufacturing and display sputtering fabs (source of scrap) (`ito-target-makers-scrap-supply`)

- Constraint: Scrap volume follows display ITO consumption, not photonics demand; fungible 4N indium.
- Substitution: Primary indium from zinc smelter by-products (Teck, Korea Zinc, Chinese smelters) (High. Primary indium is the main feed; scrap is a supplement.); Other recycled indium from LCD panel glass, solder and CIGS/InP wafer scrap (Moderate; smaller or diffuse streams.)
- Qualified makers: Unknown
- Concentration: Korea, China, Japan and Taiwan held over 90% of ITO target consumption in 2018 per a market-report listing (hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SCI Engineered Materials, Inc. | US | OTC:SCIA | unknown | keep |  |  |
| Mitsui Mining & Smelting | Japan | TSE:5706 | unknown | keep_flagged |  |  |
| JX Advanced Metals | Japan | TSE:5016 | unknown | keep_flagged |  |  |
| Tosoh Corp (Tosoh SMD) | Japan | TSE:4042 | unknown | keep_flagged |  |  |
| Umicore | Belgium | Euronext Brussels:UMI | unknown | keep_flagged |  |  |
| Corning (Samsung Corning Advanced Glass JV) | US/Korea | NYSE:GLW | unknown | keep_flagged |  |  |
| Longhua Technology Group | China | SZSE:300263 | unknown | keep_flagged |  |  |
| Oulai New Materials | China | STAR:688530 | unknown | keep_flagged |  |  |
| Asia Material (Rongbai/Asia Materials) | China | SZSE:300706 | unknown | keep_flagged |  |  |
| Vital Materials (Guangdong Vital / Xianda) | China | SSE:600641 | unknown | drop |  |  |

### L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) (`mocvd-gas-delivery-mfc`)

- Constraint: Ultra Clean (UCTT) makes gas delivery systems (10-K); no shortage evidence found for MOCVD specifically.
- Substitution: Pressure-based or Ichor-style advanced flow controllers instead of thermal MFCs (Feasible; Ichor patents an AFC to replace MFCs in fluid delivery.); Reactor OEM in-house gas cabinets (Already common; Aixtron and Veeco integrate)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Ultra Clean Holdings | US | NASDAQ:UCTT | unknown | keep |  |  |
| Ichor Holdings | US | NASDAQ:ICHR | unknown | keep |  |  |
| MKS Inc (incl. Brooks) | US | NASDAQ:MKSI | unknown | keep_flagged |  |  |
| Horiba (STEC) | Japan | TSE:6856 | unknown | keep_flagged |  |  |
| Fujikin | Japan | TSE:6405 | unknown | keep_flagged |  |  |
| Beijing Sevenstar Flow | China | subsidiary | unknown | keep_flagged |  |  |
| Bronkhorst | Netherlands | private | unknown | not_checked |  |  |
| CVD Equipment Corp | US | NASDAQ:CVV | unknown | keep_flagged |  |  |
| Lintec | Japan | TSE:7966 | unknown | drop |  |  |

### L5 In-situ reflectance, curvature and temperature metrology for MOCVD (`mocvd-insitu-metrology`)

- Constraint: Not researched; no search budget left.
- Substitution: Run without in-situ tools, using ex-situ XRD, photoluminescence and thickness tests after each run, plus reactor-maker built-in pyrometers (Feasible but slower, with more test wafers and lower yield. Not a hard substitute for production control of laser epi.); In-house sensors built by reactor makers (Aixtron, Veeco) or by large epi houses (Partly feasible; reactor makers already do this for basic pyrometry.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| LayTec AG | Germany (Berlin) | private | unknown | not_checked | Leading independent vendor |  |
| k-Space Associates | USA (Michigan) | private | unknown | not_checked |  |  |
| Aixtron SE (in-house pyrometry and reflectance option, with LayTec OEM) | Germany | Xetra:AIXA | unknown | keep_flagged |  |  |
| Veeco Instruments | USA | NASDAQ:VECO | unknown | drop |  |  |

### L5 Quartzware, showerheads and reactor liners (`mocvd-quartzware-showerheads`)

- Constraint: Not researched with evidence; no search budget left.
- Substitution: CVD-SiC or SiC-coated graphite and molybdenum liners/showerheads in place of quartz (Already used in many designs; choice is reactor-specific, not a free substitution); Reactor OEM in-house or aftermarket parts versus third-party (Feasible after requalification)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aixtron SE (in-house showerheads and quartz parts) | Germany | XETRA:AIXA | unknown | keep_flagged |  |  |
| Ferrotec Holdings (Ferrotec Quartz) | Japan | TSE:6890 | unknown | keep_flagged |  |  |
| Heraeus Covantics / Heraeus Quarzglas | Germany | private | unknown | not_checked |  |  |
| Momentive Technologies (Quartz) | US | private | unknown | not_checked |  |  |
| Tosoh Corp (Tosoh Quartz) | Japan | TSE:4042 | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical (Shin-Etsu Quartz) | Japan | TSE:4063 | unknown | not_checked |  |  |
| Jiangsu Pacific Quartz | China | SSE:603688 | unknown | not_checked |  |  |
| Hubei Feilihua Quartz Glass | China | SZSE:300395 | unknown | not_checked |  |  |
| WONIK QnC | Korea | KOSDAQ:074600 | unknown | not_checked |  |  |
| Xiamen Innovacera | China | private | unknown | not_checked |  |  |
| Tuguan Semiconductor | China | unknown | unknown | not_checked |  |  |
| Semicorex | China | unknown | unknown | not_checked |  |  |
| Veeco Instruments (in-house flowflange/parts) | US | NASDAQ:VECO | unknown | drop |  |  |

### L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust (`mocvd-vacuum-and-abatement`)

- Constraint: Not researched.
- Substitution: Dry-bed adsorption versus burn-wet or wet scrubbing for hydrides (Interchangeable design choice by gas and site; dry-bed is common for arsine/phosphine because it leaves solid waste and no liquid arsenic stream.); Central abatement shared by several reactors instead of point of use (Feasible for multi-tool epi fabs, with higher line-length safety risk.); Oil-sealed or liquid-ring pumps (Used at older or low-cost sites; poor for hydride service because of contamination and a toxic waste fluid.)
- Qualified makers: unknown
- Concentration: Top five abatement vendors hold over 60% share (market-report snippet, hypothesis); Edwards and Ebara lead.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Edwards Vacuum | UK/Sweden | subsidiary | unknown | keep | leader |  |
| Leybold | Germany | subsidiary | unknown | keep_flagged | challenger |  |
| CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) | Germany | subsidiary | unknown | keep_flagged | challenger |  |
| Ebara Corporation | Japan | Tokyo Stock Exchange:6361 | unknown | keep_flagged | leader |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) | Germany | private | unknown | not_checked | major |  |
| ULVAC, Inc. | Japan | Tokyo Stock Exchange:6728 | unknown | keep_flagged | challenger |  |
| GST (Global Standard Technology) | South Korea | KOSDAQ:083450 | unknown | keep_flagged | major in abatement |  |
| Kashiyama Industries | Japan | private | unknown | not_checked | challenger |  |
| Kanken Techno | Japan | unknown | unknown | not_checked |  |  |
| Japan Pionics (Taiyo Nippon Sanso) | Japan | subsidiary | unknown | keep_flagged |  |  |
| DAS Environmental Expert | Germany/Korea | private | unknown | not_checked |  |  |

### L5 Pyrolytic boron nitride crucibles and effusion cells for MBE (`pbn-crucibles-effusion-cells`)

- Constraint: AXT 10-Q says one of its consolidated companies produces pBN crucibles used in MOCVD and MBE reactors (verified). Scale and share unknown.
- Substitution: Graphite or quartz crucibles for some melts (Poor for MBE group-III sources (contamination, reactivity with Ga/Al). Quartz is used for some GaAs/InP growth but not for high-purity MBE.); Alumina, sintered hBN or tantalum/PG-coated crucibles (Possible for some metals (Al, Ga with alumina) but contamination or lifetime is worse; pBN remains the standard.)
- Qualified makers: unknown
- Concentration: Unknown; fragmented niche with captive supply at substrate makers

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (via consolidated Beijing BoYu Semiconductor Vessel Craftwork Technology) | US/China | Nasdaq:AXTI | unknown | not_checked | Captive plus merchant; scale unknown |  |
| Riber | France | Euronext Growth Paris:RIB | unknown | keep_flagged | MBE tool maker with own cells |  |
| Veeco Instruments (MBE effusion cells; Chorus unibody crucible lineage) | US | Nasdaq:VECO | unknown | keep_flagged | Leading MBE cell supplier |  |
| Kennametal (Sintec Ceramics, PBN components) | US/Germany | NYSE:KMT | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Momentive Technologies (Boralectric PBN) | US | private | unknown | not_checked |  |  |
| INNOVACERA | China | private | unknown | not_checked |  |  |
| Henze Boron Nitride, CreaTec Fischer, Dr. Eberl MBE-Komponenten, SVT Associates, Sumitomo Electric (in-house) |  | unknown | unknown | not_checked |  |  |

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

### L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification (`zone-refining-sublimation-equipment`)

- Constraint: Not researched; AXT cites quartz tubing as single/limited-source input.
- Substitution: Chemical routes (AsCl3 distillation then hydrogen reduction, or phosphine/arsine purification) instead of or in addition to sublimation (Used in practice for 7N arsenic per a 2026 paper, but it needs its own corrosion-resistant ware.); Metal-contact-free ware other than quartz, such as pBN or graphite (pBN is already used; graphite adds carbon, so partial only.)
- Qualified makers: unknown
- Concentration: Unknown. Quartz tubing is described as limited-source by AXT.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Heraeus |  | private | unknown | not_checked |  |  |
| Momentive Technologies |  | private | unknown | not_checked |  |  |
| AXT Inc (in-house, via Beijing BoYu Semiconductor Vessel Craftwork and raw-material subsidiaries) |  | Nasdaq:AXTI | unknown | drop |  |  |
| Ferrotec Holdings (Ferrotec Quartz) |  | TSE:6890 | unknown | drop |  |  |
| PVA TePla AG |  | XETRA:TPE | unknown | drop |  |  |

### L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite (`cip-presses-graphite-forming`)

- Constraint: Isostatic graphite expansion takes years (Toyo Tanso Takuma expansion from 2018 to H2 2024, press report); equipment vendors not identified.
- Substitution: Vibration or die moulding and extrusion (gives coarser, anisotropic graphite) (Low for MOCVD-grade; extruded graphite lacks the isotropy and fine grain needed.); In-house furnace construction by the graphite maker (Common for graphitization furnaces; reduces vendor dependence.); Buying finished blocks from Chinese producers instead of expanding (Possible for lower grades; semiconductor grade qualification is slow.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Nikkiso Co. | Japan | TSE:6376 | unknown | keep_flagged |  |  |
| Quintus Technologies |  | private | unknown | not_checked |  |  |
| Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden, Fangda Carbon (in-house furnace builders) |  | public | unknown | drop |  |  |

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

### L6 6N-7N red/yellow phosphorus (`high-purity-phosphorus-6n-7n`)

- Constraint: No SEC or web evidence found on shortage or makers; searches returned nothing.
- Substitution: Phosphine-based growth routes or phosphorus-injection synthesis from lower-grade phosphorus plus in-house purification (Possible for vertically integrated players (AXT has in-house raw-material subsidiaries) but not a drop-in substitute; unverified.); Other substrate materials (GaAs, silicon photonics with external CW InP lasers) (Silicon photonics reduces but does not remove InP use because the light source is still InP; no substitute for the phosphorus itself.)
- Qualified makers: unknown
- Concentration: Reportedly Japanese duopoly (Nippon Chemical Industrial, RASA) over 80% share per one secondary Chinese source; Chinese entrants emerging. Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Nippon Chemical Industrial Co., Ltd. | Japan | TSE:4092 | unknown | keep_flagged | Leader |  |
| RASA Industries | Japan | TSE:4022 (unverified from memory) | unknown | keep_flagged |  |  |
| Hubei Xingfa Chemicals | China | SSE:600141 | unknown | keep_flagged |  |  |
| Caijian Technology | China | unknown | unknown | not_checked |  |  |
| Weidun / Guangdong Xiandao (as named in article) | China | unknown | unknown | not_checked |  |  |
| Sichuan Western Minmetals (and other Chinese refiners) | China | private | unknown | not_checked |  |  |
| AXT Inc (raw-material subsidiaries, captive) | US/China | Nasdaq:AXTI | unknown | drop |  |  |

### L6 High-pressure InP synthesis furnaces (`inp-polycrystal-synthesis-furnaces`)

- Constraint: PVA TePla synthesis systems reportedly in order book Q1 2026 (engine context); no lead time or other maker found.
- Substitution: In-house synthesis (substrate makers build their own, as AXT's raw-material subsidiaries and Sumitomo Electric reportedly do) or in-situ synthesis inside the LEC puller. (Feasible but not a way around the equipment need. It means building or buying the same class of tool. Source: engine context only.); Buying finished polycrystal or indium-phosphorus melt from third parties. (Limited by merchant polycrystal capacity, which is the constraint itself.)
- Qualified makers: unknown
- Concentration: Appears highly concentrated (PVA TePla the only named merchant maker), but this rests on thin evidence.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG | Germany | XETRA:TPE.DE | unknown | keep_flagged |  |  |

### L6 pBN crucibles and B2O3 encapsulant (`pbn-crucibles-b2o3`)

- Constraint: AXT 10-Q says its subsidiaries sell pBN crucibles and B2O3; supplier concentration not researched.
- Substitution: Quartz (fused silica) crucibles or graphite crucibles with BN coating (Quartz is used in some GaAs VGF/Bridgman growth but silicon contamination is a problem for semi-insulating or InP growth; pBN is the standard for LEC and VGF InP. Low feasibility for InP. Hypothesis from knowledge.); Hot-pressed BN or AlN crucibles (Lower purity and density than pBN; contamination and wetting; limited use. Hypothesis.); No substitute for B2O3 as encapsulant in LEC InP; VGF/VB growth methods avoid LEC encapsulant but still use pBN crucibles and B2O3 at the melt (Method change would need requalification of crystal quality. Hypothesis.)
- Qualified makers: unknown
- Concentration: Not determined; only AXT verified as a public maker with open-market sales.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (via consolidated Chinese raw-material subsidiaries, incl. Beijing BoYu Semiconductor Vessel Craftwork Technology) | US (operations in China) | Nasdaq:AXTI | unknown | not_checked |  |  |
| Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products) | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Momentive Technologies (pBN under the former GE Advanced Ceramics line) |  | private | unknown | not_checked |  |  |
| Xiamen Innovacera Advanced Materials | China | private | unknown | not_checked |  |  |
| SA Materials (vendor) |  | unknown | unknown | not_checked |  |  |
| CG Material |  | private | unknown | not_checked |  |  |
| AXT Inc (Tongmei and raw-material affiliates) | US/China | NASDAQ:AXTI | unknown | not_checked |  |  |
| Denka Co., Ltd. | Japan | TSE:4061 | unknown | drop |  |  |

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

### L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces (`furnace-hot-zone-graphite-insulation`)

- Constraint: Not researched; furnaces need isostatic graphite and carbon felt
- Substitution: Carbon-carbon composite heaters and shields (Feasible for long-life parts, costly); Refractory metal (molybdenum, tungsten) hot zones (Used in metal hot zones but not for carbon-rich or very high temperature processes)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| Entegris, Inc. (POCO Graphite) | US | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Fangda Carbon New Material | China | SSE:600516 | unknown | keep_flagged |  |  |
| Schunk Carbon Technology / Schunk Xycarb | Germany | private | unknown | not_checked |  |  |

### L7 Vacuum pumps, halogen gas handling and scrubbers (`furnace-vacuum-pumps-gas-scrubbing`)

- Constraint: Not researched
- Substitution: Liquid-ring or oil-sealed rotary vane pumps with chemical traps (High for lower-purity coating furnaces; common in graphite furnaces, but cross-contamination and oil waste are drawbacks.); Chinese or Korean domestic dry pumps and scrubbers (Zhongke Keyi, GST, others) (High for non-leading-edge use; already offered at lower prices.); Open-loop caustic or water wet scrubbers instead of burn-wet units (High for HCl-only exhaust.)
- Qualified makers: unknown
- Concentration: Top five abatement vendors reportedly over 60% share (industry-report snippet, hypothesis).

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | Sweden/UK | Nasdaq Stockholm:ATCO-A | unknown | keep_flagged |  |  |
| Ebara Corporation | Japan | TSE:6361 | unknown | keep_flagged |  |  |
| ULVAC Inc | Japan | TSE:6728 | unknown | keep_flagged |  |  |
| GST (Global Standard Technology) | South Korea | KOSDAQ:083450 | unknown | keep_flagged |  |  |
| Busch Group (incl. Pfeiffer Vacuum Technology) | Germany | private | unknown | not_checked |  |  |
| Kashiyama Industries | Japan | private | unknown | not_checked |  |  |
| Beijing Zhongke Keyi | China | unknown | unknown | not_checked |  |  |
| Hanbell Precise Machinery | Taiwan | TWSE:8478 | unknown | drop |  |  |

### L7 Fine calcined coke filler and coal-tar/petroleum pitch binder (`graphite-calcined-coke-pitch-binder`)

- Constraint: Not researched; premium grades come from few producers
- Substitution: In-house or captive coke/pitch (graphite makers own supply) (Already common among top makers); Mesophase or synthetic pitch, Chinese coke/pitch (Possible for non-critical grades; premium purity unproven)
- Qualified makers: unknown

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Koppers Holdings Inc. |  | NYSE:KOP | unknown | keep |  |  |
| GrafTech International |  | NYSE:EAF | unknown | keep_flagged |  |  |
| Phillips 66 |  | NYSE:PSX | unknown | keep_flagged |  |  |
| Rain Carbon Inc. (Rain Industries) |  | NSE:RAIN | unknown | keep_flagged |  |  |
| Himadri Speciality Chemical |  | NSE:HSCL | unknown | keep_flagged |  |  |
| Mitsubishi Chemical Group |  | TSE:4188 | unknown | keep_flagged |  |  |
| Nippon Steel Chemical & Material (Nippon Steel) |  | subsidiary | unknown | keep_flagged |  |  |
| JFE Chemical (JFE Holdings) |  | subsidiary | unknown | keep_flagged |  |  |
| ENEOS Holdings |  | TSE:5020 | unknown | keep_flagged |  |  |
| POSCO Future M |  | KRX:003670 | unknown | keep_flagged |  |  |
| China Steel Chemical Corp |  | TWSE:1723 | unknown | keep_flagged |  |  |
| Baosteel Chemical / Shanxi and Shandong Chinese coke and pitch makers |  | unknown | unknown | not_checked |  |  |
| Epsilon Carbon (Epsilon Advanced Materials) |  | private | unknown | not_checked |  |  |
| Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden (captive) |  | public | unknown | drop |  |  |

### L7 Large cold isostatic presses (CIP) (`graphite-cip-presses`)

- Constraint: Few large-vessel makers; not verified
- Substitution: Vibration moulding or extrusion (Low: gives anisotropic graphite, not isostatic grade.); Smaller presses producing smaller blocks (Medium: limits block size and raises waste.)
- Qualified makers: unknown
- Concentration: Quintus is the only large-CIP builder documented here; hypothesis from one search.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Quintus Technologies (incl. Avure lineage) | Sweden | private | unknown | not_checked |  |  |
| Kobe Steel (Kobelco Machinery, isostatic pressing) | Japan | TSE:5406 | unknown | keep_flagged |  |  |
| Chinasun (Chinese CIP maker) | China | private | unknown | not_checked |  |  |

### L7 Halogen purification and graphitization furnaces (`graphite-purification-furnaces`)

- Constraint: Toyo Tanso builds new purification buildings; many makers build in-house. Not verified
- Substitution: Buy purified graphite from outside makers instead of owning furnaces (Possible but the same capacity bottleneck sits at the graphite makers.); Alternative purification (thermal-only high-temperature vacuum purification, or CVD SiC/TaC coatings that seal impurities) (Partial; coatings reduce but do not remove need for low-ash base graphite.)
- Qualified makers: unknown
- Concentration: Unknown; in-house builds by the few semiconductor-graphite makers dominate, plus a fragmented Chinese merchant market.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| SECO/WARWICK | Poland | WSE:SWG | unknown | keep_flagged |  |  |
| IHI Machinery and Furnace | Japan | subsidiary | unknown | keep_flagged |  |  |
| Linn High Therm GmbH | Germany | private | unknown | not_checked |  |  |
| Centorr Vacuum Industries | US | private | unknown | not_checked |  |  |
| Chinese furnace builders (Jiangsu, Hunan, Henan; e.g. Advanced Corporation for Materials & Equipments) | China | private | unknown | not_checked |  |  |
| Toyo Tanso (in-house) | Japan | TSE:5310 | unknown | drop |  |  |
| NOVONIX (own proprietary continuous induction furnace; not a seller) | Australia | ASX/NASDAQ:NVX | unknown | drop |  |  |

### L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis (`high-pressure-vessels-forgings`)

- Constraint: Not researched. No evidence found.
- Substitution: Buy polycrystalline InP charge from merchant makers instead of synthesizing in-house (Feasible but moves the vessel need to the merchant maker); Quartz ampoule sealed synthesis (no large vessel), as in smaller-scale synthesis (Limited charge size; hypothesis from general knowledge)
- Qualified makers: Unknown
- Concentration: Unknown; probably a handful of furnace integrators (PVA TePla named) with outsourced shells. Hypothesis.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| PVA TePla AG | Germany | Xetra:TPE | unknown | keep_flagged |  |  |
| Heraeus Conamic / Covantics | Germany | private | unknown | not_checked |  |  |
| AXT Inc (Tongmei subsidiaries) | US/China | Nasdaq:AXTI | unknown | drop |  |  |
| Ferrotec Holdings (Ferrotec Quartz) | Japan | TSE:6890 | unknown | drop |  |  |
| Japan Steel Works | Japan | TSE:5631 | unknown | drop |  |  |

### L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal (`indium-purification-equipment`)

- Constraint: Not researched; makers not identified within the search budget.
- Substitution: Buying already-refined 6N indium from Indium Corporation, Dowa or Chinese refiners instead of building purification (Feasible but supply is tight; 6N price rose from about 388 to 600 USD/kg Dec 2025 to Feb 2026 per the parent record.); Chemical or electro-refining only, without zone refining (Reaches about 5N-6N; 7N generally needs zone refining or distillation (a 2024 paper reports vacuum distillation plus zone refining for 7N).)
- Qualified makers: Unknown; equipment is mostly captive and custom-built
- Concentration: Unknown; no merchant market identified

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| ULVAC, Inc. | Japan | TSE:6728 | unknown | keep_flagged |  |  |
| PVA TePla AG | Germany | XETRA:TPE | unknown | keep_flagged |  |  |
| Indium Corporation | US | private | unknown | not_checked |  |  |
| Runjing Lab (Made-in-China supplier) | China | private | unknown | not_checked |  |  |
| Dowa Holdings (Dowa Electronics Materials) | Japan | TSE:5714 | unknown | drop |  |  |

### L7 PBN crucibles and high-purity graphite hot-zone parts (`pbn-crucibles-graphite`)

- Constraint: Not researched in this pass.
- Substitution: Quartz (fused silica) crucibles and boats for GaAs/horizontal-Bridgman growth (Used for some GaAs/other growth but silicon contamination and wetting make it unsuitable for high-purity InP LEC/VGF; low feasibility for InP.); Hot-pressed hexagonal boron nitride or alumina/graphite crucibles (Lower purity, porous; not accepted for semi-insulating compound crystals; low.); Molybdenum/tungsten hot zones in place of graphite heaters (Used in some vacuum furnaces; not generally in CVD pBN or crystal growers designed around graphite; low-medium.)

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (Tongmei, Beijing Boyu pBN unit) |  | NASDAQ:AXTI | unknown | keep | Merchant pBN seller and captive user |  |
| Entegris (POCO Graphite) |  | NASDAQ:ENTG | unknown | keep_flagged |  |  |
| Toyo Tanso Co., Ltd. | Japan | TSE:5310 | unknown | keep_flagged |  |  |
| Tokai Carbon Co., Ltd. | Japan | TSE:5301 | unknown | keep_flagged |  |  |
| Ibiden Co., Ltd. | Japan | TSE:4062 | unknown | keep_flagged |  |  |
| Mersen S.A. | France | Euronext Paris:MRN | unknown | keep_flagged |  |  |
| SGL Carbon SE | Germany | XETRA:SGL | unknown | keep_flagged |  |  |
| Fangda Carbon New Material | China | SSE:600516 | unknown | keep_flagged |  |  |
| Shin-Etsu Chemical | Japan | TSE:4063 | unknown | keep_flagged |  |  |
| Sumitomo Electric Industries | Japan | TSE:5802 | unknown | keep_flagged |  |  |
| Hankook Carbon | Korea | KOSPI:017960 | unknown | keep_flagged |  |  |
| Momentive Technologies (Boralloy PBN) |  | private | unknown | not_checked |  |  |
| Kennametal (Henze Boron Nitride Products) |  | NYSE:KMT | unknown | keep_flagged |  |  |
| Schunk Carbon Technology / Bay Carbon / Americarb / Calcarb / ZYP Coatings / Stanford Advanced Materials |  | private | unknown | not_checked |  |  |
| Dongfang Tanso (Dongfang Carbon) | China | Beijing Stock Exchange:832175 | unknown | drop |  |  |
| Mitsubishi Chemical Group | Japan | TSE:4188 | unknown | drop |  |  |

## Researched nodes: ten attributes

Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), management_projection (the company's own target), hypothesis (anything else), unknown (not found).

### L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules (`cpo-optical-engines`)

Claims by class: verified 5, management_projection 1, hypothesis 9 | priority high

1. **Product**: A CPO optical engine is a silicon-photonics chip (modulators, waveguides, photodetectors) with its electronic driver/receiver chips (TIA, driver), bonded in the same package as, or beside, a switch ASIC or accelerator. In 2026 products use 200G/lane (1.6T per engine, 3.2T next). Fibre attaches via fibre array units (FAU) with micro-lenses and detachable connectors. Light comes from a separate external laser source: a pluggable (ELSFP-style) or blade module with up to ~8 high-power (hundreds of mW) CW InP DFB lasers, with polarization-maintaining fibre out. Reference parts: Nvidia Quantum-X / Spectrum-X Photonics (TSMC COUPE engine) and Broadcom Bailly/Davisson 51.2T/102.4T CPO.
2. **Demand growth to 2030**: Not quantified by a primary source. Direction: CPO moves from engineering ramps in 2026 to meaningful volume in 2027. Himax guides that 2027 CPO shipments significantly exceed 2026; industry sources (SemiAnalysis, Futurum, Digitimes) project CPO ports as a rising share of 1.6T/3.2T scale-out and scale-up links by 2028-2030. (Company statements establish direction only. A 2030 unit forecast was not found in a primary source and is not invented here.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1342338/000117184326005288/exh_991.htm>
3. **Makers**: 20 makers: 6 keep, 10 keep_flagged, 4 not_checked; listed: Coherent Corp. (NYSE:COHR), POET Technologies Inc. (Nasdaq / TSXV:POET), NVIDIA (Nasdaq:NVDA), Broadcom (Nasdaq:AVGO), TSMC (COUPE) (TWSE / NYSE:2330.TW / TSM), Lumentum Holdings (Nasdaq:LITE)
4. **Capacity**: Unknown in units. Qualitative: Lumentum says CPO-related high-power laser wafer fabs are almost fully booked (reported by Digitimes, 40% of expansion complete, 20% more planned); Coherent orders booked through 2026 and much of 2027-28 (press). (No primary-source engine or ELS unit capacity found.) [hypothesis] <https://apps.digitimes.com/news/a20260304PD202/news_a20260304pd202.html.html>
5. **Capacity expansions**: Coherent; Nvidia bought $2B of Coherent stock at $256.80 per share (7,788,161 shares) to support R&D, capacity expansion and US manufacturing; collaboration gives Nvidia access to five more Coherent CPO product families; capex $2B equity from Nvidia; 2026-03; announced [verified] <https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm>; GlobalFoundries; Expanded multi-year agreement with Marvell for SiGe capacity at Burlington, VT for pluggables, NPO and CPO; 2026-09; announced [verified] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm>; Tower Semiconductor; Ramping 1.6Tb/s silicon photonics platform; prototyping 3.2Tb/s and CPO; 2026; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm>; UMC; Licensed imec iSiPP300 silicon photonics process (CPO-compatible) to build its SiPh roadmap; 2025-12; announced [verified] <https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm>; Suzhou TFC Optical (300394.SZ); CPO FAU and ELS products in delivery; passive line expanding; Thailand site ramping, Jiangxi phase 2 building in use, Suzhou HQ/super-factory partial use from 2027; 2026-2027; under_construction [hypothesis] <https://uanalyze.com.tw/articles/8331255940>
6. **Qualification and lead times**: Platform-level co-design with the switch/accelerator vendor (Nvidia, Broadcom, Marvell, AMD, Celestica/hyperscaler programs): known-good-die test at wafer level, fibre attach and connector reliability, laser reliability and hot-swap ELS, thermal cycling and telemetry integration, plus qualification of the packaging line (TSMC COUPE, OSAT). Qualification is per customer platform and typically multi-quarter. 2026 is described as a validation year.; lead time Map record: equipment and qualified component lead times of 3-4 months; Taiwan tool vendors adding shifts (TrendForce). Customer platform qualification is multi-quarter (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/1039399/000103939926000040/ex9901-earningsreleasexq326.htm>
7. **Substitutes**: High-density 1.6T/3.2T pluggable transceivers (EML/SiPh) and LPO/LRO: High near-term; pluggables remain the bulk of 2026-27 volume. Serviceability advantage; higher power per bit. [hypothesis]; Near-packaged optics (NPO) on a substrate/board next to the ASIC: Moderate; intermediate step, pursued by Marvell, Celestica, Chinese module makers; same lasers/SiPh. [hypothesis]; Active electrical cables / copper for short scale-up links (Credo, Marvell): High within rack; limits to about 2-3 m at 200G/lane. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CPO and optical circuit switch laser demand drives Lumentum; CPO lasers fabs near fully booked; Nvidia equity investment to secure capacity [verified] <https://www.sec.gov/Archives/edgar/data/1633978/000162828026030530/lite_ex991xq3fy26.htm>; Shortage: Nvidia invested $2B in Coherent (customer investment to secure laser/CPO capacity); press reports a matching $2B in Lumentum [verified] <https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm>; Shortage: TFC reported material shortages limiting active-line utilisation in H1 2026, easing from Q3 [hypothesis] <https://uanalyze.com.tw/articles/8331255940>; Pricing: Laser and CPO component suppliers (Coherent, Lumentum) have orders booked into 2027-28 and customer-funded capacity; pricing power sits with the laser/packaging layer rather than the engine integrator. No price-increase figure found. [hypothesis] <https://futurumgroup.com/insights/coherent-photonlink-raises-its-tam-to-90-billion-will-bundling-win-cpo>
9. **Inputs (suppliers to the makers)**: High-power CW InP DFB lasers (component; constrained: yes); Silicon photonics PICs and foundry capacity (component; constrained: yes); Fiber array units (FAU) (component; constrained: yes); TIAs and drivers (component; constrained: unknown); Micro-optics lenses (component; constrained: unknown); CoWoS-class / COUPE advanced packaging (process; constrained: yes)
10. **Expansion equipment**: CPO wafer and package test (probers, ATE, optical alignment) (equipment; constrained: unknown); Precision die/fibre alignment and bonding tools (equipment; constrained: unknown)

### L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) (`fiber-cabling-connectivity`)

Claims by class: verified 2, management_projection 2, hypothesis 8, unknown 1 | priority high

1. **Product**: Bend-insensitive single-mode and multimode glass fiber, drawn from preforms and made into high-fiber-count ribbon/rollable-ribbon trunk cables (144 to 6,912 fibers), terminated with multi-fiber connectors: MPO (MT ferrule, 12/16/24 fibers) and very-small-form-factor MMC (TMT ferrule, up to 32 fibers per connector), plus patch cords, cassettes and panels.
2. **Demand growth to 2030**: AI/data-center share of global fibre demand forecast to rise from 18-20% in 2026 to 30-35% in 2027 (TrendForce); fibre shortfall estimated at 180M fibre-km in 2026. No reliable 2030 volume figure found. (Industry-report figures seen only as web-search snippets, not opened; 2030 figure unknown.) [hypothesis] <https://www.trendforce.com/presscenter/news/20261019-13275.html>
3. **Makers**: 21 makers: 2 keep, 15 keep_flagged, 4 not_checked; listed: Optical Cable Corporation (Nasdaq:OCC), Corning Incorporated (NYSE:GLW), Belden Inc. (NYSE:BDC), Amphenol Corporation (NYSE:APH), Bel Fuse Inc. (Nasdaq:BELFA/BELFB), Fujikura Ltd. (TSE:5803)
4. **Capacity**: Unknown in aggregate; no maker-level fibre-km or ferrule-unit capacity found. (Not disclosed in sources reachable within the search budget.) [unknown]
5. **Capacity expansions**: Furukawa Electric (TSE:5801); About JPY 100bn to expand optical fibre and rollable ribbon cable production; adds unknown; capex about JPY 100 billion; phased mass production from 2H FY2028; announced [management_projection] <https://www.tomshardware.com/tech-industry/ai-data-centers-are-consuming-fiber-optic-cable-faster-than-suppliers-can-make-it>; Corning (NYSE:GLW) with Meta; Expansion of optical cable manufacturing in Hickory, NC; adds not disclosed; capex not disclosed; not disclosed; announced [management_projection] <https://www.fierce-network.com/broadband/hyperscalers-flex-fiber-muscle-telcos-watch-supply-lines-shift>; Corning with US Conec; Corning becomes licensee of PRIZM TMT ferrule technology, adding a 32-fibre MMC option, i.e. a second ferrule source; adds n/a; capex n/a; announced Mar 2026; announced [verified] <https://www.corning.com/worldwide/en/about-us/news-events/news-releases/2026/03/corning-expands-ai-data-center-connectivity-portfolio-with-prizm-tmt-technology.html>
6. **Qualification and lead times**: Fibre: ITU G.657.A2/A1 bend-insensitive single-mode and G.652.D, OM4/OM5 multimode, hyperscaler fibre and cable approvals; connectors: IEC 61754-7 (MPO) / MMC, insertion-loss and return-loss grades (Elite/low-loss), ferrule geometry (pitch, hole position, endface angle) at sub-micron tolerance, Telcordia GR-326 reliability, and hyperscaler lot qualification. Ferrule formats TMT/MMC were single-sourced and second sources only arrived in 2026.; lead time Fibre plant: new preform and draw capacity takes about 2 to 3 years (Furukawa plans mass production from 2H FY2028); connector second-source qualification roughly 6 to 18 months (hypothesis). [hypothesis] <https://www.corning.com/worldwide/en/about-us/news-events/news-releases/2026/03/corning-expands-ai-data-center-connectivity-portfolio-with-prizm-tmt-technology.html>
7. **Substitutes**: Multicore fibre and hollow-core fibre: Emerging, not volume-qualified; hollow-core still needs its own preform and draw lines. [hypothesis]; Copper DAC/AEC and active optical cables for short reaches: Already displaces fibre inside racks; cannot cover row-to-row and spine distances. [hypothesis]; Alternate connector formats (MPO vs MMC vs SN-MT, CS): Swappable, but each needs its own ferrule and qualification; the fibre itself has no substitute. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Corning signed long-term supply deals with Meta, NVIDIA, Amazon (OCC management cited these) and a Verizon agreement for 2027-2032, signalling capacity reserved by multi-year contracts. [verified] <https://www.sec.gov/Archives/edgar/data/1000230/000143774926020157/ex_974887.htm>; Shortage: Corning/Meta groundbreaking on expanded optical cable plant in Hickory NC (31 Mar 2026); no completion date disclosed. [hypothesis] <https://www.fierce-network.com/broadband/hyperscalers-flex-fiber-muscle-telcos-watch-supply-lines-shift>; Pricing: Bend-insensitive fibre prices forecast to average over 5x the 2025 level in 2026; shortage to last until at least 2028. [hypothesis] <https://www.trendforce.com/presscenter/news/20261019-13275.html>; Pricing: CRU single-mode fibre price index rose from 88.7 (Nov 2025) to 263.0 (Mar 2026) as preform costs passed through. [hypothesis] <https://www.crugroup.com/en/communities/thought-leadership/2026/optical-fibre-prices-rise-as-preform-availability-tightens/>
9. **Inputs (suppliers to the makers)**: Optical fiber and fiber preform (incl. bend-insensitive single-mode) (component; constrained: yes); Germanium tetrachloride (GeCl4), fiber-optic grade (chemical; constrained: unknown); Precision-moulded MT/TMT ferrule resin (PPS/glass-filled) and zirconia, plus precision mould tooling (component; constrained: yes); UV-curable fibre coating resins and ribbon matrix (chemical; constrained: unknown; terminal: Specialty chemical, minor value share)
10. **Expansion equipment**: Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines (equipment; constrained: unknown)

### L1 Optical circuit switches (OCS) (`optical-circuit-switches`)

Claims by class: verified 1, management_projection 1, hypothesis 4, unknown 1 | priority high

1. **Product**: Fiber-to-fiber all-optical NxN switch chassis (roughly 64x64 up to 320x320 single-mode ports, low insertion loss, millisecond-class reconfiguration, control software and telemetry) built around a MEMS mirror, liquid-crystal or piezo switching core.
2. **Demand growth to 2030**: Market forecast of at least $2.5B by 2029 (Cignal AI) and over $3.5B by 2029 (Marvell, more than 2x 2025). Lumentum OCS revenue exceeded $108M in the quarter ended 26 Sep 2026. (Analyst and vendor figures come from search snippets I could not open. The Lumentum quarterly figure is a verified filing statement.) [hypothesis] <https://www.fibre-systems.com/article/ai-drives-ocs-market-forecast-surge-25bn>
3. **Makers**: 8 makers: 2 keep, 1 keep_flagged, 5 not_checked; listed: Lumentum Holdings Inc. (Nasdaq:LITE), Coherent Corp. (NYSE:COHR), Polatis (HUBER+SUHNER) (SIX:HUBN), Eoptolink (Zhongji-class transceiver maker) (SZSE:300502.SZ), Accelink Technologies (SZSE:002281.SZ)
4. **Capacity**: Unknown. Total and per-maker capacity not disclosed; Lumentum says it is on track for manufacturing expansion over coming quarters. (No capacity figure found in SEC filings or searched sources.) [unknown]
5. **Capacity expansions**: Lumentum; Manufacturing expansion for optical circuit switches; coming quarters from Nov 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm>
6. **Qualification and lead times**: Hyperscaler qualification of port count, insertion loss, switching time, reliability and control software integration; qualification time is long and customer-specific (hypothesis).; lead time unknown [hypothesis]
7. **Substitutes**: Electrical packet switches with more pluggable optics: Fully feasible today and the incumbent approach, but higher power and cost at scale. [hypothesis]; Alternative OCS technologies (liquid crystal, piezo, robotic patch panels): Shipping from a few vendors; same product category rather than a true substitute. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Lumentum reported OCS order backlog above $400M (Feb 2026) and OCS revenue above $108M in the Sep 2026 quarter, with manufacturing expansion needed over coming quarters. [verified] <https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm>
9. **Inputs (suppliers to the makers)**: OCS MEMS mirror arrays and 2D fiber collimator arrays (component; constrained: yes); Fiber arrays (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) (`pluggable-transceivers`)

Claims by class: management_projection 1, hypothesis 7 | priority high

1. **Product**: OSFP or QSFP-DD hot-pluggable module: 800G (8x100G PAM4) and 1.6T (8x200G PAM4); single-mode DR8/DR4/FR4 or multimode SR8/VR (VCSEL); DSP-based or LPO/LRO; reach 50 m to 2 km; AOC has fixed fiber.
2. **Demand growth to 2030**: Steep near term: 1.6T above 10M units in 2026 (Cignal AI via press); LightCounting +120% Ethernet transceiver sales in 2026; POET 20-F cites 11-18% CAGR for 800G transceivers 2027-2033. No reliable 2030 unit figure found. (Analyst and press figures seen as snippets or quoted in a filing.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1437424/000149315226014253/form20-f.htm>
3. **Makers**: 10 makers: 3 keep, 5 keep_flagged, 2 not_checked; listed: Applied Optoelectronics, Inc. (Nasdaq:AAOI), Coherent Corp. (NYSE:COHR), Lumentum Holdings Inc. (Nasdaq:LITE), Zhongji Innolight (SZSE ChiNext:300308.SZ), Eoptolink (SZSE ChiNext:300502.SZ), Accelink Technologies (SZSE:002281.SZ)
4. **Capacity**: Unknown in total. Press: 800G shipments over 15M units in 2025; Innolight about 3M 1.6T units in FY2025; AOI target 500-650k units/month in 2026 (map record, unverified). (Press snippets via one web search; no primary capacity filing for the big Chinese makers.) [hypothesis] <https://www.lightwaveonline.com/home/article/55387778/cignal-ai-says-hyperscaler-investment-is-radically-reshaping-the-optical-components-market>
5. **Capacity expansions**: Applied Optoelectronics; Expanding manufacturing in the U.S., Taiwan and China during 2026-2027 for laser diodes and 800G/1.6T transceivers; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm>
6. **Qualification and lead times**: Hyperscaler (and NVIDIA, switch OEM) qualification of each module SKU: interoperability, reliability (burn-in, Telcordia-type tests), thermal and power limits, supply-chain audit. Laser and DSP choices are locked per design.; lead time Typically several quarters per customer qualification (hypothesis). [hypothesis]
7. **Substitutes**: Co-packaged optics and near-packaged optics replacing switch-side pluggables: From 2027-28; scale-out first, pluggables persist in servers and legacy [hypothesis]; Copper DAC/AEC: Only within a rack or row (under about 3-7 m) [hypothesis]; LPO/LRO: Removes DSP power, not lasers; interoperability limits [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Yole (via press): 200G-per-lane EML supply, controlled by Coherent and Lumentum, is the structural gate for 1.6T volume in 2026; Lumentum reportedly sold out through 2028 (map record) [hypothesis] <https://www.yolegroup.com/product/report/optical-transceivers-for-datacom-and-telecom-2026/>
9. **Inputs (suppliers to the makers)**: InP EML lasers (component; constrained: yes); PAM4 optical DSPs (component; constrained: yes); CW DFB lasers (component; constrained: yes); GaAs VCSELs (component; constrained: unknown); Silicon photonics PICs (component; constrained: unknown); Optical isolators (Faraday rotators) (component; constrained: yes)
10. **Expansion equipment**: Die bonders and active-alignment equipment (equipment; constrained: unknown); Laser burn-in and test systems (equipment; constrained: unknown)

### L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) (`cw-dfb-lasers`)

Claims by class: verified 1, management_projection 1, hypothesis 12 | priority high

1. **Product**: InP DFB laser chip, O-band (~1310 nm, some 1270-1330 nm CWDM), single longitudinal mode, continuous wave. Output ~70 mW (current DR8 SiPh) up to 100-400 mW class for CPO ELS. Wide temperature operation (Coherent 70 mW part: min 70 mW from -5 to 75 C per search snippet). Narrow linewidth and low relative intensity noise, high side-mode suppression, facet-coated, supplied as bare die/chip-on-submount, tested and burned in. Wafers 3-inch to 4-inch, moving to 6-inch InP at Coherent.
2. **Demand growth to 2030**: TrendForce expects combined EML and CW-DFB LD monthly capacity to roughly double to about 50.7 million units in 2026. No clean 2030 CW-only unit forecast was found. Direction: CW demand grows faster than EML because each SiPh module and each CPO port needs one or more CW lasers, and 1.6T/3.2T and CPO raise lasers per link. Veeco's 10-Q cites exponential growth in high-power InP CW laser demand from AI. (Press report of a TrendForce estimate (not read at primary source) plus a primary SEC statement from Veeco on demand direction. No 2030 number found; unknown.) [hypothesis] <https://technews.tw/2026/06/03/ai-data-center-expansion-drives-eml-cw-dfb-ld-monthly-capacity-to-50-7m-by-2026/>
3. **Makers**: 21 makers: 5 keep, 15 keep_flagged, 1 not_checked; listed: Broadcom (NASDAQ:AVGO), Sumitomo Electric Industries (TSE:5802.T), Coherent Corp. (NYSE:COHR), LandMark Optoelectronics (聯亞光電) (TPEx:3081.TWO), LuxNet Corporation (華星光通) (TPEx:4979.TWO), Lumentum Holdings (NASDAQ:LITE)
4. **Capacity**: Combined EML + CW-DFB industry capacity about 50.7 million units per month in 2026 (about 2x prior year), per TrendForce via press; CW-only split not found. Top CW-DFB vendors (Broadcom, Sumitomo Electric, Coherent, LandMark/LuxNet) hold about 74% of CW capacity. Lumentum says it ships more than 30% below customer demand (press). (Secondary reports of TrendForce; primary report not opened. Per-maker unit capacity unknown.) [hypothesis] <https://www.trendforce.com/presscenter/news/20260603-13077.html>
5. **Capacity expansions**: Coherent; 6-inch InP wafer transition; InP output capacity doubled in 2026 and to more than double in 2027 per OFC briefing; developing 400 mW CW-DFB for SiPh and CPO; adds 2x in 2026, more than 2x again 2027 (InP overall, not CW-only); 2026-2027; under_construction [management_projection] <https://www.mouser.in/new/coherent/coherent-70mw-1310nm-cw-dfb-lasers>; Applied Optoelectronics (AAOI); Design-build contract for new facility expansion with LCC3 Solution (8-K exhibit July 2026); AAOI runs in-house InP fab; 2026; announced [verified] <https://www.sec.gov/Archives/edgar/data/1158114/000168316826005221/aaoi_ex1002.htm>; Lumentum; Five InP fabs; expanding; announced combination with Marvell (Nov 2026) to create an AI connectivity leader; 2026; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1633978/000119312526442758/d163169dex992.htm>
6. **Qualification and lead times**: Hyperscaler and module-maker qualification of the die: wavelength, power, RIN, linewidth, kink-free operation over temperature; Telcordia GR-468-style reliability and burn-in (long aging tests, much outsourced); coupling-efficiency compatibility with the customer's SiPh chip. CPO ELS adds NVIDIA/Broadcom platform qualification. Fab must have InP MOCVD, grating lithography and facet-coating lines.; lead time Equipment lead times long (TrendForce via press). Typical new-supplier qualification is 6-18 months (hypothesis, own estimate). New InP fab 18-36 months (hypothesis). [hypothesis] <https://www.trendforce.com/presscenter/news/20260603-13077.html>
7. **Substitutes**: Heterogeneously integrated InP-on-Si lasers (Intel/OpenLight-style, laser inside the photonic chip): Medium-term; still needs InP material, only moves where it is bonded. Lower power than external CW. [hypothesis]; Quantum-dot lasers (GaAs-based, Innolume, QD Laser, Quintessent): Development/early; higher temperature tolerance, not volume-qualified for AI. [hypothesis]; EML-based pluggables (no external CW, laser integrated with modulator): Available and in use for non-SiPh modules, but uses the same InP capacity and is also constrained. [hypothesis]; VCSEL / multimode links, or LPO/linear drive: Only for short reach; does not remove laser need for DR/FR. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: TrendForce: CW ecosystem approaching a capacity crunch; long equipment lead times and burn-in/cutting bottlenecks [hypothesis] <https://technews.tw/2026/06/03/ai-data-center-expansion-drives-eml-cw-dfb-ld-monthly-capacity-to-50-7m-by-2026/>; Shortage: Lumentum CEO says InP shortage will become worse than memory shortage [hypothesis] <https://www.tomshardware.com/tech-industry/semiconductors/lumentum-ceo-says-the-indium-phosphide-shortage-will-become-worse-than-memory>; Shortage: Nvidia reported to have announced $2B investments each in Lumentum and Coherent (March 2026) to secure laser capacity (customer investment); not confirmed from SEC filing in this pass [hypothesis] <https://iconnect007.com/article/147995/ai-boom-sparks-laser-crunch-as-nvidia-tightens-grip-on-supply-chain/147992/ein>; Pricing: Both Lumentum and Coherent reported sold out and requiring up-front cash/prepayment for capacity; Lumentum ships over 30% below demand [hypothesis] <https://iconnect007.com/article/147995/ai-boom-sparks-laser-crunch-as-nvidia-tightens-grip-on-supply-chain/147992/ein>
9. **Inputs (suppliers to the makers)**: InP epitaxial wafers (material; constrained: yes); InP substrates (material; constrained: yes); Laser submounts and ceramic packages (component; constrained: unknown)
10. **Expansion equipment**: Laser burn-in and reliability test (equipment; constrained: yes); MOCVD reactors (equipment; constrained: yes); DFB grating lithography (equipment; constrained: unknown); Facet passivation and coating (equipment; constrained: unknown); InP etch tools (equipment; constrained: unknown)

### L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane (`eml-lasers`)

Claims by class: hypothesis 8, unknown 1 | priority high

1. **Product**: Indium phosphide chip with a DFB laser and an electro-absorption modulator on one die, O-band 1310nm, 100G or 200G PAM4 per lane, supplied as facet-coated, burn-in-screened chips or TOSA-packaged parts; 4 or 8 per 800G/1.6T module.
2. **Demand growth to 2030**: No EML-specific forecast found. Proxy: 800G-and-above transceivers about 24M units 2025 to nearly 63M in 2026 (TrendForce). Each 800G DR8 module needs about 8 EMLs; EML demand growth through 2030 is not quantified here. (Proxy from a search snippet; EML share versus silicon photonics with CW lasers is unknown.) [hypothesis] <https://www.trendforce.com/presscenter/news/20251208-12823.html>
3. **Makers**: 12 makers: 1 keep, 10 keep_flagged, 1 not_checked; listed: Lumentum Holdings (NASDAQ:LITE), Broadcom (NASDAQ:AVGO), Mitsubishi Electric (TSE:6503.T), Coherent Corp. (NYSE:COHR), Sumitomo Electric Industries (TSE:5802.T), Yuanjie Semiconductor Technology (源杰科技) (SSE STAR:688498.SS)
4. **Capacity**: Unknown. Map record says three vendors hold about 72% of supply; no wafer or chip capacity numbers found. (No primary capacity disclosure found in SEC search.) [unknown]
5. **Capacity expansions**: Lumentum; New US 6-inch InP fab, mass production not until mid-2028 (from map record, not re-verified); mid-2028; announced [hypothesis] <https://iconnect007.com/article/147995/ai-boom-sparks-laser-crunch-as-nvidia-tightens-grip-on-supply-chain/147992/ein>
6. **Qualification and lead times**: Hyperscaler and module-maker qualification of chip plus reliability (Telcordia-style burn-in, multi-thousand-hour aging), 200G bandwidth and eye-mask yield; Nvidia-led allocation. Regrowth or butt-joint, grating (e-beam or displacement Talbot) and facet coating steps each need a qualified process.; lead time Beyond 2027 for new orders per TrendForce snippet; new InP fab lines 2-3 years (map record). [hypothesis] <https://www.trendforce.com/presscenter/news/20251208-12823.html>
7. **Substitutes**: Silicon photonics modulators with CW DFB lasers (SiPh plus cw-dfb-lasers): Already the main alternative for hyperscalers facing the shortage; moves the constraint to CW lasers and SiPh foundry capacity. [hypothesis]; VCSELs (GaAs) for short multimode reach: Reach-limited, not a replacement for DR/FR single-mode. [hypothesis]; Thin-film lithium niobate modulators: Later, for 400G per lane; not volume today. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Worldwide EML shortage; Nvidia secured capacity at key suppliers; lead times beyond 2027; buyers shifting to CW laser plus SiPh [hypothesis] <https://www.trendforce.com/presscenter/news/20251208-12823.html>; Shortage: Constraint is qualified high-yield 200G-per-lane capacity, not InP wafers [hypothesis] <https://www.yolegroup.com/strategy-insights/opinion-optical-transceivers-at-the-chokepoint-of-ai-growth-and-supply-chain-constraints/>
9. **Inputs (suppliers to the makers)**: InP epitaxial wafers (MOCVD-grown) (material; constrained: unknown); Indium phosphide substrates (material; constrained: yes)
10. **Expansion equipment**: MOCVD reactors for InP/GaAs photonics (equipment; constrained: unknown); DFB grating lithography (e-beam, displacement Talbot) (equipment; constrained: unknown); Laser facet passivation and coating (equipment; constrained: unknown); Laser burn-in and reliability test (equipment; constrained: unknown)

### L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies (`fiber-arrays-fau`)

Claims by class: management_projection 2, hypothesis 7, unknown 1 | priority high

1. **Product**: Precision fiber array units: V-groove glass (or silicon) substrate plus lid holding 8 to 64+ bare fibers at 127 or 250 micron pitch, polished or angle-polished end face, optionally with lenses or a 2D layout; also MT/TMT ferrule assemblies and fiber shuffles/sea-of-fiber harnesses for CPO. Core pitch error under about 1 micron.
2. **Demand growth to 2030**: Unknown as a number. Directional: TFC says CPO-related FAU/ELS revenue should rise noticeably from 2027; 1.6T pluggables (one FAU each) are ramping through 2026-27. (Company statement relayed in search snippet; no independent unit forecast found. Not checked: LightCounting or Yole FAU unit forecasts.) [management_projection] <https://finance.eastmoney.com/a/202606283785619679.html>
3. **Makers**: 12 makers: 8 keep_flagged, 4 not_checked; listed: Suzhou TFC Optical Communication (天孚通信) (SZSE ChiNext:300394.SZ), Advanced Fiber Resources (光库科技), via subsidiary Agix (SZSE ChiNext:300620.SZ), FOCI Fiber Optic Communications (上詮) (TPEx:3363.TWO), Corning (NYSE:GLW), Henan Shijia Photons (仕佳光子) (SSE STAR:688313.SS), Browave (波若威) (TPEx/TWSE (not confirmed):3163)
4. **Capacity**: Unknown. No unit capacity found for any maker. (Not found in SEC filings or search snippets.) [unknown]
5. **Capacity expansions**: Suzhou TFC Optical Communication (300394.SZ); Thailand plant passive and active lines ramping; Jiangxi phase 2 building in use; Suzhou new HQ and super factory partly in use from 2027; ~210 mu new land in Nanchang (Nov 2026); capex to keep rising; adds unknown; capex unknown; 2026-2027; under_construction [management_projection] <https://finance.eastmoney.com/a/202606283785619679.html>; Largan Precision (3008.TW); Newcomer: automated FA pilot line planned; FAU still at customer sample stage; adds unknown; capex unknown; 2026; announced [hypothesis] <https://www.bnext.com.tw/article/91621/cpo-fa-fau-fiber-array-largan>
6. **Qualification and lead times**: Customer-specific design-in and qualification (Telcordia-type reliability, coupling loss and pitch tolerance, epoxy outgassing). CPO FAUs are qualified with the optical-engine maker. Second-sourcing takes months.; lead time Map record: second-sourcing over months. Not independently verified. [hypothesis] <https://m.163.com/dy/article/LCVO3VGQ05565EU3.html>
7. **Substitutes**: Edge-coupled fiber attached by active alignment and glue (no array unit); grating coupler with free-space lens: Low to medium: lower density and throughput, used in some designs. [hypothesis]; Detachable optical connectors on CPO (MT/MMC) or pluggable ELS: Complement not substitute; still needs an array at the chip. [hypothesis]; Other makers' arrays of the same design: Feasible over months once qualified (second-sourcing is how Agix entered). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: TFC said active-product (1.6T engine) capacity utilization was low in H1 2026 due to individual material shortages, easing from Q3 2026. Passive FAU is not itself reported short. [hypothesis] <https://finance.eastmoney.com/a/202606283785619679.html>; Shortage: Related: fiber supply tight (map record), pricing power for arrays themselves not found. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>
9. **Inputs (suppliers to the makers)**: V-groove glass or silicon substrates and lids (component; constrained: unknown); Single-mode optical fiber (bare, bend-insensitive) (material; constrained: yes); Low-shrink optical epoxy and UV adhesive (chemical; constrained: unknown; terminal: Specialty chemical)
10. **Expansion equipment**: Fiber array assembly, polishing and laser-grooving equipment (equipment; constrained: unknown)
- Import warning: fiber-arrays-fau.substitutes[0]: no class; treated as hypothesis
- Import warning: fiber-arrays-fau.substitutes[1]: no class; treated as hypothesis
- Import warning: fiber-arrays-fau.substitutes[2]: no class; treated as hypothesis

### L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules (`laser-submounts-ceramic-packages`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: AlN (also CuW, SiC, alumina, diamond for extreme cases) laser submounts roughly 0.3-1 mm thick, lapped, with Ti/Pt/Au thin-film metallization and pre-deposited 80Au/20Sn solder (about 3-5 um); plus HTCC or metal-ceramic hermetic packages (butterfly, TO-can, TOSA/ROSA housings) with feedthroughs and windows, Kovar frames, gold-plated.
2. **Demand growth to 2030**: Unknown for this part. It scales with laser-die units (EML/CW DFB) in 800G/1.6T transceivers and external laser sources; a market-report claim that China, Japan and South Korea make over 60% of AlN submounts is the only sizing found. (No filing quantifies submount demand. Laser count per 1.6T module and per CPO ELS grows, but a figure was not found.) [hypothesis] <https://www.intelmarketresearch.com/aln-ceramic-submount-market-37256>
3. **Makers**: 13 makers: 5 keep_flagged, 8 not_checked; listed: Kyocera (TSE:6971), Niterra (NTK Ceratec) (TSE:5334), Maruwa (TSE:5344), Sinopack (Zhongci Electronics, CETC 13th institute) (SZSE:003031), Tong Hsing Electronic (同欣電子) (TPEx:6271 (from memory, unverified)), Vishay Intertechnology (Specialty Thin Film) (NYSE:VSH)
4. **Capacity**: unknown (No maker capacity in submounts or optical HTCC packages found in the sources reachable.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each laser maker qualifies submount and package for flatness, metallization adhesion, AuSn composition and void-free die attach, and Telcordia GR-468 style reliability with hermeticity (helium leak). New suppliers usually need months of sample builds and reliability tests (hypothesis).; lead time unknown [hypothesis] <https://global.kyocera.com/prdct/semicon/semi/fo/submount.html>
7. **Substitutes**: Silicon, glass or alumina submounts for lower-power dies: Feasible for low-power lasers; poor for 300-400 mW CW lasers [hypothesis]; Non-hermetic packaging for SiPh designs: Partly feasible in some designs; ELS and EML TOSA still favor hermetic [hypothesis]; CuW, diamond or SiC carriers: Feasible for highest power at higher cost [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-increase evidence found for submounts or HTCC optical packages; the map's 'tightness' is unconfirmed. [hypothesis] <https://global.kyocera.com/prdct/semicon/semi/fo/submount.html>
9. **Inputs (suppliers to the makers)**: Aluminum nitride powder and sintered AlN substrates (material; constrained: unknown); Gold-tin (80/20) solder and precious metals for deposition (material; constrained: unknown; terminal: Commodity alloy of gold and tin)
10. **Expansion equipment**: PVD/sputtering and dicing equipment for thin-film metallization (equipment; constrained: unknown)

### L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO (`micro-optics-lenses`)

Claims by class: hypothesis 11 | priority medium

1. **Product**: Optical-grade lens components for 1310 nm (and 850 nm for VCSEL) datacom: molded glass aspheres (typically 0.5-3 mm diameter, AR-coated), silicon or fused-silica micro-lens arrays (pitch about 250 microns to match fiber arrays, 4-16 lenses per array), and WLO/imprinted polymer-on-glass lens arrays; tight sag and pitch tolerance (sub-micron to a few microns) and consistency across batches.
2. **Demand growth to 2030**: Strong, unquantified for lenses specifically; follows 800G/1.6T/3.2T module and CPO engine growth. One Chinese think-tank article says each CPO engine needs 8-16 micro-lens arrays; value per lens in CPO reportedly 10x a pluggable lens (headline claim 20 yuan lens sells for 200). (No filing quantifies lens demand. Derived from transceiver unit growth (see parent node) and web claims of a 35-50% high-end shortfall.) [hypothesis] <https://caifuhao.eastmoney.com/news/20260510072712898791720>
3. **Makers**: 6 makers: 4 keep_flagged, 2 not_checked; listed: Lante Optics (蓝特光学) (SSE STAR:688127.SS), Union Optech (宇瞳光学) (SZSE ChiNext:300790.SZ), Himax Technologies (Nasdaq:HIMX), LightPath Technologies (Nasdaq:LPTH), Focuslight Technologies (炬光科技) (SSE STAR:688167.SS), Coherent Corp. (NYSE:COHR)
4. **Capacity**: Unknown in total. Lante reportedly planned (2026 private placement, 122 million yuan) 2.8 million imprinted and 90 million etched micro-lens arrays per year at full run (forum post, unverified). (Single unofficial forum figure citing an OPIE interview; no filing read.) [hypothesis] <https://xueqiu.com/5672267868/387181331/405375622>
5. **Capacity expansions**: Lante Optics (688127.SS); Micro-nano optical components project: imprinted and etched micro-lens arrays; adds 2.8M imprinted + 90M etched micro-lens arrays/yr at full run; capex 122 million yuan (RMB); 2026 placement; ramp date unknown; announced [hypothesis] <https://xueqiu.com/5672267868/387181331/405375622>; Union Optech (300790.SZ); Glass-molded aspheric lens samples for 800G to O-Net; still small-batch validation; adds unknown; capex unknown; samples from Q2 2026; announced [hypothesis] <https://cj.sina.com.cn/articles/view/5160876646/1339cba660190323ke>
6. **Qualification and lead times**: Customer qualification on dimensional consistency (process capability), AR coating durability, thermal cycling (Telcordia GR-468 style reliability), and passive-alignment compatibility with the module design; each lens material or design change needs requalification.; lead time New supplier 3-6 months for sampling and batch-consistency validation (map record); Union Optech reportedly needs 3-6 more months of small-batch validation at O-Net with batch consistency about 1.33 versus the customer's 1.8 requirement (web claim). [hypothesis] <https://cj.sina.com.cn/articles/view/5160876646/1339cba660190323ke>
7. **Substitutes**: Glass-molded aspheres vs silicon micro-lens arrays vs wafer-level imprinted/polymer lenses: Moderate; interchangeable at the architecture level but each swap needs a redesign of the optical path and requalification. [hypothesis]; Lens-free direct coupling (edge couplers, spot-size converters on the PIC, grating couplers): Used in some silicon photonics CPO designs; reduces lens count but is design-specific and not a drop-in. [hypothesis]; Plastic injection-molded lenses (e.g. Ultem) for VCSEL/short reach: Feasible for 850 nm multimode; poorer thermal stability for 1310 nm single-mode. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: High-end silicon/micro-lens capacity gap of 35-50% and lead times lengthened to 3-6 months (unverified Chinese think-tank piece cited in search summary). [hypothesis] <https://www.36kr.com/p/3859546025710855>; Shortage: Map record: one analysis says capacity limited by cleanrooms, imported equipment and optical-grade silicon, gap above 40%. [hypothesis] <https://cj.sina.com.cn/articles/view/5160876646/1339cba660190323ke>; Pricing: Lens price inside CPO reportedly about 10x a pluggable lens; Union Optech quoted about 20% below Lante, implying Lante holds price premium (all unverified). [hypothesis] <https://hao.cnyes.com/post/265312>
9. **Inputs (suppliers to the makers)**: High-resistivity optical-grade silicon wafers (for silicon lenses) (material; constrained: unknown); Optical glass preforms and wafers for molded and WLO lenses (material; constrained: unknown)
10. **Expansion equipment**: Precision glass molding machines, ultra-precision mold tooling (equipment; constrained: unknown); Nanoimprint, lithography and deep etch tools for wafer-level micro-lens arrays (equipment; constrained: yes)

### L2 OCS MEMS mirror arrays and 2D fiber collimator arrays (`ocs-mems-mirror-arrays`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: Silicon MEMS chips carrying a 2D grid of individually tilting micromirrors (2-axis, electrostatically driven), packaged with a matched 2D array of fiber collimators and lenses, hermetically sealed, with closed-loop mirror position sensing. Two mirror chips face each other inside a 64x64 to 300x300-port OCS.
2. **Demand growth to 2030**: No sourced 2030 unit forecast found. Mirror arrays scale one-for-one with OCS units. Lumentum reports OCS revenue above $90M in fiscal 2026 (initial shipments). (Direction is strongly up from near zero; the size of the increase to 2030 was not found.) [unknown] <https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm>
3. **Makers**: 6 makers: 1 keep_flagged, 5 not_checked; listed: Lumentum (Nasdaq:LITE), Polatis (HUBER+SUHNER) (SIX:HUBN.SW), Google (Alphabet) (NASDAQ:GOOGL), Accelink Technologies (SZSE:002281.SZ)
4. **Capacity**: Unknown. No maker discloses mirror array or switch unit capacity. (Lumentum says it is expanding OCS manufacturing (per map record); no unit figures found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Mirror and collimator arrays are qualified inside the OCS, not sold separately. Hyperscaler qualification of the whole switch (insertion loss, switching time, mirror drift, hermetic reliability for years of operation) applies.; lead time Unknown; hypothesis: 12-24 months for a new OCS vendor to qualify at a hyperscaler. [hypothesis]
7. **Substitutes**: Liquid-crystal switching engine (Coherent): Already shipping; no mirrors needed, but fewer ports and slower switching. [hypothesis]; Piezo beam steering (Polatis, HUBER+SUHNER): Shipping at smaller port counts. [hypothesis]; Robotic fiber patch panels: Very slow; only for static reconfiguration. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Lumentum OCS backlog above $400M and manufacturing expansion (from the engine's map record, Feb 2026). Not re-verified in this pass. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm>
9. **Inputs (suppliers to the makers)**: MEMS wafer foundry and silicon deep-etch processing (SOI wafers) (process; constrained: unknown); Micro-optics lens and collimator arrays (component; constrained: unknown); 2D fiber arrays (component; constrained: unknown)
10. **Expansion equipment**: Deep reactive ion etch and lithography equipment for MEMS (equipment; constrained: no)

### L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) (`optical-dsps`)

Claims by class: management_projection 3, hypothesis 10, unknown 1 | priority high

1. **Product**: Mixed-signal system-on-chip (CMOS, TSMC 3nm-class for 200G/lane, 5nm for 100G/lane) with 4 or 8 electrical lanes and 4 or 8 optical-side lanes at 112G or 224G PAM4; integrates SerDes, equalisation, clock recovery, FEC, and often laser-driver and TIA functions or paired with separate driver/TIA chips; delivered as bare die/BGA to module makers, 1.6T = 8x200G. Variants: full retimed DSP, half-DSP (LRO) and none (LPO). Next generation 400G/lane (3.2T) announced by Broadcom at OFC 2026.
2. **Demand growth to 2030**: 1.6T module demand ramping from near zero in 2025 to tens of millions of units by 2027; a reported Nomura expert-call estimate puts the DSP gap at about 3M units in 2026 widening to over 20M in 2027. No sourced 2030 DSP unit forecast found. (Secondary Chinese-language press summary of a Nomura expert call; not verified against primary data. MaxLinear reports infrastructure revenue up 210% year over year in Q3 2026 on optical AI DSP ramp (verified for MaxLinear only). LPO and CPO may cap the DSP count per Gb/s.) [hypothesis] <https://news.cnyes.com/news/id/6614058>
3. **Makers**: 8 makers: 3 keep, 5 keep_flagged; listed: Broadcom (NASDAQ:AVGO), Marvell Technology (NASDAQ:MRVL), Credo Technology Group (NASDAQ:CRDO), MaxLinear, Inc. (NASDAQ:MXL), MACOM Technology Solutions (NASDAQ:MTSI), MediaTek Inc. (TWSE:2454)
4. **Capacity**: Unknown. No unit capacity is published by any vendor; supply is gated by TSMC 3nm wafer allocation and 3nm yields. (All makers are fabless and use TSMC; none discloses DSP unit capacity. Credo states it used TSMC exclusively for wafers in fiscal 2026 and has no long-term supply contract with TSMC.) [unknown] <https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm>
5. **Capacity expansions**: Broadcom; 400G/lane Taurus DSP launched OFC 2026; 1.6T DSP based on it said to be production-ready 1H 2027; 1H 2027; announced [management_projection] <https://technews.tw/2026/03/24/broadcom-2026-ofc/>; MaxLinear; Keystone PAM4 DSP volume ramp; Rushmore (1.6T-capable optical) and Annapurna product families in customer engagement; 2026-2027; under_construction [management_projection] <https://www.sec.gov/Archives/edgar/data/1288469/000128846926000060/a09302026exhibit991.htm>; Marvell / Lumentum; Announced combination (Nov 2026 investor deck) to pair Marvell DSP/TIA/driver with Lumentum lasers and modules; Marvell lists 3nm designs in progress and 2nm platform in development; announced 2026-11-02; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1835632/000119312526442714/d81187dex992.htm>
6. **Qualification and lead times**: A module maker must design the DSP into a module, pass interop and BER tests, then pass hyperscaler module qualification (thermal, reliability, firmware, host-switch interoperability); DSP vendors also need software/firmware and link-tuning support. Roughly 2 years for a new entrant per the map record (not independently verified).; lead time About 2 years for a new DSP entrant to be design-won (hypothesis); chip wafer-to-ship cycle at TSMC about 4-6 months (hypothesis, own knowledge). [hypothesis] <https://wallstreetcn.com/articles/3779593>
7. **Substitutes**: LPO (linear pluggable optics): no DSP, host SerDes drives the module; Marvell offers 1.6T LPO chipset (200G/lane TIA + driver): Partial: short reach and host-switch co-design only; reduces DSP count but needs better host SerDes and gets limited interop. Yole says LPO segments, not eliminates, the DSP market. [hypothesis]; LRO (half-DSP, retimer in transmit direction only): Moderate; uses a smaller, cheaper DSP but still needs one. [hypothesis]; CPO / NPO (DSP-less or SerDes-only optical engines beside the switch ASIC): Low-to-moderate through 2027, growing after; shifts silicon content to switch/optical-engine makers rather than removing it. [hypothesis]; In-house DSP by module makers (e.g. Innolight/Eoptolink designing own) or Chinese domestic DSP: Low near-term: still needs TSMC 3nm access; export-control exposure for China-based designers. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: 1.6T DSP structural supply gap expected to last to at least 2H 2027 on limited TSMC 3nm capacity and low yields [hypothesis] <https://news.cnyes.com/news/id/6614058>; Shortage: AAOI named DSPs and TIAs as a main operational challenge for 800G/1.6T delivery on its latest earnings call [hypothesis] <https://wallstreetcn.com/articles/3779593>; Shortage: Eoptolink says 1.6T supply chain remains tight and relies on lock-in agreements and prepayments [hypothesis] <https://finance.eastmoney.com/news/1354,202609123872755458.html>; Pricing: Electrical chips (DSP+driver+TIA) estimated at 15-22% of 1.6T module value with high gross margins; MaxLinear gross margin 58.7% in Q3 2026 and up 180 bps y/y while infrastructure grew 210% (2026-10-22) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1288469/000128846926000060/a09302026exhibit991.htm>
9. **Inputs (suppliers to the makers)**: TSMC 3nm-class leading-edge logic wafer fabrication (process; constrained: yes); High-speed SerDes IP and EDA design tools (224G PAM4) (service; constrained: unknown); Flip-chip BGA packaging and high-speed final test of DSPs (service; constrained: unknown); TIAs and laser/modulator drivers (component; constrained: yes)
10. **Expansion equipment**: EUV lithography and advanced mask sets for 3nm (equipment; constrained: yes); 224G PAM4 test and characterization equipment (ATE, BERTs, scopes) (equipment; constrained: unknown)
- Import warning: optical-dsps.pricing_power[0]: class 'verified (margin); hypothesis (15-22% share)' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L2 Free-space optical isolators (`optical-isolators`)

Claims by class: hypothesis 8, unknown 1 | priority high

1. **Product**: Miniature (roughly 1-2 mm cube or smaller) polarisation-dependent or polarisation-independent free-space isolators for 1260-1360 nm (O-band) and 1550 nm, typically 30 dB or higher isolation, low insertion loss; built from a Faraday rotator (Bi:RIG garnet film or TGG/TSAG), two polarisers (e.g. calcite or glass nanoparticle) and a magnet; supplied as bare cores or chips in volume reels for TO-can or COB laser assembly. Larger-aperture, often dual-stage, versions are needed for CW lasers in silicon-photonics and ELS modules.
2. **Demand growth to 2030**: Unquantified; unit demand scales with transceiver lane counts. A Chinese report cites LightCounting that demand exceeded supply by over 2x and that overseas customers raised 2026 plans to about 20 million units (module count, not isolators). (Secondary Chinese market commentary from search snippets; no isolator-specific 2030 forecast found.) [hypothesis] <https://finance.eastmoney.com/a/202603273687008773.html>
3. **Makers**: 6 makers: 1 keep, 3 keep_flagged, 2 not_checked; listed: Coherent (NYSE:COHR), IPG Photonics (NASDAQ:IPGP), Fujian Castech Crystals (Fuzhou Fujing) (SZSE:002222.SZ), Shin-Etsu Chemical (TSE:4063.T)
4. **Capacity**: Unknown. No verified total or per-maker capacity found. (Not disclosed in the sources reached; web budget (1 search) used) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Isolator cores are specified per customer into the laser module (isolation, insertion loss, temperature stability, reliability to Telcordia GR-468 type testing). New rotator material (for example TSAG for silicon photonics) needs re-qualification; the Chinese report notes lower yields on larger apertures. Specific lead-time figures were not found.; lead time Unknown; the map record states makers prepay to lock rotator capacity for 2026-27. [hypothesis] <https://hao.cnyes.com/post/260792>
7. **Substitutes**: On-chip or integrated (non-magnetic or heterogeneous) isolators: Hard: not production-ready per the map record. [hypothesis]; Silicon-photonics designs that need fewer isolators or tolerate back-reflection (isolator-free lasers, quantum-dot lasers): Partial and design-specific; reduces count rather than eliminating. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Faraday rotator prices have risen since 2024, up roughly 20-30% in 2026 after nearly doubling in 2025; standard 800G/1.6T isolators about 16-20 yuan each, while silicon-photonics isolators moved from 16-20 to 30-40 yuan because of TSAG material and lower yields on larger apertures. (2026) [hypothesis] <https://finance.ifeng.com/c/8xxi9LgO6d5>; Shortage: Cambridge Technology (600353-type listing in Shanghai, as reported) said it locks in Faraday rotators through supply agreements, capacity commitments and equity ties; buyers who sign long-term agreements and pay deposits get delivery certainty. (2026) [hypothesis] <https://finance.eastmoney.com/a/202603273687008773.html>; Shortage: Fuzhou Castech/Fujing said magneto-optic products incl. Faraday rotators were only about 1% of its business and in small-batch supply (as reported). (2026) [hypothesis] <https://finance.eastmoney.com/a/202603273687008773.html>; Pricing: Rotator and isolator prices rising, silicon-photonics isolator price roughly doubled; makers prepaying for capacity (map record: about +50%). [hypothesis] <https://hao.cnyes.com/post/260792>
9. **Inputs (suppliers to the makers)**: Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) (material; constrained: yes); Miniature magnets and polarisers (calcite, glass polarisers) for isolators (component; constrained: unknown)
10. **Expansion equipment**: LPE crystal growth furnaces, precision polishing, coating and dicing equipment for isolator cores (equipment; constrained: unknown)

### L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs (`photodetectors`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Receiver photodiode chips for 800G/1.6T optics: InGaAs/InP PIN photodiodes (single or 1x4 arrays, over 50 GHz 3 dB bandwidth for 200G PAM4 lanes, about 50 fF capacitance, supplied as dies/wafers) and APDs for longer reach. Alternative: germanium photodiodes built into the silicon photonics chip.
2. **Demand growth to 2030**: Scales with 800G/1.6T port volume; LightCounting (quoted in a Source Photonics release) forecasts over 74M 1.6T ports by 2030. Each module needs several photodiodes (4 to 8), so unit demand grows faster than module count at 1.6T and 3.2T. No photodiode-specific forecast found. (Industry-report figure quoted in a vendor release found via search snippet, not opened.) [hypothesis] <https://www.lightwaveonline.com/home/product/55355627/source-photonics-16t-imdd-retimed-lpo-optics-transceivers-based-on-inp-pic>
3. **Makers**: 17 makers: 5 keep, 11 keep_flagged, 1 not_checked; listed: Coherent (NYSE:COHR), MACOM Technology Solutions (Nasdaq:MTSI), Broadcom (Nasdaq:AVGO), Lumentum (Nasdaq:LITE), Mitsubishi Electric (TSE:6503.T), WIN Semiconductors (穩懋) (TPEx:3105.TWO)
4. **Capacity**: Unknown. No maker discloses photodiode wafer or die capacity. Coherent says it is ramping 6-inch InP wafer production in Sweden, US and Switzerland. (No source found for total or per-maker capacity.) [unknown] <https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics>
5. **Capacity expansions**: Coherent; Ramp of 6-inch InP wafer production at Sweden, US and Switzerland sites supporting InP lasers and photodiodes; announced [hypothesis] <https://www.eenewseurope.com/en/coherent-unveils-broad-inp-technology-lineup-for-next-gen-photonics>
6. **Qualification and lead times**: Telecordia GR-468 style reliability (damp heat, high-temperature bias, dark-current drift), bandwidth/responsivity/capacitance matched to a customer TIA and optical coupling design, then module-level qualification at hyperscale-approved transceiver makers. Each new 200G/lane design requires requalification. Ge-on-Si PDs are qualified with the SiPh foundry process design kit.; lead time Hypothesis: 6-12 months for module-level qualification; InP wafer cycle about 3-4 months. [hypothesis] <https://www.coherent.com/networking/optoelectronic-devices/inp-optoelectronics/high-speed-inp-photodiodes>
7. **Substitutes**: Germanium-on-silicon photodiodes integrated in the SiPh PIC (Tower, GlobalFoundries, TSMC, Intel): High and already in volume for SiPh DR modules and CPO; Tower's 20-F says its SiPho chips include photodiodes. Lowers InP PD demand but not laser demand. [verified]; InP PD monolithically integrated on an InP PIC (e.g. Source Photonics 1.6T InP PIC): Medium; removes discrete chip but uses same InP fab capacity. [hypothesis]; Avalanche photodiodes for longer reach: Complement, not substitute, for DR/FR short reach. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No photodiode-specific shortage, allocation or price increase evidence found; map notes it is less acute than lasers and shares InP fab capacity with them. [hypothesis] <https://www.coherent.com/networking/optoelectronic-devices/inp-optoelectronics/high-speed-inp-photodiodes>
9. **Inputs (suppliers to the makers)**: InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) (material; constrained: yes); Indium phosphide (InP) substrates, 2- to 6-inch (material; constrained: yes); Silicon photonics PICs and foundry capacity (component; constrained: unknown)
10. **Expansion equipment**: MOCVD reactors for InP/GaAs photonics (As/P-capable) (equipment; constrained: unknown); Silicon photonics wafer-level optical/electrical test (equipment; constrained: unknown)

### L2 Silicon photonics PICs and foundry capacity (`siph-pics`)

Claims by class: verified 4, hypothesis 11, unknown 1 | priority high

1. **Product**: Photonic integrated circuits (PICs) on silicon-on-insulator wafers, 200 mm and 300 mm, built in a CMOS-style fab. Each die has waveguides, Mach-Zehnder or ring modulators, germanium photodetectors, grating or edge couplers and thermal tuners. Supplied as tested wafers or known-good die. The light source is a separate InP laser. A DR8 800G or 1.6T module needs 1-2 PIC dies; a CPO engine needs several.
2. **Demand growth to 2030**: Si PIC die shipments forecast to rise from about 3.6M in 2025 to about 23M in 2026 and 83.9M by 2030 (Yole, quoted by Camtek). Roughly 20x over 2025-2030. Unverified reading of the chart labels: the 2025 base may be a different year. (Yole 2025 forecast as quoted on a Camtek slide; chart axis labels were read from extracted text and the exact year-to-value mapping could not be confirmed.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm>
3. **Makers**: 18 makers: 4 keep, 8 keep_flagged, 6 not_checked; listed: Tower Semiconductor (NASDAQ / TASE:TSEM), GlobalFoundries (incl. AMF Singapore) (NASDAQ:GFS), TSMC (TWSE / NYSE:2330.TW), STMicroelectronics (NYSE / Euronext Paris:STM), United Microelectronics (UMC) (TWSE / NYSE:UMC), Intel (NASDAQ:INTC)
4. **Capacity**: Unknown in wafers per month. Tower says more than 70% of its SiPho capacity through 2028 is booked or being booked and reported capacity roughly doubled in 2025 with more added in 2026. No maker publishes total industry SiPho wafer starts. (No primary-source wafer-start figure found. Tower's 300 mm Japan SiPho capacity is not production-ready until about Q4 2027.) [unknown] <https://www.trendforce.com/news/2026/07/30/news-mass-production-and-capacity-expansion-accelerate-reshaping-the-foundry-landscape-in-silicon-photonics/>
5. **Capacity expansions**: Tower Semiconductor (TSEM); Convert idle Arai fab (Japan) to 12-inch SiPh and packaging; expand Uozu Fab 7; 300 mm SiPh production-ready late 2027; reported about $3B program with METI funding of about a third; adds not stated; capex about $3B reported; production-ready late 2027; announced [hypothesis] <https://www.tomshardware.com/tech-industry/semiconductors/tower-semiconductor-revives-shuttered-panasonic-era-fab-in-3-billion-japan-photonics-expansion>; GlobalFoundries (GFS); Acquired Advanced Micro Foundry (AMF), Singapore, completed Nov 14 2025; reported cash price $453M; adds AMF capacity (not stated); AMF under 1% of GFS total assets; capex $453M (trade press); 2025-11; completed [verified] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm>; UMC (2303.TW / UMC); Singapore 12-inch fab shipping first volume SiPh wafers; own 12-inch SiPh platform planned 2027; working with SILITH on 400G/lane; adds not stated; capex unknown; 2026-2027; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1033767/000119312526434992/umc-ex99.htm>; CanSemi / Guangzhou Yuexin (private); First 12-inch SiPh production line (90-65 nm) completed in 2025; adds unknown; capex unknown; 2025; completed [hypothesis] <https://t.cj.sina.com.cn/articles/view/1960136440/74d54ef8027085fm6>; STMicroelectronics (STM); Agreed 2026-12-03 to acquire PICadvanced (Portugal) for PIC/EIC design, optical lab and packaging development, positioning ST as one-stop shop for optical engines (PIC100 SiPho, BiCMOS, advanced packaging); adds design capability, not wafers; capex not stated in excerpt; announced 2026-12-03; announced [verified] <https://www.sec.gov/Archives/edgar/data/932787/000094787126001078/ss7129141_6k.htm>
6. **Qualification and lead times**: Design must be taped out on the foundry's process design kit (PDK). Moving a PIC to another foundry means a redesign and re-qualification of modulator, detector and coupler performance, then optical wafer test and known-good-die screening, then transceiver module qualification (Telcordia-type reliability and hyperscaler qualification). Process transfers are not drop-in because modulator and Ge-PD process steps are fab-specific.; lead time Wafer cycle time is commonly a few months. New-foundry design port plus module qualification is typically 12-24 months (hypothesis). Tower's 300 mm Japan SiPho is production-ready only from late 2027. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm>
7. **Substitutes**: EML-based transceivers (InP lasers with integrated modulators): Works today for 800G and 1.6T but InP EML capacity is also tight, so it moves the shortage rather than removing it. [hypothesis]; Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane: Emerging; foundry capacity (e.g. Quantum Computing Inc's US TFLN foundry) is small, so it is not a near-term volume substitute. [hypothesis]; InP monolithic PICs and polymer or plasmonic modulators: InP PICs exist (Infinera/Nokia heritage) but are not at datacenter scale. Polymer modulators (Lightwave Logic) are pre-commercial. [hypothesis]; VCSEL/multimode optics and copper (AEC/DAC): Only for short reach (in-rack or row). [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Analysts describe SiPh supply as constrained at SOI wafers, InP substrates, foundry capacity and packaging; Tower has more than 70% of capacity through 2028 booked or in the booking process. (2026-07) [hypothesis] <https://www.trendforce.com/news/2026/07/30/news-mass-production-and-capacity-expansion-accelerate-reshaping-the-foundry-landscape-in-silicon-photonics/>; Shortage: Tower converting an idle Japanese fab to 300 mm SiPho and packaging, targeting production-ready late 2027, roughly $3B investment with Japanese government support for about a third. (2026) [hypothesis] <https://thenextweb.com/news/tower-semiconductor-3bn-japan-silicon-photonics-meti>; Shortage: GlobalFoundries reports Communications Infrastructure and Data Center revenue up 29.1% year over year, supported by silicon photonics optical networking. (2026-02-27) [verified] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm>; Pricing: Tower disclosed $1.3B of contracted 2027 SiPho revenue backed by $290M of customer prepayments, i.e. customers are paying to reserve foundry capacity. (2026-07) [hypothesis] <https://www.trendforce.com/news/2026/07/30/news-mass-production-and-capacity-expansion-accelerate-reshaping-the-foundry-landscape-in-silicon-photonics/>
9. **Inputs (suppliers to the makers)**: Photonics-SOI wafers (200/300mm) (material; constrained: yes); High-power CW InP DFB lasers (component; constrained: yes); CPO advanced packaging / OSAT integration (process; constrained: yes)
10. **Expansion equipment**: Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) (equipment; constrained: yes); Photomasks and lithography/etch tools for SiPh PICs (equipment; constrained: unknown)

### L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane (`tfln-modulators`)

Claims by class: management_projection 1, hypothesis 7 | priority medium

1. **Product**: Electro-optic Mach-Zehnder modulator die (or chiplet) on LNOI wafers, 6-inch or 8-inch, with 3 dB bandwidth of 110 GHz or more and low Vpi (about 1-2 V), co-packaged with or driving 200G-400G per lane; also fiber-pigtailed modulator modules and IQ modulators for coherent. Input: LNOI wafers with LN film typically 300-600 nm on silicon or SiO2.
2. **Demand growth to 2030**: Unknown; no quantified TFLN-specific forecast found. Qualitatively, 1.6T and 3.2T modules and CPO are expected to ramp from 2026-2027. (No sourced market-size figure was found; the only direction comes from the UMC/HyperLight release targeting 1.6T bandwidth.) [hypothesis] <https://www.trendforce.com/news/2026/03/12/news-umc-hyperlight-team-up-to-mass-produce-tfln-chiplets-targeting-1-6t-data-center-bandwidth/>
3. **Makers**: 7 makers: 6 keep_flagged, 1 not_checked; listed: Quantum Computing Inc. (QCi) (Nasdaq:QUBT), UMC / Wavetek (foundry partner) (TWSE (also NYSE:UMC ADR):2303), Sumitomo Osaka Cement (TSE:5232), Fujitsu Optical Components / 1Finity (subsidiary), Advanced Fiber Resources (Agiltron/Agix, 光库科技) (SZSE ChiNext:300620), EMCORE Corp (Nasdaq:EMKR)
4. **Capacity**: Unknown. HyperLight reports a qualified 6-inch TFLN line and an 8-inch pilot line; no wafer-per-month figure found. (Search snippet summarising UMC release; no number found.) [hypothesis] <https://www.trendforce.com/news/2026/03/12/news-umc-hyperlight-team-up-to-mass-produce-tfln-chiplets-targeting-1-6t-data-center-bandwidth/>
5. **Capacity expansions**: HyperLight / UMC / Wavetek; Partnership to mass-produce HyperLight TFLN Chiplet Platform on 6-inch and 8-inch wafers; HyperLight 8-inch pilot line; adds unknown; capex unknown; announced 2026-03; announced [hypothesis] <https://www.trendforce.com/news/2026/03/12/news-umc-hyperlight-team-up-to-mass-produce-tfln-chiplets-targeting-1-6t-data-center-bandwidth/>; Quantum Computing Inc (QUBT); Acquired NHanced Semiconductors to strengthen TFLN chip production; continuing investment in TFLN foundry services at its Arizona Chips Facility, potential facility expansion; adds unknown; capex unknown; 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm>
6. **Qualification and lead times**: Hyperscaler/transceiver-maker qualification of modulator reliability (DC bias drift, photorefractive effect, Telcordia GR-468 style), high-speed performance at 400G/lane, co-packaging with drivers and lasers; for CPO, integration into engine from Nvidia/Broadcom ecosystems. Typical new-component qualification 12-24 months (hypothesis).; lead time Unknown; hypothesis 12-24 months for qualification, 3-4 months fab cycle. [hypothesis]
7. **Substitutes**: Silicon photonics MZM/ring modulators at 200-400G per lane: High; incumbent path, ring and MZM designs in volume at 200G/lane, bandwidth limits at 400G are the opening for TFLN. [hypothesis]; InP EMLs / InP MZMs: High; today's volume solution but InP laser supply is constrained. [hypothesis]; Plasmonic, polymer or BTO / organic EO (e.g. Lightwave Logic) modulators: Medium; earlier stage than TFLN; Lightwave Logic 10-K lists TFLN as a competing technology. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Lithium niobate on insulator (LNOI) wafers (material; constrained: unknown); Optical-grade lithium niobate crystal boules (raw_material; constrained: unknown; terminal: Crystal growth of a raw material)
10. **Expansion equipment**: LN dry-etch, ion-slicing and wafer-bonding tools (equipment; constrained: unknown)

### L2 Micro thermoelectric coolers (TEC) (`thermoelectric-coolers`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Bi2Te3 micro-modules roughly 1.5 x 1.1 mm up to a few mm per side, under about 1 mm thick, on metallised AlN or alumina ceramic plates, compatible with laser submount and hermetic TOSA/ELS packages, Telcordia-style thermal-cycle qualified. Used under cooled EML and CW lasers in 800G/1.6T/3.2T modules and external laser sources.
2. **Demand growth to 2030**: Unknown for micro-TEC specifically. Tied to cooled-laser module volumes (800G/1.6T). One third-party forecast puts the entire TEC market near USD 0.83B in 2026 with telecom/data-center the fastest-growing segment. (Search snippet only (Mordor Intelligence / MarketsandMarkets listings); not opened; figures inconsistent between reports.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/thermoelectric-coolers-market>
3. **Makers**: 7 makers: 1 keep, 3 keep_flagged, 3 not_checked; listed: Ferrotec Holdings (TSE:6890.T), KELK (subsidiary), Coherent (NYSE:COHR), Guangdong Fuxin Technology (SSE STAR:688662)
4. **Capacity**: Unknown. No maker capacity figures found in this pass. (Ferrotec said (per map record) transceiver TEC demand is above plan and capacity is being added and automated; no units stated here.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer qualification of thermal-cycling life, hermetic compatibility, low-current efficiency and dimensional tolerance within the laser/TOSA package; module makers qualify TEC with the laser vendor. Custom prototypes available in 3-6 weeks (Sheetak); full qualification is probably many months (hypothesis).; lead time Prototype 3-6 weeks (Sheetak, Jan 2026); production qualification unknown [hypothesis] <https://www.laserfocusworld.com/directory/other-sources-accessories-equipment/cooling-equipment/press-release/55342382/sheetak-inc-sheetak-launches-centumtm-miniature-thermoelectric-coolers-for-precision-temperature-control-in-optoelectronics>
7. **Substitutes**: Uncooled lasers (silicon-photonics CW sources, uncooled EML/DML designs): Feasible in some designs and shorter-reach modules; coherent/long-reach and wavelength-locked CWDM EML designs still need TEC [hypothesis]; Resistive heaters / package-level thermal management without active cooling: Partial; cannot cool below ambient [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity; a Chinese vendor cites single-point supply risk (from map record, not re-verified here) [hypothesis] <https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm>
9. **Inputs (suppliers to the makers)**: Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers (material; constrained: unknown); Metallised AlN/alumina ceramic plates for TEC (component; constrained: unknown)
10. **Expansion equipment**: Wafer dicing saws, pick-and-place and solder assembly for micro-TEC (equipment; constrained: unknown)

### L2 TIAs and laser/modulator drivers (`tia-drivers`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: High-speed analog front-end chips for optical links: transimpedance amplifiers (TIAs) for 100G/200G-per-lane PAM4 receive paths and EML/DML/VCSEL/MZM modulator and laser drivers for transmit paths, as bare die or small packaged chips for 800G and 1.6T pluggables, LPO/LRO modules and CPO optical engines. Typically SiGe BiCMOS (bandwidth well above 50 GHz for 200G/lane) or advanced CMOS, supplied as known-good die or wafers for chip-on-board assembly.
2. **Demand growth to 2030**: Unit demand tracks 800G/1.6T/3.2T optical port shipments; each 8-lane 800G module needs about 8 TIA channels and 8 driver channels, 1.6T about 8 at 200G/lane. No sourced figure for TIA/driver units found; growth likely multiples of 2025 but unquantified. (Inferred from transceiver demand (parent node) and per-module channel count from engineering knowledge; the web search found only that MACOM calls 200G/lane products a growth driver. Offsetting: integration into DSPs (LPO/CPO) lowers standalone content.) [hypothesis] <https://wallstreetcn.com/articles/3779593>
3. **Makers**: 7 makers: 2 keep, 5 keep_flagged; listed: MACOM Technology Solutions Holdings, Inc. (Nasdaq:MTSI), Marvell Technology, Inc. (Nasdaq:MRVL), Credo Technology Group (NASDAQ:CRDO), Broadcom (NASDAQ:AVGO), Semtech (NASDAQ:SMTC), Analog Devices (NASDAQ:ADI)
4. **Capacity**: Unknown. Not disclosed by any maker; output is limited by SiGe BiCMOS wafer starts at foundries and by die-level test capacity. (No capacity figures found in SEC search or web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Each TIA/driver is co-designed and qualified with a specific photodiode, laser/modulator and DSP (reference-design pairing), then passes module-maker and hyperscaler reliability testing; 200G/lane parts require requalification versus 100G. Hypothesis from map record and engineering knowledge.; lead time Typically 6-12 months for module design-in plus foundry cycle of about 3-5 months (hypothesis) [hypothesis]
7. **Substitutes**: Integrate TIA/driver into the DSP or CMOS PHY (LPO/LRO, linear drive, CPO): High and under way; Credo and Marvell already bundle driver/TIA with DSP, reducing standalone demand [hypothesis]; Substitute makers (second-sourcing among MACOM, Semtech, Marvell, Broadcom, ADI): Moderate; needs redesign and requalification per laser/PD pairing [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Reports that TIAs and drivers for 800G/1.6T modules are a supply challenge (AAOI earnings call, as relayed by Chinese-language article); lasers/InP are the bigger documented shortage. (2026) [hypothesis] <https://wallstreetcn.com/articles/3779593>
9. **Inputs (suppliers to the makers)**: SiGe BiCMOS wafer foundry (high-speed analog) (service; constrained: unknown); Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver (service; constrained: unknown)
10. **Expansion equipment**: High-frequency wafer probe and test equipment (>50 GHz) (equipment; constrained: unknown)

### L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) (`vcsels`)

Claims by class: hypothesis 10 | priority low

1. **Product**: 850 nm (and 910-940 nm for SWDM) oxide-aperture GaAs/AlGaAs VCSEL chips or arrays on 4- to 6-inch GaAs wafers; 25G/50G/100G PAM4 per lane in volume, 200G per lane in sampling; singulated die or 4/8/12-channel arrays with high modulation bandwidth, low noise and multi-year reliability at 70-85 C, sold to transceiver and AOC makers.
2. **Demand growth to 2030**: Modest. Total VCSEL market (all uses, mostly sensing) forecast about $1.17B in 2026 to $2.28B in 2034 (8.7% CAGR). No datacom-only 2030 figure found; multimode share at 200G per lane may shrink as single-mode takes over. (Industry-report figure from a search snippet that could not be opened; datacom-only growth unknown.) [hypothesis] <https://compoundsemiconductor.net/article/125980/VCSEL_market_forecast_to_reach_228b_by_2034>
3. **Makers**: 11 makers: 2 keep, 6 keep_flagged, 3 not_checked; listed: Broadcom (NASDAQ:AVGO), Coherent Corp. (NYSE:COHR), Lumentum Holdings (NASDAQ:LITE), WIN Semiconductors (TPEx:3105), ams OSRAM (SIX:AMS), Sanan Optoelectronics (SSE:600703)
4. **Capacity**: Unknown in aggregate. Claimed unconstrained: PicoJool states GaAs VCSEL production capacity is not a constraint (company claim). Epi wafer suppliers reportedly reallocating furnace capacity from GaAs to InP. (No wafer-per-month figure found for any maker.) [hypothesis] <https://semiconductor-today.com/news_items/2026/jun/picojool-160626.shtml>
5. **Capacity expansions**: Vertilite (private, China); Planned Changzhou manufacturing base for GaAs epitaxy and VCSEL photonics, investment about $751M; capex about $751M (reported); 2026; announced [hypothesis] <https://eu.36kr.com/de/p/4092975777497857>; PicoJool (private); $27.5M Series A to scale 200G VCSEL production, foundry WIN Semiconductors, high-volume ramp early 2027; 2026-2027; announced [hypothesis] <https://optics.org/news/picojool-to-scale-vcsel-production-with-27.5m-series-a>
6. **Qualification and lead times**: Transceiver makers qualify VCSEL die for bandwidth at 106 GBaud PAM4 (200G), eye-safety, Telcordia GR-468 style reliability and wear-out lifetime at temperature, then qualify inside the module with the host SerDes/driver. Typical new-supplier cycle 12-24 months (hypothesis).; lead time 12-24 months for a new source (hypothesis); epi plus wafer fab cycle roughly 3-4 months. [hypothesis] <https://convergedigest.com/picojool-unveils-200g-vcsels-for-data-center-optical-links/>
7. **Substitutes**: Single-mode silicon photonics (DR/FR) with CW or EML lasers: High and already happening: single-mode replaces multimode at 200G per lane, at higher cost today. [hypothesis]; Active electrical cables / copper DAC for under 2-3 m: High for rack-scale reach; pulls volume away from AOC/SR. [hypothesis]; MicroLED parallel optical links (Palomino, others): Early; targeted at scale-in, not near-term. [hypothesis]; LPO/CPO with single-mode lasers: Medium; takes reach above VCSEL capability. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No VCSEL-specific shortage, allocation or price increase found. Broadcom paper (Jan 2026) says 100G PAM4 VCSELs are in volume production while 200G is still in development; GaAs capacity described as unconstrained by a start-up. [hypothesis] <https://convergedigest.com/?p=111506>
9. **Inputs (suppliers to the makers)**: GaAs substrates (6-inch, for VCSELs) (material; constrained: unknown); GaAs laser epiwafers (material; constrained: unknown)
10. **Expansion equipment**: MOCVD reactors for InP/GaAs photonics (equipment; constrained: unknown)

### L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) (`faraday-rotator-garnet`)

Claims by class: management_projection 4, hypothesis 8 | priority high

1. **Product**: Bi-substituted rare-earth iron garnet single-crystal film (about 10-500 micrometres thick) grown by liquid-phase epitaxy on a 3-inch/4-inch SGGG wafer, polished, anti-reflection coated, diced into 1-2 mm chips cut to rotate light polarization by 45 degrees at 1310 nm (O-band, datacom) or 1550 nm.
2. **Demand growth to 2030**: Not found as a number. Demand follows EML/CW laser count in 800G/1.6T transceivers and ELS for CPO; 1.6T and CPO shipments are projected to multiply several-fold by 2030 (hypothesis). (Inferred from transceiver volume growth; Granopt's stated 3x capacity target by FY2027 vs FY2025 implies the maker expects at least ~3x demand.) [hypothesis] <https://www.logi-today.com/1011115>
3. **Makers**: 6 makers: 1 keep, 1 keep_flagged, 4 not_checked; listed: Oxide Corporation (TSE Growth:6521.T), Fujian Castech Crystals (福晶科技) (SZSE:002222.SZ), Shin-Etsu Chemical (TSE:4063)
4. **Capacity**: Total unknown. Granopt plans 3x its FY2025 capacity during FY2027; Oxide adding capacity at Hokuto Plant 6 (JPY 1.455bn + JPY 0.841bn additional), online 2H of FY ending Feb 2027. (No unit capacity figures found; only relative increases and capex. Coherent capacity undisclosed.) [management_projection] <https://www.logi-today.com/1011115>
5. **Capacity expansions**: Oxide Corporation (6521.T); Faraday rotator capacity increase at Hokuto Plant 6, Yamanashi; adds unknown; capex JPY 1.455bn (Aug 2026) + JPY 841m additional (Oct 14 2026); Online 2H FY ending Feb 2027; announced [management_projection] <https://www.logi-today.com/1011115>; Oxide Corporation / JX Advanced Metals; Capital and business alliance, about JPY 2.5bn to increase Faraday rotator output; adds unknown; capex about JPY 2.5bn; 2026-2027; announced [management_projection] <https://minkabu.jp/news/4674214>; Granopt (Sumitomo Metal Mining 5713.T 51% / Mitsubishi Gas Chemical 4182.T 49%); Triple Faraday rotator capacity vs FY2025; adds [withheld] FY2025; capex unknown; during FY2027; announced [management_projection] <https://www.logi-today.com/1011115>
6. **Qualification and lead times**: Isolator makers qualify rotators for wavelength-specific rotation angle, insertion loss, isolation (>30 dB), temperature stability and reliability (Telcordia GR-468 type) before transceiver makers (Coherent, Lumentum, Innolight, Eoptolink etc.) accept them. Transceiver-level requalification is needed if the rotator source changes.; lead time Furnace restart about 6 months (map record); a new LPE line plausibly 12-18 months (hypothesis). [hypothesis]
7. **Substitutes**: Bulk magneto-optic crystals (TGG, TSAG) used in high-power lasers: Not suitable for compact datacom isolators; thick, costly, and also rare-earth (terbium) dependent. Low. [hypothesis]; On-chip / integrated silicon-photonics isolators and designs needing fewer isolators: Not production-ready; reduces count on some SiPh designs only. Very low near-term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Granopt cutting rotator output from Jan 2026 because Chinese rare-earth supply delayed. (2026-03-24) [hypothesis] <https://news.metal.com/th/newscontent/103822334-GRANOPT-to-Cut-Faraday-Rotator-Production-Due-to-Rare-Earth-Supply-Delays-from-China>; Shortage: Optical module upstream supply tightening; domestic substitution accelerating (Chinese report, March 2026). (2026-03-27) [hypothesis] <https://finance.eastmoney.com/a/202603273687008773.html>; Shortage: Rotator prices up about 50% and isolator makers prepaying for 2026-27 capacity (from map record, not re-verified). (2026) [hypothesis] <https://news.metal.com/th/newscontent/103822334-GRANOPT-to-Cut-Faraday-Rotator-Production-Due-to-Rare-Earth-Supply-Delays-from-China>; Pricing: Prices reportedly up about 50%; Oxide shows pricing/volume strength via capex and JX Metals alliance (unverified). [hypothesis] <https://www.logi-today.com/1011115>
9. **Inputs (suppliers to the makers)**: SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers (material; constrained: yes); Gadolinium, terbium, yttrium and other rare-earth oxides (raw_material; constrained: yes; terminal: Raw material); High-purity bismuth oxide and iron oxide, gallium oxide, lead-free flux (chemical; constrained: unknown; terminal: Commodity chemical)
10. **Expansion equipment**: LPE furnaces and platinum crucibles (equipment; constrained: unknown)

### L3 GaAs substrates (6-inch, for VCSELs) (`gaas-substrates`)

Claims by class: hypothesis 5, unknown 1 | priority low

1. **Product**: Single-crystal GaAs wafers, 150 mm (6 inch) diameter, prime grade, epi-ready polish, low dislocation density. VCSEL epi typically uses n-type (Si-doped, semi-conducting) wafers; semi-insulating wafers go to RF/power-amplifier chips. 4-inch is still common and 8-inch is in development (hypothesis).
2. **Demand growth to 2030**: No primary-source number found. A market report snippet says 6-inch GaAs wafers grow about 12.85% a year to 2031. VCSEL links for AI are growing but face displacement by silicon photonics and EML at higher speeds. (Third-party market-research snippet, not opened.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/gallium-arsenide-gaas-wafer-market>
3. **Makers**: 7 makers: 1 keep, 3 keep_flagged, 3 not_checked; listed: AXT Inc (Nasdaq:AXTI), Sumitomo Electric Industries (TSE:5802), Coherent Corp. (NYSE:COHR), DOWA Holdings (DOWA Electronics Materials) (TSE:5714)
4. **Capacity**: Unknown in total. Only a planned Vital Materials project of 3 million GaAs substrates a year (all sizes) was found. (No maker-level capacity in SEC filings reviewed. AXT's 10-Q describes six-inch semi-conducting GaAs yield as a concern but gives no GaAs capacity.) [unknown] <https://www.trendforce.com/news/2026/07/23/news-gaas-and-inp-substrate-project-approved-in-chinese-zhejiang-province/>
5. **Capacity expansions**: Vital Materials (private, China); Quzhou, Zhejiang GaAs and InP substrate project; adds 3 million GaAs plus 3 million InP substrates a year; Construction Aug 2026 to Aug 2029; announced [hypothesis] <https://www.trendforce.com/news/2026/07/23/news-gaas-and-inp-substrate-project-approved-in-chinese-zhejiang-province/>
6. **Qualification and lead times**: Customer (VCSEL epi house or laser maker) qualifies each substrate supplier on dislocation density, flatness, surface particles and epi yield. Lead time for a new source is typically several quarters (hypothesis). Chinese-origin material needs export permits.; lead time Not found; typically 6 to 12 months (hypothesis) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
7. **Substitutes**: Silicon photonics or EML (InP) links replace multimode VCSEL links: Moderate and rising at 200G+ per lane; substitutes the link, not the substrate [hypothesis]; 4-inch GaAs wafers (smaller size, lower output per wafer): High, but costlier per chip [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity gallium (6N-7N) (raw_material; constrained: yes; terminal: yes); Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (component; constrained: unknown); High-purity arsenic (6N-7N) (raw_material; constrained: unknown; terminal: yes)
10. **Expansion equipment**: VGF/VB crystal growth furnaces for InP and GaAs (equipment; constrained: unknown)

### L3 Germanium tetrachloride (GeCl4), fiber-optic grade (`germanium-tetrachloride`)

Claims by class: verified 3, hypothesis 7, unknown 1 | priority medium

1. **Product**: Fiber-optic grade GeCl4 liquid: purity typically 99.9999%+ (6N) with very low OH/hydrogen-bearing and metal impurities (spec figures are industry knowledge, hypothesis), shipped in sealed stainless or quartz-lined containers to preform makers (Corning, Sumitomo, Fujikura, YOFC and others).
2. **Demand growth to 2030**: Not quantified from sources. Demand follows fiber preform output, which is in shortage and being expanded. Direction is up strongly, size unknown. (Parent record says fiber utilization is 92% with a shortage lasting through 2028. SMM (Oct 2026) says GeCl4 demand for fiber doping was stable. No primary 2030 forecast found.) [hypothesis] <https://news.metal.com/newscontent/104149364-supply-demand-pattern-unchanged-germanium-prices-continue-to-consolidate-on-a-strong-note-smm-germanium-market-weekly-re>
3. **Makers**: 10 makers: 5 keep_flagged, 5 not_checked; listed: Umicore (Euronext Brussels:UMI), Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) (SZSE:002428), Ramaco Resources (Brook Mine, prospective) (Nasdaq:METC), Umicore (Germanium Products / Optical Materials) (Euronext Brussels:UMI), Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) (SSE:600961), 5N Plus (TSX:VNP)
4. **Capacity**: Unknown. No maker publishes GeCl4 capacity; USGS says most germanium producers do not report output. (Search found no primary capacity data.) [unknown] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf>
5. **Capacity expansions**: AXT Inc (Nasdaq:AXTI); Maintains its own germanium and germanium dioxide raw-material companies in China and describes possible future germanium substrate equipment investment; no GeCl4 expansion stated.; unknown [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>
6. **Qualification and lead times**: Preform makers qualify each GeCl4 lot or supplier for purity (trace metals, OH-forming hydrogen species), consistency and packaging, because impurities cause fiber attenuation. Qualification period is probably months (hypothesis). Export licence from China and end-user checks apply to Chinese supply.; lead time Unknown; new germanium refining capacity takes years (hypothesis) [hypothesis]
7. **Substitutes**: Pure-silica-core fiber with fluorine-doped cladding (no Ge in the core): Works for some fiber types (used by Sumitomo for low-loss fibers) but not a general replacement for standard G.652/G.657 and multimode fiber; needs process change. [hypothesis]; Recycling of germanium from process scrap and exhaust (preform makers recover GeCl4/GeO2 from deposition waste): Already practised and cuts net demand; USGS notes recycled material feeds Western GeCl4 production. [hypothesis]; Other dopants (phosphorus, aluminium, titanium) for some index profiles: Limited; used in niche or specialty fibers, hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: China banned germanium exports to the US in Dec 2024 and keeps licensing; Western prices carry a premium over Chinese domestic prices; one secondary source says exports were near zero in April 2026 and the US ban was suspended until 27 Nov 2026 (unconfirmed, and that date has now passed). [verified] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf>; Shortage: Many US filers report germanium supply disruption and cost increases (Leonardo DRS, MKS, Coherent, Arista). [verified] <https://www.sec.gov/Archives/edgar/data/1833756/000183375626000013/drs-20251231.htm>; Shortage: Germanium dioxide (99.999%) about 19,250 yuan/kg in China, Oct 2026. [hypothesis] <https://news.metal.com/newscontent/104149364-supply-demand-pattern-unchanged-germanium-prices-continue-to-consolidate-on-a-strong-note-smm-germanium-market-weekly-re>; Pricing: Germanium metal sets cost; GeCl4 price tracks metal plus a conversion premium. Chinese licensing gives Chinese refiners leverage over export prices. Tetrachloride-specific price not found. [hypothesis] <https://rareearthexchanges.com/news/ais-fiber-boom-is-igniting-a-germanium-price-surge-but-are-traders-capturing-the-biggest-gains/>
9. **Inputs (suppliers to the makers)**: Germanium metal, concentrates and germanium dioxide (raw_material; constrained: yes); High-purity chlorine and hydrochloric acid (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: High-purity distillation and chlorination equipment (quartz or PTFE-lined, corrosion-resistant) (equipment; constrained: unknown)

### L3 High-purity gallium (6N-7N) (`high-purity-gallium`)

Claims by class: verified 3, management_projection 1, hypothesis 8, unknown 1 | priority high

1. **Product**: Gallium metal refined to 99.9999% (6N) to 99.99999% (7N), as ingots, shot or liquid in sealed polymer or quartz containers, with trace-metal and oxygen/carbon specs; used for GaAs crystal growth (VGF/LEC) and for synthesis of TMGa/TEGa precursors.
2. **Demand growth to 2030**: Not found as a stated figure. Gallium demand is driven by GaAs, GaN and optics; ex-China demand is projected far above ex-China capacity (see capacity). (No source with a 2030 demand figure was read. S&P Global (via Kitco) is cited by a search snippet as projecting an ex-China supply gap of about 678 t; this is hypothesis.) [unknown] <https://www.kitco.com/news/off-the-wire/2026-09-18/niche-metals-test-wests-resilience-chinese-export-curbs>
3. **Makers**: 10 makers: 3 keep_flagged, 7 not_checked; listed: AXT Inc (via China subsidiaries Nanjing JinMei Gallium, ChaoYang JinMei Gallium, MaAnShan JinMei Gallium, ChaoYang ShuoMei High Purity Semiconductor Materials) (Nasdaq:AXTI), 5N Plus (TSX:VNP), Rio Tinto with Indium Corporation (Quebec gallium pilot) (NYSE/LSE/ASX:RIO), DOWA Holdings (DOWA Electronics Materials) (TSE:5714), Sumitomo Chemical (TSE:4005), AXT Inc. raw-material subsidiaries (subsidiary)
4. **Capacity**: World primary low-purity gallium about 900 t output in 2025 against about 1,700 t capacity (USGS); ex-China about 20 t by end-2026 (S&P). 6N-7N high-purity capacity by maker not found. (Both figures are from search-result snippets of USGS and S&P-via-Kitco that I could not open.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf>
5. **Capacity expansions**: Alcoa (Wagerup, Western Australia; with Japan/US government backing); Gallium recovery from alumina refinery liquor, up to 100 t/yr planned; adds up to 100 t/yr (low-purity); unknown; announced [management_projection] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf>; Metlen (Greece, ATHEX:MTLN); Planned gallium plant from Mytilineos alumina refinery; 2027-28 per map record; announced [hypothesis] <https://www.metaltechnews.com/story/2026/08/24/critical-minerals-alliances-2026/allies-challenge-china-gallium-dominance/2904.html>; Rio Tinto with Indium Corporation (Quebec); Pilot gallium recovery and purification, 2027; 2027; announced [hypothesis] <https://www.metaltechnews.com/story/2026/08/24/critical-minerals-alliances-2026/allies-challenge-china-gallium-dominance/2904.html>
6. **Qualification and lead times**: Laser-grade GaAs and precursor makers qualify each gallium lot and source on trace metals (Zn, Cu, Fe, Si, S etc.), oxygen and carbon; a change of gallium source typically needs crystal growth and epi requalification. Duration not found.; lead time unknown (new refineries announced for 2027-28) [hypothesis]
7. **Substitutes**: Recycling of GaAs and GaN scrap (reclaimed gallium): Real and growing but limited by scrap volumes; already part of supply at AXT-like and Japanese producers. [hypothesis]; No substitute element in III-V epitaxy; alternative technologies (silicon photonics, EML on InP) reduce GaAs use only for some links: Low in the short term [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT's refined gallium sales rose in Q3 and 9M 2026 on stronger market demand; its raw materials revenue grew. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>; Shortage: Arista says Chinese export controls on gallium and germanium have caused shortages, longer lead times and price increases for components. [verified] <https://www.sec.gov/Archives/edgar/data/1596532/000159653226000254/anet-20260930.htm>; Shortage: China's unwrought gallium exports fell about 94% from 2024 levels in 2025 and have not recovered; US-specific ban suspended only to Jan 2027 (per search summary). [hypothesis] <https://www.csis.org/analysis/us-china-trade-truce-has-not-solved-gallium-problem>; Shortage: LightPath says China's gallium and germanium export limits are increasingly disruptive. [verified] <https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm>; Pricing: Gallium prices rose sharply as buyers locked in supply before Chinese export controls; no reliable 2026 price series was verified. [hypothesis] <https://www.mining.com/web/gallium-price-jumps-as-buyers-lock-in-supply-before-china-export-controls/>
9. **Inputs (suppliers to the makers)**: Crude gallium from alumina refinery (Bayer) liquor and zinc residues (process; constrained: yes; terminal: By-product raw feedstock); GaAs/GaN scrap recycling for gallium (process; constrained: unknown; terminal: Secondary feedstock)
10. **Expansion equipment**: Gallium purification equipment (electrolysis, vacuum distillation, zone refining) (equipment; constrained: unknown)

### L3 MOCVD-grade phosphine and arsine (`hydride-gases`)

Claims by class: hypothesis 6 | priority low

1. **Product**: Electronic-grade (6N-7N) phosphine (PH3) and arsine (AsH3) in high-pressure cylinders (typically 47 L, up to ~10 kg fill), or in sub-atmospheric adsorbent cylinders (Entegris SDS) for safer delivery, with ppb-level oxygen, water, CO2, hydrocarbon and metal impurity specifications. Often also supplied as dilute mixtures (e.g. 1-20% in H2) for implant, with pure grades for MOCVD of InP, InGaAsP, GaAs and VCSEL epitaxy.
2. **Demand growth to 2030**: Not found as a stated figure. Demand follows InP/GaAs laser epi starts, which feed 800G/1.6T transceivers and CPO lasers (high growth), while phosphine/arsine also serve LED, ion implant and solar markets (flat to modest). (No source in the budget gave a gas-specific growth rate; inference from laser epi demand only.) [hypothesis]
3. **Makers**: 8 makers: 7 keep_flagged, 1 not_checked; listed: Entegris (SDS sub-atmospheric cylinders for arsine, phosphine, GeF4, BF3) (NASDAQ:ENTG), Jiangsu Nata Opto-electronic Material (Nanda Optoelectronic) (SZSE ChiNext:300346), Merck KGaA / EMD Electronics (XETRA:MRK), Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) (TSE:4091), Linde plc (NASDAQ/NYSE:LIN), Air Liquide (Euronext Paris:AI)
4. **Capacity**: Unknown globally. Only datapoint on the map is Jiangsu Nata ~140 t phosphine (map record, unverified here). (I could not open a source stating capacity; web budget (1 search) returned no tonnage figures.) [hypothesis]
5. **Capacity expansions**: Domestic Chinese specialty-gas listed firms (Huate, Kemeite, Jinhong, Nata, Hegas, Haohua); A broker report cited by a search result says these firms plan over RMB 1bn each of investment in expansion of electronic specialty gas projects; not specific to phosphine/arsine.; announced [hypothesis] <https://pdf.dfcfw.com/pdf/H301_AP202305241587131051_1.pdf>
6. **Qualification and lead times**: Customers qualify gas lots against impurity specs and epi mobility/PL results, plus cylinder valve/regulator compatibility and toxic-gas licences for transport and storage. Qualification typically 6-12 months per source (hypothesis); once qualified, epi houses rarely switch.; lead time unknown [hypothesis]
7. **Substitutes**: Tertiarybutylphosphine (TBP) and tertiarybutylarsine (TBAs) liquid precursors, which are much less toxic and are used for safety-driven MOCVD: Niche; needs recipe requalification, higher cost, carbon contamination risk; most InP laser production still uses hydrides. [hypothesis]; MBE solid or cracker sources for P and As: Different growth platform, not a drop-in for MOCVD fabs. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Yellow phosphorus and high-purity arsenic metal (raw_material; constrained: unknown; terminal: Raw material); Toxic-gas cylinders, valves and adsorbent (SDS) packaging (component; constrained: unknown)
10. **Expansion equipment**: Gas panels, mass flow controllers and valves for MOCVD (equipment; constrained: unknown); Scrubbers and abatement for arsine/phosphine exhaust (equipment; constrained: unknown)

### L3 High-purity indium (6N-7N) and InP polycrystalline feedstock (`indium-and-inp-polycrystal`)

Claims by class: verified 2, hypothesis 13 | priority high

1. **Product**: Indium metal, 99.9999% (6N) to 99.99999% (7N), ingots, shot or wire, used as the sole metal feed for trimethylindium (TMIn) and triethylindium, and for InP polycrystal synthesis. It is made from crude/4N indium recovered from zinc-smelter residues and then refined by electrorefining, vacuum distillation and zone refining.
2. **Demand growth to 2030**: Unknown in tonnes for the AI-optics slice. Only generic market forecasts found: one market-research firm projects total indium demand of about 2.68 kt in 2026 rising to 3.73 kt in 2031 (about +39% over five years). Lumentum and LightCounting report InP laser demand about 30% above supply in April 2026. Indium for TMIn and InP is a small share of total tonnage (ITO and solder dominate), so price and export-control exposure matters more than volume. (Japanese search snippet citing a market-research firm (gii.co.jp); the LightCounting and Lumentum figures come from context notes. I could not open the primary reports.) [hypothesis] <https://www.gii.co.jp/report/moi2062126-indium-market-share-analysis-industry-trends.html>
3. **Makers**: 7 makers: 3 keep_flagged, 4 not_checked; listed: Teck Resources Ltd (Trail Operations) (NYSE / TSX:TECK / TECK.B), Korea Zinc Co., Ltd. (KRX:010130), Young Poong Corp. (Seokpo smelter) (KRX:000670), DOWA Holdings (Dowa Metals & Mining) (TSE:5714)
4. **Capacity**: 2025 refinery output (USGS estimate): China about 760 t, South Korea 180 t, Japan 65 t, Canada 40 t. Refinery capacity: China about 1,100 t, South Korea 310 t, Japan 70 t, Canada 70 t. The US recovered no indium from ores in 2025 and imported about 220 t. Global primary refined output was about 1,020 t in 2023 (USGS). These figures cover all grades; the 6N-7N share is not stated anywhere I found. (USGS MCS 2026 figures seen only through a search summary; the PDF was not opened. Class is therefore hypothesis, although USGS is a government source and would be verified if read directly.) [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf>
5. **Capacity expansions**: Korea Zinc (010130.KS); Reports indium output of about 90-100 t per year, 97 t in 2025. Press also mentions a separate rare-metals recovery project (2028 start, 15.5 t per year), but the metal is not named in the snippet and I could not confirm it is indium.; 2028 for the 15.5 t project (unconfirmed); unknown [hypothesis] <https://www.segye.com/newsView/20251019510594>; Rio Tinto with Indium Corporation; First primary gallium extracted in an R&D project. This is gallium, not indium, and is shown only as evidence of Indium Corporation's partner activity.; 2025 annual report; completed [verified] <https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm>; No indium-metal refining expansion by Teck, Dowa, Umicore or Nyrstar found; A Japanese search for Dowa, Sumitomo Metal Mining and Mitsui Kinzoku found no indium refining expansion. JX Advanced Metals is spending up to JPY 120bn over four years on InP substrates (downstream of this node, not indium metal).; 2026-2030; unknown [hypothesis] <https://monoist.itmedia.co.jp/mn/articles/2606/17/news019.html>
6. **Qualification and lead times**: The metal itself needs trace-impurity certification (ICP-MS/GDMS at ppb level for Si, S, Zn, Fe, Cu and others), and the TMIn makers then requalify each indium lot and refiner. For laser-grade epi, the precursor and the epiwafer both have to be requalified at the device maker, and that step is the slow one. Specific months are not stated in anything I read.; lead time Unknown. New refining lines depend on zinc-smelter by-product feed, so output cannot be added without more zinc throughput or new residue sources. [hypothesis]
7. **Substitutes**: No substitute for indium in InP lasers and detectors, or for TMIn in InP and InGaAs epi.: None in the near term. Silicon photonics with external lasers still needs InP CW lasers. Recycling of ITO sputtering scrap (Japan, Korea) can supply 4N feed that is then re-refined to 6N, and that is the main alternative source. [hypothesis]; Non-Chinese primary indium (Korea Zinc, Teck Trail, Nyrstar, Dowa, Umicore) in place of Chinese supply.: Partly feasible, but ex-China capacity is thin: Korea and Japan together are about 380 t of capacity against about 1,100 t in China. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: The SMM average refined indium price is up about 80% cumulatively since the start of 2026. (2026) [hypothesis] <https://news.metal.com/newscontent/104102348-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>; Shortage: Korean press puts the March 2026 average indium price at USD 725/kg, about 85% above a year earlier. Expert Market Research cites about $680/kg global average for Q2 2026. (2026-03) [hypothesis] <https://www.etoday.co.kr/news/view/2566351>; Shortage: China tightened customs scrutiny of indium metal in June 2026. InP has been on China's export control list since Feb 2025, and AXT calls export permits its biggest current challenge. (2026-06) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-06-11/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre>; Shortage: The US Defense Logistics Agency cancelled an indium metal purchase request, with sources citing lack of supply. (unknown) [hypothesis] <https://www.fastmarkets.com/insights/us-defense-logistics-agency-cancels-indium-metal-request-sources-cite-lack-of-supply/>; Shortage: Smelters are moving to separate indium payables in zinc concentrate contracts as prices rise. (2026) [hypothesis] <https://www.fastmarkets.com/insights/rising-indium-prices-drive-shift-towards-separate-concentrate-payables-lme-week/>; Shortage: Teck says improved by-product prices, including indium, lifted Q4 profitability. (2026-02-19) [verified] <https://www.sec.gov/Archives/edgar/data/886986/000088698626000004/teck-20251231xexx991aif.htm>; Pricing: Producers hold pricing power, because indium is a by-product with output tied to zinc throughput. Contract terms are shifting toward separate indium payables. [hypothesis] <https://www.fastmarkets.com/insights/rising-indium-prices-drive-shift-towards-separate-concentrate-payables-lme-week/>
9. **Inputs (suppliers to the makers)**: Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust) (raw_material; constrained: yes; terminal: By-product of mined zinc ore; cannot be decomposed further.); Recycled ITO sputtering-target scrap (4N indium feed) (raw_material; constrained: unknown); High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling (component; constrained: unknown)
10. **Expansion equipment**: Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium (equipment; constrained: unknown)

### L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) (`inp-epiwafers`)

Claims by class: verified 1, hypothesis 12 | priority high

1. **Product**: Indium phosphide substrate wafers (2 to 6 inch, 6-inch ramping) carrying MOCVD-grown multi-quantum-well InGaAsP/InGaAlAs laser, EAM and InGaAs PIN/APD layer stacks, with thickness, composition and wavelength uniformity held to the customer design spec; supplied epi-ready, often with a second regrowth done at the chip fab.
2. **Demand growth to 2030**: Not quantified for epi specifically. Qualitative only: Lumentum CEO says the InP supply-demand gap exceeds DRAM/NAND gaps; Chinese press cites a 2026 global InP gap above 70%. Demand follows 800G/1.6T transceiver and CPO laser volumes. (Press and search-snippet statements; no primary-source number found for epi.) [hypothesis] <https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/>
3. **Makers**: 14 makers: 1 keep, 12 keep_flagged, 1 not_checked; listed: IQE plc (LSE AIM:IQE.L), LandMark Optoelectronics (聯亞光電) (TPEx:3081.TWO), IntelliEPI (英特磊) (TPEx:4971.TWO), Sumitomo Chemical (TSE:4005.T), LandMark Optoelectronics (LuxNet) (TPEx:3081), Visual Photonics Epitaxy (VPEC) (TWSE:2455)
4. **Capacity**: Total merchant plus captive InP epi capacity not found. Known fragments: Sanan (SSE:600703) says its InP optical-chip capacity is 2,750 wafers/month, with epitaxy expanded to near 6,000 wafers/month; Sumitomo Chemical started mass production of 4-inch InP epi at Ibaraki in Aug 2026 (volume not found). (Company statements reported via search snippets; units and wafer sizes not comparable.) [hypothesis] <https://www.trendforce.com/news/2026/09/03/news-inp-sector-gains-traction-sumitomo-initiates-epitaxial-wafer-mass-production-wuhan-tianyuan-enters-market-via-cny-7-5-million-acquisition/>
5. **Capacity expansions**: Sumitomo Chemical (TSE:4005); Mass production of 4-inch InP epitaxial wafers at Ibaraki Works, commercial sales started; Aug 31 2026; completed [hypothesis] <https://www.trendforce.com/news/2026/09/03/news-inp-sector-gains-traction-sumitomo-initiates-epitaxial-wafer-mass-production-wuhan-tianyuan-enters-market-via-cny-7-5-million-acquisition/>; Sanan Optoelectronics (SSE:600703); 6-inch InP optical chip mass production; epitaxy expansion toward ~6,000 wafers/month; 2026; under_construction [hypothesis] <https://finance.eastmoney.com/a/202608223850129153.html>; IQE (LSE:IQE); Multi-year exclusive InP epi supply agreement with Tower Semiconductor; 2026; announced [hypothesis] <https://www.trendforce.com/news/2026/09/03/news-inp-sector-gains-traction-sumitomo-initiates-epitaxial-wafer-mass-production-wuhan-tianyuan-enters-market-via-cny-7-5-million-acquisition/>; Coherent (NYSE:COHR); Moving Sherman TX and Jarfalla Sweden InP fabs from 3-inch to 6-inch; 2026; under_construction [verified] <https://www.coherent.com/blog/indium-phosphide-wafer-fab.html>
6. **Qualification and lead times**: Customer qualification of a new epi source typically exceeds 2 years for InP foundry capacity (sponsored article); includes device reliability burn-in, wavelength and thickness uniformity, defect density and substrate-lot qualification. Chinese sources report 24-40 week InP substrate lead times, with prepayments of 30-50%.; lead time Qualification over 2 years (hypothesis); substrate lead time 24-40 weeks (hypothesis); MOCVD tool lead times long. [hypothesis] <https://www.datacenterfrontier.com/sponsored/article/55394097/inp-capacity-arms-race-how-ai-driven-optical-interconnects-are-reshaping-the-semiconductor-value-chain>
7. **Substitutes**: In-house epi growth at integrated laser makers: Already the dominant route; only the largest firms can afford it. [hypothesis]; GaAs-based VCSELs / silicon photonics with Ge detectors and external CW lasers (still InP lasers): Short reach only; CW source for SiPh still needs InP epi, so reduces EML epi but not InP epi overall. [hypothesis]; Heterogeneous III-V on silicon (Intel 300mm, Tower/IQE) and quantum-dot lasers on GaAs/Si: Emerging; still uses InP or GaAs epi and years from volume. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Lumentum CEO says InP supply-demand gap exceeds DRAM and NAND; shortage expected beyond 2027. [hypothesis] <https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/>; Shortage: NVIDIA committed US$2B to each of two InP suppliers with long-term supply agreements (March 2026). [hypothesis] <https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/>; Shortage: InP substrate lead times 24-40 weeks, some buyers prepay 30-50%. [hypothesis] <https://finance.eastmoney.com/a/202608223850129153.html>
9. **Inputs (suppliers to the makers)**: Indium phosphide (InP) substrates (material; constrained: yes); Metalorganic precursors (chemical; constrained: unknown); MOCVD-grade phosphine and arsine (chemical; constrained: unknown)
10. **Expansion equipment**: MOCVD reactors for InP (equipment; constrained: yes); SiC-coated graphite susceptors (component; constrained: unknown; terminal: yes); In-situ MOCVD metrology (equipment; constrained: unknown; terminal: yes)

### L3 Indium phosphide (InP) substrates, 2- to 6-inch (`inp-substrates`)

Claims by class: verified 4, hypothesis 13 | priority high

1. **Product**: Single-crystal InP wafers, 50 to 150 mm diameter, n-type (S-doped) and semi-insulating (Fe-doped) grades, grown by VGF/VB (some LEC), epi-ready polished, low etch-pit density, delivered cassette- or single-wafer-packed.
2. **Demand growth to 2030**: Unquantified by primary sources. Secondary estimate: 2026 global demand near 2.0M wafers (4-inch equivalent), 2.5-2.8M in 2027 (about 25-40% a year). AXT management says it has more than quadrupled its 2026 InP revenue opportunity versus the start of the year. 2030 figure not found. (Chinese press summary of an analyst estimate (via web search snippet, not opened); AXT quote is management statement. Demand drivers are 800G/1.6T/3.2T transceivers needing more EML/CW lasers and a shift toward co-packaged optics external lasers.) [hypothesis] <https://www.huxiu.com/article/4885116.html>
3. **Makers**: 10 makers: 1 keep, 5 keep_flagged, 4 not_checked; listed: Sumitomo Electric Industries (TSE:5802.T), AXT Inc. (Beijing Tongmei) (NASDAQ:AXTI), JX Advanced Metals (TSE:5016.T), Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao (SZSE:002428.SZ), Wuhan Tianyuan / Zhongxun Semiconductor (subsidiary), Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) (Shenzhen Stock Exchange:002428)
4. **Capacity**: Global capacity not stated in any primary source. Reported shares (secondary): AXT plus Sumitomo almost 80% of supply, JX about 10%; other source says three firms >90%. AXT committed to double InP capacity in 2026 and says it has surpassed that goal (absolute wafer numbers not found). Yunnan Xinyao reportedly signed about 220,000 wafer orders for 2026 (unit/size unclear). (Reuters-via-search summary and Chinese broker report snippets; no primary capacity table located.) [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-06-11/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre>
5. **Capacity expansions**: AXT Inc (Beijing Tongmei); Doubling of InP capacity committed for 2026, goal stated as surpassed; 6-inch InP development; plans Hong Kong listing of the InP business; acquisition to support manufacturing expansion in China; adds More than 2x vs start of 2026 (management); wafer count not stated; 2026; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>; Sumitomo Electric (5802.T); Reported plan to raise InP substrate capacity to about 3x the 2024 level by 2028; adds about 3x vs 2024; 2024-2028; announced [hypothesis] <https://www.scmp.com/tech/tech-trends/article/3364327/next-silicon-ai-data-centre-material-faces-price-spike-amid-china-supply-crunch>; JX Advanced Metals (5016.T); Reported JPY3.3bn investment for about +50% capacity vs 2025; map record says new capacity arrives after 2028; a May 2026 newsletter says no expansion announced (conflict); adds about +50% vs 2025 (unconfirmed); after 2028; announced [hypothesis] <https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/>; Yunnan Germanium / Yunnan Xinyao (002428.SZ); InP substrate project reaching full output 2H27 (from map record); reportedly claims ~80% of China's domestic InP substrate market and #3 globally; 6-inch epi process with Jiufengshan Lab; adds not stated; full output 2H27; under_construction [hypothesis] <https://www.huxiu.com/article/4885116.html>
6. **Qualification and lead times**: Customer qualification of each substrate source by laser/PD makers: crystal EPD, flatness/TTV, surface particle and epi-ready quality, then epi-growth and device reliability testing (Telcordia-type) on the lasers. Switching substrate supplier typically needs a new epi run and reliability data; 6-inch needs matched MOCVD tools and process. Export licence is also needed for Chinese-origin wafers.; lead time Substrate delivery lead times of 24-40 weeks reported in 2026 (map record; Chinese press); new crystal-growth capacity 18 months to several years. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1828805/000121390026119000/ea031196101ex99-1.htm>
7. **Substitutes**: GaAs/Si-based lasers (VCSELs for short reach; silicon photonics with external CW laser still needs InP laser): Partial for short-reach only; InP remains required for 1310/1550 nm lasers and fast PDs. [hypothesis]; Heterogeneous InP-on-silicon bonding and migration from 3-4 inch to 6-inch wafers: Reduces InP area per device (6-inch gives roughly 2-4x more die per wafer than 3-4 inch) but still needs InP wafers; 6-inch yield is still immature. [hypothesis]; Quantum-dot lasers grown on GaAs or Si (e.g. 1310 nm): Early commercial; not yet substituting for high-speed EMLs at volume. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: 6-inch InP wafer average price reported up about 250% to around $5,000 since China's export restrictions [hypothesis] <https://www.kitco.com/news/off-the-wire/2026-06-11/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre>; Shortage: China has required export permits on InP wafers since Feb 4, 2025; AXT depends on receipt of permits [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>; Shortage: AXT revenue +162% y/y to record $73.4M in Q3 2026 on InP demand [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926033941/ex_1013304.htm>; Shortage: Customers pre-paying to lock in upstream chip/substrate supply (Zhongji Innolight prepayments sharply up in 1H26); NVIDIA reported to have committed $2bn each to two suppliers with long-term agreements (March 2026) [hypothesis] <https://www.huxiu.com/article/4885116.html>; Shortage: Lumentum CEO reportedly said InP supply-demand gap exceeds DRAM/NAND; tightness may last to 2028 [hypothesis] <https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/>; Shortage: Downstream buyers confirm tightness: POET depends on limited suppliers of InP epi wafers [verified] <https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm>; Pricing: Substrate makers have raised prices sharply; JPMorgan reportedly expects JX to introduce price revisions of 2-3x prior levels [hypothesis] <https://www.scmp.com/tech/tech-trends/article/3364327/next-silicon-ai-data-centre-material-faces-price-spike-amid-china-supply-crunch>
9. **Inputs (suppliers to the makers)**: 6N-7N high-purity indium metal (raw_material; constrained: unknown); InP polycrystal synthesis systems and 6N-7N indium and red phosphorus (process; constrained: unknown); High-purity red/yellow phosphorus and 7N arsenic (raw_material; constrained: unknown); Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (component; constrained: unknown)
10. **Expansion equipment**: VGF/VB crystal growth furnaces for InP and GaAs (equipment; constrained: unknown); High-pressure InP synthesis furnaces (equipment; constrained: unknown); Wire saws, grinders, polishers and cleaning tools for wafering (equipment; constrained: no)

### L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) (`mocvd-precursors`)

Claims by class: hypothesis 15, unknown 1 | priority high

1. **Product**: Electronic/semiconductor-grade metalorganics (trimethylindium TMIn, triethylindium, TMGa/TEGa, TMAl, DEZn, dopants such as DMZn/CBr4/disilane) at 6N-7N metal purity with ppb-level oxygen, water and Si/C/Zn impurities, supplied as solid TMIn or liquids in electropolished stainless bubblers/cylinders; plus 6N-7N phosphine and arsine in cylinders (including sub-atmospheric adsorbent SDS cylinders). Laser/photodetector InP epi (EML, CW-DFB, PIN/APD) is the most purity-sensitive use because residual oxygen and carbon degrade carrier lifetime and laser yield. Solid-TMIn delivery stability (vapor pressure consistency) is an additional spec.
2. **Demand growth to 2030**: No primary-source tonnage forecast found. Directional only: InP-based 800G/1.6T optical demand is pulling InP substrates and epi up sharply (AXT reports Q3-2026 revenue +162% y/y on InP; JX plans ~3x InP substrate capacity by 2030 vs 2025, ~10x per Taiwanese press). Third-party market reports put TMIn at roughly $47M (2025) to $54.5M (2026) with 7.5% CAGR, or $82.5M in 2026 rising to $185M by 2035, and they disagree by about 2x, so the market is small in dollars and the forecasts are unreliable. (Precursor demand scales with InP epi wafer starts, which scale with laser count per transceiver (1.6T needs more lasers). Because TMIn is consumed in grams per wafer-run, dollar demand is small compared with the cost of an outage to the laser chain. No verified tonnes figure.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926033941/ex_1013304.htm>
3. **Makers**: 14 makers: 9 keep_flagged, 5 not_checked; listed: Jiangsu Nata Opto-electronic Material (SZSE ChiNext:300346), JX Advanced Metals (TSE:5016), Merck KGaA / EMD Electronics (XETRA:MRK), Air Liquide (Euronext Paris:AI), Entegris (Nasdaq:ENTG), Albemarle (NYSE:ALB)
4. **Capacity**: Only one maker-level figure found: Jiangsu Nata (300346.SZ) TMIn nameplate 5 t/yr, of which high-purity (laser-grade) about 2 t/yr (up from earlier figure, raised per company reply); a third-party article claims 1.5 t/yr of 7N optical-chip TMIn, full, with orders booked to 2027, and >80% domestic share (unconfirmed by company). Nata phosphine ~140 t/yr from existing engine map (not re-verified here). World total electronic-grade TMIn, TMGa, arsine and phosphine capacity not found. (Company interactive-platform reply (secondary retelling via web-search summary, not opened). Global capacity by maker not published; Nouryon, Merck/EMD, JX, UP Chemical, Adeka/Tosoh do not disclose.) [unknown] <https://wap.stockstar.com/detail/RB2026072500006368>
5. **Capacity expansions**: Jiangsu Nata Opto-electronic (300346.SZ); Raised high-purity TMIn capacity to ~2 t/yr within 5 t/yr total, per company reply on investor platform; adds high-purity share raised to about 2 t/yr; capex unknown; 2026; completed [hypothesis] <https://wap.stockstar.com/detail/RB2026072500006368>; Nippon Chemical Industrial (4092.T); Expand high-purity red phosphorus production at Fukushima No.2 plant (phosphorus feed for InP polycrystal/dopants), about +60% capacity; adds about +60% vs current; capex unknown; completion and start of operations FY2027; announced [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2608/13/news030.html>; JX Advanced Metals (5016.T); InP substrate expansion (demand pull on TMIn/TEIn); reported price hikes, with press tying them to trimethylindium and triethylindium cost pass-through; adds 3x InP substrates vs 2025 (Japanese press) / 10x (Taiwanese press); capex unknown; 2030 target; announced [hypothesis] <https://technews.tw/2026/06/17/jx-metals-expands-inp-substrate-production-tenfold-customer-demand-plans-price-hike/>; Aeluma (ALMU); Customer-side: bought Aixtron 200 mm MOCVD system for non-InP photonics (consumes TMGa/TMAl/arsine); adds unknown; capex unknown; 2026-11; announced [hypothesis] <https://www.sec.gov/Archives/edgar/data/1828805/000121390026119000/ea031196101ex99-1.htm>
6. **Qualification and lead times**: Laser-grade epi requires per-lot certificates (ICP-MS metals, GC/FTIR impurities, O/H2O), then growth of test structures (PL, SIMS, mobility, laser threshold/lifetime) on the customer's own MOCVD reactor; any change of precursor source or bubbler fill process normally triggers requalification. Solid TMIn needs delivery-rate stability testing. Telecom/datacom laser reliability testing (burn-in, Telcordia-type lifetime) extends this.; lead time Not found in a primary source; industry practice is roughly 6-18 months for new precursor source qualification at an InP laser epi house (hypothesis, not verified). [hypothesis]
7. **Substitutes**: Alternative indium sources/forms (triethylindium, solid-source TMIn from a different maker): Medium for sourcing within qualified makers; TEIn is also hit by the same indium cost. Each switch needs requalification. [hypothesis]; Non-InP photonics (GaAs/SiPh/TFLN lasers or external CW sources, VCSEL multimode): Low-medium. Aeluma explicitly buying Aixtron MOCVD for non-InP photonics; but long-reach EML/CW lasers for 800G/1.6T DR/FR remain InP. These substitutes still use TMGa/TMAl/arsine so they do not remove the node. [hypothesis]; Solid-source MBE (elemental In, P cracker) replacing MOCVD for some InP epi: Low for volume; MBE throughput is much lower and the industry is MOCVD-based. [hypothesis]; Safer alternatives to arsine/phosphine (TBAs, TBP): Medium; used in some lines for safety, but not drop-in for qualified laser recipes. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Indium refined prices at decade highs: Rotterdam benchmark $500-600/kg Feb 2026; SMM refined indium about +80% cumulative in 2026 (date unclear). Engine map: 6N indium ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026). [hypothesis] <https://news.metal.com/newscontent/MEYHICMJFQ7INA4FCWCMUFSH47B4E3DUMRVOEWI-indium-prices-continue-to-rise-smm-indium-spot-weekly-review>; Shortage: China's Feb-2025 export controls on indium compounds (InP, TMIn, TEIn and production technology) were left out of the Nov-2025 trade truce that paused gallium/germanium/antimony controls; precursor makers outside China depend on non-Chinese indium refining. [hypothesis] <https://www.csis.org/analysis/us-china-trade-truce-has-not-solved-gallium-problem>; Shortage: Gallium spot hit record $1,850/kg in April 2026 (Fastmarkets); Chinese unwrought gallium exports down 94% in 2025 vs 2024. Raises TMGa input cost. [hypothesis] <https://www.mining.com/web/gallium-price-jumps-as-buyers-lock-in-supply-before-china-export-controls/>; Shortage: Nata high-purity TMIn reported full with orders booked to 2027 (third-party, unconfirmed). [hypothesis] <https://wap.stockstar.com/detail/RB2026072500006368>; Pricing: Press says JX InP substrate price revisions could double or triple prices and flow through to TMIn/TEIn; no JX-published TMIn price list or percentage found. (2026-06) [hypothesis] <https://technews.tw/2026/06/17/jx-metals-expands-inp-substrate-production-tenfold-customer-demand-plans-price-hike/>
9. **Inputs (suppliers to the makers)**: High-purity indium (6N-7N) refined from zinc by-product (raw_material; constrained: yes); High-purity gallium (6N-7N) (raw_material; constrained: yes); High-purity red/yellow phosphorus and 7N arsenic (raw_material; constrained: unknown); Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification (chemical; constrained: unknown)
10. **Expansion equipment**: Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers (equipment; constrained: unknown); MOCVD reactors (consumers of the precursors; gate on epi growth) (equipment; constrained: unknown); ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification (equipment; constrained: unknown)

### L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) (`optical-fiber-preform`)

Claims by class: verified 2, calculated 1, management_projection 2, hypothesis 11 | priority high

1. **Product**: Single-mode G.652D and bend-insensitive G.657.A1/A2 glass optical fiber (125 um cladding, coated, on spools) and OM3/OM4/OM5 multimode fiber, drawn from a solid glass preform rod (typically 100-200+ mm diameter).
2. **Demand growth to 2030**: No 2030 figure found. 2026 global shortfall estimated at about 180 million fiber-km (over 16% of demand). G.657.A2 data-center fiber: 2026 demand about 370 million core-km vs effective capacity 200-210 million (46% gap). Corning Enterprise Networks sales up 65% y/y in Q2 2026. (Press reports citing CRU/TrendForce; Corning figure is from its filing (verified).) [hypothesis] <https://www.trendforce.com/presscenter/news/20261019-13275.html>
3. **Makers**: 17 makers: 2 keep, 13 keep_flagged, 2 not_checked; listed: Corning (NYSE:GLW), Fujikura (TSE:5803.T), Sumitomo Electric Industries (TSE:5802.T), Furukawa Electric (incl. OFS) (TSE:5801.T), Yangtze Optical Fibre and Cable (YOFC) (SSE / HKEX:601869.SS / 6869.HK), Hengtong Optic-Electric (SSE:600487.SS)
4. **Capacity**: Global total not found in a primary source. Utilization about 92% in 2026 (reported). G.657.A2 effective capacity about 200-210 million core-km (reported). YOFC reported at about 5,600 t/yr preform capacity, largest in the world (press). Hengtong plans +800 t/yr. (Press and industry-report snippets I could not open; no filing figure for total fiber-km or preform tonnage.) [hypothesis] <https://www.trendforce.com/presscenter/news/20261019-13275.html>
5. **Capacity expansions**: Corning (NYSE:GLW); With NVIDIA: expand US optical connectivity capacity 10x and US fiber production capacity by more than 50%; adds +50% US fiber capacity; capex not stated in source read; 2026 onward; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000253/glw-20260728xex99xq22026.htm>; Corning; Expects to increase capacity and technology as required, sharing risk with customers (Springboard, $4B incremental sales); adds not stated; capex not stated; by end 2026; announced [management_projection] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm>; Hengtong Optic-Electric (600487.SS); New 800 t/yr preform capacity at Inner Mongolia base; adds 800 t/yr preform; capex not found; not found; announced [hypothesis] <https://finance.eastmoney.com/a/202609113871911665.html>; FiberHome (600498.SS); Preform project with about 2-year build; adds not found; capex not found; about 2 years; under_construction [hypothesis] <https://finance.eastmoney.com/a/202609113871911665.html>
6. **Qualification and lead times**: ITU-T G.652D / G.657.A1/A2 and IEC 60793 compliance (attenuation, macrobend loss, geometry, hydrogen sensitivity), cable-maker and operator plant audits and field trials; operator tenders pre-qualify suppliers (e.g. China Telecom 2026-27 outdoor cable tender, 18 suppliers). A new preform line needs months of tuning and yield ramp.; lead time Preform capacity expansion 18-24 months (reported); finished fiber lead times reported 20 weeks for large buyers and up to a year for small ones. [hypothesis] <https://iconnect007.com/article/152032/optical-fiber-prices-surge-amid-data-centerdriven-shortages-through-2028/152029/ein>
7. **Substitutes**: Multicore and hollow-core fiber to raise capacity per strand: Early; still needs preforms and not volume-ready in 2026-2028 [hypothesis]; Copper (DAC/AEC) for very short in-rack links; higher lane speeds so fewer fibers per Tbps: Partial and already used; scale-out and scale-across links still need fiber [hypothesis]; Shifting grade mix (G.652D or multimode instead of BIF): Limited; all grades draw on the same preform capacity, and the Chinese shift to G.657A caused secondary G.652 tightness [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Spot price of finished fiber 2.8-5x 2025; BIF for data centers more than 5x 2025 in 2026; utilization 92%; inventory down to 1 month; shortage through at least 2028 [hypothesis] <https://www.trendforce.com/presscenter/news/20261019-13275.html>; Shortage: China: G.652D preform quotes up over 180% and G.657.A2 preform up nearly 550% vs early 2025; G.652D fiber RMB 32.25 to 95.78 per core-km Jan-Jun 2026; 17 of 18 shortlisted suppliers bid at the cap in the China Telecom tender; listed firms say tightness may last to 2027 [hypothesis] <https://finance.eastmoney.com/a/202606233778478541.html>; Shortage: Optical Cable Corp (cable maker, a buyer) says the industry is experiencing optical fiber shortages and delays due to data center demand, and fiber pricing has been rising significantly [verified] <https://www.sec.gov/Archives/edgar/data/1000230/000143774926020157/ex_974887.htm>; Shortage: Long-term agreements: Corning multiyear multibillion-dollar supply agreement with Amazon and NVIDIA partnership (verified in filing); Verizon-Corning 129M fiber-km 2027-2032 and Meta deal from press/call only [verified] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000253/glw-20260728xex99xq22026.htm>; Pricing: Corning Optical Communications net income $438M vs $247M a year earlier (+77%) on sales +32% (Q2 2026 vs Q2 2025): 438/247 = 1.77 [calculated] <https://www.sec.gov/Archives/edgar/data/24741/000002474126000253/glw-20260728xex99xq22026.htm>; Pricing: Buyers sign long-term agreements and bids hit price caps in Chinese tenders, indicating supplier pricing power [hypothesis] <https://finance.eastmoney.com/a/202606233778478541.html>
9. **Inputs (suppliers to the makers)**: Germanium tetrachloride (GeCl4), fiber-optic grade (chemical; constrained: unknown); Silicon tetrachloride (SiCl4), fiber grade (chemical; constrained: unknown); Synthetic and fused silica substrate tubes, rods and overcladding tubes (material; constrained: unknown); Fluorine dopants (SiF4, C2F6), oxygen, chlorine and helium (chemical; constrained: unknown; terminal: Commodity or specialty gases; helium has its own node in the ai-chips chain); UV-curable acrylate fiber coating resins (chemical; constrained: unknown)
10. **Expansion equipment**: Preform deposition lathes (MCVD/PCVD/OVD/VAD), sintering furnaces and overcladding equipment (equipment; constrained: yes); Optical fiber draw towers and coating/curing systems (equipment; constrained: unknown)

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

### L3 Photonics-SOI wafers (200/300mm) (`photonics-soi-wafers`)

Claims by class: verified 1, management_projection 3, hypothesis 6 | priority high

1. **Product**: SOI wafers with a buried oxide (BOX) of roughly 2-3 micrometres and a top silicon device layer of about 220 nm (some 300 nm) with tight thickness uniformity, in 200mm and 300mm diameters. Delivered as polished prime wafers to silicon photonics foundries. Exact grade specs are customer-specific and were not found in public sources (hypothesis).
2. **Demand growth to 2030**: Very high. Soitec photonics-SOI revenue passed $100M in FY2026 (ended March 2026) and Soitec guided FY2027 to more than double (a later press report cites $250-300M, a Chinese-language report says at least $200M). No 2030 market figure found. (Company statements reported in press; no independent 2030 forecast was found. Soitec states roughly $1.2bn of customer capacity reservation commitments, most running through 2028.) [management_projection] <https://www.thestar.com.my/tech/tech-news/2026/08/31/soitec-locks-customers-into-multi-year-deals-as-ai-wafer-demand-surges>
3. **Makers**: 8 makers: 1 keep, 5 keep_flagged, 2 not_checked; listed: Soitec (Euronext Paris:SOI.PA), Shin-Etsu Handotai (Shin-Etsu Chemical) (subsidiary), GlobalWafers (TPEx:6488.TWO), Soitec S.A. (Euronext Paris:SOI), National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic (Shanghai STAR Market:688126), Shin-Etsu Chemical (Shin-Etsu Handotai) (Tokyo Stock Exchange:4063)
4. **Capacity**: Not disclosed in wafers per year. Soitec has qualified its Singapore (Pasir Ris) 300mm SOI fab with first customers and is converting its Bernin 4 fab (France) to SOI. FY27 capex about EUR 130M. Soitec has said no new plant needed until about 2029 (map record). Total market volume unknown. (Press summaries of Soitec results; wafer-count capacity not found) [hypothesis] <https://live.euronext.com/en/products/equities/company-news/2026-05-27-soitec-reports-fourth-quarter-revenue-and-full-year>
5. **Capacity expansions**: Soitec; Qualified 300mm SOI in Singapore with first customers; converting Bernin 4 to SOI; FY27 capex cash-out about EUR 130M; capex about EUR 130M FY27 cash-out; FY2027; under_construction [management_projection] <https://live.euronext.com/en/products/equities/company-news/2026-05-27-soitec-reports-fourth-quarter-revenue-and-full-year>; NSIG (Shanghai Silicon Industry Group, 688126) via subsidiary Xin Ao Xin Yi (Sino Wafer 300mm); 300mm SOI mass-production breakthrough in 2026; new Soitec licence extended from 200mm to 300mm (10-year term, March 2026); volume photonics SOI shipments expected 2027; 2026-2027; under_construction [management_projection] <https://finance.eastmoney.com/a/202609273884525945.html>
6. **Qualification and lead times**: A foundry must requalify its whole silicon photonics process flow (waveguide loss, thickness-driven phase and coupling behaviour, modulators) on any new SOI source. GlobalFoundries states that if it could not obtain 300mm SOI from Soitec, its primary supplier, it would take an extended period to find a replacement on commercially acceptable terms. Soitec fabs qualified: France (Bernin) and Singapore.; lead time Extended; typically many quarters to over a year for a foundry to requalify a new substrate source (hypothesis). Customers reserve capacity with deposits through 2028. [verified] <https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm>
7. **Substitutes**: Bulk-silicon silicon photonics processes: Low to moderate; some research and a few foundry efforts, but high-volume transceiver PICs use SOI today (hypothesis) [hypothesis]; Silicon nitride (SiN) waveguide platforms and thin-film lithium niobate / InP photonics for some functions: Partial: used for low-loss or modulator functions, not a drop-in replacement for SOI modulator/detector platforms [hypothesis]; SOI from alternative makers (Shin-Etsu, NSIG, Okmetic-type bonded SOI): Possible for 200mm/legacy; 300mm photonics-grade volume from non-Soitec sources is not established; requires requalification [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Soitec reports 2027 capacity already locked by reservations; Chinese press quotes Soitec executives saying 2027 releasable capacity is pre-booked [hypothesis] <https://news.10jqka.com.cn/20260916/c679940522.shtml>; Pricing: Soitec requires deposits and multi-year capacity reservation agreements from photonics SOI customers (commitments about $1.2bn, most through 2028), a sign of seller pricing power and allocation [hypothesis] <https://finimize.com/content/soitec-wants-ai-optics-customers-to-put-money-down>
9. **Inputs (suppliers to the makers)**: 300 mm prime silicon wafers (donor and handle wafers) (material; constrained: unknown)
10. **Expansion equipment**: High-dose hydrogen/helium ion implanters for Smart Cut (equipment; constrained: unknown); Wafer bonding and plasma activation tools (equipment; constrained: unknown); High-temperature anneal furnaces, CMP/finishing and film-thickness metrology (equipment; constrained: unknown)

### L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) (`cpo-advanced-packaging`)

Claims by class: management_projection 1, hypothesis 10 | priority medium

1. **Product**: Packaged co-packaged-optics assembly: a photonic IC (PIC) stacked with its electronic IC (EIC) as an optical engine (e.g. TSMC COUPE with SoIC-X hybrid bonding), then mounted on the same substrate/interposer as the switch or XPU ASIC (CoWoS, FOCoS-Bridge, EMIB-class), with fibre-array/connector attach, external laser interface and tested known-good output. Form: substrate-level multi-die module, leading-edge 2.5D/3D interposer-class.
2. **Demand growth to 2030**: Unknown as a unit figure. Directional: TSMC plans COUPE on substrate mass production 2H26, TC-bonded optical engines 2027, turnkey CPO services 2029; Morgan Stanley (via TechNews) cited TSMC PIC capacity of about 500 wafers/month rising to ~10,000 by Q1 2027. (Press and analyst figures from web snippets; no company discloses CPO volumes. Not opened.) [hypothesis] <https://technews.tw/2026/03/17/silicon-photonics-hits-the-market-tsmc-and-ase-spearhead-taiwans-strategic-push/>
3. **Makers**: 8 makers: 1 keep, 3 keep_flagged, 4 not_checked; listed: ASE Technology Holding Co., Ltd. (NYSE / TWSE:ASX / 3711.TW), Amkor Technology, Inc. (Nasdaq:AMKR), TSMC (TWSE / NYSE:2330 / TSM), Powertech Technology Inc. (PTI) (TWSE:6239), Himax Technologies (with FOCI) (NASDAQ:HIMX), Intel (Foundry packaging, EMIB; silicon photonics) (NASDAQ:INTC)
4. **Capacity**: Not disclosed by any maker. CPO shares CoWoS-class capacity; TSMC CoWoS reportedly ~70k wafers/month 2025 to ~130-140k by end-2026 with ~20% supply gap (press). (Industry press estimate; CPO-specific lines not broken out) [hypothesis] <https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/>
5. **Capacity expansions**: TSMC; COUPE (SoIC-X PIC+EIC) on substrate mass production 2H26; TC-bonded optical engines 2027; turnkey CPO 2029; 2H26-2029; announced [management_projection] <https://www.trendforce.com/news/2026/05/18/news-tsmc-targets-2h26-coupe-on-substrate-nvidia-could-eye-long-term-substrate-deals-amid-cpo-push/>; ASE Technology Holding; CEO reportedly says CPO mass production this year; capex focus on wafer test capacity with tools installed from Q4 2026, ramp 2027; 2026-2027; announced [hypothesis] <https://www.trendforce.com/news/2026/05/05/news-ase-powertech-kyec-capex-may-hit-nt370b-this-year-as-ai-drives-record-osat-investment/>; Powertech Technology (6239.TW); Expanding into CPO and FOPLP; full-year capex raised from NT$40B to NT$50B; FOPLP customer verification by end-2026, mass production early 2027; 2026-2028; announced [hypothesis] <https://www.trendforce.com/news/2026/05/05/news-ase-powertech-kyec-capex-may-hit-nt370b-this-year-as-ai-drives-record-osat-investment/>
6. **Qualification and lead times**: Customer (Nvidia, Broadcom, hyperscaler) qualification of the full optical engine + ASIC package: hybrid-bond/TC-bond yield, optical alignment and fibre-attach reliability, thermal cycling, optical known-good-die test, laser interface (ELS) compatibility. Qualification status and lead times are not disclosed.; lead time Not disclosed; capital equipment lead times for related components 3-4 months per map record (hypothesis); multi-quarter customer qualification assumed [hypothesis] <https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm>
7. **Substitutes**: Pluggable transceivers (EML/SiPh, LPO) and near-packaged optics, avoiding co-packaging: High and currently dominant; CPO adoption pace depends on packaging yield [hypothesis]; In-house assembly at module makers or optical-engine vendors using non-CoWoS substrate flows: Medium for low volume; hard for ASIC-adjacent hybrid bonding [hypothesis]; Active electrical cables / copper for short reach: Partial, limited by reach at 200G+/lane [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CoWoS-class capacity remains short (~20% gap in 2026), and TSMC is outsourcing CoW steps to OSATs; CPO competes for the same lines [hypothesis] <https://www.trendforce.com/news/2026-08-05/news-tsmc-reportedly-expands-outsourcing-of-key-cowos-front-end-step-to-osats-amid-rising-nvidia-asic-demand/>; Pricing: No CPO-specific price increase found; pricing power sits with TSMC/ASE via CoWoS-class scarcity. Unknown. [hypothesis] <https://www.trendforce.com/news/2026/05/05/news-ase-powertech-kyec-capex-may-hit-nt370b-this-year-as-ai-drives-record-osat-investment/>
9. **Inputs (suppliers to the makers)**: ABF / FC-BGA package substrates (component; constrained: yes); Silicon photonics PICs (wafers) (component; constrained: unknown); Fibre array units / connectors (component; constrained: unknown)
10. **Expansion equipment**: Thermo-compression and hybrid bonders (equipment; constrained: unknown); Active-alignment die bonders (equipment; constrained: unknown); Optical wafer / known-good-die test (equipment; constrained: unknown)

### L4 Precision die bonders and active-alignment / fiber-coupling equipment (`die-bonders-active-alignment`)

Claims by class: hypothesis 8, unknown 1 | priority high

1. **Product**: Automated sub-micron die-attach and multi-axis (5-6 axis) active-alignment cells: placement accuracy about 0.5-1 micron or better, closed-loop optical power feedback, UV-cure adhesive or laser-weld attach, integrated vision, optional inline electro-optical test; sold as standalone machines or production lines. (Specs from general knowledge, hypothesis.)
2. **Demand growth to 2030**: A third-party report sizes the CPO multichannel fibre-array active-alignment equipment niche at USD 118M in 2026 growing to USD 540M by 2032 (about 4.6x in 6 years). The pluggable-transceiver bonder base is larger and not separately sized. (Single report listing seen only as a search snippet; methodology unknown.) [hypothesis] <https://www.knowledge-sourcing.com/report/multichannel-fiber-array-active-alignment-equipment-for-co-packaged-optics-market>
3. **Makers**: 24 makers: 10 keep_flagged, 14 not_checked; listed: Mycronic (MRSI Systems) (Nasdaq Stockholm:MYCR.ST), RoboTechnik (ficonTEC) (SZSE ChiNext / HKEX:300757.SZ (A); H-share listed HKEX 2026-09-29), TOYO Automation (東佑達) (public), GMT Global (高明鐵) (public), Allring Tech (萬潤) (TPEx:6187.TWO), Hiwin Mikrosystem (大銀微系統) (TWSE:4576.TW)
4. **Capacity**: Unknown. No maker publishes units per year. Makers are adding shifts (map record), and component lead times are 3-4 months. (Not found in SEC filings or the one web search used.) [unknown]
5. **Capacity expansions**: ficonTEC / ficonTEST; New business unit ficonTEST for silicon photonics test launched at OFC 2026, structured to raise delivery capacity; cooperation with HTSI for CPO test in Taiwan.; 2026; announced [hypothesis] <https://www.optics.org/press-releases/ficontec-and-htsi-announce-strategic-cooperation-to-scale-advanced-cpo-test-solutions-in-taiwan>; Aerotech / Santec / SENKO; PICAlign active-alignment architecture for high-volume CPO: multichannel alignment within about 0.2 dB of optimum in under 1 second.; 2026-01; announced [hypothesis] <https://www.aerotech.com/press_releases/aerotech-santec-and-senko-collaboration-transforms-multichannel-active-alignment-for-co-packaged-optics-cpo-production/>; RoboTechnik (ficonTEC parent); H-share listing on HKEX on 2026-09-29 (per engine index; proceeds use not checked).; 2026-09; completed [hypothesis] <https://www.optics.org/press-releases/ficontec-and-htsi-announce-strategic-cooperation-to-scale-advanced-cpo-test-solutions-in-taiwan>
6. **Qualification and lead times**: Tools are qualified inside each transceiver or CPO maker's line: placement accuracy, alignment cycle time per step, yield and adhesive/weld reliability, with process recipes co-developed with the customer. Few high-volume qualified vendors. Test integration (ficonTEC's ficonTEST unit, HTSI cooperation in Taiwan) increasingly part of the buying decision.; lead time Component delivery 3-4 months (map record, TrendForce-sourced); full machine lead time unknown. [hypothesis] <https://www.optics.org/press-releases/ficontec-and-htsi-announce-strategic-cooperation-to-scale-advanced-cpo-test-solutions-in-taiwan>
7. **Substitutes**: Passive alignment (self-aligned V-groove / mechanical features, vision-only placement) and self-aligned connectors: Long term only; relaxes alignment time but loses coupling efficiency for single-mode CPO today. [hypothesis]; Generic SMT/semiconductor die bonders from ASMPT, Besi, K&S for passive steps: Feasible for non-optical placement steps only; active fibre coupling still needs specialist cells. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: CPO tool suppliers are adding shifts; component delivery 3-4 months; few qualified high-volume vendors; bottleneck moving from alignment accuracy to test speed. [hypothesis] <https://www.controleng.com/products/why-active-alignment-is-becoming-a-critical-technology-now/>
9. **Inputs (suppliers to the makers)**: Sub-micron motion stages and piezo/air-bearing positioners (component; constrained: unknown); Machine-vision cameras and optics (component; constrained: no); Optical power meters and tunable light sources for alignment feedback (component; constrained: unknown); UV-cure optical adhesives and laser-weld attach (material; constrained: unknown)
10. **Expansion equipment**: Bond heads and ceramic heater tooling (component; constrained: unknown)
- Import warning: die-bonders-active-alignment.expansions[0]: class 'company_release' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis
- Import warning: die-bonders-active-alignment.expansions[1]: class 'company_release' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

### L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving (`facet-coating`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Cleaved laser bars with passivated facets and AR/HR dielectric coating stacks (e.g. Al2O3, SiO2, Ta2O5, TiO2, Si-based layers) tuned to the laser wavelength (1310 nm / 1550 nm InP, 850-1060 nm GaAs), delivered as coated bars ready for singulation into chips. Reflectivity targets typically sub-percent AR to about 90-95 percent HR, with high power-damage threshold and Telcordia-grade reliability.
2. **Demand growth to 2030**: Unknown for this step specifically; follows demand for InP EML and CW DFB lasers. Transceiver sales for AI are projected by LightCounting to approach about 80 billion USD by 2031. (Derived indirectly from transceiver forecast quoted in a search snippet; no facet-step specific figure found.) [hypothesis] <https://thequantuminsider.com/2026/07/21/innolume-expands-quantum-dot-laser-production/>
3. **Makers**: 9 makers: 2 keep, 5 keep_flagged, 2 not_checked; listed: Veeco Instruments (Spector IBD) (Nasdaq:VECO), Oxford Instruments (IonFab IBD) (LSE:OXIG), Optorun (TSE:6235), Lumentum Holdings (NASDAQ:LITE), Coherent Corp. (NYSE:COHR), Sumitomo Electric Industries (TSE:5802)
4. **Capacity**: Unknown. No public figures for facet-coating capacity (bars or lasers per month) by maker. (Not disclosed; capacity is internal to each laser vendor and bounded by number of IBD/sputter tools and bar-handling labour.) [unknown]
5. **Capacity expansions**: Innolume (private, Germany); Adopting Veeco SPECTOR IBD to expand in-house ultra-low-loss AR/HR facet coating, alongside a Veeco GEN2000 MBE and two Riber MBE6000 reactors; adds unknown; capex unknown; MBE6000 commissioning Q4 2026; announced [hypothesis] <https://thequantuminsider.com/2026/07/21/innolume-expands-quantum-dot-laser-production/>
6. **Qualification and lead times**: Each coating recipe and tool must be requalified for laser reliability (burn-in, high-temperature life tests, COD threshold) before volume shipment; customers such as hyperscale-linked transceiver makers also qualify the laser. Tool lead times not found.; lead time Unknown; requalification typically months (hypothesis). [hypothesis] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
7. **Substitutes**: ECR sputtering or ion-assisted e-beam evaporation (IAD) coating instead of IBD: Moderate; works but needs recipe development and requalification, and IBD gives denser, lower-loss films for high power. [hypothesis]; Facet-free designs (e.g. photonic integration with grating or ring mirrors, or non-cleaved etched facets): Low for high-power CW lasers near term. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Veeco says higher-power laser transition raises facet coating requirements and positions Spector IBD as the tool; it also names the AI optical laser ramp as a driver. No explicit allocation or price increase found for coating itself. [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
9. **Inputs (suppliers to the makers)**: Dielectric sputter targets and coating materials (Al2O3, SiO2, Ta2O5, TiO2, Si) (material; constrained: no; terminal: Commodity high-purity materials)
10. **Expansion equipment**: Ion beam deposition and sputter coating tools for laser facets (equipment; constrained: unknown); Bar-handling fixtures and cleaving/scribing equipment (equipment; constrained: yes)

### L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography (`grating-lithography`)

Claims by class: management_projection 1, hypothesis 7 | priority high

1. **Product**: Tools that print the roughly 200 nm period Bragg grating (often with a quarter-wave phase shift) into InP laser wafers: (a) electron-beam direct-write systems (50-100 kV or 100-200 kV, sub-10 nm spot, interferometer stage, 2-6 inch InP wafer handling); (b) displacement Talbot lithography (DTL) deep-UV tools with phase masks and automated 3-6 inch wafer handling; (c) interference/holographic exposure tools.
2. **Demand growth to 2030**: Unknown as a tool count. Proxy: AI data center EML and CW-DFB laser output expected to grow several-fold by 2030; Eulitha's CEO calls volumes since 2025 explosive growth. (No tool-level forecast found; the CEO quote comes from a trade-press search snippet that could not be opened.) [hypothesis] <https://semiconductor-today.com/news_items/2026/nov/eulitha-041126.shtml>
3. **Makers**: 9 makers: 2 keep_flagged, 7 not_checked; listed: JEOL (TSE:6951.T), Ushio (TSE:6925.T), Advantest (TSE:6857)
4. **Capacity**: Unknown in tools per year. Eulitha: order backlog fills production capacity until mid-2028; capacity being doubled, online Q1 2027. (Search snippet from trade press; not opened. SEC full-text search returned zero hits for e-beam or Talbot lithography phrases.) [hypothesis] <https://semiconductor-today.com/news_items/2026/nov/eulitha-041126.shtml>
5. **Capacity expansions**: Eulitha (private, Switzerland); Doubling production capacity for DTL tools; online Q1 2027; announced [management_projection] <https://semiconductor-today.com/news_items/2026/nov/eulitha-041126.shtml>
6. **Qualification and lead times**: Grating period and phase-shift accuracy (about 0.01 nm pitch precision reported for interference tools), uniformity across 3-6 inch InP wafers, automated handling, and process re-qualification of every laser product (wavelength yield, side-mode suppression) after a tool change. E-beam users also need resist and etch process development.; lead time Unknown; the map record says Eulitha is sold out to mid-2028. Typical e-beam tool lead times not verified. [hypothesis] <https://eetimes.itmedia.co.jp/ee/articles/2508/27/news044.html>
7. **Substitutes**: Holographic/interference lithography (Ushio and others): Medium: high throughput but low flexibility on phase shifts and chirps; Ushio reported meeting DFB pitch precision. [hypothesis]; Nanoimprint (Canon, EV Group, Obducat): Unverified for volume InP DFB; template wear and defects are concerns. [hypothesis]; Buying more e-beam tools: Feasible but slow per wafer; a customer cited needing tens of tools. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Eulitha order backlog fills production capacity until mid-2028; capacity doubling planned for Q1 2027 [hypothesis] <https://semiconductor-today.com/news_items/2026/nov/eulitha-041126.shtml>
9. **Inputs (suppliers to the makers)**: E-beam mask writers / e-beam columns and precision stages (equipment; constrained: unknown); Phase masks (quartz) and DUV light sources for Talbot lithography (component; constrained: unknown)
10. **Expansion equipment**: InP etch tools (equipment; constrained: unknown)

### L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD (`high-purity-graphite-mandrels`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Isostatic (isotropic) graphite, halogen-purified to low ash (typically under 5-20 ppm total ash), fine grain, machined into mandrels (the form on which pBN is deposited), heaters and hot-zone parts, often SiC or pyrolytic-carbon coated, for CVD furnaces that make pBN crucibles.
2. **Demand growth to 2030**: No niche figure found. Isotropic graphite overall is cited at about 5.5% CAGR to 2031; pBN crucible demand tracks InP/GaAs ingot growth. (Industry-report snippet, not opened.) [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
3. **Makers**: 10 makers: 8 keep_flagged, 2 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris (POCO Graphite) (NASDAQ:ENTG), Fangda Carbon New Material (SSE:600516)
4. **Capacity**: unknown (No maker capacity figures found. Snippet says Mersen set up US isostatic capacity (Columbia plant, Dec 2023) and Toyo Tanso/Tokai Carbon are adding capacity, with long lead times; unverified.) [unknown]
5. **Capacity expansions**: Mersen; US graphite manufacturing capacity at Columbia plant, expanding global isostatic capacity; Dec 2023; completed [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
6. **Qualification and lead times**: Ash/impurity (ppm) certification, grain size, density, coating (SiC/PyC) and dimensional tolerance; customer furnace-run qualification for contamination (B, metals, Si) in InP/GaAs growth. Lead time unknown; big isostatic blocks reportedly long (snippet claims up to 18 months, unverified). [hypothesis]
7. **Substitutes**: Vitreous/glassy carbon or SiC-coated graphite or C/C composite for heaters: Partial for heaters and coatings; mandrels need machinable isotropic graphite. [hypothesis]; Molybdenum/tungsten hot zones: Poor for pBN CVD at high temperature with reactive gases; unverified. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Snippet: Tokai Carbon and Toyo Tanso adding capacity yet 18-month lead times persist (unverified). [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>
9. **Inputs (suppliers to the makers)**: Premium coke and binder pitch for isostatic graphite (raw_material; constrained: unknown; terminal: Raw material); Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) (material; constrained: unknown)
10. **Expansion equipment**: Graphitisation furnaces and cold isostatic presses (equipment; constrained: unknown)

### L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling (`high-purity-quartz-graphite-crucibles-indium`)

Claims by class: verified 1, hypothesis 2, unknown 2 | priority low

1. **Product**: Crucibles, boats, tubes and liners in fused quartz (low-OH, high-purity), halogen-purified isostatic graphite (ash below ~5-20 ppm) and CVD pBN (no binder, density near 2.1 g/cc), custom shaped for melt, distillation and zone-refining of 6N-7N indium and for InP synthesis.
2. **Demand growth to 2030**: unknown (derived demand, scales with InP/indium purification volumes) (No source found that sizes indium-specific crucible demand; follows InP substrate and 6N indium output, which are expanding for AI optics.) [unknown]
3. **Makers**: 6 makers: 1 keep, 3 keep_flagged, 2 not_checked; listed: AXT Inc (consolidated Chinese raw-material subsidiaries) (NASDAQ:AXTI), Shin-Etsu Chemical (TSE:4063), Toyo Tanso (TSE:5310), Tokai Carbon (TSE:5301)
4. **Capacity**: unknown (No capacity figure found for indium-grade crucibles or boats.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Impurity levels in the vessel must be below the target purity of the metal (sub-ppm for 6N-7N); thermal-shock and wetting behaviour tested by melts; repeat batches usually validated by the refiner's own GDMS assays. Typical qualification of a new ware supplier likely weeks to a few months (hypothesis).; lead time unknown [hypothesis]
7. **Substitutes**: Switch between quartz, graphite and pBN depending on temperature and chemistry (quartz is cheapest below ~1,000 C but reacts with reactive melts; pBN is cleanest; graphite is robust but can add carbon): Good among the three for indium itself, which is relatively unreactive; in-house or Chinese-sourced ware is also an option for refiners. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage or price-rise evidence found for indium-grade crucibles; the constraint at this level is the indium itself, not the vessel. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (component; constrained: unknown); High-purity fine-grain isostatic graphite blocks (material; constrained: unknown); Fused-quartz crucibles for crystal growth (material; constrained: unknown)
10. **Expansion equipment**: Arc-fusion crucible moulding furnaces (equipment; constrained: unknown); CVD furnaces for pBN deposition (equipment; constrained: unknown)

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

### L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) (`inp-etch-tools`)

Claims by class: verified 1, hypothesis 6, unknown 1 | priority medium

1. **Product**: Single-wafer or small-batch ICP-RIE plasma etch systems (2-inch to 6-inch InP wafers, moving to 6-inch) with Cl2-based or CH4/H2 chemistry, heated electrode, in-situ endpoint, load-lock and toxic-gas handling; plus wet benches/spray tools for selective InGaAsP/InP etchants.
2. **Demand growth to 2030**: No quantified figure found. Direction strongly up: InP laser and photodiode wafer starts for 800G/1.6T EML, CW DFB and PIN-PD are scaling; the map record says Samco reported record orders and a backlog more than doubled on data-center optical devices. (Inferred from the map record and parent-node capacity expansions; no source read in this pass gives an etch-tool market forecast.) [hypothesis]
3. **Makers**: 9 makers: 1 keep, 5 keep_flagged, 3 not_checked; listed: Samco Inc (TSE Prime:6387), Oxford Instruments (Plasma Technology) (LSE:OXIG), Veeco Instruments (WaferEtch / WaferStorm wet processing) (Nasdaq:VECO), KLA (SPTS Technologies) (subsidiary), SPTS Technologies (KLA) (subsidiary), Naura Technology Group (SZSE:002371)
4. **Capacity**: Unknown. No unit-shipment or capacity figure for InP-capable etch tools found. (Vendors do not publish InP-specific unit capacity; SEC searches returned nothing.) [unknown]
5. **Capacity expansions**: Veeco; Portfolio explicitly pitched for laser-diode/photonics: WaferEtch and WaferStorm wet systems, Spector IBD facet coating and Lumina MOCVD; unknown [verified] <https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm>
6. **Qualification and lead times**: Tool must reproduce ridge/mesa/grating depth, sidewall angle and roughness on InP with low damage, uniformity across 4-6 inch wafers, and contamination control; process recipe is requalified on the device line (device yield and burn-in reliability) when a vendor changes. Toxic/corrosive gas safety for chlorine chemistry.; lead time Unknown; typical specialty etch tool delivery is several months plus weeks to months of process qualification (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: Wet chemical etching for some mesa/isolation steps: Partial; cannot define vertical ridges or fine gratings reliably, so dry etch stays essential for lasers. [hypothesis]; Switch between qualified vendors (Samco, Oxford, SPTS, Plasma-Therm, large silicon-etch makers): Possible but needs process requalification. [hypothesis]; Ion-beam etch (Oxford IonFab, Veeco) for specific steps: Niche complement, not a general replacement. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Samco (6387.T) reported record orders and a backlog more than doubled, driven by data-center optical devices (from map record; original source not re-opened in this pass). [hypothesis] <https://financialfilings.com/companies/samco-inc/>
9. **Inputs (suppliers to the makers)**: RF power generators, matching networks and gas panels (component; constrained: unknown); Ceramic and quartz chamber parts (component; constrained: unknown); Etch process gases (Cl2, BCl3, CH4, H2, Ar) (chemical; constrained: no; terminal: Commodity specialty gases)
10. **Expansion equipment**: Laser facet passivation and coating tools (equipment; constrained: unknown); MOCVD reactors for InP photonics (equipment; constrained: unknown)

### L4 Laser burn-in, reliability and wafer-level burn-in systems (`laser-burn-in-test`)

Claims by class: verified 1, management_projection 1, hypothesis 9, unknown 1 | priority high

1. **Product**: Multi-channel burn-in and reliability stress systems: (a) chip-on-carrier or bar laser aging racks with per-channel constant-current drive, 25-125C chambers and optical power monitors; (b) LIV characterization testers; (c) wafer-level burn-in cells (e.g. FOX-XP holding up to nine wafers at once) with consumable contactor plates (WaferPak) matched to each wafer design.
2. **Demand growth to 2030**: Not quantified by a source I could read. Direction: strongly up. Aehr guides FY2027 (ending May 2027) revenue to $150M, triple FY2026, and cites AI processors and silicon photonics as drivers. Burn-in volume scales with laser unit volumes (800G/1.6T modules need 8+ lasers each, CW-laser external light sources for CPO need multiples more). (Aehr guidance; no third-party 2030 burn-in equipment market figure found (hypothesis for anything beyond FY2027).) [management_projection] <https://www.sec.gov/Archives/edgar/data/1040470/000165495426009385/aehr_ex991.htm>
3. **Makers**: 7 makers: 1 keep, 4 keep_flagged, 2 not_checked; listed: Chroma ATE (TWSE:2360.TW), Aehr Test Systems (Nasdaq:AEHR), Lianxun Instruments (联讯仪器) (SSE STAR:688808.SS), MKS Instruments (Newport / ILX Lightwave) (Nasdaq:MKSI), Advantest (TSE:6857)
4. **Capacity**: Unknown. No source states tool-output capacity for any maker. Aehr FOX-XP cell: up to 9 wafers per system. (Equipment makers do not publish unit capacity; burn-in time (hours to days per lot) is the binding limit on laser throughput, so capacity is tool-count driven.) [unknown] <https://www.laserfocusworld.com/directory/fiber-optic-optoelectronic-components-equipment-systems/test-measurement-equipment/press-release/55423609/aehr-test-systems-aehr-test-systems-receives-first-fox-xp-production-wafer-level-burn-in-order-from-openlight-photonics>
5. **Capacity expansions**: Aehr Test Systems; Production FOX-XP wafer-level burn-in cell with WaferPak contactors for OpenLight Photonics (first production order); adds 1 FOX-XP system (up to 9 wafers at once); order Dec 1 2026; install Q2 2027; announced [hypothesis] <https://www.laserfocusworld.com/directory/fiber-optic-optoelectronic-components-equipment-systems/test-measurement-equipment/press-release/55423609/aehr-test-systems-aehr-test-systems-receives-first-fox-xp-production-wafer-level-burn-in-order-from-openlight-photonics>; Aehr Test Systems; Fully automated wafer-level burn-in system order from major SiPh customer, ship 1H 2027; adds unknown; order Aug 2026; ship 1H 2027; announced [hypothesis] <https://semiconductor-today.com/news_items/2026/aug/aehr-040826.shtml>
6. **Qualification and lead times**: Customer-by-customer process qualification: correlate burn-in stress conditions with field failure rates, demonstrate probe contact on laser pads or silicon photonics wafer layouts, build a custom contactor plate per wafer design, and validate optical power measurement accuracy. Wafer-level burn-in for SiPh with integrated lasers is new, so Aehr and OpenLight ran a joint technical collaboration before the first production order.; lead time Order to install about 4-7 months (OpenLight order Dec 2026, install expected Q2 2027; another SiPh order in Aug 2026 ships 1H 2027). Customer evaluation before first order typically 1-2 years (hypothesis). [hypothesis] <https://www.laserfocusworld.com/directory/fiber-optic-optoelectronic-components-equipment-systems/test-measurement-equipment/press-release/55423609/aehr-test-systems-aehr-test-systems-receives-first-fox-xp-production-wafer-level-burn-in-order-from-openlight-photonics>
7. **Substitutes**: More die-level or bar-level burn-in racks (add capital and floor space): High; the incumbent method, but needs more chambers, handling labor and time per laser as volumes rise [hypothesis]; Wafer-level burn-in (Aehr) replacing die-level for SiPh and VCSEL/DFB wafers: Medium; proven for SiC and AI processors, ramping for photonics (first OpenLight production order Dec 2026) [hypothesis]; In-house burn-in rack building by laser makers (Lumentum, Coherent, Broadcom, Mitsubishi, Sumitomo): High for large vendors; this is why the merchant market is small [hypothesis]; Shorter or sampled burn-in based on proven low infant mortality: Medium; cuts tool need but risks field failures, and hyperscaler reliability demands are rising [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Repeat and follow-on orders from Aehr's lead silicon photonics customer (Mar 2026, Jul 2026, Aug 2026) and first production order from OpenLight (Dec 2026) show capacity being added for photonics burn-in. This is demand pull, not a documented shortage of tools. [hypothesis] <https://www.photonicsonline.com/doc/aehr-receives-follow-production-order-lead-silicon-photonics-customer-fully-automated-xp-wafer-level-burn-system-0001>; Shortage: TrendForce flags aging tests as a CW laser bottleneck (as recorded on the map; not re-read in this pass). [hypothesis] <https://www.trendforce.com>; Pricing: Aehr Q1 FY2027 non-GAAP gross margin 48.5% and GAAP net income $7.2M on $33.0M revenue, indicating healthy but not extreme pricing; no price increases found. [verified] <https://www.sec.gov/Archives/edgar/data/1040470/000165495426009385/aehr_ex991.htm>
9. **Inputs (suppliers to the makers)**: Burn-in boards, sockets and wafer contactors (component; constrained: unknown); Multi-channel precision current sources and source-measure electronics (component; constrained: unknown); Thermal chambers and temperature control (equipment; constrained: no); Calibrated photodiode arrays and optical power monitors (component; constrained: unknown)
10. **Expansion equipment**: Probe cards and wafer probers (equipment; constrained: unknown); Burn-in systems and handlers (existing) (equipment; constrained: unknown)

### L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers (`mo-cylinders-valves-purifiers`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Ultra-high-purity gas and metalorganic delivery hardware: electropolished 316L stainless-steel bubblers and cylinders, metal-gasket face-seal (VCR-type) valves and fittings, and point-of-use purifiers that remove water and oxygen to ppb or ppt levels. Helium leak-tested tight.
2. **Demand growth to 2030**: unknown (no optical-specific figure found); demand follows MOCVD reactor installs and precursor volumes (No source found in this pass; web search budget (1) not used.) [unknown]
3. **Makers**: 9 makers: 1 keep, 7 keep_flagged, 1 not_checked; listed: Entegris (Nasdaq:ENTG), Ultra Clean Holdings (Nasdaq:UCTT), Parker Hannifin (NYSE:PH), Fujikin Incorporated (TSE:6405), Pall Corporation (Danaher) (subsidiary), Donaldson Company (NYSE:DCI)
4. **Capacity**: unknown (No maker publishes cylinder, valve or purifier capacity in the filings searched.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer qualification of cleanliness (particles, moisture, metals), leak rate, electropolish surface finish and compatibility with the specific precursor; precursor suppliers specify their own vessel designs. Lead times not found.; lead time unknown [hypothesis]
7. **Substitutes**: Aluminium or other-alloy cylinders, or non-metal-gasket fittings: Low for metalorganics and hydrides; contamination and leak risk (hypothesis) [hypothesis]; Bulk or pipeline delivery of gas instead of cylinders: Applies to large fabs only; not for MOCVD metalorganics (hypothesis) [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: 316L stainless tube, bar and electropolishing (material; constrained: unknown); Purifier absorbent and getter media (material; constrained: unknown)
10. **Expansion equipment**: Orbital welders, electropolishing and helium leak-test equipment (equipment; constrained: unknown)

### L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification (`mo-synthesis-alkyl-feedstock`)

Claims by class: hypothesis 5, unknown 1 | priority low

1. **Product**: Trimethylaluminium and triethylaluminium (pyrophoric liquids in stainless cylinders or ISO containers) at about 6N to 6.5N metal purity for electronics; methyl and ethyl halides (gas/liquid) as alkyl sources; ppb-level control of oxygenates, water, Si, Zn and carbon-containing impurities. Output feeds TMGa/TMIn/TEGa/DEZn synthesis and purification.
2. **Demand growth to 2030**: No primary-source forecast found. Directional only: demand follows MOCVD precursor volumes, which rise with InP/GaAs laser and photodetector output for 800G/1.6T optics. Third-party reports (templated, low reliability) put the whole TMA market at about USD 0.37-0.40bn in 2025 growing about 10% a year, dominated by semiconductor and polymer catalyst uses, not optics. (Market-research search snippets (marketresearch.com / intelmarketresearch.com), not opened; figures differ between publishers.) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Trimethylaluminum-TMA-Research-Competitive-41795774>
3. **Makers**: 8 makers: 1 keep, 4 keep_flagged, 3 not_checked; listed: Albemarle (NYSE:ALB), Lanxess (Chemtura legacy aluminium alkyls) (XETRA:LXS), Tosoh Finechem (subsidiary), Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) (TSE:4183), Jiangsu Nata Opto-electronic Material (SZSE ChiNext:300346), Merck KGaA (EMD Electronics / SAFC) (XETRA:MRK)
4. **Capacity**: Unknown. No maker capacity found for electronics-grade alkyl or TMA. Albemarle sold its stake in the Nippon Aluminum Alkyls JV, a sign that bulk aluminium alkyl capacity is not scarce. (No primary source located within search budget.) [unknown] <https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/alb-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer-specific lot qualification at the precursor maker and again at the epi house; ppb impurity certificates, cylinder cleaning and bubbler compatibility. Typically months to over a year for laser epi (hypothesis).; lead time Unknown [hypothesis]
7. **Substitutes**: Alternative alkyl routes (alkyl halide plus metal, or alkyl-aluminium transfer) at the precursor maker: Feasible; both routes are already used. The alkyl is not scarce, purification is the barrier. [hypothesis]; Different precursor chemistry (for example TEGa instead of TMGa): Possible per growth recipe but epi requalification is slow. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage evidence found for alkyl feedstock itself. Pricing pressure sits at the indium metal level (JX raised TMIn/TEIn prices June 2026, per parent node). [hypothesis] <https://xenospectrum.com/en/inp-shortage-ai-optical-supply/>
9. **Inputs (suppliers to the makers)**: Aluminium metal (high-purity), hydrogen, ethylene/olefins for alkyl synthesis (raw_material; constrained: no; terminal: Commodity raw material); Methyl and ethyl halides (chloride, bromide, iodide) (chemical; constrained: no; terminal: Bulk commodity organics)
10. **Expansion equipment**: High-purity distillation, sublimation columns, electropolished cylinders and inert-handling equipment (equipment; constrained: unknown)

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

### L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) (`optical-module-contract-manufacturing`)

Claims by class: verified 6, hypothesis 5 | priority medium

1. **Product**: Outsourced precision assembly, alignment, test and burn-in of optical transceivers, optical engines, laser/modulator subassemblies and optical switch subsystems, built to an OEM's design in a cleanroom, with the OEM's own lasers, silicon photonics chips and DSPs supplied or directed by the OEM.
2. **Demand growth to 2030**: Not found as a stated figure for contract-manufactured optics. Proxy: Fabrinet revenue grew 35.7% in FY2026 ($3.42B to $4.64B) and its data center share rose from 46.2% to 47.9%. Industry transceiver forecasts through 2030 were not checked (web budget used). (Single-year growth of the one dominant maker, not a 2030 forecast.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>
3. **Makers**: 6 makers: 1 keep, 4 keep_flagged, 1 not_checked; listed: Fabrinet (NYSE:FN), Jabil Inc. (NYSE:JBL), Sanmina Corporation (Nasdaq:SANM), Celestica (NYSE/TSX:CLS), Applied Optoelectronics (in-house assembly, not contract) (Nasdaq:AAOI)
4. **Capacity**: Unknown in units. Fabrinet is building a new ~2.0 million sq ft manufacturing facility at Chonburi (begun Feb 2025) and bought an 8-acre campus in Navanakorn, Thailand in May 2026. (Floor-space additions are stated by the company; no unit capacity (modules per month) was found for any contract manufacturer.) [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>
5. **Capacity expansions**: Fabrinet; New manufacturing building, about 2.0 million sq ft, at the Chonburi campus (construction contract Feb 2025); adds Floor space only; units not stated; Begun Feb 2025; under_construction [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>; Fabrinet; Acquired an 8-acre campus in Navanakorn, Thailand; adds Not stated; May 2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>; Jabil; Collaboration with Sivers to develop a 1.6T LRO pluggable transceiver; adds None stated (development only); April 2026; announced [hypothesis] <https://evertiq.com/design/2026-04-15-sivers-and-jabil-team-up-on-16t-optical-transceivers-for-ai-data-centres>
6. **Qualification and lead times**: Fabrinet states barriers to entry are lengthy sales cycles, the need to demonstrate complex precision optical and electro-mechanical capability, and the ability to protect customer IP. OEM and hyperscaler qualification of each module design, reliability testing, and customer-specific test equipment are also needed (hypothesis).; lead time Not stated. Fabrinet notes it has experienced increased material lead times and expedite fees; customer orders have short lead times with a 12-month forecast. [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>
7. **Substitutes**: OEM in-house module assembly (Coherent, Lumentum, AAOI, Innolight, Eoptolink, Accelink): Already the majority route for Chinese makers and AAOI; Western OEMs outsource to Fabrinet by choice to avoid capex and to use Thailand capacity. [hypothesis]; Other EMS firms (Jabil, Sanmina, Celestica, Flex, Benchmark) adding optical lines: Plausible; Jabil announced a 1.6T LRO transceiver collaboration with Sivers (Apr 2026). Not shown to be at volume. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Fabrinet reports increased lead times and expedite fees for materials, and it is building new capacity (2.0M sq ft Chonburi building, Navanakorn campus) - capacity is added by buildings, not by scarcity pricing. [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>; Shortage: Yole says the 200G-per-lane EML laser shortage (Coherent, Lumentum) is the structural gate for 1.6T volume in 2026, i.e. the bottleneck is upstream of assembly. [hypothesis] <https://www.yolegroup.com/product/quarterly-monitor/photonics-market-monitor/>; Pricing: No price increases found. Fabrinet's customers are concentrated (NVIDIA 16.3%, Cisco 19.9%, Nokia 10.7% in FY2026 as quoted), and it states a customer could exert pricing and margin pressure; assembly is a value-add service with limited pricing power. [verified] <https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm>
9. **Inputs (suppliers to the makers)**: InP edge-emitting and EML lasers (component; constrained: yes); Silicon photonics PICs and DSPs (component; constrained: unknown); Cleanroom buildings and trained precision-assembly labor (service; constrained: yes; terminal: Labor and construction are not a decomposable product.)
10. **Expansion equipment**: Precision die bonders, active-alignment and optical test/burn-in equipment (equipment; constrained: unknown)
- Import warning: optical-module-contract-manufacturing.maker Fabrinet.agreements[0]: class 'customer investment' is not one of verified, calculated, management_projection, hypothesis, unknown; treated as hypothesis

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

### L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) (`siph-wafer-test`)

Claims by class: hypothesis 5, unknown 1 | priority medium

1. **Product**: Automated wafer-level test cells for 200/300 mm silicon photonics wafers: prober with fiber-array or optical probe heads (grating and edge couplers), automatic sub-micron fiber alignment, tunable laser and optical power instruments, high-speed electrical test, thermal chuck, and software to bin known-good dies. Newer cells test both wafer sides.
2. **Demand growth to 2030**: Advantest conference material cites optical-test device volumes rising from millions to hundreds of millions (Yole and LightCounting forecasts). No dollar market size verified. (Secondary citation via search snippet; FormFactor 10-K says it expects silicon photonics to reach high-volume production in coming years.) [hypothesis] <https://www.swtest.org/library/2026proc/pdf/M01_03_DAVIS_SWTest-2026.pdf>
3. **Makers**: 7 makers: 1 keep, 6 keep_flagged; listed: FormFactor (Nasdaq:FORM), Teradyne (Quantifi Photonics) (Nasdaq:TER), Chroma ATE (TWSE:2360), Advantest (TSE:6857), MPI Corporation (TPEx:6223), Robo Technik (ficonTEC) (SZSE ChiNext / HKEX:300757.SZ)
4. **Capacity**: Unknown. No unit capacity found for any maker. (Not disclosed.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Test cells are qualified by CPO and silicon photonics makers (foundries, OSATs, transceiver makers) for alignment repeatability, throughput and correlation to final module test. Lead time not found. [hypothesis]
7. **Substitutes**: Sensor-augmented probe cards or prober-adapted external fiber arrays instead of dedicated photonics stations: Academic and early stage; compared in a 2026 MDPI Chips paper (search snippet) [hypothesis]; Skip wafer test and test only after assembly: Poor for CPO because bad dies scrap costly modules [hypothesis]
8. **Shortage and pricing evidence**: Shortage: FormFactor 2026 CPO revenue running above plan, per the map record; not independently verified here. [hypothesis] <https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/form-20260926.htm>
9. **Inputs (suppliers to the makers)**: MEMS probe pins and substrates (component; constrained: unknown); Tunable laser and optical measurement instruments (component; constrained: unknown); Fiber array units and alignment stages (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification (`trace-impurity-analytics`)

Claims by class: hypothesis 3, unknown 1 | priority low

1. **Product**: Benchtop ICP-MS (quadrupole, triple-quadrupole and sector-field, with a clean-room sample introduction setup), GC and GC-MS systems with specialised detectors, and online trace moisture (sub-ppb to ppb) and oxygen analyzers, plus certified calibration gas standards.
2. **Demand growth to 2030**: Unknown; likely single-digit percent per year, tied to semiconductor and specialty chemical volumes (No source found in this pass for a growth figure specific to semiconductor-grade impurity analytics. Web search returned vendor application notes only, no market-size data.) [hypothesis]
3. **Makers**: 12 makers: 1 keep, 9 keep_flagged, 2 not_checked; listed: Agilent Technologies (NYSE:A), Thermo Fisher Scientific (NYSE:TMO), Shimadzu Corporation (TSE:7701), Bruker Corporation (NASDAQ:BRKR), Danaher (SCIEX mass spectrometry) (NYSE:DHR), Baker Hughes (Panametrics) (NASDAQ:BKR)
4. **Capacity**: Unknown; not a capacity-limited product (Instruments are built by multi-vendor, high-volume manufacturers. No capacity numbers found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Method validation per lab (detection limits, blanks, calibration traceable to standards such as NIST), instrument installation in clean lab, and customer audit of the certificate of analysis. Instrument purchase itself is routine. Customers typically qualify the precursor supplier's analytical method rather than the instrument brand.; lead time Weeks to a few months for instrument delivery (hypothesis); method development longer. [hypothesis]
7. **Substitutes**: Alternative techniques: ICP-OES or GD-MS (glow discharge MS) for solids and metals, APIMS or FTIR for gas impurities, outsourcing to contract analytical labs: High; multiple routes exist and none is capacity constrained [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Mass analyzers, plasma torches, detectors and turbo pumps for ICP-MS (component; constrained: no); Certified trace-element and gas calibration standards (material; constrained: unknown); Tunable diode lasers and cavity ring-down optics (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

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

### L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium (`zone-refining-vacuum-distillation-equipment`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Custom refining lines: electrolytic refining cells (cathode/anode, high-purity electrolyte), vacuum distillation furnaces (roughly 10^-2 to 10^-4 Pa, graphite or quartz condensers), and multi-pass horizontal zone refiners (RF or resistive heating, quartz or high-purity graphite boats) to take 4N-5N indium to 6N-7N. Purity is verified by glow-discharge mass spectrometry.
2. **Demand growth to 2030**: unknown; follows 6N-7N indium and InP demand, no equipment-specific forecast found (No source states equipment demand. Demand is derived from InP laser and optical-link growth, which was not sized in this pass.) [unknown]
3. **Makers**: 3 makers: 3 not_checked
4. **Capacity**: unknown (No equipment output figure found. Equipment is built one at a time or in-house, so there is no meaningful annual capacity figure.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Equipment is qualified through the refiner's output: 6N-7N indium that passes GDMS impurity limits and the InP wafer maker's crystal-growth trials. Process know-how, not the machine, takes most of the time. The equipment-side lead time was not found (hypothesis: months for a custom vacuum furnace).; lead time unknown [hypothesis]
7. **Substitutes**: Buy 5N-6N indium from an existing refiner (Indium Corp, Dowa, Umicore, Chinese refiners) instead of building a line: Normal practice; but those refiners face the same indium feed limit. [hypothesis]; Different purification routes (vacuum distillation only, electrorefining only, or 6N-7N via zone refining of 5N feed): A 2024 paper found by web search describes combined vacuum distillation plus zone refining to reach 7N; routes are interchangeable per refiner, not per machine. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: 4N-5N crude indium from zinc smelting residues (raw_material; constrained: yes); High-purity quartz and graphite boats and crucibles (component; constrained: unknown)
10. **Expansion equipment**: High-vacuum furnaces and pumps (equipment; constrained: no; terminal: General-purpose industrial equipment.)

### L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers (`custom-high-temp-vacuum-furnace-builders`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Batch hot-wall vacuum CVD furnace (graphite heater and insulation, water-cooled vacuum vessel, 1,500-2,000 C, torr-range pressure) with boron-halide/ammonia gas delivery, mandrels, vacuum pumping and acid-gas scrubbing, for depositing free-standing pBN crucibles. Built one-off to the customer recipe.
2. **Demand growth to 2030**: Unknown. Furnace demand follows pBN crucible demand, which follows InP/GaAs ingot output. No furnace-count forecast found. (Nothing found in SEC search or two web searches.) [unknown]
3. **Makers**: 7 makers: 5 keep_flagged, 2 not_checked; listed: CVD Equipment Corporation (Nasdaq:CVV), Centorr Vacuum Industries (AMETEK) (subsidiary), ALD Vacuum Technologies (AMG Critical Materials) (subsidiary), PVA TePla AG (XETRA:TPE), SECO/WARWICK S.A. (GPW Warsaw:SWG)
4. **Capacity**: Unknown. No count of pBN CVD furnaces or builder output found. (Not disclosed in sources reached.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Hypothesis: recipe and purity qualified per furnace by the crucible maker, then crucibles qualified by the InP/GaAs grower. Lead time for a custom furnace not found.; lead time unknown [hypothesis]
7. **Substitutes**: Buy pBN crucibles from outside makers instead of building furnaces: Possible but the same few pBN makers apply [hypothesis]; Graphite or quartz crucibles for some growth methods: Low for VGF InP/GaAs because of contamination [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity graphite heaters, insulation and mandrels (material; constrained: unknown); Vacuum pumps and halogen exhaust scrubbers (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 Pressure vessels, multi-zone power and temperature controls (`high-pressure-vessels-controls`)

Claims by class: verified 1, hypothesis 3, unknown 2 | priority medium

1. **Product**: Certified high-pressure chamber (about 40 bar working, ~43 bar design, argon/inert gas), water-cooled steel vessel with feedthroughs, plus a multi-zone heater power supply, thermocouple/pyrometer and recipe controller for 4-6 inch InP VGF/VB growth
2. **Demand growth to 2030**: Unknown; derived from InP substrate and laser demand growth, not measured for this part (No direct source. One furnace is needed per roughly fixed boule output, so demand tracks InP wafer capacity additions at AXT, Sumitomo, JX, Freiberger and Chinese entrants. Not quantified.) [unknown]
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: PVA TePla AG (XETRA:TPE), Kobe Steel (Kobelco) (TSE:5406)
4. **Capacity**: Unknown: no merchant volume of pressure-vessel furnace units found (Not found. Brochure data gives per-unit size only (3,500 kg unit, 6-inch module, ~220 mm ingot length).) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Pressure-equipment certification (ASME or EU PED, design ~43 bar(g)), leak-tight feedthroughs, safety interlocks for phosphorus/arsenic, then multi-month growth-recipe qualification per furnace; 6-inch InP recipes take years (map record, unverified).; lead time Unknown [hypothesis] <https://www.pvatepla.com/fileadmin/sitepackage/pdf/brochures/PVA_KronosVGF.pdf>
7. **Substitutes**: Liquid-encapsulated Czochralski (LEC) high-pressure pullers, which also use pressure vessels: Used historically for InP, but give higher dislocation density; VGF/VB is preferred for low-defect 4-6 inch laser-grade substrates. Still needs a pressure vessel. [hypothesis]; Buying InP wafers instead of building furnaces: Not a substitute for a wafer maker; only a few suppliers exist. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No direct shortage or price evidence for this part found. AXT's 10-Q cites China export-permit timing for InP wafers as an uncertainty (a wafer, not a vessel, constraint). [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: High-pressure vessels, forgings and refractory or quartz liners for synthesis (component; constrained: unknown); Multi-zone SCR heater power controllers, thermocouples and recipe controllers (component; constrained: unknown); High-purity graphite hot zones, heaters and insulation (component; constrained: unknown); Pyrolytic boron nitride crucibles and B2O3 encapsulant (component; constrained: unknown)
10. **Expansion equipment**: Pressure-vessel certification, hydrotest and fabrication services (service; constrained: unknown; terminal: Generic fabrication and inspection service)

### L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD (`high-purity-graphite-hot-zones`)

Claims by class: hypothesis 6 | priority low

1. **Product**: Isostatic (fine-grain, isotropic) graphite, purified to low-ppm ash, machined into heaters, heat shields, insulation supports and mandrels; carbon-felt insulation; optionally pyrolytic-carbon or SiC coated parts.
2. **Demand growth to 2030**: Unknown for this niche; demand follows the small number of pBN CVD furnaces. Broader semiconductor isotropic graphite market is forecast to grow but figures were not available. (Market-research listing had blank figures; no primary source read.) [hypothesis] <https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Semiconductor-Isotropic-Graphite-Outlook-41356992>
3. **Makers**: 10 makers: 7 keep_flagged, 3 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), Ibiden Co., Ltd. (TSE:4062), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG)
4. **Capacity**: Unknown. Mersen Columbia TN: 2,000 t/yr isostatic rising to 4,000 t/yr planned; SGL planned 5,000 to 15,000 t/yr (2019). Hot-zone parts for pBN furnaces are a tiny fraction. (Search snippets of news articles, not opened.) [hypothesis] <https://www.manufacturingdive.com/news/Synthetic-graphite-manufacturer-Mersen-opens-tennessee-plant/687847/>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Grade, ash level and grain size must not contaminate pBN; hot-zone qualification reportedly per furnace (parent note).; lead time Block production cycle is months; one market report cites about 18 months, unconfirmed. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market/companies>
7. **Substitutes**: Molybdenum or tungsten metal hot zones: Possible but costly; BCl3/NH3 chemistry and temperature favour graphite. [hypothesis]; Carbon-carbon composite heaters and baffles: Feasible for some parts; usually made by the same graphite makers. [hypothesis]; Lower-grade Chinese molded or extruded graphite: Cheaper, but purity and uniformity may be insufficient for pBN. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity fine-grain isostatic graphite blocks (material; constrained: unknown); Graphite felt insulation and carbon-carbon composites (component; constrained: unknown); Precision CNC machining of graphite (process; constrained: unknown)
10. **Expansion equipment**: Cold isostatic presses and graphitization furnaces (equipment; constrained: unknown)

### L5 High-purity graphite hot zones, heaters and insulation (`hot-zone-graphite-insulation`)

Claims by class: hypothesis 9, unknown 1 | priority medium

1. **Product**: Machined parts made from fine-grain isostatic or extruded graphite (resistance heaters, heat shields, crucible supports, cylinders), plus rigid or soft graphite/carbon felt and carbon-carbon (C/C) composite boards, bolts and baffles that insulate the hot chamber of a vacuum or inert-gas furnace. For InP/GaAs vertical gradient freeze (VGF) and vertical Bridgman growth the hot zone must hold a precise, repeatable temperature gradient around 1,060-1,240 C (InP melts about 1,062 C, GaAs about 1,238 C) with very low metal and ash contamination. Typical grade is halogen-purified isotropic graphite with low-ppm ash, 5-20 micron grain, supplied as blocks then CNC-machined to the furnace maker's drawing, sometimes coated. Exact InP/GaAs furnace specs are not published in any source I could open, so grade detail is hypothesis.
2. **Demand growth to 2030**: Unknown. No source sizes hot-zone graphite demand for InP/GaAs growth. It scales with the number of VGF/VB furnaces plus replacement of wear parts. Toyo Tanso's own plan targets sales rising from about 46bn JPY to 74bn JPY by 2030, mainly SiC semiconductor driven, with SiC demand reported soft in FY2026. (Nothing found specific to this part; adjacent evidence from search snippets only.) [unknown] <https://edinetdb.jp/company/E01223/midterm-plans/>
3. **Makers**: 14 makers: 12 keep_flagged, 2 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (Xetra:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Ibiden Co., Ltd. (TSE:4062)
4. **Capacity**: No capacity figure for hot-zone parts exists in sources found. Upstream isostatic graphite: Toyo Tanso about 11,000 t (2011) heading to 15,000 t; Mersen Columbia TN 2,000 t/yr isostatic; SGL Bonn 5,000-15,000 t/yr (2010 announcement); Dongfang Tanso 10,000 t/yr line (industry report). All old or unopened snippets. (A paid-report summary ranks Toyo Tanso, Tokai Carbon and Mersen top three by sales with about 16%, 12% and 10% share (search snippet). No current per-maker tonnage found.) [hypothesis] <https://www.mynewsdesk.com/uk/companiesandmarkets-com/pressreleases/isostatic-graphite-market-represented-by-toyo-tanso-as-the-world-s-largest-manufacturer-797090>
5. **Capacity expansions**: Toyo Tanso (TSE:5310); New purification building at Takuma (Kagawa), about JPY5bn, +50% purification capacity vs 2022, due 2025; SiC-coating furnace done 2H2024; capex plan about JPY76.5bn FY2024-28; adds +50% purification vs 2022; capex JPY5bn plant; JPY76.5bn plan; 2024-2026; announced [hypothesis] <https://newswitch.jp/p/41808>; Mersen (EPA:MRN); Acquired Graphite Machining Inc. (US) for specialty graphite machining capacity, July 2024; 2024; completed [hypothesis] <https://us.mersen.com/en/news-and-events/acquisition-specialty-graphite-production-capacity-mersen>
6. **Qualification and lead times**: Parts are built to the furnace maker's drawing and validated by growing crystals: a change of graphite grade, purity or felt supplier alters the thermal gradient and contamination (carbon, boron, metals), so the crystal maker re-runs growth trials; 6-inch InP recipes take long to qualify. Not documented in a primary source I could open.; lead time Unknown. Large isostatic blocks need weeks of bake, graphitisation and purification (unsourced). [hypothesis]
7. **Substitutes**: C/C composite heaters, baffles and fasteners instead of monolithic graphite: Already used where life matters; higher cost, same carbon supplier base. [hypothesis]; Refractory-metal (Mo, W, Ta) heaters and multi-layer metal reflective shields (all-metal hot zone): Feasible and used in some furnaces; costlier, different gradient, needs redesign and re-qualification. [hypothesis]; Ceramic (SiC, MoSi2) or metal-wire multi-zone resistance heaters: Moderate for InP/GaAs temperatures; needs furnace redesign. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage, allocation or lead-time stress found for hot-zone or isostatic graphite. Search summary says SGL cites semiconductor destocking as a headwind, and Toyo Tanso sees soft SiC demand in FY2026. Probably not a bottleneck today. [hypothesis] <https://www.mynewsdesk.com/uk/companiesandmarkets-com/pressreleases/isostatic-graphite-market-represented-by-toyo-tanso-as-the-world-s-largest-manufacturer-797090>; Pricing: No hot-zone or isostatic graphite price increase found. GrafTech raised electrode prices in 2026, but electrodes are a different product. [hypothesis] <https://www.nasdaq.com/press-release/graftech-announces-graphite-electrode-price-increase-2026-03-26>
9. **Inputs (suppliers to the makers)**: High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) (material; constrained: unknown); Graphite felt insulation and carbon-carbon composite baffles (component; constrained: unknown); Calcined coke filler and coal-tar/petroleum pitch binder (raw_material; constrained: no; terminal: Refinery and coke-oven by-product raw material); Precision CNC machining of graphite parts (process; constrained: unknown)
10. **Expansion equipment**: Large cold isostatic presses (CIP) (equipment; constrained: unknown); Halogen purification and graphitisation (Acheson/LWG) furnaces (equipment; constrained: unknown)

### L5 Electrolysis and acid-leach refining lines for indium reclaim (`indium-electrolytic-refining-equipment`)

Claims by class: hypothesis 6 | priority low

1. **Product**: Hydrometallurgical lines: acid-leach (HCl/H2SO4) dissolution of ITO scrap, solvent extraction or cementation, electrowinning/electro-refining cells, casting to 4N-4N5 indium ingot, plus effluent treatment. Sized for tens to low hundreds of tonnes per year. Built mostly from standard chemical-plant parts (lined tanks, titanium/graphite electrodes, rectifiers, filter presses).
2. **Demand growth to 2030**: Unknown; no equipment-specific demand figure found. Indirectly follows indium recycling volume, driven by InP laser demand and indium prices. (No source found.) [hypothesis]
3. **Makers**: unknown [unknown]
4. **Capacity**: Unknown for equipment. Secondary indium refining capacity was about 610 t/yr in 2013, about 84% in Japan, South Korea and China (NREL, old). (Dated figure from a search snippet; document not opened.) [hypothesis] <https://www.nrel.gov/docs/fy16osti/62409.pdf>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Process validation on each scrap stream; tin and impurity removal to 4N; acid and effluent permits. Equipment itself is not qualified by customers, only the output metal is.; lead time Unknown; standard hydromet plant build, likely 6-18 months (hypothesis). [hypothesis]
7. **Substitutes**: Pyrometallurgical or vacuum-distillation recovery of In-Sn alloy: Feasible for alloy scrap; ITO oxide scrap is normally leached. [hypothesis]; Buying primary indium from zinc smelters instead of reclaiming: Possible but primary supply is by-product limited and China export controls tightened. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No shortage of refining equipment found. USGS 2026 summary says ITO-scrap indium recovery is concentrated in Japan and Korea and reports a 72% drop in unwrought indium exports from China Sep 2024 to Sep 2025. [hypothesis] <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf>
9. **Inputs (suppliers to the makers)**: Electrodes and DC rectifiers for electrowinning cells (component; constrained: no); Hydrochloric and sulfuric acid for leaching (chemical; constrained: no; terminal: Commodity chemical)
10. **Expansion equipment**: Hydrometallurgy plant engineering contractors (service; constrained: unknown)
- Import warning: indium-electrolytic-refining-equipment.substitutes[0]: no class; treated as hypothesis
- Import warning: indium-electrolytic-refining-equipment.substitutes[1]: no class; treated as hypothesis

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

### L5 ITO target manufacturing and display sputtering fabs (source of scrap) (`ito-target-makers-scrap-supply`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: A scrap stream, not a finished product: spent ITO (In2O3:SnO2, about 90:10 wt%) sputtering-target remnants, machining offcuts, grinding sludge and chamber-deposit residue from ITO target makers and display sputtering fabs. Sold to indium refiners as roughly 4N-equivalent feed that must be split from tin.
2. **Demand growth to 2030**: Unknown. Scrap supply tracks display ITO target consumption, which is mature and roughly flat; no sourced figure found. (One web search returned only paywalled market-report listings with no readable figures.) [unknown]
3. **Makers**: 9 makers: 1 keep, 8 keep_flagged; listed: SCI Engineered Materials, Inc. (OTC:SCIA), Mitsui Mining & Smelting (TSE:5706), JX Advanced Metals (TSE:5016), Tosoh Corp (Tosoh SMD) (TSE:4042), Umicore (Euronext Brussels:UMI), Corning (Samsung Corning Advanced Glass JV) (NYSE:GLW)
4. **Capacity**: Unknown. No ITO target or scrap tonnage found. (No filing or readable source gave tonnage. SCI Engineered Materials (SCIA) describes ITO targets of [withheld] density and rotatable targets up to [withheld], but gives no capacity.) [unknown] <https://www.sec.gov/Archives/edgar/data/830616/000110465926119901/scia-20260930x10q.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Scrap must be segregated by target type (ITO versus other oxides), kept free of bonding-plate metals such as copper, indium solder and backing tubes, and assayed for In and Sn content before refining. Refined output needs 4N to 5N+ purity for photonics feed. No filing-based lead times found. [hypothesis]
7. **Substitutes**: Primary indium from zinc smelter by-products (Teck, Korea Zinc, Chinese smelters): High. Primary indium is the main feed; scrap is a supplement. [hypothesis]; Other recycled indium from LCD panel glass, solder and CIGS/InP wafer scrap: Moderate; smaller or diffuse streams. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Recycled ITO sputtering-target scrap (4N indium feed) (material; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) (`mocvd-gas-delivery-mfc`)

Claims by class: verified 2, hypothesis 2, unknown 2 | priority medium

1. **Product**: Electropolished stainless ultra-high-purity gas panels (welded lines, UHP diaphragm valves, regulators, filters, purifiers, pressure transducers) with thermal mass flow controllers metering H2/N2 carrier, AsH3 and PH3 hydrides, and carrier flow through metalorganic bubblers (TMIn, TMGa, TMAl) into the reactor. Needs sub-percent flow accuracy, helium leak-tight welds, toxic and pyrophoric gas compatibility. Reactor OEMs integrate the gas cabinet into the tool.
2. **Demand growth to 2030**: unknown; follows MOCVD As/P reactor shipments (Aixtron and Veeco InP backlog is growing) but no sourced figure for this sub-part (No source sizing MOCVD gas delivery found; general MFC market reports are paid vendor reports whose snippets gave no usable total.) [unknown]
3. **Makers**: 8 makers: 2 keep, 5 keep_flagged, 1 not_checked; listed: Ultra Clean Holdings (NASDAQ:UCTT), Ichor Holdings (NASDAQ:ICHR), MKS Inc (incl. Brooks) (NASDAQ:MKSI), Horiba (STEC) (TSE:6856), Fujikin (TSE:6405), Beijing Sevenstar Flow (subsidiary)
4. **Capacity**: unknown (No maker discloses MFC or gas panel capacity for MOCVD. Ultra Clean 10-K states it has experienced past shortages of components such as mass flow controllers, valves and regulators (general semiconductor, not MOCVD).) [unknown] <https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Reactor OEM qualifies MFC and valve vendors per tool design; calibration to process gas, helium leak test, particle and purity certification, toxic-gas safety (SEMI S2). Lead time and requalification duration not found. [hypothesis]
7. **Substitutes**: Pressure-based or Ichor-style advanced flow controllers instead of thermal MFCs: Feasible; Ichor patents an AFC to replace MFCs in fluid delivery. [verified]; Reactor OEM in-house gas cabinets: Already common; Aixtron and Veeco integrate [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Past component shortages incl. MFCs, valves and regulators reported by Ultra Clean (general semiconductor equipment) [verified] <https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm>
9. **Inputs (suppliers to the makers)**: Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers (equipment; constrained: unknown); MFC sensors, micro-valves, ceramics and UHP valves/fittings (component; constrained: unknown)
10. **Expansion equipment**: unknown [unknown]

### L5 In-situ reflectance, curvature and temperature metrology for MOCVD (`mocvd-insitu-metrology`)

Claims by class: hypothesis 4, unknown 1 | priority low

1. **Product**: Reactor-mounted optical sensor heads (reflectometer at one or more wavelengths, laser deflectometer for curvature, emissivity-corrected pyrometer) plus control electronics and analysis software. They are sized for specific reactor view-port geometries (Aixtron planetary or close-coupled showerhead, Veeco rotating disk) and are tuned for InP/GaAs laser wafers with As/P hydride chemistry.
2. **Demand growth to 2030**: Unknown as a stand-alone number. It likely tracks MOCVD tool shipments for InP/GaAs photonics, which are rising with AI optics demand (hypothesis). The parent record cites Aixtron backlog of EUR549M and Veeco InP-laser orders above $250M, which imply growth in tool installs. (No sourced market-size figure found for in-situ metrology. The inference comes from the parent-node record only.) [hypothesis]
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Aixtron SE (in-house pyrometry and reflectance option, with LayTec OEM) (Xetra:AIXA)
4. **Capacity**: Unknown. Output is a few hundred to low thousands of units a year (hypothesis). Not found in any filing. (Both vendors are private and publish no capacity. Not capacity-constrained as far as found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: The sensor must be integrated mechanically and optically with a specific reactor model. Reactor makers qualify it as an option or OEM part. Customers then build recipe-specific calibrations (for example the VCSEL and laser epi recipes). Lead time to integrate on a new platform is probably months (hypothesis). The web search snippet confirms that Aixtron qualified LayTec's software generation 3 and that LayTec tools run on a Veeco K700.; lead time Unknown; the tools are delivered with or after reactor orders. [hypothesis] <https://compoundsemiconductor.net/article/99910/Metrology_making_the_most_of_market_growth>
7. **Substitutes**: Run without in-situ tools, using ex-situ XRD, photoluminescence and thickness tests after each run, plus reactor-maker built-in pyrometers: Feasible but slower, with more test wafers and lower yield. Not a hard substitute for production control of laser epi. [hypothesis]; In-house sensors built by reactor makers (Aixtron, Veeco) or by large epi houses: Partly feasible; reactor makers already do this for basic pyrometry. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Lasers, photodetectors, spectrometers and precision optics for the sensor heads (component; constrained: no)
10. **Expansion equipment**: MOCVD reactors with view-ports for sensor integration (equipment; constrained: unknown)

### L5 Quartzware, showerheads and reactor liners (`mocvd-quartzware-showerheads`)

Claims by class: hypothesis 3, unknown 2 | priority medium

1. **Product**: Fused-quartz (high-purity fused silica) reactor tubes, liners, flow inserts, baffles and gas injectors, plus showerheads (perforated plates in stainless steel, molybdenum, quartz or CVD-SiC) and ceiling/carrier plates for MOCVD chambers. Typical spec: low-metal fused quartz (ppm-level Na, K, Fe, Al), bubble-free, machined and fire-polished to drawing; showerheads have hundreds to thousands of sub-millimetre holes in reactor-model-specific patterns.
2. **Demand growth to 2030**: Unknown; consumable that tracks the installed and utilised InP/GaAs MOCVD reactor base (No source found giving quartzware demand. Parent reactors are in backlog (map record cites Aixtron EUR549M backlog into 2027), implying a growing installed base.) [unknown]
3. **Makers**: 12 makers: 3 keep_flagged, 9 not_checked; listed: Aixtron SE (in-house showerheads and quartz parts) (XETRA:AIXA), Ferrotec Holdings (Ferrotec Quartz) (TSE:6890), Tosoh Corp (Tosoh Quartz) (TSE:4042), Shin-Etsu Chemical (Shin-Etsu Quartz) (TSE:4063), Jiangsu Pacific Quartz (SSE:603688), Hubei Feilihua Quartz Glass (SZSE:300395)
4. **Capacity**: Unknown (No maker publishes MOCVD-quartzware capacity; not found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Reactor-OEM drawing fit, metal/OH purity, particle and outgassing cleanliness, and in-reactor run qualification (epi layer uniformity and background doping). Showerheads are part of the OEM's proprietary flow design; third-party parts need a customer process requalification.; lead time Unknown; custom quartzware typically weeks to a few months (hypothesis) [hypothesis]
7. **Substitutes**: CVD-SiC or SiC-coated graphite and molybdenum liners/showerheads in place of quartz: Already used in many designs; choice is reactor-specific, not a free substitution [hypothesis]; Reactor OEM in-house or aftermarket parts versus third-party: Feasible after requalification [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity quartz sand and synthetic silica for fused quartz (raw_material; constrained: yes; terminal: yes)
10. **Expansion equipment**: Quartz fusion furnaces and glass-working lathes (equipment; constrained: unknown); Micro-hole drilling and laser/EDM machines for showerheads (equipment; constrained: unknown)

### L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust (`mocvd-vacuum-and-abatement`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Dry (oil-free) primary vacuum pumps, nitrogen-purged and heated, sized for MOCVD tools (roughly tens to a few hundred m3/h, with a booster where needed). Hydride abatement: dry-bed adsorber canisters (point of use or central) for AsH3/PH3, or burn-wet or wet-scrubber units, with leak detection, gas monitoring (toxic gas sensors) and heated exhaust lines. Supplied as a skid with the reactor or retrofitted. Compliance with SEMI S2 safety rules and local toxic-gas permits.
2. **Demand growth to 2030**: Not quantified for MOCVD hydride service. Demand follows MOCVD reactor installs for InP and GaAs lasers (see the reactor node) and is small next to fab-wide demand for the same products. Market-report figures for the broad market: semiconductor exhaust abatement equipment about USD 2.45bn in 2026 (one publisher), gas scrubbers about USD 1.6bn in 2026 (another), the sizings conflict. (Vendor-sold market-research teasers found as search snippets, not opened.) [hypothesis] <https://www.marketsandmarkets.com/ResearchInsight/abatement-equipment-companies.asp>
3. **Makers**: 11 makers: 1 keep, 6 keep_flagged, 4 not_checked; listed: Edwards Vacuum (subsidiary), Leybold (subsidiary), CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) (subsidiary), Ebara Corporation (Tokyo Stock Exchange:6361), ULVAC, Inc. (Tokyo Stock Exchange:6728), GST (Global Standard Technology) (KOSDAQ:083450)
4. **Capacity**: Unknown. No maker publishes unit capacity; this is not a binding constraint on its own. Industry reports say the top five abatement vendors hold over 60% of that market. (No capacity data found; share statement is from a search snippet of a market report.) [unknown] <https://www.giiresearch.com/report/qyr1873666-semiconductor-gas-abatement-systems-global-market.html>
5. **Capacity expansions**: Edwards Vacuum (Atlas Copco); New dry vacuum pump manufacturing facility in Genesee County, New York, reported with an incentive of up to USD 18m; adds unknown; capex incentive up to USD 18m; 2025; announced [hypothesis] <https://www.datamintelligence.com/research-report/semiconductor-vacuum-pump-market>
6. **Qualification and lead times**: Chemical compatibility with arsine, phosphine and their oxides, handling of arsenic and phosphorus powder and of possible phosphorus (pyrophoric) deposits, SEMI S2 and local toxic-gas and emissions permits, gas detection and interlocks tied to the reactor. Reactor maker (Aixtron, Veeco) and the epi-fab's EHS team approve the pump and abatement package. Switching vendors means re-permitting and revalidating the exhaust train.; lead time Unknown. Hypothesis: standard dry pump and abatement units quote in weeks to a few months; permitting and installation set the pace. [hypothesis]
7. **Substitutes**: Dry-bed adsorption versus burn-wet or wet scrubbing for hydrides: Interchangeable design choice by gas and site; dry-bed is common for arsine/phosphine because it leaves solid waste and no liquid arsenic stream. [hypothesis]; Central abatement shared by several reactors instead of point of use: Feasible for multi-tool epi fabs, with higher line-length safety risk. [hypothesis]; Oil-sealed or liquid-ring pumps: Used at older or low-cost sites; poor for hydride service because of contamination and a toxic waste fluid. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision cast and machined pump rotors and housings (component; constrained: unknown); Burners, plasma sources and ceramic/coated corrosion-resistant parts (component; constrained: unknown); Dry-bed adsorbent media for arsine and phosphine (metal-oxide based) (chemical; constrained: unknown); Electric motors and drives for dry pumps (component; constrained: no)
10. **Expansion equipment**: Precision rotor grinding and machining centers (equipment; constrained: unknown)

### L5 Pyrolytic boron nitride crucibles and effusion cells for MBE (`pbn-crucibles-effusion-cells`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority low

1. **Product**: High-purity pyrolytic boron nitride (pBN) crucibles (one-piece cup or conical, VGF/LEC/MBE types), pBN insulating parts, and complete effusion cells (pBN crucible plus tantalum or tungsten filament heater, thermocouple, shields) for ultra-high-vacuum MBE, plus pBN parts for MOCVD reactors and crystal pullers.
2. **Demand growth to 2030**: unknown; likely tied to InP/GaAs laser epi and substrate growth, which are expanding for AI optics (AXT states pBN crucible sales rose on stronger market demand (quarter ended Sep 2026). No sourced market size or CAGR was found for pBN crucibles.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
3. **Makers**: 8 makers: 4 keep_flagged, 4 not_checked; listed: AXT Inc (via consolidated Beijing BoYu Semiconductor Vessel Craftwork Technology) (Nasdaq:AXTI), Riber (Euronext Growth Paris:RIB), Veeco Instruments (MBE effusion cells; Chorus unibody crucible lineage) (Nasdaq:VECO), Kennametal (Sintec Ceramics, PBN components) (NYSE:KMT), Shin-Etsu Chemical (TSE:4063)
4. **Capacity**: unknown (No maker capacity found in SEC filings or the one web search.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Material purity (low metal and carbon contamination, outgassing), gap-free unibody walls and thermal cycling life, tested in growth runs by substrate or epi customers; effusion cells are qualified within MBE tool and process recipes. Lead time not found.; lead time unknown (likely months of growth-run qualification) [hypothesis] <https://patents.google.com/patent/US5827371>
7. **Substitutes**: Graphite or quartz crucibles for some melts: Poor for MBE group-III sources (contamination, reactivity with Ga/Al). Quartz is used for some GaAs/InP growth but not for high-purity MBE. [hypothesis]; Alumina, sintered hBN or tantalum/PG-coated crucibles: Possible for some metals (Al, Ga with alumina) but contamination or lifetime is worse; pBN remains the standard. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT reports pBN crucible sales up on stronger market demand; no allocation, price rise or lead-time stretch found. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: Boron trichloride and ammonia (CVD precursors) (chemical; constrained: no; terminal: Commodity industrial gases); High-purity isostatic graphite mandrels (material; constrained: unknown; terminal: Covered in graphite chains)
10. **Expansion equipment**: High-temperature CVD furnaces for pBN deposition (equipment; constrained: unknown; terminal: Custom vacuum furnaces)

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

### L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification (`zone-refining-sublimation-equipment`)

Claims by class: verified 1, hypothesis 4, unknown 1 | priority medium

1. **Product**: Custom vacuum sublimation, vacuum distillation and zone-refining furnaces (multi-zone furnaces, vacuum systems, condensers) plus consumable high-purity fused-quartz tubes, ampoules and boats and pBN crucibles and boats, used to make 6N to 7N P and As lumps.
2. **Demand growth to 2030**: Unknown for this equipment. Indirect signal: Nippon Chemical Industrial plans about +60 percent high-purity red phosphorus capacity by FY2027 (from the parent map record). (No direct equipment demand figure found; parent-node information carried over, not re-verified.) [hypothesis]
3. **Makers**: 2 makers: 2 not_checked
4. **Capacity**: Unknown (No source found on equipment or consumable output.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Contact materials must not add metals, silicon or oxygen at ppb level; the purified lot must pass trace-impurity analysis (GDMS/ICP-MS) and customer crystal-growth qualification. Equipment lead time unknown.; lead time Unknown [hypothesis]
7. **Substitutes**: Chemical routes (AsCl3 distillation then hydrogen reduction, or phosphine/arsine purification) instead of or in addition to sublimation: Used in practice for 7N arsenic per a 2026 paper, but it needs its own corrosion-resistant ware. [hypothesis]; Metal-contact-free ware other than quartz, such as pBN or graphite: pBN is already used; graphite adds carbon, so partial only. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT depends on a limited number of suppliers for key materials including quartz tubing. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: High-purity fused-quartz tubing, ampoules and boats (component; constrained: yes); Pyrolytic boron nitride crucibles and boats (component; constrained: unknown)
10. **Expansion equipment**: Custom vacuum multi-zone furnaces and zone refiners (equipment; constrained: unknown)

### L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite (`cip-presses-graphite-forming`)

Claims by class: hypothesis 7, unknown 1 | priority low

1. **Product**: CIP presses for blocks up to about 1 m class (pressure about 100-200 MPa, rubber mould, large-diameter vessel with yoke or wire-wound frame) and Acheson or LWG graphitization furnaces reaching about 2,800-3,000 C with multi-MW power supplies, for fine-grain (about 5-20 um) isostatic graphite blocks.
2. **Demand growth to 2030**: unknown for the equipment; the isostatic graphite it makes is driven by semiconductor, SiC and solar demand, no verified growth rate found (Not researched with primary sources; only market-research summaries appeared, which are not usable as verified.) [unknown]
3. **Makers**: 3 makers: 2 keep_flagged, 1 not_checked; listed: Kobe Steel (Kobelco) (TSE:5406), Nikkiso Co. (TSE:6376)
4. **Capacity**: Unknown for equipment vendors. Graphite block capacity reference points: SGL announced a plan (2019) to raise isostatic capacity from 5,000 to 15,000 t/y; Mersen Columbia, Tennessee plant stated as 2,000 t/y isostatic and 4,000 t/y extruded, with a report of a plan to reach 4,000 t/y isostatic by end 2024. (Web search result summaries (azom.com, mersen.com, manufacturingdive.com); pages not opened, so none verified.) [hypothesis] <https://www.azom.com/news.aspx?newsID=23704>
5. **Capacity expansions**: SGL Carbon; Isostatic graphite capacity from 5,000 to 15,000 t/y (Bonn site isostatic production center); announced 2019; unknown [hypothesis] <https://www.azom.com/news.aspx?newsID=29976>; Mersen; Columbia, Tennessee isostatic graphite plant; reported plan to 4,000 t/y by end 2024; opened earlier; target 2024; completed [hypothesis] <https://mersen.com/mersen-magazine/new-industrial-site-columbia-usa-tennessee>
6. **Qualification and lead times**: Pressure vessels need pressure-equipment code certification (ASME or PED); graphitization furnaces are custom builds that the graphite maker validates by producing on-spec purity, density and isotropy blocks. Lead times for vessels and furnaces are plausibly 1-2 years (hypothesis).; lead time Hypothesis: 12-24 months for large CIP; the map notes Toyo Tanso Takuma expansion ran 2018 to H2 2024 (press report). [hypothesis]
7. **Substitutes**: Vibration or die moulding and extrusion (gives coarser, anisotropic graphite): Low for MOCVD-grade; extruded graphite lacks the isotropy and fine grain needed. [hypothesis]; In-house furnace construction by the graphite maker: Common for graphitization furnaces; reduces vendor dependence. [hypothesis]; Buying finished blocks from Chinese producers instead of expanding: Possible for lower grades; semiconductor grade qualification is slow. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Large high-pressure steel vessel forgings and wire-winding (component; constrained: unknown); Multi-MW rectifier power supplies for Acheson furnaces (component; constrained: unknown)
10. **Expansion equipment**: Large cold isostatic presses (CIP) (equipment; constrained: unknown); Halogen purification and graphitization furnaces (equipment; constrained: unknown)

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

### L6 6N-7N red/yellow phosphorus (`high-purity-phosphorus-6n-7n`)

Claims by class: verified 2, hypothesis 8 | priority medium

1. **Product**: Red (or yellow/white) elemental phosphorus at 6N to 7N purity (99.9999% to 99.99999%), supplied as lumps/pieces of roughly 2-10 mm or small ingots, sealed under inert gas and low in oxide, moisture, arsenic, sulfur and metals, used to synthesise stoichiometric InP polycrystal.
2. **Demand growth to 2030**: Unknown as a number; demand tracks InP substrate and polycrystal volumes, which industry reports describe as growing sharply with AI optics. A 2026 market report (secondary, unverified) sizes InP polycrystal at about USD 112M in 2025 (6N ~USD 82M, 7N ~USD 30M). (No primary source found. Demand is derived: more 800G/1.6T transceivers need more InP lasers, hence more InP wafers, hence polycrystal and phosphorus. Phosphorus mass per wafer was not found.) [hypothesis] <https://pmarketresearch.com/chemi/indium-phosphide-polycrystalline-market>
3. **Makers**: 6 makers: 3 keep_flagged, 3 not_checked; listed: Nippon Chemical Industrial Co., Ltd. (TSE:4092), RASA Industries (TSE:4022 (unverified from memory)), Hubei Xingfa Chemicals (SSE:600141)
4. **Capacity**: Unknown. A Chinese report claims one domestic producer (Caijian Technology) reached 30 t/yr of 7N output; global total not found. (Single secondary snippet from the web search; not opened.) [hypothesis] <https://www.stcn.com/article/detail/4036370.html>
5. **Capacity expansions**: Chinese phosphorus chemical producers (Hubei, Guizhou; incl. Caijian Technology, Weidun, Guangdong Xiandao, Xingfa per article); Entry into 6N/7N red phosphorus, pilot and mass production; adds Caijian reportedly 30 t 7N; 2025-2026; unknown [hypothesis] <https://www.cls.cn/detail/2434507>
6. **Qualification and lead times**: Each InP substrate maker or polycrystal synthesiser qualifies lots by impurity analysis (GDMS/ICP-MS), then by crystal yield and carrier concentration in test growths. Requires packaging under inert gas to avoid oxide and moisture. Details not found in primary sources.; lead time Reported trade-press lead time of about 3 months for domestic Chinese 6N (hypothesis); qualification of new suppliers reportedly takes months; Chinese phosphorus producers in Hubei and Guizhou reportedly passed InP substrate-maker validation in pilot production. [hypothesis] <https://www.cls.cn/detail/2434507>
7. **Substitutes**: Phosphine-based growth routes or phosphorus-injection synthesis from lower-grade phosphorus plus in-house purification: Possible for vertically integrated players (AXT has in-house raw-material subsidiaries) but not a drop-in substitute; unverified. [hypothesis]; Other substrate materials (GaAs, silicon photonics with external CW InP lasers): Silicon photonics reduces but does not remove InP use because the light source is still InP; no substitute for the phosphorus itself. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT states it depends on a single or limited number of suppliers for critical materials including phosphorus. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm>; Shortage: AXT-Coherent agreement lets AXT reprice wafers for changes in indium and phosphorus costs, and includes a prepayment and capacity commitment. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926027677/ex_996841.htm>; Shortage: Chinese article claims 7N imported red phosphorus rose from about 40,000 to over 220,000 yuan/t since early 2024 and domestic 6N from 86,000 to over 150,000 yuan/t; Japanese quota tightening for China. [hypothesis] <https://www.stcn.com/article/detail/4036370.html>; Pricing: Suppliers (Japanese duopoly per Chinese reports) appear to hold pricing power; prices reportedly several-fold higher since 2024. Unverified. [hypothesis] <https://www.stcn.com/article/detail/4036370.html>
9. **Inputs (suppliers to the makers)**: Yellow (white) phosphorus feedstock (raw_material; constrained: no)
10. **Expansion equipment**: Vacuum distillation/sublimation and zone-purification equipment with clean inert-gas packaging (equipment; constrained: unknown)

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

### L6 pBN crucibles and B2O3 encapsulant (`pbn-crucibles-b2o3`)

Claims by class: verified 1, hypothesis 5, unknown 1 | priority medium

1. **Product**: Pyrolytic boron nitride (pBN) crucibles, boats and liners (CVD-deposited, free-standing, high purity, shaped to the pulling or VGF/LEC furnace: typically 2 to 8 inch diameter for GaAs/InP, with thin walls) and high-purity, low-water boron oxide (B2O3) glass used as the liquid encapsulant in LEC growth. Also pBN effusion cells and rings for MBE and OLED tools (separate nodes).
2. **Demand growth to 2030**: Not found directly. Demand follows InP and GaAs substrate crystal-growth volume. AXT's raw-materials revenue rose from $21.7M to $27.3M for 9M 2026 vs 9M 2025 (+26%), driven by refined gallium and pBN crucibles 'from stronger market demand'. InP substrate revenue growth is the underlying driver; no sourced 2030 crucible-specific forecast. (Calculated: (27,329-21,652)/21,652 = +26% for AXT raw materials and other (includes gallium, so not pBN alone). Crucible demand scales with ingot-growth count, so it tracks substrate volumes, which management says are rising on AI optics.) [hypothesis] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
3. **Makers**: 7 makers: 1 keep_flagged, 6 not_checked; listed: AXT Inc (via consolidated Chinese raw-material subsidiaries, incl. Beijing BoYu Semiconductor Vessel Craftwork Technology) (Nasdaq:AXTI), Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products) (TSE:4063), AXT Inc (Tongmei and raw-material affiliates) (NASDAQ:AXTI)
4. **Capacity**: Unknown. No maker discloses pBN crucible or B2O3 output. (Not disclosed in any source checked.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Crucible must meet purity (no metallic contamination of the melt), density, and no inner-layer peeling after B2O3 removal; dimension fit to the specific puller and growth recipe. Substrate makers typically qualify by running growth trials; for AXT it is captive. Lead time not found. Patents describe peeling of the inner pBN layer together with B2O3 as a common wear problem, which drives crucible life and thus reorders.; lead time Not found (unknown) [hypothesis] <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5762865>
7. **Substitutes**: Quartz (fused silica) crucibles or graphite crucibles with BN coating: Quartz is used in some GaAs VGF/Bridgman growth but silicon contamination is a problem for semi-insulating or InP growth; pBN is the standard for LEC and VGF InP. Low feasibility for InP. Hypothesis from knowledge. [hypothesis]; Hot-pressed BN or AlN crucibles: Lower purity and density than pBN; contamination and wetting; limited use. Hypothesis. [hypothesis]; No substitute for B2O3 as encapsulant in LEC InP; VGF/VB growth methods avoid LEC encapsulant but still use pBN crucibles and B2O3 at the melt: Method change would need requalification of crystal quality. Hypothesis. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: AXT reports stronger demand for pBN crucibles lifting raw-materials revenue in 2026; no allocation, price-rise or lead-time evidence found for crucibles or B2O3. [verified] <https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm>
9. **Inputs (suppliers to the makers)**: High-purity isostatic graphite mandrels and furnace parts (component; constrained: unknown); Electronic-grade BCl3 and NH3 precursors (chemical; constrained: unknown); Boric acid / boron oxide feedstock (raw_material; constrained: unknown; terminal: Commodity boron chemical.)
10. **Expansion equipment**: CVD furnaces for pBN deposition (equipment; constrained: unknown)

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

### L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces (`furnace-hot-zone-graphite-insulation`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: Isostatic fine-grain graphite heaters, shields, plates and supports, purified to low ash (about 5 to 20 ppm, hypothesis); soft and rigid carbon felt boards, purified for semiconductor use, sometimes graphite-foil faced or CVD-sealed. Supplied as machined parts or full hot-zone kits.
2. **Demand growth to 2030**: unknown (No sourced figure found. Hypothesis: grows with SiC and compound-semiconductor furnace and coating activity; web search returned only generic market-report pages.) [unknown]
3. **Makers**: 7 makers: 6 keep_flagged, 1 not_checked; listed: Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), SGL Carbon SE (XETRA:SGL), Mersen S.A. (Euronext Paris:MRN), Entegris, Inc. (POCO Graphite) (NASDAQ:ENTG), Fangda Carbon New Material (SSE:600516)
4. **Capacity**: unknown (No company capacity for felt or hot zones found. Web snippet: Mersen Columbia, Tennessee site planned for 4,000 t extruded graphite, 120 t insulation felt and 2,000 t isostatic graphite a year (undated article).) [unknown] <https://siliconsemiconductor.net/article/117135/Mersen_opens_manufacturing_facility>
5. **Capacity expansions**: Mersen; Columbia, Tennessee: raise isostatic graphite output to 4,000 t by end 2024; unknown [hypothesis] <https://siliconsemiconductor.net/article/117135/Mersen_opens_manufacturing_facility>
6. **Qualification and lead times**: Customer qualification of ash level, density, grain size and outgassing; furnace-specific drawings. Lead times reported around 18 months by a low-confidence market report (hypothesis). [hypothesis]
7. **Substitutes**: Carbon-carbon composite heaters and shields: Feasible for long-life parts, costly [hypothesis]; Refractory metal (molybdenum, tungsten) hot zones: Used in metal hot zones but not for carbon-rich or very high temperature processes [hypothesis]
8. **Shortage and pricing evidence**: Shortage: A 2026 market report says lead times of about 18 months persist despite expansion; not confirmed from a primary source. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
9. **Inputs (suppliers to the makers)**: Semiconductor-grade isostatic graphite blocks (material; constrained: yes)
10. **Expansion equipment**: Graphite purification and graphitization furnaces (equipment; constrained: unknown); Cold isostatic presses for graphite (equipment; constrained: unknown)

### L7 Vacuum pumps, halogen gas handling and scrubbers (`furnace-vacuum-pumps-gas-scrubbing`)

Claims by class: hypothesis 6, unknown 1 | priority low

1. **Product**: Dry (oil-free) screw or claw vacuum pumps with corrosion-resistant coatings, heated and purged for chlorosilane/HCl service, plus roots boosters. Point-of-use abatement units (burn-wet or wet scrubbers) sized for furnace exhaust. Halogen-compatible stainless or lined piping, valves, traps and gas cabinets.
2. **Demand growth to 2030**: Unknown for this furnace use. Wider semiconductor abatement market given as US$1.46bn in 2025 and dry pump market US$1.58bn in 2025 growing about 8.7% a year to 2032 (market-research summaries). (Paywalled industry-report summaries seen only as search snippets; not read in full.) [hypothesis] <https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Semiconductor-Dry-Vacuum-Pump-41775872>
3. **Makers**: 7 makers: 4 keep_flagged, 3 not_checked; listed: Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) (Nasdaq Stockholm:ATCO-A), Ebara Corporation (TSE:6361), ULVAC Inc (TSE:6728), GST (Global Standard Technology) (KOSDAQ:083450)
4. **Capacity**: Unknown. No maker publishes pump or scrubber unit capacity. Search snippets say the top five abatement vendors hold more than 60% of the market. (Not found in SEC filings or search results.) [unknown] <https://www.giiresearch.com/report/qyr1873669-semiconductor-abatement-systems-global-market.html>
5. **Capacity expansions**: Atlas Copco (Edwards, CSK); No specific 2024-2026 vacuum or abatement capacity expansion was found in this pass; not checked beyond one web search.; unknown [hypothesis] <https://www.giiresearch.com/report/qyr1873669-semiconductor-abatement-systems-global-market.html>
6. **Qualification and lead times**: For a furnace builder, the pump and scrubber is chosen to match the gas load, with halogen compatibility, powder tolerance, local safety and emissions permits, and a service contract. Reported cycle is months, not years (hypothesis).; lead time Unknown; typical 3 to 6 months for dry pumps and scrubbers (hypothesis, not sourced). [hypothesis]
7. **Substitutes**: Liquid-ring or oil-sealed rotary vane pumps with chemical traps: High for lower-purity coating furnaces; common in graphite furnaces, but cross-contamination and oil waste are drawbacks. [hypothesis]; Chinese or Korean domestic dry pumps and scrubbers (Zhongke Keyi, GST, others): High for non-leading-edge use; already offered at lower prices. [hypothesis]; Open-loop caustic or water wet scrubbers instead of burn-wet units: High for HCl-only exhaust. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Precision cast and machined pump rotors and housings (component; constrained: unknown); PFPE pump oils and greases for corrosive service (material; constrained: unknown); Burners, plasma sources and corrosion-resistant coated parts for abatement (component; constrained: unknown)
10. **Expansion equipment**: Pump assembly and helium-leak test equipment (equipment; constrained: no)

### L7 Fine calcined coke filler and coal-tar/petroleum pitch binder (`graphite-calcined-coke-pitch-binder`)

Claims by class: hypothesis 6, unknown 1 | priority medium

1. **Product**: Fine calcined coke powder (filler, milled to about 5-20 um) plus coal-tar or petroleum pitch (binder) for isotropic graphite blocks.
2. **Demand growth to 2030**: Unknown for the isotropic-graphite slice; needle coke overall moving to deficit in 2026 per WoodMac snippet (Susceptor graphite is a tiny share of coke and pitch demand; no primary figure found) [hypothesis] <https://www.woodmac.com/reports/metals-global-graphite-short-term-outlook-july-2026-150491570/>
3. **Makers**: 13 makers: 1 keep, 10 keep_flagged, 2 not_checked; listed: Koppers Holdings Inc. (NYSE:KOP), GrafTech International (NYSE:EAF), Phillips 66 (NYSE:PSX), Rain Carbon Inc. (Rain Industries) (NSE:RAIN), Himadri Speciality Chemical (NSE:HSCL), Mitsubishi Chemical Group (TSE:4188)
4. **Capacity**: Unknown. Not found for isotropic-grade fine coke or specialty binder pitch. (No source; Rain Carbon and Koppers are the two main merchant tar processors in North America/Europe) [unknown] <https://www.sec.gov/Archives/edgar/data/1315257/000131525726000012/kop-20251231.htm>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Graphite makers qualify coke by ash, sulfur, metals, particle shape/CTE and isotropy, and pitch by softening point, QI/TI content and coking value; the graphite then needs qualification by susceptor makers and MOCVD tool makers. Hypothesis, no source.; lead time Unknown; probably 1-2 years for new coke source [hypothesis]
7. **Substitutes**: In-house or captive coke/pitch (graphite makers own supply): Already common among top makers [hypothesis]; Mesophase or synthetic pitch, Chinese coke/pitch: Possible for non-critical grades; premium purity unproven [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Needle coke pricing expected to rise in 2H 2026 on input costs and supply disruption at needle coke producers (GrafTech expectation, via search result) [hypothesis] <https://finance.yahoo.com/markets/stocks/articles/graftech-international-ltd-q1-2026-204853377.html>; Shortage: Low-sulphur pre-calcined pet coke DDP China up 6.5% June-Aug 2026 [hypothesis] <https://source.benchmarkminerals.com/article/feedstock-costs-rise-but-aam-prices-hold-firm-anode-and-graphite-q3-2026-price-review>
9. **Inputs (suppliers to the makers)**: Decant oil (FCC slurry oil) and coal tar feedstock (raw_material; constrained: unknown; terminal: Refinery and coke-oven byproduct)
10. **Expansion equipment**: Delayed coking and rotary calcining equipment (equipment; constrained: unknown)

### L7 Large cold isostatic presses (CIP) (`graphite-cip-presses`)

Claims by class: hypothesis 4, unknown 3 | priority medium

1. **Product**: Cold isostatic press: vertical or horizontal high-pressure vessel, about 100-200 MPa, bore about 1-2.5 m and length 2-4.5 m for large isostatic graphite blocks (largest cited 2.4 x 4.5 m), with wire-wound or monoblock frame, closures, pumps and controls.
2. **Demand growth to 2030**: unknown; no equipment-specific forecast found. Demand follows isostatic graphite capacity additions, notably Chinese entrants. (No source found in this pass.) [unknown]
3. **Makers**: 3 makers: 1 keep_flagged, 2 not_checked; listed: Kobe Steel (Kobelco Machinery, isostatic pressing) (TSE:5406)
4. **Capacity**: unknown; global count of large vessels not found [unknown] <https://quintustechnologies.com/products/material-densification/cold-isostatic-presses/large-cip-systems/>
5. **Capacity expansions**: Henan Lingchuang Special Material Co. (China); Ordered a Quintus QIC 2.4 x 4.5 - 2000 CIP for domestic isostatic graphite production; unknown [hypothesis] <https://www.industrysourcing.com/article/quintus-cold-isostatic-press-to-join-chinas-lingchuang-special-equipment-line-up>
6. **Qualification and lead times**: Pressure-vessel code certification (ASME/PED/Chinese equivalents), fatigue-life design, and process qualification with the graphite maker. Not sourced; hypothesis.; lead time Unknown. An older record-size Avure press was reported as an 18-month project (search summary). [hypothesis]
7. **Substitutes**: Vibration moulding or extrusion: Low: gives anisotropic graphite, not isostatic grade. [hypothesis]; Smaller presses producing smaller blocks: Medium: limits block size and raises waste. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: No primary shortage or price evidence found; the map record says constraint not verified. [unknown] <https://quintustechnologies.com/news/lingchuang>
9. **Inputs (suppliers to the makers)**: Large forged and wire-wound pressure-vessel steel and closures (component; constrained: unknown); High-pressure pumps, intensifiers and valves (component; constrained: unknown)
10. **Expansion equipment**: Heavy vessel fabrication and machining shops (equipment; constrained: unknown)

### L7 Halogen purification and graphitization furnaces (`graphite-purification-furnaces`)

Claims by class: verified 1, hypothesis 4, unknown 2 | priority low

1. **Product**: Ultra-high-temperature furnaces: graphitization (about 2,500-3,000 C; Acheson batch up to ~80 t, LWG up to ~30 t, induction/vacuum/continuous types) and halogen purification furnaces (graphite heated in chlorine/fluorine-bearing gas to strip metal ash to low ppm; gas-tight, corrosion-resistant, with scrubbers). Largely custom-built or built in-house.
2. **Demand growth to 2030**: unknown (No primary figure found for furnace demand; it follows demand for semiconductor-grade graphite. Toyo Tanso said SiC recovery is delayed about 2 years, expected after 2026.) [unknown] <https://www2.jpx.co.jp/disc/53100/140120250214576021.pdf>
3. **Makers**: 5 makers: 2 keep_flagged, 3 not_checked; listed: SECO/WARWICK (WSE:SWG), IHI Machinery and Furnace (subsidiary)
4. **Capacity**: unknown (furnace-level capacity not published) (Only vendor-table design figures: LWG up to 30 t/furnace, Acheson up to 80 t/furnace. Toyo Tanso said material-manufacturing capacity would rise ~30% vs 2019 by end 2024.) [unknown] <https://newswitch.jp/p/41808>
5. **Capacity expansions**: Toyo Tanso (TSE:5310); Adding baking/graphitization equipment at Takuma works; purification buildings noted on map; capex JPY 76.5bn FY2024-28 (all uses); 2024-2028; under_construction [hypothesis] <https://newswitch.jp/p/41808>; NOVONIX (ASX:NVX, NASDAQ:NVX); Four graphitization furnaces installed at Riverside, Chattanooga (battery anode, not semiconductor graphite); 2025-2026; completed [verified] <https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm>
6. **Qualification and lead times**: Furnace must hold temperature uniformity (vendors cite +/-5 C), halogen-resistant lining and gas handling; the real qualification is of the graphite output (ash ppm) by the customer, 6-12+ months for susceptor-grade. Lead times for new furnaces not found.; lead time unknown [hypothesis]
7. **Substitutes**: Buy purified graphite from outside makers instead of owning furnaces: Possible but the same capacity bottleneck sits at the graphite makers. [hypothesis]; Alternative purification (thermal-only high-temperature vacuum purification, or CVD SiC/TaC coatings that seal impurities): Partial; coatings reduce but do not remove need for low-ash base graphite. [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-current power supplies and induction heating systems for graphitization (component; constrained: unknown); Halogen purification gas supply and scrubbers (component; constrained: unknown)
10. **Expansion equipment**: Custom high-temperature vacuum furnace builders (equipment; constrained: unknown)

### L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis (`high-pressure-vessels-forgings`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Certified pressure-vessel shell (steel or stainless forging or plate, usually water-cooled or double-wall) rated for tens of bar at several hundred to over 1000 C, with flanges and feedthroughs, plus phosphorus-compatible internals (quartz or fused-silica ampoule or liner, pyrolytic boron nitride crucible, graphite or ceramic insulation). The exact grade and pressure specification for InP synthesis was not found in any primary source.
2. **Demand growth to 2030**: Unknown. Demand should follow InP substrate and laser capacity for 800G and 1.6T optical transceivers, but no primary-source figure for vessel demand was found. (Not found.) [unknown]
3. **Makers**: 2 makers: 1 keep_flagged, 1 not_checked; listed: PVA TePla AG (Xetra:TPE)
4. **Capacity**: Unknown. No source gives vessel, forging or liner output for InP synthesis. (Not found.) [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Pressure-equipment certification (ASME or PED, hypothesis). Internals must not contaminate 6N-7N indium or phosphorus; phosphorus compatibility is required. No source states lead times. [hypothesis]
7. **Substitutes**: Buy polycrystalline InP charge from merchant makers instead of synthesizing in-house: Feasible but moves the vessel need to the merchant maker [hypothesis]; Quartz ampoule sealed synthesis (no large vessel), as in smaller-scale synthesis: Limited charge size; hypothesis from general knowledge [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: Pyrolytic boron nitride crucibles (component; constrained: unknown); Fused-quartz liners and ampoules (component; constrained: unknown); Pressure-vessel steel plate and forgings (material; constrained: no; terminal: General commodity heavy forgings)
10. **Expansion equipment**: Heavy forging presses, welding and certified-vessel fabrication (equipment; constrained: unknown)

### L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal (`indium-purification-equipment`)

Claims by class: hypothesis 3, unknown 2 | priority low

1. **Product**: Custom high-vacuum (about 1e-3 Pa or better) distillation furnaces with quartz or high-purity graphite retorts and condensers; horizontal multi-pass zone-refining furnaces with travelling heaters and quartz or graphite boats under inert gas or vacuum; electro-refining cells with high-purity electrolyte; clean handling to hold 6N to 7N output.
2. **Demand growth to 2030**: Unknown for the equipment itself. It follows 6N-7N indium demand for InP wafers and TMIn, which is tied to optical transceiver growth; no sourced figure found. (Equipment is bought in small unit numbers by refiners; no market-size source found.) [unknown]
3. **Makers**: 4 makers: 2 keep_flagged, 2 not_checked; listed: ULVAC, Inc. (TSE:6728), PVA TePla AG (XETRA:TPE)
4. **Capacity**: Unknown. Equipment is mostly captive and custom-built; no unit output figures found. [unknown]
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: Customer qualifies the metal, not the machine: the refiner must show 6N-7N glow-discharge mass spectrometry results on repeat lots. Equipment must prove low contamination from quartz, graphite and seals over long runs.; lead time Unknown; custom vacuum furnaces typically take many months to build (hypothesis). [hypothesis]
7. **Substitutes**: Buying already-refined 6N indium from Indium Corporation, Dowa or Chinese refiners instead of building purification: Feasible but supply is tight; 6N price rose from about 388 to 600 USD/kg Dec 2025 to Feb 2026 per the parent record. [hypothesis]; Chemical or electro-refining only, without zone refining: Reaches about 5N-6N; 7N generally needs zone refining or distillation (a 2024 paper reports vacuum distillation plus zone refining for 7N). [hypothesis]
8. **Shortage and pricing evidence**: unknown [unknown]
9. **Inputs (suppliers to the makers)**: High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling (component; constrained: unknown)
10. **Expansion equipment**: Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements (component; constrained: unknown)

### L7 PBN crucibles and high-purity graphite hot-zone parts (`pbn-crucibles-graphite`)

Claims by class: hypothesis 5, unknown 2 | priority medium

1. **Product**: (a) Pyrolytic boron nitride (pBN) crucibles, boats, liners and effusion-cell ware: free-standing CVD-deposited boron nitride, near theoretical density, typically 99.99%+ pure, wall 0.5-1.5 mm, made for 500-1,500 C service in crystal growth (LEC/VGF InP, GaAs) and MBE/MOCVD. (b) High-purity isostatic (isomolded) fine-grain graphite heaters, crucibles, susceptors, insulation shields and fixtures, halogen-purified to low ash (typically under 20 ppm total, premium grades under 5 ppm), optionally CVD-SiC coated, machined to furnace hot-zone geometry; plus carbon-felt insulation.
2. **Demand growth to 2030**: Unknown; qualitatively tied to InP substrate and epitaxy growth for AI optical transceivers (lasers/photodetectors) and to Si/SiC/GaN furnace hot zones. No sourced figure found. (No sourced forecast for pBN or hot-zone graphite specifically found; web budget used on one search that returned only unrelated electrode data.) [unknown]
3. **Makers**: 14 makers: 1 keep, 11 keep_flagged, 2 not_checked; listed: AXT Inc (Tongmei, Beijing Boyu pBN unit) (NASDAQ:AXTI), Entegris (POCO Graphite) (NASDAQ:ENTG), Toyo Tanso Co., Ltd. (TSE:5310), Tokai Carbon Co., Ltd. (TSE:5301), Ibiden Co., Ltd. (TSE:4062), Mersen S.A. (Euronext Paris:MRN)
4. **Capacity**: Unknown. No global pBN or semiconductor-grade isostatic graphite capacity figure found. (Not found in SEC searches; one web search found only an unverified market-report remark that expansions by Tokai Carbon and Toyo Tanso exist but ~18-month lead times persist.) [unknown] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
5. **Capacity expansions**: unknown [unknown]
6. **Qualification and lead times**: pBN crucibles: customer qualification in the crystal grower's own process (purity, no delamination or cracking over repeated thermal cycles, dimensional fit to pressure vessel); grower typically requalifies on any process change. Graphite: ash/metal purity (halogen purified), grain size, density, CTE; furnace-maker qualification of heater/insulation geometry. Hypothesis from industry knowledge.; lead time Isostatic graphite blocks reportedly up to ~18 months (hypothesis, market report snippet); pBN lead time unknown. [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
7. **Substitutes**: Quartz (fused silica) crucibles and boats for GaAs/horizontal-Bridgman growth: Used for some GaAs/other growth but silicon contamination and wetting make it unsuitable for high-purity InP LEC/VGF; low feasibility for InP. [hypothesis]; Hot-pressed hexagonal boron nitride or alumina/graphite crucibles: Lower purity, porous; not accepted for semi-insulating compound crystals; low. [hypothesis]; Molybdenum/tungsten hot zones in place of graphite heaters: Used in some vacuum furnaces; not generally in CVD pBN or crystal growers designed around graphite; low-medium. [hypothesis]
8. **Shortage and pricing evidence**: Shortage: Market report states isostatic graphite expansions exist but ~18-month lead times persist and production is concentrated in a handful of makers (unverified, snippet only). [hypothesis] <https://www.mordorintelligence.com/industry-reports/special-graphite-market>
9. **Inputs (suppliers to the makers)**: Boron precursors (BCl3, BF3) and high-purity ammonia (chemical; constrained: unknown); High-purity isostatic graphite blocks (material; constrained: yes); Calcined coke filler and pitch binder (raw_material; constrained: unknown; terminal: Commodity carbon feedstock)
10. **Expansion equipment**: CVD furnaces for pBN deposition (equipment; constrained: unknown); Large cold isostatic presses (equipment; constrained: unknown); Halogen purification and graphitization furnaces (equipment; constrained: unknown)

## Upstream tree

Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.

- L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) `pluggable-transceivers` (researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (researched; constrained: yes)
    - L3 Fiber array assembly, polishing and laser-grooving equipment `fau-precision-equipment` (not researched; constrained: unknown)
    - L3 Low-shrink optical epoxy and UV adhesive `optical-epoxy-uv-adhesive` (not researched; terminal: Specialty chemical; constrained: unknown)
    - L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) `optical-fiber-preform` (researched; constrained: yes)
      - L3 Germanium tetrachloride (GeCl4), fiber-optic grade `germanium-tetrachloride` (researched; constrained: unknown)
        - L4 Germanium metal, concentrates and germanium dioxide `germanium-metal-and-dioxide` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
        - L4 High-purity chlorine and hydrochloric acid `chlorine-hydrochloric-acid` (not researched; terminal: Commodity chemical; constrained: no)
        - L4 High-purity distillation and chlorination equipment (quartz or PTFE-lined, corrosion-resistant) `ultra-high-purity-distillation-equipment` (not researched; constrained: unknown)
      - L4 Fluorine dopants (SiF4, C2F6), oxygen, chlorine and helium `fluorine-dopants-and-process-gases` (not researched; terminal: Commodity or specialty gases; helium has its own node in the ai-chips chain; constrained: unknown)
      - L4 Optical fiber draw towers and coating/curing systems `fiber-draw-towers` (not researched; constrained: unknown)
      - L4 Preform deposition lathes (MCVD/PCVD/OVD/VAD), sintering furnaces and overcladding equipment `preform-deposition-lathes-and-furnaces` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
      - L4 Silicon tetrachloride (SiCl4), fiber grade `silicon-tetrachloride-sicl4` (not researched; constrained: unknown)
      - L4 Synthetic and fused silica substrate tubes, rods and overcladding tubes `synthetic-silica-substrate-tubes` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 UV-curable acrylate fiber coating resins `fiber-coating-resins` (not researched; terminal: Specialty chemical, minor value share; constrained: unknown)
    - L3 Single-mode optical fiber (bare, bend-insensitive) `optical-fiber-bare` (not researched; constrained: yes)
    - L3 V-groove glass or silicon substrates and lids `v-groove-glass-substrates` (not researched; constrained: unknown)
    - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (researched; constrained: unknown)
      - L5 Bond heads and ceramic heater tooling `bonder-heater-head-ceramics` (not researched; constrained: unknown)
      - L5 Machine-vision cameras and optics `bonder-vision-optics` (not researched; constrained: no)
      - L5 Optical power meters and tunable light sources for alignment feedback `optical-power-meters-tunable-light-sources` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L5 Sub-micron motion stages and piezo/air-bearing positioners `bonder-precision-motion-stages` (not researched; constrained: unknown)
      - L5 UV-cure optical adhesives and laser-weld attach `uv-adhesives-laser-weld-attach` (not researched; constrained: unknown)
  - L2 Free-space optical isolators `optical-isolators` (researched; constrained: yes)
    - L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) `faraday-rotator-garnet` (researched; constrained: yes)
      - L4 Gadolinium, terbium, yttrium and other rare-earth oxides `heavy-rare-earth-oxides-gd-tb-y` (not researched; terminal: Raw material; constrained: yes)
      - L4 High-purity bismuth oxide and iron oxide, gallium oxide, lead-free flux `bismuth-oxide-high-purity` (not researched; terminal: Commodity chemical; constrained: unknown)
      - L4 LPE furnaces and platinum crucibles `platinum-crucibles-lpe-furnaces` (not researched; constrained: unknown)
      - L4 SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers `sggg-substrate-wafers` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
    - L3 LPE crystal growth furnaces, precision polishing, coating and dicing equipment for isolator cores `crystal-growth-polishing-dicing-equipment` (not researched; constrained: unknown)
    - L3 Miniature magnets and polarisers (calcite, glass polarisers) for isolators `isolator-magnets-polarizers` (not researched; constrained: unknown)
  - L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) `vcsels` (researched; constrained: unknown)
    - L3 GaAs laser epiwafers `gaas-laser-epiwafers` (not researched; constrained: unknown)
    - L3 GaAs substrates (6-inch, for VCSELs) `gaas-substrates` (researched; constrained: unknown)
      - L3 High-purity gallium (6N-7N) `high-purity-gallium` (researched)
        - L4 Crude gallium from alumina refinery (Bayer) liquor and zinc residues `bauxite-bayer-liquor-gallium-recovery` (not researched; terminal: By-product raw feedstock; constrained: yes)
        - L4 GaAs/GaN scrap recycling for gallium `gaas-scrap-recycling` (not researched; terminal: Secondary feedstock; constrained: unknown)
        - L4 Gallium purification equipment (electrolysis, vacuum distillation, zone refining) `gallium-purification-equipment` (not researched; constrained: unknown)
      - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched)
        - L4 Boric acid / boron oxide feedstock for B2O3 encapsulant `boron-oxide-feedstock` (not researched; terminal: Mined borate / commodity chemical; constrained: no)
        - L4 Boron precursors (BCl3, BF3) and high-purity ammonia for pBN CVD `boron-halide-ammonia-precursors` (not researched; terminal: Commodity industrial gases; constrained: no)
        - L4 CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure) `pbn-cvd-furnaces` (researched; constrained: unknown)
          - L5 Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers `custom-high-temp-vacuum-furnace-builders` (researched; constrained: unknown)
            - L6 Vacuum pumps and halogen exhaust scrubbers `vacuum-pumps-and-exhaust-scrubbers` (not researched; constrained: unknown)
          - L5 Electronic-grade BCl3 and NH3 precursors `bcl3-boron-halide-nh3-gases` (not researched; terminal: Commodity specialty chemicals; constrained: no)
          - L5 High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD `high-purity-graphite-hot-zones` (researched; constrained: unknown)
            - L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite `cip-presses-graphite-forming` (researched; constrained: unknown)
              - L7 Halogen purification and graphitization furnaces `graphite-purification-furnaces` (researched; constrained: unknown)
                - L8 Halogen purification gas supply and scrubbers `halogen-gas-handling-scrubbers` (not researched; constrained: unknown)
                - L8 High-current power supplies and induction heating systems for graphitization `graphite-furnace-power-supplies` (not researched; constrained: unknown)
              - L7 Large cold isostatic presses (CIP) `graphite-cip-presses` (researched; constrained: unknown)
                - L8 Heavy vessel fabrication and machining shops `pressure-vessel-fabrication` (not researched; constrained: unknown)
                - L8 High-pressure pumps, intensifiers and valves `high-pressure-hydraulic-pumps-valves` (not researched; constrained: unknown)
              - L7 Large high-pressure steel vessel forgings and wire-winding `high-pressure-vessel-forgings` (not researched; constrained: unknown)
              - L8 High-current power supplies and induction heating systems for graphitization `graphite-furnace-power-supplies` (not researched; constrained: unknown) (seen above)
            - L6 Graphite felt insulation and carbon-carbon composites `graphite-felt-cc-composites` (not researched; constrained: unknown)
            - L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) `semiconductor-grade-isostatic-graphite` (researched; constrained: unknown)
              - L7 Fine calcined coke filler and coal-tar/petroleum pitch binder `graphite-calcined-coke-pitch-binder` (researched; constrained: unknown)
                - L8 Decant oil (FCC slurry oil) and coal tar feedstock `decant-oil-coal-tar-feedstock` (not researched; terminal: Refinery and coke-oven byproduct; constrained: unknown)
                - L8 Delayed coking and rotary calcining equipment `delayed-coker-calciner-equipment` (not researched; constrained: unknown)
              - L7 Halogen gases (chlorine/freon) for purification `halogen-purification-gases` (not researched; terminal: Commodity chemical; constrained: no)
              - L7 Halogen purification and graphitization furnaces `graphite-purification-furnaces` (researched; constrained: unknown) (seen above)
              - L7 Large cold isostatic presses (CIP) `graphite-cip-presses` (researched; constrained: unknown) (seen above)
            - L6 Precision CNC machining of graphite susceptor geometry `precision-graphite-machining` (not researched; constrained: unknown)
        - L4 High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD `high-purity-graphite-mandrels` (researched; constrained: unknown)
          - L5 Graphitisation furnaces and cold isostatic presses `graphite-graphitisation-furnaces-cip-presses` (not researched; constrained: unknown)
          - L5 Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification) `isostatic-graphite-blocks-purification` (not researched; constrained: unknown)
          - L5 Premium coke and binder pitch for isostatic graphite `needle-coke-pitch-isographite` (not researched; terminal: Raw material; constrained: unknown)
      - L4 High-purity arsenic (6N-7N) `arsenic-high-purity` (not researched; terminal: no reason given; constrained: unknown)
      - L4 VGF/VB crystal growth furnaces for InP and GaAs `vgf-crystal-growth-furnaces` (researched; constrained: unknown)
        - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched) (seen above)
        - L5 High-purity graphite hot zones, heaters and insulation `hot-zone-graphite-insulation` (researched; constrained: unknown)
          - L6 Graphite felt insulation and carbon-carbon composites `graphite-felt-cc-composites` (not researched; constrained: unknown) (seen above)
          - L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) `semiconductor-grade-isostatic-graphite` (researched; constrained: unknown) (seen above)
          - L6 Precision CNC machining of graphite susceptor geometry `precision-graphite-machining` (not researched; constrained: unknown) (seen above)
          - L7 Fine calcined coke filler and coal-tar/petroleum pitch binder `graphite-calcined-coke-pitch-binder` (researched; constrained: unknown) (seen above)
          - L7 Halogen purification and graphitization furnaces `graphite-purification-furnaces` (researched; constrained: unknown) (seen above)
          - L7 Large cold isostatic presses (CIP) `graphite-cip-presses` (researched; constrained: unknown) (seen above)
        - L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus `inp-polycrystal-synthesis` (researched; constrained: yes)
          - L6 6N-7N high-purity indium metal `high-purity-indium-6n-7n` (researched; constrained: yes)
            - L7 Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal `indium-purification-equipment` (researched; constrained: unknown)
              - L8 Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements `vacuum-furnace-hot-zones` (not researched; constrained: unknown)
          - L6 6N-7N red/yellow phosphorus `high-purity-phosphorus-6n-7n` (researched; constrained: unknown)
            - L7 Vacuum distillation/sublimation and zone-purification equipment with clean inert-gas packaging `phosphorus-purification-sublimation-equipment` (not researched; constrained: unknown)
          - L6 High-pressure InP synthesis furnaces `inp-polycrystal-synthesis-furnaces` (researched; constrained: unknown)
            - L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis `high-pressure-vessels-forgings` (researched; constrained: unknown)
              - L8 Fused-quartz liners and ampoules `fused-quartz-liners-ampoules` (not researched; constrained: unknown)
              - L8 Heavy forging presses, welding and certified-vessel fabrication `vessel-welding-machining` (not researched; constrained: unknown)
              - L8 Pressure-vessel steel plate and forgings `pressure-vessel-steel-plate` (not researched; terminal: General commodity heavy forgings; constrained: no)
            - L7 PBN crucibles and high-purity graphite hot-zone parts `pbn-crucibles-graphite` (researched; constrained: unknown)
          - L6 pBN crucibles and B2O3 encapsulant `pbn-crucibles-b2o3` (researched; constrained: unknown)
        - L5 Pressure vessels, multi-zone power and temperature controls `high-pressure-vessels-controls` (researched; constrained: unknown)
          - L6 Multi-zone SCR heater power controllers, thermocouples and recipe controllers `multi-zone-power-controllers` (not researched; constrained: unknown)
          - L6 Pressure-vessel certification, hydrotest and fabrication services `pressure-vessel-fabrication-welding-testing` (not researched; terminal: Generic fabrication and inspection service; constrained: unknown)
          - L7 High-pressure vessels, forgings and refractory or quartz liners for synthesis `high-pressure-vessels-forgings` (researched; constrained: unknown) (seen above)
    - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown)
      - L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) `mocvd-gas-delivery-mfc` (researched; constrained: unknown)
        - L6 MFC sensors, micro-valves, ceramics and UHP valves/fittings `mfc-sensors-valves-components` (not researched; constrained: unknown)
      - L5 In-situ reflectance, curvature and temperature metrology for MOCVD `mocvd-insitu-metrology` (researched; constrained: unknown)
        - L6 Lasers, photodetectors, spectrometers and precision optics for the sensor heads `optical-sensor-components` (not researched; constrained: no)
      - L5 Pyrolytic boron nitride crucibles and effusion cells for MBE `pbn-crucibles-effusion-cells` (researched; constrained: unknown)
      - L5 Quartzware, showerheads and reactor liners `mocvd-quartzware-showerheads` (researched; constrained: unknown)
        - L6 High-purity quartz sand and synthetic silica for fused quartz `high-purity-quartz-sand-feed` (not researched; terminal: no reason given; constrained: yes)
        - L6 Micro-hole drilling and laser/EDM machines for showerheads `precision-gun-drilling-edm` (not researched; constrained: unknown)
        - L6 Quartz fusion furnaces and glass-working lathes `fused-silica-melting-furnaces` (not researched; constrained: unknown)
      - L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE `sic-coated-graphite-susceptors` (researched; constrained: unknown)
        - L6 CVD SiC coating furnaces and graphite purification/graphitization furnaces `cvd-sic-coating-furnaces` (researched; constrained: unknown)
          - L7 High-purity graphite hot-zone parts and carbon felt insulation for furnaces `furnace-hot-zone-graphite-insulation` (researched; constrained: unknown)
          - L7 Methyltrichlorosilane (MTS) and process gases for CVD SiC `mts-methyltrichlorosilane-precursor` (not researched; terminal: commodity chemical; constrained: no)
          - L7 Vacuum pumps, halogen gas handling and scrubbers `furnace-vacuum-pumps-gas-scrubbing` (researched; constrained: unknown)
            - L8 PFPE pump oils and greases for corrosive service `pfpe-vacuum-pump-lubricants` (not researched; constrained: unknown)
            - L8 Pump assembly and helium-leak test equipment `pump-and-abatement-assembly-test-equipment` (not researched; constrained: no)
        - L6 Calcined petroleum coke and coal-tar pitch binder `petroleum-coke-pitch-feedstock` (not researched; terminal: Commodity raw material; constrained: no)
        - L6 Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite `cip-presses-graphite-forming` (researched; constrained: unknown) (seen above)
        - L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) `semiconductor-grade-isostatic-graphite` (researched; constrained: unknown) (seen above)
        - L6 Methyltrichlorosilane (MTS) or equivalent SiC CVD precursor `methyltrichlorosilane-mts` (not researched; terminal: Commodity organosilicon chemical; constrained: no)
        - L6 Precision CNC machining of graphite susceptor geometry `precision-graphite-machining` (not researched; constrained: unknown) (seen above)
      - L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust `mocvd-vacuum-and-abatement` (researched; constrained: unknown)
        - L6 Burners, plasma sources and ceramic/coated corrosion-resistant parts `abatement-burner-plasma-modules` (not researched; constrained: unknown)
        - L6 Dry-bed adsorbent media for arsine and phosphine (metal-oxide based) `abatement-adsorbent-media` (not researched; constrained: unknown)
        - L6 Electric motors and drives for dry pumps `pump-motors-and-drives` (not researched; constrained: no)
        - L6 Precision cast and machined pump rotors and housings `vacuum-pump-castings-rotors` (not researched; constrained: unknown)
        - L6 Precision rotor grinding and machining centers `precision-rotor-grinding-machines` (not researched; constrained: unknown)
  - L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) `cw-dfb-lasers` (researched; constrained: yes)
    - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (researched)
      - L3 Aluminum nitride powder and sintered AlN substrates `aluminum-nitride-powder-substrates` (not researched; constrained: unknown)
      - L3 Gold-tin (80/20) solder and precious metals for deposition `ausn-solder-preform-gold` (not researched; terminal: Commodity alloy of gold and tin; constrained: unknown)
      - L3 PVD/sputtering and dicing equipment for thin-film metallization `thin-film-sputtering-equipment` (not researched; constrained: unknown)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (researched; constrained: yes)
      - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (researched; constrained: yes)
        - L3 High-purity indium (6N-7N) and InP polycrystalline feedstock `indium-and-inp-polycrystal` (researched)
          - L4 High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling `high-purity-quartz-graphite-crucibles-indium` (researched; constrained: unknown)
            - L5 Arc-fusion crucible moulding furnaces `arc-fusion-crucible-furnaces` (not researched; constrained: unknown)
            - L5 Fused-quartz crucibles for crystal growth `high-purity-quartz-crucibles` (not researched; constrained: unknown)
            - L6 High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified) `semiconductor-grade-isostatic-graphite` (researched; constrained: unknown) (seen above)
          - L4 Indium-bearing zinc concentrate and smelter residues (leach residues, flue dust) `zinc-smelter-indium-residues` (not researched; terminal: By-product of mined zinc ore; cannot be decomposed further.; constrained: yes)
          - L4 Recycled ITO sputtering-target scrap (4N indium feed) `indium-itos-scrap-recycling` (researched; constrained: unknown)
            - L5 Electrolysis and acid-leach refining lines for indium reclaim `indium-electrolytic-refining-equipment` (researched; constrained: unknown)
              - L6 Electrodes and DC rectifiers for electrowinning cells `titanium-graphite-electrodes-rectifiers` (not researched; constrained: no)
              - L6 Hydrochloric and sulfuric acid for leaching `mineral-acids-hcl-h2so4` (not researched; terminal: Commodity chemical; constrained: no)
              - L6 Hydrometallurgy plant engineering contractors `hydromet-plant-engineering-contractors` (not researched; constrained: unknown)
            - L5 ITO target manufacturing and display sputtering fabs (source of scrap) `ito-target-makers-scrap-supply` (researched; constrained: no)
          - L4 Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium `zone-refining-vacuum-distillation-equipment` (researched; constrained: unknown)
            - L5 4N-5N crude indium from zinc smelting residues `indium-4n-crude-feed` (not researched; constrained: yes)
            - L5 High-purity quartz and graphite boats and crucibles `high-purity-quartz-graphite-boats` (not researched; constrained: unknown)
            - L5 High-vacuum furnaces and pumps `vacuum-furnace-pumps` (not researched; terminal: General-purpose industrial equipment.; constrained: no)
        - L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant `pbn-crucibles` (researched) (seen above)
        - L4 High-purity red/yellow phosphorus and 7N arsenic `high-purity-red-phosphorus-arsenic` (researched; constrained: unknown)
          - L5 Crude arsenic metal/arsenic trioxide from smelter by-product `crude-arsenic-trioxide` (not researched; terminal: Smelter by-product commodity; constrained: unknown)
          - L5 Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification `zone-refining-sublimation-equipment` (researched; constrained: unknown)
            - L6 Custom vacuum multi-zone furnaces and zone refiners `vacuum-furnace-builders-purification` (not researched; constrained: unknown)
            - L6 High-purity fused-quartz tubing, ampoules and boats `high-purity-quartz-tubing-ampoules` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
          - L5 Yellow (white) phosphorus feedstock and electric-furnace phosphorus `yellow-phosphorus-crude` (not researched; terminal: Commodity chemical from phosphate rock; purification is the value-add of the node; constrained: unknown)
        - L4 VGF/VB crystal growth furnaces for InP and GaAs `vgf-crystal-growth-furnaces` (researched; constrained: unknown) (seen above)
        - L4 Wire saws, grinders, polishers and cleaning tools for wafering `crystal-growth-wafering-equipment` (not researched; constrained: no)
        - L5 InP polycrystal synthesis systems and 6N-7N indium and red phosphorus `inp-polycrystal-synthesis` (researched; constrained: yes) (seen above)
        - L6 6N-7N high-purity indium metal `high-purity-indium-6n-7n` (researched; constrained: yes) (seen above)
        - L6 High-pressure InP synthesis furnaces `inp-polycrystal-synthesis-furnaces` (researched; constrained: unknown) (seen above)
      - L3 MOCVD-grade phosphine and arsine `hydride-gases` (researched)
        - L4 Toxic-gas cylinders, valves and adsorbent (SDS) packaging `toxic-gas-cylinders-valves` (not researched; constrained: unknown)
        - L4 Yellow phosphorus and high-purity arsenic metal `yellow-phosphorus-arsenic-feedstock` (not researched; terminal: Raw material; constrained: unknown)
        - L5 Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines) `mocvd-gas-delivery-mfc` (researched; constrained: unknown) (seen above)
        - L5 Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust `mocvd-vacuum-and-abatement` (researched; constrained: unknown) (seen above)
      - L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) `mocvd-precursors` (researched)
        - L3 High-purity gallium (6N-7N) `high-purity-gallium` (researched) (seen above)
        - L3 High-purity indium (6N-7N) and InP polycrystalline feedstock `indium-and-inp-polycrystal` (researched) (seen above)
        - L4 Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification `mo-synthesis-alkyl-feedstock` (researched; constrained: unknown)
          - L5 Aluminium metal (high-purity), hydrogen, ethylene/olefins for alkyl synthesis `aluminium-metal-ethylene` (not researched; terminal: Commodity raw material; constrained: no)
          - L5 High-purity distillation, sublimation columns, electropolished cylinders and inert-handling equipment `high-purity-distillation-equipment` (not researched; constrained: unknown)
          - L5 Methyl and ethyl halides (chloride, bromide, iodide) `methyl-ethyl-halides` (not researched; terminal: Bulk commodity organics; constrained: no)
        - L4 Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers `mo-cylinders-valves-purifiers` (researched; constrained: unknown)
          - L5 316L stainless tube, bar and electropolishing `stainless-316l-electropolish` (not researched; constrained: unknown)
          - L5 Orbital welders, electropolishing and helium leak-test equipment `orbital-welding-leak-test` (not researched; constrained: unknown)
          - L5 Purifier absorbent and getter media `purifier-getter-media` (not researched; constrained: unknown)
        - L4 High-purity red/yellow phosphorus and 7N arsenic `high-purity-red-phosphorus-arsenic` (researched; constrained: unknown) (seen above)
        - L4 ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification `trace-impurity-analytics` (researched; constrained: unknown)
          - L5 Certified trace-element and gas calibration standards `certified-calibration-standards` (not researched; constrained: unknown)
          - L5 Mass analyzers, plasma torches, detectors and turbo pumps for ICP-MS `mass-spectrometer-components` (not researched; constrained: no)
          - L5 Tunable diode lasers and cavity ring-down optics `tunable-diode-lasers-cavity-ring-down` (not researched; constrained: unknown)
        - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
      - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
      - L5 In-situ reflectance, curvature and temperature metrology for MOCVD `mocvd-insitu-metrology` (researched; constrained: unknown) (seen above)
      - L5 SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE `sic-coated-graphite-susceptors` (researched; constrained: unknown) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (researched; constrained: yes) (seen above)
    - L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography `grating-lithography` (researched; constrained: unknown)
      - L5 E-beam mask writers / e-beam columns and precision stages `mask-writers` (not researched; constrained: unknown)
      - L5 Phase masks (quartz) and DUV light sources for Talbot lithography `dtl-phase-masks` (not researched; constrained: unknown)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (researched; constrained: unknown)
      - L5 Ceramic and quartz chamber parts `wfe-ceramic-quartz-parts` (not researched; constrained: unknown)
      - L5 Etch process gases (Cl2, BCl3, CH4, H2, Ar) `etch-process-gases-chlorine-bcl3` (not researched; terminal: Commodity specialty gases; constrained: no)
      - L5 RF power generators, matching networks and gas panels `rf-power-gas-delivery` (not researched; constrained: unknown)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (researched; constrained: yes)
      - L5 Burn-in boards, sockets and wafer contactors `burn-in-sockets-boards` (not researched; constrained: unknown)
      - L5 Burn-in systems and handlers (existing) `burn-in-slt-handlers` (not researched; constrained: unknown)
      - L5 Calibrated photodiode arrays and optical power monitors `optical-power-sensors-photodiodes` (not researched; constrained: unknown)
      - L5 Multi-channel precision current sources and source-measure electronics `precision-multichannel-smu-power` (not researched; constrained: unknown)
      - L5 Probe cards and wafer probers `probe-cards-wafer-sort` (not researched; constrained: unknown)
      - L5 Thermal chambers and temperature control `thermal-chambers-burn-in` (not researched; constrained: no)
    - L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving `facet-coating` (researched; constrained: unknown)
      - L5 Bar-handling fixtures and cleaving/scribing equipment `laser-bar-handling-fixtures` (not researched; constrained: yes)
      - L5 Dielectric sputter targets and coating materials (Al2O3, SiO2, Ta2O5, TiO2, Si) `dielectric-coating-materials` (not researched; terminal: Commodity high-purity materials; constrained: no)
      - L5 Ion beam deposition and sputter coating tools for laser facets `ibd-deposition-tools` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
  - L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs `photodetectors` (researched)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (researched; constrained: yes) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (researched; constrained: yes) (seen above)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (researched; constrained: unknown) (seen above)
    - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
    - L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) `siph-wafer-test` (researched; constrained: yes)
      - L5 Fiber array units and alignment stages `fiber-array-units` (not researched; constrained: unknown)
      - L5 MEMS probe pins and substrates `mems-probe-pins-substrates` (not researched; constrained: unknown)
      - L5 Tunable laser and optical measurement instruments `tunable-laser-sources` (not researched; constrained: unknown)
  - L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane `eml-lasers` (researched; constrained: yes)
    - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (researched) (seen above)
    - L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) `inp-epiwafers` (researched; constrained: yes) (seen above)
    - L3 Indium phosphide (InP) substrates, 2- to 6-inch `inp-substrates` (researched; constrained: yes) (seen above)
    - L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography `grating-lithography` (researched; constrained: unknown) (seen above)
    - L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) `inp-etch-tools` (researched; constrained: unknown) (seen above)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (researched; constrained: yes) (seen above)
    - L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving `facet-coating` (researched; constrained: unknown) (seen above)
    - L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) `mocvd-reactors` (researched; constrained: unknown) (seen above)
  - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (researched) (seen above)
  - L2 Micro thermoelectric coolers (TEC) `thermoelectric-coolers` (researched)
    - L3 Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers `bismuth-telluride-ingots` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 Metallised AlN/alumina ceramic plates for TEC `metallized-ceramic-plates-tec` (not researched; constrained: unknown)
    - L3 Wafer dicing saws, pick-and-place and solder assembly for micro-TEC `tec-micro-assembly-equipment` (not researched; constrained: unknown)
  - L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO `micro-optics-lenses` (researched; constrained: unknown)
    - L3 High-resistivity optical-grade silicon wafers (for silicon lenses) `optical-grade-silicon-wafers` (not researched; constrained: unknown)
    - L3 Nanoimprint, lithography and deep etch tools for wafer-level micro-lens arrays `nanoimprint-etch-litho-tools` (not researched; constrained: yes)
    - L3 Optical glass preforms and wafers for molded and WLO lenses `optical-glass-preforms` (not researched; constrained: unknown)
    - L3 Precision glass molding machines, ultra-precision mold tooling `precision-glass-molding-machines` (not researched; constrained: unknown)
  - L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) `optical-dsps` (researched; constrained: yes)
    - L3 224G PAM4 test and characterization equipment (ATE, BERTs, scopes) `high-speed-ate-224g` (not researched; constrained: unknown)
    - L3 EUV lithography and advanced mask sets for 3nm `euv-lithography` (not researched; constrained: yes)
    - L3 Flip-chip BGA packaging and high-speed final test of DSPs `dsp-packaging-test-osat` (not researched; constrained: unknown)
    - L3 High-speed SerDes IP and EDA design tools (224G PAM4) `serdes-ip-eda` (not researched; constrained: unknown)
    - L3 TSMC 3nm-class leading-edge logic wafer fabrication `leading-edge-logic-fab` (not researched; constrained: yes)
  - L2 Silicon photonics PICs and foundry capacity `siph-pics` (researched; constrained: yes)
    - L3 Photomasks and lithography/etch tools for SiPh PICs `siph-fab-tools-photomasks` (not researched; constrained: unknown)
    - L3 Photonics-SOI wafers (200/300mm) `photonics-soi-wafers` (researched; constrained: yes)
      - L4 300 mm prime silicon wafers (donor and handle wafers) `silicon-wafers-300mm` (not researched; constrained: unknown)
      - L4 High-dose hydrogen/helium ion implanters for Smart Cut `ion-implanters-smart-cut` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
      - L4 High-temperature anneal furnaces, CMP/finishing and film-thickness metrology `soi-anneal-polish-metrology` (not researched; constrained: unknown)
      - L4 Wafer bonding and plasma activation tools `wafer-bonding-systems` (not researched; constrained: unknown)
    - L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) `cpo-advanced-packaging` (researched; constrained: yes)
      - L5 ABF / FC-BGA package substrates `abf-substrates` (not researched; constrained: yes)
      - L5 Thermo-compression and hybrid bonders `tc-hybrid-bonders` (not researched; constrained: unknown)
    - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (researched; constrained: yes) (seen above)
    - L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) `siph-wafer-test` (researched; constrained: yes) (seen above)
  - L2 TIAs and laser/modulator drivers `tia-drivers` (researched; constrained: unknown)
    - L3 Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver `advanced-cmos-foundry-analog` (not researched; constrained: unknown)
    - L3 High-frequency wafer probe and test equipment (>50 GHz) `hf-probe-test-equipment` (not researched; constrained: unknown)
    - L3 SiGe BiCMOS wafer foundry (high-speed analog) `sige-bicmos-foundry` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
  - L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane `tfln-modulators` (researched)
    - L3 LN dry-etch, ion-slicing and wafer-bonding tools `tfln-etch-equipment` (not researched; constrained: unknown)
    - L3 Lithium niobate on insulator (LNOI) wafers `lnoi-wafers` (not researched; constrained: unknown; not followed: deepen pass: suggested for the next pass)
    - L3 Optical-grade lithium niobate crystal boules `lithium-niobate-crystal` (not researched; terminal: Crystal growth of a raw material; constrained: unknown)
  - L4 Laser burn-in, reliability and wafer-level burn-in systems `laser-burn-in-test` (researched; constrained: yes) (seen above)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (researched)
    - L5 Cleanroom buildings and trained precision-assembly labor `cleanroom-construction-labor` (not researched; terminal: Labor and construction are not a decomposable product.; constrained: yes)
    - L5 InP edge-emitting and EML lasers `inp-laser-chips-eml` (not researched; constrained: yes)
    - L5 Precision die bonders, active-alignment and optical test/burn-in equipment `optical-assembly-test-equipment` (not researched; constrained: unknown)
    - L5 Silicon photonics PICs and DSPs `inp-silicon-photonics-chips` (not researched; constrained: unknown)
  - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (researched; constrained: unknown) (seen above)
- L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules `cpo-optical-engines` (researched)
  - L2 CPO wafer and package test (probers, ATE, optical alignment) `cpo-test-equipment` (not researched; constrained: unknown)
  - L2 CoWoS-class / COUPE advanced packaging `cowos-advanced-packaging` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (researched; constrained: yes) (seen above)
  - L2 Free-space optical isolators `optical-isolators` (researched; constrained: yes) (seen above)
  - L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) `cw-dfb-lasers` (researched; constrained: yes) (seen above)
  - L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs `photodetectors` (researched) (seen above)
  - L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules `laser-submounts-ceramic-packages` (researched) (seen above)
  - L2 Micro thermoelectric coolers (TEC) `thermoelectric-coolers` (researched) (seen above)
  - L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO `micro-optics-lenses` (researched; constrained: unknown) (seen above)
  - L2 Precision die/fibre alignment and bonding tools `photonic-die-bonders` (not researched; constrained: unknown)
  - L2 Silicon photonics PICs and foundry capacity `siph-pics` (researched; constrained: yes) (seen above)
  - L2 TIAs and laser/modulator drivers `tia-drivers` (researched; constrained: unknown) (seen above)
  - L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane `tfln-modulators` (researched) (seen above)
  - L4 CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs) `cpo-advanced-packaging` (researched; constrained: yes) (seen above)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (researched) (seen above)
  - L4 Precision die bonders and active-alignment / fiber-coupling equipment `die-bonders-active-alignment` (researched; constrained: unknown) (seen above)
  - L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) `siph-wafer-test` (researched; constrained: yes) (seen above)
- L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) `fiber-cabling-connectivity` (researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (researched; constrained: yes) (seen above)
  - L2 Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines `fiber-draw-towers-cable-lines` (not researched; constrained: unknown)
  - L2 Precision-moulded MT/TMT ferrule resin (PPS/glass-filled) and zirconia, plus precision mould tooling `mt-ferrule-resin-molding` (not researched; constrained: yes; not followed: deepen pass: suggested for the next pass)
  - L3 Germanium tetrachloride (GeCl4), fiber-optic grade `germanium-tetrachloride` (researched; constrained: unknown) (seen above)
  - L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) `optical-fiber-preform` (researched; constrained: yes) (seen above)
  - L4 UV-curable acrylate fiber coating resins `fiber-coating-resins` (not researched; terminal: Specialty chemical, minor value share; constrained: unknown) (seen above)
- L1 Optical circuit switches (OCS) `optical-circuit-switches` (researched)
  - L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies `fiber-arrays-fau` (researched; constrained: yes) (seen above)
  - L2 OCS MEMS mirror arrays and 2D fiber collimator arrays `ocs-mems-mirror-arrays` (researched; constrained: yes)
    - L3 Deep reactive ion etch and lithography equipment for MEMS `ebeam-multibeam-deep-silicon-etch-equipment` (not researched; constrained: no)
    - L3 MEMS wafer foundry and silicon deep-etch processing (SOI wafers) `mems-wafer-foundry-for-multibeam` (not researched; constrained: unknown)
  - L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) `optical-module-contract-manufacturing` (researched) (seen above)

## Shortlist: public suppliers worth a full evaluation

| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |
|---|---|---|---|---|---|---|
| AXT Inc | NASDAQ:AXTI | unknown (-) | strong | pbn-crucibles, vgf-crystal-growth-furnaces, inp-polycrystal-synthesis, high-purity-red-phosphorus-arsenic | Included as the demand anchor and as the only SEC-verified pBN crucible seller. 10-Q: its subsidiary makes pBN crucibles used in its own ingot growth and sold on the open market; raw materials revenue rose on refined gallium and pBN crucibles. Raw materials (gallium, pBN, B2O3) were [withheld] of [withheld]  | Market cap; Export permit renewal risk; pBN crucible revenue split and third-party sales; Whether it is already priced as the InP play (known to engine) |
| Veeco Instruments | NASDAQ:VECO | unknown (-) | strong | mocvd-reactors | One of two Western production MOCVD makers shown qualified for InP optical lasers (with Aixtron), plus MBE. 10-Q 2026-11-04 states AI demand via silicon photonics and InP lasers; compound semiconductor was 19% of Q3 revenue, up 268% (company-sourced). Earnings lever: laser-maker orders, which manage | Merger terms and what Axcelis holders get; Where the $250M order statement came from; Market cap |
| Aehr Test Systems | Nasdaq:AEHR | unknown (-) | moderate | laser-burn-in-test | Burn-in is the step where new lasers are run hot for hours to weed out early failures. It sits behind the CW laser capacity crunch. Aehr is effectively the only listed merchant maker of wafer-level burn-in for silicon photonics, and its lead photonics customer has placed repeat orders. The part is a | Photonics share of FY2027 revenue; How many customers beyond the lead SiPh customer and OpenLight; Are laser makers building burn-in in-house instead; Tool lead times and capacity to ship |
| Aixtron SE | Xetra:AIXA | unknown (-) | moderate | mocvd-reactors | Tool of record for InP laser epi (G10-AsP). Backlog EUR549.4M at 2026-09-30 vs EUR257.8M at end-2025 and Q3 orders EUR274.9M (+122%), about 68% optoelectronics (press summaries, hypothesis). Lumentum ordered multiple G10-AsP systems (announced 2026-05-19, value undisclosed). Large relative to its si | Press release was not opened; confirm text; Market cap and how much is already in the price; Share of InP in the backlog |
| FormFactor | Nasdaq:FORM | unknown (-) | moderate | siph-wafer-test | Makes the probers and probe cards that test silicon photonics chips on the wafer before packaging. It acquired Keystone Photonics in Dec 2025 and is working with Advantest on photonics test. CPO revenue is running above plan per the map record. Photonics is a modest share of a broader probe card bus | CPO revenue size; Share of photonics wafer test |
| Himax Technologies | Nasdaq:HIMX | unknown (-) | moderate | cpo-optical-engines, micro-optics-lenses, cpo-advanced-packaging | Himax makes wafer-level optics, tiny lenses made on a wafer like chips. With FOCI it shows a co-packaged optics fibre-coupling connector. CPO is a new line on a display-driver business, so it is a small share today with high upside. The risk is that this is a coupling component, not a CPO engine. | CPO revenue and customer (Nvidia/TSMC link?); Who else makes WLO for CPO; Exclusivity with FOCI |
| IQE plc | LSE AIM:IQE | unknown (-) | moderate | inp-epiwafers, inp-substrates | IQE grows the thin crystal layers on InP wafers that become lasers. It is one of very few merchant InP epi suppliers and has an exclusive InP epi supply deal with Tower, the silicon photonics foundry. Most laser makers do epi in-house, which keeps the merchant market small. Wafer Technology, its sub | Share of IQE revenue that is InP; IQE's balance sheet and restructuring status; Volume under the Tower deal |
| Nippon Chemical Industrial Co., Ltd. (new to the engine) | TSE:4092 | unknown (-) | moderate | high-purity-red-phosphorus-arsenic, mocvd-precursors | Makes 6N red phosphorus, the phosphorus feed for InP polycrystal and phosphine. Announced in Aug 2026 a roughly 60% capacity increase at Fukushima No.2, onstream within FY2027, explicitly for InP optical devices. Press says it and Rasa Industries split the world market, so qualified supply is two or | Get the TDnet release of Aug 2026 (capex amount, tonnes, start date); Red phosphorus share of sales and margin; Rasa Industries (TSE 4022, not verified as listing) as a second name; Any customer agree |
| PVA TePla AG | XETRA:TPE | unknown (2026-11-14) | moderate | vgf-crystal-growth-furnaces, inp-polycrystal-synthesis-furnaces, inp-polycrystal-synthesis, cvd-sic-coating-furnaces | Only merchant furnace builder identified for InP crystal growth (Kronos VGF, special InP version to 40 bar) and first InP synthesis systems. Constraint: the largest substrate makers build furnaces in-house, so a merchant supplier is scarce, and AXT alone guides to 5-6x InP furnace-hours versus end-2 | Size and customers of InP synthesis and VGF orders; share of order book; Read the Kronos product page and annual report (verifier says never opened); Why Q3 revenue slipped and whether InP orders are  |
| Soitec S.A. | Euronext Paris:SOI | unknown (-) | moderate | photonics-soi-wafers | Photonics-SOI wafers are the silicon base that silicon photonics chips are built on, and Soitec is the near-sole source (about 95% per a UBS estimate via press). GlobalFoundries names Soitec its primary 300mm SOI supplier. Soitec says 2027 capacity is already reserved. Photonics SOI was above $100M  | Photonics SOI share of group revenue and margin; Pace of NSIG licensed 300mm photonics volume in 2027; Is the 2027 booking confirmed in Soitec's own release |
| Fujian Castech Crystals | SZSE:002222 | unknown (-) | weak | optical-isolators, faraday-rotator-garnet | Makes crystals and Faraday rotator or isolator cores. Chinese buyers lock in rotators through long-term agreements, and Castech is a domestic-substitution beneficiary. Its share is reported at about 1%, so conviction is low. | Datacom isolator revenue; Real share of the rotator supply |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | weak | mocvd-precursors | Metalorganic precursor maker (TMIn, TMGa, TMAl) and phosphine; reported TMIn nameplate 5 t/yr with about 2 t/yr laser-grade, said to be full with orders booked to 2027 and over 80% domestic share. TMIn is a small dollar market (third-party reports $47-82M, disagreeing 2x) but a purity-gated input to | Annual report MD&A search: 南大光电 三甲基铟 年度报告; TMIn revenue and margin; Feiyuan Gas ownership; Whether any non-Chinese InP epi house qualifies Nata; Market cap |
| Oxide Corporation | TSE Growth:6521 | unknown (-) | weak | faraday-rotator-garnet, optical-isolators | Faraday rotators are crystal films that make light travel one way in optical isolators, which stop reflections from wrecking lasers. Oxide is a small listed maker in a very concentrated field (Granopt, Oxide, Coherent captive, a few Chinese). Rotator prices rose since 2024, and Granopt cut output on | Share of revenue from datacom rotators; Rare-earth (terbium, bismuth) feed exposure; Capacity expansion plan |
| POET Technologies | Nasdaq/TSX-V:POET | unknown (-) | weak | cpo-optical-engines | POET makes an optical interposer, a base plate that lets lasers and photonic chips sit together without hand alignment, aimed at external light sources for CPO. It is a micro-cap with a thesis tied to CPO adoption, and the interposer approach is unusual. Revenue is still tiny, so this is a technolog | Any production purchase orders or qualified customers; Cash runway and dilution; Whether the ELSFP format wins |
| Riber SA | Euronext Growth Paris:RIB | unknown (-) | weak | mocvd-reactors | Production MBE systems for InP and GaAs lasers; MBE was about 77% of 2025 revenue (30.9 of 40.3, calculated from press numbers) and 12 MBE machines were delivered in 2025. A very small company where a few laser-maker orders would change earnings. | Order intake and backlog from the latest results; Any InP optical customer; Market cap and liquidity |
| Samco Inc | TSE Prime:6387 | unknown (-) | weak | inp-etch-tools | Samco makes plasma etch machines that carve laser ridges and gratings in indium phosphide chips. It is a small company whose order backlog reportedly more than doubled on data-center optical devices. Switching etch vendors needs requalification, which protects it. | Primary source for backlog (TDnet/Kessan Tanshin); InP share of etch sales; Customer mix (Chinese laser makers vs Japanese) |
| Toyo Tanso Co., Ltd. (new to the engine) | TSE:5310 | unknown (-) | weak | sic-coated-graphite-susceptors, semiconductor-grade-isostatic-graphite | Confirmed by the verifier as a maker of isostatic graphite and SiC-coated susceptors; FY2025 (Mar 2025) net sales JPY 46.2bn. It is a watch candidate rather than a thesis: the SiC-power demand it serves is reported weak in FY2026 Q1, so spare capacity, not scarcity, is the evidence. Upside only if I | InP share of susceptor sales; Securities report segment data; Market cap with a source |
| UTStarcom Holdings (new to the engine) | Nasdaq:UTSI | unknown (-) | weak | optical-circuit-switches | A micro-cap that says it is developing optical circuit switches, which steer light between racks with mirrors and no electronics. The bigger OCS makers are Lumentum and Coherent, so this is a long shot. | Any customer or sampling; Its switch technology (MEMS, piezo or liquid crystal) |
| Yunnan Germanium Co., Ltd. (new to the engine) | SZSE:002428 | unknown (2026-11-10) | weak | inp-polycrystal-synthesis | Chinese germanium and InP wafer maker (Yunnan Xinyao). A Nov 10 2026 investor record, per CLS news, says existing and under-construction InP wafer capacity is locked by customers through end-2027 and 2027 InP raw material supply is contracted. That is the strongest 'sold out' statement in the batch, | Obtain the Shenzhen investor-relations record itself; InP wafer capacity and share of revenue; Qualification at non-Chinese laser makers |

### Private makers to watch

- Nouryon (HPMO) (Nouryon, Carlyle-owned): Major TMIn and metalorganic precursor maker; no public exposure.
- Dockweiler Chemicals (Private): Metalorganic precursor maker; low confidence.
- Schunk Xycarb Technology (Schunk Group (private, Germany)): SiC-coated graphite susceptors; no shortage evidence.
- Shaanxi Indium Jie (Private, China): Merchant InP polycrystal, about 50 t existing plus 200 t phase 2 targeted for end-2026 (press).
- Indium Corporation (Private, US): High-purity indium processor; relevant to ex-China supply.
- Rasa Industries (Believed listed in Tokyo (TSE 4022, not verified)): Named in press as the other high-purity red phosphorus maker; check listing and evidence.
- Eulitha (private (Switzerland)): Only displacement Talbot lithography vendor for DFB gratings; order backlog fills production to mid-2028, capacity doubling planned Q1 2027.
- Granopt (private): Faraday rotator maker cutting output in 2026 on Chinese rare-earth delays; a key bottleneck in isolators.
- US Conec (private (US)): Effectively single-source TMT multifiber ferrules until 2026; Corning licenses the PRIZM TMT ferrule.
- HyperLight (private (US)): Thin-film lithium niobate modulators for 400G per lane, with UMC/Wavetek as foundry partners.
- Rasa Industries / Chinese 6N phosphorus entrants (Rasa is listed on TSE (ticker unverified); entrants private): Second Japanese 6N red phosphorus source; supply of InP polycrystal depends on it.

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
- Coherent, Lumentum, Broadcom, Marvell, Nvidia, TSMC, Corning: Large caps where this part, while important, is not a single-name lever, or already covered elsewhere in the engine.
- Fabrinet: Large contract manufacturer. Data center is 47.9% of FY2026 revenue, but capacity grows by building plants, not through scarcity pricing.
- Optical Cable Corporation: Small, but it buys fibre rather than making it. The 10-Q read describes cabling and connectivity assembly with no constraint evidence.
- Celestica, Jabil, Sanmina: Large EMS firms with optics a small share. CPO switch design wins at Celestica are not a constrained part.
- PVA TePla, AXT, Veeco, Aixtron, Riber, Toyo Tanso, Nippon Chemical, Nata, Yunnan Germanium: Already on the engine's earlier optical shortlist.
- Graphite and coke names (Koppers, GrafTech, Phillips 66, Tokai Carbon, SGL, Mersen, Entegris): Hot-zone and graphite feed are not shown to be short and the optical share is immaterial.
- Furnace, press and purification equipment builders (CVD Equipment, SECO/WARWICK, ULVAC, Kobe Steel, Nikkiso): No evidence they make the specific InP/pBN equipment, and it is mostly built in-house.
- MaxLinear, MACOM, Semtech, Credo, Montage, MediaTek: DSP market is Broadcom and Marvell. Others are not confirmed 200G optical DSP makers. Credo and MACOM are known to the engine.
- Chinese module makers (Innolight, Eoptolink, Accelink, HGTech, Hisense): Buyers and assemblers of the constrained parts, not makers of them. Large caps.
- Entegris, Ultra Clean, Ichor, MKS, Fujikin, Edwards, Ebara, Agilent, Thermo: Broad semiconductor suppliers with immaterial optical exposure, no shortage evidence.
- Quantum Computing Inc, Aeluma, SkyWater: Early-stage or unverified in optical volume. Photodetector and TFLN output is not datacom scale.
- Mycronic, RoboTechnik/ficonTEC, Santec, ASMPT, K&S: Candidates for die bonders and alignment, but no primary-source evidence this pass. Worth a later pass with a web search for ficonTEC orders.

### Chain findings

- The tightest verified constraint is InP substrates and the capacity behind them: Coherent's 10-Q (2026-11-04) cites an 'industry-wide shortage', and AXT's Q3 revenue is $73.4M vs $28.0M a year earlier. The constraint is substrates, not the equipment that makes them.
- Reactors are the second real queue: Aixtron backlog EUR549.4M with about 12-month lead times, and Veeco guides InP laser deliveries to accelerate in 2027. Most of this evidence is press or management commentary, not filings.
- Furnaces: no filing shows a merchant-furnace bottleneck. Big substrate makers build in-house; PVA TePla is the only merchant name, and its InP evidence is one Edison snippet.
- Inputs: indium (+80% year to date per SMM, unverified, and USGS series differ: $383-408/kg) and China's export controls on InP and indium compounds are the likeliest cause of price pressure. The precursor market is small in dollars ($47-82M TMIn), so it matters through purity and supply security rather than revenue size.
- Not a bottleneck on the evidence found: SiC-coated graphite susceptors and isostatic graphite (SiC-power demand weak at Toyo Tanso and SGL), and pBN crucibles (AXT raw materials only 13% of revenue, no price or allocation evidence).
- Red phosphorus is the most under-covered node: a duopoly per press (Nippon Chemical and Rasa Industries) with a 60% expansion announced by Nippon Chemical, yet no English-language or filing coverage.
- Gaps: web budget was 2 of 3 searches used; SEC searches for trimethylindium and InP sole-source returned no foreign makers, so no new private makers were discovered. Market caps are mostly unknown; only PVA TePla has one (secondary, [withheld] on 2026-11-14).
- Most-constrained parts are the lasers and their inputs (EML, CW DFB, InP substrates and epi, 6N phosphorus), then SiPh foundry and photonics-SOI. These are the parts with reservation, prepayment or equity-style supply deals.
- Not constrained: no shortage or price evidence found for laser submounts and ceramic packages, photodetectors, VCSELs, GaAs substrates, hydride gases, MOCVD quartzware and abatement, ICP-MS analytics, graphite hot zones, or high-pressure vessels. The map's tightness claims for submounts are unconfirmed.
- Fibre itself is the other severe shortage (spot price 2.8-5x 2025, BIF more than 5x, utilization 92%, tight through at least 2028), but the leading beneficiaries are Corning, Chinese integrated makers and Japanese makers, all large.
- DSPs and TIAs are an under-noticed gate: a duopoly (Broadcom, Marvell) on limited TSMC 3nm, with a gap expected to last to at least 2H 2027, and AAOI named DSPs and TIAs as a main delivery challenge.
- Small listed names with a single-vendor position are rare: Aehr (merchant wafer-level photonics burn-in) and Soitec (photonics SOI) stand out. Eulitha (Talbot lithography) is private with its backlog full to mid-2028.
- Surprise: Lumentum agreed to combine with Marvell (Nov 2026) per task data, which merges the main merchant EML/CW laser source with a DSP/SiPh house. Treat Lumentum and Marvell as one supply decision.
- Equipment is demand-pulled, not short: Aehr, Veeco IBD, FormFactor and Samco show orders rising, but no documented tool shortages except die-bond/alignment lead times of 3-4 months.
- The SEC full-text search has poor reach for foreign small caps (Aehr, POET and UTStarcom returned no hits for photonics phrases), so most evidence for candidates here is the task data, not primary reads. Most strengths are therefore moderate or weak; no market caps were sourced.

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
| Coherent | NVIDIA | 2026-03-02 | private placement of common stock | $2 billion | 7,788,161 shares at $256.80 | https://www.sec.gov/Archives/edgar/data/820318/000119312526084366/d42735d8k.htm |
| Unnamed (two key optical suppliers) | NVIDIA | 2026-03 | Reported $2bn commitments each plus long-term supply agreements (March 2026); not InP-substrate specific |  | search summary only, unverified | https://trendforce.com/news/2026/08/06/news-inp-shortage-emerges-as-ai-optical-interconnect-bottleneck/ |
| Upstream optical chip and substrate suppliers | Zhongji Innolight | 2026-08 | Prepayments to lock capacity (1H26 prepayment balance sharply higher) |  | snippet only | https://www.huxiu.com/article/4885116.html |

## Dropped by verifiers (92)

- Aeluma (cw-dfb-lasers): An R&D aspiration, not a CW-DFB product today. The 10-K figure of $276.2M as of Dec 31, 2025 is non-affiliate market value (public float), not market cap.
- Aeluma (photodetectors): Aeluma is development-stage, with revenue mainly from government contracts. It does not commercially supply data-center photodetectors today, an R&D aspiration under the task rules. Revisit if it anno
- Coherent (ocs-mems-mirror-arrays): Coherent's OCS uses liquid-crystal switching, not MEMS mirror arrays, so it does not make this node's product. Re-file it as a substitute under the optical-circuit-switches node. The 10-K frames OCS a
- Alcoa Corp (Wagerup gallium JV) (high-purity-gallium): Alcoa does not make gallium today, so it should be reclassified as prospective supply rather than a current maker. The 'up to 100 t/yr' figure comes from the Ramaco TRS, not from Alcoa. That TRS descr
- Korea Zinc (Crucible project, Tennessee) (high-purity-gallium): This is an announced project and not producing, so it is not a current maker. Keep it only as prospective supply. There is no Korea Zinc primary source and no confirmed project status, FID or start da
- Metlen Energy & Metals (high-purity-gallium): Planned recovery only (title/snippet); not producing gallium today.
- Teck Resources Ltd (Trail Operations / Red Dog) (germanium-tetrachloride): Germanium source (zinc residue) only; no chloride product shown; upstream supplier not a GeCl4 maker.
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
- Hakuto Co., Ltd. (custom-high-temp-vacuum-furnace-builders): Trading company; no primary source found; a distributor is not a maker.
- NOVONIX (own proprietary continuous induction furnace; not a seller) (graphite-purification-furnaces): Uses its own furnace in-house to make anode material; the 20-F does not say it sells furnaces. It is a user, not a furnace maker.
- Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden (captive) (graphite-calcined-coke-pitch-binder): Bundled entry that is not one company; these are graphite makers and buyers, not coke or pitch merchants. Split before use.
- Toyo Tanso (in-house) (graphite-purification-furnaces): By its own listing, in-house furnaces not sold to others; so not a furnace maker for the market. Source was a Japanese news snippet only.
- Dowa Holdings (Dowa Electronics Materials) (indium-purification-equipment): Captive use apparatus per patent snippet; not a seller of purification equipment.
- Largan Precision (大立光) (fiber-arrays-fau): Pilot line and samples only per the maker list itself: an R&D aspiration, not a current maker. Re-add when volume shipments are shown.
- Taisol/Titanium (鈦昇 Tai Sheng, laser processing) (fiber-arrays-fau): Equipment supplier, not a FAU maker, and no listing given. Belongs to an equipment node, not here.
- Quantum Computing Inc (TFLN foundry, adjacent) (siph-pics): TFLN foundry; 3D stacking with silicon photonics is a 2027-2029 plan (management_projection). Not a current SiPh PIC maker for datacom.
- Source Photonics (索尔思光电) (eml-lasers): No listing, module maker, no EML evidence; not a public maker.
- Fabrinet (NYSE:FN) (fiber-arrays-fau): Its own filing lists ferrules, substrates and capillaries, i.e. glass components, not fiber array units. Contract manufacturer, not a FAU maker.
- Shenzhen SDG Information (optical-fiber-preform): Preform maker status unknown, small; no evidence; drop until a source shows preform output.
- POET Technologies (inp-epiwafers): Its own filing says it depends on outside epi suppliers: it is a buyer, not a maker.
- Vital Materials (Guangdong Vital Advanced Materials / Xianda) (inp-substrates): No evidence that it makes InP substrates and an uncertain ticker.
- Preformed Line Products (fiber-cabling-connectivity): Adjacent hardware, not this part.
- Precision Optics Corp (micro-optics-lenses): Not a datacom micro-optics maker.
- In-house burn-in at laser makers (Lumentum, Coherent, Broadcom, IPG) (laser-burn-in-test): Captive use, not a merchant maker of burn-in test equipment.
- Fabrinet (pluggable-transceivers): Contract assembler; record as manufacturing service, not module maker. Listing NYSE:FN correct (Cayman-incorporated).
- POET Technologies (pluggable-transceivers): Supplier of optical engines, not a module maker.
- Cambridge Technology (剑桥科技) (optical-isolators): Transceiver maker and buyer of rotators; only evidence is a news item (hypothesis). Not an isolator maker.
- Alcoa Corporation (high-purity-gallium): Wagerup gallium is a planned project (USGS snippet, not opened); not current production. Revisit when commissioned.
- Taiwan Semiconductor KYEC (King Yuan Electronics) (cpo-advanced-packaging): Test service, not packaging; title-only evidence. Not a CPO packaging maker.
- Source Photonics (photodetectors): Private, not a public maker; captive PIC.
- AXT Inc (raw-material subsidiaries) (germanium-tetrachloride): Not GeCl4; germanium/GeO2 only. Could be kept for upstream germanium node.
- Westlake Corp (mo-synthesis-alkyl-feedstock): Ethyl chloride is a bulk commodity chlorinated derivative, not an organometallic alkyl feedstock for electronics grade MO sources. Different product and grade.
- Lam Research / Applied Materials / Tokyo Electron / Hitachi High-Tech (inp-etch-tools): Bundled entry, admittedly not primary InP etch vendors; no evidence. Hitachi High-Tech listing given as parent TSE:6501 should be labelled as parent.
- Ichor Holdings (mo-cylinders-valves-purifiers): Entry itself says integrator of gas panels, not a valve, cylinder or purifier maker; no source.
- Benchmark Electronics (optical-module-contract-manufacturing): SEC search returned no optical-module or silicon-photonics statement. Cited evidence has no usable quote. Not shown to make this part.
- Revvity (PerkinElmer analytical business) (trace-impurity-analytics): The proposer's own note says PerkinElmer's analytical instruments business (ICP-MS, ICP-OES, GC) was sold in 2023. Revvity is now life-sciences and diagnostics, so it is not a maker.
- Spectris plc (Servomex) (trace-impurity-analytics): Spectris was the subject of a 2025 takeover (KKR, per my knowledge, hypothesis), so the LSE listing is likely gone. Servomex analyzers exist, but the listing cannot be confirmed. Re-add only under whi
- Astrotech Corp (trace-impurity-analytics): The proposer itself notes portable environmental GC, not semiconductor-grade impurity analytics. Wrong grade.
- ALD Vacuum Technologies (owned by AMG Critical Materials) (zone-refining-vacuum-distillation-equipment): The source is a rare-earth processing brochure. No indium or zone-refining equipment is shown, so it is a different product.
- PVA TePla AG (zone-refining-vacuum-distillation-equipment): Ticker TL0 is wrong; PVA TePla trades as TPE. For this node, the proposer found no evidence of indium zone refiners, and the cited ALD PDF is about a different company.
- AXT Inc (Beijing Tongmei Xtal) - in-house (high-pressure-vessels-controls): Captive furnaces for own use are not sold, so AXT is a buyer or user of this part, not a maker. The 10-Q text does not mention furnace building, so 'verified' is too generous.
- Sumitomo Electric Industries - in-house (high-pressure-vessels-controls): Captive use, no source. Not a merchant maker.
- Graphite India Limited (high-purity-graphite-hot-zones): Mainly graphite electrodes for steel; the specialty-graphite expansion is only an aggregator mention. Different grade.
- Metso (Outotec) (indium-electrolytic-refining-equipment): Generic hydrometallurgy and electrowinning supplier. No indium refining line found. Do not list as a maker of this part.
- Mitsui Mining & Smelting (indium-electrolytic-refining-equipment): Drop for the equipment node: it is an indium refiner and recycler that runs its own plant, not an equipment maker. Keep it under the ITO target and scrap node as a flagged maker or user.
- Sumitomo Metal Mining (indium-electrolytic-refining-equipment): Drop for the equipment node: it is a refiner, not an equipment supplier.
- Andritz (indium-electrolytic-refining-equipment): Generic metals plant supplier. No indium-specific product found.
- Vital Materials (Guangdong Vital / Xianda) (ito-target-makers-scrap-supply): Ticker mapping rejected as unverified and probably wrong. Keep as private until an exchange filing proves otherwise.
- Lintec (mocvd-gas-delivery-mfc): Wrong company for the ticker. Drop.
- Veeco Instruments (mocvd-insitu-metrology): Its 10-Q (2026-11-04) confirms Veeco sells MOCVD tools but shows no in-situ metrology product. The evidence is a third-party LayTec sensor on Veeco tools.
- Veeco Instruments (in-house flowflange/parts) (mocvd-quartzware-showerheads): The evidence is a CVD Equipment page, which is a competitor and says nothing about Veeco parts. Captive parts are not a separate maker line.
- AXT Inc (in-house, via Beijing BoYu Semiconductor Vessel Craftwork and raw-material subsidiaries) (zone-refining-sublimation-equipment): By the entry's own text AXT is a user of purification ware, not a seller of sublimation or zone-refining equipment.
- Ferrotec Holdings (Ferrotec Quartz) (zone-refining-sublimation-equipment): Quartz ware supplier only; no link to zone-refining or sublimation equipment; evidence URL is sec.gov homepage.
- PVA TePla AG (zone-refining-sublimation-equipment): Entry admits it is not shown to make sublimation or zone-refining systems; evidence URL is sec.gov homepage.
- Toyo Tanso, Tokai Carbon, SGL Carbon, Mersen, Ibiden, Fangda Carbon (in-house furnace builders) (cip-presses-graphite-forming): Captive users of furnaces, not merchant makers of CIP presses or graphitization furnaces; bundled six companies with no per-company evidence.
- AXT Inc (raw-material subsidiaries, captive) (high-purity-phosphorus-6n-7n): 10-K says AXT depends on suppliers for phosphorus: it is a buyer, not a phosphorus maker.
- Denka Co., Ltd. (pbn-crucibles-b2o3): Hexagonal BN powder is a different grade from pyrolytic BN crucibles; no pBN or B2O3 evidence.
- AXT Inc (Tongmei subsidiaries) (high-pressure-vessels-forgings): AXT makes pBN crucibles (belongs to the pBN node) and buys synthesis equipment. It is a buyer, not a maker of high-pressure vessels or forgings. Drop from this node.
- Japan Steel Works (high-pressure-vessels-forgings): No evidence of InP or compound-semiconductor pressure vessels; the cited SEC URL is an AXT filing that does not mention JSW. Drop for this node.
- Ferrotec Holdings (Ferrotec Quartz) (high-pressure-vessels-forgings): Makes quartz parts, not pressure vessels or forgings; no evidence. Drop for this node.
- Lightwave Logic (tfln-modulators): The 10-K only describes TFLN as a competing technology. Lightwave Logic makes electro-optic polymers, not TFLN. Drop from this node.
- Mitsubishi Chemical Group (pbn-crucibles-graphite): Evidence is a historic recollection; no pBN today. Drop until a primary source shows current supply.
- Dongfang Tanso (Dongfang Carbon) (pbn-crucibles-graphite): unverified
- Hanbell Precise Machinery (furnace-vacuum-pumps-gas-scrubbing): Screw compressors and refrigeration; no evidence of halogen-service vacuum pumps. Drop.
- Ricoh (vcsels): Its VCSELs are for printers and sensing, which is a different grade/application from datacom links. No datacom evidence. Drop from the datacom VCSEL list.
- SemiLEDs (vcsels): The source says 'Sensor components incorporating LED or VCSEL', so it is a sensor-component line, not datacom VCSELs. It is a micro-cap LED maker. Drop.
- Emcore and Coherent (consumers only) (hydride-gases): They are buyers of the gases, not makers. Drop them from the maker list, and verify whether Emcore is still listed given its 2025 asset sales.
- Montage Technology (澜起科技) (optical-dsps): The Marvell 10-K only lists Montage in a competitor-name list (quote re-read: 'MACOM..., MediaTek, Microchip, Montage Technology, Nvidia, NXP...'). That list covers all Marvell products, so it does no
- Nichia Corporation (high-purity-gallium): Spot check 2026-12-11: Nichia is an LED, laser and phosphor maker that buys high-purity gallium. I know of no public evidence that it refines 6N-7N gallium for sale, and the claim is marked as an unve
- Coherent Corp. (faraday-rotator-garnet): Isolators are confirmed, but in-house Faraday-rotator garnet growth is not stated in filings. The 'monopoly with Granopt' and 'stopped external sales in 2025' claims come from an eastmoney snippet. Gr
- AXT Inc. raw-material subsidiaries (indium-and-inp-polycrystal): Confirmation 2026-12-11: makes High-purity gallium (6N-7N), pBN crucibles, quartz, not this part; listed under high-purity-gallium instead.
- Applied Optoelectronics (in-house) (inp-epiwafers): Map record only; check AAOI 10-K for in-house epitaxy. Confirmation 2026-12-11: makes Finished InP/GaAs lasers and transceivers using in-house epitaxy, not this part; listed under inp-laser-chips-eml 
- Broadcom (inp-epiwafers): Confirmation 2026-12-11: makes InP lasers (EML/CW) and optical components, not this part; listed under eml-lasers instead.
- Cohu (laser-burn-in-test): Verified only for generic IC test and burn-in, not laser diodes. Confirmation 2026-12-11: makes Packaged-IC test handlers, ATE and burn-in/thermal test equipment, not this part; listed under burn-in-s
- UTStarcom Holdings Corp. (optical-circuit-switches): Filing says it is focusing on development of OCS, so it is an R&D aspiration, not a shipping product. The filing was quoted but form type and listing not separately checked. Confirmation 2026-12-11: T

