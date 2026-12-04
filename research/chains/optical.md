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
      - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 6 makers)
      - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 4 makers)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 13 makers)
    - **L2 Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules** `laser-submounts-ceramic-packages` (medium, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 5 makers)
      - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 7 makers)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 3 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 6 makers) (seen above)
        - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 4 makers) (seen above)
      - **L3 MOCVD-grade phosphine and arsine** `hydride-gases` (low, 0 makers)
      - **L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)** `mocvd-precursors` (medium, 9 makers)
        - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (medium, 8 makers) (seen above)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 3 makers) (seen above)
      - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 4 makers)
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
| Teck Resources Ltd (Trail Operations) | NYSE / TSX:TECK / TECK.B | unknown (-) | indium-and-inp-polycrystal | keep_flagged | Primary refined indium, a by-product of zinc refining at Trail BC, sold into the US. Purity is not stated; not shown to  | https://www.sec.gov/Archives/edgar/data/886986/000088698626000004/teck-20251231xexx993mda.htm |
| GlobalWafers | TPEx:6488.TWO | unknown (-) | photonics-soi-wafers | keep_flagged | Silicon wafers (SOI capability). Photonics-SOI qualification unverified. | https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm |
| Coherent Corp. | NYSE:COHR | unknown (-) | faraday-rotator-garnet | keep_flagged | Magneto-optic garnet rotators and isolators, mostly for its own transceivers and isolators | https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm |
| Fujian Castech Crystals (福晶科技) | SZSE:002222.SZ | unknown (-) | faraday-rotator-garnet | keep_flagged | Faraday rotators (about 1% of revenue) | https://finance.eastmoney.com/a/202603273687008773.html |
| Hengtong Optic-Electric | SSE:600487.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Zhongtian Technology (ZTT) | SSE:600522.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| FiberHome Telecommunication Technologies | SSE:600498.SS | unknown (-) | optical-fiber-preform | keep_flagged | Fiber preform, optical fiber and cable | https://finance.eastmoney.com/a/202606233778478541.html |
| Shin-Etsu Chemical | TSE:4063.T | unknown (-) | optical-fiber-preform | keep_flagged | Synthetic quartz and preform materials for optical fiber (merchant preform role not verified in this pass) | https://www.marketresearch.com/APO-Research-Inc-v4273/Global-Quartz-Glass-Fiber-Optics-43614937 |
| Advanced Micro-Fabrication Equipment (AMEC) | SSE STAR:688012.SS | unknown (-) | mocvd-reactors | keep_flagged | MOCVD reactors, mainly for GaN/GaAs/LED; not yet volume-qualified for InP laser epi | https://hao.cnyes.com/post/256393 |
| Riber | Euronext Growth Paris:RIB.PA | unknown (-) | mocvd-reactors | keep_flagged | MBE production systems (MBE 6000) used for InP photonic chips, a substitute for MOCVD in some structures | https://semiconductor-today.com/news_items/2025/dec/riber-291225.shtml |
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
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346 | unknown (-) | mocvd-precursors | keep_flagged | MO sources (TMIn, TMGa, TEGa, TMAl), plus electronic specialty gases and photoresists | https://caifuhao.eastmoney.com/news/20260623230148911234920 |
| JX Advanced Metals | TSE:5016 | unknown (-) | mocvd-precursors | keep_flagged | Trimethylindium and triethylindium, plus InP substrates and indium | https://xenospectrum.com/en/inp-shortage-ai-optical-supply/ |
| Merck KGaA / EMD Electronics | XETRA:MRK | unknown (-) | mocvd-precursors | keep_flagged | Metalorganic precursors (TMGa, TEGa) for MOCVD, named as a principal western precursor producer | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
| Air Liquide | Euronext Paris:AI | unknown (-) | mocvd-precursors | keep_flagged | Gallium precursors (TMGa/TEGa), per the Ramaco TRS | https://www.sec.gov/Archives/edgar/data/1687187/000110465926086668/metc-20251231xex96d5.htm |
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
- Qualified makers: Only 2 makers are confirmed in this pass: Indium Corporation (6N/6N5 indium) and AXT's raw-material subsidiaries (InP starting material). Sumitomo and JX likely synthesize InP polycrystal in-house, but this is unverified. Many zinc refiners recover indium (Korea Zinc, Dowa, Umicore, Nyrstar, Yunnan Tin, Zhuzhou Smelter, Teck). 5N Plus, Vital/PPM and Zhuzhou Keneng are plausible 6N-7N purifiers. Feinan Resources and Shaanxi Yinjie are listed in the task but no source was retrieved for either, so all of these stay unverified.
- Concentration: Raw indium: China makes about 70% of world output as a by-product of zinc, and customs scrutiny tightened in June 2026. 6N indium rose from about $388/kg (Dec 2025) to about $600/kg (Feb 2026). InP polycrystal is mostly captive at substrate makers.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Indium Corporation | US | private | unknown | not_checked | leading Western refiner |  |
| AXT Inc. raw-material subsidiaries | China | subsidiary | unknown | not_checked | captive / merchant |  |
| Teck Resources Ltd (Trail Operations) | Canada | NYSE / TSX:TECK / TECK.B | unknown | keep_flagged | One of the few non-Chinese primary indium producers. Corporate status after the  |  |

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

- Content per parent: Unknown grams per epi run
- Constraint: Few qualified electronic-grade makers, and requalification is slow for laser epi. Indium cost passes through: JX raised TMIn/TEIn prices in June 2026. Nata's high-purity TMIn capacity is reportedly ~2 t/yr out of 5 t total.
- Substitution: Low once qualified.
- Qualified makers: I estimate 4-6 electronic-grade trimethylindium (TMIn) makers qualified for InP laser epi: Nouryon, Merck/EMD (ex-SAFC Hitech), Jiangsu Nata, JX Advanced Metals, Sumitomo Chemical, plus possible Chinese second-tier makers (e.g., Anhui Argosun, unverified). For TMGa/TEGa/TMAl, Ramaco names Merck/EMD, Entegris and Air Liquide as the principal western suppliers to US fabs; Tosoh Finechem, Lake Materials, Albemarle and Dockweiler are also possible (unverified). Concentration is high. Nata's TMIn capacity is about 5 t/yr, of which about 2 t/yr is high-purity grade. JX raised TMIn/TEIn prices in June 2026. Requalification for laser epi is slow.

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
- Qualified makers: I estimate 4-6 high-purity CVD pBN makers: Shin-Etsu (MicroSi), Momentive Technologies, AXT/BoYu, Denka, and Chinese makers such as CG Material and Innovacera (these two may be fabricators or resellers). For VGF InP crucibles, supply probably rests on 3-4 (Shin-Etsu, Momentive, BoYu; my estimate, no share data). B2O3 encapsulant comes from AXT subsidiaries and specialty chemical suppliers. Concentration is high. AXT's open-market pBN sales are growing, and its supply comes from China.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc (Beijing BoYu Semiconductor Vessel Craftwork Technology, consolidated) | US (production in China) | Nasdaq:AXTI | unknown | not_checked | Captive plus open market. Sales of pBN crucibles are rising on 'stronger market  |  |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | Japan/US | TSE:4063 | unknown | keep_flagged | Large-cap leader |  |
| CG Material | China | private | unknown | not_checked | Niche; may be a fabricator or reseller rather than a CVD producer |  |
| Xiamen Innovacera | China | private | unknown | not_checked | Niche |  |
| Momentive Technologies | US | private | unknown | not_checked | Historically a leader (ex-GE Advanced Ceramics) |  |
| Denka | Japan | TSE:4061 | unknown | keep_flagged | unknown |  |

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
- Qualified makers: 2 qualified volume vendors for As/P (InP/GaAs) MOCVD in optical communications: Aixtron about 70% and Veeco about 20% of InP MOCVD per Chinese trade press. AMEC and NAURA focus on GaAs/LED MOCVD and are not yet qualified for InP laser epi at volume; Chinese-built tools are at lab stage (Jiufengshan Lab 6-inch InP PIN/FP epi, 2025). Taiyo Nippon Sanso not verified in this pass. MBE substitutes: Riber, plus Veeco's own MBE.
- Concentration: Very high (duopoly). Aixtron tool lead time is about 14 months per Chinese press. US and Wassenaar dual-use controls require licences for compound-semi MOCVD exports to China, with a presumption of denial. The Veeco-Axcelis merger now targets close by end of Q1 2027, pending China SAMR approval and an HSR refiling.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Aixtron | Germany | Xetra:AIXA.DE | unknown | keep | leader, about 70% of InP MOCVD for optical communications (Chinese trade press) | purchase_order Lumentum 2026-05-19 multiple G10-AsP systems (value undisclosed); purchase_order Nokia 2026-11-24 repeat G10-AsP orders (undisclosed) |
| Veeco Instruments | US | Nasdaq:VECO | unknown | keep | challenger, about 20% of InP MOCVD (Chinese trade press) | purchase_order unnamed global optical laser maker 2026-03-02 multiple Lumina MOCVD and Spector IBD systems; purchase_order InP laser makers (unnamed) 2026-05 >$ |
| Advanced Micro-Fabrication Equipment (AMEC) | China | SSE STAR:688012.SS | unknown | keep_flagged | challenger (domestic), focused on GaAs |  |
| Riber | France | Euronext Growth Paris:RIB.PA | unknown | keep_flagged | niche (MBE alternative) | purchase_order unnamed European photonics maker (targets optical connectivity for AI data centers) 2025-12-29 two MBE 6000 production systems with services; pur |

### L4 Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS) (`optical-module-contract-manufacturing`)

- Content per parent: 1 assembly flow per module (count of outsourced modules unknown)
- Constraint: Module assembly scales in months, but cleanroom buildings and trained precision-assembly labor take longer. Fabrinet's filings list capacity expansion (a new building at its Chonburi campus, contracted Feb 2025) as a risk factor. Concentration is high for Western OEMs (Fabrinet; Jabil is named for CPO and silicon photonics). Not a binding constraint compared with InP lasers.
- Substitution: In-house module lines at Coherent, AAOI, Innolight and Eoptolink

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| Fabrinet | Cayman Islands (operations in Thailand) | NYSE:FN | unknown | keep |  |  |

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
- Qualified makers: Merchant vendors of high-pressure VGF/VB furnaces for InP/GaAs are 2-3: PVA TePla (Kronos) and Kobelco, plus possibly Cyberstar (France) and unnamed Chinese domestic builders. Most InP and GaAs capacity runs on captive furnaces at AXT/Tongmei, Sumitomo Electric, JX, Coherent and Freiberger. A Chinese project plans 300 InP growers for 250k wafers/yr. Concentration of merchant supply is very high.

| Company | Country | Listing | Market cap | Verdict | Position | Agreements |
|---|---|---|---|---|---|---|
| AXT Inc / Beijing Tongmei Xtal (in-house) | US (production in China) | Nasdaq:AXTI | [withheld] | not_checked | Captive |  |
| PVA TePla | Germany | XETRA:TPE | unknown | keep_flagged | Leading merchant VGF vendor; supplied the first commercial production VGF for In |  |
| Kobe Steel (Kobelco) | Japan | TSE:5406 | unknown | keep_flagged | Niche merchant vendor |  |
| Sumitomo Electric Industries (in-house) | Japan | TSE:5802 | unknown | keep_flagged | Captive |  |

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

## Dropped by verifiers (9)

- Aeluma (cw-dfb-lasers): An R&D aspiration, not a CW-DFB product today. The 10-K figure of $276.2M as of Dec 31, 2025 is non-affiliate market value (public float), not market cap.
- Aeluma (photodetectors): Aeluma is development-stage, with revenue mainly from government contracts. It does not commercially supply data-center photodetectors today, an R&D aspiration under the task rules. Revisit if it anno
- Coherent (ocs-mems-mirror-arrays): Coherent's OCS uses liquid-crystal switching, not MEMS mirror arrays, so it does not make this node's product. Re-file it as a substitute under the optical-circuit-switches node. The 10-K frames OCS a
- Alcoa Corp (Wagerup gallium JV) (high-purity-gallium): Alcoa does not make gallium today, so it should be reclassified as prospective supply rather than a current maker. The 'up to 100 t/yr' figure comes from the Ramaco TRS, not from Alcoa. That TRS descr
- Korea Zinc (Crucible project, Tennessee) (high-purity-gallium): This is an announced project and not producing, so it is not a current maker. Keep it only as prospective supply. There is no Korea Zinc primary source and no confirmed project status, FID or start da
- METLEN Energy & Metals (high-purity-gallium): This is a target or plan, not production, so treat it as prospective supply only. The Kitco item is a task-seed summary that was not re-checked. There is no METLEN primary source.
- Teck Resources (Trail Operations) (germanium-tetrachloride): Teck is an upstream germanium producer, not a GeCl4 maker. Reassign it to an upstream germanium node. The merger is pending; it is a large cap. Source for merger status: https://www.sec.gov/Archives/e
- AXT Inc (China raw-material subsidiaries) (germanium-tetrachloride): AXT makes Ge and GeO2, used mainly for its own Ge substrates. It does not make fiber-grade GeCl4, so it is the wrong node.
- Coherent Corp (in-house) (vgf-crystal-growth-furnaces): The finder's evidence is the FY2024 10-K, which is outdated. The current 10-K says Coherent buys InP substrates from third parties, consistent with its June 2026 AXT prepayment deal. Coherent is not a

