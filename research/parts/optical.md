# Optical interconnect for AI data centers (pluggable transceivers, co-packaged optics, optical circuit switches) down to compound semiconductor materials and their equipment: who supplies each part (from SEC filings)

Built 2026-12-11 from SEC EDGAR filings made 2023-12-12 to 2026-12-11. A filer is listed when its reports use the part's name near wording such as "we manufacture" or "we supply". "Hits" counts matching filings: more hits means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed separately as buyers.

[note kept private]

## 800G/1.6T pluggable optical transceivers (DR/FR/SR, incl. LPO/LRO and AOC variants)

A pluggable transceiver is a small metal module that plugs into the front of a switch or server network card. It turns the chip's electrical signals into pulses of laser light that travel down a glass fiber, and turns incoming light back into electricity. Inside are a laser (an indium-phosphide EML, or a continuous laser feeding a silicon-photonics chip, or a VCSEL for short links), light detectors, a signal-processing chip (DSP), amplifiers and drivers, tiny lenses, isolators and a fiber connector, aligned to micron accuracy by precision machines and burned in for reliability. Each AI GPU needs several modules. Chinese assemblers (Innolight, Eoptolink) lead by volume; Coherent, Lumentum and AOI are the main US-listed makers (press share estimates, hypothesis). Assembly scales in months; the hard parts are upstream (200G-per-lane lasers, 3nm DSPs, InP substrates) and months-long hyperscaler qualification.

- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: pluggable optical transceivers
  > (“Coherent,” the “Company,” “we,” “us,” or “our”), is a vertically integrated manufacturing company that develops, manufactures, and markets lasers, transceivers, and other optical and optoelectronic devices, modules, and systems, as well as engineered materials, for use in the data center, communications and industrial markets.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Infinera Corp (reporting: terminated 2025-03-10 (15-12G 0001193125-25-050331); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000146); former ticker INFN) 4 hits, 10-K filed 2025-02-28 [makes it]
  Checked: pluggable optical transceivers (telecom/coherent focus, plus pluggables)
  > Our subsystems solutions include a line of high-performance transmit-receive optical sub-assemblies, innovative programmable DSPs and a line of high-performance, intelligent pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1138639/000113863925000035/infn-20241228.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 3 hits, also in our research, 10-Q filed 2026-11-05 [makes it]
  Checked: data center transceivers
  > In the U.S., at its corporate headquarters and manufacturing facilities in Sugar Land, Texas, the Company primarily manufactures lasers and laser components as well as certain of its data center transceivers and performs research and development activities for laser component and optical module products and certain data center transceiver products.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01 [supplies inputs or tools]
  Checked: chip-scale optical engines (optical interposer) and light sources for transceivers
  > We believe that products incorporating the Company’s unique technology will enable POET to capture a significant share of this large market, especially at the cutting edge of higher speeds, particularly as AI-driven data centers increasingly deploy 800G optical transceivers and are actively looking for 1.6T and eventually 3.2T capabilities Light Source Markets There are numerous established companies and start-ups addressing the need to lower power consumption and increase the efficiency of the GPUs and memory devices typically used in AI systems.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [supplies inputs or tools]
  Checked: electro-optic polymer material for modulators in transceivers
  > Optical Transceivers and Co-Packaged Optics Architectures Most data center optical interconnects today are implemented using pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Accelink Technologies (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Datacom and telecom transceivers
- Eoptolink (SZSE ChiNext:300502; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 800G/1.6T pluggables, LPO
- HGTech (Huagong Zhengyuan, Wuhan) (SZSE:000988; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Datacom transceivers; named a top-3 Chinese supplier
- Hisense Broadband (no ticker) [research]
  > Datacom transceivers
- Lumentum Holdings Inc. (LITE) [research]
  > Cloud (data center) transceivers, plus laser chips and laser assemblies
- Source Photonics (no ticker) [research]
  > Datacom transceivers
- Zhongji Innolight (SZSE ChiNext:300308; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Zhongji Innolight Co., Ltd./ADR (CIK 2150915); not verified as this company)) [research]
  > 800G/1.6T DSP and LPO pluggables, largest by share

## Co-packaged / near-packaged optics engines and external laser source (ELS) modules

Today an AI switch sends data to a pluggable optical module at the front panel through a long electrical trace, which burns power. A co-packaged optics (CPO) engine moves the electrical-to-light conversion onto or next to the switch chip itself, so the electrical path is a few millimetres and the switch uses far less power per bit. The optical engine is a small silicon photonics chip that encodes data onto light, plus tiny driver/receiver chips, stacked or bonded to the switch. Lasers are the most failure-prone parts and are hot, so they are placed in a separate pluggable box (the external laser source, ELS) at the front panel and their light is sent through fibre to the engine. Engines are made at silicon-photonics foundries (TSMC, Tower, GlobalFoundries) and then assembled in advanced packaging (TSMC COUPE, ASE, Amkor) with micron-accurate fibre alignment. Nvidia (with TSMC) and Broadcom dominate system designs; the laser supply (Lumentum, Coherent, Sumitomo and others) and advanced-packaging capacity are the hard parts. Difficulty: yield of stacking photonic and electronic dies, fibre attach, laser reliability and serviceability, and competition for CoWoS-class packaging with accelerators.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01 [supplies inputs or tools]
  Checked: co-packaged optics / silicon photonics packaging and assembly services
  > Notable technologies include ASEH’s FOWLP (Fan-Out Wafer-Level Package), high-density RDL-based Fanout Package-on-Package (FOPoP), Fanout Chip-on-Substrate (FOCoS), Fanout Chip-on-Substrate-Bridge (FOCoS-Bridge), Fanout System-in-Package (FOSiP), Through Silicon Via (TSV)-based 2.5D and 3D IC, along with Co-Packaged Optics processing capabilities.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- Lumentum Holdings Inc. (LITE) 6 hits, also in our research, 10-K filed 2026-08-17 [supplies inputs or tools]
  Checked: high-power laser sources and arrays and packaging for CPO (external laser source)
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- COHERENT CORP. (COHR) 4 hits, also in our research, 10-Q filed 2026-11-04 [makes it]
  Checked: co-packaged optics
  > This segment sells primarily into the datacenter and communications market, including transceivers, co-packaged optics, optical circuit switches, systems, subsystems, modules, components, optics, and semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm
- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: optical and electrical probing and test systems for silicon photonics and CPO devices
  > We are collaborating with certain customers to transition from the lab to the fab with co-packaged optics, which is poised to revolutionize chip-to-chip communication in the data center by significantly reducing power consumption at high data rates.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- VEECO INSTRUMENTS INC (VECO) 4 hits, 10-Q filed 2026-11-04 [only mentions it]
  > Hyperscalers and their suppliers are advancing higher-speed pluggable transceivers and, over the longer term, near-package and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, also in our research, 10-K filed 2026-02-20 [only mentions it]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [only mentions it]
  > Quantum dot lasers are being evaluated in the industry for potential advantages that include high power handling, reliability, and low noise, which may be relevant to data center interconnects, co-packaged optics, sensing, and quantum applications.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Lightwave Logic, Inc. (LWLG) 2 hits, 10-K filed 2026-03-20 [supplies inputs or tools]
  Checked: electro-optic polymer material for modulators used in CPO architectures
  > Optical Transceivers and Co-Packaged Optics Architectures Most data center optical interconnects today are implemented using pluggable optical transceivers.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Marvell Technology, Inc. (MRVL) 2 hits, also in our research, 10-K filed 2026-03-11 [supplies inputs or tools]
  Checked: optical DSPs, drivers, TIAs, silicon photonics and CPO-capable custom ASIC platform
  > These custom offerings are built on our proven ASIC platform which leverages a broad suite of differentiated Marvell intellectual property including ultra-high-speed SerDes, ARM compute, security, storage, silicon photonics and advanced packaging, including die to die interconnects, chiplets, co-packaged optics (“CPO”) and custom high-bandwidth memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- Ayar Labs / Lightmatter / Celestial AI / Ranovus / Nubis (Ciena acquired) (no ticker) [research]
  > Optical I/O and CPO engines (Ciena acquired Nubis, per 10-K)
- Broadcom (AVGO) [research]
  > Bailly/Davisson CPO switch with in-house SiPh engines
- Celestica (CLS) [research]
  > Designs and builds CPO Ethernet switch systems (hyperscaler program award)
- Furukawa Electric (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ELS / laser source; reported sample shipments
- GlobalFoundries (GFS) [research]
  > SiPh and SiGe capacity for CPO/NPO (Marvell agreement)
- Guangchuanglian (光创联, Everbright/HGTECH-related; owner not confirmed) (no ticker) [research]
  > ELS external light source module; trial production Q3-Q4 2026, volume Q1 2027
- NVIDIA (NVDA) [research]
  > Designs Quantum-X and Spectrum-X Photonics CPO switches; engines made with TSMC COUPE
- POET Technologies Inc. (POET) [research]
  > Optical Interposer-based optical engines for 800G/1.6T pluggables and CPO/NPO/LPO formats, plus LightBar O-band and C-band external light source modules
- Shenzhen Mingpu Magnetoelectric (铭普光磁) (SZSE:002902; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ELS samples delivered
- Sumitomo Electric (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > High-power CW lasers (one of top-3 laser suppliers per Fact.MR via SemiEngineering); CPO ELS supply not verified
- Suzhou TFC Optical Communication (T&S) (SZSE ChiNext:300394; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > FAU and ELS external laser source for CPO; CPO products in delivery
- TSMC (COUPE) (TSM, TSMWF (type unknown), TWSE:2330) [research]
  > SiPh PIC fab and COUPE EIC-on-PIC stacking for Nvidia engines
- Tower Semiconductor (TSEM) [research]
  > SiPh PIC foundry for engines; CPO platform prototyping
- UMC (UMC, TWSE:2303) [research]
  > SiPh foundry (imec iSiPP300 licence, CPO-compatible); not yet volume

## Optical circuit switches (OCS)

An optical circuit switch is a box with many fiber ports (for example 300 in, 300 out) that connects any input fiber to any output fiber by steering the light itself, without converting it to electricity and back. In an AI cluster it supplements or replaces electrical packet switches in the spine or scale-up network, so links can be rewired in software to match a training job. With no conversion and no packet processing it uses much less power and does not need replacing when link speeds rise. Lumentum builds its switches around tiny MEMS mirror arrays that tilt to aim light between fiber collimator arrays; Coherent uses liquid-crystal beam steering; Polatis (HUBER+SUHNER) uses piezo beam steering; robotic patch panels physically move fiber connectors. Google designed its own OCS for its data centers and does not sell them. Supply is concentrated because the mirror chips, precision fiber alignment, packaging and control software are hard to make at good yield.

- Lumentum Holdings Inc. (LITE) 12 hits, also in our research, 10-K filed 2026-08-17 [makes it]
  Checked: optical circuit switches
  > This includes optical modules, optical circuit switches, and industrial lasers such as short-pulse solid-state lasers and kilowatt-class fiber lasers.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- COHERENT CORP. (COHR) 8 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: optical circuit switches
  > ....high-definition multimedia interface (HDMI); high-electron-mobility transistor (HEMT); indium phosphide (InP); infrared (IR); integrated circuit (IC); intellectual property (IP); kilowatt (kW); light-emitting diode (LED); machine learning (ML); millimeter (mm); nanometer (nm); near-infrared (NIR); optical circuit switches (OCS); optically pumped semiconductor laser (OPSL); organic light-emitting diode (OLED); original equipment manufacturer (OEM); photonic integrated circuits (PICs); polymerase chain reaction (PCR); printed circuit board (PCB); radio frequency (RF); research and development (...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Accelink Technologies (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 320x320 OCS shown at OFC 2026 (per market report)
- Calient Technologies (no ticker) [research]
  > 3D MEMS optical circuit switches
- DiCon Fiberoptics (no ticker) [research]
  > MEMS optical switches
- Eoptolink (Zhongji-class transceiver maker) (SZSE:300502; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > NX200 and NX300 OCS products shown at OFC 2026; OCP OCS project member
- Google (in-house OCS) (GOOGL, GOOG, GOOGM (preferred), GOOGN (type unknown)) [research]
  > In-house MEMS OCS for own data centers; not sold
- Polatis (HUBER+SUHNER) (parent SIX:HUBN) [research]
  > Piezo beam-steering optical circuit switches
- UTStarcom Holdings Corp. (UTSI) [research]
  > Developing OCS for scale-up and scale-out AI data centers

## Data center fiber cabling and multifiber connectivity (high-fiber-count trunks, MPO/MMC, TMT/MT ferrules)

Every GPU rack, leaf switch, spine switch and optical circuit switch in an AI data center is joined by glass fiber, and a single large cluster needs millions of fiber-kilometres. The fibre is a hair-thin strand of ultra-pure silica drawn from a glass rod called a preform; strands are bundled into cables and fitted with connectors. A multi-fiber connector (MPO, or the newer smaller MMC) lines up 12 to 32 strands at once. Alignment depends on a precision-moulded plastic or ceramic ferrule (MT, or the newer TMT, which uses micro-lenses so the fibre ends do not touch). The hard parts are making preforms and drawing fibre at scale, which takes years of plant build and a few large glassmakers, and moulding ferrules to sub-micron tolerance, where only a handful of firms qualified. Corning, the Japanese cable makers (Fujikura, Sumitomo Electric, Furukawa) and Chinese giants (YOFC, Hengtong, ZTT) dominate fibre. US Conec dominates MT/TMT ferrules and Corning is a licensee of its TMT technology. Fibre has been short and priced up several-fold in 2026.

- VIAVI SOLUTIONS INC. (VIAV) 1 hits, 10-K filed 2026-08-13 [only mentions it]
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
- FOCI Fiber Optic Communications (TPEx:3363; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MT ferrule assemblies, FAU
- FiberHome Telecommunication Technologies (SSE:600498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fibre and cable
- Fujikura Ltd. (TSE:5803; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Fujikura Ltd/ADR (CIK 2043424); not verified as this company)) [research]
  > Fibre, high-count ribbon cable, MPO and fusion splicers
- Furukawa Electric (incl. OFS) (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fibre, rollable ribbon cable; OFS in US
- Hakusan Mfg (no ticker) [research]
  > MT/TMT ferrules, second source
- Hengtong Optic-Electric (SSE:600487; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Preforms, fibre, cable, MPO
- Hexatronic Group (Nasdaq Stockholm:HTRO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fibre cable, microduct and data center connectivity (knowledge only)
- Optical Cable Corporation (OCC) [research]
  > Fiber optic and copper data communication cabling and connectivity for enterprise, data center and harsh-environment markets
- Prysmian S.p.A. (PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) [research]
  > Optical fibre and high-count ribbon cable
- Sanwa Technologies (no ticker) [research]
  > Ferrules and connectors
- Senko Advanced Components (no ticker) [research]
  > MPO, SN-MT, MMC-class connectors
- Sterlite Technologies (NSE:STLTECH; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical fibre and cable
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > Fibre, ribbon cable, MT connectors
- Suzhou TFC Optical Communication (Tianfu) (SZSE ChiNext:300394; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MT ferrule assemblies, FAU, passive components
- US Conec (no ticker) [research]
  > MT and TMT ferrules, MPO/MMC components; originator of PRIZM TMT
- Yangtze Optical Fibre and Cable (YOFC) (SSE:601869, HKEX:6869; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Preforms, fibre, cable
- Zhongtian Technology (ZTT) (SSE:600522; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fibre, cable

## InP electro-absorption modulated lasers (EML), 100G/200G per lane

An EML is the tiny light source inside most single-mode optical transceivers, the plug-in modules that link AI servers and switches. One section of the chip is a laser making steady light; the next section is a very fast shutter (the modulator) that switches the light on and off billions of times a second to carry data. Both are grown together on an indium phosphide wafer by depositing atom-thin layers (epitaxy), then etched, given a fine grating that fixes the colour, polished and coated at the ends, and burn-in tested. Lumentum, Broadcom, Mitsubishi Electric, Coherent and Sumitomo Electric dominate; Chinese entrants such as Yuanjie are still validating 200G. It is hard because laser and shutter need different layers on one chip, 200G leaves little bandwidth and yield margin, and customers demand long reliability proof. Per TrendForce (search snippet) the limit is qualified high-yield 200G capacity, not raw InP, and Nvidia has reserved much capacity, pushing lead times past 2027.

- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: InP EMLs, VCSELs, EEL lasers and photodiodes for datacom transceivers
  > ....on Form 10-K: artificial intelligence (AI); bismuth telluride (Bi 2 Te 3 ); carbon dioxide (CO 2 ); continuous wave (CW); co-packaged optics (CPO); datacenter interconnect (DCI); deep ultraviolet (DUV); digital signal processor (DSP); edge-emitting laser (EEL); electron-absorption modulated laser (EML); environmental, social, and governance (ESG); fifth-generation (5G) wireless; fourth-generation (4G) wireless; gallium arsenide (GaAs); gallium antimonide (GaSb), gallium nitride (GaN); gigabit per second (G); high-definition multimedia interface (HDMI); high-electron-mobility transistor (HEMT)...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01 [only mentions it]
  > Earlier in his career, Dan led the development of photonic engines incorporating high speed lasers and EMLs, including the first uncooled EML module in a low cost TO platform.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Credo Technology Group Holding Ltd (CRDO) 1 hits, 10-K filed 2026-06-15 [only mentions it]
  > These families include 4×100G and 8×100G DSPs with multiple integrated laser‑driver options for silicon photonics, EML, and VCSEL‑based solutions.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [supplies inputs or tools]
  Checked: MOCVD epitaxy, etch and facet-coating tools for InP laser fabrication
  > At the same time, hyperscalers continue to advance optical networking architectures, including evolution of EML pluggables, Silicon Photonics pluggables, as well as the longer-term solutions of near-package and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Accelink Technologies (光迅科技) (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house EML chips (small-batch trial production)
- Broadcom (AVGO) [research]
  > InP EMLs and side-emitting lasers from its internal fab
- [note kept private]
  > 200G EML chips (sampling and customer validation); also building an 8-inch SiPh line
- Furukawa Electric (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Historic 10G/25G EML and DFB lasers; 200G status unknown
- Hisense Broadband (Hisense Visual Technology) (parent SSE:600060) [research]
  > Reported in-house laser chip work; unchecked
- Lumentum Holdings (LITE) [research]
  > InP EML chips (100G/200G per lane) made in-house in its InP fabs, including Sagamihara, Japan; also lasers for CPO
- LuxNet Corporation (華星光通) (TPEx:4979; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > EML laser line (volume production started Q3 2026); also back-end processing of LandMark CW lasers
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 100G/200G EML chips at its High Frequency & Optical Device Works (Itami) and an affiliate plant
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > InP lasers. Strong in CW-DFB; its EML volume is not confirmed in this pass EML chips and TOSA
- Yuanjie Semiconductor Technology (源杰科技) (SSE STAR:688498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP laser chips: 100G EML (validated), 200G EML (in customer validation), and high-power CW DFB (its main data-center product)

Buyers (they say they purchase it): New Gold Inc. /FI (reporting: terminated 2026-03-30 (15-12G 0000800166-26-000016); equity: delisted 2026-03-20 (25-NSE 0001143313-26-000018); former ticker NGD); PROPERTYGURU GROUP LTD (reporting: terminated 2024-12-23 (15-12G 0001140361-24-050181); equity: delisted 2024-12-13 (25-NSE 0000876661-24-001164); former ticker PGRU)

## High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source)

A continuous-wave (CW) DFB laser is a tiny indium phosphide (InP) semiconductor chip, a few tenths of a millimetre across, that emits a steady, single-colour beam of infrared light at about 1310 nm. Silicon photonics transceivers and co-packaged optics cannot make light themselves, because silicon does not lase. A separate laser supplies the beam, and a silicon modulator switches it on and off to carry data. Each 800G/1.6T DR8 module needs several such lasers. In co-packaged optics (CPO) the lasers move into a pluggable external laser source (ELS) module next to the switch, with a higher power per chip of about 70 mW up to 300-400 mW. The chips are made by growing thin crystal layers on an InP wafer in a reactor (MOCVD). A grating is then etched in to fix the colour (the 'DFB' part), the wafer is cut into bars, the ends are coated, and each chip is cut out, tested and run in a burn-in oven to weed out early failures. Few firms can do this at high yield: Broadcom and Sumitomo Electric lead, followed by Coherent and LandMark/LuxNet, and about 74% of capacity sits with the top suppliers (TrendForce, via press). It is hard because high power, low noise and 10-year reliability must all be achieved together, InP wafers are small and fragile, and long equipment lead times plus labour-heavy cutting and burn-in limit how fast output can grow.

- COHERENT CORP. (COHR) 2 hits, also in our research, 10-K filed 2024-08-16 [makes it]
  Checked: InP diode lasers (CW/DFB-type) for datacom and consumer markets
  > ...de from InP materials. Coherent has multiple InP fabs in the U.S. and Europe; two of them are moving to 6-inch wafer capability. For Level 1 link distances greater than 100 m, transceivers based on silicon photonics may be used. All silicon photonics products, including some of our own, need an InP CW laser to generate the light. For Level 1 links greater than 100 m, and for telecom access (2-10 km), electro-absorption modulated lasers, or EMLs, may be used. We manufacture 100G/lane EMLs to support 400G and 800G transceivers, such as our EML-based 800G DR8 transceiver, and we introduced our 20...
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [supplies inputs or tools]
  Checked: MOCVD InP epitaxy tools for high-power CW laser wafers
  > First, the exponential growth of optical connectivity bandwidth requirement due to agentic AI, leading to a corresponding growth in high-power InP Continuous Wave laser demand and thus InP epitaxy.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Accelink Technologies (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical chips incl. lasers; CW unverified
- Applied Optoelectronics (AAOI) [research]
  > In-house InP laser chips (MBE/MOCVD) incl. CW lasers; showed a 400 mW CW ELSFP
- Broadcom (AVGO) [research]
  > High-power CW DFB lasers from its internal InP fab
- [note kept private]
  > High-power laser chips; CW DFB involvement unverified (hypothesis)
- Furukawa Electric (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > DFB laser diode chips, including 100 mW, for ELSFP external laser sources for CPO; 8- and 16-channel ELS modules
- GCS Holdings (環宇-KY) (TPEx:4991; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 70 mW CW DFB lasers (in volume production, small shipments) and 200G photodiodes; 100 mW CW in development InP/GaAs foundry; CW DFB per map record
- Henan Shijia Photons Technology (仕佳光子) (SSE STAR:688313; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 70-100 mW CW DFB laser chips (small batch to batch shipments); also AWG chips, MPO/MMC and FAU-related passives DFB/CW laser chips (hypothesis, own knowledge; not verified)
- HieFo Corporation (no ticker) [research]
  > High-efficiency 70 mW O-band CW lasers for SiPh transceivers (launched 2025); spun out of Emcore's chip business
- LandMark Optoelectronics (聯亞光電) (TPEx:3081; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP epitaxial wafers and CW DFB laser front end for SiPh/CPO light sources. Orders exceed capacity. CW-DFB laser chips and InP epiwafers
- Lumentum Holdings (LITE) [research]
  > High-power CW laser sources and laser arrays for CPO external laser sources (ELSFP)
- LuxNet Corporation (華星光通) (TPEx:4979; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > CW laser back end (chip processing, testing, burn-in) for LandMark epi
- MACOM Technology Solutions (MTSI) [research]
  > 75 mW and 100 mW CW lasers for 1.6T SiPh (qualifying); InP/GaAs fabs in North Carolina and France
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > EML leader; CW unverified
- Sivers Semiconductors (Sivers Photonics, Glasgow) (Nasdaq Stockholm:SIVE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SIVERS SEMICONDUCTORS AB/ADR (CIK 2157475); not verified as this company)) [research]
  > InP DFB laser arrays (CW) for CPO external light sources; high-power ELS development
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > CW DFB laser dies on its own InP substrates (vertically integrated)
- Yuanjie Semiconductor Technology (源杰科技) (SSE STAR:688498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-power CW DFB laser chips for SiPh modules (main growth driver) CW DFB laser chips (map record, source not re-opened)

Buyers (they say they purchase it): CUTERA INC (reporting: terminated 2025-03-31 (15-12G 0001628280-25-015611); equity: delisted 2025-07-16 (25-NSE 0001354457-25-000682); former ticker CUTR)

## GaAs VCSELs (100G/200G per lane, multimode SR links and AOCs)

A VCSEL is a tiny laser that shines light straight up out of the surface of a chip, rather than out of a cut edge as in other lasers. Because it emits from the surface, thousands can be tested on the wafer before it is cut up, which keeps cost and power low. In AI data centers it is the light source inside short multimode fiber links (a few meters to about 100 m) and active optical cables between a switch and servers or accelerators in the same row. It is made by growing dozens of ultra-thin layers of gallium arsenide and aluminium gallium arsenide on a GaAs wafer (MOCVD epitaxy), then etching, oxidizing and metallizing each laser. Broadcom and Coherent make them in their own fabs, WIN Semiconductors in Taiwan acts as a foundry for start-ups, and Trumpf is a long-standing independent maker. It is hard because the layer stack must be accurate to atoms and laser physics limits speed above 100G per lane. The market is also shifting to single-mode silicon photonics at 200G per lane, so this part is smaller and slower growing than the InP laser parts.

- COHERENT CORP. (COHR) 15 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: GaAs VCSELs and VCSEL arrays
  > ...near-infrared (NIR); optical circuit switches (OCS); optically pumped semiconductor laser (OPSL); organic light-emitting diode (OLED); original equipment manufacturer (OEM); photonic integrated circuits (PICs); polymerase chain reaction (PCR); printed circuit board (PCB); radio frequency (RF); research and development (R&D); silicon carbide (SiC); terabit per second (T); three-dimensional (3D); ultraviolet (UV); vertical-cavity surface-emitting laser (VCSEL); virtual reality (VR); watt (W); wavelength selective switching (WSS); zinc selenide (ZnSe); and zinc sulfide (ZnS).........................
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Lumentum Holdings Inc. (LITE) 12 hits, also in our research, 10-K filed 2026-08-17 [makes it]
  Checked: VCSELs and VCSEL arrays
  > Our 3D sensing products are primarily laser light sources, including higher-performance vertical-cavity surface-emitting lasers (VCSELs) and VCSEL arrays.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [supplies inputs or tools]
  Checked: process-control metrology and inspection tools used in VCSEL wafer manufacturing
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- Ouster, Inc. (OUST) 8 hits, 10-K filed 2026-03-02 [buys it]
  > Our patents cover our micro-optic technology that enables improved digital lidar performance; our digital lidar architecture combining vertical cavity surface emitting lasers (“VCSEL”) and single photon avalanche diodes (“SPAD”); our data processing circuits for in-silicon digital signal processing; and our lidar-camera convergence, combining active and passive sensing technologies.
  https://www.sec.gov/Archives/edgar/data/1816581/000162828026013313/oust-20251231.htm
- Broadcom Inc. (AVGO) 6 hits, also in our research, 10-K filed 2025-12-18 [makes it]
  Checked: VCSELs and InP/GaAs lasers for fiber optic communications, made in-house
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- Cepton, Inc. (reporting: terminated 2025-01-17 (15-12G 0000950103-25-000622); equity: delisted 2025-01-07 (8-K 0001213900-25-001480); former ticker CPTN; formerly CPTNW (warrant; delisted)) 4 hits, 10-K filed 2024-04-01 [buys it]
  > We believe this is the case when it comes to illumination and detection, as a result of which we chose proven, mature technologies and low cost components, such as 905 nm wavelength edge-emitting laser diodes and vertical-cavity surface-emitting laser (VCSEL) for illumination, and silicon based avalanche photodiodes (APDs) and single photon avalanche diode (SPAD) for detection.
  https://www.sec.gov/Archives/edgar/data/1498233/000149823324000021/gcac-20231231.htm
- Fabric.AI, Inc. (FABC) 4 hits, 10-Q filed 2026-08-14 [only mentions it]
  > Laser-based optical interconnects (including vertical-cavity surface-emitting laser (“VCSEL”) and silicon photonics) offer extended reach and higher bandwidth relative to copper, but are characterized by higher power consumption, heat generation, precise alignment requirements, and higher per-channel cost, which we believe may limit their scalability in large-scale AI data center deployments.
  https://www.sec.gov/Archives/edgar/data/1086745/000149315226038445/form10-q.htm
- Semilux International Ltd. (reporting: current (20-F 2025-11-10, 0001213900-25-108334); annual report overdue (no 20-F for the fiscal year ended 2025-12-31 on file; due by 2026-04-30); equity: delisted 2026-10-08 (25-NSE 0001354457-26-000963); former ticker SELX) 4 hits, 20-F filed 2025-11-10 [buys it]
  > Drawing upon breakthroughs in core components such as OPA/VCSEL/FMCW/ASIC, the Company develops distinctive LiDAR and ADB solutions, which have, through the Company’s collaboration with NCHU’s collaboration platform, led to successful partnerships with two renowned leading ODM/OEM and Tier-1 partners, namely Foxconn and Pegatron.
  https://www.sec.gov/Archives/edgar/data/1990950/000121390025108334/ea0262667-20f_semilux.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2025-09-09 [only mentions it]
  > According to a press release from Apple issued May 5, 2021, Apple leverages vertical cavity surface emitting laser (VCSEL) emitters in conjunction with single-photon avalanche diode (SPAD) photodetectors for the facial identification and the lidar scanner in smartphones and tablets, and such technology “helps to deliver faster, more realistic AR experiences and improves autofocus in low-light scenes in photos and videos”.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390025086227/ea0256331-10k_aelumainc.htm
- Credo Technology Group Holding Ltd (CRDO) 1 hits, 10-K filed 2026-06-15 [only mentions it]
  > These families include 4×100G and 8×100G DSPs with multiple integrated laser‑driver options for silicon photonics, EML, and VCSEL‑based solutions.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- SemiLEDs Corp (LEDS) 1 hits, 10-K filed 2026-11-27 [buys it]
  > B usiness Company Overview We develop, manufacture and sell light emitting diode (LED) chips and LED components, LED modules, sensor components incorporating LED or VCSEL and systems.
  https://www.sec.gov/Archives/edgar/data/1333822/000119312526479479/leds-20260831.htm
- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-11-04 [only mentions it]
  > The industry is evaluating microLED and micro-vertical-cavity surface-emitting laser technologies as potential alternatives for certain short-distance scale-up and scale-in interconnect applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Furukawa Electric (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > VCSELs (sensing and datacom) per own knowledge
- PicoJool (no ticker) [research]
  > 200G-per-lane VCSEL chips for datacenter links, fabbed at WIN; ramp early 2027
- Sanan Optoelectronics (SSE:600703; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GaAs VCSEL/RF foundry, datacom VCSEL unverified
- TRUMPF Photonic Components (no ticker) [research]
  > GaAs VCSEL and arrays (Ulm, Germany; ex Philips Photonics); datacom share unverified
- Tower Semiconductor (TSEM) [research]
  > Foundry mention: its own VCSEL process alongside InP lasers and silicon photonics
- Vertilite (Changzhou) (no ticker) [research]
  > VCSEL chips and arrays; datacom share unverified
- WIN Semiconductors (TPEx:3105; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Pure-play GaAs foundry; fabricates PicoJool 200G VCSELs on 6-inch GaAs; likely others
- ams OSRAM (SIX:AMS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > VCSELs (ex Vixar, Princeton Optronics), mainly sensing; datacom unverified

Buyers (they say they purchase it): Hesai Group (HSAI, HSIGF (type unknown))

## InP PIN/APD photodetectors (100G/200G per lane) and Ge-on-Si PDs

A photodetector is the eye of an optical link. Light pulses from a fibre hit a tiny semiconductor diode that turns them into a very small electrical current, which an amplifier chip (TIA) boosts. For 1.6T modules each lane runs at 200 Gbit/s, so the diode must be very fast (over 50 GHz) and tiny. The InP version is made by growing precise layers of indium-gallium-arsenide on an indium phosphide wafer (epitaxy), then etching and contacting it in a clean room. The other route grows germanium on silicon inside a silicon photonics chip, made in ordinary silicon foundries (Tower, GlobalFoundries, TSMC). Coherent, Lumentum, MACOM, Broadcom and Mitsubishi Electric are the main InP suppliers named on the map, mostly in fabs shared with lasers, and several transceiver makers make their own. It is hard mainly because the same InP wafers, reactors and test lines are needed for scarce lasers, and each new 200G design must be requalified. Photodiodes are cheap per chip and less scarce than lasers.

- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16 [makes it]
  Checked: InGaAs-type NIR/SWIR photodetectors and arrays, incl. for datacom
  > Our technology and product development activities have focused on photodetectors, photodetector arrays, lasers, optical amplifiers, and other technologies.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Accelink Technologies (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house photodetector chips for its modules (hypothesis)
- Applied Optoelectronics (AAOI) [research]
  > Light engines combining lasers and photodiodes for own transceivers (captive, not merchant)
- Broadcom (AVGO) [research]
  > 200G InP PDs (captive and merchant)
- Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) (no ticker) [research]
  > 200G-class InP PD chips (samples)
- Coherent (COHR) [research]
  > InP photodiodes, incl. 200G PDs
- GCS Holdings (環宇-KY) (TPEx:4991; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP PIN PDs (100G shipping, 200G entering volume) and CW lasers
- Hamamatsu Photonics (TSE:6965; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InGaAs PIN photodiodes and APDs (industrial, telecom monitor; datacom 200G unverified)
- IntelliEPI (英特磊) (TPEx:4971; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MBE epiwafers for InP PIN PDs (200G)
- Lumentum (LITE) [research]
  > Photodiodes and high-speed laser transmitters (200G PD released)
- MACOM Technology Solutions (MTSI) [research]
  > Photodetectors (with TIAs, drivers and lasers) for single-mode, multimode and SiPh transceivers up to 1.6T
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 200Gbps PIN-PD for 800G/1.6T
- OSI Systems (OSI Optoelectronics) (OSIS) [research]
  > InGaAs photodiodes (telecom/industrial); datacom 200G unverified
- Quantum Computing Inc. (LSI photonic foundry) (QUBT) [research]
  > Chip-scale avalanche photodiodes and other photonic chips (thin-film LN foundry); small scale
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > InP optical devices incl. photodiodes for telecom (own knowledge, unchecked)
- Tower Semiconductor (TSEM) [research]
  > SiPh foundry chips that include photodiodes (Ge-on-Si) for pluggable transceivers; 1.6T platform ramping, CPO in development
- Visual Photonics Epitaxy (全新) (TWSE:2455; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Compound-semiconductor epiwafers incl. PD epi (upgrading to 200G)
- WIN Semiconductors (穩懋) (TPEx:3105; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 200G PD chips (InP/compound foundry and products)

## Silicon photonics PICs and foundry capacity

A silicon photonics PIC is a chip that steers and switches light the way an electronic chip steers current. Tiny glass-like channels (waveguides) are etched into a thin silicon layer sitting on glass. Modulators on the chip turn laser light on and off to carry data, and germanium detectors turn incoming light back into electrical signals. In a pluggable optical transceiver or a co-packaged-optics engine, the PIC takes light from an external laser (made from indium phosphide) and encodes the GPU or switch data onto it, so one laser can feed many channels. PICs are made in semiconductor fabs using lithography and etch, but on specialised processes with their own device libraries (the process design kit), and they must be tested optically as well as electrically. A small number of foundries run this in volume: Tower (largest merchant SiPho foundry, with Nvidia and the transceiver makers as customers), GlobalFoundries (which bought the Singapore photonics foundry AMF in Nov 2025), TSMC (COUPE platform, mainly for CPO), and UMC, which has started volume wafers in Singapore. Others are Intel (mostly internal), STMicroelectronics (its PIC100 process is used by Amazon-related and other designs) and, in China, CanSemi (Yuexin) and others. It is hard because yield depends on nanometre-scale waveguide roughness, the processes are not interchangeable between foundries, and customers need months to move a design. Wafer test and fibre attach are also bottlenecks.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: indium phosphide and GaAs substrates for PICs
  > ....and Wafer Diameter Sample of Applications Indium Phosphide •Data center connectivity using light/lasers (InP) •High-speed data transfer in data centers to support AI applications 2”, 3”, 4”, 6” •5G communications •Fiber optic lasers and detectors •Consumer devices •Passive Optical Networks (PONs) •Silicon photonics •Photonic Integrated circuits (PICs) •Thermo-Photovoltaics (TPVs) •RF amplifier and switching (military wireless & 5G) •Infrared light-emitting diode (LEDs) motion control •Lidar for robotics and autonomous vehicles •Infrared thermal imaging Gallium Arsenide •Wi-Fi devices (GaAs -....
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW (type unknown)) 12 hits, 10-Q filed 2026-11-13 [only mentions it]
  > For all these reasons, Syntec Optics is able to deliver products to our clients that are lighter, smaller, and suitable for cutting edge technology products, including the newly evolving silicon photonics industry.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226051866/form10-q.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 10 hits, also in our research, 20-F filed 2026-02-26 [makes it]
  Checked: SiPho wafer fabrication/PICs
  > ...rete products PCB printed circuit board PQC post-quantum cryptography QFN quad-flat package QFP quad-flat no-leads package RAM random access memory RF radio frequency RFOC RF Optical Communications RF COT RF optical communication technology SAM serviceable available market SiC silicon carbide SiPho silicon photonics SMDs surface-mounted devices SoC system on a chip SOI silicon on insulator SOIC small-outline integrated circuit TAM total available market Thyristor four-layer semiconductor device, consisting of alternating P-type and N-type materials Transil transient-voltage-suppression diode T...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- Lightwave Logic, Inc. (LWLG) 8 hits, 10-Q filed 2026-11-13 [supplies inputs or tools]
  Checked: electro-optic polymer materials for modulators on PICs
  > Our Perkinamine® family of EO polymer materials is engineered for integration into silicon photonics (“SiPh”) and other photonic integrated circuit (“PIC”) platforms.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326001485/lwg_10q-093026.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 8 hits, also in our research, 20-F filed 2026-04-30 [makes it]
  Checked: SiPho foundry capacity
  > During the last two years, we have initiated plans to invest an aggregate of $920 million in capital expenditures (primarily machinery and facilities), mainly to expand our silicon photonics (SiPho) and silicon germanium (SiGe) capacity and capabilities, as well as to enhance our power, next-generation and other capacity.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- GLOBALFOUNDRIES Inc. (GFS) 7 hits, also in our research, 20-F filed 2026-02-27 [makes it]
  Checked: silicon photonics foundry products
  > Our portfolio includes six differentiated product lines: power, ultra-low power Complementary Metal-Oxide Semiconductor (“CMOS”), silicon photonics, radio frequency (“RF”), and feature-rich CMOS, and in 2025, we’ve expanded our customizable Intellectual Property (“IP”) offerings and RISC-V expertise, with the acquisition of MIPS Holding, Inc.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- ALLIENT INC (ALNT) 6 hits, 10-K filed 2026-03-05 [only mentions it]
  > ...llers and assembly tools, the handling, inspection, and testing of components and final products such as PCs, high definition printers, tunable lasers and spectrum analyzers for the fiber optic industry, test and processing equipment for the semiconductor manufacturing industry, power quality products to filter distortion caused by variable frequency drives and other power electronic equipment, nano technology motion systems in silicon photonics, micro assembly, digital pathology, genome sequencing, laser processing and microelectronics, PLC manufacturers and distributors.........................
  https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [supplies inputs or tools]
  Checked: CPO/silicon photonics packaging and test services
  > Co-Packaged Optics 3000-14000 CPO/silicon photonics serve as a conduit for light propagation and leverage the established CMOS ecosystem, encompassing front-end and back-end processes, to realize high-density photonic integrated circuits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: electrical and optical wafer test equipment (probe cards/stations)
  > As silicon photonics matures and moves to high-volume-production in the coming years, we expect that our leadership positions in combined electrical and optical test may provide new growth.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [only mentions it]
  > ...njection molding • In-mold mechanical & electrical assembly solutions • Advanced coating solutions for plastics, metals, and lenses • Thermal-plastic composite formation • Advanced thermal management solutions • Advanced sensor integration • Optical sensors across wavelengths • Co-packaged optics • Silicon photonics • Sterilization, device filling, and fluid management • Outsourced semiconductor assembly and test (“OSAT”) capabilities • Sustainable materials and design • Artificial intelligence and machine learning Our R&D efforts span the markets we serve to provide our customers leading edge...
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [supplies inputs or tools]
  Checked: wafer-level test and burn-in equipment
  > 18 Table of Contents Demand for our products is influenced by conditions in the semiconductor industry and in the end markets served by our customers, including demand related to generative AI, silicon photonics and power semiconductors such as silicon carbide and gallium nitride.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: silicon photonics and CPO for datacom transceivers
  > Our portfolio also includes silicon photonics, CPO, OCS, and other advanced optical technologies that support evolving AI datacenter architectures.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- ADTRAN Holdings, Inc. (ADTN) 4 hits, 10-K filed 2026-02-26 [unclear]
  > In addition, we focus on vertical optical technologies like Silicon Photonics, as well as microelectronics in order to differentiate and fully control the vertical value stack of our solutions.
  https://www.sec.gov/Archives/edgar/data/926282/000119312526073878/adtn-20251231.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 4 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: SiPh and CPO packaging/assembly services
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
- Lumentum (LITE) [research]
  > Designs SiPho PICs (Marvell via Inphi); November 2026 announced Marvell-Lumentum combination covering SiPho, InP, SiGe
- Marvell Technology (MRVL) [research]
  > Designs SiPho PICs (Marvell via Inphi); November 2026 announced Marvell-Lumentum combination covering SiPho, InP, SiGe
- SMIC (pre-development) (HKEX:0981, SSE STAR:688981; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Reportedly only R&D and small-batch SiPh tape-outs
- Samsung Electronics (Foundry) (KRX:005930; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon photonics foundry service (newly launched)
- SkyWater Technology (reporting: terminated 2026-08-10 (15-12G 0000950142-26-002290); equity: delisted 2026-07-31 (25-NSE 0001354457-26-000745); former ticker SKYT) [research]
  > US specialty foundry that cited silicon photonics among advanced technologies; whether it runs volume SiPh wafers was not confirmed
- TSMC (TSM, TSMWF (type unknown), TWSE:2330) [research]
  > COUPE SiPh (PIC plus EIC stacking) for CPO and pluggables Silicon photonics engine die and COUPE packaging (SoIC stacking of photonic die with electronic die) for CPO
- United Microelectronics (UMC) (UMC, TWSE:2303) [research]
  > 12-inch silicon photonics wafers (Singapore Fab 12i) for SILITH; own 12-inch platform in 2027 based on licensed imec iSiPP300
- X-FAB Silicon Foundries (Euronext Paris:XFAB; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Open-platform silicon photonics (and SiN with Ligentec); data-center design wins including an actuator for optical circuit switches

Buyers (they say they purchase it): Infleqtion, Inc. (INFQ, INFQ-WT (type unknown)); Aurora Innovation, Inc. (AUR); JUNIPER NETWORKS INC (reporting: terminated 2025-07-14 (15-12G 0001140361-25-025744); equity: delisted 2025-07-02 (25-NSE 0000876661-25-000489); former ticker JNPR)

## PAM4 optical DSPs (3nm, 200G/lane for 1.6T)

Every pluggable optical module has a small chip, the DSP (digital signal processor), that cleans up the high-speed electrical signal coming from the switch or GPU before it is turned into light, and does the reverse on the receive side. At 200 Gb/s per lane the signal uses four voltage levels (PAM4) and is so distorted by the copper path that the chip must run heavy digital equalisation and error correction, which only works economically on leading-edge silicon (TSMC 3nm). It is made like any big logic chip: designed by a fabless company, produced at TSMC, then packaged and tested in Asia. Broadcom and Marvell dominate (a Chinese industry post, not verified, puts them at about 90% of 800G/1.6T datacom share); Credo and MaxLinear are small but growing, and Chinese module makers are hunting for domestic alternatives. It is hard because the design needs rare mixed-signal/SerDes teams, a 3nm mask set costs tens of millions of dollars, TSMC 3nm capacity is shared with GPUs, and module makers need roughly two years to qualify a new DSP with hyperscalers.

- Credo Technology Group Holding Ltd (CRDO) 3 hits, also in our research, 10-K filed 2026-06-15 [makes it]
  Checked: optical PAM4 DSPs
  > Comprehensive Family of Connectivity Solutions: Our extensive solutions portfolio includes ZeroFlap AECs, Optical PAM4 DSPs, PCIe retimers, Line Card PHYs, SerDes Chiplets for Multi-Chip 8 Module (MCM) package integration and SerDes IP licensing.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- Broadcom (AVGO) [research]
  > Taurus BCM83640 3nm 1.6T PAM4 optical DSP
- Eoptolink (SZSE:300502; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Module makers (buyers of DSPs), not DSP makers; listed to avoid misclassification. Any in-house DSP is unverified.
- MACOM Technology Solutions (MTSI) [research]
  > Named competitor of Marvell; 100G/lane driver/TIA and PHY chips; optical DSP not confirmed
- Marvell Technology (MRVL) [research]
  > PAM and coherent-lite optical DSPs (Ara 3nm 1.6T), drivers, TIAs, SiPh, LPO chipsets
- MaxLinear, Inc. (MXL) [research]
  > Keystone PAM4 DSP (800G/1.6T class); Rushmore 1.6T-capable optical products in development
- MediaTek Inc. (TWSE:2454; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Named competitor in Marvell 10-K; optical DSP product not confirmed
- Montage Technology (澜起科技) (SSE STAR:688008; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Montage Technology Co., Ltd./ADR (CIK 2123346); not verified as this company)) [research]
  > Named as a competitor in Marvell's 10-K; optical DSP/retimer product status not confirmed by sources read. Known for memory interface chips; my knowledge only.
- Semtech Corporation (SMTC) [research]
  > 100G/lane driver/TIA chips per Chinese press (one of three producers with Marvell and MACOM); not a confirmed 200G DSP maker
- Zhongji Innolight (SZSE:300308; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Zhongji Innolight Co., Ltd./ADR (CIK 2150915); not verified as this company)) [research]
  > Module makers (buyers of DSPs), not DSP makers; listed to avoid misclassification. Any in-house DSP is unverified.

## TIAs and laser/modulator drivers

A photodiode in an optical receiver produces a tiny, noisy current when light arrives. A transimpedance amplifier (TIA) is the first chip that turns that current into a clean voltage that the next chip (the DSP) can read. On the transmit side a driver chip supplies the fast, precise electrical swing that switches a laser or modulator on and off to write data onto light. Both are analog chips made on high-speed silicon-germanium (SiGe BiCMOS) processes, or increasingly CMOS, at foundries such as Tower, GlobalFoundries, TSMC and STMicro. They are small and cheap next to lasers and DSPs, but every transceiver needs several, and at 200G per lane the designs must be redone and requalified with a specific laser/photodiode pairing, so qualified suppliers are few. MACOM, Semtech, Broadcom, Marvell (Inphi), Analog Devices and MaxLinear/Credo (often bundled with DSPs) are the main names. In linear-drive (LPO) and co-packaged optics the TIA and driver are being integrated into the DSP or photonic engine, which is the main substitution risk for standalone parts. A 2026 press analysis says TIAs and drivers have joined lasers and DSPs as tight components, but this was a secondary source.

- Credo Technology Group Holding Ltd (CRDO) 4 hits, also in our research, 10-K filed 2026-06-15 [makes it]
  Checked: laser drivers integrated in its optical DSPs
  > Integrated functional blocks include laser drivers, DSP‑based signal equalization, non‑linear distortion compensation, transmitter signal conditioning, and forward‑error correction.
  https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/crdo-20260502.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 2 hits, also in our research, 10-K filed 2025-11-14 [makes it]
  Checked: TIAs and modulator drivers
  > We provide a complete product portfolio of Transimpedance Amplifier (TIAs), Modulator Drivers, Lasers and Photodetectors, to support single-mode, multi-mode and silicon photonics based transceivers and, in some cases, individual component designs are optimized for use together as a chipset.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359425000054/mtsi-20251003.htm
- COHERENT CORP. (COHR) 1 hits, 10-K filed 2025-08-15 [unclear]
  > ...semiconductor laser (OPSL); organic light-emitting diode (OLED); original equipment manufacturer (OEM); polymerase chain reaction (PCR); printed circuit board (PCB); radio frequency (RF); reconfigurable optical add/drop multiplexer (ROADM); research and development (R&D); silicon carbide (SiC); terabit per second (T); three-dimensional (3D); two-dimensional (2D); transimpedance amplifier (TIA); ultraviolet (UV); vertical-cavity surface-emitting laser (VCSEL); virtual reality (VR); watt (W); wavelength selective switching (WSS); zinc selenide (ZnSe); and zinc sulfide (ZnS).........................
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

- Coherent (COHR) [research]
  > Optical isolators (passive optics) for datacom transceivers; Faraday rotator materials (in-house growth of specialty materials; rotator specifically not quoted)
- Fujian Castech Crystals (Fuzhou Fujing) (SZSE:002222; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Crystals and magneto-optic products incl. Faraday rotators/isolator cores
- GRANOPT (no ticker) [research]
  > Faraday rotators (bismuth-substituted garnet) and isolator components
- Henan Xinyu Guangke (no ticker) [research]
  > Isolator cores per map record
- IPG Photonics (IPGP) [research]
  > Isolators within its optical component portfolio, mainly for fibre lasers; datacom relevance not shown
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Faraday rotators and isolators (long-standing Japanese supplier per older article on map record; current status unverified)

## Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO

Inside every optical transceiver and co-packaged optics engine, light leaves a laser or a chip as a diverging beam only a few microns wide, and it must be pushed into an optical fiber about as thin as a hair. Tiny lenses do this focusing and collimating: single glass-molded aspheric lenses (a curved glass pellet pressed in a heated mold), arrays of many micro-lenses on one plate (one per laser channel, 4 to 16 per module or engine), and silicon lenses, which are micro-lens arrays etched into a silicon wafer because silicon is transparent at the infrared wavelengths (1310 nm) used in data-center links. Glass lenses are made by precision molding of glass preforms; silicon and wafer-level lenses are made like chips, with photolithography, etching or imprinting on whole wafers and then dicing. Chinese suppliers (Lante Optics, Union Optech, Focuslight) are the names most cited for datacom, with Himax (Taiwan) in wafer-level optics for CPO. The difficulty is sub-micron shape accuracy and batch-to-batch consistency, so that thousands of lenses per module line align with lasers without active tuning, plus the cleanroom and etch capacity for silicon versions. Most capacity and customer data is from Chinese press and forums, not filings.

- INTEST CORP (INTT) 4 hits, 10-K filed 2026-03-12 [supplies inputs or tools]
  Checked: wafer-level test systems for micro lens arrays and other passive optical components
  > Alfamation Wafer-Level Optical component Tester (WALOT ™ ) : WALOT ™ is a fully automated test system designed to test passive optical components at Wafer-level, such as diffractive optical elements (“ DOE ”), meta optical elements (“ MOE ”) and micro lens array (“ MLA ”).
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, also in our research, 20-F filed 2026-03-27 [makes it]
  Checked: wafer-level optics: refractive lenses and micro lens arrays (WLO)
  > 39 Table of Contents The following table sets forth the features of our wafer level optics products: ​ Product ​ ​ ​ Features Refractive Optical Lens ​ ● for Micro Lens Array(MLA) illumination diffuser, lighting control, flux illumination lens, collimation lens, and compact size camera lens ● provide multi-layer solution including optical AR coating, IR-cutting filter coating, aspheric surface ● double-side manufacture process ● already in mass production ​ Diffractive Optical Element (DOE) ​ ● computational imaging, flux illumination, dot projector for 3D sensing, 3D reconstruction, gesture a...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Coherent Corp. (COHR) [research]
  > Makes micro-optics in-house for its transceivers (not verified here)
- Focuslight Technologies (炬光科技) (SSE STAR:688167; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Reported by one article as the only domestic mass producer of silicon lenses (wafer-level micro-optics, from its Swiss/German LIMO and Suzhou fabs)
- Lante Optics (蓝特光学) (SSE STAR:688127; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Glass-molded aspheric lenses and lens arrays for optical modules
- LightPath Technologies (LPTH) [research]
  > Precision molded glass aspheric optics; fiber collimators now a very small part of activity
- Union Optech (宇瞳光学) (SZSE ChiNext:300790; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Glass-molded aspheric lenses for 800G modules (sampling)

## Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies

A fiber array unit is a tiny glass block with precisely etched grooves that holds a row (or grid) of optical fibers side by side, so that every fiber lines up with a matching light port on a photonic chip. It is the physical joint between the light-carrying fibers and the silicon photonics chip inside a transceiver or a co-packaged optics engine. It is made by cutting or etching grooves in glass or silicon, laying in stripped fibers, gluing and lidding them, then polishing the end face to an exact angle; every step must hold sub-micron tolerances or light is lost. In CPO a fiber shuffle (a harness that rearranges many fibers) feeds each array. Chinese makers (TFC, Agix/Advanced Fiber Resources) and a few Japanese and US firms dominate. It is hard because of the alignment precision, the glue and polish know-how, and each design being customer-specific and qualified one customer at a time.

- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [buys it]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Advanced Fiber Resources (光库科技), via subsidiary Agix (SZSE ChiNext:300620; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber array units for transceivers
- Asia Optical (玉晶光 as titled in source; entity unclear) (no ticker) [research]
  > Reported FA/FAU positioning, unconfirmed
- Browave (波若威) (TPEx:3163; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > FAU and fiber shuffle box lines for CPO; reported on Nvidia Vera Rubin platform
- Corning (GLW) [research]
  > Optical fiber and connectivity (FAU/CPO fiber-routing role per the task list; product-level FAU evidence not retrieved in this pass)
- FOCI Fiber Optic Communications (上詮) (TPEx:3363; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon photonics connectors and fiber attach for CPO (partner of Himax and TSMC-ecosystem CPO)
- Fujikura (5803.T) (TSE:5803; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Fujikura Ltd/ADR (CIK 2043424); not verified as this company)) [research]
  > Fiber connectivity, CPO-related development per blog; FAU not confirmed
- Furukawa Electric (5801.T) (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Compact 12-core CPO connector (per blog); FAU not confirmed
- Hakusan, Senko, Sanwa Technologies (no ticker) [research]
  > MT/TMT ferrules and connectors (map record)
- Henan Shijia Photons (仕佳光子) (SSE STAR:688313; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > AWG chips, MPO/MMC and FAU arrays (investor commentary); funding MPO/MMC capacity
- Hengdong Light (珩东光) (no ticker) [research]
  > Fiber array units
- Suzhou TFC Optical Communication (天孚通信) (SZSE ChiNext:300394; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > FAUs for CPO, ELS modules, 1.6T optical engines, passive couplers
- US Conec (no ticker) [research]
  > MT/TMT ferrules and MTP/MMC connectors

Buyers (they say they purchase it): XERIANT, INC. (XERI)

## Micro thermoelectric coolers (TEC)

A micro thermoelectric cooler (TEC) is a solid-state heat pump, a few millimetres across. Two thin ceramic plates sandwich many tiny pillars of bismuth telluride semiconductor; when current flows, one plate gets cold and the other hot (the Peltier effect). Inside an optical transceiver or a co-packaged-optics external laser source, the TEC sits under the laser (an EML or high-power CW laser) and holds it at a fixed temperature, because the laser's wavelength and power drift with heat and must stay locked to a narrow channel. TECs are made by casting or growing bismuth telluride ingots, slicing them into wafers, dicing the wafers into pillars a few tenths of a millimetre wide, and soldering the pillars between metallised ceramic plates (alumina or aluminum nitride). The micro-scale assembly is the hard part: tiny pillars, tight flatness, thousands of thermal cycles and hermetic-package compatibility, all needing long customer qualification. Ferrotec (Japan) is the best-documented volume maker; Tark (ex Laird Thermal Systems), Coherent (captive), Phononic and Sheetak are other named makers, with Chinese suppliers growing. Some silicon-photonics designs avoid TECs by using uncooled lasers.

- COHERENT CORP. (COHR) 5 hits, also in our research, 10-K filed 2026-08-14 [makes it]
  Checked: thermoelectric coolers and Bi2Te3 thermoelectric materials and devices, for datacom transceiver components
  > Datacom transceivers and components for datacom transceivers 800G/1.6T transceivers, CPO, VCSELs, EMLs, silicon photonics, ICs, isolators, and thermoelectric coolers; 400G/lane components supporting 3.2T and 6.4T.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Ferrotec Holdings (TSE:6890; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Micro thermoelectric modules for optical transceivers (1.6T)
- Guangdong Fuxin Technology (SSE STAR:688662; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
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

- Accelink Technologies (SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 320x320 OCS shown at OFC 2026 per map record; switching engine technology not confirmed as MEMS.
- DiCon Fiberoptics (no ticker) [research]
  > MEMS-based optical switches and fiber collimators historically. Role in AI OCS arrays unverified.
- Google (Alphabet) (GOOGL, GOOG, GOOGM (preferred), GOOGN (type unknown)) [research]
  > Palomar OCS with a home-grown internal MEMS design. Captive use, not sold.
- Lumentum (LITE) [research]
  > In-house 2D MEMS tilting-mirror arrays and optics for its OCS (an NxN switch needs 2N mirrors)
- Omnitron Sensors (no ticker) [research]
  > Develops MEMS micromirror and optical switching technologies (a web search mention only); no link to hyperscalers shown.
- Polatis (HUBER+SUHNER) (parent SIX:HUBN) [research]
  > Piezo beam-steering optical circuit switches (a substitute for MEMS)

## Thin-film lithium niobate (TFLN) modulators/PICs for 400G per lane

A modulator is the part of an optical link that imprints data onto laser light by switching it on and off or shifting its phase extremely fast. Lithium niobate is a crystal whose optical properties change cleanly and linearly when voltage is applied. In thin-film form (a sub-micron crystal layer bonded onto a silicon wafer with an oxide layer, called LNOI) it can drive a modulator at 100+ GHz bandwidth with low voltage and low loss, which silicon modulators struggle to do at 400G per lane. In a transceiver or co-packaged optics engine it would sit between a continuous-wave laser and the fiber, replacing InP EMLs or silicon modulators for 1.6T and 3.2T links and coherent data-center interconnect. It is made by bonding or ion-slicing (smart-cut) a thin LN layer onto a carrier wafer, then etching waveguides and adding electrodes in a semiconductor-style fab; lithium niobate etching is the hard step. The field is early: HyperLight (private, US) is the best-known platform company, with UMC/Wavetek announced as volume foundry in March 2026; Japanese incumbents (Sumitomo Osaka Cement, Fujitsu Optical Components) make bulk-LN modulators for telecom; Chinese firms are active. Volume 400G/lane data-center shipments are not yet established, so this is mainly an option on future capacity. Most claims here are hypothesis-class because only SEC-filing evidence could be opened and the web search budget was one query.

- Quantum Computing Inc. (QUBT) 2 hits, also in our research, 10-Q filed 2026-11-09 [unclear]
  > NHanced strengthens QCi’s production infrastructure for nanophotonics and thin-film lithium niobate (“TFLN”) technologies while increasing production capacity, operational flexibility and U.S.-based manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [buys it]
  > On July 29, 2025, Old Xanadu and HyperLight Corporation announced research relating to thin-film lithium niobate photonic chips, demonstrating waveguide losses below 2 dB/m.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [only mentions it]
  > Thin-Film Lithium Niobate (TFLN) Thin-film lithium niobate technologies leverage the electro-optic properties of crystalline materials to achieve high-speed modulation.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Advanced Fiber Resources (Agiltron/Agix, 光库科技) (SZSE ChiNext:300620; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > LN modulators (bulk; thin-film development reported, unverified)
- EMCORE Corp (reporting: terminated 2025-03-11 (15-12G 0001104659-25-022547); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000150); former ticker EMKR) [research]
  > Lithium niobate wafer fabrication and LN-based devices (bulk LN, not thin-film evidenced)
- Fujitsu Optical Components / 1Finity (parent TSE:6702) [research]
  > LN-based coherent modulators (telecom); thin-film status unverified
- HyperLight Corporation (no ticker) [research]
  > TFLN modulators and chiplet platform, 110 GHz fiber-pigtailed modulators, 1.6T-DR8 reference design
- Sumitomo Osaka Cement (TSE:5232; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > LN optical modulators (bulk/telecom; thin-film variants reported, unverified)
- UMC / Wavetek (foundry partner) (TWSE:2303) [research]
  > Foundry manufacturing of HyperLight TFLN chiplets on 6-inch (Wavetek) and 8-inch (UMC)

## Indium phosphide (InP) substrates, 2- to 6-inch

An indium phosphide substrate is a thin, polished disc of a single crystal that works as the blank 'floor' on which laser and photodetector layers are grown. Every high-speed optical transmitter laser (EML, DFB/CW lasers) and receiver photodiode in AI data-centre transceivers is built on top of one, because InP is the material that emits and detects the 1310/1550 nm light used in fibre links. The crystal is made by melting indium and phosphorus in a pressurised or encapsulated crucible and freezing it slowly from one end (vertical gradient freeze, VGF, or vertical Bridgman) so a single crystal forms; the ingot is then sawn, ground, polished and cleaned to an atomically smooth 'epi-ready' surface. Phosphorus is volatile and the crystal is soft and fragile, so yields are low and growth takes days per ingot. Three suppliers (Sumitomo Electric, AXT with Beijing Tongmei, JX Advanced Metals) dominate; China's export permits since Feb 2025 and the lack of fast new crystal-growth capacity are what make it a bottleneck.

- AXT INC (AXTI) 39 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: InP substrates (also GaAs, Ge)
  > Statements relating to our expectations regarding the receipt of export permits for our indium phosphide substrates, results of operations, market and customer demand for our products, our ability to expand our markets or increase sales, emerging applications using chips or devices fabricated on our substrates, including the use of InP wafer substrates in artificial intelligence (“AI”) applications, revenues from long-term supply agreements with customers, the development and adoption of new products, applications, enhancements or technologies, the life cycles of our products and applications,...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Broadcom Inc. (AVGO) 6 hits, 10-K filed 2025-12-18 [buys it]
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16 [only mentions it]
  > Conventional InGaAs photodetectors are generally manufactured on relatively small InP substrates, commonly in the two- to four-inch range.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2026-08-14 [buys it]
  > These include InP substrates, ICs, DSPs, mechanical housings, and optical components, and we commonly refer to them as raw materials.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Freiberger Compound Materials (no ticker) [research]
  > InP substrates (4-inch commercial; about 6-inch crystal grown in an EU project), plus GaAs
- JX Advanced Metals (TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company)) [research]
  > InP substrates (semi-insulating and n-type)
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > VB-grown InP substrates (Itami), semi-insulating and n-type, including 6-inch
- Vital Materials (先导) (no ticker) [research]
  > Compound semiconductor substrates (named by AXT as a substrate competitor; InP-specific output not confirmed here)
- Wafer Technology Ltd (IQE subsidiary) (parent LSE:IQE) [research]
  > InP and GaAs substrates historically grown in Milton Keynes; current InP output and scale not verified.
- Wuhan Tianyuan / Zhongxun Semiconductor (no ticker) [research]
  > InP substrates (pre-revenue)
- Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) (Shenzhen Stock Exchange:002428, SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP substrates through subsidiary Yunnan Xinyao (Lincang Xinyuan Germanium group); 6-inch epi process developed with Jiufengshan Lab.
- Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao (SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 4-inch InP substrates (Yunnan Xinyao subsidiary)

## InP epitaxial wafers (MOCVD-grown InGaAsP/InGaAlAs laser and PD structures)

An InP epitaxial wafer is a thin slice of indium phosphide crystal on which a stack of ultra-thin crystal layers has been grown atom layer by atom layer in a reactor (MOCVD) that flows metal-organic and hydride gases over the hot wafer. The stack is the light-emitting or light-sensing heart of the lasers and photodiodes inside optical transceivers: layer thickness and composition set the wavelength, power and speed of the final chip. The laser maker then etches, regrows, cleaves and tests it. Most volume is grown in-house by integrated laser makers (Lumentum, Coherent, Broadcom, Mitsubishi, Sumitomo Electric); merchant growers (IQE, IntelliEPI, Sumitomo Chemical, LandMark, VPEC and some Chinese houses) serve fabless and smaller chip makers. It is hard because reactor recipes take years to tune, uniformity on larger wafers is difficult, substrates and phosphine/arsine are scarce, and customers need over a year to requalify a new epi source.

- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [supplies inputs or tools]
  Checked: Lumina MOCVD InP epitaxy reactor platform
  > ​ First, the MOCVD epitaxy steps play a crucial role and we are continuing to penetrate the market with our Lumina MOCVD InP Platform as leading photonics customers expand capacity.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm
- Applied Optoelectronics (in-house) (AAOI) [research]
  > Captive InP laser epi by MBE and MOCVD
- Broadcom (AVGO) [research]
  > Captive InP epi
- Coherent Corp. (COHR) [research]
  > In-house InP epi in Sherman TX and Jarfalla Sweden fabs, moving to 6-inch
- IQE plc (LSE AIM:IQE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IQE PLC/ADR (CIK 1550405); not verified as this company)) [research]
  > InP epiwafers for lasers and PDs, and InP epi for SiPh hybrid integration (Cardiff, Newport)
- Intel (300mm InP-on-Si photonics) (INTC) [research]
  > Captive III-V on 300mm SiPh
- IntelliEPI (英特磊) (TPEx:4971; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MBE-grown InP epiwafers (PD, laser, HBT)
- LandMark Optoelectronics (聯亞光電) (TPEx:3081; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP epiwafers for CW DFB lasers, PDs and laser front end InP epi, largely captive for own CW DFB lasers, also merchant
- Lumentum Holdings (LITE) [research]
  > Captive InP epi for EML/CW lasers
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Captive InP epi for EML and PIN-PD
- Sanan Optoelectronics (SSE:600703; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house InP epitaxy for 6-inch InP optical chips; epi capacity toward ~6,000 wafers/month
- Sumitomo Chemical (TSE:4005; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 4-inch InP epiwafers (Ibaraki)
- Sumitomo Electric (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > Captive InP epi for lasers and PDs
- Visual Photonics Epitaxy (VPEC) (TWSE:2455; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Merchant III-V epi (GaAs, InP)
- Wuhan Tianyuan (acquired InP epi entrant) (no ticker) [research]
  > Entered InP epi via CNY 7.5M acquisition (per TrendForce headline; details not read)
- Yuanjie Semiconductor (SSE STAR:688498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house InP epi for EML/CW DFB

## High-purity indium (6N-7N) and InP polycrystalline feedstock

Refined indium purified to 6N+ and synthesized with red phosphorus into InP polycrystal charge for single-crystal growth. Also feedstock for TMIn.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [unclear]
  > (“ChaoYang LiMei”), ChaoYang XinMei High Purity Semiconductor Materials Co., Ltd.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- AXT Inc. raw-material subsidiaries (no ticker) [research]
  > InP starting material (polycrystal feedstock), plus high-purity Ga, pBN crucibles and B2O3
- Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) (no ticker) [research]
  > China makes about 760 t of the roughly 1,000+ t world refinery output (USGS 2025 estimate, about 1,100 t capacity). Feinan is named in the chain map as a 4N7 maker.
- DOWA Holdings (Dowa Metals & Mining) (TSE:5714; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Listed in the chain map as a high-purity indium maker, but I found no document that confirms indium production or capacity. Treat as unverified.
- Indium Corporation (no ticker) [research]
  > High-purity indium in 6N and 6N5 grades
- Korea Zinc Co., Ltd. (KRX:010130; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refined indium recovered at Onsan (Ulsan) from its zinc circuit. Press says 97 t in 2025. Index Mundi lists capacity of 200 t (undated), and USGS gives 310 t for all of South Korea.
- Nyrstar (Auby, France; Port Pirie, Australia) (no ticker) [research]
  > Indium recovered at the Auby zinc smelter (Index Mundi lists 70 t, undated). Port Pirie was not confirmed.
- Teck Resources Ltd (Trail Operations) (TECK, TCKRF (type unknown), TSX:TECK.B) [research]
  > Primary refined indium, a by-product of zinc refining at Trail BC, sold into the US. Purity is not stated; not shown to be 6N-7N grade.
- Young Poong Corp. (Seokpo smelter) (KRX:000670; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]

Buyers (they say they purchase it): FTAI Infrastructure Inc. (FIP); ADURO CLEAN TECHNOLOGIES INC. (ADUR); Aqua Metals, Inc. (AQMS); NuCana plc (NCNA); Ocuphire Pharma, Inc. (IRD); AMERICAN BATTERY TECHNOLOGY Co (ABAT); BioNexus Gene Lab Corp (BGLC); Birchtech Corp. (BCHT)

## GaAs substrates (6-inch, for VCSELs)

A gallium arsenide (GaAs) substrate is a thin, polished, near-perfect crystal disc, about 150 mm (6 inch) across. A laser maker grows the ultra-thin light-emitting layers of a VCSEL (a tiny laser that shines straight up out of the chip) on top of it. In AI data centers VCSELs drive short-reach multimode optical links such as active optical cables inside and between racks. The crystal is grown from molten gallium and arsenic in a sealed furnace, usually by the vertical gradient freeze (VGF) method, which cools the melt slowly from the bottom up. It is then sliced, ground, polished and cleaned. Crystal defects become dead lasers, so yield at 6 inches is the hard part. AXT (US, production in China), Sumitomo Electric (Japan) and Freiberger Compound Materials (Germany) are the established merchant suppliers, Vital Materials and other Chinese firms are growing, and Coherent grows its own. Chinese export permits on gallium-based materials add risk.

- AXT INC (AXTI) 45 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: six-inch GaAs substrates
  > An example where yield is of special concern is for our six-inch semi-conducting gallium arsenide substrates, which can be used for manufacturing industrial lasers and LED lighting.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Qorvo, Inc. (reporting: terminated 2026-10-15 (15-12G 0001104659-26-116241); equity: delisted 2026-10-05 (25-NSE 0001354457-26-000942); former ticker QRVO) 6 hits, 10-K filed 2026-05-08 [buys it]
  > In our GaN and GaAs manufacturing operations, we use several raw materials, including GaN on silicon carbide ("SiC") wafers and GaAs wafers.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Coherent Corp. (COHR) [research]
  > GaAs substrates grown in-house (captive, for its VCSELs); not a merchant seller as far as found
- DOWA Holdings (DOWA Electronics Materials) (TSE:5714; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GaAs wafers (from my knowledge, unverified)
- Freiberger Compound Materials (no ticker) [research]
  > GaAs substrates (VGF/LEC), Germany
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > GaAs substrates (merchant and in-house)
- Vital Materials (Guangdong Vital / 先导稀材) (no ticker) [research]
  > GaAs substrates 2- to 8-inch
- Xiamen Powerway Advanced Material (no ticker) [research]
  > GaAs substrates (from my knowledge; listing status unchecked)

## High-purity gallium (6N-7N)

Gallium is a soft silvery metal that melts near hand temperature. It is not mined for itself: it is recovered as a trace by-product of aluminium refining (from bauxite, the Bayer liquor) and, to a lesser extent, zinc smelting. Crude gallium (about 99.99%) is then purified by electrolysis, vacuum distillation and crystal pulling to 6N-7N, meaning fewer than one impurity atom in a million or ten million. In optical links it is the metal half of gallium arsenide wafers (the base for VCSEL lasers) and of the metalorganic liquids used to grow laser and detector layers. China refines roughly 98-99% of the world's low-purity gallium and controls most high-purity capacity, and has licensed or banned exports since August 2023. The US-specific ban is only suspended, and Western refineries do not start until 2027-28. The difficulty is that the metal is a tiny by-product of a huge industry, so new supply needs new extraction circuits at alumina refineries plus a hard purification step.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: 7N high purity gallium
  > Revenue Revenue Recognition We manufacture and sell high-performance compound semiconductor substrates including indium phosphide, gallium arsenide and germanium wafers, and our consolidated subsidiaries sell certain raw materials, including high purity gallium ( 7N Ga), pyrolytic boron nitride (pBN) crucibles and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- 5N Plus (TSX:VNP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refined high-purity gallium. Ramaco names Canada (5N Plus) as a principal producer; the exact grade (6N/7N) is not stated in this source.
- Atlantic Alumina (ATALCO) (no ticker) [research]
  > Planned primary gallium recovery from alumina refining
- Chinese refiners (Zhuzhou Smelter, Feinan Resources, Yunnan Chihong Zinc & Germanium, Chalco, Vital Materials, Emei Semiconductor and others) (no ticker) [research]
  > Majority of world crude and 6N-7N gallium; individual listings (e.g., Chalco 601600.SS, Yunnan Chihong 600497.SS, Zhuzhou Smelter 600961.SS) not verified
- DOWA Holdings (DOWA Electronics Materials) (TSE:5714; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity gallium refining and recycling (prior knowledge; Japan is named as a refined producer country)
- Indium Corporation (no ticker) [research]
  > High-purity gallium metal and gallium compounds; Rio Tinto's partner on the Quebec pilot
- Nichia Corporation (no ticker) [research]
  > Gallium refining and recycling, mostly captive for LED/laser epi and TMGa (task seed, unverified)
- Rio Tinto with Indium Corporation (Quebec gallium pilot) (RIO, RTPPF (type unknown)) [research]
  > Pilot gallium recovery from alumina in Quebec, with Indium Corp refining
- Russian and Korean refiners (unnamed) (no ticker) [research]
  > Primary gallium; USGS lists Russia 6 t, Korea as producer
- Sumitomo Chemical (TSE:4005; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity gallium refining and recycling for GaAs/GaN (prior knowledge, unverified this run)

## Metalorganic precursors (TMIn, TMGa, TEGa, TMAl, DEZn)

Ultra-high-purity organometallics for MOCVD growth of InP-based laser and PD structures. Solid TMIn is the key indium source.

- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11 [only mentions it]
  > Our SDS® cylinders safely store and deliver hazardous gases, such as arsine, phosphine, germanium tetrafluoride and boron trifluoride, at sub-atmospheric pressure using our proprietary carbon-based adsorbent materials.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- EMCORE CORP (reporting: terminated 2025-03-11 (15-12G 0001104659-25-022547); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000150); former ticker EMKR) 4 hits, 10-K filed 2025-01-14 [buys it]
  > The production of wafers and devices involves the use of certain hazardous raw materials, including, but not limited to, ammonia, phosphine, and arsine.
  https://www.sec.gov/Archives/edgar/data/808326/000080832625000007/emkr-20240930.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [buys it]
  > We have in place emergency response plans with respect to our generation and use of the hazardous gases, which include hydrogen selenide, hydrogen sulfide, arsine, phosphine, and silane.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- Air Liquide (Euronext Paris:AI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Gallium precursors (TMGa/TEGa), per the Ramaco TRS
- Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) (no ticker) [research]
  > Electronic-grade phosphine and arsine and some MO sources (Air Liquide named as a leading TMIn competitor in a market report)
- Albemarle (ALB, ALB-PA (preferred)) [research]
  > Aluminum, magnesium and zinc alkyls 'used in ... electronics' (possible TMAl/DEZn feedstock). MOCVD/electronic grade is not confirmed.
- Dockweiler Chemicals (no ticker) [research]
  > Ultrapure MOVPE sources (prior knowledge, unverified)
- JX Advanced Metals (TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company)) [research]
  > Trimethylindium and triethylindium, plus InP substrates and indium
- Jiangsu Nata Opto-electronic Material (SZSE ChiNext:300346; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MO sources (TMIn, TMGa, TEGa, TMAl), plus electronic specialty gases and photoresists TMIn (5 t/yr nameplate, ~2 t/yr high-purity), other MO sources (TMGa, TMAl etc.), 7N phosphine and arsenic hydride via Feiyuan Gas subsidiary
- Merck KGaA / EMD Electronics (XETRA:MRK) [research]
  > Metalorganic precursors (TMGa, TEGa) for MOCVD, named as a principal western precursor producer
- Nippon Chemical Industrial (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity red phosphorus (feed for InP polycrystal and phosphine/dopant uses); not phosphine itself
- Nouryon (no ticker) [research]
  > TMIn SSG: a solid trimethylindium source for compound semiconductor MOCVD. Also other high-purity metal organics. High-purity metalorganics incl. TMIn SSG, TMGa, TMAl, DEZn
- UP Chemical (subsidiary of Jiangsu Yoke Technology) (no ticker) [research]
  > Semiconductor precursors (mainly ALD/CVD). III-V MO sources are unverified. Semiconductor precursors, including MO precursors (engine map lists as unverified)

Buyers (they say they purchase it): ECOPETROL S.A. (EC)

## MOCVD-grade phosphine and arsine

Phosphine and arsine are toxic gases made of phosphorus or arsenic bonded to hydrogen. In InP laser and photodetector epitaxy, they are the phosphorus and arsenic sources for the thin crystal layers that become a transceiver's laser. They are fed into a reactor (MOCVD) with metal-organic compounds of indium and gallium, and they decompose on a hot wafer to build the crystal. They are made by reacting phosphides or arsenides with acid or water, or via phosphorus-hydrogen routes, and then purified to parts-per-billion by distillation and adsorption. They are filled into specially valved cylinders under strict toxic-gas safety rules. Large industrial-gas groups (Merck/EMD, Linde, Air Liquide, Nippon Sanso/Matheson) and Chinese specialists such as Jiangsu Nata (Nanda Optoelectronic) supply them. They are hard mainly because of purity, toxicity, transport licensing and the long customer qualification, not because of scarce raw materials. Demand is a small volume in tonnes but critical to every InP, GaAs and VCSEL laser wafer.

- Air Liquide (Euronext Paris:AI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Electronic specialty gases incl. hydrides (unverified)
- Entegris (SDS sub-atmospheric cylinders for arsine, phosphine, GeF4, BF3) (ENTG) [research]
  > Delivery systems (SDS adsorbent cylinders) that safely store and deliver arsine and phosphine; filler/delivery rather than primary synthesis (hypothesis).
- Jiangsu Nata Opto-electronic Material (Nanda Optoelectronic) (SZSE ChiNext:300346; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Electronic phosphine and arsine; map record says ~140 t phosphine.
- Linde plc (LIN) [research]
  > Electronic specialty gases incl. hydrides (unverified)
- Merck KGaA / EMD Electronics (XETRA:MRK) [research]
  > Hydride gases for MOCVD (per map record, not verified by me)
- Nippon Chemical Industrial (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Phosphorus chemicals; phosphine maker per map record (unverified)
- Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) (TSE:4091; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Specialty and electronic gases incl. hydrides
- Other candidates not verified: Hua Te Gas (688268), CSSC Special Gases/Peric (688146), Jinhong Gas (688106), Sumitomo Seika, Resonac, SK Specialty, Air Products (no ticker) [research]
  > Possible electronic hydride/dopant gas makers; no evidence that they make MOCVD-grade PH3/AsH3.

Buyers (they say they purchase it): OSR Holdings, Inc. (OSRH, OSRHW (type unknown))

## Pyrolytic boron nitride (pBN) crucibles and B2O3 encapsulant

CVD-deposited pBN crucibles that hold InP or GaAs melts in VGF/VB/LEC growth, plus pBN parts for MOCVD and MBE. Boron oxide (B2O3) is the liquid encapsulant.

- AXT INC (AXTI) 21 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: pBN crucibles, used in its own ingot growth and sold to other companies
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- CG Material (no ticker) [research]
  > PBN VGF crucibles for GaAs, InP and GaP, >=99.99% purity
- Denka (TSE:4061; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > pBN products (task seed marks unverified)
- Guojing New Material, Thermic Edge, CVT, Stanford Advanced Materials, CG Material (no ticker) [research]
  > Named as PBN suppliers in a vendor report (Stanford Advanced Materials is likely a reseller). Ownership, listing and location not established.
- Kennametal (Sintec Ceramics, PBN components) (KMT) [research]
  > Kennametal's site has a PBN components page under its Sintec Ceramics boron nitride and ceramic components line.
- Momentive Technologies (no ticker) [research]
  > pBN crucibles and coatings (prior knowledge; task seed marks it unverified)
- Morgan Advanced Materials (LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Listed among major PBN producers in a vendor report. Unverified.
- Shin-Etsu Chemical (Shin-Etsu MicroSi) (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > PBN crucibles, boats and parts made by high-temperature CVD PBN products listed among major manufacturers in a vendor report; engine context lists Shin-Etsu MicroSi. Not confirmed from a primary source in this run.
- Xiamen Innovacera (no ticker) [research]
  > pBN crucibles and parts (task seed lists it as a sourced maker)

## [note kept private]

[note kept private]

- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [buys it]
  > If there is an insufficient supply of wafers, particularly SOI wafers, to satisfy our requirements, we may need to limit or delay our production, which could materially and adversely affect our results of operations, financial condition, business and prospects.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2025-04-24 [buys it]
  > We have many years of experience in various semiconductor manufacturing, especially in the production of SOI wafers, 12-inch dry/immersion development and germanium/silicon germanium epitaxy technology.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm
- Atomera Inc (ATOM) 1 hits, 10-K filed 2024-02-15 [only mentions it]
  > Work with our foundry partners and fabless licensee shows potential for additive improvements on specialized SOI wafers used to manufacture radio frequency, or RF, devices, which are also referred to as RFSOI wafers.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316824001031/atomera_i10k-123123.htm
- GlobalWafers (TPEx:6488; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon wafers (SOI capability). Photonics-SOI qualification unverified.
- National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic (Shanghai STAR Market:688126; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- Okmetic Oy (no ticker) [research]
  > Bonded SOI and cavity SOI for MEMS and some photonics (hypothesis)
- SUMCO Corporation (Tokyo Stock Exchange:3436; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon wafers; has made SOI wafers historically, photonics SOI unconfirmed (hypothesis)
- Shin-Etsu Chemical (Shin-Etsu Handotai) (SHECF (type unknown), Tokyo Stock Exchange:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > SOI wafers (bonded and Smart Cut under licence historically); photonics-grade volume unconfirmed
- Shin-Etsu Handotai (Shin-Etsu Chemical) (no ticker) [research]
  > Silicon and SOI wafers. Photonics-grade SOI supply not confirmed.
- Soitec (SLOIF (type unknown), Euronext Paris:SOI; not registered for SEC periodic reports (F-6EF 0001193805-26-000768 2026-06-05); no verified US equity line) [research]
  > [note kept private]

## Faraday rotator crystals (Bi-substituted rare-earth iron garnet LPE films on SGGG substrates)

A Faraday rotator is a small, thin crystal chip that twists the polarization of light when placed in a magnetic field, and does so the same way regardless of travel direction. Placed between two polarizers, it lets laser light pass forward but blocks reflections coming back, which would otherwise destabilize the laser. Every free-space optical isolator inside an EML-based transceiver or external laser source for co-packaged optics needs one. The chip is a bismuth-doped rare-earth iron garnet film grown atop a gadolinium-gallium garnet wafer (SGGG) by dipping the wafer in a molten flux of oxides at about 900 C, a process (liquid-phase epitaxy) that takes long, furnace-time-limited growth runs and careful thickness control. Few firms master it: Japanese Granopt (Sumitomo Metal Mining and Mitsubishi Gas Chemical) and Oxide Corporation, Coherent (largely captive) and Chinese suppliers. It is hard because film thickness must be tuned to the wavelength within tight tolerances, growth takes weeks of furnace time, and the substrate and film depend on heavy rare earths (gadolinium, bismuth, terbium/yttrium class) largely sourced from China, now under export control.

- Coherent Corp. (COHR) [research]
  > Magneto-optic garnet rotators and isolators, mostly for its own transceivers and isolators
- Fujian Castech Crystals (福晶科技) (SZSE:002222; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Faraday rotators (about 1% of revenue)
- Granopt (no ticker) [research]
  > Bi-substituted rare-earth iron garnet LPE Faraday rotators on SGGG
- Oxide Corporation (TSE Growth:6521; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Faraday rotator crystals (garnet) at its No.6 plant, Hokuto, Yamanashi
- Senyi Quantum (森意量子) (no ticker) [research]
  > Faraday rotator garnet Faraday rotators (map record)
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Garnet Faraday rotator materials (older reports; current status unverified)

## Optical fiber and fiber preform (incl. bend-insensitive single-mode)

Optical fiber is a hair-thin strand of ultra-pure glass that carries light signals. In an AI data center it is the cabling that links GPU racks to switches and to each other, and it feeds the connector, fiber-array and cable products above it. It is made in two steps. First a 'preform', a solid glass rod about the width of a wrist, is built by depositing layers of silica doped with germanium or fluorine from gases such as silicon tetrachloride (methods named MCVD, OVD and VAD). Then the preform is heated to about 2,000 C at the top of a draw tower several storeys high and pulled into fiber at tens of metres per second, coated with polymer and spooled. Bend-insensitive fiber has an extra low-index glass trench around the core so it survives tight turns inside dense racks. The preform is the scarce step: the deposition equipment is slow to build and tune, so adding preform capacity takes 18-24 months, while drawing fiber from existing preforms is comparatively easy. Corning, YOFC, Hengtong, ZTT, FiberHome, Fujikura, Sumitomo Electric, Furukawa/OFS and Prysmian make most of the world's fiber; only vertically integrated makers have secure supply, and cable makers that buy fiber are exposed.

- CORNING INC /NY (GLW) 6 hits, also in our research, 10-K filed 2026-02-12 [makes it]
  Checked: single-mode optical fiber, including bend-insensitive ClearCurve
  > Our carrier network product portfolio encompasses an array of optical fiber products, including Vascade® optical fibers for use in submarine networks; LEAF® optical fiber for long-haul, regional and metropolitan networks; SMF-28e® ULL and TXF® fiber for more scalable long-haul and regional networks; SMF-28e+™ single-mode optical fiber providing additional transmission wavelengths in metropolitan and access networks and ClearCurve® ultra-bendable single-mode fiber for use in multiple-dwelling units and fiber-to-the-home applications.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- FiberHome Telecommunication Technologies (SSE:600498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber preform, optical fiber and cable Preforms and fiber (Wuhan); preform project with 2-year build
- Fujikura (TSE:5803; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Fujikura Ltd/ADR (CIK 2043424); not verified as this company)) [research]
  > Optical fiber and fiber cable (incl. high-density data center cable); preform in-house (not separately verified here)
- Furukawa Electric (incl. OFS) (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical fiber, preform and high-density data center fiber cable (OFS in the US)
- Hengtong Optic-Electric (SSE:600487; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber preform, optical fiber and cable
- Heraeus Covantics (Heraeus Group) (no ticker) [research]
  > Large synthetic fused silica cylinders for fiber cladding, and silica tubes for core rod and preform production (upstream preform material)
- IPG Photonics (IPGP) [research]
  > Captive preforms and drawing for specialty active fiber in its own fiber lasers; not a telecom merchant
- Prysmian (incl. Draka) (PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) [research]
  > Preforms and fiber (France, Netherlands, Italy, Brazil); YOFC shareholder
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Synthetic quartz and preform materials for optical fiber (merchant preform role not verified in this pass)
- Sterlite Technologies (STL) (STLTECH (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Preforms and fiber (Aurangabad) and cable
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > Optical fiber (incl. ultra-low-loss and bend-insensitive) and cable; preform in-house (not separately verified here)
- Tongding Interconnection Information (SZSE:002491; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber and cable; preform integration unknown
- Yangtze Optical Fibre and Cable (YOFC) (SSE:601869, HKEX:6869; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber preform (rod), single-mode, bend-insensitive and specialty (polarization-maintaining) fiber and cable Preforms (PCVD, VAD, OVD) and fiber, all grades; reported about 5,600 t/yr preform capacity and 14.6% global fiber share in 2025.
- Zhejiang Futong Optical Fibre Technology (no ticker) [research]
  > Fiber and preforms (Futong group)
- Zhongtian Technology (ZTT) (SSE:600522; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fiber preform, optical fiber and cable

## Germanium tetrachloride (GeCl4), fiber-optic grade

Germanium tetrachloride is a clear, fuming liquid made by reacting germanium (a rare metal or its oxide) with chlorine or hydrochloric acid, then distilling it to extreme purity. Inside an optical fiber maker, it is vaporised together with silicon tetrachloride and burned or reacted in a glass-making process (MCVD, OVD or VAD) so that a little germanium oxide ends up in the glass core. That raises the core's refractive index above the surrounding cladding, which is what keeps light trapped inside the fiber. The glass rod it forms (the preform) is later drawn into the fiber that links AI servers, switches and data centers. Only a small amount goes into each kilometre of fiber, but there is no cheap drop-in replacement for most fiber designs. Supply sits upstream of a metal that China dominates (about 60-68% of germanium output) and licenses for export. Western supply of the chemical rests on a few refiners, such as Umicore (Quapaw, Oklahoma, per USGS) and Teck, who must buy or recycle germanium feedstock. It is hard because the product must be ultra-pure (ppb-level metal and hydrogen-containing impurities), is toxic and corrosive, and the feedstock is scarce, licensed and expensive.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [only mentions it]
  > Our raw material companies produce materials, including raw gallium (4N Ga), high purity gallium (6N and 7N Ga), starting material for InP, arsenic, germanium, germanium dioxide, pyrolytic boron nitride (pBN) crucibles, quartz tubing and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- 5N Plus (TSX:VNP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refined germanium, GeO2 and germanium compounds; GeCl4 possible (hypothesis)
- Nanjing Germanium Co. and other Chinese private makers (Sichuan Western Minmetals, Emei Semiconductor) (no ticker) [research]
  > Germanium and GeCl4 (hypothesis)
- PPM Pure Metals (no ticker) [research]
  > Germanium refining (Ramaco). GeCl4 is unverified.
- Ramaco Resources (Brook Mine, prospective) (METC, METCB, METCI (debt), METCZ (debt)) [research]
  > Planned germanium oxide (and gallium and rare-earth oxides) from coal-hosted critical minerals; not producing
- Umicore (Euronext Brussels:UMI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Germanium refining from imported concentrates (Belgium). The Ramaco TRS says an Oklahoma facility makes GeCl4 for US fiber makers but does not name the owner; attributing it to Umicore's Quapaw site is my own inference from prior knowledge. Germanium tetrachloride for fiber optics, from imported and
- Vital Materials (Guangdong Vital / Xiandao) (no ticker) [research]
  > Germanium and germanium compounds incl. GeCl4 (hypothesis)
- Yunnan Chihong Zinc & Germanium (SSE:600497; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Germanium products (refined germanium). GeCl4 output is unverified.
- Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) (SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Germanium products. Ramaco names it a major Chinese producer. Its fiber-grade GeCl4 line is from prior knowledge and unverified.
- Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) (SSE:600961; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Germanium metal, GeO2, GeCl4 from lead-zinc smelting residues (my knowledge, not verified)

## MOCVD reactors for InP/GaAs photonics (As/P-capable)

Planetary or close-coupled-showerhead (Aixtron G10-AsP) and TurboDisc (Veeco Lumina) reactors that grow laser and PD epi, including regrowth.

- VEECO INSTRUMENTS INC (VECO) 11 hits, also in our research, 10-Q filed 2026-11-04 [makes it]
  Checked: Lumina/Lumina+ As/P MOCVD batch reactors
  > ​ Additional Compound Semiconductor market opportunities include MOCVD systems used to manufacture specialized devices for space-based solar applications, microLED displays and other photonics applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Aixtron (Xetra:AIXA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > G10-AsP planetary MOCVD reactors for InP/GaAs laser and photodetector epitaxy
- CVD Equipment Corp (CVV) [research]
  > ET-3000 MOCVD for compound semiconductor R&D; not a production InP supplier
- Riber (Euronext Growth Paris:RIB; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MBE production systems (MBE 6000) used for InP photonic chips, a substitute for MOCVD in some structures

## VGF/VB crystal growth furnaces for InP and GaAs

High-pressure (up to ~40 bar for InP) vertical gradient freeze furnaces with multi-zone heaters for 4-6 inch III-V single crystals.

- AXT INC (AXTI) 6 hits, also in our research, 10-K filed 2026-03-17 [buys it]
  > Tongmei uses its proprietary vertical gradient freeze (VGF) technology for growing single crystal Indium Phosphide (InP), Gallium Arsenide (GaAs) and Germanium (Ge) ingots.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926008612/axti20251231_10k.htm
- Kobe Steel (Kobelco) (TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vertical Bridgman crystal growth furnaces (task seed marks it sourced; URL not provided)
- PVA TePla (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Kronos VGF crystal-growth systems for InP and GaAs single crystals; 4-6 inch crucibles; up to 40 bar Merchant VGF crystal growth systems for GaAs and InP (standard up to ~10 bar; InP special version up to 40 bar) and InP synthesis systems; also SiC and silicon crystal growers.
- Sumitomo Electric Industries (in-house) (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > Captive VB/VGF growth for InP and GaAs substrates (task seed marks unverified)

## DFB grating lithography: e-beam lithography and displacement Talbot lithography

DFB lasers, and the laser section of EMLs, choose their colour (wavelength) with a microscopic ripple pattern called a grating, spaced about 200 nanometres apart, far thinner than a hair. The pattern is printed on the wafer before the laser layers are completed, either by an electron beam that draws the lines one by one (flexible but slow, so a fab may need many tools) or by displacement Talbot lithography, which exposes the whole wafer through a mask with deep-UV light and a precise sliding motion (fast, but a fixed pattern). Electron-beam writers come from a handful of firms (JEOL, Raith, Elionix, Crestec, Advantest, Vistec); Talbot tools come essentially from one Swiss private company, Eulitha. Few vendors, small volumes and long build and calibration times make these tools a hidden bottleneck for the lasers in 800G and 1.6T transceivers.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [only mentions it]
  > Wafer Fabrication Process begins with the generation of a photomask through the definition of the circuit design pattern on a photographic negative, known as a mask, by an electron beam or laser beam writer.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF (type unknown)) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  > E-beam metrology and inspection (HMI) Our HMI e-beam systems use an electron beam to locate and analyze individual chip defects – errors that would affect the chip’s performance – among millions of printed patterns.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- PHOTRONICS INC (PLAB) 6 hits, 10-K filed 2025-12-17 [buys it]
  > We support customers across the full spectrum of IC Production by manufacturing photomasks using electron beam or optical (laser-based) lithography systems.
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- [note kept private]
  > Electron-beam lithography systems (EBL line, from own knowledge); main business is test equipment
- Crestec (no ticker) [research]
  > E-beam lithography systems (product development under a METI SME program)
- Elionix (no ticker) [research]
  > High-resolution e-beam lithography systems (sub-5nm patterning)
- Eulitha (no ticker) [research]
  > Automated displacement Talbot lithography (DTL) tools that print DFB gratings on InP wafers
- JEOL (TSE:6951; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JEOL LTD/ADR (CIK 2089509); not verified as this company)) [research]
  > Electron-beam lithography systems (JBX-8100FS series) used for DFB laser grating writing
- Raith (no ticker) [research]
  > E-beam lithography and nanofabrication systems
- Raith GmbH (no ticker) [research]
  > E-beam lithography systems (EBPG, VOYAGER)
- Ushio (TSE:6925; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Interference (holographic) exposure system for DFB gratings: 266nm DPSS source, pitch-compensation optics (0.01nm fringe measurement) and digital-holographic CPM phase-shift structure
- Vistec Electron Beam (no ticker) [research]
  > Variable-shaped-beam e-beam lithography systems (SB25x) for photonics and advanced semiconductors

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS); CITIUS ONCOLOGY, INC. (CTOR); Medicus Pharma Ltd. (MDCX, MDCXW (warrant)); StandardAero, Inc. (SARO)

## InP dry and wet etch tools (ICP/RIE ridge, mesa and grating etch)

Etch tools carve the microscopic structures into the indium phosphide (InP) wafers that become the lasers and photodiodes inside optical transceivers: the narrow ridge that guides light, the isolation mesas around each device, and the periodic grating that sets a laser's colour. Dry etching uses a plasma (electrically excited gas, typically chlorine-based or methane/hydrogen-based for InP) in a vacuum chamber; an inductively coupled plasma (ICP) source sets plasma density and a separate bias sets ion energy (reactive-ion etching, RIE). Wet etching uses liquid chemistry for gentle, selective steps and cleaning. InP is harder to etch than silicon: it needs heated chucks and chlorine-type chemistry, and sidewalls must be smooth and vertical or the laser loses light and reliability. Specialist compound-semiconductor etch vendors (Samco, Oxford Instruments, SPTS/KLA, Plasma-Therm) and Veeco (wet) serve this niche; large silicon etch makers could serve 6-inch lines but are not the usual choice. The tools are not a hard bottleneck, but ordering and qualifying them gates how fast new 6-inch InP lines start.

- VEECO INSTRUMENTS INC (VECO) 6 hits, also in our research, 10-K filed 2026-02-25 [makes it]
  Checked: ion beam etch (NEXUS IBE) and WaferEtch wet etch systems for laser diodes; not ICP/RIE
  > Our NEXUS ® IBE systems are used to precisely etch complex features on materials which are challenging to pattern by traditional reactive ion etching techniques.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- AMTECH SYSTEMS INC (ASYS) 5 hits, 10-K filed 2026-12-09 [only mentions it]
  > PATENTS The following table shows our material patents and the expiration date of each patent: Product Countries Expiration Date or Pending Approval Ultrafast gas bearing-based reactive ion etching Europe 2030 Lapping machine adjustable mechanism Various 2027 RFID-containing carriers used for silicon wafer quality United States 2030 Polishing machine wafer holder Various 2037 Devices, Systems and Methods for Flux Removal from Furnace Process Gas Various 2038 To our knowledge, there are currently no pending lawsuits against us regarding infringement of any existing patents or other intellectual...
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- Advanced Micro-Fabrication Equipment (AMEC) (SSE STAR:688012; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ICP etch tools including compound-semiconductor/LED-class ICP; InP use unconfirmed
- KLA (SPTS Technologies) (parent Nasdaq:KLAC) [research]
  > Plasma etch and deposition for specialty and compound semiconductors. InP laser etch specifically is unverified.
- Naura Technology Group (SZSE:002371; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon and compound-semiconductor ICP etch tools; plausible supplier to Chinese InP laser makers such as Yuanjie
- Oxford Instruments (Plasma Technology) (LSE:OXIG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Front-end plasma etch and deposition solutions for InP lasers and photodiodes
- Plasma-Therm (no ticker) [research]
  > ICP/RIE etch for compound semiconductors, LED and photonics (from knowledge)
- Samco Inc (TSE Prime:6387; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ICP/RIE plasma etch (and deposition) systems for compound semiconductors, including InP laser and PD structures
- ULVAC / SENTECH / Evatec / Trion / Corial (no ticker) [research]
  > Smaller RIE/ICP vendors (ULVAC 6728.T public in Japan; SENTECH, Corial private in Germany/France; Evatec private Switzerland; Trion US). From knowledge only, not checked.

## Laser facet passivation and coating (ion beam deposition, ECR sputtering) and bar cleaving

A semiconductor laser is a tiny chip whose two cleaved end faces (facets) act as the mirrors of the laser cavity. After the wafer is sliced into thin bars, the facets are cleaned, passivated (chemically sealed so they do not oxidise or burn out at high optical power) and covered with thin optical coatings: a low-reflectivity (anti-reflective) layer on the output side and a high-reflectivity layer on the back. Coating sets the output power, wavelength stability and long-term reliability, which matters most for the high-power continuous-wave (CW) lasers that feed silicon-photonics transceivers and co-packaged optics. It is done by loading hundreds of bars into a vacuum fixture and depositing nanometre-thick dielectric layers with ion beam deposition (IBD), ECR sputtering or ion-assisted e-beam evaporation. Almost all laser makers do this step in-house, so the 'makers' are the laser vendors themselves, while the tools are dominated by Veeco (Spector IBD) with Oxford Instruments, Optorun, Shincron and Evatec as alternatives. It is hard because the bar-handling, die-cutting and passivation steps are labour-intensive and low-throughput, defects at the facet cause catastrophic optical damage, and every recipe change needs reliability requalification.

- VEECO INSTRUMENTS INC (VECO) 20 hits, also in our research, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: ion beam deposition systems (IBD) used for optical coatings incl. laser mirrors and AR coatings
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Coherent Corp. (COHR) [research]
  > In-house facet coating for its InP and GaAs lasers (inferred)
- Innolume GmbH (no ticker) [research]
  > In-house QD laser facet coating, adopting Spector IBD
- Lumentum Holdings (LITE) [research]
  > Performs facet coating in-house for its InP EML and CW lasers (hypothesis, not confirmed in filings read)
- Optorun (TSE:6235; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical thin-film (IAD e-beam and sputter) coaters; laser facet use is unverified
- Oxford Instruments (IonFab IBD) (LSE:OXIG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ion beam deposition and etch tools; use for facet coating is unverified this run Ion beam deposition tools alternative (equipment)
- Shincron (no ticker) [research]
  > Optical thin-film coaters; laser facet use is unverified
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > In-house facet coating for its laser diodes (inferred)

## Laser burn-in, reliability and wafer-level burn-in systems

Every laser that goes into an optical transceiver must prove it will not fade or die early, because a failed laser in a data center means pulling a module out of a rack. Burn-in is the screening step: lasers are run hot, at elevated current, for hours to days while light output and voltage are logged, and weak parts that degrade fast are thrown away. Traditionally this is done on bars or single chips mounted on small carriers in racks of ovens with many electrical and optical measurement channels (LIV means light-current-voltage curves). The newer approach is wafer-level burn-in: the whole wafer, including silicon photonics wafers with lasers attached, is contacted at once through a disposable probe plate and stressed in a chamber, so bad devices are found before expensive dicing, packaging and assembly. The machines combine thermal chambers, many-channel precision power supplies, optical power sensors, contactors and test software. Aehr Test Systems (FOX-XP) is the one listed pure-play with a commercial wafer-level system targeted at photonics; Chroma ATE (Taiwan) sells laser-diode aging and LIV systems; other makers are mostly private or in-house at the laser makers. It is hard because each channel must hold precise current and temperature for days, optical measurement must repeat across thousands of devices, and a new test method must be qualified with each laser maker, which takes quarters.

- AEHR TEST SYSTEMS (AEHR) 5 hits, also in our research, 10-Q filed 2026-11-06 [makes it]
  Checked: wafer-level and package-level burn-in test systems (FOX-XP/NP/CP) used to screen lasers
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- [note kept private]
  > [note kept private]
- Chroma ATE (TWSE:2360; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Laser diode burn-in and lifetime test systems (58604/58605 modules with up to 256/768 SMU channels, ACC/APC modes); CPO and photonics test
- Cohu (COHU) [research]
  > Burn-in and test handlers; laser-specific burn-in not confirmed
- Lianxun Instruments (联讯仪器) (SSE STAR:688808; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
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

- Nuburu, Inc. (BURU, BURUW (type unknown)) 8 hits, 10-K/A filed 2024-11-08 [buys it]
  > Proprietary active alignment The Nuburu design approach requires extremely precise alignment.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- ASMPT (HKEX:0522; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Advanced-packaging and die-attach bonders; named in the CPO alignment market report
- Aerotech (no ticker) [research]
  > Motion controllers and stages for PICAlign multichannel alignment
- Allring Tech (萬潤) (TPEx:6187; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon photonics coupling equipment (extension of its dispensing and assembly tools)
- Besi, Toray Engineering, Shibaura Mechatronics, Finetech, Physik Instrumente, MKS (Newport) (no ticker) [research]
  > Adjacent bonders and motion systems; photonics-specific active alignment not confirmed
- Bozhon Precision (博众精工) (SSE STAR:688097; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical module coupling equipment (entering)
- Colibri Technologies (科瑞技术) (SZSE:002957; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical module coupling equipment (entering)
- FitTech (no ticker) [research]
  > CPO optical coupling equipment
- GMT Global (高明鐵) (listing not verified (research names TPEx); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Six-axis precision stages for fiber-coupling alignment in CPO processes
- Hiwin Mikrosystem (大銀微系統) (TWSE:4576; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Precision positioning platforms for CPO/SiPh inspection equipment (a component of test/alignment tools)
- Kulicke & Soffa (KLIC) [research]
  > APTURA fluxless thermo-compression bonding for heterogeneous integration, including CPO
- Laile Optoelectronics (来勒光电) (no ticker) [research]
  > Optical module coupling equipment
- Leishen Technology (镭神技术) (no ticker) [research]
  > Optical module coupling equipment
- Liechi Intelligent (猎奇智能) (no ticker) [research]
  > Optical module coupling equipment
- Mycronic (MRSI Systems) (Nasdaq Stockholm:MYCR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MRSI high-precision die bonders for lasers, PDs and photonic components
- Mycronic AB (MRSI Systems) (Nasdaq Stockholm:MYCR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MRSI high-accuracy die bonders and photonics/optoelectronics assembly platforms
- Palomar Technologies (no ticker) [research]
  > Precision die bonders and wedge/ball bonders for optoelectronic packages
- RoboTechnik (ficonTEC) (SZSE ChiNext:300757; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ficonTEC automated active alignment/fiber-coupling, assembly and test equipment for SiPh/CPO modules (wafer-level to die-level), and OCS assembly lines
- SENKO Advanced Components (no ticker) [research]
  > PICAlign alignment architecture (connector/FAU side)
- Santec Holdings (TSE:6777; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optical power meters, tunable lasers and light sources inside PICAlign alignment systems (with Aerotech, SENKO); not a standalone bonder
- Suruga Seiki (no ticker) [research]
  > CPO optical coupling alignment platforms: fine-motion stage structure, fast light-search algorithms and optical-power feedback measurement
- TOYO Automation (東佑達) (listing not verified (research names TPEx / TWSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Linear motion modules and CPO optical coupling alignment platforms (with Suruga Seiki)
- TOYO Automation, GMT Global, Allring Tech, FitTech (no ticker) [research]
  > Regional photonics alignment and bonding tools named on the map
- Weijian Intelligent (微见智能) (no ticker) [research]
  > Optical module coupling and high-precision die-attach equipment

## Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD)

Before a silicon photonics chip (a chip that carries light on tiny waveguides) is bonded to lasers, fibers and electronics in a co-packaged optics module, it is tested on the wafer. A wafer prober is a precision robot that positions the wafer under electrical needles and, for photonics, under optical fibers or probe heads. Light must be coupled into on-wafer gratings or edge couplers, which needs sub-micron alignment, whereas ordinary electrical probers align to tens of microns. A test cell combines the prober, tunable lasers, optical power instruments, high-speed electrical testers and alignment software. The goal is known good die: only working chips go on to costly packaging, where one bad chip scraps an expensive module. FormFactor (with Advantest and Keysight as partners) leads; Teradyne and ficonTEC offer double-sided cells. Optical alignment know-how and calibrated measurement software make entry hard.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > By using this technology, the memory known good die issue can be mitigated and the development cycle time and cost can be reduced.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [makes it]
  Checked: wafer-level test and burn-in systems that also test photonic devices (FOX-CP)
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [only mentions it]
  > One current process to manufacture advanced packaging involves attaching known good die to a 300mm wafer.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- [note kept private]
  > ATE and test cells for SiPh/CPO (task seed marks it sourced; detail not re-verified)
- Chroma ATE (TWSE:2360; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > CPO and silicon photonics test equipment (investing in CPO test)
- FormFactor (FORM) [research]
  > Wafer probers and probe cards plus optical probing (Keystone Photonics) for SiPh, CPO and NPO wafer-level and known-good-die test
- Keysight Technologies (KEYS) [research]
  > PIC wafer-test instrument solution integrated with FormFactor Velox
- MPI Corporation (TPEx:6223; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Probe cards and probe systems, including photonics probing (task seed marks unverified)
- Robo Technik (ficonTEC) (SZSE ChiNext:300757; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > WLT-D2 double-sided wafer test system via ficonTEC subsidiary
- Teradyne (Quantifi Photonics) (TER) [research]
  > Photonic integrated circuit (PIC) test solutions and silicon photonics test within its Product Test segment

Buyers (they say they purchase it): 908 Devices Inc. (MASS); Bionano Genomics, Inc. (BNGO)

## CPO advanced packaging / OSAT integration (PIC+EIC stacking, CoWoS/SoIC/FOCoS-class co-packaging with switch ASICs)

Co-packaged optics (CPO) moves the light-to-electricity conversion off a pluggable module at the panel and puts it right next to the switch chip. This step is the assembly: a silicon photonics chip (carries light) is stacked with a small electronic chip (drivers and amplifiers), and that optical engine is mounted on the same package substrate as the big switch or accelerator chip. It is done with the same advanced packaging machinery as AI accelerators (2.5D interposers, hybrid bonding, fan-out), plus extra steps unique to light: attaching fibre arrays, aligning to laser sources, and testing optically. TSMC (COUPE) and the big OSATs ASE/SPIL and Amkor dominate because they own the packaging lines and the yield learning; it is hard because it competes for CoWoS-class capacity, needs micron-level optical alignment, heat management and optical test that few lines have. Volumes are still early (Nvidia Quantum-X/Spectrum-X photonics, Broadcom Bailly/Davisson), so the real constraint is yield and qualification, not yet raw capacity.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01 [makes it]
  Checked: CPO / advanced OSAT packaging (FOCoS, 2.5D/3D, co-packaged optics processing)
  > Notable technologies include ASEH’s FOWLP (Fan-Out Wafer-Level Package), high-density RDL-based Fanout Package-on-Package (FOPoP), Fanout Chip-on-Substrate (FOCoS), Fanout Chip-on-Substrate-Bridge (FOCoS-Bridge), Fanout System-in-Package (FOSiP), Through Silicon Via (TSV)-based 2.5D and 3D IC, along with Co-Packaged Optics processing capabilities.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, also in our research, 10-K filed 2026-02-20 [makes it]
  Checked: CPO packaging technology (OSAT)
  > We believe that our CPO packaging technology developments will permit ever increasing interface bandwidth improvements between processors, artificial intelligence accelerators, memory and other support components, all coupled together through our CPO solutions.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- Himax Technologies (with FOCI) (HIMX) [research]
  > Wafer-level optics (WLO) for CPO fibre-coupling with FOCI; component/connector, not full packaging
- Intel (Foundry packaging, EMIB; silicon photonics) (INTC) [research]
  > EMIB-class packaging and in-house silicon photonics; CPO packaging unverified in this pass
- JCET Group / Tongfu Microelectronics / Hana Micron / Nepes (candidates) (no ticker) [research]
  > Candidate OSATs (SSE:600584, SZSE:002156, KOSDAQ, KOSDAQ) in fan-out/advanced packaging; CPO capability not verified
- Powertech Technology Inc. (PTI) (TWSE:6239; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Reported expansion into CPO and FOPLP packaging; capability level unconfirmed
- TSMC (TSM, TSMWF (type unknown), TWSE:2330) [research]
  > COUPE compact universal photonic engine (SiPh PIC + EIC stacked with SoIC-X) and COUPE on Substrate; CoWoS for ASIC integration

## Optical module contract manufacturing and precision optical assembly (EMS for transceivers, CPO subassemblies and OCS)

A contract manufacturer (EMS, electronics manufacturing services) builds optical modules for companies that design them but do not want to run their own factories. A transceiver is a small pluggable box that turns electrical signals into light and back, so switches and servers can talk over fiber. Building one means placing lasers, photodiodes and lenses to micron accuracy, bonding a driver and signal-processing chips to a circuit board, aligning fiber, then running long electrical and optical tests and burn-in. Fabrinet, based in Thailand, dominates the Western-OEM version of this work: its FY2026 10-K says it is a global leader in precision optical, electro-mechanical and electronic manufacturing for optical communications, and about 48% of FY2026 revenue ($4.64B) came from the data center category. The business is hard to enter because of lengthy qualification cycles, the need to show precision-optical process skill and to protect customer IP, and trained assembly labor and cleanroom buildings that take time to build. It is not the tightest constraint in the chain: indium phosphide lasers and DSPs are scarcer. The leading Chinese module makers (Innolight, Eoptolink) assemble in-house and compete with, rather than use, contract manufacturers.

- Fabrinet (FN) 24 hits, also in our research, 10-Q filed 2026-11-03 [makes it]
  Checked: advanced optical packaging and precision optical, electro-mechanical and electronic contract manufacturing for optical communication modules
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20 [only mentions it]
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

- Broadcom Inc. (AVGO) 6 hits, also in our research, 10-K filed 2025-12-18 [buys it]
  > Our manufacturing processes and those of our CMs rely on many materials, including silicon, gallium arsenide and indium phosphide (“InP”) wafers, copper lead frames, precious and rare earth metals, mold compound, ceramic packages and various chemicals and gases.
  https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 6 hits, 20-F filed 2026-02-26 [buys it]
  > Our manufacturing processes consume significant amounts of energy and use many materials, including silicon and SiC, GaN and glass wafers, lead frames, mold compound, ceramic packages and chemicals, gases and water.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- SatixFy Communications Ltd. (reporting: terminated 2025-07-08 (15F-12B 0001178913-25-002329); equity: delisted 2025-07-02 (25-NSE 0001143313-25-000042); former ticker SATX; formerly STXYF (type unknown)) 4 hits, 20-F filed 2025-04-01 [buys it]
  > Our chips and satellite communications systems, including the manufactured assemblies used in our satellite communications systems, are manufactured by third parties in several countries in Europe and in the Far East using inputs, such as silicon wafers, laminate substrates, gold, copper, lead frames, mold compound, ceramic packages and various chemicals and gases as well as other production supplies used in our manufacturing processes.
  https://www.sec.gov/Archives/edgar/data/1915403/000117891325001156/zk2532913.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12 [buys it]
  > We purchase numerous raw materials, such as ceramic packages, precious metals, semiconductor wafers and ICs, from a limited number of external suppliers.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- Akoustis Technologies, Inc. (reporting: reports not current (latest periodic report 10-Q 2024-11-14, 0001213900-24-097800; more than 15 months old); equity: delisted 2025-06-06 (25-NSE 0001354457-25-000512); former ticker AKTS) 2 hits, 10-K filed 2024-10-08 [buys it]
  > However, certain materials, e.g., high temperature co-fired ceramic (“HTCC”) ceramic packages, bonded wafers and automotive grade TCXO/VCTCXO IC’s are single-sourced as there is no alternative supplier or the alternative supplier does not guarantee automotive grade materials.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Focuslight Technologies (SSE STAR:688167; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Laser diode packaging and submounts (unverified)
- [note kept private]
  > AlN and alumina laser submounts with optional AuSn, ceramic and HTCC packages for optical devices
- Maruwa (TSE:5344; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company)) [research]
  > AlN ceramic substrates and packages (unverified for laser submounts)
- Niterra (NTK Ceratec) (TSE:5334; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > HTCC ceramic packages (unverified for optical use)
- Remtec (no ticker) [research]
  > AlN thin-film submounts
- Schott (no ticker) [research]
  > Hermetic glass-to-metal feedthroughs and TO headers
- SemiGen (no ticker) [research]
  > Laser diode submounts with Au/Sn pads
- Sinopack (Zhongci Electronics, CETC 13th institute) (SZSE:003031; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > HTCC ceramic housings for optical devices (unverified)
- Tecnisco (no ticker) [research]
  > Ceramic/AlN submount processing (unverified)
- Tong Hsing Electronic (同欣電子) (TPEx:6271; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > AlN thin-film submounts with PVD AuSn; ceramic substrates
- Vishay Intertechnology (Specialty Thin Film) (VSH) [research]
  > Thin-film metallized submounts with pre-deposited AuSn
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > AlN laser ceramic submounts for 800G DR8

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); RanMarine Technology B.V. (reporting: reports not current (latest periodic report 20-F 2024-07-03, 0001493152-24-026096; more than 15 months old); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001493152-26-032179 (2026-07-06; a registration statement withdrawn), RW 0001493152-25-002158 (2025-01-14; a registration statement withdrawn), 8-A12B 0001493152-24-015656 (2024-04-23; a class registered for an exchange listing); formerly RAN (type unknown))

## InP polycrystal synthesis systems and 6N-7N indium and red phosphorus

Stoichiometric polycrystalline InP charge (typically synthesised from 6N-7N indium plus 6N-7N red/yellow phosphorus; used as the feed for VGF/VB/LEC boules), the high-pressure synthesis furnaces that make it, and the 6N-7N indium metal and phosphorus feed. Specification: 6N+ purity, low carrier concentration, correct stoichiometry, low oxide and inclusions. Form: polycrystal ingots or lumps of several kg per charge.

- AXT Inc (Tongmei and raw-material affiliates) (AXTI) [research]
  > Captive InP polycrystal and raw materials; sells 7N gallium, pBN crucibles, B2O3 via subsidiaries; holds equity in private Chinese raw-material companies.
- Beijing Mingjia (no ticker) [research]
  > InP polycrystal, 3 t to 20 t/yr target.
- Indium Corporation (private, US) (no ticker) [research]
  > High-purity indium metal (per engine context).
- PVA TePla AG (synthesis and VGF systems) (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Kronos VGF InP crystal growth systems (4 and 6 inch); InP synthesis systems per engine context, not independently confirmed.
- Shaanxi Indium Jie (no ticker) [research]
  > Independent merchant 6N InP polycrystal, reported 50 t/yr plus 200 t/yr phase 2.
- Yunnan Germanium Co (Yunnan Xinyao Semiconductor sub) (SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Germanium and InP substrates; reportedly integrated into InP raw material supply and says it has contracted 2027 InP raw material. Polycrystal synthesis in-house is not confirmed.

## SiC-coated high-purity isostatic graphite susceptors and satellite discs for MOCVD/MBE

Wafer carriers (susceptors, satellite discs, planetary-reactor ceiling/cover parts) machined from fine-grain, high-purity isostatic (CIP-molded) graphite, then purified (halogen, typically <5 ppm ash class) and coated with dense CVD silicon carbide (tens to ~100+ micrometres) so graphite does not outgas or contaminate InP/GaAs epitaxy. Reactor-specific geometry (Aixtron planetary satellites, Veeco/Emcore turbodisc carriers, 4-6 inch pockets). Consumable with periodic recoat or replacement. For some chemistries (GaN, high-temp SiC epi) TaC coating is an alternative. Not identical to SiC-epi susceptors, though the same makers serve both.

- Entegris (Poco Graphite) (ENTG) [research]
  > Poco graphite and SiC-coated graphite components for semiconductor (unverified in this run)
- Ibiden / Netzsch Graphite / GrafTech (no ticker) [research]
  > Named as isostatic graphite competitors only; susceptor activity not confirmed
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic extruded graphite and high-purity graphite tooling for semiconductor, compound semiconductor and PV; coated parts not confirmed
- SGL Carbon SE (XETRA:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > SIGRAFINE isostatic graphite and graphite susceptors with SiC coating for LED/MOCVD and Si/SiC epitaxy; coats parts above 1 m diameter
- Schunk Xycarb Technology (no ticker) [research]
  > CVD SiC-coated graphite MOCVD susceptors (named in market-report list)
- Semicera (no ticker) [research]
  > SiC, TaC and PyC coated graphite susceptors; claims >10,000 units in 2025
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ultra-high-purity isostatic graphite and SiC/TaC-coated semiconductor components (claim from secondary sources)
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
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
- Nippon Chemical Industrial Co., Ltd. (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 6N (99.9999%) high-purity red phosphorus, from Fukushima plants, for InP optical compound semiconductors and semiconductor dopants
- PPM Pure Metals (arsenic; Germany) (no ticker) [research]
  > High-purity arsenic and other III-V elements per market report listings
- Sichuan Western Minmetals / Emei Semiconductor Material / Shandong Humon / Haichen Optoelectronic / Jiangxi Deyi (no ticker) [research]
  > 6N red phosphorus (Western Minmetals, Emei) and arsenic (Humon, Haichen, Deyi)

## CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure)

Batch hot-wall CVD reactor: vacuum-tight water-cooled chamber, graphite heater and insulation, 1,500-2,000 C operation at low pressure (torr range), mandrels/graphite tooling, BCl3 (or other B-halide) and NH3 gas delivery, vacuum pumping, and HCl/NH4Cl scrubbing. Output is free-standing pyrolytic boron nitride (typically wall <=3 mm) shaped on mandrels into VGF/LEC/MBE crucibles. Largely custom-built, high-temperature vacuum furnace engineering.

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [unclear]
  > Chemical vapor infiltration (CVI) is a variant of a chemical vapor deposition process that is performed at low pressures to allow for coating the internal surfaces of a porous material.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Acme furnace (marketplace listing: 'BN coating boron nitride deposition furnace') (no ticker) [research]
  > Boron nitride deposition furnace with graphite heating element, >1600 C, per Made-in-China listing

Buyers (they say they purchase it): NISOURCE INC. (NI); National Energy Services Reunited Corp. (NESR); Antero Midstream Corp (AM); CUMMINS INC (CMI); Cavitation Technologies, Inc. (CVAT); Capital Clean Energy Carriers Corp. (CCEC); Essential Utilities, Inc. (WTRG); Summit Midstream Corp (SMC)

## 6N-7N high-purity indium metal

Refined indium metal at 99.9999% (6N) to 99.99999% (7N) purity, as ingot, shot or bar, further purified (zone refining, vacuum distillation, electro-refining) from 4N-5N refinery output. Main mass input to InP polycrystal synthesis (with 6N-7N red phosphorus) and to MOCVD precursors (TMI/TEI). Lower grades go to ITO, solders, CIGS and InSb.

- 5N Plus (TSX:VNP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity indium and compounds; Teck feedstock agreements for indium and germanium (dates inconsistent in search results)
- DOWA Holdings (TSE:5714; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity indium (named as known maker in the engine context; not verified in this run)
- Indium Corporation (no ticker) [research]
  > Refined indium and high-purity indium for semiconductor and solder use (grade for InP not confirmed)
- JX Advanced Metals (TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company)) [research]
  > High-purity indium and InP materials (engine context; not verified here)
- Korea Zinc (KRX:010130; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refined indium up to 99.999% (5N) at Onsan; described as the world's largest refined indium producer
- Umicore (Euronext Brussels:UMI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity indium and germanium products (engine context)
- Vital Materials (no ticker) [research]
  > High-purity metals including indium (engine context)

## High-pressure InP synthesis furnaces

High-pressure (tens of bar) in-situ or injection InP synthesis systems that react 6N-7N indium with red or white phosphorus in a pressure vessel to produce stoichiometric polycrystalline InP charge for VGF/VB/LEC growth. Specific pressure, charge size and grade specifications were not found in any primary source.

- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]

## High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified)

Isotropic graphite blocks, CIP-molded from fine coke/pitch powder (grain about 5-20 um), baked, graphitized and halogen-purified to very low ash (semiconductor grade is low-ppm; some Chinese makers claim 6N). Supplied as blocks/discs, then machined and SiC CVD-coated into MOCVD/MBE susceptors and satellite discs.

- Dongfang Tanso (Dongfang Carbon) (Beijing Stock Exchange:832175; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic ultrafine graphite, 10,000 t/yr line, semiconductor and PV uses
- Entegris (POCO) (ENTG) [research]
  > POCO premium graphite for EDM, glass, other uses; semiconductor use implied
- Fangda Carbon New Material (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ultra-high-purity isostatic graphite; claims 6N batch supply to SiC/Si semiconductor makers, substituting imports
- Mersen (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic and extruded graphite, US plant Columbia TN, semiconductor focus
- SGL Carbon SE (Xetra:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite (Bonn), SiC-coated semiconductor components
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ultra-high-purity isostatic graphite for semiconductor use (per market reports)
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isotropic graphite (world's largest claimed), SiC-coated semiconductor parts

## CVD SiC coating furnaces and graphite purification/graphitization furnaces

(a) Hot-wall vacuum CVD furnaces for depositing dense beta-SiC (typically MTS/H2 chemistry, about 1100-1400 C) on isostatic graphite susceptors, satellite discs and rings, with large batch chambers. (b) Graphite purification furnaces (halogen/Cl2 or vacuum, 2,200-2,400 C) and graphitization furnaces (Acheson or direct-resistance, up to about 3,000 C+) to get ash below ppm levels.

- Chugai Ro Co., Ltd. (TSE:1964; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial furnaces including carbonizing, graphitizing and purification furnaces for carbon materials, 3,000 C+ ultra-high-temperature furnaces
- PVA TePla AG (Xetra:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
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
- Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) (SZSE:000711; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Zinc-residue indium recovery (crude indium via Guizhou Hongtai); ITO target line in restart; planned indium recycling
- JX Advanced Metals (TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company)) [research]
  > Indium recovery from ITO scrap (US patent family 'Method for collection of valuable metal from ITO scrap', assignee not confirmed from snippet); ITO targets; TMIn/InP
- Korea Zinc (KRX:010130; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 99.99%+ indium ingot from zinc by-product at Onsan (primary, not scrap)
- Mitsui Mining & Smelting (TSE:5706; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO targets and indium recycling (named in node seed; not verified)
- Samsung Corning Advanced Glass (no ticker) [research]
  > Seed list; ITO scrap role unverified
- Sumitomo Metal Mining (TSE:5713; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Indium refining and ITO target feed (seed list; not verified)

## High-purity graphite hot zones, heaters and insulation

A crystal growth furnace for indium phosphide or gallium arsenide wafers is essentially an insulated oven that melts the raw material in a crucible and then cools it very slowly from the bottom up so one single crystal forms. The hot zone is the set of parts inside that oven: graphite heater strips or cylinders that glow with electric current, graphite shields that shape the heat, and layers of fluffy graphite felt or rigid carbon boards that keep the heat in. Their shape and cleanliness decide how smooth the temperature gradient is, and so whether the crystal grows without defects; metal impurities released from the graphite can poison the wafer. The parts are made by grinding coke and pitch into fine powder, pressing it evenly from all sides in a huge rubber mould (cold isostatic pressing), baking it and heating it to about 2,800 C to turn it into graphite, purifying it in hot halogen gas, and machining it precisely. The business is led by a few Japanese and European carbon groups (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Entegris/POCO) with fast-growing Chinese entrants. It is hard because large, uniform, ultra-pure blocks need specialised presses and long purification cycles, and every furnace builder qualifies one grade and drawing. It is a small niche on a much larger graphite industry and is probably not a hard bottleneck for optical links today.

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [only mentions it]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [only mentions it]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [only mentions it]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Calcarb / Americarb / Bay Carbon (no ticker) [research]
  > Rigid carbon-fibre insulation, graphite felt and machined hot zones for vacuum furnaces.
- Dongfang Tanso (Dongfang Carbon) (Beijing Stock Exchange:832175; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ultrafine isostatic graphite and machined parts; 10,000 t/yr line claimed.
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > POCO fine-grain graphite and machined/coated parts for semiconductor equipment and furnaces.
- Fangda Carbon New Material Co., Ltd. (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic/special graphite and carbon materials.
- Hunan Boyun New Materials (SZSE:002297; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Carbon-carbon thermal-field parts (heaters, crucibles, insulation) mostly for photovoltaic silicon puller furnaces; InP/GaAs use not established (knowledge-based).
- Ibiden Co., Ltd. (TSE:4062; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) [research]
  > Isotropic graphite (carbon products unit); hot-zone use unverified.
- Kureha Corporation (TSE:4023; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Carbon-fibre felt and rigid insulation boards for high-temperature furnaces (knowledge-based).
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic and extruded graphite, machined hot-zone parts, graphite felt and C/C insulation for high-temperature furnaces.
- Morgan Advanced Materials plc (LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Carbon and graphite components, furnace parts and insulation (knowledge-based).
- Nippon Carbon Co., Ltd. (TSE:5302; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Graphite/carbon products; hot-zone relevance unverified.
- SGL Carbon SE (Xetra:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite (Bonn, Yangquan), graphite felt and C/C hot-zone parts, SiC-coated graphite.
- Schunk Carbon Technology / Schunk Xycarb (no ticker) [research]
  > Graphite parts, felt and C/C for furnaces and semiconductor equipment.
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine isotropic graphite and machined graphite parts for semiconductor and furnace use.
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isotropic graphite blocks and machined graphite parts for semiconductor and crystal-growth furnaces, SiC-coated graphite, carbon felt/C-C.

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## Pressure vessels, multi-zone power and temperature controls

This is the sealed steel 'pressure cooker' and the control electronics inside an indium phosphide (InP) crystal-growing furnace. InP crystals are grown from a molten charge at about 1,060 C, and phosphorus tries to boil out of the melt, so the chamber is filled with inert gas at tens of times atmospheric pressure to keep it in. The vessel must be certified under pressure-equipment law (ASME or the EU Pressure Equipment Directive) with water-cooled walls, high-pressure electrical and thermocouple feedthroughs and safety interlocks. Inside, several independently powered heater zones are ramped by software in tiny steps (fractions of a degree per hour) so the melt freezes slowly from the bottom up into a low-defect crystal. These parts are made by the furnace builders themselves (PVA TePla, Kobelco, or the crystal makers in-house at AXT and Sumitomo Electric) from bought-in forgings, power controllers and sensors. The hard part is not the vessel metal but certification plus years of recipe tuning to get dislocation-free 6-inch crystals. Few merchant vendors exist, so crystal makers cannot easily buy extra capacity. Note: SEC full-text searches found no filer describing this product, and only one web search was available, so most maker statements below are unverified.

- BWX Technologies, Inc. (BWXT) 28 hits, 10-Q filed 2026-11-02 [makes it]
  Checked: fabricates pressure vessels (nuclear-grade, generic)
  > • Our Commercial Operations segment fabricates commercial nuclear steam generators, nuclear fuel, fuel handling systems, pressure vessels, reactor components, heat exchangers, tooling delivery systems and other auxiliary equipment, including containers for the storage of spent nuclear fuel and other high-level waste and supplies nuclear-grade materials, precisely machined components for nuclear utility customers and complex, heavy-walled and heat-transfer components for other customers. We supply the global nuclear industry with large, heavy components and are the only commercial heavy nuclear...
  https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/bwxt-20260930.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05 [buys it]
  > Scheduled inspections, including required safety inspections which entail the disassembly of various components such as steam boilers, pressure vessels and other equipment requiring safety certifications, are also conducted during plant turnarounds.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- Bon Natural Life Ltd (BON) 12 hits, 20-F filed 2026-01-23 [only mentions it]
  > Furthermore, various special equipment, such as boilers, pressure vessels, pressure pipes, and elevators, was in use on-site in these factories, which involve a high degree of safety risks.
  https://www.sec.gov/Archives/edgar/data/1816815/000149315226003270/form20-f.htm
- MUELLER INDUSTRIES INC (MLI) 12 hits, 10-Q filed 2026-10-21 [makes it]
  Checked: pressure vessels (generic)
  > The range of products we manufacture is broad: copper tube and fittings; line sets; brass rod, bar, and shapes; aluminum and brass forgings; aluminum impact extrusions; refrigeration valves and fittings; pressure vessels; steel nipples; insulated flexible duct systems; and high-quality wire and cable solutions.
  https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm
- BROADWIND, INC. (BWEN) 7 hits, 10-Q filed 2025-08-12 [makes it]
  Checked: pressure vessels (generic)
  > In other industrial markets, the Company provides crane components, pressure vessels, frames and other structures.
  https://www.sec.gov/Archives/edgar/data/1120370/000143774925026122/bwen20250630_10q.htm
- CHART INDUSTRIES INC (reporting: terminated 2026-07-29 (15-12G 0001193125-26-322203); equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS; formerly GTLS-PB (type unknown)) 6 hits, 10-K filed 2026-02-27 [makes it]
  Checked: pressure vessels (cryogenic and process, generic)
  > Primary products used in these applications include brazed aluminum heat exchangers, cold boxes, pressure vessels, Core-in-Kettle®, air cooled heat exchangers, and fans.
  https://www.sec.gov/Archives/edgar/data/892553/000089255326000027/gtls-20251231.htm
- FORUM ENERGY TECHNOLOGIES, INC. (FET) 6 hits, 10-K filed 2026-02-27 [makes it]
  Checked: pressure vessels (oil and gas, generic)
  > We engineer, fabricate and install separators, packaged production systems and pressure vessels, skidded vessels with gas measurement, modular process plants, header and manifold skids, process and flow control equipment and separators to help clean and process oil or natural gas as it travels from the wellhead and along the transmission line to the refinery.
  https://www.sec.gov/Archives/edgar/data/1401257/000140125726000015/fet-20251231.htm
- INNOVATE Corp. (VATE) 6 hits, 10-K filed 2026-03-26 [makes it]
  Checked: pressure vessels (generic, via Aitken)
  > In addition, through its Aitken business ("Aitken"), DBMG manufactures pressure vessels, strainers, filters, separators and a variety of customized products.
  https://www.sec.gov/Archives/edgar/data/1006837/000100683726000014/vate-20251231.htm
- Mistras Group, Inc. (MG) 6 hits, 10-K filed 2026-03-11 [only mentions it]
  > Typical issues inspected by MISTRAS technicians include potential corrosion, cracking, pitting, leaking, faults and flaws in piping, storage tanks and pressure vessels, as well as a wide range of other industrial assets and public infrastructure.
  https://www.sec.gov/Archives/edgar/data/1436126/000162828026016765/mg-20251231.htm
- TENARIS SA (TS, TNRSF (type unknown)) 6 hits, 20-F filed 2026-03-31 [only mentions it]
  > We have developed a range of technologies that are particularly suited for use in hydrogen storage and transportation, where we have seen demand for large, high-pressure vessels used in the build out of hydrogen refueling stations for heavy-duty vehicles and buses in various parts of the world.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- ArcelorMittal (MT, AMSYF (type unknown), ARCXF (type unknown)) 4 hits, 20-F filed 2026-03-06 [supplies inputs or tools]
  Checked: steel plate used for pressure vessels
  > Steel plates are also a core component for pressure vessels and many other major structural applications in power generation and petrochemical processing.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- Enerflex Ltd. (EFXT) 4 hits, 40-F filed 2026-02-26 [makes it]
  Checked: ASME Section VIII pressure vessels (gas processing skids)
  > Process pipe is designed and fabricated to ASME B31.3, pressure vessels are designed and fabricated to ASME Section VIII, and both process piping and pressure vessels undergo non-destructive testing as well as pressure testing.
  https://www.sec.gov/Archives/edgar/data/1904856/000119312526072743/efxt-ex99_1.htm
- Luda Technology Group Ltd (LUD) 4 hits, 20-F filed 2026-05-15 [only mentions it]
  > Use of Special Equipment Pursuant to the Law of the PRC on the Safety of Special Equipment promulgated on June 29, 2013 and effective on January 1, 2014, special equipment refers to boilers, pressure vessels (including gas cylinders), pressure pipelines, elevators, cranes, passenger cable -ways, large entertainment facilities and in-plant (in-factory) special motor vehicles that involve great danger to the personal and property safety, as well as other special equipment applicable to the law according to relevant laws and administrative regulations. Special equipment producers shall be license...
  https://www.sec.gov/Archives/edgar/data/1984124/000121390026057512/ea0285589-20f_ludatech.htm
- Cyberstar (no ticker) [research]
  > High-pressure crystal growth furnaces (own knowledge, unchecked)
- Kobe Steel (Kobelco) (TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vertical Bridgman crystal growth furnaces (per map record, unverified)
- Linton Crystal Technologies (no ticker) [research]
  > VGF/VB crystal growth furnaces for GaAs/InP (from own knowledge, not checked)
- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Kronos VGF crystal growth systems with 40 bar high-pressure chamber and multi-zone heater control for InP/GaAs, vessel and controls integrated

Buyers (they say they purchase it): ARGAN INC (AGX); CEMTREX INC (CETX, CETXP (type unknown)); Quality Industrial Corp. (QIND); Samsara Luggage, Inc. (reporting: reports not current (latest periodic report 10-Q 2024-11-19, 0001213900-24-100212; more than 15 months old); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001213900-24-017245 (2024-02-27; item 2.01), 8-K 0001213900-19-022829 (2019-11-12; item 2.01), RW 0001477932-13-001001 (2013-03-04; a registration statement withdrawn); formerly SAML (type unknown)); NextDecade Corp. (NEXT); ioneer Ltd (IONR, GSCCF (type unknown)); BIOHARVEST SCIENCES INC. (BHST); CSI Compressco LP (reporting: terminated 2024-04-11 (15-12G 0001193125-24-093244); equity: delisted 2024-04-01 (25-NSE 0001354457-24-000216))

## Gas panels, mass flow controllers and valves for MOCVD (hydride and metalorganic lines)

An MOCVD reactor grows the thin crystal layers inside laser and photodiode chips by feeding exact recipes of gases into a hot chamber. The gas panel is the metering and plumbing that decides how much of each gas (for example phosphine, arsine, and a carrier gas bubbled through liquid indium or gallium compounds) reaches the wafer. Layer composition, and so laser wavelength and yield, tracks those flows closely. The flow controller is a small device with a heat-based sensor and a precision valve; panels are made by welding electropolished stainless tubing, fitting ultra-clean valves, then leak, purity and flow testing. MFCs are dominated by Japanese makers (market-research vendors cite Horiba STEC as largest, then Fujikin, Proterial, Lintec, MKS/Brooks), while panel assembly is done by subsystem firms (Ultra Clean, Ichor) and the reactor makers. It is hard because of purity, leak integrity and toxic-gas safety, but parts are shared with the far larger chip-fab market, so MOCVD is a small niche and no MOCVD-specific shortage was found.

- ICHOR HOLDINGS, LTD. (ICHR) 1 hits, also in our research, 10-K filed 2026-02-20 [makes it]
  Checked: gas panels and fluid delivery systems for semiconductor tools
  > Our internally developed proprietary components can be integrated into our existing fluid delivery systems as well as our next generation gas panels.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- Beijing Sevenstar Flow (parent SZSE:002371) [research]
  > MFCs
- Bronkhorst (no ticker) [research]
  > Thermal MFCs
- CVD Equipment Corp (CVV) [research]
  > In-house chemical and gas delivery systems for own MOCVD/CVD tools
- Fujikin (TSE:6405; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UHP valves, MFCs, gas panels
- Horiba (STEC) (TSE:6856; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Horiba, Ltd./ADR (CIK 2088827); not verified as this company)) [research]
  > Mass flow controllers; vendor report cites ~61% share
- MKS Inc (incl. Brooks) (MKSI) [research]
  > Mass flow controllers, valves, pressure controllers
- Ultra Clean Holdings (UCTT) [research]
  > Gas delivery systems (weldments, valves, MFC integration) for OEM tools

Buyers (they say they purchase it): CVD EQUIPMENT CORP (CVV)

## Quartzware, showerheads and reactor liners

Inside an MOCVD reactor, which grows the thin crystal layers of laser and photodetector chips, gases enter through a perforated plate called a showerhead, and the chamber is lined with parts of fused quartz (ultra-pure glass) or coated metal. These parts steer the gas so crystal grows evenly across the wafer, and they stay clean at high temperature without shedding impurities. Quartz parts are made by melting high-purity quartz sand or synthetic silica into ingots or tubes, then cutting, welding, grinding and fire-polishing them. Showerheads are precision-drilled metal or SiC plates. They are consumables, cleaned or replaced every few runs to months. Reactor makers (Aixtron, Veeco) keep the flow design proprietary and usually sell replacements themselves, while generic quartzware comes from a few fused-quartz specialists in Japan, Germany, the US and China. The item is small and low in value, so the constraint is weak: it is hard only because of reactor-specific designs and feedstock purity. This pass was thin on evidence (one web search, no SEC hits naming MOCVD quartzware), so most of it is hypothesis.

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [makes it]
  Checked: quartz components for its process equipment (partly in-house)
  > Quartzware – The majority of our process equipment solutions, utilize quartz components which we partially manufacturer internally.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Aixtron SE (in-house showerheads and quartz parts) (XETRA:AIXA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Proprietary showerheads (Close Coupled Showerhead) and chamber parts for its own MOCVD reactors
- Ferrotec Holdings (Ferrotec Quartz) (TSE:6890; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fused quartz and ceramic chamber parts for semiconductor equipment (hypothesis; MOCVD share unknown)
- Heraeus Covantics / Heraeus Quarzglas (no ticker) [research]
  > Fused quartz tubes and components
- Hubei Feilihua Quartz Glass (SZSE:300395; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fused quartz materials and parts (hypothesis)
- Jiangsu Pacific Quartz (SSE:603688; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Quartz sand and fused quartz products (hypothesis re MOCVD parts)
- Momentive Technologies (Quartz) (no ticker) [research]
  > Fused quartz and coated parts for MOCVD (TaC capacity expanded 2014)
- Semicorex (no ticker) [research]
  > CVD-SiC showerheads and SiC-coated graphite MOCVD parts
- Shin-Etsu Chemical (Shin-Etsu Quartz) (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Synthetic and fused quartz (hypothesis)
- Tosoh Corp (Tosoh Quartz) (TSE:4042; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fused quartz glass products and ingots for semiconductor use (hypothesis)
- Tuguan Semiconductor (no ticker) [research]
  > Multi-hole quartz gas injectors and showerheads, quartz baffles and liners for CVD reactors
- WONIK QnC (KOSDAQ:074600; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Quartz and ceramic parts for semiconductor equipment (hypothesis)
- Xiamen Innovacera (no ticker) [research]
  > Ceramic reactor parts (map record)

## Pyrolytic boron nitride crucibles and effusion cells for MBE

Pyrolytic boron nitride is a white, ceramic-like material made by depositing boron nitride from a hot gas onto a graphite mould, then peeling it off as a dense, layered, very pure shell. It is chemically inert, survives 1,500 C or more in vacuum, and does not contaminate what it holds. In molecular beam epitaxy (MBE), which grows laser and detector crystal layers one atomic layer at a time, a small pBN crucible holds gallium, indium, aluminium or arsenic and is heated in an effusion cell so a steady beam of atoms lands on the wafer. The same pBN also holds melts in crystal growth for GaAs and InP substrates. It is made by CVD reactors running boron trichloride or boron halide with ammonia, followed by machining. The market is small and fragmented: Japanese, German and US specialty-ceramics firms, Chinese suppliers, and in-house units of substrate makers. It is hard because the deposition is slow, yields on seamless unibody shapes are low and purity must be very high, so qualification with a growth tool or substrate maker takes a long time.

- AXT INC (AXTI) 6 hits, also in our research, 10-K filed 2026-03-17 [makes it]
  Checked: pyrolytic boron nitride crucibles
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
- Riber (Euronext Growth Paris:RIB; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MBE systems and effusion cells (in-house; crucible supply source unknown)
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Believed to make pBN crucibles and parts (own knowledge)
- Veeco Instruments (MBE effusion cells; Chorus unibody crucible lineage) (VECO) [research]
  > MBE effusion sources and cells, which use pBN crucibles

## In-situ reflectance, curvature and temperature metrology for MOCVD

MOCVD reactors grow the ultra-thin crystal layers (epitaxy) that become lasers, photodiodes and VCSELs in optical transceivers. The wafer sits inside a hot, sealed reactor, so the grower cannot look at it directly. In-situ metrology is a set of optical instruments mounted on viewing ports on the reactor lid that watch the wafer while it grows. They measure (a) reflectance, which shows layer thickness and growth rate as light interference fringes; (b) wafer curvature, measured by laser spots bounced off the wafer, which shows strain and bowing; and (c) true wafer-surface temperature, by pyrometry, which matters because the susceptor temperature differs from the wafer's. Together they let engineers adjust a run in real time, catch drift, and qualify new epi recipes in far fewer test runs. They are made from lasers, LEDs, photodetectors, spectrometers, precision optics and control software, calibrated against reference wafers. The market is tiny and specialised. LayTec (Berlin, private) is the best-known independent vendor, with OEM integration into Aixtron reactors and use on Veeco reactors. k-Space Associates (US, private) is the other well-known supplier. Reactor makers also develop some sensors in-house. It is hard mainly because of know-how: calibrating thin-film optics on rotating wafers in hot, reactive gas, and the long process-qualification history with reactor makers. The part is small in dollars and is not a volume bottleneck.

- Aixtron SE (in-house pyrometry and reflectance option, with LayTec OEM) (Xetra:AIXA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Integrates LayTec tools as an option on its reactors and may build its own temperature sensing. Not verified as an independent maker.
- LayTec AG (no ticker) [research]
  > EpiTT, EpiCurve and Pyro families: in-situ reflectance, curvature and emissivity-corrected pyrometry for MOCVD and MBE. It also offers a VCSEL-specific EpiTT.
- k-Space Associates (no ticker) [research]
  > kSA MOS (curvature and stress), kSA BandiT (band-edge temperature), kSA ICE and related in-situ and real-time sensors for MBE and MOCVD. The make claim comes from the map record and my knowledge; it was not verified.

## Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust

When an MOCVD reactor grows the thin crystal layers for laser and photodetector chips, it feeds in arsine and phosphine, gases that are acutely toxic and flammable, and only part of them is used up. The reactor chamber must also be held at low pressure. A vacuum pump (usually a dry pump with no oil in the gas path, since oil would be attacked and contaminated) pulls the gas through the chamber. After the pump, an abatement unit destroys what is left. Typical methods are dry-bed adsorption (a canister of chemical media that locks arsenic and phosphorus in solid form), burn-and-wash units, and wet scrubbers, sometimes in series with a final fab scrubber. Arsenic and phosphorus also leave powder, so lines are heated and purged and the equipment is built from corrosion-resistant metals and coatings. A reactor cannot be permitted or run in a fab without it. The market is led by the big semiconductor vacuum and abatement makers: Edwards and Leybold (Atlas Copco), Ebara, Busch with Pfeiffer, ULVAC, Kashiyama, and Korean specialists such as GST and CS Clean Solutions. It is hard because a single failure risks a toxic release and a scrapped batch, and every model is qualified with the tool maker and the site safety authorities. Evidence in this pass is thin. SEC search found no filer that states it makes this product. Most maker facts are from my own knowledge or from search snippets I could not open, and are marked hypothesis. The one web search used returned only market-research listings.

- INTEVAC INC (reporting: terminated 2025-04-14 (15-12G 0001140361-25-013634); equity: delisted 2025-03-31 (25-NSE 0001354457-25-000257); former ticker IVAC) 12 hits, 10-K/A filed 2025-03-19 [only mentions it]
  > Dickinson held various management and engineering roles at the Edwards Group, a leading developer and manufacturer of sophisticated vacuum products, abatement solutions and related value-added services.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525057827/d896482d10ka.htm
- Busch Group (incl. Pfeiffer Vacuum Technology) (no ticker) [research]
  > Dry pumps, turbo pumps; Busch named among top abatement players by a market report; Pfeiffer was delisted after Busch's takeover (my knowledge, unverified)
- CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) (parent Nasdaq Stockholm:ATCO-A) [research]
  > Semiconductor exhaust abatement and scrubbers; named by the engine's earlier pass as part of Atlas Copco
- DAS Environmental Expert (no ticker) [research]
  > Point-of-use gas scrubbers for semiconductor fabs
- Ebara Corporation (Tokyo Stock Exchange:6361; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry vacuum pumps and point-of-use abatement (burn-wet, dry) sold as a matched pair
- Edwards Vacuum (parent Nasdaq Stockholm:ATCO-A) [research]
  > Dry pumps, boosters and point-of-use abatement for semiconductor and compound-semiconductor tools
- GST (Global Standard Technology) (KOSDAQ:083450; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Point-of-use abatement systems (scrubbers) and temperature controllers
- Japan Pionics (Taiyo Nippon Sanso) (parent Tokyo:4091) [research]
  > Dry-bed hazardous-gas purifiers and abatement for arsine/phosphine (my knowledge, unverified)
- Kanken Techno (no ticker) [research]
  > Dry-bed and other hazardous-gas abatement units for semiconductor and compound-semiconductor fabs; ownership and listing status not checked
- Kashiyama Industries (no ticker) [research]
  > Dry vacuum pumps for semiconductor, strong in Japan
- Leybold (parent Nasdaq Stockholm:ATCO-A) [research]
  > Dry and oil-sealed pumps for process and coating tools; less of a leader in hydride abatement (hypothesis)
- ULVAC, Inc. (Tokyo Stock Exchange:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry pumps, cryo pumps, vacuum systems

Buyers (they say they purchase it): TXNM ENERGY INC (TXNM); OGE ENERGY CORP. (OGE); Viking Therapeutics, Inc. (VKTX); Waste Connections, Inc. (WCN); Crexendo, Inc. (CXDO); Ventyx Biosciences, Inc. (reporting: terminated 2026-03-16 (15-12G 0001193125-26-107754); equity: delisted 2026-03-04 (25-NSE 0001354457-26-000227); former ticker VTYX); CarParts.com, Inc. (PRTS); Instil Bio, Inc. (TIL)

## Alkyl feedstocks (methyl/ethyl halides, trialkylaluminium) and high-purity distillation/purification

This is the first link in making the chemicals that grow laser and photodetector crystals for optical transceivers. Those crystals (indium phosphide, gallium arsenide) are grown from vapours of metal-organic compounds such as trimethylindium and trimethylgallium, which are metal atoms bonded to small carbon groups (methyl, ethyl). The carbon groups come from cheap bulk organics (methyl or ethyl chloride, bromide, iodide) or from trimethylaluminium (TMA) and triethylaluminium (TEA), aluminium alkyls made at industrial scale as polymer catalysts. A precursor maker reacts the alkyl source with a metal or metal halide, then purifies the product repeatedly by distillation, sublimation and adsorption until oxygen, water, silicon, zinc and carbon are at parts-per-billion levels. The bulk alkyls are commodities, but TMA ignites in air, so handling and packaging keep the field small. The real difficulty is the proprietary ppb-grade purification, which must be re-qualified at each epitaxy customer. Bulk aluminium alkyls are dominated by Nouryon, Lanxess, Albemarle and Tosoh Finechem; a handful of precursor houses do the electronics-grade finishing. Public primary sources on this sub-layer are very thin, so the maker list is mostly my own knowledge (hypothesis).

- Albemarle (ALB, ALB-PA (preferred)) [research]
  > Aluminum alkyls (PCS organometallic co-catalysts incl. aluminum, magnesium, zinc alkyls, also used in electronics)
- Anhui Botai Electronic Materials (no ticker) [research]
  > Semiconductor-grade TMA, TMGa and other MO sources (named in a market report snippet; listing status not checked)
- Jiangsu Nata Opto-electronic Material (SZSE ChiNext:300346; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Electronic-grade TMA, TMGa, TMIn and other MO sources (reportedly integrated from alkyl), TMIn about 5 t/yr
- Lanxess (Chemtura legacy aluminium alkyls) (LNXSY (type unknown), LNXSF (type unknown), XETRA:LXS; not registered for SEC periodic reports (F-6EF 0001193805-25-000850 2025-06-10); no verified US equity line) [research]
  > Aluminium alkyls including TMA, 6N grades per market reports
- Merck KGaA (EMD Electronics / SAFC) (XETRA:MRK; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity MO precursors, in-house alkyl purification (unverified)
- Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) (MITUF (type unknown), TSE:4183; not registered for SEC periodic reports (F-6 POS 0001104659-26-002351 2026-01-09); no verified US equity line) [research]
  > Aluminium alkyls via Nippon Aluminum Alkyls JV with Albemarle (stake sold by Albemarle in 2025)
- Nouryon (no ticker) [research]
  > Trimethylaluminium and other aluminium alkyls (HPMO business) plus TMIn SSG
- Tosoh Finechem (parent TSE:4042) [research]
  > Aluminium alkyls (TMA/TEA) and semiconductor-grade organometallics (my knowledge, unverified)

## Electropolished stainless bubblers, cylinders, VCR valves; point-of-use gas purifiers

Chemicals such as trimethylindium or arsine used to grow laser and photodetector crystals ship and feed to the reactor in sealed stainless-steel vessels (cylinders and bubblers, where carrier gas picks up vapour from a liquid or solid). The inside metal is polished so nothing sticks or flakes off, and metal-gasket connections keep air and moisture out. Point-of-use purifiers sit just before the reactor and strip the last traces of water and oxygen with reactive beds. Without this hardware the chemical is contaminated in transit, ruining crystal layers and chip yield. Makers machine and weld stainless parts, electropolish and clean them, leak-test them, and for purifiers formulate and pack the absorbent media. Swagelok, Parker and Fujikin dominate valves and fittings, and Entegris dominates specialty cylinders and purifiers. It is hard because the standard is parts-per-billion contamination and customers requalify any change. The hardware is a small-dollar item shared with the much larger silicon chip industry, so it is not optical-specific.

- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11 [makes it]
  Checked: point-of-use and facility gas purifiers (GateKeeper)
  > Our GateKeeper® gas purifiers and large, facility-wide gas purification systems provide continuous purified gas supply to customer fabs from the point of creation on the gas pads to the point-of-use at the wafer by chemically reacting and absorbing contaminants, effectively removing gaseous contaminants down to part-per-trillion levels.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Donaldson Company (DCI) [research]
  > Industrial gas purification filtration, drying and purification products (general, not clearly semiconductor-grade).
- Fujikin Incorporated (TSE:6405; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ultra-high-purity valves, fittings and gas delivery components.
- Nippon Sanso Holdings (Japan Pionics) (TSE:4091; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Point-of-use gas purifiers (Japan Pionics) and cylinders.
- Pall Corporation (Danaher) (no ticker) [research]
  > Gas filtration and purification for semiconductor.
- Parker Hannifin (PH) [research]
  > Ultra-high-purity valves and fittings (Parker Veriflo, Autoclave); named by Ultra Clean as a gas delivery component competitor.
- SAES Getters (SAES Pure Gas) (Borsa Italiana:SG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Point-of-use gas purifiers (own knowledge, unverified).
- Swagelok Company (no ticker) [research]
  > VCR metal-gasket face-seal fittings and UHP valves; the original VCR brand.
- Ultra Clean Holdings (UCTT) [research]
  > Gas delivery systems and gas delivery component solutions; integrator of valves into panels.

## ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification

Before a bottle of MOCVD precursor (for example trimethylgallium or trimethylindium) or a purified gas can be sold to a laser or photodiode maker, the supplier must prove it is almost perfectly pure, to parts per billion or better. This is done with lab instruments: ICP-MS burns a digested sample in a plasma and counts metal atoms by mass; gas chromatographs separate and measure organic and gaseous contaminants; and dedicated trace moisture and oxygen analyzers (laser absorption, cavity ring-down, electrochemical or capacitive sensors) detect water and oxygen, which poison compound semiconductor crystals. Every lot is tested and a certificate of analysis is issued. The instruments are made by a small number of established, multi-vendor instrument companies and are built on mature technology; the hard parts are the ultra-clean sample handling, calibration standards and operator know-how, not instrument supply. This is a mature, not scarce, part of the chain.

- AGILENT TECHNOLOGIES, INC. (A) 5 hits, also in our research, 10-K filed 2024-12-20 [makes it]
  Checked: ICP-MS instruments
  > Key product categories include: liquid chromatography ("LC") systems and components; liquid chromatography mass spectrometry ("LCMS") systems; gas chromatography ("GC") systems and components; gas chromatography mass spectrometry ("GCMS") systems; inductively coupled plasma mass spectrometry ("ICP-MS") instruments; atomic absorption ("AA") instruments; microwave plasma-atomic emission spectrometry ("MP-AES") instruments; inductively coupled plasma optical emission spectrometry ("ICP-OES") instruments; raman spectroscopy; laboratory software for sample tracking; information management and analy...
  https://www.sec.gov/Archives/edgar/data/1090872/000109087224000049/a-20241031.htm
- DENISON MINES CORP. (DNN) 5 hits, 40-F filed 2026-03-30 [buys it]
  > Geochemical results from composite core samples are reported as parts per million (“ppm”) obtained from a partial HNO 3 :HCl digest with an ICP-MS finish.
  https://www.sec.gov/Archives/edgar/data/1063259/000110465926036912/dnn-20251231xex99d2.htm
- [note kept private]
  > ...allocated $ 87.6 $ 22.0 $ 109.6 12 Table of Contents The table below summarizes information on the Recipe Chemicals + Instruments GmbH (“Recipe”) acquisition: Recipe Acquisition date April 14, 2025 Activity of acquired business Provider of vendor-agnostic therapeutic drug monitoring (“TDM”) and other clinical in vitro diagnostic kits for Liquid chromatography-mass spectrometry systems utilizing triple-quadrupole time-of flight mass spectrometry (“LC-MS/MS”), High Performance Liquid Chromatography (“HPLC”), and Inductively Coupled Plasma Mass Spectrometry (“ICP-MS”) assays.........................
  https://www.sec.gov/Archives/edgar/data/1109354/000119312526211889/brkr-20260331.htm
- Clene Inc. (CLNN) 4 hits, 10-K filed 2026-03-17 [buys it]
  > To investigate blood-brain barrier penetrance of CNM-Au8, inductively coupled mass spectrometry (ICP-MS) was used for ultrasensitive gold quantitation.
  https://www.sec.gov/Archives/edgar/data/1822791/000143774926008502/clnn20251231_10k.htm
- Hudbay Minerals Inc. (HBM) 3 hits, 40-F filed 2026-03-27 [buys it]
  > Copper, zinc and silver were digested in aqua regia and analyzed by inductively coupled plasma optical emission spectrometry (ICP-OES) and more recently in 2016 by inductively coupled plasma mass spectrometry (ICP-MS).
  https://www.sec.gov/Archives/edgar/data/1322422/000106299326001648/exhibit99-1.htm
- Atlas Lithium Corp (ATLX) 2 hits, 10-K/A filed 2026-08-14 [buys it]
  > The SGS Geosol analytical method used by Atlas is a 31-element analytical package using sodium peroxide fusion followed by both Inductively Coupled Plasma Atomic Emission Spectrometry (ICP-AES) and ICP-MS finish (SGS code ICP90A).
  https://www.sec.gov/Archives/edgar/data/1540684/000149315226038339/ex96-1.htm
- Austin Gold Corp. (AUST) 2 hits, 20-F filed 2026-03-26 [buys it]
  > in Ancaster, Ontario, Canada for Ultra trace HR-ICP-MS analysis.
  https://www.sec.gov/Archives/edgar/data/1817740/000110465926035225/aust-20251231x20f.htm
- ENERGY FUELS INC (UUUU) 2 hits, 10-K filed 2026-02-26 [buys it]
  > In addition, the monazite was re-estimated using data from ICP-MS analysis rather than XRF data, as was used for the 2022 Mineral Resource estimate.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000009/efr-20251231.htm
- FURY GOLD MINES LTD (FURY) 2 hits, 20-F filed 2025-04-01 [buys it]
  > All samples are assayed using 50 g nominal weight fire assay with atomic absorption finish (Au-AA24) and multi-element four acid digest ICP-AES/ICP-MS method (ME-MS61).
  https://www.sec.gov/Archives/edgar/data/1514597/000143774925010348/fury20241231c_20f.htm
- Foremost Lithium Resource & Technology Ltd. (FMST, FMSTW (type unknown)) 2 hits, 20-F filed 2026-06-30 [buys it]
  > Analytical work is conducted using industry-standard methods, including ICP-MS and ICP-OES following both total and partial digestion techniques.
  https://www.sec.gov/Archives/edgar/data/1935418/000117184326004369/fmst20260331_20f.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF (type unknown)) 2 hits, 20-F filed 2025-04-25 [buys it]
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
- Horiba Ltd (TSE:6856; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Horiba, Ltd./ADR (CIK 2088827); not verified as this company)) [research]
  > Gas and ICP-OES analyzers (Jobin Yvon); relevance to ppb gas certification not confirmed
- Nu Instruments (AMETEK/Spectro) (no ticker) [research]
  > Sector-field/MC-ICP-MS
- Process Insights / Michell (Process Sensing Technologies) (no ticker) [research]
  > Michell Pura hygrometer and QMA401 trace moisture analyzer
- Shimadzu Corporation (TSE:7701; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) [research]
  > ICP-MS, GC, GC-MS
- Thermo Fisher Scientific (TMO) [research]
  > ICP-MS (iCAP RQ/TQ, Element sector-field), GC-MS; also promotes UHP gas analysis for semiconductors
- Tiger Optics (no ticker) [research]
  > HALO cavity ring-down trace moisture analyzers (sub-100 ppt)

Buyers (they say they purchase it): AMARC RESOURCES LTD (AXREF); IAMGOLD CORP (IAG); Osisko Development Corp. (OGG, OGGWZ (type unknown), OSDVF (type unknown)); Integra Resources Corp. (ITRG); ioneer Ltd (IONR, GSCCF (type unknown)); Aris Mining Corp (ARIS); BUENAVENTURA MINING CO INC (BVN); Chilwa Minerals Ltd (CHWM)

## High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD

Pyrolytic boron nitride crucibles hold molten indium phosphide or gallium arsenide during crystal growth. They are made by depositing boron nitride gas onto a shaped graphite form called a mandrel inside a very hot furnace. The mandrel defines the crucible shape and is separated from the finished shell. Graphite heaters and insulation in the same furnace supply the heat. The graphite is made by pressing fine carbon powder evenly from all sides (isostatic pressing), baking and graphitising it near 3,000 C, then purifying it with hot halogen gas so metal impurities do not contaminate the crystal. A few Japanese, German, French, US and Chinese firms dominate. The difficulty is the long, energy-heavy production cycle and the purification, not the shaping. Evidence is thin: SEC full-text search returned no hits and only one web search was allowed, so most claims are hypothesis.

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [only mentions it]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [only mentions it]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [only mentions it]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Bay Carbon / Americarb / Calcarb (no ticker) [research]
  > Hot zones and felt
- Dongfang Tanso (Dongfang Carbon) (BSE:832175; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite
- Entegris (POCO Graphite) (ENTG) [research]
  > Ultra-fine isotropic graphite and coated parts
- Fangda Carbon New Material (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite (secondary line behind electrode and anode materials)
- Ibiden Co., Ltd. (TSE:4062; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) [research]
  > Isotropic graphite (from its ceramics/carbon business)
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite and furnace hot-zone parts
- SGL Carbon SE (XETRA:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, purified grades and coated parts
- Schunk Carbon Technology (no ticker) [research]
  > Graphite parts, furnace components
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine-grain isotropic graphite
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isotropic graphite (IG series), purified grades, SiC/TaC-coated parts

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## 6N-7N red/yellow phosphorus

[note kept private]

- Caijian Technology (no ticker) [research]
  > 7N red phosphorus, reportedly 30 t mass production
- Hubei Xingfa Chemicals (SSE:600141; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Yellow phosphorus; reportedly developing 6N/7N red phosphorus
- Nippon Chemical Industrial Co., Ltd. (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity red phosphorus (reported global leader, 6N-7N)
- RASA Industries (TSE:4022; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity red phosphorus (reported second Japanese source)
- Sichuan Western Minmetals (and other Chinese refiners) (no ticker) [research]
  > Lists 6N red phosphorus on trade site
- Weidun / Guangdong Xiandao (as named in article) (no ticker) [research]
  > 6N/7N red phosphorus lines (reported breakthroughs)

## pBN crucibles and B2O3 encapsulant

Indium phosphide and gallium arsenide crystals, the wafers under laser and photodiode chips in optical transceivers, are grown from a molten mix at very high temperature, and phosphorus and arsenic want to boil away. Two consumables make this possible. A pyrolytic boron nitride crucible is a thin, pure, white ceramic cup made by depositing boron nitride from gas (a boron halide plus ammonia) onto a graphite form at high temperature and low pressure, then peeling the shell off. It holds the melt without contaminating it and does not stick to the crystal. B2O3 (boron oxide) is a clear glass that melts on top of the melt and acts as a lid that keeps the volatile phosphorus or arsenic in, and it is later removed. Crucibles wear out and are replaced after a limited number of runs, so every substrate maker is a repeat buyer. Public evidence shows AXT makes both in-house through Chinese consolidated subsidiaries and sells pBN crucibles in the open market. Other makers (Japanese chemical groups, US and Chinese ceramics firms) are named from patents and listings but I could not verify them. It is hard because deposition runs slowly in specialised furnaces, the walls must be dense and not peel, and purity and shape control come from know-how rather than from capital.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: pyrolytic boron nitride (pBN) crucibles
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- CG Material (no ticker) [research]
  > Listed as pBN source in map record; unverified.
- Momentive Technologies (pBN under the former GE Advanced Ceramics line) (no ticker) [research]
  > Hypothesis only: historically supplied pBN ware; current status unverified.
- SA Materials (vendor) (no ticker) [research]
  > Offers pBN crucibles incl. VGF crucibles for GaAs and InP growth for research use; maker versus reseller not established.
- Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products) (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Hypothesis only: map record lists it as a pBN source; not verified here.
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > Lists pBN crucibles including MBE crucibles for GaAs production on a directory page.

## Cold isostatic presses and graphitization (Acheson/LWG) furnaces for isostatic graphite

Isostatic graphite is the ultra-fine, uniform carbon block that is machined into wafer carriers for the reactors that grow laser and detector chips for optical links. Two machines do the heavy lifting in making it. A cold isostatic press (CIP) is a giant steel pressure vessel that squeezes a rubber-sealed mould of fine carbon powder and pitch from every direction with liquid at roughly 100-200 MPa, so the block has the same properties in all directions. After baking, the block is heated to about 2,800-3,000 C in a graphitization furnace (Acheson type, where the current heats a packed bed of coke, or LWG type, which heats the stack lengthwise directly), turning amorphous carbon into graphite. Few vendors sell these machines; the large graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Chinese entrants) mostly design their own furnaces and buy or specify presses from a handful of high-pressure vessel builders. It is hard because the vessels are large, certified pressure equipment with long fabrication times, and the furnaces need huge power and months-long firing cycles. In this pass only one web search was allowed and it found nothing on equipment vendors, so the vendor list below is from general knowledge and is unverified.

- SCI Engineered Materials, Inc. (SCIA) 14 hits, 10-Q filed 2026-07-30 [buys it]
  > New initiatives are being pursued that utilize our vacuum hot presses, cold isostatic press, and kilns for increased production and development projects, including specialty diffusion bonding processes.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926088472/scia-20260630x10q.htm
- Kobe Steel (Kobelco) (TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Cold and hot isostatic presses (CIP/HIP) for ceramics, graphite and powder metals
- Nikkiso Co. (TSE:6376; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic press systems (CIP/HIP) via its industrial division
- Quintus Technologies (no ticker) [research]
  > Large cold and hot isostatic presses (Sweden; absorbed Avure)

## Precision CNC machining of graphite susceptor geometry

Turns blocks into drawing-specific heaters and shields.

No suppliers found.


Buyers (they say they purchase it): PMGC Holdings Inc. (ELAB)

## Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium

Indium arrives from zinc smelters at roughly 99.99% purity (4N). Optical chips (indium phosphide lasers and detectors) need 99.9999% to 99.99999% (6N-7N), because traces of other metals ruin the crystal. Three machines get it there. An electrorefining cell dissolves crude indium in an electrolyte bath and re-plates it as cleaner metal. A vacuum distillation furnace heats the metal under vacuum so volatile impurities such as cadmium, zinc and lead boil off. A zone refiner drags a narrow molten band slowly along an indium bar many times, which sweeps impurities to one end that is then cut off. These are furnaces, quartz or graphite boats, heaters, vacuum pumps and motion drives, not exotic machines. Refiners mostly build or customise them in-house, so no company or product owns this niche. The hard part is process know-how: clean-room handling, high-purity crucible materials and analysis of 6N-7N material. It is not the binding constraint, since feed supply of 4N indium from zinc by-product is the bottleneck. The SEC full-text search found no filer that sells indium zone refiners, and one web search found no verified dedicated vendor.

- GRAHAM CORP (GHM) 8 hits, 10-K filed 2025-06-09 [only mentions it]
  > Navy programs related to the Columbia Class submarine and Ford Class carrier programs, a $9,100 vacuum distillation system for a refinery in India, and $22,000 related to a strategic investment by one of our larger Defense customers, and the follow-on orders.
  https://www.sec.gov/Archives/edgar/data/716314/000095017025083450/ghm-20250331.htm
- IPERIONX Ltd (IPX) 4 hits, 20-F filed 2026-09-29 [only mentions it]
  > The incumbent titanium supply chain is based on the Kroll process and generally requires chlorination, batch reduction, vacuum distillation, multiple melting and remelting steps, extensive hot working and machining.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm
- Bhabha Atomic Research Centre (BARC), India (no ticker) [research]
  > Developed zone refining technology and offers it as a technology (state research body). Not shown for indium specifically.
- Chinese made-in-china.com vacuum furnace vendors (for example Runjing Lab) (no ticker) [research]
  > Lab-scale vacuum induction and indium-alloy melting systems listed on a marketplace. Names and ownership unverified.
- Indium Corporation (no ticker) [research]
  > 6N-class indium refiner that is likely to build its own refining lines. Not an equipment seller.

Buyers (they say they purchase it): ADURO CLEAN TECHNOLOGIES INC. (ADUR); Delixy Holdings Ltd (DLXY)

## High-purity quartz, graphite and pBN crucibles and boats for ultra-pure indium handling

When indium metal is purified to 99.9999% (6N) or better, it is melted, distilled or slowly re-frozen in zone refiners. Whatever holds the molten metal can leak in traces of iron, copper, silicon or carbon and spoil the purity, so the vessels (crucibles, 'boats' and tubes) must be made from extremely clean, non-wetting materials. The three used are fused high-purity quartz (glass-like silica, made by melting purified quartz sand in arc furnaces), isostatic graphite (fine-grained carbon pressed in all directions, baked and purified with halogen gases), and pyrolytic boron nitride (pBN, a ceramic grown atom-layer by atom-layer from boron and ammonia gases at very high temperature). The same vessels, in larger formats, are used to synthesise InP polycrystal and grow indium phosphide crystals, which become the lasers and detectors in optical transceivers. Quartz and graphite makers are large, mainly Japanese, European and Chinese companies that mostly serve silicon wafers and solar; pBN is a small niche with few producers (AXT's Chinese subsidiary, Xiamen Innovacera, and others), with some vessels bought as standard items rather than made to order. Indium-purification-specific demand is tiny and not separately tracked. It is hard mainly because of purity and the shared tight supply of the materials underneath. Not independently sized in this pass.

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [only mentions it]
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25 [supplies inputs or tools]
  Checked: high-purity quartz raw material (via Ausquartz), upstream of quartz ware
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm
- AXT Inc (consolidated Chinese raw-material subsidiaries) (AXTI) [research]
  > pBN crucibles and B2O3, sold for crystal growth, MOCVD/MBE; sold to third parties as well as used in-house
- Heraeus (Heraeus Conamic) (no ticker) [research]
  > High-purity fused-quartz ware (from existing map record)
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > pBN products (per existing map record, unverified here); also quartz and silicon materials
- Tokai Carbon (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite (existing map record)
- Toyo Tanso (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite for boats and crucibles (from existing map record)
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > PBN VGF, LEC and MBE crucibles (supplier listing); fit for indium melts is a plausible inference

Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification

Red phosphorus and arsenic used for indium phosphide and gallium arsenide lasers must be 99.9999 to 99.99999 percent pure. They are refined by heating the raw element in sealed, evacuated quartz tubes so it turns to vapour and re-condenses (sublimation), by fractional distillation under vacuum, or by slowly sweeping a molten zone along a bar so impurities collect at one end (zone refining). The containers must be quartz or pyrolytic boron nitride (pBN, a ceramic grown by chemical vapour deposition) because metals and ordinary glass would contaminate the product. The furnaces are mostly custom-built in-house or by small furnace shops, and no dominant public equipment vendor was found. The scarce parts are high-purity quartz tubing and pBN crucibles; AXT's SEC filings call quartz tubing a limited-supplier input. It is hard because each pass is slow and low-yield, and quartz can itself shed silicon into the arsenic. Public evidence on who sells this equipment is thin.

- Heraeus (no ticker) [research]
  > Fused quartz tubes and ware, plausible supplier; unconfirmed here.
- Momentive Technologies (no ticker) [research]
  > Fused quartz and pBN ware, plausible; unconfirmed.

Buyers (they say they purchase it): One World Products, Inc. (reporting: current (10-Q 2026-01-02, 0001493152-26-000184); annual report overdue (no 10-K for the fiscal year ended 2025-12-31 on file; due by 2026-04-15); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001641172-25-019696 (2025-07-15; item 2.01), RW 0001493152-23-026043 (2023-07-31; a registration statement withdrawn), 8-A12G 0001493152-20-003273 (2020-03-03; a class registered under section 12(g)); formerly OWPC (type unknown))

## High-purity isostatic graphite heaters, insulation and mandrels for 1,800-2,000 C CVD

This is the graphite inside a high-temperature vacuum furnace that deposits pyrolytic boron nitride (pBN), the ceramic used for crucibles that grow indium phosphide and gallium arsenide laser wafers. Graphite is used because it stays strong and conducts electricity at 1,800-2,000 C, so a graphite heater glows like a giant toaster element, graphite or carbon-felt insulation keeps the heat in, and shaped graphite mandrels are the forms on which boron nitride is grown and then peeled off. It is made by grinding coke to fine powder, mixing it with pitch, pressing it evenly from all sides in a cold isostatic press, baking and graphitizing it at about 2,800 C for weeks, then purifying it with hot halogen gas and machining it. The few firms that do this well are Japanese, European and US specialists (Toyo Tanso, Tokai Carbon, Ibiden, SGL, Mersen, Entegris/POCO), plus a growing set of Chinese producers. It is hard because fine grain and low ash are needed so the part does not contaminate the pBN, and pressing, graphitizing and purifying are slow, capital-heavy steps. This pass found no shortage evidence specific to this use, and only one web search was available, so most claims are hypothesis.

- Bay Carbon / Americarb / Calcarb (no ticker) [research]
  > Graphite hot zones and felt insulation (from engine records)
- Chengdu Carbon (no ticker) [research]
  > Isostatic graphite capacity reported expanding; listing not verified
- Dongfang Tanso (Dongfang Carbon) (Beijing Stock Exchange:832175; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic and specialty graphite products
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > Ultra-fine-grain isostatic graphite and coated parts (POCO)
- Fangda Carbon New Material Co. (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Graphite electrodes and specialty graphite; isostatic development
- Ibiden Co., Ltd. (TSE:4062; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) [research]
  > Isostatic graphite and processed graphite parts
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, hot zones and felt insulation; Columbia, Tennessee plant
- SGL Carbon SE (XETRA:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite and furnace insulation components
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic fine-grain graphite and SiC-coated graphite
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite and purified, coated graphite parts for semiconductor and furnace hot zones

## Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers

A pBN crucible is a thin, very pure ceramic cup that holds molten indium phosphide or gallium arsenide while the crystal grows; those crystals become the laser and photodiode chips in optical transceivers. The cup is made by feeding boron and ammonia gases into a very hot vacuum furnace, where boron nitride settles on a graphite form and is later peeled off. The furnace is a custom machine: a sealed water-cooled steel chamber, graphite heaters and insulation, vacuum pumps, gas controls and a scrubber for corrosive exhaust. The number of furnaces a pBN maker owns sets how many crucibles it can make. Crucible makers such as Shin-Etsu MicroSi and AXT's Chinese subsidiary probably build or adapt furnaces in-house (hypothesis). Merchant vacuum-furnace and CVD/CVI builders are few and mostly private or divisions of larger groups. No primary source names a builder of pBN furnaces, so this node is unresolved.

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
- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum and crystal-growth furnaces (VGF, InP synthesis); pBN CVD furnaces unverified
- SECO/WARWICK S.A. (GPW Warsaw:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum furnaces; CVD not verified

## Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal

Refiners bring indium to about 99.99 to 99.999 percent pure (4N-5N) with chemical and electrical steps. Optical chips need 99.9999 to 99.99999 percent (6N-7N), because a few parts per million of impurity spoil the electrical behaviour of indium phosphide crystals. Three machine types close the gap. Vacuum distillation heats the metal in a high vacuum so that more volatile impurities (zinc, cadmium, lead) boil off first. Zone refiners drag a narrow molten band slowly along a long ingot in a quartz or graphite boat, which sweeps impurities to one end that is then cut off. Electro-refining dissolves the metal and plates it out again in a clean cell. There is no standard off-the-shelf indium purifier. Indium refiners such as Dowa, Indium Corporation and the Chinese and Korean smelters mostly design and run these units themselves in custom quartz and graphite hardware, so the know-how is the process recipe more than the box. The boxes are built case by case by vacuum-furnace and crystal-growth equipment houses. It is hard because the tool must not add impurities of its own: quartz softens under vacuum, silicon leaches into the product (a Dowa patent says this stopped sustained 6N output), and runs take days. No dedicated merchant maker was identified within the search budget.

- Indium Corporation (no ticker) [research]
  > Own high-purity indium 6N, 6N5 and 7N; process equipment in-house, not sold
- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Crystal-growing and high-temperature vacuum furnaces; zone-melting units for silicon; indium use not confirmed
- Runjing Lab (Made-in-China supplier) (no ticker) [research]
  > Indium alloy vacuum melting system with cold crucible, described as melting and distillation
- ULVAC, Inc. (TSE:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > General vacuum furnaces and vacuum melting/distillation systems; not confirmed for indium purification

## High-pressure vessels, forgings and refractory or quartz liners for synthesis

Indium phosphide (InP) charge is made by heating indium with phosphorus vapour. Phosphorus vapour builds up pressure of tens of bar at reaction temperature, so the reaction runs inside a pressure vessel, the part of the furnace that holds the pressure and the heat. The shell is a forged or welded steel body built to a pressure-equipment code such as ASME or the European PED. Inside it sit liners of quartz or other heat-resistant ceramic and crucibles (often pyrolytic boron nitride) that touch the melt without contaminating it. Shells are made by general heavy-forging and pressure-vessel fabricators. The furnace maker (PVA TePla of Germany is the only one on the map) designs the vessel, and the contamination-critical internals come from specialist ceramics and quartz firms. The shell is not rare as a category, because many firms make pressure vessels. The difficulty is the combination of certification, phosphorus compatibility and ultra-pure internals. Evidence for this part is thin: SEC searches returned almost no direct hits and only one web search was available, so most of this record is hypothesis.

- Heraeus Conamic / Covantics (no ticker) [research]
  > Fused quartz and silica liners/ampoules (hypothesis)
- PVA TePla AG (Xetra:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > InP crystal growth (Kronos VGF, up to 40 bar special version) and synthesis furnaces including their pressure chambers; integrator, not a forging maker

Buyers (they say they purchase it): ioneer Ltd (IONR, GSCCF (type unknown)); CSI Compressco LP (reporting: terminated 2024-04-11 (15-12G 0001193125-24-093244); equity: delisted 2024-04-01 (25-NSE 0001354457-24-000216))

## PBN crucibles and high-purity graphite hot-zone parts

Growing an indium phosphide or gallium arsenide crystal means melting the raw elements in a sealed furnace at very high temperature and pressure, then slowly cooling them into a single crystal. Anything that touches the melt can leak impurities into it, so the container and the furnace interior must be extremely clean and must not react with phosphorus, arsenic or gallium. Pyrolytic boron nitride (pBN) is a ceramic grown atom-layer by atom-layer from boron and ammonia gases on a graphite form at high temperature, then peeled off as a seamless cup; it is chemically inert, very pure and does not wet the melt. The heaters, insulation and supports around it are made of high-purity graphite: carbon powder pressed evenly in all directions (isostatic pressing), baked, graphitised near 2,800 C, then cleaned with hot halogen gas to remove metals, and finally machined. The graphite market is dominated by a handful of Japanese, European and Chinese makers (Toyo Tanso, Tokai Carbon, Ibiden, Mersen, SGL, Entegris/POCO, Fangda) because large presses and long graphitisation cycles take many months. pBN is a small niche with few producers (Momentive, Japanese chemical groups, and AXT's Chinese subsidiary), and the deposition furnaces and know-how are closely held, which makes it hard to enter quickly. Note: only AXT's SEC-filed statement was read as primary evidence in this pass; other maker and capacity facts are from general knowledge and flagged hypothesis.

- AXT INC (AXTI) 15 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: pBN crucibles, used in its own ingot growth and sold on the open market
  > We use these pBN crucibles in our own ingot growth processes and they are also sold in the open market to other companies.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Entegris (POCO Graphite) (ENTG) [research]
  > Isostatic graphite, machined/purified parts, SiC-coated graphite for semiconductor
- Fangda Carbon New Material (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite and specialty graphite (hypothesis)
- Hankook Carbon (KOSPI:017960; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Graphite and SiC-coated semiconductor parts, carbon felt (hypothesis)
- Ibiden Co., Ltd. (TSE:4062; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company)) [research]
  > Isostatic graphite and SiC-coated graphite
- Kennametal (Henze Boron Nitride Products) (KMT) [research]
  > Boron nitride (mainly hot-pressed hBN, possibly pBN); ownership of Henze unverified
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, graphite hot zones, carbon felt insulation, SiC-coated graphite
- Momentive Technologies (Boralloy PBN) (no ticker) [research]
  > Boralloy pBN crucibles and shapes; leading Western pBN maker
- SGL Carbon SE (XETRA:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, SiC-coated graphite, graphite felt
- Schunk Carbon Technology / Bay Carbon / Americarb / Calcarb / ZYP Coatings / Stanford Advanced Materials (no ticker) [research]
  > Graphite parts, felt insulation, pBN coatings/parts (private makers, recollection)
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > pBN (pyrolytic boron nitride) ware and crucibles (hypothesis from memory)
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > pBN crucibles used for its own and sold InP/GaAs growth (hypothesis)
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine/isostatic graphite and SiC-coated parts for semiconductor; also electrodes
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isotropic (isostatic) graphite, purified and SiC-coated parts, hot-zone and crucible parts; leading world producer

## Fine calcined coke filler and coal-tar/petroleum pitch binder

Isostatic graphite, the material behind the wafer-holding susceptors in machines that grow laser and photodiode chips, starts from two black carbon ingredients. The filler is coke, a solid carbon residue left when refinery heavy oil or coal tar is cooked; it is heated (calcined) at roughly 1,200-1,400 C to drive out gases, then milled to a fine flour. The binder is pitch, a tar residue that glues the flour together. The mix is pressed evenly from all sides, baked and heated to about 3,000 C to become graphite. The coke's crystal structure and purity set how uniform and clean the graphite is, and a poor feedstock cannot be fixed later. Premium grades come from a few refiners and tar processors, and the graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden) often make or tightly specify their own. It is a tiny slice of much larger coke and pitch markets (aluminum anodes, steel electrodes, battery anodes), so supply follows those markets. Primary evidence is thin: SEC filings confirm needle coke and pitch market structure but nothing about isotropic-grade fine coke.

- Koppers Holdings Inc. (KOP) 24 hits, also in our research, 10-Q filed 2026-11-06 [makes it]
  Checked: carbon pitch (coal tar pitch) for aluminum and steel carbon products
  > operated a coal tar pitch terminal near the site.
  https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 21 hits, also in our research, 10-Q filed 2026-10-23 [makes it]
  Checked: petroleum needle coke products
  > ...ercapacity of the global graphite electrode industry, which may further adversely affect graphite electrode prices; • the competitiveness of the graphite electrode industry; • our dependence on the cost and availability of manufacturing inputs, including raw materials, such as decant oil, petroleum needle coke, energy and freight, and disruptions in availability for such inputs; • our ability to execute the closure of the Monterrey, Mexico facility (the “Mexico Facility Closure”) as planned; • our ability to produce connecting pins at our facility located in Pamplona, Spain and our primary rel...
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm
- Alcoa Corp (AA) 6 hits, 10-K filed 2026-02-26 [buys it]
  > Certain raw materials, such as caustic soda and calcined petroleum coke, may be subject to significant price volatility which could impact our financial results.
  https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm
- Chemours Co (CC) 6 hits, 10-K filed 2026-02-24 [buys it]
  > 8 The Chemours Company Raw Materials The primary raw materials used in the manufacture of TiO 2 pigment are titanium-bearing ores, chlorine, calcined petroleum coke, and energy.
  https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm
- NOVONIX Ltd (NVX, NVNXF (type unknown)) 6 hits, 20-F filed 2026-02-26 [buys it]
  > For example, we may source specialty petroleum needle coke, a key precursor to the synthetic graphite anode material we produce, from Phillips 66 or a select few other suppliers.
  https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm
- E-Power Inc. (EPOW) 3 hits, 20-F filed 2026-05-15 [buys it]
  > The cost, availability, and quality of the principle raw materials, such as asphalt coke, petroleum coke, needle coke, and American petroleum coke, are essential to Sunrise Guizhou’s operations.
  https://www.sec.gov/Archives/edgar/data/1780731/000121390026056928/ea0288834-20f_epower.htm
- PETROBRAS - PETROLEO BRASILEIRO SA (PBR, PBR-A (type unknown)) 3 hits, 20-F filed 2026-04-09 [only mentions it]
  > Calcined petroleum coke Brazil 0.55 50.00% Universal Empreendimentos e Participações Ltda (50.00%) (1) Capacities obtained at Investor Toolkit in Braskem´s Investor Relations site.
  https://www.sec.gov/Archives/edgar/data/1119639/000129281426002168/pbrform20f_2025.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [only mentions it]
  > Graphite is sourced from two primary production routes, natural flake graphite, which is extracted and processed, and synthetic graphite, which is primarily produced through graphitizing needle coke, a by-product of the petroleum industry, at high temperatures.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- Baosteel Chemical / Shanxi and Shandong Chinese coke and pitch makers (no ticker) [research]
  > Coal tar pitch, pitch coke (many Chinese producers, tickers not verified)
- China Steel Chemical Corp (TWSE:1723; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Coal tar pitch and carbon materials (Taiwan)
- ENEOS Holdings (TSE:5020; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Petroleum needle/specialty coke
- Epsilon Carbon (Epsilon Advanced Materials) (no ticker) [research]
  > Calcined petroleum coke and carbon materials (India)
- Himadri Speciality Chemical (NSE:HSCL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Coal tar pitch and carbon black feedstock (India)
- JFE Chemical (JFE Holdings) (no ticker) [research]
  > Coal tar pitch and coke (Japan)
- Mitsubishi Chemical Group (TSE:4188; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Coal tar derivatives, needle coke and pitch (Japan)
- Nippon Steel Chemical & Material (Nippon Steel) (no ticker) [research]
  > Coal tar pitch and needle coke (Japan)
- POSCO Future M (KRX:003670; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Needle coke and pitch (Pohang)
- Phillips 66 (PSX) [research]
  > Petroleum needle coke and specialty cokes
- Rain Carbon Inc. (Rain Industries) (parent NSE:RAIN) [research]
  > Calcined petroleum coke, coal tar pitch (Rutgers), specialty pitches

Buyers (they say they purchase it): CENTURY ALUMINUM CO (CENX); WESTWATER RESOURCES, INC. (WWR)

## Halogen purification and graphitization furnaces

Graphite blocks used as MOCVD susceptors (the wafer carriers that grow the laser and LED chips inside optical transceivers) start as baked carbon that still holds metal ash. Two furnace steps finish them. Graphitization heats the carbon to roughly 2,500-3,000 C so its structure becomes ordered graphite. Purification then heats it in a stream of halogen gas (chlorine or fluorine compounds), which turns metal impurities into vapors that are carried away, bringing ash down to the low parts-per-million. The furnaces are very large, run for days per cycle and need special insulation, power supplies and gas scrubbers. The big graphite makers (Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden) design or heavily customize their own furnaces, so there is no clean merchant market with identifiable listed suppliers. Difficulty lies in temperature uniformity, halogen corrosion and long cycle times, which make furnace hours the throttle on semiconductor-grade graphite output. I found no primary evidence of a shortage of the furnaces themselves.

- NOVONIX Ltd (NVX, NVNXF (type unknown)) 6 hits, 20-F filed 2026-02-26 [buys it]
  > Four graphitization furnaces are now fully installed at Riverside, and furnace calibration and raw material testing are ongoing as part of the transition to large-scale production.
  https://www.sec.gov/Archives/edgar/data/1859795/000119312526072814/nvx-20251231.htm
- E-Power Inc. (EPOW) 1 hits, 20-F filed 2026-05-15 [buys it]
  > ...02322551688X Intake cooling system September 20, 2023 patent 20 years 26 PRC 2023234054841 A Multivariate Particle Size Control System for the Production of Graphite Micro powder December 14, 2023 utility model 10 years 27 PRC 2024208463072 A System for Preventing the Internal Blowing Phenomenon in Graphitization Furnaces April 23, 2024 utility model 10 years 28 PRC 2022114272063 A method for preparing an anode material for long-cycle lithium-ion batteries November 15, 2022 patent 20 years 29 PRC 2022114271111 A method for preparing high-energy-density fast-charging cathode materials November....
  https://www.sec.gov/Archives/edgar/data/1780731/000121390026056928/ea0288834-20f_epower.htm
- Centorr Vacuum Industries (no ticker) [research]
  > High-temperature vacuum/graphite furnaces (not confirmed at purification scale)
- Chinese furnace builders (Jiangsu, Hunan, Henan; e.g. Advanced Corporation for Materials & Equipments) (no ticker) [research]
  > Acheson, LWG, vacuum graphitization furnaces, largely for battery anode and electrode graphite
- IHI Machinery and Furnace (no ticker) [research]
  > Horizontal graphitization furnaces per market report producer list
- Linn High Therm GmbH (no ticker) [research]
  > High-temperature furnaces; listed in market report for graphitization furnaces
- SECO/WARWICK (WSE:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum furnaces; listed on directindustry as graphitization furnace

## Large cold isostatic presses (CIP)

A cold isostatic press (CIP) is a thick-walled steel pressure vessel filled with liquid. Fine coke powder mixed with pitch binder is sealed in a rubber mould and lowered in. The liquid is pressurised to roughly 100-200 MPa, squeezing the powder equally from all directions at room temperature. The block has the same properties in every direction, which is why isostatic graphite suits MOCVD susceptors and furnace parts for growing compound-semiconductor wafers. Block size is limited by the vessel bore, so large blocks need very large vessels of heavy forged, often wire-wound, steel with certified closures and high-pressure pumps. Only a handful of firms build vessels around 2 m in diameter. Quintus (Sweden, which absorbed Avure) is the one clearly documented leader. Kobe Steel is a likely second but is not verified here. The difficulty is forging and certifying the vessel and building pumps and closures that survive many pressure cycles.

- Chinasun (Chinese CIP maker) (no ticker) [research]
  > Medium-sized CIP and HIP equipment, not shown at large-block scale
- Kobe Steel (Kobelco Machinery, isostatic pressing) (TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic presses; large CIP capability not verified in this pass
- Quintus Technologies (incl. Avure lineage) (no ticker) [research]
  > Large CIP systems with work zones up to about 2.5 x 4.5 m; supplied a 2.4 x 4.5 m press to Henan Lingchuang

## High-purity graphite hot-zone parts and carbon felt insulation for furnaces

A hot zone is the heated core of a high-temperature vacuum furnace. It is built from graphite heating elements, shields and supports, wrapped in carbon felt (soft or rigid board) that keeps the heat in. In the furnaces behind this chain (CVD SiC coating of graphite susceptors, graphite purification and graphitization, crystal growth) it must survive 1,100 to 3,000 C without shedding impurities. The graphite is made by pressing fine coke and pitch powder in a cold isostatic press, baking, pitch-impregnating, graphitizing near 3,000 C and purifying with halogen gas, then machining. Felt is made by carbonizing rayon or PAN fibre mats, or bonding them into rigid boards. A few Japanese, German, French and US makers dominate, with growing Chinese ones. It is hard because large isostatic presses and purification furnaces are scarce and each grade needs long customer qualification. Parts are consumables replaced regularly, so demand follows furnace activity. SEC full-text search returned zero hits for every phrasing and only one web search was available, so this record rests mostly on the map and on knowledge (hypothesis).

- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [only mentions it]
  > This transformation leverages the Company's graphene coating expertise, pilot-scale manufacturing infrastructure, and strategic ultra-high-purity graphite asset (Albany) to serve partners across defense, energy, aviation, and industrial sectors through IP licensing and knowledge-intensive development services.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2024-03-28 [only mentions it]
  > Besides LiB, the Corporation’s high-purity graphite products will target high-growth markets such as fuel cells, and 5G heat dissipation foils.
  https://www.sec.gov/Archives/edgar/data/1649752/000155837024004147/nmg-20231231xex99d1.htm
- WESTWATER RESOURCES, INC. (WWR) 1 hits, 10-K filed 2026-03-19 [only mentions it]
  > The Company believes its patented approach supports the production of high-purity graphite and provides a competitive advantage as customers increasingly consider tariff restrictions, ESG, permitting and domestic supply chain requirements.
  https://www.sec.gov/Archives/edgar/data/839470/000110465926032111/wwr-20251231x10k.htm
- Entegris, Inc. (POCO Graphite) (ENTG) [research]
  > POCO fine-grain graphite and parts
- Fangda Carbon New Material (SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite (per map)
- Mersen S.A. (Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic and extruded graphite, insulation felt
- SGL Carbon SE (XETRA:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, rigid and soft felt, hot-zone parts
- Schunk Carbon Technology / Schunk Xycarb (no ticker) [research]
  > Graphite parts and felt (per map)
- Tokai Carbon Co., Ltd. (TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite for semiconductor use
- Toyo Tanso Co., Ltd. (TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Isostatic graphite, machined hot-zone parts, carbon felt

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## Vacuum pumps, halogen gas handling and scrubbers

A CVD silicon-carbide coating furnace and a graphite purification furnace run under vacuum and use corrosive gases: methyltrichlorosilane (which deposits silicon carbide and releases hydrogen chloride) and chlorine or freon-type gases that strip metal impurities out of graphite. Vacuum pumps hold the furnace at low pressure and pull the used gas out. The exhaust is acidic and toxic and carries sticky solid by-products. Scrubbers (abatement units) burn or react it and wash it with water or alkali before release, and chlorine-resistant piping and valves connect everything. The pumps are oil-free screw or claw machines with heated bodies and nitrogen purge so that by-product powder does not seize them. Their rotors and housings are precision castings machined to tight clearances and coated against corrosion. The same pumps and abatement units serve chip fabs and MOCVD reactors, and that market is led by Edwards (Atlas Copco) and Ebara, with Kashiyama, Busch/Pfeiffer, ULVAC, GST and CSK also present. Hard parts are corrosion resistance, powder handling, safety certification and field service. For a coating furnace this is a catalogue item, so it is a minor constraint. It matters mainly because it competes with fab demand for the same pump and abatement capacity. Maker list, shares and capacities are mostly my own knowledge (hypothesis), checked against SEC filings and one web search.

- AGILENT TECHNOLOGIES, INC. (A) 12 hits, 10-Q filed 2026-09-01 [makes it]
  Checked: vacuum pumps (laboratory and analytical grade)
  > Non-instrumentation revenue includes sales from contract and per incident services, companion diagnostics, contract development and manufacturing, spare parts, consumables, reagents, vacuum pumps, subscriptions, software licenses and associated services.
  https://www.sec.gov/Archives/edgar/data/1090872/000109087226000064/a-20260731.htm
- Ingersoll Rand Inc. (IR) 10 hits, 10-K filed 2026-02-17 [makes it]
  Checked: vacuum pumps and compressors (including chlorine compression)
  > Our vacuum pumps and compressors are used in many power generation, mining, oil and gas refining and processing, chemical processing and general industrial applications including flare gas and vapor recovery, geothermal gas removal, vacuum deaeration, water extraction in mining and paper, and chlorine compression in petrochemical operations. Our engineered loading systems and fluid transfer equipment ensure the safe handling and transfer of crude oil, liquefied natural gas, compressed natural gas, chemicals, and bulk materials. Our power tools and lifting equipment portfolio includes electric....
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- IDEX CORP /DE/ (IEX) 6 hits, 10-K filed 2026-02-19 [makes it]
  Checked: small vacuum pumps (Gast brand, fractional horsepower)
  > Performance Pneumatic Technologies is comprised of the following businesses: • Gast is a leading manufacturer of air-moving products, with a core technology around fractional horsepower (under 1 hp) air compressors, vacuum pumps and air motors.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- ASML HOLDING NV (ASML, ASMLF (type unknown)) 2 hits, 20-F filed 2025-03-05 [buys it]
  > Our factory also investigated HTPCW compatibility with pre-vacuum suppliers, leading to HTPCW compatibility of pre- vacuum pumps for all major suppliers.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) (Nasdaq Stockholm:ATCO-A; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry pumps, boosters and abatement for semiconductor and CVD service
- Beijing Zhongke Keyi (no ticker) [research]
  > Vacuum instruments and pumps; listing unconfirmed
- Busch Group (incl. Pfeiffer Vacuum Technology) (no ticker) [research]
  > Dry and claw pumps; Busch Vacuum Solutions; Pfeiffer pumps
- Ebara Corporation (TSE:6361; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry pumps and dry abatement systems
- GST (Global Standard Technology) (KOSDAQ:083450; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Semiconductor exhaust scrubbers (abatement)
- Kashiyama Industries (no ticker) [research]
  > Dry pumps for semiconductor
- ULVAC Inc (TSE:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry and rotary vacuum pumps, vacuum systems (my knowledge)

Buyers (they say they purchase it): 908 Devices Inc. (MASS)

## ITO target manufacturing and display sputtering fabs (source of scrap)

ITO (indium tin oxide) is a clear, electrically conductive ceramic. Display makers deposit it as a thin film by sputtering, which means bombarding a solid ceramic plate (the target) with ions in a vacuum chamber. Only part of each target is used before it is swapped out, and target makers also lose material when machining the ceramic. The leftovers are the scrap and are rich in indium. Recyclers dissolve it in acid or electrolyse it to recover 4N (99.99%) indium, which can be refined further to feed indium phosphide for lasers in optical transceivers. This node is the upstream source of that scrap: the target makers and the LCD/OLED fabs. Its volume follows display production, concentrated in China, Korea, Japan and Taiwan, not optical demand. Scrap is usually owned by the target maker or fab and returns to a refiner under toll or buy-back contracts, so outsiders find it hard to buy. I found no tonnage figure or filing for this stream.

- MATERION Corp (MTRN) 3 hits, 10-K filed 2026-02-12 [unclear]
  > On October 20, 2024, the Company entered into an agreement to sell the assets of the large area target manufacturing operations at the Company’s Albuquerque facility (“Target assets”) as a part of its portfolio management strategy.
  https://www.sec.gov/Archives/edgar/data/1104657/000110465726000011/mtrn-20251231.htm
- Asia Material (Rongbai/Asia Materials) (SZSE:300706; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO targets per map record; not verified.
- Corning (Samsung Corning Advanced Glass JV) (GLW) [research]
  > ITO targets via the Samsung Corning Advanced Glass line named in the map record. Parent link is from my knowledge.
- JX Advanced Metals (TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company)) [research]
  > ITO sputtering targets (JX Nippon Mining & Metals listed in market-report maker list).
- Longhua Technology Group (SZSE:300263; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO targets per map record; not verified.
- Mitsui Mining & Smelting (TSE:5706; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO targets; named as scrap recycler/maker in the existing map record.
- Oulai New Materials (STAR:688530; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO targets per map record; not verified.
- SCI Engineered Materials, Inc. (SCIA) [research]
  > ITO sputtering targets (99% density, rotatable up to 3 m). Generates ITO offcuts and scrap, small scale.
- Tosoh Corp (Tosoh SMD) (TSE:4042; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO sputtering targets.
- Umicore (Euronext Brussels:UMI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > ITO sputtering targets (Thin Film Products, Balzers).

Buyers (they say they purchase it): NORTHWEST BIOTHERAPEUTICS INC (NWBO); Coherus BioSciences, Inc. (CHRS)

## Electrolysis and acid-leach refining lines for indium reclaim

When a display maker coats glass with indium tin oxide (ITO), much of the sputtering target is not used, and leftover pieces, grinding sludge and chamber deposits go to recyclers. Recyclers dissolve this scrap in acid, separate indium from tin and other metals, then use electrolysis (an electric current plates pure indium out of solution) to get roughly 99.99% (4N) indium, which is refined further for indium phosphide, the material in the laser chips of optical transceivers. The equipment is standard wet-chemical metal processing and is not itself scarce. It comes from general metals-plant engineering firms or is built in-house by the recyclers. The hard parts are process know-how (selective impurity and tin removal, yield), acid and effluent permits, and access to scrap. No dedicated indium-line equipment maker was identified in filings or search, so who dominates is unknown. This is a low-constraint node.

- CF Industries Holdings, Inc. (CF) 7 hits, 10-K filed 2026-02-25 [buys it]
  > Nitrogen from the atmosphere and hydrogen from natural gas, coal and other carbon energy feedstocks, or from the electrolysis of water, are the fundamental building blocks of nitrogen products.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000007/cf-20251231.htm
- ArcelorMittal (MT, AMSYF (type unknown), ARCXF (type unknown)) 6 hits, 20-F filed 2026-03-06 [only mentions it]
  > R&D continues supporting ArcelorMittal’s three decarbonization routes: The Company’s Volteron™ iron electrolysis project successfully operated the 1:1 vertical cell pilot, and John Cockerill, its partner in this initiative, has completed the 31 Management report engineering design for a full-scale industrial plant, thereby demonstrating the technology’s techno-economic feasibility.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- BRASKEM SA (BAK (preferred); reporting: current (20-F 2026-04-20, 0001292814-26-002427); equity security unresolved) 6 hits, 20-F filed 2026-04-20 [buys it]
  > Chlor-alkali Electrolysis process used in the manufacture of chlorine, hydrogen and sodium hydroxide (caustic soda).
  https://www.sec.gov/Archives/edgar/data/1071438/000129281426002427/bakform20f_2025.htm
- Chemours Co (CC) 6 hits, 10-K filed 2026-02-24 [only mentions it]
  > We hold patents relating to manufacturing for certain products with high quality, specifications and purity as required by the electronics, communications, automotive, wire and cable, battery, fuel cell, water electrolysis, and other industries.
  https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm
- ICL Group Ltd. (ICL) 6 hits, 20-F filed 2026-03-11 [buys it]
  > Chlorine is produced by electrolysis of sodium chloride and is a byproduct of the metal magnesium production process of Dead Sea Magnesium Ltd.
  https://www.sec.gov/Archives/edgar/data/941221/000117891326000817/zk2634483.htm
- Nexa Resources S.A. (NEXA) 6 hits, 20-F filed 2026-03-26 [buys it]
  > While our zinc smelters consume a portion of this acid in their leach plants, most of their requirements are met by sulfuric acid produced in the electrolysis stage, leaving most of the roasting-derived acid available for external sale.
  https://www.sec.gov/Archives/edgar/data/1713930/000129281426001787/nexaform20f_2025.htm
- Nutrien Ltd. (NTR) 6 hits, 40-F filed 2026-02-27 [only mentions it]
  > Clean ammonia Ammonia made with direct GHG emissions reduced by at least 90 percent compared to a conventional process, produced from hydrogen obtained using the next generation of ammonia production technology, such as auto-thermal reforming or water electrolysis with renewable power; this definition does not include end product use.
  https://www.sec.gov/Archives/edgar/data/1725964/000119312526081326/d56746dex992.htm
- OLIN Corp (OLN) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Chlorine, caustic soda and hydrogen are co-produced commercially by the electrolysis of salt at a fixed ratio of 1.0 ton of chlorine to 1.1 tons of caustic soda and 0.03 tons of hydrogen.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000027/oln-20251231.htm
- Aura Minerals Inc. (AUGO (type unknown); reporting: current (20-F 2026-04-01, 0001171843-26-002127); equity security unresolved) 4 hits, 20-F/A filed 2026-04-29 [buys it]
  > Part of the milling circulating load is diverted to a density recovery circuit, made up of two centrifuges, in addition to an intensive leaching reactor, of which rich liquor proceeds to the electrolysis step, resulting in gold-charged cathodes, which are melted to obtain the gold bullion.
  https://www.sec.gov/Archives/edgar/data/1468642/000117184326002783/f20fa_033126.htm

Buyers (they say they purchase it): CENTERPOINT ENERGY INC (CNP); IAMGOLD CORP (IAG); LINDE PLC (LIN); FTAI Infrastructure Inc. (FIP); Scage Future (SCAG, SCAGW (warrant)); NIOCORP DEVELOPMENTS LTD (NB, NIOBW (type unknown)); TOYOTA MOTOR CORP/ (TM, TOYOF (type unknown)); VICTORY CLEAN ENERGY, INC. (reporting: reports not current (latest periodic report 10-Q 2024-11-19, 0001079973-24-001590; more than 15 months old); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001079973-24-000028 (2024-01-05; item 2.01), 8-K 0001213900-18-010101 (2018-08-02; item 2.01), 8-A12G 0001628280-18-007077 (2018-05-23; a class registered under section 12(g)); formerly VYEY (type unknown))

## Vacuum pumps and halogen exhaust scrubbers

Reuse existing node.

- AGILENT TECHNOLOGIES, INC. (A) 12 hits, 10-Q filed 2026-09-01 [makes it]
  Checked: vacuum pumps (sold as non-instrumentation revenue)
  > Non-instrumentation revenue includes sales from contract and per incident services, companion diagnostics, contract development and manufacturing, spare parts, consumables, reagents, vacuum pumps, subscriptions, software licenses and associated services.
  https://www.sec.gov/Archives/edgar/data/1090872/000109087226000064/a-20260731.htm
- Ingersoll Rand Inc. (IR) 10 hits, 10-K filed 2026-02-17 [makes it]
  Checked: industrial vacuum pumps and compressors
  > Our vacuum pumps and compressors are used in many power generation, mining, oil and gas refining and processing, chemical processing and general industrial applications including flare gas and vapor recovery, geothermal gas removal, vacuum deaeration, water extraction in mining and paper, and chlorine compression in petrochemical operations. Our engineered loading systems and fluid transfer equipment ensure the safe handling and transfer of crude oil, liquefied natural gas, compressed natural gas, chemicals, and bulk materials. Our power tools and lifting equipment portfolio includes electric....
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- IDEX CORP /DE/ (IEX) 6 hits, 10-K filed 2026-02-19 [makes it]
  Checked: fractional horsepower vacuum pumps via Gast
  > Performance Pneumatic Technologies is comprised of the following businesses: • Gast is a leading manufacturer of air-moving products, with a core technology around fractional horsepower (under 1 hp) air compressors, vacuum pumps and air motors.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- SMITH A O CORP (AOS) 4 hits, 10-K filed 2026-02-10 [only mentions it]
  > Selby (57) Senior Vice President - Human Resources and Public Affairs 2024 to Present Chief Operating Officer - Board & Brush Creative Studio (painting workshops) 2015 to 2024 Chief Human Resource Officer - Gardner Denver (manufacturer of compressors, blowers and vacuum pumps) 2014 to 2015 Vice President of International Human Resources - Regal Beloit (manufacturer of electric motors) 2011 to 2014 Vice President of Global Human Resources - A.
  https://www.sec.gov/Archives/edgar/data/91142/000009114226000008/aos-20251231.htm
- Glass House Brands Inc. (GLAS (type unknown); reporting: current (40-F 2026-03-24, 0001848731-26-000015); equity security unresolved) 3 hits, 40-F filed 2026-03-24 [buys it]
  > • Post-processing/refinement lab : This room houses solvent reclamation equipment, hazardous/flammable material storage, vacuum ovens, vacuum pumps, small benchtop chillers, water heaters, heating mantels, distillation apparati, etc.
  https://www.sec.gov/Archives/edgar/data/1848731/000184873126000015/glas-20251231xex993.htm
- ASML HOLDING NV (ASML, ASMLF (type unknown)) 2 hits, 20-F filed 2025-03-05 [buys it]
  > Our factory also investigated HTPCW compatibility with pre-vacuum suppliers, leading to HTPCW compatibility of pre- vacuum pumps for all major suppliers.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm

Buyers (they say they purchase it): 908 Devices Inc. (MASS)

## Delayed coking and rotary calcining equipment

- HF Sinclair Corp (DINO) 8 hits, 10-K filed 2026-02-27 [buys it]
  > The principal processing units at the El Dorado Refinery consist of crude and vacuum distillation; hydrodesulfurization of naphtha, kerosene, diesel, and gas oil streams; naphtha fractionation; isomerization; catalytic reforming; aromatics recovery; catalytic cracking; alkylation; delayed coking; hydrogen production; hydrogen generation; and sulfur recovery.
  https://www.sec.gov/Archives/edgar/data/1915657/000191565726000016/dino-20251231.htm
- Delek US Holdings, Inc. (DK) 6 hits, 10-K filed 2026-02-27 [buys it]
  > Delayed Coking Unit (Coker) - A refinery unit that processes ("cracks") heavy oils, such as the bottom cuts of crude oil from the crude or vacuum units, to produce blendstocks for light transportation fuels or feedstocks for other units and petroleum coke.
  https://www.sec.gov/Archives/edgar/data/1694426/000162828026012664/dk-20251231.htm
- MEXICAN PETROLEUM (reporting: current (20-F 2026-04-30, 0000932782-26-000006); equity: not listed (no ticker in SEC company_tickers_exchange.json)) 5 hits, 20-F filed 2026-04-30 [buys it]
  > 31 Table of Contents Residual Use at the Miguel Hidalgo Refinery in Tula The project consists of a delayed coking processing scheme designed to maximize the utilization of raw materials for the production of gasoline and diesel, without producing asphalt or fuel oil.
  https://www.sec.gov/Archives/edgar/data/932782/000093278226000006/ck0000932782-20251231.htm
- PAR PACIFIC HOLDINGS, INC. (PARR) 3 hits, 10-K filed 2026-02-25 [only mentions it]
  > 10 On September 29, 2015, the EPA announced a final rule updating standards that control toxic air emissions from petroleum refineries, addressing, among other things, flaring operations, fence line air quality monitoring, and additional emission reductions from storage tanks and delayed coking units.
  https://www.sec.gov/Archives/edgar/data/821483/000082148326000005/parr-20251231.htm
- Phillips 66 (PSX) 3 hits, 10-K filed 2026-02-20 [buys it]
  > Humber’s facilities include crude distilling, naphtha reforming, fluid catalytic cracking, alkylation, hydrodesulfurization, thermal cracking and delayed coking units.
  https://www.sec.gov/Archives/edgar/data/1534701/000153470126000006/psx-20251231.htm
- Calumet Specialty Products Partners, L.P. (reporting: terminated 2024-08-01 (15-12G 0001193125-24-191642); equity: delisted 2024-07-10 (8-K 0001193125-24-177303); former ticker CLMT; now CIK 2013745, CLMT (verified: successor issuer: 8-K12B 0001193125-24-177313 (2024-07-10); equity: CLMT typed common on the cover page of 10-Q 0002013745-26-000036)) 2 hits, 10-K filed 2024-02-29 [only mentions it]
  > ...e perimeter and submittal of the fence line monitoring data to the EPA on a quarterly basis; upgraded emissions controls for storage tanks, including controls for smaller capacity storage vessels and storage vessels storing materials with lower vapor pressures than previously regulated; enhanced performance requirements for flares including the use of a minimum of three pollution prevention measures, continuous monitoring of flares and pressure release devices and analysis and remedy of flare release events; and compliance with emissions standards for delayed coking units.........................
  https://www.sec.gov/Archives/edgar/data/1340122/000134012224000015/clmt-20231231x10k.htm
- PETROBRAS - PETROLEO BRASILEIRO SA (PBR, PBR-A (type unknown)) 1 hits, 20-F filed 2026-04-09 [buys it]
  > Delayed Coking A thermal cracking process used in petroleum refineries to convert heavy residual oils into lighter hydrocarbons and solid petroleum coke.
  https://www.sec.gov/Archives/edgar/data/1119639/000129281426002168/pbrform20f_2025.htm

## High-current power supplies and induction heating systems for graphitization

Powers graphitization.

No suppliers found.


## Halogen purification gas supply and scrubbers

Chlorine/fluorine gas feed and effluent scrubbing.

No suppliers found.


Buyers (they say they purchase it): AVISTA CORP (AVA); Via Renewables, Inc. (reporting: terminated 2026-07-01 (15-12G 0001606268-26-000040); equity: delisted 2024-06-13 (8-K 0001140361-24-030015); formerly VIASP (preferred; delisted)); CENTURY ALUMINUM CO (CENX); MDU RESOURCES GROUP INC (MDU); AMPCO PITTSBURGH CORP (AP); Delek Logistics Partners, LP (DKL); NISOURCE INC. (NI); NorthWestern Energy Group, Inc. (reporting: terminated 2026-11-16 (15-12G 0001993004-26-000073); equity: delisted 2026-11-13 (25-NSE 0001354457-26-001071); former ticker NWE)

## Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements

Heaters and vacuum pumps are the core of a distillation or zone-refining furnace.

No suppliers found.


Buyers (they say they purchase it): SK TELECOM CO LTD (SKM)

## CoWoS-class / COUPE advanced packaging

Package integration

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29 [supplies inputs or tools]
  Checked: inspection, testing and measurement tools for advanced packaging
  > We also offer advanced technology solutions across a range of adjacent markets, including printed circuit boards (“PCBs”), advanced packaging, specialty semiconductor (such as LEDs, power devices and compound semiconductors), data storage and general materials research.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [makes it]
  Checked: advanced packaging and test services (OSAT)
  > We are an industry leader in developing and commercializing advanced packaging and test technologies, which we believe provide substantial value to our customers.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- Element Solutions Inc (ESI) 18 hits, 10-Q filed 2026-10-22 [supplies inputs or tools]
  Checked: plating chemistries used in advanced packaging
  > The increase in organic net sales was primarily due to growth in power electronics; increased demand in Asia for plating solutions for advanced packaging and inflation on precious metals content within these products.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- AMTECH SYSTEMS INC (ASYS) 17 hits, 10-K filed 2026-12-09 [supplies inputs or tools]
  Checked: thermal processing equipment for advanced semiconductor packaging
  > BUSINESS OUR COMPANY We operate through two reportable segments, Thermal Processing Solutions and Semiconductor Fabrication Solutions, which serve the advanced packaging and electronics assembly markets and the semiconductor fabrication consumables and services markets, respectively.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: process equipment for advanced packaging and HBM
  > This market includes mask blank production for extreme ultraviolet (“EUV”) lithography, as well as Advanced Packaging, which refers to a portfolio of wafer-level 22 Table of Contents assembly technologies that enable improved performance of electronic products, such as smartphones, high-end servers, and graphical processors.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ACM Research, Inc. (ACMR) 15 hits, 10-Q filed 2026-11-06 [supplies inputs or tools]
  Checked: wafer-level packaging tools
  > ...location of the customer facility. The following table presents disaggregated revenue information: Three Months Ended September 30, Nine Months Ended September 30, 2026 2025 2026 2025 Single Wafer Cleaning, Tahoe and Semi-Critical Cleaning Equipment $ 210,721 $ 181,570 $ 466,181 $ 466,100 ECP (front-end and packaging), Furnace and Other Technologies 109,469 59,853 322,254 135,499 Advanced Packaging (excluding ECP), Services & Spares 47,497 27,737 103,434 55,280 Total revenue by product category $ 367,687 $ 269,160 $ 891,869 $ 656,879 16 Table of Contents ACM RESEARCH, INC.........................
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > ...ated Precision Timing solutions to them through digital marketing strategies; • our goal to become the leading provider of Precision Timing solutions for advanced and challenging applications; • our positioning of being designed into current systems as well as future products; • our belief that our advanced packaging designs can enable the smallest footprints in the industry; • our expectations regarding competition in our existing and future markets; • our expectations of the success of our acquisitions and how we integrate and generate revenue; • the impact a pandemic, epidemic, or other out...
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [unclear]
  > The Company offers a broad range of advanced optical and electro-mechanical capabilities across the entire manufacturing process, including process design and engineering, supply chain management, manufacturing, complex printed circuit board assembly, advanced packaging, integration, final assembly and testing.
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- LAM RESEARCH CORP (LRCX) 12 hits, 10-Q filed 2026-10-22 [supplies inputs or tools]
  Checked: deposition, etch and clean equipment serving advanced packaging
  > Over the longer term, we believe that secular demand for semiconductors, combined with technology inflections in our industry, including 3D device scaling, multiple patterning, process flow, and advanced packaging chip integration, will drive sustainable growth and lead to an increase in the market opportunities for our products and services in the deposition, etch, and clean businesses.
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [buys it]
  > We continue to introduce new generations of products that offer improved performance characteristics, including higher data transfer rates, higher bandwidth, advanced packaging solutions, lower power consumption, improved read/write reliability, and increased memory density.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- APPLIED MATERIALS INC /DE (AMAT) 11 hits, 10-Q filed 2026-08-20 [supplies inputs or tools]
  Checked: wafer packaging equipment
  > ...g markets too small to support new fabrication plants or that require less advanced technologies; • the importance of specialty markets (such as internet of things, communications, automotive, power and sensors) that use process technologies with low barriers to entry; • the increasing role for and complexity of software in our products; • efforts to reduce energy usage and improve the environmental impact and sustainability of manufacturing operations, and the availability of adequate and reliable energy sources; and • the importance of advanced packaging to AI computing.........................
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 9 hits, 10-K filed 2026-02-19 [supplies inputs or tools]
  Checked: design and analysis software for advanced packaging and 3D-IC
  > System Innovation: Building on our Design Excellence foundation, this pillar applies our AI-driven computational expertise to multiphysics-based analysis of systems containing electronic devices, such as printed circuit boards ("PCBs"), advanced packaging technologies, and 3D-ICs.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [only mentions it]
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- Mobileye Global Inc. (MBLY) 9 hits, 10-K filed 2026-02-12 [buys it]
  > ● Deep, collaborative ecosystem relationships - Our deep global relationships with key partners across the value chain, from component suppliers, through Tier 1 customers and up to OEMs, offer us a broad and diverse set of collaboration opportunities for high-performance computing, networking, and advanced packaging technologies, among others, from the vehicle to the cloud.
  https://www.sec.gov/Archives/edgar/data/1910139/000110465926014300/mbly-20251227x10k.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [supplies inputs or tools]
  Checked: inspection, metrology and packaging lithography systems for advanced packaging
  > Our products are primarily used by silicon wafer manufacturers, semiconductor integrated circuit (“IC”) fabricators, and advanced packaging manufacturers operating in the semiconductor market.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm

Buyers (they say they purchase it): LATTICE SEMICONDUCTOR CORP (LSCC); TREDEGAR CORP (TG); CHIPMOS TECHNOLOGIES INC (IMOS); ARM HOLDINGS PLC /UK (ARM); Hesai Group (HSAI, HSIGF (type unknown)); SKYWORKS SOLUTIONS, INC. (SWKS)

## CPO wafer and package test (probers, ATE, optical alignment)

Known-good-die test

- Ouster, Inc. (OUST) 4 hits, 10-K filed 2026-03-02 [buys it]
  > Our optical alignment processes are partially or completely automated, which reduces manufacturing time and increases our production output.
  https://www.sec.gov/Archives/edgar/data/1816581/000162828026013313/oust-20251231.htm
- indie Semiconductor, Inc. (INDI) 1 hits, 10-K filed 2026-02-27 [only mentions it]
  > Additionally, for photonics we offer a unique Hybrid Optical Packaging Systems ("HOPS") manufacturing capability for the integration and optical alignment of small optical components into a tiny module.
  https://www.sec.gov/Archives/edgar/data/1841925/000119312526082535/indi-20251231.htm

## Precision die/fibre alignment and bonding tools

Assembly

- KULICKE & SOFFA INDUSTRIES INC (KLIC) 10 hits, 10-K filed 2026-11-19 [makes it]
  Checked: die-attach and thermocompression bonding systems (APTURA) for advanced packaging incl. co-packaged optics
  > This increase was primarily driven by an increase in sales volume of approximately $14.8 million in spares and services and $7.3 million in bonding tools.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm

## V-groove glass or silicon substrates and lids

Core piece that holds the fibers

No suppliers found.


Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO)

## Single-mode optical fiber (bare, bend-insensitive)

Fibers inserted into the array

- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [makes it]
  Checked: single-mode optical fiber (SMF-28e+, ClearCurve ultra-bendable, LEAF, TXF)
  > Our carrier network product portfolio encompasses an array of optical fiber products, including Vascade® optical fibers for use in submarine networks; LEAF® optical fiber for long-haul, regional and metropolitan networks; SMF-28e® ULL and TXF® fiber for more scalable long-haul and regional networks; SMF-28e+™ single-mode optical fiber providing additional transmission wavelengths in metropolitan and access networks and ClearCurve® ultra-bendable single-mode fiber for use in multiple-dwelling units and fiber-to-the-home applications.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm

## Fiber array assembly, polishing and laser-grooving equipment

Active-alignment, polishing and laser tools

- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [buys it]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm

## TSMC 3nm-class leading-edge logic wafer fabrication

Sole practical foundry for 200G/lane DSPs; same node node already mapped in ai-chips chain.

- Ultra Clean Holdings, Inc. (UCTT) 24 hits, 10-Q filed 2026-10-28 [supplies inputs or tools]
  Checked: subsystems, parts cleaning and recoating for wafer fab equipment makers and fabs
  > The Company’s Services business provides ultra-high purity parts cleaning, process tool part recoating, surface encapsulation and high sensitivity micro contamination analysis primarily for the semiconductor device makers and wafer fabrication equipment markets.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [only mentions it]
  > This breadth of services allows customers to limit the number of suppliers and focus their resources on semiconductor design and wafer fabrication.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 15 hits, 10-Q filed 2026-11-06 [only mentions it]
  > We operate an 8-inch wafer fabrication facility located in Hillsboro, Oregon, or the Oregon Fab, which is critical for us to accelerate proprietary technology development, new product introduction and improve our financial performance.
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026071659/aosl-20260930.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [supplies inputs or tools]
  Checked: wafer fabrication equipment
  > semiconductor technology sold in China, including wafer fabrication equipment and related parts and services, with disparate impact on companies in different jurisdictions, which have limited the market for certain of our products and services, adversely impacted our revenues and increased our exposure to foreign and Chinese domestic competition.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > [note kept private]
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- WOLFSPEED, INC. (WOLF) 15 hits, 10-Q filed 2026-11-05 [only mentions it]
  > In connection with the divestiture of the RF Business, MACOM was entitled to assume control of the Company’s 100mm gallium nitride ("GaN") wafer fabrication facility in Research Triangle Park, North Carolina (the "RTP Fab") approximately two years following the RF Closing (the "RTP Fab Transfer").
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000081/wolf-20260927.htm
- Lumentum Holdings Inc. (LITE) 13 hits, 10-K filed 2026-08-17 [only mentions it]
  > Manufacturing We use a combination of our own wafer fabrication facilities, or wafer fabs, assembly and test facilities, as well as third-party contract manufacturers to produce our products.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- EVERSPIN TECHNOLOGIES INC (MRAM) 12 hits, 10-K filed 2026-03-04 [only mentions it]
  > We may experience difficulties in transitioning to new wafer fabrication process technologies or in achieving higher levels of design integration, which may result in reduced manufacturing yields, delays in product deliveries and increased expenses.
  https://www.sec.gov/Archives/edgar/data/1438423/000162828026014733/mram-20251231.htm
- LAM RESEARCH CORP (LRCX) 12 hits, 10-Q filed 2026-10-22 [supplies inputs or tools]
  Checked: wafer fabrication equipment (etch and deposition)
  > ...or repurchase, our capital allocation strategy, including our intention to pay quarterly dividends, our focus to return a portion of our free cash flow to stockholders over time through dividends and share repurchases, and expected sources of funds for capital return activities; continued growth of wafer fabrication investment in calendar year 2026, including the role of the artificial intelligence (“AI”) market in driving higher spending across both the memory and non-memory market segments; our belief regarding demand for semiconductors and technology inflections in the semiconductor industr...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm
- Navitas Semiconductor Corp (NVTS) 12 hits, 10-K filed 2026-02-27 [buys it]
  > We will continue to leverage our fabless business model, where we outsource wafer fabrication and other test and assembly functions to third-party partners.
  https://www.sec.gov/Archives/edgar/data/1821769/000182176926000007/nvts-20251231.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06 [buys it]
  > Also, although 29 Table of Contents our wafer fabrication and assembly operations are outsourced, as are most of our test operations, a portion of our production costs are fixed in nature.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- RICHARDSON ELECTRONICS, LTD. (RELL) 11 hits, 10-K filed 2026-08-03 [supplies inputs or tools]
  Checked: engineered solutions and components sold to semiconductor wafer fabrication customers
  > The increase in PMT was mainly due to increased sales of engineered solutions for the semi-wafer fabrication products and increases in RF and Wireless Components.
  https://www.sec.gov/Archives/edgar/data/355948/000035594826000002/rell-20260530.htm
- TEXAS INSTRUMENTS INC (TXN) 11 hits, 10-Q filed 2026-10-23 [only mentions it]
  > We own and operate both wafer fabrication and assembly/test facilities in North America, Asia, Japan and Europe.
  https://www.sec.gov/Archives/edgar/data/97476/000009747626000169/txn-20260930.htm
- ALLEGRO MICROSYSTEMS, INC. (ALGM) 10 hits, 10-K filed 2026-05-21 [buys it]
  > These risks and uncertainties include, but are not limited to: • downturns or volatility in general economic conditions; • our ability to compete effectively, expand our market share and increase our net sales and profitability; • our reliance on a limited number of third-party semiconductor wafer fabrication facilities and suppliers of other materials; • any failure to adjust purchase commitments and inventory management based on changing market conditions or customer demand; • the cyclical nature of the semiconductor industry, including the analog segment in which we compete; • any downturn....
  https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm

Buyers (they say they purchase it): AMBARELLA INC (AMBA); SKYWORKS SOLUTIONS, INC. (SWKS); CHIPMOS TECHNOLOGIES INC (IMOS); Ideal Power Inc. (IPWR); LATTICE SEMICONDUCTOR CORP (LSCC); ON SEMICONDUCTOR CORP (ON); Bionano Genomics, Inc. (BNGO); MICROPAC INDUSTRIES INC (reporting: terminated 2024-12-30 (15-12G 0001214659-24-021150); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001493152-24-052497 (2024-12-30; item 2.01); formerly MPAD (type unknown))

## High-speed SerDes IP and EDA design tools (224G PAM4)

Needed by challengers without in-house SerDes.

- Marvell Technology, Inc. (MRVL) 3 hits, 10-K filed 2026-03-11 [only mentions it]
  > These custom offerings are built on our proven ASIC platform which leverages a broad suite of differentiated Marvell intellectual property including ultra-high-speed SerDes, ARM compute, security, storage, silicon photonics and advanced packaging, including die to die interconnects, chiplets, co-packaged optics (“CPO”) and custom high-bandwidth memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 2 hits, 10-K filed 2024-02-14 [makes it]
  Checked: high-speed SerDes design IP and EDA tools
  https://www.sec.gov/Archives/edgar/data/813672/000081367224000034/cdns-20231231.htm
- RAMBUS INC (RMBS) 1 hits, 10-K filed 2024-02-23 [makes it]
  Checked: SerDes and memory-interface silicon IP
  > ...uired business. Approximately $ 26.9 million of the goodwill was deductible for tax purposes. 95 The identified intangible assets assumed in the acquisition of AnalogX were recognized as follows based upon their estimated fair values as of the acquisition date: Total Estimated Weighted-Average Useful Life (in thousands) (in years) Existing technology $ 6,300 5 years Customer contracts and contractual relationships 500 2 years IPR&D 3,800 Not applicable Total $ 10,600 IPR&D consisted of multiple projects relating to the development of various high-speed SerDes technologies.........................
  https://www.sec.gov/Archives/edgar/data/917273/000091727324000028/rmbs-20231231.htm

## Flip-chip BGA packaging and high-speed final test of DSPs

Back-end of the chip; 224G test needs advanced ATE.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [makes it]
  Checked: flip-chip BGA packaging and final test services
  > Flip-chip BGA technology replaces wire bonding with wafer bumping for interconnections within the package.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 4 hits, 20-F filed 2026-02-26 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## EUV lithography and advanced mask sets for 3nm

Equipment to expand 3nm wafer capacity, not DSP-specific.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: Ion Beam Deposition systems used to produce EUV mask blanks
  > ​ The ongoing adoption of EUV lithography for advanced logic and memory semiconductor manufacturing continues to drive demand for our Ion Beam Deposition (“IBD”) systems used in the production of EUV mask blanks.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [buys it]
  > In 2025, we began shipping the industry’s first 1γ (1-gamma) production node, which is our first DRAM node incorporating EUV lithography and offers further improvements in power efficiency, performance, and bit density compared to our prior DRAM node products.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- ASML HOLDING NV (ASML, ASMLF (type unknown)) 6 hits, 20-F filed 2026-02-25 [makes it]
  Checked: EUV lithography systems
  > Lithography systems Extreme ultraviolet (EUV) lithography systems Our EUV lithography systems make it possible to print the smallest features on microchips at the highest density, and are used for the most intricate, critical layers on the most advanced microchips.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23 [buys it]
  > However, the development and manufacturing of modern leading-edge process technologies, particularly those utilizing EUV lithography such as Intel 4, Intel 3, Intel 18A, Intel 14A and future nodes, require substantial capital investment.
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- KLA CORP (KLAC) 6 hits, 10-K filed 2026-08-06 [supplies inputs or tools]
  Checked: patterning simulation software and process control for EUV patterning
  > Patterning simulation software allows researchers to evaluate advanced patterning technologies, such as EUV lithography and multiple patterning techniques.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [only mentions it]
  > For instance, it is critical that the wafer backside be free of defects prior to the EUV lithography process to prevent focus and exposure problems on the wafer frontside.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ENTEGRIS INC (ENTG) 2 hits, 10-K filed 2024-02-15 [supplies inputs or tools]
  Checked: reticle protection products (EUV mask pods/carriers)
  > We are a leader in reticle protection products for photolithography, including products that protect the high-value EUV lithography masks during both the mask manufacturing process and their use in the semiconductor fab.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130224000009/entg-20231231.htm
- PHOTRONICS INC (PLAB) 2 hits, 10-K filed 2025-12-17 [makes it]
  Checked: photomasks including EUV-era (7nm and below) masks
  > State-of-the-art production for semiconductor masks is considered to be 7 nanometer and smaller including EUV lithography for ICs and Generation 8.6 AMOLED display-based process technologies for FPDs.
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [only mentions it]
  > In collaboration with Mitsubishi Chemical Group, we are advancing EUV lithography simulations to improve photoresist performance at the nanoscale, potentially unlocking major efficiencies in semiconductor fabrication.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- ICHOR HOLDINGS, LTD. (ICHR) 1 hits, 10-K filed 2026-02-20 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- Qnity Electronics, Inc. (Q) 1 hits, 10-K filed 2026-02-26 [supplies inputs or tools]
  Checked: lithography materials (photoresists and related) for EUV
  > We offer materials for all lithography wavelengths, including ultraviolet, deep ultraviolet and EUV lithography.
  https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm

## 224G PAM4 test and characterization equipment (ATE, BERTs, scopes)

Needed to validate and production-test DSPs and modules.

No suppliers found.


## Photomasks and lithography/etch tools for SiPh PICs

- MAGNACHIP SEMICONDUCTOR Corp (MX) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > These expenses include personnel costs for members of our engineering workforce, cost of photomasks, silicon wafers and other non-recurring engineering charges related to product design.
  https://www.sec.gov/Archives/edgar/data/1325702/000119312526449981/mx-20260930.htm
- PHOTRONICS INC (PLAB) 8 hits, 10-K filed 2025-12-17 [makes it]
  Checked: photomasks for semiconductors and flat panel displays
  > EUV photomasks function by selectively reflecting or blocking light, in contrast to conventional photomasks which function by selectively transmitting or blocking light Exchange Act The Securities Exchange Act of 1934 (as amended) FASB Financial Accounting Standards Board Form 10-K Annual Report on Form 10-K Form 10-Q Quarterly Report on Form 10-Q FPDs Flat-panel displays, or “displays” Generation In reference to flat panel displays, refers to the size range of the underlying substrate to which a photomask is applied. Higher generation (or “G”) numbers represent larger substrates High-end (pho...
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [buys it]
  > Material expenses primarily include the costs of raw wafers, test wafers, photomasks, resists, process gases, process chemicals, other operating supplies and external service costs for wafer manufacturing.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- Qorvo, Inc. (reporting: terminated 2026-10-15 (15-12G 0001104659-26-116241); equity: delisted 2026-10-05 (25-NSE 0001354457-26-000942); former ticker QRVO) 6 hits, 10-K filed 2026-05-08 [only mentions it]
  > The number of usable products that result from our production process can fluctuate as a result of many factors, including: • design errors; • defects in photomasks (which are used to print circuits on a wafer); • minute impurities and variations in materials used; • contamination of the manufacturing environment; • equipment failure or variations in manufacturing processes; • losses arising from human error; and • defects in substrates and packaging.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Guerrilla RF, Inc. (GUER) 3 hits, 10-K filed 2026-03-26 [only mentions it]
  > The number of usable products that result from our subcontractor production process can fluctuate because of many factors, including: ● design errors; ● defects in photomasks (which are used to print circuits on a wafer); ● minute impurities and variations in materials used; ● contamination of the manufacturing environment; ● equipment failure or variations in the manufacturing processes; ● losses from broken wafers or other human error; and, ● defects in substrates and packaging.
  https://www.sec.gov/Archives/edgar/data/1832487/000143774926009848/guer20251231_10k.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12 [only mentions it]
  > The number of usable products that result from our production process can fluctuate as a result of many factors, including design errors; defects in photomasks, used to print circuits on wafers; minute impurities in materials used; contamination of the manufacturing environment; equipment failure or variations in the manufacturing processes; losses from broken wafers or other human errors; defects in packaging; and issues and errors in testing.
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-K filed 2026-10-09 [only mentions it]
  > Despite stringent manufacturing controls, individual circuits may be non-functional or wafers may be scrapped due to equipment errors, minute impurities in materials, defects in photomasks, circuit design marginalities or defects, or contamination from airborne particles, among other factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 2 hits, 20-F filed 2026-04-30 [buys it]
  > The typical stages in the sales cycle process, from initial contact until production, are: • technical evaluation; • wafer design to our specifications, including integration of third-party intellectual property; • photomask–- design and order third-party photomasks; • silicon prototyping; • assembly and test; • validation and qualification; and • production.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm

Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO); Fortress Biotech, Inc. (FBIO, FBIOP (preferred)); Twist Bioscience Corp (TWST)

## SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers

Substrate on which the garnet film is grown.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [unclear]
  > Overview AXT is a worldwide materials science company that develops and produces high-performance compound and single element semiconductor substrate wafers and certain raw materials integral to these substrates.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19 [buys it]
  > Emerging fabrication technologies employ larger wafer sizes and, accordingly, we expect that our production requirements will in the future shift towards larger substrate wafers.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 2 hits, 20-F filed 2025-02-27 [buys it]
  > On April 22, 2024, we announced the expansion of the existing multi-year, long-term 150mm SiC substrate wafers supply agreement with SiCrystal, a ROHM group company On April 16, 2024, we published our 2024 sustainability report detailing 2023 performance, strategy and ongoing action plans.
  https://www.sec.gov/Archives/edgar/data/932787/000093278725000006/stm-20241231.htm

## LPE furnaces and platinum crucibles

- Inrad Optics, Inc. (reporting: terminated 2024-07-02 (15-12G 0001104659-24-077108); equity: delisted 2024-07-02 (8-K 0001104659-24-077092)) 2 hits, 10-K filed 2024-03-28 [buys it]
  > Precious metals ​ Precious metals, particularly platinum crucibles, are used in industrial applications for melting and fusing materials at high temperatures, especially in industries such as metallurgy, ceramics, glass and crystal manufacturing.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): Alcoa Corp (AA)

## Wire saws, grinders, polishers and cleaning tools for wafering

Slicing and epi-ready polishing.

- DAQO NEW ENERGY CORP. (DQ) 3 hits, 20-F filed 2026-04-20 [buys it]
  > Our manufacturing processes involve the use of hazardous equipment, including furnaces, squaring machines and wire saws.
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm
- JinkoSolar Holding Co., Ltd. (JKS) 3 hits, 20-F filed 2026-04-29 [buys it]
  > We transact with a limited number of equipment suppliers for all our principal manufacturing equipment and spare parts, including our silicon ingot furnaces, squaring machines, wire saws, diffusion furnaces, firing furnaces and screen printing machines.
  https://www.sec.gov/Archives/edgar/data/1481513/000110465926050737/jks-20251231x20f.htm

## Silicon tetrachloride (SiCl4), fiber grade

Main glass-forming feed for preform deposition; existing node in ai-chips chain.

No suppliers found.


## Synthetic and fused silica substrate tubes, rods and overcladding tubes

Substrate and jacketing tubes for MCVD/PCVD/rod-in-tube; makers believed to include Heraeus, Shin-Etsu, Tosoh (hypothesis).

No suppliers found.


Buyers (they say they purchase it): INOVIO PHARMACEUTICALS, INC. (INO); TALPHERA, INC. (TLPH); Planet Green Holdings Corp. (PLAG); EXELIXIS, INC. (EXEL); STAR GROUP, L.P. (SGU); Vir Biotechnology, Inc. (VIR); ARTELO BIOSCIENCES, INC. (ARTL); CHEESECAKE FACTORY INC (CAKE)

## Preform deposition lathes (MCVD/PCVD/OVD/VAD), sintering furnaces and overcladding equipment

The bottleneck step; makers believed to include Rosendahl Nextrom (Austria), Heathway (UK) and in-house builders such as YOFC.

No suppliers found.


## Optical fiber draw towers and coating/curing systems

Convert preforms to fiber; makers believed Rosendahl Nextrom and in-house builds (hypothesis).

- OPTICAL CABLE CORP (OCC) 18 hits, 10-Q filed 2026-09-09 [buys it]
  > ...trial, broadcast, mining, petrochemical, renewable energy and wireless carrier industry market sectors); corporate and/or government spending on information technology; actions by competitors; fluctuations in the price and/or availability of raw materials or products (including, but not limited to, optical fiber, copper, gold and other precious metals, plastics, other materials and products); fluctuations in transportation costs; our dependence on customized equipment for the manufacture of certain of our products in certain production facilities; our ability to protect our proprietary manufac...
  https://www.sec.gov/Archives/edgar/data/1000230/000143774926029950/occ20260731_10q.htm
- IPG PHOTONICS CORP (IPGP) 13 hits, 10-Q filed 2026-11-03 [buys it]
  > We are vertically integrated such that we design and manufacture most of the key components used in our finished products, from semiconductor diodes to optical fiber preforms, finished fiber lasers and complementary products.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 6 hits, 10-K filed 2026-02-26 [only mentions it]
  > As a result, there is an ongoing transition from the use of copper cable, typically at speeds of up to 1 gigabit per second ("Gbps"), to optical fiber as a transport medium, typically providing speeds from 10 Gbps to 1.6 Tbps.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926005875/aaoi20251231_10k.htm
- AVIAT NETWORKS, INC. (AVNW) 6 hits, 10-K filed 2026-08-27 [only mentions it]
  > Wireless systems also have advantages over optical fiber in areas with rugged terrain, and to provide connections over bodies of water such as between islands or to offshore oil and gas production platforms.
  https://www.sec.gov/Archives/edgar/data/1377789/000162828026059187/avnw-20260703.htm
- BELDEN INC. (BDC) 6 hits, 10-K filed 2026-02-17 [buys it]
  > Other materials we purchase in large quantities include fluorinated ethylene-propylene (FEP), polyvinyl chloride (PVC), polyethylene, aluminum-clad steel and copper-clad steel conductors, aluminum, brass, other metals, optical fiber, printed circuit boards, and electronic components.
  https://www.sec.gov/Archives/edgar/data/913142/000091314226000009/bdc-20251231.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [buys it]
  > Corning’s industry-leading products include damage-resistant cover materials for mobile devices; precision glass for advanced displays; optical fiber, cable and connectivity solutions for advanced communications networks, such as fiber to the home and data centers, enabling artificial intelligence and connections around the world; trusted products to accelerate drug discovery and delivery; and clean-air technologies and technical glass for cars and trucks.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- CommScope Holding Company, Inc. (VISN) 6 hits, 10-K filed 2026-02-26 [buys it]
  > Our internal manufacturing operation is largely process oriented and we use significant quantities of various raw materials, including aluminum, copper, steel and optical fiber, among others.
  https://www.sec.gov/Archives/edgar/data/1517228/000119312526072523/visn-20251231.htm

Buyers (they say they purchase it): COGENT COMMUNICATIONS HOLDINGS, INC. (CCOI); CHUNGHWA TELECOM CO LTD (CHT); Grand Canyon Education, Inc. (LOPE); KT CORP (KT); QVC Group, Inc. (reporting: terminated 2026-08-21 (15-12G 0001104659-26-099689); equity security unresolved: equity class delisted 2026-04-20 (8-K 0001355096-26-000015); former ticker QVCAQ; candidate successor CIK 1254699, QVCG (candidate, not verified: no 8-K12B or 8-K12G3 (successor issuer notice) filed by it; equity: QVCG typed common on the cover page of 10-Q 0001254699-26-000034); formerly QRTEA (type unknown), QRTEB (type unknown), QRTEP (type unknown), QVCGA (type unknown), QVCGB (type unknown), QVCGP (type unknown)); QVC INC (QVCG); SK TELECOM CO LTD (SKM); TELECOM ARGENTINA SA (TEO, TCMFF (type unknown))

## 300 mm prime silicon wafers (donor and handle wafers)

Each SOI wafer consumes a donor and a handle prime silicon wafer

- ASML HOLDING NV (ASML, ASMLF (type unknown)) 4 hits, 20-F filed 2025-03-05 [only mentions it]
  > This dual-stage i-line dry lithography system prints 200 mm and 300 mm wafers with ≤ 20 nm overlay across the entire wafer, increasing productivity in mature- technology markets.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- GLOBALFOUNDRIES Inc. (GFS) 4 hits, 20-F filed 2025-03-20 [buys it]
  > In November 2020, we agreed with Soitec on an addendum to our original materials supply agreement to secure supply for 300 millimeter (“mm”) RF SOI, partially depleted SOI and Silicon Photonics (“SiPh”) wafers, which we extended in subsequent years until 2023.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904825000024/gfs-20241231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [buys it]
  > TPSCo currently operates two facilities in Toyama, Japan: a 300mm facility (which we refer to as Fab 7) and a 200mm facility (which we refer to as Fab 5).
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [only mentions it]
  > relating to a 300 mm process for building superconducting transition edge sensors, a component of photon-number-resolving detectors used in Old Xanadu’s photonic quantum computers.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm

Buyers (they say they purchase it): BUENAVENTURA MINING CO INC (BVN); GOLD FIELDS LTD (GFI, GFIOF (type unknown)); Sibanye Stillwater Ltd (SBSW, SBYSF (type unknown))

## High-dose hydrogen/helium ion implanters for Smart Cut

Required for layer transfer; supplier names are from my knowledge (hypothesis)

No suppliers found.


## Wafer bonding and plasma activation tools

Bond donor to handle wafer before splitting

- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [buys it]
  > Numerous emerging applications require 3D integration, in particular, high precision wafer bonding.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Butterfly Network, Inc. (BFLY) 3 hits, 10-K filed 2026-02-27 [buys it]
  > Pursuant to the Stanford Agreement, Stanford granted us a co-exclusive, worldwide license to make, have made, use, import, offer to sell, and sell products covered by patent rights to Stanford’s wafer bonding technology.
  https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm
- SkyWater Technology, Inc (reporting: terminated 2026-08-10 (15-12G 0000950142-26-002290); equity: delisted 2026-07-31 (25-NSE 0001354457-26-000745); former ticker SKYT) 3 hits, 10-K filed 2026-03-11 [buys it]
  > This facility supports development and manufacturing of advanced packaging solutions, including fan-out wafer-level packaging, silicon interposers and hybrid wafer bonding.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm
- ASML HOLDING NV (ASML, ASMLF (type unknown)) 2 hits, 20-F filed 2026-02-25 [only mentions it]
  > Wafer bonding Wafer bonding is a rising trend in chip manufacturing that enables the fusion of separate wafers – such as Logic and Memory (see box ) – into a single, high -performance stack.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (reporting: terminated 2025-03-10 (15-12G 0001193125-25-050331); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000146); former ticker INFN)

## High-temperature anneal furnaces, CMP/finishing and film-thickness metrology

Needed to finish transferred film to nm-level uniformity

No suppliers found.


## Sub-micron motion stages and piezo/air-bearing positioners

Determines alignment accuracy and speed.

No suppliers found.


## Machine-vision cameras and optics

Needed for part placement.

- DUOS TECHNOLOGIES GROUP, INC. (DUOT) 8 hits, 10-Q filed 2025-11-13 [unclear]
  https://www.sec.gov/Archives/edgar/data/1396536/000107997325001713/duos_10q-093025.htm
- ZEBRA TECHNOLOGIES CORP (ZBRA) 3 hits, 10-K filed 2026-02-12 [makes it]
  Checked: machine vision cameras and solutions (industrial)
  https://www.sec.gov/Archives/edgar/data/877212/000162828026007668/zbra-20251231.htm

## Optical power meters and tunable light sources for alignment feedback

Light source and meter close the alignment loop.

No suppliers found.


Buyers (they say they purchase it): Quantum Computing Inc. (QUBT); APPLIED ENERGETICS, INC. (AERG, AERGP (type unknown))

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

- TRIO-TECH INTERNATIONAL (TRT) 9 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: burn-in systems and burn-in boards
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > However, we often design and outsource the manufacturing of test interface products such as load boards, probe cards, system level test boards, burn-in boards and required kits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [makes it]
  Checked: wafer-level burn-in contactors (WaferPak) and package-level burn-in boards
  > Revenue from package level burn-in systems increased by $10.9 million, while revenue from wafer-level burn-in contactors and package level burn-in boards and modules increased by a combined $10.9 million.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm

## Multi-channel precision current sources and source-measure electronics

Each laser channel needs stable constant-current drive; makers not identified here (hypothesis).

No suppliers found.


## Thermal chambers and temperature control

Standard industrial environmental chambers; not flagged as scarce.

- ELBIT SYSTEMS LTD (ESLT) 6 hits, 20-F filed 2026-03-17 [buys it]
  > We also have supporting infrastructure including fully automated surface mount technology lines, robots and clean rooms for electro-optic components, solid state components integration, environmental testing and final testing, including space simulation and thermal chambers.
  https://www.sec.gov/Archives/edgar/data/1027664/000102766426000005/eslt-20251231.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [makes it]
  Checked: thermal chambers
  > Thermal Chambers : Our thermal chamber products are available in a variety of sizes, from small bench-top units to chambers with internal volumes of twenty-seven cubic feet and greater and with temperature ranges as wide as from -190 ° to +500 ° Celsius.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Mynaric AG (reporting: terminated 2025-09-09 (15-12G 0001193125-25-199004); equity: US ADS delisted 2025-06-23 (25-NSE 0001354457-25-000561); former ticker MYNA; home-exchange listing not checked; formerly MOYFF (type unknown)) 2 hits, 20-F filed 2024-05-17 [buys it]
  > Multiple thermal chambers are used to simulate varying temperatures typically encountered by our products when in operation and we utilize a thermal vacuum chamber to test the combined effects of varying temperatures with different pressures.
  https://www.sec.gov/Archives/edgar/data/1850453/000095017024061880/myna-20231231.htm
- OMS Energy Technologies Inc. (OMSE) 2 hits, 20-F filed 2026-06-25 [buys it]
  > We have invested in testing bays, thermal chambers and equipment to ensure we have the capability to qualify our product to meet the industry qualification standards plus meeting customers’ requirements.
  https://www.sec.gov/Archives/edgar/data/2012219/000119312526282941/omse-20260331.htm

## Calibrated photodiode arrays and optical power monitors

Needed for in-situ optical output tracking.

No suppliers found.


Buyers (they say they purchase it): Cleco Corporate Holdings LLC (reporting: current (10-Q 2026-11-06, 0001089819-26-000017); equity: delisted 2016-04-19 (8-K 0001089819-16-000094)); Alarm.com Holdings, Inc. (ALRM)

## Probe cards and wafer probers

Existing ai-chips node; contact technology overlap.

- Ambiq Micro, Inc. (AMBQ) 9 hits, 10-Q filed 2026-11-10 [buys it]
  > Property, Equipment and Software Property, equipment and software consisted of the following as of September 30, 2026, and December 31, 2025: September 30, 2026 December 31, 2025 (in thousands) Probe cards and photomasks $ 13,000 $ 12,512 Equipment 5,725 4,713 Software 374 352 Leasehold improvements 1,019 903 Furniture and fixtures 293 289 Total 20,411 18,769 Less: Accumulated depreciation and amortization ( 15,914 ) ( 14,632 ) Property, equipment and software, net $ 4,497 $ 4,137 Depreciation and amortization expense is allocated to cost of sales, selling, general and administrative and resea...
  https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [makes it]
  Checked: probe cards, probe stations
  > We provide a broad range of high-performance probe cards, analytical probes, probe stations, thermal systems, and cryogenic systems to both semiconductor companies and scientific institutions.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > Process of designing individualized testing apparatuses such as test load boards, sockets, handler change kits, and probe cards for unique semiconductor devices and packages.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [supplies inputs or tools]
  Checked: consumables for cleaning probe cards and test sockets
  > We develop and manufacture high-performance consumable products for cleaning advanced probe cards and test sockets at semiconductor manufacturing facilities and innovative polymer products for semiconductor fabs that improve front-end tool uptime and reduce operating costs.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- TERADYNE, INC (TER) 4 hits, 10-Q filed 2024-11-01 [only mentions it]
  > On November 7, 2023, we and Technoprobe S.p.A, (“Technoprobe”), a leader in the design and production of probe cards, announced the establishment of a strategic partnership that will seek to accelerate growth for both companies and enable higher performance semiconductor test interfaces for customers worldwide.
  https://www.sec.gov/Archives/edgar/data/97210/000095017024119923/ter-20240929.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [makes it]
  Checked: FOX WaferPak full wafer contactor (probe-card-equivalent wafer contact)
  > Traditional probe cards often are only able to contact a portion of the wafer, requiring multiple touchdowns to test the entire wafer.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm
- COHU INC (COHU) 2 hits, 10-K filed 2026-02-17 [makes it]
  Checked: test contactors and power probe cards
  > Interface Solutions : Interface products consist of a full suite of test contactors and power probe cards that provide the electrical interface between the semiconductor test equipment and the semiconductor device presented by the test automation; optimizing signal performance via an array of consumable probe pins.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- SEALSQ Corp (LAES) 2 hits, 20-F filed 2026-03-31 [buys it]
  > The useful economic life of property plant and equipment is as follows: ​ ​ ​ ​ · Production tools 8 to 10 years · Office equipment and furniture: 2 to 5 years · Production masks 5 years · Probe cards 5 years · Licenses 3 years · Software 1 year ​ ​ F-26 Table of Contents ​ ​ ​ SEALSQ Corp Consolidated Financial Statements as at December 31, 2025 ​ Note 16.
  https://www.sec.gov/Archives/edgar/data/1951222/000110465926037706/laes-20251231x20f.htm
- Wisekey International Holding S.A. (WQEY, WSKEF (type unknown)) 2 hits, 20-F filed 2026-04-30 [buys it]
  > The useful economic life of property plant and equipment is as follows: ​ ​ ● Production tools 8 to 10 years ● Office equipment and furniture 2 to 5 years ● Production masks 5 years ● Probe cards 5 years ● Licenses 3 years ● Software 1 year ​ ​ F-27 Table of Contents WISeKey International Holding Ltd Consolidated Financial Statements as at December 31, 2025 ​ Note 16.
  https://www.sec.gov/Archives/edgar/data/1738699/000110465926053033/tmb-20251231x20f.htm

Buyers (they say they purchase it): Block, Inc. (XYZ, BSQKZ (type unknown)); CAMTEK LTD (CAMT)

## Burn-in systems and handlers (existing)

Same burn-in tool class used by ai-chips.

- AEHR TEST SYSTEMS (AEHR) 12 hits, 10-Q filed 2026-11-06 [makes it]
  Checked: FOX-XP/NP/CP wafer-level and packaged-part burn-in systems
  > The Company’s principal products are the FOX-XP, FOX-NP, and FOX-CP wafer contact and singulated die/module parallel test and burn-in systems, the Sonoma, Tahoe and Echo packaged parts burn-in products, the WaferPak full wafer contactor, the DiePak carrier, the WaferPak aligner, the DiePak autoloader, and test fixtures.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: burn-in systems and burn-in boards
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-K filed 2026-10-09 [buys it]
  > In addition, we use our proprietary AMBYX™ line of intelligent test and burn-in systems to perform simultaneous circuit tests of semiconductor die, capturing quality and reliability data and reducing testing time and cost.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm

## Precision-moulded MT/TMT ferrule resin (PPS/glass-filled) and zirconia, plus precision mould tooling

Ferrule precision sets connector loss.

No suppliers found.


## Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines

Needed for fibre expansion.

No suppliers found.


Buyers (they say they purchase it): Custom Truck One Source, Inc. (CTOS); Uniti Group Inc. (UNIT)

## Aluminum nitride powder and sintered AlN substrates

Base material of submounts; makers include Tokuyama, Toyo Aluminium, Maruwa, Kyocera (hypothesis)

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [only mentions it]
  > Some of the standard systems we offer are for SiC, GaN, Aluminum Nitride (AlN), CMCs, silicon (Si), CNT, graphene, silicon nanowires.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [only mentions it]
  > Competing nonlinear photonic material systems include lithium niobate, aluminum nitride, barium titanate, and other emerging materials.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- Akoustis Technologies, Inc. (reporting: reports not current (latest periodic report 10-Q 2024-11-14, 0001213900-24-097800; more than 15 months old); equity: delisted 2025-06-06 (25-NSE 0001354457-25-000512); former ticker AKTS) 2 hits, 10-K filed 2024-10-08 [only mentions it]
  > ● AlN - Aluminum Nitride.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm

## PVD/sputtering and dicing equipment for thin-film metallization

Needed to add submount capacity; makers not researched

No suppliers found.


## High-resistivity optical-grade silicon wafers (for silicon lenses)

Substrate for etched silicon lenses

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [only mentions it]
  > ​ Veeco serves the following four end-markets: ​ Semiconductor ​ The Semiconductor market refers to early process steps in logic and memory applications where silicon wafers are processed.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [only mentions it]
  > Historically silicon wafers or substrates are less expensive than specialty material substrates, such as those that we produce.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- MAGNACHIP SEMICONDUCTOR Corp (MX) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > Our material costs consist of costs of raw materials, such as silicon wafers, chemicals, gases and tape and packaging supplies.
  https://www.sec.gov/Archives/edgar/data/1325702/000119312526449981/mx-20260930.htm
- QUALCOMM INC/DE (QCOM) 15 hits, 10-K filed 2026-11-04 [buys it]
  > Other than for certain of our RFFE modules and RF filter products, QCT utilizes a fabless production model, which means that we do not own or operate foundries for the production of silicon wafers from which our integrated circuits are made.
  https://www.sec.gov/Archives/edgar/data/804328/000080432826000128/qcom-20260927.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > Furthermore, increases in the price of silicon wafers, testing costs, and commodities, which may result in increased production costs, mainly assembly and packaging costs, may result in a decrease in our gross margins.
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [buys it]
  > The availability of materials or components, such as chemicals, silicon wafers, gases, photoresists, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- SILICON LABORATORIES INC. (SLAB) 12 hits, 10-Q filed 2026-11-10 [buys it]
  > As a fabless semiconductor company, we rely on third-party semiconductor fabricators in Asia, and to a lesser extent the United States and Europe, to manufacture the silicon wafers that reflect our integrated circuit (“IC”) designs.
  https://www.sec.gov/Archives/edgar/data/1038074/000103807426000035/slab-20261003.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06 [buys it]
  > ​ 9 Table of Contents Manufacturing We contract with three foundries for the manufacture of the vast majority of our silicon wafers: (1) Lapis Semiconductor Co., Ltd., or Lapis, (formerly OKI Electric Industry), (2) Seiko Epson Corporation, or Epson and (3) X-FAB Semiconductor Foundries AG, or X-FAB.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- AMTECH SYSTEMS INC (ASYS) 10 hits, 10-K filed 2025-12-10 [supplies inputs or tools]
  Checked: insert carriers and polishing/lapping consumables and equipment used in processing silicon wafers and optics
  > Common applications for this technology are silicon wafers used for semiconductor digital and analog devices, SiC wafers for power devices, optics and ceramics.
  https://www.sec.gov/Archives/edgar/data/720500/000119312525314147/asys-20250930.htm
- MAXLINEAR, INC (MXL) 10 hits, 10-Q filed 2026-10-22 [buys it]
  > Cost of net revenue includes the cost of finished silicon wafers processed by third-party foundries; costs associated with our outsourced packaging and assembly, test and shipping; costs of personnel, including salaries, benefits, and stock-based compensation; equipment associated with manufacturing support, logistics and quality assurance; amortization of acquired developed technology and purchased licensed technology intangible assets; inventory fair value adjustments, if any; amortization of certain production mask costs and IP license costs; cost of production load boards and sockets; and....
  https://www.sec.gov/Archives/edgar/data/1288469/000128846926000061/mxl-20260930.htm
- Ambiq Micro, Inc. (AMBQ) 9 hits, 10-Q filed 2026-11-10 [buys it]
  > We routinely experience increased prices for silicon wafers, packaging, printed circuit boards and testing costs, which are used in our manufacturing process.
  https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm
- KOPIN CORP (KOPN) 7 hits, 10-K filed 2026-04-13 [buys it]
  > Our AMLCDs , branded as CyberDisplay® products, utilize a proprietary process involving the transfer of integrated circuits from silicon wafers to glass.
  https://www.sec.gov/Archives/edgar/data/771266/000149315226016338/form10-k.htm

Buyers (they say they purchase it): AMBARELLA INC (AMBA); SolarMax Technology, Inc. (SMXT); LATTICE SEMICONDUCTOR CORP (LSCC); CHIPMOS TECHNOLOGIES INC (IMOS); Ideal Power Inc. (IPWR); ON SEMICONDUCTOR CORP (ON); ConnectM Technology Solutions, Inc. (CNTM); OLB GROUP, INC. (OLB)

## Optical glass preforms and wafers for molded and WLO lenses

Feedstock for glass-molded aspheres

- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [buys it]
  > These glasses or equivalents are available from a large number of suppliers, including CDGM Glass Company Ltd., Ohara Corporation, and Sumita Optical Glass, Inc.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- Odysight.ai Inc. (ODYS) 6 hits, 10-K filed 2026-03-19 [only mentions it]
  > In January 2022, we entered into a patent cross-licensing arrangement with Japan-based Sumita Optical Glass, Inc., or Sumita, a specialty optical fiber technology company, pursuant to which we granted Sumita a non-exclusive license to one of our imaging patent families in return for payment of royalties and a grant-back license to Odysight.ai of Sumita’s patents and patent applications related to fiber optics illumination.
  https://www.sec.gov/Archives/edgar/data/1577445/000149315226011691/form10-k.htm
- PRECISION OPTICS CORPORATION, INC. (POCI) 6 hits, 10-K filed 2026-09-28 [buys it]
  > Raw Materials and Principal Suppliers A key raw material component for our products is precision-grade optical glass, which we obtain from a few suppliers, principally SCHOTT North America, Inc.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826007462/poci_i10k-063026.htm
- GoPro, Inc. (GPRO) 5 hits, 10-Q filed 2026-11-16 [buys it]
  > In September 2025, we began shipping our MAX2 waterproof 360-camera featuring True 8K video, 10-bit color video in 8K at 30 FPS, 29-megapixel resolution for 360-degree photos, and easily replaceable lenses made from water-repelling optical glass.
  https://www.sec.gov/Archives/edgar/data/1500435/000150043526000076/gpro-20260930.htm

## Precision glass molding machines, ultra-precision mold tooling

Needed to expand molded lenses

- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [makes it]
  Checked: proprietary precision glass molding machines and mold equipment
  > ...glass melting capability for BD6 chalcogenide glass, a manufacturing area for our molded glass aspheres, multiple anti-reflective and wear resistant coating chambers, diamond turning machines and accompanying metrology equipment offering full scale diamond turning lens capability, a tooling and machine shop to support new product development, commercial production requirements for our machined parts, the fabrication of proprietary precision glass molding machines and mold equipment, and a clean room for our molding and assembly workstations and related metrology equipment.........................
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm

## Nanoimprint, lithography and deep etch tools for wafer-level micro-lens arrays

Wafer-level lens production

- META MATERIALS INC. (reporting: reports not current (latest periodic report 10-Q 2024-05-13, 0000950170-24-058713; more than 15 months old); equity: delisted 2024-09-20 (25-NSE 0001354457-24-000709); former ticker MMAT; formerly MMATQ (type unknown)) 1 hits, 10-K filed 2024-03-28 [buys it]
  > ...n separately below) 2,900,290 2,426,488 473,802 20 % Depreciation and amortization included in cost of sales 39,329 65,234 (25,905 ) -40 % Stock-based compensation included in cost of sales 334,645 544,468 (209,823 ) -39 % Gross profit $ 4,691,382 $ 7,163,977 $ (2,472,595 ) -35 % Gross profit percentage 59 % 70 % -11 % Product sales The decrease in product sales of $1.1 million for the year ended December 31, 2023, as compared to the same period of 2022, was primarily due to a decrease in sales orders related to our nanoimprint-lithography revenue - banknotes applications.........................
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm
- PHOTRONICS INC (PLAB) 1 hits, 10-K filed 2023-12-26 [only mentions it]
  > ....lithographic methods not considered above that may arise in the future after execution of this Agreement, the parties may refer to the Steering Committee for inclusion in the definition of the Business), except master templates and/or replica templates used for manufacturing integrated circuits by nanoimprint lithography technologies, to (i) all integrated circuit wafer fabrication facilities or other business entities including those for logic and memory production applications located in the Territory and (ii) Foreign Customers in accordance with Article 8 of this Agreement (notwithstanding...
  https://www.sec.gov/Archives/edgar/data/810136/000114036123059254/ef20012464_ex10-30.htm

## MEMS wafer foundry and silicon deep-etch processing (SOI wafers)

Mirrors are etched from silicon-on-insulator wafers. Reused node id from the ai-chips chain.

- [note kept private]
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024097800/ea0218907-10q_akoustis.htm
- Knowles Corp (KN) 3 hits, 10-Q filed 2024-07-31 [only mentions it]
  > 24 Table of Contents Gain on Sale of Fixed Assets As a result of transitioning to our next generation of MEMS wafer manufacturing technology, we sold certain machinery and equipment related to the CMM segment in the second quarter of 2023 and recorded a gain of $4.8 million.
  https://www.sec.gov/Archives/edgar/data/1587523/000158752324000071/kn-20240630.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 2 hits, 20-F filed 2026-02-26 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm

## Deep reactive ion etch and lithography equipment for MEMS

Needed to expand MEMS mirror wafer output. Reused node id.

- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07 [makes it]
  Checked: Deep reactive ion etch systems (Syndion family)
  > ....& Molybdenum) ALTUS ® family Dielectric Films Plasma-enhanced CVD (“PECVD”) ALD VECTOR ® family Striker ® family Etch Conductor Etch Reactive Ion Etch Kiyo ® family Versys ® Metal family Akara ® family Dielectric Etch Reactive Ion Etch Flex ® family Vantex ® family Through-silicon Via (“TSV”) Etch Deep Reactive Ion Etch Syndion ® family Selective Etch Selective Etch Argos ® family Prevos ® family Selis ® family Clean Wafer Cleaning Wet Clean EOS ® , DV-Prime ® , Da Vinci ® , SP Series families Bevel Cleaning Dry Plasma Clean Coronus ® family Dry Resist Photoresist and Pattern Transfer Extreme...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm

## Miniature magnets and polarisers (calcite, glass polarisers) for isolators

Other parts of the isolator stack

No suppliers found.


## LPE crystal growth furnaces, precision polishing, coating and dicing equipment for isolator cores

Needed to expand rotator and isolator output; makers not identified in this pass

No suppliers found.


## Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers

- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [makes it]
  Checked: Bi2Te3 thermoelectric materials and devices
  > The following defined terms are used in this Annual Report on Form 10-K: artificial intelligence (AI); bismuth telluride (Bi 2 Te 3 ); carbon dioxide (CO 2 ); continuous wave (CW); co-packaged optics (CPO); datacenter interconnect (DCI); deep ultraviolet (DUV); digital signal processor (DSP); edge-emitting laser (EEL); electron-absorption modulated laser (EML); environmental, social, and governance (ESG); fifth-generation (5G) wireless; fourth-generation (4G) wireless; gallium arsenide (GaAs); gallium antimonide (GaSb), gallium nitride (GaN); gigabit per second (G); high-definition multimedia....
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm

## Metallised AlN/alumina ceramic plates for TEC

No suppliers found.


## Wafer dicing saws, pick-and-place and solder assembly for micro-TEC

- Fabrinet (FN) 3 hits, 10-K filed 2026-08-18 [only mentions it]
  > ...d computing clusters, as well as Infiniband, Ethernet, fiber channel and optical backplane connectivity; • solid state, diode-pumped, gas and fiber lasers (collectively referred to as “industrial lasers”) used across a broad array of industries, including semiconductor processing (wafer inspection, wafer dicing, wafer scribing), biotechnology and medical device (DNA sequencing, flow cytometry, hematology, antibody detection), metrology (instrumentation, calibration, inspection), and material processing (metal, polymer, textile drilling and cutting, annealing, marking, engraving, and welding);....
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm
- NVE CORP /NEW/ (NVEC) 2 hits, 10-K filed 2026-05-06 [buys it]
  > The process to convert wafers to WLCSPs includes attaching solder balls, electrical testing, and wafer dicing.
  https://www.sec.gov/Archives/edgar/data/724910/000137647426000348/nvec-20260331_10k.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); CHIPMOS TECHNOLOGIES INC (IMOS); INTEL CORP (INTC); Infinera Corp (reporting: terminated 2025-03-10 (15-12G 0001193125-25-050331); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000146); former ticker INFN)

## Germanium metal, concentrates and germanium dioxide

GeCl4 is made from germanium metal or GeO2, which come from zinc smelter residues, coal fly ash and recycling.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: germanium and germanium dioxide produced by its raw-material companies
  > Our raw material companies produce materials, including raw gallium (4N Ga), high purity gallium (6N and 7N Ga), starting material for InP, arsenic, germanium, germanium dioxide, pyrolytic boron nitride (pBN) crucibles, quartz tubing and boron oxide (B 2 O 3 ).
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm

## High-purity distillation and chlorination equipment (quartz or PTFE-lined, corrosion-resistant)

Needed to purify GeCl4 to fiber grade.

No suppliers found.


## Gallium purification equipment (electrolysis, vacuum distillation, zone refining)

Needed to reach 6N-7N

No suppliers found.


Buyers (they say they purchase it): Rainmaker Worldwide Inc. (RAKR); Essential Utilities, Inc. (WTRG); Datasea Intelligent Technology Ltd. (DTSS); Elong Power Holding Ltd. (ELPW); Theratechnologies Inc. (reporting: terminated 2025-11-26 (15-12G 0001193125-25-297751); equity: delisted 2025-09-25 (25-NSE 0001354457-25-000953); former ticker THTX)

## ABF / FC-BGA package substrates

Large substrates carry the optical engine and ASIC

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > Specifically, the Ajinomoto Build-up Film (ABF) substrate, a crucial component for manufacturing high-performance chips, may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI, elevated manufacturing difficulty, and heavy capital requirements for capacity expansion.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm

Buyers (they say they purchase it): KKR FS Income Trust (reporting: current (10-Q 2026-11-12, 0001628280-26-073181); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001193125-23-008192 (2023-01-13; a registration statement withdrawn)); Sanara MedTech Inc. (SMTI); KKR FS Income Trust Select (reporting: current (10-Q 2026-11-12, 0001628280-26-073182); equity: not listed (no ticker in SEC company_tickers_exchange.json)); FS KKR Capital Corp (FSK); ARCBEST CORP /DE/ (ARCB); FEDEX CORP (FDX); Blackstone Secured Lending Fund (BXSL); First Phosphate Corp. (PHOS (type unknown), FRSPF (type unknown); reporting: terminated 2025-04-30 (15F-12G 0001753926-25-000715); equity security unresolved)

## Thermo-compression and hybrid bonders

PIC+EIC stacking

- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20 [only mentions it]
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 3 hits, 10-K filed 2026-11-19 [makes it]
  Checked: thermo-compression bonders (APTURA fluxless TCB)
  > ASTERION™ TW uses a solid-state bonding process and is intended for high-reliability power applications, including renewable energy, transportation and data center applications Our advanced packaging portfolio including the APTURA™ fluxless thermo-compression bonding technology, supports high-density heterogeneous integration and emerging applications such as high-performance computing, high-bandwidth memory and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm

## Ion beam deposition and sputter coating tools for laser facets

Tool of record is Veeco Spector IBD; alternatives Oxford Instruments, Optorun, Shincron, Evatec.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [makes it]
  Checked: Ion beam deposition (IBD) systems, incl. for compound semiconductor/optical connectivity
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm

## Bar-handling fixtures and cleaving/scribing equipment

Throughput of bar cleaving and loading limits facet coating output.

No suppliers found.


## Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification)

The purified blocks the parts are machined from; already mapped in other chains.

No suppliers found.


## Graphitisation furnaces and cold isostatic presses

Needed to add isostatic graphite capacity; already mapped elsewhere.

No suppliers found.


## Fused-quartz crucibles for crystal growth

Same fused quartz supply as ai-chips node.

- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [only mentions it]
  > 5 In October 2025, we received an order for two PVT150™ Physical Vapor Transport Systems (“PVT”) from Stony Brook University (“SBU”) for their new semiconductor research center - onsemi Silicon Carbide Crystal Growth Center.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [only mentions it]
  > With our induction heating products, we serve the front-end of the semiconductor manufacturing process including silicon carbide crystal growth and epitaxial reactors.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10 [buys it]
  > Additional R&D efforts focus on consuming less energy and materials in CZ pulling and diamond wire sawing, such as increasing pulling speed, lowering power consumption during crystal growth, improving the success rate of seeding and neck growth in CZ pulling, and reducing diamond wire diameter while improving the yield of diamond wire sawing.
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [buys it]
  > In addition to our cladding-pumped specialty fiber platform, we have core competencies in high power multi-mode and single-mode semiconductor diodes, diode packaging, specialty active and passive optical fibers, high-performance optical components, crystal growth and processing, fiber gain blocks and fiber modules, thin film optical coatings, as well as splicing and combining techniques and high-stress test methods.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [buys it]
  > We have a strong core competency in bulk and epitaxial crystal growth.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 2 hits, 10-K filed 2024-09-19 [buys it]
  > ISP Latvia’s Riga Facility consists of crystal growth, grinding, polishing, diamond turning, quality control departments and a mechanical shop to provide the departments with the necessary tooling.
  https://www.sec.gov/Archives/edgar/data/889971/000165495424012103/lpth_10k.htm
- Adamas One Corp. (reporting: reports not current (latest periodic report 10-Q 2024-10-15, 0001199835-24-000447; more than 15 months old); equity: delisted 2025-03-05 (25-NSE 0001354457-25-000165); former ticker JEWL) 1 hits, 10-K filed 2024-08-21 [buys it]
  > In addition to our patents, we have acquired through processes and key individuals, a large body of know-how in the areas of diamond crystal growth, diamond recipes, diamond lasering, diamond annealing, gemstone production, and industrial diamond production.
  https://www.sec.gov/Archives/edgar/data/1884072/000119983524000368/jewl-10k.htm

Buyers (they say they purchase it): Alcoa Corp (AA); ioneer Ltd (IONR, GSCCF (type unknown)); CENTURY ALUMINUM CO (CENX)

## Arc-fusion crucible moulding furnaces

Existing ai-chips node covering quartz moulding equipment.

No suppliers found.


## RF power generators, matching networks and gas panels

Every ICP etcher needs RF generators and gas delivery (e.g. Advanced Energy says plasma power grows with etch steps).

No suppliers found.


Buyers (they say they purchase it): SKYWORKS SOLUTIONS, INC. (SWKS); Venus Concept Inc. (reporting: terminated 2026-02-09 (15-12G 0001140361-26-004292); equity: delisted 2026-01-30 (25 0001140361-26-002892); former ticker VERO)

## Ceramic and quartz chamber parts

Chamber liners, windows and chucks consumed in chlorine plasma.

- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > (“Daishinku”), UTAC, Hana Semiconductor (Ayutthaya) Co., Ltd, and ASE for ceramic packaging for some of our products.
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- Sintx Technologies, Inc. (SINT) 15 hits, 10-Q filed 2026-11-05 [unclear]
  > (TA&T) through its disposition on February 19, 2025 (see Note 2), which are collectively referred to as “we” or the “Company.” SINTX Technologies is an advanced ceramics company formed in December 1996 that develops and commercializes materials, components, and technologies for medical, industrial, and agribiotech applications.
  https://www.sec.gov/Archives/edgar/data/1269026/000149315226050221/form10-q.htm
- KENNAMETAL INC (KMT) 12 hits, 10-Q filed 2026-11-04 [unclear]
  > INFRASTRUCTURE Our Infrastructure segment produces engineered tungsten carbide and ceramic components, earth-cutting tools, and advanced metallurgical powders, primarily for the Aerospace & Defense, Energy, Earthworks and General Engineering end markets.
  https://www.sec.gov/Archives/edgar/data/55242/000162828026069995/kmt-20260930.htm
- AMTECH SYSTEMS INC (ASYS) 11 hits, 10-K filed 2026-12-09 [buys it]
  > Our Tensor, Vector, and Challenge product families serve semiconductor devices and wafers, precision optics, ophthalmic lenses, advanced displays, technical ceramics, and flat glass.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- SCI Engineered Materials, Inc. (SCIA) 9 hits, 10-K filed 2026-02-17 [unclear]
  > We became a full-service manufacturer of high-performance thin film materials, providing a wide selection of metals, ceramics, and alloys for sputtering targets, evaporation sources, and other PVD applications.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); M-tron Industries, Inc. (MPTI); CDT Environmental Technology Investment Holdings Ltd (CDTG); 3M CO (MMM); ARM HOLDINGS PLC /UK (ARM); ARTESIAN RESOURCES CORP (ARTNA, ARTNB (type unknown)); Alphatec Holdings, Inc. (ATEC); COPART INC (CPRT)

## 316L stainless tube, bar and electropolishing

- [note kept private]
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

- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [makes it]
  Checked: InP edge-emitting lasers and photodiodes
  > We manufacture GaAs VCSELs and VCSEL arrays, InP edge-emitting lasers and photodiodes, and specialty glass wafers for the consumer electronics market.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm

## Silicon photonics PICs and DSPs

Core chips placed on the module board.

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: indium phosphide substrates for photonic ICs
  > ....and Wafer Diameter Sample of Applications Indium Phosphide •Data center connectivity using light/lasers (InP) •High-speed data transfer in data centers to support AI applications 2”, 3”, 4”, 6” •5G communications •Fiber optic lasers and detectors •Consumer devices •Passive Optical Networks (PONs) •Silicon photonics •Photonic Integrated circuits (PICs) •Thermo-Photovoltaics (TPVs) •RF amplifier and switching (military wireless & 5G) •Infrared light-emitting diode (LEDs) motion control •Lidar for robotics and autonomous vehicles •Infrared thermal imaging Gallium Arsenide •Wi-Fi devices (GaAs -....
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW (type unknown)) 12 hits, 10-Q filed 2026-11-13 [supplies inputs or tools]
  Checked: precision optical components/assemblies for silicon photonics customers
  > For all these reasons, Syntec Optics is able to deliver products to our clients that are lighter, smaller, and suitable for cutting edge technology products, including the newly evolving silicon photonics industry.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226051866/form10-q.htm
- GLOBALFOUNDRIES Inc. (GFS) 7 hits, 20-F filed 2026-02-27 [makes it]
  Checked: silicon photonics wafers (foundry product line)
  > Our portfolio includes six differentiated product lines: power, ultra-low power Complementary Metal-Oxide Semiconductor (“CMOS”), silicon photonics, radio frequency (“RF”), and feature-rich CMOS, and in 2025, we’ve expanded our customizable Intellectual Property (“IP”) offerings and RISC-V expertise, with the acquisition of MIPS Holding, Inc.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- ALLIENT INC (ALNT) 6 hits, 10-K filed 2026-03-05 [only mentions it]
  > ...llers and assembly tools, the handling, inspection, and testing of components and final products such as PCs, high definition printers, tunable lasers and spectrum analyzers for the fiber optic industry, test and processing equipment for the semiconductor manufacturing industry, power quality products to filter distortion caused by variable frequency drives and other power electronic equipment, nano technology motion systems in silicon photonics, micro assembly, digital pathology, genome sequencing, laser processing and microelectronics, PLC manufacturers and distributors.........................
  https://www.sec.gov/Archives/edgar/data/46129/000110465926024123/alnt-20251231x10k.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [supplies inputs or tools]
  Checked: packaging and test services for silicon photonics/CPO
  > Co-Packaged Optics 3000-14000 CPO/silicon photonics serve as a conduit for light propagation and leverage the established CMOS ecosystem, encompassing front-end and back-end processes, to realize high-density photonic integrated circuits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: probe cards and optical probing/test systems for silicon photonics wafers
  > As silicon photonics matures and moves to high-volume-production in the coming years, we expect that our leadership positions in combined electrical and optical test may provide new growth.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [only mentions it]
  > ...njection molding • In-mold mechanical & electrical assembly solutions • Advanced coating solutions for plastics, metals, and lenses • Thermal-plastic composite formation • Advanced thermal management solutions • Advanced sensor integration • Optical sensors across wavelengths • Co-packaged optics • Silicon photonics • Sterilization, device filling, and fluid management • Outsourced semiconductor assembly and test (“OSAT”) capabilities • Sustainable materials and design • Artificial intelligence and machine learning Our R&D efforts span the markets we serve to provide our customers leading edge...
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 6 hits, 20-F filed 2026-02-26 [makes it]
  Checked: silicon photonics (SiPho) chips on its own SiPho technology
  > ...rete products PCB printed circuit board PQC post-quantum cryptography QFN quad-flat package QFP quad-flat no-leads package RAM random access memory RF radio frequency RFOC RF Optical Communications RF COT RF optical communication technology SAM serviceable available market SiC silicon carbide SiPho silicon photonics SMDs surface-mounted devices SoC system on a chip SOI silicon on insulator SOIC small-outline integrated circuit TAM total available market Thyristor four-layer semiconductor device, consisting of alternating P-type and N-type materials Transil transient-voltage-suppression diode T...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [only mentions it]
  > 18 Table of Contents Demand for our products is influenced by conditions in the semiconductor industry and in the end markets served by our customers, including demand related to generative AI, silicon photonics and power semiconductors such as silicon carbide and gallium nitride.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [makes it]
  Checked: silicon photonics and CPO products for datacom transceivers
  > Our portfolio also includes silicon photonics, CPO, OCS, and other advanced optical technologies that support evolving AI datacenter architectures.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- ADTRAN Holdings, Inc. (ADTN) 4 hits, 10-K filed 2026-02-26 [buys it]
  > In addition, we focus on vertical optical technologies like Silicon Photonics, as well as microelectronics in order to differentiate and fully control the vertical value stack of our solutions.
  https://www.sec.gov/Archives/edgar/data/926282/000119312526073878/adtn-20251231.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 4 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: packaging services for silicon photonics and CPO
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 4 hits, 10-K filed 2026-02-19 [supplies inputs or tools]
  Checked: EDA software for designing silicon photonics chips
  > Core EDA Our Core EDA products and solutions are essential in the design and verification of semiconductor chips, including analog, digital, mixed-signal, memory, radio-frequency (“RF”), and silicon photonics, and are widely used across multiple industries including automotive, aerospace and defense, consumer electronics, data centers, industrial, medical, and mobile.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- Lightwave Logic, Inc. (LWLG) 4 hits, 10-Q filed 2026-11-13 [supplies inputs or tools]
  Checked: Perkinamine electro-optic polymer materials for photonic ICs
  > Our Perkinamine® family of EO polymer materials is engineered for integration into silicon photonics (“SiPh”) and other photonic integrated circuit (“PIC”) platforms.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326001485/lwg_10q-093026.htm
- Marvell Technology, Inc. (MRVL) 4 hits, 10-Q filed 2026-12-01 [makes it]
  Checked: electro-optics products (optical DSPs) for data centers
  > The merger with Lumentum is expected to offer a highly complementary portfolio spanning leading-edge CMOS, silicon photonics, compound semiconductors, advanced packaging and manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000034/mrvl-20261031.htm

Buyers (they say they purchase it): Infleqtion, Inc. (INFQ, INFQ-WT (type unknown)); Aurora Innovation, Inc. (AUR); JUNIPER NETWORKS INC (reporting: terminated 2025-07-14 (15-12G 0001140361-25-025744); equity: delisted 2025-07-02 (25-NSE 0000876661-25-000489); former ticker JNPR); TERADYNE, INC (TER)

## Precision die bonders, active-alignment and optical test/burn-in equipment

Needed to add module assembly lines.

No suppliers found.


## MEMS probe pins and substrates

- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [makes it]
  Checked: MEMS probe cards (with in-house MEMS probes)
  > The high capital investment and other costs associated with the development of MEMS probe cards and the time and high cost of the customer evaluation process represent significant barriers to entry for this type of technology.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm

## Tunable laser and optical measurement instruments

- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [makes it]
  Checked: tunable lasers, tunable transceivers and transmitter modules
  > We continue to invest in research and development to develop innovative components and modules for telecommunications networks, such as higher capacity ROADMs and tunable laser and coherent components and transceiver modules needed for long-haul and metro applications.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- Optex Systems Holdings Inc (OPXS) 3 hits, 10-K filed 2024-12-19 [buys it]
  > The Company has capital commitments of $0.3 million for the purchase of property and equipment consisting of a significant coating chamber upgrade, a black bond dispensing machine, an air compressor, and an Opotek tunable laser system.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315224050771/form10-k.htm
- META MATERIALS INC. (reporting: reports not current (latest periodic report 10-Q 2024-05-13, 0000950170-24-058713; more than 15 months old); equity: delisted 2024-09-20 (25-NSE 0001354457-24-000709); former ticker MMAT; formerly MMATQ (type unknown)) 1 hits, 10-K filed 2024-03-28 [buys it]
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): Quantum Computing Inc. (QUBT)

## Fiber array units and alignment stages

- Himax Technologies, Inc. (HIMX) 2 hits, 20-F filed 2026-03-27 [supplies inputs or tools]
  Checked: fiber array units (FAU) for co-packaged optics, offered with FOCI
  > ...e customized solution for specific application integral NIR Laser (830/850/940nm), and high precise active alignment assembly solution ● module design for smartphone and other mobile devices ● the smallest form factor and reflowable device ● including active eye safety solution (Class-1) ​ ​ ​ FAU (Fiber Array Unit) in CPO ​ ● Collaborated with FOCI to offer FAU, enabling silicon photonic-to-fiber connections for high-speed optical links, replacing metal wire transmission to enhance bandwidth, boost data rates, reduce signal loss, latency, energy use, and MCM module size and cost ● WLO offers....
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [buys it]
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm

## Mass analyzers, plasma torches, detectors and turbo pumps for ICP-MS

Core parts of an ICP-MS.

No suppliers found.


## Certified trace-element and gas calibration standards

Needed to prove ppb accuracy.

No suppliers found.


Buyers (they say they purchase it): 908 Devices Inc. (MASS); LIPELLA PHARMACEUTICALS INC. (reporting: current (10-Q 2025-11-14, 0001753926-25-001805); annual report overdue (no 10-K for the fiscal year ended 2025-12-31 on file; due by 2026-03-31); equity: delisted 2025-10-06 (25-NSE 0001354457-25-000985); former ticker LIPO); ANFIELD ENERGY INC. (AEC); IsoEnergy Ltd. (ISOU)

## Tunable diode lasers and cavity ring-down optics

Sensing element of modern trace moisture analyzers.

- MultiSensor AI Holdings, Inc. (MSAI, MSAIW (warrant)) 3 hits, 10-K filed 2026-03-19 [makes it]
  Checked: tunable diode laser emitter-detector pairs for laser absorption spectrometry (gas sensing)
  > Hardware Our sensor hardware covers a broad range of the electromagnetic and mechanical spectrums, encompassing visible-light imagers, shortwave, midwave, and longwave infrared imagers, ultraviolet imagers, acoustic imagers, and tunable diode laser emitter-detector pairs for laser absorption spectrometry.
  https://www.sec.gov/Archives/edgar/data/1863990/000110465926032148/msai-20251231x10k.htm

## 4N-5N crude indium from zinc smelting residues

Feed, not the equipment, limits 6N-7N output. Per the parent map record, China makes about 70% of output and 6N indium rose from about $388/kg (Dec 2025) to about $600/kg (Feb 2026).

No suppliers found.


## High-purity quartz and graphite boats and crucibles

Boats and crucibles must not add impurities to 6N-7N metal.

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [buys it]
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25 [supplies inputs or tools]
  Checked: high-purity quartz sand, a raw material for quartz boats and crucibles
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm

Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Multi-zone SCR heater power controllers, thermocouples and recipe controllers

Precise multi-zone gradient control.

- CPS TECHNOLOGIES CORP/DE/ (CPSH) 1 hits, 10-K filed 2024-03-14 [only mentions it]
  > This growth is the result of several factors including emerging high-power applications which demand power controllers such as trains, subways and certain industrial equipment, and cost reductions in power modules which increasingly make variable speed drives cost effective.
  https://www.sec.gov/Archives/edgar/data/814676/000143774924007808/cpsh20231229_10k.htm

Buyers (they say they purchase it): MICROPAC INDUSTRIES INC (reporting: terminated 2024-12-30 (15-12G 0001214659-24-021150); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001493152-24-052497 (2024-12-30; item 2.01); formerly MPAD (type unknown))

## Graphite felt insulation and carbon-carbon composites

Insulation layers that set heat loss and the thermal gradient.

No suppliers found.


## Electrodes and DC rectifiers for electrowinning cells

No suppliers found.


Buyers (they say they purchase it): QuantumScape Corp (QS); EASTMAN KODAK CO (KODK); Envoy Medical, Inc. (COCH, COCHW (warrant)); FIREFLY NEUROSCIENCE, INC. (AIFF); Greenwave Technology Solutions, Inc. (GWAV); NEUROONE MEDICAL TECHNOLOGIES Corp (NMTC); Adagio Medical Holdings, Inc. (ADGM); Inspire Medical Systems, Inc. (INSP)

## Hydrometallurgy plant engineering contractors

- DMC Global Inc. (BOOM) 1 hits, 10-K filed 2026-02-23 [only mentions it]
  > Customer Profile NobelClad’s customers can be divided into three tiers: the product end users (e.g., operators of chemical processing plants, and aluminum smelting plants), the engineering contractors that design and construct plants for end users, and the metal fabricators that manufacture the products or equipment that utilize NobelClad’s metal products.
  https://www.sec.gov/Archives/edgar/data/34067/000003406726000009/boom-20251231.htm

Buyers (they say they purchase it): Oklo Inc. (OKLO); ServiceTitan, Inc. (TTAN); AIRGAIN INC (AIRG); EMX Royalty Corp (reporting: terminated 2025-12-08 (15-12G 0001104659-25-119328); equity: delisted 2025-11-13 (25-NSE 0001143313-25-000088); former ticker EMX); DEEP FISSION, INC. (FISN); Elemental Royalty Corp (ELE); SOUTHERN COPPER CORP/ (SCCO); VISTA GOLD CORP (VGZ)

## MFC sensors, micro-valves, ceramics and UHP valves/fittings

Existing node in ai-chips chain; shared input

No suppliers found.


## Lasers, photodetectors, spectrometers and precision optics for the sensor heads

Standard industrial components. No scarcity found.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: MOCVD and ion beam deposition equipment for fabricating laser diodes and VCSELs
  > This includes micro-LED, laser diodes, edge emitting lasers and vertical cavity surface emitting lasers (“VCSELs”).
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05 [makes it]
  Checked: lasers and laser components
  > In the U.S., at its corporate headquarters and manufacturing facilities in Sugar Land, Texas, the Company primarily manufactures lasers and laser components as well as certain of its data center transceivers and performs research and development activities for laser component and optical module products and certain data center transceiver products.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: compound semiconductor substrates (e.g. InP, GaAs) used for chip-based lasers
  > ...cash paid for the land and buildings, cash on deposit in our name at local banks, the gross value of new and used equipment (including future equipment that might be used for indium phosphide and germanium substrates production), the deemed value for our customer list or the end user of our substrates, for example, the end users of 3 -D sensing VCSELs (vertical cavity surface emitting lasers), a deemed value for employment of local citizens, a deemed value for our proprietary process technology, other intellectual property, other intangibles and additional items of value.........................
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Cytek Biosciences, Inc. (CTKB) 15 hits, 10-Q filed 2026-11-04 [buys it]
  > (“Cytek” or the “Company”) is a leading cell analysis solutions company advancing the next generation of cell analysis tools with its novel technical approach of leveraging the full spectrum of fluorescence signatures from multiple lasers to distinguish fluorescent tags on single cells (“Full Spectrum Profiling ™ ” or “FSP ® ” technology).
  https://www.sec.gov/Archives/edgar/data/1831915/000162828026070259/ctkb-20260930.htm
- IPG PHOTONICS CORP (IPGP) 15 hits, 10-Q filed 2026-11-03 [makes it]
  Checked: fiber lasers and optical components
  > ...ber 2025-01-01 2025-09-30 0001111928 ipgp:AdvancedSolutionsMember 2026-07-01 2026-09-30 0001111928 ipgp:AdvancedSolutionsMember 2025-07-01 2025-09-30 0001111928 ipgp:AdvancedSolutionsMember 2026-01-01 2026-09-30 0001111928 ipgp:AdvancedSolutionsMember 2025-01-01 2025-09-30 0001111928 ipgp:AmplifiersLaserSystemsServicePartsAccessoriesMember ipgp:RevisionOfPriorPeriodReclassificationAdjustmentLasersAndComponentsMember 2025-07-01 2025-09-30 0001111928 ipgp:LasersAndComponentsMember srt:RevisionOfPriorPeriodReclassificationAdjustmentMember 2025-07-01 2025-09-30 0001111928 ipgp:AmplifiersLaserSyste...
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm
- [note kept private]
  > ...services and professional services from Orbit. We had no revenue during the three and nine months ended September 30, 2025. For additional information, refer to Notes 2 and 9 to the condensed consolidated financial statements included herein. Cost of Revenue Cost of revenue primarily consists of materials, direct labor, direct job costs and manufacturing overhead associated with the products and services sold by Lyocon and Orbit, as well as, historically, the cost of materials, overhead and employee compensation associated with the manufacturing of our high-powered lasers.........................
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- Lumentum Holdings Inc. (LITE) 14 hits, 10-K filed 2026-08-17 [makes it]
  Checked: lasers (ultrafast, fiber, solid-state) and optical chips
  > This includes optical modules, optical circuit switches, and industrial lasers such as short-pulse solid-state lasers and kilowatt-class fiber lasers.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- AEye, Inc. (LIDR) 12 hits, 10-Q filed 2026-11-06 [buys it]
  > In addition, the rapid build-out of data centers to support artificial intelligence workloads has substantially increased demand for semiconductors, memory, lasers, optical and photonic components, and other inputs that we and our contract manufacturers also require.
  https://www.sec.gov/Archives/edgar/data/1818644/000143774926035565/lidr20260930_10q.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [supplies inputs or tools]
  Checked: optical packaging and precision optical manufacturing services for OEMs, including sensors and lasers
  > The Company provides advanced optical packaging and precision optical, electro-mechanical and electronic manufacturing services to original equipment manufacturers of complex products, such as optical communication components, modules and sub-systems, automotive components, industrial lasers, medical devices and sensors.
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- Nautilus Biotechnology, Inc. (NAUT) 12 hits, 10-Q filed 2026-10-27 [buys it]
  > In connection with our Nautilus Voyager p latform, we may utilize long lead time instrument system components, such as cameras and lasers, and as a result, it may impact our ability to consistently source such components.
  https://www.sec.gov/Archives/edgar/data/1808805/000180880526000052/naut-20260930.htm
- NOVANTA INC (NOVT, NOVTU (type unknown)) 11 hits, 10-K filed 2026-02-23 [makes it]
  Checked: diode, DPSS and CO2 laser sources and light engines
  > Laser Sources Diode, Diode-pumped solid-state lasers and CO2 lasers.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm
- COHERENT CORP. (COHR) 9 hits, 10-Q filed 2026-11-04 [makes it]
  Checked: lasers, optics and optoelectronic components
  > This segment sells primarily into the industrial market, which includes lasers, systems, optics, components and materials for semiconductor and display capital equipment, precision manufacturing, life sciences, consumer electronics, scientific research and automotive and market applications.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm

Buyers (they say they purchase it): L3HARRIS TECHNOLOGIES, INC. /DE/ (LHX); COMCAST CORP (CMCSA, CCZ (type unknown)); Hesai Group (HSAI, HSIGF (type unknown)); SEMTECH CORP (SMTC); Bausch & Lomb Corp (BLCO); Quantinuum Inc. (QNT); Venus Concept Inc. (reporting: terminated 2026-02-09 (15-12G 0001140361-26-004292); equity: delisted 2026-01-30 (25 0001140361-26-002892); former ticker VERO); BOXABL Inc. (BXBL)

## Quartz fusion furnaces and glass-working lathes

No suppliers found.


## Micro-hole drilling and laser/EDM machines for showerheads

No suppliers found.


## Precision cast and machined pump rotors and housings

Screw and claw rotors need precision casting and grinding.

No suppliers found.


Buyers (they say they purchase it): AMPCO PITTSBURGH CORP (AP)

## Burners, plasma sources and ceramic/coated corrosion-resistant parts

Core parts of burn-wet and plasma abatement units.

- ASTEC INDUSTRIES INC (ASTE) 12 hits, 10-Q filed 2026-11-05 [unclear]
  > ...ushing the aggregate to application of the road surface. The Company's product portfolio includes both asphalt and concrete equipment. The Company also manufactures certain equipment and components unrelated to road construction, including equipment for the mining, quarrying, construction, demolition, land clearing, energy, hydro-electric and recycling industries and port and rail yard operators; industrial heat transfer equipment; commercial whole-tree pulpwood chippers; horizontal grinders; blower trucks; commercial and industrial burners; and combustion control systems.........................
  https://www.sec.gov/Archives/edgar/data/792987/000079298726000055/aste-20260930.htm
- Graham Holdings Co (GHC) 6 hits, 10-K filed 2026-02-25 [unclear]
  > 12 Forney Corporation Forney Corporation (Forney) is a global supplier of burners, igniters, dampers, and controls for combustion processes in electric utility and industrial applications.
  https://www.sec.gov/Archives/edgar/data/104889/000162828026011405/ghc-20251231.htm
- ClearSign Technologies Corp (CLIR) 5 hits, 10-K filed 2026-03-31 [unclear]
  > These current industry-standard air pollution control technologies include selective catalytic reduction devices (“SCRs”), low- and ultra-low NOx burners, external flue gas recirculation systems and other similar technologies.
  https://www.sec.gov/Archives/edgar/data/1434524/000110465926037699/clir-20251231x10k.htm

Buyers (they say they purchase it): Recon Technology, Ltd (RCON); Vistra Corp. (VST); ALBEMARLE CORP (ALB, ALB-PA (preferred)); FIDUS INVESTMENT Corp (FDUS); NIOCORP DEVELOPMENTS LTD (NB, NIOBW (type unknown)); PERUSAHAAN PERSEROAN PERSERO PT TELEKOMUNIKASI INDONESIA TBK (TLK); VISTA GOLD CORP (VGZ)

## Dry-bed adsorbent media for arsine and phosphine (metal-oxide based)

Consumed media that locks arsenic and phosphorus as solids.

- LG Display Co., Ltd. (LPL) 6 hits, 20-F filed 2026-04-28 [unclear]
  https://www.sec.gov/Archives/edgar/data/1290109/000119312526183413/lpl-20251231.htm

## Electric motors and drives for dry pumps

Standard industrial motors.

- Compass Diversified Holdings (CODI, CODI-PB (preferred), CODI-PA (preferred), CODI-PC (preferred)) 26 hits, 10-Q filed 2026-11-04 [makes it]
  Checked: electric motors, stators and rotors (Arnold/Ramco)
  > Arnold engineers solutions for and produces high performance permanent magnets (PMAG), stators, rotors and full electric motors (Ramco), precision foil products (Precision Thin Metals), and flexible magnets (Flexmag™) that are mission critical in motors, generators, sensors and other systems and components.
  https://www.sec.gov/Archives/edgar/data/1345126/000134512626000071/codi-20260930.htm
- TransDigm Group INC (TDG) 18 hits, 10-K filed 2026-11-10 [makes it]
  Checked: specialized AC/DC electric motors (aerospace grade)
  > Major product offerings include mechanical/electromechanical actuators and controls, ignition systems and engine technology, specialized pumps and valves, power conditioning devices, specialized AC/DC electric motors and generators, batteries and chargers, databus and power controls, advanced sensor products, switches and relay panels, high performance hoists, winches and lifting devices, cargo loading, handling and delivery systems, brazing alloys and specialty metal components, electronic components used in the generation, amplification, transmission and reception of microwave signals, and s...
  https://www.sec.gov/Archives/edgar/data/1260221/000126022126000077/tdg-20260930.htm
- MP Materials Corp. / DE (MP) 16 hits, 10-Q filed 2026-11-06 [supplies inputs or tools]
  Checked: rare earth elements for the magnets inside electric motors
  > Certain rare earth elements (“REE”) serve as critical inputs for the rare earth magnets inside the electric motors and generators powering carbon-reducing technologies such as hybrid and electric vehicles, advanced electronics, aerospace and defense systems, energy products, robotics and many other high-growth, advanced technologies.
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm
- Array Technologies, Inc. (ARRY) 15 hits, 10-Q filed 2026-11-09 [buys it]
  > Our product costs are affected by: (i) the underlying cost of raw materials, including steel and aluminum; (ii) component costs, including electric motors and gearboxes; (iii) technological innovation; and (iv) economies of scale and improvements in production processes and automation.
  https://www.sec.gov/Archives/edgar/data/1820721/000162828026072048/arry-20260930.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT (type unknown)) 14 hits, 10-K filed 2026-03-06 [only mentions it]
  > Companies holding patents or other intellectual property rights relating to batteries, electric motors or electronic power management systems may bring suits alleging infringement by our battery products of such rights or otherwise asserting their rights and seeking licenses.
  https://www.sec.gov/Archives/edgar/data/1899287/000189928726000015/ampx-20251231.htm
- Enovix Corp (ENVX, ENVXW (type unknown)) 14 hits, 10-Q filed 2026-11-13 [only mentions it]
  > Companies holding patents or other intellectual property rights relating to batteries, electric motors or electronic power management systems may bring suits alleging infringement of such rights or otherwise asserting their rights and seeking licenses.
  https://www.sec.gov/Archives/edgar/data/1828318/000182831826000072/envx-20261004.htm
- ALLIANCE RESOURCE PARTNERS LP (ARLP) 12 hits, 10-Q filed 2026-11-06 [only mentions it]
  > Infinitum is a Texas-based startup developer and manufacturer of electric motors featuring printed circuit board stators.
  https://www.sec.gov/Archives/edgar/data/1086600/000110465926123864/arlp-20260930x10q.htm
- FTC Solar, Inc. (FTCI) 12 hits, 10-Q filed 2026-11-04 [buys it]
  > Our product costs are affected by the underlying cost of raw materials procured by Alpha Steel and our other contract manufacturing partners, including steel and aluminum; component costs, including electric motors and gearboxes; technological innovation in manufacturing processes; and our ability to achieve economies of scale resulting in lower component costs.
  https://www.sec.gov/Archives/edgar/data/1828161/000119312526446333/ftci-20260930.htm
- MAGNA INTERNATIONAL INC (MGA) 12 hits, 40-F filed 2026-03-27 [unclear]
  https://www.sec.gov/Archives/edgar/data/749098/000119312526128771/d20215dex9911.pdf
- REGAL REXNORD CORP (RRX) 9 hits, 10-K filed 2026-02-20 [makes it]
  Checked: electric motors and air moving subsystems
  > The Company’s electric motors and air moving subsystems provide the power to create motion.
  https://www.sec.gov/Archives/edgar/data/82811/000008281126000054/rbc-20251231.htm
- EvoAir Holdings Inc. (EVOH) 8 hits, 10-K filed 2026-10-14 [only mentions it]
  > It also offers electronic components, mounting machines, welding equipment, PCs and tablets, projectors, batteries, electric motors, electronic components, electronic materials, semiconductors and LCD panels.
  https://www.sec.gov/Archives/edgar/data/1700844/000149315226046942/form10-k.htm
- Nikola Corp (reporting: terminated 2025-10-10 (15-15D 0001731289-25-000071); equity: delisted 2025-04-03 (25 0001731289-25-000026); former ticker NKLA) 7 hits, 10-K filed 2025-10-09 [buys it]
  > Nikola's Class 8 FCEV - Nikola Tre FCEV trucks use hydrogen fuel cells on-board to convert hydrogen into electricity supplying power to both the electric motors to propel the truck or to charge the high voltage battery.
  https://www.sec.gov/Archives/edgar/data/1731289/000173128925000065/nkla-20241231.htm
- Unusual Machines, Inc. (UMAC) 7 hits, 10-Q filed 2026-11-05 [only mentions it]
  > Rotor Lab is an Australian developer and manufacturer of electric motors and propulsion systems for unmanned aerial systems (“UAS”).
  https://www.sec.gov/Archives/edgar/data/1956955/000168316826008349/umac_i10q-093026.htm
- COLUMBUS MCKINNON CORP (CMCO) 6 hits, 10-K filed 2026-06-08 [buys it]
  > Raw Materials and Components Our principal raw material and component purchases (excluding the Kito Crosby Acquisition) aggregated to approximately $428,173,000 in fiscal 2026 (or 51% of Cost of products sold in fiscal 2026) and included steel, consisting of rod, wire, bar, structural, and other forms of steel; electric motors; bearings; gear reducers; castings; steel and aluminum enclosures and wire harnesses; electro-mechanical components; and standard variable drives.
  https://www.sec.gov/Archives/edgar/data/1005229/000100522926000022/cmco-20260331.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); AURA SYSTEMS INC (AUSI (type unknown); reporting: current (10-Q 2026-10-20, 0001213900-26-111064); equity security unresolved); Kingfish Holding Corp (reporting: current (10-Q 2026-08-14, 0001477932-26-005001); equity: delisted 2010-01-15 (8-K 0001165527-10-000043)); New Horizon Aircraft Ltd. (HOVR, HOVRW (warrant)); ASIA PACIFIC WIRE & CABLE CORP LTD (APWC); CEMENTOS PACASMAYO SAA (CPAC); DELTA AIR LINES, INC. (DAL); SPRUCE POWER HOLDING CORP (SPRU)

## Precision rotor grinding and machining centers

Needed to expand dry-pump rotor output.

- HURCO COMPANIES INC (HURC) 12 hits, 10-Q filed 2026-09-04 [makes it]
  Checked: CNC vertical machining centers and turning centers
  > ​ We design, manufacture, and sell computerized (i.e., Computer Numeric Control (“CNC”)) machine tools, consisting primarily of vertical machining centers (mills) and turning centers (lathes), to companies in the metal cutting industry through a worldwide sales, service, and distribution network.
  https://www.sec.gov/Archives/edgar/data/315374/000110465926105453/hurc-20260731x10q.htm
- TECHPRECISION CORP (TPCS) 7 hits, 10-K filed 2026-06-25 [buys it]
  > Our capabilities include 100+ ton crane capacity, 35 feet under hook, weld positioners up to 50-ton, 400+ approved weld procedures, multiple weld cells, stress relief ovens, blast rooms, and multiple precision machining centers.
  https://www.sec.gov/Archives/edgar/data/1328792/000110465926077758/tpcs-20260331x10k.htm
- Mingteng International Corp Inc. (MTEN) 6 hits, 20-F filed 2026-04-30 [buys it]
  > The new facility is equipped with multiple high-precision computer numerical control (CNC) machining centers, advanced electrical discharge machining and wire-cutting equipment, a 50-ton overhead crane, and a large-tonnage clamping system for die-casting molds.
  https://www.sec.gov/Archives/edgar/data/1948099/000121390026050226/ea0287175-20f_mingteng.htm
- GRAHAM CORP (GHM) 5 hits, 10-K filed 2026-06-08 [buys it]
  > • Investments in production capacity and capabilities at our Arvada, CO facility, including the addition of new CNC machining centers, a liquid nitrogen test stand, and supporting infrastructure to increase throughput and meet accelerating Space customer schedules.
  https://www.sec.gov/Archives/edgar/data/716314/000119312526260688/ghm-20260331.htm
- Huachen AI Parking Management Technology Holding Co., Ltd (HCAI) 1 hits, 20-F filed 2025-05-15 [buys it]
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

- [note kept private]
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- TRIMAS CORP (TRS) 5 hits, 10-K filed 2026-03-02 [makes it]
  Checked: large high-pressure forged steel seamless cylinders (Norris Cylinder)
  https://www.sec.gov/Archives/edgar/data/842633/000084263326000012/trs-20251231.htm
- NOV Inc. (NOV) 1 hits, 10-K filed 2024-02-14 [buys it]
  https://www.sec.gov/Archives/edgar/data/1021860/000095017024015145/nov-20231231.htm

Buyers (they say they purchase it): Equitrans Midstream Corp (reporting: terminated 2024-08-01 (15-12G 0001104659-24-084595); equity: delisted 2024-07-22 (25-NSE 0000876661-24-000595); former ticker ETRN; formerly EQTNP (type unknown))

## Vacuum distillation/sublimation and zone-purification equipment with clean inert-gas packaging

No suppliers found.


## PFPE pump oils and greases for corrosive service

No suppliers found.


## Pump assembly and helium-leak test equipment

- GRAHAM CORP (GHM) 2 hits, 10-Q filed 2024-08-07 [only mentions it]
  > Subsequent to the end of the quarter, we were awarded a contract to provide the cryogenic thermal conditioning pumps for engine startup on a space launch vehicle and a contract to provide the MK19 Air Turbine Pump assembly for the Columbia-class submarine, which is a new program for us.
  https://www.sec.gov/Archives/edgar/data/716314/000095017024092280/ghm-20240630.htm

Buyers (they say they purchase it): Greenland Technologies Holding Corp. (GTEC)

## High-pressure pumps, intensifiers and valves

Needed to reach 100-200 MPa.

- Consolidated Water Co. Ltd. (CWCO) 6 hits, 10-K filed 2026-03-16 [buys it]
  > ​ The high-pressure pumps at our Windsor and Blue Hills plants in The Bahamas are powered by diesel engines.
  https://www.sec.gov/Archives/edgar/data/928340/000110465926028587/cwco-20251231x10k.htm
- FORUM ENERGY TECHNOLOGIES, INC. (FET) 6 hits, 10-K filed 2026-02-27 [makes it]
  Checked: high-pressure pumps and flow equipment for pressure pumping
  > We provide a broad range of high-pressure pumps and flow equipment used by pressure pumping companies during stimulation (principally plug and perforation activity), intervention and flowback processes.
  https://www.sec.gov/Archives/edgar/data/1401257/000140125726000015/fet-20251231.htm
- Ingersoll Rand Inc. (IR) 6 hits, 10-K filed 2026-02-17 [makes it]
  Checked: high-pressure pumps for water, wastewater, industrial and chemical uses
  > Its high-pressure pumps are mainly focused on attractive end markets including water, wastewater, food and beverage, pharmaceuticals, general industrial, and chemicals.
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm
- Energy Recovery, Inc. (ERII) 3 hits, 10-K filed 2026-02-25 [makes it]
  Checked: high-pressure pumps, PX pressure exchangers and hydraulic turbochargers for desalination
  > This results in a more efficient process as the size of the high-pressure pumps are greatly reduced, no longer needed to be sized for full membrane feed flow, and are now re-sized for the permeate flow, thus reducing the energy usage by up to 60% , compared to a system without energy recovery devices.
  https://www.sec.gov/Archives/edgar/data/1421517/000142151726000022/erii-20251231.htm
- DENISON MINES CORP. (DNN) 2 hits, 40-F filed 2025-03-28 [buys it]
  > In 2017 and 2018, development of the re-tooled SABRE program continued with engineering of larger diameter mining pipes, procurement of high-pressure pumps and a tendering process to contract drilling equipment and labour for a further mining test.
  https://www.sec.gov/Archives/edgar/data/1063259/000110465925029414/dnn-20241231xex99d1.htm
- MAMMOTH ENERGY SERVICES, INC. (TUSK) 2 hits, 10-K filed 2025-03-07 [buys it]
  > All of our fracturing units and high-pressure pumps are manufactured to our specifications to enhance the performance and durability of our equipment and meet our customers’ needs.
  https://www.sec.gov/Archives/edgar/data/1679268/000167926825000009/tusk-20241231.htm
- MOSAIC CO (MOS) 1 hits, 10-K filed 2026-02-27 [buys it]
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/a2025esterhazysk1300tech.htm

Buyers (they say they purchase it): APEX Global Solutions Ltd (reporting: terminated 2026-07-27 (15-15D 0001213900-26-081632); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001213900-26-076923 (2026-07-10; a registration statement withdrawn), RW 0001213900-26-050734 (2026-05-01; a registration statement withdrawn), RW 0001213900-26-020412 (2026-02-25; a registration statement withdrawn); formerly APEX (type unknown))

## Heavy vessel fabrication and machining shops

Needed to build more presses.

- INNOVATE Corp. (VATE) 6 hits, 10-K filed 2026-03-26 [makes it]
  Checked: pressure vessels, tank and vessel fabrication (DBMG/Aitken, GrayWolf)
  > ...s at a national level; • Specialty construction solutions for processing markets: Customers in the pulp and paper, metals, mining and minerals, oil and gas and petrochemical markets utilize GrayWolf’s specialized solutions including plant maintenance, process piping, equipment setting, and tank and vessel fabrication and erection that are catered to the needs and specifications of the customer’s industry; • Turnarounds, tank construction, and piping services: GrayWolf offers services including plant maintenance, specialty welding, piping systems, and tanks and vessels construction to the power...
  https://www.sec.gov/Archives/edgar/data/1006837/000100683726000014/vate-20251231.htm

Buyers (they say they purchase it): ARGAN INC (AGX)

## Fused-quartz liners and ampoules

Liner inside the pressure vessel

No suppliers found.


## Heavy forging presses, welding and certified-vessel fabrication

Needed to expand vessel output; makers not identified

- NUSCALE POWER Corp (SMR) 3 hits, 10-Q filed 2026-11-05 [buys it]
  > This LLM from Doosan includes raw materials required for heavy forging, steam generator tubes and weld material, as well as manufacturing costs to melt, apply heat treatment and machine the raw materials.
  https://www.sec.gov/Archives/edgar/data/1822966/000182296626000091/smr-20260930.htm

## Lithium niobate on insulator (LNOI) wafers

Starting substrate for TFLN modulators

- Qorvo, Inc. (reporting: terminated 2026-10-15 (15-12G 0001104659-26-116241); equity: delisted 2026-10-05 (25-NSE 0001354457-26-000942); former ticker QRVO) 6 hits, 10-K filed 2026-05-08 [buys it]
  > In our acoustic filter manufacturing operations, raw materials include silicon, lithium niobate and lithium tantalate.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- Aeluma, Inc. (ALMU) 2 hits, 10-K filed 2026-09-16 [only mentions it]
  > Competing nonlinear photonic material systems include lithium niobate, aluminum nitride, barium titanate, and other emerging materials.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- [note kept private]
  > Our operations include wafer fabrication (lithium niobate and quartz), device design and production, fiber optic module and subsystem design and manufacture, and PIC-based and QMEMS-based component design and manufacture.
  https://www.sec.gov/Archives/edgar/data/808326/000080832623000031/emkr-20230930.htm
- Quantum Computing Inc. (QUBT) 2 hits, 10-Q filed 2026-11-09 [buys it]
  > NHanced strengthens QCi’s production infrastructure for nanophotonics and thin-film lithium niobate (“TFLN”) technologies while increasing production capacity, operational flexibility and U.S.-based manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [only mentions it]
  > On July 29, 2025, Old Xanadu and HyperLight Corporation announced research relating to thin-film lithium niobate photonic chips, demonstrating waveguide losses below 2 dB/m.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Lightwave Logic, Inc. (LWLG) 1 hits, 10-K filed 2026-03-20 [only mentions it]
  > Thin-Film Lithium Niobate (TFLN) Thin-film lithium niobate technologies leverage the electro-optic properties of crystalline materials to achieve high-speed modulation.
  https://www.sec.gov/Archives/edgar/data/1325964/000107997326000348/lwlg_10k-123125.htm
- Lumentum Holdings Inc. (LITE) 1 hits, 10-Q filed 2024-02-08 [only mentions it]
  > For example, in the fiscal year 2019, we completed the divestiture of our Datacom module business in Japan, and in fiscal year 2020 we sold the assets associated with certain Lithium Niobate product lines manufactured by our San Donato, Italy site.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828024003796/lite-20231230.htm

## LN dry-etch, ion-slicing and wafer-bonding tools

Needed to expand TFLN fabs

No suppliers found.


## SiGe BiCMOS wafer foundry (high-speed analog)

All high-speed TIAs/drivers are fabbed here.

- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [makes it]
  Checked: SiGe BiCMOS wafer foundry services
  > ...providing our customers with high-value, high quality, wafer foundry services. We use standard analog CMOS process technology, as well as specialized specific technologies including CMOS image sensors, non-imaging sensors, micro-electromechanical systems (MEMS), wireless antenna switch Silicon-on-Insulator (SOI), mixed-signal, radio frequency CMOS (RFCMOS), bipolar CMOS (BiCMOS), silicon-germanium BiCMOS (SiGe BiCMOS or SiGe), silicon photonics (SiPho), including silicon and advanced low-loss silicon nitride waveguides, high voltage CMOS, and power management technologies.........................
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm

## Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver

CMOS TIAs/drivers integrated into DSPs.

- EVERSPIN TECHNOLOGIES INC. (MRAM) 6 hits, 10-K filed 2026-03-04 [only mentions it]
  > STT-MRAM enabled scaling of our Toggle MRAM products to higher densities on advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1438423/000162828026014733/mram-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF (type unknown)) 6 hits, 20-F filed 2026-04-16 [makes it]
  Checked: 7nm-and-below and mainstream CMOS foundry wafers
  > He joined us in 1994 and has been involved continuously in the development and manufacturing of advanced CMOS technologies in both Operations and Research & Development.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [unclear]
  > If our potential or existing customers choose to design their products in a manner whereby the percentage of digital content in specialty designs increases significantly and requires these advanced CMOS processes, our business may be negatively impacted.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Atomera Inc (ATOM) 3 hits, 10-K filed 2026-02-24 [supplies inputs or tools]
  Checked: MST epitaxial materials technology licensed for advanced CMOS processes
  > To date, applications of our MST technology have primarily been for power devices, RFSOI devices and advanced CMOS integrated circuits including logic and memory.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316826001291/atomera_i10k-123125.htm
- Marvell Technology, Inc. (MRVL) 3 hits, 10-K filed 2026-03-11 [buys it]
  > Our portfolio of products is based on foundational intellectual property on leading edge Advanced CMOS processes in 5nm, 3nm, 2nm and 1.4nm (A14 node).
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- MAXLINEAR, INC (MXL) 2 hits, 10-K filed 2026-01-29 [buys it]
  > These transitions are possible, in large part, owing to the innovations in semiconductor design, incorporating high-speed digital signal processing together with broadband analog and mixed signal circuits in advanced CMOS process nodes.
  https://www.sec.gov/Archives/edgar/data/1288469/000128846926000011/mxl-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2026-04-30 [makes it]
  Checked: 28nm/22nm CMOS foundry wafers
  > Hu worked at Texas Instruments for 18 years in roles including advanced CMOS R&D and external technology development and manufacturing.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- SEALSQ Corp (LAES) 1 hits, 20-F filed 2026-03-31 [buys it]
  > As announced in October 2025, IC’Alps is actively designing a state-of-the-art post-quantum cryptography (PQC) platform targeting advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1951222/000110465926037706/laes-20251231x20f.htm
- Wisekey International Holding S.A. (WQEY, WSKEF (type unknown)) 1 hits, 20-F filed 2026-04-30 [buys it]
  > As announced in October 2025, IC’Alps is actively designing a state-of-the-art post-quantum cryptography (PQC) platform targeting advanced CMOS nodes.
  https://www.sec.gov/Archives/edgar/data/1738699/000110465926053033/tmb-20251231x20f.htm

## High-frequency wafer probe and test equipment (>50 GHz)

Known-good-die testing of 200G/lane analog parts.

- AMKOR TECHNOLOGY, INC. (AMKR) 9 hits, 10-Q filed 2026-10-27 [buys it]
  > We provide turnkey solutions that include package design, wafer bump, wafer probe, wafer back-grind, packaging, burn-in, system level and final test and drop shipment services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- ANALOG DEVICES INC (ADI) 6 hits, 10-K filed 2026-11-24 [buys it]
  > Cavite, Philippines Wafer probe and testing, warehouse, engineering and administrative offices 1,486,000 sq.
  https://www.sec.gov/Archives/edgar/data/6281/000000628126000089/adi-20261031.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > Wafer Probe Each individual die is electrically tested, or probed, for defects.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- INTEST CORP (INTT) 6 hits, 10-K filed 2026-03-12 [unclear]
  > This testing step has several names, including “ front-end test ,” “ wafer test ,” “ wafer probe ” or “ wafer sort .” In front-end testing, an electronic handling device known as a wafer prober automatically positions the wafer under a probe card that is electronically connected to a “test head,” which connects electrically to a test system.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000012/intt-20251231.htm
- LITTELFUSE INC /DE (LFUS) 6 hits, 10-K filed 2026-02-19 [buys it]
  > In addition, the Company fabricates semiconductor wafers for certain applications and maintains in-house capability for epitaxy fabrication, die attach, and wafer probe testing.
  https://www.sec.gov/Archives/edgar/data/889331/000162828026009585/lfus-20251227.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [buys it]
  > We also derive a small portion of our operating revenues from wafer probe services that we perform internally as well as mask tooling services and assembly and test services that we subcontract to other companies.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- MICROCHIP TECHNOLOGY INC (MCHP, MCHPP (preferred)) 5 hits, 10-K filed 2026-05-21 [buys it]
  > Manufacturing Our manufacturing operations include wafer fabrication, wafer probe, assembly, test and systems builds.
  https://www.sec.gov/Archives/edgar/data/827054/000082705426000016/mchp-20260331.htm
- AEHR TEST SYSTEMS (AEHR) 3 hits, 10-K filed 2026-07-27 [unclear]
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

| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | [note kept private] | New to engine |
|---|---|---|---|---|---|---|---|
| COHERENT CORP. | COHR | 23 | 12 | 80 | $7.1B | n/a | no |
| AXT INC | AXTI | 19 | 11 | 282 | $88.3M | n/a | no |
| Lumentum Holdings Inc. | LITE | 15 | 5 | 64 | $3.0B | n/a | no |
| VEECO INSTRUMENTS INC | VECO | 14 | 10 | 125 | $664.3M | n/a | no |
| ENTEGRIS INC | ENTG | 12 | 3 | 20 | $3.2B | n/a | no |
| ASE Technology Holding Co., Ltd. | ASX | 11 | 5 | 66 | $20.6B | n/a | no |
| Broadcom | AVGO | 10 | 1 | 18 | $63.9B | n/a | no |
| Shin-Etsu Chemical | SHECF (type unknown), TSE:4063, Tokyo Stock Exchange:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line | 10 | 0 | 0 | n/a | n/a | no |
| Sumitomo Electric Industries | TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company) | 10 | 0 | 0 | n/a | n/a | no |
| Tower Semiconductor | TSEM | 9 | 2 | 26 | $1.6B | n/a | no |
| FORMFACTOR INC | FORM | 8 | 5 | 44 | $785.0M | n/a | no |
| AEHR TEST SYSTEMS | AEHR | 8 | 6 | 41 | $50.0M | n/a | no |
| PVA TePla | XETRA:TPE, Xetra:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 8 | 0 | 0 | n/a | n/a | no |
| Tokai Carbon Co., Ltd. | TSE:5301; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 8 | 0 | 0 | n/a | n/a | no |
| Toyo Tanso Co., Ltd. | TSE:5310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 8 | 0 | 0 | n/a | n/a | no |
| Marvell Technology, Inc. | MRVL | 7 | 2 | 12 | $8.2B | n/a | no |
| AMKOR TECHNOLOGY, INC. | AMKR | 7 | 4 | 57 | $6.7B | n/a | no |
| APPLIED OPTOELECTRONICS, INC. | AAOI | 7 | 2 | 24 | $455.7M | n/a | no |
| CVD Equipment Corp | CVV | 7 | 1 | 24 | $25.8M | n/a | no |
| Furukawa Electric | TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 7 | 0 | 0 | n/a | n/a | no |
| Indium Corporation | - | 7 | 0 | 0 | n/a | n/a | no |
| SGL Carbon SE | XETRA:SGL, Xetra:SGL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 7 | 0 | 0 | n/a | n/a | no |
| Xanadu Quantum Technologies Ltd | XNDU | 7 | 0 | 14 | n/a | n/a | yes |
| Corning Incorporated | GLW | 6 | 2 | 18 | $15.6B | n/a | no |
| STMicroelectronics N.V. | STM, STMEF (type unknown) | 6 | 2 | 30 | $11.8B | n/a | no |
| GlobalFoundries | GFS | 6 | 2 | 30 | $6.8B | n/a | no |
| MACOM Technology Solutions | MTSI | 6 | 1 | 8 | $1.3B | n/a | no |
| IPG PHOTONICS CORP | IPGP | 6 | 1 | 36 | $1.0B | n/a | no |
| Aeluma, Inc. | ALMU | 6 | 1 | 14 | $4.5M | n/a | yes |
| Lightwave Logic, Inc. | LWLG | 6 | 4 | 17 | $236,855 | n/a | yes |
| ASML HOLDING NV | ASML, ASMLF (type unknown) | 6 | 1 | 22 | n/a | n/a | no |
| Accelink Technologies | SZSE:002281; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 6 | 0 | 0 | n/a | n/a | no |
| Fangda Carbon New Material | SSE:600516; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 6 | 0 | 0 | n/a | n/a | no |
| Mersen S.A. | Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 6 | 0 | 0 | n/a | n/a | no |
| Momentive Technologies | - | 6 | 0 | 0 | n/a | n/a | no |
| MICRON TECHNOLOGY INC | MU | 5 | 0 | 42 | $133.2B | n/a | no |
| Intel | INTC | 5 | 0 | 12 | $52.9B | n/a | no |
| UMC | UMC, TWSE:2303 | 5 | 1 | 10 | $7.1B | n/a | no |
| Credo Technology Group Holding Ltd | CRDO | 5 | 2 | 9 | $1.3B | n/a | no |
| JX Advanced Metals | TSE:5016; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JX Advanced Metals Corporation/ADR (CIK 2065485); not verified as this company) | 5 | 0 | 0 | n/a | n/a | no |
| TSMC (COUPE) | TSM, TSMWF (type unknown), TWSE:2330 | 4 | 1 | 6 | $88.3B | n/a | no |
| Fabrinet | FN | 4 | 2 | 51 | $4.6B | n/a | no |
| Kennametal (Sintec Ceramics, PBN components) | KMT | 4 | 0 | 12 | $2.4B | n/a | no |
| ONTO INNOVATION INC. | ONTO | 4 | 2 | 22 | $1.0B | n/a | yes |
| PHOTRONICS INC | PLAB | 4 | 2 | 17 | $849.3M | n/a | yes |
| Himax Technologies, Inc. | HIMX | 4 | 2 | 5 | $685.2M | n/a | no |
| MaxLinear, Inc. | MXL | 4 | 0 | 12 | $467.6M | n/a | no |
| SITIME Corp | SITM | 4 | 0 | 60 | $326.7M | n/a | yes |
| INTEST CORP | INTT | 4 | 2 | 22 | $113.8M | n/a | yes |
| AMTECH SYSTEMS INC | ASYS | 4 | 2 | 43 | $85.7M | n/a | yes |
| LIGHTPATH TECHNOLOGIES INC | LPTH | 4 | 1 | 14 | $71.7M | n/a | no |
| DOWA Holdings (Dowa Metals & Mining) | TSE:5714; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Dongfang Tanso (Dongfang Carbon) | Beijing Stock Exchange:832175, BSE:832175; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Ibiden Co., Ltd. | TSE:4062; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Ibiden Co., Ltd./ADR (CIK 1654508); not verified as this company) | 4 | 0 | 0 | n/a | n/a | no |
| Kobe Steel (Kobelco) | TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Electric | TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Nippon Chemical Industrial | TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Nouveau Monde Graphite Inc. | NMG | 4 | 0 | 4 | n/a | n/a | yes |
| Vital Materials (先导) | - | 4 | 0 | 0 | n/a | n/a | no |
| JABIL INC | JBL | 3 | 0 | 12 | $36.0B | n/a | no |
| LAM RESEARCH CORP | LRCX | 3 | 3 | 27 | $23.2B | n/a | no |
| Ingersoll Rand Inc. | IR | 3 | 3 | 26 | $7.7B | n/a | yes |
| AGILENT TECHNOLOGIES, INC. | A | 3 | 3 | 29 | $6.9B | n/a | no |
| CADENCE DESIGN SYSTEMS INC | CDNS | 3 | 3 | 15 | $5.3B | n/a | yes |
| Qorvo, Inc. | reporting: terminated 2026-10-15 (15-12G 0001104659-26-116241); equity: delisted 2026-10-05 (25-NSE 0001354457-26-000942); former ticker QRVO | 3 | 0 | 18 | $3.7B | n/a | yes |
| Ultra Clean Holdings, Inc. | UCTT | 3 | 1 | 24 | $2.1B | n/a | no |
| Kulicke & Soffa | KLIC | 3 | 2 | 13 | $1.2B | n/a | no |
| GRAHAM CORP | GHM | 3 | 0 | 15 | $245.3M | n/a | yes |
| EMCORE Corp | reporting: terminated 2025-03-11 (15-12G 0001104659-25-022547); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000150); former ticker EMKR | 3 | 0 | 6 | $85.9M | n/a | no |
| Akoustis Technologies, Inc. | reporting: reports not current (latest periodic report 10-Q 2024-11-14, 0001213900-24-097800; more than 15 months old); equity: delisted 2025-06-06 (25-NSE 0001354457-25-000512); former ticker AKTS | 3 | 0 | 11 | $27.4M | n/a | yes |
| SCI Engineered Materials, Inc. | SCIA | 3 | 0 | 23 | $19.6M | n/a | no |
| POET TECHNOLOGIES INC. | POET | 3 | 1 | 4 | $1.1M | n/a | no |
| Quantum Computing Inc. (LSI photonic foundry) | QUBT | 3 | 0 | 4 | $682,000 | n/a | no |
| 5N Plus | TSX:VNP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Advantest | [note kept private] | 3 | 0 | 0 | n/a | n/a | no |
| Aixtron | Xetra:AIXA, XETRA:AIXA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Eoptolink | SZSE ChiNext:300502, SZSE:300502; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Fujikura Ltd. | TSE:5803; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Fujikura Ltd/ADR (CIK 2043424); not verified as this company) | 3 | 0 | 0 | n/a | n/a | no |
| Jiangsu Nata Opto-electronic Material | SZSE ChiNext:300346; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Korea Zinc Co., Ltd. | KRX:010130; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Suzhou TFC Optical Communication (T&S) | SZSE ChiNext:300394; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| ULVAC, Inc. | Tokyo Stock Exchange:6728, TSE:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Umicore | Euronext Brussels:UMI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| WESTWATER RESOURCES, INC. | WWR | 3 | 0 | 3 | $0 | n/a | yes |
| Xiamen Innovacera Advanced Materials | - | 3 | 0 | 0 | n/a | n/a | no |
| Zentek Ltd. | ZTEKF | 3 | 0 | 12 | n/a | n/a | yes |
| Google (Alphabet) | GOOGL, GOOG, GOOGM (preferred), GOOGN (type unknown) | 2 | 0 | 0 | $402.8B | n/a | no |
| PETROBRAS - PETROLEO BRASILEIRO SA | PBR, PBR-A (type unknown) | 2 | 0 | 4 | $150.9B | n/a | yes |
| Phillips 66 | PSX | 2 | 0 | 3 | $132.4B | n/a | no |
| ArcelorMittal | MT, AMSYF (type unknown), ARCXF (type unknown) | 2 | 1 | 10 | $68.7B | n/a | yes |
| APPLIED MATERIALS INC /DE | AMAT | 2 | 2 | 26 | $28.4B | n/a | no |
| Analog Devices | ADI | 2 | 0 | 6 | $15.2B | n/a | no |
| KLA CORP | KLAC | 2 | 2 | 27 | $13.6B | n/a | no |
| Celestica | CLS | 2 | 0 | 0 | $12.4B | n/a | no |
| TENARIS SA | TS, TNRSF (type unknown) | 2 | 0 | 12 | $12.0B | n/a | yes |
| CF Industries Holdings, Inc. | CF | 2 | 0 | 23 | $7.1B | n/a | yes |
| Chemours Co | CC | 2 | 0 | 12 | $5.8B | n/a | no |
| Albemarle | ALB, ALB-PA (preferred) | 2 | 0 | 0 | $5.1B | n/a | no |
| MKS Instruments (Newport / ILX Lightwave) | MKSI | 2 | 0 | 0 | $3.9B | n/a | no |
| IDEX CORP /DE/ | IEX | 2 | 2 | 12 | $3.5B | n/a | yes |
| Teradyne (Quantifi Photonics) | TER | 2 | 0 | 4 | $3.2B | n/a | no |
| Belden Inc. | BDC | 2 | 0 | 6 | $2.7B | n/a | no |
| Ferroglobe PLC | GSM | 2 | 0 | 12 | $1.7B | n/a | yes |
| INNOVATE Corp. | VATE | 2 | 2 | 12 | $1.2B | n/a | yes |
| ADTRAN Holdings, Inc. | ADTN | 2 | 0 | 8 | $1.1B | n/a | yes |
| Semtech Corporation | SMTC | 2 | 0 | 0 | $1.0B | n/a | no |
| ICHOR HOLDINGS, LTD. | ICHR | 2 | 1 | 2 | $947.7M | n/a | no |
| FORUM ENERGY TECHNOLOGIES, INC. | FET | 2 | 2 | 12 | $791.5M | n/a | yes |
| ALLIENT INC | ALNT | 2 | 0 | 12 | $554.5M | n/a | yes |
| Cohu | COHU | 2 | 1 | 2 | $453.0M | n/a | no |
| POWER INTEGRATIONS INC | POWI | 2 | 0 | 22 | $443.5M | n/a | yes |
| SkyWater Technology | reporting: terminated 2026-08-10 (15-12G 0000950142-26-002290); equity: delisted 2026-07-31 (25-NSE 0001354457-26-000745); former ticker SKYT | 2 | 0 | 3 | $442.1M | n/a | no |
| MAGNACHIP SEMICONDUCTOR Corp | MX | 2 | 0 | 30 | $178.9M | n/a | yes |
| Ouster, Inc. | OUST | 2 | 0 | 12 | $169.4M | n/a | yes |
| Optical Cable Corporation | OCC | 2 | 0 | 18 | $73.0M | n/a | no |
| Ambiq Micro, Inc. | AMBQ | 2 | 0 | 18 | $72.5M | n/a | yes |
| TRIO-TECH INTERNATIONAL | TRT | 2 | 2 | 21 | $62.6M | n/a | yes |
| EVERSPIN TECHNOLOGIES INC | MRAM | 2 | 0 | 18 | $55.2M | n/a | yes |
| E-Power Inc. | EPOW | 2 | 0 | 4 | $46.4M | n/a | yes |
| SYNTEC OPTICS HOLDINGS, INC. | OPTX, OPTXW (type unknown) | 2 | 1 | 24 | $28.1M | n/a | yes |
| Wisekey International Holding S.A. | WQEY, WSKEF (type unknown) | 2 | 0 | 3 | $19.3M | n/a | yes |
| SEALSQ Corp | LAES | 2 | 0 | 3 | $18.3M | n/a | yes |
| NOVONIX Ltd | NVX, NVNXF (type unknown) | 2 | 0 | 12 | $8.1M | n/a | yes |
| META MATERIALS INC. | reporting: reports not current (latest periodic report 10-Q 2024-05-13, 0000950170-24-058713; more than 15 months old); equity: delisted 2024-09-20 (25-NSE 0001354457-24-000709); former ticker MMAT; formerly MMATQ (type unknown) | 2 | 0 | 2 | $8.0M | n/a | yes |
| Atomera Inc | ATOM | 2 | 1 | 4 | $65,000 | n/a | yes |
| Acme furnace (marketplace listing: 'BN coating boron nitride deposition furnace') | - | 2 | 0 | 0 | n/a | n/a | no |
| Air Liquide | Euronext Paris:AI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Bay Carbon / Americarb / Calcarb | - | 2 | 0 | 0 | n/a | n/a | no |
| Busch Group (incl. Pfeiffer Vacuum Technology) | - | 2 | 0 | 0 | n/a | n/a | no |
| CG Material | - | 2 | 0 | 0 | n/a | n/a | no |
| Centorr Vacuum Industries (AMETEK) | - | 2 | 0 | 0 | n/a | n/a | no |
| Chinese refiners (Feinan Resources, Yunnan Chihong Zinc and Germanium, Zhuzhou Smelter and others) | - | 2 | 0 | 0 | n/a | n/a | no |
| Chroma ATE | TWSE:2360; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| DENISON MINES CORP. | DNN | 2 | 0 | 7 | n/a | n/a | yes |
| DiCon Fiberoptics | - | 2 | 0 | 0 | n/a | n/a | no |
| Ebara Corporation | Tokyo Stock Exchange:6361, TSE:6361; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| FOCI Fiber Optic Communications | TPEx:3363; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Ferrotec Holdings | TSE:6890; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| FiberHome Telecommunication Technologies | SSE:600498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Focuslight Technologies (炬光科技) | SSE STAR:688167; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Freiberger Compound Materials | - | 2 | 0 | 0 | n/a | n/a | no |
| Fujian Castech Crystals (Fuzhou Fujing) | SZSE:002222; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Fujikin | TSE:6405; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| GCS Holdings (環宇-KY) | TPEx:4991; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| GRANOPT | - | 2 | 0 | 0 | n/a | n/a | no |
| GST (Global Standard Technology) | KOSDAQ:083450; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Graphene & Solar Technologies Ltd | GSTX | 2 | 2 | 2 | $0 | n/a | yes |
| Hengtong Optic-Electric | SSE:600487; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Heraeus (Heraeus Conamic) | - | 2 | 0 | 0 | n/a | n/a | no |
| Hisense Broadband | parent SSE:600060 | 2 | 0 | 0 | n/a | n/a | no |
| Horiba (STEC) | TSE:6856; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Horiba, Ltd./ADR (CIK 2088827); not verified as this company) | 2 | 0 | 0 | n/a | n/a | no |
| IntelliEPI (英特磊) | TPEx:4971; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Kashiyama Industries | - | 2 | 0 | 0 | n/a | n/a | no |
| LandMark Optoelectronics (聯亞光電) | TPEx:3081; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| LuxNet Corporation (華星光通) | TPEx:4979; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Merck KGaA / EMD Electronics | XETRA:MRK | 2 | 0 | 0 | n/a | n/a | no |
| Mitsui Mining & Smelting | TSE:5706; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Morgan Advanced Materials | LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Nippon Sanso Holdings (Taiyo Nippon Sanso / Matheson) | TSE:4091; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Nouryon | - | 2 | 0 | 0 | n/a | n/a | no |
| Nuburu, Inc. | BURU, BURUW (type unknown) | 2 | 0 | 23 | $0 | n/a | yes |
| Oxford Instruments (Plasma Technology) | LSE:OXIG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| PPM Pure Metals | - | 2 | 0 | 0 | n/a | n/a | no |
| Polatis (HUBER+SUHNER) | parent SIX:HUBN | 2 | 0 | 0 | n/a | n/a | no |
| Prysmian S.p.A. | PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line | 2 | 0 | 0 | n/a | n/a | no |
| Quintus Technologies | - | 2 | 0 | 0 | n/a | n/a | no |
| Riber | Euronext Growth Paris:RIB; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| RoboTechnik (ficonTEC) | SZSE ChiNext:300757; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Sanan Optoelectronics | SSE:600703; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology / Schunk Xycarb | - | 2 | 0 | 0 | n/a | n/a | no |
| Semicorex | - | 2 | 0 | 0 | n/a | n/a | no |
| Senko Advanced Components | - | 2 | 0 | 0 | n/a | n/a | no |
| Sterlite Technologies | NSE:STLTECH; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Sumitomo Chemical | TSE:4005; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Sumitomo Electric | TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company) | 2 | 0 | 0 | n/a | n/a | no |
| Tosoh Corp (Tosoh Quartz) | TSE:4042; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| US Conec | - | 2 | 0 | 0 | n/a | n/a | no |
| Visual Photonics Epitaxy (全新) | TWSE:2455; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| WIN Semiconductors | TPEx:3105; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Xiamen Innovacera | - | 2 | 0 | 0 | n/a | n/a | no |
| Yangtze Optical Fibre and Cable (YOFC) | SSE:601869, HKEX:6869; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Yuanjie Semiconductor Technology (源杰科技) | SSE STAR:688498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Yunnan Germanium (Yunnan Xinyao Semiconductor Materials) | Shenzhen Stock Exchange:002428, SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Zhongji Innolight | SZSE ChiNext:300308, SZSE:300308; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Zhongji Innolight Co., Ltd./ADR (CIK 2150915); not verified as this company) | 2 | 0 | 0 | n/a | n/a | no |
| Zhongtian Technology (ZTT) | SSE:600522; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| NVIDIA | NVDA | 1 | 0 | 0 | $215.9B | n/a | no |
| MEXICAN PETROLEUM | reporting: current (20-F 2026-04-30, 0000932782-26-000006); equity: not listed (no ticker in SEC company_tickers_exchange.json) | 1 | 0 | 5 | $82.5B | n/a | yes |
| Rio Tinto with Indium Corporation (Quebec gallium pilot) | RIO, RTPPF (type unknown) | 1 | 0 | 0 | $57.6B | n/a | no |
| Thermo Fisher Scientific | TMO | 1 | 0 | 0 | $44.6B | n/a | no |
| QUALCOMM INC/DE | QCOM | 1 | 0 | 15 | $43.1B | n/a | yes |
| MAGNA INTERNATIONAL INC | MGA | 1 | 0 | 12 | $42.0B | n/a | yes |
| Linde plc | LIN | 1 | 0 | 0 | $34.0B | n/a | no |
| Baker Hughes (Panametrics) | BKR | 1 | 0 | 0 | $27.7B | n/a | no |
| HF Sinclair Corp | DINO | 1 | 0 | 8 | $26.9B | n/a | yes |
| Danaher (SCIEX mass spectrometry) | DHR | 1 | 0 | 0 | $24.6B | n/a | no |
| Amphenol Corporation | APH | 1 | 0 | 0 | $23.1B | n/a | no |
| Parker Hannifin | PH | 1 | 0 | 0 | $21.5B | n/a | no |
| TEXAS INSTRUMENTS INC | TXN | 1 | 0 | 11 | $17.7B | n/a | no |
| LG Display Co., Ltd. | LPL | 1 | 0 | 6 | $17.2B | n/a | yes |
| Sanmina Corporation | SANM | 1 | 0 | 0 | $14.5B | n/a | no |
| Alcoa Corp | AA | 1 | 0 | 6 | $12.8B | n/a | no |
| NXP Semiconductors N.V. | NXPI | 1 | 0 | 6 | $12.3B | n/a | no |
| MOSAIC CO | MOS | 1 | 0 | 1 | $12.1B | n/a | yes |
| Delek US Holdings, Inc. | DK | 1 | 0 | 6 | $10.7B | n/a | yes |
| TransDigm Group INC | TDG | 1 | 1 | 18 | $10.6B | n/a | yes |
| JinkoSolar Holding Co., Ltd. | JKS | 1 | 0 | 3 | $9.4B | n/a | yes |
| NOV Inc. | NOV | 1 | 0 | 1 | $8.7B | n/a | yes |
| ELBIT SYSTEMS LTD | ESLT | 1 | 0 | 6 | $7.9B | n/a | yes |
| PAR PACIFIC HOLDINGS, INC. | PARR | 1 | 0 | 3 | $7.5B | n/a | yes |
| AMETEK (Model 5900UHP trace moisture analyzer) | AME | 1 | 0 | 0 | $7.4B | n/a | no |
| ICL Group Ltd. | ICL | 1 | 0 | 6 | $7.2B | n/a | yes |
| OLIN Corp | OLN | 1 | 0 | 6 | $6.8B | n/a | yes |
| REGAL REXNORD CORP | RRX | 1 | 1 | 9 | $5.9B | n/a | yes |
| Canadian Solar Inc. | CSIQ | 1 | 0 | 5 | $5.6B | n/a | yes |
| ZEBRA TECHNOLOGIES CORP | ZBRA | 1 | 1 | 3 | $5.4B | n/a | yes |
| Keysight Technologies | KEYS | 1 | 0 | 0 | $5.4B | n/a | no |
| Graham Holdings Co | GHC | 1 | 0 | 6 | $4.9B | n/a | yes |
| Qnity Electronics, Inc. | Q | 1 | 1 | 1 | $4.8B | n/a | yes |
| MICROCHIP TECHNOLOGY INC | MCHP, MCHPP (preferred) | 1 | 0 | 5 | $4.7B | n/a | yes |
| CHART INDUSTRIES INC | reporting: terminated 2026-07-29 (15-12G 0001193125-26-322203); equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS; formerly GTLS-PB (type unknown) | 1 | 1 | 6 | $4.3B | n/a | yes |
| Calumet Specialty Products Partners, L.P. | reporting: terminated 2024-08-01 (15-12G 0001193125-24-191642); equity: delisted 2024-07-10 (8-K 0001193125-24-177303); former ticker CLMT; now CIK 2013745, CLMT (verified: successor issuer: 8-K12B 0001193125-24-177313 (2024-07-10); equity: CLMT typed common on the cover page of 10-Q 0002013745-26-000036) | 1 | 0 | 2 | $4.2B | n/a | yes |
| MUELLER INDUSTRIES INC | MLI | 1 | 1 | 12 | $4.2B | n/a | yes |
| Donaldson Company | DCI | 1 | 0 | 0 | $3.9B | n/a | no |
| SMITH A O CORP | AOS | 1 | 0 | 4 | $3.8B | n/a | yes |
| BRUKER CORP | BRKR, BRKRP (preferred) | 1 | 0 | 4 | $3.4B | n/a | no |
| BWX Technologies, Inc. | BWXT | 1 | 1 | 28 | $3.2B | n/a | yes |
| Vishay Intertechnology (Specialty Thin Film) | VSH | 1 | 0 | 0 | $3.1B | n/a | no |
| Nexa Resources S.A. | NEXA | 1 | 0 | 6 | $3.0B | n/a | yes |
| Enerflex Ltd. | EFXT | 1 | 1 | 4 | $2.6B | n/a | yes |
| Element Solutions Inc | ESI | 1 | 1 | 18 | $2.6B | n/a | yes |
| LITTELFUSE INC /DE | LFUS | 1 | 0 | 6 | $2.4B | n/a | yes |
| Hudbay Minerals Inc. | HBM | 1 | 0 | 3 | $2.2B | n/a | yes |
| ALLIANCE RESOURCE PARTNERS LP | ARLP | 1 | 0 | 12 | $2.2B | n/a | yes |
| CommScope Holding Company, Inc. | VISN | 1 | 0 | 6 | $1.9B | n/a | yes |
| Mobileye Global Inc. | MBLY | 1 | 0 | 9 | $1.9B | n/a | yes |
| Koppers Holdings Inc. | KOP | 1 | 1 | 24 | $1.9B | n/a | no |
| Compass Diversified Holdings | CODI, CODI-PB (preferred), CODI-PA (preferred), CODI-PC (preferred) | 1 | 1 | 26 | $1.9B | n/a | yes |
| MATERION Corp | MTRN | 1 | 0 | 3 | $1.8B | n/a | yes |
| OSI Systems (OSI Optoelectronics) | OSIS | 1 | 0 | 0 | $1.8B | n/a | no |
| VIAVI SOLUTIONS INC. | VIAV | 1 | 0 | 1 | $1.5B | n/a | yes |
| Infinera Corp | reporting: terminated 2025-03-10 (15-12G 0001193125-25-050331); equity: delisted 2025-02-28 (25-NSE 0001354457-25-000146); former ticker INFN | 1 | 1 | 4 | $1.4B | n/a | yes |
| ASTEC INDUSTRIES INC | ASTE | 1 | 0 | 12 | $1.4B | n/a | yes |
| Array Technologies, Inc. | ARRY | 1 | 0 | 15 | $1.3B | n/a | yes |
| COLUMBUS MCKINNON CORP | CMCO | 1 | 0 | 6 | $1.2B | n/a | yes |
| NOVANTA INC | NOVT, NOVTU (type unknown) | 1 | 1 | 11 | $980.6M | n/a | yes |
| ACM Research, Inc. | ACMR | 1 | 1 | 15 | $901.3M | n/a | yes |
| ALLEGRO MICROSYSTEMS, INC. | ALGM | 1 | 0 | 10 | $890.1M | n/a | yes |
| SILICON LABORATORIES INC. | SLAB | 1 | 0 | 12 | $784.8M | n/a | yes |
| WOLFSPEED, INC. | WOLF | 1 | 0 | 15 | $757.6M | n/a | no |
| Mistras Group, Inc. | MG | 1 | 0 | 6 | $724.0M | n/a | yes |
| RAMBUS INC | RMBS | 1 | 1 | 1 | $707.6M | n/a | yes |
| ALPHA & OMEGA SEMICONDUCTOR Ltd | AOSL | 1 | 0 | 15 | $678.9M | n/a | yes |
| Bel Fuse Inc. | BELFA, BELFB | 1 | 0 | 0 | $675.5M | n/a | no |
| DAQO NEW ENERGY CORP. | DQ | 1 | 0 | 3 | $665.4M | n/a | yes |
| GoPro, Inc. | GPRO | 1 | 0 | 5 | $651.5M | n/a | yes |
| TRIMAS CORP | TRS | 1 | 1 | 5 | $645.7M | n/a | yes |
| DMC Global Inc. | BOOM | 1 | 0 | 1 | $609.8M | n/a | yes |
| Knowles Corp | KN | 1 | 0 | 3 | $593.2M | n/a | yes |
| Ramaco Resources (Brook Mine, prospective) | METC, METCB, METCI (debt), METCZ (debt) | 1 | 0 | 0 | $536.6M | n/a | no |
| GRAFTECH INTERNATIONAL LTD | EAF | 1 | 1 | 21 | $504.1M | n/a | no |
| AVIAT NETWORKS, INC. | AVNW | 1 | 0 | 6 | $439.7M | n/a | yes |
| RICHARDSON ELECTRONICS, LTD. | RELL | 1 | 1 | 11 | $228.6M | n/a | yes |
| MP Materials Corp. / DE | MP | 1 | 1 | 16 | $224.4M | n/a | no |
| indie Semiconductor, Inc. | INDI | 1 | 0 | 1 | $217.4M | n/a | yes |
| OMS Energy Technologies Inc. | OMSE | 1 | 0 | 2 | $203.6M | n/a | yes |
| Cytek Biosciences, Inc. | CTKB | 1 | 0 | 15 | $201.5M | n/a | yes |
| Glass House Brands Inc. | GLAS (type unknown); reporting: current (40-F 2026-03-24, 0001848731-26-000015); equity security unresolved | 1 | 0 | 3 | $182.0M | n/a | yes |
| HURCO COMPANIES INC | HURC | 1 | 1 | 12 | $178.6M | n/a | yes |
| BROADWIND, INC. | BWEN | 1 | 1 | 7 | $158.1M | n/a | yes |
| Energy Recovery, Inc. | ERII | 1 | 1 | 3 | $135.0M | n/a | yes |
| Consolidated Water Co. Ltd. | CWCO | 1 | 0 | 6 | $132.1M | n/a | yes |
| FTC Solar, Inc. | FTCI | 1 | 0 | 12 | $99.7M | n/a | yes |
| Butterfly Network, Inc. | BFLY | 1 | 0 | 3 | $97.6M | n/a | yes |
| Amprius Technologies, Inc. | AMPX, AMPX-WT (type unknown) | 1 | 0 | 14 | $73.0M | n/a | yes |
| ENERGY FUELS INC | UUUU | 1 | 0 | 2 | $65.9M | n/a | yes |
| INTEVAC INC | reporting: terminated 2025-04-14 (15-12G 0001140361-25-013634); equity: delisted 2025-03-31 (25-NSE 0001354457-25-000257); former ticker IVAC | 1 | 0 | 12 | $64.0M | n/a | yes |
| Nikola Corp | reporting: terminated 2025-10-10 (15-15D 0001731289-25-000071); equity: delisted 2025-04-03 (25 0001731289-25-000026); former ticker NKLA | 1 | 0 | 7 | $50.8M | n/a | yes |
| Navitas Semiconductor Corp | NVTS | 1 | 0 | 12 | $45.9M | n/a | yes |
| MAMMOTH ENERGY SERVICES, INC. | TUSK | 1 | 0 | 2 | $44.3M | n/a | yes |
| Optex Systems Holdings Inc | OPXS | 1 | 0 | 3 | $41.3M | n/a | yes |
| Shapeways Holdings, Inc. | reporting: reports not current (latest periodic report 10-K 2024-03-28, 0001628280-24-013659; more than 15 months old); equity: delisted 2024-09-06 (25-NSE 0001354457-24-000654); former ticker SHPW; formerly SHPWQ (type unknown) | 1 | 0 | 1 | $34.5M | n/a | yes |
| Luda Technology Group Ltd | LUD | 1 | 0 | 4 | $33.5M | n/a | yes |
| CPS TECHNOLOGIES CORP/DE/ | CPSH | 1 | 0 | 1 | $32.6M | n/a | yes |
| Enovix Corp | ENVX, ENVXW (type unknown) | 1 | 0 | 14 | $31.8M | n/a | yes |
| TECHPRECISION CORP | TPCS | 1 | 0 | 7 | $31.6M | n/a | yes |
| PRECISION OPTICS CORPORATION, INC. | POCI | 1 | 0 | 6 | $31.5M | n/a | yes |
| NUSCALE POWER Corp | SMR | 1 | 0 | 3 | $31.5M | n/a | yes |
| DUOS TECHNOLOGIES GROUP, INC. | DUOT | 1 | 0 | 8 | $27.0M | n/a | yes |
| NVE CORP /NEW/ | NVEC | 1 | 0 | 2 | $26.3M | n/a | yes |
| Guerrilla RF, Inc. | GUER | 1 | 0 | 3 | $22.7M | n/a | yes |
| SatixFy Communications Ltd. | reporting: terminated 2025-07-08 (15F-12B 0001178913-25-002329); equity: delisted 2025-07-02 (25-NSE 0001143313-25-000042); former ticker SATX; formerly STXYF (type unknown) | 1 | 0 | 4 | $20.6M | n/a | yes |
| SemiLEDs Corp | LEDS | 1 | 0 | 1 | $19.1M | n/a | yes |
| Bon Natural Life Ltd | BON | 1 | 0 | 12 | $18.7M | n/a | yes |
| Cepton, Inc. | reporting: terminated 2025-01-17 (15-12G 0000950103-25-000622); equity: delisted 2025-01-07 (8-K 0001213900-25-001480); former ticker CPTN; formerly CPTNW (warrant; delisted) | 1 | 0 | 4 | $13.1M | n/a | yes |
| Inrad Optics, Inc. | reporting: terminated 2024-07-02 (15-12G 0001104659-24-077108); equity: delisted 2024-07-02 (8-K 0001104659-24-077092) | 1 | 0 | 2 | $12.9M | n/a | yes |
| Mingteng International Corp Inc. | MTEN | 1 | 0 | 6 | $11.7M | n/a | yes |
| Unusual Machines, Inc. | UMAC | 1 | 0 | 7 | $11.2M | n/a | yes |
| UTStarcom Holdings Corp. | UTSI | 1 | 0 | 0 | $9.0M | n/a | no |
| Huachen AI Parking Management Technology Holding Co., Ltd | HCAI | 1 | 0 | 1 | $6.6M | n/a | yes |
| MultiSensor AI Holdings, Inc. | MSAI, MSAIW (warrant) | 1 | 1 | 3 | $5.6M | n/a | yes |
| ClearSign Technologies Corp | CLIR | 1 | 0 | 5 | $5.2M | n/a | yes |
| Semilux International Ltd. | reporting: current (20-F 2025-11-10, 0001213900-25-108334); annual report overdue (no 20-F for the fiscal year ended 2025-12-31 on file; due by 2026-04-30); equity: delisted 2026-10-08 (25-NSE 0001354457-26-000963); former ticker SELX | 1 | 0 | 4 | $3.7M | n/a | yes |
| Odysight.ai Inc. | ODYS | 1 | 0 | 6 | $3.0M | n/a | yes |
| KOPIN CORP | KOPN | 1 | 0 | 7 | $1.5M | n/a | yes |
| Sintx Technologies, Inc. | SINT | 1 | 0 | 15 | $1.0M | n/a | yes |
| Adamas One Corp. | reporting: reports not current (latest periodic report 10-Q 2024-10-15, 0001199835-24-000447; more than 15 months old); equity: delisted 2025-03-05 (25-NSE 0001354457-25-000165); former ticker JEWL | 1 | 0 | 1 | $1.0M | n/a | yes |
| EvoAir Holdings Inc. | EVOH | 1 | 0 | 8 | $319,052 | n/a | yes |
| AEye, Inc. | LIDR | 1 | 0 | 12 | $233,000 | n/a | yes |
| Clene Inc. | CLNN | 1 | 0 | 4 | $200,000 | n/a | yes |
| Atlas Lithium Corp | ATLX | 1 | 0 | 2 | $92,491 | n/a | yes |
| Fabric.AI, Inc. | FABC | 1 | 0 | 4 | $63,777 | n/a | yes |
| ALD Vacuum Technologies (AMG Critical Materials) | - | 1 | 0 | 0 | n/a | n/a | no |
| ASMPT | HKEX:0522; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| AVS, Incorporated | - | 1 | 0 | 0 | n/a | n/a | no |
| AXT Inc. raw-material subsidiaries | - | 1 | 0 | 0 | n/a | n/a | no |
| Advanced Fiber Resources (Agiltron/Agix, 光库科技) | SZSE ChiNext:300620; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Advanced Fiber Resources (光库科技), via subsidiary Agix | SZSE ChiNext:300620; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Advanced Micro-Fabrication Equipment (AMEC) | SSE STAR:688012; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Aerotech | - | 1 | 0 | 0 | n/a | n/a | no |
| Air Liquide / Linde / Matheson (Taiyo Nippon Sanso, Nippon Sanso Holdings 4091.T) | - | 1 | 0 | 0 | n/a | n/a | no |
| Allring Tech (萬潤) | TPEx:6187; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Anhui Botai Electronic Materials | - | 1 | 0 | 0 | n/a | n/a | no |
| Asia Material (Rongbai/Asia Materials) | SZSE:300706; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Asia Optical (玉晶光 as titled in source; entity unclear) | - | 1 | 0 | 0 | n/a | n/a | no |
| Atlantic Alumina (ATALCO) | - | 1 | 0 | 0 | n/a | n/a | no |
| Atlas Copco AB (Edwards Vacuum, Leybold, CSK/CS Clean Solutions) | Nasdaq Stockholm:ATCO-A; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Aura Minerals Inc. | AUGO (type unknown); reporting: current (20-F 2026-04-01, 0001171843-26-002127); equity security unresolved | 1 | 0 | 4 | n/a | n/a | yes |
| Austin Gold Corp. | AUST | 1 | 0 | 2 | n/a | n/a | yes |
| Ayar Labs / Lightmatter / Celestial AI / Ranovus / Nubis (Ciena acquired) | - | 1 | 0 | 0 | n/a | n/a | no |
| BRASKEM SA | BAK (preferred); reporting: current (20-F 2026-04-20, 0001292814-26-002427); equity security unresolved | 1 | 0 | 6 | n/a | n/a | yes |
| Baosteel Chemical / Shanxi and Shandong Chinese coke and pitch makers | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Mingjia | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Sevenstar Flow | parent SZSE:002371 | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Zhongke Keyi | - | 1 | 0 | 0 | n/a | n/a | no |
| Besi, Toray Engineering, Shibaura Mechatronics, Finetech, Physik Instrumente, MKS (Newport) | - | 1 | 0 | 0 | n/a | n/a | no |
| Bhabha Atomic Research Centre (BARC), India | - | 1 | 0 | 0 | n/a | n/a | no |
| Bozhon Precision (博众精工) | SSE STAR:688097; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Bronkhorst | - | 1 | 0 | 0 | n/a | n/a | no |
| Browave (波若威) | TPEx:3163; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| CS Clean Solutions (CSK, incl. Centrotherm Clean Solutions) | parent Nasdaq Stockholm:ATCO-A | 1 | 0 | 0 | n/a | n/a | no |
| Caijian Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Calcarb / Americarb / Bay Carbon | - | 1 | 0 | 0 | n/a | n/a | no |
| Calient Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Chengdu Carbon | - | 1 | 0 | 0 | n/a | n/a | no |
| China Steel Chemical Corp | TWSE:1723; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Chinasun (Chinese CIP maker) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese 200G PD start-ups: Xifeng Optoelectronics (希烽光电), Xinshengjie (信盛捷), Xilian Optical Chip (熹联光芯) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese furnace builders (Jiangsu, Hunan, Henan; e.g. Advanced Corporation for Materials & Equipments) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese made-in-china.com vacuum furnace vendors (for example Runjing Lab) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chugai Ro Co., Ltd. | TSE:1964; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Colibri Technologies (科瑞技术) | SZSE:002957; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Crestec | - | 1 | 0 | 0 | n/a | n/a | no |
| Cyberstar | - | 1 | 0 | 0 | n/a | n/a | no |
| DAS Environmental Expert | - | 1 | 0 | 0 | n/a | n/a | no |
| Denka | TSE:4061; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Dockweiler Chemicals | - | 1 | 0 | 0 | n/a | n/a | no |
| Donghai Dongfang High-purity Electronic Material | - | 1 | 0 | 0 | n/a | n/a | no |
| ENEOS Holdings | TSE:5020; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Edwards Vacuum | parent Nasdaq Stockholm:ATCO-A | 1 | 0 | 0 | n/a | n/a | no |
| Elionix | - | 1 | 0 | 0 | n/a | n/a | no |
| Epsilon Carbon (Epsilon Advanced Materials) | - | 1 | 0 | 0 | n/a | n/a | no |
| Eulitha | - | 1 | 0 | 0 | n/a | n/a | no |
| [note kept private] | SSE STAR:688048 | 1 | 0 | 0 | n/a | n/a | no |
| [note kept private] | SSE STAR:688048 | 1 | 0 | 0 | n/a | n/a | no |
| Everbright Photonics / Xingyao Photonics (星钥光子) | - | 1 | 0 | 0 | n/a | n/a | no |
| FURY GOLD MINES LTD | FURY | 1 | 0 | 2 | n/a | n/a | yes |
| FitTech | - | 1 | 0 | 0 | n/a | n/a | no |
| Foremost Lithium Resource & Technology Ltd. | FMST, FMSTW (type unknown) | 1 | 0 | 2 | n/a | n/a | yes |
| Foxconn Interconnect Technology / Hon Hai, Luxshare, Sercomm, Flex, Plexus, Kimball Electronics | - | 1 | 0 | 0 | n/a | n/a | no |
| Fujitsu Optical Components / 1Finity | parent TSE:6702 | 1 | 0 | 0 | n/a | n/a | no |
| Furukawa Denshi (Furukawa group; exact parent not confirmed) | - | 1 | 0 | 0 | n/a | n/a | no |
| GMT Global (高明鐵) | listing not verified (research names TPEx); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| GlobalWafers | TPEx:6488; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Guangchuanglian (光创联, Everbright/HGTECH-related; owner not confirmed) | - | 1 | 0 | 0 | n/a | n/a | no |
| Guangdong Fuxin Technology | SSE STAR:688662; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Guangzhou Yuexin (CanSemi) | - | 1 | 0 | 0 | n/a | n/a | no |
| Guojing New Material, Thermic Edge, CVT, Stanford Advanced Materials, CG Material | - | 1 | 0 | 0 | n/a | n/a | no |
| HGTech (Huagong Zhengyuan, Wuhan) | SZSE:000988; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hakusan Mfg | - | 1 | 0 | 0 | n/a | n/a | no |
| Hakusan, Senko, Sanwa Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Hamamatsu Photonics | TSE:6965; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hankook Carbon | KOSPI:017960; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Henan Shijia Photons (仕佳光子) | SSE STAR:688313; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Henan Shijia Photons Technology (仕佳光子) | SSE STAR:688313; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Henan Xinyu Guangke | - | 1 | 0 | 0 | n/a | n/a | no |
| Hengdong Light (珩东光) | - | 1 | 0 | 0 | n/a | n/a | no |
| Henze Boron Nitride, CreaTec Fischer, Dr. Eberl MBE-Komponenten, SVT Associates, Sumitomo Electric (in-house) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Conamic / Covantics | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics (Heraeus Group) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics / Heraeus Quarzglas | - | 1 | 0 | 0 | n/a | n/a | no |
| Hexatronic Group | Nasdaq Stockholm:HTRO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| HieFo Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| Himadri Speciality Chemical | NSE:HSCL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hitachi High-Tech | - | 1 | 0 | 0 | n/a | n/a | no |
| Hiwin Mikrosystem (大銀微系統) | TWSE:4576; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hubei Feilihua Quartz Glass | SZSE:300395; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hubei Xingfa Chemicals | SSE:600141; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hunan Boyun New Materials | SZSE:002297; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| HyperLight Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| IHI Machinery and Furnace | - | 1 | 0 | 0 | n/a | n/a | no |
| INNOVACERA | - | 1 | 0 | 0 | n/a | n/a | no |
| IPERIONX Ltd | IPX | 1 | 0 | 4 | n/a | n/a | yes |
| IQE plc | LSE AIM:IQE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists IQE PLC/ADR (CIK 1550405); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Ibiden / Netzsch Graphite / GrafTech | - | 1 | 0 | 0 | n/a | n/a | no |
| Indium Target New Materials (Harbin) Co., Ltd. (formerly ST Jinglan) | SZSE:000711; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Innolume GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| JCET Group / Tongfu Microelectronics / Hana Micron / Nepes (candidates) | - | 1 | 0 | 0 | n/a | n/a | no |
| JEOL | TSE:6951; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists JEOL LTD/ADR (CIK 2089509); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| JFE Chemical (JFE Holdings) | - | 1 | 0 | 0 | n/a | n/a | no |
| Japan Pionics (Taiyo Nippon Sanso) | parent Tokyo:4091 | 1 | 0 | 0 | n/a | n/a | no |
| Jiangsu Pacific Quartz | SSE:603688; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| KELK | - | 1 | 0 | 0 | n/a | n/a | no |
| KLA (SPTS Technologies) | parent Nasdaq:KLAC | 1 | 0 | 0 | n/a | n/a | no |
| Kanken Techno | - | 1 | 0 | 0 | n/a | n/a | no |
| Kureha Corporation | TSE:4023; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Kyocera | [note kept private] | 1 | 0 | 0 | n/a | n/a | no |
| Laile Optoelectronics (来勒光电) | - | 1 | 0 | 0 | n/a | n/a | no |
| Lante Optics (蓝特光学) | SSE STAR:688127; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Lanxess (Chemtura legacy aluminium alkyls) | LNXSY (type unknown), LNXSF (type unknown), XETRA:LXS; not registered for SEC periodic reports (F-6EF 0001193805-25-000850 2025-06-10); no verified US equity line | 1 | 0 | 0 | n/a | n/a | no |
| LayTec AG | - | 1 | 0 | 0 | n/a | n/a | no |
| Leishen Technology (镭神技术) | - | 1 | 0 | 0 | n/a | n/a | no |
| Leybold | parent Nasdaq Stockholm:ATCO-A | 1 | 0 | 0 | n/a | n/a | no |
| Lianxun Instruments (联讯仪器) | SSE STAR:688808; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Liechi Intelligent (猎奇智能) | - | 1 | 0 | 0 | n/a | n/a | no |
| Linn High Therm GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Linton Crystal Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Longhua Technology Group | SZSE:300263; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| MPI Corporation | TPEx:6223; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Maruwa | TSE:5344; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| MediaTek Inc. | TWSE:2454; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Merck KGaA (EMD Electronics / SAFC) | XETRA:MRK; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mersen | Euronext Paris:MRN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Chemical Group | TSE:4188; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mitsui Chemicals (Nippon Aluminum Alkyls JV, Albemarle sold its stake) | MITUF (type unknown), TSE:4183; not registered for SEC periodic reports (F-6 POS 0001104659-26-002351 2026-01-09); no verified US equity line | 1 | 0 | 0 | n/a | n/a | no |
| Montage Technology (澜起科技) | SSE STAR:688008; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Montage Technology Co., Ltd./ADR (CIK 2123346); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Mycronic (MRSI Systems) | Nasdaq Stockholm:MYCR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mycronic AB (MRSI Systems) | Nasdaq Stockholm:MYCR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mynaric AG | reporting: terminated 2025-09-09 (15-12G 0001193125-25-199004); equity: US ADS delisted 2025-06-23 (25-NSE 0001354457-25-000561); former ticker MYNA; home-exchange listing not checked; formerly MOYFF (type unknown) | 1 | 0 | 2 | n/a | n/a | yes |
| Nanjing Germanium Co. and other Chinese private makers (Sichuan Western Minmetals, Emei Semiconductor) | - | 1 | 0 | 0 | n/a | n/a | no |
| National Silicon Industry Group (NSIG / Shanghai Silicon Industry, 沪硅产业), incl. subsidiary Xin Ao Xin Yi (Sino Wafer) and Okmetic | Shanghai STAR Market:688126; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Naura Technology Group | SZSE:002371; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nautilus Biotechnology, Inc. | NAUT | 1 | 0 | 12 | n/a | n/a | yes |
| Nichia Corporation | - | 1 | 0 | 0 | n/a | n/a | no |
| Nikkiso Co. | TSE:6376; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Carbon Co., Ltd. | TSE:5302; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Steel Chemical & Material (Nippon Steel) | - | 1 | 0 | 0 | n/a | n/a | no |
| Niterra (NTK Ceratec) | TSE:5334; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nu Instruments (AMETEK/Spectro) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nutrien Ltd. | NTR | 1 | 0 | 6 | n/a | n/a | yes |
| Nyrstar (Auby, France; Port Pirie, Australia) | - | 1 | 0 | 0 | n/a | n/a | no |
| Okmetic Oy | - | 1 | 0 | 0 | n/a | n/a | no |
| Omnitron Sensors | - | 1 | 0 | 0 | n/a | n/a | no |
| Optorun | TSE:6235; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Other candidates not verified: Hua Te Gas (688268), CSSC Special Gases/Peric (688146), Jinhong Gas (688106), Sumitomo Seika, Resonac, SK Specialty, Air Products | - | 1 | 0 | 0 | n/a | n/a | no |
| Oulai New Materials | STAR:688530; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Oxide Corporation | TSE Growth:6521; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| POSCO Future M | KRX:003670; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Pall Corporation (Danaher) | - | 1 | 0 | 0 | n/a | n/a | no |
| Palomar Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Phononic | - | 1 | 0 | 0 | n/a | n/a | no |
| PicoJool | - | 1 | 0 | 0 | n/a | n/a | no |
| Plasma-Therm | - | 1 | 0 | 0 | n/a | n/a | no |
| Powertech Technology Inc. (PTI) | TWSE:6239; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Process Insights / Michell (Process Sensing Technologies) | - | 1 | 0 | 0 | n/a | n/a | no |
| RASA Industries | TSE:4022; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Rain Carbon Inc. (Rain Industries) | parent NSE:RAIN | 1 | 0 | 0 | n/a | n/a | no |
| Raith | - | 1 | 0 | 0 | n/a | n/a | no |
| Raith GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Remtec | - | 1 | 0 | 0 | n/a | n/a | no |
| Ruideer / Sinter HIP Furnace (listing site) | - | 1 | 0 | 0 | n/a | n/a | no |
| Runjing Lab (Made-in-China supplier) | - | 1 | 0 | 0 | n/a | n/a | no |
| Russian and Korean refiners (unnamed) | - | 1 | 0 | 0 | n/a | n/a | no |
| SA Materials (vendor) | - | 1 | 0 | 0 | n/a | n/a | no |
| SAES Getters (SAES Pure Gas) | Borsa Italiana:SG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| SECO/WARWICK | WSE:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| SECO/WARWICK S.A. | GPW Warsaw:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| SMIC (pre-development) | HKEX:0981, SSE STAR:688981; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| SUMCO Corporation | Tokyo Stock Exchange:3436; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Samco Inc | TSE Prime:6387; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Samsung Corning Advanced Glass | - | 1 | 0 | 0 | n/a | n/a | no |
| Samsung Electronics (Foundry) | KRX:005930; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Santec Holdings | TSE:6777; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sanwa Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| Schott | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Carbon Technology / Bay Carbon / Americarb / Calcarb / ZYP Coatings / Stanford Advanced Materials | - | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Xycarb Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| SemiGen | - | 1 | 0 | 0 | n/a | n/a | no |
| Semicera | - | 1 | 0 | 0 | n/a | n/a | no |
| Semight | - | 1 | 0 | 0 | n/a | n/a | no |
| Senyi Quantum (森意量子) | - | 1 | 0 | 0 | n/a | n/a | no |
| Shaanxi Indium Jie | - | 1 | 0 | 0 | n/a | n/a | no |
| Sheetak Inc. | - | 1 | 0 | 0 | n/a | n/a | no |
| Shenzhen Mingpu Magnetoelectric (铭普光磁) | SZSE:002902; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Shimadzu Corporation | TSE:7701; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Handotai (Shin-Etsu Chemical) | - | 1 | 0 | 0 | n/a | n/a | no |
| Shincron | - | 1 | 0 | 0 | n/a | n/a | no |
| Shinko Yogyo (Kakino) / Thermonic ENG / Centorr Vacuum Industries / Ipsen | - | 1 | 0 | 0 | n/a | n/a | no |
| Sibanye Stillwater Ltd | SBSW, SBYSF (type unknown) | 1 | 0 | 2 | n/a | n/a | yes |
| Sichuan Western Minmetals (and other Chinese refiners) | - | 1 | 0 | 0 | n/a | n/a | no |
| Sichuan Western Minmetals / Emei Semiconductor Material / Shandong Humon / Haichen Optoelectronic / Jiangxi Deyi | - | 1 | 0 | 0 | n/a | n/a | no |
| Sinopack (Zhongci Electronics, CETC 13th institute) | SZSE:003031; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sivers Semiconductors (Sivers Photonics, Glasgow) | Nasdaq Stockholm:SIVE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SIVERS SEMICONDUCTORS AB/ADR (CIK 2157475); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Soitec | SLOIF (type unknown), Euronext Paris:SOI; not registered for SEC periodic reports (F-6EF 0001193805-26-000768 2026-06-05); no verified US equity line | 1 | 0 | 0 | n/a | n/a | no |
| Source Photonics | - | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Metal Mining | TSE:5713; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Osaka Cement | TSE:5232; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Suruga Seiki | - | 1 | 0 | 0 | n/a | n/a | no |
| Swagelok Company | - | 1 | 0 | 0 | n/a | n/a | no |
| TOYO Automation (東佑達) | listing not verified (research names TPEx / TWSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| TOYO Automation, GMT Global, Allring Tech, FitTech | - | 1 | 0 | 0 | n/a | n/a | no |
| TRUMPF Photonic Components | - | 1 | 0 | 0 | n/a | n/a | no |
| Tark Thermal Solutions (formerly Laird Thermal Systems) | - | 1 | 0 | 0 | n/a | n/a | no |
| Teck Resources Ltd (Trail Operations) | TECK, TCKRF (type unknown), TSX:TECK.B | 1 | 0 | 0 | n/a | n/a | no |
| Tecnisco | - | 1 | 0 | 0 | n/a | n/a | no |
| Tiger Optics | - | 1 | 0 | 0 | n/a | n/a | no |
| Tong Hsing Electronic (同欣電子) | TPEx:6271; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Tongding Interconnection Information | SZSE:002491; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Tosoh Finechem | parent TSE:4042 | 1 | 0 | 0 | n/a | n/a | no |
| Tuguan Semiconductor | - | 1 | 0 | 0 | n/a | n/a | no |
| ULVAC / SENTECH / Evatec / Trion / Corial | - | 1 | 0 | 0 | n/a | n/a | no |
| UMC / Wavetek (foundry partner) | TWSE:2303 | 1 | 0 | 0 | n/a | n/a | no |
| UP Chemical (subsidiary of Jiangsu Yoke Technology) | - | 1 | 0 | 0 | n/a | n/a | no |
| Union Optech (宇瞳光学) | SZSE ChiNext:300790; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Ushio | TSE:6925; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Vertilite (Changzhou) | - | 1 | 0 | 0 | n/a | n/a | no |
| Vistec Electron Beam | - | 1 | 0 | 0 | n/a | n/a | no |
| WONIK QnC | KOSDAQ:074600; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Wafer Technology Ltd (IQE subsidiary) | parent LSE:IQE | 1 | 0 | 0 | n/a | n/a | no |
| Weidun / Guangdong Xiandao (as named in article) | - | 1 | 0 | 0 | n/a | n/a | no |
| Weijian Intelligent (微见智能) | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Tianyuan (acquired InP epi entrant) | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Tianyuan / Zhongxun Semiconductor | - | 1 | 0 | 0 | n/a | n/a | no |
| X-FAB Silicon Foundries | Euronext Paris:XFAB; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Xiamen Powerway Advanced Material | - | 1 | 0 | 0 | n/a | n/a | no |
| Xiangshang Carbon / Henergy / Guojing New Material | - | 1 | 0 | 0 | n/a | n/a | no |
| Yelo | - | 1 | 0 | 0 | n/a | n/a | no |
| Young Poong Corp. (Seokpo smelter) | KRX:000670; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Yuanjie Semiconductor | SSE STAR:688498; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Chihong Zinc & Germanium | SSE:600497; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Lincang Xinyuan Germanium (Yunnan Germanium), via Yunnan Xinyao | SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Yunnan Lincang Xinyuan Germanium Industry (Yunnan Germanium) | SZSE:002428; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Zhejiang Futong Optical Fibre Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Zhuzhou Smelter Group (Hunan; Zhuzhou Keneng New Material) | SSE:600961; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| ams OSRAM | SIX:AMS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| k-Space Associates | - | 1 | 0 | 0 | n/a | n/a | no |

## Judged unrelated

342 filings used the part's words with another meaning and are left out above:

- LIGHTPATH TECHNOLOGIES INC, Co-packaged / near-packaged optics engines and external laser source (ELS) modules: Quote is XBRL cover boilerplate; the company makes infrared lenses, cameras and optical assemblies, with no CPO link found.
- Infinera Corp, Co-packaged / near-packaged optics engines and external laser source (ELS) modules: Its 'coherent optical engines' are telecom line-side modules, not co-packaged optics for switches.
- JABIL INC, Co-packaged / near-packaged optics engines and external laser source (ELS) modules: Quote is XBRL boilerplate; the only optical text found is design-service language, with no CPO engine product.
- Himax Technologies, Inc., Co-packaged / near-packaged optics engines and external laser source (ELS) modules: 'Optical engine' here is a microdisplay illumination module, not a CPO engine.
- SS Innovations International, Inc., Co-packaged / near-packaged optics engines and external laser source (ELS) modules: Surgical robot display 'optical engine'.
- ADVANCED MICRO DEVICES INC, Co-packaged / near-packaged optics engines and external laser source (ELS) modules: Quote is 10-K/A cover-page boilerplate with no CPO content.
- EASTERN CO, InP electro-absorption modulated lasers (EML), 100G/200G per lane: EML is the ticker symbol / XBRL prefix of The Eastern Company, not a laser.
- BHP Group Ltd, InP electro-absorption modulated lasers (EML), 100G/200G per lane: Quote is XBRL boilerplate; no EML laser content.
- Stellantis N.V., InP electro-absorption modulated lasers (EML), 100G/200G per lane: EML means 'estimated maximum loss' in an insurance risk context.
- IMAX CORP, InP electro-absorption modulated lasers (EML), 100G/200G per lane: EML is Electronic Media Limited, a party in an old arbitration.
- IRIDEX CORP, High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source): CW is a continuous-wave treatment mode on ophthalmic medical laser consoles.
- IPG PHOTONICS CORP, High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source): Makes high-power CW fiber lasers for materials processing, not InP DFB CW sources for optical transceivers.
- APPLIED ENERGETICS, INC., High-power CW InP DFB lasers (silicon photonics light source and CPO external laser source): Directed-energy defence lasers; the CW laser mention is a comparison with its ultrashort-pulse architecture.
- Tronox Holdings plc, Silicon photonics PICs and foundry capacity: Match is director name Sipho Nkosi, not SiPho.
- Himax Technologies, Inc., TIAs and laser/modulator drivers: Laser driver is for its structured-light projector (glass-break detection), not optical transceivers.
- Mynaric AG, Free-space optical isolators: Free-space optical means satellite laser communication terminals, not component isolators.
- IonQ, Inc., Free-space optical isolators: Free-space optical communications acquisition for quantum networking; no isolator product.
- VIAVI SOLUTIONS INC., Free-space optical isolators: Free-space optical refers to a market strategy item; no isolator product found in the filing.
- Lucid Group, Inc., Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO: Micro Lens Array here is a car headlight feature in an EV, not a datacom optic.
- CUTERA INC, Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO: MLA is a laser skin-treatment handpiece attachment, a medical device.
- Thunder Power Holdings, Inc., Micro-optics: silicon lenses, glass-molded aspheric lenses, lens arrays, WLO: The quote is 10-K cover-page boilerplate with no optics content.
- Ferroglobe PLC, Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies: Quote is a table-of-contents heading (DEFAULTS, DIVIDEND ARREARAGES); the FAU match is noise for a silicon metals company.
- Himax Technologies, Inc., Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies: Match is XBRL header boilerplate; checking 'fiber array' in the filing returns only that header and no fiber array unit product.
- Kyverna Therapeutics, Inc., Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies: FAU is Friedrich-Alexander-Universitat Erlangen-Nurnberg, a clinical-trial site.
- D-Wave Quantum Inc., Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies: FAU is Florida Atlantic University, a customer for a quantum computer.
- ESGL Holdings Ltd, Fiber array units (FAU), CPO fiber attach and shuffles, MT ferrule assemblies: Quote is a table-of-contents heading; the match is noise.
- CORETEC GROUP INC., OCS MEMS mirror arrays and 2D fiber collimator arrays: Match is in XBRL header boilerplate of a 10-Q; searching 'MEMS' and 'micromirror' finds no product text.
- Semilux International Ltd., OCS MEMS mirror arrays and 2D fiber collimator arrays: Digital Micromirror Devices appear in a list of automotive adaptive headlight technologies, not optical circuit switch mirrors.
- Tronox Holdings plc, High-purity indium (6N-7N) and InP polycrystalline feedstock: Titanium mineral sands and TiO2 producer; 'high purity' refers to titanium chemicals.
- Ultra Clean Holdings, Inc., High-purity indium (6N-7N) and InP polycrystalline feedstock: Semiconductor equipment subsystems and ultra-high purity cleaning; not indium.
- LSB INDUSTRIES, INC., High-purity indium (6N-7N) and InP polycrystalline feedstock: High purity ammonia and nitrates chemical maker; unrelated to indium.
- ENTEGRIS INC, High-purity indium (6N-7N) and InP polycrystalline feedstock: Match is generic 'high purity' wording with no indium or InP context found.
- CF Industries Holdings, Inc., High-purity indium (6N-7N) and InP polycrystalline feedstock: Nitrogen fertilizer producer; 'high purity' is generic.
- OFS Capital Corp, High-purity indium (6N-7N) and InP polycrystalline feedstock: Business development company; 'high purity' is incidental text.
- FREEPORT-MCMORAN INC, High-purity indium (6N-7N) and InP polycrystalline feedstock: Copper, gold and molybdenum miner; no indium product shown.
- SOLESENCE, INC., High-purity indium (6N-7N) and InP polycrystalline feedstock: Advanced materials for skin care and sunscreen (zinc, cerium oxide); not indium.
- UNITED THERAPEUTICS Corp, High-purity indium (6N-7N) and InP polycrystalline feedstock: 'High purity water' for drug manufacturing.
- AdvanSix Inc., High-purity indium (6N-7N) and InP polycrystalline feedstock: Nylon, caprolactam and ammonium sulfate maker; no indium context.
- Bon Natural Life Ltd, High-purity indium (6N-7N) and InP polycrystalline feedstock: Natural plant extracts; 'high purity' refers to extracts.
- GREENWAY TECHNOLOGIES INC, High-purity indium (6N-7N) and InP polycrystalline feedstock: Gas-to-liquids chemicals; 'high purity chemicals' is generic.
- RAYONIER ADVANCED MATERIALS INC., High-purity indium (6N-7N) and InP polycrystalline feedstock: 'HPC' is high purity cellulose, a wood pulp product.
- Avantor, Inc., High-purity indium (6N-7N) and InP polycrystalline feedstock: Life-science and lab chemicals distributor; 'ultra-high purity' refers to silicone formulations.
- Nanobiotix S.A., MOCVD-grade phosphine and arsine: The match is XBRL boilerplate; 'Ph3' here is not the gas phosphine.
- Vera Therapeutics, Inc., MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trial.
- Acurx Pharmaceuticals, Inc., MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trial.
- ASTRAZENECA PLC, MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trial.
- Vyome Holdings, Inc, MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trial.
- Aligos Therapeutics, Inc., MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical study.
- ICL Group Ltd., MOCVD-grade phosphine and arsine: A mining technical report exhibit; the match is not about phosphine gas (PH3).
- NOVARTIS AG, MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trials.
- Okeanis Eco Tankers Corp., MOCVD-grade phosphine and arsine: 'EEDI-Ph3' is a ship emissions-rating code, not a gas.
- Sensei Biotherapeutics, Inc., MOCVD-grade phosphine and arsine: 'Ph3' means Phase 3 clinical trial.
- NEXGEL, INC., DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam cross-linking of wound-care hydrogels, not lithography.
- TECHPRECISION CORP, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam welding cell in a metal fabrication shop.
- MAGNA INTERNATIONAL INC, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Automotive supplier; electron beam hit is welding/boilerplate with no lithography context, no matching text found.
- Nuburu, Inc., DFB grating lithography: e-beam lithography and displacement Talbot lithography: Laser maker comparing laser additive manufacturing to electron beam melting.
- MATERIALISE NV, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam melting in additive manufacturing R&D list.
- Sotera Health Co, DFB grating lithography: e-beam lithography and displacement Talbot lithography: E-beam irradiation sterilization services.
- VIVOS INC, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam sterilization of thermogels.
- ATI INC, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam melting of specialty metals.
- BRUKER CORP, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Hit is XBRL cover-page boilerplate; no e-beam lithography text found.
- BENCHMARK ELECTRONICS INC, DFB grating lithography: e-beam lithography and displacement Talbot lithography: Electron beam welding in precision machining services.
- China SXT Pharmaceuticals, Inc., DFB grating lithography: e-beam lithography and displacement Talbot lithography: E-beam processing of medicinal plant cells.
- Himax Technologies, Inc., Precision die bonders and active-alignment / fiber-coupling equipment: The quote is XBRL cover-page boilerplate; Himax is a display driver and WLO optics company with no sign of making die bonders.
- VIA optronics AG, Precision die bonders and active-alignment / fiber-coupling equipment: The quote is XBRL boilerplate; VIA makes display/touch modules and shows no sign of making die bonders or alignment systems.
- QS Energy, Inc., Precision die bonders and active-alignment / fiber-coupling equipment: 'Active alignment' here means the parties' contract schedule alignment in an oil-industry deal.
- SEQUANS COMMUNICATIONS, Silicon photonics wafer-level optical/electrical test (probers, optical probes, KGD): Known good die here means LTE chip packaging for cellular IoT modules, not silicon photonics test.
- SUTRO BIOPHARMA, INC., InP polycrystal synthesis systems and 6N-7N indium and red phosphorus: 'Synthesis systems' here means cell-free protein synthesis for oncology drugs, not InP crystal synthesis.
- Ingersoll Rand Inc., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): 'low pressure compressors' matched the phrase 'low pressure)'; nothing to do with pBN furnaces.
- ANTERO RESOURCES Corp, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Low pressure gas gathering volumes; unrelated.
- MOSAIC CO, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Low pressure mine ventilation doors; unrelated.
- WORTHINGTON ENTERPRISES, INC., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): 'low pressure business unit' of a cylinder maker; unrelated.
- CCSC Technology International Holdings Ltd, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Match is XBRL boilerplate in a 20-F; no CVD or pBN content.
- CENTRAL PUERTO S.A., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Argentine power generator; generic 'low pressure' wording only.
- CORE MOLDING TECHNOLOGIES INC, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Composites molder; 'low pressure' molding wording, no CVD.
- FRESH DEL MONTE PRODUCE INC, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Low pressure irrigation sprinklers; unrelated.
- INTERLINK ELECTRONICS INC, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Force sensor maker; generic 'low pressure' wording only.
- Leishen Energy Holding Co., Ltd., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Oilfield wellhead valve groups; unrelated.
- Mingteng International Corp Inc., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): No relevant quote; generic phrase match in unrelated 20-F.
- ORMAT TECHNOLOGIES, INC., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Geothermal power; low pressure steam wording only.
- TRIMAS CORP, CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Packaging and aerospace fasteners; generic phrase match.
- Aura Minerals Inc., CVD furnaces for pBN deposition (graphite-heated, BCl3/NH3 or B-halide plus ammonia, high temperature and low pressure): Geology text about low-pressure metamorphic conditions at a mine.
- DAQO NEW ENERGY CORP., High-pressure InP synthesis furnaces: 'Synthesis furnaces' are TCS/hydrochlorination reactors for polysilicon, not InP synthesis.
- Zentek Ltd., High-purity fine-grain isostatic graphite blocks (CIP-molded, halogen-purified): Graphite mining claims and graphene R&D; no isostatic semiconductor graphite blocks.
- VEECO INSTRUMENTS INC, CVD SiC coating furnaces and graphite purification/graphitization furnaces: Match came from XBRL boilerplate; Veeco makes MOCVD/CVD tools (a likely user of SiC-coated susceptors) but its filing shows no SiC coating furnaces.
- Piedmont Lithium Inc., High-purity graphite hot zones, heaters and insulation: Lithium miner; the matched text is not about graphite hot zones.
- MEXICAN PETROLEUM, Pressure vessels, multi-zone power and temperature controls: XBRL header boilerplate, no product content.
- LIQTECH INTERNATIONAL INC, Pressure vessels, multi-zone power and temperature controls: Membrane water-filtration pressure vessels, not crystal-growth furnace vessels; only a passing mention.
- HERTZ GLOBAL HOLDINGS, INC, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Rent abatement in a lease exhibit, not emissions abatement.
- Vulcan Materials CO, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Noise abatement in environmental proceedings; aggregates producer.
- Main Street Capital CORP, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Investment portfolio company listed as a noise abatement service provider; BDC schedule.
- Optex Systems Holdings Inc, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Rent abatement in a lease term.
- ESTABLISHMENT LABS HOLDINGS INC., Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Rent abatement in lease accounting.
- CF Industries Holdings, Inc., Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Fertilizer maker mentioning emissions abatement as a market for ammonia, not abatement equipment.
- Chemours Co, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Legal complaint seeking damages and abatement.
- RICHTECH ROBOTICS INC., Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Floor scrubber cleaning robot, not a gas scrubber.
- EQUINOR ASA, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Carbon abatement cost commentary for oil and gas, not semiconductor exhaust abatement.
- MANNKIND CORP, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Rent abatement in a lease.
- Vaxcyte, Inc., Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Rent abatement in a lease.
- Amprius Technologies, Inc., Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Tax abatement incentives for a battery plant.
- FIRSTENERGY CORP, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Utility discussing wet scrubber wastewater rules for power plants.
- Marathon Petroleum Corp, Vacuum pumps, scrubbers and abatement for arsine/phosphine exhaust: Legal claims seeking damages and abatement.
- Elevra Lithium Ltd, ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification: ICP-MS appears only in an abbreviations glossary of a technical report.
- IPERIONX Ltd, ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification: ICP-MS appears only in an acronym table of a feasibility report.
- MP Materials Corp. / DE, ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification: Match is a mine technical report table of contents, not an instrument or service.
- Piedmont Lithium Inc., ICP-MS/GC and moisture/oxygen analyzers for ppb impurity certification: Match is a mine technical report; no analytics product.
- Piedmont Lithium Inc., High-purity isostatic graphite mandrels, heaters and furnace parts for pBN CVD: Lithium developer; the 10-K hit has no relevant sentence and the matched text is XBRL boilerplate.
- ZJK Industrial Co., Ltd., Precision CNC machining of graphite susceptor geometry: Does precision CNC and cold-forging of metal fasteners and components; the filing has no graphite machining.
- HF Sinclair Corp, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Crude oil refiner defining its vacuum distillation unit; petroleum, not metal purification.
- Delek US Holdings, Inc., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Refinery glossary entry for crude vacuum distillation unit.
- Marathon Petroleum Corp, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Refinery process units; petroleum meaning of vacuum distillation.
- YPF SOCIEDAD ANONIMA, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Oil refinery unit description.
- MEXICAN PETROLEUM, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Bullet list of oil refining processes.
- Calumet, Inc. /DE, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Specialty petroleum refinery processing.
- Vertex Energy Inc., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Used-oil re-refining into base oil.
- PAR PACIFIC HOLDINGS, INC., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Oil refinery units.
- PBF Energy Inc., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Oil refinery capacity table.
- PBF Holding Co LLC, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Oil refinery capacity table.
- Phillips 66, Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Oil refinery facilities.
- AirJoule Technologies Corp., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Water purification step in an atmospheric water device.
- Calumet Specialty Products Partners, L.P., Zone refiners, vacuum distillation and electrorefining cells for 6N-7N indium: Specialty petroleum refinery processing.
- Bon Natural Life Ltd, Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification: Natural ingredients maker that uses molecular distillation for plant extracts; XBRL boilerplate hit.
- ASTROTECH Corp, Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification: Cannabis extraction and distillation equipment mentioned as a market; not phosphorus or arsenic purification.
- Planet 13 Holdings Inc., Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification: Cannabis operator using extraction and distillation equipment.
- LAKE AREA CORN PROCESSORS LLC, Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification: Ethanol plant replacing distillation equipment.
- Park Ha Biological Technology Co., Ltd., Vacuum sublimation / zone refining / distillation equipment and quartz/PBN ware for P and As purification: Cover-page boilerplate hit; no relevant product.
- Kornit Digital Ltd., Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers: Digital textile printer maker; 'turnkey suppliers' means its contract electronics assemblers.
- NOVA LTD., Custom high-temperature graphite vacuum furnace builders and CVD/CVI turnkey suppliers: Semiconductor metrology maker; sentence is about its own subcontractors, not furnaces.
- RADIUS RECYCLING, INC., Zone-refining, vacuum-distillation and electro-refining equipment for 6N-7N metal: Ladle refining furnace in a steel mill melt shop, not indium zone refining or distillation equipment.
- TENARIS SA, High-pressure vessels, forgings and refractory or quartz liners for synthesis: Tenaris's high-pressure vessels are for hydrogen storage and refueling stations, not high-pressure synthesis vessels for indium phosphide growth, so the part does not match.
- Pyxis Oncology, Inc., Large cold isostatic presses (CIP): Oncology biotech; no isostatic press content found (match is noise).
- Piedmont Lithium Inc., High-purity graphite hot-zone parts and carbon felt insulation for furnaces: Lithium developer; no furnace hot-zone graphite or felt product found.
- UTAH MEDICAL PRODUCTS INC, Vacuum pumps, halogen gas handling and scrubbers: Hand-held obstetric vacuum pumps for vacuum-assisted delivery.
- SMITH A O CORP, Vacuum pumps, halogen gas handling and scrubbers: Match is an executive biography mentioning a former employer (Gardner Denver); A. O. Smith makes water heaters.
- Glass House Brands Inc., Vacuum pumps, halogen gas handling and scrubbers: Cannabis grower describing its extraction lab equipment; not a vacuum pump supplier.
- Sibanye Stillwater Ltd, Vacuum pumps, halogen gas handling and scrubbers: PGM mining technical report listing vacuum pumps in an equipment table of its own plants.
- SkyWater Technology, Inc, ITO target manufacturing and display sputtering fabs (source of scrap): 'We target manufacturing wafers' is a verb phrase about wafer production plans.
- IGM Biosciences, Inc., ITO target manufacturing and display sputtering fabs (source of scrap): Biotech; 'target' and 'manufacturing' are generic words, no ITO.
- Kymera Therapeutics, Inc., ITO target manufacturing and display sputtering fabs (source of scrap): Biotech; drug target and manufacturing, not sputtering targets.
- BioNTech SE, ITO target manufacturing and display sputtering fabs (source of scrap): 'target manufacturing license date' refers to an mRNA GMP facility.
- IonQ, Inc., ITO target manufacturing and display sputtering fabs (source of scrap): 'We target manufacturing wafers' is a verb phrase about quantum chip wafers.
- FUELCELL ENERGY INC, Electrolysis and acid-leach refining lines for indium reclaim: Solid oxide electrolysis for hydrogen, not indium reclaim refining.
- Ballard Power Systems Inc., Electrolysis and acid-leach refining lines for indium reclaim: Mentions hydrogen from water electrolysis as fuel source; fuel cells, not refining.
- Bloom Energy Corp, Electrolysis and acid-leach refining lines for indium reclaim: Hydrogen electrolyzer economics; different application from indium refining.
- CECO ENVIRONMENTAL CORP, Electrolysis and acid-leach refining lines for indium reclaim: Hit is XBRL cover-page boilerplate, no electrolysis refining text.
- SONO TEK CORP, Electrolysis and acid-leach refining lines for indium reclaim: Hit is XBRL cover-page boilerplate; Sono-Tek makes ultrasonic coating systems.
- BHP Group Ltd, Electrolysis and acid-leach refining lines for indium reclaim: Hit is XBRL data boilerplate in the 20-F header.
- UTAH MEDICAL PRODUCTS INC, Vacuum pumps and halogen exhaust scrubbers: Hand-held obstetric vacuum pumps for births, not industrial vacuum.
- Sibanye Stillwater Ltd, Vacuum pumps and halogen exhaust scrubbers: Mining technical report exhibit; hit is incidental text.
- Calumet, Inc. /DE, Delayed coking and rotary calcining equipment: Hit is XBRL boilerplate in the document header.
- PBF Energy Inc., Delayed coking and rotary calcining equipment: Hit is XBRL boilerplate; PBF is a refiner.
- PBF Holding Co LLC, Delayed coking and rotary calcining equipment: Hit is XBRL boilerplate; PBF is a refiner.
- ESCO TECHNOLOGIES INC, High-current power supplies and induction heating systems for graphitization: No quote; searches of the 10-K for 'induction', 'power supplies' and 'High-current power' found nothing, so the hit is generic text.
- ALLEGRO MICROSYSTEMS, INC., High-current power supplies and induction heating systems for graphitization: Makes high-current power ICs for chips, not graphitization power supplies or induction heating.
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd, High-current power supplies and induction heating systems for graphitization: 'High-current heating' appears in a description of copper foil welding, not furnace power supplies.
- ASPEN AEROGELS INC, Halogen purification gas supply and scrubbers: 'Industrial gas supply constraints' is a raw-material cost risk; it is an aerogel maker.
- CF Industries Holdings, Inc., Halogen purification gas supply and scrubbers: 'Natural gas supply' for nitrogen fertilizer; no halogen gas handling.
- METHANEX CORP, Halogen purification gas supply and scrubbers: Methanol producer; 'gas supply' means natural gas feedstock.
- PACKAGING CORP OF AMERICA, Halogen purification gas supply and scrubbers: Natural gas supply contracts at a paper packaging company.
- CNX Resources Corp, Halogen purification gas supply and scrubbers: Natural gas producer hedging gas supply.
- Cheniere Corpus Christi Holdings, LLC, Halogen purification gas supply and scrubbers: LNG terminal with a natural gas supply pipeline.
- Cheniere Energy Partners, L.P., Halogen purification gas supply and scrubbers: LNG terminal with a natural gas supply pipeline.
- Cheniere Energy, Inc., Halogen purification gas supply and scrubbers: LNG company; 'gas supply pipeline' is natural gas.
- Civeo Corp, Halogen purification gas supply and scrubbers: Workforce accommodation provider; 'natural gas supply' is market commentary.
- Constellation Energy Corp, Halogen purification gas supply and scrubbers: Power generator; natural gas fuel cost.
- Delek US Holdings, Inc., Halogen purification gas supply and scrubbers: Refiner; oil and gas supply market commentary.
- EVERSOURCE ENERGY, Halogen purification gas supply and scrubbers: Utility; natural gas supply procurement costs.
- NATIONAL FUEL GAS CO, Halogen purification gas supply and scrubbers: Utility and midstream; the quote is a glossary entry for National Fuel Gas Supply Corporation.
- Nutrien Ltd., Halogen purification gas supply and scrubbers: Fertilizer maker; natural gas supply for a nitrogen plant.
- PPL Corp, Halogen purification gas supply and scrubbers: Utility; the quote is XBRL boilerplate.
- NANOVIRICIDES, INC., Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements: Drug developer; 'hot zones' means disease outbreak regions and the quote is XBRL boilerplate.
- Himax Technologies, Inc., CPO wafer and package test (probers, ATE, optical alignment): Quote is XBRL cover-page boilerplate, not a product statement.
- AXT INC, V-groove glass or silicon substrates and lids: Makes compound semiconductor wafers (InP, GaAs, Ge), not glass or silicon V-groove fiber-array substrates.
- Atomera Inc, V-groove glass or silicon substrates and lids: Semiconductor materials licensor discussing GaN-on-silicon substrates, unrelated to V-groove fiber holders.
- Navitas Semiconductor Corp, V-groove glass or silicon substrates and lids: Power-chip maker sourcing silicon wafers and substrates; the term means device wafers, not V-groove parts.
- Himax Technologies, Inc., Fiber array assembly, polishing and laser-grooving equipment: Quote is XBRL boilerplate; the only 'active alignment' text is for tiny AR/VR optical components, not fiber arrays or FAU tools.
- DIODES INC /DEL/, TSMC 3nm-class leading-edge logic wafer fabrication: Quote is XBRL boilerplate.
- COHERENT CORP., EUV lithography and advanced mask sets for 3nm: Match is XBRL header boilerplate only; no EUV text found.
- LAM RESEARCH CORP, EUV lithography and advanced mask sets for 3nm: Match is XBRL cover-page boilerplate; no EUV sentence found in the filing.
- Ambiq Micro, Inc., Photomasks and lithography/etch tools for SiPh PICs: Match is XBRL boilerplate; fabless chip firm with no photomask product.
- QUALCOMM INC/DE, SGGG (substituted gadolinium gallium garnet) single-crystal substrate wafers: Generic description of wafer fabrication on substrate wafers; nothing about SGGG.
- Loop Industries, Inc., Silicon tetrachloride (SiCl4), fiber grade: PET plastic recycling company; no silicon tetrachloride in the filing (quote search returned nothing).
- ACTELIS NETWORKS INC, Silicon tetrachloride (SiCl4), fiber grade: Quote is 10-K cover-page boilerplate; no silicon tetrachloride found in the filing.
- Compass Diversified Holdings, Synthetic and fused silica substrate tubes, rods and overcladding tubes: PrimaLoft synthetic insulation for outerwear, not silica.
- VALERO ENERGY CORP/TX, Synthetic and fused silica substrate tubes, rods and overcladding tubes: XBRL boilerplate from a refiner.
- WEST PHARMACEUTICAL SERVICES INC, Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic elastomers for pharma packaging.
- ASHLAND INC., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic plasters and coatings additives, not fused silica tubes.
- METTLER TOLEDO INTERNATIONAL INC/, Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic Swiss franc debt (a swap); financial meaning.
- RICHARDSON ELECTRONICS, LTD., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic diamond manufacturing power products; not silica tubes.
- Synaptogenix, Inc., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic bryostatin drug.
- Calumet, Inc. /DE, Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic base oil feedstocks.
- PACIFIC BIOSCIENCES OF CALIFORNIA, INC., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic biology export-control text.
- TELA Bio, Inc., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic materials in surgical implants.
- ARTIVION, INC., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic vascular grafts.
- Rubber Leaf Inc, Synthetic and fused silica substrate tubes, rods and overcladding tubes: Trades synthetic rubber.
- ALNYLAM PHARMACEUTICALS, INC., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Synthetic siRNA drugs.
- ARES CAPITAL CORP, Synthetic and fused silica substrate tubes, rods and overcladding tubes: Loan schedule line about synthetic implants.
- AdvanSix Inc., Synthetic and fused silica substrate tubes, rods and overcladding tubes: Nylon 6 synthetic polymer, not silica.
- LIGHTPATH TECHNOLOGIES INC, Optical fiber draw towers and coating/curing systems: Optical fiber collimators and lens assemblies, not draw towers.
- Nuburu, Inc., Optical fiber draw towers and coating/curing systems: Laser product delivered through an optical fiber.
- ECOPETROL S.A., Optical fiber draw towers and coating/curing systems: Oil company; subsidiary InterNexa owns fiber network kilometers.
- MAXLINEAR, INC, Optical fiber draw towers and coating/curing systems: Quote is XBRL boilerplate from a chip company.
- Odysight.ai Inc., Optical fiber draw towers and coating/curing systems: Patent cross-license with a fiber optic illumination firm; imaging company.
- APPLIED ENERGETICS, INC., Optical fiber draw towers and coating/curing systems: Fiber-based laser architectures; not draw towers.
- BEL FUSE INC /NJ, Optical fiber draw towers and coating/curing systems: Sells optical fiber connectors and assemblies, not draw towers.
- Aptiv PLC, Optical fiber draw towers and coating/curing systems: Acquisition of Optical Fiber Packaging Ltd; automotive supplier, not draw towers.
- INTENSITY THERAPEUTICS, INC., 300 mm prime silicon wafers (donor and handle wafers): '300 mm 3' is a tumor volume in cubic millimetres.
- Piedmont Lithium Inc., 300 mm prime silicon wafers (donor and handle wafers): S-K 1300 mining technical report exhibit; 'mm' is unrelated to wafers.
- 5E Advanced Materials, Inc., 300 mm prime silicon wafers (donor and handle wafers): Mining technical report exhibit (boron project), not wafers.
- ACM Research, Inc., 300 mm prime silicon wafers (donor and handle wafers): The hit is XBRL cover-page boilerplate; ACM makes wafer-cleaning tools, not wafers.
- ALBEMARLE CORP, 300 mm prime silicon wafers (donor and handle wafers): Mining technical report exhibit (Wodgina lithium).
- MOSAIC CO, 300 mm prime silicon wafers (donor and handle wafers): Mining technical report exhibit (Tapira phosphate).
- Murano Global Investments Plc, 300 mm prime silicon wafers (donor and handle wafers): Cover-page address boilerplate for a Mexican real estate company.
- Digital Brands Group, Inc., Sub-micron motion stages and piezo/air-bearing positioners: 'Motion stages' refers to litigation stages in an apparel company's legal proceedings.
- Orthofix Medical Inc., Machine-vision cameras and optics: Its surgical navigation system uses machine-vision cameras; that is a medical device and not a bonder vision part.
- TOWER SEMICONDUCTOR LTD, Machine-vision cameras and optics: Search of the filing found no machine-vision text; the hit is a foundry's generic or boilerplate match.
- Lumentum Holdings Inc., Optical power meters and tunable light sources for alignment feedback: Quote is about higher-power laser chips; filing mentions tunable lasers as telecom components, not power meters or alignment test sources.
- IPG PHOTONICS CORP, Optical power meters and tunable light sources for alignment feedback: Optical power is a laser spec; its tunable lasers are industrial products, with no power meter or alignment test source.
- Innoviz Technologies Ltd., Optical power meters and tunable light sources for alignment feedback: LiDAR peak optical power discussion.
- Aeva Technologies, Inc., Optical power meters and tunable light sources for alignment feedback: LiDAR low optical power marketing.
- InMode Ltd., Optical power meters and tunable light sources for alignment feedback: Medical aesthetic handpiece peak optical power.
- Aeluma, Inc., Optical power meters and tunable light sources for alignment feedback: Eye-safety discussion of optical power.
- COHERENT CORP., Optical power meters and tunable light sources for alignment feedback: Optical power as fiber-laser parameter; searches of the filing found no power meter or tunable test source product.
- Himax Technologies, Inc., Optical power meters and tunable light sources for alignment feedback: AR optics efficiency wording.
- LIGHTPATH TECHNOLOGIES INC, Optical power meters and tunable light sources for alignment feedback: Optical power here means lens refractive power.
- Vuzix Corp, Optical power meters and tunable light sources for alignment feedback: Optical power of smart-glasses lenses, a patent mention.
- Luminar Technologies, Inc./DE, Optical power meters and tunable light sources for alignment feedback: Photodetector converting optical power to current; LiDAR.
- Elong Power Holding Ltd., Multi-channel precision current sources and source-measure electronics: Battery company; multi-channel refers to sales channels.
- PUBLIC SERVICE ENTERPRISE GROUP INC, Calibrated photodiode arrays and optical power monitors: 'PSEG Power monitors' counterparties is a utility subsidiary name plus verb, not optical power monitors.
- MOSAIC CO, Fibre draw towers, preform lathes/collapse equipment, ribbon and cable lines: 'cable lines' refers to 15 kV electrical power cabling at a potash mine, not fibre cable lines.
- Sintx Technologies, Inc., Aluminum nitride powder and sintered AlN substrates: Quote is a patent about SARS-CoV2 inactivation by silicon nitride, copper and aluminum nitride; its business is silicon nitride ceramics.
- AMKOR TECHNOLOGY, INC., High-resistivity optical-grade silicon wafers (for silicon lenses): Quote is XBRL/cover-page boilerplate; Amkor is a packaging/test house.
- IMPINJ INC, High-resistivity optical-grade silicon wafers (for silicon lenses): Quote is XBRL boilerplate; Impinj is a fabless RAIN RFID chip company.
- ACM Research, Inc., High-resistivity optical-grade silicon wafers (for silicon lenses): Returned quote is XBRL cover boilerplate; ACM sells wafer cleaning equipment to fabs, not wafers.
- Nova Minerals Ltd, Bismuth telluride (Bi2Te3) thermoelectric ingots and wafers: Gold exploration filing that names bismuth telluride only as a mineral phase found with gold in Alaska rock.
- Meihua International Medical Technologies Co., Ltd., Gallium purification equipment (electrolysis, vacuum distillation, zone refining): Medical purification equipment sold by a Chinese medical products group, not gallium purification.
- SUPERNUS PHARMACEUTICALS, INC., Gallium purification equipment (electrolysis, vacuum distillation, zone refining): Drug manufacturing purification equipment provided by Merz under a pharma agreement.
- WF International Ltd., Gallium purification equipment (electrolysis, vacuum distillation, zone refining): Air purification equipment sales for HVAC, unrelated to gallium.
- Nouveau Monde Graphite Inc., Gallium purification equipment (electrolysis, vacuum distillation, zone refining): Its patent application covers graphite purification equipment, not gallium purification.
- STRYKER CORP, ABF / FC-BGA package substrates: ABF is the ABF II hip implant litigation.
- ULTRAPAR HOLDINGS INC, ABF / FC-BGA package substrates: ABF is the Brazilian franchising association.
- GAS TRANSPORTER OF THE SOUTH INC, ABF / FC-BGA package substrates: XBRL boilerplate in the 20-F header, not a substrate reference.
- HERTZ GLOBAL HOLDINGS, INC, ABF / FC-BGA package substrates: ABF is the Hertz asset-backed financing facility (ABF Rental Car Holdings).
- LITHIA MOTORS INC, ABF / FC-BGA package substrates: Loan agreement boilerplate about an asset-backed securities conduit.
- Mynaric AG, ABF / FC-BGA package substrates: The match is German waste-law text (Entsorgungsnachweis), not ABF substrates.
- VIA optronics AG, ABF / FC-BGA package substrates: The match is German waste-law text (Entsorgungsnachweis), not ABF substrates.
- Altus Power, Inc., ABF / FC-BGA package substrates: Credit agreement naming Blackstone Asset Based Finance Advisors; ABF means asset-based finance.
- Blue Owl Capital Corp, ABF / FC-BGA package substrates: ABF means asset-based finance; the quote is XBRL cover-page boilerplate.
- Blue Owl Capital Corp II, ABF / FC-BGA package substrates: ABF means asset-based finance; the quote is XBRL cover-page boilerplate.
- Blue Owl Credit Income Corp., ABF / FC-BGA package substrates: ABF means asset-based finance; the quote is XBRL cover-page boilerplate.
- Blue Owl Technology Finance Corp., ABF / FC-BGA package substrates: ABF means asset-based finance, as the quote states.
- Blue Owl Technology Income Corp., ABF / FC-BGA package substrates: ABF means asset-based finance (specialty finance and leasing portfolio).
- Zentek Ltd., Isostatic graphite blocks (cold isostatic pressing, graphitisation, halogen purification): Annual information form is about a graphite mining claim and graphene/antimicrobial materials; no isostatic graphite blocks, and the quote is a table of contents.
- AXT INC, Fused-quartz crucibles for crystal growth: Second check 2026-12-12 (tie-break): The crucibles AXT makes and sells are pyrolytic boron nitride, not fused quartz. Quartz tubing appears only as a raw material it buys, so the quote does not concern the fused-quartz crucible node.
- Arcutis Biotherapeutics, Inc., Fused-quartz crucibles for crystal growth: Crystal growth in a drug formulation patent.
- Clene Inc., Fused-quartz crucibles for crystal growth: XBRL boilerplate in the quote; Clene is a clinical-stage nanotherapeutics company.
- Fabrinet, Fused-quartz crucibles for crystal growth: Quote is XBRL cover-page boilerplate; Fabrinet is an optical contract manufacturer.
- CHARLES & COLVARD LTD, Fused-quartz crucibles for crystal growth: Lab-grown diamond/moissanite jewelry; crystal growth mentioned only to distinguish gems.
- 5E Advanced Materials, Inc., Fused-quartz crucibles for crystal growth: Crystal growth refers to boric acid crystallizers in a mining technical report.
- MOSAIC CO, Fused-quartz crucibles for crystal growth: Crystal growth in fertilizer phosphate slurry units.
- VEECO INSTRUMENTS INC, RF power generators, matching networks and gas panels: Quote is market commentary on RF filters and amplifiers (devices), not plasma RF power generators.
- ULTRALIFE CORP, RF power generators, matching networks and gas panels: Makes batteries and communication RF amplifiers and power supplies, not plasma-process RF generators; quote is tariff boilerplate.
- WOLFSPEED, INC., RF power generators, matching networks and gas panels: Match is XBRL boilerplate; it makes SiC materials and power devices.
- NXP Semiconductors N.V., RF power generators, matching networks and gas panels: RF here means RF chips; no plasma RF power generators.
- COHERENT CORP., RF power generators, matching networks and gas panels: Quote is risk-factor text about bargaining power; no RF power generator product found in the filing.
- GILAT SATELLITE NETWORKS LTD, RF power generators, matching networks and gas panels: Satellite ground equipment; unrelated to plasma RF power.
- GLOBALFOUNDRIES Inc., RF power generators, matching networks and gas panels: Foundry; match is about electrical power and gas supply risks, not RF generators.
- TOWER SEMICONDUCTOR LTD, RF power generators, matching networks and gas panels: Foundry capex text; no RF generator product.
- TTM TECHNOLOGIES INC, RF power generators, matching networks and gas panels: Makes RF passive components (couplers, baluns) for circuits, not plasma RF power generators.
- UNITED MICROELECTRONICS CORP, RF power generators, matching networks and gas panels: Foundry; quote is a glossary item on power management ICs.
- MACOM Technology Solutions Holdings, Inc., RF power generators, matching networks and gas panels: Match is XBRL boilerplate; MACOM makes RF/analog semiconductor components, not plasma RF generators.
- SEQUANS COMMUNICATIONS, RF power generators, matching networks and gas panels: Cellular IoT chips; quote is about purchasing power.
- Akoustis Technologies, Inc., RF power generators, matching networks and gas panels: Makes BAW RF filters for phones; match is cover-page boilerplate.
- ELECTRONIC SYSTEMS TECHNOLOGY INC, RF power generators, matching networks and gas panels: Sells wireless radio modems; RF Power (Watts) is a spec column in a product table.
- ASHLAND INC., Ceramic and quartz chamber parts: Specialty chemicals; ceramic mentioned only as end uses of its ingredients, not chamber parts.
- FGI Industries Ltd., Ceramic and quartz chamber parts: Kitchen and bath products; match is XBRL boilerplate or sanitary ceramics.
- MOHAWK INDUSTRIES INC, Ceramic and quartz chamber parts: Flooring and ceramic tile; match is XBRL boilerplate.
- CPS TECHNOLOGIES CORP/DE/, Ceramic and quartz chamber parts: Makes metal-matrix composite baseplates and housings (some for semicap), not ceramic or quartz chamber parts.
- Compass Diversified Holdings, Ceramic and quartz chamber parts: Holding company; ceramic here is candle wax warmers.
- Knowles Corp, Ceramic and quartz chamber parts: Ceramic capacitors, not chamber parts.
- ENERGY FUELS INC, Ceramic and quartz chamber parts: Uranium and rare earth miner; ceramic only listed as a zirconium end use.
- ROGERS CORP, Ceramic and quartz chamber parts: Makes ceramic substrate materials for power electronics, not WFE chamber parts.
- PATRICK INDUSTRIES INC, Ceramic and quartz chamber parts: RV and manufactured housing components; match is XBRL boilerplate.
- XPEL, Inc., Ceramic and quartz chamber parts: Automotive paint protection film and ceramic coatings.
- UFP TECHNOLOGIES INC, Precision die bonders, active-alignment and optical test/burn-in equipment: 'Precision die cutting' of foam and adhesives, not die bonders.
- LIQUIDMETAL TECHNOLOGIES INC, Precision die bonders, active-alignment and optical test/burn-in equipment: 'Precision die-cast' metal products, not die bonding.
- MONOGRAM ORTHOPAEDICS INC, Precision die bonders, active-alignment and optical test/burn-in equipment: A biography mentions precision die casting.
- Mingteng International Corp Inc., Precision die bonders, active-alignment and optical test/burn-in equipment: Die-casting molds, not optical die bonders.
- INTERNATIONAL ISOTOPES INC, Certified trace-element and gas calibration standards: Its calibration standards (RadQual) are radioactive-source standards for nuclear and industrial gauges, not trace-element or gas standards for 6N-7N metal analysis.
- MP Materials Corp. / DE, Certified trace-element and gas calibration standards: Mentions only that its own lab prepared calibration standards for rare-earth assays; no product is made or sold.
- MOSAIC CO, Certified trace-element and gas calibration standards: Mine technical report remark about calibration standards for geophysical logging tools; no commercial role.
- TOWER SEMICONDUCTOR LTD, Multi-zone SCR heater power controllers, thermocouples and recipe controllers: 'Power controllers' here are handset power-management ICs made on its foundry process, not SCR heater controllers.
- CLEVELAND-CLIFFS INC., Electrodes and DC rectifiers for electrowinning cells: Quote is XBRL cover-page boilerplate; steelmaker, no electrowinning electrodes.
- COMMERCIAL METALS Co, Electrodes and DC rectifiers for electrowinning cells: Steel mill buying graphite electrodes for arc furnaces, not electrowinning cells.
- GRAFTECH INTERNATIONAL LTD, Electrodes and DC rectifiers for electrowinning cells: Makes graphite electrodes, but for electric arc furnace steelmaking; no sign of electrowinning-cell electrodes or rectifiers, so not this part's version.
- Enovix Corp, Electrodes and DC rectifiers for electrowinning cells: Battery electrodes in risk-factor text.
- Nexalin Technology, Inc., Electrodes and DC rectifiers for electrowinning cells: Medical neurostimulation electrodes.
- PULSE BIOSCIENCES, INC., Electrodes and DC rectifiers for electrowinning cells: Percutaneous medical electrodes.
- Dragonfly Energy Holdings Corp., Electrodes and DC rectifiers for electrowinning cells: Battery electrochemistry description.
- HEALTHY EXTRACTS INC., Electrodes and DC rectifiers for electrowinning cells: EEG electrodes on the skull.
- LINCOLN ELECTRIC HOLDINGS INC, Electrodes and DC rectifiers for electrowinning cells: Welding consumable electrodes, not electrowinning.
- NATIONAL STEEL CO, Electrodes and DC rectifiers for electrowinning cells: Steel mill using graphite electrodes in an arc furnace.
- ArcelorMittal, Electrodes and DC rectifiers for electrowinning cells: Intra-group sale of steel-furnace electrodes; not electrowinning.
- Bioventus Inc., Electrodes and DC rectifiers for electrowinning cells: Medical stimulation lead electrodes.
- Brainsway Ltd., Electrodes and DC rectifiers for electrowinning cells: Contraindication text about implanted medical electrodes.
- ClearPoint Neuro, Inc., Electrodes and DC rectifiers for electrowinning cells: Deep brain stimulation electrodes guided by its system.
- EDAP TMS SA, Electrodes and DC rectifiers for electrowinning cells: Consumable electrodes for lithotripsy (ESWL) devices.
- American Well Corp, Hydrometallurgy plant engineering contractors: Telehealth firm employing generic engineering contractors.
- MOBIX LABS, INC, Hydrometallurgy plant engineering contractors: Chip company risk factor about using engineering contractors.
- PicoCELA Inc., Hydrometallurgy plant engineering contractors: Wireless company hiring local engineering contractors.
- ENI SPA, Hydrometallurgy plant engineering contractors: Subsidiary list entry for an oil and gas engineering contractor in Kazakhstan, not hydrometallurgy.
- Latch, Inc., Hydrometallurgy plant engineering contractors: Software engineering contractor expense.
- Nano Nuclear Energy Inc., Hydrometallurgy plant engineering contractors: Nuclear developer plans to use engineering contractors for transport certification; not hydromet.
- LENSAR, Inc., Lasers, photodetectors, spectrometers and precision optics for the sensor heads: Makes ophthalmic surgical laser systems, not laser components for sensor heads.
- IRIDEX CORP, Lasers, photodetectors, spectrometers and precision optics for the sensor heads: Ophthalmic treatment laser systems, not sensor-head laser components.
- ASP Isotopes Inc., Lasers, photodetectors, spectrometers and precision optics for the sensor heads: Isotope enrichment; lasers mentioned only as a process principle.
- DPC Holdings PLC, Precision cast and machined pump rotors and housings: Precision cast turbine/aerospace components (IGT end market), not pump rotors or housings.
- LIQUIDMETAL TECHNOLOGIES INC, Precision cast and machined pump rotors and housings: Match is an exhibit-list warrant issued to Visser Precision Cast, LLC, not a product statement.
- META MATERIALS INC., Precision cast and machined pump rotors and housings: Precision cast lens fabrication tools for AR eyewear; unrelated to pump rotors.
- GRUPO SIMEC, S.A.B. de C.V., Burners, plasma sources and ceramic/coated corrosion-resistant parts: Steel mill reheating furnace burners; the company uses them, not abatement.
- TENARIS SA, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Low-NOx burners in its own pipe-making furnaces; user, not a maker.
- YPF SOCIEDAD ANONIMA, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Oil company discussing its own burner efficiency for emissions.
- BERKSHIRE HATHAWAY ENERGY CO, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Utility installing low-NOx burners at power plants per EPA plan.
- EAGLE MATERIALS INC, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Cement maker installing low-NOx burners under an EPA agreement.
- MEXICAN PETROLEUM, Burners, plasma sources and ceramic/coated corrosion-resistant parts: XBRL cover boilerplate from an oil company filing.
- CAMECO CORP, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Uranium miner heating mine ventilation air with propane burners.
- Li Bang International Corp Inc., Burners, plasma sources and ceramic/coated corrosion-resistant parts: Kitchen equipment maker buying stove burners; a different product.
- PROFIRE ENERGY INC, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Burner management systems for oilfield burners, not abatement modules.
- TANTECH HOLDINGS LTD, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Charcoal briquettes for grills and incense burners; a different meaning of burners.
- UNITED STATES STEEL CORP, Burners, plasma sources and ceramic/coated corrosion-resistant parts: Steel maker installing low-NOx burners on its own furnaces.
- WESTINGHOUSE AIR BRAKE TECHNOLOGIES CORP, Burners, plasma sources and ceramic/coated corrosion-resistant parts: XBRL cover boilerplate from a rail equipment maker.
- Electrovaya Inc., Dry-bed adsorbent media for arsine and phosphine (metal-oxide based): Battery maker; no quote and no adsorbent text found.
- SES AI Corp, Dry-bed adsorbent media for arsine and phosphine (metal-oxide based): Battery developer; no quote and no adsorbent text found.
- CBAK Energy Technology, Inc., Electric motors and drives for dry pumps: Battery maker; electric motors only name end-use vehicles.
- EQT Corp, Large high-pressure steel vessel forgings and wire-winding: Natural gas producer; high-pressure refers to gathering pipelines.
- TANDEM DIABETES CARE INC, Pump assembly and helium-leak test equipment: Insulin pump final assembly; a medical device, not pump test equipment.
- GENUINE PARTS CO, Pump assembly and helium-leak test equipment: Distributor offering process pump assembly and repair services; not helium-leak test equipment.
- Picard Medical, Inc., Pump assembly and helium-leak test equipment: Artificial heart pneumatic pump assembly; medical device.
- STAK Inc., Pump assembly and helium-leak test equipment: Oilfield liquid nitrogen pump vehicles; not semiconductor pump assembly or helium-leak test equipment.
- 5E Advanced Materials, Inc., Pump assembly and helium-leak test equipment: Mining feasibility study; jet pump assembly is a wellfield component.
- Sonendo, Inc., High-pressure pumps, intensifiers and valves: Dental GentleWave console with an internal pump; medical device.
- STMicroelectronics N.V., Advanced CMOS foundry (7nm-28nm) for integrated TIA/driver: Quote is XBRL cover-page boilerplate with no product statement.
