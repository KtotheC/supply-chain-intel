# Optical interconnect: transceivers, lasers, indium phosphide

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

- **L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants)** `pluggable-transceivers` (medium, 0 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 0 makers)
    - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 0 makers)
      - **L3 Germanium tetrachloride (GeCl4), fiber-optic grade** `germanium-tetrachloride` (medium, 0 makers)
    - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 0 makers)
  - **L2 Free-space optical isolators** `optical-isolators` (medium, 0 makers)
    - **L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)** `faraday-rotator-garnet` (high, 0 makers)
  - **L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs)** `vcsels` (low, 0 makers)
    - **L3 GaAs substrates (6-inch, for VCSELs)** `gaas-substrates` (low, 0 makers)
      - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (medium, 0 makers)
      - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 0 makers)
      - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 0 makers)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 0 makers)
      - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 0 makers)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 0 makers)
        - **L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant** `pbn-crucibles` (medium, 0 makers) (seen above)
        - **L4 VGF/VB crystal growth furnaces for InP and GaAs** `vgf-crystal-growth-furnaces` (medium, 0 makers) (seen above)
      - **L3 MOCVD-grade phosphine and arsine** `hydride-gases` (low, 0 makers)
      - **L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)** `mocvd-precursors` (medium, 0 makers)
        - **L3 High-purity gallium (6N-7N)** `high-purity-gallium` (medium, 0 makers) (seen above)
        - **L3 High-purity indium (6N-7N) and InP polycrystalline feedstock** `indium-and-inp-polycrystal` (high, 0 makers) (seen above)
      - **L4 MOCVD reactors for InP/GaAs photonics (As/P-capable)** `mocvd-reactors` (high, 0 makers)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 0 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 0 makers)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 0 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 0 makers)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 0 makers)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 0 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 0 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 0 makers) (seen above)
  - **L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane** `eml-lasers` (high, 0 makers)
    - **L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)** `inp-epiwafers` (high, 0 makers) (seen above)
    - **L3 Indium phosphide (InP) substrates, 2- to 6-inch** `inp-substrates` (high, 0 makers) (seen above)
    - **L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography** `grating-lithography` (high, 0 makers) (seen above)
    - **L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)** `inp-etch-tools` (medium, 0 makers) (seen above)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 0 makers) (seen above)
    - **L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving** `facet-coating` (medium, 0 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 0 makers)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 0 makers)
  - **L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T)** `optical-dsps` (high, 0 makers)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 0 makers)
    - **L3 Photonics-SOI wafers (200/300mm)** `photonics-soi-wafers` (high, 0 makers)
    - **L4 Laser burn-in, reliability and wafer-level burn-in systems** `laser-burn-in-test` (high, 0 makers) (seen above)
    - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 0 makers)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (low, 0 makers)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (low, 0 makers)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 0 makers) (seen above)
- **L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules** `cpo-optical-engines` (high, 0 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 0 makers) (seen above)
  - **L2 Free-space optical isolators** `optical-isolators` (medium, 0 makers) (seen above)
  - **L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)** `cw-dfb-lasers` (high, 0 makers) (seen above)
  - **L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs** `photodetectors` (medium, 0 makers) (seen above)
  - **L2 Micro thermoelectric coolers (TEC)** `thermoelectric-coolers` (medium, 0 makers) (seen above)
  - **L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO** `micro-optics-lenses` (medium, 0 makers) (seen above)
  - **L2 Silicon photonics PICs and foundry capacity** `siph-pics` (high, 0 makers) (seen above)
  - **L2 TIAs and laser/modulator drivers** `tia-drivers` (low, 0 makers) (seen above)
  - **L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane** `tfln-modulators` (low, 0 makers) (seen above)
  - **L4 Precision die bonders and active-alignment / fiber-coupling equipment** `die-bonders-active-alignment` (high, 0 makers) (seen above)
  - **L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)** `siph-wafer-test` (medium, 0 makers) (seen above)
- **L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)** `fiber-cabling-connectivity` (medium, 0 makers)
  - **L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies** `fiber-arrays-fau` (high, 0 makers) (seen above)
  - **L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode)** `optical-fiber-preform` (high, 0 makers) (seen above)
- **L1 Optical circuit switches (OCS)** `optical-circuit-switches` (high, 0 makers)
  - **L2 OCS MEMS mirror arrays and 2D fiber collimator arrays** `ocs-mems-mirror-arrays` (medium, 0 makers)

## Public small and unknown-cap makers (under [withheld])

| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |
|---|---|---|---|---|---|---|

## Makers by node

### L1 Co-packaged / near-packaged optics engines and external laser source (ELS) modules (`cpo-optical-engines`)

- Content per parent: Quantum-X switch: 144 ports at 800G (115 Tb/s). Spectrum-X SN6810: 128 ports and SN6800: 512 ports at 800G. Many optical engines and FAUs per switch (exact count unknown). A CPO module may need more than 100 active-alignment steps.
- Constraint: Optical engine yield, SiPh supply and CoWoS-class advanced packaging, which competes with AI accelerators (TrendForce). Equipment and qualified component lead times are 3-4 months, and Taiwan tool suppliers are adding shifts.
- Substitution: High-density pluggables (1.6T/3.2T) and NPO. Adoption is gated by serviceability and yield.

### L1 Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules) (`fiber-cabling-connectivity`)

- Content per parent: Unknown per GPU. Thousands of fibers per row; bend-insensitive fiber is used inside buildings.
- Constraint: Fiber supply short by 180M fiber-km in 2026, prices up 2.8x to >5x, shortage through 2028. New ferrule formats have few makers, and second-source agreements were only signed in Feb 2026.
- Substitution: Multicore and hollow-core fiber are emerging. Connector formats can be swapped but the fiber cannot.

### L1 Optical circuit switches (OCS) (`optical-circuit-switches`)

- Content per parent: An NxN MEMS switch needs 2N mirrors (about 600 for a 300x300 R300, by calculation). Each OCS also needs OCS-optimized transceivers with extra loss budget.
- Constraint: Few qualified vendors and specialized MEMS fabrication and packaging. Lumentum reports a backlog above $400M (Feb 2026) and says it is expanding manufacturing over coming quarters.
- Substitution: Electrical packet switches with more optics. Liquid-crystal and piezo alternatives exist from few vendors.

### L1 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants) (`pluggable-transceivers`)

- Content per parent: About 4 transceivers per GPU (GB300, all 800G) and about 5 per GPU (Rubin, mixed 800G/1.6T), excluding spares (NADDOD estimate)
- Constraint: Module assembly scales in months (AOI went from [withheld] to a target of [withheld] units/month within 2026). The binding constraints are upstream: InP lasers, 3nm DSPs, Faraday rotators and InP substrates. Lumentum is reportedly sold out through 2028.
- Substitution: CPO and NPO replace switch-side pluggables from 2027-28. Copper (AEC/DAC) works only within a rack or row. LPO removes the DSP but not the lasers.

### L2 High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source) (`cw-dfb-lasers`)

- Content per parent: Estimate: 1-2 per 800G SiPh DR8 (one CW split across 4 lanes), 2-4 per 1.6T; several to 16 per CPO ELS module (estimate).
- Constraint: TrendForce: long equipment lead times plus labor-intensive die-cutting and aging (burn-in) tests, much of it outsourced; 'the CW ecosystem is approaching a capacity crunch'. Top CW-DFB vendors hold ~74% of capacity. Uses the same InP substrate and epi supply as EMLs.
- Substitution: Low: every SiPh design needs an InP or III-V laser. Quantum-dot lasers and heterogeneous InP-on-Si are in development.

### L2 InP electro-absorption modulated lasers (EML), 100G/200G per lane (`eml-lasers`)

- Content per parent: 4 EMLs per 800G (4x200G); 8 per 800G DR8 (8x100G) or 1.6T DR8 (8x200G). Mitsubishi: four 200G EMLs make 800G, eight make 1.6T.
- Constraint: Three vendors hold 72% of supply. Nvidia has locked capacity, pushing lead times beyond 2027. Lumentum CEO says the EML gap exceeds 30%. New InP fab lines take 2-3 years, and Lumentum's new US 6-inch fab is not in mass production until mid-2028. Each wafer needs regrowth, e-beam or DTL gratings, facet coating and burn-in.
- Substitution: Partly: SiPh modulators with CW lasers, which moves the bottleneck to CW lasers. VCSELs only for short reach. TFLN for 400G/lane later.

### L2 Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies (`fiber-arrays-fau`)

- Content per parent: About 1 FAU per SiPh pluggable (estimate); many per CPO switch, one or more per optical engine (estimate)
- Constraint: Sub-micron coupling tolerance, customer-specific qualification, and fast-rising CPO demand. TFC said 1.6T engine output was below plan in April 2026 because of individual material shortages.
- Substitution: Low within a design. Vendors can be second-sourced over months.

### L2 Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO (`micro-optics-lenses`)

- Content per parent: Estimate: 2-8 lens elements or arrays per module
- Constraint: Chinese press lists silicon lenses among upstream bottlenecks. One analysis says capacity is limited by cleanrooms, imported equipment and optical-grade silicon, with a gap above 40% (source unclear). New suppliers need 3-6 months of qualification to meet consistency specs.
- Substitution: Moderate: glass molded lenses vs silicon lenses vs WLO, but each change needs requalification.

### L2 OCS MEMS mirror arrays and 2D fiber collimator arrays (`ocs-mems-mirror-arrays`)

- Content per parent: 2N mirrors per NxN switch (e.g. about 600 for a 300x300); 2 collimator arrays per switch (estimate)
- Constraint: Specialized MEMS fabrication and hermetic packaging, mostly in-house at Lumentum and Google. External suppliers not identified.
- Substitution: Liquid-crystal (Coherent) or piezo (Polatis) switching engines.

### L2 PAM4 optical DSPs (3nm, 200G/lane for 1.6T) (`optical-dsps`)

- Content per parent: 1 per pluggable module; 0 for LPO
- Constraint: Broadcom/Marvell duopoly, TSMC 3nm capacity and yield, and about 2 years of customer qualification for new entrants. Reported 2026 gap of 3-4M units, widening to >20M in 2027.
- Substitution: LPO/LRO (no DSP or half DSP) and CPO (DSP-less engines next to the switch ASIC).

### L2 Free-space optical isolators (`optical-isolators`)

- Content per parent: Estimate: 1-2 per single-mode module, or 1 per laser path or array
- Constraint: Isolators are reported as a bottleneck for 800G/1.6T capacity because Faraday rotators are short. Isolator makers prepay to lock rotator capacity for 2026-27, and prices are up about 50%.
- Substitution: Hard: on-chip isolators are not production-ready. Some SiPh designs reduce the count.

### L2 InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs (`photodetectors`)

- Content per parent: One per lane: 4-8 per module (estimate)
- Constraint: Shares InP epi and fab capacity with lasers, and 200G PDs need new qualification. Less acute than lasers.
- Substitution: Ge-on-Si PDs inside SiPh receivers.

### L2 Silicon photonics PICs and foundry capacity (`siph-pics`)

- Content per parent: 1 PIC per SiPh pluggable; one or more per CPO optical engine (estimate)
- Constraint: Few volume foundries. Tower has $1.3B of 2027 SiPho revenue contracted, $290M of prepayments, and its new 300mm Japan capacity is not ready until Q4 2027. Yole cites SiPh foundry yield and known-good-die testing as bottlenecks.
- Substitution: EML-based designs (also constrained); TFLN or InP PICs for 400G/lane.

### L2 Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane (`tfln-modulators`)

- Content per parent: Estimate: 1 modulator array per 400G/lane module (from 2027+)
- Constraint: Foundry readiness and LNOI wafer supply chain maturity; few volume fabs.
- Substitution: SiPh MZMs at 400G/lane, InP EMLs, or plasmonic and polymer modulators.

### L2 Micro thermoelectric coolers (TEC) (`thermoelectric-coolers`)

- Content per parent: About 1 per EML-based module; SiPh CW designs vary (estimate)
- Constraint: Moderate. Few volume micro-TEC makers. Ferrotec reports transceiver TEC demand above plan and is adding and automating capacity; a Chinese vendor cites single-point supply risk.
- Substitution: Uncooled lasers in some SiPh designs.

### L2 TIAs and laser/modulator drivers (`tia-drivers`)

- Content per parent: Roughly 1-2 multi-channel TIAs plus 1-2 drivers per module (estimate)
- Constraint: Moderate. Depends on SiGe BiCMOS foundry capacity (Tower and GF are also filling SiPh), and 200G/lane parts need requalification.
- Substitution: Integration into DSP or CMOS for LPO and CPO.

### L2 GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs) (`vcsels`)

- Content per parent: 8 per 800G SR8 (estimate, one per lane)
- Constraint: Lower than InP. GaAs supply is broader, but 200G VCSELs are still in development and China requires export permits for GaAs wafers too.
- Substitution: Single-mode SiPh or EML links are replacing multimode at 200G/lane.

### L3 Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates) (`faraday-rotator-garnet`)

- Content per parent: 1 rotator chip per isolator
- Constraint: Concentrated: Coherent and Granopt dominate, and Coherent reportedly stopped direct external sales in 2025. Rare earths for SGGG come almost entirely from China, which caused Granopt production cuts from Jan 2026. A furnace restart takes about 6 months. Rotator prices are up about 50%. New capacity arrives in 2H FY2026-27 (Oxide) and by FY2027 (Granopt 3x).
- Substitution: Very low in the near term.

### L3 GaAs substrates (6-inch, for VCSELs) (`gaas-substrates`)

- Content per parent: Unknown; a 6-inch wafer carries tens of thousands of VCSEL dies (estimate)
- Constraint: Moderate. GaAs from China also needs export permits (AXT's three product families). Non-China supply is broader.
- Substitution: Low for VCSELs; SiPh or EML displace multimode links.

### L3 Germanium tetrachloride (GeCl4), fiber-optic grade (`germanium-tetrachloride`)

- Content per parent: Unknown per km. Fiber preform making consumes about 30-35% of global germanium.
- Constraint: China controls about 60-68% of germanium supply and requires licenses; Chinese exports were reportedly near zero in April 2026. Ge prices outside China are $2,500-6,500/kg. Tetrachloride-specific trade data is thin.
- Substitution: Pure-silica-core fiber (fluorine-doped cladding) for some types; recycling.

### L3 High-purity gallium (6N-7N) (`high-purity-gallium`)

- Content per parent: Unknown per wafer
- Constraint: China makes about 99% of refined gallium. The ban on exports to the US is suspended only to Jan 27, 2027, and licensing still applies. Western refinery projects start 2027-28.
- Substitution: Recycling. No substitute element in III-V epi.

### L3 MOCVD-grade phosphine and arsine (`hydride-gases`)

- Content per parent: Unknown per run
- Constraint: Low to moderate. Several qualified industrial-gas makers; purity drives InP mobility and laser yield.
- Substitution: TBP and TBAs liquid precursors (niche).

### L3 High-purity indium (6N-7N) and InP polycrystalline feedstock (`indium-and-inp-polycrystal`)

- Content per parent: Estimate: about 10 g of indium in a polished 3-inch, 600-um InP wafer (InP is ~79% In by mass), several times that before growth and slicing losses
- Constraint: Indium is a by-product of zinc refining and cannot be scaled on its own. China makes about 70% of world output, and customs scrutiny of indium exports tightened in June 2026. 6N indium rose from ~$388/kg (Dec 2025) to ~$600/kg (Feb 2026).
- Substitution: Recycling of InP scrap and ITO; no substitute element.

### L3 InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures) (`inp-epiwafers`)

- Content per parent: 1 epi wafer per device wafer; EMLs need extra butt-joint and regrowth steps
- Constraint: MOCVD tool backlogs, substrate allocation, and long qualification (over 2 years for InP foundry capacity, per a sponsored DCF article). IntelliEPI says substrate shortages cut its InP epi output in 2H25.
- Substitution: In-house epi at large laser makers; merchant epi is hard to switch once qualified.

### L3 Indium phosphide (InP) substrates, 2- to 6-inch (`inp-substrates`)

- Content per parent: Estimate: a 3-inch wafer yields thousands of laser dies before yield. Coherent says 6-inch gives more than 4x the devices of 3-inch at less than half the cost.
- Constraint: Three makers hold about 80-90% of supply (Sumitomo, AXT, JX). China has required export permits since Feb 2025, and AXT calls permits its biggest challenge. Lead times are 24-40 weeks and 6-inch prices are up sharply. New crystal-growth capacity takes 18 months to several years: JX's new capacity arrives after 2028, and Yunnan Xinyao's project reaches full output in 2H27.
- Substitution: None for InP lasers. Heterogeneous InP-on-Si and 6-inch migration reduce substrate area per device.

### L3 Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn) (`mocvd-precursors`)

- Content per parent: Unknown grams per epi run
- Constraint: Few qualified electronic-grade makers, and requalification is slow for laser epi. Indium cost passes through: JX raised TMIn/TEIn prices in June 2026. Nata's high-purity TMIn capacity is reportedly ~2 t/yr out of 5 t total.
- Substitution: Low once qualified.

### L3 Optical fiber and fiber preform (incl. bend-insensitive single-mode) (`optical-fiber-preform`)

- Content per parent: Unknown per GPU; the 2026 shortfall is 180M fiber-km
- Constraint: Utilization 92%, inventory down to 1 month, preform expansion takes 18-24 months, and the shortage lasts through 2028.
- Substitution: None for fiber. Multicore fiber raises density per strand.

### L3 Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant (`pbn-crucibles`)

- Content per parent: 1 crucible per growth run; crucible life is limited, and patent literature cites about 10-15 uses before delamination
- Constraint: A consumable that scales directly with InP and GaAs ingot runs. Few high-purity CVD pBN makers, and AXT supplies its own growth plus the open market from a Chinese subsidiary (so export risk applies).
- Substitution: Quartz or graphite only for some processes; pBN is standard for VGF InP.

### L3 Photonics-SOI wafers (200/300mm) (`photonics-soi-wafers`)

- Content per parent: A small fraction of a 300mm wafer per PIC (hundreds of PICs per wafer, estimate)
- Constraint: Soitec holds about 95% share (UBS). Customers sign multi-year capacity reservations with deposits. Only France and Singapore are qualified; no new plant is needed until ~2029.
- Substitution: Bulk-Si SiPh processes and SiN platforms for some functions; other SOI makers would need long requalification.

### L4 Precision die bonders and active-alignment / fiber-coupling equipment (`die-bonders-active-alignment`)

- Content per parent: Several bonding steps per module; more than 100 active-alignment steps per CPO module
- Constraint: CPO tool suppliers are adding shifts, and component delivery times are 3-4 months. TrendForce says the bottleneck is shifting from alignment accuracy to test speed. Few qualified high-volume vendors.
- Substitution: Passive alignment and self-aligned connectors (long term).

### L4 Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving (`facet-coating`)

- Content per parent: Every laser bar or die is coated
- Constraint: Specialized tools (Veeco Spector IBD is named tool of record) and bar-handling throughput. The labor-intensive die-cutting step is a known CW bottleneck.
- Substitution: Moderate. ECR sputtering or IAD e-beam, with requalification.

### L4 DFB grating lithography: e-beam lithography and displacement Talbot lithography (`grating-lithography`)

- Content per parent: Every DFB/EML wafer needs one grating write step (estimate)
- Constraint: E-beam throughput is low: one customer said the alternative was buying 'tens of e-beam tools'. Eulitha's backlog fills its capacity until mid-2028, with new capacity from Q1 2027. Vendors are few and mostly private.
- Substitution: Holographic or interference lithography (lower flexibility) and nanoimprint (unverified for volume).

### L4 InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch) (`inp-etch-tools`)

- Content per parent: Multiple etch steps per laser wafer
- Constraint: Moderate. Specialty vendors; Samco reports record orders and a backlog more than doubled, driven by data-center optical devices.
- Substitution: Between qualified vendors, with requalification.

### L4 Laser burn-in, reliability and wafer-level burn-in systems (`laser-burn-in-test`)

- Content per parent: All laser dies go through burn-in (hours to days); SiPh wafers increasingly get wafer-level burn-in
- Constraint: Burn-in time limits throughput. TrendForce flags aging tests as a CW bottleneck. Aehr's lead SiPh customer keeps placing follow-on orders, and OpenLight placed its first production order in Dec 2026.
- Substitution: More racks (capital) or wafer-level burn-in instead of die-level.

### L4 MOCVD reactors for InP/GaAs photonics (As/P-capable) (`mocvd-reactors`)

- Content per parent: Unknown wafers per tool per month
- Constraint: Essentially two Western vendors. Aixtron's equipment backlog is EUR549M with visibility into 2027, and Veeco took >$250M of InP-laser orders in one release. Tool install plus process qualification takes many months.
- Substitution: MBE for some structures; low otherwise.

### L4 Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD) (`siph-wafer-test`)

- Content per parent: Every PIC wafer is tested; KGD screening before CPO assembly
- Constraint: Moderate. Few integrated optical-electrical probe platforms. FormFactor's 2026 CPO revenue is running well above plan.
- Substitution: Between vendors.

### L4 VGF/VB crystal growth furnaces for InP and GaAs (`vgf-crystal-growth-furnaces`)

- Content per parent: Unknown ingots per furnace-year. One Chinese project plans 300 InP growth furnaces for 250k wafers/yr (company unnamed).
- Constraint: Specialized and often built in-house (AXT, Sumitomo). 6-inch InP growth recipes take years to qualify. Few merchant vendors.
- Substitution: LEC or VB methods (also specialized).

