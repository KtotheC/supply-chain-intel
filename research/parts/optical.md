# Optical interconnect for AI data centers (pluggable transceivers, co-packaged optics, optical circuit switches) down to compound semiconductor materials and their equipment: who supplies each part (from SEC filings)

Built 2026-12-11 from SEC EDGAR filings made 2023-12-12 to 2026-12-11. A filer is listed when its reports use the part's name near wording such as "we manufacture" or "we supply". "Hits" counts matching filings: more hits means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed separately as buyers.

193 parts searched, 150 with at least one SEC filer, 758 companies, 588 with a ticker.

## 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants)

A pluggable transceiver is a small metal module that plugs into the front of a switch or server network card. It turns the chip's electrical signals into pulses of laser light that travel down a glass fiber, and turns incoming light back into electricity. Inside are a laser (an indium-phosphide EML, or a continuous laser feeding a silicon-photonics chip, or a VCSEL for short links), light detectors, a signal-processing chip (DSP), amplifiers and drivers, tiny lenses, isolators and a fiber connector, aligned to micron accuracy by precision machines and burned in for reliability. Each AI GPU needs several modules. Chinese assemblers (Innolight, Eoptolink) lead by volume; Coherent, Lumentum and AOI are the main US-listed makers (press share estimates, hypothesis). Assembly scales in months; the hard parts are upstream (200G-per-lane lasers, 3nm DSPs, InP substrates) and months-long hyperscaler qualification.

- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [not checked yet]
  > (“Coherent,” the “Company,” “we,” “us,” or “our”), is a vertically integrated manufacturing company that develops, manufactures, and markets lasers, transceivers, and other optical and optoelectronic devices, modules, and systems, as well as engineered materials, for use in the data center, communications and industrial markets.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Infinera Corp (INFN) 4 hits, 10-K filed 2025-02-28 [not checked yet]
  > Our subsystems solutions include a line of high-performance transmit-receive optical sub-assemblies, innovative programmable DSPs and a line of high-performance, intelligent pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1138639/000113863925000035/infn-20241228.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 3 hits, also in our research, 10-Q filed 2026-11-05 [not checked yet]
  > In the U.S., at its corporate headquarters and manufacturing facilities in Sugar Land, Texas, the Company primarily manufactures lasers and laser components as well as certain of its data center transceivers and performs research and development activities for laser component and optical module products and certain data center transceiver products.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01 [not checked yet]
  > We believe that products incorporating the Company’s unique technology will enable POET to capture a significant share of this large market, especially at the cutting edge of higher speeds, particularly as AI-driven data centers increasingly deploy 800G optical transceivers and are actively looking for 1.6T and eventually 3.2T capabilities Light Source Markets There are numerous established companies and start-ups addressing the need to lower power consumption and increase the efficiency of the GPUs and memory devices typically used in AI systems.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [not checked yet]
  > Optical Transceivers and Co-Packaged Optics Architectures Most data center optical interconnects today are implemented using pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Accelink Technologies (002281.SZ) [research]
  > Datacom and telecom transceivers
- Eoptolink (300502.SZ) [research]
  > 800G/1.6T pluggables, LPO
- HGTech (Huagong Zhengyuan, Wuhan) (000988.SZ) [research]
  > Datacom transceivers; named a top-3 Chinese supplier
- Hisense Broadband (no ticker) [research]
  > Datacom transceivers
- Lumentum Holdings Inc. (LITE) [research]
  > Cloud (data center) transceivers, plus laser chips and laser assemblies
- Source Photonics (no ticker) [research]
  > Datacom transceivers
- Zhongji Innolight (300308.SZ) [research]
  > 800G/1.6T DSP and LPO pluggables, largest by share

## Co-packaged / near-packaged optics engines and external laser source (ELS) modules

Today an AI switch sends data to a pluggable optical module at the front panel through a long electrical trace, which burns power. A co-packaged optics (CPO) engine moves the electrical-to-light conversion onto or next to the switch chip itself, so the electrical path is a few millimetres and the switch uses far less power per bit. The optical engine is a small silicon photonics chip that encodes data onto light, plus tiny driver/receiver chips, stacked or bonded to the switch. Lasers are the most failure-prone parts and are hot, so they are placed in a separate pluggable box (the external laser source, ELS) at the front panel and their light is sent through fibre to the engine. Engines are made at silicon-photonics foundries (TSMC, Tower, GlobalFoundries) and then assembled in advanced packaging (TSMC COUPE, ASE, Amkor) with micron-accurate fibre alignment. Nvidia (with TSMC) and Broadcom dominate system designs; the laser supply (Lumentum, Coherent, Sumitomo and others) and advanced-packaging capacity are the hard parts. Difficulty: yield of stacking photonic and electronic dies, fibre attach, laser reliability and serviceability, and competition for CoWoS-class packaging with accelerators.

- LIGHTPATH TECHNOLOGIES INC (LPTH) 22 hits, 10-Q filed 2026-11-10 [not checked yet] [weak match]
  > lpth20260922_10q.htm 0000889971 LIGHTPATH TECHNOLOGIES INC false --06-30 Q1 2027 112,025 63,162 0.01 0.01 44,000 44,000 6,492 6,492 6,492 6,492 0.01 0.01 500,000 500,000 0 0 0 0 0.01 0.01 94,500,000 94,500,000 70,087,678 70,087,678 69,963,045 69,963,045 0 20 25 2 4 10 1 3 1 4 6,492 6,492 6,492 3 5 5 1 2 225,000 225,000 260,258 132,674 0.04 1 false false false false Finance lease assets were recorded net of accumulated depreciation of approximately $0.7 million and $0.5 million as of September 30, 2026 and June 30, 2026, respectively. The majority of shipments to the United Kingdom are for a cu...
  https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm
- Infinera Corp (INFN) 13 hits, 10-K filed 2025-02-28 [not checked yet]
  > Our portfolio of solutions includes optical transport platforms, converged packet-optical transport platforms, compact modular platforms, optical line systems, coherent optical engines and subsystems, a suite of automation software offerings, and support and professional services.
  https://www.sec.gov/Archives/edgar/data/1138639/000113863925000035/infn-20241228.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01 [not checked yet]
  > Notable technologies include ASEH’s FOWLP (Fan-Out Wafer-Level Package), high-density RDL-based Fanout Package-on-Package (FOPoP), Fanout Chip-on-Substrate (FOCoS), Fanout Chip-on-Substrate-Bridge (FOCoS-Bridge), Fanout System-in-Package (FOSiP), Through Silicon Via (TSV)-based 2.5D and 3D IC, along with Co-Packaged Optics processing capabilities.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [not checked yet] [weak match]
  > jbl-20260831 FALSE 2026 FY 0000898293 http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure jbl:year jbl:segment jbl:country 0000898293 2025-09-01 2026-08-31 0000898293 2026-02-28 0000898293 2026-10-20 0000898293 2026-06-01 2026-08-31 0000898293 2026-08-31 0000898293 2025-08-31 0000898293 2024-09-01 2025-08-31 0000898293 2023-09-01 2...
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- Lumentum Holdings Inc. (LITE) 6 hits, also in our research, 10-K filed 2026-08-17 [not checked yet]
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- Himax Technologies, Inc. (HIMX) 5 hits, also in our research, 20-F filed 2026-03-27 [not checked yet]
  > The HX7319FL consolidates LED illumination and a polarization beam splitter (PBS) within the microdisplay module, simplifying optical engine design and reducing assembly complexity, which lowers manufacturing time and cost for customers.
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- COHERENT CORP. (COHR) 4 hits, also in our research, 10-Q filed 2026-11-04 [not checked yet]
  > This segment sells primarily into the datacenter and communications market, including transceivers, co-packaged optics, optical circuit switches, systems, subsystems, modules, components, optics, and semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm
- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20 [not checked yet]
  > We are collaborating with certain customers to transition from the lab to the fab with co-packaged optics, which is poised to revolutionize chip-to-chip communication in the data center by significantly reducing power consumption at high data rates.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- VEECO INSTRUMENTS INC (VECO) 4 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Hyperscalers and their suppliers are advancing higher-speed pluggable transceivers and, over the longer term, near-package and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- SS Innovations International, Inc. (SSII) 3 hits, 10-K filed 2026-03-10 [not checked yet]
  > Features include: ● Peripheral view; ● 1080p resolution 3DHD vision; ● 32-inch image projection which allows for one meter depth perception; ● Two separate left and right eye video signals projected through an optical engine onto an opaque micro-LED screen; and ● Natural reconstruction of the 3D image by the human brain.
  https://www.sec.gov/Archives/edgar/data/1676163/000121390026025440/ea0277925-10k_ssinnova.htm
- ADVANCED MICRO DEVICES INC (AMD) 2 hits, 10-K/A filed 2026-02-04 [not checked yet] [weak match]
  > amd-20251227 false December 27, 2025 2025 FY 0000002488 iso4217:USD xbrli:shares 0000002488 2024-12-29 2025-12-27 0000002488 2024-06-28 0000002488 2026-01-30 UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, D.C. 20549 FORM 10-K/A (Amendment No.1) (Mark One) ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934. For the fiscal year ended December 27 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934. For the transition period from to Commission File Number 001-07882 ADVANCED MICRO DEVICES, INC. (Exact...
  https://www.sec.gov/Archives/edgar/data/2488/000000248826000021/amd-20251227.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, also in our research, 10-K filed 2026-02-20 [not checked yet]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [not checked yet]
  > Quantum dot lasers are being evaluated in the industry for potential advantages that include high power handling, reliability, and low noise, which may be relevant to data center interconnects, co-packaged optics, sensing, and quantum applications.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Lightwave Logic, Inc. (LWLG) 2 hits, 10-K filed 2026-03-20 [not checked yet]
  > Optical Transceivers and Co-Packaged Optics Architectures Most data center optical interconnects today are implemented using pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Marvell Technology, Inc. (MRVL) 2 hits, also in our research, 10-K filed 2026-03-11 [not checked yet]
  > These custom offerings are built on our proven ASIC platform which leverages a broad suite of differentiated Marvell intellectual property including ultra-high-speed SerDes, ARM compute, security, storage, silicon photonics and advanced packaging, including die to die interconnects, chiplets, co-packaged optics (“CPO”) and custom high-bandwidth memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- Ayar Labs / Lightmatter / Celestial AI / Ranovus / Nubis (Ciena acquired) (no ticker) [research]
  > Optical I/O and CPO engines (Ciena acquired Nubis, per 10-K)
- Broadcom (AVGO) [research]
  > Bailly/Davisson CPO switch with in-house SiPh engines
- Celestica (CLS) [research]
  > Designs and builds CPO Ethernet switch systems (hyperscaler program award)
- Furukawa Electric (5801.T) [research]
  > ELS / laser source; reported sample shipments
- GlobalFoundries (GFS) [research]
  > SiPh and SiGe capacity for CPO/NPO (Marvell agreement)
- Guangchuanglian (光创联, Everbright/HGTECH-related; owner not confirmed) (no ticker) [research]
  > ELS external light source module; trial production Q3-Q4 2026, volume Q1 2027
- NVIDIA (NVDA) [research]
  > Designs Quantum-X and Spectrum-X Photonics CPO switches; engines made with TSMC COUPE
- POET Technologies Inc. (POET) [research]
  > Optical Interposer-based optical engines for 800G/1.6T pluggables and CPO/NPO/LPO formats, plus LightBar O-band and C-band external light source modules
- Shenzhen Mingpu Magnetoelectric (铭普光磁) (002902.SZ) [research]
  > ELS samples delivered
- Sumitomo Electric (5802.T) [research]
  > High-power CW lasers (one of top-3 laser suppliers per Fact.MR via SemiEngineering); CPO ELS supply not verified
- Suzhou TFC Optical Communication (T&S) (300394.SZ) [research]
  > FAU and ELS external laser source for CPO; CPO products in delivery
- TSMC (COUPE) (2330.TW, TSM) [research]
  > SiPh PIC fab and COUPE EIC-on-PIC stacking for Nvidia engines
- Tower Semiconductor (TSEM) [research]
  > SiPh PIC foundry for engines; CPO platform prototyping
- UMC (2303.TW, UMC) [research]
  > SiPh foundry (imec iSiPP300 licence, CPO-compatible); not yet volume

## Optical circuit switches (OCS)

An optical circuit switch is a box with many fiber ports (for example 300 in, 300 out) that connects any input fiber to any output fiber by steering the light itself, without converting it to electricity and back. In an AI cluster it supplements or replaces electrical packet switches in the spine or scale-up network, so links can be rewired in software to match a training job. With no conversion and no packet processing it uses much less power and does not need replacing when link speeds rise. Lumentum builds its switches around tiny MEMS mirror arrays that tilt to aim light between fiber collimator arrays; Coherent uses liquid-crystal beam steering; Polatis (HUBER+SUHNER) uses piezo beam steering; robotic patch panels physically move fiber connectors. Google designed its own OCS for its data centers and does not sell them. Supply is concentrated because the mirror chips, precision fiber alignment, packaging and control software are hard to make at good yield.

- Lumentum Holdings Inc. (LITE) 12 hits, also in our research, 10-K filed 2026-08-17 [not checked yet]
  > This includes optical modules, optical circuit switches, and industrial lasers such as short-pulse solid-state lasers and kilowatt-class fiber lasers.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- COHERENT CORP. (COHR) 8 hits, also in our research, 10-K filed 2026-08-14 [not checked yet] [weak match]
  > iivi-20260630 FALSE 2026 FY 0000820318 http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2026#ImpairmentOfLongLivedAssetsToBeDisposedOf http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iivi:entity iivi:term_loan iivi:definedBenefit...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Accelink Technologies (002281.SZ) [research]
  > 320x320 OCS shown at OFC 2026 (per market report)
- Calient Technologies (no ticker) [research]
  > 3D MEMS optical circuit switches
- DiCon Fiberoptics (no ticker) [research]
  > MEMS optical switches
- Eoptolink (Zhongji-class transceiver maker) (300502.SZ) [research]
  > NX200 and NX300 OCS products shown at OFC 2026; OCP OCS project member
- Google (in-house OCS) (no ticker) [research]
  > In-house MEMS OCS for own data centers; not sold
- Polatis (HUBER+SUHNER) (HUBN) [research]
  > Piezo beam-steering optical circuit switches
- UTStarcom Holdings Corp. (UTSI) [research]
  > Developing OCS for scale-up and scale-out AI data centers

## Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)

Every GPU rack, leaf switch, spine switch and optical circuit switch in an AI data center is joined by glass fiber, and a single large cluster needs millions of fiber-kilometres. The fibre is a hair-thin strand of ultra-pure silica drawn from a glass rod called a preform; strands are bundled into cables and fitted with connectors. A multi-fiber connector (MPO, or the newer smaller MMC) lines up 12 to 32 strands at once. Alignment depends on a precision-moulded plastic or ceramic ferrule (MT, or the newer TMT, which uses micro-lenses so the fibre ends do not touch). The hard parts are making preforms and drawing fibre at scale, which takes years of plant build and a few large glassmakers, and moulding ferrules to sub-micron tolerance, where only a handful of firms qualified. Corning, the Japanese cable makers (Fujikura, Sumitomo Electric, Furukawa) and Chinese giants (YOFC, Hengtong, ZTT) dominate fibre. US Conec dominates MT/TMT ferrules and Corning is a licensee of its TMT technology. Fibre has been short and priced up several-fold in 2026.

- VIAVI SOLUTIONS INC. (VIAV) 1 hits, 10-K filed 2026-08-13 [not checked yet]
  > Innovations like multi-fiber connectors and hollow core fiber show promise for data centers, edge computing, quantum communication, defense and other applications.
  https://www.sec.gov/Archives/edgar/data/912093/000162828026056765/viav-20260627.htm
- Amphenol Corporation (APH) [research]
  > Fibre optic interconnect (MPO assemblies) through Amphenol Fiber Optic Technology and other units; CommScope CCS acquisition reported in 2025-26 (not verified)
- Bel Fuse Inc. (BELFA, BELFB) [research]
  > Fibre optic interconnect assemblies (structured cabling flagged in search); adjacent
- Belden Inc. (BDC) [research]
  > Fibre and copper cable, enterprise connectivity
- Corning Incorporated (GLW) [research]
  > Optical fibre, cable, MPO/MMC connectivity with PRIZM TMT ferrule (licensed)
- FOCI Fiber Optic Communications (3363) [research]
  > MT ferrule assemblies, FAU
- FiberHome Telecommunication Technologies (600498) [research]
  > Fibre and cable
- Fujikura Ltd. (5803) [research]
  > Fibre, high-count ribbon cable, MPO and fusion splicers
- Furukawa Electric (incl. OFS) (5801) [research]
  > Fibre, rollable ribbon cable; OFS in US
- Hakusan Mfg (no ticker) [research]
  > MT/TMT ferrules, second source
- Hengtong Optic-Electric (600487) [research]
  > Preforms, fibre, cable, MPO
- Hexatronic Group (HTRO) [research]
  > Fibre cable, microduct and data center connectivity (knowledge only)
- Optical Cable Corporation (OCC) [research]
  > Fiber optic and copper data communication cabling and connectivity for enterprise, data center and harsh-environment markets
- Prysmian S.p.A. (PRY) [research]
  > Optical fibre and high-count ribbon cable
- Sanwa Technologies (no ticker) [research]
  > Ferrules and connectors
- Senko Advanced Components (no ticker) [research]
  > MPO, SN-MT, MMC-class connectors
- Sterlite Technologies (STLTECH) [research]
  > Optical fibre and cable
- Sumitomo Electric Industries (5802) [research]
  > Fibre, ribbon cable, MT connectors
- Suzhou TFC Optical Communication (Tianfu) (300394) [research]
  > MT ferrule assemblies, FAU, passive components
- US Conec (no ticker) [research]
  > MT and TMT ferrules, MPO/MMC components; originator of PRIZM TMT
- Yangtze Optical Fibre and Cable (YOFC) (601869, 6869) [research]
  > Preforms, fibre, cable
- Zhongtian Technology (ZTT) (600522) [research]
  > Fibre, cable

## InP electro-absorption modulated lasers (EML), 100G/200G per lane

An EML is the tiny light source inside most single-mode optical transceivers, the plug-in modules that link AI servers and switches. One section of the chip is a laser making steady light; the next section is a very fast shutter (the modulator) that switches the light on and off billions of times a second to carry data. Both are grown together on an indium phosphide wafer by depositing atom-thin layers (epitaxy), then etched, given a fine grating that fixes the colour, polished and coated at the ends, and burn-in tested. Lumentum, Broadcom, Mitsubishi Electric, Coherent and Sumitomo Electric dominate; Chinese entrants such as Yuanjie are still validating 200G. It is hard because laser and shutter need different layers on one chip, 200G leaves little bandwidth and yield margin, and customers demand long reliability proof. Per TrendForce (search snippet) the limit is qualified high-yield 200G capacity, not raw InP, and Nvidia has reserved much capacity, pushing lead times past 2027.

- EASTERN CO (EML) 8 hits, 10-K/A filed 2026-03-19 [not checked yet] [weak match]
  > eml_10ka.htm 0000031107 true --01-03 FY 2026 false 0 0 0 0 0 0 1000000 0 0 1000000 0 0 50000000 false false false false 0.31 5 2.7 5.6 252786 252786 0 0 0 0 0 0 0 0 0 0000031107 2025-01-04 2026-01-03 0000031107 eml:DerivativeLiabilitiesMember 2026-01-03 0000031107 eml:DerivativeAssetsMember 2026-01-03 0000031107 eml:DerivativeLiabilitiesMember 2024-12-28 0000031107 eml:DerivativeAssetsMember 2024-12-28 0000031107 eml:LossReclassifiedFromOCIEarningsMember 2025-01-04 2026-01-03 0000031107 eml:LossAccumulatedOtherComprehensiveIncomeMember 2025-01-04 2026-01-03 0000031107 eml:TopMember us-gaap:Lin...
  https://www.sec.gov/Archives/edgar/data/31107/000165495426002506/eml_10ka.htm
- BHP Group Ltd (BHP, BHPLF) 6 hits, 20-F filed 2026-08-18 [not checked yet] [weak match]
  > 20-F 0000811809 --06-30 false FY 20-F C3 AU AU 1.936 1.778 1.558 1.932 1.774 1.555 100 1.936 1.778 1.558 1.932 1.774 1.555 2.391 1.824 1.959 2.386 1.820 1.956 0.60 0.74 0.80 0.73 0.50 0.72 1.33 1.24 1.52 0.99 0.60 0.74 four years 0.01 0.01 0.01 0.01 0.01 two years 42.00 42.00 42.73 52.26 43.45 43.45 42.08 56.17 48.14 0000811809 ifrs-full:AggregatedIndividuallyImmaterialAssociatesMember 2025-06-30 0000811809 ifrs-full:OperatingSegmentsMember bhp:IronOreMember bhp:ThirdPartyProductsMember 2024-07-01 2025-06-30 0000811809 ifrs-full:BottomOfRangeMember ifrs-full:ProvisionForDecommissioningRestorat...
  https://www.sec.gov/Archives/edgar/data/811809/000119312526354647/bhp-20260630.htm
- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [not checked yet] [weak match]
  > iivi-20260630 FALSE 2026 FY 0000820318 http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2026#ImpairmentOfLongLivedAssetsToBeDisposedOf http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iivi:entity iivi:term_loan iivi:definedBenefit...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Stellantis N.V. (STLA) 3 hits, 20-F filed 2026-02-26 [not checked yet]
  > Additionally, an estimated maximum loss (“EML”) is evaluated for specific sub-risks scenarios to estimate potential financial impact and support the setting of risk appetite.
  https://www.sec.gov/Archives/edgar/data/1605484/000160548426000021/stellantis-20251231.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01 [not checked yet]
  > Earlier in his career, Dan led the development of photonic engines incorporating high speed lasers and EMLs, including the first uncooled EML module in a low cost TO platform.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Credo Technology Group Holding Ltd (CRDO) 1 hits, 10-K filed 2026-06-15 [not checked yet]
  > These families include 4×100G and 8×100G DSPs with multiple integrated laser‑driver options for silicon photonics, EML, and VCSEL‑based solutions.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- IMAX CORP (IMAX) 1 hits, 10-K filed 2024-02-27 [not checked yet]
  > 112 (i) In January 2004, the Company and IMAX Theatre Services Ltd., a subsidiary of the Company, commenced an arbitration seeking damages before the International Court of Arbitration of the International Chamber of Commerce (the “ICC”) with respect to the breach by Electronic Media Limited (“EML”) of its December 2000 agreement with the Company.
  https://www.sec.gov/Archives/edgar/data/921582/000095017024021327/imax-20231231.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [not checked yet]
  > At the same time, hyperscalers continue to advance optical networking architectures, including evolution of EML pluggables, Silicon Photonics pluggables, as well as the longer-term solutions of near-package and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Accelink Technologies (光迅科技) (002281.SZ) [research]
  > In-house EML chips (small-batch trial production)
- Broadcom (AVGO) [research]
  > InP EMLs and side-emitting lasers from its internal fab
- Everbright Photonics / Changguang Huaxin (长光华芯) (688048.SS) [research]
  > 200G EML chips (sampling and customer validation); also building an 8-inch SiPh line
- Furukawa Electric (5801) [research]
  > Historic 10G/25G EML and DFB lasers; 200G status unknown
- Hisense Broadband (Hisense Visual Technology) (600060) [research]
  > Reported in-house laser chip work; unchecked
- Lumentum Holdings (LITE) [research]
  > InP EML chips (100G/200G per lane) made in-house in its InP fabs, including Sagamihara, Japan; also lasers for CPO
- LuxNet Corporation (華星光通) (4979.TWO) [research]
  > EML laser line (volume production started Q3 2026); also back-end processing of LandMark CW lasers
- Mitsubishi Electric (6503.T) [research]
  > 100G/200G EML chips at its High Frequency & Optical Device Works (Itami) and an affiliate plant
- Sumitomo Electric Industries (5802, 5802.T) [research]
  > InP lasers. Strong in CW-DFB; its EML volume is not confirmed in this pass EML chips and TOSA
- Yuanjie Semiconductor Technology (源杰科技) (688498.SS) [research]
  > InP laser chips: 100G EML (validated), 200G EML (in customer validation), and high-power CW DFB (its main data-center product)

Buyers (they say they purchase it): New Gold Inc. /FI (NGD); PROPERTYGURU GROUP LTD (PGRU)

## High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)

A continuous-wave (CW) DFB laser is a tiny indium phosphide (InP) semiconductor chip, a few tenths of a millimetre across, that emits a steady, single-colour beam of infrared light at about 1310 nm. Silicon photonics transceivers and co-packaged optics cannot make light themselves, because silicon does not lase. A separate laser supplies the beam, and a silicon modulator switches it on and off to carry data. Each 800G/1.6T DR8 module needs several such lasers. In co-packaged optics (CPO) the lasers move into a pluggable external laser source (ELS) module next to the switch, with a higher power per chip of about 70 mW up to 300-400 mW. The chips are made by growing thin crystal layers on an InP wafer in a reactor (MOCVD). A grating is then etched in to fix the colour (the 'DFB' part), the wafer is cut into bars, the ends are coated, and each chip is cut out, tested and run in a burn-in oven to weed out early failures. Few firms can do this at high yield: Broadcom and Sumitomo Electric lead, followed by Coherent and LandMark/LuxNet, and about 74% of capacity sits with the top suppliers (TrendForce, via press). It is hard because high power, low noise and 10-year reliability must all be achieved together, InP wafers are small and fragile, and long equipment lead times plus labour-heavy cutting and burn-in limit how fast output can grow.

- IRIDEX CORP (IRIX) 13 hits, 10-K filed 2026-04-02 [not checked yet]
  > Both technologies are offered as optional treatment modes in select laser consoles in addition to the standard continuous-wave (“CW”) treatment mode.
  https://www.sec.gov/Archives/edgar/data/1006045/000119312526140194/irix-20260103.htm
- IPG PHOTONICS CORP (IPGP) 6 hits, 10-K filed 2025-02-20 [not checked yet] [weak match]
  > ipgp-20241231 false FY 2024 0001111928 259 P1Y 1 1 1 1 1 1 1 1 1 1 http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent P1Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure ipgp:customer iso4217:EUR ipgp:segment 0001111928 2024-01-01 2024-12-31 0001111928 2024-06-30 000111...
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14 [not checked yet]
  > Compared with traditional continuous wave laser technologies with their larger footprints, AE’s architecture enables orders of magnitude size-weight-power reductions on all deliverables, creating powerful, dual-use and agile systems that can fit a host of platforms while delivering very high-intensity, ultrashort pulses of light to the required target.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- COHERENT CORP. (COHR) 2 hits, also in our research, 10-K filed 2024-08-16 [not checked yet] [weak match]
  > iivi-20240630 FALSE 2024 FY 0000820318 http://fasb.org/us-gaap/2024#AccountingStandardsUpdate202006Member http://fasb.org/us-gaap/2024#CostsAndExpenses http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2024#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpen...
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [not checked yet]
  > First, the exponential growth of optical connectivity bandwidth requirement due to agentic AI, leading to a corresponding growth in high-power InP Continuous Wave laser demand and thus InP epitaxy.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Accelink Technologies (002281.SZ) [research]
  > Optical chips incl. lasers; CW unverified
- Applied Optoelectronics (AAOI) [research]
  > In-house InP laser chips (MBE/MOCVD) incl. CW lasers; showed a 400 mW CW ELSFP
- Broadcom (AVGO) [research]
  > High-power CW DFB lasers from its internal InP fab
- Everbright Photonics (Changguang Huaxin) (688048.SS) [research]
  > High-power laser chips; CW DFB involvement unverified (hypothesis)
- Furukawa Electric (5801.T) [research]
  > DFB laser diode chips, including 100 mW, for ELSFP external laser sources for CPO; 8- and 16-channel ELS modules
- GCS Holdings (環宇-KY) (4991.TWO) [research]
  > 70 mW CW DFB lasers (in volume production, small shipments) and 200G photodiodes; 100 mW CW in development InP/GaAs foundry; CW DFB per map record
- Henan Shijia Photons Technology (仕佳光子) (688313.SS) [research]
  > 70-100 mW CW DFB laser chips (small batch to batch shipments); also AWG chips, MPO/MMC and FAU-related passives DFB/CW laser chips (hypothesis, own knowledge; not verified)
- HieFo Corporation (no ticker) [research]
  > High-efficiency 70 mW O-band CW lasers for SiPh transceivers (launched 2025); spun out of Emcore's chip business
- LandMark Optoelectronics (聯亞光電) (3081.TWO) [research]
  > InP epitaxial wafers and CW DFB laser front end for SiPh/CPO light sources. Orders exceed capacity. CW-DFB laser chips and InP epiwafers
- Lumentum Holdings (LITE) [research]
  > High-power CW laser sources and laser arrays for CPO external laser sources (ELSFP)
- LuxNet Corporation (華星光通) (4979.TWO) [research]
  > CW laser back end (chip processing, testing, burn-in) for LandMark epi
- MACOM Technology Solutions (MTSI) [research]
  > 75 mW and 100 mW CW lasers for 1.6T SiPh (qualifying); InP/GaAs fabs in North Carolina and France
- Mitsubishi Electric (6503.T) [research]
  > EML leader; CW unverified
- Sivers Semiconductors (Sivers Photonics, Glasgow) (SIVE.ST) [research]
  > InP DFB laser arrays (CW) for CPO external light sources; high-power ELS development
- Sumitomo Electric Industries (5802.T) [research]
  > CW DFB laser dies on its own InP substrates (vertically integrated)
- Yuanjie Semiconductor Technology (源杰科技) (688498.SS) [research]
  > High-power CW DFB laser chips for SiPh modules (main growth driver) CW DFB laser chips (map record, source not re-opened)

Buyers (they say they purchase it): CUTERA INC (CUTR)

## GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs)

A VCSEL is a tiny laser that shines light straight up out of the surface of a chip, rather than out of a cut edge as in other lasers. Because it emits from the surface, thousands can be tested on the wafer before it is cut up, which keeps cost and power low. In AI data centers it is the light source inside short multimode fiber links (a few meters to about 100 m) and active optical cables between a switch and servers or accelerators in the same row. It is made by growing dozens of ultra-thin layers of gallium arsenide and aluminium gallium arsenide on a GaAs wafer (MOCVD epitaxy), then etching, oxidizing and metallizing each laser. Broadcom and Coherent make them in their own fabs, WIN Semiconductors in Taiwan acts as a foundry for start-ups, and Trumpf is a long-standing independent maker. It is hard because the layer stack must be accurate to atoms and laser physics limits speed above 100G per lane. The market is also shifting to single-mode silicon photonics at 200G per lane, so this part is smaller and slower growing than the InP laser parts.

- COHERENT CORP. (COHR) 15 hits, also in our research, 10-K filed 2026-08-14 [not checked yet] [weak match]
  > iivi-20260630 FALSE 2026 FY 0000820318 http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#AccountsPayableCurrent http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2026#ImpairmentOfLongLivedAssetsToBeDisposedOf http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iivi:entity iivi:term_loan iivi:definedBenefit...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Lumentum Holdings Inc. (LITE) 12 hits, also in our research, 10-K filed 2026-08-17 [not checked yet]
  > Our 3D sensing products are primarily laser light sources, including higher-performance vertical-cavity surface-emitting lasers (VCSELs) and VCSEL arrays.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- Ouster, Inc. (OUST) 8 hits, 10-K filed 2026-03-02 [not checked yet]
  > Our patents cover our micro-optic technology that enables improved digital lidar performance; our digital lidar architecture combining vertical cavity surface emitting lasers (“VCSEL”) and single photon avalanche diodes (“SPAD”); our data processing circuits for in-silicon digital signal processing; and our lidar-camera convergence, combining active and passive sensing technologies.
  https://www.sec.gov/Archives/edgar/data/1816581/000162828026013313/oust-20251231.htm
- Broadcom Inc. (AVGO) 6 hits, also in our research, 10-K filed 2025-12-18 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- Cepton, Inc. (CPTN, CPTNW) 4 hits, 10-K filed 2024-04-01 [not checked yet]
  > We believe this is the case when it comes to illumination and detection, as a result of which we chose proven, mature technologies and low cost components, such as 905 nm wavelength edge-emitting laser diodes and vertical-cavity surface-emitting laser (VCSEL) for illumination, and silicon based avalanche photodiodes (APDs) and single photon avalanche diode (SPAD) for detection.
  https://www.sec.gov/Archives/edgar/data/1498233/000149823324000021/gcac-20231231.htm
- Fabric.AI, Inc. (FABC) 4 hits, 10-Q filed 2026-08-14 [not checked yet]
  > Laser-based optical interconnects (including vertical-cavity surface-emitting laser (“VCSEL”) and silicon photonics) offer extended reach and higher bandwidth relative to copper, but are characterized by higher power consumption, heat generation, precise alignment requirements, and higher per-channel cost, which we believe may limit their scalability in large-scale AI data center deployments.
  https://www.sec.gov/Archives/edgar/data/1086745/000149315226038445/form10-q.htm
- Semilux International Ltd. (SELX) 4 hits, 20-F filed 2025-11-10 [not checked yet]
  > Drawing upon breakthroughs in core components such as OPA/VCSEL/FMCW/ASIC, the Company develops distinctive LiDAR and ADB solutions, which have, through the Company’s collaboration with NCHU’s collaboration platform, led to successful partnerships with two renowned leading ODM/OEM and Tier-1 partners, namely Foxconn and Pegatron.
  https://www.sec.gov/Archives/edgar/data/1990950/000121390025108334/ea0262667-20f_semilux.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2025-09-09 [not checked yet]
  > According to a press release from Apple issued May 5, 2021, Apple leverages vertical cavity surface emitting laser (VCSEL) emitters in conjunction with single-photon avalanche diode (SPAD) photodetectors for the facial identification and the lidar scanner in smartphones and tablets, and such technology “helps to deliver faster, more realistic AR experiences and improves autofocus in low-light scenes in photos and videos”.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390025086227/ea0256331-10k_aelumainc.htm
- Credo Technology Group Holding Ltd (CRDO) 1 hits, 10-K filed 2026-06-15 [not checked yet]
  > These families include 4×100G and 8×100G DSPs with multiple integrated laser‑driver options for silicon photonics, EML, and VCSEL‑based solutions.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- SemiLEDs Corp (LEDS) 1 hits, 10-K filed 2026-11-27 [not checked yet]
  > B usiness Company Overview We develop, manufacture and sell light emitting diode (LED) chips and LED components, LED modules, sensor components incorporating LED or VCSEL and systems.
  https://www.sec.gov/Archives/edgar/data/1333822/000119312526479479/leds-20260831.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-11-04 [not checked yet]
  > The industry is evaluating microLED and micro-vertical-cavity surface-emitting laser technologies as potential alternatives for certain short-distance scale-up and scale-in interconnect applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Furukawa Electric (5801) [research]
  > VCSELs (sensing and datacom) per own knowledge
- PicoJool (no ticker) [research]
  > 200G-per-lane VCSEL chips for datacenter links, fabbed at WIN; ramp early 2027
- Sanan Optoelectronics (600703) [research]
  > GaAs VCSEL/RF foundry, datacom VCSEL unverified
- TRUMPF Photonic Components (no ticker) [research]
  > GaAs VCSEL and arrays (Ulm, Germany; ex Philips Photonics); datacom share unverified
- Tower Semiconductor (TSEM) [research]
  > Foundry mention: its own VCSEL process alongside InP lasers and silicon photonics
- Vertilite (Changzhou) (no ticker) [research]
  > VCSEL chips and arrays; datacom share unverified
- WIN Semiconductors (3105) [research]
  > Pure-play GaAs foundry; fabricates PicoJool 200G VCSELs on 6-inch GaAs; likely others
- ams OSRAM (AMS) [research]
  > VCSELs (ex Vixar, Princeton Optronics), mainly sensing; datacom unverified

Buyers (they say they purchase it): Hesai Group (HSAI, HSIGF)

## InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs

A photodetector is the eye of an optical link. Light pulses from a fibre hit a tiny semiconductor diode that turns them into a very small electrical current, which an amplifier chip (TIA) boosts. For 1.6T modules each lane runs at 200 Gbit/s, so the diode must be very fast (over 50 GHz) and tiny. The InP version is made by growing precise layers of indium-gallium-arsenide on an indium phosphide wafer (epitaxy), then etching and contacting it in a clean room. The other route grows germanium on silicon inside a silicon photonics chip, made in ordinary silicon foundries (Tower, GlobalFoundries, TSMC). Coherent, Lumentum, MACOM, Broadcom and Mitsubishi Electric are the main InP suppliers named on the map, mostly in fabs shared with lasers, and several transceiver makers make their own. It is hard mainly because the same InP wafers, reactors and test lines are needed for scarce lasers, and each new 200G design must be requalified. Photodiodes are cheap per chip and less scarce than lasers.

- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16 [not checked yet]
  > Our technology and product development activities have focused on photodetectors, photodetector arrays, lasers, optical amplifiers, and other technologies.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Accelink Technologies (002281) [research]
  > In-house photodetector chips for its modules (hypothesis)
- Applied Optoelectronics (AAOI) [research]
  > Light engines combining lasers and photodiodes for own transceivers (captive, not merchant)
- Broadcom (AVGO) [research]
  > 200G InP PDs (captive and merchant)
- Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) (no ticker) [research]
  > 200G-class InP PD chips (samples)
- Coherent (COHR) [research]
  > InP photodiodes, incl. 200G PDs
- GCS Holdings (環宇-KY) (4991.TWO) [research]
  > InP PIN PDs (100G shipping, 200G entering volume) and CW lasers
- Hamamatsu Photonics (6965) [research]
  > InGaAs PIN photodiodes and APDs (industrial, telecom monitor; datacom 200G unverified)
- IntelliEPI (英特磊) (4971.TWO) [research]
  > MBE epiwafers for InP PIN PDs (200G)
- Lumentum (LITE) [research]
  > Photodiodes and high-speed laser transmitters (200G PD released)
- MACOM Technology Solutions (MTSI) [research]
  > Photodetectors (with TIAs, drivers and lasers) for single-mode, multimode and SiPh transceivers up to 1.6T
- Mitsubishi Electric (6503.T) [research]
  > 200Gbps PIN-PD for 800G/1.6T
- OSI Systems (OSI Optoelectronics) (OSIS) [research]
  > InGaAs photodiodes (telecom/industrial); datacom 200G unverified
- Quantum Computing Inc. (LSI photonic foundry) (QUBT) [research]
  > Chip-scale avalanche photodiodes and other photonic chips (thin-film LN foundry); small scale
- Sumitomo Electric Industries (5802) [research]
  > InP optical devices incl. photodiodes for telecom (own knowledge, unchecked)
- Tower Semiconductor (TSEM) [research]
  > SiPh foundry chips that include photodiodes (Ge-on-Si) for pluggable transceivers; 1.6T platform ramping, CPO in development
- Visual Photonics Epitaxy (全新) (2455.TW) [research]
  > Compound-semiconductor epiwafers incl. PD epi (upgrading to 200G)
- WIN Semiconductors (穩懋) (3105.TWO) [research]
  > 200G PD chips (InP/compound foundry and products)

## Silicon photonics PICs and foundry capacity

A silicon photonics PIC is a chip that steers and switches light the way an electronic chip steers current. Tiny glass-like channels (waveguides) are etched into a thin silicon layer sitting on glass. Modulators on the chip turn laser light on and off to carry data, and germanium detectors turn incoming light back into electrical signals. In a pluggable optical transceiver or a co-packaged-optics engine, the PIC takes light from an external laser (made from indium phosphide) and encodes the GPU or switch data onto it, so one laser can feed many channels. PICs are made in semiconductor fabs using lithography and etch, but on specialised processes with their own device libraries (the process design kit), and they must be tested optically as well as electrically. A small number of foundries run this in volume: Tower (largest merchant SiPho foundry, with Nvidia and the transceiver makers as customers), GlobalFoundries (which bought the Singapore photonics foundry AMF in Nov 2025), TSMC (COUPE platform, mainly for CPO), and UMC, which has started volume wafers in Singapore. Others are Intel (mostly internal), STMicroelectronics (its PIC100 process is used by Amazon-related and other designs) and, in China, CanSemi (Yuexin) and others. It is hard because yield depends on nanometre-scale waveguide roughness, the processes are not interchangeable between foundries, and customers need months to move a design. Wafer test and fibre attach are also bottlenecks.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > axti20261101_10q.htm 0001051627 AXT INC false --12-31 Q3 2026 232 164 0.001 0.001 2,000 2,000 883 883 883 883 8,361 8,229 0.001 0.001 120,000 70,000 65,574 65,574 55,237 55,237 3 0 0 0 0 0 0 0 0 85.5 85.5 85.5 75.0 58.5 39 25 40 32,417 0 0 0 0 0 0 0 0 0 0 4 3 12 1 0 0 0 0 0 4 0 100 100 883,000 883,000 883,000 0.001 1 1 1 2 5 5 0 5 5 1 1 12 0 1 0.25 1 1 1 5 3 5 false false false false Certificates of deposit with original maturities of more than three months. As of September 30, 2026, Tongmei’s noncontrolling interests and redeemable noncontrolling interests totaled approximately 14.5%. AXT rem...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 12 hits, 10-Q filed 2026-11-13 [not checked yet]
  > For all these reasons, Syntec Optics is able to deliver products to our clients that are lighter, smaller, and suitable for cutting edge technology products, including the newly evolving silicon photonics industry.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226051866/form10-q.htm
- STMicroelectronics N.V. (STM, STMEF) 10 hits, also in our research, 20-F filed 2026-02-26 [not checked yet] [weak match]
  > stm-20251231 False FY 2025 0000932787 http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherOperatingIncomeExpenseNet http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- Lightwave Logic, Inc. (LWLG) 8 hits, 10-Q filed 2026-11-13 [not checked yet]
  > Our Perkinamine® family of EO polymer materials is engineered for integration into silicon photonics (“SiPh”) and other photonic integrated circuit (“PIC”) platforms.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326001485/lwg_10q-093026.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 8 hits, also in our research, 20-F filed 2026-04-30 [not checked yet]
  > During the last two years, we have initiated plans to invest an aggregate of $920 million in capital expenditures (primarily machinery and facilities), mainly to expand our silicon photonics (SiPho) and silicon germanium (SiGe) capacity and capabilities, as well as to enhance our power, next-generation and other capacity.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- GLOBALFOUNDRIES Inc. (GFS) 7 hits, also in our research, 20-F filed 2026-02-27 [not checked yet]
  > Our portfolio includes six differentiated product lines: power, ultra-low power Complementary Metal-Oxide Semiconductor (“CMOS”), silicon photonics, radio frequency (“RF”), and feature-rich CMOS, and in 2025, we’ve expanded our customizable Intellectual Property (“IP”) offerings and RISC-V expertise, with the acquisition of MIPS Holding, Inc.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- ALLIENT INC (ALNT) 6 hits, 10-K filed 2026-03-05 [not checked yet] [weak match]
  > ALLIENT INC_December 31, 2025 http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent 0000046129 2025 FY P5Y P5Y P3Y P3Y P3Y P3Y http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent P1Y P14Y3M18D P13Y10M24D P10Y7M6D 12497000 http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent P30D http://xbrl.sec.gov/country/2025#US http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http:/...
  https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Co-Packaged Optics 3000-14000 CPO/silicon photonics serve as a conduit for light propagation and leverage the established CMOS ecosystem, encompassing front-end and back-end processes, to realize high-density photonic integrated circuits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > As silicon photonics matures and moves to high-volume-production in the coming years, we expect that our leadership positions in combined electrical and optical test may provide new growth.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [not checked yet] [weak match]
  > jbl-20260831 FALSE 2026 FY 0000898293 http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure jbl:year jbl:segment jbl:country 0000898293 2025-09-01 2026-08-31 0000898293 2026-02-28 0000898293 2026-10-20 0000898293 2026-06-01 2026-08-31 0000898293 2026-08-31 0000898293 2025-08-31 0000898293 2024-09-01 2025-08-31 0000898293 2023-09-01 2...
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- Tronox Holdings plc (TROX) 6 hits, 10-K filed 2026-02-20 [not checked yet] [weak match]
  > Jones Former Senior Vice President and CFO, Cooper Tire & Rubber Company Stephen Jones Former President and CEO, Covanta Holding Corporation Moazzam Khan Managing Director, Cristal International Holdings BV Sipho Nkosi Former CEO, Exxaro Resources Limited Lucrece Foufopolous-De Ridder Former Executive Vice President, Borealis John Romano Chief Executive Officer, Tronox Jean-Francois Turgeon Former Co-Chief Executive Officer, Tronox Other information regarding our executive officers, members of the Board of Directors, including its audit committee and audit committee financial experts, as well...
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000006/trox-20251231.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [not checked yet]
  > 18 Table of Contents Demand for our products is influenced by conditions in the semiconductor industry and in the end markets served by our customers, including demand related to generative AI, silicon photonics and power semiconductors such as silicon carbide and gallium nitride.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [not checked yet]
  > Our portfolio also includes silicon photonics, CPO, OCS, and other advanced optical technologies that support evolving AI datacenter architectures.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- ADTRAN Holdings, Inc. (ADTN) 4 hits, 10-K filed 2026-02-26 [not checked yet]
  > In addition, we focus on vertical optical technologies like Silicon Photonics, as well as microelectronics in order to differentiate and fully control the vertical value stack of our solutions.
  https://www.sec.gov/Archives/edgar/data/926282/000119312526073878/adtn-20251231.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 4 hits, 10-K filed 2026-02-20 [not checked yet]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- Credo Technology (DustPhotonics acquisition) (CRDO) [research]
  > Designs SiPho PICs (DustPhotonics bought for $1.3B total purchase consideration); fabless, uses foundries
- Everbright Photonics / Xingyao Photonics (星钥光子) (no ticker) [research]
  > 8-inch silicon photonics platform (line opening around end-2026)
- Guangzhou Yuexin (CanSemi) (no ticker) [research]
  > 12-inch SiPh volume line 90-65 nm, completed 2025
- Himax Technologies (wafer-level optics for CPO, with FOCI) (HIMX) [research]
  > Wafer-level optics for CPO fibre coupling; not PICs
- Intel (INTC) [research]
  > 300mm SiPh with heterogeneously integrated InP lasers (foundry and in-house)
- Marvell Technology / Lumentum (announced combination) (LITE, MRVL) [research]
  > Designs SiPho PICs (Marvell via Inphi); November 2026 announced Marvell-Lumentum combination covering SiPho, InP, SiGe
- SMIC (pre-development) (0981.HK, 688981.SS) [research]
  > Reportedly only R&D and small-batch SiPh tape-outs
- Samsung Electronics (Foundry) (005930.KS) [research]
  > Silicon photonics foundry service (newly launched)
- SkyWater Technology (SKYT) [research]
  > US specialty foundry that cited silicon photonics among advanced technologies; whether it runs volume SiPh wafers was not confirmed
- TSMC (2330, 2330.TW, TSM) [research]
  > COUPE SiPh (PIC plus EIC stacking) for CPO and pluggables Silicon photonics engine die and COUPE packaging (SoIC stacking of photonic die with electronic die) for CPO
- United Microelectronics (UMC) (UMC) [research]
  > 12-inch silicon photonics wafers (Singapore Fab 12i) for SILITH; own 12-inch platform in 2027 based on licensed imec iSiPP300
- X-FAB Silicon Foundries (XFAB.PA) [research]
  > Open-platform silicon photonics (and SiN with Ligentec); data-center design wins including an actuator for optical circuit switches

Buyers (they say they purchase it): Infleqtion, Inc. (INFQ, INFQ-WT); Aurora Innovation, Inc. (AUR); JUNIPER NETWORKS INC (JNPR)

## PAM4 optical DSPs (3nm, 200G/lane for 1.6T)

Every pluggable optical module has a small chip, the DSP (digital signal processor), that cleans up the high-speed electrical signal coming from the switch or GPU before it is turned into light, and does the reverse on the receive side. At 200 Gb/s per lane the signal uses four voltage levels (PAM4) and is so distorted by the copper path that the chip must run heavy digital equalisation and error correction, which only works economically on leading-edge silicon (TSMC 3nm). It is made like any big logic chip: designed by a fabless company, produced at TSMC, then packaged and tested in Asia. Broadcom and Marvell dominate (a Chinese industry post, not verified, puts them at about 90% of 800G/1.6T datacom share); Credo and MaxLinear are small but growing, and Chinese module makers are hunting for domestic alternatives. It is hard because the design needs rare mixed-signal/SerDes teams, a 3nm mask set costs tens of millions of dollars, TSMC 3nm capacity is shared with GPUs, and module makers need roughly two years to qualify a new DSP with hyperscalers.

- Credo Technology Group Holding Ltd (CRDO) 3 hits, also in our research, 10-K filed 2026-06-15 [not checked yet]
  > Comprehensive Family of Connectivity Solutions: Our extensive solutions portfolio includes ZeroFlap AECs, Optical PAM4 DSPs, PCIe retimers, Line Card PHYs, SerDes Chiplets for Multi-Chip 8 Module (MCM) package integration and SerDes IP licensing.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- Broadcom (AVGO) [research]
  > Taurus BCM83640 3nm 1.6T PAM4 optical DSP
- Innolight (中际旭创) and Eoptolink (新易盛) (300308.SZ, 300502.SZ) [research]
  > Module makers (buyers of DSPs), not DSP makers; listed to avoid misclassification. Any in-house DSP is unverified.
- MACOM Technology Solutions (MTSI) [research]
  > Named competitor of Marvell; 100G/lane driver/TIA and PHY chips; optical DSP not confirmed
- Marvell Technology (MRVL) [research]
  > PAM and coherent-lite optical DSPs (Ara 3nm 1.6T), drivers, TIAs, SiPh, LPO chipsets
- MaxLinear, Inc. (MXL) [research]
  > Keystone PAM4 DSP (800G/1.6T class); Rushmore 1.6T-capable optical products in development
- MediaTek Inc. (2454) [research]
  > Named competitor in Marvell 10-K; optical DSP product not confirmed
- Montage Technology (澜起科技) (688008 (STAR MARKET, HKEX LISTING STATUS UNVERIFIED)) [research]
  > Named as a competitor in Marvell's 10-K; optical DSP/retimer product status not confirmed by sources read. Known for memory interface chips; my knowledge only.
- Semtech Corporation (SMTC) [research]
  > 100G/lane driver/TIA chips per Chinese press (one of three producers with Marvell and MACOM); not a confirmed 200G DSP maker

## TIAs and laser/modulator drivers

A photodiode in an optical receiver produces a tiny, noisy current when light arrives. A transimpedance amplifier (TIA) is the first chip that turns that current into a clean voltage that the next chip (the DSP) can read. On the transmit side a driver chip supplies the fast, precise electrical swing that switches a laser or modulator on and off to write data onto light. Both are analog chips made on high-speed silicon-germanium (SiGe BiCMOS) processes, or increasingly CMOS, at foundries such as Tower, GlobalFoundries, TSMC and STMicro. They are small and cheap next to lasers and DSPs, but every transceiver needs several, and at 200G per lane the designs must be redone and requalified with a specific laser/photodiode pairing, so qualified suppliers are few. MACOM, Semtech, Broadcom, Marvell (Inphi), Analog Devices and MaxLinear/Credo (often bundled with DSPs) are the main names. In linear-drive (LPO) and co-packaged optics the TIA and driver are being integrated into the DSP or photonic engine, which is the main substitution risk for standalone parts. A 2026 press analysis says TIAs and drivers have joined lasers and DSPs as tight components, but this was a secondary source.

- Credo Technology Group Holding Ltd (CRDO) 4 hits, also in our research, 10-K filed 2026-06-15 [not checked yet]
  > Integrated functional blocks include laser drivers, DSP‑based signal equalization, non‑linear distortion compensation, transmitter signal conditioning, and forward‑error correction.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27 [not checked yet]
  > Laser Driver Based on our expertise in projector, optics, and driver, we have designed a special Glass Broken Detection (“GBD”) mechanism on our projector.
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 2 hits, also in our research, 10-K filed 2025-11-14 [not checked yet]
  > We provide a complete product portfolio of Transimpedance Amplifier (TIAs), Modulator Drivers, Lasers and Photodetectors, to support single-mode, multi-mode and silicon photonics based transceivers and, in some cases, individual component designs are optimized for use together as a chipset.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359425000054/mtsi-20251003.htm
- COHERENT CORP. (COHR) 1 hits, 10-K filed 2025-08-15 [not checked yet] [weak match]
  > iivi-20250630 FALSE 2025 FY 0000820318 http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOther...
  https://www.sec.gov/Archives/edgar/data/820318/000082031825000014/iivi-20250630.htm
- Analog Devices (ADI) [research]
  > High-speed TIAs and drivers (Maxim heritage)
- Broadcom (AVGO) [research]
  > In-house and merchant TIAs/drivers bundled with DSPs and lasers (unverified)
- Marvell Technology, Inc. (MRVL) [research]
  > Laser drivers, TIAs and LPO chipsets, alongside PAM4 DSPs, silicon photonics and CPO
- MaxLinear (MXL) [research]
  > 800G PAM4 DSPs with integrated drivers and TIA companion chips (own knowledge)
- Semtech (SMTC) [research]
  > FiberEdge TIAs and drivers for PAM4 data-center optics (from own knowledge; SEC search for 'FiberEdge' returned nothing)

## Free-space optical isolators

An optical isolator is a one-way valve for light. Lasers in optical transceivers are easily destabilised if even a tiny amount of their own light reflects back from a lens or fibre end, so a small isolator sits right after the laser and lets light out but blocks reflections. It is a stack of three parts: a polarizer, a Faraday rotator (a thin slice of magneto-optic crystal that twists the light's polarisation when placed in a magnetic field) and a second polarizer, held together by a small permanent magnet. The rotator is the hard part: it is a single-crystal film or bulk garnet (Bi-substituted rare-earth iron garnet grown on a garnet substrate, or TGG/TSAG bulk crystal) that must be grown, sliced, polished to optical flatness and coated. The isolator is then assembled and aligned to a few hundredths of a degree and diced into tiny cubes. Single-mode EML and silicon-photonics transceivers, and the external laser sources for co-packaged optics, need one or more per optical lane, so volumes rise with every 800G/1.6T port. Production is concentrated in a few Japanese and Chinese crystal and optics specialists, and rotator output, not assembly, is the bottleneck. Specific capacity, maker shares and names beyond those below were not verified in this pass.

- Mynaric AG (MOYFF, MYNA) 2 hits, 20-F filed 2024-05-17 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1850453/000095017024061880/myna-20231231.htm
- IonQ, Inc. (IONQ) 1 hits, 10-Q filed 2026-08-10 [not checked yet]
  > The acquisition supports the Company’s quantum platform roadmap by adding free-space optical communications, photonic systems engineering, and secure data transmission capabilities to the Company’s existing quantum products.
  https://www.sec.gov/Archives/edgar/data/1824920/000119312526341001/ionq-20260630.htm
- VIAVI SOLUTIONS INC. (VIAV) 1 hits, 10-K filed 2025-08-11 [not checked yet] [weak match]
  > viav-20250628 0000912093 false 2025 FY P3Y P1Y P1Y http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P3Y P1Y P3Y P5Y http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#O...
  https://www.sec.gov/Archives/edgar/data/912093/000091209325000096/viav-20250628.htm
- Coherent (COHR) [research]
  > Optical isolators (passive optics) for datacom transceivers; Faraday rotator materials (in-house growth of specialty materials; rotator specifically not quoted)
- Fujian Castech Crystals (Fuzhou Fujing) (002222.SZ) [research]
  > Crystals and magneto-optic products incl. Faraday rotators/isolator cores
- GRANOPT (no ticker) [research]
  > Faraday rotators (bismuth-substituted garnet) and isolator components
- Henan Xinyu Guangke (no ticker) [research]
  > Isolator cores per map record
- IPG Photonics (IPGP) [research]
  > Isolators within its optical component portfolio, mainly for fibre lasers; datacom relevance not shown
- Shin-Etsu Chemical (4063.T) [research]
  > Faraday rotators and isolators (long-standing Japanese supplier per older article on map record; current status unverified)

## Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO

Inside every optical transceiver and co-packaged optics engine, light leaves a laser or a chip as a diverging beam only a few microns wide, and it must be pushed into an optical fiber about as thin as a hair. Tiny lenses do this focusing and collimating: single glass-molded aspheric lenses (a curved glass pellet pressed in a heated mold), arrays of many micro-lenses on one plate (one per laser channel, 4 to 16 per module or engine), and silicon lenses, which are micro-lens arrays etched into a silicon wafer because silicon is transparent at the infrared wavelengths (1310 nm) used in data-center links. Glass lenses are made by precision molding of glass preforms; silicon and wafer-level lenses are made like chips, with photolithography, etching or imprinting on whole wafers and then dicing. Chinese suppliers (Lante Optics, Union Optech, Focuslight) are the names most cited for datacom, with Himax (Taiwan) in wafer-level optics for CPO. The difficulty is sub-micron shape accuracy and batch-to-batch consistency, so that thousands of lenses per module line align with lasers without active tuning, plus the cleanroom and etch capacity for silicon versions. Most capacity and customer data is from Chinese press and forums, not filings.

- INTEST CORP (INTT) 4 hits, 10-K filed 2026-03-12 [not checked yet]
  > Alfamation Wafer-Level Optical component Tester (WALOT ™ ) : WALOT ™ is a fully automated test system designed to test passive optical components at Wafer-level, such as diffractive optical elements (“ DOE ”), meta optical elements (“ MOE ”) and micro lens array (“ MLA ”).
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, also in our research, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > 39 Table of Contents The following table sets forth the features of our wafer level optics products: ​ Product ​ ​ ​ Features Refractive Optical Lens ​ ● for Micro Lens Array(MLA) illumination diffuser, lighting control, flux illumination lens, collimation lens, and compact size camera lens ● provide multi-layer solution including optical AR coating, IR-cutting filter coating, aspheric surface ● double-side manufacture process ● already in mass production ​ Diffractive Optical Element (DOE) ​ ● computational imaging, flux illumination, dot projector for 3D sensing, 3D reconstruction, gesture a...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Lucid Group, Inc. (LCID) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > • Lucid’s Micro Lens Array (“MLA”) Lighting.
  https://www.sec.gov/Archives/edgar/data/1811210/000162828026011053/lcid-20251231.htm
- CUTERA INC (CUTR) 1 hits, 10-K filed 2024-05-10 [not checked yet]
  > Clinical studies were conducted to support an FDA clearance in October 2018 for treatment of acne scars on patients with Fitzpatrick skin types II-V when used with the PICO Genesis FX Micro Lens Array (“MLA”) hand piece attachment.
  https://www.sec.gov/Archives/edgar/data/1162461/000162828024022628/cutr-20231231.htm
- Thunder Power Holdings, Inc. (AIEV) 1 hits, 10-K filed 2025-03-31 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, D.C. 20549 FORM 10-K ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended December 31 , 2024 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Commission file number: 001-41424 Thunder Power Holdings, Inc. (Exact name of registrant as specified in its charter) Delaware 87-4620515 (State or other jurisdiction of incorporation or organization) (I.R.S. Employer Identification No.) 221 W 9th St #848 Wilmington , Delaware 19801 (Address...
  https://www.sec.gov/Archives/edgar/data/1912582/000121390025026239/ea0235674-10k_thunder.htm
- Coherent Corp. (COHR) [research]
  > Makes micro-optics in-house for its transceivers (not verified here)
- Focuslight Technologies (炬光科技) (688167.SS) [research]
  > Reported by one article as the only domestic mass producer of silicon lenses (wafer-level micro-optics, from its Swiss/German LIMO and Suzhou fabs)
- Lante Optics (蓝特光学) (688127.SS) [research]
  > Glass-molded aspheric lenses and lens arrays for optical modules
- LightPath Technologies (LPTH) [research]
  > Precision molded glass aspheric optics; fiber collimators now a very small part of activity
- Union Optech (宇瞳光学) (300790.SZ) [research]
  > Glass-molded aspheric lenses for 800G modules (sampling)

## Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies

A fiber array unit is a tiny glass block with precisely etched grooves that holds a row (or grid) of optical fibers side by side, so that every fiber lines up with a matching light port on a photonic chip. It is the physical joint between the light-carrying fibers and the silicon photonics chip inside a transceiver or a co-packaged optics engine. It is made by cutting or etching grooves in glass or silicon, laying in stripped fibers, gluing and lidding them, then polishing the end face to an exact angle; every step must hold sub-micron tolerances or light is lost. In CPO a fiber shuffle (a harness that rearranges many fibers) feeds each array. Chinese makers (TFC, Agix/Advanced Fiber Resources) and a few Japanese and US firms dominate. It is hard because of the alignment precision, the glue and polish know-how, and each design being customer-specific and qualified one customer at a time.

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [not checked yet] [weak match]
  > DEFAULTS, DIVIDEND ARREARAGES AND DELINQUENCIES.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Himax Technologies, Inc. (HIMX) 6 hits, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Kyverna Therapeutics, Inc. (KYTX) 2 hits, 10-K filed 2024-03-26 [not checked yet]
  > Other academic institutions involved in a combination of named patient activities, investigator-initiated trials and translational collaboration include Charité-Universitätsmedizin Berlin, Department of Rheumatology and Clinical Immunology, Friedrich-Alexander-Universität (FAU) Erlangen-Nürnberg, Heinrich Heine Universität Dusseldorf, University Medical Center Hamburg Eppendorf and Taichung Veterans General Hospital, with areas of focus across neurology, rheumatology, biomarkers and lymphodepletion.
  https://www.sec.gov/Archives/edgar/data/1994702/000095017024036481/kytx_10k_2023_1231.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- D-Wave Quantum Inc. (QBTS) 1 hits, 10-K filed 2026-02-26 [not checked yet]
  > Florida Atlantic University: In January 2026, we announced that Florida Atlantic University (" FAU ") signed an agreement to purchase and install an Advantage2 annealing quantum computer at its Boca Raton campus.
  https://www.sec.gov/Archives/edgar/data/1907982/000190798226000026/qbts-20251231.htm
- ESGL Holdings Ltd (OIO, OIOWW) 1 hits, 20-F filed 2025-04-29 [not checked yet] [weak match]
  > DEFAULTS, DIVIDEND ARREARAGES AND DELINQUENCIES 60 ITEM 14.
  https://www.sec.gov/Archives/edgar/data/1957538/000164117225006599/form20-f.htm
- Advanced Fiber Resources (光库科技), via subsidiary Agix (300620.SZ) [research]
  > Fiber array units for transceivers
- Asia Optical (玉晶光 as titled in source; entity unclear) (no ticker) [research]
  > Reported FA/FAU positioning, unconfirmed
- Browave (波若威) (3163) [research]
  > FAU and fiber shuffle box lines for CPO; reported on Nvidia Vera Rubin platform
- Corning (GLW) [research]
  > Optical fiber and connectivity (FAU/CPO fiber-routing role per the task list; product-level FAU evidence not retrieved in this pass)
- FOCI Fiber Optic Communications (上詮) (3363.TWO) [research]
  > Silicon photonics connectors and fiber attach for CPO (partner of Himax and TSMC-ecosystem CPO)
- Fujikura (5803.T) (5803) [research]
  > Fiber connectivity, CPO-related development per blog; FAU not confirmed
- Furukawa Electric (5801.T) (5801) [research]
  > Compact 12-core CPO connector (per blog); FAU not confirmed
- Hakusan, Senko, Sanwa Technologies (no ticker) [research]
  > MT/TMT ferrules and connectors (map record)
- Henan Shijia Photons (仕佳光子) (688313.SS) [research]
  > AWG chips, MPO/MMC and FAU arrays (investor commentary); funding MPO/MMC capacity
- Hengdong Light (珩东光) (no ticker) [research]
  > Fiber array units
- Suzhou TFC Optical Communication (天孚通信) (300394.SZ) [research]
  > FAUs for CPO, ELS modules, 1.6T optical engines, passive couplers
- US Conec (no ticker) [research]
  > MT/TMT ferrules and MTP/MMC connectors

Buyers (they say they purchase it): XERIANT, INC. (XERI)

## Micro thermoelectric coolers (TEC)

A micro thermoelectric cooler (TEC) is a solid-state heat pump, a few millimetres across. Two thin ceramic plates sandwich many tiny pillars of bismuth telluride semiconductor; when current flows, one plate gets cold and the other hot (the Peltier effect). Inside an optical transceiver or a co-packaged-optics external laser source, the TEC sits under the laser (an EML or high-power CW laser) and holds it at a fixed temperature, because the laser's wavelength and power drift with heat and must stay locked to a narrow channel. TECs are made by casting or growing bismuth telluride ingots, slicing them into wafers, dicing the wafers into pillars a few tenths of a millimetre wide, and soldering the pillars between metallised ceramic plates (alumina or aluminum nitride). The micro-scale assembly is the hard part: tiny pillars, tight flatness, thousands of thermal cycles and hermetic-package compatibility, all needing long customer qualification. Ferrotec (Japan) is the best-documented volume maker; Tark (ex Laird Thermal Systems), Coherent (captive), Phononic and Sheetak are other named makers, with Chinese suppliers growing. Some silicon-photonics designs avoid TECs by using uncooled lasers.

- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [not checked yet]
  > Datacom transceivers and components for datacom transceivers 800G/1.6T transceivers, CPO, VCSELs, EMLs, silicon photonics, ICs, isolators, and thermoelectric coolers; 400G/lane components supporting 3.2T and 6.4T.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Ferrotec Holdings (6890.T) [research]
  > Micro thermoelectric modules for optical transceivers (1.6T)
- Guangdong Fuxin Technology (688662) [research]
  > Thermoelectric modules (unverified, from map record)
- KELK (no ticker) [research]
  > Thermoelectric coolers for TOSA packages and lasers
- Phononic (no ticker) [research]
  > Thermoelectric modules; says it partnered with Fabrinet (NYSE:FN) in 2020 to scale volume production and has regional supply arrangements for optical transceivers
- Sheetak Inc. (no ticker) [research]
  > uCENTUM miniature TECs for optoelectronics, launched Jan 2026
- Tark Thermal Solutions (formerly Laird Thermal Systems) (no ticker) [research]
  > OptoTEC MBX micro-TECs, as small as 1.5 x 1.1 mm, for 800G/1.6T/3.2T pluggables

## OCS MEMS mirror arrays and 2D fiber collimator arrays

An optical circuit switch (OCS) moves a beam of light from one fiber to another without converting it to electricity. Inside are two tiny silicon chips, each holding hundreds of microscopic mirrors that tilt a few degrees under electrical control. Each fiber ends in a small lens (a collimator) that turns its light into a narrow beam in free space, and the mirror pair aims each beam at the chosen output fiber. The mirrors are made with semiconductor-style MEMS processes (etching and bonding silicon wafers). They are then assembled, aligned to micron precision and sealed, and a monitor beam tracks each mirror. The only confirmed volume producers are in-house: Lumentum, which sells R64 and R300 switches, and Google, with its own Palomar design. No merchant supplier of mirror arrays to third parties has been identified. It is hard because mirror yield, long-term stability, alignment and hermetic packaging are all tuned inside the switch maker.

- CORETEC GROUP INC. (CRTG) 4 hits, 10-Q filed 2024-08-14 [not checked yet] [weak match]
  > crtg20240630_10q.htm Q2 2024 --12-31 false 0001375195 false false false false 15 15,000,000 15 16 10 0 0001375195 2024-01-01 2024-06-30 thunderdome:item iso4217:USD 0001375195 2023-04-01 2023-06-30 0001375195 2024-04-01 2024-06-30 0001375195 2023-01-01 2023-06-30 0001375195 crtg:WetLaboratoryInOfficeHeadquartersMember 2021-12-14 0001375195 crtg:AnnArborMichiganMember 2022-05-01 0001375195 stpr:MI 2023-06-30 0001375195 stpr:MI 2024-06-30 0001375195 crtg:WarrantPurchaseAgreementWithInvestorMember 2024-06-17 0001375195 crtg:WarrantPurchaseAgreementWithInvestorMember 2024-06-17 2024-06-17 xbrli:sh...
  https://www.sec.gov/Archives/edgar/data/1375195/000143774924026718/crtg20240630_10q.htm
- Semilux International Ltd. (SELX) 2 hits, 20-F filed 2025-11-10 [not checked yet]
  > ADB headlight technology primarily includes mechanical shutters, LED matrix beams, Digital Micromirror Devices (DMD), LCD, micro Adaptive Front-Lighting System ( μAFS ), and laser scanning.
  https://www.sec.gov/Archives/edgar/data/1990950/000121390025108334/ea0262667-20f_semilux.htm
- Accelink Technologies (002281.SZ) [research]
  > 320x320 OCS shown at OFC 2026 per map record; switching engine technology not confirmed as MEMS.
- DiCon Fiberoptics (no ticker) [research]
  > MEMS-based optical switches and fiber collimators historically. Role in AI OCS arrays unverified.
- Google (Alphabet) (GOOGL) [research]
  > Palomar OCS with a home-grown internal MEMS design. Captive use, not sold.
- Lumentum (LITE) [research]
  > In-house 2D MEMS tilting-mirror arrays and optics for its OCS (an NxN switch needs 2N mirrors)
- Omnitron Sensors (no ticker) [research]
  > Develops MEMS micromirror and optical switching technologies (a web search mention only); no link to hyperscalers shown.
- Polatis (HUBER+SUHNER) (HUBN.SW) [research]
  > Piezo beam-steering optical circuit switches (a substitute for MEMS)

## Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane

A modulator is the part of an optical link that imprints data onto laser light by switching it on and off or shifting its phase extremely fast. Lithium niobate is a crystal whose optical properties change cleanly and linearly when voltage is applied. In thin-film form (a sub-micron crystal layer bonded onto a silicon wafer with an oxide layer, called LNOI) it can drive a modulator at 100+ GHz bandwidth with low voltage and low loss, which silicon modulators struggle to do at 400G per lane. In a transceiver or co-packaged optics engine it would sit between a continuous-wave laser and the fiber, replacing InP EMLs or silicon modulators for 1.6T and 3.2T links and coherent data-center interconnect. It is made by bonding or ion-slicing (smart-cut) a thin LN layer onto a carrier wafer, then etching waveguides and adding electrodes in a semiconductor-style fab; lithium niobate etching is the hard step. The field is early: HyperLight (private, US) is the best-known platform company, with UMC/Wavetek announced as volume foundry in March 2026; Japanese incumbents (Sumitomo Osaka Cement, Fujitsu Optical Components) make bulk-LN modulators for telecom; Chinese firms are active. Volume 400G/lane data-center shipments are not yet established, so this is mainly an option on future capacity. Most claims here are hypothesis-class because only SEC-filing evidence could be opened and the web search budget was one query.

- Quantum Computing Inc. (QUBT) 2 hits, also in our research, 10-Q filed 2026-11-09 [not checked yet]
  > NHanced strengthens QCi’s production infrastructure for nanophotonics and thin-film lithium niobate (“TFLN”) technologies while increasing production capacity, operational flexibility and U.S.-based manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet]
  > On July 29, 2025, Old Xanadu and HyperLight Corporation announced research relating to thin-film lithium niobate photonic chips, demonstrating waveguide losses below 2 dB/m.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [not checked yet]
  > Thin-Film Lithium Niobate (TFLN) Thin-film lithium niobate technologies leverage the electro-optic properties of crystalline materials to achieve high-speed modulation.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Advanced Fiber Resources (Agiltron/Agix, 光库科技) (300620) [research]
  > LN modulators (bulk; thin-film development reported, unverified)
- EMCORE Corp (EMKR) [research]
  > Lithium niobate wafer fabrication and LN-based devices (bulk LN, not thin-film evidenced)
- Fujitsu Optical Components / 1Finity (no ticker) [research]
  > LN-based coherent modulators (telecom); thin-film status unverified
- HyperLight Corporation (no ticker) [research]
  > TFLN modulators and chiplet platform, 110 GHz fiber-pigtailed modulators, 1.6T-DR8 reference design
- Sumitomo Osaka Cement (5232) [research]
  > LN optical modulators (bulk/telecom; thin-film variants reported, unverified)
- UMC / Wavetek (foundry partner) (2303) [research]
  > Foundry manufacturing of HyperLight TFLN chiplets on 6-inch (Wavetek) and 8-inch (UMC)

## Indium phosphide (InP) substrates, 2- to 6-inch

An indium phosphide substrate is a thin, polished disc of a single crystal that works as the blank 'floor' on which laser and photodetector layers are grown. Every high-speed optical transmitter laser (EML, DFB/CW lasers) and receiver photodiode in AI data-centre transceivers is built on top of one, because InP is the material that emits and detects the 1310/1550 nm light used in fibre links. The crystal is made by melting indium and phosphorus in a pressurised or encapsulated crucible and freezing it slowly from one end (vertical gradient freeze, VGF, or vertical Bridgman) so a single crystal forms; the ingot is then sawn, ground, polished and cleaned to an atomically smooth 'epi-ready' surface. Phosphorus is volatile and the crystal is soft and fragile, so yields are low and growth takes days per ingot. Three suppliers (Sumitomo Electric, AXT with Beijing Tongmei, JX Advanced Metals) dominate; China's export permits since Feb 2025 and the lack of fast new crystal-growth capacity are what make it a bottleneck.

- AXT INC (AXTI) 39 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > Statements relating to our expectations regarding the receipt of export permits for our indium phosphide substrates, results of operations, market and customer demand for our products, our ability to expand our markets or increase sales, emerging applications using chips or devices fabricated on our substrates, including the use of InP wafer substrates in artificial intelligence (“AI”) applications, revenues from long-term supply agreements with customers, the development and adoption of new products, applications, enhancements or technologies, the life cycles of our products and applications,...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Broadcom Inc. (AVGO) 6 hits, 10-K filed 2025-12-18 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16 [not checked yet]
  > Conventional InGaAs photodetectors are generally manufactured on relatively small InP substrates, commonly in the two- to four-inch range.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2026-08-14 [not checked yet]
  > These include InP substrates, ICs, DSPs, mechanical housings, and optical components, and we commonly refer to them as raw materials.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Freiberger Compound Materials (no ticker) [research]
  > InP substrates (4-inch commercial; about 6-inch crystal grown in an EU project), plus GaAs
- JX Advanced Metals (5016.T) [research]
  > InP substrates (semi-insulating and n-type)
- Sumitomo Electric Industries (5802.T) [research]
  > VB-grown InP substrates (Itami), semi-insulating and n-type, including 6-inch
- Vital Materials (先导) (no ticker) [research]
  > Compound semiconductor substrates (named by AXT as a substrate competitor; InP-specific output not confirmed here)
- Wafer Technology Ltd (IQE subsidiary) (no ticker) [research]
  > InP and GaAs substrates historically grown in Milton Keynes; current InP output and scale not verified.
- Wuhan Tianyuan / Zhongxun Semiconductor (no ticker) [research]
  > InP substrates (pre-revenue)
- Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) (002428) [research]
  > InP substrates through subsidiary Yunnan Xinyao (Lincang Xinyuan Germanium group); 6-inch epi process developed with Jiufengshan Lab.
- Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao (002428.SZ) [research]
  > 4-inch InP substrates (Yunnan Xinyao subsidiary)

## InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)

An InP epitaxial wafer is a thin slice of indium phosphide crystal on which a stack of ultra-thin crystal layers has been grown atom layer by atom layer in a reactor (MOCVD) that flows metal-organic and hydride gases over the hot wafer. The stack is the light-emitting or light-sensing heart of the lasers and photodiodes inside optical transceivers: layer thickness and composition set the wavelength, power and speed of the final chip. The laser maker then etches, regrows, cleaves and tests it. Most volume is grown in-house by integrated laser makers (Lumentum, Coherent, Broadcom, Mitsubishi, Sumitomo Electric); merchant growers (IQE, IntelliEPI, Sumitomo Chemical, LandMark, VPEC and some Chinese houses) serve fabless and smaller chip makers. It is hard because reactor recipes take years to tune, uniformity on larger wafers is difficult, substrates and phosphine/arsine are scarce, and customers need over a year to requalify a new epi source.

- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [not checked yet]
  > ​ First, the MOCVD epitaxy steps play a crucial role and we are continuing to penetrate the market with our Lumina MOCVD InP Platform as leading photonics customers expand capacity.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Applied Optoelectronics (in-house) (AAOI) [research]
  > Captive InP laser epi by MBE and MOCVD
- Broadcom (AVGO) [research]
  > Captive InP epi
- Coherent Corp. (COHR) [research]
  > In-house InP epi in Sherman TX and Jarfalla Sweden fabs, moving to 6-inch
- IQE plc (IQE.L) [research]
  > InP epiwafers for lasers and PDs, and InP epi for SiPh hybrid integration (Cardiff, Newport)
- Intel (300mm InP-on-Si photonics) (INTC) [research]
  > Captive III-V on 300mm SiPh
- IntelliEPI (英特磊) (4971.TWO) [research]
  > MBE-grown InP epiwafers (PD, laser, HBT)
- LandMark Optoelectronics (聯亞光電) (3081, 3081.TWO) [research]
  > InP epiwafers for CW DFB lasers, PDs and laser front end InP epi, largely captive for own CW DFB lasers, also merchant
- Lumentum Holdings (LITE) [research]
  > Captive InP epi for EML/CW lasers
- Mitsubishi Electric (6503) [research]
  > Captive InP epi for EML and PIN-PD
- Sanan Optoelectronics (600703) [research]
  > In-house InP epitaxy for 6-inch InP optical chips; epi capacity toward ~6,000 wafers/month
- Sumitomo Chemical (4005.T) [research]
  > 4-inch InP epiwafers (Ibaraki)
- Sumitomo Electric (5802) [research]
  > Captive InP epi for lasers and PDs
- Visual Photonics Epitaxy (VPEC) (2455) [research]
  > Merchant III-V epi (GaAs, InP)
- Wuhan Tianyuan (acquired InP epi entrant) (no ticker) [research]
  > Entered InP epi via CNY 7.5M acquisition (per TrendForce headline; details not read)
- Yuanjie Semiconductor (688498) [research]
  > In-house InP epi for EML/CW DFB

## High-purity indium (6N-7N) and InP polycrystalline feedstock

Refined indium purified to 6N+ and synthesized with red phosphorus into InP polycrystal charge for single-crystal growth. Also feedstock for TMIn.

- Tronox Holdings plc (TROX) 24 hits, 10-Q filed 2026-11-05 [not checked yet]
  > The Company Tronox Holdings plc (referred to herein as "Tronox", the "Company", "we", "us", or "our") operates titanium-bearing mineral sand mines and beneficiation operations in Australia and South Africa to produce feedstock materials that can be processed into TiO 2 for pigment, high purity titanium chemicals, including titanium tetrachloride, and Ultrafine© titanium dioxide used in certain specialty applications.
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm
- Ultra Clean Holdings, Inc. (UCTT) 24 hits, 10-Q filed 2026-10-28 [not checked yet]
  > The Company is a leading developer and supplier of critical subsystems, components, parts, and ultra-high purity cleaning and analytical services, primarily for the semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- LSB INDUSTRIES, INC. (LXU) 23 hits, 10-Q filed 2026-10-29 [not checked yet]
  > The chemical products we primarily manufacture, market and sell are (i) ammonia and urea ammonia nitrate (“UAN”) for agricultural applications, and (ii) high purity and commercial grade ammonia, high purity ammonium nitrate, sulfuric acids, concentrated, blended and regular nitric acid, mixed nitrating acids, carbon dioxide, and industrial grade ammonium nitrate (“LDAN”) and ammonium nitrate (“AN”) solutions for industrial applications.
  https://www.sec.gov/Archives/edgar/data/60714/000119312526437807/lxu-20260930.htm
- ENTEGRIS INC (ENTG) 18 hits, 10-Q filed 2026-10-29 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > (“ChaoYang LiMei”), ChaoYang XinMei High Purity Semiconductor Materials Co., Ltd.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- OFS Capital Corp (OFS, OFSSH, OFSSO) 14 hits, 10-Q filed 2026-10-30 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1487918/000148791826000091/ofs-20260930.htm
- FREEPORT-MCMORAN INC (FCX) 13 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/831259/000083125926000051/fcx-20260930.htm
- SOLESENCE, INC. (SLSN) 13 hits, 10-Q/A filed 2026-11-10 [not checked yet] [weak match]
  > true 2025 Q3 --12-31 0000883107 SOLESENCE, INC. 0.325 1.750 http://fasb.org/us-gaap/2026#OtherNonoperatingIncome http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent 0000883107 2025-01-01 2025-09-30 0000883107 2025-11-12 0000883107 2025-09-30 0000883107 2024-12-31 0000883107 2025-07-01 2025-09-30 0000883107 2024-07-01 2024-09-30 0000883107 2024-01-01 2024-09-30 0000883107 us-gaap:ProductMember 2025-07-01 2025-09-30 0000883107 us-gaap:ProductMember 2024-07-01 2024-09-30 0000883107 us-gaap:ProductMember 2025-01-01 2025-09-30 0000883107 us-gaap:ProductMember 2024-01-01 2024-09-30 0000883107 us-...
  https://www.sec.gov/Archives/edgar/data/883107/000199937126025094/slsn-10qa_093025.htm
- UNITED THERAPEUTICS Corp (UTHR) 13 hits, 10-Q filed 2026-11-04 [not checked yet]
  > • We and our third-party manufacturers rely upon local municipalities to supply our facilities with clean water, which is subsequently processed into high purity water and used as a key ingredient for several of our commercial drug products.
  https://www.sec.gov/Archives/edgar/data/1082554/000108255426000035/uthr-20260930.htm
- AdvanSix Inc. (ASIX) 12 hits, 10-Q filed 2026-11-04 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1673985/000167398526000061/asix-20260930.htm
- Bon Natural Life Ltd (BON) 12 hits, 20-F filed 2026-01-23 [not checked yet]
  > Natural extract formulation technology platform based on steady state technology with focus on formulation of natural anti-oxidant and functional oligosaccharide to achieve stable output, high purity and absorption rate (“Technical Platform 4”).
  https://www.sec.gov/Archives/edgar/data/1816815/000149315226003270/form20-f.htm
- GREENWAY TECHNOLOGIES INC (GWTI) 12 hits, 10-Q filed 2026-11-13 [not checked yet]
  > Our initial ROI studies of the market for high purity chemicals we produce can provide incredibly rapid payback of investments.
  https://www.sec.gov/Archives/edgar/data/1572386/000149315226051652/form10-q.htm
- RAYONIER ADVANCED MATERIALS INC. (RYAM) 12 hits, 10-Q filed 2026-11-04 [not checked yet] [weak match]
  > ryam-20260926 0001597672 12/31 2026 Q3 FALSE http://fasb.org/us-gaap/2026#IncomeLossFromDiscontinuedOperationsNetOfTax http://fasb.org/us-gaap/2026#AccruedEnvironmentalLossContingenciesCurrent http://fasb.org/us-gaap/2026#AccruedEnvironmentalLossContingenciesNoncurrent xbrli:shares iso4217:USD iso4217:USD xbrli:shares ryam:segment utr:MW xbrli:pure iso4217:EUR ryam:employee 0001597672 2026-01-01 2026-09-26 0001597672 2026-11-02 0001597672 2026-06-28 2026-09-26 0001597672 2025-06-29 2025-09-27 0001597672 2025-01-01 2025-09-27 0001597672 2026-09-26 0001597672 2025-12-31 0001597672 us-gaap:Common...
  https://www.sec.gov/Archives/edgar/data/1597672/000159767226000039/ryam-20260926.htm
- Avantor, Inc. (AVTR) 11 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > avtr-20260930 false 0001722482 12-31 2026 Q3 P1Y0M0D http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent xbrli:shares iso4217:USD iso4217:USD xbrli:shares avtr:segment xbrli:pure avtr:instrument iso4217:EUR 0001722482 2026-01-01 2026-09-30 0001722482 2026-10-23 0001722482 2026-09-30 0001722482 2025-12-31 0001722482 2026-07-01 2026-09-30 0001722482 2025-07-01 2025-09-30 0001722482 2025-01-01 2025-09-30 0001722482 2025-04-01 2025-06-30 0001722482 us-gaap:CommonStockIncludingAdditionalPaidInCapitalMember 2026-06-30 0001722482 us-gaap:RetainedE...
  https://www.sec.gov/Archives/edgar/data/1722482/000162828026067751/avtr-20260930.htm
- AXT Inc. raw-material subsidiaries (no ticker) [research]
  > InP starting material (polycrystal feedstock), plus high-purity Ga, pBN crucibles and B2O3
- Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) (no ticker) [research]
  > China makes about 760 t of the roughly 1,000+ t world refinery output (USGS 2025 estimate, about 1,100 t capacity). Feinan is named in the chain map as a 4N7 maker.
- DOWA Holdings (Dowa Metals & Mining) (5714) [research]
  > Listed in the chain map as a high-purity indium maker, but I found no document that confirms indium production or capacity. Treat as unverified.
- Indium Corporation (no ticker) [research]
  > High-purity indium in 6N and 6N5 grades
- Korea Zinc Co., Ltd. (010130) [research]
  > Refined indium recovered at Onsan (Ulsan) from its zinc circuit. Press says 97 t in 2025. Index Mundi lists capacity of 200 t (undated), and USGS gives 310 t for all of South Korea.
- Nyrstar (Auby, France; Port Pirie, Australia) (no ticker) [research]
  > Indium recovered at the Auby zinc smelter (Index Mundi lists 70 t, undated). Port Pirie was not confirmed.
- Teck Resources Ltd (Trail Operations) (TECK, TECK.B) [research]
  > Primary refined indium, a by-product of zinc refining at Trail BC, sold into the US. Purity is not stated; not shown to be 6N-7N grade.
- Young Poong Corp. (Seokpo smelter) (000670) [research]
  > Indium from zinc smelting at Seokpo. Index Mundi table gives 110 t capacity (undated); market cap not found.

Buyers (they say they purchase it): FTAI Infrastructure Inc. (FIP); ADURO CLEAN TECHNOLOGIES INC. (ADUR); Aqua Metals, Inc. (AQMS); NuCana plc (NCNA); Ocuphire Pharma, Inc. (IRD); AMERICAN BATTERY TECHNOLOGY Co (ABAT); BioNexus Gene Lab Corp (BGLC); Birchtech Corp. (BCHT)

## GaAs substrates (6-inch, for VCSELs)

A gallium arsenide (GaAs) substrate is a thin, polished, near-perfect crystal disc, about 150 mm (6 inch) across. A laser maker grows the ultra-thin light-emitting layers of a VCSEL (a tiny laser that shines straight up out of the chip) on top of it. In AI data centers VCSELs drive short-reach multimode optical links such as active optical cables inside and between racks. The crystal is grown from molten gallium and arsenic in a sealed furnace, usually by the vertical gradient freeze (VGF) method, which cools the melt slowly from the bottom up. It is then sliced, ground, polished and cleaned. Crystal defects become dead lasers, so yield at 6 inches is the hard part. AXT (US, production in China), Sumitomo Electric (Japan) and Freiberger Compound Materials (Germany) are the established merchant suppliers, Vital Materials and other Chinese firms are growing, and Coherent grows its own. Chinese export permits on gallium-based materials add risk.

- AXT INC (AXTI) 45 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet]
  > An example where yield is of special concern is for our six-inch semi-conducting gallium arsenide substrates, which can be used for manufacturing industrial lasers and LED lighting.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Qorvo, Inc. (QRVO) 6 hits, 10-K filed 2026-05-08 [not checked yet]
  > In our GaN and GaAs manufacturing operations, we use several raw materials, including GaN on silicon carbide ("SiC") wafers and GaAs wafers.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Coherent Corp. (COHR) [research]
  > GaAs substrates grown in-house (captive, for its VCSELs); not a merchant seller as far as found
- DOWA Holdings (DOWA Electronics Materials) (5714) [research]
  > GaAs wafers (from my knowledge, unverified)
- Freiberger Compound Materials (no ticker) [research]
  > GaAs substrates (VGF/LEC), Germany
- Sumitomo Electric Industries (5802) [research]
  > GaAs substrates (merchant and in-house)
- Vital Materials (Guangdong Vital / 先导稀材) (no ticker) [research]
  > GaAs substrates 2- to 8-inch
- Xiamen Powerway Advanced Material (no ticker) [research]
  > GaAs substrates (from my knowledge; listing status unchecked)

## High-purity gallium (6N-7N)

Gallium is a soft silvery metal that melts near hand temperature. It is not mined for itself: it is recovered as a trace by-product of aluminium refining (from bauxite, the Bayer liquor) and, to a lesser extent, zinc smelting. Crude gallium (about 99.99%) is then purified by electrolysis, vacuum distillation and crystal pulling to 6N-7N, meaning fewer than one impurity atom in a million or ten million. In optical links it is the metal half of gallium arsenide wafers (the base for VCSEL lasers) and of the metalorganic liquids used to grow laser and detector layers. China refines roughly 98-99% of the world's low-purity gallium and controls most high-purity capacity, and has licensed or banned exports since August 2023. The US-specific ban is only suspended, and Western refineries do not start until 2027-28. The difficulty is that the metal is a tiny by-product of a huge industry, so new supply needs new extraction circuits at alumina refineries plus a hard purification step.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet]
  > Revenue Revenue Recognition We manufacture and sell high-performance compound semiconductor substrates including indium phosphide, gallium arsenide and germanium wafers, and our consolidated subsidiaries sell certain raw materials, including high purity gallium ( 7N Ga), pyrolytic boron nitride (pBN) crucibles and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- 5N Plus (VNP) [research]
  > Refined high-purity gallium. Ramaco names Canada (5N Plus) as a principal producer; the exact grade (6N/7N) is not stated in this source.
- Atlantic Alumina (ATALCO) (no ticker) [research]
  > Planned primary gallium recovery from alumina refining
- Chinese refiners (Zhuzhou Smelter, Feinan Resources, Yunnan Chihong Zinc & Germanium, Chalco, Vital Materials, Emei Semiconductor and others) (no ticker) [research]
  > Majority of world crude and 6N-7N gallium; individual listings (e.g., Chalco 601600.SS, Yunnan Chihong 600497.SS, Zhuzhou Smelter 600961.SS) not verified
- DOWA Holdings (DOWA Electronics Materials) (5714) [research]
  > High-purity gallium refining and recycling (prior knowledge; Japan is named as a refined producer country)
- Indium Corporation (no ticker) [research]
  > High-purity gallium metal and gallium compounds; Rio Tinto's partner on the Quebec pilot
- Nichia Corporation (no ticker) [research]
  > Gallium refining and recycling, mostly captive for LED/laser epi and TMGa (task seed, unverified)
- Rio Tinto with Indium Corporation (Quebec gallium pilot) (RIO) [research]
  > Pilot gallium recovery from alumina in Quebec, with Indium Corp refining
- Russian and Korean refiners (unnamed) (no ticker) [research]
  > Primary gallium; USGS lists Russia 6 t, Korea as producer
- Sumitomo Chemical (4005) [research]
  > High-purity gallium refining and recycling for GaAs/GaN (prior knowledge, unverified this run)

## Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)

Ultra-high-purity organometallics for MOCVD growth of InP-based laser and PD structures. Solid TMIn is the key indium source.

- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11 [not checked yet]
  > Our SDS® cylinders safely store and deliver hazardous gases, such as arsine, phosphine, germanium tetrafluoride and boron trifluoride, at sub-atmospheric pressure using our proprietary carbon-based adsorbent materials.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- EMCORE CORP (EMKR) 4 hits, 10-K filed 2025-01-14 [not checked yet]
  > The production of wafers and devices involves the use of certain hazardous raw materials, including, but not limited to, ammonia, phosphine, and arsine.
  https://www.sec.gov/Archives/edgar/data/808326/000080832625000007/emkr-20240930.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [not checked yet]
  > We have in place emergency response plans with respect to our generation and use of the hazardous gases, which include hydrogen selenide, hydrogen sulfide, arsine, phosphine, and silane.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- Air Liquide (AI) [research]
  > Gallium precursors (TMGa/TEGa), per the Ramaco TRS
- Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) (no ticker) [research]
  > Electronic-grade phosphine and arsine and some MO sources (Air Liquide named as a leading TMIn competitor in a market report)
- Albemarle (ALB) [research]
  > Aluminum, magnesium and zinc alkyls 'used in ... electronics' (possible TMAl/DEZn feedstock). MOCVD/electronic grade is not confirmed.
- Dockweiler Chemicals (no ticker) [research]
  > Ultrapure MOVPE sources (prior knowledge, unverified)
- JX Advanced Metals (5016) [research]
  > Trimethylindium and triethylindium, plus InP substrates and indium
- Jiangsu Nata Opto-electronic Material (300346, 300346.SZ) [research]
  > MO sources (TMIn, TMGa, TEGa, TMAl), plus electronic specialty gases and photoresists TMIn (5 t/yr nameplate, ~2 t/yr high-purity), other MO sources (TMGa, TMAl etc.), 7N phosphine and arsenic hydride via Feiyuan Gas subsidiary
- Merck KGaA / EMD Electronics (MRK) [research]
  > Metalorganic precursors (TMGa, TEGa) for MOCVD, named as a principal western precursor producer
- Nippon Chemical Industrial (4092) [research]
  > High-purity red phosphorus (feed for InP polycrystal and phosphine/dopant uses); not phosphine itself
- Nouryon (no ticker) [research]
  > TMIn SSG: a solid trimethylindium source for compound semiconductor MOCVD. Also other high-purity metal organics. High-purity metalorganics incl. TMIn SSG, TMGa, TMAl, DEZn
- UP Chemical (subsidiary of Jiangsu Yoke Technology) (no ticker) [research]
  > Semiconductor precursors (mainly ALD/CVD). III-V MO sources are unverified. Semiconductor precursors, including MO precursors (engine map lists as unverified)

Buyers (they say they purchase it): ECOPETROL S.A. (EC)

## MOCVD-grade phosphine and arsine

Phosphine and arsine are toxic gases made of phosphorus or arsenic bonded to hydrogen. In InP laser and photodetector epitaxy, they are the phosphorus and arsenic sources for the thin crystal layers that become a transceiver's laser. They are fed into a reactor (MOCVD) with metal-organic compounds of indium and gallium, and they decompose on a hot wafer to build the crystal. They are made by reacting phosphides or arsenides with acid or water, or via phosphorus-hydrogen routes, and then purified to parts-per-billion by distillation and adsorption. They are filled into specially valved cylinders under strict toxic-gas safety rules. Large industrial-gas groups (Merck/EMD, Linde, Air Liquide, Nippon Sanso/Matheson) and Chinese specialists such as Jiangsu Nata (Nanda Optoelectronic) supply them. They are hard mainly because of purity, toxicity, transport licensing and the long customer qualification, not because of scarce raw materials. Demand is a small volume in tonnes but critical to every InP, GaAs and VCSEL laser wafer.

- Nanobiotix S.A. (NBTX, NNBXF) 4 hits, 20-F filed 2025-04-02 [not checked yet] [weak match]
  > nbx-20241231 0001760854 2024 FY FALSE TRUE 0.3333 0.3333 0.3333 P5Y xbrli:shares iso4217:EUR iso4217:EUR xbrli:shares iso4217:USD nbx:uSDollarPerEuro nbx:parent nbx:subsidiary xbrli:pure nbx:patient nbx:employee nbx:tranche nbx:quarterly_installment nbx:borrowing utr:Y nbx:lease 0001760854 2024-01-01 2024-12-31 0001760854 dei:BusinessContactMember 2024-01-01 2024-12-31 0001760854 nbx:AmericanDepositorySharesNASDAQStockMarketMember 2024-01-01 2024-12-31 0001760854 2024-12-31 0001760854 2023-01-01 2023-12-31 0001760854 2023-12-31 0001760854 2022-01-01 2022-12-31 0001760854 ifrs-full:IssuedCapita...
  https://www.sec.gov/Archives/edgar/data/1760854/000176085425000005/nbx-20241231.htm
- Vera Therapeutics, Inc. (VERA) 4 hits, 10-Q filed 2026-08-10 [not checked yet]
  > Companies with MCD trials in Ph2/Ph3 include Sanofi, Travere Therapeutics, and Walden Biosciences.
  https://www.sec.gov/Archives/edgar/data/1831828/000119312526342380/vera-20260630.htm
- Acurx Pharmaceuticals, Inc. (ACXP) 3 hits, 10-K filed 2026-03-12 [not checked yet]
  > Finch Therapeutics recently failed with CP101, its lead therapeutic targeting patients with multiple recurrences of CDI using donor derived stool samples in an oral formulation, to our understanding, and in January 2023 discontinued its Ph3 clinical trial in this area.
  https://www.sec.gov/Archives/edgar/data/1736243/000110465926027052/acxp-20251231x10k.htm
- ASTRAZENECA PLC (AZN) 2 hits, 20-F filed 2024-02-20 [not checked yet]
  > > At the American Society of Nephrology (ASN) 2023, the Phase IIb data for zibotentan/dapagliflozin was presented showing significant albuminuria reduction versus dapagliflozin alone in patients with CKD and proteinuria, supporting progress to Ph3 for High Proteinuria CKD.
  https://www.sec.gov/Archives/edgar/data/901832/000110465924025553/azn-20211231xex15d1.htm
- Vyome Holdings, Inc (HIND) 2 hits, 10-K filed 2026-03-18 [not checked yet]
  > The results from the Ph2 will inform our Ph3 design (We have not had any meetings with the FDA regarding Phase 3 trial protocols).
  https://www.sec.gov/Archives/edgar/data/1427570/000121390026029500/ea0280821-10k_vyomehold.htm
- Aligos Therapeutics, Inc. (ALGS) 1 hits, 10-K filed 2024-03-12 [not checked yet]
  > MRI-PDFF reduction, in turn, is important because it has been shown in a large Ph3 study to strongly correlate with histologic improvement, including the clinically meaningful measurement of fibrosis improvement (Figure 5 – Loomba et al., AASLD 2023).
  https://www.sec.gov/Archives/edgar/data/1799448/000095017024029953/algs-20231231.htm
- ICL Group Ltd. (ICL) 1 hits, 20-F filed 2025-03-13 [not checked yet] [weak match]
  > EX-15.6 15 exhibit_15-6.htm EXHIBIT 15.6 Exhibit 15.6 ICL GROUP LIMITED S-K 1300 TECHNICAL REPORT SUMMARY ON THE HAIKOU MINING OPERATION, CHINA February 27, 2025 Wardell Armstrong (part of SLR) Baldhu House, Wheal Jane Earth Science Park, Baldhu, Truro, Cornwall, TR3 6EH, United Kingdom Telephone: +44 (0)1872 560738 www.wardell-armstrong.com EFFECTIVE DATE: December 31, 2024 DATE ISSUED: February 27, 2025 JOB NUMBER: ZT61-2273 VERSION: REPORT NUMBER: STATUS: V3.0 MM1814 Final ICL GROUP LIMITED S-K 1300 TECHNICAL REPORT SUMMARY ON THE HAIKOU MINING OPERATION, CHINA Wardell Armstrong is the trad...
  https://www.sec.gov/Archives/edgar/data/941221/000117891325000821/exhibit_15-6.htm
- NOVARTIS AG (NVS, NVSEF) 1 hits, 20-F filed 2025-01-31 [not checked yet]
  > Kisqali (USD 3.0 billion, +46%, +49% cc) sales grew strongly across all regions, with increasing recognition of the consistently demonstrated overall survival benefit across all Ph3 clinical trials in HR+/ HER2- metastatic breast cancer (mBC), as well as Category 1 preferred NCCN guidelines recommendation and highest ESMO-MCBS scores in both mBC and early breast cancer (eBC) indications.
  https://www.sec.gov/Archives/edgar/data/1114448/000137036825000004/nvs-20241231.htm
- Okeanis Eco Tankers Corp. (ECO) 1 hits, 20-F filed 2026-03-20 [not checked yet]
  > Oil carrier Marshall Islands ABS ✠ A1, Oil Carrier, (E), +AMS, +ACCU, ESP, CPS, CPS-COT, CSR, AB-CM, BWT, TCM, VEC-L, UWILD, SPMA, ENVIRO, IHM, RW, CRC(SP, SC-PL), EEDI-Ph3, RRDA, CPP, POT, BWE, RES, ESA, PMP+ OET Chartering Inc.
  https://www.sec.gov/Archives/edgar/data/1964954/000110465926032731/eco-20251231xex4d17.htm
- Sensei Biotherapeutics, Inc. (FTH) 1 hits, 10-K filed 2026-03-30 [not checked yet]
  > Gedatolisib (Ph3): Celcuity VIKTORIA-1 Phase 3 Results Presentation, Doublet Arm, Oct 2025 (n=130).
  https://www.sec.gov/Archives/edgar/data/1829802/000119312526132014/snse-20251231.htm
- Air Liquide (AI) [research]
  > Electronic specialty gases incl. hydrides (unverified)
- Entegris (SDS sub-atmospheric cylinders for arsine, phosphine, GeF4, BF3) (ENTG) [research]
  > Delivery systems (SDS adsorbent cylinders) that safely store and deliver arsine and phosphine; filler/delivery rather than primary synthesis (hypothesis).
- Jiangsu Nata Opto-electronic Material (Nanda Optoelectronic) (300346) [research]
  > Electronic phosphine and arsine; map record says ~140 t phosphine.
- Linde plc (LIN) [research]
  > Electronic specialty gases incl. hydrides (unverified)
- Merck KGaA / EMD Electronics (MRK) [research]
  > Hydride gases for MOCVD (per map record, not verified by me)
- Nippon Chemical Industrial (4092) [research]
  > Phosphorus chemicals; phosphine maker per map record (unverified)
- Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) (4091) [research]
  > Specialty and electronic gases incl. hydrides
- Other candidates not verified: Hua Te Gas (688268), CSSC Special Gases/Peric (688146), Jinhong Gas (688106), Sumitomo Seika, Resonac, SK Specialty, Air Products (no ticker) [research]
  > Possible electronic hydride/dopant gas makers; no evidence that they make MOCVD-grade PH3/AsH3.

Buyers (they say they purchase it): OSR Holdings, Inc. (OSRH, OSRHW)

## Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant

CVD-deposited pBN crucibles that hold InP or GaAs melts in VGF/VB/LEC growth, plus pBN parts for MOCVD and MBE. Boron oxide (B2O3) is the liquid encapsulant.

- AXT INC (AXTI) 21 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet]
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- CG Material (no ticker) [research]
  > PBN VGF crucibles for GaAs, InP and GaP, >=99.99% purity
- Denka (4061) [research]
  > pBN products (task seed marks unverified)
- Guojing New Material, Thermic Edge, CVT, Stanford Advanced Materials, CG Material (no ticker) [research]
  > Named as PBN suppliers in a vendor report (Stanford Advanced Materials is likely a reseller). Ownership, listing and location not established.
- Kennametal (Sintec Ceramics, PBN components) (KMT) [research]
  > Kennametal's site has a PBN components page under its Sintec Ceramics boron nitride and ceramic components line.
- Momentive Technologies (no ticker) [research]
  > pBN crucibles and coatings (prior knowledge; task seed marks it unverified)
- Morgan Advanced Materials (MGAM) [research]
  > Listed among major PBN producers in a vendor report. Unverified.
- Shin-Etsu Chemical (Shin-Etsu MicroSi) (4063) [research]
  > PBN crucibles, boats and parts made by high-temperature CVD PBN products listed among major manufacturers in a vendor report; engine context lists Shin-Etsu MicroSi. Not confirmed from a primary source in this run.
- Xiamen Innovacera (no ticker) [research]
  > pBN crucibles and parts (task seed lists it as a sourced maker)

## Photonics-SOI wafers (200/300mm)

A silicon-on-insulator (SOI) wafer is a silicon disc with a thin, very flat layer of single-crystal silicon sitting on a layer of glass (silicon dioxide) above a bulk silicon base. For silicon photonics chips (the chips inside 800G/1.6T pluggable transceivers and co-packaged optics) the thin top silicon is patterned into waveguides, the glass layer keeps light from leaking into the base, and so the thickness of both layers must be uniform to a fraction of a nanometre-scale tolerance across the whole disc. The main process is Smart Cut: hydrogen ions are implanted into a donor silicon wafer, which is bonded to a second oxidised wafer and then split at the implant depth, leaving a thin film transferred onto the new wafer, which is then annealed and polished. Soitec of France invented and dominates this process (analyst estimate about 95 percent of photonics SOI, UBS via company-linked press) and supplies essentially all of the 300mm photonics SOI used by GlobalFoundries and, as far as can be told, Tower and TSMC-class foundries. It is hard because the film uniformity and defect specification are tight, the Smart Cut IP is licensed and guarded, and a foundry must requalify every process on a new substrate source. Shanghai-based NSIG is licensed by Soitec and is only now ramping 300mm in China.

- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [not checked yet]
  > If there is an insufficient supply of wafers, particularly SOI wafers, to satisfy our requirements, we may need to limit or delay our production, which could materially and adversely affect our results of operations, financial condition, business and prospects.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2025-04-24 [not checked yet]
  > We have many years of experience in various semiconductor manufacturing, especially in the production of SOI wafers, 12-inch dry/immersion development and germanium/silicon germanium epitaxy technology.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm
- Atomera Inc (ATOM) 1 hits, 10-K filed 2024-02-15 [not checked yet]
  > Work with our foundry partners and fabless licensee shows potential for additive improvements on specialized SOI wafers used to manufacture radio frequency, or RF, devices, which are also referred to as RFSOI wafers.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316824001031/atomera_i10k-123123.htm
- GlobalWafers (6488.TWO) [research]
  > Silicon wafers (SOI capability). Photonics-SOI qualification unverified.
- National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic (688126) [research]
  > Licensed Soitec Smart Cut SOI: 200mm in production, 300mm SOI in mass-production ramp 2026; photonics SOI volume shipments expected 2027. Also owns Okmetic (Finland) bonded SOI (from knowledge).
- Okmetic Oy (no ticker) [research]
  > Bonded SOI and cavity SOI for MEMS and some photonics (hypothesis)
- SUMCO Corporation (3436) [research]
  > Silicon wafers; has made SOI wafers historically, photonics SOI unconfirmed (hypothesis)
- Shin-Etsu Chemical (Shin-Etsu Handotai) (4063) [research]
  > SOI wafers (bonded and Smart Cut under licence historically); photonics-grade volume unconfirmed
- Shin-Etsu Handotai (Shin-Etsu Chemical) (no ticker) [research]
  > Silicon and SOI wafers. Photonics-grade SOI supply not confirmed.
- Soitec (SOI.PA) [research]
  > 200/300mm photonics-SOI wafers (Smart Cut) with tailored BOX and top-Si
- Soitec S.A. (SOI) [research]
  > Smart Cut engineered substrates including photonics-SOI (200mm and 300mm); dominant source of photonics SOI

## Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)

A Faraday rotator is a small, thin crystal chip that twists the polarization of light when placed in a magnetic field, and does so the same way regardless of travel direction. Placed between two polarizers, it lets laser light pass forward but blocks reflections coming back, which would otherwise destabilize the laser. Every free-space optical isolator inside an EML-based transceiver or external laser source for co-packaged optics needs one. The chip is a bismuth-doped rare-earth iron garnet film grown atop a gadolinium-gallium garnet wafer (SGGG) by dipping the wafer in a molten flux of oxides at about 900 C, a process (liquid-phase epitaxy) that takes long, furnace-time-limited growth runs and careful thickness control. Few firms master it: Japanese Granopt (Sumitomo Metal Mining and Mitsubishi Gas Chemical) and Oxide Corporation, Coherent (largely captive) and Chinese suppliers. It is hard because film thickness must be tuned to the wavelength within tight tolerances, growth takes weeks of furnace time, and the substrate and film depend on heavy rare earths (gadolinium, bismuth, terbium/yttrium class) largely sourced from China, now under export control.

- Coherent Corp. (COHR) [research]
  > Magneto-optic garnet rotators and isolators, mostly for its own transceivers and isolators
- Fujian Castech Crystals (福晶科技) (002222.SZ) [research]
  > Faraday rotators (about 1% of revenue)
- Granopt (no ticker) [research]
  > Bi-substituted rare-earth iron garnet LPE Faraday rotators on SGGG
- Oxide Corporation (6521.T) [research]
  > Faraday rotator crystals (garnet) at its No.6 plant, Hokuto, Yamanashi
- Senyi Quantum (森意量子) (no ticker) [research]
  > Faraday rotator garnet Faraday rotators (map record)
- Shin-Etsu Chemical (4063) [research]
  > Garnet Faraday rotator materials (older reports; current status unverified)

## Optical fiber and fiber preform (incl. bend-insensitive single-mode)

Optical fiber is a hair-thin strand of ultra-pure glass that carries light signals. In an AI data center it is the cabling that links GPU racks to switches and to each other, and it feeds the connector, fiber-array and cable products above it. It is made in two steps. First a 'preform', a solid glass rod about the width of a wrist, is built by depositing layers of silica doped with germanium or fluorine from gases such as silicon tetrachloride (methods named MCVD, OVD and VAD). Then the preform is heated to about 2,000 C at the top of a draw tower several storeys high and pulled into fiber at tens of metres per second, coated with polymer and spooled. Bend-insensitive fiber has an extra low-index glass trench around the core so it survives tight turns inside dense racks. The preform is the scarce step: the deposition equipment is slow to build and tune, so adding preform capacity takes 18-24 months, while drawing fiber from existing preforms is comparatively easy. Corning, YOFC, Hengtong, ZTT, FiberHome, Fujikura, Sumitomo Electric, Furukawa/OFS and Prysmian make most of the world's fiber; only vertically integrated makers have secure supply, and cable makers that buy fiber are exposed.

- CORNING INC /NY (GLW) 6 hits, also in our research, 10-K filed 2026-02-12 [not checked yet]
  > Our carrier network product portfolio encompasses an array of optical fiber products, including Vascade® optical fibers for use in submarine networks; LEAF® optical fiber for long-haul, regional and metropolitan networks; SMF-28e® ULL and TXF® fiber for more scalable long-haul and regional networks; SMF-28e+™ single-mode optical fiber providing additional transmission wavelengths in metropolitan and access networks and ClearCurve® ultra-bendable single-mode fiber for use in multiple-dwelling units and fiber-to-the-home applications.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- FiberHome Telecommunication Technologies (600498.SS) [research]
  > Fiber preform, optical fiber and cable Preforms and fiber (Wuhan); preform project with 2-year build
- Fujikura (5803.T) [research]
  > Optical fiber and fiber cable (incl. high-density data center cable); preform in-house (not separately verified here)
- Furukawa Electric (incl. OFS) (5801.T) [research]
  > Optical fiber, preform and high-density data center fiber cable (OFS in the US)
- Hengtong Optic-Electric (600487.SS) [research]
  > Fiber preform, optical fiber and cable
- Heraeus Covantics (Heraeus Group) (no ticker) [research]
  > Large synthetic fused silica cylinders for fiber cladding, and silica tubes for core rod and preform production (upstream preform material)
- IPG Photonics (IPGP) [research]
  > Captive preforms and drawing for specialty active fiber in its own fiber lasers; not a telecom merchant
- Prysmian (incl. Draka) (PRY) [research]
  > Preforms and fiber (France, Netherlands, Italy, Brazil); YOFC shareholder
- Shin-Etsu Chemical (4063.T) [research]
  > Synthetic quartz and preform materials for optical fiber (merchant preform role not verified in this pass)
- Sterlite Technologies (STL) (STLTECH) [research]
  > Preforms and fiber (Aurangabad) and cable
- Sumitomo Electric Industries (5802.T) [research]
  > Optical fiber (incl. ultra-low-loss and bend-insensitive) and cable; preform in-house (not separately verified here)
- Tongding Interconnection Information (002491.SZ) [research]
  > Fiber and cable; preform integration unknown
- Yangtze Optical Fibre and Cable (YOFC) (601869.SS, 6869.HK) [research]
  > Fiber preform (rod), single-mode, bend-insensitive and specialty (polarization-maintaining) fiber and cable Preforms (PCVD, VAD, OVD) and fiber, all grades; reported about 5,600 t/yr preform capacity and 14.6% global fiber share in 2025.
- Zhejiang Futong Optical Fibre Technology (no ticker) [research]
  > Fiber and preforms (Futong group)
- Zhongtian Technology (ZTT) (600522.SS) [research]
  > Fiber preform, optical fiber and cable

## Germanium tetrachloride (GeCl4), fiber-optic grade

Germanium tetrachloride is a clear, fuming liquid made by reacting germanium (a rare metal or its oxide) with chlorine or hydrochloric acid, then distilling it to extreme purity. Inside an optical fiber maker, it is vaporised together with silicon tetrachloride and burned or reacted in a glass-making process (MCVD, OVD or VAD) so that a little germanium oxide ends up in the glass core. That raises the core's refractive index above the surrounding cladding, which is what keeps light trapped inside the fiber. The glass rod it forms (the preform) is later drawn into the fiber that links AI servers, switches and data centers. Only a small amount goes into each kilometre of fiber, but there is no cheap drop-in replacement for most fiber designs. Supply sits upstream of a metal that China dominates (about 60-68% of germanium output) and licenses for export. Western supply of the chemical rests on a few refiners, such as Umicore (Quapaw, Oklahoma, per USGS) and Teck, who must buy or recycle germanium feedstock. It is hard because the product must be ultra-pure (ppb-level metal and hydrogen-containing impurities), is toxic and corrosive, and the feedstock is scarce, licensed and expensive.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our raw material companies produce materials, including raw gallium (4N Ga), high purity gallium (6N and 7N Ga), starting material for InP, arsenic, germanium, germanium dioxide, pyrolytic boron nitride (pBN) crucibles, quartz tubing and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- 5N Plus (VNP) [research]
  > Refined germanium, GeO2 and germanium compounds; GeCl4 possible (hypothesis)
- Nanjing Germanium Co. and other Chinese private makers (Sichuan Western Minmetals, Emei Semiconductor) (no ticker) [research]
  > Germanium and GeCl4 (hypothesis)
- PPM Pure Metals (no ticker) [research]
  > Germanium refining (Ramaco). GeCl4 is unverified.
- Ramaco Resources (Brook Mine, prospective) (METC) [research]
  > Planned germanium oxide (and gallium and rare-earth oxides) from coal-hosted critical minerals; not producing
- Umicore (UMI) [research]
  > Germanium refining from imported concentrates (Belgium). The Ramaco TRS says an Oklahoma facility makes GeCl4 for US fiber makers but does not name the owner; attributing it to Umicore's Quapaw site is my own inference from prior knowledge. Germanium tetrachloride for fiber optics, from imported and
- Vital Materials (Guangdong Vital / Xiandao) (no ticker) [research]
  > Germanium and germanium compounds incl. GeCl4 (hypothesis)
- Yunnan Chihong Zinc & Germanium (600497) [research]
  > Germanium products (refined germanium). GeCl4 output is unverified.
- Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) (002428) [research]
  > Germanium products. Ramaco names it a major Chinese producer. Its fiber-grade GeCl4 line is from prior knowledge and unverified.
- Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) (600961) [research]
  > Germanium metal, GeO2, GeCl4 from lead-zinc smelting residues (my knowledge, not verified)

## MOCVD reactors for InP/GaAs photonics (As/P-capable)

Planetary or close-coupled-showerhead (Aixtron G10-AsP) and TurboDisc (Veeco Lumina) reactors that grow laser and PD epi, including regrowth.

- VEECO INSTRUMENTS INC (VECO) 11 hits, also in our research, 10-Q filed 2026-11-04 [not checked yet]
  > ​ Additional Compound Semiconductor market opportunities include MOCVD systems used to manufacture specialized devices for space-based solar applications, microLED displays and other photonics applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Aixtron (AIXA.DE) [research]
  > G10-AsP planetary MOCVD reactors for InP/GaAs laser and photodetector epitaxy
- CVD Equipment Corp (CVV) [research]
  > ET-3000 MOCVD for compound semiconductor R&D; not a production InP supplier
- Riber (RIB.PA) [research]
  > MBE production systems (MBE 6000) used for InP photonic chips, a substitute for MOCVD in some structures

## VGF/VB crystal growth furnaces for InP and GaAs

High-pressure (up to ~40 bar for InP) vertical gradient freeze furnaces with multi-zone heaters for 4-6 inch III-V single crystals.

- AXT INC (AXTI) 6 hits, also in our research, 10-K filed 2026-03-17 [not checked yet]
  > Tongmei uses its proprietary vertical gradient freeze (VGF) technology for growing single crystal Indium Phosphide (InP), Gallium Arsenide (GaAs) and Germanium (Ge) ingots.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm
- Kobe Steel (Kobelco) (5406) [research]
  > Vertical Bridgman crystal growth furnaces (task seed marks it sourced; URL not provided)
- PVA TePla (TPE) [research]
  > Kronos VGF crystal-growth systems for InP and GaAs single crystals; 4-6 inch crucibles; up to 40 bar Merchant VGF crystal growth systems for GaAs and InP (standard up to ~10 bar; InP special version up to 40 bar) and InP synthesis systems; also SiC and silicon crystal growers.
- Sumitomo Electric Industries (in-house) (5802) [research]
  > Captive VB/VGF growth for InP and GaAs substrates (task seed marks unverified)

## DFB grating lithography: e-beam lithography and displacement Talbot lithography

DFB lasers, and the laser section of EMLs, choose their colour (wavelength) with a microscopic ripple pattern called a grating, spaced about 200 nanometres apart, far thinner than a hair. The pattern is printed on the wafer before the laser layers are completed, either by an electron beam that draws the lines one by one (flexible but slow, so a fab may need many tools) or by displacement Talbot lithography, which exposes the whole wafer through a mask with deep-UV light and a precise sliding motion (fast, but a fixed pattern). Electron-beam writers come from a handful of firms (JEOL, Raith, Elionix, Crestec, Advantest, Vistec); Talbot tools come essentially from one Swiss private company, Eulitha. Few vendors, small volumes and long build and calibration times make these tools a hidden bottleneck for the lasers in 800G and 1.6T transceivers.

- NEXGEL, INC. (NXGL, NXGLW) 14 hits, 10-Q filed 2026-11-16 [not checked yet]
  > (“NexGel” or the “Company”) manufactures high water content, electron beam cross-linked, aqueous polymer hydrogels, or gels, used for wound care, medical diagnostics, transdermal drug delivery and cosmetics.
  https://www.sec.gov/Archives/edgar/data/1468929/000149315226051902/form10-q.htm
- TECHPRECISION CORP (TPCS) 14 hits, 10-Q filed 2026-12-03 [not checked yet]
  > In addition, Stadco features a large electron beam welding cell, and two NonDestructive Testing work cells, a unique mission-critical technology set.
  https://www.sec.gov/Archives/edgar/data/1328792/000110465926134346/tpcs-20260930x10q.htm
- MAGNA INTERNATIONAL INC (MGA) 12 hits, 40-F filed 2026-03-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/749098/000119312526128771/d20215dex9911.pdf
- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08 [not checked yet]
  > Lasers are the preferable option for the energy source because alternative methods, such as an electron beam, require the build volume to be in a vacuum.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Wafer Fabrication Process begins with the generation of a photomask through the definition of the circuit design pattern on a photographic negative, known as a mask, by an electron beam or laser beam writer.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [not checked yet]
  > E-beam metrology and inspection (HMI) Our HMI e-beam systems use an electron beam to locate and analyze individual chip defects – errors that would affect the chip’s performance – among millions of printed patterns.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- MATERIALISE NV (MTLS) 6 hits, 20-F filed 2026-04-23 [not checked yet]
  > research projects to understand and develop cutting-edge software tools for industrially relevant additive manufacturing technologies (powder bed fusion for plastics (laser sintering) and metal (laser melting and electron beam), stereolithography, FDM (also known as Filament Fusion), binder jetting power bed fusion, DLP-based printing and inkjet based technologies); 3.
  https://www.sec.gov/Archives/edgar/data/1091223/000110465926047671/mtls-20251231x20f.htm
- PHOTRONICS INC (PLAB) 6 hits, 10-K filed 2025-12-17 [not checked yet]
  > We support customers across the full spectrum of IC Production by manufacturing photomasks using electron beam or optical (laser-based) lithography systems.
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- Sotera Health Co (SHC) 6 hits, 10-K filed 2026-02-24 [not checked yet]
  > We provide gamma irradiation services at 23 of our facilities, EO processing services at 17 of our facilities and electron beam (“E-beam”) irradiation services at eight of our facilities.
  https://www.sec.gov/Archives/edgar/data/1822479/000182247926000015/shc-20251231.htm
- VIVOS INC (RDGL) 6 hits, 10-Q filed 2026-11-12 [not checked yet]
  > 63/873,014) was filed for sterile thermogels using electron beam sterilization, enhancing manufacturing processes for the hydrogel component.
  https://www.sec.gov/Archives/edgar/data/1449349/000149315226051418/form10-q.htm
- ATI INC (ATI) 5 hits, 10-K filed 2026-02-20 [not checked yet]
  > Domestic melting operations are located in Monroe and Bakers, NC, and Richland, WA (vacuum induction melting, vacuum arc re-melt, electro-slag re-melt, plasma melting, electron beam melting).
  https://www.sec.gov/Archives/edgar/data/1018963/000162828026010140/ati-20251228.htm
- BRUKER CORP (BRKR, BRKRP) 4 hits, 10-K filed 2026-02-27 [not checked yet] [weak match]
  > 10-K 0001109354 FY false P3Y P7Y P11Y P15Y http://bruker.com/20251231#BusinessCombinationBargainPurchaseAdjustmentGainLoss http://bruker.com/20251231#InvestmentInBusinessesMember http://fasb.org/srt/2025#ChiefExecutiveOfficerMember http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm
- BENCHMARK ELECTRONICS INC (BHE) 3 hits, 10-K filed 2026-02-24 [not checked yet] [weak match]
  > 4 The processes supporting these include: ▪ Complex small / medium / large precision machining; ▪ Advanced metal joining, including vacuum chamber welding, electron beam welding, and brazing; ▪ Multi-axis robotic grinding for demanding applications such as turbine blades and scientific instruments; ▪ Complex clean room assembly and functional testing; ▪ Integration of major electromechanical assemblies; ▪ Large precision and industrial frame fabrication, welding, grinding, bead blasting, and powder coating; and ▪ Sheet metal forming, powder coating, and painting. Our Global Network Our operati...
  https://www.sec.gov/Archives/edgar/data/863436/000119312526064849/bhe-20251231.htm
- China SXT Pharmaceuticals, Inc. (SXTC) 3 hits, 20-F filed 2026-07-01 [not checked yet]
  > In 2017, our R&D team found that electron beam (“e-beam”) processing could break down certain medicinal plant cells to create additional paths for components in the cells to be extracted into aqueous solution more easily.
  https://www.sec.gov/Archives/edgar/data/1723980/000121390026074310/ea0295524-20f_chinasxt.htm
- Advantest (6857) [research]
  > Electron-beam lithography systems (EBL line, from own knowledge); main business is test equipment
- Crestec (no ticker) [research]
  > E-beam lithography systems (product development under a METI SME program)
- Elionix (no ticker) [research]
  > High-resolution e-beam lithography systems (sub-5nm patterning)
- Eulitha (no ticker) [research]
  > Automated displacement Talbot lithography (DTL) tools that print DFB gratings on InP wafers
- JEOL (6951.T) [research]
  > Electron-beam lithography systems (JBX-8100FS series) used for DFB laser grating writing
- Raith (no ticker) [research]
  > E-beam lithography and nanofabrication systems
- Raith GmbH (no ticker) [research]
  > E-beam lithography systems (EBPG, VOYAGER)
- Ushio (6925.T) [research]
  > Interference (holographic) exposure system for DFB gratings: 266nm DPSS source, pitch-compensation optics (0.01nm fringe measurement) and digital-holographic CPM phase-shift structure
- Vistec Electron Beam (no ticker) [research]
  > Variable-shaped-beam e-beam lithography systems (SB25x) for photonics and advanced semiconductors

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS); CITIUS ONCOLOGY, INC. (CTOR); Medicus Pharma Ltd. (MDCX, MDCXW); StandardAero, Inc. (SARO)

## InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)

Etch tools carve the microscopic structures into the indium phosphide (InP) wafers that become the lasers and photodiodes inside optical transceivers: the narrow ridge that guides light, the isolation mesas around each device, and the periodic grating that sets a laser's colour. Dry etching uses a plasma (electrically excited gas, typically chlorine-based or methane/hydrogen-based for InP) in a vacuum chamber; an inductively coupled plasma (ICP) source sets plasma density and a separate bias sets ion energy (reactive-ion etching, RIE). Wet etching uses liquid chemistry for gentle, selective steps and cleaning. InP is harder to etch than silicon: it needs heated chucks and chlorine-type chemistry, and sidewalls must be smooth and vertical or the laser loses light and reliability. Specialist compound-semiconductor etch vendors (Samco, Oxford Instruments, SPTS/KLA, Plasma-Therm) and Veeco (wet) serve this niche; large silicon etch makers could serve 6-inch lines but are not the usual choice. The tools are not a hard bottleneck, but ordering and qualifying them gates how fast new 6-inch InP lines start.

- VEECO INSTRUMENTS INC (VECO) 6 hits, also in our research, 10-K filed 2026-02-25 [not checked yet]
  > Our NEXUS ® IBE systems are used to precisely etch complex features on materials which are challenging to pattern by traditional reactive ion etching techniques.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- AMTECH SYSTEMS INC (ASYS) 5 hits, 10-K filed 2026-12-09 [not checked yet] [weak match]
  > PATENTS The following table shows our material patents and the expiration date of each patent: Product Countries Expiration Date or Pending Approval Ultrafast gas bearing-based reactive ion etching Europe 2030 Lapping machine adjustable mechanism Various 2027 RFID-containing carriers used for silicon wafer quality United States 2030 Polishing machine wafer holder Various 2037 Devices, Systems and Methods for Flux Removal from Furnace Process Gas Various 2038 To our knowledge, there are currently no pending lawsuits against us regarding infringement of any existing patents or other intellectual...
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- Advanced Micro-Fabrication Equipment (AMEC) (688012) [research]
  > ICP etch tools including compound-semiconductor/LED-class ICP; InP use unconfirmed
- KLA (SPTS Technologies) (no ticker) [research]
  > Plasma etch and deposition for specialty and compound semiconductors. InP laser etch specifically is unverified.
- Naura Technology Group (002371) [research]
  > Silicon and compound-semiconductor ICP etch tools; plausible supplier to Chinese InP laser makers such as Yuanjie
- Oxford Instruments (Plasma Technology) (OXIG) [research]
  > Front-end plasma etch and deposition solutions for InP lasers and photodiodes
- Plasma-Therm (no ticker) [research]
  > ICP/RIE etch for compound semiconductors, LED and photonics (from knowledge)
- SPTS Technologies (KLA) (no ticker) [research]
  > Dry etch (ICP/RIE) and deposition tools for compound semiconductors and MEMS (from knowledge)
- Samco Inc (6387) [research]
  > ICP/RIE plasma etch (and deposition) systems for compound semiconductors, including InP laser and PD structures
- ULVAC / SENTECH / Evatec / Trion / Corial (no ticker) [research]
  > Smaller RIE/ICP vendors (ULVAC 6728.T public in Japan; SENTECH, Corial private in Germany/France; Evatec private Switzerland; Trion US). From knowledge only, not checked.

## Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving

A semiconductor laser is a tiny chip whose two cleaved end faces (facets) act as the mirrors of the laser cavity. After the wafer is sliced into thin bars, the facets are cleaned, passivated (chemically sealed so they do not oxidise or burn out at high optical power) and covered with thin optical coatings: a low-reflectivity (anti-reflective) layer on the output side and a high-reflectivity layer on the back. Coating sets the output power, wavelength stability and long-term reliability, which matters most for the high-power continuous-wave (CW) lasers that feed silicon-photonics transceivers and co-packaged optics. It is done by loading hundreds of bars into a vacuum fixture and depositing nanometre-thick dielectric layers with ion beam deposition (IBD), ECR sputtering or ion-assisted e-beam evaporation. Almost all laser makers do this step in-house, so the 'makers' are the laser vendors themselves, while the tools are dominated by Veeco (Spector IBD) with Oxford Instruments, Optorun, Shincron and Evatec as alternatives. It is hard because the bar-handling, die-cutting and passivation steps are labour-intensive and low-throughput, defects at the facet cause catastrophic optical damage, and every recipe change needs reliability requalification.

- VEECO INSTRUMENTS INC (VECO) 20 hits, also in our research, 10-Q filed 2026-11-04 [not checked yet]
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Coherent Corp. (COHR) [research]
  > In-house facet coating for its InP and GaAs lasers (inferred)
- Innolume GmbH (no ticker) [research]
  > In-house QD laser facet coating, adopting Spector IBD
- Lumentum Holdings (LITE) [research]
  > Performs facet coating in-house for its InP EML and CW lasers (hypothesis, not confirmed in filings read)
- Optorun (6235) [research]
  > Optical thin-film (IAD e-beam and sputter) coaters; laser facet use is unverified
- Oxford Instruments (IonFab IBD) (OXIG) [research]
  > Ion beam deposition and etch tools; use for facet coating is unverified this run Ion beam deposition tools alternative (equipment)
- Shincron (no ticker) [research]
  > Optical thin-film coaters; laser facet use is unverified
- Sumitomo Electric Industries (5802) [research]
  > In-house facet coating for its laser diodes (inferred)

## Laser burn-in, reliability and wafer-level burn-in systems

Every laser that goes into an optical transceiver must prove it will not fade or die early, because a failed laser in a data center means pulling a module out of a rack. Burn-in is the screening step: lasers are run hot, at elevated current, for hours to days while light output and voltage are logged, and weak parts that degrade fast are thrown away. Traditionally this is done on bars or single chips mounted on small carriers in racks of ovens with many electrical and optical measurement channels (LIV means light-current-voltage curves). The newer approach is wafer-level burn-in: the whole wafer, including silicon photonics wafers with lasers attached, is contacted at once through a disposable probe plate and stressed in a chamber, so bad devices are found before expensive dicing, packaging and assembly. The machines combine thermal chambers, many-channel precision power supplies, optical power sensors, contactors and test software. Aehr Test Systems (FOX-XP) is the one listed pure-play with a commercial wafer-level system targeted at photonics; Chroma ATE (Taiwan) sells laser-diode aging and LIV systems; other makers are mostly private or in-house at the laser makers. It is hard because each channel must hold precise current and temperature for days, optical measurement must repeat across thousands of devices, and a new test method must be qualified with each laser maker, which takes quarters.

- AEHR TEST SYSTEMS (AEHR) 5 hits, also in our research, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- Advantest (6857) [research]
  > Large-cap ATE and burn-in; photonics-specific burn-in not verified
- Chroma ATE (2360.TW) [research]
  > Laser diode burn-in and lifetime test systems (58604/58605 modules with up to 256/768 SMU channels, ACC/APC modes); CPO and photonics test
- Cohu (COHU) [research]
  > Burn-in and test handlers; laser-specific burn-in not confirmed
- Lianxun Instruments (联讯仪器) (688808.SS) [research]
  > Chip-on-carrier (CoC) optical-chip burn-in (aging) test systems, optical-chip KGD sorting systems, SiPh wafer test systems, and 800G/1.6T module test instruments
- MKS Instruments (Newport / ILX Lightwave) (MKSI) [research]
  > Laser diode life-test/burn-in (LTS-9300) and LIV test systems (LRS-9434)
- Semight (no ticker) [research]
  > Burn-in systems for CoC and other packages (BI6201; BI6202 up to 8,448 channels)
- Yelo (no ticker) [research]
  > Laser diode burn-in systems (Y4000: up to 5,000 devices per 42U rack; CoC, CoS, TO-can and VCSEL arrays) with in-situ LIV

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## Precision die bonders and active-alignment / fiber-coupling equipment

These are the machines that assemble optical modules. Inside a transceiver or co-packaged optics engine, tiny lasers, photodiodes, lenses and bundles of optical fibre (fibre array units) must be placed on a silicon photonics chip to within about a micron. A precision die bonder picks each part and glues or solders it down. An active-alignment machine goes further: it switches light on, measures how much reaches a detector, and moves the fibre or lens along several axes until the signal peaks, then locks it with adhesive or a laser weld. A co-packaged optics module can need over 100 such alignment steps, so speed matters. The machines are built from ultra-precise motion stages, machine vision, optical power meters and light sources, and control software. The hard parts are sub-micron repeatability, fast search algorithms and the process know-how each customer needs. The market is fragmented: MRSI (Mycronic) and ficonTEC (RoboTechnik) are the photonics specialists, with large back-end equipment firms (ASMPT, Besi, K&S) adjacent. TrendForce says the bottleneck is shifting from alignment accuracy to test speed. Volumes are largely unpublished.

- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08 [not checked yet]
  > Proprietary active alignment The Nuburu design approach requires extremely precise alignment.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26 [not checked yet] [weak match]
  > 4530701 4530701 3398330 2.32 1.45 10 10 10 10 10 10 10 10 10 10 10507365 12516084 4919484 4530701 4530701 3398330 2.32 1.45 0001769116 --12-31 2022 FY false 0 0 0 0 VIA optronics AG 0.2 true Non-accelerated Filer International Financial Reporting Standards 2.7625 13151821 3423000 1379000 2.7625 0 0.00348 0 2500000 1155696 P20Y 7209347 2.7625 0001769116 viao:KloepfelCorporateFinanceGmbhMember 2022-12-31 0001769116 viao:VtsTouchsensorCo.Ltd.JapanMember 2022-01-01 2022-12-31 0001769116 viao:ViaOptronicsLtd.TaiwanMember 2022-01-01 2022-12-31 0001769116 viao:ViaOptronicsLtd.PhilippinesMember 2022-0...
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- QS Energy, Inc. (QSEP) 1 hits, 10-K filed 2026-03-31 [not checked yet]
  > The parties maintain active alignment on the master schedule, which incorporates a five-point Standby Letter of Credit (SBLC) trigger framework tied to Factory Acceptance Testing (FAT), completion of manufacturing by specified dates, scheduled delivery to destination countries, and defined installation windows coordinated with crude oil operators.
  https://www.sec.gov/Archives/edgar/data/1103795/000168316826002551/qsenergy_i10k-123125.htm
- ASMPT (0522) [research]
  > Advanced-packaging and die-attach bonders; named in the CPO alignment market report
- Aerotech (no ticker) [research]
  > Motion controllers and stages for PICAlign multichannel alignment
- Aerotech, Santec and Senko (PICAlign) (SANTEC 6777.T) [research]
  > PICAlign multichannel active alignment architecture for high-volume CPO production (Aerotech motion and alignment, Santec optical measurement, Senko connectivity)
- Allring Tech (萬潤) (6187.TWO) [research]
  > Silicon photonics coupling equipment (extension of its dispensing and assembly tools)
- Besi, Toray Engineering, Shibaura Mechatronics, Finetech, Physik Instrumente, MKS (Newport) (no ticker) [research]
  > Adjacent bonders and motion systems; photonics-specific active alignment not confirmed
- Bozhon Precision (博众精工) (688097.SS) [research]
  > Optical module coupling equipment (entering)
- Colibri Technologies (科瑞技术) (002957.SZ) [research]
  > Optical module coupling equipment (entering)
- FitTech (no ticker) [research]
  > CPO optical coupling equipment
- GMT Global (高明鐵) (no ticker) [research]
  > Six-axis precision stages for fiber-coupling alignment in CPO processes
- Hiwin Mikrosystem (大銀微系統) (4576.TW) [research]
  > Precision positioning platforms for CPO/SiPh inspection equipment (a component of test/alignment tools)
- Kulicke & Soffa (KLIC) [research]
  > APTURA fluxless thermo-compression bonding for heterogeneous integration, including CPO
- Laile Optoelectronics (来勒光电) (no ticker) [research]
  > Optical module coupling equipment
- Leishen Technology (镭神技术) (no ticker) [research]
  > Optical module coupling equipment
- Liechi Intelligent (猎奇智能) (no ticker) [research]
  > Optical module coupling equipment
- Mycronic (MRSI Systems) (MYCR.ST) [research]
  > MRSI high-precision die bonders for lasers, PDs and photonic components
- Mycronic AB (MRSI Systems) (MYCR) [research]
  > MRSI high-accuracy die bonders and photonics/optoelectronics assembly platforms
- Palomar Technologies (no ticker) [research]
  > Precision die bonders and wedge/ball bonders for optoelectronic packages
- RoboTechnik (ficonTEC) (300757.SZ (A), H-SHARE LISTED HKEX 2026-09-29) [research]
  > ficonTEC automated active alignment/fiber-coupling, assembly and test equipment for SiPh/CPO modules (wafer-level to die-level), and OCS assembly lines
- SENKO Advanced Components (no ticker) [research]
  > PICAlign alignment architecture (connector/FAU side)
- Santec Holdings (6777) [research]
  > Optical power meters, tunable lasers and light sources inside PICAlign alignment systems (with Aerotech, SENKO); not a standalone bonder
- Suruga Seiki (no ticker) [research]
  > CPO optical coupling alignment platforms: fine-motion stage structure, fast light-search algorithms and optical-power feedback measurement
- TOYO Automation (東佑達) (no ticker) [research]
  > Linear motion modules and CPO optical coupling alignment platforms (with Suruga Seiki)
- TOYO Automation, GMT Global, Allring Tech, FitTech (no ticker) [research]
  > Regional photonics alignment and bonding tools named on the map
- Weijian Intelligent (微见智能) (no ticker) [research]
  > Optical module coupling and high-precision die-attach equipment

## Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)

Before a silicon photonics chip (a chip that carries light on tiny waveguides) is bonded to lasers, fibers and electronics in a co-packaged optics module, it is tested on the wafer. A wafer prober is a precision robot that positions the wafer under electrical needles and, for photonics, under optical fibers or probe heads. Light must be coupled into on-wafer gratings or edge couplers, which needs sub-micron alignment, whereas ordinary electrical probers align to tens of microns. A test cell combines the prober, tunable lasers, optical power instruments, high-speed electrical testers and alignment software. The goal is known good die: only working chips go on to costly packaging, where one bad chip scraps an expensive module. FormFactor (with Advantest and Keysight as partners) leads; Teradyne and ficonTEC offer double-sided cells. Optical alignment know-how and calibrated measurement software make entry hard.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > By using this technology, the memory known good die issue can be mitigated and the development cycle time and cost can be reduced.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > One current process to manufacture advanced packaging involves attaching known good die to a 300mm wafer.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- SEQUANS COMMUNICATIONS (SQNS) 3 hits, 20-F filed 2026-05-11 [not checked yet]
  > ◦ The implementation of advanced “known good die” and wafer-level chip-scale packaging (WLCSP) technology, which reduces chip cost and design footprint, enables the creation of very small and cost-effective LTE modules.
  https://www.sec.gov/Archives/edgar/data/1383395/000138339526000082/sqns-20251231.htm
- Advantest (6857) [research]
  > ATE and test cells for SiPh/CPO (task seed marks it sourced; detail not re-verified)
- Chroma ATE (2360) [research]
  > CPO and silicon photonics test equipment (investing in CPO test)
- FormFactor (FORM) [research]
  > Wafer probers and probe cards plus optical probing (Keystone Photonics) for SiPh, CPO and NPO wafer-level and known-good-die test
- Keysight Technologies (KEYS) [research]
  > PIC wafer-test instrument solution integrated with FormFactor Velox
- MPI Corporation (6223) [research]
  > Probe cards and probe systems, including photonics probing (task seed marks unverified)
- Robo Technik (ficonTEC) (300757.SZ) [research]
  > WLT-D2 double-sided wafer test system via ficonTEC subsidiary
- Teradyne (Quantifi Photonics) (TER) [research]
  > Photonic integrated circuit (PIC) test solutions and silicon photonics test within its Product Test segment

Buyers (they say they purchase it): 908 Devices Inc. (MASS); Bionano Genomics, Inc. (BNGO)

## CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)

Co-packaged optics (CPO) moves the light-to-electricity conversion off a pluggable module at the panel and puts it right next to the switch chip. This step is the assembly: a silicon photonics chip (carries light) is stacked with a small electronic chip (drivers and amplifiers), and that optical engine is mounted on the same package substrate as the big switch or accelerator chip. It is done with the same advanced packaging machinery as AI accelerators (2.5D interposers, hybrid bonding, fan-out), plus extra steps unique to light: attaching fibre arrays, aligning to laser sources, and testing optically. TSMC (COUPE) and the big OSATs ASE/SPIL and Amkor dominate because they own the packaging lines and the yield learning; it is hard because it competes for CoWoS-class capacity, needs micron-level optical alignment, heat management and optical test that few lines have. Volumes are still early (Nvidia Quantum-X/Spectrum-X photonics, Broadcom Bailly/Davisson), so the real constraint is yield and qualification, not yet raw capacity.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01 [not checked yet]
  > Notable technologies include ASEH’s FOWLP (Fan-Out Wafer-Level Package), high-density RDL-based Fanout Package-on-Package (FOPoP), Fanout Chip-on-Substrate (FOCoS), Fanout Chip-on-Substrate-Bridge (FOCoS-Bridge), Fanout System-in-Package (FOSiP), Through Silicon Via (TSV)-based 2.5D and 3D IC, along with Co-Packaged Optics processing capabilities.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, also in our research, 10-K filed 2026-02-20 [not checked yet]
  > We believe that our CPO packaging technology developments will permit ever increasing interface bandwidth improvements between processors, artificial intelligence accelerators, memory and other support components, all coupled together through our CPO solutions.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- Himax Technologies (with FOCI) (HIMX) [research]
  > Wafer-level optics (WLO) for CPO fibre-coupling with FOCI; component/connector, not full packaging
- Intel (Foundry packaging, EMIB; silicon photonics) (INTC) [research]
  > EMIB-class packaging and in-house silicon photonics; CPO packaging unverified in this pass
- JCET Group / Tongfu Microelectronics / Hana Micron / Nepes (candidates) (no ticker) [research]
  > Candidate OSATs (SSE:600584, SZSE:002156, KOSDAQ, KOSDAQ) in fan-out/advanced packaging; CPO capability not verified
- Powertech Technology Inc. (PTI) (6239) [research]
  > Reported expansion into CPO and FOPLP packaging; capability level unconfirmed
- TSMC (2330, TSM) [research]
  > COUPE compact universal photonic engine (SiPh PIC + EIC stacked with SoIC-X) and COUPE on Substrate; CoWoS for ASIC integration

## Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)

A contract manufacturer (EMS, electronics manufacturing services) builds optical modules for companies that design them but do not want to run their own factories. A transceiver is a small pluggable box that turns electrical signals into light and back, so switches and servers can talk over fiber. Building one means placing lasers, photodiodes and lenses to micron accuracy, bonding a driver and signal-processing chips to a circuit board, aligning fiber, then running long electrical and optical tests and burn-in. Fabrinet, based in Thailand, dominates the Western-OEM version of this work: its FY2026 10-K says it is a global leader in precision optical, electro-mechanical and electronic manufacturing for optical communications, and about 48% of FY2026 revenue ($4.64B) came from the data center category. The business is hard to enter because of lengthy qualification cycles, the need to show precision-optical process skill and to protect customer IP, and trained assembly labor and cleanroom buildings that take time to build. It is not the tightest constraint in the chain: indium phosphide lasers and DSPs are scarcer. The leading Chinese module makers (Innolight, Eoptolink) assemble in-house and compete with, rather than use, contract manufacturers.

- Fabrinet (FN) 24 hits, also in our research, 10-Q filed 2026-11-03 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm
- Applied Optoelectronics (in-house assembly, not contract) (AAOI) [research]
  > Builds its own transceivers with own lasers; counted as the in-house substitute, not a contract maker. Target above 500k 800G and 1.6T units per month by end-2026 (company target).
- Celestica (CLS) [research]
  > Data center EMS and networking hardware; optical module contract assembly not confirmed (hypothesis).
- Foxconn Interconnect Technology / Hon Hai, Luxshare, Sercomm, Flex, Plexus, Kimball Electronics (no ticker) [research]
  > Candidate Asian and global EMS firms; no evidence found that they build data center optical transceivers for third parties. Unverified, not counted as makers.
- Jabil Inc. (JBL) [research]
  > Large EMS; named for silicon photonics and CPO work; announced 1.6T LRO transceiver collaboration with Sivers. Volume transceiver production not confirmed.
- Sanmina Corporation (SANM) [research]
  > EMS with optical and communications manufacturing; optical transceiver volume work not confirmed. Bought AMD's ZT Systems manufacturing business Oct 2025 for $2.4B plus 1.2M shares (rack-scale, not optical).

## Laser submounts and chip carriers (AlN/CuW/SiC, pre-deposited AuSn) and hermetic ceramic packages and feedthroughs for TOSA/ROSA and external laser source modules

A laser chip the size of a grain of sand makes heat and must be held precisely. It is soldered onto a small ceramic or metal block called a submount (also chip carrier or heat spreader). The block is usually aluminum nitride, a ceramic that conducts heat almost like metal but does not conduct electricity. Its surface carries thin gold pads, often with a pre-applied gold-tin solder layer so the laser can be attached without flux. The laser-on-submount is then sealed in a hermetic (airtight) metal-ceramic package with electrical feedthroughs and an optical window, so moisture cannot damage the facet. These are the TOSA/ROSA (transmitter/receiver sub-assemblies) inside pluggable transceivers, and the cases of external laser source modules for co-packaged optics. Submounts are made by sintering AlN powder into plates, lapping them, thin-film sputtering Ti/Pt/Au and AuSn, and dicing to chips. HTCC (high-temperature co-fired ceramic) packages are made by screen-printing tungsten circuits on ceramic sheets and firing them together with metal frames brazed on. Japanese ceramic houses (Kyocera, Niterra/NTK, Maruwa) and CETC-linked Sinopack dominate hermetic ceramic packages; thin-film submounts are a fragmented niche of many small firms. It is hard mainly because of tight flatness, metallization and brazing yields and the long qualification of any new package with a laser maker; no source found shows an acute shortage.

- Broadcom Inc. (AVGO) 6 hits, also in our research, 10-K filed 2025-12-18 [not checked yet]
  > Our manufacturing processes and those of our CMs rely on many materials, including silicon, gallium arsenide and indium phosphide (“InP”) wafers, copper lead frames, precious and rare earth metals, mold compound, ceramic packages and various chemicals and gases.
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [not checked yet]
  > Our manufacturing processes consume significant amounts of energy and use many materials, including silicon and SiC, GaN and glass wafers, lead frames, mold compound, ceramic packages and chemicals, gases and water.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- SatixFy Communications Ltd. (SATX, STXYF) 4 hits, 20-F filed 2025-04-01 [not checked yet]
  > Our chips and satellite communications systems, including the manufactured assemblies used in our satellite communications systems, are manufactured by third parties in several countries in Europe and in the Far East using inputs, such as silicon wafers, laminate substrates, gold, copper, lead frames, mold compound, ceramic packages and various chemicals and gases as well as other production supplies used in our manufacturing processes.
  https://www.sec.gov/Archives/edgar/data/1915403/000117891325001156/zk2532913.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12 [not checked yet]
  > We purchase numerous raw materials, such as ceramic packages, precious metals, semiconductor wafers and ICs, from a limited number of external suppliers.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [not checked yet]
  > However, certain materials, e.g., high temperature co-fired ceramic (“HTCC”) ceramic packages, bonded wafers and automotive grade TCXO/VCTCXO IC’s are single-sourced as there is no alternative supplier or the alternative supplier does not guarantee automotive grade materials.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Focuslight Technologies (688167) [research]
  > Laser diode packaging and submounts (unverified)
- Kyocera (6971) [research]
  > AlN and alumina laser submounts with optional AuSn, ceramic and HTCC packages for optical devices
- Maruwa (5344) [research]
  > AlN ceramic substrates and packages (unverified for laser submounts)
- Niterra (NTK Ceratec) (5334) [research]
  > HTCC ceramic packages (unverified for optical use)
- Remtec (no ticker) [research]
  > AlN thin-film submounts
- Schott (no ticker) [research]
  > Hermetic glass-to-metal feedthroughs and TO headers
- SemiGen (no ticker) [research]
  > Laser diode submounts with Au/Sn pads
- Sinopack (Zhongci Electronics, CETC 13th institute) (003031) [research]
  > HTCC ceramic housings for optical devices (unverified)
- Tecnisco (no ticker) [research]
  > Ceramic/AlN submount processing (unverified)
- Tong Hsing Electronic (同欣電子) (6271 (FROM MEMORY, UNVERIFIED)) [research]
  > AlN thin-film submounts with PVD AuSn; ceramic substrates
- Vishay Intertechnology (Specialty Thin Film) (VSH) [research]
  > Thin-film metallized submounts with pre-deposited AuSn
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > AlN laser ceramic submounts for 800G DR8

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); RanMarine Technology B.V. (RAN)

## InP polycrystal synthesis systems and 6N-7N indium and red phosphorus

Stoichiometric polycrystalline InP charge (typically synthesised from 6N-7N indium plus 6N-7N red/yellow phosphorus; used as the feed for VGF/VB/LEC boules), the high-pressure synthesis furnaces that make it, and the 6N-7N indium metal and phosphorus feed. Specification: 6N+ purity, low carrier concentration, correct stoichiometry, low oxide and inclusions. Form: polycrystal ingots or lumps of several kg per charge.

- SUTRO BIOPHARMA, INC. (STRO) 6 hits, 10-K filed 2026-03-23 [not checked yet]
  > We believe the FDA has limited experience with therapeutics in oncology or other disease areas developed in cell-free-based synthesis systems, which may increase the complexity, uncertainty and length of the regulatory approval process for our product candidates.
  https://www.sec.gov/Archives/edgar/data/1382101/000119312526119873/stro-20251231.htm
- AXT Inc (Tongmei and raw-material affiliates) (AXTI) [research]
  > Captive InP polycrystal and raw materials; sells 7N gallium, pBN crucibles, B2O3 via subsidiaries; holds equity in private Chinese raw-material companies.
- Beijing Mingjia (no ticker) [research]
  > InP polycrystal, 3 t to 20 t/yr target.
- Indium Corporation (private, US) (no ticker) [research]
  > High-purity indium metal (per engine context).
- PVA TePla AG (synthesis and VGF systems) (TPE) [research]
  > Kronos VGF InP crystal growth systems (4 and 6 inch); InP synthesis systems per engine context, not independently confirmed.
- Shaanxi Indium Jie (no ticker) [research]
  > Independent merchant 6N InP polycrystal, reported 50 t/yr plus 200 t/yr phase 2.
- Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) (002428) [research]
  > Germanium and InP substrates; reportedly integrated into InP raw material supply and says it has contracted 2027 InP raw material. Polycrystal synthesis in-house is not confirmed.

## SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE

Wafer carriers (susceptors, satellite discs, planetary-reactor ceiling/cover parts) machined from fine-grain, high-purity isostatic (CIP-molded) graphite, then purified (halogen, typically <5 ppm ash class) and coated with dense CVD silicon carbide (tens to ~100+ micrometres) so graphite does not outgas or contaminate InP/GaAs epitaxy. Reactor-specific geometry (Aixtron planetary satellites, Veeco/Emcore turbodisc carriers, 4-6 inch pockets). Consumable with periodic recoat or replacement. For some chemistries (GaN, high-temp SiC epi) TaC coating is an alternative. Not identical to SiC-epi susceptors, though the same makers serve both.

- Entegris (Poco Graphite) (ENTG) [research]
  > Poco graphite and SiC-coated graphite components for semiconductor (unverified in this run)
- Ibiden / Netzsch Graphite / GrafTech (no ticker) [research]
  > Named as isostatic graphite competitors only; susceptor activity not confirmed
- Mersen S.A. (MRN) [research]
  > Isostatic extruded graphite and high-purity graphite tooling for semiconductor, compound semiconductor and PV; coated parts not confirmed
- SGL Carbon SE (SGL) [research]
  > SIGRAFINE isostatic graphite and graphite susceptors with SiC coating for LED/MOCVD and Si/SiC epitaxy; coats parts above 1 m diameter
- Schunk Xycarb Technology (no ticker) [research]
  > CVD SiC-coated graphite MOCVD susceptors (named in market-report list)
- Semicera (no ticker) [research]
  > SiC, TaC and PyC coated graphite susceptors; claims >10,000 units in 2025
- Tokai Carbon Co., Ltd. (5301) [research]
  > Ultra-high-purity isostatic graphite and SiC/TaC-coated semiconductor components (claim from secondary sources)
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isostatic graphite and in-house SiC/TaC-coated graphite (PERMA KOTE brand) susceptors for semiconductor epitaxy; stated world-leading SiC-susceptor share
- Xiangshang Carbon / Henergy / Guojing New Material (no ticker) [research]
  > MOCVD susceptors (names from a market-report list only)

## High-purity red/yellow phosphorus and 7N arsenic

6N-7N (99.9999-99.99999%) red phosphorus (lump/pieces, 2-10 mm) used for InP polycrystal synthesis and MOCVD phosphine; 6N-7N5 metallic arsenic (lump) for GaAs/InGaAs/arsine and GaAs crystal growth. Trace metal and oxide impurities at ppb level; packed under inert atmosphere.

- AXT Inc (raw material subsidiaries in China) (AXTI) [research]
  > Arsenic, InP poly-crystal starting material, 4N-8N gallium, germanium, pBN crucibles, via China JV raw-material companies; captive use for GaAs/InP substrates
- Donghai Dongfang High-purity Electronic Material (no ticker) [research]
  > 7N high-purity arsenic; says tens of tonnes supplied to China market since 2015
- Furukawa Denshi (Furukawa group; exact parent not confirmed) (no ticker) [research]
  > 6N/7N/7N5 high-purity metallic arsenic; claims nearly all Japanese domestic supply
- Nippon Chemical Industrial Co., Ltd. (4092) [research]
  > 6N (99.9999%) high-purity red phosphorus, from Fukushima plants, for InP optical compound semiconductors and semiconductor dopants
- PPM Pure Metals (arsenic; Germany) (no ticker) [research]
  > High-purity arsenic and other III-V elements per market report listings
- Sichuan Western Minmetals / Emei Semiconductor Material / Shandong Humon / Haichen Optoelectronic / Jiangxi Deyi (no ticker) [research]
  > 6N red phosphorus (Western Minmetals, Emei) and arsenic (Humon, Haichen, Deyi)

## CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure)

Batch hot-wall CVD reactor: vacuum-tight water-cooled chamber, graphite heater and insulation, 1,500-2,000 C operation at low pressure (torr range), mandrels/graphite tooling, BCl3 (or other B-halide) and NH3 gas delivery, vacuum pumping, and HCl/NH4Cl scrubbing. Output is free-standing pyrolytic boron nitride (typically wall <=3 mm) shaped on mandrels into VGF/LEC/MBE crucibles. Largely custom-built, high-temperature vacuum furnace engineering.

- Ingersoll Rand Inc. (IR) 13 hits, 10-Q filed 2026-10-30 [not checked yet]
  > The acquisition will enable Ingersoll Rand to combine several technologies like low pressure compressors with SSI’s aeration offerings to provide a comprehensive, end-to-end solution.
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026068577/iri-20260930.htm
- ANTERO RESOURCES Corp (AR) 11 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > The increased gathering and processing revenues between periods is primarily due to higher low pressure gathering and compression volumes from the HG Acquisition and 86 wells connected to their system between periods and increased gathering and centralized compression rates as a result of annual CPI-based adjustments, partially offset by the Utica Shale Divestiture and natural production decline of the wells connected to their system between periods. The increased water handling revenues between periods is primarily due to fresh water delivery volumes for our acreage acquired in the HG Acquisi...
  https://www.sec.gov/Archives/edgar/data/1433270/000110465926119637/ar-20260930x10q.htm
- MOSAIC CO (MOS) 8 hits, 10-K filed 2026-02-27 [not checked yet]
  > There are three different types of ventilation doors underground at K3; high pressure steel doors and low pressure solid roll up doors high pressure steel doors are used directly around the North and South shafts to prevent the short circuiting of fresh air and the recirculation of exhaust air.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/a2025esterhazysk1300tech.htm
- WORTHINGTON ENTERPRISES, INC. (WOR) 8 hits, 10-K filed 2026-07-30 [not checked yet]
  > Bowes served as General Manager of Worthington Cylinder Corporation’s low pressure business unit from October 2019 to November 2022.
  https://www.sec.gov/Archives/edgar/data/108516/000119312526325872/wor-20260531.htm
- CCSC Technology International Holdings Ltd (CCTG) 6 hits, 20-F filed 2026-07-17 [not checked yet] [weak match]
  > We own all of the equipment and machinery, such as computerized vertical injection machine, low pressure injection machine, automatic cable cutting and stripping machine, automatic wire printing machine, automatic crimping machine, automatic soldering machine, automatic sealing machine, laser welding machine, laser engraving machine, automatic wire twisting machine, automatic cable winding machine, automatic shrink film packing machine, and PCBA de-panel machine at our factory, which were valued at approximately $1.98 million as of March 31, 2026, net of depreciation costs. We focus on best pr...
  https://www.sec.gov/Archives/edgar/data/1931717/000121390026079169/ea0297385-20f_ccsctech.htm
- CENTRAL PUERTO S.A. (CEPU) 6 hits, 20-F filed 2026-04-22 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1717161/000129281426002446/cepuform20f_2025.htm
- CORE MOLDING TECHNOLOGIES INC (CMT) 6 hits, 10-K filed 2026-03-10 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1026655/000102665526000009/cmt-20251231.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [not checked yet]
  > Chemical vapor infiltration (CVI) is a variant of a chemical vapor deposition process that is performed at low pressures to allow for coating the internal surfaces of a porous material.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- FRESH DEL MONTE PRODUCE INC (DMC) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > To mitigate water risks, we have invested heavily to upgrade existing infrastructure to more efficient irrigation systems like drip or low pressure/low volume sprinkler systems in Kenya and Guatemala .
  https://www.sec.gov/Archives/edgar/data/1047340/000104734026000015/fdp-20251226.htm
- INTERLINK ELECTRONICS INC (LINK) 6 hits, 10-K filed 2026-03-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/828146/000110465926035244/link-20251231x10k.htm
- Leishen Energy Holding Co., Ltd. (LSE) 6 hits, 20-F/A filed 2026-04-29 [not checked yet]
  > It is composed of a ground control panel, a high and low pressure control valve group, electro-static discharge (“E.S.D.”) emergency shutdown mechanism, remote termination units (“RTU”) remote control mechanism, electric control box, and hydraulic pump (electric or manual).
  https://www.sec.gov/Archives/edgar/data/1985139/000149315226019563/form20-fa.htm
- Mingteng International Corp Inc. (MTEN) 6 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1948099/000121390026050226/ea0287175-20f_mingteng.htm
- ORMAT TECHNOLOGIES, INC. (ORA) 6 hits, 10-K filed 2026-02-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1296445/000129644526000006/ora-20251231.htm
- TRIMAS CORP (TRS) 5 hits, 10-K filed 2026-03-02 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/842633/000084263326000012/trs-20251231.htm
- Aura Minerals Inc. (AUGO) 4 hits, 20-F/A filed 2026-04-29 [not checked yet]
  > This assemblage is indicative of high temperature (650-700°C) and relatively low pressure (3-4 kb) conditions.
  https://www.sec.gov/Archives/edgar/data/1468642/000117184326002783/f20fa_033126.htm
- Acme furnace (marketplace listing: 'BN coating boron nitride deposition furnace') (no ticker) [research]
  > Boron nitride deposition furnace with graphite heating element, >1600 C, per Made-in-China listing

Buyers (they say they purchase it): NISOURCE INC. (NI); National Energy Services Reunited Corp. (NESR); Antero Midstream Corp (AM); CUMMINS INC (CMI); Cavitation Technologies, Inc. (CVAT); Capital Clean Energy Carriers Corp. (CCEC); Essential Utilities, Inc. (WTRG); Summit Midstream Corp (SMC)

## 6N-7N high-purity indium metal

Refined indium metal at 99.9999% (6N) to 99.99999% (7N) purity, as ingot, shot or bar, further purified (zone refining, vacuum distillation, electro-refining) from 4N-5N refinery output. Main mass input to InP polycrystal synthesis (with 6N-7N red phosphorus) and to MOCVD precursors (TMI/TEI). Lower grades go to ITO, solders, CIGS and InSb.

- 5N Plus (VNP) [research]
  > High-purity indium and compounds; Teck feedstock agreements for indium and germanium (dates inconsistent in search results)
- DOWA Holdings (5714) [research]
  > High-purity indium (named as known maker in the engine context; not verified in this run)
- Indium Corporation (no ticker) [research]
  > Refined indium and high-purity indium for semiconductor and solder use (grade for InP not confirmed)
- JX Advanced Metals (5016) [research]
  > High-purity indium and InP materials (engine context; not verified here)
- Korea Zinc (010130) [research]
  > Refined indium up to 99.999% (5N) at Onsan; described as the world's largest refined indium producer
- Umicore (UMI) [research]
  > High-purity indium and germanium products (engine context)
- Vital Materials (no ticker) [research]
  > High-purity metals including indium (engine context)

## High-pressure InP synthesis furnaces

High-pressure (tens of bar) in-situ or injection InP synthesis systems that react 6N-7N indium with red or white phosphorus in a pressure vessel to produce stoichiometric polycrystalline InP charge for VGF/VB/LEC growth. Specific pressure, charge size and grade specifications were not found in any primary source.

- DAQO NEW ENERGY CORP. (DQ) 3 hits, 20-F filed 2026-04-20 [not checked yet]
  > Equipment The major polysilicon production equipment includes hydroelectrolysis devices, hydrochlorination synthesis furnaces, TCS synthesis furnaces, distillation towers, polysilicon deposition reactors, hydrogenation reactors, exhaust gas recovery units and distribution control systems.
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm
- PVA TePla AG (TPE.DE) [research]
  > KRONOS VGF crystal growth systems (100-150 mm InP) and, per analyst notes, InP synthesis systems.

## High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)

Isotropic graphite blocks, CIP-molded from fine coke/pitch powder (grain about 5-20 um), baked, graphitized and halogen-purified to very low ash (semiconductor grade is low-ppm; some Chinese makers claim 6N). Supplied as blocks/discs, then machined and SiC CVD-coated into MOCVD/MBE susceptors and satellite discs.

- Zentek Ltd. (ZTEKF) 2 hits, 40-F/A filed 2026-06-26 [not checked yet] [weak match]
  > EX-99.1 2 exhibit99-1.htm EXHIBIT 99.1 Zentek Ltd.: Exhibit 99.1 - Filed by newsfilecorp.com Annual Information Form ZENTEK LTD. For the year ended March 31, 2026 Dated as of June 25, 2026 TABLE OF CONTENTS PRELIMINARY NOTES 1 FORWARD-LOOKING INFORMATION 1 CORPORATE STRUCTURE 2 Name, Address, and Incorporation 2 Inter-corporate Relationships 2 GENERAL DEVELOPMENT OF THE BUSINESS 3 Three Year History 3 Subsequent Events 18 Significant Acquisitions 20 DESCRIPTION OF THE BUSINESS 20 General 20 Other 22 RISK FACTORS 23 Negative Operating Cash Flow 23 Uncertainties Relating to the Company's Busines...
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-1.htm
- Dongfang Tanso (Dongfang Carbon) (832175) [research]
  > Isostatic ultrafine graphite, 10,000 t/yr line, semiconductor and PV uses
- Entegris (POCO) (ENTG) [research]
  > POCO premium graphite for EDM, glass, other uses; semiconductor use implied
- Fangda Carbon New Material (600516) [research]
  > Ultra-high-purity isostatic graphite; claims 6N batch supply to SiC/Si semiconductor makers, substituting imports
- Mersen (MRN) [research]
  > Isostatic and extruded graphite, US plant Columbia TN, semiconductor focus
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite (Bonn), SiC-coated semiconductor components
- Tokai Carbon Co., Ltd. (5301) [research]
  > Ultra-high-purity isostatic graphite for semiconductor use (per market reports)
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isotropic graphite (world's largest claimed), SiC-coated semiconductor parts

## CVD SiC coating furnaces and graphite purification/graphitization furnaces

(a) Hot-wall vacuum CVD furnaces for depositing dense beta-SiC (typically MTS/H2 chemistry, about 1100-1400 C) on isostatic graphite susceptors, satellite discs and rings, with large batch chambers. (b) Graphite purification furnaces (halogen/Cl2 or vacuum, 2,200-2,400 C) and graphitization furnaces (Acheson or direct-resistance, up to about 3,000 C+) to get ash below ppm levels.

- VEECO INSTRUMENTS INC (VECO) 2 hits, 10-K filed 2024-02-16 [not checked yet] [weak match]
  > P0D P1Y P1Y P10D P7Y 1 P1Y http://www.veeco.com/20231231#AccruedAndOtherLiabilitiesCurrent http://fasb.org/us-gaap/2023#OperatingLeaseLiabilityNoncurrent http://www.veeco.com/20231231#AccruedAndOtherLiabilitiesCurrent http://www.veeco.com/20231231#AccruedAndOtherLiabilitiesCurrent http://www.veeco.com/20231231#AccruedAndOtherLiabilitiesCurrent 0000103145 2023 FY false http://fasb.org/us-gaap/2023#MeasurementInputDiscountRateMember http://fasb.org/us-gaap/2023#MeasurementInputDiscountRateMember http://fasb.org/us-gaap/2023#MeasurementInputDiscountRateMember http://fasb.org/us-gaap/2023#Accounti...
  https://www.sec.gov/Archives/edgar/data/103145/000155837024001289/veco-20231231x10k.htm
- Chugai Ro Co., Ltd. (1964) [research]
  > Industrial furnaces including carbonizing, graphitizing and purification furnaces for carbon materials, 3,000 C+ ultra-high-temperature furnaces
- PVA TePla AG (TPE) [research]
  > Graphite purification furnaces (Carbon.Pure, 2,200-2,400 C), CVD systems for SiC coating/HTCVD, high-temperature vacuum furnaces
- Ruideer / Sinter HIP Furnace (listing site) (no ticker) [research]
  > SiC CVD coating furnace for graphite susceptors and etching rings, 5-6 month lead time claimed
- Semicorex (no ticker) [research]
  > CVD SiC coated susceptors; advertises custom CVD furnace solutions
- Shinko Yogyo (Kakino) / Thermonic ENG / Centorr Vacuum Industries / Ipsen (no ticker) [research]
  > Ultra-high-temp graphitization or carbon furnaces (3,000-3,200 C); Centorr and Ipsen are already known to engine, listing status not checked

## Recycled ITO sputtering-target scrap (4N indium feed)

Spent ITO (In2O3:SnO2, typically 90:10 wt%) sputtering-target remnants, target-manufacturing offcuts/grinding sludge and chamber-deposit residues, reclaimed by acid dissolution or electrolysis to 4N (99.99%) indium, then refined to 5N-7N for TMIn, InP polycrystal and InP substrate feed. Form: indium ingot/shot at 4N-4N5, or In-Sn alloy intermediate that must be split.

- Indium Corporation (no ticker) [research]
  > ITO/IGZO target reclaim and recycle service returning indium; also high-purity indium products
- Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) (000711) [research]
  > Zinc-residue indium recovery (crude indium via Guizhou Hongtai); ITO target line in restart; planned indium recycling
- JX Advanced Metals (5016) [research]
  > Indium recovery from ITO scrap (US patent family 'Method for collection of valuable metal from ITO scrap', assignee not confirmed from snippet); ITO targets; TMIn/InP
- Korea Zinc (010130) [research]
  > 99.99%+ indium ingot from zinc by-product at Onsan (primary, not scrap)
- Mitsui Mining & Smelting (5706) [research]
  > ITO targets and indium recycling (named in node seed; not verified)
- Samsung Corning Advanced Glass (no ticker) [research]
  > Seed list; ITO scrap role unverified
- Sumitomo Metal Mining (5713) [research]
  > Indium refining and ITO target feed (seed list; not verified)

## High-purity graphite hot zones, heaters and insulation

A crystal growth furnace for indium phosphide or gallium arsenide wafers is essentially an insulated oven that melts the raw material in a crucible and then cools it very slowly from the bottom up so one single crystal forms. The hot zone is the set of parts inside that oven: graphite heater strips or cylinders that glow with electric current, graphite shields that shape the heat, and layers of fluffy graphite felt or rigid carbon boards that keep the heat in. Their shape and cleanliness decide how smooth the temperature gradient is, and so whether the crystal grows without defects; metal impurities released from the graphite can poison the wafer. The parts are made by grinding coke and pitch into fine powder, pressing it evenly from all sides in a huge rubber mould (cold isostatic pressing), baking it and heating it to about 2,800 C to turn it into graphite, purifying it in hot halogen gas, and machining it precisely. The business is led by a few Japanese and European carbon groups (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Entegris/POCO) with fast-growing Chinese entrants. It is hard because large, uniform, ultra-pure blocks need specialised presses and long purification cycles, and every furnace builder qualifies one grade and drawing. It is a small niche on a much larger graphite industry and is probably not a hard bottleneck for optical links today.

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [not checked yet]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2024-02-29 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1728205/000172820524000034/pll-20231231.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [not checked yet]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [not checked yet]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Calcarb / Americarb / Bay Carbon (no ticker) [research]
  > Rigid carbon-fibre insulation, graphite felt and machined hot zones for vacuum furnaces.
- Dongfang Tanso (Dongfang Carbon) (832175) [research]
  > Ultrafine isostatic graphite and machined parts; 10,000 t/yr line claimed.
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > POCO fine-grain graphite and machined/coated parts for semiconductor equipment and furnaces.
- Fangda Carbon New Material Co., Ltd. (600516) [research]
  > Isostatic/special graphite and carbon materials.
- Hunan Boyun New Materials (002297) [research]
  > Carbon-carbon thermal-field parts (heaters, crucibles, insulation) mostly for photovoltaic silicon puller furnaces; InP/GaAs use not established (knowledge-based).
- Ibiden Co., Ltd. (4062) [research]
  > Isotropic graphite (carbon products unit); hot-zone use unverified.
- Kureha Corporation (4023) [research]
  > Carbon-fibre felt and rigid insulation boards for high-temperature furnaces (knowledge-based).
- Mersen S.A. (MRN) [research]
  > Isostatic and extruded graphite, machined hot-zone parts, graphite felt and C/C insulation for high-temperature furnaces.
- Morgan Advanced Materials plc (MGAM) [research]
  > Carbon and graphite components, furnace parts and insulation (knowledge-based).
- Nippon Carbon Co., Ltd. (5302) [research]
  > Graphite/carbon products; hot-zone relevance unverified.
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite (Bonn, Yangquan), graphite felt and C/C hot-zone parts, SiC-coated graphite.
- Schunk Carbon Technology / Schunk Xycarb (no ticker) [research]
  > Graphite parts, felt and C/C for furnaces and semiconductor equipment.
- Tokai Carbon Co., Ltd. (5301) [research]
  > Fine isotropic graphite and machined graphite parts for semiconductor and furnace use.
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isotropic graphite blocks and machined graphite parts for semiconductor and crystal-growth furnaces, SiC-coated graphite, carbon felt/C-C.

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## Pressure vessels, multi-zone power and temperature controls

This is the sealed steel 'pressure cooker' and the control electronics inside an indium phosphide (InP) crystal-growing furnace. InP crystals are grown from a molten charge at about 1,060 C, and phosphorus tries to boil out of the melt, so the chamber is filled with inert gas at tens of times atmospheric pressure to keep it in. The vessel must be certified under pressure-equipment law (ASME or the EU Pressure Equipment Directive) with water-cooled walls, high-pressure electrical and thermocouple feedthroughs and safety interlocks. Inside, several independently powered heater zones are ramped by software in tiny steps (fractions of a degree per hour) so the melt freezes slowly from the bottom up into a low-defect crystal. These parts are made by the furnace builders themselves (PVA TePla, Kobelco, or the crystal makers in-house at AXT and Sumitomo Electric) from bought-in forgings, power controllers and sensors. The hard part is not the vessel metal but certification plus years of recipe tuning to get dislocation-free 6-inch crystals. Few merchant vendors exist, so crystal makers cannot easily buy extra capacity. Note: SEC full-text searches found no filer describing this product, and only one web search was available, so most maker statements below are unverified.

- BWX Technologies, Inc. (BWXT) 28 hits, 10-Q filed 2026-11-02 [not checked yet] [weak match]
  > • Our Commercial Operations segment fabricates commercial nuclear steam generators, nuclear fuel, fuel handling systems, pressure vessels, reactor components, heat exchangers, tooling delivery systems and other auxiliary equipment, including containers for the storage of spent nuclear fuel and other high-level waste and supplies nuclear-grade materials, precisely machined components for nuclear utility customers and complex, heavy-walled and heat-transfer components for other customers. We supply the global nuclear industry with large, heavy components and are the only commercial heavy nuclear...
  https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/bwxt-20260930.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Scheduled inspections, including required safety inspections which entail the disassembly of various components such as steam boilers, pressure vessels and other equipment requiring safety certifications, are also conducted during plant turnarounds.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- Bon Natural Life Ltd (BON) 12 hits, 20-F filed 2026-01-23 [not checked yet]
  > Furthermore, various special equipment, such as boilers, pressure vessels, pressure pipes, and elevators, was in use on-site in these factories, which involve a high degree of safety risks.
  https://www.sec.gov/Archives/edgar/data/1816815/000149315226003270/form20-f.htm
- MUELLER INDUSTRIES INC (MLI) 12 hits, 10-Q filed 2026-10-21 [not checked yet]
  > The range of products we manufacture is broad: copper tube and fittings; line sets; brass rod, bar, and shapes; aluminum and brass forgings; aluminum impact extrusions; refrigeration valves and fittings; pressure vessels; steel nipples; insulated flexible duct systems; and high-quality wire and cable solutions.
  https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm
- BROADWIND, INC. (BWEN) 7 hits, 10-Q filed 2025-08-12 [not checked yet]
  > In other industrial markets, the Company provides crane components, pressure vessels, frames and other structures.
  https://www.sec.gov/Archives/edgar/data/1120370/000143774925026122/bwen20250630_10q.htm
- CHART INDUSTRIES INC (GTLS, GTLS-PB) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > Primary products used in these applications include brazed aluminum heat exchangers, cold boxes, pressure vessels, Core-in-Kettle®, air cooled heat exchangers, and fans.
  https://www.sec.gov/Archives/edgar/data/892553/000089255326000027/gtls-20251231.htm
- FORUM ENERGY TECHNOLOGIES, INC. (FET) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > We engineer, fabricate and install separators, packaged production systems and pressure vessels, skidded vessels with gas measurement, modular process plants, header and manifold skids, process and flow control equipment and separators to help clean and process oil or natural gas as it travels from the wellhead and along the transmission line to the refinery.
  https://www.sec.gov/Archives/edgar/data/1401257/000140125726000015/fet-20251231.htm
- INNOVATE Corp. (VATE) 6 hits, 10-K filed 2026-03-26 [not checked yet]
  > In addition, through its Aitken business ("Aitken"), DBMG manufactures pressure vessels, strainers, filters, separators and a variety of customized products.
  https://www.sec.gov/Archives/edgar/data/1006837/000100683726000014/vate-20251231.htm
- Mistras Group, Inc. (MG) 6 hits, 10-K filed 2026-03-11 [not checked yet]
  > Typical issues inspected by MISTRAS technicians include potential corrosion, cracking, pitting, leaking, faults and flaws in piping, storage tanks and pressure vessels, as well as a wide range of other industrial assets and public infrastructure.
  https://www.sec.gov/Archives/edgar/data/1436126/000162828026016765/mg-20251231.htm
- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31 [not checked yet]
  > We have developed a range of technologies that are particularly suited for use in hydrogen storage and transportation, where we have seen demand for large, high-pressure vessels used in the build out of hydrogen refueling stations for heavy-duty vehicles and buses in various parts of the world.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- MEXICAN PETROLEUM (no ticker) 5 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > ck0000932782-20251231 International Financial Reporting Standards MX MX 0000932782 FY false P1Y P1Y P1Y iso4217:USD iso4217:MXN xbrli:pure iso4217:MXN iso4217:USD ck0000932782:segment ck0000932782:customer iso4217:USD ck0000932782:uSDPerBbl iso4217:MXN iso4217:EUR iso4217:MXN iso4217:GBP iso4217:MXN iso4217:JPY iso4217:CHF iso4217:MXN iso4217:CHF iso4217:USD iso4217:MXN iso4217:USD utr:bbl iso4217:USD utr:Mcf utr:bbl ck0000932782:millionsPerDay ck0000932782:serie ck0000932782:installment iso4217:EUR iso4217:JPY iso4217:MXN iso4217:MXV ck0000932782:agreement ck0000932782:derivativeInstrument ck...
  https://www.sec.gov/Archives/edgar/data/932782/000093278226000006/ck0000932782-20251231.htm
- ArcelorMittal (AMSYF, ARCXF, MT) 4 hits, 20-F filed 2026-03-06 [not checked yet]
  > Steel plates are also a core component for pressure vessels and many other major structural applications in power generation and petrochemical processing.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- Enerflex Ltd. (EFXT) 4 hits, 40-F filed 2026-02-26 [not checked yet]
  > Process pipe is designed and fabricated to ASME B31.3, pressure vessels are designed and fabricated to ASME Section VIII, and both process piping and pressure vessels undergo non-destructive testing as well as pressure testing.
  https://www.sec.gov/Archives/edgar/data/1904856/000119312526072743/efxt-ex99_1.htm
- LIQTECH INTERNATIONAL INC (LIQT) 4 hits, 10-K filed 2026-02-27 [not checked yet]
  > The Aqua Solution® also reduces the number of membrane elements, pressure vessels, water and energy consumption, and CO 2 footprint by offering high-flow capabilities at very low pressure with improved filtration characteristics.
  https://www.sec.gov/Archives/edgar/data/1307579/000143774926005983/liqt20251231_10k.htm
- Luda Technology Group Ltd (LUD) 4 hits, 20-F filed 2026-05-15 [not checked yet] [weak match]
  > Use of Special Equipment Pursuant to the Law of the PRC on the Safety of Special Equipment promulgated on June 29, 2013 and effective on January 1, 2014, special equipment refers to boilers, pressure vessels (including gas cylinders), pressure pipelines, elevators, cranes, passenger cable -ways, large entertainment facilities and in-plant (in-factory) special motor vehicles that involve great danger to the personal and property safety, as well as other special equipment applicable to the law according to relevant laws and administrative regulations. Special equipment producers shall be license...
  https://www.sec.gov/Archives/edgar/data/1984124/000121390026057512/ea0285589-20f_ludatech.htm
- Cyberstar (no ticker) [research]
  > High-pressure crystal growth furnaces (own knowledge, unchecked)
- Kobe Steel (Kobelco) (5406) [research]
  > Vertical Bridgman crystal growth furnaces (per map record, unverified)
- Linton Crystal Technologies (no ticker) [research]
  > VGF/VB crystal growth furnaces for GaAs/InP (from own knowledge, not checked)
- PVA TePla AG (TPE) [research]
  > Kronos VGF crystal growth systems with 40 bar high-pressure chamber and multi-zone heater control for InP/GaAs, vessel and controls integrated

Buyers (they say they purchase it): ARGAN INC (AGX); CEMTREX INC (CETX, CETXP); Quality Industrial Corp. (QIND); Samsara Luggage, Inc. (SAML); NextDecade Corp. (NEXT); ioneer Ltd (GSCCF, IONR); BIOHARVEST SCIENCES INC. (BHST); CSI Compressco LP (no ticker)

## Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)

An MOCVD reactor grows the thin crystal layers inside laser and photodiode chips by feeding exact recipes of gases into a hot chamber. The gas panel is the metering and plumbing that decides how much of each gas (for example phosphine, arsine, and a carrier gas bubbled through liquid indium or gallium compounds) reaches the wafer. Layer composition, and so laser wavelength and yield, tracks those flows closely. The flow controller is a small device with a heat-based sensor and a precision valve; panels are made by welding electropolished stainless tubing, fitting ultra-clean valves, then leak, purity and flow testing. MFCs are dominated by Japanese makers (market-research vendors cite Horiba STEC as largest, then Fujikin, Proterial, Lintec, MKS/Brooks), while panel assembly is done by subsystem firms (Ultra Clean, Ichor) and the reactor makers. It is hard because of purity, leak integrity and toxic-gas safety, but parts are shared with the far larger chip-fab market, so MOCVD is a small niche and no MOCVD-specific shortage was found.

- ICHOR HOLDINGS, LTD. (ICHR) 1 hits, also in our research, 10-K filed 2026-02-20 [not checked yet]
  > Our internally developed proprietary components can be integrated into our existing fluid delivery systems as well as our next generation gas panels.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- Beijing Sevenstar Flow (no ticker) [research]
  > MFCs
- Bronkhorst (no ticker) [research]
  > Thermal MFCs
- CVD Equipment Corp (CVV) [research]
  > In-house chemical and gas delivery systems for own MOCVD/CVD tools
- Fujikin (6405) [research]
  > UHP valves, MFCs, gas panels
- Horiba (STEC) (6856) [research]
  > Mass flow controllers; vendor report cites ~61% share
- MKS Inc (incl. Brooks) (MKSI) [research]
  > Mass flow controllers, valves, pressure controllers
- Ultra Clean Holdings (UCTT) [research]
  > Gas delivery systems (weldments, valves, MFC integration) for OEM tools

Buyers (they say they purchase it): CVD EQUIPMENT CORP (CVV)

## Quartzware, showerheads and reactor liners

Inside an MOCVD reactor, which grows the thin crystal layers of laser and photodetector chips, gases enter through a perforated plate called a showerhead, and the chamber is lined with parts of fused quartz (ultra-pure glass) or coated metal. These parts steer the gas so crystal grows evenly across the wafer, and they stay clean at high temperature without shedding impurities. Quartz parts are made by melting high-purity quartz sand or synthetic silica into ingots or tubes, then cutting, welding, grinding and fire-polishing them. Showerheads are precision-drilled metal or SiC plates. They are consumables, cleaned or replaced every few runs to months. Reactor makers (Aixtron, Veeco) keep the flow design proprietary and usually sell replacements themselves, while generic quartzware comes from a few fused-quartz specialists in Japan, Germany, the US and China. The item is small and low in value, so the constraint is weak: it is hard only because of reactor-specific designs and feedstock purity. This pass was thin on evidence (one web search, no SEC hits naming MOCVD quartzware), so most of it is hypothesis.

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [not checked yet]
  > Quartzware – The majority of our process equipment solutions, utilize quartz components which we partially manufacturer internally.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Aixtron SE (in-house showerheads and quartz parts) (AIXA) [research]
  > Proprietary showerheads (Close Coupled Showerhead) and chamber parts for its own MOCVD reactors
- Ferrotec Holdings (Ferrotec Quartz) (6890) [research]
  > Fused quartz and ceramic chamber parts for semiconductor equipment (hypothesis; MOCVD share unknown)
- Heraeus Covantics / Heraeus Quarzglas (no ticker) [research]
  > Fused quartz tubes and components
- Hubei Feilihua Quartz Glass (300395) [research]
  > Fused quartz materials and parts (hypothesis)
- Jiangsu Pacific Quartz (603688) [research]
  > Quartz sand and fused quartz products (hypothesis re MOCVD parts)
- Momentive Technologies (Quartz) (no ticker) [research]
  > Fused quartz and coated parts for MOCVD (TaC capacity expanded 2014)
- Semicorex (no ticker) [research]
  > CVD-SiC showerheads and SiC-coated graphite MOCVD parts
- Shin-Etsu Chemical (Shin-Etsu Quartz) (4063) [research]
  > Synthetic and fused quartz (hypothesis)
- Tosoh Corp (Tosoh Quartz) (4042) [research]
  > Fused quartz glass products and ingots for semiconductor use (hypothesis)
- Tuguan Semiconductor (no ticker) [research]
  > Multi-hole quartz gas injectors and showerheads, quartz baffles and liners for CVD reactors
- WONIK QnC (074600) [research]
  > Quartz and ceramic parts for semiconductor equipment (hypothesis)
- Xiamen Innovacera (no ticker) [research]
  > Ceramic reactor parts (map record)

## Pyrolytic boron nitride crucibles and effusion cells for MBE

Pyrolytic boron nitride is a white, ceramic-like material made by depositing boron nitride from a hot gas onto a graphite mould, then peeling it off as a dense, layered, very pure shell. It is chemically inert, survives 1,500 C or more in vacuum, and does not contaminate what it holds. In molecular beam epitaxy (MBE), which grows laser and detector crystal layers one atomic layer at a time, a small pBN crucible holds gallium, indium, aluminium or arsenic and is heated in an effusion cell so a steady beam of atoms lands on the wafer. The same pBN also holds melts in crystal growth for GaAs and InP substrates. It is made by CVD reactors running boron trichloride or boron halide with ammonia, followed by machining. The market is small and fragmented: Japanese, German and US specialty-ceramics firms, Chinese suppliers, and in-house units of substrate makers. It is hard because the deposition is slow, yields on seamless unibody shapes are low and purity must be very high, so qualification with a growth tool or substrate maker takes a long time.

- AXT INC (AXTI) 6 hits, also in our research, 10-K filed 2026-03-17 [not checked yet]
  > Our raw material companies sell specialty raw materials including 4N, 5N, 6N, 7N and 8N gallium, boron oxide, germanium, arsenic, germanium dioxide, and pyrolytic boron nitride crucibles used, for example, in crystal growth processes, epitaxial layer growth in MBE reactors and manufacturing OLED rings.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm
- Henze Boron Nitride, CreaTec Fischer, Dr. Eberl MBE-Komponenten, SVT Associates, Sumitomo Electric (in-house) (no ticker) [research]
  > Private or captive pBN or MBE cell makers (own knowledge, unverified)
- INNOVACERA (no ticker) [research]
  > PBN VGF, LEC, MBE and conical crucibles and custom parts
- Kennametal (Sintec Ceramics, PBN components) (KMT) [research]
  > PBN components per map record
- Momentive Technologies (Boralectric PBN) (no ticker) [research]
  > Pyrolytic boron nitride components and crucibles (own knowledge)
- Riber (RIB) [research]
  > MBE systems and effusion cells (in-house; crucible supply source unknown)
- Shin-Etsu Chemical (4063) [research]
  > Believed to make pBN crucibles and parts (own knowledge)
- Veeco Instruments (MBE effusion cells; Chorus unibody crucible lineage) (VECO) [research]
  > MBE effusion sources and cells, which use pBN crucibles

## In-situ reflectance, curvature and temperature metrology for MOCVD

MOCVD reactors grow the ultra-thin crystal layers (epitaxy) that become lasers, photodiodes and VCSELs in optical transceivers. The wafer sits inside a hot, sealed reactor, so the grower cannot look at it directly. In-situ metrology is a set of optical instruments mounted on viewing ports on the reactor lid that watch the wafer while it grows. They measure (a) reflectance, which shows layer thickness and growth rate as light interference fringes; (b) wafer curvature, measured by laser spots bounced off the wafer, which shows strain and bowing; and (c) true wafer-surface temperature, by pyrometry, which matters because the susceptor temperature differs from the wafer's. Together they let engineers adjust a run in real time, catch drift, and qualify new epi recipes in far fewer test runs. They are made from lasers, LEDs, photodetectors, spectrometers, precision optics and control software, calibrated against reference wafers. The market is tiny and specialised. LayTec (Berlin, private) is the best-known independent vendor, with OEM integration into Aixtron reactors and use on Veeco reactors. k-Space Associates (US, private) is the other well-known supplier. Reactor makers also develop some sensors in-house. It is hard mainly because of know-how: calibrating thin-film optics on rotating wafers in hot, reactive gas, and the long process-qualification history with reactor makers. The part is small in dollars and is not a volume bottleneck.

- Aixtron SE (in-house pyrometry and reflectance option, with LayTec OEM) (AIXA) [research]
  > Integrates LayTec tools as an option on its reactors and may build its own temperature sensing. Not verified as an independent maker.
- LayTec AG (no ticker) [research]
  > EpiTT, EpiCurve and Pyro families: in-situ reflectance, curvature and emissivity-corrected pyrometry for MOCVD and MBE. It also offers a VCSEL-specific EpiTT.
- k-Space Associates (no ticker) [research]
  > kSA MOS (curvature and stress), kSA BandiT (band-edge temperature), kSA ICE and related in-situ and real-time sensors for MBE and MOCVD. The make claim comes from the map record and my knowledge; it was not verified.

## Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust

When an MOCVD reactor grows the thin crystal layers for laser and photodetector chips, it feeds in arsine and phosphine, gases that are acutely toxic and flammable, and only part of them is used up. The reactor chamber must also be held at low pressure. A vacuum pump (usually a dry pump with no oil in the gas path, since oil would be attacked and contaminated) pulls the gas through the chamber. After the pump, an abatement unit destroys what is left. Typical methods are dry-bed adsorption (a canister of chemical media that locks arsenic and phosphorus in solid form), burn-and-wash units, and wet scrubbers, sometimes in series with a final fab scrubber. Arsenic and phosphorus also leave powder, so lines are heated and purged and the equipment is built from corrosion-resistant metals and coatings. A reactor cannot be permitted or run in a fab without it. The market is led by the big semiconductor vacuum and abatement makers: Edwards and Leybold (Atlas Copco), Ebara, Busch with Pfeiffer, ULVAC, Kashiyama, and Korean specialists such as GST and CS Clean Solutions. It is hard because a single failure risks a toxic release and a scrapped batch, and every model is qualified with the tool maker and the site safety authorities. Evidence in this pass is thin. SEC search found no filer that states it makes this product. Most maker facts are from my own knowledge or from search snippets I could not open, and are marked hypothesis. The one web search used returned only market-research listings.

- HERTZ GLOBAL HOLDINGS, INC (HTZ, HTZWW) 24 hits, 10-Q filed 2025-08-07 [not checked yet]
  > 15 2.6 Hell-or-High-Water Lease Each Lessee’s obligation to pay all rent and other sums hereunder shall be absolute and unconditional, and shall not be subject to any abatement, set-off (except as required under Clause 4.8.6 Tax gross-up below), counterclaim, deduction or reduction for any reason whatsoever.
  https://www.sec.gov/Archives/edgar/data/1657853/000165785325000094/ex1011-italianmasterleasea.htm
- Vulcan Materials CO (VMC) 24 hits, 10-Q filed 2026-10-29 [not checked yet]
  > Litigation and Environmental Matters We are subject to occasional governmental proceedings and orders pertaining to occupational safety and health or to protection of the environment, such as proceedings or orders relating to noise abatement, air emissions or water discharges.
  https://www.sec.gov/Archives/edgar/data/1396009/000162828026068102/vmc-20260930.htm
- Main Street Capital CORP (MAIN) 21 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > Recreational Vehicle Dealer Secured Debt (9) (25) 10/31/2019 SF+ 8.75 % 11/15/2027 — ( 2 ) — Secured Debt (9) 11/15/2016 12.54 % SF+ 8.75 % 11/15/2027 15,191 15,152 15,191 Common Stock (8) 6/10/2010 2,000 2,150 16,110 Common Stock (8) (29) 6/14/2022 238,421 238 678 17,538 31,979 Principle Environmental, LLC Noise Abatement Service Provider Secured Debt 7/1/2011 13.00 % 8/12/2031 6,397 6,335 6,397 Preferred Member Units (8) 2/1/2011 21,806 5,709 14,670 Common Stock 1/27/2021 1,037 1,200 700 13,244 21,767 11 Table of contents MAIN STREET CAPITAL CORPORATION Consolidated Schedule of Investments (...
  https://www.sec.gov/Archives/edgar/data/1396440/000139644026000159/main-20260930.htm
- Optex Systems Holdings Inc (OPXS) 20 hits, 10-Q filed 2026-08-11 [not checked yet]
  > The initial term included 2 months of rent abatement for April and May of 2021.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315226037119/form10-q.htm
- ESTABLISHMENT LABS HOLDINGS INC. (ESTA) 19 hits, 10-Q filed 2026-05-08 [not checked yet]
  > The ROU asset also includes other adjustments, such as for the effects of escalating rents, rent abatement or initial lease costs.
  https://www.sec.gov/Archives/edgar/data/1688757/000168875726000041/esta-20260331.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05 [not checked yet]
  > With our employees focused on safe and reliable operations, environmental stewardship, and disciplined capital and corporate management, we are on a path to decarbonize our ammonia production network – the world’s largest – to enable low-carbon hydrogen and nitrogen products for energy, fertilizer, emissions abatement, and other industrial activities.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- Chemours Co (CC) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > The complaint seeks damages and abatement.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- RICHTECH ROBOTICS INC. (RR) 14 hits, 10-K/A filed 2026-08-07 [not checked yet]
  > Designed with professional cleaning applications, the MX is a floor scrubber tailored to large industrial spaces such as warehouses, factories, large hotel floors, event spaces, schools and universities and department stores.
  https://www.sec.gov/Archives/edgar/data/1963685/000121390026086751/ea0298288-10ka1_richtech.htm
- EQUINOR ASA (EQNR, STOHF) 13 hits, 20-F filed 2026-03-19 [not checked yet]
  > However, CCS is progressing faster than low-carbon fuels due to lower unit-abatement cost and premiums from carbon-dioxide-removal (CDR) credit sales.
  https://www.sec.gov/Archives/edgar/data/1140625/000114062526000013/exhibit154equinor2025ann.htm
- MANNKIND CORP (MNKD) 13 hits, 10-Q filed 2026-11-05 [not checked yet]
  > The total annual rent under the Lease started at approximately $ 9.4 million per year, subject to a 50% rent abatement during the first year of the Lease, and will increase annually by (i) 2.5% in the second through fifth year of the Lease and (ii) 3% in the sixth and each subsequent year of the Lease, including any renewal term, utilizing a weighted average discount rate of 9.0 %.
  https://www.sec.gov/Archives/edgar/data/899460/000119312526449776/mnkd-20260930.htm
- Vaxcyte, Inc. (PCVX) 13 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Thereafter, we were obligated to pay an aggregate of approximately $ 1.9 million in rent payments for the remaining nine months of the first year, with a 3 % rent adjustment (not inclusive of rent abatement) every year thereafter.
  https://www.sec.gov/Archives/edgar/data/1649094/000164909426000054/pcvx-20260930.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT) 12 hits, 10-Q filed 2025-11-06 [not checked yet]
  > In addition, the Adams County Regional Economic Partnership approved incentives in the form of tax abatement with performance-based contingencies.
  https://www.sec.gov/Archives/edgar/data/1899287/000162828025050308/ampx-20250930.htm
- FIRSTENERGY CORP (FE) 12 hits, 10-Q filed 2026-10-28 [not checked yet]
  > On September 30, 2015, the EPA finalized new, more stringent effluent limits for the Steam Electric Power Generating category (40 CFR Part 423) for arsenic, mercury, selenium and nitrogen for wastewater from wet scrubber systems and zero discharge of pollutants in ash transport water.
  https://www.sec.gov/Archives/edgar/data/1031296/000103129626000144/fe-20260930.htm
- INTEVAC INC (IVAC) 12 hits, 10-K/A filed 2025-03-19 [not checked yet]
  > Dickinson held various management and engineering roles at the Edwards Group, a leading developer and manufacturer of sophisticated vacuum products, abatement solutions and related value-added services.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525057827/d896482d10ka.htm
- Marathon Petroleum Corp (MPC) 12 hits, 10-Q filed 2026-11-03 [not checked yet]
  > Plaintiffs are seeking unspecified damages and abatement under various tort theories, as well as breaches of consumer protection and unfair trade statutes.
  https://www.sec.gov/Archives/edgar/data/1510295/000151029526000071/mpc-20260930.htm
- Busch Group (incl. Pfeiffer Vacuum Technology) (no ticker) [research]
  > Dry pumps, turbo pumps; Busch named among top abatement players by a market report; Pfeiffer was delisted after Busch's takeover (my knowledge, unverified)
- CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) (no ticker) [research]
  > Semiconductor exhaust abatement and scrubbers; named by the engine's earlier pass as part of Atlas Copco
- DAS Environmental Expert (no ticker) [research]
  > Point-of-use gas scrubbers for semiconductor fabs
- Ebara Corporation (6361) [research]
  > Dry vacuum pumps and point-of-use abatement (burn-wet, dry) sold as a matched pair
- Edwards Vacuum (no ticker) [research]
  > Dry pumps, boosters and point-of-use abatement for semiconductor and compound-semiconductor tools
- GST (Global Standard Technology) (083450) [research]
  > Point-of-use abatement systems (scrubbers) and temperature controllers
- Japan Pionics (Taiyo Nippon Sanso) (no ticker) [research]
  > Dry-bed hazardous-gas purifiers and abatement for arsine/phosphine (my knowledge, unverified)
- Kanken Techno (no ticker) [research]
  > Dry-bed and other hazardous-gas abatement units for semiconductor and compound-semiconductor fabs; ownership and listing status not checked
- Kashiyama Industries (no ticker) [research]
  > Dry vacuum pumps for semiconductor, strong in Japan
- Leybold (no ticker) [research]
  > Dry and oil-sealed pumps for process and coating tools; less of a leader in hydride abatement (hypothesis)
- ULVAC, Inc. (6728) [research]
  > Dry pumps, cryo pumps, vacuum systems

Buyers (they say they purchase it): TXNM ENERGY INC (TXNM); OGE ENERGY CORP. (OGE); Viking Therapeutics, Inc. (VKTX); Waste Connections, Inc. (WCN); Crexendo, Inc. (CXDO); Ventyx Biosciences, Inc. (VTYX); CarParts.com, Inc. (PRTS); Instil Bio, Inc. (TIL)

## Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification

This is the first link in making the chemicals that grow laser and photodetector crystals for optical transceivers. Those crystals (indium phosphide, gallium arsenide) are grown from vapours of metal-organic compounds such as trimethylindium and trimethylgallium, which are metal atoms bonded to small carbon groups (methyl, ethyl). The carbon groups come from cheap bulk organics (methyl or ethyl chloride, bromide, iodide) or from trimethylaluminium (TMA) and triethylaluminium (TEA), aluminium alkyls made at industrial scale as polymer catalysts. A precursor maker reacts the alkyl source with a metal or metal halide, then purifies the product repeatedly by distillation, sublimation and adsorption until oxygen, water, silicon, zinc and carbon are at parts-per-billion levels. The bulk alkyls are commodities, but TMA ignites in air, so handling and packaging keep the field small. The real difficulty is the proprietary ppb-grade purification, which must be re-qualified at each epitaxy customer. Bulk aluminium alkyls are dominated by Nouryon, Lanxess, Albemarle and Tosoh Finechem; a handful of precursor houses do the electronics-grade finishing. Public primary sources on this sub-layer are very thin, so the maker list is mostly my own knowledge (hypothesis).

- Albemarle (ALB) [research]
  > Aluminum alkyls (PCS organometallic co-catalysts incl. aluminum, magnesium, zinc alkyls, also used in electronics)
- Anhui Botai Electronic Materials (no ticker) [research]
  > Semiconductor-grade TMA, TMGa and other MO sources (named in a market report snippet; listing status not checked)
- Jiangsu Nata Opto-electronic Material (300346) [research]
  > Electronic-grade TMA, TMGa, TMIn and other MO sources (reportedly integrated from alkyl), TMIn about 5 t/yr
- Lanxess (Chemtura legacy aluminium alkyls) (LXS) [research]
  > Aluminium alkyls including TMA, 6N grades per market reports
- Merck KGaA (EMD Electronics / SAFC) (MRK) [research]
  > High-purity MO precursors, in-house alkyl purification (unverified)
- Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) (4183) [research]
  > Aluminium alkyls via Nippon Aluminum Alkyls JV with Albemarle (stake sold by Albemarle in 2025)
- Nouryon (no ticker) [research]
  > Trimethylaluminium and other aluminium alkyls (HPMO business) plus TMIn SSG
- Tosoh Finechem (no ticker) [research]
  > Aluminium alkyls (TMA/TEA) and semiconductor-grade organometallics (my knowledge, unverified)

## Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers

Chemicals such as trimethylindium or arsine used to grow laser and photodetector crystals ship and feed to the reactor in sealed stainless-steel vessels (cylinders and bubblers, where carrier gas picks up vapour from a liquid or solid). The inside metal is polished so nothing sticks or flakes off, and metal-gasket connections keep air and moisture out. Point-of-use purifiers sit just before the reactor and strip the last traces of water and oxygen with reactive beds. Without this hardware the chemical is contaminated in transit, ruining crystal layers and chip yield. Makers machine and weld stainless parts, electropolish and clean them, leak-test them, and for purifiers formulate and pack the absorbent media. Swagelok, Parker and Fujikin dominate valves and fittings, and Entegris dominates specialty cylinders and purifiers. It is hard because the standard is parts-per-billion contamination and customers requalify any change. The hardware is a small-dollar item shared with the much larger silicon chip industry, so it is not optical-specific.

- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11 [not checked yet]
  > Our GateKeeper® gas purifiers and large, facility-wide gas purification systems provide continuous purified gas supply to customer fabs from the point of creation on the gas pads to the point-of-use at the wafer by chemically reacting and absorbing contaminants, effectively removing gaseous contaminants down to part-per-trillion levels.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Donaldson Company (DCI) [research]
  > Industrial gas purification filtration, drying and purification products (general, not clearly semiconductor-grade).
- Fujikin Incorporated (6405) [research]
  > Ultra-high-purity valves, fittings and gas delivery components.
- Nippon Sanso Holdings (Japan Pionics) (4091) [research]
  > Point-of-use gas purifiers (Japan Pionics) and cylinders.
- Pall Corporation (Danaher) (no ticker) [research]
  > Gas filtration and purification for semiconductor.
- Parker Hannifin (PH) [research]
  > Ultra-high-purity valves and fittings (Parker Veriflo, Autoclave); named by Ultra Clean as a gas delivery component competitor.
- SAES Getters (SAES Pure Gas) (SG) [research]
  > Point-of-use gas purifiers (own knowledge, unverified).
- Swagelok Company (no ticker) [research]
  > VCR metal-gasket face-seal fittings and UHP valves; the original VCR brand.
- Ultra Clean Holdings (UCTT) [research]
  > Gas delivery systems and gas delivery component solutions; integrator of valves into panels.

## ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification

Before a bottle of MOCVD precursor (for example trimethylgallium or trimethylindium) or a purified gas can be sold to a laser or photodiode maker, the supplier must prove it is almost perfectly pure, to parts per billion or better. This is done with lab instruments: ICP-MS burns a digested sample in a plasma and counts metal atoms by mass; gas chromatographs separate and measure organic and gaseous contaminants; and dedicated trace moisture and oxygen analyzers (laser absorption, cavity ring-down, electrochemical or capacitive sensors) detect water and oxygen, which poison compound semiconductor crystals. Every lot is tested and a certificate of analysis is issued. The instruments are made by a small number of established, multi-vendor instrument companies and are built on mature technology; the hard parts are the ultra-clean sample handling, calibration standards and operator know-how, not instrument supply. This is a mature, not scarce, part of the chain.

- AGILENT TECHNOLOGIES, INC. (A) 5 hits, also in our research, 10-K filed 2024-12-20 [not checked yet] [weak match]
  > Key product categories include: liquid chromatography ("LC") systems and components; liquid chromatography mass spectrometry ("LCMS") systems; gas chromatography ("GC") systems and components; gas chromatography mass spectrometry ("GCMS") systems; inductively coupled plasma mass spectrometry ("ICP-MS") instruments; atomic absorption ("AA") instruments; microwave plasma-atomic emission spectrometry ("MP-AES") instruments; inductively coupled plasma optical emission spectrometry ("ICP-OES") instruments; raman spectroscopy; laboratory software for sample tracking; information management and analy...
  https://www.sec.gov/Archives/edgar/data/1090872/000109087224000049/a-20241031.htm
- DENISON MINES CORP. (DNN) 5 hits, 40-F filed 2026-03-30 [not checked yet]
  > Geochemical results from composite core samples are reported as parts per million (“ppm”) obtained from a partial HNO 3 :HCl digest with an ICP-MS finish.
  https://www.sec.gov/Archives/edgar/data/1063259/000110465926036912/dnn-20251231xex99d2.htm
- BRUKER CORP (BRKR, BRKRP) 4 hits, also in our research, 10-Q filed 2026-05-07 [not checked yet] [weak match]
  > 10-Q 12-31 Q1 0001109354 false http://bruker.com/20260331#InvestmentInBusinessesMember http://fasb.org/srt/2025#ChiefExecutiveOfficerMember http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#OtherNonrecurringExpense http://fasb.org/us-gaap/2025#OtherNonrecurringExpense http://fasb.org/us-gaap/2025#OtherNonrecurringExpense http://fasb.org/us-gaap/2025#OtherNonrecurringExpense http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent...
  https://www.sec.gov/Archives/edgar/data/1109354/000119312526211889/brkr-20260331.htm
- Clene Inc. (CLNN) 4 hits, 10-K filed 2026-03-17 [not checked yet]
  > To investigate blood-brain barrier penetrance of CNM-Au8, inductively coupled mass spectrometry (ICP-MS) was used for ultrasensitive gold quantitation.
  https://www.sec.gov/Archives/edgar/data/1822791/000143774926008502/clnn20251231_10k.htm
- Hudbay Minerals Inc. (HBM) 3 hits, 40-F filed 2026-03-27 [not checked yet]
  > Copper, zinc and silver were digested in aqua regia and analyzed by inductively coupled plasma optical emission spectrometry (ICP-OES) and more recently in 2016 by inductively coupled plasma mass spectrometry (ICP-MS).
  https://www.sec.gov/Archives/edgar/data/1322422/000106299326001648/exhibit99-1.htm
- Atlas Lithium Corp (ATLX) 2 hits, 10-K/A filed 2026-08-14 [not checked yet]
  > The SGS Geosol analytical method used by Atlas is a 31-element analytical package using sodium peroxide fusion followed by both Inductively Coupled Plasma Atomic Emission Spectrometry (ICP-AES) and ICP-MS finish (SGS code ICP90A).
  https://www.sec.gov/Archives/edgar/data/1540684/000149315226038339/ex96-1.htm
- Austin Gold Corp. (AUST) 2 hits, 20-F filed 2026-03-26 [not checked yet]
  > in Ancaster, Ontario, Canada for Ultra trace HR-ICP-MS analysis.
  https://www.sec.gov/Archives/edgar/data/1817740/000110465926035225/aust-20251231x20f.htm
- ENERGY FUELS INC (UUUU) 2 hits, 10-K filed 2026-02-26 [not checked yet]
  > In addition, the monazite was re-estimated using data from ICP-MS analysis rather than XRF data, as was used for the 2022 Mineral Resource estimate.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm
- Elevra Lithium Ltd (ELVR, SYAXF) 2 hits, 20-F filed 2026-11-02 [not checked yet] [weak match]
  > EM Electromagnetic FA Fire Assay FEGB Frotet-Evans greenstone belt FS Feasibility study G&A General and administration GESTIM Gestion des titres miniers (the MRNF’s online claim management system) GOR Gross overriding revenue (royalty) HLS Heavy liquid separation IBA Impact and Benefit Agreement ICP-MS Inductively coupled plasma mass spectrometry ICP-AES Inductively coupled plasma atomic emission spectroscopy ICP-OES Induced coupled plasma optical emission spectrometry ID2 Inverse distance squared IP Induced polarization S-K 1300 Technical Report Summary - Moblan Lithium Project – 2026 24 Abbr...
  https://www.sec.gov/Archives/edgar/data/1739016/000114036126041590/ef20075177_ex15-15.htm
- FURY GOLD MINES LTD (FURY) 2 hits, 20-F filed 2025-04-01 [not checked yet]
  > All samples are assayed using 50 g nominal weight fire assay with atomic absorption finish (Au-AA24) and multi-element four acid digest ICP-AES/ICP-MS method (ME-MS61).
  https://www.sec.gov/Archives/edgar/data/1514597/000143774925010348/fury20241231c_20f.htm
- Foremost Lithium Resource & Technology Ltd. (FMST, FMSTW) 2 hits, 20-F filed 2026-06-30 [not checked yet]
  > Analytical work is conducted using industry-standard methods, including ICP-MS and ICP-OES following both total and partial digestion techniques.
  https://www.sec.gov/Archives/edgar/data/1935418/000117184326004369/fmst20260331_20f.htm
- IPERIONX Ltd (IPX) 2 hits, 20-F filed 2026-09-29 [not checked yet]
  > TECHNICAL REPORT SUMMARY ON FEASIBILITY STUDY Page 337 Acronym Definition HREC Heavy rare earth concentrate, HREE-dominant by value HREE Heavy rare earth elements HTRS High-tension roll separator HV High voltage I/O Input/output ICP-MS Inductively-couple plasma mass spectrometry ID2 Second power interpolation IP Individual Permit IPaC USFWS Information for Planning and Consultation IperionX IperionX Limited IRMS Induced roll magnetic separator IRR Internal Rate of Return Irtec Innovative Reclamation Technologies & Engineering Co., Inc.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm
- MP Materials Corp. / DE (MP) 2 hits, 10-K filed 2026-02-26 [not checked yet] [weak match]
  > EX-96.1 12 mpmcexhibit961123125.htm EX-96.1 HTML Exhibit 96.1 SEC Technical Report Summary 2025 S-K 1300 TRS Update Mountain Pass Mine San Bernardino County, California Effective Date: October 1, 2025 Report Date: February 16, 2026 Report Prepared for MP Materials Corp. 1700 S. Pavilion Center Dr. Eighth Floor Las Vegas, NV 89135 Report Prepared by SRK Consulting SRK Consulting (U.S.), Inc. 999 Seventeenth Street, Suite 400 Denver, CO 80202 SRK Project Number: USPR002310 SRK Consulting (U.S.), Inc. SEC 2025 Technical Report Summary Update– Mountain Pass Mine Page 2 Table of Contents 1 Executiv...
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2025-02-26 [not checked yet] [weak match]
  > EX-96.2 19 ex962s-k1300authierlithi.htm EX-96.2 ex962s-k1300authierlithi Authier Lithium Technical Report Summary – Quebec, Canada Exhibit 96.2 Authier Lithium Technical Report Summary – Quebec, Canada Date and signature page This Technical Report Summary is effective as of the 30th of June 2024. Name: Anthony O’Connell B.Eng. Signature: Date: February 18, 2025 Name: Steve Andrews Signature: Date: February 18, 2025 Name: Signature: Date: Name: Signature: Date: Authier Lithium Technical Report Summary – Quebec, Canada 1 TABLE OF CONTENTS Date and signature page ....................................
  https://www.sec.gov/Archives/edgar/data/1728205/000172820525000047/ex962s-k1300authierlithi.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 2 hits, 20-F filed 2025-04-25 [not checked yet]
  > X-ray fluorescence (XRF) and fire assay, with acid digestion and dilution, is used for final induction, coupled with plasma mass spectrometry (ICP-MS) analysis.
  https://www.sec.gov/Archives/edgar/data/1786909/000178690925000021/sbsw-20241231.htm
- AMETEK (Model 5900UHP trace moisture analyzer) (AME) [research]
  > Model 5900UHP trace moisture analyzer; also Spectro ICP-OES
- Baker Hughes (Panametrics) (BKR) [research]
  > HygroTrace trace moisture analyzers
- Danaher (SCIEX mass spectrometry) (DHR) [research]
  > Mass spectrometry (mostly life-science; SCIEX ICP-MS in lower share)
- Hitachi High-Tech (no ticker) [research]
  > ICP-MS and GC instruments (hypothesis)
- Horiba Ltd (6856) [research]
  > Gas and ICP-OES analyzers (Jobin Yvon); relevance to ppb gas certification not confirmed
- Nu Instruments (AMETEK/Spectro) (no ticker) [research]
  > Sector-field/MC-ICP-MS
- Process Insights / Michell (Process Sensing Technologies) (no ticker) [research]
  > Michell Pura hygrometer and QMA401 trace moisture analyzer
- Shimadzu Corporation (7701) [research]
  > ICP-MS, GC, GC-MS
- Thermo Fisher Scientific (TMO) [research]
  > ICP-MS (iCAP RQ/TQ, Element sector-field), GC-MS; also promotes UHP gas analysis for semiconductors
- Tiger Optics (no ticker) [research]
  > HALO cavity ring-down trace moisture analyzers (sub-100 ppt)

Buyers (they say they purchase it): AMARC RESOURCES LTD (AXREF); IAMGOLD CORP (IAG); Osisko Development Corp. (OGG, OGGWZ, OSDVF); Integra Resources Corp. (ITRG); ioneer Ltd (GSCCF, IONR); Aris Mining Corp (ARIS); BUENAVENTURA MINING CO INC (BVN); Chilwa Minerals Ltd (CHWM)

## High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD

Pyrolytic boron nitride crucibles hold molten indium phosphide or gallium arsenide during crystal growth. They are made by depositing boron nitride gas onto a shaped graphite form called a mandrel inside a very hot furnace. The mandrel defines the crucible shape and is separated from the finished shell. Graphite heaters and insulation in the same furnace supply the heat. The graphite is made by pressing fine carbon powder evenly from all sides (isostatic pressing), baking and graphitising it near 3,000 C, then purifying it with hot halogen gas so metal impurities do not contaminate the crystal. A few Japanese, German, French, US and Chinese firms dominate. The difficulty is the long, energy-heavy production cycle and the purification, not the shaping. Evidence is thin: SEC full-text search returned no hits and only one web search was allowed, so most claims are hypothesis.

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [not checked yet]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2024-02-29 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1728205/000172820524000034/pll-20231231.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [not checked yet]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [not checked yet]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Bay Carbon / Americarb / Calcarb (no ticker) [research]
  > Hot zones and felt
- Dongfang Tanso (Dongfang Carbon) (832175) [research]
  > Isostatic graphite
- Entegris (POCO Graphite) (ENTG) [research]
  > Ultra-fine isotropic graphite and coated parts
- Fangda Carbon New Material (600516) [research]
  > Isostatic graphite (secondary line behind electrode and anode materials)
- Ibiden Co., Ltd. (4062) [research]
  > Isotropic graphite (from its ceramics/carbon business)
- Mersen S.A. (MRN) [research]
  > Isostatic graphite and furnace hot-zone parts
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite, purified grades and coated parts
- Schunk Carbon Technology (no ticker) [research]
  > Graphite parts, furnace components
- Tokai Carbon Co., Ltd. (5301) [research]
  > Fine-grain isotropic graphite
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isotropic graphite (IG series), purified grades, SiC/TaC-coated parts

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## 6N-7N red/yellow phosphorus

Indium phosphide (InP) is the chip material for the lasers and modulators inside 400G/800G/1.6T optical transceivers. To make InP crystals, fabs first combine indium metal and phosphorus in a sealed high-pressure furnace to make a polycrystalline InP charge, which is then melted and grown into a single-crystal boule by VGF or LEC. The phosphorus must be extremely pure because impurities carry into the crystal and spoil the laser or detector chips. The raw material is yellow phosphorus made in electric furnaces from phosphate rock, then converted to red phosphorus and repeatedly distilled, sublimed and handled in clean conditions to reach 6N-7N. The market is small (tens of tons), and per a Chinese brokerage report (not verified here) Japanese firms Nippon Chemical Industrial and RASA hold over 80% of it. It is hard because purification and packaging need very clean handling, qualification by each substrate maker takes months, and few suppliers exist. Evidence in this pass is thin: SEC filings only confirm AXT depends on limited phosphorus suppliers, and most maker detail comes from one web search of Chinese-language reports (hypothesis class).

- Caijian Technology (no ticker) [research]
  > 7N red phosphorus, reportedly 30 t mass production
- Hubei Xingfa Chemicals (600141) [research]
  > Yellow phosphorus; reportedly developing 6N/7N red phosphorus
- Nippon Chemical Industrial Co., Ltd. (4092) [research]
  > High-purity red phosphorus (reported global leader, 6N-7N)
- RASA Industries (4022 (UNVERIFIED FROM MEMORY)) [research]
  > High-purity red phosphorus (reported second Japanese source)
- Sichuan Western Minmetals (and other Chinese refiners) (no ticker) [research]
  > Lists 6N red phosphorus on trade site
- Weidun / Guangdong Xiandao (as named in article) (no ticker) [research]
  > 6N/7N red phosphorus lines (reported breakthroughs)

## pBN crucibles and B2O3 encapsulant

Indium phosphide and gallium arsenide crystals, the wafers under laser and photodiode chips in optical transceivers, are grown from a molten mix at very high temperature, and phosphorus and arsenic want to boil away. Two consumables make this possible. A pyrolytic boron nitride crucible is a thin, pure, white ceramic cup made by depositing boron nitride from gas (a boron halide plus ammonia) onto a graphite form at high temperature and low pressure, then peeling the shell off. It holds the melt without contaminating it and does not stick to the crystal. B2O3 (boron oxide) is a clear glass that melts on top of the melt and acts as a lid that keeps the volatile phosphorus or arsenic in, and it is later removed. Crucibles wear out and are replaced after a limited number of runs, so every substrate maker is a repeat buyer. Public evidence shows AXT makes both in-house through Chinese consolidated subsidiaries and sells pBN crucibles in the open market. Other makers (Japanese chemical groups, US and Chinese ceramics firms) are named from patents and listings but I could not verify them. It is hard because deposition runs slowly in specialised furnaces, the walls must be dense and not peel, and purity and shape control come from know-how rather than from capital.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet]
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- CG Material (no ticker) [research]
  > Listed as pBN source in map record; unverified.
- Momentive Technologies (pBN under the former GE Advanced Ceramics line) (no ticker) [research]
  > Hypothesis only: historically supplied pBN ware; current status unverified.
- SA Materials (vendor) (no ticker) [research]
  > Offers pBN crucibles incl. VGF crucibles for GaAs and InP growth for research use; maker versus reseller not established.
- Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products) (4063) [research]
  > Hypothesis only: map record lists it as a pBN source; not verified here.
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > Lists pBN crucibles including MBE crucibles for GaAs production on a directory page.

## Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite

Isostatic graphite is the ultra-fine, uniform carbon block that is machined into wafer carriers for the reactors that grow laser and detector chips for optical links. Two machines do the heavy lifting in making it. A cold isostatic press (CIP) is a giant steel pressure vessel that squeezes a rubber-sealed mould of fine carbon powder and pitch from every direction with liquid at roughly 100-200 MPa, so the block has the same properties in all directions. After baking, the block is heated to about 2,800-3,000 C in a graphitization furnace (Acheson type, where the current heats a packed bed of coke, or LWG type, which heats the stack lengthwise directly), turning amorphous carbon into graphite. Few vendors sell these machines; the large graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Chinese entrants) mostly design their own furnaces and buy or specify presses from a handful of high-pressure vessel builders. It is hard because the vessels are large, certified pressure equipment with long fabrication times, and the furnaces need huge power and months-long firing cycles. In this pass only one web search was allowed and it found nothing on equipment vendors, so the vendor list below is from general knowledge and is unverified.

- SCI Engineered Materials, Inc. (SCIA) 14 hits, 10-Q filed 2026-07-30 [not checked yet]
  > New initiatives are being pursued that utilize our vacuum hot presses, cold isostatic press, and kilns for increased production and development projects, including specialty diffusion bonding processes.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926088472/scia-20260630x10q.htm
- Kobe Steel (Kobelco) (5406) [research]
  > Cold and hot isostatic presses (CIP/HIP) for ceramics, graphite and powder metals
- Nikkiso Co. (6376) [research]
  > Isostatic press systems (CIP/HIP) via its industrial division
- Quintus Technologies (no ticker) [research]
  > Large cold and hot isostatic presses (Sweden; absorbed Avure)

## Precision CNC machining of graphite susceptor geometry

Turns blocks into drawing-specific heaters and shields.

- ZJK Industrial Co., Ltd. (ZJK) 2 hits, 20-F filed 2026-04-29 [not checked yet]
  > In response to surging demand across AI infrastructure, EV, and consumer electronics sectors, we have expanded our production lines and added new equipment, such as high-precision CNC lathes, milling machines, and multi-station cold-forging machines.
  https://www.sec.gov/Archives/edgar/data/1941506/000173112226000625/e7578_20f.htm

Buyers (they say they purchase it): PMGC Holdings Inc. (ELAB)

## Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium

Indium arrives from zinc smelters at roughly 99.99% purity (4N). Optical chips (indium phosphide lasers and detectors) need 99.9999% to 99.99999% (6N-7N), because traces of other metals ruin the crystal. Three machines get it there. An electrorefining cell dissolves crude indium in an electrolyte bath and re-plates it as cleaner metal. A vacuum distillation furnace heats the metal under vacuum so volatile impurities such as cadmium, zinc and lead boil off. A zone refiner drags a narrow molten band slowly along an indium bar many times, which sweeps impurities to one end that is then cut off. These are furnaces, quartz or graphite boats, heaters, vacuum pumps and motion drives, not exotic machines. Refiners mostly build or customise them in-house, so no company or product owns this niche. The hard part is process know-how: clean-room handling, high-purity crucible materials and analysis of 6N-7N material. It is not the binding constraint, since feed supply of 4N indium from zinc by-product is the bottleneck. The SEC full-text search found no filer that sells indium zone refiners, and one web search found no verified dedicated vendor.

- GRAHAM CORP (GHM) 8 hits, 10-K filed 2025-06-09 [not checked yet]
  > Navy programs related to the Columbia Class submarine and Ford Class carrier programs, a $9,100 vacuum distillation system for a refinery in India, and $22,000 related to a strategic investment by one of our larger Defense customers, and the follow-on orders.
  https://www.sec.gov/Archives/edgar/data/716314/000095017025083450/ghm-20250331.htm
- HF Sinclair Corp (DINO) 8 hits, 10-K filed 2026-02-27 [not checked yet]
  > “ Vacuum distillation ” means the process of distilling vapor from liquid crudes, usually by heating, and condensing the vapor below atmospheric pressure turning it back to a liquid in order to purify, fractionate or form the desired products.
  https://www.sec.gov/Archives/edgar/data/1915657/000191565726000016/dino-20251231.htm
- Delek US Holdings, Inc. (DK) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > Vacuum Distillation Unit - A refinery unit that distills heavy crude oils under deep vacuum to allow their separation without coking.
  https://www.sec.gov/Archives/edgar/data/1694426/000162828026012664/dk-20251231.htm
- Marathon Petroleum Corp (MPC) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > 4 Table of Contents Our refineries include crude oil atmospheric and vacuum distillation, fluid catalytic cracking, hydrocracking, catalytic reforming, coking, desulfurization and sulfur recovery units.
  https://www.sec.gov/Archives/edgar/data/1510295/000151029526000009/mpc-20251231.htm
- YPF SOCIEDAD ANONIMA (YPF) 6 hits, 20-F filed 2026-03-26 [not checked yet] [weak match]
  > It is a complex refinery with three distillation units, two vacuum distillation units, two fluid catalytic cracking units, two coking units, a coke naphtha hydrotreater unit, two platforming units, two diesel hydro finishing units, a gasoline hydrotreater, an isomerization unit, a fluid cracking catalyst (“FCC”) naphtha splitter and desulfuration unit, a lubricants complex, and a petrochemical complex that generates methyl tert-butyl ether (“MTBE”), polyisobutylene (“PIB”), linear alkyl benzene (“LAB”), linear alkyl sulfone (“LAS”), tert-amyl methyl ether (“TAME”) and aromatics compounds used...
  https://www.sec.gov/Archives/edgar/data/904851/000119312526126363/d95578d20f.htm
- MEXICAN PETROLEUM (no ticker) 5 hits, 20-F filed 2026-04-30 [not checked yet]
  > • Vacuum distillation .
  https://www.sec.gov/Archives/edgar/data/932782/000093278226000006/ck0000932782-20251231.htm
- Calumet, Inc. /DE (CLMT) 4 hits, 10-K filed 2026-02-27 [not checked yet]
  > The Princeton facility’s processing capabilities consist of atmospheric and vacuum distillation, hydrotreating, asphalt oxidation processing and clay/acid treating.
  https://www.sec.gov/Archives/edgar/data/2013745/000201374526000007/clmt-20251231x10k.htm
- IPERIONX Ltd (IPX) 4 hits, 20-F filed 2026-09-29 [not checked yet]
  > The incumbent titanium supply chain is based on the Kroll process and generally requires chlorination, batch reduction, vacuum distillation, multiple melting and remelting steps, extensive hot working and machining.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm
- Vertex Energy Inc. (VTNR) 4 hits, 10-Q filed 2024-08-08 [not checked yet]
  > • “Re-Refined Base Oil” is the end product of used oil that is first cleansed of its contaminants, such as dirt, water, fuel, and used additives through vacuum distillation.
  https://www.sec.gov/Archives/edgar/data/890447/000162828024035766/vtnr-20240630.htm
- PAR PACIFIC HOLDINGS, INC. (PARR) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > Our refineries consist of various units, including crude oil distillation, vacuum distillation, hydrocracking, catalytic reforming, naphtha hydrotreating, diesel hydrotreating, fluidized catalytic cracking, alkylation, and isomerizing units.
  https://www.sec.gov/Archives/edgar/data/821483/000082148326000005/parr-20251231.htm
- PBF Energy Inc. (PBF) 3 hits, 10-K filed 2026-02-12 [not checked yet] [weak match]
  > Delaware City Refinery Units Nameplate Capacity Crude Distillation Unit 180,000 Vacuum Distillation Unit 105,000 Fluid Catalytic Cracking Unit 82,000 Hydrotreating Units 180,000 Hydrocracking Unit 24,000 Catalytic Reforming Unit 43,000 Benzene / Toluene Extraction Unit 15,000 Butane Isomerization Unit 6,000 Alkylation Unit 12,500 Polymerization Unit 16,000 Fluid Coking Unit 54,500 Paulsboro Refinery Units Nameplate Capacity Crude Distillation Units 155,000 Vacuum Distillation Units 86,000 Fluid Catalytic Cracking Unit Idled Hydrotreating Units 102,000 Catalytic Reforming Unit 29,000 Alkylation...
  https://www.sec.gov/Archives/edgar/data/1534504/000153450426000010/pbf-20251231.htm
- PBF Holding Co LLC (no ticker) 3 hits, 10-K filed 2026-02-23 [not checked yet] [weak match]
  > Delaware City Refinery Units Nameplate Capacity Crude Distillation Unit 180,000 Vacuum Distillation Unit 105,000 Fluid Catalytic Cracking Unit 82,000 Hydrotreating Units 180,000 Hydrocracking Unit 24,000 Catalytic Reforming Unit 43,000 Benzene / Toluene Extraction Unit 15,000 Butane Isomerization Unit 6,000 Alkylation Unit 12,500 Polymerization Unit 16,000 Fluid Coking Unit 54,500 12 Paulsboro Refinery Units Nameplate Capacity Crude Distillation Units 155,000 Vacuum Distillation Units 86,000 Fluid Catalytic Cracking Unit Idled Hydrotreating Units 102,000 Catalytic Reforming Unit 29,000 Alkylat...
  https://www.sec.gov/Archives/edgar/data/1566011/000156601126000003/pbfh-20251231.htm
- Phillips 66 (PSX) 3 hits, 10-K filed 2026-02-20 [not checked yet]
  > Refinery facilities include crude distilling, naphtha reforming, fluid catalytic cracking, alkylation, hydrodesulfurization, aromatics units, a vacuum distillation unit, and a delayed coking unit.
  https://www.sec.gov/Archives/edgar/data/1534701/000153470126000006/psx-20251231.htm
- AirJoule Technologies Corp. (AIRJ, AIRJW) 2 hits, 10-K filed 2026-03-31 [not checked yet]
  > Water Quality AirJoule’s process natively incorporates three purification steps: selective capture through advanced sorbent materials, vacuum distillation and UV filtration.
  https://www.sec.gov/Archives/edgar/data/1855474/000119312526133335/airj-20251231.htm
- Calumet Specialty Products Partners, L.P. (no ticker) 2 hits, 10-K filed 2024-02-29 [not checked yet]
  > The Princeton facility’s processing capabilities consist of atmospheric and vacuum distillation, hydrotreating, asphalt oxidation processing and clay/acid treating.
  https://www.sec.gov/Archives/edgar/data/1340122/000134012224000015/clmt-20231231x10k.htm
- Bhabha Atomic Research Centre (BARC), India (no ticker) [research]
  > Developed zone refining technology and offers it as a technology (state research body). Not shown for indium specifically.
- Chinese made-in-china.com vacuum furnace vendors (for example Runjing Lab) (no ticker) [research]
  > Lab-scale vacuum induction and indium-alloy melting systems listed on a marketplace. Names and ownership unverified.
- Indium Corporation (no ticker) [research]
  > 6N-class indium refiner that is likely to build its own refining lines. Not an equipment seller.

Buyers (they say they purchase it): ADURO CLEAN TECHNOLOGIES INC. (ADUR); Delixy Holdings Ltd (DLXY)

## High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling

When indium metal is purified to 99.9999% (6N) or better, it is melted, distilled or slowly re-frozen in zone refiners. Whatever holds the molten metal can leak in traces of iron, copper, silicon or carbon and spoil the purity, so the vessels (crucibles, 'boats' and tubes) must be made from extremely clean, non-wetting materials. The three used are fused high-purity quartz (glass-like silica, made by melting purified quartz sand in arc furnaces), isostatic graphite (fine-grained carbon pressed in all directions, baked and purified with halogen gases), and pyrolytic boron nitride (pBN, a ceramic grown atom-layer by atom-layer from boron and ammonia gases at very high temperature). The same vessels, in larger formats, are used to synthesise InP polycrystal and grow indium phosphide crystals, which become the lasers and detectors in optical transceivers. Quartz and graphite makers are large, mainly Japanese, European and Chinese companies that mostly serve silicon wafers and solar; pBN is a small niche with few producers (AXT's Chinese subsidiary, Xiamen Innovacera, and others), with some vessels bought as standard items rather than made to order. Indium-purification-specific demand is tiny and not separately tracked. It is hard mainly because of purity and the shared tight supply of the materials underneath. Not independently sized in this pass.

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25 [not checked yet]
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm
- AXT Inc (consolidated Chinese raw-material subsidiaries) (AXTI) [research]
  > pBN crucibles and B2O3, sold for crystal growth, MOCVD/MBE; sold to third parties as well as used in-house
- Heraeus (Heraeus Conamic) (no ticker) [research]
  > High-purity fused-quartz ware (from existing map record)
- Shin-Etsu Chemical (4063) [research]
  > pBN products (per existing map record, unverified here); also quartz and silicon materials
- Tokai Carbon (5301) [research]
  > Isostatic graphite (existing map record)
- Toyo Tanso (5310) [research]
  > Isostatic graphite for boats and crucibles (from existing map record)
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > PBN VGF, LEC and MBE crucibles (supplier listing); fit for indium melts is a plausible inference

Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification

Red phosphorus and arsenic used for indium phosphide and gallium arsenide lasers must be 99.9999 to 99.99999 percent pure. They are refined by heating the raw element in sealed, evacuated quartz tubes so it turns to vapour and re-condenses (sublimation), by fractional distillation under vacuum, or by slowly sweeping a molten zone along a bar so impurities collect at one end (zone refining). The containers must be quartz or pyrolytic boron nitride (pBN, a ceramic grown by chemical vapour deposition) because metals and ordinary glass would contaminate the product. The furnaces are mostly custom-built in-house or by small furnace shops, and no dominant public equipment vendor was found. The scarce parts are high-purity quartz tubing and pBN crucibles; AXT's SEC filings call quartz tubing a limited-supplier input. It is hard because each pass is slow and low-yield, and quartz can itself shed silicon into the arsenic. Public evidence on who sells this equipment is thin.

- Bon Natural Life Ltd (BON) 12 hits, 20-F filed 2026-01-23 [not checked yet] [weak match]
  > false FY 0001816815 0001816815 2024-10-01 2025-09-30 0001816815 dei:BusinessContactMember 2024-10-01 2025-09-30 0001816815 us-gaap:CommonClassAMember 2025-09-30 0001816815 us-gaap:CommonClassBMember 2025-09-30 0001816815 2025-09-30 0001816815 2024-09-30 0001816815 us-gaap:CommonClassAMember 2024-09-30 0001816815 us-gaap:CommonClassBMember 2024-09-30 0001816815 2023-10-01 2024-09-30 0001816815 2022-10-01 2023-09-30 0001816815 us-gaap:CommonStockMember us-gaap:CommonClassAMember 2022-09-30 0001816815 us-gaap:CommonStockMember us-gaap:CommonClassBMember 2022-09-30 0001816815 us-gaap:AdditionalPai...
  https://www.sec.gov/Archives/edgar/data/1816815/000149315226003270/form20-f.htm
- ASTROTECH Corp (ASTC) 6 hits, 10-K filed 2026-09-25 [not checked yet]
  > Extraction and distillation equipment is used to remove the cannabinoids from the raw plant matter to create an oil that is used in many manufactured products.
  https://www.sec.gov/Archives/edgar/data/1001907/000143774926031175/astc20260630_10k.htm
- Planet 13 Holdings Inc. (PLNH) 6 hits, 10-K filed 2026-03-25 [not checked yet]
  > In operation since October 2019, this facility incorporates butane hash oil (BHO) extraction, distillation equipment and microwave assisted extraction equipment as well as a state-of-the-art bottling and infused beverage line and an edibles line able to produce infused chocolates, infused gummies and other edible products.
  https://www.sec.gov/Archives/edgar/data/1813452/000143774926009785/plnh20251231_10k.htm
- LAKE AREA CORN PROCESSORS LLC (no ticker) 4 hits, 10-Q filed 2024-08-13 [not checked yet]
  > The Company has also committed to a contract for the replacement of distillation equipment.
  https://www.sec.gov/Archives/edgar/data/1156174/000115617424000034/lacp-20240630.htm
- Park Ha Biological Technology Co., Ltd. (BYAH) 4 hits, 20-F/A filed 2026-05-15 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, D.C. 20549 FORM 20-F/A (Amendment No. 2) (Mark One) ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(B) OR 12(G) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended October 31 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(D) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell company report For the trans...
  https://www.sec.gov/Archives/edgar/data/1986247/000121390026057152/ea0290543-20fa2_parkhabio.htm
- Heraeus (no ticker) [research]
  > Fused quartz tubes and ware, plausible supplier; unconfirmed here.
- Momentive Technologies (no ticker) [research]
  > Fused quartz and pBN ware, plausible; unconfirmed.

Buyers (they say they purchase it): One World Products, Inc. (OWPC)

## High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD

This is the graphite inside a high-temperature vacuum furnace that deposits pyrolytic boron nitride (pBN), the ceramic used for crucibles that grow indium phosphide and gallium arsenide laser wafers. Graphite is used because it stays strong and conducts electricity at 1,800-2,000 C, so a graphite heater glows like a giant toaster element, graphite or carbon-felt insulation keeps the heat in, and shaped graphite mandrels are the forms on which boron nitride is grown and then peeled off. It is made by grinding coke to fine powder, mixing it with pitch, pressing it evenly from all sides in a cold isostatic press, baking and graphitizing it at about 2,800 C for weeks, then purifying it with hot halogen gas and machining it. The few firms that do this well are Japanese, European and US specialists (Toyo Tanso, Tokai Carbon, Ibiden, SGL, Mersen, Entegris/POCO), plus a growing set of Chinese producers. It is hard because fine grain and low ash are needed so the part does not contaminate the pBN, and pressing, graphitizing and purifying are slow, capital-heavy steps. This pass found no shortage evidence specific to this use, and only one web search was available, so most claims are hypothesis.

- Bay Carbon / Americarb / Calcarb (no ticker) [research]
  > Graphite hot zones and felt insulation (from engine records)
- Chengdu Carbon (no ticker) [research]
  > Isostatic graphite capacity reported expanding; listing not verified
- Dongfang Tanso (Dongfang Carbon) (832175) [research]
  > Isostatic and specialty graphite products
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > Ultra-fine-grain isostatic graphite and coated parts (POCO)
- Fangda Carbon New Material Co. (600516) [research]
  > Graphite electrodes and specialty graphite; isostatic development
- Ibiden Co., Ltd. (4062) [research]
  > Isostatic graphite and processed graphite parts
- Mersen S.A. (MRN) [research]
  > Isostatic graphite, hot zones and felt insulation; Columbia, Tennessee plant
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite and furnace insulation components
- Tokai Carbon Co., Ltd. (5301) [research]
  > Isostatic fine-grain graphite and SiC-coated graphite
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isostatic graphite and purified, coated graphite parts for semiconductor and furnace hot zones

## Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers

A pBN crucible is a thin, very pure ceramic cup that holds molten indium phosphide or gallium arsenide while the crystal grows; those crystals become the laser and photodiode chips in optical transceivers. The cup is made by feeding boron and ammonia gases into a very hot vacuum furnace, where boron nitride settles on a graphite form and is later peeled off. The furnace is a custom machine: a sealed water-cooled steel chamber, graphite heaters and insulation, vacuum pumps, gas controls and a scrubber for corrosive exhaust. The number of furnaces a pBN maker owns sets how many crucibles it can make. Crucible makers such as Shin-Etsu MicroSi and AXT's Chinese subsidiary probably build or adapt furnaces in-house (hypothesis). Merchant vacuum-furnace and CVD/CVI builders are few and mostly private or divisions of larger groups. No primary source names a builder of pBN furnaces, so this node is unresolved.

- Kornit Digital Ltd. (KRNT) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > Our turnkey suppliers (Flex and Sanmina- SCI Israel Medical Systems Ltd.), which assemble the control system on our behalf, purchase those control system parts from Yaskawa and Beckhoff.
  https://www.sec.gov/Archives/edgar/data/1625791/000121390026034707/ea0282980-20f_kornit.htm
- NOVA LTD. (NVMI) 2 hits, 20-F filed 2025-02-20 [not checked yet]
  > We rely and expect to continue to rely on subcontractors and turnkey suppliers to fabricate components, build subassemblies and perform other non-core activities in a cost-effective manner.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891325000572/zk2532701.htm
- ALD Vacuum Technologies (AMG Critical Materials) (no ticker) [research]
  > Custom vacuum furnaces; pBN use unverified
- AVS, Incorporated (no ticker) [research]
  > CVD/CVI/MI furnaces including boron nitride deposition, per its product listing
- Acme furnace (marketplace listing) (no ticker) [research]
  > Boron nitride deposition furnace listing
- CVD Equipment Corporation (CVV) [research]
  > CVD, CVI and PVT systems (custom). Filing states CVI systems for CMC jet-engine parts. No pBN mention found.
- Centorr Vacuum Industries (AMETEK) (no ticker) [research]
  > High-temperature graphite vacuum furnaces; pBN use unverified
- PVA TePla AG (TPE) [research]
  > Vacuum and crystal-growth furnaces (VGF, InP synthesis); pBN CVD furnaces unverified
- SECO/WARWICK S.A. (SWG) [research]
  > Vacuum furnaces; CVD not verified

## Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal

Refiners bring indium to about 99.99 to 99.999 percent pure (4N-5N) with chemical and electrical steps. Optical chips need 99.9999 to 99.99999 percent (6N-7N), because a few parts per million of impurity spoil the electrical behaviour of indium phosphide crystals. Three machine types close the gap. Vacuum distillation heats the metal in a high vacuum so that more volatile impurities (zinc, cadmium, lead) boil off first. Zone refiners drag a narrow molten band slowly along a long ingot in a quartz or graphite boat, which sweeps impurities to one end that is then cut off. Electro-refining dissolves the metal and plates it out again in a clean cell. There is no standard off-the-shelf indium purifier. Indium refiners such as Dowa, Indium Corporation and the Chinese and Korean smelters mostly design and run these units themselves in custom quartz and graphite hardware, so the know-how is the process recipe more than the box. The boxes are built case by case by vacuum-furnace and crystal-growth equipment houses. It is hard because the tool must not add impurities of its own: quartz softens under vacuum, silicon leaches into the product (a Dowa patent says this stopped sustained 6N output), and runs take days. No dedicated merchant maker was identified within the search budget.

- RADIUS RECYCLING, INC. (RDUS) 2 hits, 10-K filed 2024-10-24 [not checked yet]
  > Our steel mill melt shop includes an EAF, a ladle refining furnace with enhanced steel chemistry refining capabilities, and a five-strand continuous billet caster, permitting the mill to produce special alloy grades of steel not currently produced by other mills on the West Coast of the U.S.
  https://www.sec.gov/Archives/edgar/data/912603/000095017024117007/rdus-20240831.htm
- Indium Corporation (no ticker) [research]
  > Own high-purity indium 6N, 6N5 and 7N; process equipment in-house, not sold
- PVA TePla AG (TPE) [research]
  > Crystal-growing and high-temperature vacuum furnaces; zone-melting units for silicon; indium use not confirmed
- Runjing Lab (Made-in-China supplier) (no ticker) [research]
  > Indium alloy vacuum melting system with cold crucible, described as melting and distillation
- ULVAC, Inc. (6728) [research]
  > General vacuum furnaces and vacuum melting/distillation systems; not confirmed for indium purification

## High-pressure vessels, forgings and refractory or quartz liners for synthesis

Indium phosphide (InP) charge is made by heating indium with phosphorus vapour. Phosphorus vapour builds up pressure of tens of bar at reaction temperature, so the reaction runs inside a pressure vessel, the part of the furnace that holds the pressure and the heat. The shell is a forged or welded steel body built to a pressure-equipment code such as ASME or the European PED. Inside it sit liners of quartz or other heat-resistant ceramic and crucibles (often pyrolytic boron nitride) that touch the melt without contaminating it. Shells are made by general heavy-forging and pressure-vessel fabricators. The furnace maker (PVA TePla of Germany is the only one on the map) designs the vessel, and the contamination-critical internals come from specialist ceramics and quartz firms. The shell is not rare as a category, because many firms make pressure vessels. The difficulty is the combination of certification, phosphorus compatibility and ultra-pure internals. Evidence for this part is thin: SEC searches returned almost no direct hits and only one web search was available, so most of this record is hypothesis.

- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31 [not checked yet]
  > We have developed a range of technologies that are particularly suited for use in hydrogen storage and transportation, where we have seen demand for large, high-pressure vessels used in the build out of hydrogen refueling stations for heavy-duty vehicles and buses in various parts of the world.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- Heraeus Conamic / Covantics (no ticker) [research]
  > Fused quartz and silica liners/ampoules (hypothesis)
- PVA TePla AG (TPE) [research]
  > InP crystal growth (Kronos VGF, up to 40 bar special version) and synthesis furnaces including their pressure chambers; integrator, not a forging maker

Buyers (they say they purchase it): ioneer Ltd (GSCCF, IONR); CSI Compressco LP (no ticker)

## PBN crucibles and high-purity graphite hot-zone parts

Growing an indium phosphide or gallium arsenide crystal means melting the raw elements in a sealed furnace at very high temperature and pressure, then slowly cooling them into a single crystal. Anything that touches the melt can leak impurities into it, so the container and the furnace interior must be extremely clean and must not react with phosphorus, arsenic or gallium. Pyrolytic boron nitride (pBN) is a ceramic grown atom-layer by atom-layer from boron and ammonia gases on a graphite form at high temperature, then peeled off as a seamless cup; it is chemically inert, very pure and does not wet the melt. The heaters, insulation and supports around it are made of high-purity graphite: carbon powder pressed evenly in all directions (isostatic pressing), baked, graphitised near 2,800 C, then cleaned with hot halogen gas to remove metals, and finally machined. The graphite market is dominated by a handful of Japanese, European and Chinese makers (Toyo Tanso, Tokai Carbon, Ibiden, Mersen, SGL, Entegris/POCO, Fangda) because large presses and long graphitisation cycles take many months. pBN is a small niche with few producers (Momentive, Japanese chemical groups, and AXT's Chinese subsidiary), and the deposition furnaces and know-how are closely held, which makes it hard to enter quickly. Note: only AXT's SEC-filed statement was read as primary evidence in this pass; other maker and capacity facts are from general knowledge and flagged hypothesis.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [not checked yet]
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Entegris (POCO Graphite) (ENTG) [research]
  > Isostatic graphite, machined/purified parts, SiC-coated graphite for semiconductor
- Fangda Carbon New Material (600516) [research]
  > Isostatic graphite and specialty graphite (hypothesis)
- Hankook Carbon (017960) [research]
  > Graphite and SiC-coated semiconductor parts, carbon felt (hypothesis)
- Ibiden Co., Ltd. (4062) [research]
  > Isostatic graphite and SiC-coated graphite
- Kennametal (Henze Boron Nitride Products) (KMT) [research]
  > Boron nitride (mainly hot-pressed hBN, possibly pBN); ownership of Henze unverified
- Mersen S.A. (MRN) [research]
  > Isostatic graphite, graphite hot zones, carbon felt insulation, SiC-coated graphite
- Momentive Technologies (Boralloy PBN) (no ticker) [research]
  > Boralloy pBN crucibles and shapes; leading Western pBN maker
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite, SiC-coated graphite, graphite felt
- Schunk Carbon Technology / Bay Carbon / Americarb / Calcarb / ZYP Coatings / Stanford Advanced Materials (no ticker) [research]
  > Graphite parts, felt insulation, pBN coatings/parts (private makers, recollection)
- Shin-Etsu Chemical (4063) [research]
  > pBN (pyrolytic boron nitride) ware and crucibles (hypothesis from memory)
- Sumitomo Electric Industries (5802) [research]
  > pBN crucibles used for its own and sold InP/GaAs growth (hypothesis)
- Tokai Carbon Co., Ltd. (5301) [research]
  > Fine/isostatic graphite and SiC-coated parts for semiconductor; also electrodes
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isotropic (isostatic) graphite, purified and SiC-coated parts, hot-zone and crucible parts; leading world producer

## Fine calcined coke filler and coal-tar/petroleum pitch binder

Isostatic graphite, the material behind the wafer-holding susceptors in machines that grow laser and photodiode chips, starts from two black carbon ingredients. The filler is coke, a solid carbon residue left when refinery heavy oil or coal tar is cooked; it is heated (calcined) at roughly 1,200-1,400 C to drive out gases, then milled to a fine flour. The binder is pitch, a tar residue that glues the flour together. The mix is pressed evenly from all sides, baked and heated to about 3,000 C to become graphite. The coke's crystal structure and purity set how uniform and clean the graphite is, and a poor feedstock cannot be fixed later. Premium grades come from a few refiners and tar processors, and the graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden) often make or tightly specify their own. It is a tiny slice of much larger coke and pitch markets (aluminum anodes, steel electrodes, battery anodes), so supply follows those markets. Primary evidence is thin: SEC filings confirm needle coke and pitch market structure but nothing about isotropic-grade fine coke.

- Koppers Holdings Inc. (KOP) 24 hits, also in our research, 10-Q filed 2026-11-06 [not checked yet]
  > operated a coal tar pitch terminal near the site.
  https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 21 hits, also in our research, 10-Q filed 2026-10-23 [not checked yet] [weak match]
  > gti-20260930 0000931148 12/31 2026 Q3 FALSE 1 1 xbrli:shares iso4217:USD iso4217:USD xbrli:shares gti:majorProductCategory xbrli:pure gti:segment gti:issue 0000931148 2026-01-01 2026-09-30 0000931148 2026-10-16 0000931148 2026-09-30 0000931148 2025-12-31 0000931148 2026-07-01 2026-09-30 0000931148 2025-07-01 2025-09-30 0000931148 2025-01-01 2025-09-30 0000931148 2024-12-31 0000931148 2025-09-30 0000931148 us-gaap:CommonStockMember 2025-12-31 0000931148 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0000931148 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-12-31 0000931148 us-gaap:Ret...
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm
- Alcoa Corp (AA) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > Certain raw materials, such as caustic soda and calcined petroleum coke, may be subject to significant price volatility which could impact our financial results.
  https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm
- Chemours Co (CC) 6 hits, 10-K filed 2026-02-24 [not checked yet]
  > 8 The Chemours Company Raw Materials The primary raw materials used in the manufacture of TiO 2 pigment are titanium-bearing ores, chlorine, calcined petroleum coke, and energy.
  https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm
- NOVONIX Ltd (NVNXF, NVX) 6 hits, 20-F filed 2026-02-26 [not checked yet]
  > For example, we may source specialty petroleum needle coke, a key precursor to the synthetic graphite anode material we produce, from Phillips 66 or a select few other suppliers.
  https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm
- E-Power Inc. (EPOW) 3 hits, 20-F filed 2026-05-15 [not checked yet]
  > The cost, availability, and quality of the principle raw materials, such as asphalt coke, petroleum coke, needle coke, and American petroleum coke, are essential to Sunrise Guizhou’s operations.
  https://www.sec.gov/Archives/edgar/data/1780731/000121390026056928/ea0288834-20f_epower.htm
- PETROBRAS - PETROLEO BRASILEIRO SA (PBR, PBR-A) 3 hits, 20-F filed 2026-04-09 [not checked yet]
  > Calcined petroleum coke Brazil 0.55 50.00% Universal Empreendimentos e Participações Ltda (50.00%) (1) Capacities obtained at Investor Toolkit in Braskem´s Investor Relations site.
  https://www.sec.gov/Archives/edgar/data/1119639/000129281426002168/pbrform20f_2025.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [not checked yet]
  > Graphite is sourced from two primary production routes, natural flake graphite, which is extracted and processed, and synthetic graphite, which is primarily produced through graphitizing needle coke, a by-product of the petroleum industry, at high temperatures.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- Baosteel Chemical / Shanxi and Shandong Chinese coke and pitch makers (no ticker) [research]
  > Coal tar pitch, pitch coke (many Chinese producers, tickers not verified)
- China Steel Chemical Corp (1723) [research]
  > Coal tar pitch and carbon materials (Taiwan)
- ENEOS Holdings (5020) [research]
  > Petroleum needle/specialty coke
- Epsilon Carbon (Epsilon Advanced Materials) (no ticker) [research]
  > Calcined petroleum coke and carbon materials (India)
- Himadri Speciality Chemical (HSCL) [research]
  > Coal tar pitch and carbon black feedstock (India)
- JFE Chemical (JFE Holdings) (no ticker) [research]
  > Coal tar pitch and coke (Japan)
- Mitsubishi Chemical Group (4188) [research]
  > Coal tar derivatives, needle coke and pitch (Japan)
- Nippon Steel Chemical & Material (Nippon Steel) (no ticker) [research]
  > Coal tar pitch and needle coke (Japan)
- POSCO Future M (003670) [research]
  > Needle coke and pitch (Pohang)
- Phillips 66 (PSX) [research]
  > Petroleum needle coke and specialty cokes
- Rain Carbon Inc. (Rain Industries) (RAIN) [research]
  > Calcined petroleum coke, coal tar pitch (Rutgers), specialty pitches

Buyers (they say they purchase it): CENTURY ALUMINUM CO (CENX); WESTWATER RESOURCES, INC. (WWR)

## Halogen purification and graphitization furnaces

Graphite blocks used as MOCVD susceptors (the wafer carriers that grow the laser and LED chips inside optical transceivers) start as baked carbon that still holds metal ash. Two furnace steps finish them. Graphitization heats the carbon to roughly 2,500-3,000 C so its structure becomes ordered graphite. Purification then heats it in a stream of halogen gas (chlorine or fluorine compounds), which turns metal impurities into vapors that are carried away, bringing ash down to the low parts-per-million. The furnaces are very large, run for days per cycle and need special insulation, power supplies and gas scrubbers. The big graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden) design or heavily customize their own furnaces, so there is no clean merchant market with identifiable listed suppliers. Difficulty lies in temperature uniformity, halogen corrosion and long cycle times, which make furnace hours the throttle on semiconductor-grade graphite output. I found no primary evidence of a shortage of the furnaces themselves.

- NOVONIX Ltd (NVNXF, NVX) 6 hits, 20-F filed 2026-02-26 [not checked yet]
  > Four graphitization furnaces are now fully installed at Riverside, and furnace calibration and raw material testing are ongoing as part of the transition to large-scale production.
  https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm
- E-Power Inc. (EPOW) 1 hits, 20-F filed 2026-05-15 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 20-F ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(b) OR (g) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended December 31 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell company report: For the transition period from _________ to...
  https://www.sec.gov/Archives/edgar/data/1780731/000121390026056928/ea0288834-20f_epower.htm
- Centorr Vacuum Industries (no ticker) [research]
  > High-temperature vacuum/graphite furnaces (not confirmed at purification scale)
- Chinese furnace builders (Jiangsu, Hunan, Henan; e.g. Advanced Corporation for Materials & Equipments) (no ticker) [research]
  > Acheson, LWG, vacuum graphitization furnaces, largely for battery anode and electrode graphite
- IHI Machinery and Furnace (no ticker) [research]
  > Horizontal graphitization furnaces per market report producer list
- Linn High Therm GmbH (no ticker) [research]
  > High-temperature furnaces; listed in market report for graphitization furnaces
- SECO/WARWICK (SWG) [research]
  > Vacuum furnaces; listed on directindustry as graphitization furnace

## Large cold isostatic presses (CIP)

A cold isostatic press (CIP) is a thick-walled steel pressure vessel filled with liquid. Fine coke powder mixed with pitch binder is sealed in a rubber mould and lowered in. The liquid is pressurised to roughly 100-200 MPa, squeezing the powder equally from all directions at room temperature. The block has the same properties in every direction, which is why isostatic graphite suits MOCVD susceptors and furnace parts for growing compound-semiconductor wafers. Block size is limited by the vessel bore, so large blocks need very large vessels of heavy forged, often wire-wound, steel with certified closures and high-pressure pumps. Only a handful of firms build vessels around 2 m in diameter. Quintus (Sweden, which absorbed Avure) is the one clearly documented leader. Kobe Steel is a likely second but is not verified here. The difficulty is forging and certifying the vessel and building pumps and closures that survive many pressure cycles.

- Pyxis Oncology, Inc. (PYXS) 6 hits, 10-K filed 2026-03-23 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1782223/000119312526118532/pyxs-20251231.htm
- Chinasun (Chinese CIP maker) (no ticker) [research]
  > Medium-sized CIP and HIP equipment, not shown at large-block scale
- Kobe Steel (Kobelco Machinery, isostatic pressing) (5406) [research]
  > Isostatic presses; large CIP capability not verified in this pass
- Quintus Technologies (incl. Avure lineage) (no ticker) [research]
  > Large CIP systems with work zones up to about 2.5 x 4.5 m; supplied a 2.4 x 4.5 m press to Henan Lingchuang

## High-purity graphite hot-zone parts and carbon felt insulation for furnaces

A hot zone is the heated core of a high-temperature vacuum furnace. It is built from graphite heating elements, shields and supports, wrapped in carbon felt (soft or rigid board) that keeps the heat in. In the furnaces behind this chain (CVD SiC coating of graphite susceptors, graphite purification and graphitization, crystal growth) it must survive 1,100 to 3,000 C without shedding impurities. The graphite is made by pressing fine coke and pitch powder in a cold isostatic press, baking, pitch-impregnating, graphitizing near 3,000 C and purifying with halogen gas, then machining. Felt is made by carbonizing rayon or PAN fibre mats, or bonding them into rigid boards. A few Japanese, German, French and US makers dominate, with growing Chinese ones. It is hard because large isostatic presses and purification furnaces are scarce and each grade needs long customer qualification. Parts are consumables replaced regularly, so demand follows furnace activity. SEC full-text search returned zero hits for every phrasing and only one web search was available, so this record rests mostly on the map and on knowledge (hypothesis).

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [not checked yet]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2024-02-29 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1728205/000172820524000034/pll-20231231.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [not checked yet]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [not checked yet]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > POCO fine-grain graphite and parts
- Fangda Carbon New Material (600516) [research]
  > Isostatic graphite (per map)
- Mersen S.A. (MRN) [research]
  > Isostatic and extruded graphite, insulation felt
- SGL Carbon SE (SGL) [research]
  > Isostatic graphite, rigid and soft felt, hot-zone parts
- Schunk Carbon Technology / Schunk Xycarb (no ticker) [research]
  > Graphite parts and felt (per map)
- Tokai Carbon Co., Ltd. (5301) [research]
  > Isostatic graphite for semiconductor use
- Toyo Tanso Co., Ltd. (5310) [research]
  > Isostatic graphite, machined hot-zone parts, carbon felt

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## Vacuum pumps, halogen gas handling and scrubbers

A CVD silicon-carbide coating furnace and a graphite purification furnace run under vacuum and use corrosive gases: methyltrichlorosilane (which deposits silicon carbide and releases hydrogen chloride) and chlorine or freon-type gases that strip metal impurities out of graphite. Vacuum pumps hold the furnace at low pressure and pull the used gas out. The exhaust is acidic and toxic and carries sticky solid by-products. Scrubbers (abatement units) burn or react it and wash it with water or alkali before release, and chlorine-resistant piping and valves connect everything. The pumps are oil-free screw or claw machines with heated bodies and nitrogen purge so that by-product powder does not seize them. Their rotors and housings are precision castings machined to tight clearances and coated against corrosion. The same pumps and abatement units serve chip fabs and MOCVD reactors, and that market is led by Edwards (Atlas Copco) and Ebara, with Kashiyama, Busch/Pfeiffer, ULVAC, GST and CSK also present. Hard parts are corrosion resistance, powder handling, safety certification and field service. For a coating furnace this is a catalogue item, so it is a minor constraint. It matters mainly because it competes with fab demand for the same pump and abatement capacity. Maker list, shares and capacities are mostly my own knowledge (hypothesis), checked against SEC filings and one web search.

- AGILENT TECHNOLOGIES, INC. (A) 12 hits, 10-Q filed 2026-09-01 [not checked yet]
  > Non-instrumentation revenue includes sales from contract and per incident services, companion diagnostics, contract development and manufacturing, spare parts, consumables, reagents, vacuum pumps, subscriptions, software licenses and associated services.
  https://www.sec.gov/Archives/edgar/data/1090872/000109087226000064/a-20260731.htm
- Ingersoll Rand Inc. (IR) 10 hits, 10-K filed 2026-02-17 [not checked yet] [weak match]
  > Our vacuum pumps and compressors are used in many power generation, mining, oil and gas refining and processing, chemical processing and general industrial applications including flare gas and vapor recovery, geothermal gas removal, vacuum deaeration, water extraction in mining and paper, and chlorine compression in petrochemical operations. Our engineered loading systems and fluid transfer equipment ensure the safe handling and transfer of crude oil, liquefied natural gas, compressed natural gas, chemicals, and bulk materials. Our power tools and lifting equipment portfolio includes electric...
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- IDEX CORP /DE/ (IEX) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > Performance Pneumatic Technologies is comprised of the following businesses: • Gast is a leading manufacturer of air-moving products, with a core technology around fractional horsepower (under 1 hp) air compressors, vacuum pumps and air motors.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- UTAH MEDICAL PRODUCTS INC (UTMD) 6 hits, 10-K filed 2026-03-27 [not checked yet]
  > UTMD’s VAD Systems include CMI™ soft silicone bell-shaped birthing cups and reusable hand-held vacuum pumps which are the safest products available for use in vacuum-assisted operative deliveries.
  https://www.sec.gov/Archives/edgar/data/706698/000109690626000395/utmd-20251231_10k.htm
- SMITH A O CORP (AOS) 4 hits, 10-K filed 2026-02-10 [not checked yet]
  > Selby (57) Senior Vice President - Human Resources and Public Affairs 2024 to Present Chief Operating Officer - Board & Brush Creative Studio (painting workshops) 2015 to 2024 Chief Human Resource Officer - Gardner Denver (manufacturer of compressors, blowers and vacuum pumps) 2014 to 2015 Vice President of International Human Resources - Regal Beloit (manufacturer of electric motors) 2011 to 2014 Vice President of Global Human Resources - A.
  https://www.sec.gov/Archives/edgar/data/91142/000009114226000008/aos-20251231.htm
- Glass House Brands Inc. (GLAS) 3 hits, 40-F filed 2026-03-24 [not checked yet]
  > • Post-processing/refinement lab : This room houses solvent reclamation equipment, hazardous/flammable material storage, vacuum ovens, vacuum pumps, small benchtop chillers, water heaters, heating mantels, distillation apparati, etc.
  https://www.sec.gov/Archives/edgar/data/1848731/000184873126000015/glas-20251231xex993.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2025-03-05 [not checked yet]
  > Our factory also investigated HTPCW compatibility with pre-vacuum suppliers, leading to HTPCW compatibility of pre- vacuum pumps for all major suppliers.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 1 hits, 20-F filed 2026-04-24 [not checked yet] [weak match]
  > EX-96.2 9 ssw_marikanaxoperationsx.htm EX-96.2 ssw_marikanaxoperationsx Exhibit 96.2 TECHNICAL REPORT SUMMARY ON THE MARIKANA OPERATION Situated near Brits, North West, South Africa 31 December 2025 Prepared by: Qualified Persons from Sibanye-Stillwater, PGM Operations i Important Notices Mineral Resources and Mineral Reserves are declared as attributable to Sibanye-Stillwater Ltd (registrant). For transparency and because it is not possible to accurately separate the non- attributable interests in these models, the Life-of-Mine plan and associated financial analyses are provided for the full...
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/ssw_marikanaxoperationsx.htm
- Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) (ATCO-A) [research]
  > Dry pumps, boosters and abatement for semiconductor and CVD service
- Beijing Zhongke Keyi (no ticker) [research]
  > Vacuum instruments and pumps; listing unconfirmed
- Busch Group (incl. Pfeiffer Vacuum Technology) (no ticker) [research]
  > Dry and claw pumps; Busch Vacuum Solutions; Pfeiffer pumps
- Ebara Corporation (6361) [research]
  > Dry pumps and dry abatement systems
- GST (Global Standard Technology) (083450) [research]
  > Semiconductor exhaust scrubbers (abatement)
- Kashiyama Industries (no ticker) [research]
  > Dry pumps for semiconductor
- ULVAC Inc (6728) [research]
  > Dry and rotary vacuum pumps, vacuum systems (my knowledge)

Buyers (they say they purchase it): 908 Devices Inc. (MASS)

## ITO target manufacturing and display sputtering fabs (source of scrap)

ITO (indium tin oxide) is a clear, electrically conductive ceramic. Display makers deposit it as a thin film by sputtering, which means bombarding a solid ceramic plate (the target) with ions in a vacuum chamber. Only part of each target is used before it is swapped out, and target makers also lose material when machining the ceramic. The leftovers are the scrap and are rich in indium. Recyclers dissolve it in acid or electrolyse it to recover 4N (99.99%) indium, which can be refined further to feed indium phosphide for lasers in optical transceivers. This node is the upstream source of that scrap: the target makers and the LCD/OLED fabs. Its volume follows display production, concentrated in China, Korea, Japan and Taiwan, not optical demand. Scrap is usually owned by the target maker or fab and returns to a refiner under toll or buy-back contracts, so outsiders find it hard to buy. I found no tonnage figure or filing for this stream.

- MATERION Corp (MTRN) 3 hits, 10-K filed 2026-02-12 [not checked yet]
  > On October 20, 2024, the Company entered into an agreement to sell the assets of the large area target manufacturing operations at the Company’s Albuquerque facility (“Target assets”) as a part of its portfolio management strategy.
  https://www.sec.gov/Archives/edgar/data/1104657/000110465726000011/mtrn-20251231.htm
- SkyWater Technology, Inc (SKYT) 3 hits, 10-K filed 2026-03-11 [not checked yet]
  > We target manufacturing wafers in an amount matching each customer’s specific purchase order.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm
- IGM Biosciences, Inc. (IGMS) 2 hits, 10-K filed 2025-03-06 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1496323/000095017025034597/igms-20241231.htm
- Kymera Therapeutics, Inc. (KYMR) 2 hits, 10-K filed 2025-02-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1815442/000095017025028355/kymr-20241231.htm
- BioNTech SE (BNTX) 1 hits, 20-F filed 2026-03-10 [not checked yet]
  > Another GMP facility in Mainz for mRNA-based products was completed in 2025, with a target manufacturing license date of 2027.
  https://www.sec.gov/Archives/edgar/data/1776985/000177698526000017/bntx-20251231.htm
- IonQ, Inc. (IONQ) 1 hits, 10-Q filed 2026-08-10 [not checked yet]
  > We target manufacturing wafers to match each customer’s purchase order, but on occasion may produce wafers in excess of actual orders based on forecasted demand or anticipated capacity constraints.
  https://www.sec.gov/Archives/edgar/data/1824920/000119312526341001/ionq-20260630.htm
- Asia Material (Rongbai/Asia Materials) (300706) [research]
  > ITO targets per map record; not verified.
- Corning (Samsung Corning Advanced Glass JV) (GLW) [research]
  > ITO targets via the Samsung Corning Advanced Glass line named in the map record. Parent link is from my knowledge.
- JX Advanced Metals (5016) [research]
  > ITO sputtering targets (JX Nippon Mining & Metals listed in market-report maker list).
- Longhua Technology Group (300263) [research]
  > ITO targets per map record; not verified.
- Mitsui Mining & Smelting (5706) [research]
  > ITO targets; named as scrap recycler/maker in the existing map record.
- Oulai New Materials (688530) [research]
  > ITO targets per map record; not verified.
- SCI Engineered Materials, Inc. (SCIA) [research]
  > ITO sputtering targets (99% density, rotatable up to 3 m). Generates ITO offcuts and scrap, small scale.
- Tosoh Corp (Tosoh SMD) (4042) [research]
  > ITO sputtering targets.
- Umicore (UMI) [research]
  > ITO sputtering targets (Thin Film Products, Balzers).

Buyers (they say they purchase it): NORTHWEST BIOTHERAPEUTICS INC (NWBO); Coherus BioSciences, Inc. (CHRS)

## Electrolysis and acid-leach refining lines for indium reclaim

When a display maker coats glass with indium tin oxide (ITO), much of the sputtering target is not used, and leftover pieces, grinding sludge and chamber deposits go to recyclers. Recyclers dissolve this scrap in acid, separate indium from tin and other metals, then use electrolysis (an electric current plates pure indium out of solution) to get roughly 99.99% (4N) indium, which is refined further for indium phosphide, the material in the laser chips of optical transceivers. The equipment is standard wet-chemical metal processing and is not itself scarce. It comes from general metals-plant engineering firms or is built in-house by the recyclers. The hard parts are process know-how (selective impurity and tin removal, yield), acid and effluent permits, and access to scrap. No dedicated indium-line equipment maker was identified in filings or search, so who dominates is unknown. This is a low-constraint node.

- FUELCELL ENERGY INC (FCEL, FCELB) 9 hits, 10-K filed 2025-12-18 [not checked yet]
  > ● Our development timeline for bringing our solid oxide electrolysis technology to market has shifted as a result of delays in adoption of clean energy technologies generally and implementation of our recent global 6 Table of Contents restructuring actions, which have re-focused our business on our core carbonate technologies.
  https://www.sec.gov/Archives/edgar/data/886128/000110465925122302/fcel-20251031x10k.htm
- Ballard Power Systems Inc. (BLDP) 8 hits, 40-F filed 2026-03-12 [not checked yet]
  > The hydrogen fuel can be obtained from natural gas, methanol, ammonia, or other hydrocarbon fuels, or from water through electrolysis.
  https://www.sec.gov/Archives/edgar/data/1453015/000162828026017045/ballard993123125annualinfo.htm
- CF Industries Holdings, Inc. (CF) 7 hits, 10-K filed 2026-02-25 [not checked yet]
  > Nitrogen from the atmosphere and hydrogen from natural gas, coal and other carbon energy feedstocks, or from the electrolysis of water, are the fundamental building blocks of nitrogen products.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000007/cf-20251231.htm
- ArcelorMittal (AMSYF, ARCXF, MT) 6 hits, 20-F filed 2026-03-06 [not checked yet]
  > R&D continues supporting ArcelorMittal’s three decarbonization routes: The Company’s Volteron™ iron electrolysis project successfully operated the 1:1 vertical cell pilot, and John Cockerill, its partner in this initiative, has completed the 31 Management report engineering design for a full-scale industrial plant, thereby demonstrating the technology’s techno-economic feasibility.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- BRASKEM SA (BAK) 6 hits, 20-F filed 2026-04-20 [not checked yet]
  > Chlor-alkali Electrolysis process used in the manufacture of chlorine, hydrogen and sodium hydroxide (caustic soda).
  https://www.sec.gov/Archives/edgar/data/1071438/000129281426002427/bakform20f_2025.htm
- Bloom Energy Corp (BE) 6 hits, 10-K filed 2026-02-09 [not checked yet]
  > As electricity accounts for most of the cost of producing hydrogen from electrolysis, using less electricity improves the economics of producing hydrogen and should aid adoption.
  https://www.sec.gov/Archives/edgar/data/1664703/000162828026006516/be-20251231.htm
- CECO ENVIRONMENTAL CORP (CECO) 6 hits, 10-K filed 2026-03-02 [not checked yet] [weak match]
  > 10-K false 0000003197 FY --12-31 five years two years seven years Five year two years NA http://fasb.org/us-gaap/2025#OperatingLeaseLiabilityNoncurrent http://fasb.org/us-gaap/2025#OperatingLeaseLiabilityNoncurrent http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent 0000003197 us-gaap:CustomerListsMember ceco:EnviroCar...
  https://www.sec.gov/Archives/edgar/data/3197/000119312526085815/ceco-20251231.htm
- Chemours Co (CC) 6 hits, 10-K filed 2026-02-24 [not checked yet]
  > We hold patents relating to manufacturing for certain products with high quality, specifications and purity as required by the electronics, communications, automotive, wire and cable, battery, fuel cell, water electrolysis, and other industries.
  https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm
- ICL Group Ltd. (ICL) 6 hits, 20-F filed 2026-03-11 [not checked yet]
  > Chlorine is produced by electrolysis of sodium chloride and is a byproduct of the metal magnesium production process of Dead Sea Magnesium Ltd.
  https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm
- Nexa Resources S.A. (NEXA) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > While our zinc smelters consume a portion of this acid in their leach plants, most of their requirements are met by sulfuric acid produced in the electrolysis stage, leaving most of the roasting-derived acid available for external sale.
  https://www.sec.gov/Archives/edgar/data/1713930/000129281426001787/nexaform20f_2025.htm
- Nutrien Ltd. (NTR) 6 hits, 40-F filed 2026-02-27 [not checked yet]
  > Clean ammonia Ammonia made with direct GHG emissions reduced by at least 90 percent compared to a conventional process, produced from hydrogen obtained using the next generation of ammonia production technology, such as auto-thermal reforming or water electrolysis with renewable power; this definition does not include end product use.
  https://www.sec.gov/Archives/edgar/data/1725964/000119312526081326/d56746dex992.htm
- OLIN Corp (OLN) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > Chlorine, caustic soda and hydrogen are co-produced commercially by the electrolysis of salt at a fixed ratio of 1.0 ton of chlorine to 1.1 tons of caustic soda and 0.03 tons of hydrogen.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000027/oln-20251231.htm
- SONO TEK CORP (SOTK) 6 hits, 10-Q filed 2026-07-08 [not checked yet] [weak match]
  > false 2027 Q1 --02-28 0000806172 0000806172 2026-03-01 2026-05-31 0000806172 2026-07-06 0000806172 2026-05-31 0000806172 2026-02-28 0000806172 2025-03-01 2025-05-31 0000806172 us-gaap:CommonStockMember 2026-02-28 0000806172 us-gaap:AdditionalPaidInCapitalMember 2026-02-28 0000806172 us-gaap:RetainedEarningsMember 2026-02-28 0000806172 sotk:TreasuryStockMember 2026-02-28 0000806172 us-gaap:CommonStockMember 2025-02-28 0000806172 us-gaap:AdditionalPaidInCapitalMember 2025-02-28 0000806172 us-gaap:RetainedEarningsMember 2025-02-28 0000806172 sotk:TreasuryStockMember 2025-02-28 0000806172 2025-02-...
  https://www.sec.gov/Archives/edgar/data/806172/000117152026000167/eps12663_sotk.htm
- Aura Minerals Inc. (AUGO) 4 hits, 20-F/A filed 2026-04-29 [not checked yet]
  > Part of the milling circulating load is diverted to a density recovery circuit, made up of two centrifuges, in addition to an intensive leaching reactor, of which rich liquor proceeds to the electrolysis step, resulting in gold-charged cathodes, which are melted to obtain the gold bullion.
  https://www.sec.gov/Archives/edgar/data/1468642/000117184326002783/f20fa_033126.htm
- BHP Group Ltd (BHP, BHPLF) 4 hits, 20-F filed 2026-08-18 [not checked yet] [weak match]
  > 20-F 0000811809 --06-30 false FY 20-F C3 AU AU 1.936 1.778 1.558 1.932 1.774 1.555 100 1.936 1.778 1.558 1.932 1.774 1.555 2.391 1.824 1.959 2.386 1.820 1.956 0.60 0.74 0.80 0.73 0.50 0.72 1.33 1.24 1.52 0.99 0.60 0.74 four years 0.01 0.01 0.01 0.01 0.01 two years 42.00 42.00 42.73 52.26 43.45 43.45 42.08 56.17 48.14 0000811809 ifrs-full:AggregatedIndividuallyImmaterialAssociatesMember 2025-06-30 0000811809 ifrs-full:OperatingSegmentsMember bhp:IronOreMember bhp:ThirdPartyProductsMember 2024-07-01 2025-06-30 0000811809 ifrs-full:BottomOfRangeMember ifrs-full:ProvisionForDecommissioningRestorat...
  https://www.sec.gov/Archives/edgar/data/811809/000119312526354647/bhp-20260630.htm

Buyers (they say they purchase it): CENTERPOINT ENERGY INC (CNP); IAMGOLD CORP (IAG); LINDE PLC (LIN); FTAI Infrastructure Inc. (FIP); Scage Future (SCAG, SCAGW); NIOCORP DEVELOPMENTS LTD (NB, NIOBW); TOYOTA MOTOR CORP/ (TM, TOYOF); VICTORY CLEAN ENERGY, INC. (VYEY)

## Vacuum pumps and halogen exhaust scrubbers

Reuse existing node.

- AGILENT TECHNOLOGIES, INC. (A) 12 hits, 10-Q filed 2026-09-01 [not checked yet]
  > Non-instrumentation revenue includes sales from contract and per incident services, companion diagnostics, contract development and manufacturing, spare parts, consumables, reagents, vacuum pumps, subscriptions, software licenses and associated services.
  https://www.sec.gov/Archives/edgar/data/1090872/000109087226000064/a-20260731.htm
- Ingersoll Rand Inc. (IR) 10 hits, 10-K filed 2026-02-17 [not checked yet] [weak match]
  > Our vacuum pumps and compressors are used in many power generation, mining, oil and gas refining and processing, chemical processing and general industrial applications including flare gas and vapor recovery, geothermal gas removal, vacuum deaeration, water extraction in mining and paper, and chlorine compression in petrochemical operations. Our engineered loading systems and fluid transfer equipment ensure the safe handling and transfer of crude oil, liquefied natural gas, compressed natural gas, chemicals, and bulk materials. Our power tools and lifting equipment portfolio includes electric...
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- IDEX CORP /DE/ (IEX) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > Performance Pneumatic Technologies is comprised of the following businesses: • Gast is a leading manufacturer of air-moving products, with a core technology around fractional horsepower (under 1 hp) air compressors, vacuum pumps and air motors.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- UTAH MEDICAL PRODUCTS INC (UTMD) 6 hits, 10-K filed 2026-03-27 [not checked yet]
  > UTMD’s VAD Systems include CMI™ soft silicone bell-shaped birthing cups and reusable hand-held vacuum pumps which are the safest products available for use in vacuum-assisted operative deliveries.
  https://www.sec.gov/Archives/edgar/data/706698/000109690626000395/utmd-20251231_10k.htm
- SMITH A O CORP (AOS) 4 hits, 10-K filed 2026-02-10 [not checked yet]
  > Selby (57) Senior Vice President - Human Resources and Public Affairs 2024 to Present Chief Operating Officer - Board & Brush Creative Studio (painting workshops) 2015 to 2024 Chief Human Resource Officer - Gardner Denver (manufacturer of compressors, blowers and vacuum pumps) 2014 to 2015 Vice President of International Human Resources - Regal Beloit (manufacturer of electric motors) 2011 to 2014 Vice President of Global Human Resources - A.
  https://www.sec.gov/Archives/edgar/data/91142/000009114226000008/aos-20251231.htm
- Glass House Brands Inc. (GLAS) 3 hits, 40-F filed 2026-03-24 [not checked yet]
  > • Post-processing/refinement lab : This room houses solvent reclamation equipment, hazardous/flammable material storage, vacuum ovens, vacuum pumps, small benchtop chillers, water heaters, heating mantels, distillation apparati, etc.
  https://www.sec.gov/Archives/edgar/data/1848731/000184873126000015/glas-20251231xex993.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2025-03-05 [not checked yet]
  > Our factory also investigated HTPCW compatibility with pre-vacuum suppliers, leading to HTPCW compatibility of pre- vacuum pumps for all major suppliers.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 1 hits, 20-F filed 2026-04-24 [not checked yet] [weak match]
  > EX-96.2 9 ssw_marikanaxoperationsx.htm EX-96.2 ssw_marikanaxoperationsx Exhibit 96.2 TECHNICAL REPORT SUMMARY ON THE MARIKANA OPERATION Situated near Brits, North West, South Africa 31 December 2025 Prepared by: Qualified Persons from Sibanye-Stillwater, PGM Operations i Important Notices Mineral Resources and Mineral Reserves are declared as attributable to Sibanye-Stillwater Ltd (registrant). For transparency and because it is not possible to accurately separate the non- attributable interests in these models, the Life-of-Mine plan and associated financial analyses are provided for the full...
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/ssw_marikanaxoperationsx.htm

Buyers (they say they purchase it): 908 Devices Inc. (MASS)

## Delayed coking and rotary calcining equipment

- HF Sinclair Corp (DINO) 8 hits, 10-K filed 2026-02-27 [not checked yet]
  > The principal processing units at the El Dorado Refinery consist of crude and vacuum distillation; hydrodesulfurization of naphtha, kerosene, diesel, and gas oil streams; naphtha fractionation; isomerization; catalytic reforming; aromatics recovery; catalytic cracking; alkylation; delayed coking; hydrogen production; hydrogen generation; and sulfur recovery.
  https://www.sec.gov/Archives/edgar/data/1915657/000191565726000016/dino-20251231.htm
- Delek US Holdings, Inc. (DK) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > Delayed Coking Unit (Coker) - A refinery unit that processes ("cracks") heavy oils, such as the bottom cuts of crude oil from the crude or vacuum units, to produce blendstocks for light transportation fuels or feedstocks for other units and petroleum coke.
  https://www.sec.gov/Archives/edgar/data/1694426/000162828026012664/dk-20251231.htm
- MEXICAN PETROLEUM (no ticker) 5 hits, 20-F filed 2026-04-30 [not checked yet]
  > 31 Table of Contents Residual Use at the Miguel Hidalgo Refinery in Tula The project consists of a delayed coking processing scheme designed to maximize the utilization of raw materials for the production of gasoline and diesel, without producing asphalt or fuel oil.
  https://www.sec.gov/Archives/edgar/data/932782/000093278226000006/ck0000932782-20251231.htm
- Calumet, Inc. /DE (CLMT) 4 hits, 10-K filed 2026-02-27 [not checked yet] [weak match]
  > Calumet, Inc. /DE_December 31, 2025 http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2024#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2024#LongTermDebtAndCapitalLeaseObligations 0002013745 --12-31 2025 FY false 0 0 0 0 http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold Calumet, Inc. /DE P2Y P4Y P1Y P15Y http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2024#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2024#LongTermDebtA...
  https://www.sec.gov/Archives/edgar/data/2013745/000201374526000007/clmt-20251231x10k.htm
- PAR PACIFIC HOLDINGS, INC. (PARR) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > 10 On September 29, 2015, the EPA announced a final rule updating standards that control toxic air emissions from petroleum refineries, addressing, among other things, flaring operations, fence line air quality monitoring, and additional emission reductions from storage tanks and delayed coking units.
  https://www.sec.gov/Archives/edgar/data/821483/000082148326000005/parr-20251231.htm
- PBF Energy Inc. (PBF) 3 hits, 10-K filed 2026-02-12 [not checked yet] [weak match]
  > pbf-20251231 0001534504 false FY 2025 P1Y http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http:/...
  https://www.sec.gov/Archives/edgar/data/1534504/000153450426000010/pbf-20251231.htm
- PBF Holding Co LLC (no ticker) 3 hits, 10-K filed 2026-02-23 [not checked yet] [weak match]
  > pbfh-20251231 0001566011 false FY 2025 0001566097 P1Y http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent P1Y http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http://www.pbfenergy.com/20251231#LeaseRightofUseAsset http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabiliti...
  https://www.sec.gov/Archives/edgar/data/1566011/000156601126000003/pbfh-20251231.htm
- Phillips 66 (PSX) 3 hits, 10-K filed 2026-02-20 [not checked yet]
  > Humber’s facilities include crude distilling, naphtha reforming, fluid catalytic cracking, alkylation, hydrodesulfurization, thermal cracking and delayed coking units.
  https://www.sec.gov/Archives/edgar/data/1534701/000153470126000006/psx-20251231.htm
- Calumet Specialty Products Partners, L.P. (no ticker) 2 hits, 10-K filed 2024-02-29 [not checked yet] [weak match]
  > http://fasb.org/us-gaap/2023#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2023#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2023#LongTermDebtAndCapitalLeaseObligations http://fasb.org/us-gaap/2023#DerivativeLiabilitiesCurrent 0001340122 --12-31 2023 FY false 79336283 79336283 79967363 79189583 0.59 2.14 3.23 P10Y P10Y P5Y P1Y P2Y P4Y P1Y P7Y http://fasb.org/us-gaap/2023#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2023#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2023#LongTermDebtAndCapitalLeaseObligations 600000000 http://fasb....
  https://www.sec.gov/Archives/edgar/data/1340122/000134012224000015/clmt-20231231x10k.htm
- PETROBRAS - PETROLEO BRASILEIRO SA (PBR, PBR-A) 1 hits, 20-F filed 2026-04-09 [not checked yet]
  > Delayed Coking A thermal cracking process used in petroleum refineries to convert heavy residual oils into lighter hydrocarbons and solid petroleum coke.
  https://www.sec.gov/Archives/edgar/data/1119639/000129281426002168/pbrform20f_2025.htm

## High-current power supplies and induction heating systems for graphitization

Powers graphitization.

- ESCO TECHNOLOGIES INC (ESE) 6 hits, 10-K filed 2026-11-30 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- ALLEGRO MICROSYSTEMS, INC. (ALGM) 2 hits, 10-K filed 2026-05-21 [not checked yet]
  > We are a leader in high-voltage and high-current power ICs that incorporate embedded control algorithms to eliminate customer code development and reduce audible noise.
  https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd (XXC) 1 hits, 20-F filed 2025-11-18 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1875994/000121390025111691/ea0265744-20f_xinxu.htm

## Halogen purification gas supply and scrubbers

Chlorine/fluorine gas feed and effluent scrubbing.

- ASPEN AEROGELS INC (ASPN) 21 hits, 10-Q filed 2026-11-05 [not checked yet]
  > In addition, global supply chain disturbances, increased reliance on foreign materials procurement, industrial gas supply constraints, increases in the cost of our raw materials, engineering changes, higher prototype sales and other factors may significantly impact our material costs and have a material impact on our operations.
  https://www.sec.gov/Archives/edgar/data/1145986/000119312526449947/aspn-20260930.htm
- CF Industries Holdings, Inc. (CF) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > The Middle East is one of the world’s largest nitrogen producing and exporting regions due to its low-cost natural gas supply.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- METHANEX CORP (MEOH) 15 hits, 40-F filed 2026-03-05 [not checked yet]
  > EX-99.1 8 a2025aif.htm EX-99.1 Document Exhibit 99.1 METHANEX CORPORATION ANNUAL INFORMATION FORM www.methanex.com March 5, 2026 TABLE OF CONTENTS Page REFERENCE INFORMATION 2 CAUTION REGARDING FORWARD-LOOKING STATEMENTS 3 THE COMPANY 6 BUSINESS OF THE COMPANY 7 DEVELOPMENT OF THE BUSINESS AND CORPORATE STRATEGY 7 Three Year History 7 Our Strategy 8 Leadership 9 Low Cost 9 Operational Excellence 10 Sustainability 10 METHANOL INDUSTRY INFORMATION 11 Demand Factors 11 Supply Factors 13 Methanol Prices 13 PRODUCTION 14 Production Process 14 Operating Data and Other Information 14 MARKETING 15 DIS...
  https://www.sec.gov/Archives/edgar/data/886977/000162828026015362/a2025aif.htm
- PACKAGING CORP OF AMERICA (PKG) 14 hits, 10-Q filed 2026-11-05 [not checked yet]
  > As of September 30, 2026, we are party to certain physical commodity transactions related to natural gas supply contracts.
  https://www.sec.gov/Archives/edgar/data/75677/000119312526449161/pkg-20260930.htm
- CNX Resources Corp (CNX) 12 hits, 10-Q filed 2026-10-29 [not checked yet]
  > In order to manage the market risk exposure of volatile natural gas prices in the future, CNX enters into various physical natural gas supply transactions with both gas marketers and end users for terms varying in length as well as financial hedges.
  https://www.sec.gov/Archives/edgar/data/1070412/000107041226000066/cnx-20260930.htm
- Cheniere Corpus Christi Holdings, LLC (no ticker) 12 hits, 10-Q filed 2026-10-29 [not checked yet]
  > We also own an approximately 21 -mile natural gas supply pipeline that interconnects the Corpus Christi LNG Terminal with several large interstate and intrastate natural gas pipelines (the “Corpus Christi Pipeline” ).
  https://www.sec.gov/Archives/edgar/data/1693317/000169331726000011/cch-20260930.htm
- Cheniere Energy Partners, L.P. (CQP) 12 hits, 10-Q filed 2026-10-29 [not checked yet]
  > We also own and operate a 94 -mile natural gas supply pipeline that interconnects the Sabine Pass LNG Terminal with several large interstate and intrastate pipelines (the “Creole Trail Pipeline” ).
  https://www.sec.gov/Archives/edgar/data/1383650/000138365026000038/cqp-20260930.htm
- Cheniere Energy, Inc. (LNG) 12 hits, 10-Q filed 2026-10-29 [not checked yet]
  > CQP also owns and operates a 94 -mile natural gas supply pipeline that interconnects the Sabine Pass LNG Terminal with several large interstate and intrastate pipelines (the “Creole Trail Pipeline” ).
  https://www.sec.gov/Archives/edgar/data/3570/000000357026000038/lng-20260930.htm
- Civeo Corp (CVEO) 12 hits, 10-Q filed 2026-10-30 [not checked yet]
  > Evolving government energy policies around the world and ongoing geopolitical conflicts have reinforced the importance of secure and diversified natural gas supply globally, particularly in Europe and Asia.
  https://www.sec.gov/Archives/edgar/data/1590584/000159058426000094/cveo-20260930.htm
- Constellation Energy Corp (CEG) 12 hits, 10-Q filed 2026-11-09 [not checked yet]
  > As an owner-operator of a large fleet of natural gas-fired generation facilities, the cost of our natural gas supply has a significant impact on our Purchased power and fuel expense.
  https://www.sec.gov/Archives/edgar/data/1868275/000186827526000119/ceg-20260930.htm
- Delek US Holdings, Inc. (DK) 12 hits, 10-Q filed 2026-11-06 [not checked yet]
  > With respect to our business, we have experienced periodic declines in demand thought to be associated with slowing economic growth in certain markets coupled with new oil and gas supplies coming on line and other circumstances beyond our control that resulted in oil and gas supply exceeding global demand which, in turn, resulted in steep declines in prices of oil and natural gas.
  https://www.sec.gov/Archives/edgar/data/1694426/000162828026071515/dk-20260930.htm
- EVERSOURCE ENERGY (ES) 12 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > Costs recovered through cost tracking mechanisms include, among others, • energy supply and natural gas supply procurement; • electric retail transmission charges; • state-mandated charges incurred in furtherance of grid reliability, affordability, clean energy and other energy policy directives from the state, such as energy purchase agreements required by legislation and regulation and other energy-related costs, energy efficiency program costs, electric restructuring and stranded cost recovery revenues (including securitized RRB charges), hardship and low income programs, net metering for d...
  https://www.sec.gov/Archives/edgar/data/72741/000162828026071541/es-20260930.htm
- NATIONAL FUEL GAS CO (NFG) 12 hits, 10-K filed 2026-11-20 [not checked yet] [weak match]
  > Honeoye Honeoye Storage Corporation Midstream Company National Fuel Gas Midstream Company, LLC National Fuel National Fuel Gas Company Registrant National Fuel Gas Company Seneca Seneca Resources Company, LLC Supply Corporation National Fuel Gas Supply Corporation Regulatory Agencies CFTC Commodity Futures Trading Commission EPA United States Environmental Protection Agency FASB Financial Accounting Standards Board FERC Federal Energy Regulatory Commission IRS Internal Revenue Service NYDEC New York State Department of Environmental Conservation NYPSC State of New York Public Service Commissio...
  https://www.sec.gov/Archives/edgar/data/70145/000007014526000042/nfg-20260930.htm
- Nutrien Ltd. (NTR) 12 hits, 40-F filed 2026-02-27 [not checked yet]
  > Divestitures Gross Proceeds (US$ millions) Profertil 595 Sinofert 193 Strategic Actions In the fourth quarter of 2025, we completed a controlled shutdown of our Trinidad Nitrogen facility due to uncertainty with respect to port access and a lack of reliable and economic gas supply.
  https://www.sec.gov/Archives/edgar/data/1725964/000119312526081326/d56746dex991.htm
- PPL Corp (PPL, PPLC) 12 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > ppl-20260930 false 0000922224 --12-31 Large Accelerated Filer false false 2026 Q3 false 0000317187 Non-accelerated Filer false false false 0000060549 Non-accelerated Filer false false false 0000055387 Non-accelerated Filer false false KY VA false false false true true http://fasb.org/us-gaap/2026#RelatedPartyMember http://fasb.org/us-gaap/2026#RelatedPartyMember http://fasb.org/us-gaap/2026#RelatedPartyMember http://fasb.org/us-gaap/2026#RelatedPartyMember XX. Summary of Significant Accounting Policies (All Registrants) The following accounting policy disclosures represent updates to Note 1 in...
  https://www.sec.gov/Archives/edgar/data/922224/000092222426000052/ppl-20260930.htm

Buyers (they say they purchase it): AVISTA CORP (AVA); Via Renewables, Inc. (VIASP); CENTURY ALUMINUM CO (CENX); MDU RESOURCES GROUP INC (MDU); AMPCO PITTSBURGH CORP (AP); Delek Logistics Partners, LP (DKL); NISOURCE INC. (NI); NorthWestern Energy Group, Inc. (NWE)

## Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements

Heaters and vacuum pumps are the core of a distillation or zone-refining furnace.

- NANOVIRICIDES, INC. (NNVC) 4 hits, 10-K filed 2026-09-28 [not checked yet] [weak match]
  > NANOVIRICIDES, INC._2026-06-30 0001379006 --06-30 2026 FY false NNVC false 2026-06-30 DE CT P17Y 237000 237000 P5Y6M 0 http://xbrl.sec.gov/country/2026#US P5Y6M 0001379006 us-gaap:ResearchMember 2026-06-30 0001379006 us-gaap:ResearchMember 2025-06-30 0001379006 nnvc:EmployeeCompensationsMember us-gaap:ShareBasedPaymentArrangementEmployeeMember us-gaap:SeriesAPreferredStockMember 2025-07-01 2026-06-30 0001379006 nnvc:FounderChairmanAndPresidentMember us-gaap:SeriesAPreferredStockMember 2025-07-01 2025-07-01 0001379006 us-gaap:ShareBasedPaymentArrangementEmployeeMember us-gaap:SeriesAPreferredSt...
  https://www.sec.gov/Archives/edgar/data/1379006/000110465926111390/nnvc-20260630x10k.htm

Buyers (they say they purchase it): SK TELECOM CO LTD (SKM)

## CoWoS-class / COUPE advanced packaging

Package integration

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29 [not checked yet]
  > We also offer advanced technology solutions across a range of adjacent markets, including printed circuit boards (“PCBs”), advanced packaging, specialty semiconductor (such as LEDs, power devices and compound semiconductors), data storage and general materials research.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [not checked yet]
  > We are an industry leader in developing and commercializing advanced packaging and test technologies, which we believe provide substantial value to our customers.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- Element Solutions Inc (ESI) 18 hits, 10-Q filed 2026-10-22 [not checked yet]
  > The increase in organic net sales was primarily due to growth in power electronics; increased demand in Asia for plating solutions for advanced packaging and inflation on precious metals content within these products.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- AMTECH SYSTEMS INC (ASYS) 17 hits, 10-K filed 2026-12-09 [not checked yet]
  > BUSINESS OUR COMPANY We operate through two reportable segments, Thermal Processing Solutions and Semiconductor Fabrication Solutions, which serve the advanced packaging and electronics assembly markets and the semiconductor fabrication consumables and services markets, respectively.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > This market includes mask blank production for extreme ultraviolet (“EUV”) lithography, as well as Advanced Packaging, which refers to a portfolio of wafer-level 22 Table of Contents assembly technologies that enable improved performance of electronic products, such as smartphones, high-end servers, and graphical processors.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ACM Research, Inc. (ACMR) 15 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > acmr-20260930 0001680062 2026 False --12-31 Q3 274 361 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure iso4217:CNY xbrli:shares acmr:class utr:sqm iso4217:CNY acmr:installment acmr:vote acmr:legalProceeding acmr:segment 0001680062 2026-01-01 2026-09-30 0001680062 us-gaap:CommonClassAMember 2026-11-02 0001680062 us-gaap:CommonClassBMember 2026-11-02 0001680062 2026-09-30 0001680062 2025-12-31 0001680062 us-gaap:NonrelatedPartyMember 2026-09-30 0001680062 us-gaap:NonrelatedPartyMember 2025-12-31 0001680062 us-gaap:RelatedPartyMember 2026-09-30 0001680062 us-gaap:RelatedPartyMember 2...
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > sitm-20260930 0001451809 12/31 2026 Q3 false 0.000961 http://fasb.org/us-gaap/2026#BusinessCombinationAcquisitionRelatedCosts http://www.sitime.com/20260930#AccruedExpensesAndOtherCurrentLiabilities http://www.sitime.com/20260930#AccruedExpensesAndOtherCurrentLiabilities http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent P1Y http://www.sitime.com/20260930#AccruedExpensesAndOtherCurrentLiabilities http://www.sitime.com/20260930#AccruedExpensesAndOtherCurrentLiabilities http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent xbrli:shar...
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [not checked yet]
  > The Company offers a broad range of advanced optical and electro-mechanical capabilities across the entire manufacturing process, including process design and engineering, supply chain management, manufacturing, complex printed circuit board assembly, advanced packaging, integration, final assembly and testing.
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- LAM RESEARCH CORP (LRCX) 12 hits, 10-Q filed 2026-10-22 [not checked yet]
  > Over the longer term, we believe that secular demand for semiconductors, combined with technology inflections in our industry, including 3D device scaling, multiple patterning, process flow, and advanced packaging chip integration, will drive sustainable growth and lead to an increase in the market opportunities for our products and services in the deposition, etch, and clean businesses.
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [not checked yet]
  > We continue to introduce new generations of products that offer improved performance characteristics, including higher data transfer rates, higher bandwidth, advanced packaging solutions, lower power consumption, improved read/write reliability, and increased memory density.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- APPLIED MATERIALS INC /DE (AMAT) 11 hits, 10-Q filed 2026-08-20 [not checked yet] [weak match]
  > amat-20260726 APPLIED MATERIALS INC /DE 0000006951 --10-26 2026 Q3 false http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#DeferredIncomeTaxesAndOtherAssetsNoncurrent xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure amat:segment 0000006951 2025-10-27 2026-07-26 0000006951 2026-07-26 0000006951 2026-04-27 2026-07-26 0000006951 2025-04-28 2025-07-27 0000006951 2024-10-28 2025-07-27 0000006951 2025-10-26 0000006951 us-gaap:CommonStockMember 2026-04-26 0000006951 us-gaap:AdditionalPaidInCapitalMember 2...
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 9 hits, 10-K filed 2026-02-19 [not checked yet]
  > System Innovation: Building on our Design Excellence foundation, this pillar applies our AI-driven computational expertise to multiphysics-based analysis of systems containing electronic devices, such as printed circuit boards ("PCBs"), advanced packaging technologies, and 3D-ICs.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [not checked yet]
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- Mobileye Global Inc. (MBLY) 9 hits, 10-K filed 2026-02-12 [not checked yet]
  > ● Deep, collaborative ecosystem relationships - Our deep global relationships with key partners across the value chain, from component suppliers, through Tier 1 customers and up to OEMs, offer us a broad and diverse set of collaboration opportunities for high-performance computing, networking, and advanced packaging technologies, among others, from the vehicle to the cloud.
  https://www.sec.gov/Archives/edgar/data/1910139/000110465926014300/mbly-20251227x10k.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our products are primarily used by silicon wafer manufacturers, semiconductor integrated circuit (“IC”) fabricators, and advanced packaging manufacturers operating in the semiconductor market.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm

Buyers (they say they purchase it): LATTICE SEMICONDUCTOR CORP (LSCC); TREDEGAR CORP (TG); CHIPMOS TECHNOLOGIES INC (IMOS); ARM HOLDINGS PLC /UK (ARM); Hesai Group (HSAI, HSIGF); SKYWORKS SOLUTIONS, INC. (SWKS)

## CPO wafer and package test (probers, ATE, optical alignment)

Known-good-die test

- Ouster, Inc. (OUST) 4 hits, 10-K filed 2026-03-02 [not checked yet]
  > Our optical alignment processes are partially or completely automated, which reduces manufacturing time and increases our production output.
  https://www.sec.gov/Archives/edgar/data/1816581/000162828026013313/oust-20251231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- indie Semiconductor, Inc. (INDI) 1 hits, 10-K filed 2026-02-27 [not checked yet]
  > Additionally, for photonics we offer a unique Hybrid Optical Packaging Systems ("HOPS") manufacturing capability for the integration and optical alignment of small optical components into a tiny module.
  https://www.sec.gov/Archives/edgar/data/1841925/000119312526082535/indi-20251231.htm

## Precision die/fibre alignment and bonding tools

Assembly

- KULICKE & SOFFA INDUSTRIES INC (KLIC) 10 hits, 10-K filed 2026-11-19 [not checked yet]
  > This increase was primarily driven by an increase in sales volume of approximately $14.8 million in spares and services and $7.3 million in bonding tools.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm

## V-groove glass or silicon substrates and lids

Core piece that holds the fibers

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > In addition, optoelectronic applications, such as LED lighting and chip-based lasers, do not use silicon substrates because they require a waveform frequency that cannot be achieved using silicon.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Atomera Inc (ATOM) 1 hits, 10-K filed 2026-02-24 [not checked yet]
  > Recently our focus has been in the area of compound semiconductors where we see a variety of opportunities and have been focusing in particular on GaN-on-Silicon substrates.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316826001291/atomera_i10k-123125.htm
- Navitas Semiconductor Corp (NVTS) 1 hits, 10-K filed 2026-02-27 [not checked yet]
  > Our products move through a multi-stage manufacturing process from raw materials to finished goods: Epitaxial (Epi) Wafer and Substrate Sourcing : We source epitaxial wafers and silicon substrates from multiple qualified suppliers across the United States and Asia, ensuring supply redundancy and cost competitiveness.
  https://www.sec.gov/Archives/edgar/data/1821769/000182176926000007/nvts-20251231.htm

Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO)

## Single-mode optical fiber (bare, bend-insensitive)

Fibers inserted into the array

- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [not checked yet]
  > Our carrier network product portfolio encompasses an array of optical fiber products, including Vascade® optical fibers for use in submarine networks; LEAF® optical fiber for long-haul, regional and metropolitan networks; SMF-28e® ULL and TXF® fiber for more scalable long-haul and regional networks; SMF-28e+™ single-mode optical fiber providing additional transmission wavelengths in metropolitan and access networks and ClearCurve® ultra-bendable single-mode fiber for use in multiple-dwelling units and fiber-to-the-home applications.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm

## Fiber array assembly, polishing and laser-grooving equipment

Active-alignment, polishing and laser tools

- Himax Technologies, Inc. (HIMX) 2 hits, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm

## TSMC 3nm-class leading-edge logic wafer fabrication

Sole practical foundry for 200G/lane DSPs; same node node already mapped in ai-chips chain.

- Ultra Clean Holdings, Inc. (UCTT) 24 hits, 10-Q filed 2026-10-28 [not checked yet]
  > The Company’s Services business provides ultra-high purity parts cleaning, process tool part recoating, surface encapsulation and high sensitivity micro contamination analysis primarily for the semiconductor device makers and wafer fabrication equipment markets.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [not checked yet]
  > This breadth of services allows customers to limit the number of suppliers and focus their resources on semiconductor design and wafer fabrication.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 15 hits, 10-Q filed 2026-11-06 [not checked yet]
  > We operate an 8-inch wafer fabrication facility located in Hillsboro, Oregon, or the Oregon Fab, which is critical for us to accelerate proprietary technology development, new product introduction and improve our financial performance.
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026071659/aosl-20260930.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [not checked yet]
  > semiconductor technology sold in China, including wafer fabrication equipment and related parts and services, with disparate impact on companies in different jurisdictions, which have limited the market for certain of our products and services, adversely impacted our revenues and increased our exposure to foreign and Chinese domestic competition.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > This in turn could cause our stock price to decline; • The third parties we rely upon for our raw materials, engineered materials, wafer fabrication and supply, assembly, packaging and testing may be unable to secure raw materials, reduce their resources available to us and our immediate suppliers, not meet satisfactory yields or quality, or increase pricing, which could harm our ability to ship our solutions to our customers on time and in the quantity required which could cause an unanticipated decline in our sales and loss of customers; • International trade policies, including tariffs, san...
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- WOLFSPEED, INC. (WOLF) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > In connection with the divestiture of the RF Business, MACOM was entitled to assume control of the Company’s 100mm gallium nitride ("GaN") wafer fabrication facility in Research Triangle Park, North Carolina (the "RTP Fab") approximately two years following the RF Closing (the "RTP Fab Transfer").
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000081/wolf-20260927.htm
- Lumentum Holdings Inc. (LITE) 13 hits, 10-K filed 2026-08-17 [not checked yet]
  > Manufacturing We use a combination of our own wafer fabrication facilities, or wafer fabs, assembly and test facilities, as well as third-party contract manufacturers to produce our products.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- EVERSPIN TECHNOLOGIES INC (MRAM) 12 hits, 10-K filed 2026-03-04 [not checked yet]
  > We may experience difficulties in transitioning to new wafer fabrication process technologies or in achieving higher levels of design integration, which may result in reduced manufacturing yields, delays in product deliveries and increased expenses.
  https://www.sec.gov/Archives/edgar/data/1438423/000162828026014733/mram-20251231.htm
- LAM RESEARCH CORP (LRCX) 12 hits, 10-Q filed 2026-10-22 [not checked yet] [weak match]
  > lrcx-20260927 false 2027 Q1 0000707549 June 27 P1Y P2Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares lrcx:region lrcx:primary_market xbrli:pure lrcx:financial_institution lrcx:segment 0000707549 2026-06-29 2026-09-27 0000707549 2026-10-20 0000707549 2025-06-30 2025-09-28 0000707549 2026-09-27 0000707549 2026-06-28 0000707549 2025-06-29 0000707549 2025-09-28 0000707549 us-gaap:CommonStockMember 2026-06-28 0000707549 us-gaap:AdditionalPaidInCapitalMember 2026-06-28 0000707549 us-gaap:TreasuryStockCommonMember 2026-06-28 0000707549 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2026-06-28...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm
- Navitas Semiconductor Corp (NVTS) 12 hits, 10-K filed 2026-02-27 [not checked yet]
  > We will continue to leverage our fabless business model, where we outsource wafer fabrication and other test and assembly functions to third-party partners.
  https://www.sec.gov/Archives/edgar/data/1821769/000182176926000007/nvts-20251231.htm
- DIODES INC /DEL/ (DIOD) 11 hits, 10-K filed 2026-02-10 [not checked yet] [weak match]
  > 10-K false FY 0000029002 DIODES INC /DEL/ One May 31, 2028 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06 [not checked yet]
  > Also, although 29 Table of Contents our wafer fabrication and assembly operations are outsourced, as are most of our test operations, a portion of our production costs are fixed in nature.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- RICHARDSON ELECTRONICS, LTD. (RELL) 11 hits, 10-K filed 2026-08-03 [not checked yet]
  > The increase in PMT was mainly due to increased sales of engineered solutions for the semi-wafer fabrication products and increases in RF and Wireless Components.
  https://www.sec.gov/Archives/edgar/data/355948/000035594826000002/rell-20260530.htm
- TEXAS INSTRUMENTS INC (TXN) 11 hits, 10-Q filed 2026-10-23 [not checked yet]
  > We own and operate both wafer fabrication and assembly/test facilities in North America, Asia, Japan and Europe.
  https://www.sec.gov/Archives/edgar/data/97476/000009747626000169/txn-20260930.htm
- ALLEGRO MICROSYSTEMS, INC. (ALGM) 10 hits, 10-K filed 2026-05-21 [not checked yet] [weak match]
  > These risks and uncertainties include, but are not limited to: • downturns or volatility in general economic conditions; • our ability to compete effectively, expand our market share and increase our net sales and profitability; • our reliance on a limited number of third-party semiconductor wafer fabrication facilities and suppliers of other materials; • any failure to adjust purchase commitments and inventory management based on changing market conditions or customer demand; • the cyclical nature of the semiconductor industry, including the analog segment in which we compete; • any downturn...
  https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm

Buyers (they say they purchase it): AMBARELLA INC (AMBA); SKYWORKS SOLUTIONS, INC. (SWKS); CHIPMOS TECHNOLOGIES INC (IMOS); Ideal Power Inc. (IPWR); LATTICE SEMICONDUCTOR CORP (LSCC); ON SEMICONDUCTOR CORP (ON); Bionano Genomics, Inc. (BNGO); MICROPAC INDUSTRIES INC (MPAD)

## High-speed SerDes IP and EDA design tools (224G PAM4)

Needed by challengers without in-house SerDes.

- Marvell Technology, Inc. (MRVL) 3 hits, 10-K filed 2026-03-11 [not checked yet]
  > These custom offerings are built on our proven ASIC platform which leverages a broad suite of differentiated Marvell intellectual property including ultra-high-speed SerDes, ARM compute, security, storage, silicon photonics and advanced packaging, including die to die interconnects, chiplets, co-packaged optics (“CPO”) and custom high-bandwidth memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 2 hits, 10-K filed 2024-02-14 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/813672/000081367224000034/cdns-20231231.htm
- RAMBUS INC (RMBS) 1 hits, 10-K filed 2024-02-23 [not checked yet] [weak match]
  > rmbs-20231231 0000917273 false 12/31 2023 FY 92 366 366 366 366 P10Y P5D P5D P6M 0000917273 2023-01-01 2023-12-31 0000917273 2023-06-30 iso4217:USD 0000917273 2024-01-31 xbrli:shares 0000917273 rmbs:PercentageOfCompletionMember 2023-01-01 2023-12-31 0000917273 rmbs:DesmondM.LynchSeptember2023PlanMember rmbs:DesmondMLynchMember 2023-10-01 2023-12-31 0000917273 rmbs:LucSeraphinMember 2023-10-01 2023-12-31 0000917273 rmbs:LucSeraphinMember 2023-12-31 0000917273 rmbs:JohnShinnMember 2023-10-01 2023-12-31 0000917273 rmbs:JohnShinnMember 2023-12-31 0000917273 rmbs:DesmondM.LynchDecember2023PlanMembe...
  https://www.sec.gov/Archives/edgar/data/917273/000091727324000028/rmbs-20231231.htm

## Flip-chip BGA packaging and high-speed final test of DSPs

Back-end of the chip; 224G test needs advanced ATE.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Flip-chip BGA technology replaces wire bonding with wafer bumping for interconnections within the package.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- STMicroelectronics N.V. (STM, STMEF) 4 hits, 20-F filed 2026-02-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## EUV lithography and advanced mask sets for 3nm

Equipment to expand 3nm wafer capacity, not DSP-specific.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ​ The ongoing adoption of EUV lithography for advanced logic and memory semiconductor manufacturing continues to drive demand for our Ion Beam Deposition (“IBD”) systems used in the production of EUV mask blanks.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [not checked yet]
  > In 2025, we began shipping the industry’s first 1γ (1-gamma) production node, which is our first DRAM node incorporating EUV lithography and offers further improvements in power efficiency, performance, and bit density compared to our prior DRAM node products.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [not checked yet]
  > Lithography systems Extreme ultraviolet (EUV) lithography systems Our EUV lithography systems make it possible to print the smallest features on microchips at the highest density, and are used for the most intricate, critical layers on the most advanced microchips.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23 [not checked yet]
  > However, the development and manufacturing of modern leading-edge process technologies, particularly those utilizing EUV lithography such as Intel 4, Intel 3, Intel 18A, Intel 14A and future nodes, require substantial capital investment.
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- KLA CORP (KLAC) 6 hits, 10-K filed 2026-08-06 [not checked yet]
  > Patterning simulation software allows researchers to evaluate advanced patterning technologies, such as EUV lithography and multiple patterning techniques.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm
- COHERENT CORP. (COHR) 3 hits, 10-K filed 2025-08-15 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/820318/000082031825000014/iivi-20250630.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > For instance, it is critical that the wafer backside be free of defects prior to the EUV lithography process to prevent focus and exposure problems on the wafer frontside.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ENTEGRIS INC (ENTG) 2 hits, 10-K filed 2024-02-15 [not checked yet]
  > We are a leader in reticle protection products for photolithography, including products that protect the high-value EUV lithography masks during both the mask manufacturing process and their use in the semiconductor fab.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130224000009/entg-20231231.htm
- PHOTRONICS INC (PLAB) 2 hits, 10-K filed 2025-12-17 [not checked yet]
  > State-of-the-art production for semiconductor masks is considered to be 7 nanometer and smaller including EUV lithography for ICs and Generation 8.6 AMOLED display-based process technologies for FPDs.
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet]
  > In collaboration with Mitsubishi Chemical Group, we are advancing EUV lithography simulations to improve photoresist performance at the nanoscale, potentially unlocking major efficiencies in semiconductor fabrication.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- ICHOR HOLDINGS, LTD. (ICHR) 1 hits, 10-K filed 2026-02-20 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- LAM RESEARCH CORP (LRCX) 1 hits, 10-K filed 2026-08-07 [not checked yet] [weak match]
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- Qnity Electronics, Inc. (Q) 1 hits, 10-K filed 2026-02-26 [not checked yet]
  > We offer materials for all lithography wavelengths, including ultraviolet, deep ultraviolet and EUV lithography.
  https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm

## 224G PAM4 test and characterization equipment (ATE, BERTs, scopes)

Needed to validate and production-test DSPs and modules.

No suppliers found.


## Photomasks and lithography/etch tools for SiPh PICs

- MAGNACHIP SEMICONDUCTOR Corp (MX) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > These expenses include personnel costs for members of our engineering workforce, cost of photomasks, silicon wafers and other non-recurring engineering charges related to product design.
  https://www.sec.gov/Archives/edgar/data/1325702/000119312526449981/mx-20260930.htm
- Ambiq Micro, Inc. (AMBQ) 9 hits, 10-Q filed 2026-11-10 [not checked yet] [weak match]
  > 10-Q Q3 0001500412 false --12-31 http://fasb.org/srt/2026#ChiefExecutiveOfficerMember 1 1 0001500412 us-gaap:RestrictedStockUnitsRSUMember 2026-07-01 2026-09-30 0001500412 us-gaap:EmployeeStockOptionMember 2026-01-01 2026-09-30 0001500412 us-gaap:RestrictedStockUnitsRSUMember 2026-01-01 2026-09-30 0001500412 us-gaap:CostOfGoodsAndServicesSold 2025-07-01 2025-09-30 0001500412 us-gaap:AdditionalPaidInCapitalMember 2025-09-30 0001500412 ambq:TwoThousandTwentyFiveEquityIncentivePlanMember 2025-07-01 2025-09-30 0001500412 us-gaap:AdditionalPaidInCapitalMember 2026-09-30 0001500412 ambq:CustomerTwoM...
  https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm
- PHOTRONICS INC (PLAB) 8 hits, 10-K filed 2025-12-17 [not checked yet] [weak match]
  > EUV photomasks function by selectively reflecting or blocking light, in contrast to conventional photomasks which function by selectively transmitting or blocking light Exchange Act The Securities Exchange Act of 1934 (as amended) FASB Financial Accounting Standards Board Form 10-K Annual Report on Form 10-K Form 10-Q Quarterly Report on Form 10-Q FPDs Flat-panel displays, or “displays” Generation In reference to flat panel displays, refers to the size range of the underlying substrate to which a photomask is applied. Higher generation (or “G”) numbers represent larger substrates High-end (pho...
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [not checked yet]
  > Material expenses primarily include the costs of raw wafers, test wafers, photomasks, resists, process gases, process chemicals, other operating supplies and external service costs for wafer manufacturing.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- Qorvo, Inc. (QRVO) 6 hits, 10-K filed 2026-05-08 [not checked yet]
  > The number of usable products that result from our production process can fluctuate as a result of many factors, including: • design errors; • defects in photomasks (which are used to print circuits on a wafer); • minute impurities and variations in materials used; • contamination of the manufacturing environment; • equipment failure or variations in manufacturing processes; • losses arising from human error; and • defects in substrates and packaging.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Guerrilla RF, Inc. (GUER) 3 hits, 10-K filed 2026-03-26 [not checked yet]
  > The number of usable products that result from our subcontractor production process can fluctuate because of many factors, including: ● design errors; ● defects in photomasks (which are used to print circuits on a wafer); ● minute impurities and variations in materials used; ● contamination of the manufacturing environment; ● equipment failure or variations in the manufacturing processes; ● losses from broken wafers or other human error; and, ● defects in substrates and packaging.
  https://www.sec.gov/Archives/edgar/data/1832487/000143774926009848/guer20251231_10k.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12 [not checked yet]
  > The number of usable products that result from our production process can fluctuate as a result of many factors, including design errors; defects in photomasks, used to print circuits on wafers; minute impurities in materials used; contamination of the manufacturing environment; equipment failure or variations in the manufacturing processes; losses from broken wafers or other human errors; defects in packaging; and issues and errors in testing.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-K filed 2026-10-09 [not checked yet]
  > Despite stringent manufacturing controls, individual circuits may be non-functional or wafers may be scrapped due to equipment errors, minute impurities in materials, defects in photomasks, circuit design marginalities or defects, or contamination from airborne particles, among other factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 2 hits, 20-F filed 2026-04-30 [not checked yet]
  > The typical stages in the sales cycle process, from initial contact until production, are: • technical evaluation; • wafer design to our specifications, including integration of third-party intellectual property; • photomask–- design and order third-party photomasks; • silicon prototyping; • assembly and test; • validation and qualification; and • production.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm

Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO); Fortress Biotech, Inc. (FBIO, FBIOP); Twist Bioscience Corp (TWST)

## SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers

Substrate on which the garnet film is grown.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Overview AXT is a worldwide materials science company that develops and produces high-performance compound and single element semiconductor substrate wafers and certain raw materials integral to these substrates.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > Emerging fabrication technologies employ larger wafer sizes and, accordingly, we expect that our production requirements will in the future shift towards larger substrate wafers.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- QUALCOMM INC/DE (QCOM) 4 hits, 10-K filed 2025-11-05 [not checked yet]
  > The front-end processes primarily take place at manufacturing facilities located in Germany and Singapore and involve the imprinting of substrate wafers with the structure and circuitry required for the products to function (also known as wafer fabrication).
  https://www.sec.gov/Archives/edgar/data/804328/000080432825000085/qcom-20250928.htm
- STMicroelectronics N.V. (STM, STMEF) 2 hits, 20-F filed 2025-02-27 [not checked yet]
  > On April 22, 2024, we announced the expansion of the existing multi-year, long-term 150mm SiC substrate wafers supply agreement with SiCrystal, a ROHM group company On April 16, 2024, we published our 2024 sustainability report detailing 2023 performance, strategy and ongoing action plans.
  https://www.sec.gov/Archives/edgar/data/932787/000093278725000006/stm-20241231.htm

## LPE furnaces and platinum crucibles

- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > Precious metals ​ Precious metals, particularly platinum crucibles, are used in industrial applications for melting and fusing materials at high temperatures, especially in industries such as metallurgy, ceramics, glass and crystal manufacturing.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): Alcoa Corp (AA)

## Wire saws, grinders, polishers and cleaning tools for wafering

Slicing and epi-ready polishing.

- DAQO NEW ENERGY CORP. (DQ) 3 hits, 20-F filed 2026-04-20 [not checked yet]
  > Our manufacturing processes involve the use of hazardous equipment, including furnaces, squaring machines and wire saws.
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm
- JinkoSolar Holding Co., Ltd. (JKS) 3 hits, 20-F filed 2026-04-29 [not checked yet]
  > We transact with a limited number of equipment suppliers for all our principal manufacturing equipment and spare parts, including our silicon ingot furnaces, squaring machines, wire saws, diffusion furnaces, firing furnaces and screen printing machines.
  https://www.sec.gov/Archives/edgar/data/1481513/000110465926050737/jks-20251231x20f.htm

## Silicon tetrachloride (SiCl4), fiber grade

Main glass-forming feed for preform deposition; existing node in ai-chips chain.

- Loop Industries, Inc. (LOOP) 11 hits, 10-Q filed 2026-10-15 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1504678/000143774926032746/loop20260831_10q.htm
- ACTELIS NETWORKS INC (ASNS) 6 hits, 10-K filed 2026-03-18 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, DC 20549 FORM 10-K (Mark One) ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended December 31 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the transition period from to Commission File Number: 001-41375 Actelis Networks, Inc. (Exact Name of Registrant as Specified in Its Charter) Delaware 52-2160309 (State or Other Jurisdiction of Incorporation or Organization) (IRS Employer Identification No.) 710 Lakeway Drive ,...
  https://www.sec.gov/Archives/edgar/data/1141284/000121390026030942/ea0280379-10k_actelis.htm

## Synthetic and fused silica substrate tubes, rods and overcladding tubes

Substrate and jacketing tubes for MCVD/PCVD/rod-in-tube; makers believed to include Heraeus, Shin-Etsu, Tosoh (hypothesis).

- Compass Diversified Holdings (CODI, CODI-PA, CODI-PB, CODI-PC) 26 hits, 10-Q filed 2026-11-04 [not checked yet]
  > • PrimaLoft is a leading provider of branded, high-performance synthetic insulation and materials used primarily in consumer outerwear, and accessories.
  https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm
- VALERO ENERGY CORP/TX (VLO) 24 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > vlo-20260930 VALERO ENERGY CORP/TX 0001035002 FALSE 2026 Q3 --12-31 http://fasb.org/us-gaap/2026#CostDirectMaterial http://fasb.org/us-gaap/2026#CostDirectMaterial http://fasb.org/us-gaap/2026#CostDirectMaterial http://fasb.org/us-gaap/2026#CostDirectMaterial Includes excise taxes on sales by certain of our foreign operations of $1,658 million and $1,827 million for the three months ended September 30, 2026 and 2025, respectively, and $5,043 million and $4,993 million for the nine months ended September 30, 2026 and 2025, respectively. xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pu...
  https://www.sec.gov/Archives/edgar/data/1035002/000162828026067679/vlo-20260930.htm
- WEST PHARMACEUTICAL SERVICES INC (WST) 24 hits, 10-Q filed 2026-10-29 [not checked yet]
  > Commodity Price Risk Many of our proprietary products are made from synthetic elastomers, which are derived from the petroleum refining process.
  https://www.sec.gov/Archives/edgar/data/105770/000010577026000121/wst-20260930.htm
- ASHLAND INC. (ASH) 15 hits, 10-K filed 2026-11-20 [not checked yet]
  > Solutions include coatings additives for architectural paints, finishes and lacquers, cement- and gypsum-based dry mortars, ready-mixed joint compounds, synthetic plasters for commercial and residential construction, and specialty materials for industrial 3 applications.
  https://www.sec.gov/Archives/edgar/data/1674862/000119312526469716/ash-20260930.htm
- METTLER TOLEDO INTERNATIONAL INC/ (MTD) 15 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > The agreements convert borrowings under the Company’s credit facility into synthetic Swiss franc debt, which allows the Company to effectively change the floating rate SOFR-based interest payments, excluding the credit spread, to a fixed Swiss franc income or expense as follows: Agreement Date Amount Converted Effective Swiss Franc Interest Rate Maturity Date June 2021 $50 million (0.59)% June 2025 December 2023 $50 million 1.04% November 2026 November 2023 $50 million 1.16% November 2026 June 2023 $50 million 1.55% June 2027 June 2024 $50 million 1.15% June 2027 June 2025 $50 million (0.21)%...
  https://www.sec.gov/Archives/edgar/data/1037646/000103764626000074/mtd-20260930.htm
- RICHARDSON ELECTRONICS, LTD. (RELL) 15 hits, 10-Q filed 2026-10-08 [not checked yet]
  > GES’s focus is on products for numerous green energy applications such as wind, solar, hydrogen and Electric Vehicles, and other power management applications that support green solutions such as synthetic diamond manufacturing.
  https://www.sec.gov/Archives/edgar/data/355948/000035594826000019/rell-20260829.htm
- Synaptogenix, Inc. (TAOX) 15 hits, 10-Q filed 2026-11-16 [not checked yet]
  > The Company has advanced the development of synthetic bryostatin by demonstrating the equivalence of the synthetic to the natural bryostatin product.
  https://www.sec.gov/Archives/edgar/data/1571934/000110465926128507/taox-20260930x10q.htm
- Calumet, Inc. /DE (CLMT) 14 hits, 10-Q filed 2026-11-06 [not checked yet]
  > In our Performance Brands segment, rising input costs and constrained supply of Group III base oil and synthetic feedstocks continued to compress margins in the third quarter; with recent price increases in place, we expect margins to expand as input costs stabilize.
  https://www.sec.gov/Archives/edgar/data/2013745/000201374526000036/clmt-20260930.htm
- PACIFIC BIOSCIENCES OF CALIFORNIA, INC. (PACB) 14 hits, 10-Q filed 2025-08-07 [not checked yet]
  > This notice included “[b]iotechnology, including nanobiology; synthetic biology; genomic and genetic engineering; or neurotech” as possible areas of increased export controls.
  https://www.sec.gov/Archives/edgar/data/1299130/000129913025000156/pacb-20250630.htm
- TELA Bio, Inc. (TELA) 14 hits, 10-Q filed 2026-08-11 [not checked yet]
  > Our growing product portfolio is purposefully designed to leverage the patient’s natural healing response while minimizing long-term exposure to permanent synthetic materials.
  https://www.sec.gov/Archives/edgar/data/1561921/000110465926094039/tela-20260630x10q.htm
- ARTIVION, INC. (AORT) 13 hits, 10-Q filed 2026-11-06 [not checked yet]
  > Aortic stent grafts include aortic arch stent grafts, abdominal stent grafts, and synthetic vascular grafts.
  https://www.sec.gov/Archives/edgar/data/784199/000162828026071486/aort-20260930.htm
- Rubber Leaf Inc (RLEA) 13 hits, 10-Q filed 2026-11-23 [not checked yet]
  > RLHK is engaged in import and export trading and the sales of synthetic rubber, rubber compounds, car window seals, auto parts, and related products for the Company’s integrated group companies.
  https://www.sec.gov/Archives/edgar/data/1893657/000149315226053676/form10-q.htm
- ALNYLAM PHARMACEUTICALS, INC. (ALNY) 12 hits, 10-Q filed 2026-10-29 [not checked yet]
  > In addition to the manufacture of synthetic siRNAs, we may have additional manufacturing requirements related to the technology required to deliver the siRNA to the relevant cell or tissue type, such as LNPs or conjugates or other drug delivery technologies.
  https://www.sec.gov/Archives/edgar/data/1178670/000117867026000076/alny-20260930.htm
- ARES CAPITAL CORP (ARCC) 12 hits, 10-K filed 2026-02-04 [not checked yet] [weak match]
  > (15) Manufacturer of biologic, metal and synthetic implants/devices First lien senior secured revolving loan 11.21 % SOFR (M) 6.75 % 07/2020 07/2026 11.6 11.6 11.6 (2)(11) First lien senior secured loan 12.09 % SOFR (S) 6.75 % 07/2020 07/2026 22.0 22.0 22.0 (2)(11) F-102 ARES CAPITAL CORPORATION AND SUBSIDIARIES CONSOLIDATED SCHEDULE OF INVESTMENTS As of December 31, 2024 (dollar amounts in millions) Company (1) Business Description Investment Coupon (3) Reference (7) Spread (3) Acquisition Date Maturity Date Shares/Units Principal Amortized Cost Fair Value % of Net Assets 33.6 33.6 SiroMed Ph...
  https://www.sec.gov/Archives/edgar/data/1287750/000128775026000006/arcc-20251231.htm
- AdvanSix Inc. (ASIX) 12 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Nylon 6 is a polymer resin which is a synthetic material used by our customers to produce fibers, filaments, engineered plastics and films that, in turn, are used in such end-products as carpets, automotive and electric components, sports apparel, food packaging and other industrial applications.
  https://www.sec.gov/Archives/edgar/data/1673985/000167398526000061/asix-20260930.htm

Buyers (they say they purchase it): INOVIO PHARMACEUTICALS, INC. (INO); TALPHERA, INC. (TLPH); Planet Green Holdings Corp. (PLAG); EXELIXIS, INC. (EXEL); STAR GROUP, L.P. (SGU); Vir Biotechnology, Inc. (VIR); ARTELO BIOSCIENCES, INC. (ARTL); CHEESECAKE FACTORY INC (CAKE)

## Preform deposition lathes (MCVD/PCVD/OVD/VAD), sintering furnaces and overcladding equipment

The bottleneck step; makers believed to include Rosendahl Nextrom (Austria), Heathway (UK) and in-house builders such as YOFC.

No suppliers found.


## Optical fiber draw towers and coating/curing systems

Convert preforms to fiber; makers believed Rosendahl Nextrom and in-house builds (hypothesis).

- OPTICAL CABLE CORP (OCC) 18 hits, 10-Q filed 2026-09-09 [not checked yet] [weak match]
  > occ20260731_10q.htm Q3 2026 --10-31 false 0001000230 1 1 1 1 1 http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayabl...
  https://www.sec.gov/Archives/edgar/data/1000230/000143774926029950/occ20260731_10q.htm
- IPG PHOTONICS CORP (IPGP) 13 hits, 10-Q filed 2026-11-03 [not checked yet]
  > We are vertically integrated such that we design and manufacture most of the key components used in our finished products, from semiconductor diodes to optical fiber preforms, finished fiber lasers and complementary products.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 12 hits, 10-Q filed 2026-11-10 [not checked yet]
  > Historically this product group also included optical fiber collimators and some visible lens assemblies, however those are now a very small part of our activity, making infrared cameras and assemblies the most dominant part of this group.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm
- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08 [not checked yet]
  > The AO-650H provides 650 Watts of laser power through a 400µm core optical fiber and a narrow laser bandwidth.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > As a result, there is an ongoing transition from the use of copper cable, typically at speeds of up to 1 gigabit per second ("Gbps"), to optical fiber as a transport medium, typically providing speeds from 10 Gbps to 1.6 Tbps.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm
- AVIAT NETWORKS, INC. (AVNW) 6 hits, 10-K filed 2026-08-27 [not checked yet]
  > Wireless systems also have advantages over optical fiber in areas with rugged terrain, and to provide connections over bodies of water such as between islands or to offshore oil and gas production platforms.
  https://www.sec.gov/Archives/edgar/data/1377789/000162828026059187/avnw-20260703.htm
- BELDEN INC. (BDC) 6 hits, 10-K filed 2026-02-17 [not checked yet]
  > Other materials we purchase in large quantities include fluorinated ethylene-propylene (FEP), polyvinyl chloride (PVC), polyethylene, aluminum-clad steel and copper-clad steel conductors, aluminum, brass, other metals, optical fiber, printed circuit boards, and electronic components.
  https://www.sec.gov/Archives/edgar/data/913142/000091314226000009/bdc-20251231.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [not checked yet]
  > Corning’s industry-leading products include damage-resistant cover materials for mobile devices; precision glass for advanced displays; optical fiber, cable and connectivity solutions for advanced communications networks, such as fiber to the home and data centers, enabling artificial intelligence and connections around the world; trusted products to accelerate drug discovery and delivery; and clean-air technologies and technical glass for cars and trucks.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- CommScope Holding Company, Inc. (VISN) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > Our internal manufacturing operation is largely process oriented and we use significant quantities of various raw materials, including aluminum, copper, steel and optical fiber, among others.
  https://www.sec.gov/Archives/edgar/data/1517228/000119312526072523/visn-20251231.htm
- ECOPETROL S.A. (EC) 6 hits, 20-F filed 2026-04-30 [not checked yet]
  > As of December 2025, InterNexa had over 14,000 kilometers of optical fiber and operated data centers in Medellín and Bogotá.
  https://www.sec.gov/Archives/edgar/data/1444406/000110465926053172/ec-20251231x20f.htm
- MAXLINEAR, INC (MXL) 6 hits, 10-Q filed 2026-04-23 [not checked yet] [weak match]
  > mxl-20260331 0001288469 December 31 2026 Q1 false P1Y P1Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure mxl:vote mxl:tranche mxl:claim mxl:patent 0001288469 2026-01-01 2026-03-31 0001288469 2026-04-16 0001288469 2026-03-31 0001288469 2025-12-31 0001288469 2025-01-01 2025-03-31 0001288469 us-gaap:CommonStockMember 2025-12-31 0001288469 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0001288469 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-12-31 0001288469 us-gaap:RetainedEarningsMember 2025-12-31 0001288469 us-gaap:CommonStockMember 2026-01-01 2026-03-31 0001288469 us-g...
  https://www.sec.gov/Archives/edgar/data/1288469/000128846926000029/mxl-20260331.htm
- Odysight.ai Inc. (ODYS) 6 hits, 10-K filed 2026-03-19 [not checked yet]
  > In January 2022, we entered into a patent cross-licensing arrangement with Japan-based Sumita Optical Glass, Inc., or Sumita, a specialty optical fiber technology company, pursuant to which we granted Sumita a non-exclusive license to one of our imaging patent families in return for payment of royalties and a grant-back license to Odysight.ai of Sumita’s patents and patent applications related to fiber optics illumination.
  https://www.sec.gov/Archives/edgar/data/1577445/000149315226011691/form10-k.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14 [not checked yet]
  > Applied Energetics’ unique optical fiber-based laser architectures also enable unmatched wavelength agility as well as pulse duration agility.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- BEL FUSE INC /NJ (BELFA, BELFB) 5 hits, 10-K filed 2026-02-24 [not checked yet]
  > Bel Power Solutions & Protection 2 Table of Contents Connectivity Solutions Bel offers a comprehensive line of high speed and harsh environment copper and optical fiber connectors and integrated assemblies, which provide connectivity for a wide range of applications across multiple industries including commercial aerospace, military communications, defense, network infrastructure, structured building cabling and several industrial applications.
  https://www.sec.gov/Archives/edgar/data/729580/000143774926005354/belfb20251231d_10k.htm
- Aptiv PLC (APTV) 4 hits, 10-Q filed 2026-11-03 [not checked yet]
  > ACQUISITIONS AND DIVESTITURES Acquisition of Optical Fiber Packaging Ltd.
  https://www.sec.gov/Archives/edgar/data/1521332/000152133226000075/aptv-20260930.htm

Buyers (they say they purchase it): COGENT COMMUNICATIONS HOLDINGS, INC. (CCOI); CHUNGHWA TELECOM CO LTD (CHT); Grand Canyon Education, Inc. (LOPE); KT CORP (KT); QVC Group, Inc. (QRTEA, QRTEB, QRTEP, QVCGA, QVCGB, QVCGP); QVC INC (QVCG); SK TELECOM CO LTD (SKM); TELECOM ARGENTINA SA (TCMFF, TEO)

## 300 mm prime silicon wafers (donor and handle wafers)

Each SOI wafer consumes a donor and a handle prime silicon wafer

- ASML HOLDING NV (ASML, ASMLF) 4 hits, 20-F filed 2025-03-05 [not checked yet]
  > This dual-stage i-line dry lithography system prints 200 mm and 300 mm wafers with ≤ 20 nm overlay across the entire wafer, increasing productivity in mature- technology markets.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- GLOBALFOUNDRIES Inc. (GFS) 4 hits, 20-F filed 2025-03-20 [not checked yet] [weak match]
  > In November 2020, we agreed with Soitec on an addendum to our original materials supply agreement to secure supply for 300 millimeter (“mm”) RF SOI, partially depleted SOI and Silicon Photonics (“SiPh”) wafers, which we extended in subsequent years until 2023.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904825000024/gfs-20241231.htm
- INTENSITY THERAPEUTICS, INC. (INTS) 4 hits, 10-K filed 2025-03-13 [not checked yet]
  > In addition to formulation experiments we conducted growth inhibition experiments using large tumors (>300 mm 3 ) and treated with low drug doses.
  https://www.sec.gov/Archives/edgar/data/1567264/000156726425000010/intensity-20241231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > TPSCo currently operates two facilities in Toyama, Japan: a 300mm facility (which we refer to as Fab 7) and a 200mm facility (which we refer to as Fab 5).
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2025-02-26 [not checked yet] [weak match]
  > EX-96.2 19 ex962s-k1300authierlithi.htm EX-96.2 ex962s-k1300authierlithi Authier Lithium Technical Report Summary – Quebec, Canada Exhibit 96.2 Authier Lithium Technical Report Summary – Quebec, Canada Date and signature page This Technical Report Summary is effective as of the 30th of June 2024.
  https://www.sec.gov/Archives/edgar/data/1728205/000172820525000047/ex962s-k1300authierlithi.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet]
  > relating to a 300 mm process for building superconducting transition edge sensors, a component of photon-number-resolving detectors used in Old Xanadu’s photonic quantum computers.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- 5E Advanced Materials, Inc. (FEAM, FEAV) 1 hits, 10-K/A filed 2024-02-02 [not checked yet] [weak match]
  > EX-96.1 10 feam-ex96_1.htm EX-96.1 EX-96.1 Exhibit 96.1 Amended Initial Assessment Report (February 2024) 5E Advanced Materials Fort Cady Project Report Date May 11, 2023 Revised Report Date February 2, 2024 Report Effective Date April 1, 2023 Signature Page List of Qualified Persons Section(s) Date Louis Fourie, P. Geo., Principal, Terra Modeling Services 8, 9, 10, 11, 12 February 2, 2024 /s/ Louis Fourie Paul Weibel, CPA, 5E Advanced Materials 1, 2, 16, 19, 21, 22, 23, 24, 25 February 2, 2024 /s/ Paul Weibel Dan Palo, P. Eng., P.E., Barr Engineering Co. 13, 15, 18 February 2, 2024 /s/ Dan Pa...
  https://www.sec.gov/Archives/edgar/data/1888654/000095017024010523/feam-ex96_1.htm
- ACM Research, Inc. (ACMR) 1 hits, 10-Q filed 2024-05-08 [not checked yet] [weak match]
  > acmr-20240331 0001680062 2024 False --12-31 Q1 299 664 447 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure iso4217:CNY xbrli:shares acmr:class iso4217:CNY acmr:installment acmr:loan acmr:vote acmr:subsidiary acmr:legalProceeding acmr:segment 0001680062 2024-01-01 2024-03-31 0001680062 us-gaap:CommonClassAMember 2024-05-03 0001680062 us-gaap:CommonClassBMember 2024-05-03 0001680062 2024-03-31 0001680062 2023-12-31 0001680062 us-gaap:NonrelatedPartyMember 2024-03-31 0001680062 us-gaap:NonrelatedPartyMember 2023-12-31 0001680062 us-gaap:RelatedPartyMember 2024-03-31 0001680062 us-gaa...
  https://www.sec.gov/Archives/edgar/data/1680062/000168006224000012/acmr-20240331.htm
- ALBEMARLE CORP (ALB, ALB-PA) 1 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > EX-96.2 14 ex962wodgina2025trs.htm EX-96.2 ex962wodgina2025trs S-K 1300 Technical Report Summary Wodgina Operation, Western Australia Albemarle Corporation 4250 Congress St, Suite 900, Charlotte, NC, 28209 Prepared by: SLR USA Advisory Inc.
  https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/ex962wodgina2025trs.htm
- MOSAIC CO (MOS) 1 hits, 10-K filed 2024-02-22 [not checked yet] [weak match]
  > EX-96.4 13 a2023tapirask1300trs.htm EX-96.4 a2023tapirask1300trs REPORT SEC S-K 1300 Technical Report Summary Mosaic Fertilizantes: Complexo Mineração de Tapira Submitted to: The Mosaic Company 101 East Kennedy Blvd Suite 2500 Tampa, Florida 33602 Submitted by: WSP USA Inc.
  https://www.sec.gov/Archives/edgar/data/1285785/000161803424000004/a2023tapirask1300trs.htm
- Murano Global Investments Plc (MRNO, MRNOW) 1 hits, 20-F filed 2026-05-15 [not checked yet] [weak match]
  > 20-Ffalsefalsefalse2023-12-3112-312023FYfalsefalse001-41985Murano Global Investments Ltd0001988776Y9FC DE CUERNAVACA 20, 12TH FL, LOMAS-F. C. de Cuernavaca 20, 12th floor, LomasVirreyes, Lomas de Chapultepec III SeccVIRREYES, LOMAS DE CHAPULTEPEC III SECCMIGUEL HIDALGO - MEXICO CITYMIGUEL HIDALGO - MEXICO CITYMXMX11000110000052559267836000525592678360NoNoNoNoNon-Accelerated FilertruefalsefalseInternational Financial Reporting Standardsfalse01141KPMG CARDENAS DOSAL, S.C.MexicoMARCOS SACAL [email removed]24075480514636973401683161122876953024207986228341695254064661435491460229003991879279619125...
  https://www.sec.gov/Archives/edgar/data/1988776/000114036126021583/ef20060687_20f.htm

Buyers (they say they purchase it): BUENAVENTURA MINING CO INC (BVN); GOLD FIELDS LTD (GFI, GFIOF); Sibanye Stillwater Ltd (SBSW, SBYSF)

## High-dose hydrogen/helium ion implanters for Smart Cut

Required for layer transfer; supplier names are from my knowledge (hypothesis)

No suppliers found.


## Wafer bonding and plasma activation tools

Bond donor to handle wafer before splitting

- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [not checked yet]
  > Numerous emerging applications require 3D integration, in particular, high precision wafer bonding.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Butterfly Network, Inc. (BFLY) 3 hits, 10-K filed 2026-02-27 [not checked yet]
  > Pursuant to the Stanford Agreement, Stanford granted us a co-exclusive, worldwide license to make, have made, use, import, offer to sell, and sell products covered by patent rights to Stanford’s wafer bonding technology.
  https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm
- SkyWater Technology, Inc (SKYT) 3 hits, 10-K filed 2026-03-11 [not checked yet]
  > This facility supports development and manufacturing of advanced packaging solutions, including fan-out wafer-level packaging, silicon interposers and hybrid wafer bonding.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2026-02-25 [not checked yet]
  > Wafer bonding Wafer bonding is a rising trend in chip manufacturing that enables the fusion of separate wafers – such as Logic and Memory (see box ) – into a single, high -performance stack.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (INFN)

## High-temperature anneal furnaces, CMP/finishing and film-thickness metrology

Needed to finish transferred film to nm-level uniformity

No suppliers found.


## Sub-micron motion stages and piezo/air-bearing positioners

Determines alignment accuracy and speed.

- Digital Brands Group, Inc. (DBGI) 1 hits, 10-Q filed 2026-11-23 [not checked yet]
  > The litigation is currently in the discovery, pre-trial and motion stages.
  https://www.sec.gov/Archives/edgar/data/1668010/000149315226053807/form10-q.htm

## Machine-vision cameras and optics

Needed for part placement.

- DUOS TECHNOLOGIES GROUP, INC. (DUOT) 8 hits, 10-Q filed 2025-11-13 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1396536/000107997325001713/duos_10q-093025.htm
- Orthofix Medical Inc. (OFIX) 6 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our innovative 7D FLASH Navigation System delivers a comprehensive navigation platform that utilizes visible light, machine-vision cameras, and intelligent software algorithms to create a 3D image within seconds for surgical navigation.
  https://www.sec.gov/Archives/edgar/data/884624/000119312526065189/ofix-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 3 hits, 20-F filed 2025-04-30 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/928876/000117891325001537/zk2533083.htm
- ZEBRA TECHNOLOGIES CORP (ZBRA) 3 hits, 10-K filed 2026-02-12 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/877212/000162828026007668/zbra-20251231.htm

## Optical power meters and tunable light sources for alignment feedback

Light source and meter close the alignment loop.

- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [not checked yet]
  > We are making significant investments in next generation optical components for cloud data center and AI/ML applications, including higher speed and higher optical power laser chips for use in high-speed datacom transceivers and data interconnection solutions.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [not checked yet]
  > 8 Table of Contents Specialty Components and Combining Techniques We developed a wide range of advanced optical components that are capable of handling high optical power levels and contribute to the superior performance, efficiency and reliability of our products.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Innoviz Technologies Ltd. (INVZ) 4 hits, 20-F filed 2025-03-12 [not checked yet]
  > Furthermore, deploying the higher peak optical power used in ~1550nm systems may consume more electrical power than that used by ~905nm systems, which also causes the LiDAR to heat up considerably.
  https://www.sec.gov/Archives/edgar/data/1835654/000117891325000817/zk2532805.htm
- Aeva Technologies, Inc. (AEVA) 3 hits, 10-K filed 2026-03-20 [not checked yet]
  > Technology Overview With the world’s first LiDAR that is integrated onto a silicon photonics chip module, Aeva’s proprietary FMCW technology combines instant velocity measurement for each pixel, superior long-range performance, immunity from any LiDAR or sunlight interference, at low optical power.
  https://www.sec.gov/Archives/edgar/data/1789029/000119312526116518/aeva-20251231.htm
- InMode Ltd. (INMD) 3 hits, 20-F filed 2026-02-10 [not checked yet]
  > The handpiece covers a spot size of 30mm x 10mm with a peak optical power of 10,000 watts.
  https://www.sec.gov/Archives/edgar/data/1742692/000117891326000377/zk2634286.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [not checked yet]
  > Eye safety depends on wavelength, optical power, exposure duration, beam geometry, and applicable safety standards.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [not checked yet]
  > We supply a broad range of materials, and components that enable many functions within these fiber lasers, from the laser chips that generate the input optical power to the beam delivery systems that direct the output optical power to the target.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- Himax Technologies, Inc. (HIMX) 2 hits, 20-F filed 2025-04-02 [not checked yet]
  > With superior optical power efficiency, a compact form factor, and ultra-lightweight design, it stands out as the ideal choice for next-generation see-through AR devices.
  https://www.sec.gov/Archives/edgar/data/1342338/000141057825000623/himx-20241231x20f.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 2 hits, 10-K filed 2024-09-19 [not checked yet]
  > Our BlackDiamond materials are carefully engineered to have very low thermo-optic coefficients, so that their optical power (refractive index) almost does not change when the ambient temperature changes.
  https://www.sec.gov/Archives/edgar/data/889971/000165495424012103/lpth_10k.htm
- Vuzix Corp (VUZI) 2 hits, 10-K filed 2024-04-15 [not checked yet]
  > Multiple patents and patents pending are in place related to system processes and integrating scripts or optical power for smart glasses eyewear.
  https://www.sec.gov/Archives/edgar/data/1463972/000155837024005117/vuzi-20231231x10k.htm
- Luminar Technologies, Inc./DE (LAZR) 1 hits, 10-K filed 2024-02-28 [not checked yet]
  > The Optogration acquisition helps the Company secure intellectual property and supply of Indium Gallium Arsenide (“InGaAs”) photodetector semiconductor chips, which are used to convert optical power into an electrical current.
  https://www.sec.gov/Archives/edgar/data/1758057/000162828024007616/lazr-20231231.htm

Buyers (they say they purchase it): Quantum Computing Inc. (QUBT); APPLIED ENERGETICS, INC. (AERG, AERGP)

## UV-cure optical adhesives and laser-weld attach

Locks aligned parts.

No suppliers found.


## Bond heads and ceramic heater tooling

Machine-builders need these to scale output.

No suppliers found.


## E-beam mask writers / e-beam columns and precision stages

E-beam tools depend on electron columns, field-emission sources and interferometer stages

No suppliers found.


## Phase masks (quartz) and DUV light sources for Talbot lithography

Eulitha DTL needs gratings masks and DUV lamps/lasers

No suppliers found.


## Burn-in boards, sockets and wafer contactors

Consumable, design-specific contact plates (WaferPak) per wafer layout; existing ai-chips node.

- TRIO-TECH INTERNATIONAL (TRT) 9 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > However, we often design and outsource the manufacturing of test interface products such as load boards, probe cards, system level test boards, burn-in boards and required kits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [not checked yet]
  > Revenue from package level burn-in systems increased by $10.9 million, while revenue from wafer-level burn-in contactors and package level burn-in boards and modules increased by a combined $10.9 million.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm

## Multi-channel precision current sources and source-measure electronics

Each laser channel needs stable constant-current drive; makers not identified here (hypothesis).

- Elong Power Holding Ltd. (ELPW) 1 hits, 20-F filed 2026-04-20 [not checked yet]
  > Multi-Channel Precision Deployment – Scenario Adaption We have built a dual-dimensional (regional + scenario) multi-management system by customizing channel models for different markets and customer needs.
  https://www.sec.gov/Archives/edgar/data/2015691/000149315226018104/form20-f.htm

## Thermal chambers and temperature control

Standard industrial environmental chambers; not flagged as scarce.

- ELBIT SYSTEMS LTD (ESLT) 6 hits, 20-F filed 2026-03-17 [not checked yet]
  > We also have supporting infrastructure including fully automated surface mount technology lines, robots and clean rooms for electro-optic components, solid state components integration, environmental testing and final testing, including space simulation and thermal chambers.
  https://www.sec.gov/Archives/edgar/data/1027664/000102766426000005/eslt-20251231.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [not checked yet]
  > Thermal Chambers : Our thermal chamber products are available in a variety of sizes, from small bench-top units to chambers with internal volumes of twenty-seven cubic feet and greater and with temperature ranges as wide as from -190 ° to +500 ° Celsius.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Mynaric AG (MOYFF, MYNA) 2 hits, 20-F filed 2024-05-17 [not checked yet]
  > Multiple thermal chambers are used to simulate varying temperatures typically encountered by our products when in operation and we utilize a thermal vacuum chamber to test the combined effects of varying temperatures with different pressures.
  https://www.sec.gov/Archives/edgar/data/1850453/000095017024061880/myna-20231231.htm
- OMS Energy Technologies Inc. (OMSE) 2 hits, 20-F filed 2026-06-25 [not checked yet]
  > We have invested in testing bays, thermal chambers and equipment to ensure we have the capability to qualify our product to meet the industry qualification standards plus meeting customers’ requirements.
  https://www.sec.gov/Archives/edgar/data/2012219/000119312526282941/omse-20260331.htm

## Calibrated photodiode arrays and optical power monitors

Needed for in-situ optical output tracking.

- PUBLIC SERVICE ENTERPRISE GROUP INC (PEG) 3 hits, 10-K filed 2026-02-26 [not checked yet]
  > PSEG Power monitors the status of its counterparties on an ongoing basis to assess whether there are any anticipated credit losses.
  https://www.sec.gov/Archives/edgar/data/788784/000119312526077446/peg-20251231.htm

Buyers (they say they purchase it): Cleco Corporate Holdings LLC (no ticker); Alarm.com Holdings, Inc. (ALRM)

## Probe cards and wafer probers

Existing ai-chips node; contact technology overlap.

- Ambiq Micro, Inc. (AMBQ) 9 hits, 10-Q filed 2026-11-10 [not checked yet] [weak match]
  > Property, Equipment and Software Property, equipment and software consisted of the following as of September 30, 2026, and December 31, 2025: September 30, 2026 December 31, 2025 (in thousands) Probe cards and photomasks $ 13,000 $ 12,512 Equipment 5,725 4,713 Software 374 352 Leasehold improvements 1,019 903 Furniture and fixtures 293 289 Total 20,411 18,769 Less: Accumulated depreciation and amortization ( 15,914 ) ( 14,632 ) Property, equipment and software, net $ 4,497 $ 4,137 Depreciation and amortization expense is allocated to cost of sales, selling, general and administrative and resea...
  https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [not checked yet]
  > We provide a broad range of high-performance probe cards, analytical probes, probe stations, thermal systems, and cryogenic systems to both semiconductor companies and scientific institutions.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Process of designing individualized testing apparatuses such as test load boards, sockets, handler change kits, and probe cards for unique semiconductor devices and packages.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet]
  > We develop and manufacture high-performance consumable products for cleaning advanced probe cards and test sockets at semiconductor manufacturing facilities and innovative polymer products for semiconductor fabs that improve front-end tool uptime and reduce operating costs.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- TERADYNE, INC (TER) 4 hits, 10-Q filed 2024-11-01 [not checked yet]
  > On November 7, 2023, we and Technoprobe S.p.A, (“Technoprobe”), a leader in the design and production of probe cards, announced the establishment of a strategic partnership that will seek to accelerate growth for both companies and enable higher performance semiconductor test interfaces for customers worldwide.
  https://www.sec.gov/Archives/edgar/data/97210/000095017024119923/ter-20240929.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [not checked yet]
  > Traditional probe cards often are only able to contact a portion of the wafer, requiring multiple touchdowns to test the entire wafer.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm
- COHU INC (COHU) 2 hits, 10-K filed 2026-02-17 [not checked yet]
  > Interface Solutions : Interface products consist of a full suite of test contactors and power probe cards that provide the electrical interface between the semiconductor test equipment and the semiconductor device presented by the test automation; optimizing signal performance via an array of consumable probe pins.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- SEALSQ Corp (LAES) 2 hits, 20-F filed 2026-03-31 [not checked yet]
  > The useful economic life of property plant and equipment is as follows: ​ ​ ​ ​ · Production tools 8 to 10 years · Office equipment and furniture: 2 to 5 years · Production masks 5 years · Probe cards 5 years · Licenses 3 years · Software 1 year ​ ​ F-26 Table of Contents ​ ​ ​ SEALSQ Corp Consolidated Financial Statements as at December 31, 2025 ​ Note 16.
  https://www.sec.gov/Archives/edgar/data/1951222/000110465926037706/laes-20251231x20f.htm
- Wisekey International Holding S.A. (WQEY, WSKEF) 2 hits, 20-F filed 2026-04-30 [not checked yet]
  > The useful economic life of property plant and equipment is as follows: ​ ​ ● Production tools 8 to 10 years ● Office equipment and furniture 2 to 5 years ● Production masks 5 years ● Probe cards 5 years ● Licenses 3 years ● Software 1 year ​ ​ F-27 Table of Contents WISeKey International Holding Ltd Consolidated Financial Statements as at December 31, 2025 ​ Note 16.
  https://www.sec.gov/Archives/edgar/data/1738699/000110465926053033/tmb-20251231x20f.htm

Buyers (they say they purchase it): Block, Inc. (BSQKZ, XYZ); CAMTEK LTD (CAMT)

## Burn-in systems and handlers (existing)

Same burn-in tool class used by ai-chips.

- AEHR TEST SYSTEMS (AEHR) 12 hits, 10-Q filed 2026-11-06 [not checked yet]
  > The Company’s principal products are the FOX-XP, FOX-NP, and FOX-CP wafer contact and singulated die/module parallel test and burn-in systems, the Sonoma, Tahoe and Echo packaged parts burn-in products, the WaferPak full wafer contactor, the DiePak carrier, the WaferPak aligner, the DiePak autoloader, and test fixtures.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-K filed 2026-10-09 [not checked yet]
  > In addition, we use our proprietary AMBYX™ line of intelligent test and burn-in systems to perform simultaneous circuit tests of semiconductor die, capturing quality and reliability data and reducing testing time and cost.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm

## Precision-moulded MT/TMT ferrule resin (PPS/glass-filled) and zirconia, plus precision mould tooling

Ferrule precision sets connector loss.

No suppliers found.


## Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines

Needed for fibre expansion.

- MOSAIC CO (MOS) 1 hits, 10-K filed 2026-02-27 [not checked yet]
  > There is then a network of 15 kV cable lines to a series of 14.4 kV to 4.16 kV transformers to power the four rotor miners and 14.4 kV-600 V transformers to power auxiliary.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/a2025esterhazysk1300tech.htm

Buyers (they say they purchase it): Custom Truck One Source, Inc. (CTOS); Uniti Group Inc. (UNIT)

## Aluminum nitride powder and sintered AlN substrates

Base material of submounts; makers include Tokuyama, Toyo Aluminium, Maruwa, Kyocera (hypothesis)

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [not checked yet]
  > Some of the standard systems we offer are for SiC, GaN, Aluminum Nitride (AlN), CMCs, silicon (Si), CNT, graphene, silicon nanowires.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Sintx Technologies, Inc. (SINT) 4 hits, 10-K filed 2026-03-20 [not checked yet]
  > PCT/US2021/027263 directed to systems and methods for rapid inactivation of SARS-CoV2 by silicon nitride, copper, and aluminum nitride, we have no pending national stage applications, although we obtained an issued U.S.
  https://www.sec.gov/Archives/edgar/data/1269026/000149315226011924/form10-k.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [not checked yet]
  > Competing nonlinear photonic material systems include lithium niobate, aluminum nitride, barium titanate, and other emerging materials.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [not checked yet]
  > ● AlN - Aluminum Nitride.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm

## PVD/sputtering and dicing equipment for thin-film metallization

Needed to add submount capacity; makers not researched

No suppliers found.


## High-resistivity optical-grade silicon wafers (for silicon lenses)

Substrate for etched silicon lenses

- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [not checked yet] [weak match]
  > amkr-20260930 0001047127 12/31 2026 Q3 FALSE 1 0.0094013 http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://...
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ​ Veeco serves the following four end-markets: ​ Semiconductor ​ The Semiconductor market refers to early process steps in logic and memory applications where silicon wafers are processed.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Historically silicon wafers or substrates are less expensive than specialty material substrates, such as those that we produce.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- MAGNACHIP SEMICONDUCTOR Corp (MX) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Our material costs consist of costs of raw materials, such as silicon wafers, chemicals, gases and tape and packaging supplies.
  https://www.sec.gov/Archives/edgar/data/1325702/000119312526449981/mx-20260930.htm
- QUALCOMM INC/DE (QCOM) 15 hits, 10-K filed 2026-11-04 [not checked yet]
  > Other than for certain of our RFFE modules and RF filter products, QCT utilizes a fabless production model, which means that we do not own or operate foundries for the production of silicon wafers from which our integrated circuits are made.
  https://www.sec.gov/Archives/edgar/data/804328/000080432826000128/qcom-20260927.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Furthermore, increases in the price of silicon wafers, testing costs, and commodities, which may result in increased production costs, mainly assembly and packaging costs, may result in a decrease in our gross margins.
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- IMPINJ INC (PI) 12 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > 10-Q --12-31 0001114995 false Q3 http://fasb.org/us-gaap/2026#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2026#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2026#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherNonoperatingIncomeExpense 0001114995 2026-09-30 0001114995 pi:CappedCallTransactionsMember us-gaap:FairValueMeasurementsRecurringMember 2026-09-30 0001114995 pi:ConvertibleSeniorNotesDueTwoThousandTwentySevenMember 2021-11-30 0001114995 pi:ConvertibleSeniorNotesDueTwoThousandTwentyS...
  https://www.sec.gov/Archives/edgar/data/1114995/000119312526436204/pi-20260930.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [not checked yet]
  > The availability of materials or components, such as chemicals, silicon wafers, gases, photoresists, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- SILICON LABORATORIES INC. (SLAB) 12 hits, 10-Q filed 2026-11-10 [not checked yet]
  > As a fabless semiconductor company, we rely on third-party semiconductor fabricators in Asia, and to a lesser extent the United States and Europe, to manufacture the silicon wafers that reflect our integrated circuit (“IC”) designs.
  https://www.sec.gov/Archives/edgar/data/1038074/000103807426000035/slab-20261003.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06 [not checked yet]
  > ​ 9 Table of Contents Manufacturing We contract with three foundries for the manufacture of the vast majority of our silicon wafers: (1) Lapis Semiconductor Co., Ltd., or Lapis, (formerly OKI Electric Industry), (2) Seiko Epson Corporation, or Epson and (3) X-FAB Semiconductor Foundries AG, or X-FAB.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- AMTECH SYSTEMS INC (ASYS) 10 hits, 10-K filed 2025-12-10 [not checked yet]
  > Common applications for this technology are silicon wafers used for semiconductor digital and analog devices, SiC wafers for power devices, optics and ceramics.
  https://www.sec.gov/Archives/edgar/data/720500/000119312525314147/asys-20250930.htm
- MAXLINEAR, INC (MXL) 10 hits, 10-Q filed 2026-10-22 [not checked yet] [weak match]
  > Cost of net revenue includes the cost of finished silicon wafers processed by third-party foundries; costs associated with our outsourced packaging and assembly, test and shipping; costs of personnel, including salaries, benefits, and stock-based compensation; equipment associated with manufacturing support, logistics and quality assurance; amortization of acquired developed technology and purchased licensed technology intangible assets; inventory fair value adjustments, if any; amortization of certain production mask costs and IP license costs; cost of production load boards and sockets; and...
  https://www.sec.gov/Archives/edgar/data/1288469/000128846926000061/mxl-20260930.htm
- Ambiq Micro, Inc. (AMBQ) 9 hits, 10-Q filed 2026-11-10 [not checked yet]
  > We routinely experience increased prices for silicon wafers, packaging, printed circuit boards and testing costs, which are used in our manufacturing process.
  https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm
- KOPIN CORP (KOPN) 7 hits, 10-K filed 2026-04-13 [not checked yet]
  > Our AMLCDs , branded as CyberDisplay® products, utilize a proprietary process involving the transfer of integrated circuits from silicon wafers to glass.
  https://www.sec.gov/Archives/edgar/data/771266/000149315226016338/form10-k.htm
- ACM Research, Inc. (ACMR) 6 hits, 10-K filed 2026-03-02 [not checked yet] [weak match]
  > acmr-20251231 0001680062 2025 FY false http://fasb.org/us-gaap/2025#AccountingStandardsUpdate201613Member 468 457 376 iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure iso4217:CNY acmr:class acmr:installment acmr:investor acmr:segment acmr:renewalOption iso4217:CNY xbrli:shares 0001680062 2025-01-01 2025-12-31 0001680062 2025-06-30 0001680062 us-gaap:CommonClassAMember 2026-02-25 0001680062 us-gaap:CommonClassBMember 2026-02-25 0001680062 2025-12-31 0001680062 2024-12-31 0001680062 us-gaap:NonrelatedPartyMember 2025-12-31 0001680062 us-gaap:NonrelatedPartyMember 2024-12-31 000168006...
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm

Buyers (they say they purchase it): AMBARELLA INC (AMBA); SolarMax Technology, Inc. (SMXT); LATTICE SEMICONDUCTOR CORP (LSCC); CHIPMOS TECHNOLOGIES INC (IMOS); Ideal Power Inc. (IPWR); ON SEMICONDUCTOR CORP (ON); ConnectM Technology Solutions, Inc. (CNTM); OLB GROUP, INC. (OLB)

## Optical glass preforms and wafers for molded and WLO lenses

Feedstock for glass-molded aspheres

- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [not checked yet]
  > These glasses or equivalents are available from a large number of suppliers, including CDGM Glass Company Ltd., Ohara Corporation, and Sumita Optical Glass, Inc.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- Odysight.ai Inc. (ODYS) 6 hits, 10-K filed 2026-03-19 [not checked yet]
  > In January 2022, we entered into a patent cross-licensing arrangement with Japan-based Sumita Optical Glass, Inc., or Sumita, a specialty optical fiber technology company, pursuant to which we granted Sumita a non-exclusive license to one of our imaging patent families in return for payment of royalties and a grant-back license to Odysight.ai of Sumita’s patents and patent applications related to fiber optics illumination.
  https://www.sec.gov/Archives/edgar/data/1577445/000149315226011691/form10-k.htm
- PRECISION OPTICS CORPORATION, INC. (POCI) 6 hits, 10-K filed 2026-09-28 [not checked yet]
  > Raw Materials and Principal Suppliers A key raw material component for our products is precision-grade optical glass, which we obtain from a few suppliers, principally SCHOTT North America, Inc.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826007462/poci_i10k-063026.htm
- GoPro, Inc. (GPRO) 5 hits, 10-Q filed 2026-11-16 [not checked yet]
  > In September 2025, we began shipping our MAX2 waterproof 360-camera featuring True 8K video, 10-bit color video in 8K at 30 FPS, 29-megapixel resolution for 360-degree photos, and easily replaceable lenses made from water-repelling optical glass.
  https://www.sec.gov/Archives/edgar/data/1500435/000150043526000076/gpro-20260930.htm

## Precision glass molding machines, ultra-precision mold tooling

Needed to expand molded lenses

- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [not checked yet] [weak match]
  > lpth20260630_10k.htm 0000889971 LIGHTPATH TECHNOLOGIES INC false --06-30 FY 2026 true true true true The management of our cybersecurity risks is led by the CIO and the executive team who bring over 35 years of combined experience in cybersecurity, IT, and risk management. This team is responsible for the overall cybersecurity risk management program, collaborating with internal teams, external consultants, and cross-functional divisions. Their efforts are supported by threat intelligence from various sources, and they regularly benchmark our security practices against the NIST CSF The managem...
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm

## Nanoimprint, lithography and deep etch tools for wafer-level micro-lens arrays

Wafer-level lens production

- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28 [not checked yet] [weak match]
  > 10-K false 0001431959 FY http://fasb.org/us-gaap/2023#RelatedPartyMember http://fasb.org/us-gaap/2023#RelatedPartyMember 0.01 0.01 66.66 33.33 http://fasb.org/us-gaap/2023#ImpairmentOfLongLivedAssetsHeldForUse One 2026-01-31 26,351 0.01 P5Y6M P5Y6M 1 1 http://fasb.org/us-gaap/2023#RelatedPartyMember http://fasb.org/us-gaap/2023#RelatedPartyMember 0001431959 us-gaap:PatentsMember 2023-12-31 0001431959 mmat:AtTheMarketEquityOfferingProgramMember mmat:SalesAgreementMember 2023-01-01 2023-12-31 0001431959 us-gaap:LeaseholdImprovementsMember 2023-01-01 2023-12-31 0001431959 us-gaap:EstimateOfFairVa...
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm
- PHOTRONICS INC (PLAB) 1 hits, 10-K filed 2023-12-26 [not checked yet] [weak match]
  > EX-10.30 6 ef20012464_ex10-30.htm EXHIBIT 10.30 Exhibit 10.30 Execution Version JOINT VENTURE OPERATING AGREEMENT OF PHOTRONICS DNP MASK CORPORATION XIAMEN among PHOTRONICS, INC., PHOTRONICS SINGAPORE PTE, LTD AND DAI NIPPON PRINTING CO., LTD. DNP ASIA PACIFIC PTE. LTD. Dated as of May 16, 2017 TABLE OF CONTENTS Page ARTICLE 1. ORGANIZATIONAL MATTERS 1 1.1 Background 1 1.2 Name 1 1.3 Principal Place of Business 2 1.4 Business Purpose 2 1.5 Term 3 1.6 Accounting Consolidation 3 1.7 Transaction Documents 5 1.8 Ratification of Organizational Actions 5 1.9 Articles of Incorporation 5 1.10 Complian...
  https://www.sec.gov/Archives/edgar/data/810136/000114036123059254/ef20012464_ex10-30.htm

## MEMS wafer foundry and silicon deep-etch processing (SOI wafers)

Mirrors are etched from silicon-on-insulator wafers. Reused node id from the ai-chips chain.

- Akoustis Technologies, Inc. (AKTS) 7 hits, 10-Q filed 2024-11-14 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024097800/ea0218907-10q_akoustis.htm
- Knowles Corp (KN) 3 hits, 10-Q filed 2024-07-31 [not checked yet]
  > 24 Table of Contents Gain on Sale of Fixed Assets As a result of transitioning to our next generation of MEMS wafer manufacturing technology, we sold certain machinery and equipment related to the CMM segment in the second quarter of 2023 and recorded a gain of $4.8 million.
  https://www.sec.gov/Archives/edgar/data/1587523/000158752324000071/kn-20240630.htm
- STMicroelectronics N.V. (STM, STMEF) 2 hits, 20-F filed 2026-02-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm

## Deep reactive ion etch and lithography equipment for MEMS

Needed to expand MEMS mirror wafer output. Reused node id.

- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07 [not checked yet] [weak match]
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm

## Miniature magnets and polarisers (calcite, glass polarisers) for isolators

Other parts of the isolator stack

No suppliers found.


## LPE crystal growth furnaces, precision polishing, coating and dicing equipment for isolator cores

Needed to expand rotator and isolator output; makers not identified in this pass

No suppliers found.


## Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers

- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [not checked yet] [weak match]
  > The following defined terms are used in this Annual Report on Form 10-K: artificial intelligence (AI); bismuth telluride (Bi 2 Te 3 ); carbon dioxide (CO 2 ); continuous wave (CW); co-packaged optics (CPO); datacenter interconnect (DCI); deep ultraviolet (DUV); digital signal processor (DSP); edge-emitting laser (EEL); electron-absorption modulated laser (EML); environmental, social, and governance (ESG); fifth-generation (5G) wireless; fourth-generation (4G) wireless; gallium arsenide (GaAs); gallium antimonide (GaSb), gallium nitride (GaN); gigabit per second (G); high-definition multimedia...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Nova Minerals Ltd (NVA, NVA-WT) 1 hits, 20-F filed 2025-09-19 [not checked yet]
  > Mapping was conducted by Pacific Rim Geological Consulting of Fairbanks Alaska which showed that there were higher gold values that were associated with bismuth telluride and arsenopyrite mineral phases and that this mineralogy is hosted by sheeted quartz veins containing narrow alteration assemblages (Figure 10).
  https://www.sec.gov/Archives/edgar/data/1852551/000149315225014226/form20-f.htm

## Metallised AlN/alumina ceramic plates for TEC

No suppliers found.


## Wafer dicing saws, pick-and-place and solder assembly for micro-TEC

- Fabrinet (FN) 3 hits, 10-K filed 2026-08-18 [not checked yet] [weak match]
  > fn-20260626 FALSE 2026 FY 0001408710 P1Y http://xbrl.sec.gov/country/2026#TH http://xbrl.sec.gov/country/2026#TH http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense P3Y 1 1 iso4217:USD xbrli:shares iso4217:USD xbrli:shares fn:region xbrli:pure iso4217:TWD iso4217:CAD fn:contract iso4217:THB iso4217:CNY fn:seg...
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm
- NVE CORP /NEW/ (NVEC) 2 hits, 10-K filed 2026-05-06 [not checked yet]
  > The process to convert wafers to WLCSPs includes attaching solder balls, electrical testing, and wafer dicing.
  https://www.sec.gov/Archives/edgar/data/724910/000137647426000348/nvec-20260331_10k.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); CHIPMOS TECHNOLOGIES INC (IMOS); INTEL CORP (INTC); Infinera Corp (INFN)

## Germanium metal, concentrates and germanium dioxide

GeCl4 is made from germanium metal or GeO2, which come from zinc smelter residues, coal fly ash and recycling.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our raw material companies produce materials, including raw gallium (4N Ga), high purity gallium (6N and 7N Ga), starting material for InP, arsenic, germanium, germanium dioxide, pyrolytic boron nitride (pBN) crucibles, quartz tubing and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm

## High-purity distillation and chlorination equipment (quartz or PTFE-lined, corrosion-resistant)

Needed to purify GeCl4 to fiber grade.

No suppliers found.


## Gallium purification equipment (electrolysis, vacuum distillation, zone refining)

Needed to reach 6N-7N

- Meihua International Medical Technologies Co., Ltd. (MHUAF) 8 hits, 20-F/A filed 2026-12-02 [not checked yet]
  > (Source: http://www.sanxin-med.com/category/Category/index/cid/295) ● Jiangxi 3L Products Group Co., Ltd., founded in 1990, combines the scientific research, production and marketing of single use medicinal macromolecular products and equipment, medical purification equipment sales, and maintenance and installation work into one.
  https://www.sec.gov/Archives/edgar/data/1835615/000121390026125836/ea0306349-20fa1_meihua.htm
- SUPERNUS PHARMACEUTICALS, INC. (SUPN) 6 hits, 10-K filed 2026-03-02 [not checked yet]
  > Pursuant to the Merz Agreement, Merz is required to provide a dedicated manufacturing facility including a stand-alone building, dedicated clean room suites, dedicated manufacturing and purification equipment, and filling and packaging production lines (collectively, the manufacturing facility) to manufacture finished products.
  https://www.sec.gov/Archives/edgar/data/1356576/000135657626000011/supn-20251231.htm
- WF International Ltd. (WXM) 4 hits, 20-F filed 2026-01-30 [not checked yet]
  > The first type consists of manufacturers of HVAC equipment, particularly air conditioning makers like Toshiba, and companies that provide environmental technology development and air purification equipment sales.
  https://www.sec.gov/Archives/edgar/data/1979610/000173112226000158/e7256_20-f.htm
- Nouveau Monde Graphite Inc. (NMG) 2 hits, 40-F filed 2024-03-28 [not checked yet]
  > The Company has also submitted a patent application on its purification equipment.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d3.htm

Buyers (they say they purchase it): Rainmaker Worldwide Inc. (RAKR); Essential Utilities, Inc. (WTRG); Datasea Intelligent Technology Ltd. (DTSS); Elong Power Holding Ltd. (ELPW); Theratechnologies Inc. (THTX)

## ABF / FC-BGA package substrates

Large substrates carry the optical engine and ASIC

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet] [weak match]
  > Specifically, the Ajinomoto Build-up Film (ABF) substrate, a crucial component for manufacturing high-performance chips, may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI, elevated manufacturing difficulty, and heavy capital requirements for capacity expansion.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- STRYKER CORP (SYK) 3 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > and the counsel listed on the signature pages thereto, dated as of November 3, 2014 (Rejuvenate and ABF II Hip Implant Products Liability Litigation) — Incorporated by reference to Exhibit 10xxiii (xxxi)* Letter Agreement, dated January 27, 2025, between Stryker Corporation and Preston Wells — Incorporated by reference to Exhibit 10.2 to the Company’s Form 8-K dated January 28, 2025 (Commission File No.
  https://www.sec.gov/Archives/edgar/data/310764/000031076426000010/syk-20251231.htm
- ULTRAPAR HOLDINGS INC (UGP) 3 hits, 20-F filed 2026-04-29 [not checked yet] [weak match]
  > Information on the Company—History and development of the Company—Corporate events.” The 2020 Shareholders’ Agreement is incorporated by reference to Exhibit 2.9; “ABD” are to Associação Brasileira de Downstream, the Brazilian downstream association; “ABF” are to Associação Brasileira de Franchising , the Brazilian franchising association; “ABTL” are to Associação Brasileira de Terminais de Líquidos , the Brazilian association of liquid bulk terminal operators; “ADSs” are to our American Depositary Shares, each representing one common share; “Ageo” are to Ageo Terminais e Armazéns Gerais S.A....
  https://www.sec.gov/Archives/edgar/data/1094972/000155485526000796/ugp-20251231.htm
- GAS TRANSPORTER OF THE SOUTH INC (TGS) 2 hits, 20-F filed 2024-04-24 [not checked yet] [weak match]
  > false 12-31 2023 FY 001-13396 0000931427 true P5Y P5Y P5Y P5Y P6M 1449 1349 0000931427 2023-01-01 2023-12-31 0000931427 dei:BusinessContactMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassAMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassBMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassAMember 2023-12-31 0000931427 tgs:OrdinarySharesClassBMember 2023-12-31 0000931427 2023-12-31 0000931427 tgs:PistrelliHenryMartinYAsociadosSRLMember 2023-01-01 2023-12-31 0000931427 2021-01-01 2021-12-31 0000931427 2022-01-01 2022-12-31 0000931427 2022-12-31 0000931427...
  https://www.sec.gov/Archives/edgar/data/931427/000114036124021683/ef20015365_20f.htm
- HERTZ GLOBAL HOLDINGS, INC (HTZ, HTZWW) 2 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > 3 to Third Amended and Restated Series 2021-A Supplement ABF RENTAL CAR HOLDINGS 2025-1, LLC, as a Class B Committed Note Purchaser By: Oaktree Fund GP IIA, LLC, its Manager By: Oaktree Funding GP II, L.P., its Managing Member By: /s/ Brendan Beer Name: Brendan Beer Title: Authorized Signatory By: /s/ Christopher Gray Name: Christopher Gray Title: Authorized Signatory Signature Page to Amendment No. 3 to Third Amended and Restated Series 2021-A Supplement DEUTSCHE BANK AG, NEW YORK BRANCH, as the Program Agent By: /s/ Katherine Bologna Name: Katherine Bologna Title: MD By: /s/ Pit Kauffmann Na...
  https://www.sec.gov/Archives/edgar/data/1657853/000165785326000086/ex-102hvfiii2021xaclassb.htm
- LITHIA MOTORS INC (LAD) 2 hits, 10-Q filed 2024-10-25 [not checked yet] [weak match]
  > Chase Tower, 7th Floor 10 South Dearborn Street Mail Code IL1-0079 Chicago, Illinois 60603 Attention: Asset-Backed Securities Conduit Group Facsimile No.: (312) 244-3146 Telephone: (312) 732-4087 e-mail: [email removed] [email removed] [email removed] [Loan Agreement] CONDUIT LENDER: CHARIOT FUNDING LLC By: JPMORGAN CHASE BANK, N.A., as its attorney-in-fact By: Name: Title: Address for Notices: Chariot Funding LLC c/o JPMorgan Chase Bank, N.A.
  https://www.sec.gov/Archives/edgar/data/1023128/000102312824000119/jpm-lithiawarehouse_amen.htm
- Mynaric AG (MOYFF, MYNA) 2 hits, 20-F filed 2024-05-17 [not checked yet] [weak match]
  > Under the Waste Management Act, generators, owners, collectors, and transporters of waste have to demonstrate to the competent authority and to other parties that they have properly disposed of hazardous waste ( gefährliche Abfälle ) by waste disposal ( Entsorgungsnachweis ).
  https://www.sec.gov/Archives/edgar/data/1850453/000095017024061880/myna-20231231.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26 [not checked yet] [weak match]
  > Section 50 of the KrWG requires producers, possessors, collectors and transporters of waste and disposal firms to verify to the competent authority the proper disposal of hazardous waste ( gefährliche Abfälle ).
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- Altus Power, Inc. (AMPS) 1 hits, 10-Q filed 2024-11-12 [not checked yet] [weak match]
  > EX-10.1 2 altusiv-termloancreditagre.htm EX-10.1 Document Exhibit 10.1 CREDIT AGREEMENT Dated as of March 26, 2024 among APA FINANCE IV, LLC, as the Borrower, APA FINANCE IV HOLDINGS, LLC, as the Equity Holder, BLACKSTONE ASSET BASED FINANCE ADVISORS LP, as Blackstone Representative, U.S. BANK TRUST COMPANY, NATIONAL ASSOCIATION, as Administrative Agent and Collateral Agent, U.S. BANK NATIONAL ASSOCIATION, as Document Custodian, and THE LENDERS PARTY HERETO FROM TIME TO TIME TABLE OF CONTENTS Page ARTICLE I DEFINITIONS AND ACCOUNTING TERMS 2 Section 1.01 Defined Terms 2 Section 1.02 Other Inte...
  https://www.sec.gov/Archives/edgar/data/1828723/000182872324000119/altusiv-termloancreditagre.htm
- Blue Owl Capital Corp (OBDC) 1 hits, 10-K filed 2026-02-18 [not checked yet] [weak match]
  > obdc-20251231 2025 FY False 0001655888 http://fasb.org/us-gaap/2025#DerivativeGainLossOnDerivativeNet http://fasb.org/us-gaap/2025#DerivativeGainLossOnDerivativeNet 1 1 http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#DebtAndEquitySecuritiesUnrealizedGainLoss iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:GBP iso4217:EUR iso4217:AUD obdc:investment_platform obdc:segment obdc:component obdc:saleAgreement obdc:portfolio_company obdc:industry 0001655888 2025-01-01 2025-12-31 0001655888 2025-06-30 0001655888 2026-02-11 0001655888...
  https://www.sec.gov/Archives/edgar/data/1655888/000165588826000010/obdc-20251231.htm
- Blue Owl Capital Corp II (no ticker) 1 hits, 10-K filed 2026-03-05 [not checked yet] [weak match]
  > obdc-20251231 0001655887 2025 FY FALSE P3Y P3Y 1 1 http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:GBP iso4217:EUR iso4217:AUD obdc:segment obdc:component obdc:sale_agreement obdc:portfolio_company obdc:industry 0001655887 2025-01-01 2025-12-31 0001655887 2025-06-30 0001655887 2026-02-26 0001655887 obdc:EconomicRiskMember 2025-01-01 2025-12-31 0001655887 obdc:BusinessAndOperationsRiskMember 20...
  https://www.sec.gov/Archives/edgar/data/1655887/000165588726000010/obdc-20251231.htm
- Blue Owl Credit Income Corp. (no ticker) 1 hits, 10-K filed 2026-03-03 [not checked yet] [weak match]
  > orcic-20251231 FALSE 2025 FY 0001812554 P3Y http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:EUR iso4217:GBP iso4217:CAD iso4217:AUD orcic:division 0001812554 2025-01-01 2025-12-31 0001812554 orcic:CommonClassSMember 2025-01-01 2025-12-31 0001812554 orcic:CommonClassDMember 2025-01-01 2025-12-31 0001812554 orcic:CommonClassIMember 2025-01-01 2025-12-31 0001812554 2025-06-30 0001812554 orcic:CommonClassSMember 2026-02-24 0001812554 orcic:CommonClassDMembe...
  https://www.sec.gov/Archives/edgar/data/1812554/000181255426000011/orcic-20251231.htm
- Blue Owl Technology Finance Corp. (OTF) 1 hits, 10-K filed 2026-02-18 [not checked yet] [weak match]
  > • Blue Owl Cross-Strategy Opportunities LLC (“BOCSO”), a portfolio company formed to hold alternative credit assets, including asset-based finance (“ABF”).
  https://www.sec.gov/Archives/edgar/data/1747777/000174777726000012/ortf-20251231.htm
- Blue Owl Technology Income Corp. (no ticker) 1 hits, 10-K filed 2026-03-03 [not checked yet] [weak match]
  > ortic-20251231 0001869453 12/31 2025 FY FALSE Our Investment Framework We are a Maryland corporation organized primarily to originate and make debt and equity investments in, technology-related companies based primarily in the United States, with an emphasis on enterprise software investments. We originate and invest in senior secured or unsecured loans, subordinated loans or mezzanine loans, broadly syndicated loans and equity-related securities including common equity, warrants, preferred stock and similar forms of senior equity, which may or may not be convertible into a portfolio company’s...
  https://www.sec.gov/Archives/edgar/data/1869453/000186945326000017/ortic-20251231.htm

Buyers (they say they purchase it): KKR FS Income Trust (no ticker); Sanara MedTech Inc. (SMTI); KKR FS Income Trust Select (no ticker); FS KKR Capital Corp (FSK); ARCBEST CORP /DE/ (ARCB); FEDEX CORP (FDX); Blackstone Secured Lending Fund (BXSL); First Phosphate Corp. (FRSPF, PHOS)

## Thermo-compression and hybrid bonders

PIC+EIC stacking

- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20 [not checked yet]
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 3 hits, 10-K filed 2026-11-19 [not checked yet]
  > ASTERION™ TW uses a solid-state bonding process and is intended for high-reliability power applications, including renewable energy, transportation and data center applications Our advanced packaging portfolio including the APTURA™ fluxless thermo-compression bonding technology, supports high-density heterogeneous integration and emerging applications such as high-performance computing, high-bandwidth memory and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm

## Ion beam deposition and sputter coating tools for laser facets

Tool of record is Veeco Spector IBD; alternatives Oxford Instruments, Optorun, Shincron, Evatec.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm

## Bar-handling fixtures and cleaving/scribing equipment

Throughput of bar cleaving and loading limits facet coating output.

No suppliers found.


## Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)

The purified blocks the parts are machined from; already mapped in other chains.

- Zentek Ltd. (ZTEKF) 2 hits, 40-F/A filed 2026-06-26 [not checked yet] [weak match]
  > EX-99.1 2 exhibit99-1.htm EXHIBIT 99.1 Zentek Ltd.: Exhibit 99.1 - Filed by newsfilecorp.com Annual Information Form ZENTEK LTD. For the year ended March 31, 2026 Dated as of June 25, 2026 TABLE OF CONTENTS PRELIMINARY NOTES 1 FORWARD-LOOKING INFORMATION 1 CORPORATE STRUCTURE 2 Name, Address, and Incorporation 2 Inter-corporate Relationships 2 GENERAL DEVELOPMENT OF THE BUSINESS 3 Three Year History 3 Subsequent Events 18 Significant Acquisitions 20 DESCRIPTION OF THE BUSINESS 20 General 20 Other 22 RISK FACTORS 23 Negative Operating Cash Flow 23 Uncertainties Relating to the Company's Busines...
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-1.htm

## Graphitisation furnaces and cold isostatic presses

Needed to add isostatic graphite capacity; already mapped elsewhere.

No suppliers found.


## Fused-quartz crucibles for crystal growth

Same fused quartz supply as ai-chips node.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > By December 31, 2019, we had ceased all crystal growth for gallium arsenide in our original manufacturing facility in Beijing and transferred 100% of our ingot production to the new manufacturing facility of our PRC subsidiary, ChaoYang Tongmei Xtal Technology Co., Ltd., (“ChaoYang Tongmei”), in Kazuo, a city approximately 250 miles from Beijing.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Arcutis Biotherapeutics, Inc. (ARQT) 6 hits, 10-K filed 2026-02-25 [not checked yet]
  > patents, with claims encompassing ZORYVE, directed to roflumilast formulations with reduced crystal growth and beneficial pharmacokinetic parameters and methods of treatment with a topical roflumilast formulation with an extended half-life and that decrease gastrointestinal side effects relative to oral roflumilast formulations are currently projected to expire in mid-2037.
  https://www.sec.gov/Archives/edgar/data/1787306/000178730626000018/arqt-20251231.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [not checked yet]
  > 5 In October 2025, we received an order for two PVT150™ Physical Vapor Transport Systems (“PVT”) from Stony Brook University (“SBU”) for their new semiconductor research center - onsemi Silicon Carbide Crystal Growth Center.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [not checked yet]
  > With our induction heating products, we serve the front-end of the semiconductor manufacturing process including silicon carbide crystal growth and epitaxial reactors.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10 [not checked yet]
  > Additional R&D efforts focus on consuming less energy and materials in CZ pulling and diamond wire sawing, such as increasing pulling speed, lowering power consumption during crystal growth, improving the success rate of seeding and neck growth in CZ pulling, and reducing diamond wire diameter while improving the yield of diamond wire sawing.
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- Clene Inc. (CLNN) 4 hits, 10-K filed 2025-03-24 [not checked yet] [weak match]
  > clnn20241231_10k.htm 0001822791 Clene Inc. false --12-31 FY 2024 true true true true true false 0.0001 0.0001 600,000,000 300,000,000 8,089,565 8,089,565 6,421,084 6,421,084 0 0 0 0 20 30 3 20 30 5 5 0 0 10 10 7 10 7 5 69 1,321 15,000 12 12 0 21.00 December 31, 2034 December 31, 2032 December 31, 2034 0 0 0 0 0 0 97.78 111.49 96.22 103.31 3.52 4.58 3.26 4.66 5.00 10.00 5.00 6.43 0 0.50 1.47 0.53 1.50 100.20 101.40 105.00 110.00 4.20 4.30 3.88 5.03 0.75 3.50 0.75 4.50 97.80 101.90 100.00 110.00 4.13 4.74 0.71 1.46 1.08 2.46 99.50 4.20 1.00 0.0001 1,000,000 0.0001 8,089,565 6,421,084 0 0 0 0 0.0...
  https://www.sec.gov/Archives/edgar/data/1822791/000143774925008956/clnn20241231_10k.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [not checked yet]
  > In addition to our cladding-pumped specialty fiber platform, we have core competencies in high power multi-mode and single-mode semiconductor diodes, diode packaging, specialty active and passive optical fibers, high-performance optical components, crystal growth and processing, fiber gain blocks and fiber modules, thin film optical coatings, as well as splicing and combining techniques and high-stress test methods.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Fabrinet (FN) 3 hits, 10-K filed 2026-08-18 [not checked yet] [weak match]
  > fn-20260626 FALSE 2026 FY 0001408710 P1Y http://xbrl.sec.gov/country/2026#TH http://xbrl.sec.gov/country/2026#TH http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense P3Y 1 1 iso4217:USD xbrli:shares iso4217:USD xbrli:shares fn:region xbrli:pure iso4217:TWD iso4217:CAD fn:contract iso4217:THB iso4217:CNY fn:seg...
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm
- CHARLES & COLVARD LTD (CTHR) 2 hits, 10-K filed 2025-04-03 [not checked yet]
  > A lab grown diamond can only be distinguished from natural diamonds using specialized equipment that can detect the minor differences in trace elements and crystal growth.
  https://www.sec.gov/Archives/edgar/data/1015155/000114036125012058/ef20029694_10k.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [not checked yet]
  > We have a strong core competency in bulk and epitaxial crystal growth.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 2 hits, 10-K filed 2024-09-19 [not checked yet]
  > ISP Latvia’s Riga Facility consists of crystal growth, grinding, polishing, diamond turning, quality control departments and a mechanical shop to provide the departments with the necessary tooling.
  https://www.sec.gov/Archives/edgar/data/889971/000165495424012103/lpth_10k.htm
- 5E Advanced Materials, Inc. (FEAM, FEAV) 1 hits, 10-K filed 2026-09-17 [not checked yet]
  > This is a critical step in designing full-scale crystallizers, as it defines the temperature range required for crystal growth and enables calculation of the amount of boric acid that can be crystallized from solution—directly impacting plant throughput.
  https://www.sec.gov/Archives/edgar/data/1888654/000119312526394541/feam-ex96_1.htm
- Adamas One Corp. (JEWL) 1 hits, 10-K filed 2024-08-21 [not checked yet]
  > In addition to our patents, we have acquired through processes and key individuals, a large body of know-how in the areas of diamond crystal growth, diamond recipes, diamond lasering, diamond annealing, gemstone production, and industrial diamond production.
  https://www.sec.gov/Archives/edgar/data/1884072/000119983524000368/jewl-10k.htm
- MOSAIC CO (MOS) 1 hits, 10-K filed 2026-02-27 [not checked yet]
  > These units feature well-developed bed fluidization and slurry circulation to promote crystal growth and product recovery.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/a2025esterhazysk1300tech.htm

Buyers (they say they purchase it): Alcoa Corp (AA); ioneer Ltd (GSCCF, IONR); CENTURY ALUMINUM CO (CENX)

## Arc-fusion crucible moulding furnaces

Existing ai-chips node covering quartz moulding equipment.

No suppliers found.


## RF power generators, matching networks and gas panels

Every ICP etcher needs RF generators and gas delivery (e.g. Advanced Energy says plasma power grows with etch steps).

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ​ Compound Semiconductor ​ The Compound Semiconductor market includes Photonics, Power Electronics, RF Filters and Amplifiers, and Solar applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ULTRALIFE CORP (ULBI) 10 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Recent Business Developments In connection with the importation of certain raw materials and components used in the manufacture of its products, the Company previously paid tariffs imposed pursuant to the International Emergency Economic Powers Act ("IEEPA").
  https://www.sec.gov/Archives/edgar/data/875657/000143774926035323/ulbi20260930_10q.htm
- WOLFSPEED, INC. (WOLF) 8 hits, 10-K filed 2026-08-20 [not checked yet] [weak match]
  > wolf-20260628 0000895419 2026 FY FALSE P1Y 0.25 http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.or...
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > We provide leading solutions that leverage our combined portfolio of intellectual property, deep application knowledge, process technology and manufacturing expertise in the domains of embedded processing, mixed-signal analog-digital (mixed A/D), power management, digital signal processing, cryptography-security, high-speed interface, radio frequency (RF), and embedded system design.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [not checked yet]
  > • We contract with a number of large end-user service providers and product companies that have considerable bargaining power, which may require us to agree to terms and conditions that could have an adverse effect on our 3 Table of Contents business or ability to recognize revenues.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- GILAT SATELLITE NETWORKS LTD (GILT) 4 hits, 20-F filed 2026-03-16 [not checked yet]
  > We design and manufacture ground-based satellite communications equipment and provide comprehensive secure end-to-end solutions, end-to-end services for mission-critical operations, powered by our innovative technology.
  https://www.sec.gov/Archives/edgar/data/897322/000117891326000929/zk2634518.htm
- GLOBALFOUNDRIES Inc. (GFS) 4 hits, 20-F filed 2026-02-27 [not checked yet]
  > • Aging infrastructure and power grids and risks to the supply of natural gas, electricity or fresh water could interrupt production.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [not checked yet]
  > During the last two years, we have initiated plans to invest an aggregate of $920 million in capital expenditures (primarily machinery and facilities), mainly to expand our silicon photonics (SiPho) and silicon germanium (SiGe) capacity and capabilities, as well as to enhance our power, next-generation and other capacity.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- TTM TECHNOLOGIES INC (TTMI) 4 hits, 10-K filed 2025-02-21 [not checked yet]
  > Examples of 3 RF components offered are: Hybrid and Directional Couplers, Baluns, Power Dividers, and RF Resistors.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017025024839/ttmi-20241230.htm
- UNITED MICROELECTRONICS CORP (UMC) 4 hits, 20-F filed 2025-04-24 [not checked yet]
  > An integrated circuit and one of the most important components for power management integration circuits.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12 [not checked yet] [weak match]
  > mtsi-20261002 false 2026 FY 0001493594 P2Y P2Y http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P4Y P3Y P3Y http://xbrl.sec.gov/country/2025#US 507 iso4217:USD xbrli:shares iso4217:USD xbrli:shares mtsi:segmen...
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- SEQUANS COMMUNICATIONS (SQNS) 3 hits, 20-F filed 2026-05-11 [not checked yet]
  > We may lack the purchasing power to acquire at competitive prices certain components required to produce modules, and we do not expect to be able to command selling prices for those modules that allow us to maintain traditional semiconductor-only margins for the full module.
  https://www.sec.gov/Archives/edgar/data/1383395/000138339526000082/sqns-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 10-K (Mark One) ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended June 30 , 2024 or ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the transition period from ____________________ to ____________________ Commission file number: 001-38029 AKOUSTIS TECHNOLOGIES, INC. (Exact name of registrant as specified in its charter) Delaware 33-1229046 (State or other jurisdiction of incorporation or organization) (IRS Empl...
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- ELECTRONIC SYSTEMS TECHNOLOGY INC (ELST) 1 hits, 10-K filed 2024-03-08 [not checked yet] [weak match]
  > ESTeem Model Type Frequency (MHz) RF Power (Watts) RF Data Rate LOS Range (Miles) Interface 210M Narrow Band Licensed 150 to 174 2 64.8 Kbps 15 Ethernet/RS-232 195M Narrow Band Licensed 150 to 174 4 12.5 Kbps 15 Ethernet/RS-232/422/485 195C Narrow Band Licensed 450 to 470 4 12.5 Kbps 15 Ethernet/RS-232/422/485 195H Narrow Band Licensed 217 to 220 2 50 Kbps 15 Ethernet/RS-232/422/485 Horizon900 Unlicensed 900 1 72.2 Mbps 10 Ethernet/ RS-232 Horizon2.4MIMO Unlicensed 2400 .5 (Dual Stream) 300 Mbps 5-7 Ethernet/ RS-232 Horizon4.9 Licensed 4900 1 72.2 Mbps 5-7 Ethernet/ RS-232 Horizon5.8 Unlicense...
  https://www.sec.gov/Archives/edgar/data/752294/000107997324000344/elst_10k.htm

Buyers (they say they purchase it): SKYWORKS SOLUTIONS, INC. (SWKS); Venus Concept Inc. (VERO)

## Ceramic and quartz chamber parts

Chamber liners, windows and chucks consumed in chlorine plasma.

- ASHLAND INC. (ASH) 15 hits, 10-K filed 2026-11-20 [not checked yet]
  > Products include rheology modifiers (cellulosic and associative thickeners), foam control agents, surfactants and wetting agents, pH neutralizers and environmental filters, ingredients that aid the manufacturing process of ceramic capacitors, advanced ceramics used in catalytic converters, plasma display panels and solar cells, ingredients for textile printing, thermoplastic metals and alloys for welding.
  https://www.sec.gov/Archives/edgar/data/1674862/000119312526469716/ash-20260930.htm
- FGI Industries Ltd. (FGI, FGIWW) 15 hits, 10-Q filed 2026-11-13 [not checked yet] [weak match]
  > fgi-20260930 0001864943 12-31 2026 Q3 false 0.2 0.2 http://fasb.org/us-gaap/2026#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember P3Y 0.2 0.2 0.2 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure iso4217:CNY iso4217:USD iso4217:CAD iso4217:USD iso4217:EUR iso4217:USD iso4217:INR iso4217:USD iso4217:CAD iso4217:EUR iso4217:INR fgi:segment 0001864943 2026-01-01 2026-09-30 0001864943 us-gaap:CommonStockMember 2026-01-01 2026-09-30 0001864943 us-gaap:WarrantMember 2026-01-01 2026-09-30 0001864943 2026-11-09 0001864943 2026-09-30 0001864943 2025-12-31 0001864943 us-gaap:NonrelatedParty...
  https://www.sec.gov/Archives/edgar/data/1864943/000162828026073849/fgi-20260930.htm
- MOHAWK INDUSTRIES INC (MHK) 15 hits, 10-Q filed 2026-10-30 [not checked yet] [weak match]
  > mhk-20261003 0000851968 12/31 2026 Q3 FALSE http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense xbrli:shares iso4217:USD iso4217:USD xbrli:shares mhk:segment xbrli:pure mhk:plainti...
  https://www.sec.gov/Archives/edgar/data/851968/000085196826000041/mhk-20261003.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > (“Daishinku”), UTAC, Hana Semiconductor (Ayutthaya) Co., Ltd, and ASE for ceramic packaging for some of our products.
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- Sintx Technologies, Inc. (SINT) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > (TA&T) through its disposition on February 19, 2025 (see Note 2), which are collectively referred to as “we” or the “Company.” SINTX Technologies is an advanced ceramics company formed in December 1996 that develops and commercializes materials, components, and technologies for medical, industrial, and agribiotech applications.
  https://www.sec.gov/Archives/edgar/data/1269026/000149315226050221/form10-q.htm
- CPS TECHNOLOGIES CORP/DE/ (CPSH) 12 hits, 10-Q filed 2026-11-10 [not checked yet]
  > The Company’s primary advanced material solution is metal-matrix composites (“MMC”) which are a combination of metal and ceramic.
  https://www.sec.gov/Archives/edgar/data/814676/000143774926036016/cpsh20260926_10q.htm
- Compass Diversified Holdings (CODI, CODI-PA, CODI-PB, CODI-PC) 12 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Rimports offers unique lines of wickless candle products including ceramic wax warmers, scented wax cubes, fragrance oils, essential oils, and diffusers.
  https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm
- KENNAMETAL INC (KMT) 12 hits, 10-Q filed 2026-11-04 [not checked yet]
  > INFRASTRUCTURE Our Infrastructure segment produces engineered tungsten carbide and ceramic components, earth-cutting tools, and advanced metallurgical powders, primarily for the Aerospace & Defense, Energy, Earthworks and General Engineering end markets.
  https://www.sec.gov/Archives/edgar/data/55242/000162828026069995/kmt-20260930.htm
- Knowles Corp (KN) 12 hits, 10-Q filed 2026-10-27 [not checked yet]
  > This increase was primarily due to higher shipping volumes, non-recurruing inventory adjustments, higher factory costs, unfavorable product mix, and increased production transfer costs in our ceramic capacitor business.
  https://www.sec.gov/Archives/edgar/data/1587523/000158752326000035/kn-20260930.htm
- AMTECH SYSTEMS INC (ASYS) 11 hits, 10-K filed 2026-12-09 [not checked yet]
  > Our Tensor, Vector, and Challenge product families serve semiconductor devices and wafers, precision optics, ophthalmic lenses, advanced displays, technical ceramics, and flat glass.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- ENERGY FUELS INC (UUUU) 11 hits, 10-Q filed 2026-05-06 [not checked yet]
  > Zirconium is used for fuel rod cladding and reactor components for nuclear power plants, high-temperature parts in jet engines and spacecraft, metal alloys, ceramics, and abrasives and other uses in the medical field and chemical industry.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000021/efr-20260331.htm
- ROGERS CORP (ROG) 10 hits, 10-K filed 2026-02-19 [not checked yet] [weak match]
  > 4 Operating Segments Advanced Electronics Solutions Our AES operating segment designs, develops, manufactures and sells circuit materials, ceramic substrate materials, busbars and cooling solutions for applications in EV/HEV, automotive (e.g., ADAS), aerospace and defense (e.g., antenna systems, communication systems and phased array radar systems), renewable energy (e.g., wind and solar), wireless infrastructure (e.g., power amplifiers, antennas and small cells), mass transit, industrial (e.g., variable frequency drives), connected devices (e.g., mobile internet devices and thermal solutions)...
  https://www.sec.gov/Archives/edgar/data/84748/000008474826000007/rog-20251231.htm
- PATRICK INDUSTRIES INC (PATK) 9 hits, 10-K filed 2026-02-19 [not checked yet] [weak match]
  > patk-20251231 0000076605 2025 FY false 0.0149831 http://xbrl.sec.gov/country/2025#US http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent iso4217:USD xbrli:shares iso4217:USD xbrli:shares patk:plant patk:facility patk:state patk:segment xbrli:pure patk:acquisition patk:day patk:tranche 0000076605 2025-01-01 2025-12-31 0000076605 2025-06-27 0000076605 2026-02-13 0000076605 2025-09-29 2025-12-31 0000076605 2024-01-01 2024-12-31 0000076605 2023-01-01 2023-12-31 0000076605 2025-12-31 0...
  https://www.sec.gov/Archives/edgar/data/76605/000007660526000013/patk-20251231.htm
- SCI Engineered Materials, Inc. (SCIA) 9 hits, 10-K filed 2026-02-17 [not checked yet]
  > We became a full-service manufacturer of high-performance thin film materials, providing a wide selection of metals, ceramics, and alloys for sputtering targets, evaporation sources, and other PVD applications.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm
- XPEL, Inc. (XPEL) 9 hits, 10-Q filed 2026-08-07 [not checked yet]
  > SIGNIFICANT ACCOUNTING POLICIES Nature of Business - The Company is based in San Antonio, Texas and sells, distributes, and installs protective films and coatings, including automotive paint protection film, surface protection film, automotive and commercial/architectural window films and ceramic coatings.
  https://www.sec.gov/Archives/edgar/data/1767258/000176725826000074/xpel-20260630.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); M-tron Industries, Inc. (MPTI); CDT Environmental Technology Investment Holdings Ltd (CDTG); 3M CO (MMM); ARM HOLDINGS PLC /UK (ARM); ARTESIAN RESOURCES CORP (ARTNA, ARTNB); Alphatec Holdings, Inc. (ATEC); COPART INC (CPRT)

## 316L stainless tube, bar and electropolishing

- Shapeways Holdings, Inc. (SHPWQ) 1 hits, 10-K filed 2024-03-28 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1784851/000162828024013659/shpw-20231231.htm

Buyers (they say they purchase it): SOUTHERN COPPER CORP/ (SCCO)

## Purifier absorbent and getter media

No suppliers found.


## Orbital welders, electropolishing and helium leak-test equipment

No suppliers found.


## High-purity distillation, sublimation columns, electropolished cylinders and inert-handling equipment

No suppliers found.


## InP edge-emitting and EML lasers

Largest module bill-of-materials input; OEM-supplied to the assembler.

- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [not checked yet]
  > We manufacture GaAs VCSELs and VCSEL arrays, InP edge-emitting lasers and photodiodes, and specialty glass wafers for the consumer electronics market.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm

## Silicon photonics PICs and DSPs

Core chips placed on the module board.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > axti20261101_10q.htm 0001051627 AXT INC false --12-31 Q3 2026 232 164 0.001 0.001 2,000 2,000 883 883 883 883 8,361 8,229 0.001 0.001 120,000 70,000 65,574 65,574 55,237 55,237 3 0 0 0 0 0 0 0 0 85.5 85.5 85.5 75.0 58.5 39 25 40 32,417 0 0 0 0 0 0 0 0 0 0 4 3 12 1 0 0 0 0 0 4 0 100 100 883,000 883,000 883,000 0.001 1 1 1 2 5 5 0 5 5 1 1 12 0 1 0.25 1 1 1 5 3 5 false false false false Certificates of deposit with original maturities of more than three months. As of September 30, 2026, Tongmei’s noncontrolling interests and redeemable noncontrolling interests totaled approximately 14.5%. AXT rem...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 12 hits, 10-Q filed 2026-11-13 [not checked yet]
  > For all these reasons, Syntec Optics is able to deliver products to our clients that are lighter, smaller, and suitable for cutting edge technology products, including the newly evolving silicon photonics industry.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226051866/form10-q.htm
- GLOBALFOUNDRIES Inc. (GFS) 7 hits, 20-F filed 2026-02-27 [not checked yet]
  > Our portfolio includes six differentiated product lines: power, ultra-low power Complementary Metal-Oxide Semiconductor (“CMOS”), silicon photonics, radio frequency (“RF”), and feature-rich CMOS, and in 2025, we’ve expanded our customizable Intellectual Property (“IP”) offerings and RISC-V expertise, with the acquisition of MIPS Holding, Inc.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- ALLIENT INC (ALNT) 6 hits, 10-K filed 2026-03-05 [not checked yet] [weak match]
  > ALLIENT INC_December 31, 2025 http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent 0000046129 2025 FY P5Y P5Y P3Y P3Y P3Y P3Y http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent P1Y P14Y3M18D P13Y10M24D P10Y7M6D 12497000 http://fasb.org/us-gaap/2025#LongTermDebtNoncurrent P30D http://xbrl.sec.gov/country/2025#US http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http:/...
  https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Co-Packaged Optics 3000-14000 CPO/silicon photonics serve as a conduit for light propagation and leverage the established CMOS ecosystem, encompassing front-end and back-end processes, to realize high-density photonic integrated circuits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > As silicon photonics matures and moves to high-volume-production in the coming years, we expect that our leadership positions in combined electrical and optical test may provide new growth.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [not checked yet] [weak match]
  > jbl-20260831 FALSE 2026 FY 0000898293 http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://xbrl.sec.gov/country/2026#US iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure jbl:year jbl:segment jbl:country 0000898293 2025-09-01 2026-08-31 0000898293 2026-02-28 0000898293 2026-10-20 0000898293 2026-06-01 2026-08-31 0000898293 2026-08-31 0000898293 2025-08-31 0000898293 2024-09-01 2025-08-31 0000898293 2023-09-01 2...
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [not checked yet] [weak match]
  > stm-20251231 False FY 2025 0000932787 http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherOperatingIncomeExpenseNet http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [not checked yet]
  > 18 Table of Contents Demand for our products is influenced by conditions in the semiconductor industry and in the end markets served by our customers, including demand related to generative AI, silicon photonics and power semiconductors such as silicon carbide and gallium nitride.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [not checked yet]
  > Our portfolio also includes silicon photonics, CPO, OCS, and other advanced optical technologies that support evolving AI datacenter architectures.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- ADTRAN Holdings, Inc. (ADTN) 4 hits, 10-K filed 2026-02-26 [not checked yet]
  > In addition, we focus on vertical optical technologies like Silicon Photonics, as well as microelectronics in order to differentiate and fully control the vertical value stack of our solutions.
  https://www.sec.gov/Archives/edgar/data/926282/000119312526073878/adtn-20251231.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 4 hits, 10-K filed 2026-02-20 [not checked yet]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 4 hits, 10-K filed 2026-02-19 [not checked yet]
  > Core EDA Our Core EDA products and solutions are essential in the design and verification of semiconductor chips, including analog, digital, mixed-signal, memory, radio-frequency (“RF”), and silicon photonics, and are widely used across multiple industries including automotive, aerospace and defense, consumer electronics, data centers, industrial, medical, and mobile.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- Lightwave Logic, Inc. (LWLG) 4 hits, 10-Q filed 2026-11-13 [not checked yet]
  > Our Perkinamine® family of EO polymer materials is engineered for integration into silicon photonics (“SiPh”) and other photonic integrated circuit (“PIC”) platforms.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326001485/lwg_10q-093026.htm
- Marvell Technology, Inc. (MRVL) 4 hits, 10-Q filed 2026-12-01 [not checked yet]
  > The merger with Lumentum is expected to offer a highly complementary portfolio spanning leading-edge CMOS, silicon photonics, compound semiconductors, advanced packaging and manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000034/mrvl-20261031.htm

Buyers (they say they purchase it): Infleqtion, Inc. (INFQ, INFQ-WT); Aurora Innovation, Inc. (AUR); JUNIPER NETWORKS INC (JNPR); TERADYNE, INC (TER)

## Precision die bonders, active-alignment and optical test/burn-in equipment

Needed to add module assembly lines.

- UFP TECHNOLOGIES INC (UFPT) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > Marble enhances the Company's adhesives expertise as well as precision die cutting capabilities.
  https://www.sec.gov/Archives/edgar/data/914156/000162828026012816/ufpt-20251231.htm
- LIQUIDMETAL TECHNOLOGIES INC (LQMT) 4 hits, 10-K filed 2026-03-12 [not checked yet]
  > (“Eontec”), a Hong Kong company listed on the Shenzen Stock Exchange engaged in the production of precision die-cast products and the research and development of new materials.
  https://www.sec.gov/Archives/edgar/data/1141240/000143774926007965/lqmt20251231_10k.htm
- MONOGRAM ORTHOPAEDICS INC (MGRM) 4 hits, 10-K filed 2025-03-12 [not checked yet]
  > Van Kirk was General Manager at Dynacast, a leader in precision die casting.
  https://www.sec.gov/Archives/edgar/data/1769759/000141057825000321/mgrm-20241231x10k.htm
- Mingteng International Corp Inc. (MTEN) 2 hits, 20-F filed 2026-04-30 [not checked yet]
  > These systems are used for the production of large, complex, and high-precision die-casting molds.
  https://www.sec.gov/Archives/edgar/data/1948099/000121390026050226/ea0287175-20f_mingteng.htm

## MEMS probe pins and substrates

- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > The high capital investment and other costs associated with the development of MEMS probe cards and the time and high cost of the customer evaluation process represent significant barriers to entry for this type of technology.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm

## Tunable laser and optical measurement instruments

- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [not checked yet]
  > We continue to invest in research and development to develop innovative components and modules for telecommunications networks, such as higher capacity ROADMs and tunable laser and coherent components and transceiver modules needed for long-haul and metro applications.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- Optex Systems Holdings Inc (OPXS) 3 hits, 10-K filed 2024-12-19 [not checked yet]
  > The Company has capital commitments of $0.3 million for the purchase of property and equipment consisting of a significant coating chamber upgrade, a black bond dispensing machine, an air compressor, and an Opotek tunable laser system.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315224050771/form10-k.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28 [not checked yet]
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): Quantum Computing Inc. (QUBT)

## Fiber array units and alignment stages

- Himax Technologies, Inc. (HIMX) 2 hits, 20-F filed 2026-03-27 [not checked yet] [weak match]
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm

## Mass analyzers, plasma torches, detectors and turbo pumps for ICP-MS

Core parts of an ICP-MS.

No suppliers found.


## Certified trace-element and gas calibration standards

Needed to prove ppb accuracy.

- INTERNATIONAL ISOTOPES INC (INIS) 6 hits, 10-K filed 2026-03-31 [not checked yet]
  > In the U.S., the core target market for industrial sources and calibration standards are utilities, mining operations, the U.S.
  https://www.sec.gov/Archives/edgar/data/1038277/000143774926010700/inis20251231_10k.htm
- MP Materials Corp. / DE (MP) 2 hits, 10-K filed 2026-02-26 [not checked yet]
  > Calibration standards were provided by the Mountain Pass Laboratory to insure similar analytical sensitivity for both labs.
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm
- MOSAIC CO (MOS) 1 hits, 10-K filed 2025-03-03 [not checked yet]
  > Current calibration standards for geophysical logging tools are considered adequate, however the initial review of the conversion from the gamma response Date: December 31, 2024 9-2 to %KCl indicates that there may be an opportunity to further refine the calculation in the future to ensure the best estimation of grade possible from this data.
  https://www.sec.gov/Archives/edgar/data/1285785/000161803425000003/a2024belleplainesk1300tr.htm

Buyers (they say they purchase it): 908 Devices Inc. (MASS); LIPELLA PHARMACEUTICALS INC. (LIPO); ANFIELD ENERGY INC. (AEC); IsoEnergy Ltd. (ISOU)

## Tunable diode lasers and cavity ring-down optics

Sensing element of modern trace moisture analyzers.

- MultiSensor AI Holdings, Inc. (MSAI, MSAIW) 3 hits, 10-K filed 2026-03-19 [not checked yet]
  > Hardware Our sensor hardware covers a broad range of the electromagnetic and mechanical spectrums, encompassing visible-light imagers, shortwave, midwave, and longwave infrared imagers, ultraviolet imagers, acoustic imagers, and tunable diode laser emitter-detector pairs for laser absorption spectrometry.
  https://www.sec.gov/Archives/edgar/data/1863990/000110465926032148/msai-20251231x10k.htm

## 4N-5N crude indium from zinc smelting residues

Feed, not the equipment, limits 6N-7N output. Per the parent map record, China makes about 70% of output and 6N indium rose from about $388/kg (Dec 2025) to about $600/kg (Feb 2026).

No suppliers found.


## High-purity quartz and graphite boats and crucibles

Boats and crucibles must not add impurities to 6N-7N metal.

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25 [not checked yet]
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm

Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Multi-zone SCR heater power controllers, thermocouples and recipe controllers

Precise multi-zone gradient control.

- CPS TECHNOLOGIES CORP/DE/ (CPSH) 1 hits, 10-K filed 2024-03-14 [not checked yet]
  > This growth is the result of several factors including emerging high-power applications which demand power controllers such as trains, subways and certain industrial equipment, and cost reductions in power modules which increasingly make variable speed drives cost effective.
  https://www.sec.gov/Archives/edgar/data/814676/000143774924007808/cpsh20231229_10k.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 1 hits, 20-F filed 2026-04-30 [not checked yet]
  > Our low-voltage BCD process technologies offer more features than advanced analog CMOS processes and are well-suited for power and driver semiconductors, such as voltage regulators, battery chargers, power management products, envelope trackers and power controllers in handset RF front-end-modules and audio amplifiers.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm

Buyers (they say they purchase it): MICROPAC INDUSTRIES INC (MPAD)

## Graphite felt insulation and carbon-carbon composites

Insulation layers that set heat loss and the thermal gradient.

No suppliers found.


## Electrodes and DC rectifiers for electrowinning cells

- CLEVELAND-CLIFFS INC. (CLF) 24 hits, 10-Q filed 2026-10-20 [not checked yet] [weak match]
  > clf-20260930 0000764065 12/31 2026 Q3 false 365 xbrli:shares iso4217:USD iso4217:USD xbrli:shares clf:employee xbrli:pure clf:unions clf:segment clf:segments clf:MMBtu utr:MWh clf:Tons 0000764065 2026-01-01 2026-09-30 0000764065 2026-10-20 0000764065 2026-09-30 0000764065 2025-12-31 0000764065 2026-07-01 2026-09-30 0000764065 2025-07-01 2025-09-30 0000764065 2025-01-01 2025-09-30 0000764065 2024-12-31 0000764065 2025-09-30 0000764065 us-gaap:CommonStockMember 2025-12-31 0000764065 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0000764065 us-gaap:RetainedEarningsMember 2025-12-31 0000764065 u...
  https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm
- COMMERCIAL METALS Co (CMC) 15 hits, 10-K filed 2026-10-16 [not checked yet]
  > We depend on ferrous scrap, the primary raw material used by our steel mills, and other inputs such as graphite electrodes and alloys for our steel mill operations.
  https://www.sec.gov/Archives/edgar/data/22444/000002244426000065/cmc-20260831.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 15 hits, 10-Q filed 2026-10-23 [not checked yet] [weak match]
  > gti-20260930 0000931148 12/31 2026 Q3 FALSE 1 1 xbrli:shares iso4217:USD iso4217:USD xbrli:shares gti:majorProductCategory xbrli:pure gti:segment gti:issue 0000931148 2026-01-01 2026-09-30 0000931148 2026-10-16 0000931148 2026-09-30 0000931148 2025-12-31 0000931148 2026-07-01 2026-09-30 0000931148 2025-07-01 2025-09-30 0000931148 2025-01-01 2025-09-30 0000931148 2024-12-31 0000931148 2025-09-30 0000931148 us-gaap:CommonStockMember 2025-12-31 0000931148 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0000931148 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-12-31 0000931148 us-gaap:Ret...
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm
- Enovix Corp (ENVX, ENVXW) 14 hits, 10-Q filed 2026-11-13 [not checked yet] [weak match]
  > For example, the electrodes and separator structure of our battery are different from traditional lithium-ion batteries and therefore could be susceptible to different and unknown failure modes, leading our batteries to fail and cause a safety event in the field, which could further result in the failure of our end customers’ products as well as the loss of life or property. Any safety event in the field, but in particular, one in which the end product failure results in significant loss, could result in severe financial penalties for us, including the loss of revenue, cancellation of supply c...
  https://www.sec.gov/Archives/edgar/data/1828318/000182831826000072/envx-20261004.htm
- Nexalin Technology, Inc. (NXL) 12 hits, 10-K filed 2026-03-25 [not checked yet]
  > This revenue consists of monthly licensing fees and payments for the sale of electrodes and patient cables.
  https://www.sec.gov/Archives/edgar/data/1527352/000182912626002673/nexalintech_10k.htm
- PULSE BIOSCIENCES, INC. (PLSE) 12 hits, 10-Q filed 2026-11-05 [not checked yet]
  > During the year ended December 31, 2025, the Company determined that inventory costs had future economic benefit subsequent to receiving FDA approval, and as such, it began to capitalize inventory for its limited market release of percutaneous electrodes for its Vybrance Percutaneous Electrode System.
  https://www.sec.gov/Archives/edgar/data/1625101/000143774926035267/plse20260930_10q.htm
- Dragonfly Energy Holdings Corp. (DFLI, DFLIW) 9 hits, 10-K filed 2026-03-30 [not checked yet]
  > As a battery charges and discharges, an electrochemical reaction occurs creating a flow of electrical energy between the cathode, electrolyte and anode as the electrodes lose and reacquire electrons.
  https://www.sec.gov/Archives/edgar/data/1847986/000149315226013635/form10-k.htm
- HEALTHY EXTRACTS INC. (HYEX) 8 hits, 10-K filed 2026-04-09 [not checked yet]
  > The brain activation described above is measured by electroencephalographic (EEG) electrodes placed on the surface of the skull overlying the major anatomic lobes of the brain (frontal, parietal, temporal, occipital).
  https://www.sec.gov/Archives/edgar/data/1630176/000109690626000515/hyex-20251231_10k.htm
- LINCOLN ELECTRIC HOLDINGS INC (LECO) 8 hits, 10-Q filed 2025-10-30 [not checked yet]
  > Welding products include arc welding power sources, computer numerical control and plasma cutters, wire feeding systems, robotic welding packages, integrated automation systems, fume extraction equipment, consumable electrodes, fluxes, welding accessories and specialty welding consumables and fabrication.
  https://www.sec.gov/Archives/edgar/data/59527/000005952725000032/leco-20250930x10q.htm
- NATIONAL STEEL CO (SID) 8 hits, 20-F filed 2026-04-30 [not checked yet]
  > Graphite Electrodes In the smelting shop, which is an electric arc furnace, we use graphite electrodes with a diameter of 750mm.
  https://www.sec.gov/Archives/edgar/data/1049659/000129281426002714/sidform20f_2025.htm
- ArcelorMittal (AMSYF, ARCXF, MT) 6 hits, 20-F filed 2026-03-06 [not checked yet]
  > Another commercial agreement in place between Aperam and ArcelorMittal Sourcing has been effective since January 2020 for the sale of electrodes.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- Bioventus Inc. (BVS) 6 hits, 10-K filed 2026-03-05 [not checked yet]
  > TalisMann has a small profile and is attached to the StimRouter lead intraoperatively and pocketed under the skin after the StimRouter lead electrodes are placed near the targeted peripheral nerve.
  https://www.sec.gov/Archives/edgar/data/1665988/000166598826000011/bvs-20251231.htm
- Brainsway Ltd. (BRSYF, BWAY) 6 hits, 20-F filed 2026-04-20 [not checked yet]
  > As with Traditional TMS, Deep TMS is contraindicated for patients with metallic objects or implanted stimulator devices in or near the head, including cochlear implants, deep brain stimulators, other implanted electrodes or stimulators, aneurysm clips or coils, stents, bullet fragments, jewelry, and hair barrettes.
  https://www.sec.gov/Archives/edgar/data/1505065/000117184326002568/f20f_032726.htm
- ClearPoint Neuro, Inc. (CLPT) 6 hits, 10-K filed 2026-03-17 [not checked yet]
  > The primary applications for the ClearPoint system are to target and guide: (a) the insertion of deep brain stimulation electrodes, biopsy needles, and laser catheters; and (b) the infusion of pharmaceuticals into the brain.
  https://www.sec.gov/Archives/edgar/data/1285550/000119312526111231/clpt-20251231.htm
- EDAP TMS SA (FOCL) 6 hits, 10-K filed 2026-03-25 [not checked yet]
  > Going forward, we will continue to service our installed base of ESWL systems by providing consumable electrodes, spare parts and repair services to customers on active service agreements as well as customers purchasing electrodes, parts and services outside of standard service agreements.
  https://www.sec.gov/Archives/edgar/data/1041934/000110465926034528/edap-20251231x10k.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); EASTMAN KODAK CO (KODK); Envoy Medical, Inc. (COCH, COCHW); FIREFLY NEUROSCIENCE, INC. (AIFF); Greenwave Technology Solutions, Inc. (GWAV); NEUROONE MEDICAL TECHNOLOGIES Corp (NMTC); Adagio Medical Holdings, Inc. (ADGM); Inspire Medical Systems, Inc. (INSP)

## Hydrometallurgy plant engineering contractors

- American Well Corp (AMWL) 3 hits, 10-K filed 2026-02-12 [not checked yet]
  > For example, we have certain employees, including our CEO, as well as engineering contractors who are located in these regions.
  https://www.sec.gov/Archives/edgar/data/1393584/000119312526048776/amwl-20251231.htm
- MOBIX LABS, INC (MOBX, MOBXW) 2 hits, 10-Q filed 2024-02-20 [not checked yet]
  > 60 Mobix Labs relies heavily on third-party contractors, including engineering contractors, in its operations, and if they do not perform their tasks effectively, Mobix Labs’ business, financial condition and results of operations will be adversely affected.
  https://www.sec.gov/Archives/edgar/data/1855467/000121390024015301/f10q1223_mobixlabs.htm
- PicoCELA Inc. (PCLA) 2 hits, 20-F filed 2026-02-13 [not checked yet]
  > This office is intended to provide a working space for the two local engineering contractors we engage there.
  https://www.sec.gov/Archives/edgar/data/2018462/000149315226006698/form20-f.htm
- DMC Global Inc. (BOOM) 1 hits, 10-K filed 2026-02-23 [not checked yet]
  > Customer Profile NobelClad’s customers can be divided into three tiers: the product end users (e.g., operators of chemical processing plants, and aluminum smelting plants), the engineering contractors that design and construct plants for end users, and the metal fabricators that manufacture the products or equipment that utilize NobelClad’s metal products.
  https://www.sec.gov/Archives/edgar/data/34067/000003406726000009/boom-20251231.htm
- ENI SPA (E, EIPAF) 1 hits, 20-F filed 2024-04-05 [not checked yet]
  > Tecninco Engineering Contractors Llp (†) Aksai (Kazakhstan) Kazakhstan KZT 29,478,455 EniProgetti SpA 49.00 Eq.
  https://www.sec.gov/Archives/edgar/data/1002242/000155485524000249/e-20231231.htm
- Latch, Inc. (LTCH) 1 hits, 10-K filed 2026-03-31 [not checked yet]
  > The increases were partially offset by (i) a $0.9 million decrease in third-party expense associated with overlapping costs related to the transition of engineering contractors beginning in the second half of 2024 through the first half of 2025, (ii) a $0.8 million decrease in RSU expense, (iii) a $0.8 million decrease in severance costs related to restructuring in 2024, and (iv) a $0.6 million decrease in contract manufacturing cost.
  https://www.sec.gov/Archives/edgar/data/1826000/000182600026000030/lat-20251231.htm
- Nano Nuclear Energy Inc. (NNE) 1 hits, 10-K filed 2025-12-18 [not checked yet]
  > We will work with engineering contractors to obtain an NRC Certificate of Compliance under 10 CFR 71 for our transportation packages.
  https://www.sec.gov/Archives/edgar/data/1923891/000149315225028285/form10-k.htm

Buyers (they say they purchase it): Oklo Inc. (OKLO); ServiceTitan, Inc. (TTAN); AIRGAIN INC (AIRG); EMX Royalty Corp (EMX); DEEP FISSION, INC. (FISN); Elemental Royalty Corp (ELE); SOUTHERN COPPER CORP/ (SCCO); VISTA GOLD CORP (VGZ)

## MFC sensors, micro-valves, ceramics and UHP valves/fittings

Existing node in ai-chips chain; shared input

No suppliers found.


## Lasers, photodetectors, spectrometers and precision optics for the sensor heads

Standard industrial components. No scarcity found.

- LENSAR, Inc. (LNSR) 19 hits, 10-Q filed 2026-11-10 [not checked yet]
  > Our Systems are ophthalmic surgical lasers indicated for the creation of anterior capsulotomies, use in patients undergoing surgery requiring laser-assisted fragmentation of the cataractous lens, and for creating cuts/incisions in the cornea.
  https://www.sec.gov/Archives/edgar/data/1320350/000119312526455586/lnsr-20260930.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > This includes micro-LED, laser diodes, edge emitting lasers and vertical cavity surface emitting lasers (“VCSELs”).
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > In the U.S., at its corporate headquarters and manufacturing facilities in Sugar Land, Texas, the Company primarily manufactures lasers and laser components as well as certain of its data center transceivers and performs research and development activities for laser component and optical module products and certain data center transceiver products.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > axti20261101_10q.htm 0001051627 AXT INC false --12-31 Q3 2026 232 164 0.001 0.001 2,000 2,000 883 883 883 883 8,361 8,229 0.001 0.001 120,000 70,000 65,574 65,574 55,237 55,237 3 0 0 0 0 0 0 0 0 85.5 85.5 85.5 75.0 58.5 39 25 40 32,417 0 0 0 0 0 0 0 0 0 0 4 3 12 1 0 0 0 0 0 4 0 100 100 883,000 883,000 883,000 0.001 1 1 1 2 5 5 0 5 5 1 1 12 0 1 0.25 1 1 1 5 3 5 false false false false Certificates of deposit with original maturities of more than three months. As of September 30, 2026, Tongmei’s noncontrolling interests and redeemable noncontrolling interests totaled approximately 14.5%. AXT rem...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Cytek Biosciences, Inc. (CTKB) 15 hits, 10-Q filed 2026-11-04 [not checked yet]
  > (“Cytek” or the “Company”) is a leading cell analysis solutions company advancing the next generation of cell analysis tools with its novel technical approach of leveraging the full spectrum of fluorescence signatures from multiple lasers to distinguish fluorescent tags on single cells (“Full Spectrum Profiling ™ ” or “FSP ® ” technology).
  https://www.sec.gov/Archives/edgar/data/1831915/000162828026070259/ctkb-20260930.htm
- IPG PHOTONICS CORP (IPGP) 15 hits, 10-Q filed 2026-11-03 [not checked yet] [weak match]
  > ipgp-20260930 FALSE Q3 2026 12/31 0001111928 P3M P1Y P1Y P1Y P1Y P3M P1Y P1Y P1Y P1Y P3M P1Y P1Y P1Y P1Y P1Y 256 473 xbrli:shares iso4217:USD iso4217:USD xbrli:shares ipgp:category xbrli:pure iso4217:EUR iso4217:USD iso4217:EUR ipgp:claim ipgp:patent ipgp:segment 0001111928 2026-01-01 2026-09-30 0001111928 2026-11-02 0001111928 2026-09-30 0001111928 2025-12-31 0001111928 2026-07-01 2026-09-30 0001111928 2025-07-01 2025-09-30 0001111928 2025-01-01 2025-09-30 0001111928 2024-12-31 0001111928 2025-09-30 0001111928 us-gaap:CommonStockMember 2026-06-30 0001111928 us-gaap:TreasuryStockCommonMember 2...
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm
- Nuburu, Inc. (BURU, BURUW) 15 hits, 10-Q filed 2026-11-23 [not checked yet] [weak match]
  > 10-Q Q3 false 0001814215 --12-31 0.200 0.200 0.200 0.025 http://www.nuburu.net/20260930#GainLossOnImpairmentOfInventoriesPropertyAndEquipmentAndOperatingLeaseRightOfUseAsset http://www.nuburu.net/20260930#GainLossOnImpairmentOfInventoriesPropertyAndEquipmentAndOperatingLeaseRightOfUseAsset http://www.nuburu.net/20260930#GainLossOnImpairmentOfInventoriesPropertyAndEquipmentAndOperatingLeaseRightOfUseAsset http://fasb.org/us-gaap/2026#EurodollarMember http://fasb.org/us-gaap/2026#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2026#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- Lumentum Holdings Inc. (LITE) 14 hits, 10-K filed 2026-08-17 [not checked yet]
  > This includes optical modules, optical circuit switches, and industrial lasers such as short-pulse solid-state lasers and kilowatt-class fiber lasers.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- AEye, Inc. (LIDR) 12 hits, 10-Q filed 2026-11-06 [not checked yet]
  > In addition, the rapid build-out of data centers to support artificial intelligence workloads has substantially increased demand for semiconductors, memory, lasers, optical and photonic components, and other inputs that we and our contract manufacturers also require.
  https://www.sec.gov/Archives/edgar/data/1818644/000143774926035565/lidr20260930_10q.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [not checked yet]
  > The Company provides advanced optical packaging and precision optical, electro-mechanical and electronic manufacturing services to original equipment manufacturers of complex products, such as optical communication components, modules and sub-systems, automotive components, industrial lasers, medical devices and sensors.
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- Nautilus Biotechnology, Inc. (NAUT) 12 hits, 10-Q filed 2026-10-27 [not checked yet]
  > In connection with our Nautilus Voyager p latform, we may utilize long lead time instrument system components, such as cameras and lasers, and as a result, it may impact our ability to consistently source such components.
  https://www.sec.gov/Archives/edgar/data/1808805/000180880526000052/naut-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 11 hits, 10-K filed 2026-02-23 [not checked yet]
  > Laser Sources Diode, Diode-pumped solid-state lasers and CO2 lasers.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm
- COHERENT CORP. (COHR) 9 hits, 10-Q filed 2026-11-04 [not checked yet]
  > This segment sells primarily into the industrial market, which includes lasers, systems, optics, components and materials for semiconductor and display capital equipment, precision manufacturing, life sciences, consumer electronics, scientific research and automotive and market applications.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm
- IRIDEX CORP (IRIX) 9 hits, 10-K filed 2026-04-02 [not checked yet]
  > These systems are ideal for multispecialty practices because these lasers also can be used to treat glaucoma, i.e., single-spot laser trabeculoplasty using MicroPulse technology, iridotomy, and iridectomy using the IQ lasers; and pattern scanning laser trabeculoplasty (“PSLT”) using the PASCAL laser system.
  https://www.sec.gov/Archives/edgar/data/1006045/000119312526140194/irix-20260103.htm
- ASP Isotopes Inc. (ASPI) 8 hits, 10-K filed 2026-04-10 [not checked yet]
  > The resonant absorption of light for an isotope is dependent upon its mass and certain hyperfine interactions between electrons and the nucleus, allowing finely tuned lasers to interact with only one isotope.
  https://www.sec.gov/Archives/edgar/data/1921865/000119312526151294/aspi-20251231.htm

Buyers (they say they purchase it): L3HARRIS TECHNOLOGIES, INC. /DE/ (LHX); COMCAST CORP (CCZ, CMCSA); Hesai Group (HSAI, HSIGF); SEMTECH CORP (SMTC); Bausch & Lomb Corp (BLCO); Quantinuum Inc. (QNT); Venus Concept Inc. (VERO); BOXABL Inc. (BXBL)

## Quartz fusion furnaces and glass-working lathes

No suppliers found.


## Micro-hole drilling and laser/EDM machines for showerheads

No suppliers found.


## Precision cast and machined pump rotors and housings

Screw and claw rotors need precision casting and grinding.

- DPC Holdings PLC (DPC) 2 hits, 10-Q filed 2026-11-12 [not checked yet]
  > The segment manufactures complex, highly engineered precision cast components and superalloys which are primarily used in the IGT end market with some elements of Aerospace.
  https://www.sec.gov/Archives/edgar/data/2107018/000110465926125870/dpc-20260927x10q.htm
- LIQUIDMETAL TECHNOLOGIES INC (LQMT) 2 hits, 10-K/A filed 2024-11-21 [not checked yet]
  > 10.4 Common Stock Purchase Warrant, dated June 1, 2012, issued to Visser Precision Cast, LLC.
  https://www.sec.gov/Archives/edgar/data/1141240/000143774924035959/lqmt20231231_10ka.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28 [not checked yet]
  > Additionally, our ARfusion ® technology (acquired in 2021 from Swiss company Interglass Technology) combines precision cast lens fabrication tools with functional metamaterials and volume holograms, to provide AR wearable developers with a platform for seamlessly integrating smart technologies into thin lightweight prescription glasses.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): AMPCO PITTSBURGH CORP (AP)

## Burners, plasma sources and ceramic/coated corrosion-resistant parts

Core parts of burn-wet and plasma abatement units.

- ASTEC INDUSTRIES INC (ASTE) 12 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > aste-20260930 0000792987 --12-31 false 2026 Q3 xbrli:shares iso4217:USD iso4217:USD xbrli:shares aste:segment xbrli:pure iso4217:BRL 0000792987 2026-01-01 2026-09-30 0000792987 2026-10-30 0000792987 2026-09-30 0000792987 2025-12-31 0000792987 2026-07-01 2026-09-30 0000792987 2025-07-01 2025-09-30 0000792987 2025-01-01 2025-09-30 0000792987 2024-12-31 0000792987 2025-09-30 0000792987 us-gaap:CommonStockMember 2025-12-31 0000792987 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0000792987 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-12-31 0000792987 us-gaap:DeferredCompensationShareB...
  https://www.sec.gov/Archives/edgar/data/792987/000079298726000055/aste-20260930.htm
- GRUPO SIMEC, S.A.B. de C.V. (SIM) 6 hits, 20-F filed 2026-07-31 [not checked yet]
  > In the rolling mills, the billet is reheated in a walking beam furnace with preheating burners, passed through a rolling mill for size reduction and conformed into final sections and sizes.
  https://www.sec.gov/Archives/edgar/data/887153/000121390026083889/ea0299895-20f_grupo.htm
- Graham Holdings Co (GHC) 6 hits, 10-K filed 2026-02-25 [not checked yet]
  > 12 Forney Corporation Forney Corporation (Forney) is a global supplier of burners, igniters, dampers, and controls for combustion processes in electric utility and industrial applications.
  https://www.sec.gov/Archives/edgar/data/104889/000162828026011405/ghc-20251231.htm
- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31 [not checked yet]
  > All revamped furnaces include low-NOx emission burners and new varnishing lines for pipes are using water-based products to minimize VOC emissions.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- YPF SOCIEDAD ANONIMA (YPF) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > The management of other atmospheric emissions is focused on minimizing them through monitoring and increasing the efficiency of the burners.
  https://www.sec.gov/Archives/edgar/data/904851/000119312526126363/d95578d20f.htm
- BERKSHIRE HATHAWAY ENERGY CO (no ticker) 5 hits, 10-K filed 2025-02-24 [not checked yet]
  > The EPA's final action on the Wyoming SIP in 2014 approved the state's plan to have PacifiCorp install low-NO x burners at Naughton Units 1 and 2, SCR controls at Naughton Unit 3 by December 2014, SCR controls at Jim Bridger Units 1 through 4 between 2015 and 2022, and low-NO x burners at Dave Johnston Unit 4.
  https://www.sec.gov/Archives/edgar/data/1081316/000108131625000004/bhe-20241231.htm
- ClearSign Technologies Corp (CLIR) 5 hits, 10-K filed 2026-03-31 [not checked yet]
  > These current industry-standard air pollution control technologies include selective catalytic reduction devices (“SCRs”), low- and ultra-low NOx burners, external flue gas recirculation systems and other similar technologies.
  https://www.sec.gov/Archives/edgar/data/1434524/000110465926037699/clir-20251231x10k.htm
- EAGLE MATERIALS INC (EXP) 5 hits, 10-K filed 2026-05-19 [not checked yet]
  > We reached an agreement with the EPA in July 2024 to install additional NOx controls (low NOx burners) at our Nevada cement facility, which requires certain capital expenditures and may impact operating costs.
  https://www.sec.gov/Archives/edgar/data/918646/000119312526230979/exp-20260331.htm
- MEXICAN PETROLEUM (no ticker) 5 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > ck0000932782-20251231 International Financial Reporting Standards MX MX 0000932782 FY false P1Y P1Y P1Y iso4217:USD iso4217:MXN xbrli:pure iso4217:MXN iso4217:USD ck0000932782:segment ck0000932782:customer iso4217:USD ck0000932782:uSDPerBbl iso4217:MXN iso4217:EUR iso4217:MXN iso4217:GBP iso4217:MXN iso4217:JPY iso4217:CHF iso4217:MXN iso4217:CHF iso4217:USD iso4217:MXN iso4217:USD utr:bbl iso4217:USD utr:Mcf utr:bbl ck0000932782:millionsPerDay ck0000932782:serie ck0000932782:installment iso4217:EUR iso4217:JPY iso4217:MXN iso4217:MXV ck0000932782:agreement ck0000932782:derivativeInstrument ck...
  https://www.sec.gov/Archives/edgar/data/932782/000093278226000006/ck0000932782-20251231.htm
- CAMECO CORP (CCJ) 4 hits, 40-F filed 2026-03-19 [not checked yet]
  > During the winter, we heat the fresh air necessary to ventilate the underground workings using propane-fired burners.
  https://www.sec.gov/Archives/edgar/data/1009001/000119312526116229/d34605dex991.htm
- Li Bang International Corp Inc. (LBGJ) 4 hits, 20-F filed 2026-11-13 [not checked yet]
  > Property, plants and equipment - Intellectual Property.” Raw Materials The raw materials of our products are mainly steel plates; some equipment such as meat grinders, vegetable cutters, etc., and some parts such as electric heaters, stove burners, etc., must be purchased externally.
  https://www.sec.gov/Archives/edgar/data/1896425/000149315226051829/form20-f.htm
- PROFIRE ENERGY INC (PFIE) 4 hits, 10-Q filed 2024-11-06 [not checked yet]
  > In addition, without a burner-management system, burners often operate for longer durations, frequently with lower efficiency, resulting in increased equipment fatigue and greater expense related to fuel consumption.
  https://www.sec.gov/Archives/edgar/data/1289636/000128963624000044/pfie-20240930.htm
- TANTECH HOLDINGS LTD (TANH) 4 hits, 20-F filed 2025-05-15 [not checked yet]
  > 46 Table of Contents BBQ Charcoal Products We sell pressed and formed charcoal briquettes for use in grills, incense burners, and other applications for which the primary purpose of the charcoal is burning for heat or fuel.
  https://www.sec.gov/Archives/edgar/data/1588084/000147793225003802/tanh_20f.htm
- UNITED STATES STEEL CORP (X) 4 hits, 10-K filed 2025-01-31 [not checked yet]
  > Steel installed low NOx burners on three furnaces at Minntac and is currently obligated to install low NOx burners on the two other furnaces at Minntac pursuant to existing agreements and permits, the rule would require the installation of a low NOx burner on the one furnace at Keetac for which U.
  https://www.sec.gov/Archives/edgar/data/1163302/000116330225000018/x-20241231.htm
- WESTINGHOUSE AIR BRAKE TECHNOLOGIES CORP (WAB) 4 hits, 10-K filed 2026-02-13 [not checked yet] [weak match]
  > wab-20251231 0000943452 2025 FY FALSE http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#NonoperatingIncomeExpense http://fasb.org/us-gaap/2025#BaseRateMember http://fasb.org/us-gaap/2025#BaseRateMember http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://...
  https://www.sec.gov/Archives/edgar/data/943452/000162828026008067/wab-20251231.htm

Buyers (they say they purchase it): Recon Technology, Ltd (RCON); Vistra Corp. (VST); ALBEMARLE CORP (ALB, ALB-PA); FIDUS INVESTMENT Corp (FDUS); NIOCORP DEVELOPMENTS LTD (NB, NIOBW); PERUSAHAAN PERSEROAN PERSERO PT TELEKOMUNIKASI INDONESIA TBK (TLK); VISTA GOLD CORP (VGZ)

## Dry-bed adsorbent media for arsine and phosphine (metal-oxide based)

Consumed media that locks arsenic and phosphorus as solids.

- LG Display Co., Ltd. (LPL) 6 hits, 20-F filed 2026-04-28 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1290109/000119312526183413/lpl-20251231.htm
- Electrovaya Inc. (ELVA) 2 hits, 40-F filed 2024-12-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1844450/000165495424015904/elva_ex991.htm
- SES AI Corp (SES, SESCW) 2 hits, 10-K filed 2025-02-28 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1819142/000181914225000017/ses-20241231x10k.htm

## Electric motors and drives for dry pumps

Standard industrial motors.

- Compass Diversified Holdings (CODI, CODI-PA, CODI-PB, CODI-PC) 26 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Arnold engineers solutions for and produces high performance permanent magnets (PMAG), stators, rotors and full electric motors (Ramco), precision foil products (Precision Thin Metals), and flexible magnets (Flexmag™) that are mission critical in motors, generators, sensors and other systems and components.
  https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm
- TransDigm Group INC (TDG) 18 hits, 10-K filed 2026-11-10 [not checked yet] [weak match]
  > Major product offerings include mechanical/electromechanical actuators and controls, ignition systems and engine technology, specialized pumps and valves, power conditioning devices, specialized AC/DC electric motors and generators, batteries and chargers, databus and power controls, advanced sensor products, switches and relay panels, high performance hoists, winches and lifting devices, cargo loading, handling and delivery systems, brazing alloys and specialty metal components, electronic components used in the generation, amplification, transmission and reception of microwave signals, and s...
  https://www.sec.gov/Archives/edgar/data/1260221/000126022126000077/tdg-20260930.htm
- MP Materials Corp. / DE (MP) 16 hits, 10-Q filed 2026-11-06 [not checked yet]
  > Certain rare earth elements (“REE”) serve as critical inputs for the rare earth magnets inside the electric motors and generators powering carbon-reducing technologies such as hybrid and electric vehicles, advanced electronics, aerospace and defense systems, energy products, robotics and many other high-growth, advanced technologies.
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm
- Array Technologies, Inc. (ARRY) 15 hits, 10-Q filed 2026-11-09 [not checked yet]
  > Our product costs are affected by: (i) the underlying cost of raw materials, including steel and aluminum; (ii) component costs, including electric motors and gearboxes; (iii) technological innovation; and (iv) economies of scale and improvements in production processes and automation.
  https://www.sec.gov/Archives/edgar/data/1820721/000162828026072048/arry-20260930.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT) 14 hits, 10-K filed 2026-03-06 [not checked yet]
  > Companies holding patents or other intellectual property rights relating to batteries, electric motors or electronic power management systems may bring suits alleging infringement by our battery products of such rights or otherwise asserting their rights and seeking licenses.
  https://www.sec.gov/Archives/edgar/data/1899287/000189928726000015/ampx-20251231.htm
- Enovix Corp (ENVX, ENVXW) 14 hits, 10-Q filed 2026-11-13 [not checked yet]
  > Companies holding patents or other intellectual property rights relating to batteries, electric motors or electronic power management systems may bring suits alleging infringement of such rights or otherwise asserting their rights and seeking licenses.
  https://www.sec.gov/Archives/edgar/data/1828318/000182831826000072/envx-20261004.htm
- ALLIANCE RESOURCE PARTNERS LP (ARLP) 12 hits, 10-Q filed 2026-11-06 [not checked yet]
  > Infinitum is a Texas-based startup developer and manufacturer of electric motors featuring printed circuit board stators.
  https://www.sec.gov/Archives/edgar/data/1086600/000110465926123864/arlp-20260930x10q.htm
- FTC Solar, Inc. (FTCI) 12 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Our product costs are affected by the underlying cost of raw materials procured by Alpha Steel and our other contract manufacturing partners, including steel and aluminum; component costs, including electric motors and gearboxes; technological innovation in manufacturing processes; and our ability to achieve economies of scale resulting in lower component costs.
  https://www.sec.gov/Archives/edgar/data/1828161/000119312526446333/ftci-20260930.htm
- MAGNA INTERNATIONAL INC (MGA) 12 hits, 40-F filed 2026-03-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/749098/000119312526128771/d20215dex9911.pdf
- REGAL REXNORD CORP (RRX) 9 hits, 10-K filed 2026-02-20 [not checked yet]
  > The Company’s electric motors and air moving subsystems provide the power to create motion.
  https://www.sec.gov/Archives/edgar/data/82811/000008281126000054/rbc-20251231.htm
- EvoAir Holdings Inc. (EVOH) 8 hits, 10-K filed 2026-10-14 [not checked yet]
  > It also offers electronic components, mounting machines, welding equipment, PCs and tablets, projectors, batteries, electric motors, electronic components, electronic materials, semiconductors and LCD panels.
  https://www.sec.gov/Archives/edgar/data/1700844/000149315226046942/form10-k.htm
- Nikola Corp (NKLA) 7 hits, 10-K filed 2025-10-09 [not checked yet]
  > Nikola's Class 8 FCEV - Nikola Tre FCEV trucks use hydrogen fuel cells on-board to convert hydrogen into electricity supplying power to both the electric motors to propel the truck or to charge the high voltage battery.
  https://www.sec.gov/Archives/edgar/data/1731289/000173128925000065/nkla-20241231.htm
- Unusual Machines, Inc. (UMAC) 7 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Rotor Lab is an Australian developer and manufacturer of electric motors and propulsion systems for unmanned aerial systems (“UAS”).
  https://www.sec.gov/Archives/edgar/data/1956955/000168316826008349/umac_i10q-093026.htm
- CBAK Energy Technology, Inc. (CBAT) 6 hits, 10-K filed 2026-03-31 [not checked yet]
  > These highly engineered products are strategically targeted for deployment across the following primary sectors: ● Electric vehicles (“EV”), such as electric cars, electric buses, hybrid electric cars and buses; ● Light electric vehicles (“LEV”), such as electric bicycles, electric motors, electric tricycles and smaller-sized electric cars; and ● Energy storage including but not limited to residential energy supply & uninterruptible power supply application, and other high-power applications.
  https://www.sec.gov/Archives/edgar/data/1117171/000121390026036952/ea0283349-10k_cbak.htm
- COLUMBUS MCKINNON CORP (CMCO) 6 hits, 10-K filed 2026-06-08 [not checked yet]
  > Raw Materials and Components Our principal raw material and component purchases (excluding the Kito Crosby Acquisition) aggregated to approximately $428,173,000 in fiscal 2026 (or 51% of Cost of products sold in fiscal 2026) and included steel, consisting of rod, wire, bar, structural, and other forms of steel; electric motors; bearings; gear reducers; castings; steel and aluminum enclosures and wire harnesses; electro-mechanical components; and standard variable drives.
  https://www.sec.gov/Archives/edgar/data/1005229/000100522926000022/cmco-20260331.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); AURA SYSTEMS INC (AUSI); Kingfish Holding Corp (no ticker); New Horizon Aircraft Ltd. (HOVR, HOVRW); ASIA PACIFIC WIRE & CABLE CORP LTD (APWC); CEMENTOS PACASMAYO SAA (CPAC); DELTA AIR LINES, INC. (DAL); SPRUCE POWER HOLDING CORP (SPRU)

## Precision rotor grinding and machining centers

Needed to expand dry-pump rotor output.

- HURCO COMPANIES INC (HURC) 12 hits, 10-Q filed 2026-09-04 [not checked yet]
  > ​ We design, manufacture, and sell computerized (i.e., Computer Numeric Control (“CNC”)) machine tools, consisting primarily of vertical machining centers (mills) and turning centers (lathes), to companies in the metal cutting industry through a worldwide sales, service, and distribution network.
  https://www.sec.gov/Archives/edgar/data/315374/000110465926105453/hurc-20260731x10q.htm
- TECHPRECISION CORP (TPCS) 7 hits, 10-K filed 2026-06-25 [not checked yet]
  > Our capabilities include 100+ ton crane capacity, 35 feet under hook, weld positioners up to 50-ton, 400+ approved weld procedures, multiple weld cells, stress relief ovens, blast rooms, and multiple precision machining centers.
  https://www.sec.gov/Archives/edgar/data/1328792/000110465926077758/tpcs-20260331x10k.htm
- Mingteng International Corp Inc. (MTEN) 6 hits, 20-F filed 2026-04-30 [not checked yet]
  > The new facility is equipped with multiple high-precision computer numerical control (CNC) machining centers, advanced electrical discharge machining and wire-cutting equipment, a 50-ton overhead crane, and a large-tonnage clamping system for die-casting molds.
  https://www.sec.gov/Archives/edgar/data/1948099/000121390026050226/ea0287175-20f_mingteng.htm
- GRAHAM CORP (GHM) 5 hits, 10-K filed 2026-06-08 [not checked yet]
  > • Investments in production capacity and capabilities at our Arvada, CO facility, including the addition of new CNC machining centers, a liquid nitrogen test stand, and supporting infrastructure to increase throughput and meet accelerating Space customer schedules.
  https://www.sec.gov/Archives/edgar/data/716314/000119312526260688/ghm-20260331.htm
- Huachen AI Parking Management Technology Holding Co., Ltd (HCAI) 1 hits, 20-F filed 2025-05-15 [not checked yet]
  > 79 Manufacturing Facilities As of the date of this annual report, the Operating Subsidiaries own laser cutting machines, garage steel production lines, gantry machining centers, cranes, and computer numerical control lathe machines, which are used to produce structural steel components, structural components of cubic parking equipment, load carrying components, transmission components, etc.
  https://www.sec.gov/Archives/edgar/data/1958399/000121390025044209/ea0241476-20f_huachen.htm

## High-purity fused-quartz tubing, ampoules and boats

Contact ware that holds the P or As during sublimation.

No suppliers found.


## Custom vacuum multi-zone furnaces and zone refiners

Needed to add 6N to 7N purification lines.

No suppliers found.


## Large high-pressure steel vessel forgings and wire-winding

Forms the CIP vessel.

- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- TRIMAS CORP (TRS) 5 hits, 10-K filed 2026-03-02 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/842633/000084263326000012/trs-20251231.htm
- EQT Corp (EQT) 2 hits, 10-K filed 2026-02-18 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/33213/000003321326000018/eqt-20251231.htm
- NOV Inc. (NOV) 1 hits, 10-K filed 2024-02-14 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1021860/000095017024015145/nov-20231231.htm

Buyers (they say they purchase it): Equitrans Midstream Corp (EQTNP)

## Vacuum distillation/sublimation and zone-purification equipment with clean inert-gas packaging

No suppliers found.


## PFPE pump oils and greases for corrosive service

No suppliers found.


## Pump assembly and helium-leak test equipment

- TANDEM DIABETES CARE INC (TNDM) 24 hits, 10-Q filed 2026-11-05 [not checked yet]
  > Although we operate in multiple locations, most of our current operations are still conducted in San Diego, California, including our final pump assembly, some manufacturing processes, and the majority of our research and development, management, and administrative functions.
  https://www.sec.gov/Archives/edgar/data/1438133/000143813326000144/tndm-20260930.htm
- GENUINE PARTS CO (GPC) 2 hits, 10-K filed 2025-02-21 [not checked yet]
  > We also provide a wide range of services and repairs such as gearbox and fluid power assembly and repair, process pump assembly and repair, drive shaft repair, electrical panel assembly and repair, and hose and gasket manufacture and assembly.
  https://www.sec.gov/Archives/edgar/data/40987/000004098725000026/gpc-20241231.htm
- GRAHAM CORP (GHM) 2 hits, 10-Q filed 2024-08-07 [not checked yet]
  > Subsequent to the end of the quarter, we were awarded a contract to provide the cryogenic thermal conditioning pumps for engine startup on a space launch vehicle and a contract to provide the MK19 Air Turbine Pump assembly for the Columbia-class submarine, which is a new program for us.
  https://www.sec.gov/Archives/edgar/data/716314/000095017024092280/ghm-20240630.htm
- Picard Medical, Inc. (PMI) 2 hits, 10-K filed 2026-03-30 [not checked yet]
  > These systems generate true pulsatile flow using a redundant pneumatic pump assembly, restoring full hemodynamics and giving patients time to stabilize, recover, and ultimately receive a heart transplant.
  https://www.sec.gov/Archives/edgar/data/2030617/000143774926010133/pmi20251231_10k.htm
- STAK Inc. (STAK) 2 hits, 20-F filed 2026-10-21 [not checked yet]
  > Rear Protection: Material 120×70 rectangular tube welded, Cross-sectional dimension: 120mm×70mm, Height from Ground: 480mm 45 19 Oil Field Liquid Nitrogen Pump Assembly Equipment Exterior: Cold-rolled steel plate, interior aluminum alloy plate, insulated with fire-resistant material in between.
  https://www.sec.gov/Archives/edgar/data/2002453/000149315226047890/form20-f.htm
- 5E Advanced Materials, Inc. (FEAM, FEAV) 1 hits, 10-K filed 2026-09-17 [not checked yet] [weak match]
  > EX-96.1 17 feam-ex96_1.htm EX-96.1 EX-96.1 Exhibit 96.1 Preliminary Feasibility Study & Technical Report Summary 5E Advanced Materials Fort Cady Project Report Date SEPTEMBER 17, 2026 Report Effective Date JUNE 30, 2026 1 Signature Page List of Qualified Persons Section(s) Date Alan E. White, P. E., Miocene, Inc. 12, 13 and 18 (18.1.5 through 18.1.8) September 17, 2026 /s/ Alan E. White Kevin Martina, P.Eng., Fluor Enterprises, Inc. 10, 14 and 18 (18.1.1 through 18.1.4, 18.1.9 and 18.2) September 17, 2026 /s/ Kevin Martina Martin Roth, P.G., Geomega, Inc. 7.3 September 17, 2026 /s/ Martin Roth...
  https://www.sec.gov/Archives/edgar/data/1888654/000119312526394541/feam-ex96_1.htm

Buyers (they say they purchase it): Greenland Technologies Holding Corp. (GTEC)

## High-pressure pumps, intensifiers and valves

Needed to reach 100-200 MPa.

- Consolidated Water Co. Ltd. (CWCO) 6 hits, 10-K filed 2026-03-16 [not checked yet]
  > ​ The high-pressure pumps at our Windsor and Blue Hills plants in The Bahamas are powered by diesel engines.
  https://www.sec.gov/Archives/edgar/data/928340/000110465926028587/cwco-20251231x10k.htm
- FORUM ENERGY TECHNOLOGIES, INC. (FET) 6 hits, 10-K filed 2026-02-27 [not checked yet]
  > We provide a broad range of high-pressure pumps and flow equipment used by pressure pumping companies during stimulation (principally plug and perforation activity), intervention and flowback processes.
  https://www.sec.gov/Archives/edgar/data/1401257/000140125726000015/fet-20251231.htm
- Ingersoll Rand Inc. (IR) 6 hits, 10-K filed 2026-02-17 [not checked yet]
  > Its high-pressure pumps are mainly focused on attractive end markets including water, wastewater, food and beverage, pharmaceuticals, general industrial, and chemicals.
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- Energy Recovery, Inc. (ERII) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > This results in a more efficient process as the size of the high-pressure pumps are greatly reduced, no longer needed to be sized for full membrane feed flow, and are now re-sized for the permeate flow, thus reducing the energy usage by up to 60% , compared to a system without energy recovery devices.
  https://www.sec.gov/Archives/edgar/data/1421517/000142151726000022/erii-20251231.htm
- DENISON MINES CORP. (DNN) 2 hits, 40-F filed 2025-03-28 [not checked yet]
  > In 2017 and 2018, development of the re-tooled SABRE program continued with engineering of larger diameter mining pipes, procurement of high-pressure pumps and a tendering process to contract drilling equipment and labour for a further mining test.
  https://www.sec.gov/Archives/edgar/data/1063259/000110465925029414/dnn-20241231xex99d1.htm
- MAMMOTH ENERGY SERVICES, INC. (TUSK) 2 hits, 10-K filed 2025-03-07 [not checked yet]
  > All of our fracturing units and high-pressure pumps are manufactured to our specifications to enhance the performance and durability of our equipment and meet our customers’ needs.
  https://www.sec.gov/Archives/edgar/data/1679268/000167926825000009/tusk-20241231.htm
- Sonendo, Inc. (SONX) 2 hits, 10-K filed 2025-03-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1407973/000095017025045214/sonx-20241231.htm
- MOSAIC CO (MOS) 1 hits, 10-K filed 2026-02-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/a2025esterhazysk1300tech.htm

Buyers (they say they purchase it): APEX Global Solutions Ltd (APEX)

## Heavy vessel fabrication and machining shops

Needed to build more presses.

- INNOVATE Corp. (VATE) 6 hits, 10-K filed 2026-03-26 [not checked yet] [weak match]
  > vate-20251231 false 2025 FY 0001006837 true 1 1 1 1 1 1 1 1 1 5 5 5 5 5 5 5 5 5 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent...
  https://www.sec.gov/Archives/edgar/data/1006837/000100683726000014/vate-20251231.htm

Buyers (they say they purchase it): ARGAN INC (AGX)

## Fused-quartz liners and ampoules

Liner inside the pressure vessel

No suppliers found.


## Heavy forging presses, welding and certified-vessel fabrication

Needed to expand vessel output; makers not identified

- NUSCALE POWER Corp (SMR) 3 hits, 10-Q filed 2026-11-05 [not checked yet]
  > This LLM from Doosan includes raw materials required for heavy forging, steam generator tubes and weld material, as well as manufacturing costs to melt, apply heat treatment and machine the raw materials.
  https://www.sec.gov/Archives/edgar/data/1822966/000182296626000091/smr-20260930.htm

## Lithium niobate on insulator (LNOI) wafers

Starting substrate for TFLN modulators

- Qorvo, Inc. (QRVO) 6 hits, 10-K filed 2026-05-08 [not checked yet]
  > In our acoustic filter manufacturing operations, raw materials include silicon, lithium niobate and lithium tantalate.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [not checked yet]
  > Competing nonlinear photonic material systems include lithium niobate, aluminum nitride, barium titanate, and other emerging materials.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- EMCORE CORP (EMKR) 2 hits, 10-K filed 2023-12-27 [not checked yet]
  > Our operations include wafer fabrication (lithium niobate and quartz), device design and production, fiber optic module and subsystem design and manufacture, and PIC-based and QMEMS-based component design and manufacture.
  https://www.sec.gov/Archives/edgar/data/808326/000080832623000031/emkr-20230930.htm
- Quantum Computing Inc. (QUBT) 2 hits, 10-Q filed 2026-11-09 [not checked yet]
  > NHanced strengthens QCi’s production infrastructure for nanophotonics and thin-film lithium niobate (“TFLN”) technologies while increasing production capacity, operational flexibility and U.S.-based manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [not checked yet]
  > On July 29, 2025, Old Xanadu and HyperLight Corporation announced research relating to thin-film lithium niobate photonic chips, demonstrating waveguide losses below 2 dB/m.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [not checked yet]
  > Thin-Film Lithium Niobate (TFLN) Thin-film lithium niobate technologies leverage the electro-optic properties of crystalline materials to achieve high-speed modulation.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Lumentum Holdings Inc. (LITE) 1 hits, 10-Q filed 2024-02-08 [not checked yet]
  > For example, in the fiscal year 2019, we completed the divestiture of our Datacom module business in Japan, and in fiscal year 2020 we sold the assets associated with certain Lithium Niobate product lines manufactured by our San Donato, Italy site.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828024003796/lite-20231230.htm

## LN dry-etch, ion-slicing and wafer-bonding tools

Needed to expand TFLN fabs

No suppliers found.


## SiGe BiCMOS wafer foundry (high-speed analog)

All high-speed TIAs/drivers are fabbed here.

- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > TOWER SEMICONDUCTOR LTD - 928876 - 2026 U.S. GAAP Original cost includes ROU assets under capital lease in the amount of $140,308 and $153,159 as of December 31, 2025 and 2024, respectively. The depreciation expense of such assets amounted to $13,786 and $15,195 for the years ended December 31, 2025 and 2024, respectively. Include (i) 717,148, 736,014 and 559,184 PSUs as of December 31, 2025, 2024 and 2023, respectively and (ii) 535,809 and 649,249 MSUs as of December 31, 2025 and 2024, respectively. The tax expense was computed based on the Israeli statutory corporate income tax rate of 23%....
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm

## Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver

CMOS TIAs/drivers integrated into DSPs.

- EVERSPIN TECHNOLOGIES INC. (MRAM) 6 hits, 10-K filed 2026-03-04 [not checked yet]
  > STT-MRAM enabled scaling of our Toggle MRAM products to higher densities on advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1438423/000162828026014733/mram-20251231.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [not checked yet] [weak match]
  > stm-20251231 False FY 2025 0000932787 http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherOperatingIncomeExpenseNet http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 6 hits, 20-F filed 2026-04-16 [not checked yet]
  > He joined us in 1994 and has been involved continuously in the development and manufacturing of advanced CMOS technologies in both Operations and Research & Development.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [not checked yet]
  > If our potential or existing customers choose to design their products in a manner whereby the percentage of digital content in specialty designs increases significantly and requires these advanced CMOS processes, our business may be negatively impacted.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Atomera Inc (ATOM) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > To date, applications of our MST technology have primarily been for power devices, RFSOI devices and advanced CMOS integrated circuits including logic and memory.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316826001291/atomera_i10k-123125.htm
- Marvell Technology, Inc. (MRVL) 3 hits, 10-K filed 2026-03-11 [not checked yet]
  > Our portfolio of products is based on foundational intellectual property on leading edge Advanced CMOS processes in 5nm, 3nm, 2nm and 1.4nm (A14 node).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- MAXLINEAR, INC (MXL) 2 hits, 10-K filed 2026-01-29 [not checked yet]
  > These transitions are possible, in large part, owing to the innovations in semiconductor design, incorporating high-speed digital signal processing together with broadband analog and mixed signal circuits in advanced CMOS process nodes.
  https://www.sec.gov/Archives/edgar/data/1288469/000128846926000011/mxl-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2026-04-30 [not checked yet]
  > Hu worked at Texas Instruments for 18 years in roles including advanced CMOS R&D and external technology development and manufacturing.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- SEALSQ Corp (LAES) 1 hits, 20-F filed 2026-03-31 [not checked yet]
  > As announced in October 2025, IC’Alps is actively designing a state-of-the-art post-quantum cryptography (PQC) platform targeting advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1951222/000110465926037706/laes-20251231x20f.htm
- Wisekey International Holding S.A. (WQEY, WSKEF) 1 hits, 20-F filed 2026-04-30 [not checked yet]
  > As announced in October 2025, IC’Alps is actively designing a state-of-the-art post-quantum cryptography (PQC) platform targeting advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1738699/000110465926053033/tmb-20251231x20f.htm

## High-frequency wafer probe and test equipment (>50 GHz)

Known-good-die testing of 200G/lane analog parts.

- AMKOR TECHNOLOGY, INC. (AMKR) 9 hits, 10-Q filed 2026-10-27 [not checked yet]
  > We provide turnkey solutions that include package design, wafer bump, wafer probe, wafer back-grind, packaging, burn-in, system level and final test and drop shipment services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- ANALOG DEVICES INC (ADI) 6 hits, 10-K filed 2026-11-24 [not checked yet]
  > Cavite, Philippines Wafer probe and testing, warehouse, engineering and administrative offices 1,486,000 sq.
  https://www.sec.gov/Archives/edgar/data/6281/000000628126000089/adi-20261031.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > Wafer Probe Each individual die is electrically tested, or probed, for defects.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [not checked yet]
  > This testing step has several names, including “ front-end test ,” “ wafer test ,” “ wafer probe ” or “ wafer sort .” In front-end testing, an electronic handling device known as a wafer prober automatically positions the wafer under a probe card that is electronically connected to a “test head,” which connects electrically to a test system.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- LITTELFUSE INC /DE (LFUS) 6 hits, 10-K filed 2026-02-19 [not checked yet]
  > In addition, the Company fabricates semiconductor wafers for certain applications and maintains in-house capability for epitaxy fabrication, die attach, and wafer probe testing.
  https://www.sec.gov/Archives/edgar/data/889331/000162828026009585/lfus-20251227.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [not checked yet]
  > We also derive a small portion of our operating revenues from wafer probe services that we perform internally as well as mask tooling services and assembly and test services that we subcontract to other companies.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- MICROCHIP TECHNOLOGY INC (MCHP, MCHPP) 5 hits, 10-K filed 2026-05-21 [not checked yet]
  > Manufacturing Our manufacturing operations include wafer fabrication, wafer probe, assembly, test and systems builds.
  https://www.sec.gov/Archives/edgar/data/827054/000082705426000016/mchp-20260331.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [not checked yet]
  > This “wafer probe” testing can be performed on one or many die at a time, including testing the entire wafer at once.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## GaAs laser epiwafers

VCSEL layer stacks are grown by foundries or epi houses.

No suppliers found.


## Toxic-gas cylinders, valves and adsorbent (SDS) packaging

Needed for safe delivery.

No suppliers found.


## Companies ranked by number of parts supplied, then size

| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | Market cap | New to engine |
|---|---|---|---|---|---|---|---|
| COHERENT CORP. | COHR | 26 | 0 | 90 | $7.1B | n/a | no |
| AXT INC | AXTI | 21 | 0 | 312 | $88.3M | [withheld] | no |
| VEECO INSTRUMENTS INC | VECO | 16 | 0 | 143 | $664.3M | n/a | no |
| Lumentum Holdings Inc. | LITE | 15 | 0 | 70 | $3.0B | n/a | no |
| ENTEGRIS INC | ENTG | 13 | 0 | 38 | $3.2B | n/a | no |
| Tower Semiconductor | TSEM | 12 | 0 | 34 | $1.6B | n/a | no |
| ASE Technology Holding Co., Ltd. | ASX | 11 | 0 | 66 | $20.6B | n/a | no |
| Himax Technologies, Inc. | HIMX | 11 | 0 | 29 | $685.2M | n/a | no |
| Broadcom | AVGO | 10 | 0 | 18 | $63.9B | n/a | no |
| Sumitomo Electric Industries | 5802 | 10 | 0 | 0 | n/a | n/a | no |
| AMKOR TECHNOLOGY, INC. | AMKR | 8 | 0 | 75 | $6.7B | n/a | no |
| IPG PHOTONICS CORP | IPGP | 8 | 0 | 46 | $1.0B | n/a | no |
| FORMFACTOR INC | FORM | 8 | 0 | 44 | $785.0M | n/a | no |
| AEHR TEST SYSTEMS | AEHR | 8 | 0 | 41 | $50.0M | n/a | no |
| PVA TePla | TPE | 8 | 0 | 0 | n/a | n/a | no |
| Tokai Carbon Co., Ltd. | 5301 | 8 | 0 | 0 | n/a | n/a | no |
| Toyo Tanso Co., Ltd. | 5310 | 8 | 0 | 0 | n/a | n/a | no |
| STMicroelectronics N.V. | STM, STMEF | 7 | 0 | 36 | $11.8B | n/a | no |
| Marvell Technology, Inc. | MRVL | 7 | 0 | 12 | $8.2B | n/a | no |
| GlobalFoundries | GFS | 7 | 0 | 34 | $6.8B | n/a | no |
| MACOM Technology Solutions | MTSI | 7 | 0 | 11 | $1.3B | n/a | no |
| APPLIED OPTOELECTRONICS, INC. | AAOI | 7 | 0 | 24 | $455.7M | n/a | no |
| LIGHTPATH TECHNOLOGIES INC | LPTH | 7 | 0 | 50 | $71.7M | n/a | no |
| CVD Equipment Corp | CVV | 7 | 0 | 24 | $25.8M | n/a | no |
| Aeluma, Inc. | ALMU | 7 | 0 | 16 | $4.5M | n/a | yes |
| Furukawa Electric | 5801.T | 7 | 0 | 0 | n/a | n/a | no |
| Indium Corporation | - | 7 | 0 | 0 | n/a | n/a | no |
| SGL Carbon SE | SGL | 7 | 0 | 0 | n/a | n/a | no |
| Xanadu Quantum Technologies Ltd | XNDU | 7 | 0 | 14 | n/a | n/a | yes |
| Corning Incorporated | GLW | 6 | 0 | 18 | $15.6B | n/a | no |
| MOSAIC CO | MOS | 6 | 0 | 13 | $12.1B | n/a | yes |
| UMC | UMC | 6 | 0 | 14 | $7.1B | n/a | no |
| Lightwave Logic, Inc. | LWLG | 6 | 0 | 17 | $236,855 | n/a | yes |
| ASML HOLDING NV | ASML, ASMLF | 6 | 0 | 22 | n/a | n/a | no |
| Accelink Technologies | 002281.SZ | 6 | 0 | 0 | n/a | n/a | no |
| Fangda Carbon New Material | 600516 | 6 | 0 | 0 | n/a | n/a | no |
| Mersen S.A. | MRN | 6 | 0 | 0 | n/a | n/a | no |
| Momentive Technologies | - | 6 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Chemical | 4063.T | 6 | 0 | 0 | n/a | n/a | no |
| MICRON TECHNOLOGY INC | MU | 5 | 0 | 42 | $133.2B | n/a | no |
| Intel | INTC | 5 | 0 | 12 | $52.9B | n/a | no |
| CF Industries Holdings, Inc. | CF | 5 | 0 | 70 | $7.1B | n/a | yes |
| Fabrinet | FN | 5 | 0 | 54 | $4.6B | n/a | no |
| Credo Technology Group Holding Ltd | CRDO | 5 | 0 | 9 | $1.3B | n/a | no |
| MaxLinear, Inc. | MXL | 5 | 0 | 18 | $467.6M | n/a | no |
| Piedmont Lithium Inc. | PLL, PLLTL | 5 | 0 | 10 | $99.9M | n/a | yes |
| JX Advanced Metals | 5016.T | 5 | 0 | 0 | n/a | n/a | no |
| Nouveau Monde Graphite Inc. | NMG | 5 | 0 | 6 | n/a | n/a | yes |
| Zentek Ltd. | ZTEKF | 5 | 0 | 16 | n/a | n/a | yes |
| MEXICAN PETROLEUM | - | 4 | 0 | 20 | $82.5B | n/a | yes |
| JABIL INC | JBL | 4 | 0 | 18 | $36.0B | n/a | no |
| LAM RESEARCH CORP | LRCX | 4 | 0 | 28 | $23.2B | n/a | no |
| TENARIS SA | TNRSF, TS | 4 | 0 | 24 | $12.0B | n/a | yes |
| Ingersoll Rand Inc. | IR | 4 | 0 | 39 | $7.7B | n/a | yes |
| Kennametal (Sintec Ceramics, PBN components) | KMT | 4 | 0 | 12 | $2.4B | n/a | no |
| Ultra Clean Holdings, Inc. | UCTT | 4 | 0 | 48 | $2.1B | n/a | no |
| ONTO INNOVATION INC. | ONTO | 4 | 0 | 22 | $1.0B | n/a | yes |
| PHOTRONICS INC | PLAB | 4 | 0 | 17 | $849.3M | n/a | yes |
| SITIME Corp | SITM | 4 | 0 | 60 | $326.7M | n/a | yes |
| INTEST CORP | INTT | 4 | 0 | 22 | $113.8M | n/a | yes |
| AMTECH SYSTEMS INC | ASYS | 4 | 0 | 43 | $85.7M | n/a | yes |
| Akoustis Technologies, Inc. | AKTS | 4 | 0 | 13 | $27.4M | n/a | yes |
| DOWA Holdings (Dowa Metals & Mining) | 5714 | 4 | 0 | 0 | n/a | n/a | no |
| Dongfang Tanso (Dongfang Carbon) | 832175 | 4 | 0 | 0 | n/a | n/a | no |
| Ibiden Co., Ltd. | 4062 | 4 | 0 | 0 | n/a | n/a | no |
| Kobe Steel (Kobelco) | 5406 | 4 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Electric | 6503.T | 4 | 0 | 0 | n/a | n/a | no |
| Nippon Chemical Industrial | 4092 | 4 | 0 | 0 | n/a | n/a | no |
| Nuburu, Inc. | BURU, BURUW | 4 | 0 | 39 | $0 | n/a | yes |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | 4063 | 4 | 0 | 0 | n/a | n/a | no |
| Vital Materials (先导) | - | 4 | 0 | 0 | n/a | n/a | no |
| Phillips 66 | PSX | 3 | 0 | 6 | $132.4B | n/a | no |
| TSMC (COUPE) | TSM, TSMWF | 3 | 0 | 6 | $88.3B | n/a | no |
| ArcelorMittal | AMSYF, ARCXF, MT | 3 | 0 | 16 | $68.7B | n/a | yes |
| Delek US Holdings, Inc. | DK | 3 | 0 | 24 | $10.7B | n/a | yes |
| AGILENT TECHNOLOGIES, INC. | A | 3 | 0 | 29 | $6.9B | n/a | no |
| Chemours Co | CC | 3 | 0 | 27 | $5.8B | n/a | no |
| CADENCE DESIGN SYSTEMS INC | CDNS | 3 | 0 | 15 | $5.3B | n/a | yes |
| Albemarle | ALB, ALB-PA | 3 | 0 | 1 | $5.1B | n/a | no |
| Calumet, Inc. /DE | CLMT | 3 | 0 | 22 | $4.1B | n/a | yes |
| Qorvo, Inc. | QRVO | 3 | 0 | 18 | $3.7B | n/a | yes |
| Compass Diversified Holdings | CODI, CODI-PA, CODI-PB, CODI-PC | 3 | 0 | 64 | $1.9B | n/a | yes |
| Ferroglobe PLC | GSM | 3 | 0 | 18 | $1.7B | n/a | yes |
| Kulicke & Soffa | KLIC | 3 | 0 | 13 | $1.2B | n/a | no |
| ACM Research, Inc. | ACMR | 3 | 0 | 22 | $901.3M | n/a | yes |
| SkyWater Technology | SKYT | 3 | 0 | 6 | $442.1M | n/a | no |
| GRAHAM CORP | GHM | 3 | 0 | 15 | $245.3M | n/a | yes |
| MP Materials Corp. / DE | MP | 3 | 0 | 20 | $224.4M | n/a | no |
| EMCORE Corp | EMKR | 3 | 0 | 6 | $85.9M | n/a | no |
| Ambiq Micro, Inc. | AMBQ | 3 | 0 | 27 | $72.5M | n/a | yes |
| SCI Engineered Materials, Inc. | SCIA | 3 | 0 | 23 | $19.6M | n/a | no |
| Bon Natural Life Ltd | BON | 3 | 0 | 36 | $18.7M | n/a | yes |
| Mingteng International Corp Inc. | MTEN | 3 | 0 | 14 | $11.7M | n/a | yes |
| META MATERIALS INC. | MMATQ | 3 | 0 | 3 | $8.0M | n/a | yes |
| POET TECHNOLOGIES INC. | POET | 3 | 0 | 4 | $1.1M | n/a | no |
| Quantum Computing Inc. (LSI photonic foundry) | QUBT | 3 | 0 | 4 | $682,000 | n/a | no |
| Atomera Inc | ATOM | 3 | 0 | 5 | $65,000 | n/a | yes |
| 5E Advanced Materials, Inc. | FEAM, FEAV | 3 | 0 | 3 | n/a | n/a | yes |
| 5N Plus | VNP | 3 | 0 | 0 | n/a | n/a | no |
| Advantest | 6857 | 3 | 0 | 0 | n/a | n/a | no |
| Aixtron | AIXA.DE | 3 | 0 | 0 | n/a | n/a | no |
| Fujikura Ltd. | 5803 | 3 | 0 | 0 | n/a | n/a | no |
| Jiangsu Nata Opto-electronic Material | 300346, 300346.SZ | 3 | 0 | 0 | n/a | n/a | no |
| Korea Zinc Co., Ltd. | 010130 | 3 | 0 | 0 | n/a | n/a | no |
| Mynaric AG | MOYFF, MYNA | 3 | 0 | 6 | n/a | n/a | yes |
| Sibanye Stillwater Ltd | SBSW, SBYSF | 3 | 0 | 4 | n/a | n/a | yes |
| Suzhou TFC Optical Communication (T&S) | 300394.SZ | 3 | 0 | 0 | n/a | n/a | no |
| ULVAC, Inc. | 6728 | 3 | 0 | 0 | n/a | n/a | no |
| Umicore | UMI | 3 | 0 | 0 | n/a | n/a | no |
| WESTWATER RESOURCES, INC. | WWR | 3 | 0 | 3 | $0 | n/a | yes |
| Xiamen Innovacera Advanced Materials | - | 3 | 0 | 0 | n/a | n/a | no |
| PETROBRAS - PETROLEO BRASILEIRO SA | PBR, PBR-A | 2 | 0 | 4 | $150.9B | n/a | yes |
| Marathon Petroleum Corp | MPC | 2 | 0 | 18 | $132.7B | n/a | yes |
| BHP Group Ltd | BHP, BHPLF | 2 | 0 | 10 | $51.3B | n/a | yes |
| QUALCOMM INC/DE | QCOM | 2 | 0 | 19 | $43.1B | n/a | yes |
| MAGNA INTERNATIONAL INC | MGA | 2 | 0 | 24 | $42.0B | n/a | yes |
| PBF Energy Inc. | PBF | 2 | 0 | 6 | $29.3B | n/a | yes |
| PBF Holding Co LLC | - | 2 | 0 | 6 | $29.3B | n/a | yes |
| APPLIED MATERIALS INC /DE | AMAT | 2 | 0 | 26 | $28.4B | n/a | no |
| HF Sinclair Corp | DINO | 2 | 0 | 16 | $26.9B | n/a | yes |
| YPF SOCIEDAD ANONIMA | YPF | 2 | 0 | 12 | $18.4B | n/a | yes |
| Analog Devices | ADI | 2 | 0 | 6 | $15.2B | n/a | no |
| KLA CORP | KLAC | 2 | 0 | 27 | $13.6B | n/a | no |
| Celestica | CLS | 2 | 0 | 0 | $12.4B | n/a | no |
| NXP Semiconductors N.V. | NXPI | 2 | 0 | 12 | $12.3B | n/a | no |
| HERTZ GLOBAL HOLDINGS, INC | HTZ, HTZWW | 2 | 0 | 26 | $8.5B | n/a | yes |
| PAR PACIFIC HOLDINGS, INC. | PARR | 2 | 0 | 6 | $7.5B | n/a | yes |
| ICL Group Ltd. | ICL | 2 | 0 | 7 | $7.2B | n/a | yes |
| Calumet Specialty Products Partners, L.P. | - | 2 | 0 | 4 | $4.2B | n/a | yes |
| MKS Instruments (Newport / ILX Lightwave) | MKSI | 2 | 0 | 0 | $3.9B | n/a | no |
| SMITH A O CORP | AOS | 2 | 0 | 8 | $3.8B | n/a | yes |
| IDEX CORP /DE/ | IEX | 2 | 0 | 12 | $3.5B | n/a | yes |
| BRUKER CORP | BRKR, BRKRP | 2 | 0 | 8 | $3.4B | n/a | no |
| Teradyne (Quantifi Photonics) | TER | 2 | 0 | 4 | $3.2B | n/a | no |
| Tronox Holdings plc | TROX | 2 | 0 | 30 | $2.9B | n/a | yes |
| Belden Inc. | BDC | 2 | 0 | 6 | $2.7B | n/a | no |
| ASHLAND INC. | ASH | 2 | 0 | 30 | $1.9B | n/a | yes |
| AdvanSix Inc. | ASIX | 2 | 0 | 24 | $1.5B | n/a | yes |
| VIAVI SOLUTIONS INC. | VIAV | 2 | 0 | 2 | $1.5B | n/a | yes |
| Infinera Corp | INFN | 2 | 0 | 17 | $1.4B | n/a | yes |
| INNOVATE Corp. | VATE | 2 | 0 | 12 | $1.2B | n/a | yes |
| ADTRAN Holdings, Inc. | ADTN | 2 | 0 | 8 | $1.1B | n/a | yes |
| Semtech Corporation | SMTC | 2 | 0 | 0 | $1.0B | n/a | no |
| ICHOR HOLDINGS, LTD. | ICHR | 2 | 0 | 2 | $947.7M | n/a | no |
| ALLEGRO MICROSYSTEMS, INC. | ALGM | 2 | 0 | 12 | $890.1M | n/a | yes |
| FORUM ENERGY TECHNOLOGIES, INC. | FET | 2 | 0 | 12 | $791.5M | n/a | yes |
| WOLFSPEED, INC. | WOLF | 2 | 0 | 23 | $757.6M | n/a | no |
| Bel Fuse Inc. | BELFA, BELFB | 2 | 0 | 5 | $675.5M | n/a | no |
| DAQO NEW ENERGY CORP. | DQ | 2 | 0 | 6 | $665.4M | n/a | yes |
| TRIMAS CORP | TRS | 2 | 0 | 10 | $645.7M | n/a | yes |
| Knowles Corp | KN | 2 | 0 | 15 | $593.2M | n/a | yes |
| ALLIENT INC | ALNT | 2 | 0 | 12 | $554.5M | n/a | yes |
| GRAFTECH INTERNATIONAL LTD | EAF | 2 | 0 | 36 | $504.1M | n/a | no |
| Cohu | COHU | 2 | 0 | 2 | $453.0M | n/a | no |
| POWER INTEGRATIONS INC | POWI | 2 | 0 | 22 | $443.5M | n/a | yes |
| RICHARDSON ELECTRONICS, LTD. | RELL | 2 | 0 | 26 | $228.6M | n/a | yes |
| Glass House Brands Inc. | GLAS | 2 | 0 | 6 | $182.0M | n/a | yes |
| MAGNACHIP SEMICONDUCTOR Corp | MX | 2 | 0 | 30 | $178.9M | n/a | yes |
| Ouster, Inc. | OUST | 2 | 0 | 12 | $169.4M | n/a | yes |
| IonQ, Inc. | IONQ | 2 | 0 | 2 | $130.0M | n/a | yes |
| Optical Cable Corporation | OCC | 2 | 0 | 18 | $73.0M | n/a | no |
| Amprius Technologies, Inc. | AMPX, AMPX-WT | 2 | 0 | 26 | $73.0M | n/a | yes |
| ENERGY FUELS INC | UUUU | 2 | 0 | 13 | $65.9M | n/a | yes |
| TRIO-TECH INTERNATIONAL | TRT | 2 | 0 | 21 | $62.6M | n/a | yes |
| EVERSPIN TECHNOLOGIES INC | MRAM | 2 | 0 | 18 | $55.2M | n/a | yes |
| IRIDEX CORP | IRIX | 2 | 0 | 22 | $52.7M | n/a | yes |
| SEQUANS COMMUNICATIONS | SQNS | 2 | 0 | 6 | $48.3M | n/a | yes |
| E-Power Inc. | EPOW | 2 | 0 | 4 | $46.4M | n/a | yes |
| Navitas Semiconductor Corp | NVTS | 2 | 0 | 13 | $45.9M | n/a | yes |
| Optex Systems Holdings Inc | OPXS | 2 | 0 | 23 | $41.3M | n/a | yes |
| UTAH MEDICAL PRODUCTS INC | UTMD | 2 | 0 | 12 | $38.5M | n/a | yes |
| CPS TECHNOLOGIES CORP/DE/ | CPSH | 2 | 0 | 13 | $32.6M | n/a | yes |
| Enovix Corp | ENVX, ENVXW | 2 | 0 | 28 | $31.8M | n/a | yes |
| TECHPRECISION CORP | TPCS | 2 | 0 | 21 | $31.6M | n/a | yes |
| SYNTEC OPTICS HOLDINGS, INC. | OPTX, OPTXW | 2 | 0 | 24 | $28.1M | n/a | yes |
| Wisekey International Holding S.A. | WQEY, WSKEF | 2 | 0 | 3 | $19.3M | n/a | yes |
| SEALSQ Corp | LAES | 2 | 0 | 3 | $18.3M | n/a | yes |
| NOVONIX Ltd | NVNXF, NVX | 2 | 0 | 12 | $8.1M | n/a | yes |
| Semilux International Ltd. | SELX | 2 | 0 | 6 | $3.7M | n/a | yes |
| Odysight.ai Inc. | ODYS | 2 | 0 | 12 | $3.0M | n/a | yes |
| Sintx Technologies, Inc. | SINT | 2 | 0 | 19 | $1.0M | n/a | yes |
| LIQUIDMETAL TECHNOLOGIES INC | LQMT | 2 | 0 | 6 | $784,000 | n/a | yes |
| APPLIED ENERGETICS, INC. | AERG, AERGP | 2 | 0 | 10 | $461,727 | n/a | yes |
| Clene Inc. | CLNN | 2 | 0 | 8 | $200,000 | n/a | yes |
| Acme furnace (marketplace listing: 'BN coating boron nitride deposition furnace') | - | 2 | 0 | 0 | n/a | n/a | no |
| Air Liquide | AI | 2 | 0 | 0 | n/a | n/a | no |
| Aura Minerals Inc. | AUGO | 2 | 0 | 8 | n/a | n/a | yes |
| Bay Carbon / Americarb / Calcarb | - | 2 | 0 | 0 | n/a | n/a | no |
| Busch Group (incl. Pfeiffer Vacuum Technology) | - | 2 | 0 | 0 | n/a | n/a | no |
| CG Material | - | 2 | 0 | 0 | n/a | n/a | no |
| Centorr Vacuum Industries (AMETEK) | - | 2 | 0 | 0 | n/a | n/a | no |
| Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) | - | 2 | 0 | 0 | n/a | n/a | no |
| Chroma ATE | 2360.TW | 2 | 0 | 0 | n/a | n/a | no |
| DENISON MINES CORP. | DNN | 2 | 0 | 7 | n/a | n/a | yes |
| DiCon Fiberoptics | - | 2 | 0 | 0 | n/a | n/a | no |
| Ebara Corporation | 6361 | 2 | 0 | 0 | n/a | n/a | no |
| Eoptolink | 300502.SZ | 2 | 0 | 0 | n/a | n/a | no |
| FOCI Fiber Optic Communications | 3363 | 2 | 0 | 0 | n/a | n/a | no |
| Ferrotec Holdings | 6890.T | 2 | 0 | 0 | n/a | n/a | no |
| FiberHome Telecommunication Technologies | 600498 | 2 | 0 | 0 | n/a | n/a | no |
| Focuslight Technologies (炬光科技) | 688167.SS | 2 | 0 | 0 | n/a | n/a | no |
| Freiberger Compound Materials | - | 2 | 0 | 0 | n/a | n/a | no |
| Fujian Castech Crystals (Fuzhou Fujing) | 002222.SZ | 2 | 0 | 0 | n/a | n/a | no |
| Fujikin | 6405 | 2 | 0 | 0 | n/a | n/a | no |
| GCS Holdings (環宇-KY) | 4991.TWO | 2 | 0 | 0 | n/a | n/a | no |
| GRANOPT | - | 2 | 0 | 0 | n/a | n/a | no |
| GST (Global Standard Technology) | 083450 | 2 | 0 | 0 | n/a | n/a | no |
| Graphene & Solar Technologies Ltd | GSTX | 2 | 0 | 2 | $0 | n/a | yes |
| Hengtong Optic-Electric | 600487 | 2 | 0 | 0 | n/a | n/a | no |
| Heraeus (Heraeus Conamic) | - | 2 | 0 | 0 | n/a | n/a | no |
| Hisense Broadband | - | 2 | 0 | 0 | n/a | n/a | no |
| Horiba (STEC) | 6856 | 2 | 0 | 0 | n/a | n/a | no |
| IPERIONX Ltd | IPX | 2 | 0 | 6 | n/a | n/a | yes |
| IntelliEPI (英特磊) | 4971.TWO | 2 | 0 | 0 | n/a | n/a | no |
| Kashiyama Industries | - | 2 | 0 | 0 | n/a | n/a | no |
| LandMark Optoelectronics (聯亞光電) | 3081.TWO | 2 | 0 | 0 | n/a | n/a | no |
| LuxNet Corporation (華星光通) | 4979.TWO | 2 | 0 | 0 | n/a | n/a | no |
| Merck KGaA / EMD Electronics | MRK | 2 | 0 | 0 | n/a | n/a | no |
| Mitsui Mining & Smelting | 5706 | 2 | 0 | 0 | n/a | n/a | no |
| Morgan Advanced Materials | MGAM | 2 | 0 | 0 | n/a | n/a | no |
| Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) | 4091 | 2 | 0 | 0 | n/a | n/a | no |
| Nouryon | - | 2 | 0 | 0 | n/a | n/a | no |
| Nutrien Ltd. | NTR | 2 | 0 | 18 | n/a | n/a | yes |
| Oxford Instruments (Plasma Technology) | OXIG | 2 | 0 | 0 | n/a | n/a | no |
| PPM Pure Metals | - | 2 | 0 | 0 | n/a | n/a | no |
| Polatis (HUBER+SUHNER) | HUBN | 2 | 0 | 0 | n/a | n/a | no |
| Quintus Technologies | - | 2 | 0 | 0 | n/a | n/a | no |
| Riber | RIB.PA | 2 | 0 | 0 | n/a | n/a | no |
| RoboTechnik (ficonTEC) | 300757.SZ (A), H-SHARE LISTED HKEX 2026-09-29 | 2 | 0 | 0 | n/a | n/a | no |
| Sanan Optoelectronics | 600703 | 2 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology / Schunk Xycarb | - | 2 | 0 | 0 | n/a | n/a | no |
| Semicorex | - | 2 | 0 | 0 | n/a | n/a | no |
| Senko Advanced Components | - | 2 | 0 | 0 | n/a | n/a | no |
| Sterlite Technologies | STLTECH | 2 | 0 | 0 | n/a | n/a | no |
| Sumitomo Chemical | 4005.T | 2 | 0 | 0 | n/a | n/a | no |
| Sumitomo Electric | 5802.T | 2 | 0 | 0 | n/a | n/a | no |
| Tosoh Corp (Tosoh Quartz) | 4042 | 2 | 0 | 0 | n/a | n/a | no |
| US Conec | - | 2 | 0 | 0 | n/a | n/a | no |
| VIA optronics AG | VIAOY | 2 | 0 | 4 | n/a | n/a | yes |
| Visual Photonics Epitaxy (全新) | 2455.TW | 2 | 0 | 0 | n/a | n/a | no |
| WIN Semiconductors | 3105 | 2 | 0 | 0 | n/a | n/a | no |
| Xiamen Innovacera | - | 2 | 0 | 0 | n/a | n/a | no |
| Yangtze Optical Fibre and Cable (YOFC) | 601869, 6869 | 2 | 0 | 0 | n/a | n/a | no |
| Yuanjie Semiconductor Technology (源杰科技) | 688498.SS | 2 | 0 | 0 | n/a | n/a | no |
| Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) | 002428 | 2 | 0 | 0 | n/a | n/a | no |
| Zhongtian Technology (ZTT) | 600522 | 2 | 0 | 0 | n/a | n/a | no |
| Google (Alphabet) | GOOGL | 1 | 0 | 0 | $402.8B | n/a | no |
| NVIDIA | NVDA | 1 | 0 | 0 | $215.9B | n/a | no |
| VALERO ENERGY CORP/TX | VLO | 1 | 0 | 24 | $122.7B | n/a | yes |
| EQUINOR ASA | EQNR, STOHF | 1 | 0 | 13 | $106.5B | n/a | yes |
| ASTRAZENECA PLC | AZN | 1 | 0 | 2 | $58.7B | n/a | yes |
| Rio Tinto with Indium Corporation (Quebec gallium pilot) | RIO | 1 | 0 | 0 | $57.6B | n/a | no |
| Thermo Fisher Scientific | TMO | 1 | 0 | 0 | $44.6B | n/a | no |
| LITHIA MOTORS INC | LAD | 1 | 0 | 2 | $37.6B | n/a | yes |
| ADVANCED MICRO DEVICES INC | AMD | 1 | 0 | 2 | $34.6B | n/a | no |
| Linde plc | LIN | 1 | 0 | 0 | $34.0B | n/a | no |
| Baker Hughes (Panametrics) | BKR | 1 | 0 | 0 | $27.7B | n/a | no |
| BERKSHIRE HATHAWAY ENERGY CO | - | 1 | 0 | 5 | $26.2B | n/a | yes |
| FREEPORT-MCMORAN INC | FCX | 1 | 0 | 13 | $25.9B | n/a | no |
| Constellation Energy Corp | CEG | 1 | 0 | 12 | $25.5B | n/a | no |
| STRYKER CORP | SYK | 1 | 0 | 3 | $25.1B | n/a | yes |
| Danaher (SCIEX mass spectrometry) | DHR | 1 | 0 | 0 | $24.6B | n/a | no |
| GENUINE PARTS CO | GPC | 1 | 0 | 2 | $24.3B | n/a | yes |
| Amphenol Corporation | APH | 1 | 0 | 0 | $23.1B | n/a | no |
| Parker Hannifin | PH | 1 | 0 | 0 | $21.5B | n/a | no |
| Aptiv PLC | APTV | 1 | 0 | 4 | $20.4B | n/a | yes |
| Cheniere Energy, Inc. | LNG | 1 | 0 | 12 | $20.0B | n/a | yes |
| CLEVELAND-CLIFFS INC. | CLF | 1 | 0 | 24 | $18.6B | n/a | no |
| TEXAS INSTRUMENTS INC | TXN | 1 | 0 | 11 | $17.7B | n/a | no |
| LG Display Co., Ltd. | LPL | 1 | 0 | 6 | $17.2B | n/a | yes |
| UNITED STATES STEEL CORP | X | 1 | 0 | 4 | $15.6B | n/a | yes |
| FIRSTENERGY CORP | FE | 1 | 0 | 12 | $15.1B | n/a | yes |
| Sanmina Corporation | SANM | 1 | 0 | 0 | $14.5B | n/a | no |
| EVERSOURCE ENERGY | ES | 1 | 0 | 12 | $13.5B | n/a | yes |
| Alcoa Corp | AA | 1 | 0 | 6 | $12.8B | n/a | no |
| PUBLIC SERVICE ENTERPRISE GROUP INC | PEG | 1 | 0 | 3 | $12.2B | n/a | yes |
| WESTINGHOUSE AIR BRAKE TECHNOLOGIES CORP | WAB | 1 | 0 | 4 | $11.2B | n/a | yes |
| MOHAWK INDUSTRIES INC | MHK | 1 | 0 | 15 | $10.8B | n/a | yes |
| Cheniere Energy Partners, L.P. | CQP | 1 | 0 | 12 | $10.8B | n/a | yes |
| TransDigm Group INC | TDG | 1 | 0 | 18 | $10.6B | n/a | yes |
| COMMERCIAL METALS Co | CMC | 1 | 0 | 15 | $9.4B | n/a | yes |
| JinkoSolar Holding Co., Ltd. | JKS | 1 | 0 | 3 | $9.4B | n/a | yes |
| PPL Corp | PPL, PPLC | 1 | 0 | 12 | $9.0B | n/a | yes |
| PACKAGING CORP OF AMERICA | PKG | 1 | 0 | 14 | $9.0B | n/a | yes |
| NOV Inc. | NOV | 1 | 0 | 1 | $8.7B | n/a | yes |
| EQT Corp | EQT | 1 | 0 | 2 | $8.6B | n/a | no |
| Vulcan Materials CO | VMC | 1 | 0 | 24 | $7.9B | n/a | no |
| ELBIT SYSTEMS LTD | ESLT | 1 | 0 | 6 | $7.9B | n/a | yes |
| AMETEK (Model 5900UHP trace moisture analyzer) | AME | 1 | 0 | 0 | $7.4B | n/a | no |
| OLIN Corp | OLN | 1 | 0 | 6 | $6.8B | n/a | yes |
| Avantor, Inc. | AVTR | 1 | 0 | 11 | $6.6B | n/a | yes |
| Cheniere Corpus Christi Holdings, LLC | - | 1 | 0 | 12 | $6.5B | n/a | yes |
| REGAL REXNORD CORP | RRX | 1 | 0 | 9 | $5.9B | n/a | yes |
| Canadian Solar Inc. | CSIQ | 1 | 0 | 5 | $5.6B | n/a | yes |
| ZEBRA TECHNOLOGIES CORP | ZBRA | 1 | 0 | 3 | $5.4B | n/a | yes |
| Keysight Technologies | KEYS | 1 | 0 | 0 | $5.4B | n/a | no |
| ANTERO RESOURCES Corp | AR | 1 | 0 | 11 | $5.3B | n/a | yes |
| Graham Holdings Co | GHC | 1 | 0 | 6 | $4.9B | n/a | yes |
| Qnity Electronics, Inc. | Q | 1 | 0 | 1 | $4.8B | n/a | yes |
| MICROCHIP TECHNOLOGY INC | MCHP, MCHPP | 1 | 0 | 5 | $4.7B | n/a | yes |
| ATI INC | ATI | 1 | 0 | 5 | $4.6B | n/a | yes |
| FRESH DEL MONTE PRODUCE INC | DMC | 1 | 0 | 6 | $4.3B | n/a | yes |
| CHART INDUSTRIES INC | GTLS, GTLS-PB | 1 | 0 | 6 | $4.3B | n/a | yes |
| LINCOLN ELECTRIC HOLDINGS INC | LECO | 1 | 0 | 8 | $4.2B | n/a | yes |
| MUELLER INDUSTRIES INC | MLI | 1 | 0 | 12 | $4.2B | n/a | yes |
| METTLER TOLEDO INTERNATIONAL INC/ | MTD | 1 | 0 | 15 | $4.0B | n/a | yes |
| PATRICK INDUSTRIES INC | PATK | 1 | 0 | 9 | $4.0B | n/a | yes |
| Donaldson Company | DCI | 1 | 0 | 0 | $3.9B | n/a | no |
| ALNYLAM PHARMACEUTICALS, INC. | ALNY | 1 | 0 | 12 | $3.7B | n/a | yes |
| METHANEX CORP | MEOH | 1 | 0 | 15 | $3.6B | n/a | yes |
| BWX Technologies, Inc. | BWXT | 1 | 0 | 28 | $3.2B | n/a | yes |
| UNITED THERAPEUTICS Corp | UTHR | 1 | 0 | 13 | $3.2B | n/a | yes |
| Vertex Energy Inc. | VTNR | 1 | 0 | 4 | $3.2B | n/a | yes |
| WEST PHARMACEUTICAL SERVICES INC | WST | 1 | 0 | 24 | $3.1B | n/a | yes |
| Vishay Intertechnology (Specialty Thin Film) | VSH | 1 | 0 | 0 | $3.1B | n/a | no |
| Nexa Resources S.A. | NEXA | 1 | 0 | 6 | $3.0B | n/a | yes |
| TTM TECHNOLOGIES INC | TTMI | 1 | 0 | 4 | $2.9B | n/a | no |
| RADIUS RECYCLING, INC. | RDUS | 1 | 0 | 2 | $2.7B | n/a | yes |
| BENCHMARK ELECTRONICS INC | BHE | 1 | 0 | 3 | $2.7B | n/a | yes |
| Enerflex Ltd. | EFXT | 1 | 0 | 4 | $2.6B | n/a | yes |
| Element Solutions Inc | ESI | 1 | 0 | 18 | $2.6B | n/a | yes |
| NATIONAL FUEL GAS CO | NFG | 1 | 0 | 12 | $2.5B | n/a | yes |
| LITTELFUSE INC /DE | LFUS | 1 | 0 | 6 | $2.4B | n/a | yes |
| EAGLE MATERIALS INC | EXP | 1 | 0 | 5 | $2.3B | n/a | yes |
| CNX Resources Corp | CNX | 1 | 0 | 12 | $2.2B | n/a | yes |
| Hudbay Minerals Inc. | HBM | 1 | 0 | 3 | $2.2B | n/a | yes |
| ALLIANCE RESOURCE PARTNERS LP | ARLP | 1 | 0 | 12 | $2.2B | n/a | yes |
| Bloom Energy Corp | BE | 1 | 0 | 6 | $2.0B | n/a | no |
| CommScope Holding Company, Inc. | VISN | 1 | 0 | 6 | $1.9B | n/a | yes |
| Mobileye Global Inc. | MBLY | 1 | 0 | 9 | $1.9B | n/a | yes |
| Koppers Holdings Inc. | KOP | 1 | 0 | 24 | $1.9B | n/a | no |
| MATERION Corp | MTRN | 1 | 0 | 3 | $1.8B | n/a | yes |
| OSI Systems (OSI Optoelectronics) | OSIS | 1 | 0 | 0 | $1.8B | n/a | no |
| DIODES INC /DEL/ | DIOD | 1 | 0 | 11 | $1.5B | n/a | yes |
| RAYONIER ADVANCED MATERIALS INC. | RYAM | 1 | 0 | 12 | $1.5B | n/a | yes |
| ASTEC INDUSTRIES INC | ASTE | 1 | 0 | 12 | $1.4B | n/a | yes |
| WORTHINGTON ENTERPRISES, INC. | WOR | 1 | 0 | 8 | $1.4B | n/a | yes |
| Lucid Group, Inc. | LCID | 1 | 0 | 3 | $1.4B | n/a | yes |
| ESCO TECHNOLOGIES INC | ESE | 1 | 0 | 6 | $1.3B | n/a | yes |
| Array Technologies, Inc. | ARRY | 1 | 0 | 15 | $1.3B | n/a | yes |
| COLUMBUS MCKINNON CORP | CMCO | 1 | 0 | 6 | $1.2B | n/a | yes |
| Sotera Health Co | SHC | 1 | 0 | 6 | $1.2B | n/a | yes |
| TANDEM DIABETES CARE INC | TNDM | 1 | 0 | 24 | $1.0B | n/a | yes |
| ORMAT TECHNOLOGIES, INC. | ORA | 1 | 0 | 6 | $989.5M | n/a | yes |
| NOVANTA INC | NOVT, NOVTU | 1 | 0 | 11 | $980.6M | n/a | yes |
| NOVA LTD. | NVMI | 1 | 0 | 2 | $880.6M | n/a | yes |
| Orthofix Medical Inc. | OFIX | 1 | 0 | 6 | $822.3M | n/a | yes |
| ROGERS CORP | ROG | 1 | 0 | 10 | $810.8M | n/a | yes |
| SILICON LABORATORIES INC. | SLAB | 1 | 0 | 12 | $784.8M | n/a | yes |
| CECO ENVIRONMENTAL CORP | CECO | 1 | 0 | 6 | $774.4M | n/a | yes |
| Mistras Group, Inc. | MG | 1 | 0 | 6 | $724.0M | n/a | yes |
| SUPERNUS PHARMACEUTICALS, INC. | SUPN | 1 | 0 | 6 | $719.0M | n/a | yes |
| RAMBUS INC | RMBS | 1 | 0 | 1 | $707.6M | n/a | yes |
| ALPHA & OMEGA SEMICONDUCTOR Ltd | AOSL | 1 | 0 | 15 | $678.9M | n/a | yes |
| GoPro, Inc. | GPRO | 1 | 0 | 5 | $651.5M | n/a | yes |
| Civeo Corp | CVEO | 1 | 0 | 12 | $638.8M | n/a | yes |
| LSB INDUSTRIES, INC. | LXU | 1 | 0 | 23 | $615.2M | n/a | yes |
| DMC Global Inc. | BOOM | 1 | 0 | 1 | $609.8M | n/a | yes |
| UFP TECHNOLOGIES INC | UFPT | 1 | 0 | 6 | $602.8M | n/a | yes |
| Bioventus Inc. | BVS | 1 | 0 | 6 | $568.1M | n/a | yes |
| Ramaco Resources (Brook Mine, prospective) | METC | 1 | 0 | 0 | $536.6M | n/a | no |
| XPEL, Inc. | XPEL | 1 | 0 | 9 | $476.2M | n/a | yes |
| GILAT SATELLITE NETWORKS LTD | GILT | 1 | 0 | 4 | $451.7M | n/a | yes |
| ARTIVION, INC. | AORT | 1 | 0 | 13 | $441.3M | n/a | yes |
| AVIAT NETWORKS, INC. | AVNW | 1 | 0 | 6 | $439.7M | n/a | yes |
| IMAX CORP | IMAX | 1 | 0 | 1 | $410.2M | n/a | yes |
| Okeanis Eco Tankers Corp. | ECO | 1 | 0 | 1 | $391.5M | n/a | yes |
| Arcutis Biotherapeutics, Inc. | ARQT | 1 | 0 | 6 | $376.1M | n/a | yes |
| InMode Ltd. | INMD | 1 | 0 | 3 | $370.5M | n/a | yes |
| IMPINJ INC | PI | 1 | 0 | 12 | $361.1M | n/a | yes |
| MANNKIND CORP | MNKD | 1 | 0 | 13 | $349.0M | n/a | yes |
| LAKE AREA CORN PROCESSORS LLC | - | 1 | 0 | 4 | $280.4M | n/a | yes |
| CORE MOLDING TECHNOLOGIES INC | CMT | 1 | 0 | 6 | $273.8M | n/a | yes |
| ASPEN AEROGELS INC | ASPN | 1 | 0 | 21 | $271.1M | n/a | yes |
| American Well Corp | AMWL | 1 | 0 | 3 | $249.3M | n/a | yes |
| EASTERN CO | EML | 1 | 0 | 8 | $249.0M | n/a | yes |
| indie Semiconductor, Inc. | INDI | 1 | 0 | 1 | $217.4M | n/a | yes |
| CUTERA INC | CUTR | 1 | 0 | 1 | $212.4M | n/a | yes |
| ESTABLISHMENT LABS HOLDINGS INC. | ESTA | 1 | 0 | 19 | $211.1M | n/a | yes |
| Kornit Digital Ltd. | KRNT | 1 | 0 | 6 | $208.2M | n/a | yes |
| OMS Energy Technologies Inc. | OMSE | 1 | 0 | 2 | $203.6M | n/a | yes |
| Cytek Biosciences, Inc. | CTKB | 1 | 0 | 15 | $201.5M | n/a | yes |
| CBAK Energy Technology, Inc. | CBAT | 1 | 0 | 6 | $195.2M | n/a | yes |
| ULTRALIFE CORP | ULBI | 1 | 0 | 10 | $191.2M | n/a | yes |
| HURCO COMPANIES INC | HURC | 1 | 0 | 12 | $178.6M | n/a | yes |
| PACIFIC BIOSCIENCES OF CALIFORNIA, INC. | PACB | 1 | 0 | 14 | $160.0M | n/a | yes |
| FUELCELL ENERGY INC | FCEL, FCELB | 1 | 0 | 9 | $158.2M | n/a | yes |
| BROADWIND, INC. | BWEN | 1 | 0 | 7 | $158.1M | [withheld] | yes |
| Altus Power, Inc. | AMPS | 1 | 0 | 1 | $155.2M | n/a | yes |
| Energy Recovery, Inc. | ERII | 1 | 0 | 3 | $135.0M | n/a | yes |
| Consolidated Water Co. Ltd. | CWCO | 1 | 0 | 6 | $132.1M | n/a | yes |
| FGI Industries Ltd. | FGI, FGIWW | 1 | 0 | 15 | $130.5M | n/a | yes |
| Ballard Power Systems Inc. | BLDP | 1 | 0 | 8 | $121.3M | n/a | yes |
| XINXU COPPER INDUSTRY TECHNOLOGY Ltd | XXC | 1 | 0 | 1 | $113.3M | n/a | yes |
| Planet 13 Holdings Inc. | PLNH | 1 | 0 | 6 | $103.4M | n/a | yes |
| SUTRO BIOPHARMA, INC. | STRO | 1 | 0 | 6 | $102.5M | n/a | yes |
| FTC Solar, Inc. | FTCI | 1 | 0 | 12 | $99.7M | n/a | yes |
| Butterfly Network, Inc. | BFLY | 1 | 0 | 3 | $97.6M | n/a | yes |
| TELA Bio, Inc. | TELA | 1 | 0 | 14 | $80.3M | n/a | yes |
| EDAP TMS SA | FOCL | 1 | 0 | 6 | $70.5M | n/a | yes |
| Latch, Inc. | LTCH | 1 | 0 | 1 | $70.1M | n/a | yes |
| Luminar Technologies, Inc./DE | LAZR | 1 | 0 | 1 | $66.0M | n/a | yes |
| INTEVAC INC | IVAC | 1 | 0 | 12 | $64.0M | n/a | yes |
| SOLESENCE, INC. | SLSN | 1 | 0 | 13 | $62.1M | n/a | yes |
| Meihua International Medical Technologies Co., Ltd. | MHUAF | 1 | 0 | 8 | $61.8M | n/a | yes |
| Dragonfly Energy Holdings Corp. | DFLI, DFLIW | 1 | 0 | 9 | $58.6M | n/a | yes |
| LENSAR, Inc. | LNSR | 1 | 0 | 19 | $58.4M | n/a | yes |
| PROFIRE ENERGY INC | PFIE | 1 | 0 | 4 | $58.2M | n/a | yes |
| ZJK Industrial Co., Ltd. | ZJK | 1 | 0 | 2 | $56.1M | n/a | yes |
| Innoviz Technologies Ltd. | INVZ | 1 | 0 | 4 | $55.1M | n/a | yes |
| Nikola Corp | NKLA | 1 | 0 | 7 | $50.8M | n/a | yes |
| Leishen Energy Holding Co., Ltd. | LSE | 1 | 0 | 6 | $48.3M | n/a | yes |
| MAMMOTH ENERGY SERVICES, INC. | TUSK | 1 | 0 | 2 | $44.3M | n/a | yes |
| Electrovaya Inc. | ELVA | 1 | 0 | 2 | $44.1M | n/a | yes |
| SS Innovations International, Inc. | SSII | 1 | 0 | 3 | $42.5M | n/a | yes |
| Brainsway Ltd. | BRSYF, BWAY | 1 | 0 | 6 | $41.0M | n/a | yes |
| Kymera Therapeutics, Inc. | KYMR | 1 | 0 | 2 | $39.2M | n/a | yes |
| TANTECH HOLDINGS LTD | TANH | 1 | 0 | 4 | $38.4M | n/a | yes |
| ClearPoint Neuro, Inc. | CLPT | 1 | 0 | 6 | $37.0M | n/a | yes |
| Shapeways Holdings, Inc. | SHPWQ | 1 | 0 | 1 | $34.5M | n/a | yes |
| Luda Technology Group Ltd | LUD | 1 | 0 | 4 | $33.5M | n/a | yes |
| Sonendo, Inc. | SONX | 1 | 0 | 2 | $33.2M | n/a | yes |
| PRECISION OPTICS CORPORATION, INC. | POCI | 1 | 0 | 6 | $31.5M | n/a | yes |
| NUSCALE POWER Corp | SMR | 1 | 0 | 3 | $31.5M | n/a | yes |
| STAK Inc. | STAK | 1 | 0 | 2 | $28.2M | n/a | yes |
| DUOS TECHNOLOGIES GROUP, INC. | DUOT | 1 | 0 | 8 | $27.0M | n/a | yes |
| NVE CORP /NEW/ | NVEC | 1 | 0 | 2 | $26.3M | n/a | yes |
| D-Wave Quantum Inc. | QBTS | 1 | 0 | 1 | $24.6M | n/a | yes |
| ASP Isotopes Inc. | ASPI | 1 | 0 | 8 | $23.8M | n/a | yes |
| Guerrilla RF, Inc. | GUER | 1 | 0 | 3 | $22.7M | n/a | yes |
| CHARLES & COLVARD LTD | CTHR | 1 | 0 | 2 | $22.0M | n/a | yes |
| SES AI Corp | SES, SESCW | 1 | 0 | 2 | $21.0M | n/a | yes |
| SONO TEK CORP | SOTK | 1 | 0 | 6 | $20.9M | n/a | yes |
| SatixFy Communications Ltd. | SATX, STXYF | 1 | 0 | 4 | $20.6M | n/a | yes |
| SemiLEDs Corp | LEDS | 1 | 0 | 1 | $19.1M | n/a | yes |
| Aeva Technologies, Inc. | AEVA | 1 | 0 | 3 | $18.1M | n/a | yes |
| CCSC Technology International Holdings Ltd | CCTG | 1 | 0 | 6 | $17.3M | n/a | yes |
| LIQTECH INTERNATIONAL INC | LIQT | 1 | 0 | 4 | $16.5M | n/a | yes |
| Pyxis Oncology, Inc. | PYXS | 1 | 0 | 6 | $13.9M | n/a | yes |
| WF International Ltd. | WXM | 1 | 0 | 4 | $13.4M | n/a | yes |
| INTERNATIONAL ISOTOPES INC | INIS | 1 | 0 | 6 | $13.1M | n/a | yes |
| Cepton, Inc. | CPTN, CPTNW | 1 | 0 | 4 | $13.1M | n/a | yes |
| Inrad Optics, Inc. | - | 1 | 0 | 2 | $12.9M | n/a | yes |
| INTERLINK ELECTRONICS INC | LINK | 1 | 0 | 6 | $11.9M | n/a | yes |
| NEXGEL, INC. | NXGL, NXGLW | 1 | 0 | 14 | $11.4M | n/a | yes |
| Unusual Machines, Inc. | UMAC | 1 | 0 | 7 | $11.2M | n/a | yes |
| MOBIX LABS, INC | MOBX, MOBXW | 1 | 0 | 2 | $9.9M | n/a | yes |
| UTStarcom Holdings Corp. | UTSI | 1 | 0 | 0 | $9.0M | n/a | no |
| Li Bang International Corp Inc. | LBGJ | 1 | 0 | 4 | $7.7M | n/a | yes |
| Digital Brands Group, Inc. | DBGI | 1 | 0 | 1 | $7.4M | n/a | yes |
| Huachen AI Parking Management Technology Holding Co., Ltd | HCAI | 1 | 0 | 1 | $6.6M | n/a | yes |
| Vuzix Corp | VUZI | 1 | 0 | 2 | $6.3M | n/a | yes |
| ESGL Holdings Ltd | OIO, OIOWW | 1 | 0 | 1 | $6.1M | n/a | yes |
| MultiSensor AI Holdings, Inc. | MSAI, MSAIW | 1 | 0 | 3 | $5.6M | n/a | yes |
| ClearSign Technologies Corp | CLIR | 1 | 0 | 5 | $5.2M | n/a | yes |
| RICHTECH ROBOTICS INC. | RR | 1 | 0 | 14 | $5.0M | n/a | yes |
| Picard Medical, Inc. | PMI | 1 | 0 | 2 | $4.9M | n/a | yes |
| Rubber Leaf Inc | RLEA | 1 | 0 | 13 | $4.9M | n/a | yes |
| HEALTHY EXTRACTS INC. | HYEX | 1 | 0 | 8 | $4.5M | n/a | yes |
| ACTELIS NETWORKS INC | ASNS | 1 | 0 | 6 | $3.7M | n/a | yes |
| Park Ha Biological Technology Co., Ltd. | BYAH | 1 | 0 | 4 | $2.5M | n/a | yes |
| Aligos Therapeutics, Inc. | ALGS | 1 | 0 | 1 | $2.2M | n/a | yes |
| Elong Power Holding Ltd. | ELPW | 1 | 0 | 1 | $2.1M | n/a | yes |
| ELECTRONIC SYSTEMS TECHNOLOGY INC | ELST | 1 | 0 | 1 | $1.5M | n/a | yes |
| KOPIN CORP | KOPN | 1 | 0 | 7 | $1.5M | n/a | yes |
| Nano Nuclear Energy Inc. | NNE | 1 | 0 | 1 | $1.2M | n/a | yes |
| China SXT Pharmaceuticals, Inc. | SXTC | 1 | 0 | 3 | $1.1M | n/a | yes |
| Adamas One Corp. | JEWL | 1 | 0 | 1 | $1.0M | n/a | yes |
| ASTROTECH Corp | ASTC | 1 | 0 | 6 | $913,000 | n/a | yes |
| Loop Industries, Inc. | LOOP | 1 | 0 | 11 | $514,000 | n/a | yes |
| MONOGRAM ORTHOPAEDICS INC | MGRM | 1 | 0 | 4 | $364,999 | n/a | yes |
| PULSE BIOSCIENCES, INC. | PLSE | 1 | 0 | 12 | $350,000 | n/a | yes |
| Vyome Holdings, Inc | HIND | 1 | 0 | 2 | $319,714 | n/a | yes |
| EvoAir Holdings Inc. | EVOH | 1 | 0 | 8 | $319,052 | n/a | yes |
| Nexalin Technology, Inc. | NXL | 1 | 0 | 12 | $301,647 | n/a | yes |
| Synaptogenix, Inc. | TAOX | 1 | 0 | 15 | $299,061 | n/a | yes |
| AEye, Inc. | LIDR | 1 | 0 | 12 | $233,000 | n/a | yes |
| Atlas Lithium Corp | ATLX | 1 | 0 | 2 | $92,491 | n/a | yes |
| VIVOS INC | RDGL | 1 | 0 | 6 | $68,379 | n/a | yes |
| Fabric.AI, Inc. | FABC | 1 | 0 | 4 | $63,777 | n/a | yes |
| GREENWAY TECHNOLOGIES INC | GWTI | 1 | 0 | 12 | $24,581 | n/a | yes |
| ALD Vacuum Technologies (AMG Critical Materials) | - | 1 | 0 | 0 | n/a | n/a | no |
| ARES CAPITAL CORP | ARCC | 1 | 0 | 12 | n/a | n/a | yes |
| ASMPT | 0522 | 1 | 0 | 0 | n/a | n/a | no |
| AVS, Incorporated | - | 1 | 0 | 0 | n/a | n/a | no |
| AXT Inc. raw-material subsidiaries | - | 1 | 0 | 0 | n/a | n/a | no |
| Acurx Pharmaceuticals, Inc. | ACXP | 1 | 0 | 3 | n/a | n/a | yes |
| Advanced Fiber Resources (Agiltron/Agix, 光库科技) | 300620 | 1 | 0 | 0 | n/a | n/a | no |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | 300620.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Advanced Micro-Fabrication Equipment (AMEC) | 688012 | 1 | 0 | 0 | n/a | n/a | no |
| Aerotech | - | 1 | 0 | 0 | n/a | n/a | no |
| Aerotech, Santec and Senko (PICAlign) | SANTEC 6777.T | 1 | 0 | 0 | n/a | n/a | no |
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | - | 1 | 0 | 0 | n/a | n/a | no |
| AirJoule Technologies Corp. | AIRJ, AIRJW | 1 | 0 | 2 | n/a | n/a | yes |
| Allring Tech (萬潤) | 6187.TWO | 1 | 0 | 0 | n/a | n/a | no |
| Anhui Botai Electronic Materials | - | 1 | 0 | 0 | n/a | n/a | no |
| Asia Material (Rongbai/Asia Materials) | 300706 | 1 | 0 | 0 | n/a | n/a | no |
| Asia Optical (玉晶光 as titled in source; entity unclear) | - | 1 | 0 | 0 | n/a | n/a | no |
| Atlantic Alumina (ATALCO) | - | 1 | 0 | 0 | n/a | n/a | no |
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | ATCO-A | 1 | 0 | 0 | n/a | n/a | no |
| Austin Gold Corp. | AUST | 1 | 0 | 2 | n/a | n/a | yes |
| Ayar Labs / Lightmatter / Celestial AI / Ranovus / Nubis (Ciena acquired) | - | 1 | 0 | 0 | n/a | n/a | no |
| BRASKEM SA | BAK | 1 | 0 | 6 | n/a | n/a | yes |
| Baosteel Chemical / Shanxi and Shandong Chinese coke and pitch makers | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Mingjia | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Sevenstar Flow | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Zhongke Keyi | - | 1 | 0 | 0 | n/a | n/a | no |
| Besi, Toray Engineering, Shibaura Mechatronics, Finetech, Physik Instrumente, MKS (Newport) | - | 1 | 0 | 0 | n/a | n/a | no |
| Bhabha Atomic Research Centre (BARC), India | - | 1 | 0 | 0 | n/a | n/a | no |
| BioNTech SE | BNTX | 1 | 0 | 1 | n/a | n/a | yes |
| Blue Owl Capital Corp | OBDC | 1 | 0 | 1 | n/a | n/a | yes |
| Blue Owl Capital Corp II | - | 1 | 0 | 1 | n/a | n/a | yes |
| Blue Owl Credit Income Corp. | - | 1 | 0 | 1 | n/a | n/a | yes |
| Blue Owl Technology Finance Corp. | OTF | 1 | 0 | 1 | n/a | n/a | yes |
| Blue Owl Technology Income Corp. | - | 1 | 0 | 1 | n/a | n/a | yes |
| Bozhon Precision (博众精工) | 688097.SS | 1 | 0 | 0 | n/a | n/a | no |
| Bronkhorst | - | 1 | 0 | 0 | n/a | n/a | no |
| Browave (波若威) | 3163 | 1 | 0 | 0 | n/a | n/a | no |
| CAMECO CORP | CCJ | 1 | 0 | 4 | n/a | n/a | no |
| CENTRAL PUERTO S.A. | CEPU | 1 | 0 | 6 | n/a | n/a | yes |
| CORETEC GROUP INC. | CRTG | 1 | 0 | 4 | $0 | n/a | yes |
| CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) | - | 1 | 0 | 0 | n/a | n/a | no |
| Caijian Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Calcarb / Americarb / Bay Carbon | - | 1 | 0 | 0 | n/a | n/a | no |
| Calient Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Chengdu Carbon | - | 1 | 0 | 0 | n/a | n/a | no |
| China Steel Chemical Corp | 1723 | 1 | 0 | 0 | n/a | n/a | no |
| Chinasun (Chinese CIP maker) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese furnace builders (Jiangsu, Hunan, Henan; e.g. Advanced Corporation for Materials & Equipments) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese made-in-china.com vacuum furnace vendors (for example Runjing Lab) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chugai Ro Co., Ltd. | 1964 | 1 | 0 | 0 | n/a | n/a | no |
| Colibri Technologies (科瑞技术) | 002957.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Crestec | - | 1 | 0 | 0 | n/a | n/a | no |
| Cyberstar | - | 1 | 0 | 0 | n/a | n/a | no |
| DAS Environmental Expert | - | 1 | 0 | 0 | n/a | n/a | no |
| DPC Holdings PLC | DPC | 1 | 0 | 2 | n/a | n/a | yes |
| Denka | 4061 | 1 | 0 | 0 | n/a | n/a | no |
| Dockweiler Chemicals | - | 1 | 0 | 0 | n/a | n/a | no |
| Donghai Dongfang High-purity Electronic Material | - | 1 | 0 | 0 | n/a | n/a | no |
| ECOPETROL S.A. | EC | 1 | 0 | 6 | n/a | n/a | yes |
| ENEOS Holdings | 5020 | 1 | 0 | 0 | n/a | n/a | no |
| ENI SPA | E, EIPAF | 1 | 0 | 1 | n/a | n/a | yes |
| Edwards Vacuum | - | 1 | 0 | 0 | n/a | n/a | no |
| Elevra Lithium Ltd | ELVR, SYAXF | 1 | 0 | 2 | n/a | n/a | yes |
| Elionix | - | 1 | 0 | 0 | n/a | n/a | no |
| Epsilon Carbon (Epsilon Advanced Materials) | - | 1 | 0 | 0 | n/a | n/a | no |
| Eulitha | - | 1 | 0 | 0 | n/a | n/a | no |
| Everbright Photonics (Changguang Huaxin) | 688048.SS | 1 | 0 | 0 | n/a | n/a | no |
| Everbright Photonics / Changguang Huaxin (长光华芯) | 688048.SS | 1 | 0 | 0 | n/a | n/a | no |
| Everbright Photonics / Xingyao Photonics (星钥光子) | - | 1 | 0 | 0 | n/a | n/a | no |
| FURY GOLD MINES LTD | FURY | 1 | 0 | 2 | n/a | n/a | yes |
| FitTech | - | 1 | 0 | 0 | n/a | n/a | no |
| Foremost Lithium Resource & Technology Ltd. | FMST, FMSTW | 1 | 0 | 2 | n/a | n/a | yes |
| Foxconn Interconnect Technology / Hon Hai, Luxshare, Sercomm, Flex, Plexus, Kimball Electronics | - | 1 | 0 | 0 | n/a | n/a | no |
| Fujitsu Optical Components / 1Finity | - | 1 | 0 | 0 | n/a | n/a | no |
| Furukawa Denshi (Furukawa group; exact parent not confirmed) | - | 1 | 0 | 0 | n/a | n/a | no |
| GAS TRANSPORTER OF THE SOUTH INC | TGS | 1 | 0 | 2 | n/a | n/a | yes |
| GMT Global (高明鐵) | - | 1 | 0 | 0 | n/a | n/a | no |
| GRUPO SIMEC, S.A.B. de C.V. | SIM | 1 | 0 | 6 | n/a | n/a | yes |
| GlobalWafers | 6488.TWO | 1 | 0 | 0 | n/a | n/a | no |
| Google (in-house OCS) | - | 1 | 0 | 0 | n/a | n/a | no |
| Guangchuanglian (光创联, Everbright/HGTECH-related; owner not confirmed) | - | 1 | 0 | 0 | n/a | n/a | no |
| Guangdong Fuxin Technology | 688662 | 1 | 0 | 0 | n/a | n/a | no |
| Guangzhou Yuexin (CanSemi) | - | 1 | 0 | 0 | n/a | n/a | no |
| Guojing New Material, Thermic Edge, CVT, Stanford Advanced Materials, CG Material | - | 1 | 0 | 0 | n/a | n/a | no |
| HGTech (Huagong Zhengyuan, Wuhan) | 000988.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Hakusan Mfg | - | 1 | 0 | 0 | n/a | n/a | no |
| Hakusan, Senko, Sanwa Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Hamamatsu Photonics | 6965 | 1 | 0 | 0 | n/a | n/a | no |
| Hankook Carbon | 017960 | 1 | 0 | 0 | n/a | n/a | no |
| Henan Shijia Photons (仕佳光子) | 688313.SS | 1 | 0 | 0 | n/a | n/a | no |
| Henan Shijia Photons Technology (仕佳光子) | 688313.SS | 1 | 0 | 0 | n/a | n/a | no |
| Henan Xinyu Guangke | - | 1 | 0 | 0 | n/a | n/a | no |
| Hengdong Light (珩东光) | - | 1 | 0 | 0 | n/a | n/a | no |
| Henze Boron Nitride, CreaTec Fischer, Dr. Eberl MBE-Komponenten, SVT Associates, Sumitomo Electric (in-house) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Conamic / Covantics | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics (Heraeus Group) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics / Heraeus Quarzglas | - | 1 | 0 | 0 | n/a | n/a | no |
| Hexatronic Group | HTRO | 1 | 0 | 0 | n/a | n/a | no |
| HieFo Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| Himadri Speciality Chemical | HSCL | 1 | 0 | 0 | n/a | n/a | no |
| Hitachi High-Tech | - | 1 | 0 | 0 | n/a | n/a | no |
| Hiwin Mikrosystem (大銀微系統) | 4576.TW | 1 | 0 | 0 | n/a | n/a | no |
| Hubei Feilihua Quartz Glass | 300395 | 1 | 0 | 0 | n/a | n/a | no |
| Hubei Xingfa Chemicals | 600141 | 1 | 0 | 0 | n/a | n/a | no |
| Hunan Boyun New Materials | 002297 | 1 | 0 | 0 | n/a | n/a | no |
| HyperLight Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| IGM Biosciences, Inc. | IGMS | 1 | 0 | 2 | n/a | n/a | yes |
| IHI Machinery and Furnace | - | 1 | 0 | 0 | n/a | n/a | no |
| INNOVACERA | - | 1 | 0 | 0 | n/a | n/a | no |
| INTENSITY THERAPEUTICS, INC. | INTS | 1 | 0 | 4 | n/a | n/a | yes |
| IQE plc | IQE.L | 1 | 0 | 0 | n/a | n/a | no |
| Ibiden / Netzsch Graphite / GrafTech | - | 1 | 0 | 0 | n/a | n/a | no |
| Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) | 000711 | 1 | 0 | 0 | n/a | n/a | no |
| Innolight (中际旭创) and Eoptolink (新易盛) | 300308.SZ, 300502.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Innolume GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| JCET Group / Tongfu Microelectronics / Hana Micron / Nepes (candidates) | - | 1 | 0 | 0 | n/a | n/a | no |
| JEOL | 6951.T | 1 | 0 | 0 | n/a | n/a | no |
| JFE Chemical (JFE Holdings) | - | 1 | 0 | 0 | n/a | n/a | no |
| Japan Pionics (Taiyo Nippon Sanso) | - | 1 | 0 | 0 | n/a | n/a | no |
| Jiangsu Pacific Quartz | 603688 | 1 | 0 | 0 | n/a | n/a | no |
| KELK | - | 1 | 0 | 0 | n/a | n/a | no |
| KLA (SPTS Technologies) | - | 1 | 0 | 0 | n/a | n/a | no |
| Kanken Techno | - | 1 | 0 | 0 | n/a | n/a | no |
| Kureha Corporation | 4023 | 1 | 0 | 0 | n/a | n/a | no |
| Kyocera | 6971 | 1 | 0 | 0 | n/a | n/a | no |
| Kyverna Therapeutics, Inc. | KYTX | 1 | 0 | 2 | n/a | n/a | yes |
| Laile Optoelectronics (来勒光电) | - | 1 | 0 | 0 | n/a | n/a | no |
| Lante Optics (蓝特光学) | 688127.SS | 1 | 0 | 0 | n/a | n/a | no |
| Lanxess (Chemtura legacy aluminium alkyls) | LXS | 1 | 0 | 0 | n/a | n/a | no |
| LayTec AG | - | 1 | 0 | 0 | n/a | n/a | no |
| Leishen Technology (镭神技术) | - | 1 | 0 | 0 | n/a | n/a | no |
| Leybold | - | 1 | 0 | 0 | n/a | n/a | no |
| Lianxun Instruments (联讯仪器) | 688808.SS | 1 | 0 | 0 | n/a | n/a | no |
| Liechi Intelligent (猎奇智能) | - | 1 | 0 | 0 | n/a | n/a | no |
| Linn High Therm GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Linton Crystal Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Longhua Technology Group | 300263 | 1 | 0 | 0 | n/a | n/a | no |
| MATERIALISE NV | MTLS | 1 | 0 | 6 | n/a | n/a | yes |
| MPI Corporation | 6223 | 1 | 0 | 0 | n/a | n/a | no |
| Main Street Capital CORP | MAIN | 1 | 0 | 21 | n/a | n/a | yes |
| Maruwa | 5344 | 1 | 0 | 0 | n/a | n/a | no |
| MediaTek Inc. | 2454 | 1 | 0 | 0 | n/a | n/a | no |
| Merck KGaA (EMD Electronics / SAFC) | MRK | 1 | 0 | 0 | n/a | n/a | no |
| Mersen | MRN | 1 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Chemical Group | 4188 | 1 | 0 | 0 | n/a | n/a | no |
| Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) | 4183 | 1 | 0 | 0 | n/a | n/a | no |
| Montage Technology (澜起科技) | 688008 (STAR MARKET, HKEX LISTING STATUS UNVERIFIED) | 1 | 0 | 0 | n/a | n/a | no |
| Murano Global Investments Plc | MRNO, MRNOW | 1 | 0 | 1 | n/a | n/a | yes |
| Mycronic (MRSI Systems) | MYCR.ST | 1 | 0 | 0 | n/a | n/a | no |
| Mycronic AB (MRSI Systems) | MYCR | 1 | 0 | 0 | n/a | n/a | no |
| NANOVIRICIDES, INC. | NNVC | 1 | 0 | 4 | $0 | n/a | yes |
| NATIONAL STEEL CO | SID | 1 | 0 | 8 | n/a | n/a | yes |
| NOVARTIS AG | NVS, NVSEF | 1 | 0 | 1 | n/a | n/a | yes |
| Nanjing Germanium Co. and other Chinese private makers (Sichuan Western Minmetals, Emei Semiconductor) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nanobiotix S.A. | NBTX, NNBXF | 1 | 0 | 4 | n/a | n/a | yes |
| National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic | 688126 | 1 | 0 | 0 | n/a | n/a | no |
| Naura Technology Group | 002371 | 1 | 0 | 0 | n/a | n/a | no |
| Nautilus Biotechnology, Inc. | NAUT | 1 | 0 | 12 | n/a | n/a | yes |
| Nichia Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| Nikkiso Co. | 6376 | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Carbon Co., Ltd. | 5302 | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Steel Chemical & Material (Nippon Steel) | - | 1 | 0 | 0 | n/a | n/a | no |
| Niterra (NTK Ceratec) | 5334 | 1 | 0 | 0 | n/a | n/a | no |
| Nova Minerals Ltd | NVA, NVA-WT | 1 | 0 | 1 | n/a | n/a | yes |
| Nu Instruments (AMETEK/Spectro) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nyrstar (Auby, France; Port Pirie, Australia) | - | 1 | 0 | 0 | n/a | n/a | no |
| OFS Capital Corp | OFS, OFSSH, OFSSO | 1 | 0 | 14 | n/a | n/a | yes |
| Okmetic Oy | - | 1 | 0 | 0 | n/a | n/a | no |
| Omnitron Sensors | - | 1 | 0 | 0 | n/a | n/a | no |
| Optorun | 6235 | 1 | 0 | 0 | n/a | n/a | no |
| Other candidates not verified: Hua Te Gas (688268), CSSC Special Gases/Peric (688146), Jinhong Gas (688106), Sumitomo Seika, Resonac, SK Specialty, Air Products | - | 1 | 0 | 0 | n/a | n/a | no |
| Oulai New Materials | 688530 | 1 | 0 | 0 | n/a | n/a | no |
| Oxide Corporation | 6521.T | 1 | 0 | 0 | n/a | n/a | no |
| POSCO Future M | 003670 | 1 | 0 | 0 | n/a | n/a | no |
| Pall Corporation (Danaher) | - | 1 | 0 | 0 | n/a | n/a | no |
| Palomar Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Phononic | - | 1 | 0 | 0 | n/a | n/a | no |
| PicoCELA Inc. | PCLA | 1 | 0 | 2 | n/a | n/a | yes |
| PicoJool | - | 1 | 0 | 0 | n/a | n/a | no |
| Plasma-Therm | - | 1 | 0 | 0 | n/a | n/a | no |
| Powertech Technology Inc. (PTI) | 6239 | 1 | 0 | 0 | n/a | n/a | no |
| Process Insights / Michell (Process Sensing Technologies) | - | 1 | 0 | 0 | n/a | n/a | no |
| Prysmian (incl. Draka) | PRY | 1 | 0 | 0 | n/a | n/a | no |
| Prysmian S.p.A. | PRY | 1 | 0 | 0 | n/a | n/a | no |
| QS Energy, Inc. | QSEP | 1 | 0 | 1 | $0 | n/a | yes |
| RASA Industries | 4022 (UNVERIFIED FROM MEMORY) | 1 | 0 | 0 | n/a | n/a | no |
| Rain Carbon Inc. (Rain Industries) | RAIN | 1 | 0 | 0 | n/a | n/a | no |
| Raith | - | 1 | 0 | 0 | n/a | n/a | no |
| Raith GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Remtec | - | 1 | 0 | 0 | n/a | n/a | no |
| Ruideer / Sinter HIP Furnace (listing site) | - | 1 | 0 | 0 | n/a | n/a | no |
| Runjing Lab (Made-in-China supplier) | - | 1 | 0 | 0 | n/a | n/a | no |
| Russian and Korean refiners (unnamed) | - | 1 | 0 | 0 | n/a | n/a | no |
| SA Materials (vendor) | - | 1 | 0 | 0 | n/a | n/a | no |
| SAES Getters (SAES Pure Gas) | SG | 1 | 0 | 0 | n/a | n/a | no |
| SECO/WARWICK | SWG | 1 | 0 | 0 | n/a | n/a | no |
| SECO/WARWICK S.A. | SWG | 1 | 0 | 0 | n/a | n/a | no |
| SMIC (pre-development) | 0981.HK, 688981.SS | 1 | 0 | 0 | n/a | n/a | no |
| SPTS Technologies (KLA) | - | 1 | 0 | 0 | n/a | n/a | no |
| SUMCO Corporation | 3436 | 1 | 0 | 0 | n/a | n/a | no |
| Samco Inc | 6387 | 1 | 0 | 0 | n/a | n/a | no |
| Samsung Corning Advanced Glass | - | 1 | 0 | 0 | n/a | n/a | no |
| Samsung Electronics (Foundry) | 005930.KS | 1 | 0 | 0 | n/a | n/a | no |
| Santec Holdings | 6777 | 1 | 0 | 0 | n/a | n/a | no |
| Sanwa Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Schott | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology / Bay Carbon / Americarb / Calcarb / ZYP Coatings / Stanford Advanced Materials | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Xycarb Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| SemiGen | - | 1 | 0 | 0 | n/a | n/a | no |
| Semicera | - | 1 | 0 | 0 | n/a | n/a | no |
| Semight | - | 1 | 0 | 0 | n/a | n/a | no |
| Sensei Biotherapeutics, Inc. | FTH | 1 | 0 | 1 | n/a | n/a | yes |
| Senyi Quantum (森意量子) | - | 1 | 0 | 0 | n/a | n/a | no |
| Shaanxi Indium Jie | - | 1 | 0 | 0 | n/a | n/a | no |
| Sheetak Inc. | - | 1 | 0 | 0 | n/a | n/a | no |
| Shenzhen Mingpu Magnetoelectric (铭普光磁) | 002902.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Shimadzu Corporation | 7701 | 1 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Handotai (Shin-Etsu Chemical) | - | 1 | 0 | 0 | n/a | n/a | no |
| Shincron | - | 1 | 0 | 0 | n/a | n/a | no |
| Shinko Yogyo (Kakino) / Thermonic ENG / Centorr Vacuum Industries / Ipsen | - | 1 | 0 | 0 | n/a | n/a | no |
| Sichuan Western Minmetals (and other Chinese refiners) | - | 1 | 0 | 0 | n/a | n/a | no |
| Sichuan Western Minmetals / Emei Semiconductor Material / Shandong Humon / Haichen Optoelectronic / Jiangxi Deyi | - | 1 | 0 | 0 | n/a | n/a | no |
| Sinopack (Zhongci Electronics, CETC 13th institute) | 003031 | 1 | 0 | 0 | n/a | n/a | no |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | SIVE.ST | 1 | 0 | 0 | n/a | n/a | no |
| Soitec | SOI.PA | 1 | 0 | 0 | n/a | n/a | no |
| Soitec S.A. | SOI | 1 | 0 | 0 | n/a | n/a | no |
| Source Photonics | - | 1 | 0 | 0 | n/a | n/a | no |
| Stellantis N.V. | STLA | 1 | 0 | 3 | n/a | n/a | yes |
| Sumitomo Metal Mining | 5713 | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Osaka Cement | 5232 | 1 | 0 | 0 | n/a | n/a | no |
| Suruga Seiki | - | 1 | 0 | 0 | n/a | n/a | no |
| Swagelok Company | - | 1 | 0 | 0 | n/a | n/a | no |
| TOYO Automation (東佑達) | - | 1 | 0 | 0 | n/a | n/a | no |
| TOYO Automation, GMT Global, Allring Tech, FitTech | - | 1 | 0 | 0 | n/a | n/a | no |
| TRUMPF Photonic Components | - | 1 | 0 | 0 | n/a | n/a | no |
| TSMC | 2330, 2330.TW, TSM | 1 | 0 | 0 | n/a | n/a | no |
| Tark Thermal Solutions (formerly Laird Thermal Systems) | - | 1 | 0 | 0 | n/a | n/a | no |
| Teck Resources Ltd (Trail Operations) | TECK, TECK.B | 1 | 0 | 0 | n/a | n/a | no |
| Tecnisco | - | 1 | 0 | 0 | n/a | n/a | no |
| Thunder Power Holdings, Inc. | AIEV | 1 | 0 | 1 | n/a | n/a | yes |
| Tiger Optics | - | 1 | 0 | 0 | n/a | n/a | no |
| Tong Hsing Electronic (同欣電子) | 6271 (FROM MEMORY, UNVERIFIED) | 1 | 0 | 0 | n/a | n/a | no |
| Tongding Interconnection Information | 002491.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Tosoh Finechem | - | 1 | 0 | 0 | n/a | n/a | no |
| Tuguan Semiconductor | - | 1 | 0 | 0 | n/a | n/a | no |
| ULTRAPAR HOLDINGS INC | UGP | 1 | 0 | 3 | n/a | n/a | yes |
| ULVAC / SENTECH / Evatec / Trion / Corial | - | 1 | 0 | 0 | n/a | n/a | no |
| UMC / Wavetek (foundry partner) | 2303 | 1 | 0 | 0 | n/a | n/a | no |
| UP Chemical (subsidiary of Jiangsu Yoke Technology) | - | 1 | 0 | 0 | n/a | n/a | no |
| Union Optech (宇瞳光学) | 300790.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Ushio | 6925.T | 1 | 0 | 0 | n/a | n/a | no |
| Vaxcyte, Inc. | PCVX | 1 | 0 | 13 | n/a | n/a | yes |
| Vera Therapeutics, Inc. | VERA | 1 | 0 | 4 | n/a | n/a | yes |
| Vertilite (Changzhou) | - | 1 | 0 | 0 | n/a | n/a | no |
| Vistec Electron Beam | - | 1 | 0 | 0 | n/a | n/a | no |
| WONIK QnC | 074600 | 1 | 0 | 0 | n/a | n/a | no |
| Wafer Technology Ltd (IQE subsidiary) | - | 1 | 0 | 0 | n/a | n/a | no |
| Weidun / Guangdong Xiandao (as named in article) | - | 1 | 0 | 0 | n/a | n/a | no |
| Weijian Intelligent (微见智能) | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Tianyuan (acquired InP epi entrant) | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Tianyuan / Zhongxun Semiconductor | - | 1 | 0 | 0 | n/a | n/a | no |
| X-FAB Silicon Foundries | XFAB.PA | 1 | 0 | 0 | n/a | n/a | no |
| Xiamen Powerway Advanced Material | - | 1 | 0 | 0 | n/a | n/a | no |
| Xiangshang Carbon / Henergy / Guojing New Material | - | 1 | 0 | 0 | n/a | n/a | no |
| Yelo | - | 1 | 0 | 0 | n/a | n/a | no |
| Young Poong Corp. (Seokpo smelter) | 000670 | 1 | 0 | 0 | n/a | n/a | no |
| Yuanjie Semiconductor | 688498 | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Chihong Zinc & Germanium | 600497 | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao | 002428.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) | 002428 | 1 | 0 | 0 | n/a | n/a | no |
| Zhejiang Futong Optical Fibre Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Zhongji Innolight | 300308.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) | 600961 | 1 | 0 | 0 | n/a | n/a | no |
| ams OSRAM | AMS | 1 | 0 | 0 | n/a | n/a | no |
| k-Space Associates | - | 1 | 0 | 0 | n/a | n/a | no |
